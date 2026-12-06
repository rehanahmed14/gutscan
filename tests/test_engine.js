/**
 * ============================================================================
 * GutScan Universal Product Analysis Engine — Automated Verification Suite
 * Tests all 10 required products + missing data, invalid barcodes,
 * incomplete ingredient lists, benign additives, and API failure handling.
 * ============================================================================
 */

const assert = require("assert");
const http = require("http");
const server = require("../server");
const productService = require("../backend/productService");

const REQUIRED_PRODUCTS = [
    "pepsi",
    "coca-cola",
    "packaged fruit juice",
    "plain oats",
    "milk",
    "flavoured yogurt",
    "potato chips",
    "biscuits",
    "instant noodles",
    "fresh fruit"
];

async function runTests() {
    console.log("=== 1. Testing 10 Required Products through Universal Analysis Engine ===");
    const resultsSummary = [];

    for (const query of REQUIRED_PRODUCTS) {
        const lookup = await productService.fetchProductByQuery(query);
        assert.strictEqual(lookup.status, 1, `Expected product lookup to succeed for: ${query}`);
        assert.ok(lookup.product, `Expected product object for: ${query}`);

        const analysis = productService.analyzeProduct(lookup.product);
        assert.ok(analysis.scoring, `Missing scoring for ${query}`);
        assert.ok(typeof analysis.scoring.score === "number", `Expected numeric score for ${query}`);
        assert.ok(analysis.scoring.disclaimer.includes("not a clinically validated gut-health measurement"), "Missing required disclaimer");
        assert.ok(!/Mucosal Disruption|Elevated Mucosal Risk/i.test(analysis.scoring.verdict), "Found misleading mucosal claim");
        assert.ok(analysis.nutritionAnalysis.per100.unit === "100g" || analysis.nutritionAnalysis.per100.unit === "100ml");

        resultsSummary.push({
            query,
            name: lookup.product.product_name,
            category: analysis.scoring.categoryLabel,
            nova: analysis.novaAnalysis.shortLabel,
            score: analysis.scoring.score,
            confidence: analysis.scoring.confidence.level,
            additives: `${analysis.additiveAnalysis.totalCount} (${analysis.additiveAnalysis.flaggedCount} flagged)`
        });
    }

    console.table(resultsSummary);

    // Verify ingredient-dependent differentiation (e.g. Plain oats / Fresh fruit > Flavoured yogurt > Soda / Instant noodles)
    const byQuery = Object.fromEntries(resultsSummary.map(r => [r.query, r]));
    assert.ok(byQuery["plain oats"].score > byQuery["biscuits"].score, "Plain oats must score higher than biscuits");
    assert.ok(byQuery["fresh fruit"].score > byQuery["pepsi"].score, "Fresh fruit must score higher than Pepsi");
    assert.ok(byQuery["milk"].score > byQuery["coca-cola"].score, "Milk must score higher than Coca-Cola");
    assert.ok(byQuery["milk"].score > byQuery["flavoured yogurt"].score, "Plain milk must score higher than sugary flavoured yogurt");
    assert.ok(new Set(resultsSummary.map(r => r.score)).size >= 6, "Products must receive distinct, ingredient-dependent scores");

    console.log("=== 2. Testing Edge Cases (Missing Data, Invalid Barcodes, Incomplete Ingredients, Benign Additives) ===");

    // Edge Case A: Completely missing ingredients & missing nutrition -> MUST NOT score 90!
    const emptyProduct = productService.normalizeOFFProduct({
        code: "9999999999999",
        product_name: "Unknown Empty Product",
        ingredients_text: "",
        nutriments: {}
    });
    const emptyAnalysis = productService.analyzeProduct(emptyProduct);
    assert.strictEqual(emptyAnalysis.scoring.score, null, "Missing data must NOT receive a numeric score or 90");
    assert.strictEqual(emptyAnalysis.scoring.insufficientData, true);
    assert.strictEqual(emptyAnalysis.novaAnalysis.label, "Classification unavailable");
    assert.strictEqual(emptyAnalysis.scoring.confidence.level, "Low");
    console.log("[PASS] Missing data -> score: null, NOVA: Classification unavailable, Confidence: Low");

    // Edge Case B: Incomplete ingredient list (nutrition present, ingredients missing)
    const partialProduct = productService.normalizeOFFProduct({
        code: "8888888888888",
        product_name: "Mystery Snack Bar",
        ingredients_text: "",
        nutriments: { "energy-kcal_100g": 450, "sugars_100g": 22, "proteins_100g": 5 }
    });
    const partialAnalysis = productService.analyzeProduct(partialProduct);
    assert.ok(partialAnalysis.scoring.score < 70, "Missing ingredients must never be rewarded as favorable");
    assert.strictEqual(partialAnalysis.scoring.confidence.level, "Low");
    console.log(`[PASS] Incomplete ingredients -> score: ${partialAnalysis.scoring.score}, Confidence: ${partialAnalysis.scoring.confidence.level}`);

    // Edge Case C: Benign additives ONLY (Citric acid E330, Vitamin C E300, Pectin E440) -> 0 penalty!
    const benignAdditiveProduct = productService.normalizeOFFProduct({
        code: "MANUAL-BENIGN",
        product_name: "Homemade Fruit Preserve",
        ingredients_text: "Apples, Pectin (E440), Citric Acid (INS 330), Ascorbic Acid (E300).",
        nutriments: { "energy-kcal_100g": 65, "sugars_100g": 12, "fiber_100g": 3.2 }
    });
    const benignAnalysis = productService.analyzeProduct(benignAdditiveProduct);
    assert.strictEqual(benignAnalysis.additiveAnalysis.totalCount, 3, "Should detect 3 benign additives");
    assert.strictEqual(benignAnalysis.additiveAnalysis.flaggedCount, 0, "Benign additives must NOT be penalized");
    console.log("[PASS] Benign additives (E440, E330, E300) -> 3 detected, 0 flagged/penalized");

    // Edge Case D: "May contain" / Traces distinction
    const tracesProduct = productService.normalizeOFFProduct({
        code: "MANUAL-TRACES",
        product_name: "Roasted Fox Nuts (Makhana)",
        ingredients_text: "Fox Nuts (Makhana), Ghee, Rock Salt. May contain traces of peanuts and tree nuts.",
        nutriments: { "energy-kcal_100g": 420, "fiber_100g": 4.5, "proteins_100g": 9.0, "sugars_100g": 0.5 }
    });
    const tracesAnalysis = productService.analyzeProduct(tracesProduct);
    assert.ok(tracesAnalysis.ingredientAnalysis.allergens.detected.includes("Milk / Dairy"), "Ghee should be detected dairy");
    assert.ok(tracesAnalysis.ingredientAnalysis.allergens.potentiallyPresent.includes("Peanuts"), "May contain peanuts should be potentiallyPresent");
    console.log("[PASS] Detected vs Potentially Present allergens distinguished accurately");

    // Edge Case E: Invalid / non-existent barcode & HTTP API integration test
    await new Promise((resolve, reject) => {
        server.listen(0, "127.0.0.1", async () => {
            try {
                const port = server.address().port;
                const base = `http://127.0.0.1:${port}`;

                const health = await fetch(`${base}/api/health`).then(r => r.json());
                assert.strictEqual(health.ok, true);

                const badBarcode = await fetch(`${base}/api/product?q=0000000000000`).then(r => r.json());
                assert.strictEqual(badBarcode.status, 0);

                const apiAnalyze = await fetch(`${base}/api/analyze`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        product_name: "Test Oats",
                        ingredients_text: "100% Wholegrain Rolled Oats",
                        nutriments: { "fiber_100g": 10, "proteins_100g": 13, "sugars_100g": 1 }
                    })
                }).then(r => r.json());
                assert.strictEqual(apiAnalyze.status, 1);
                assert.ok(apiAnalyze.analysis.scoring.score >= 85);

                console.log("[PASS] Live HTTP API (/api/health, /api/product, /api/analyze, invalid barcode) verified");
                server.close(resolve);
            } catch (err) {
                server.close(() => reject(err));
            }
        });
    });

    console.log("\nALL TESTS PASSED SUCCESSFULLY.");
}

runTests().catch((err) => {
    console.error("TEST FAILED:", err);
    process.exit(1);
});
