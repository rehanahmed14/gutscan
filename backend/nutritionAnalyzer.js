/**
 * ============================================================================
 * GutScan Backend Module: nutritionAnalyzer.js
 * Analyzes per-100g/100ml nutrition vs serving-size nutrition.
 * Never treats missing nutrients as 0.
 * ============================================================================
 */

function toNum(val) {
    if (val === null || val === undefined || val === "") return null;
    const n = Number(val);
    return Number.isFinite(n) && n >= 0 ? Math.round(n * 100) / 100 : null;
}

function parseServingGrams(servingSizeStr, servingQty) {
    if (typeof servingQty === "number" && Number.isFinite(servingQty) && servingQty > 0) {
        return servingQty;
    }
    if (typeof servingSizeStr === "string") {
        const m = servingSizeStr.match(/(\d+(?:\.\d+)?)\s*(?:g|ml)\b/i);
        if (m) {
            const v = parseFloat(m[1]);
            if (Number.isFinite(v) && v > 0) return v;
        }
    }
    return null;
}

function detectBaseUnit(product = {}) {
    const cats = (product.categories_tags || []).join(" ").toLowerCase();
    const serving = (product.serving_size || "").toLowerCase();
    const qty = (product.quantity || "").toLowerCase();
    if (/\b(ml|litre|liter|l)\b/.test(serving) || /\b(ml|litre|liter)\b/.test(qty) ||
        /\b(beverages|sodas|colas|juices|milk|drinks)\b/.test(cats)) {
        return "100ml";
    }
    return "100g";
}

function analyzeNutrition(product = {}) {
    const n = product.nutriments || {};
    const unit = detectBaseUnit(product);

    // Calories (kcal per 100g/100ml)
    let calories = toNum(n["energy-kcal_100g"] ?? n["energy-kcal"]);
    if (calories === null && toNum(n["energy_100g"]) !== null) {
        // Open Food Facts energy_100g is sometimes in kJ
        const kj = toNum(n["energy_100g"]);
        calories = Math.round((kj / 4.184) * 10) / 10;
    }

    const totalSugar = toNum(n["sugars_100g"] ?? n["sugars"]);
    const addedSugar = toNum(n["added-sugars_100g"] ?? n["added-sugars"]);
    const fibre = toNum(n["fiber_100g"] ?? n["fiber"] ?? n["dietary-fiber_100g"]);
    const protein = toNum(n["proteins_100g"] ?? n["proteins"]);
    const totalFat = toNum(n["fat_100g"] ?? n["fat"]);
    const saturatedFat = toNum(n["saturated-fat_100g"] ?? n["saturated-fat"]);

    // Sodium in mg per 100g/100ml
    let sodiumMg = null;
    if (toNum(n["sodium_100g"]) !== null) {
        sodiumMg = Math.round(toNum(n["sodium_100g"]) * 1000 * 10) / 10;
    } else if (toNum(n["sodium_mg_100g"]) !== null) {
        sodiumMg = toNum(n["sodium_mg_100g"]);
    } else if (toNum(n["salt_100g"]) !== null) {
        sodiumMg = Math.round((toNum(n["salt_100g"]) / 2.5) * 1000 * 10) / 10;
    }

    const per100 = {
        unit,
        calories_kcal: calories,
        total_sugar_g: totalSugar,
        added_sugar_g: addedSugar,
        dietary_fibre_g: fibre,
        protein_g: protein,
        total_fat_g: totalFat,
        saturated_fat_g: saturatedFat,
        sodium_mg: sodiumMg
    };

    // Serving-size values (distinct from per-100g/100ml)
    const servingSizeText = product.serving_size || null;
    const servingGrams = parseServingGrams(servingSizeText, product.serving_quantity);
    let perServing = null;

    const scale = (val100, explicitServing) => {
        if (explicitServing !== null) return explicitServing;
        if (val100 !== null && servingGrams !== null) {
            return Math.round((val100 * (servingGrams / 100)) * 100) / 100;
        }
        return null;
    };

    const hasAnyServingField =
        servingGrams !== null ||
        toNum(n["energy-kcal_serving"]) !== null ||
        toNum(n["sugars_serving"]) !== null;

    if (hasAnyServingField) {
        let srvSodium = toNum(n["sodium_serving"]);
        if (srvSodium !== null) srvSodium = Math.round(srvSodium * 1000 * 10) / 10;
        else if (toNum(n["salt_serving"]) !== null) srvSodium = Math.round((toNum(n["salt_serving"]) / 2.5) * 1000 * 10) / 10;

        perServing = {
            servingSize: servingSizeText || `${servingGrams}${unit === "100ml" ? "ml" : "g"}`,
            calories_kcal: scale(calories, toNum(n["energy-kcal_serving"])),
            total_sugar_g: scale(totalSugar, toNum(n["sugars_serving"])),
            added_sugar_g: scale(addedSugar, toNum(n["added-sugars_serving"])),
            dietary_fibre_g: scale(fibre, toNum(n["fiber_serving"])),
            protein_g: scale(protein, toNum(n["proteins_serving"])),
            total_fat_g: scale(totalFat, toNum(n["fat_serving"])),
            saturated_fat_g: scale(saturatedFat, toNum(n["saturated-fat_serving"])),
            sodium_mg: scale(sodiumMg, srvSodium)
        };
    }

    const coreFields = [calories, totalSugar, fibre, protein, totalFat, saturatedFat, sodiumMg];
    const availableCount = coreFields.filter(v => v !== null).length + (addedSugar !== null ? 1 : 0);

    let completeness = "unavailable";
    if (availableCount >= 5) completeness = "complete";
    else if (availableCount >= 1) completeness = "partial";

    const missingFields = [];
    if (calories === null) missingFields.push("Calories");
    if (totalSugar === null) missingFields.push("Total sugar");
    if (addedSugar === null) missingFields.push("Added sugar");
    if (fibre === null) missingFields.push("Dietary fibre");
    if (protein === null) missingFields.push("Protein");
    if (totalFat === null) missingFields.push("Total fat");
    if (saturatedFat === null) missingFields.push("Saturated fat");
    if (sodiumMg === null) missingFields.push("Sodium");

    return {
        per100,
        perServing,
        availableCount,
        totalFields: 8,
        completeness,
        missingFields
    };
}

module.exports = {
    analyzeNutrition
};
