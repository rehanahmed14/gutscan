/**
 * ============================================================================
 * GutScan Backend Module: novaAnalyzer.js
 * Verified NOVA classification resolver.
 * Never assigns NOVA 4 to every packaged food by default.
 * Returns "Classification unavailable" when classification cannot be determined.
 * ============================================================================
 */

const NOVA_LABELS = {
    1: "NOVA 1 • Unprocessed or Minimally Processed",
    2: "NOVA 2 • Processed Culinary Ingredients",
    3: "NOVA 3 • Processed Foods",
    4: "NOVA 4 • Ultra-Processed Formulations"
};

function parseVerifiedNova(product = {}) {
    const raw = product.nova_group ?? product.nova_groups;
    if (raw !== undefined && raw !== null && raw !== "") {
        const parsed = parseInt(raw, 10);
        if (parsed >= 1 && parsed <= 4) return parsed;
    }
    if (Array.isArray(product.nova_groups_tags)) {
        for (const tag of product.nova_groups_tags) {
            const m = String(tag).match(/(\d)/);
            if (m) {
                const n = parseInt(m[1], 10);
                if (n >= 1 && n <= 4) return n;
            }
        }
    }
    return null;
}

function analyzeNova(product = {}, ingredientAnalysis = null, additiveAnalysis = null) {
    const verified = parseVerifiedNova(product);
    if (verified) {
        return {
            novaGroup: verified,
            shortLabel: `NOVA ${verified}`,
            label: NOVA_LABELS[verified],
            source: "verified_off",
            note: "Verified NOVA classification from Open Food Facts."
        };
    }

    // If ingredients are missing or empty, classification cannot be reliably determined
    if (!ingredientAnalysis || !ingredientAnalysis.hasIngredientList) {
        return {
            novaGroup: null,
            shortLabel: "Classification unavailable",
            label: "Classification unavailable",
            source: "unavailable",
            note: "NOVA group not provided and ingredient list is unavailable."
        };
    }

    const additives = additiveAnalysis ? additiveAnalysis.detected : [];
    const flaggedAdditives = additiveAnalysis ? additiveAnalysis.flagged : [];
    const detectedCount = ingredientAnalysis.detected.length;

    // Clear NOVA 4 markers: industrial emulsifiers, artificial sweeteners, flavor enhancers, or 2+ cosmetic/processing additives
    const hasUltraProcessedMarkers =
        flaggedAdditives.length > 0 ||
        additives.some(a => ["emulsifier", "sweetener", "flavor_enhancer", "color", "antioxidant_synthetic"].includes(a.functional_class)) ||
        ingredientAnalysis.sugarsAndSweeteners.some(s => /Corn Syrup|Artificial Sweetener|Dextrose/i.test(s));

    if (hasUltraProcessedMarkers) {
        return {
            novaGroup: 4,
            shortLabel: "NOVA 4",
            label: NOVA_LABELS[4],
            source: "inferred_from_ingredients",
            note: "Inferred from presence of industrial formulation additives/sweeteners."
        };
    }

    // Clear NOVA 1 markers: 1-2 simple whole/minimally processed ingredients with 0 additives & 0 added sugars
    if (
        detectedCount <= 3 &&
        additives.length === 0 &&
        ingredientAnalysis.sugarsAndSweeteners.length === 0 &&
        ingredientAnalysis.preservatives.length === 0 &&
        (ingredientAnalysis.wholeGrainsAndFibre.length > 0 ||
         ingredientAnalysis.fermentedOrProbiotic ||
         ingredientAnalysis.plantIngredients.length > 0 ||
         /\b(milk|curd|dahi|oats|apple|banana|fruit)\b/i.test(ingredientAnalysis.rawText))
    ) {
        return {
            novaGroup: 1,
            shortLabel: "NOVA 1",
            label: NOVA_LABELS[1],
            source: "inferred_from_ingredients",
            note: "Inferred from minimally processed whole-food ingredients with no additives."
        };
    }

    // Simple processed food (e.g. potatoes + oil + salt, or fruit + sugar + citric acid)
    if (
        detectedCount <= 6 &&
        flaggedAdditives.length === 0 &&
        additives.every(a => a.concern_level === "benign") &&
        ingredientAnalysis.preservatives.length === 0
    ) {
        return {
            novaGroup: 3,
            shortLabel: "NOVA 3",
            label: NOVA_LABELS[3],
            source: "inferred_from_ingredients",
            note: "Inferred from culinary processing without synthetic emulsifiers or preservatives."
        };
    }

    return {
        novaGroup: null,
        shortLabel: "Classification unavailable",
        label: "Classification unavailable",
        source: "unavailable",
        note: "NOVA classification could not be reliably determined from available metadata."
    };
}

module.exports = {
    analyzeNova
};
