/**
 * ============================================================================
 * GutScan Backend Module: microbiomeEvidenceAnalyzer.js
 * Evidence-based gut microbiome observation engine.
 * Clearly separates Established Evidence, Possible Effects, and Insufficient Evidence.
 * Avoids unsupported claims about mucosal damage, bacteria destruction, or inflammation.
 * ============================================================================
 */

function analyzeMicrobiomeEvidence({
    ingredientAnalysis,
    additiveAnalysis,
    nutritionAnalysis,
    novaAnalysis,
    category
}) {
    const establishedEvidence = [];
    const possibleEffects = [];
    const insufficientEvidence = [];

    const p100 = nutritionAnalysis.per100 || {};
    const fibre = p100.dietary_fibre_g;
    const totalSugar = p100.total_sugar_g;
    const addedSugar = p100.added_sugar_g;
    const satFat = p100.saturated_fat_g;
    const sodium = p100.sodium_mg;

    // 1. Dietary Fibre & Whole Grains (Established positive evidence)
    if (fibre !== null && fibre >= 5) {
        establishedEvidence.push({
            topic: "High Dietary Fibre Content",
            direction: "positive",
            summary: `Contains ${fibre}g dietary fibre per ${p100.unit}. Human nutrition studies establish that fermentable dietary fibre serves as a substrate for short-chain fatty acid (SCFA) production (butyrate, propionate, acetate) by commensal gut bacteria.`
        });
    } else if (fibre !== null && fibre >= 2.5) {
        establishedEvidence.push({
            topic: "Moderate Dietary Fibre",
            direction: "positive",
            summary: `Provides ${fibre}g dietary fibre per ${p100.unit}, contributing modestly to colonic fermentation substrates.`
        });
    } else if (ingredientAnalysis.wholeGrainsAndFibre.length > 0) {
        establishedEvidence.push({
            topic: "Whole-Grain & Prebiotic Ingredients",
            direction: "positive",
            summary: `Contains ${ingredientAnalysis.wholeGrainsAndFibre.slice(0, 3).join(", ")}, which supply fermentable polysaccharides and polyphenols associated with diverse gut microbial fermentation.`
        });
    }

    // 2. Plant-Based & Fermented / Probiotic Foods (Established evidence)
    if (ingredientAnalysis.fermentedOrProbiotic) {
        establishedEvidence.push({
            topic: "Fermented / Live Culture Presence",
            direction: "positive",
            summary: "Contains live lactic acid cultures or fermented dairy/plant matrices, which clinical studies show can transiently enrich beneficial species and support lactose digestion."
        });
    }

    if (ingredientAnalysis.plantIngredients.length >= 2 && category === "fresh_produce") {
        establishedEvidence.push({
            topic: "Whole Plant Matrix & Polyphenols",
            direction: "positive",
            summary: "Whole fruits and plant foods deliver intrinsic fibre alongside polyphenols, which are metabolized by gut microbes into bioactive phenolic metabolites."
        });
    }

    // 3. Added / Free Sugars & Low-Fibre Pattern (Established evidence)
    const effectiveSugar = addedSugar !== null ? addedSugar : totalSugar;
    const isSugarHeavyBeverage = category === "beverage" && effectiveSugar !== null && effectiveSugar >= 8;
    const isSugarHeavySolid = category !== "beverage" && category !== "fresh_produce" && effectiveSugar !== null && effectiveSugar >= 20;

    if (isSugarHeavyBeverage || isSugarHeavySolid || (ingredientAnalysis.sugarIsPrimary && category !== "fresh_produce")) {
        const sugarLabel = addedSugar !== null ? `${addedSugar}g added sugar` : `${totalSugar}g total sugar`;
        establishedEvidence.push({
            topic: "High Free Sugar / Low-Fibre Matrix",
            direction: "negative",
            summary: `High sugar load (${sugarLabel} per ${p100.unit}) with ${fibre !== null ? `${fibre}g fibre` : "minimal dietary fibre"}. Diets high in free sugars and low in fermentable fibre are associated in human cohorts with lower microbial diversity and reduced SCFA output.`
        });
    }

    // 4. Additives with Human Clinical Trials (Established) vs Animal/In-vitro (Possible) vs Benign (Insufficient)
    for (const add of (additiveAnalysis.detected || [])) {
        if (add.evidence_tier === "established" && add.evidence_level === "human") {
            establishedEvidence.push({
                topic: `${add.name} (${add.code})`,
                direction: add.microbiome_penalty > 0 ? "negative" : "positive",
                summary: add.impact_summary
            });
        } else if (add.evidence_tier === "possible") {
            possibleEffects.push({
                topic: `${add.name} (${add.code})`,
                direction: "caution",
                summary: add.impact_summary
            });
        } else {
            insufficientEvidence.push({
                topic: `${add.name} (${add.code})`,
                summary: add.impact_summary
            });
        }
    }

    // 5. Nutritional Composition & Processing (Possible / Context)
    if (satFat !== null && satFat >= 8) {
        possibleEffects.push({
            topic: "Elevated Saturated Fat",
            direction: "caution",
            summary: `Contains ${satFat}g saturated fat per ${p100.unit}. High-saturated-fat dietary patterns have been associated in observational and feeding studies with shifts in bile-acid-tolerant gut taxa.`
        });
    }

    if (sodium !== null && sodium >= 600) {
        possibleEffects.push({
            topic: "High Sodium Density",
            direction: "caution",
            summary: `Contains ${sodium}mg sodium per ${p100.unit}. High dietary sodium intake has been linked in exploratory human and animal studies to reductions in certain Lactobacillus populations.`
        });
    }

    if (novaAnalysis.novaGroup === 4) {
        possibleEffects.push({
            topic: "Ultra-Processed Food Matrix (NOVA 4)",
            direction: "caution",
            summary: "Ultra-processed formulations often combine refined carbohydrates, low intact plant fibre, and industrial additives; clinical feeding trials suggest high-UPF diets alter gut transit and microbial metabolite profiles."
        });
    }

    // 6. Missing / Incomplete Data Explicitly Documented under Insufficient Evidence
    if (!ingredientAnalysis.hasIngredientList) {
        insufficientEvidence.push({
            topic: "Ingredient List Missing",
            summary: "Full ingredient composition was not available from the database. Potential sweeteners, emulsifiers, or fibres cannot be confirmed or ruled out."
        });
    }
    if (nutritionAnalysis.completeness !== "complete") {
        insufficientEvidence.push({
            topic: "Incomplete Nutrition Panel",
            summary: `Missing nutrient values (${nutritionAnalysis.missingFields.join(", ")}) limit precision regarding sugar, fibre, and fat balance.`
        });
    }
    if (novaAnalysis.novaGroup === null) {
        insufficientEvidence.push({
            topic: "NOVA Processing Class Unavailable",
            summary: "Processing level could not be verified from database metadata or ingredient text."
        });
    }
    if (ingredientAnalysis.unknown.length > 0 && ingredientAnalysis.hasIngredientList) {
        insufficientEvidence.push({
            topic: "Unspecified Label Terms",
            summary: `Generic declarations (${ingredientAnalysis.unknown.slice(0, 3).join(", ")}) do not disclose exact chemical composition.`
        });
    }

    return {
        establishedEvidence,
        possibleEffects,
        insufficientEvidence
    };
}

module.exports = {
    analyzeMicrobiomeEvidence
};
