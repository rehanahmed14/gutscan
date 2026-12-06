/**
 * ============================================================================
 * GutScan Backend Module: additiveAnalyzer.js
 * Evidence-weighted food additive & E-number/INS-number analyzer.
 * Distinguishes between additives with human/animal/in-vitro evidence and
 * benign/GRAS additives (never classifies every additive as harmful).
 * ============================================================================
 */

const ADDITIVE_CATALOG = [
    // --- HIGH / MODERATE CONCERN (Established or Preclinical Microbiome Evidence) ---
    {
        code: "E466",
        name: "Carboxymethylcellulose (CMC)",
        aliases: ["carboxymethylcellulose", "carboxymethyl cellulose", "sodium carboxymethyl cellulose", "cellulose gum", "cmc", "ins 466", "ins466", "e466"],
        functional_class: "thickener_emulsifier",
        concern_level: "high",
        microbiome_penalty: 18,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "In a randomized controlled human feeding trial (Chassaing et al., 2022), high-dose CMC altered gut bacterial composition and reduced fecal short-chain fatty acids in healthy adults.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/34789502/",
        source_year: 2022
    },
    {
        code: "E433",
        name: "Polysorbate 80",
        aliases: ["polysorbate 80", "polyoxyethylene (20) sorbitan monooleate", "tween 80", "ins 433", "ins433", "e433"],
        functional_class: "emulsifier",
        concern_level: "high",
        microbiome_penalty: 14,
        evidence_tier: "possible",
        evidence_level: "animal",
        impact_summary: "Preclinical mouse and ex-vivo studies suggest surfactant emulsifiers may alter microbiota-mucus interactions; human clinical dose-response data remain limited.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/25731162/",
        source_year: 2015
    },
    {
        code: "E407",
        name: "Carrageenan",
        aliases: ["carrageenan", "irish moss extract", "ins 407", "ins407", "e407"],
        functional_class: "thickener",
        concern_level: "moderate",
        microbiome_penalty: 10,
        evidence_tier: "possible",
        evidence_level: "animal",
        impact_summary: "Animal and ex-vivo models report microbiota shifts with certain carrageenan fractions; dietary human evidence is mixed and dose-dependent.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/33752512/",
        source_year: 2021
    },
    {
        code: "E955",
        name: "Sucralose",
        aliases: ["sucralose", "splenda", "ins 955", "ins955", "e955"],
        functional_class: "sweetener",
        concern_level: "moderate",
        microbiome_penalty: 12,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "A 2022 human randomized trial (Suez et al.) observed personalized shifts in oral/gut microbiome composition and glycemic response in healthy adults consuming sucralose.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/35987213/",
        source_year: 2022
    },
    {
        code: "E954",
        name: "Saccharin",
        aliases: ["saccharin", "sodium saccharin", "ins 954", "ins954", "e954"],
        functional_class: "sweetener",
        concern_level: "moderate",
        microbiome_penalty: 12,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "Human clinical data indicate saccharin can alter microbiome community structure and glycemic responses in susceptible individuals.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/35987213/",
        source_year: 2022
    },
    {
        code: "E951",
        name: "Aspartame",
        aliases: ["aspartame", "ins 951", "ins951", "e951"],
        functional_class: "sweetener",
        concern_level: "moderate",
        microbiome_penalty: 8,
        evidence_tier: "possible",
        evidence_level: "human",
        impact_summary: "Some human observational and intervention studies report modest shifts in microbial diversity, though aspartame is rapidly hydrolyzed in the upper GI tract.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/35987213/",
        source_year: 2022
    },
    {
        code: "E950",
        name: "Acesulfame Potassium (Ace-K)",
        aliases: ["acesulfame potassium", "acesulfame k", "acesulfame-k", "ace-k", "ins 950", "ins950", "e950"],
        functional_class: "sweetener",
        concern_level: "moderate",
        microbiome_penalty: 7,
        evidence_tier: "possible",
        evidence_level: "animal",
        impact_summary: "Animal studies suggest potential shifts in gut bacterial taxa and metabolic pathways; human microbiome evidence is currently limited.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/28594855/",
        source_year: 2017
    },
    {
        code: "E211",
        name: "Sodium Benzoate",
        aliases: ["sodium benzoate", "benzoate of soda", "ins 211", "ins211", "e211", "preservative (211)", "(211)"],
        functional_class: "preservative",
        concern_level: "moderate",
        microbiome_penalty: 7,
        evidence_tier: "possible",
        evidence_level: "in_vitro",
        impact_summary: "Antimicrobial preservative; in-vitro screening shows inhibitory activity against some commensal bacteria, though typical dietary exposure is rapidly conjugated and excreted.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/30329980/",
        source_year: 2018
    },
    {
        code: "E202",
        name: "Potassium Sorbate",
        aliases: ["potassium sorbate", "sorbic acid", "ins 202", "ins202", "e202", "ins 200", "e200"],
        functional_class: "preservative",
        concern_level: "low",
        microbiome_penalty: 4,
        evidence_tier: "possible",
        evidence_level: "in_vitro",
        impact_summary: "Broad-spectrum food preservative with mild antimicrobial activity in vitro; human microbiome clinical impact at dietary levels remains under-studied.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/30329980/",
        source_year: 2018
    },
    {
        code: "E250",
        name: "Sodium Nitrite",
        aliases: ["sodium nitrite", "ins 250", "ins250", "e250", "sodium nitrate", "ins 251", "e251"],
        functional_class: "preservative",
        concern_level: "high",
        microbiome_penalty: 12,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "Used in cured meats; linked in human epidemiological and mechanistic studies to N-nitroso compound formation in the colon.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/26510742/",
        source_year: 2015
    },
    {
        code: "E471",
        name: "Mono- and Diglycerides of Fatty Acids",
        aliases: ["mono- and diglycerides", "mono and diglycerides", "monoglycerides", "diglycerides", "ins 471", "ins471", "e471"],
        functional_class: "emulsifier",
        concern_level: "low",
        microbiome_penalty: 4,
        evidence_tier: "possible",
        evidence_level: "in_vitro",
        impact_summary: "Common lipid-based emulsifier; ex-vivo screening suggests mild effects on microbiota composition at high concentrations, unlike synthetic polysorbates.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/33752512/",
        source_year: 2021
    },
    {
        code: "E476",
        name: "Polyglycerol Polyricinoleate (PGPR)",
        aliases: ["pgpr", "polyglycerol polyricinoleate", "ins 476", "ins476", "e476"],
        functional_class: "emulsifier",
        concern_level: "low",
        microbiome_penalty: 4,
        evidence_tier: "insufficient",
        evidence_level: "in_vitro",
        impact_summary: "Emulsifier commonly used in chocolate and confectionery; human gut microbiome data are currently insufficient.",
        source_url: null,
        source_year: null
    },
    {
        code: "E150D",
        name: "Sulfite Ammonia Caramel (Caramel IV)",
        aliases: ["caramel iv", "sulphite ammonia caramel", "sulfite ammonia caramel", "caramel colour", "caramel color", "ins 150d", "ins150d", "e150d", "e150c", "ins 150c"],
        functional_class: "color",
        concern_level: "low",
        microbiome_penalty: 3,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Cosmetic coloring used in colas and sauces; direct human gut microbiome disruption evidence is insufficient, though it is a marker of ultra-processed beverages.",
        source_url: null,
        source_year: null
    },
    {
        code: "E338",
        name: "Phosphoric Acid",
        aliases: ["phosphoric acid", "orthophosphoric acid", "ins 338", "ins338", "e338"],
        functional_class: "acidity_regulator",
        concern_level: "low",
        microbiome_penalty: 2,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Inorganic acidifier in cola beverages; direct microbiome toxicity is not established, though high phosphate intake is associated with ultra-processed diets.",
        source_url: null,
        source_year: null
    },
    {
        code: "E621",
        name: "Monosodium Glutamate (MSG)",
        aliases: ["monosodium glutamate", "msg", "ajinomoto", "ins 621", "ins621", "e621"],
        functional_class: "flavor_enhancer",
        concern_level: "low",
        microbiome_penalty: 2,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Glutamate is naturally metabolized by intestinal enterocytes; human evidence for microbiome harm at normal culinary levels is insufficient.",
        source_url: null,
        source_year: null
    },
    {
        code: "E635",
        name: "Disodium 5'-Ribonucleotides",
        aliases: ["disodium 5'-ribonucleotides", "disodium ribonucleotides", "disodium guanylate", "disodium inosinate", "ins 635", "ins635", "e635", "ins 627", "ins 631", "e627", "e631"],
        functional_class: "flavor_enhancer",
        concern_level: "low",
        microbiome_penalty: 2,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Savory flavor enhancer common in instant noodles and snacks; serves as a marker of ultra-processed formulation rather than a proven microbiome toxin.",
        source_url: null,
        source_year: null
    },
    {
        code: "MALTODEXTRIN",
        name: "Maltodextrin",
        aliases: ["maltodextrin", "malto-dextrin", "maltodextrine"],
        functional_class: "thickener_bulking",
        concern_level: "moderate",
        microbiome_penalty: 8,
        evidence_tier: "possible",
        evidence_level: "animal",
        impact_summary: "Rapidly digested glucose polymer; preclinical studies suggest high-dose maltodextrin may promote biofilm formation by opportunistic pathobionts.",
        source_url: "https://pubmed.ncbi.nlm.nih.gov/25528351/",
        source_year: 2014
    },
    {
        code: "TBHQ",
        name: "Tertiary Butylhydroquinone (TBHQ)",
        aliases: ["tbhq", "tertiary butylhydroquinone", "ins 319", "ins319", "e319"],
        functional_class: "antioxidant_synthetic",
        concern_level: "moderate",
        microbiome_penalty: 6,
        evidence_tier: "possible",
        evidence_level: "in_vitro",
        impact_summary: "Synthetic antioxidant used in fried snacks and instant noodles; limited in-vitro data exist on immune/microbial signaling, with no large human trials.",
        source_url: null,
        source_year: null
    },

    // --- BENIGN / LOW-CONCERN ADDITIVES (0 Penalty — Do NOT Penalize Merely for Being Present) ---
    {
        code: "E330",
        name: "Citric Acid",
        aliases: ["citric acid", "ins 330", "ins330", "e330"],
        functional_class: "acidity_regulator",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Naturally occurring organic acid (citrus fruits); generally recognized as safe with no evidence of adverse gut microbiome disruption.",
        source_url: null,
        source_year: null
    },
    {
        code: "E300",
        name: "Ascorbic Acid (Vitamin C)",
        aliases: ["ascorbic acid", "vitamin c", "ins 300", "ins300", "e300"],
        functional_class: "antioxidant",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Essential water-soluble vitamin used as an antioxidant; no adverse microbiome penalty.",
        source_url: null,
        source_year: null
    },
    {
        code: "E322",
        name: "Lecithin (Soy / Sunflower)",
        aliases: ["lecithin", "soy lecithin", "soya lecithin", "sunflower lecithin", "ins 322", "ins322", "e322", "e322i"],
        functional_class: "emulsifier_natural",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Naturally derived phospholipid emulsifier; human studies have not shown the microbiome disruption seen with synthetic polysorbates or CMC.",
        source_url: null,
        source_year: null
    },
    {
        code: "E440",
        name: "Pectin",
        aliases: ["pectin", "apple pectin", "citrus pectin", "ins 440", "ins440", "e440"],
        functional_class: "thickener_prebiotic",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "Soluble plant fibre derived from fruit cell walls; fermented by commensal gut bacteria into beneficial short-chain fatty acids.",
        source_url: null,
        source_year: null
    },
    {
        code: "E412",
        name: "Guar Gum",
        aliases: ["guar gum", "ins 412", "ins412", "e412"],
        functional_class: "thickener_fiber",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "established",
        evidence_level: "human",
        impact_summary: "Soluble galactomannan fibre from guar beans; partially hydrolyzed guar gum shows prebiotic tolerance in human trials.",
        source_url: null,
        source_year: null
    },
    {
        code: "E415",
        name: "Xanthan Gum",
        aliases: ["xanthan gum", "ins 415", "ins415", "e415"],
        functional_class: "thickener",
        concern_level: "low",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Fermentation-derived polysaccharide thickener; generally well-tolerated at culinary doses with insufficient evidence of harm.",
        source_url: null,
        source_year: null
    },
    {
        code: "E500",
        name: "Sodium Bicarbonate (Baking Soda)",
        aliases: ["sodium bicarbonate", "baking soda", "sodium hydrogen carbonate", "raising agent (500", "ins 500", "ins500", "e500", "e500ii"],
        functional_class: "raising_agent",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Standard mineral leavening agent; benign with no adverse microbiome impact.",
        source_url: null,
        source_year: null
    },
    {
        code: "E503",
        name: "Ammonium Bicarbonate",
        aliases: ["ammonium bicarbonate", "ammonium hydrogen carbonate", "ins 503", "ins503", "e503", "e503ii"],
        functional_class: "raising_agent",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Baking leavening agent that volatilizes during baking; benign.",
        source_url: null,
        source_year: null
    },
    {
        code: "E501",
        name: "Potassium Carbonate",
        aliases: ["potassium carbonate", "ins 501", "ins501", "e501", "e501i"],
        functional_class: "acidity_regulator",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Mineral acidity regulator used in noodles and cocoa processing; no established microbiome harm.",
        source_url: null,
        source_year: null
    },
    {
        code: "E331",
        name: "Sodium Citrate",
        aliases: ["sodium citrate", "trisodium citrate", "ins 331", "ins331", "e331"],
        functional_class: "acidity_regulator",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Sodium salt of citric acid used as a buffer/acidity regulator; benign.",
        source_url: null,
        source_year: null
    },
    {
        code: "E306",
        name: "Tocopherols (Vitamin E)",
        aliases: ["tocopherols", "mixed tocopherols", "vitamin e", "ins 306", "ins306", "e306", "e307"],
        functional_class: "antioxidant",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Natural Vitamin E antioxidant used to prevent oil rancidity; benign.",
        source_url: null,
        source_year: null
    },
    {
        code: "E160A",
        name: "Beta-Carotene",
        aliases: ["beta-carotene", "beta carotene", "carotenes", "ins 160a", "ins160a", "e160a"],
        functional_class: "color_natural",
        concern_level: "benign",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Plant-derived carotenoid pigment (provitamin A); benign.",
        source_url: null,
        source_year: null
    },
    {
        code: "E960",
        name: "Steviol Glycosides (Stevia)",
        aliases: ["stevia", "steviol glycosides", "rebiana", "ins 960", "ins960", "e960"],
        functional_class: "sweetener_natural",
        concern_level: "low",
        microbiome_penalty: 0,
        evidence_tier: "insufficient",
        evidence_level: "insufficient",
        impact_summary: "Plant-derived non-nutritive sweetener; current human studies show minimal or neutral gut microbiome shifts at typical intake.",
        source_url: null,
        source_year: null
    }
];

function escapeRegex(str) {
    return str.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function normalizeTagToCode(tag) {
    if (!tag || typeof tag !== "string") return "";
    return tag.replace(/^[a-z]{2}:/i, "").trim().toUpperCase();
}

/**
 * Extract unknown/unmapped E-numbers or INS numbers mentioned in ingredientsText
 * or additivesTags so we never silently ignore them.
 */
function extractAllAdditiveCodes(additivesTags = [], ingredientsText = "") {
    const codes = new Set();

    if (Array.isArray(additivesTags)) {
        for (const tag of additivesTags) {
            const norm = normalizeTagToCode(tag);
            if (/^E\d{3,4}[A-Z]?$/i.test(norm)) {
                codes.add(norm);
            }
        }
    }

    if (ingredientsText) {
        const regex = /\b(?:E|INS)\s?-?\s?(\d{3,4}[a-z]?)\b/gi;
        let m;
        while ((m = regex.exec(ingredientsText)) !== null) {
            codes.add(`E${m[1].toUpperCase()}`);
        }
    }

    return Array.from(codes);
}

/**
 * Main additive analysis function.
 */
function analyzeAdditives(additivesTags = [], ingredientsText = "") {
    const lowerText = (ingredientsText || "").toLowerCase();
    const extractedCodes = extractAllAdditiveCodes(additivesTags, ingredientsText);
    const detectedMap = new Map();

    // 1. Match against curated additive catalog
    for (const entry of ADDITIVE_CATALOG) {
        const entryCodeUpper = entry.code.toUpperCase();
        let matched = extractedCodes.includes(entryCodeUpper);

        if (!matched && lowerText) {
            for (const alias of entry.aliases) {
                const pattern = new RegExp(`(?:^|[^a-z0-9])${escapeRegex(alias.toLowerCase())}(?:$|[^a-z0-9])`, "i");
                if (pattern.test(lowerText)) {
                    matched = true;
                    break;
                }
            }
        }

        if (matched && !detectedMap.has(entry.code)) {
            detectedMap.set(entry.code, { ...entry, matched_source: "catalog" });
        }
    }

    // 2. Include any remaining extracted E-numbers not in catalog as neutral/unclassified
    //    (Do NOT penalize an additive merely because it is present!)
    for (const code of extractedCodes) {
        const baseCode = code.replace(/[A-Z]+$/, "");
        if (!detectedMap.has(code) && !detectedMap.has(baseCode)) {
            detectedMap.set(code, {
                code,
                name: `Food Additive ${code}`,
                functional_class: "unclassified_additive",
                concern_level: "low",
                microbiome_penalty: 0,
                evidence_tier: "insufficient",
                evidence_level: "insufficient",
                impact_summary: `Identified via label code (${code}). Insufficient evidence of direct human gut microbiome disruption; not penalized solely for presence.`,
                source_url: null,
                source_year: null,
                matched_source: "label_code"
            });
        }
    }

    const detected = Array.from(detectedMap.values());
    const flagged = detected.filter(a => a.microbiome_penalty > 0 || a.concern_level === "high" || a.concern_level === "moderate");
    const benign = detected.filter(a => !flagged.includes(a));

    return {
        detected,
        flagged,
        benign,
        totalCount: detected.length,
        flaggedCount: flagged.length,
        benignCount: benign.length
    };
}

module.exports = {
    ADDITIVE_CATALOG,
    analyzeAdditives,
    extractAllAdditiveCodes
};
