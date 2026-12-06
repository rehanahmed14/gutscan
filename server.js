/**
 * ============================================================================
 * GutScan Backend Server (server.js)
 * Serves static frontend assets + Universal Product Analysis Engine APIs.
 * Keeps API calls, scoring logic, and credentials strictly on the backend.
 * ============================================================================
 */

const http = require("http");
const fs = require("fs");
const path = require("path");
const { URL } = require("url");
const productService = require("./backend/productService");

const PORT = parseInt(process.env.PORT || "3000", 10);
const HOST = process.env.HOST || "0.0.0.0";
const ROOT_DIR = __dirname;

const MIME_TYPES = {
    ".html": "text/html; charset=utf-8",
    ".js": "application/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".svg": "image/svg+xml",
    ".ico": "image/x-icon",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ".md": "text/markdown; charset=utf-8"
};

function sendJSON(res, statusCode, payload) {
    const body = JSON.stringify(payload);
    res.writeHead(statusCode, {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store"
    });
    res.end(body);
}

function readRequestBody(req, maxBytes = 2 * 1024 * 1024) {
    return new Promise((resolve, reject) => {
        const chunks = [];
        let total = 0;
        req.on("data", (chunk) => {
            total += chunk.length;
            if (total > maxBytes) {
                reject(new Error("Payload too large"));
                req.destroy();
                return;
            }
            chunks.push(chunk);
        });
        req.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
        req.on("error", reject);
    });
}

async function handleApi(req, res, parsedUrl) {
    const pathname = parsedUrl.pathname;

    if (pathname === "/api/health" && req.method === "GET") {
        return sendJSON(res, 200, {
            ok: true,
            engine: "GutScan Universal Product Analysis Engine",
            version: "2.0.0"
        });
    }

    if (pathname === "/api/product" && req.method === "GET") {
        const q = (parsedUrl.searchParams.get("q") || parsedUrl.searchParams.get("barcode") || "").trim();
        if (!q) {
            return sendJSON(res, 400, { status: 0, error: "Missing query or barcode parameter 'q'." });
        }
        try {
            const lookup = await productService.fetchProductByQuery(q);
            if (!lookup || lookup.status !== 1 || !lookup.product) {
                return sendJSON(res, 200, { status: 0, product: null, analysis: null });
            }
            const analysis = productService.analyzeProduct(lookup.product);
            return sendJSON(res, 200, {
                status: 1,
                source: lookup.source,
                product: lookup.product,
                analysis
            });
        } catch (err) {
            console.error("[API /api/product] Error:", err);
            return sendJSON(res, 500, { status: 0, error: "Product lookup failed." });
        }
    }

    if (pathname === "/api/analyze" && req.method === "POST") {
        try {
            const rawBody = await readRequestBody(req);
            const payload = JSON.parse(rawBody || "{}");
            const normalized = productService.normalizeOFFProduct(payload, payload.code || "MANUAL");
            const analysis = productService.analyzeProduct(normalized);
            return sendJSON(res, 200, {
                status: 1,
                product: normalized,
                analysis
            });
        } catch (err) {
            console.error("[API /api/analyze] Error:", err);
            return sendJSON(res, 400, { status: 0, error: "Invalid analysis payload." });
        }
    }

    if (pathname === "/api/swaps" && req.method === "GET") {
        const category = parsedUrl.searchParams.get("category") || "";
        const score = parseFloat(parsedUrl.searchParams.get("score") || "50");
        try {
            const swaps = await productService.searchIndianAlternatives(category, Number.isFinite(score) ? score : 50);
            return sendJSON(res, 200, { status: 1, swaps });
        } catch (err) {
            return sendJSON(res, 200, { status: 1, swaps: [] });
        }
    }

    if (pathname === "/api/ocr" && req.method === "POST") {
        const apiKey = process.env.OCR_API_KEY;
        if (!apiKey) {
            return sendJSON(res, 503, {
                error: "OCR service not configured on server (set OCR_API_KEY environment variable) or paste ingredients manually."
            });
        }
        try {
            const rawBody = await readRequestBody(req, 3 * 1024 * 1024);
            const { base64Image } = JSON.parse(rawBody || "{}");
            if (!base64Image) {
                return sendJSON(res, 400, { error: "Missing base64Image." });
            }
            const formatted = base64Image.startsWith("data:")
                ? base64Image
                : `data:image/jpeg;base64,${base64Image}`;

            const formData = new FormData();
            formData.append("base64Image", formatted);
            formData.append("language", "eng");
            formData.append("isTable", "true");
            formData.append("scale", "true");
            formData.append("detectOrientation", "true");

            const controller = new AbortController();
            const timer = setTimeout(() => controller.abort(), 20000);
            const resp = await fetch("https://api.ocr.space/parse/image", {
                method: "POST",
                headers: { apikey: apiKey },
                body: formData,
                signal: controller.signal
            });
            clearTimeout(timer);

            const data = await resp.json();
            if (!resp.ok || data.IsErroredOnProcessing) {
                return sendJSON(res, 502, { error: "OCR processing failed." });
            }
            const rawText = (data.ParsedResults && data.ParsedResults[0] && data.ParsedResults[0].ParsedText) || "";
            return sendJSON(res, 200, { text: rawText });
        } catch (err) {
            return sendJSON(res, 500, { error: "OCR request failed." });
        }
    }

    return sendJSON(res, 404, { error: "API endpoint not found." });
}

function serveStatic(req, res, parsedUrl) {
    let reqPath = decodeURIComponent(parsedUrl.pathname);
    if (reqPath === "/") reqPath = "/index.html";

    // Prevent directory traversal and block access to backend source or logs
    const safePath = path.normalize(reqPath).replace(/^(\.\.[/\\])+/, "");
    if (safePath.startsWith("\\backend") || safePath.startsWith("/backend") || safePath.includes("server.js")) {
        res.writeHead(403, { "Content-Type": "text/plain" });
        res.end("Forbidden");
        return;
    }

    const fullPath = path.join(ROOT_DIR, safePath);
    if (!fullPath.startsWith(ROOT_DIR)) {
        res.writeHead(403, { "Content-Type": "text/plain" });
        res.end("Forbidden");
        return;
    }

    fs.stat(fullPath, (err, stats) => {
        if (err || !stats.isFile()) {
            res.writeHead(404, { "Content-Type": "text/plain" });
            res.end("Not Found");
            return;
        }
        const ext = path.extname(fullPath).toLowerCase();
        const mime = MIME_TYPES[ext] || "application/octet-stream";
        res.writeHead(200, { "Content-Type": mime });
        if (req.method === "HEAD") {
            res.end();
            return;
        }
        fs.createReadStream(fullPath).pipe(res);
    });
}

const server = http.createServer((req, res) => {
    const parsedUrl = new URL(req.url, `http://${req.headers.host || "localhost"}`);
    if (parsedUrl.pathname.startsWith("/api/")) {
        handleApi(req, res, parsedUrl);
    } else {
        serveStatic(req, res, parsedUrl);
    }
});

if (require.main === module) {
    server.listen(PORT, HOST, () => {
        console.log(`GutScan Backend & Static Server listening on http://${HOST}:${PORT}`);
    });
}

module.exports = server;
