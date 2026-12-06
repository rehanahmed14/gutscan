/**
 * ============================================================================
 * GutScan Backend Module: ingredientAnalyzer.js
 * Universal ingredient parser & classifier with Indian regional ingredient
 * support, allergen detection, and detected/potentially-present/unknown split.
 * ============================================================================
 */

const SUGAR_PATTERNS = [
    { name: "Sugar / Sucrose", regex: /\b(sugar|cane sugar|sucrose|refined sugar|invert sugar|brown sugar|icing sugar|castor sugar|cheeni)\b/i },
    { name: "Jaggery / Gur", regex: /\b(jaggery|gur|gud|cane jaggery|palm jaggery)\b/i },
    { name: "High-Fructose Corn Syrup / Liquid Glucose", regex: /\b(high[- ]fructose corn syrup|hfcs|corn syrup|glucose[- ]fructose syrup|liquid glucose|glucose syrup|maltose syrup)\b/i },
    { name: "Dextrose / Glucose / Fructose", regex: /\b(dextrose|fructose|glucose|maltodextrin|maltose)\b/i },
    { name: "Honey / Agave / Concentrate", regex: /\b(honey|agave|date syrup|fruit juice concentrate|apple juice concentrate|grape juice concentrate)\b/i },
    { name: "Artificial Sweetener", regex: /\b(sucralose|aspartame|acesulfame|saccharin|neotame|advantame|ins\s*95[0-5]|e95[0-5])\b/i },
    { name: "Sugar Alcohol / Stevia", regex: /\b(stevia|steviol|erythritol|sorbitol|xylitol|maltitol|ins\s*960|e960)\b/i }
];

const PRESERVATIVE_PATTERNS = [
    { name: "Sodium Benzoate (E211)", regex: /\b(sodium benzoate|ins\s*211|e211|preservative\s*\(211\))\b/i },
    { name: "Potassium Sorbate (E202)", regex: /\b(potassium sorbate|sorbic acid|ins\s*202|e202|ins\s*200|e200)\b/i },
    { name: "Calcium Propionate (E282)", regex: /\b(calcium propionate|sodium propionate|propionic acid|ins\s*282|e282|e281)\b/i },
    { name: "Sulphites / Metabisulphite", regex: /\b(sodium metabisulphite|potassium metabisulphite|sulphur dioxide|sulfites|sulphites|ins\s*22[0-8]|e22[0-8])\b/i },
    { name: "Nitrite / Nitrate", regex: /\b(sodium nitrite|sodium nitrate|ins\s*25[0-1]|e25[0-1])\b/i },
    { name: "TBHQ / BHA / BHT", regex: /\b(tbhq|bha|bht|tertiary butylhydroquinone|ins\s*319|ins\s*320|ins\s*321|e319|e320|e321)\b/i },
    { name: "Unspecified Class II Preservative", regex: /\b(class\s*ii\s*preservative|permitted\s*preservatives?)\b/i }
];

const WHOLE_GRAIN_FIBER_PATTERNS = [
    { name: "Whole Wheat / Atta", regex: /\b(whole\s*wheat|whole\s*wheat\s*flour|chakki\s*atta|whole\s*atta|wheat\s*atta|whole\s*grain\s*wheat)\b/i },
    { name: "Oats (Whole / Rolled / Steel-Cut)", regex: /\b(rolled\s*oats|whole\s*oats|steel[- ]cut\s*oats|oatmeal|100%\s*oats|oats)\b/i },
    { name: "Millets (Ragi / Jowar / Bajra)", regex: /\b(ragi|finger\s*millet|jowar|sorghum|bajra|pearl\s*millet|foxtail\s*millet|kodo\s*millet|little\s*millet|barnyard\s*millet|millets?)\b/i },
    { name: "Brown Rice / Quinoa / Barley / Flattened Rice (Poha)", regex: /\b(brown\s*rice|red\s*rice|black\s*rice|quinoa|barley|jau|buckwheat|kuttu|amaranth|rajgira|poha|flattened\s*rice)\b/i },
    { name: "Prebiotic / Soluble Fibre", regex: /\b(inulin|chicory\s*root|fructooligosaccharides|fos|psyllium|isabgol|oat\s*bran|wheat\s*bran|resistant\s*starch|pectin|guar\s*gum|dietary\s*fib(?:er|re))\b/i },
    { name: "Seeds & Nuts", regex: /\b(flax\s*seed|flaxseed|alsi|chia\s*seed|pumpkin\s*seed|sunflower\s*seed|sesame|til|almond|badam|walnut|akhrot|peanut|groundnut|moongphali|makhana|fox\s*nut)\b/i }
];

const PLANT_INGREDIENT_PATTERNS = [
    /\b(apple|banana|mango|aam|orange|grape|berry|berries|strawberry|blueberry|pomegranate|anaar|papaya|guava|amrood|pineapple|coconut|nariyal|tomato|tamatar|potato|aloo|onion|pyaz|garlic|lehsun|ginger|adrak|spinach|palak|carrot|gajar|peas|matar|lentil|dal|chana|chickpea|besan|moong|urad|toor|masoor|rajma|soybean|soya)\b/i,
    /\b(turmeric|haldi|cumin|jeera|coriander|dhania|cardamom|elaichi|cinnamon|dalchini|black\s*pepper|kali\s*mirch|clove|laung|fenugreek|methi|asafoetida|hing|fennel|saunf|mustard|rai|curry\s*leaves|mint|pudina|tulsi|tamarind|imli|amchur|green\s*tea|tea\s*leaves|cocoa)\b/i
];

const FERMENTED_PROBIOTIC_PATTERNS = [
    /\b(live\s*(?:active\s*)?cultures?|probiotic|active\s*lactic|lactobacillus|bifidobacterium|streptococcus\s*thermophilus|curd|dahi|yogurt|yoghurt|kefir|buttermilk|chaas|lassi|kombucha|kimchi|sauerkraut|fermented)\b/i
];

const REFINED_FLOUR_OIL_PATTERNS = [
    { name: "Refined Wheat Flour (Maida)", regex: /\b(maida|refined\s*wheat\s*flour|enriched\s*flour|bleached\s*flour)\b/i },
    { name: "Palm / Palmolein / Hydrogenated Oil", regex: /\b(palm\s*oil|palmolein|palm\s*kernel\s*oil|hydrogenated\s*vegetable\s*oil|vanaspati|partially\s*hydrogenated)\b/i }
];

const ALLERGEN_RULES = [
    { name: "Milk / Dairy", tag: "en:milk", regex: /\b(milk|milk\s*solids|skimmed\s*milk|toned\s*milk|whey|casein|butter|ghee|cream|cheese|paneer|lactose|yogurt|yoghurt|curd|dahi)\b/i },
    { name: "Wheat / Gluten", tag: "en:gluten", regex: /\b(wheat|atta|maida|gluten|barley|rye|suji|semolina|rava|spelt)\b/i },
    { name: "Soy", tag: "en:soybeans", regex: /\b(soy|soya|soybean|soy\s*lecithin|soya\s*lecithin|tofu|edamame)\b/i },
    { name: "Peanuts", tag: "en:peanuts", regex: /\b(peanut|peanuts|groundnut|groundnuts|moongphali)\b/i },
    { name: "Tree Nuts", tag: "en:nuts", regex: /\b(almond|almonds|cashew|cashews|kaju|walnut|walnuts|hazelnut|hazelnuts|pistachio|pista|pecan|macadamia|brazil\s*nut)\b/i },
    { name: "Sesame", tag: "en:sesame-seeds", regex: /\b(sesame|til|tahini)\b/i },
    { name: "Mustard", tag: "en:mustard", regex: /\b(mustard|rai|sarson)\b/i },
    { name: "Egg", tag: "en:eggs", regex: /\b(egg|eggs|egg\s*powder|albumin|ovalbumin)\b/i },
    { name: "Fish / Crustaceans", tag: "en:fish", regex: /\b(fish|shrimp|prawn|crab|lobster|anchovy|shellfish)\b/i },
    { name: "Sulphites", tag: "en:sulphur-dioxide-and-sulphites", regex: /\b(sulphite|sulfite|metabisulphite|metabisulfite|e220|e221|e223|e224)\b/i }
];

const VAGUE_UNKNOWN_PATTERNS = [
    /\b(permitted\s*(?:natural|synthetic)?\s*colou?rs?)\b/i,
    /\b(nature[- ]identical\s*flavour(?:ing)?(?:\s*substances?)?)\b/i,
    /\b(artificial\s*flavour(?:ing)?(?:\s*substances?)?)\b/i,
    /\b(flavouring\s*substances?|added\s*flavou?rs?)\b/i,
    /\b(spices?\s*(?:&|and)\s*condiments?)\b/i,
    /\b(proprietary\s*blend|other\s*ingredients|seasoning\s*mix)\b/i,
    /\b(vegetable\s*oil(?:s)?(?!\s*\())\b/i
];

/**
 * Split ingredient text respecting parentheses and brackets.
 */
function splitIngredients(text) {
    if (!text || typeof text !== "string") return [];
    const tokens = [];
    let current = "";
    let depth = 0;

    for (let i = 0; i < text.length; i++) {
        const ch = text[i];
        if (ch === "(" || ch === "[") depth++;
        else if ((ch === ")" || ch === "]") && depth > 0) depth--;

        if ((ch === "," || ch === ";") && depth === 0) {
            const trimmed = current.trim();
            if (trimmed) tokens.push(trimmed);
            current = "";
        } else {
            current += ch;
        }
    }
    const last = current.trim();
    if (last) tokens.push(last);
    return tokens;
}

/**
 * Separate main ingredients vs "may contain / traces" clause.
 */
function separateMainAndTraces(rawText) {
    if (!rawText || typeof rawText !== "string") {
        return { mainText: "", tracesText: "" };
    }
    const traceMatch = rawText.match(/\b(may\s*contain|traces\s*of|allergen\s*advice\s*:\s*may\s*contain|manufactured\s*in\s*a\s*facility)\b[\s\S]*/i);
    if (!traceMatch) {
        return { mainText: rawText, tracesText: "" };
    }
    const idx = traceMatch.index;
    return {
        mainText: rawText.slice(0, idx).trim(),
        tracesText: rawText.slice(idx).trim()
    };
}

function normalizeTag(tag) {
    if (!tag || typeof tag !== "string") return "";
    return tag.replace(/^[a-z]{2}:/i, "").replace(/-/g, " ").trim();
}

/**
 * Main Universal Ingredient Analyzer entry point.
 */
function analyzeIngredients(product = {}) {
    const rawText = (
        product.ingredients_text ||
        product.ingredients_text_en ||
        product.ingredients_text_hi ||
        ""
    ).trim();

    const hasIngredientList = rawText.length > 0 || (Array.isArray(product.ingredients) && product.ingredients.length > 0);
    const { mainText, tracesText } = separateMainAndTraces(rawText);

    // 1. Parse detected ingredients
    let detected = splitIngredients(mainText).map(t => t.replace(/\.$/, "").trim()).filter(Boolean);
    if (detected.length === 0 && Array.isArray(product.ingredients) && product.ingredients.length > 0) {
        detected = product.ingredients
            .map(ing => (ing.text || ing.id || "").replace(/^[a-z]{2}:/i, "").trim())
            .filter(Boolean);
    }

    // 2. Parse potentially present (traces / may contain)
    const potentiallyPresentSet = new Set();
    if (tracesText) {
        const cleanedTraces = tracesText.replace(/^.*?(?:may\s*contain|traces\s*of|processes)\s*:?\s*/i, "");
        for (const item of splitIngredients(cleanedTraces)) {
            const clean = item.replace(/\.$/, "").trim();
            if (clean && clean.length < 80) potentiallyPresentSet.add(clean);
        }
    }
    if (Array.isArray(product.traces_tags)) {
        for (const t of product.traces_tags) {
            const clean = normalizeTag(t);
            if (clean) potentiallyPresentSet.add(clean);
        }
    }

    // 3. Identify unknown / vague declarations
    const unknown = [];
    if (!hasIngredientList) {
        unknown.push("Ingredient list missing or not reported (missing ingredients are never assumed absent)");
    } else {
        for (const token of detected) {
            for (const vp of VAGUE_UNKNOWN_PATTERNS) {
                if (vp.test(token)) {
                    unknown.push(token);
                    break;
                }
            }
        }
    }

    // 4. Categorized ingredient features
    const sugarsAndSweeteners = [];
    for (const rule of SUGAR_PATTERNS) {
        if (rule.regex.test(mainText)) sugarsAndSweeteners.push(rule.name);
    }

    const preservatives = [];
    for (const rule of PRESERVATIVE_PATTERNS) {
        if (rule.regex.test(mainText)) preservatives.push(rule.name);
    }

    const wholeGrainsAndFibre = [];
    for (const rule of WHOLE_GRAIN_FIBER_PATTERNS) {
        if (rule.regex.test(mainText)) wholeGrainsAndFibre.push(rule.name);
    }

    const plantIngredients = [];
    for (const token of detected) {
        if (PLANT_INGREDIENT_PATTERNS.some(re => re.test(token)) || WHOLE_GRAIN_FIBER_PATTERNS.some(r => r.regex.test(token))) {
            plantIngredients.push(token.replace(/\s*\([^)]*\)/g, "").trim());
        }
    }

    const fermentedOrProbiotic = FERMENTED_PROBIOTIC_PATTERNS.some(re => re.test(mainText));
    const refinedMarkers = REFINED_FLOUR_OIL_PATTERNS.filter(r => r.regex.test(mainText)).map(r => r.name);

    // Check if first/primary ingredient is sugar or refined flour
    const firstIngredient = (detected[0] || "").toLowerCase();
    const secondIngredient = (detected[1] || "").toLowerCase();
    const sugarIsPrimary = /\b(sugar|sucrose|glucose|fructose|corn syrup|jaggery)\b/i.test(firstIngredient) ||
        (/\bwater\b/i.test(firstIngredient) && /\b(sugar|sucrose|glucose|fructose|corn syrup)\b/i.test(secondIngredient));

    // 5. Allergens: Detected vs Potentially Present
    const detectedAllergens = new Set();
    const potentialAllergens = new Set();

    if (Array.isArray(product.allergens_tags)) {
        for (const tag of product.allergens_tags) {
            const matchRule = ALLERGEN_RULES.find(r => r.tag === tag.toLowerCase());
            detectedAllergens.add(matchRule ? matchRule.name : normalizeTag(tag));
        }
    }

    for (const rule of ALLERGEN_RULES) {
        if (mainText && rule.regex.test(mainText)) {
            detectedAllergens.add(rule.name);
        } else if (tracesText && rule.regex.test(tracesText)) {
            potentialAllergens.add(rule.name);
        }
    }

    if (Array.isArray(product.traces_tags)) {
        for (const tag of product.traces_tags) {
            const matchRule = ALLERGEN_RULES.find(r => r.tag === tag.toLowerCase());
            const name = matchRule ? matchRule.name : normalizeTag(tag);
            if (!detectedAllergens.has(name)) {
                potentialAllergens.add(name);
            }
        }
    }

    return {
        hasIngredientList,
        rawText,
        detected,
        potentiallyPresent: Array.from(potentiallyPresentSet),
        unknown,
        sugarsAndSweeteners,
        sugarIsPrimary,
        preservatives,
        wholeGrainsAndFibre,
        plantIngredients: Array.from(new Set(plantIngredients)),
        fermentedOrProbiotic,
        refinedMarkers,
        allergens: {
            detected: Array.from(detectedAllergens),
            potentiallyPresent: Array.from(potentialAllergens)
        }
    };
}

module.exports = {
    analyzeIngredients,
    splitIngredients
};
