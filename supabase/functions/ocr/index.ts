// Supabase Edge Function: Google Cloud Vision OCR Proxy
// Follows Deno HTTP serve API standard
import { serve } from "https://deno.land/std@0.168.0/http/server.ts";

const ALLOWED_ORIGIN = Deno.env.get("ALLOWED_ORIGIN") || "*";

const corsHeaders = {
  "Access-Control-Allow-Origin": ALLOWED_ORIGIN,
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

serve(async (req: Request) => {
  // Handle CORS preflight
  if (req.method === "OPTIONS") {
    return new Response("ok", { headers: corsHeaders });
  }

  if (req.method !== "POST") {
    return new Response(JSON.stringify({ error: "Method not allowed. Use POST." }), {
      status: 405,
      headers: { ...corsHeaders, "Content-Type": "application/json" },
    });
  }

  try {
    // 1. Verify API Key in environment
    const visionApiKey = Deno.env.get("VISION_API_KEY");
    if (!visionApiKey) {
      console.error("[Vision Proxy Error] VISION_API_KEY secret is not set in Supabase.");
      return new Response(
        JSON.stringify({ error: "Vision OCR service is not configured on server." }),
        { status: 500, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    // 2. Reject payloads exceeding ~7 MB (7 * 1024 * 1024 bytes)
    const contentLength = req.headers.get("content-length");
    if (contentLength && parseInt(contentLength, 10) > 7 * 1024 * 1024) {
      return new Response(
        JSON.stringify({ error: "Payload exceeds 7MB size limit." }),
        { status: 413, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    // 3. Parse JSON body
    let body: any;
    try {
      body = await req.json();
    } catch {
      return new Response(
        JSON.stringify({ error: "Invalid JSON body." }),
        { status: 400, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    const { imageBase64, languageHints } = body || {};

    if (!imageBase64 || typeof imageBase64 !== "string") {
      return new Response(
        JSON.stringify({ error: "Missing or invalid 'imageBase64' field in request body." }),
        { status: 400, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    // Clean base64 string if data URL prefix was included
    const cleanBase64 = imageBase64.includes(",") ? imageBase64.split(",")[1] : imageBase64;

    // 4. Forward request to Google Cloud Vision API
    const visionUrl = `https://vision.googleapis.com/v1/images:annotate?key=${encodeURIComponent(visionApiKey)}`;
    const visionPayload = {
      requests: [
        {
          image: { content: cleanBase64 },
          features: [{ type: "DOCUMENT_TEXT_DETECTION" }],
          imageContext: {
            languageHints: Array.isArray(languageHints) && languageHints.length > 0 
              ? languageHints 
              : ["en", "hi"],
          },
        },
      ],
    };

    const googleRes = await fetch(visionUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(visionPayload),
    });

    if (!googleRes.ok) {
      console.error(`[Vision Proxy Error] Upstream Google Vision returned status ${googleRes.status}`);
      // Return safe, sanitized message - never leak raw Google project or credential details
      return new Response(
        JSON.stringify({ error: "Google Cloud Vision API failed to process image." }),
        { status: 502, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    const data = await googleRes.json();
    const firstResponse = data?.responses?.[0];

    if (!firstResponse) {
      return new Response(
        JSON.stringify({ error: "No response received from Vision API." }),
        { status: 502, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    if (firstResponse.error) {
      console.error("[Vision Proxy Error] Vision response error:", firstResponse.error.code);
      return new Response(
        JSON.stringify({ error: "Vision API reported an error with this image." }),
        { status: 422, headers: { ...corsHeaders, "Content-Type": "application/json" } }
      );
    }

    // 5. Extract text safely (prefer fullTextAnnotation for DOCUMENT_TEXT_DETECTION)
    const extractedText =
      firstResponse.fullTextAnnotation?.text ||
      firstResponse.textAnnotations?.[0]?.description ||
      "";

    return new Response(
      JSON.stringify({ text: extractedText }),
      { status: 200, headers: { ...corsHeaders, "Content-Type": "application/json" } }
    );

  } catch (err) {
    console.error("[Vision Proxy Internal Error]:", err);
    return new Response(
      JSON.stringify({ error: "Internal server error processing OCR request." }),
      { status: 500, headers: { ...corsHeaders, "Content-Type": "application/json" } }
    );
  }
});
