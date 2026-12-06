/**
 * ============================================================================
 * GutScan Backend Module: gutScoreCalculator.js
 * Category-aware, data-driven, transparent GutScan scoring engine.
 * - Never defaults missing-data products to 90.
 * - Never rewards missing information.
 * - Never penalizes benign additives merely for being present.
 * - Displays full scoring formula, every deduction/benefit, and confidence level.
 * ============================================================================
 */

const CATEGORY_CONFIG = {
    fresh_produce: {
        label: "Fresh Produce & Whole Fruit",
        baseline: 82,
        sugarThresholdHigh: 22, // intrinsic fruit sugars are paired with fibre matrix
        sugarThresholdMod: 14,
        satFatHigh: 5,
        sodiumHigh: 200
    },
    cereal_grain: {
        label: "Cereals, Oats & Whole Grains",
        baseline: 75,
        sugarThresholdHigh: 18,
        sugarThresholdMod: 8,
        satFatHigh: 6,
        sodiumHigh: 450
    },
    dairy_fermented: {
        label: "Dairy & Fermented Products",
        baseline: 72,
        sugarThresholdHigh: 12, // accounts for ~4.8g natural lactose in plain milk/curd
        sugarThresholdMod: 7,
        satFatHigh: 8,
        sodiumHigh: 350
    },
    beverage: {
        label: "Beverages & Juices",
        baseline: 68,
        sugarThresholdHigh: 9,  // per 100ml liquid threshold
        sugarThresholdMod: 4.5,
        satFatHigh: 3,
        sodiumHigh: 150
    },
    snack_biscuit: {
        label: "Snacks, Chips & Biscuits",
        baseline: 62,
        sugarThresholdHigh: 20,
        sugarThresholdMod: 10,
        satFatHigh: 9,
        sodiumHigh: 550
    },
    instant_noodle: {
        label: "Instant Noodles & Ready Meals",
        baseline: 60,
        sugarThresholdHigh: 10,
        sugarThresholdMod: 5,
        satFatHigh: 8,
        sodiumHigh: 700
    },
    condiment_sauce: {
        label: "Condiments, Pickles & Spreads",
        baseline: 64,
        sugarThresholdHigh: 25,
        sugarThresholdMod: 12,
        satFatHigh: 10,
        sodiumHigh: 900
    },
    general: {
        label: "General Packaged Food",
        baseline: 66,
        sugarThresholdHigh: 18,
        sugarThresholdMod: 9,
        satFatHigh: 8,
        sodiumHigh: 500
    }
};

function detectProductCategory(product = {}, ingredientAnalysis = {}) {
    const cats = (product.categories_tags || []).join(" ").toLowerCase();
    const name = (product.product_name || "").toLowerCase();
    const combined = `${cats} ${name}`;

    if (/\b(instant-noodles|instant noodles|noodles|ramen|maggi|yippee|top ramen|pasta)\b/i.test(combined)) {
        return "instant_noodle";
    }
    if (/\b(sodas|colas|soft-drinks|carbonated-drinks|fruit-juices|juices|nectars|beverages|tea|pepsi|coca-cola|coke|frooti|maaza|tropicana|real juice)\b/i.test(combined)) {
        return "beverage";
    }
    if (/\b(fresh-fruits|fresh fruit|fruits|vegetables|apple|banana|mango|orange|guava|papaya|fresh produce)\b/i.test(combined) &&
        !/\b(chips|biscuit|juice|nectar|soda|yogurt|pickle|jam)\b/i.test(combined)) {
        return "fresh_produce";
    }
    if (/\b(yogurts|yogurt|curd|dahi|milk|dairies|fermented-milk|kefir|paneer|lassi|buttermilk)\b/i.test(combined)) {
        return "dairy_fermented";
    }
    if (/\b(oats|oatmeal|cereals|rolled oats|muesli|poha|atta|millets|ragi|grains)\b/i.test(combined)) {
        return "cereal_grain";
    }
    if (/\b(chips|crisps|biscuits|cookies|crackers|namkeen|snacks|wafers|lays|parle|britannia|oreo)\b/i.test(combined)) {
        return "snack_biscuit";
    }
    if (/\b(sauces|ketchup|pickles|spreads|nutella|jam|chutney|condiments)\b/i.test(combined)) {
        return "condiment_sauce";
    }
    if (ingredientAnalysis && ingredientAnalysis.fermentedOrProbiotic) {
        return "dairy_fermented";
    }
    return "general";
}

function computeConfidence({ ingredientAnalysis, nutritionAnalysis, novaAnalysis }) {
    let points = 0;
    const reasons = [];

    if (ingredientAnalysis.hasIngredientList) {
        points += 45;
        if (ingredientAnalysis.unknown.length === 0) {
            points += 10;
        } else {
            reasons.push(`${ingredientAnalysis.unknown.length} vague ingredient term(s)`);
        }
    } else {
        reasons.push("missing ingredient list");
    }

    if (nutritionAnalysis.completeness === "complete") {
        points += 30;
    } else if (nutritionAnalysis.completeness === "partial") {
        points += 15;
        reasons.push("partial nutrition panel");
    } else {
        reasons.push("missing nutrition panel");
    }

    if (novaAnalysis.source === "verified_off") {
        points += 15;
    } else if (novaAnalysis.source === "inferred_from_ingredients") {
        points += 8;
        reasons.push("NOVA inferred from ingredients");
    } else {
        reasons.push("NOVA unavailable");
    }

    let level = "Low";
    if (points >= 80 && ingredientAnalysis.hasIngredientList) level = "High";
    else if (points >= 55 && ingredientAnalysis.hasIngredientList) level = "Moderate";

    return {
        level,
        percent: Math.min(100, points),
        reason: reasons.length === 0
            ? "Complete ingredient list, nutrition panel, and verified processing metadata."
            : `Limited by: ${reasons.join(", ")}.`
    };
}

function calculateGutScore({
    product = {},
    ingredientAnalysis,
    additiveAnalysis,
    nutritionAnalysis,
    novaAnalysis
}) {
    const categoryKey = detectProductCategory(product, ingredientAnalysis);
    const cfg = CATEGORY_CONFIG[categoryKey] || CATEGORY_CONFIG.general;
    const confidence = computeConfidence({ ingredientAnalysis, nutritionAnalysis, novaAnalysis });

    const formulaText =
        "GutScan Score = Category Baseline + Fibre/Whole-Food/Probiotic Adjustments - Sugar/SatFat/Sodium Adjustments - Processing (NOVA) - Evidence-Weighted Additive Deductions";

    const disclaimer =
        "Estimated GutScan nutritional and ingredient profile — not a clinically validated gut-health measurement.";

    // Insufficient Data Guard: Do NOT return a default score of 90 or reward missing info!
    if (!ingredientAnalysis.hasIngredientList && nutritionAnalysis.availableCount === 0) {
        return {
            score: null,
            insufficientData: true,
            category: categoryKey,
            categoryLabel: cfg.label,
            band: "unknown",
            label: "Insufficient Data",
            verdict: "Insufficient data to compute GutScan profile",
            summary: "Both the ingredient list and nutrition facts are missing. Missing data is never scored as gut-friendly.",
            formula: formulaText,
            disclaimer,
            confidence,
            breakdown: [
                {
                    label: "Data Completeness Check",
                    value: 0,
                    type: "neutral",
                    note: "Ingredient list and nutrition panel unavailable — score withheld."
                }
            ],
            novaGroup: novaAnalysis.novaGroup,
            matchedCount: 0,
            flaggedCount: 0
        };
    }

    let score = cfg.baseline;
    const breakdown = [
        {
            label: `Category Baseline (${cfg.label})`,
            value: cfg.baseline,
            type: "neutral",
            note: "Calibrated starting point for this food category"
        }
    ];

    // 1. Missing Ingredient Guard (if nutrition exists but ingredients are missing)
    if (!ingredientAnalysis.hasIngredientList) {
        score -= 15;
        breakdown.push({
            label: "Missing Ingredient List Uncertainty",
            value: -15,
            type: "deduction",
            note: "Ingredients not reported; missing additives or sweeteners cannot be ruled out"
        });
    }

    // 2. Nutritional Adjustments (using per 100g/100ml)
    const p100 = nutritionAnalysis.per100 || {};

    // 2a. Dietary Fibre
    if (p100.dietary_fibre_g !== null) {
        if (p100.dietary_fibre_g >= 6) {
            score += 12;
            breakdown.push({
                label: `High Dietary Fibre (${p100.dietary_fibre_g}g / ${p100.unit})`,
                value: +12,
                type: "bonus",
                note: "Rich fermentable substrate supporting beneficial SCFA production"
            });
        } else if (p100.dietary_fibre_g >= 3) {
            score += 6;
            breakdown.push({
                label: `Moderate Dietary Fibre (${p100.dietary_fibre_g}g / ${p100.unit})`,
                value: +6,
                type: "bonus",
                note: "Contributes meaningful dietary fibre"
            });
        } else if (p100.dietary_fibre_g < 1 && ["cereal_grain", "snack_biscuit", "instant_noodle"].includes(categoryKey)) {
            score -= 6;
            breakdown.push({
                label: `Very Low Fibre (${p100.dietary_fibre_g}g / ${p100.unit})`,
                value: -6,
                type: "deduction",
                note: "Refined grain/snack matrix lacking intact plant fibre"
            });
        }
    } else if (ingredientAnalysis.wholeGrainsAndFibre.length > 0) {
        const wgBonus = Math.min(8, ingredientAnalysis.wholeGrainsAndFibre.length * 4);
        score += wgBonus;
        breakdown.push({
            label: `Whole Grains / Prebiotic Ingredients (${ingredientAnalysis.wholeGrainsAndFibre.slice(0, 2).join(", ")})`,
            value: +wgBonus,
            type: "bonus",
            note: "Detected whole-grain or prebiotic fibre ingredients (nutrition fibre value not reported)"
        });
    }

    // 2b. Sugars (Added sugar prioritized when available; otherwise total sugar minus natural dairy/fruit context)
    const sugarMetric = p100.added_sugar_g !== null ? p100.added_sugar_g : p100.total_sugar_g;
    const isAddedExplicit = p100.added_sugar_g !== null;

    if (sugarMetric !== null) {
        const hasAddedSweetenerIng = ingredientAnalysis.sugarsAndSweeteners.some(s => !/Artificial Sweetener|Stevia/i.test(s));
        // Plain milk has ~4.8g natural lactose and no added sweeteners
        const skipPlainDairyLactose = categoryKey === "dairy_fermented" && !isAddedExplicit && !hasAddedSweetenerIng && sugarMetric <= 6;

        if (!skipPlainDairyLactose && categoryKey !== "fresh_produce") {
            if (sugarMetric >= cfg.sugarThresholdHigh) {
                const pen = categoryKey === "beverage" ? 24 : 16;
                score -= pen;
                breakdown.push({
                    label: `High ${isAddedExplicit ? "Added" : "Total"} Sugar (${sugarMetric}g / ${p100.unit})`,
                    value: -pen,
                    type: "deduction",
                    note: `Exceeds ${cfg.label.toLowerCase()} threshold (${cfg.sugarThresholdHigh}g/${p100.unit})`
                });
            } else if (sugarMetric >= cfg.sugarThresholdMod) {
                const pen = categoryKey === "beverage" ? 12 : 8;
                score -= pen;
                breakdown.push({
                    label: `Moderate ${isAddedExplicit ? "Added" : "Total"} Sugar (${sugarMetric}g / ${p100.unit})`,
                    value: -pen,
                    type: "deduction",
                    note: `Above moderate threshold (${cfg.sugarThresholdMod}g/${p100.unit})`
                });
            }
        }
    } else if (ingredientAnalysis.sugarIsPrimary && categoryKey !== "fresh_produce") {
        score -= 14;
        breakdown.push({
            label: "Sugar Listed as Primary Ingredient",
            value: -14,
            type: "deduction",
            note: "Free sugar appears first or second in ingredient list (sugar grams not reported)"
        });
    }

    // 2c. Saturated Fat
    if (p100.saturated_fat_g !== null && p100.saturated_fat_g >= cfg.satFatHigh) {
        score -= 8;
        breakdown.push({
            label: `High Saturated Fat (${p100.saturated_fat_g}g / ${p100.unit})`,
            value: -8,
            type: "deduction",
            note: `Exceeds category threshold (${cfg.satFatHigh}g/${p100.unit})`
        });
    }

    // 2d. Sodium
    if (p100.sodium_mg !== null && p100.sodium_mg >= cfg.sodiumHigh) {
        score -= 8;
        breakdown.push({
            label: `High Sodium (${p100.sodium_mg}mg / ${p100.unit})`,
            value: -8,
            type: "deduction",
            note: `Exceeds category threshold (${cfg.sodiumHigh}mg/${p100.unit})`
        });
    }

    // 2e. Protein bonus for plain/nutritious whole foods
    if (p100.protein_g !== null && p100.protein_g >= 8 && categoryKey !== "snack_biscuit" && categoryKey !== "instant_noodle") {
        score += 4;
        breakdown.push({
            label: `Good Protein Content (${p100.protein_g}g / ${p100.unit})`,
            value: +4,
            type: "bonus",
            note: "Supports satiety and balanced macronutrient profile"
        });
    }

    // 3. Whole-Food, Plant & Fermented Adjustments
    if (categoryKey === "fresh_produce" && ingredientAnalysis.hasIngredientList) {
        score += 10;
        breakdown.push({
            label: "Intact Whole Plant Matrix",
            value: +10,
            type: "bonus",
            note: "Unrefined whole fruit/vegetable matrix with natural polyphenols and fibre"
        });
    }

    if (ingredientAnalysis.fermentedOrProbiotic) {
        score += 8;
        breakdown.push({
            label: "Live / Fermented Cultures Detected",
            value: +8,
            type: "bonus",
            note: "Contains live lactic cultures (e.g., Lactobacillus / Streptococcus thermophilus)"
        });
    }

    if (ingredientAnalysis.refinedMarkers.length > 0) {
        score -= 6;
        breakdown.push({
            label: `Refined Base Markers (${ingredientAnalysis.refinedMarkers.join(", ")})`,
            value: -6,
            type: "deduction",
            note: "Refined flour (maida) or palm oil base reduces intact prebiotic fibre density"
        });
    }

    // 4. NOVA Processing Adjustment (only when NOVA is known; never penalizes unavailable NOVA)
    if (novaAnalysis.novaGroup === 1) {
        score += 6;
        breakdown.push({
            label: "NOVA 1 Minimally Processed Bonus",
            value: +6,
            type: "bonus",
            note: "Minimally processed whole food"
        });
    } else if (novaAnalysis.novaGroup === 4) {
        score -= 10;
        breakdown.push({
            label: "NOVA 4 Ultra-Processed Formulation",
            value: -10,
            type: "deduction",
            note: "Industrial ultra-processed food matrix"
        });
    } else if (novaAnalysis.novaGroup === 3) {
        score -= 2;
        breakdown.push({
            label: "NOVA 3 Processed Food",
            value: -2,
            type: "deduction",
            note: "Moderately processed culinary formulation"
        });
    }

    // 5. Evidence-Weighted Additive Deductions
    //    Benign additives receive 0 penalty and are NOT penalized merely for being present!
    for (const add of (additiveAnalysis.detected || [])) {
        if (add.microbiome_penalty > 0) {
            score -= add.microbiome_penalty;
            breakdown.push({
                label: `${add.name} (${add.code})`,
                value: -add.microbiome_penalty,
                type: "deduction",
                evidence: add.evidence_level,
                note: `${add.evidence_tier} evidence (${add.evidence_level})`
            });
        } else {
            breakdown.push({
                label: `${add.name} (${add.code})`,
                value: 0,
                type: "neutral",
                note: "Benign / insufficient evidence of microbiome harm (0 penalty)"
            });
        }
    }

    const finalScore = Math.max(1, Math.min(100, Math.round(score)));

    let band = "amber";
    let label = "Moderate Profile";
    let verdict = "Moderate Nutritional & Ingredient Profile";
    let summary = "Balanced or mixed formulation; review sugar, processing level, and flagged additives below.";

    if (finalScore >= 70) {
        band = "green";
        label = "Favorable Profile";
        verdict = "Favorable Nutritional & Ingredient Profile";
        summary = "Minimal processing, low free sugar/sodium burden, and no high-concern microbiome additives detected.";
    } else if (finalScore <= 39) {
        band = "red";
        label = "Low Gut Profile";
        verdict = "High Processing / Sugar / Additive Burden";
        summary = "High free sugars, refined/sodium density, ultra-processing, or flagged additives reduce this profile.";
    }

    return {
        score: finalScore,
        insufficientData: false,
        category: categoryKey,
        categoryLabel: cfg.label,
        band,
        label,
        verdict,
        summary,
        formula: formulaText,
        disclaimer,
        confidence,
        breakdown,
        novaGroup: novaAnalysis.novaGroup,
        novaLabel: novaAnalysis.label,
        matchedCount: additiveAnalysis.totalCount,
        flaggedCount: additiveAnalysis.flaggedCount
    };
}

module.exports = {
    calculateGutScore,
    detectProductCategory,
    CATEGORY_CONFIG
};
