/**
 * ============================================================================
 * GutScan Backend Module: productService.js
 * Integrates Open Food Facts API V3 (barcode), OFF Search API (text query),
 * Hugging Face Indian Food Dataset, and unified product analysis pipeline.
 * ============================================================================
 */

const fs = require("fs");
const path = require("path");
const { analyzeAdditives } = require("./additiveAnalyzer");
const { analyzeIngredients } = require("./ingredientAnalyzer");
const { analyzeNutrition } = require("./nutritionAnalyzer");
const { analyzeNova } = require("./novaAnalyzer");
const { analyzeMicrobiomeEvidence } = require("./microbiomeEvidenceAnalyzer");
const { calculateGutScore } = require("./gutScoreCalculator");

const OFF_USER_AGENT = "GutScan/2.0 (Evidence-Based Food Intelligence; +https://github.com/gutscan)";
const OFF_V3_FIELDS = [
    "code",
    "product_name",
    "product_name_en",
    "product_name_hi",
    "brands",
    "brand_owner",
    "image_front_small_url",
    "image_front_url",
    "image_url",
    "ingredients_text",
    "ingredients_text_en",
    "ingredients_text_hi",
    "ingredients",
    "nutriments",
    "additives_tags",
    "additives_original_tags",
    "nova_group",
    "nova_groups",
    "nova_groups_tags",
    "allergens_tags",
    "traces_tags",
    "categories_tags",
    "categories",
    "serving_size",
    "serving_quantity",
    "quantity",
    "countries_tags",
    "countries"
].join(",");

// Load Hugging Face Indian Food Dataset if available
let HF_PRODUCTS_CACHE = [];
try {
    const hfPath = path.join(__dirname, "..", "hf_indian_food_dataset.json");
    if (fs.existsSync(hfPath)) {
        const parsed = JSON.parse(fs.readFileSync(hfPath, "utf8"));
        if (Array.isArray(parsed.products)) {
            HF_PRODUCTS_CACHE = parsed.products;
        }
    }
} catch (err) {
    console.warn("[productService] Could not load hf_indian_food_dataset.json:", err.message);
}

/**
 * Curated offline/resilience reference catalog for Indian & global staples.
 * Note: Contains ONLY raw product metadata (ingredients, nutriments, serving size,
 * verified NOVA) — NEVER hardcoded GutScan scores! Every item is scored dynamically.
 */
const REFERENCE_CATALOG = {
    "pepsi": {
        code: "8902080104215",
        alias_barcodes: ["8902080104215", "012000001314", "4060800105318"],
        product_name: "Pepsi Carbonated Soft Drink",
        brands: "PepsiCo India",
        image_front_small_url: "https://images.openfoodfacts.org/images/products/406/080/010/5318/front_en.45.200.jpg",
        nova_group: 4,
        categories_tags: ["en:beverages", "en:carbonated-drinks", "en:sodas", "en:colas"],
        countries_tags: ["en:india"],
        serving_size: "250 ml",
        serving_quantity: 250,
        additives_tags: ["en:e150d", "en:e338"],
        ingredients_text: "Carbonated Water, Sugar, Colour (INS 150d - Caramel IV), Acidity Regulator (INS 338 - Phosphoric Acid), Caffeine, Natural Flavouring Substances.",
        nutriments: {
            "energy-kcal_100g": 43,
            "sugars_100g": 10.7,
            "added-sugars_100g": 10.7,
            "fiber_100g": 0,
            "proteins_100g": 0,
            "fat_100g": 0,
            "saturated-fat_100g": 0,
            "sodium_100g": 0.015
        }
    },
    "coca-cola": {
        code: "5449000131805",
        alias_barcodes: ["5449000131805", "5449000000996", "049000028904", "8901764012273"],
        product_name: "Coca-Cola Original Taste",
        brands: "Coca-Cola India",
        image_front_small_url: "https://images.openfoodfacts.org/images/products/544/900/000/0996/front_en.1129.200.jpg",
        nova_group: 4,
        categories_tags: ["en:beverages", "en:carbonated-drinks", "en:sodas", "en:colas"],
        countries_tags: ["en:india", "en:world"],
        serving_size: "250 ml",
        serving_quantity: 250,
        additives_tags: ["en:e150d", "en:e338"],
        ingredients_text: "Carbonated Water, Sugar, Acidity Regulator (INS 338), Colour (INS 150d), Natural Flavourings, Caffeine.",
        nutriments: {
            "energy-kcal_100g": 44,
            "sugars_100g": 10.6,
            "added-sugars_100g": 10.6,
            "fiber_100g": 0,
            "proteins_100g": 0,
            "fat_100g": 0,
            "saturated-fat_100g": 0,
            "sodium_100g": 0.01
        }
    },
    "packaged fruit juice": {
        code: "8901491101837",
        alias_barcodes: ["8901491101837", "8901764032301"],
        product_name: "Real Fruit Power Mixed Fruit Beverage",
        brands: "Dabur India",
        nova_group: 4,
        categories_tags: ["en:beverages", "en:fruit-juices", "en:nectars"],
        countries_tags: ["en:india"],
        serving_size: "200 ml",
        serving_quantity: 200,
        additives_tags: ["en:e330", "en:e300"],
        ingredients_text: "Water, Mixed Fruit Juice Concentrate (Apple, Guava, Mango, Orange), Sugar, Acidity Regulator (INS 330 - Citric Acid), Antioxidant (INS 300 - Ascorbic Acid), Permitted Natural Flavouring Substances.",
        nutriments: {
            "energy-kcal_100g": 54,
            "sugars_100g": 12.8,
            "added-sugars_100g": 7.5,
            "fiber_100g": 0.2,
            "proteins_100g": 0.1,
            "fat_100g": 0,
            "saturated-fat_100g": 0,
            "sodium_100g": 0.015
        }
    },
    "plain oats": {
        code: "8906074780512",
        alias_barcodes: ["8906074780512", "8901491502023"],
        product_name: "100% Wholegrain Rolled Oats",
        brands: "Quaker / True Elements India",
        nova_group: 1,
        categories_tags: ["en:cereals-and-potatoes", "en:cereals-and-their-products", "en:rolled-oats", "en:oats"],
        countries_tags: ["en:india"],
        serving_size: "40 g",
        serving_quantity: 40,
        additives_tags: [],
        ingredients_text: "100% Wholegrain Rolled Oats.",
        nutriments: {
            "energy-kcal_100g": 374,
            "sugars_100g": 1.1,
            "added-sugars_100g": 0,
            "fiber_100g": 10.1,
            "proteins_100g": 13.5,
            "fat_100g": 7.2,
            "saturated-fat_100g": 1.3,
            "sodium_100g": 0.005
        }
    },
    "milk": {
        code: "8901262010016",
        alias_barcodes: ["8901262010016", "8901262150118"],
        product_name: "Amul Taaza Toned Milk",
        brands: "Amul (GCMMF India)",
        nova_group: 1,
        categories_tags: ["en:dairies", "en:milks", "en:toned-milk"],
        countries_tags: ["en:india"],
        serving_size: "200 ml",
        serving_quantity: 200,
        additives_tags: [],
        allergens_tags: ["en:milk"],
        ingredients_text: "Pasteurized Toned Milk (Milk Solids).",
        nutriments: {
            "energy-kcal_100g": 58,
            "sugars_100g": 4.8,
            "added-sugars_100g": 0,
            "fiber_100g": 0,
            "proteins_100g": 3.0,
            "fat_100g": 3.0,
            "saturated-fat_100g": 2.0,
            "sodium_100g": 0.045
        }
    },
    "flavoured yogurt": {
        code: "8908006093098",
        alias_barcodes: ["8908006093098"],
        product_name: "Flavoured Strawberry Yogurt",
        brands: "Epigamia India",
        nova_group: 4,
        categories_tags: ["en:dairies", "en:fermented-foods", "en:yogurts", "en:flavoured-yogurts"],
        countries_tags: ["en:india"],
        serving_size: "90 g",
        serving_quantity: 90,
        additives_tags: ["en:e440"],
        allergens_tags: ["en:milk"],
        ingredients_text: "Pasteurized Toned Milk, Strawberry Preparation (Strawberries, Sugar, Thickener INS 440 - Pectin, Natural Flavouring), Milk Solids, Active Live Lactic Cultures (Lactobacillus bulgaricus, Streptococcus thermophilus).",
        nutriments: {
            "energy-kcal_100g": 98,
            "sugars_100g": 12.5,
            "added-sugars_100g": 8.0,
            "fiber_100g": 0.4,
            "proteins_100g": 5.8,
            "fat_100g": 2.6,
            "saturated-fat_100g": 1.7,
            "sodium_100g": 0.055
        }
    },
    "potato chips": {
        code: "8901491101554",
        alias_barcodes: ["8901491101554", "8901491101516"],
        product_name: "Lay's Classic Salted Potato Chips",
        brands: "PepsiCo India",
        nova_group: 3,
        categories_tags: ["en:snacks", "en:salty-snacks", "en:chips-and-fries", "en:potato-chips"],
        countries_tags: ["en:india"],
        serving_size: "28 g",
        serving_quantity: 28,
        additives_tags: [],
        ingredients_text: "Potato (64%), Edible Vegetable Oil (Palmolein), Iodized Salt.",
        nutriments: {
            "energy-kcal_100g": 544,
            "sugars_100g": 0.5,
            "added-sugars_100g": 0,
            "fiber_100g": 4.2,
            "proteins_100g": 6.8,
            "fat_100g": 34.0,
            "saturated-fat_100g": 14.5,
            "sodium_100g": 0.61
        }
    },
    "biscuits": {
        code: "8901063010123",
        alias_barcodes: ["8901063010123", "8901719119217"],
        product_name: "Good Day Butter Cookies / Biscuits",
        brands: "Britannia India",
        nova_group: 4,
        categories_tags: ["en:snacks", "en:sweet-snacks", "en:biscuits-and-cakes", "en:biscuits"],
        countries_tags: ["en:india"],
        serving_size: "30 g",
        serving_quantity: 30,
        additives_tags: ["en:e322", "en:e471", "en:e500", "en:e503"],
        allergens_tags: ["en:gluten", "en:milk", "en:soybeans"],
        ingredients_text: "Refined Wheat Flour (Maida), Sugar, Edible Vegetable Oil (Palm Oil), Butter, Milk Solids, Invert Sugar Syrup, Raising Agents (INS 500(ii), INS 503(ii)), Emulsifiers (INS 322 - Soy Lecithin, INS 471), Iodized Salt, Nature-Identical Flavouring Substances.",
        nutriments: {
            "energy-kcal_100g": 495,
            "sugars_100g": 23.0,
            "added-sugars_100g": 21.5,
            "fiber_100g": 1.8,
            "proteins_100g": 6.5,
            "fat_100g": 22.0,
            "saturated-fat_100g": 11.2,
            "sodium_100g": 0.34
        }
    },
    "instant noodles": {
        code: "8901058023800",
        alias_barcodes: ["8901058023800", "8901058852787", "8901058852309"],
        product_name: "Maggi 2-Minute Masala Instant Noodles",
        brands: "Nestlé India",
        image_front_small_url: "https://images.openfoodfacts.org/images/products/890/105/885/2787/front_en.48.200.jpg",
        nova_group: 4,
        categories_tags: ["en:instant-noodles", "en:noodles", "en:meals"],
        countries_tags: ["en:india"],
        serving_size: "70 g",
        serving_quantity: 70,
        additives_tags: ["en:e412", "en:e501", "en:e635"],
        allergens_tags: ["en:gluten"],
        ingredients_text: "Refined Wheat Flour (Maida), Palm Oil, Iodized Salt, Wheat Gluten, Thickeners (INS 412 - Guar Gum), Humectant (INS 451), Acidity Regulator (INS 501(i)), Tastemaker: Mixed Spices, Sugar, Noodle Powder, Flavour Enhancer (INS 635), Acidity Regulator (INS 330).",
        nutriments: {
            "energy-kcal_100g": 405,
            "sugars_100g": 2.1,
            "added-sugars_100g": 1.5,
            "fiber_100g": 2.4,
            "proteins_100g": 8.0,
            "fat_100g": 15.7,
            "saturated-fat_100g": 8.2,
            "sodium_100g": 1.15
        }
    },
    "fresh fruit": {
        code: "FRESH-APPLE-001",
        alias_barcodes: ["FRESH-APPLE-001"],
        product_name: "Fresh Whole Apple (Shimla / Kinnaur)",
        brands: "Fresh Whole Produce",
        nova_group: 1,
        categories_tags: ["en:plant-based-foods", "en:fruits", "en:fresh-fruits", "en:apples"],
        countries_tags: ["en:india"],
        serving_size: "150 g",
        serving_quantity: 150,
        additives_tags: [],
        ingredients_text: "Fresh Whole Apple (100%).",
        nutriments: {
            "energy-kcal_100g": 52,
            "sugars_100g": 10.4,
            "added-sugars_100g": 0,
            "fiber_100g": 2.4,
            "proteins_100g": 0.3,
            "fat_100g": 0.2,
            "saturated-fat_100g": 0,
            "sodium_100g": 0.001
        }
    },
    "honey": {
        code: "8901207026348",
        alias_barcodes: ["8901207026348", "8901207016028"],
        product_name: "Dabur 100% Pure Honey",
        brands: "Dabur India",
        nova_group: 1,
        categories_tags: ["en:sweeteners", "en:honeys"],
        countries_tags: ["en:india"],
        serving_size: "20 g",
        serving_quantity: 20,
        additives_tags: [],
        ingredients_text: "Pure Honey (100%).",
        nutriments: {
            "energy-kcal_100g": 320,
            "sugars_100g": 80.0,
            "added-sugars_100g": 0,
            "fiber_100g": 0,
            "proteins_100g": 0.3,
            "fat_100g": 0,
            "saturated-fat_100g": 0,
            "sodium_100g": 0.004
        }
    },
    "chocolate": {
        code: "7622201432003",
        alias_barcodes: ["7622201432003", "8901233018412", "8901262040020"],
        product_name: "Cadbury Dairy Milk Chocolate",
        brands: "Mondelez India",
        nova_group: 4,
        categories_tags: ["en:snacks", "en:sweet-snacks", "en:chocolates", "en:milk-chocolates"],
        countries_tags: ["en:india"],
        serving_size: "25 g",
        serving_quantity: 25,
        additives_tags: ["en:e442", "en:e476"],
        allergens_tags: ["en:milk", "en:soybeans"],
        ingredients_text: "Sugar, Milk Solids (23%), Cocoa Butter, Cocoa Solids, Emulsifiers (INS 442, INS 476), Flavours (Natural, Nature-Identical and Artificial Vanilla Flavouring Substances).",
        nutriments: {
            "energy-kcal_100g": 532,
            "sugars_100g": 57.0,
            "added-sugars_100g": 45.0,
            "fiber_100g": 2.1,
            "proteins_100g": 7.6,
            "fat_100g": 30.2,
            "saturated-fat_100g": 18.8,
            "sodium_100g": 0.12
        }
    },
    "peanut butter": {
        code: "8906090260015",
        alias_barcodes: ["8906090260015"],
        product_name: "Natural Unsweetened Peanut Butter",
        brands: "Pintola India",
        nova_group: 1,
        categories_tags: ["en:spreads", "en:nut-butters", "en:peanut-butters"],
        countries_tags: ["en:india"],
        serving_size: "32 g",
        serving_quantity: 32,
        additives_tags: [],
        allergens_tags: ["en:peanuts"],
        ingredients_text: "100% Roasted Peanuts.",
        nutriments: {
            "energy-kcal_100g": 620,
            "sugars_100g": 4.0,
            "added-sugars_100g": 0,
            "fiber_100g": 8.0,
            "proteins_100g": 30.0,
            "fat_100g": 50.0,
            "saturated-fat_100g": 8.0,
            "sodium_100g": 0.01
        }
    },
    "bread": {
        code: "8901063091009",
        alias_barcodes: ["8901063091009"],
        product_name: "100% Whole Wheat Bread",
        brands: "Britannia India",
        nova_group: 4,
        categories_tags: ["en:cereals-and-potatoes", "en:breads", "en:wholemeal-breads"],
        countries_tags: ["en:india"],
        serving_size: "50 g",
        serving_quantity: 50,
        additives_tags: ["en:e282", "en:e471"],
        allergens_tags: ["en:gluten"],
        ingredients_text: "Whole Wheat Flour (Atta), Water, Sugar, Yeast, Iodized Salt, Edible Vegetable Oil, Preservative (INS 282), Emulsifier (INS 471), Flour Treatment Agent (INS 300).",
        nutriments: {
            "energy-kcal_100g": 248,
            "sugars_100g": 4.2,
            "added-sugars_100g": 3.0,
            "fiber_100g": 5.5,
            "proteins_100g": 8.5,
            "fat_100g": 2.6,
            "saturated-fat_100g": 0.8,
            "sodium_100g": 0.45
        }
    }
};

function normalizeOFFProduct(raw, fallbackCode = "") {
    if (!raw) return null;
    const code = raw.code || fallbackCode || "";
    const name = raw.product_name || raw.product_name_en || raw.product_name_hi || raw.title || "Packaged Food Product";
    const brandRaw = Array.isArray(raw.brands) ? raw.brands.join(", ") : (raw.brands || raw.brand || raw.brand_owner || "Brand Not Specified");
    const brand = String(brandRaw);
    const img = raw.image_front_small_url || raw.image_front_url || raw.image_url || raw.image_small_url || "";
    const ingredients = raw.ingredients_text || raw.ingredients_text_en || raw.ingredients_text_hi || "";

    // IMPORTANT: Do NOT default missing NOVA to 4! Preserve null if unavailable.
    let nova = null;
    if (raw.nova_group !== undefined && raw.nova_group !== null && raw.nova_group !== "") {
        const parsed = parseInt(raw.nova_group, 10);
        if (parsed >= 1 && parsed <= 4) nova = parsed;
    } else if (raw.nova_groups) {
        const parsed = parseInt(raw.nova_groups, 10);
        if (parsed >= 1 && parsed <= 4) nova = parsed;
    }

    let categories = [];
    if (Array.isArray(raw.categories_tags) && raw.categories_tags.length > 0) {
        categories = raw.categories_tags;
    } else if (typeof raw.categories === "string" && raw.categories.length > 0 && raw.categories !== "null") {
        categories = raw.categories.split(",").map(c => c.trim()).filter(Boolean);
    }

    let additives = [];
    if (Array.isArray(raw.additives_tags)) additives = raw.additives_tags;
    else if (Array.isArray(raw.additives_original_tags)) additives = raw.additives_original_tags;

    return {
        code,
        product_name: name,
        brands: brand,
        image_url: img,
        image_front_small_url: img,
        ingredients_text: ingredients,
        ingredients: Array.isArray(raw.ingredients) ? raw.ingredients : [],
        nutriments: raw.nutriments || {},
        nova_group: nova,
        nova_groups_tags: Array.isArray(raw.nova_groups_tags) ? raw.nova_groups_tags : [],
        allergens_tags: Array.isArray(raw.allergens_tags) ? raw.allergens_tags : [],
        traces_tags: Array.isArray(raw.traces_tags) ? raw.traces_tags : [],
        categories_tags: categories,
        serving_size: raw.serving_size || null,
        serving_quantity: raw.serving_quantity || null,
        quantity: raw.quantity || null,
        countries_tags: Array.isArray(raw.countries_tags) ? raw.countries_tags : []
    };
}

/**
 * Run the full modular analysis pipeline on any normalized product.
 */
function analyzeProduct(product) {
    const ingredientAnalysis = analyzeIngredients(product);
    const additiveAnalysis = analyzeAdditives(product.additives_tags || [], ingredientAnalysis.rawText);
    const nutritionAnalysis = analyzeNutrition(product);
    const novaAnalysis = analyzeNova(product, ingredientAnalysis, additiveAnalysis);
    const scoring = calculateGutScore({
        product,
        ingredientAnalysis,
        additiveAnalysis,
        nutritionAnalysis,
        novaAnalysis
    });
    const microbiomeEvidence = analyzeMicrobiomeEvidence({
        ingredientAnalysis,
        additiveAnalysis,
        nutritionAnalysis,
        novaAnalysis,
        category: scoring.category
    });

    return {
        product,
        ingredientAnalysis,
        additiveAnalysis,
        nutritionAnalysis,
        novaAnalysis,
        microbiomeEvidence,
        scoring
    };
}

async function fetchWithTimeout(url, timeoutMs = 6000) {
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);
    try {
        const resp = await fetch(url, {
            signal: controller.signal,
            headers: {
                "Accept": "application/json",
                "User-Agent": OFF_USER_AGENT
            }
        });
        return resp;
    } finally {
        clearTimeout(timer);
    }
}

/**
 * Fetch product by barcode using Open Food Facts API V3 (Global + India),
 * with fallback to Hugging Face dataset and reference catalog.
 */
async function fetchProductByBarcode(barcode) {
    const cleanCode = String(barcode || "").trim();
    if (!cleanCode) return { status: 0, product: null };

    // 1. Open Food Facts API V3 (World & India) + V2 fallback
    const v3Endpoints = [
        `https://world.openfoodfacts.org/api/v3/product/${encodeURIComponent(cleanCode)}.json?fields=${OFF_V3_FIELDS}`,
        `https://in.openfoodfacts.org/api/v3/product/${encodeURIComponent(cleanCode)}.json?fields=${OFF_V3_FIELDS}`,
        `https://world.openfoodfacts.org/api/v2/product/${encodeURIComponent(cleanCode)}.json?fields=${OFF_V3_FIELDS}`
    ];

    for (const url of v3Endpoints) {
        try {
            const resp = await fetchWithTimeout(url, 6000);
            if (resp.ok) {
                const data = await resp.json();
                // OFF v3 returns status: "success" (or "success_with_warnings") and product object
                if (data && (data.status === "success" || data.status === "success_with_warnings" || data.status === 1) && data.product) {
                    const p = data.product;
                    if (p.product_name || p.product_name_en || p.ingredients_text) {
                        return { status: 1, source: "openfoodfacts_v3", product: normalizeOFFProduct(p, cleanCode) };
                    }
                }
            }
        } catch (err) {
            console.warn(`[productService] OFF v3 fetch notice (${url}):`, err.message);
        }
    }

    // 2. Fallback to reference catalog (exact barcode or alias)
    for (const item of Object.values(REFERENCE_CATALOG)) {
        if (item.code === cleanCode || (item.alias_barcodes && item.alias_barcodes.includes(cleanCode))) {
            return { status: 1, source: "reference_catalog", product: normalizeOFFProduct(item, cleanCode) };
        }
    }

    // 3. Fallback to Hugging Face Indian Food Dataset
    const hfHit = HF_PRODUCTS_CACHE.find(p => String(p.code) === cleanCode);
    if (hfHit) {
        return {
            status: 1,
            source: "hf_indian_dataset",
            product: normalizeOFFProduct({
                code: hfHit.code,
                product_name: hfHit.name,
                brands: hfHit.brands,
                nova_group: hfHit.nova_group,
                categories: hfHit.categories,
                additives_tags: hfHit.additives_tags || [],
                ingredients_text: hfHit.ingredients_text || ""
            }, cleanCode)
        };
    }

    return { status: 0, product: null };
}

/**
 * Fetch product by text query (e.g. "pepsi", "plain oats", "biscuits") or barcode.
 */
async function fetchProductByQuery(query) {
    const cleanQuery = String(query || "").trim();
    if (!cleanQuery) return { status: 0, product: null };

    if (/^\d{6,14}$/.test(cleanQuery)) {
        return fetchProductByBarcode(cleanQuery);
    }

    const lower = cleanQuery.toLowerCase();

    // 1. Live OFF Search API
    try {
        const searchUrl = `https://search.openfoodfacts.org/search?q=${encodeURIComponent(cleanQuery)}&page_size=10`;
        const resp = await fetchWithTimeout(searchUrl, 5500);
        if (resp.ok) {
            const data = await resp.json();
            if (data && Array.isArray(data.hits) && data.hits.length > 0) {
                const tokens = lower.split(/\s+/).filter(Boolean);
                const scoredHits = data.hits
                    .map(h => {
                        const nameL = String(h.product_name || h.product_name_en || "").toLowerCase();
                        const brandRaw = Array.isArray(h.brands) ? h.brands.join(" ") : (h.brands || "");
                        const brandL = String(brandRaw).toLowerCase();
                        const full = `${nameL} ${brandL}`;
                        if (!tokens.every(t => full.includes(t))) return null;
                        if (!(h.ingredients_text || h.ingredients_text_en)) return null;
                        let rank = 0;
                        if (nameL === lower) rank += 50;
                        else if (nameL.startsWith(lower)) rank += 25;
                        if (h.nutriments && Object.keys(h.nutriments).length > 0) rank += 15;
                        // Penalize compound mismatches like "milk chocolate" when searching "milk"
                        if (lower === "milk" && /\b(chocolate|candy|bar|biscuit|cookie|tea|coffee)\b/i.test(nameL)) rank -= 60;
                        if (lower === "fresh fruit" && !/\b(apple|banana|mango|orange|pear|grape|berry|fruit)\b/i.test((h.categories_tags || []).join(" "))) rank -= 40;
                        rank -= Math.min(20, Math.max(0, nameL.length - lower.length) * 0.3);
                        return { hit: h, rank };
                    })
                    .filter(Boolean)
                    .sort((a, b) => b.rank - a.rank);

                if (scoredHits.length > 0 && scoredHits[0].rank > 0) {
                    return { status: 1, source: "openfoodfacts_search", product: normalizeOFFProduct(scoredHits[0].hit, scoredHits[0].hit.code) };
                }
            }
        }
    } catch (err) {
        console.warn("[productService] OFF search notice:", err.message);
    }

    // 2. Reference catalog match (handles singular/plural like chocolates -> chocolate)
    const singularLower = lower.endsWith("s") ? lower.slice(0, -1) : lower;
    if (REFERENCE_CATALOG[lower]) {
        return { status: 1, source: "reference_catalog", product: normalizeOFFProduct(REFERENCE_CATALOG[lower]) };
    }
    if (REFERENCE_CATALOG[singularLower]) {
        return { status: 1, source: "reference_catalog", product: normalizeOFFProduct(REFERENCE_CATALOG[singularLower]) };
    }
    for (const [key, item] of Object.entries(REFERENCE_CATALOG)) {
        const nameLower = (item.product_name || "").toLowerCase();
        if (nameLower.includes(lower) || nameLower.includes(singularLower) || lower.includes(key)) {
            return { status: 1, source: "reference_catalog", product: normalizeOFFProduct(item) };
        }
    }

    // 3. Secondary live OFF cgi/search.pl fallback (covers products missing from Elasticsearch index)
    try {
        const cgiUrl = `https://world.openfoodfacts.org/cgi/search.pl?search_terms=${encodeURIComponent(cleanQuery)}&search_simple=1&action=process&json=1&page_size=8&fields=${OFF_V3_FIELDS}`;
        const cgiResp = await fetchWithTimeout(cgiUrl, 5500);
        if (cgiResp.ok) {
            const cgiData = await cgiResp.json();
            if (cgiData && Array.isArray(cgiData.products) && cgiData.products.length > 0) {
                const best = cgiData.products.find(p => p.ingredients_text || p.ingredients_text_en) || cgiData.products[0];
                if (best && (best.product_name || best.product_name_en)) {
                    return { status: 1, source: "openfoodfacts_cgi_search", product: normalizeOFFProduct(best, best.code) };
                }
            }
        }
    } catch (err) {
        console.warn("[productService] OFF cgi search notice:", err.message);
    }

    // 3. Hugging Face Indian Food Dataset name search
    const hfHit = HF_PRODUCTS_CACHE.find(p => (p.name || "").toLowerCase().includes(lower));
    if (hfHit) {
        return {
            status: 1,
            source: "hf_indian_dataset",
            product: normalizeOFFProduct({
                code: hfHit.code,
                product_name: hfHit.name,
                brands: hfHit.brands,
                nova_group: hfHit.nova_group,
                categories: hfHit.categories,
                additives_tags: hfHit.additives_tags || [],
                ingredients_text: hfHit.ingredients_text || ""
            })
        };
    }

    return { status: 0, product: null };
}

/**
 * Search Indian alternatives in a category and score each dynamically.
 */
async function searchIndianAlternatives(categoryTag, currentScore = 50) {
    if (!categoryTag) return [];
    const cleanCategory = categoryTag.replace(/^en:/, "");
    const url = `https://world.openfoodfacts.net/api/v2/search?categories_tags_en=${encodeURIComponent(cleanCategory)}&countries_tags_en=india&nova_groups=1,2,3&sort_by=unique_scans_n&page_size=15&fields=${OFF_V3_FIELDS}`;

    try {
        const resp = await fetchWithTimeout(url, 4500);
        if (resp.ok) {
            const data = await resp.json();
            if (data && Array.isArray(data.products)) {
                const scored = [];
                for (const raw of data.products) {
                    const norm = normalizeOFFProduct(raw, raw.code);
                    if (!norm.ingredients_text) continue;
                    const analysis = analyzeProduct(norm);
                    if (analysis.scoring.score !== null && analysis.scoring.score > currentScore) {
                        scored.push({
                            product: norm,
                            score: analysis.scoring.score,
                            delta: analysis.scoring.score - currentScore,
                            novaGroup: analysis.novaAnalysis.novaGroup,
                            reason: `${analysis.novaAnalysis.shortLabel} • ${analysis.additiveAnalysis.flaggedCount} flagged additive(s)`
                        });
                    }
                }
                scored.sort((a, b) => b.score - a.score);
                return scored.slice(0, 3);
            }
        }
    } catch (err) {
        console.warn("[productService] Swaps search notice:", err.message);
    }
    return [];
}

module.exports = {
    REFERENCE_CATALOG,
    normalizeOFFProduct,
    analyzeProduct,
    fetchProductByBarcode,
    fetchProductByQuery,
    searchIndianAlternatives
};
