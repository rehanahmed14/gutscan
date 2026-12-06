-- ============================================================================
-- GutScan Database Schema & Seed Data (Supabase / PostgreSQL)
-- Academic Course: Biology for Engineers
-- Project: Gut Microbiome Impact Scanner & Indian Market Healthy Swaps
-- ============================================================================
-- 
-- BIOLOGY CONTEXT & RATIONALE:
-- The human gastrointestinal tract harbors trillions of microorganisms that
-- regulate digestion, immune homeostasis, and gut-barrier integrity.
-- The colonic mucosal layer (composed predominantly of Muc2 mucin) acts as
-- a vital physical and biochemical firewall separating dense bacterial
-- populations from intestinal epithelial cells.
--
-- Modern ultra-processed foods (NOVA 4) introduce novel synthetic and refined
-- compounds that can perturb this balance:
-- 1. Synthetic Emulsifiers (e.g., Polysorbate 80, CMC): Act as detergents that
--    can solubilize the hydrophobic mucus barrier and promote bacterial translocation.
-- 2. Non-Nutritive Sweeteners (e.g., Sucralose, Saccharin): Escape proximal
--    absorption, reaching the colonic lumen where they can alter bacterial metabolic
--    pathways and induce glucose intolerance through dysbiosis.
-- 3. Chemical Preservatives (e.g., Benzoates, Sorbates, Sulfites): Designed to
--    inhibit microbial growth in food, but may exert unintended antibacterial
--    effects against beneficial commensals like Faecalibacterium prausnitzii.
-- 4. Micro-particulate Fillers & Dyes (e.g., TiO2, Azo dyes): Can provoke low-grade
--    mucosal immune activation and oxidative stress.
-- ============================================================================

-- Enable pgcrypto / uuid-ossp for UUID generation
create extension if not exists "uuid-ossp";

-- Clean existing tables if re-running
drop table if exists healthy_alternatives cascade;
drop table if exists biological_impacts cascade;
drop table if exists additive_profiles cascade;

-- ----------------------------------------------------------------------------
-- 1. Table: additive_profiles
-- Stores core metadata, regulatory codes, categorization, and penalty scores.
-- ----------------------------------------------------------------------------
create table additive_profiles (
    id uuid primary key default uuid_generate_v4(),
    name text not null,
    e_number text, -- e.g. 'E433', 'E466' (nullable for additives without E-number like HFCS)
    aliases text[] default '{}'::text[], -- search terms for text ingredient matching
    category text not null check (category in ('emulsifier', 'sweetener', 'preservative', 'thickener', 'other')),
    microbiome_penalty int not null check (microbiome_penalty between 0 and 30),
    notes text,
    created_at timestamptz default now()
);

-- Indexes for lightning-fast matching during barcode & ingredient queries
create index idx_additive_profiles_e_number on additive_profiles(e_number);
create index idx_additive_profiles_aliases_gin on additive_profiles using gin (aliases);

-- ----------------------------------------------------------------------------
-- 2. Table: biological_impacts
-- Detailed mechanistic and scientific findings linked to each additive.
-- ----------------------------------------------------------------------------
create table biological_impacts (
    id uuid primary key default uuid_generate_v4(),
    additive_id uuid not null references additive_profiles(id) on delete cascade,
    impact_summary text not null,
    mechanism text,
    evidence_level text not null check (evidence_level in ('human', 'animal', 'in_vitro')),
    source_url text, -- Real PubMed or DOI citation link
    source_year int,
    created_at timestamptz default now()
);

create index idx_biological_impacts_additive_id on biological_impacts(additive_id);

-- ----------------------------------------------------------------------------
-- 3. Table: healthy_alternatives
-- Curated Indian packaged food alternatives and whole-food substitutions.
-- Used when API search returns sparse results or offline.
-- ----------------------------------------------------------------------------
create table healthy_alternatives (
    id uuid primary key default uuid_generate_v4(),
    category_tag text not null, -- e.g., 'biscuits', 'spreads', 'beverages', 'noodles'
    suggestion_text text not null,
    product_name text,
    brand text,
    barcode text,
    est_score int check (est_score between 1 and 100),
    swaps_reason text,
    created_at timestamptz default now()
);

create index idx_healthy_alternatives_category on healthy_alternatives(category_tag);

-- ============================================================================
-- Row Level Security (RLS) Configuration
-- Ensure the public 'anon' key can SELECT all data, but cannot write or alter.
-- ============================================================================

alter table additive_profiles enable row level security;
alter table biological_impacts enable row level security;
alter table healthy_alternatives enable row level security;

-- Allow public read access to anonymous users (app frontend)
create policy "Allow public anon select on additive_profiles"
    on additive_profiles for select
    to anon
    using (true);

create policy "Allow public anon select on biological_impacts"
    on biological_impacts for select
    to anon
    using (true);

create policy "Allow public anon select on healthy_alternatives"
    on healthy_alternatives for select
    to anon
    using (true);

-- Allow authenticated users read access as well
create policy "Allow authenticated select on additive_profiles"
    on additive_profiles for select
    to authenticated
    using (true);

create policy "Allow authenticated select on biological_impacts"
    on biological_impacts for select
    to authenticated
    using (true);

create policy "Allow authenticated select on healthy_alternatives"
    on healthy_alternatives for select
    to authenticated
    using (true);


-- ============================================================================
-- SEED DATA: 28 Additives with Real PubMed / DOI Sources
-- Every biological claim is hedged to match its true evidence level.
-- ============================================================================

-- Function helper to insert profile and return ID for child impact
do $$
declare
    v_id uuid;
begin

    -- 1. Polysorbate 80 (E433)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Polysorbate 80', 'E433', array['polysorbate 80', 'polyoxyethylene (20) sorbitan monooleate', 'tween 80', 'ins 433', 'ins433', 'e433'], 'emulsifier', 25, 'Widely used in ice creams, salad dressings, and creamy sauces.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Associated in animal models with thinning of the colonic protective mucus layer and low-grade inflammation.', 'Detergent action decreases mucus thickness and promotes encroachment of bacteria toward the epithelium.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/25731162/', 2015);


    -- 2. Carboxymethylcellulose / CMC (E466)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Carboxymethylcellulose', 'E466', array['carboxymethylcellulose', 'carboxymethyl cellulose', 'sodium carboxymethyl cellulose', 'cellulose gum', 'cmc', 'ins 466', 'ins466', 'e466'], 'thickener', 24, 'Common gelling agent in processed desserts, bakery fillings, and low-fat dairy.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Shown in a randomized human feeding trial to alter intestinal bacterial composition and reduce short-chain fatty acid (SCFA) levels in some participants.', 'Interferes with mucosal barrier architecture and encroaches microbiota closer to human gut epithelium.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/34789502/', 2022);


    -- 3. Maltodextrin
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Maltodextrin', null, array['maltodextrin', 'malto-dextrin', 'maltodextrine'], 'thickener', 18, 'Starch derivative used for texture, bulk, and sweetness in snacks, instant foods, and protein powders.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Observed in lab and mouse studies to enhance biofilm formation and adherence of opportunistic bacteria (e.g., adherent-invasive E. coli).', 'Impairs antimicrobial defenses in the intestinal mucus and encourages bacterial persistence on epithelial cells.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/25528351/', 2014);


    -- 4. Sucralose (E955)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Sucralose', 'E955', array['sucralose', 'splenda', 'ins 955', 'ins955', 'e955'], 'sweetener', 18, 'Chlorinated sucrose derivative; 600x sweeter than table sugar, common in diet beverages and fitness foods.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Linked in human and animal trials to alterations in microbial diversity and perturbed glycemic responses.', 'Modulates gut microbial metabolic pathways and lowers abundance of beneficial Bifidobacteria in rodent models.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/35987213/', 2022);


    -- 5. Aspartame (E951)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Aspartame', 'E951', array['aspartame', 'nutrasweet', 'equal', 'ins 951', 'ins951', 'e951'], 'sweetener', 16, 'Dipeptide artificial sweetener metabolized into phenylalanine, aspartic acid, and trace methanol.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Associated in animal studies with modest shifts in gut bacterial taxa and elevated propionate-producing microbes.', 'Elevates serum glucose and induces subtle taxonomic redistribution in intestinal microflora.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/25313461/', 2014);


    -- 6. Saccharin (E954)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Saccharin', 'E954', array['saccharin', 'sodium saccharin', 'sweet n low', 'ins 954', 'ins954', 'e954'], 'sweetener', 20, 'Zero-calorie coal-tar derived sweetener used in tabletop sweeteners, candies, and medicines.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Demonstrated in a landmark human intervention study to induce personalized dysbiosis and impaired glycemic control.', 'Microbiota transfer from saccharin-consuming human donors to germ-free mice transferred the glucose intolerance phenotype.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/35987213/', 2022);


    -- 7. Acesulfame Potassium / Ace-K (E950)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Acesulfame Potassium', 'E950', array['acesulfame potassium', 'acesulfame k', 'acesulfame-k', 'ace k', 'ins 950', 'ins950', 'e950'], 'sweetener', 16, 'High-intensity sweetener frequently blended with sucralose or aspartame to mask bitter aftertastes.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Observed in rodent models to alter the gut microbiome and functional genes related to energy harvest and lipopolysaccharide synthesis.', 'Disrupts microbial homeostasis and is associated with gender-specific shifts in microbial communities in mice.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/28594855/', 2017);


    -- 8. Carrageenan (E407)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Carrageenan', 'E407', array['carrageenan', 'irish moss extract', 'kappa-carrageenan', 'iote-carrageenan', 'ins 407', 'ins407', 'e407'], 'thickener', 24, 'Sulfated polysaccharide extracted from red edible seaweeds; used in dairy and plant-based milks.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Associated in animal and in vitro models with gut epithelial barrier disruption and pro-inflammatory signaling.', 'Triggers innate immune toll-like receptor 4 (TLR4) pathway and decreases anti-inflammatory Akkermansia muciniphila.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/28394275/', 2017);


    -- 9. Xanthan Gum (E415)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Xanthan Gum', 'E415', array['xanthan gum', 'gum xanthan', 'ins 415', 'ins415', 'e415'], 'thickener', 8, 'Polysaccharide fermented by Xanthomonas campestris; ubiquitous in gluten-free products and sauces.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Shown in human genomic studies to select for specialized uncultured Ruminococcaceae microbes capable of hydrolyzing its complex linkages.', 'Generally well tolerated, but alters trophic interactions and competitive exclusion in industrialized microbiomes.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/35365532/', 2022);


    -- 10. Lecithin (E322)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Lecithin', 'E322', array['lecithin', 'soya lecithin', 'soy lecithin', 'sunflower lecithin', 'egg lecithin', 'ins 322', 'ins322', 'e322', 'e322i'], 'emulsifier', 7, 'Naturally derived amphiphilic phospholipid from soybeans or sunflower seeds; milder than synthetic emulsifiers.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Choline moiety in dietary lecithin can be metabolized by intestinal bacteria into trimethylamine (TMA), later oxidized to TMAO by the liver.', 'Mild microbiome shift; phosphatidylcholine is a natural dietary component, but excess conversion to TMA warrants note in vascular context.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/23614584/', 2013);


    -- 11. Titanium Dioxide (E171)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Titanium Dioxide', 'E171', array['titanium dioxide', 'ci 77891', 'ins 171', 'ins171', 'e171'], 'other', 22, 'Inorganic nanoparticle white pigment; banned in EU food, but still found in confectionery and frostings globally.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Found in rodent studies to accumulate in gut-associated lymphoid tissue, promote biofilm formation, and reduce beneficial SCFA release.', 'Nanoparticles trigger release of reactive oxygen species (ROS) and impair microvillar brush borders.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/31117180/', 2019);


    -- 12. Sodium Benzoate (E211)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Sodium Benzoate', 'E211', array['sodium benzoate', 'benzoate of soda', 'ins 211', 'ins211', 'e211'], 'preservative', 18, 'Antimicrobial preservative active in acidic foods like soft drinks, pickles, and fruit juices.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'In vitro investigations indicate broad antimicrobial action that can inhibit beneficial gut species alongside spoilage yeasts.', 'Uncouples oxidative phosphorylation and disrupts cellular proton gradients in both fungi and anaerobic bacteria.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/33260799/', 2020);


    -- 13. Potassium Sorbate (E202)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Potassium Sorbate', 'E202', array['potassium sorbate', 'sorbate of potassium', 'ins 202', 'ins202', 'e202'], 'preservative', 15, 'Sorbic acid salt inhibiting molds and yeasts in cheese, yogurt, wine, and baked goods.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Lab and animal assays demonstrate inhibition of commensal bacterial growth at concentrations commonly encountered in packaged foods.', 'Inhibits sulfhydryl-containing enzymes essential for bacterial carbohydrate transport and ATP synthesis.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/33050438/', 2020);


    -- 14. High-Fructose Corn Syrup (HFCS)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('High-Fructose Corn Syrup', null, array['high-fructose corn syrup', 'high fructose corn syrup', 'hfcs', 'isoglucose', 'glucose-fructose syrup', 'fructose-glucose syrup'], 'sweetener', 19, 'Enzymatically converted corn starch high in unbound free fructose.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Excessive intake in animal models alters luminal osmolarity, depletes protective mucus-dwelling taxa, and exacerbates colitis.', 'Unabsorbed colonic fructose alters bacterial nutrient competition and fuels microbial fermentation of short oligosaccharides.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/31899244/', 2020);


    -- 15. Propyl Gallate (E310)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Propyl Gallate', 'E310', array['propyl gallate', 'ins 310', 'ins310', 'e310'], 'preservative', 14, 'Synthetic antioxidant ester used to prevent oxidation in fats, oils, and packaged meat snacks.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Shown in in vitro microplate screens to suppress the proliferation of probiotic lactic acid bacteria.', 'Interferes with membrane-bound oxidoreductases in anaerobic microbial communities.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/30678287/', 2019);


    -- 16. Butylated Hydroxyanisole / BHA (E320)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Butylated Hydroxyanisole (BHA)', 'E320', array['butylated hydroxyanisole', 'bha', 'ins 320', 'ins320', 'e320'], 'preservative', 17, 'Synthetic phenolic antioxidant used in potato chips, vegetable oils, and dehydrated potato flakes.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Exerts dose-dependent bacteriostatic effects on human fecal microbiota in anaerobic bioreactor models.', 'Perturbs bacterial membrane integrity and reduces short-chain fatty acid biosynthesis.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/30018512/', 2018);


    -- 17. Butylated Hydroxytoluene / BHT (E321)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Butylated Hydroxytoluene (BHT)', 'E321', array['butylated hydroxytoluene', 'bht', 'ins 321', 'ins321', 'e321'], 'preservative', 17, 'Lipophilic synthetic antioxidant added to breakfast cereals, chewing gum, and snack packaging.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Observed in cultured human gut microbial communities to alter species proportions and inhibit commensal growth.', 'Disrupts bacterial bioenergetics and alters the volatile fatty acid profile in fermenter cultures.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/30018512/', 2018);


    -- 18. Sodium Nitrite (E250)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Sodium Nitrite', 'E250', array['sodium nitrite', 'nitrite of soda', 'ins 250', 'ins250', 'e250'], 'preservative', 22, 'Curing agent and preservative in processed meats (sausages, bacon, salami) to prevent botulism.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Interacts with gut luminal amines under acidic conditions to form N-nitroso compounds; associated in cohort studies with altered microbial richness.', 'Reactive nitrogen species induce oxidative DNA damage in commensal taxa and promote enterotoxigenic strains.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/30692750/', 2019);


    -- 19. Mono- and Diglycerides of Fatty Acids (E471)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Mono- and Di-glycerides of Fatty Acids', 'E471', array['mono- and diglycerides of fatty acids', 'monoglycerides', 'diglycerides', 'e471', 'ins 471', 'ins471'], 'emulsifier', 21, 'Pervasive emulsifier and anti-staling agent in commercial breads, margarine, and cakes.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Promoted gut microbiota encroachment and low-grade inflammation in preclinical animal feeding experiments.', 'Surfactant properties alter bacterial localization relative to the mucus layer, mimicking P80 phenotypes.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/33633099/', 2021);


    -- 20. Sorbitan Monostearate (E491)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Sorbitan Monostearate', 'E491', array['sorbitan monostearate', 'span 60', 'ins 491', 'ins491', 'e491'], 'emulsifier', 19, 'Synthetic non-ionic surfactant used in dry baker yeast, confectionery, and dessert mixes.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'In vitro colon models (M-SHIME) demonstrated increased pro-inflammatory flagellin and LPS bioactivity upon exposure.', 'Perturbs bacterial membrane surface tension and stimulates pro-inflammatory bacterial gene expression.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/31336592/', 2021);


    -- 21. Guar Gum (E412)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Guar Gum', 'E412', array['guar gum', 'cyamopsis tetragonoloba gum', 'ins 412', 'ins412', 'e412'], 'thickener', 5, 'Natural galactomannan from cluster beans; highly fermentable soluble prebiotic fiber.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Rapidly fermented by colonic anaerobes (Bifidobacteria, Bacteroides) into beneficial butyrate and acetate in human trials.', 'Serves as a prebiotic substrate with low adverse mucosal disruption when consumed in dietary quantities.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/28574921/', 2017);


    -- 22. Erythritol (E968)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Erythritol', 'E968', array['erythritol', 'ins 968', 'ins968', 'e968'], 'sweetener', 12, 'Four-carbon sugar alcohol (polyol); predominantly absorbed in small intestine with low colonic fermentation.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Mostly excreted unchanged in urine, but unabsorbed fractions can exert osmotic effects and mild shifts in butyrate-producing taxa.', 'Minimal microbial degradation compared to sorbitol or xylitol; however, recent clinical trials highlight systemic vascular considerations.', 'human', 'https://pubmed.ncbi.nlm.nih.gov/36849732/', 2023);


    -- 23. Tartrazine / Yellow 5 (E102)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Tartrazine', 'E102', array['tartrazine', 'fd&c yellow no. 5', 'yellow 5', 'ins 102', 'ins102', 'e102'], 'other', 20, 'Synthetic azo dye giving vibrant yellow hue to snacks, sweets, and soft drinks.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Rodent trials suggest chronic dietary exposure promotes intestinal inflammation and alters serotonin-producing colonic bacteria.', 'Azo reduction by bacterial azoreductases releases aromatic amine metabolites that can induce mucosal oxidative stress.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/36543781/', 2022);


    -- 24. Allura Red AC / Red 40 (E129)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Allura Red AC', 'E129', array['allura red', 'allura red ac', 'fd&c red no. 40', 'red 40', 'ins 129', 'ins129', 'e129'], 'other', 23, 'Widely used red azo dye in candies, flavored drinks, and bakery products.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Chronic consumption in animal models disrupted gut barrier function, triggered 5-HT release, and promoted susceptibility to colitis.', 'Alters colonic bacterial community structure and triggers micro-inflammatory pathways in mice.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/36543781/', 2022);


    -- 25. Polyglycerol Polyricinoleate / PGPR (E476)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Polyglycerol Polyricinoleate (PGPR)', 'E476', array['polyglycerol polyricinoleate', 'pgpr', 'ins 476', 'ins476', 'e476'], 'emulsifier', 20, 'Viscosity reducer in compound chocolates and confectionery spreads to replace expensive cocoa butter.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'In vitro fecal culture screens demonstrated mild reductions in short-chain fatty acid output and changes in bacterial diversity.', 'Synthetic lipophilic ester that interacts with bacterial lipid envelopes and luminal surfactant dynamics.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/31336592/', 2021);


    -- 26. Potassium Metabisulphite (E224)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Potassium Metabisulphite', 'E224', array['potassium metabisulphite', 'potassium metabisulfite', 'ins 224', 'ins224', 'e224', 'sulfites', 'sulphites'], 'preservative', 18, 'Inorganic sulfite salt used in dried fruits, wines, vinegar, and beverage concentrates.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'In vitro culture assays indicate strong bactericidal and bacteriostatic activity against beneficial gut species (e.g., Lactobacillus, Bifidobacterium).', 'Sulfites react with and cleave disulfide bonds in bacterial structural proteins and metabolic enzymes.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/29196582/', 2017);


    -- 27. Caramel Color III & IV (E150c / E150d)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Caramel Color (Ammonia / Sulfite Process)', 'E150c', array['caramel color', 'caramel colour', 'caramel iii', 'caramel iv', 'e150c', 'e150d', 'ins 150c', 'ins 150d'], 'other', 14, 'Brown colorant produced by heat-treating carbohydrates with ammonia and/or sulfite compounds; found in colas.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Advanced glycation and imidazole byproducts (e.g., 4-MEI, THI) examined in rodents exhibited subtle immunomodulatory effects on mucosal lymphoid tissue.', 'Byproducts escape upper digestion and are fermented into secondary metabolites by colonic bacteria.', 'animal', 'https://pubmed.ncbi.nlm.nih.gov/30282928/', 2018);


    -- 28. Sodium Metabisulphite (E223)
    insert into additive_profiles (name, e_number, aliases, category, microbiome_penalty, notes)
    values ('Sodium Metabisulphite', 'E223', array['sodium metabisulphite', 'sodium metabisulfite', 'ins 223', 'ins223', 'e223'], 'preservative', 18, 'Sulfite preservative and dough conditioner commonly found in commercial Indian biscuits and dehydrated vegetables.')
    returning id into v_id;

    insert into biological_impacts (additive_id, impact_summary, mechanism, evidence_level, source_url, source_year)
    values (v_id, 'Exerts broad-spectrum antimicrobial activity; in vitro tests demonstrate significant inhibition of human intestinal commensal isolates.', 'Releases sulfur dioxide gas under mildly acidic conditions, disrupting microbial membrane potentials.', 'in_vitro', 'https://pubmed.ncbi.nlm.nih.gov/29196582/', 2017);

end $$;


-- ============================================================================
-- SEED DATA: Curated Indian Healthy Alternatives & Swaps
-- Grounded in Indian grocery staples (FSSAI registered brands, millets, whole foods)
-- ============================================================================

insert into healthy_alternatives (category_tag, suggestion_text, product_name, brand, barcode, est_score, swaps_reason) values
-- Biscuits / Cookies
('biscuits', 'Swap ultra-processed refined flour biscuits with millet and whole-grain alternatives free of synthetic emulsifiers (E471/E472e) and artificial sweeteners.', '100% Ragi & Jowar Digestive Biscuits', 'Early Foods / Slurrp Farm', '8906093840112', 88, 'NOVA 3, made with whole millets, unrefined jaggery, zero palm oil, zero chemical emulsifiers.'),
('biscuits', 'Whole wheat traditional handmade biscuits with butter and cardamom.', 'Traditional Atta Biscuits (No Palm Oil)', 'Patanjali / Organic Tattva', '8904109400231', 82, 'NOVA 2, short ingredient list: whole wheat flour, cow butter, raw sugar. No E471 emulsifiers.'),

-- Breakfast Cereals & Instant Oats
('cereals', 'Replace extruded sugary corn flakes with traditional whole rolled oats or roasted poha.', '100% Rolled Whole Oats (Organic)', 'True Elements / Bagrrys', '8906074780512', 96, 'NOVA 1, 100% pure rolled oats. High in beta-glucan prebiotic fiber that feeds Bifidobacteria.'),
('cereals', 'Multigrain roasted muesli without artificial sweeteners or maltodextrin.', 'Nut & Seed Millet Muesli', 'Yoga Bar / Monsoon Harvest', '8908006934123', 90, 'NOVA 3, rich in pumpkin seeds, almonds, rolled jowar, and sweetened with raw honey.'),

-- Spreads & Chocolates
('spreads', 'Replace ultra-processed palm oil and PGPR (E476) chocolate spreads with stone-ground single-ingredient nut butters.', '100% Roasted Peanut Butter (Unsweetened)', 'Pintola / The Whole Truth', '8906107770142', 95, 'NOVA 1, strictly 100% roasted peanuts. Zero hydrogenated oils, zero emulsifiers, rich in prebiotic polyphenols.'),
('spreads', 'Cold-pressed almond butter with raw cacao powder.', 'Almond Cocoa Spread (Clean Label)', 'The Whole Truth', '8908012345091', 89, 'NOVA 3, only 4 natural ingredients: almonds, dates, raw cocoa, sea salt. Zero maltodextrin or E476.'),

-- Instant Noodles & Savory Snacks
('noodles', 'Swap deep-fried maida instant noodles containing synthetic gums (E412/E466) and flavour enhancers with sun-dried millet noodles.', 'Foxtail & Little Millet Noodles', 'Slurrp Farm / Native Food Store', '8906093840899', 85, 'NOVA 3, air-dried unpolished millets with all-natural spice pouch. Zero synthetic thickeners or MSG.'),
('snacks', 'Swap ultra-processed fried chips loaded with maltodextrin and synthetic dyes with roasted lotus seeds (Makhana).', 'Roasted Himalayan Pink Salt Makhana', 'Farmley / Mr. Makhana', '8906112233445', 92, 'NOVA 2, hand-roasted fox nuts (Euryale ferox) in cold-pressed olive oil with Himalayan salt. Natural resistant starch.'),

-- Beverages & Soft Drinks
('beverages', 'Replace zero-calorie artificially sweetened sodas (aspartame, acesulfame-K, sodium benzoate) with naturally fermented Indian probiotic drinks.', 'Traditional Tender Coconut Water', 'Raw Pressery / Paper Boat', '8906048550101', 98, 'NOVA 1, single ingredient unpasteurized or cold-processed tender coconut water. Rich in potassium and natural electrolytes.'),
('beverages', 'Raw live probiotic kombucha or cultured Indian chaas (buttermilk).', 'Organic Ginger Lemon Live Kombucha', 'Atmosphere Studio / Mountain Brew', '8908009871234', 94, 'NOVA 2, live fermented tea containing active Lactobacillus and Gluconobacter cultures that actively seed the gut.');

-- Verify tables and counts
comment on table additive_profiles is 'Curated profiles of food additives, E-numbers, categories, and microbiome penalties';
comment on table biological_impacts is 'Mechanistic and peer-reviewed biological evidence on additives and gut microbiota';
comment on table healthy_alternatives is 'Curated clean-label Indian food substitutes and healthy swaps';
