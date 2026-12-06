import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# 1. Load the official MVJ template
template_path = "C:/Users/rehan/.gemini/antigravity/brain/33aac440-7d42-4e27-b526-68816cec96b8/.user_uploaded/media_1792013425585_3cee1197.pptx"
prs = Presentation(template_path)

# Palette definitions matching MVJ College of Engineering branding
MVJ_RED = RGBColor(195, 55, 38)       # #C33726 Official MVJ Crimson
MVJ_DARK = RGBColor(139, 32, 20)      # #8B2014 MVJ Deep Maroon
MVJ_ORANGE = RGBColor(241, 139, 23)   # #F18B17 Official MVJ Orange Accent
NAVY = RGBColor(30, 58, 138)          # #1E3A8A Classic Navy Blue
DARK_GRAY = RGBColor(15, 23, 42)      # #0F172A Primary text
BODY_GRAY = RGBColor(71, 85, 105)     # #475569 Body text
MUTED_GRAY = RGBColor(100, 116, 139)  # #64748B Secondary text
WHITE = RGBColor(255, 255, 255)
CARD_BG = RGBColor(248, 250, 252)     # #F8FAFC
CARD_BORDER = RGBColor(226, 232, 240) # #E2E8F0
RED_ACCENT = RGBColor(220, 38, 38)    # #DC2626
LIGHT_RED = RGBColor(254, 242, 242)   # #FEF2F2
BORDER_RED = RGBColor(252, 165, 165)
GREEN = RGBColor(16, 185, 129)        # #10B981 Success green
LIGHT_GREEN = RGBColor(240, 253, 244) # #F0FDF4
BORDER_GREEN = RGBColor(187, 247, 208)
BLUE = RGBColor(2, 132, 199)          # #0284C7
LIGHT_BLUE = RGBColor(240, 249, 255)
BORDER_BLUE = RGBColor(186, 230, 253)
PURPLE = RGBColor(126, 34, 206)       # #7E22CE
LIGHT_PURPLE = RGBColor(250, 245, 255)
BORDER_PURPLE = RGBColor(233, 213, 255)

# Purge any rogue template shapes like lone '14' or '11'
for slide in prs.slides:
    for shape in list(slide.shapes):
        if shape.has_text_frame:
            t = shape.text.strip()
            if t in ["14", "11", "12", "13", "10", "15", "16"]:
                sp = shape._element
                sp.getparent().remove(sp)

def add_template_framing(slide, title_text, category_text="GUTSCAN AI • TECHNICAL SPECIFICATION"):
    """Adds the authentic MVJ template header, upper border line, down border line, and logo."""
    # Category Eyebrow
    eb_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(12.0), Inches(0.32))
    tf_eb = eb_box.text_frame
    tf_eb.word_wrap = True
    tf_eb.margin_left = tf_eb.margin_top = tf_eb.margin_right = tf_eb.margin_bottom = 0
    p_eb = tf_eb.paragraphs[0]
    p_eb.text = category_text
    p_eb.font.name = "Arial"
    p_eb.font.size = Pt(9.5)
    p_eb.font.bold = True
    p_eb.font.color.rgb = MVJ_RED
    
    # Title
    t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.68), Inches(12.0), Inches(0.75))
    tf_t = t_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = "❖  " + title_text
    p_t.font.name = "Arial"
    p_t.font.size = Pt(25)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY

    # UPPER BORDER LINE (MVJ Red accent line running across slide below header)
    upper_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.50), Inches(16.18), Inches(0.04))
    upper_line.fill.solid()
    upper_line.fill.fore_color.rgb = MVJ_RED
    upper_line.line.fill.background()

    # DOWN BORDER LINE (MVJ Red accent line running across slide above footer)
    down_line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(8.65), Inches(16.18), Inches(0.035))
    down_line.fill.solid()
    down_line.fill.fore_color.rgb = MVJ_RED
    down_line.line.fill.background()

    # MVJ Logo at top right
    if os.path.exists("mvj_logo.png"):
        slide.shapes.add_picture("mvj_logo.png", Inches(13.8), Inches(0.32), width=Inches(3.18))


# =============================================================================
# SLIDE 1: TITLE SLIDE (prs.slides[0]) - WITH REAL STUDENTS, GUIDE & DEPARTMENT
# =============================================================================
s0 = prs.slides[0]

# Upper Border Line below the centered MVJ logo & Autonomous Institution text
upper_line0 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.50), Inches(16.18), Inches(0.04))
upper_line0.fill.solid()
upper_line0.fill.fore_color.rgb = MVJ_RED
upper_line0.line.fill.background()

# Title and Subtitle Box
t_box = s0.shapes.add_textbox(Inches(0.8), Inches(2.65), Inches(16.18), Inches(1.75))
tf0 = t_box.text_frame
tf0.word_wrap = True
tf0.margin_left = tf0.margin_top = tf0.margin_right = tf0.margin_bottom = 0

p0 = tf0.paragraphs[0]
p0.text = "GUTSCAN AI"
p0.font.name = "Arial"
p0.font.size = Pt(36)
p0.font.bold = True
p0.font.color.rgb = MVJ_RED

p0_sub = tf0.add_paragraph()
p0_sub.text = "Evidence-Weighted Gut Microbiome Food Additive Intelligence & Clean Indian Alternatives Platform"
p0_sub.font.name = "Arial"
p0_sub.font.size = Pt(16.5)
p0_sub.font.bold = True
p0_sub.font.color.rgb = NAVY

p0_desc = tf0.add_paragraph()
p0_desc.text = "A Mobile-First Architectural Framework for Molecular Xenobiotic Additive Audit, Mucosal Risk Quantification, and Real-Time FSSAI Alternative Mapping"
p0_desc.font.name = "Arial"
p0_desc.font.size = Pt(11.5)
p0_desc.font.color.rgb = BODY_GRAY

# Section Divider Line
mid_line0 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(4.50), Inches(16.18), Inches(0.025))
mid_line0.fill.solid()
mid_line0.fill.fore_color.rgb = CARD_BORDER
mid_line0.line.fill.background()

# LEFT PANEL: SUBMITTED BY (5 REAL MEMBERS WITH EXACT USN)
panel_left = s0.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.72), Inches(8.35), Inches(3.72))
panel_left.fill.solid()
panel_left.fill.fore_color.rgb = CARD_BG
panel_left.line.color.rgb = CARD_BORDER
panel_left.line.width = Pt(1.5)

tf_l = panel_left.text_frame
tf_l.word_wrap = True
tf_l.margin_left = tf_l.margin_right = Inches(0.35)
tf_l.margin_top = Inches(0.22)

p_l_head = tf_l.paragraphs[0]
p_l_head.text = "SUBMITTED BY:"
p_l_head.font.name = "Arial"
p_l_head.font.size = Pt(13)
p_l_head.font.bold = True
p_l_head.font.color.rgb = MVJ_RED

students = [
    ("1.  Shreedeep K Rai", "USN:  1MJ25CG039"),
    ("2.  Rehan Ahmed",     "USN:  1MJ25CG032"),
    ("3.  Prajwal Nayak",   "USN:  1MJ25CG025"),
    ("4.  Raghavendra Raju Naik", "USN:  1MJ25CG030"),
    ("5.  Nikhil Hegde",    "USN:  1MJ25CG020")
]

for name, usn in students:
    p_mem = tf_l.add_paragraph()
    p_mem.text = f"{name:<34} {usn}"
    p_mem.font.name = "Arial"
    p_mem.font.size = Pt(11.5)
    p_mem.font.bold = False
    p_mem.font.color.rgb = DARK_GRAY

# RIGHT PANEL: UNDER THE GUIDANCE OF & DEPARTMENT INFO
panel_right = s0.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.40), Inches(4.72), Inches(7.58), Inches(3.72))
panel_right.fill.solid()
panel_right.fill.fore_color.rgb = WHITE
panel_right.line.color.rgb = CARD_BORDER
panel_right.line.width = Pt(1.5)

tf_r = panel_right.text_frame
tf_r.word_wrap = True
tf_r.margin_left = tf_r.margin_right = Inches(0.35)
tf_r.margin_top = Inches(0.22)

p_r_head = tf_r.paragraphs[0]
p_r_head.text = "UNDER THE GUIDANCE OF:"
p_r_head.font.name = "Arial"
p_r_head.font.size = Pt(13)
p_r_head.font.bold = True
p_r_head.font.color.rgb = MVJ_RED

p_g_name = tf_r.add_paragraph()
p_g_name.text = "Dr. G Prathapkumar"
p_g_name.font.name = "Arial"
p_g_name.font.size = Pt(13.5)
p_g_name.font.bold = True
p_g_name.font.color.rgb = DARK_GRAY

p_g_desig = tf_r.add_paragraph()
p_g_desig.text = "Associate Professor / Project Guide\nDepartment of Computer Science and Design\n"
p_g_desig.font.name = "Arial"
p_g_desig.font.size = Pt(11)
p_g_desig.font.color.rgb = BODY_GRAY

p_dept_head = tf_r.add_paragraph()
p_dept_head.text = "DEPARTMENT OF COMPUTER SCIENCE AND DESIGN"
p_dept_head.font.name = "Arial"
p_dept_head.font.size = Pt(11.5)
p_dept_head.font.bold = True
p_dept_head.font.color.rgb = NAVY

p_dept_addr = tf_r.add_paragraph()
p_dept_addr.text = "MVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067\nAcademic Year 2025 – 2026"
p_dept_addr.font.name = "Arial"
p_dept_addr.font.size = Pt(10)
p_dept_addr.font.color.rgb = BODY_GRAY

# Down Border Line on Title Slide
down_line0 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(8.65), Inches(16.18), Inches(0.035))
down_line0.fill.solid()
down_line0.fill.fore_color.rgb = MVJ_RED
down_line0.line.fill.background()


# =============================================================================
# SLIDE 2: PROBLEM STATEMENT (prs.slides[1])
# =============================================================================
s1 = prs.slides[1]
add_template_framing(s1, "The Problem + Why Current Tools Fail", "PROBLEM FORMULATION & CLINICAL NEED")

p_banner = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.68), Inches(16.18), Inches(1.05))
p_banner.fill.solid()
p_banner.fill.fore_color.rgb = LIGHT_RED
p_banner.line.color.rgb = BORDER_RED
p_banner.line.width = Pt(1.5)
tf = p_banner.text_frame
tf.word_wrap = True
tf.margin_left = tf.margin_right = Inches(0.25)
tf.margin_top = Inches(0.12)
p = tf.paragraphs[0]
p.text = "Problem Formulation: Over 70% of commercial packaged foods incorporate synthetic amphiphilic emulsifiers, non-nutritive sweeteners, and chemical stabilizers (FSSAI INS / EU E-numbers). Preclinical and human clinical data confirm these additives solubilize the intestinal MUC2 protective mucus layer, inducing gut dysbiosis and micro-inflammation. Current dietary tools completely fail to quantify this molecular toxicity."
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = RED_ACCENT

ps_cards = [
    ("❌ Fragmented & Macro-Centric Dietary Myopia", 
     "Existing consumer platforms (MyFitnessPal, HealthifyMe) exclusively compute caloric intake and macronutrient splits (Carbohydrates, Fats, Proteins). They completely ignore non-caloric xenobiotics that trigger systemic mucosal degradation."),
    
    ("❌ Stealth Emulsifiers & MUC2 Degradation", 
     "Additives such as Polysorbate-80 (E433), Carboxymethylcellulose (E466), and PGPR (E476) act as detergents, reducing mucus thickness by up to 50% and facilitating direct bacterial translocation into epithelial tissue."),
    
    ("❌ Deterministic Absence in Generative AI", 
     "Generic Large Language Models (ChatGPT, Claude) lack verifiable biochemical databases. When queried, they produce non-deterministic hallucinations, cannot parse complex ingredient labels, and lack clinical evidence weighting."),
    
    ("❌ Indian Retail & Barcode Disconnect", 
     "Western barcode tools (Yuka, Open Food Facts raw) possess negligible coverage of Indian EAN-13 barcodes (prefix 890). Furthermore, their alternative engines suggest expensive European products rather than affordable Indian whole foods.")
]

grid_w = Inches(7.94)
grid_h = Inches(2.65)
x_coords = [Inches(0.8), Inches(9.04)]
y_coords = [Inches(2.95), Inches(5.80)]

for idx, (title, desc) in enumerate(ps_cards):
    x = x_coords[idx % 2]
    y = y_coords[idx // 2]
    card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, grid_h)
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.25)
    
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(14)
    p_t.font.bold = True
    p_t.font.color.rgb = DARK_GRAY
    
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 3: LITERATURE SURVEY & RESEARCH FOUNDATION (prs.slides[2])
# =============================================================================
s2 = prs.slides[2]
add_template_framing(s2, "Literature Survey & Scientific Foundation", "ACADEMIC LITERATURE REVIEW & RESEARCH FOUNDATION")

lit_banner = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.68), Inches(16.18), Inches(0.85))
lit_banner.fill.solid()
lit_banner.fill.fore_color.rgb = LIGHT_BLUE
lit_banner.line.color.rgb = BORDER_BLUE
lit_banner.line.width = Pt(1.5)
tf = lit_banner.text_frame
tf.word_wrap = True
tf.margin_left = tf.margin_right = Inches(0.25)
tf.margin_top = Inches(0.12)
p = tf.paragraphs[0]
p.text = "Research Foundation: GutScan AI is firmly grounded in peer-reviewed clinical gastroenterology and microbiota sequencing literature. The scoring weights directly translate findings from the following foundational studies into an algorithmic audit:"
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = BLUE

lit_cards = [
    ("📄 Chassaing et al. — Nature (2015)",
     "Title: Dietary emulsifiers impact mouse gut microbiota promoting colitis and metabolic syndrome.\n"
     "Key Finding: Demonstrated that common emulsifiers (Polysorbate-80, Carboxymethylcellulose) directly alter microbial species composition, reduce MUC2 mucus layer thickness by ~50%, and enable bacterial encroachment onto gut epithelium.\n"
     "GutScan Impact: Direct 15-20 point hazard penalty and Tier-2 evidence rating for synthetic emulsifier tags."),

    ("📄 Suez et al. — Cell (2022)",
     "Title: Personalized microbiome-dependent effects of non-nutritive sweeteners on human glucose tolerance.\n"
     "Key Finding: Randomized double-blind clinical trial showing saccharin and sucralose induce distinct gut microbiome and metabolomic shifts, directly impairing glycemic response in human subjects.\n"
     "GutScan Impact: Tier-1 clinical human evidence weight (1.0) applied to sucralose, aspartame, and acesulfame-K."),

    ("📄 Viennois et al. — Cancer Research (2017)",
     "Title: Dietary emulsifier-induced low-grade inflammation promotes colon carcinogenesis.\n"
     "Key Finding: Chronic exposure to dietary emulsifiers caused low-grade mucosal inflammation, altered bacterial composition, and substantially accelerated colorectal tumor development in murine models.\n"
     "GutScan Impact: Justified strict hazard flags on recurring additive cocktails and ultra-processed food pairings."),

    ("📄 Monteiro et al. — Public Health Nutrition (2019) & FSSAI Standards",
     "Title: The UN Decade of Nutrition and the NOVA food classification framework.\n"
     "Key Finding: Defined ultra-processed foods (NOVA 4) characterized by industrial formulation substances with 5+ ingredients. Mapped to Indian FSSAI Food Safety & Standards (Food Products Additives) Regulations 2011.\n"
     "GutScan Impact: Baseline NOVA 4 risk deductions and Indian INS number regex mapping engine.")
]

for idx, (title, desc) in enumerate(lit_cards):
    x = x_coords[idx % 2]
    y = y_coords[idx // 2]
    card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, grid_h)
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.20)
    
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY
    
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11)
    p_d.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 4: PROJECT OBJECTIVES & TECHNICAL SCOPE (prs.slides[3])
# =============================================================================
s3 = prs.slides[3]
add_template_framing(s3, "Project Objectives & Technical Scope", "METHODOLOGICAL GOALS & ENGINEERING MILESTONES")

obj_cards = [
    ("🎯 Objective 1 — Multi-Symbology Ingestion & Hardware Acceleration",
     "Develop a zero-latency, hardware-accelerated camera barcode ingestion pipeline supporting 10 barcode symbologies (EAN-13, EAN-8, UPC-A, Code-128) optimized for the Indian retail ecosystem. Implement client-side canvas downscaling and automated OCR.space cloud vision fallback for regional unindexed packaging packets."),

    ("🎯 Objective 2 — Evidence-Weighted Biological Scoring Formulation",
     "Formulate a deterministic, evidence-weighted 1–100 gut health scoring algorithm. Differentiate biochemical toxicity by clinical hierarchy: Human Randomized Trials (Weight: 1.0), Animal in vivo models (Weight: 0.7), and in vitro cell assays (Weight: 0.4), coupled with prebiotic dietary fiber offset bonuses."),

    ("🎯 Objective 3 — Hugging Face NLP Module & Semantic Indian Swaps",
     "Incorporate Hugging Face Transformers.js in-browser sentence embeddings and an FSSAI-grounded Indian Food dataset. Compute cosine similarity vectors between ultra-processed snacks and traditional clean-label alternatives (millets, fermented foods, A2 dairy), delivering calculated score improvement (+Δ points)."),

    ("🎯 Objective 4 — Domain-Level Non-Food Computer Vision Validation",
     "Engineer an intelligent domain validation filter (FoodValidator) to inspect OCR tokens and file contexts. Automatically reject non-edible inputs (automotive photos, academic lecture notes, electronics, furniture) with dedicated explanatory notices, preventing false gut-friendly ratings.")
]

for idx, (title, desc) in enumerate(obj_cards):
    x = x_coords[idx % 2]
    y = y_coords[idx // 2]
    card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, grid_h + Inches(0.15))
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_PURPLE if idx % 2 == 1 else LIGHT_GREEN
    card.line.color.rgb = BORDER_PURPLE if idx % 2 == 1 else BORDER_GREEN
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.25)
    
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13.5)
    p_t.font.bold = True
    p_t.font.color.rgb = PURPLE if idx % 2 == 1 else RGBColor(6, 95, 70)
    
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = DARK_GRAY


# =============================================================================
# SLIDE 5: OUR SOLUTION – GUTSCAN AI (prs.slides[4])
# =============================================================================
s4 = prs.slides[4]
add_template_framing(s4, "Our Solution – GutScan AI Platform", "PROPOSED SYSTEM ARCHITECTURE & VALUE MATRIX")

sol_cards = [
    ("✓ Evidence-Weighted Score (1–100 Scale)",
     "Calculates a biological 1–100 score prioritizing peer-reviewed human clinical trials (1.0 weight) over animal models (0.7) and in vitro assays (0.4), with prebiotic dietary fiber rewards."),

    ("✓ Molecular Xenobiotic Additive Audit",
     "High-speed regex boundary parser detects standardized INS codes (e.g., INS 476, INS 433, INS 466) and chemical names against a curated PubMed-referenced gastrointestinal database."),

    ("✓ Clean Indian Swaps Engine (+Δ Points)",
     "Real-time category query mapping ultra-processed packaged items to indigenous, clean-label Indian alternatives (Ragi chips, A2 curd, millet noodles) with computed score improvement."),

    ("✓ Multi-Tier Resilient Ingestion & OCR Vision",
     "Zero-latency camera decoding across 10 symbologies (Indian EAN-13, UPC) with automatic OCR.space vision fallback for regional, unindexed Indian consumer packets.")
]

for idx, (title, desc) in enumerate(sol_cards):
    x = x_coords[idx % 2]
    y = y_coords[idx // 2]
    card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, grid_h - Inches(0.25))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.25)
    
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(14)
    p_t.font.bold = True
    p_t.font.color.rgb = MVJ_RED
    
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = BODY_GRAY

# Innovation Callout Banner
p_bot = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(7.55), Inches(16.18), Inches(0.95))
p_bot.fill.solid()
p_bot.fill.fore_color.rgb = LIGHT_GREEN
p_bot.line.color.rgb = BORDER_GREEN
p_bot.line.width = Pt(1.5)
tf_b = p_bot.text_frame
tf_b.word_wrap = True
tf_b.margin_left = tf_b.margin_right = Inches(0.25)
tf_b.margin_top = Inches(0.12)
p_bi = tf_b.paragraphs[0]
p_bi.text = "ℹ Core Innovation: Fault-Tolerant Hybrid Architecture & Edge Intelligence\nAutomatically arbitrates between local verified cache, Open Food Facts Elasticsearch cluster, regional Indian nodes, and client-side OCR vision. The consumer never experiences a failed lookup."
p_bi.font.name = "Arial"
p_bi.font.size = Pt(11)
p_bi.font.color.rgb = RGBColor(6, 95, 70)


# =============================================================================
# SLIDE 6: COMPARISON WITH EXISTING APPROACHES (prs.slides[5])
# =============================================================================
s5 = prs.slides[5]
add_template_framing(s5, "Comparison with Existing Approaches", "COMPETITIVE BENCHMARKING & CLINICAL VALIDATION")

table_shape = s5.shapes.add_table(7, 5, Inches(0.8), Inches(1.75), Inches(16.18), Inches(5.8))
table = table_shape.table
table.columns[0].width = Inches(3.68)
table.columns[1].width = Inches(3.10)
table.columns[2].width = Inches(3.10)
table.columns[3].width = Inches(3.10)
table.columns[4].width = Inches(3.20)

headers = ["Feature / Capability", "Generic Diet Apps\n(MyFitnessPal)", "Western Scanners\n(Yuka / OpenFood)", "Generic AI Wrappers\n(ChatGPT / Claude)", "GutScan AI\n(Our Solution)"]
for col_idx, h_text in enumerate(headers):
    cell = table.cell(0, col_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = MVJ_RED if col_idx == 4 else NAVY
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = h_text
    p.font.name = "Arial"
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

comp_rows = [
    ("Live Camera Barcode + OCR Fallback", "✗ Manual typing only", "✓ Barcode only", "✗ Text prompt only", "✓ 10 Symbologies + Cloud Vision OCR"),
    ("Gut Microbiome & MUC2 Mucosa Focus", "✗ Macros & calories only", "⚠ Generic health score", "⚠ Unverified text output", "✓ Dedicated MUC2 Mucosal Barrier Model"),
    ("Evidence Hierarchy (Human / Animal / In Vitro)", "✗ No scientific weights", "✗ Arbitrary static deductions", "⚠ Hallucinates dietary claims", "✓ Rigorous Multi-Tier Weighting (1.0/0.7/0.4)"),
    ("Indian EAN-13 (890...) Barcode Database", "⚠ Incomplete crowdsource", "✗ High failure rate in India", "✗ No live retail barcode lookup", "✓ Native Multi-Tier Indian Engine + Fallback"),
    ("Geo-Filtered Indian Clean Swaps (+Δ)", "✗ None", "✗ Recommends EU brands", "⚠ Vague unverified tips", "✓ Automated Indian Swaps with +Δ Points"),
    ("Auditable PubMed Citations & Trace", "✗ None", "✗ Proprietary black-box", "⚠ Hallucinated paper titles", "✓ Direct PMID Links & Verifiable Audit Trace")
]

for row_idx, r_data in enumerate(comp_rows):
    for col_idx, val in enumerate(r_data):
        cell = table.cell(row_idx + 1, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = LIGHT_GREEN if col_idx == 4 else (WHITE if row_idx % 2 == 0 else CARD_BG)
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = val
        p.font.name = "Arial"
        p.font.size = Pt(10.5)
        p.font.bold = (col_idx == 4 or col_idx == 0)
        p.font.color.rgb = RGBColor(6, 95, 70) if col_idx == 4 else (DARK_GRAY if col_idx == 0 else BODY_GRAY)
        if col_idx > 0:
            p.alignment = PP_ALIGN.CENTER

# Summary banner below table
c_banner = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(7.75), Inches(16.18), Inches(0.75))
c_banner.fill.solid()
c_banner.fill.fore_color.rgb = CARD_BG
c_banner.line.color.rgb = CARD_BORDER
c_banner.line.width = Pt(1.5)
tf = c_banner.text_frame
tf.word_wrap = True
tf.margin_left = tf.margin_right = Inches(0.25)
tf.margin_top = Inches(0.15)
p = tf.paragraphs[0]
p.text = "Key Differentiator: Microbiome-Specific Molecular Model + Native Indian Retail Localization + Multi-Tier Ingestion + Real-Time Swaps."
p.font.name = "Arial"
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = MVJ_RED


# =============================================================================
# SLIDE 7: SYSTEM ARCHITECTURE & DATA FLOW (prs.slides[6])
# =============================================================================
s6 = prs.slides[6]
add_template_framing(s6, "System Architecture & Data Pipeline", "MULTI-TIER RESILIENT PIPELINE DESIGN")

# 6 Pipeline Stage Steps
pipeline_steps = [
    ("1. Ingestion", "EAN-13 / Snap Scan / OCR Upload"),
    ("2. Multi-Tier API", "Local -> OFF World -> Elastic -> UPC"),
    ("3. Additive Parser", "Regex & INS / E-Number Mapping"),
    ("4. Scoring Engine", "Evidence Weights + Fiber Bonus"),
    ("5. Swaps Engine", "Category Query -> HF Re-scoring (+Δ)"),
    ("6. Output Sheet", "Interactive Drawer & PubMed Audit")
]

step_w = Inches(2.55)
step_h = Inches(1.35)
step_gap = Inches(0.18)

for idx, (s_title, s_desc) in enumerate(pipeline_steps):
    x = Inches(0.8) + idx * (step_w + step_gap)
    step_box = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.85), step_w, step_h)
    step_box.fill.solid()
    step_box.fill.fore_color.rgb = NAVY if idx % 2 == 0 else MVJ_RED
    step_box.line.fill.background()
    tf_s = step_box.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = tf_s.margin_right = Inches(0.15)
    tf_s.margin_top = Inches(0.15)
    p_t = tf_s.paragraphs[0]
    p_t.text = s_title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(12)
    p_t.font.bold = True
    p_t.font.color.rgb = WHITE
    p_d = tf_s.add_paragraph()
    p_d.text = s_desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = RGBColor(226, 232, 240)

# 4 Specialized Engine Cards
engine_cards = [
    ("Branch A: Html5Qrcode Barcode Decoder",
     "Zero-latency hardware camera engine supporting 10 barcode symbologies (EAN-13, EAN-8, UPC-A, Code-128). Hardware-accelerated viewfinder with automatic torch and autofocus support."),

    ("Branch B: Computer Vision OCR Engine",
     "OCR.space cloud vision integration with client-side canvas downscaling under 1 MB. Extracts structured packaging text from regional packets lacking registered retail barcodes."),

    ("Branch C: Curated Microbial Toxicology DB",
     "Relational PostgreSQL / Supabase dataset mapping chemical food additives to peer-reviewed PubMed studies. Encodes specific mucosal hazard weights and clinical evidence classifications."),

    ("Branch D: Hugging Face Semantic Swaps Engine",
     "Transformers.js sentence embedding model matching ultra-processed query items with prebiotic-dense Indian whole-food alternatives, computing exact score improvements (+Δ points).")
]

for idx, (title, desc) in enumerate(engine_cards):
    x = x_coords[idx % 2]
    y = Inches(3.55) + (idx // 2) * Inches(2.40)
    card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, Inches(2.20))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.20)
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11)
    p_d.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 8: MATHEMATICAL FORMULATION & HUGGING FACE NLP MODULE (prs.slides[7])
# =============================================================================
s7 = prs.slides[7]
add_template_framing(s7, "Mathematical Formulation & AI Module", "ALGORITHMIC RIGOR & HUGGING FACE NLP INTEGRATION")

# Top Formula Banner
form_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.70), Inches(16.18), Inches(1.45))
form_box.fill.solid()
form_box.fill.fore_color.rgb = LIGHT_BLUE
form_box.line.color.rgb = BORDER_BLUE
form_box.line.width = Pt(1.5)
tf = form_box.text_frame
tf.word_wrap = True
tf.margin_left = tf.margin_right = Inches(0.30)
tf.margin_top = Inches(0.15)
p_fh = tf.paragraphs[0]
p_fh.text = "Mathematical Formulation — Evidence-Weighted Biological Scoring Engine:"
p_fh.font.name = "Arial"
p_fh.font.size = Pt(13)
p_fh.font.bold = True
p_fh.font.color.rgb = NAVY

p_fe = tf.add_paragraph()
p_fe.text = "Score = max(0, min(100,  100  -  Δ_NOVA  -  Σ [ Hazard_i × Weight_tier(i) ]  +  Bonus_fiber ))"
p_fe.font.name = "Courier New"
p_fe.font.size = Pt(15)
p_fe.font.bold = True
p_fe.font.color.rgb = MVJ_RED

p_fn = tf.add_paragraph()
p_fn.text = "Where: Base = 100 pts | Δ_NOVA = 15 pts deduction for NOVA 4 ultra-processed foods | Bonus_fiber = +2 pts per gram of dietary fiber (capped at +10 pts)."
p_fn.font.name = "Arial"
p_fn.font.size = Pt(10.5)
p_fn.font.color.rgb = DARK_GRAY

# Two Detailed Columns below Formula
f_left = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.35), Inches(7.94), Inches(5.10))
f_left.fill.solid()
f_left.fill.fore_color.rgb = CARD_BG
f_left.line.color.rgb = CARD_BORDER
f_left.line.width = Pt(1.5)
tf_fl = f_left.text_frame
tf_fl.word_wrap = True
tf_fl.margin_left = tf_fl.margin_right = Inches(0.30)
tf_fl.margin_top = Inches(0.20)

p_fl_h = tf_fl.paragraphs[0]
p_fl_h.text = "🔬 Tiered Clinical Evidence Hierarchy:"
p_fl_h.font.name = "Arial"
p_fl_h.font.size = Pt(13.5)
p_fl_h.font.bold = True
p_fl_h.font.color.rgb = MVJ_RED

tiers = [
    ("Tier 1: Human Clinical Evidence (Weight: 1.0)",
     "Rigorous human randomized controlled trials showing direct disruption of intestinal flora, increased gut permeability, or impaired glycemic regulation (e.g. Sucralose, Aspartame, Carboxymethylcellulose)."),

    ("Tier 2: Animal In Vivo Models (Weight: 0.7)",
     "Controlled mammalian models (mice, rats) demonstrating reduced MUC2 thickness, bacterial encroachment, or accelerated colitis (e.g. Polysorbate 80, PGPR, Carrageenan)."),

    ("Tier 3: In Vitro Assays (Weight: 0.4)",
     "Laboratory mucosal cell assays and surfactant dissolution tests showing synthetic chemical irritation (e.g. Sodium Benzoate, Potassium Sorbate).")
]

for t_head, t_body in tiers:
    p_th = tf_fl.add_paragraph()
    p_th.text = t_head
    p_th.font.name = "Arial"
    p_th.font.size = Pt(11.5)
    p_th.font.bold = True
    p_th.font.color.rgb = NAVY
    p_tb = tf_fl.add_paragraph()
    p_tb.text = t_body
    p_tb.font.name = "Arial"
    p_tb.font.size = Pt(10)
    p_tb.font.color.rgb = BODY_GRAY

f_right = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.04), Inches(3.35), Inches(7.94), Inches(5.10))
f_right.fill.solid()
f_right.fill.fore_color.rgb = CARD_BG
f_right.line.color.rgb = CARD_BORDER
f_right.line.width = Pt(1.5)
tf_fr = f_right.text_frame
tf_fr.word_wrap = True
tf_fr.margin_left = tf_fr.margin_right = Inches(0.30)
tf_fr.margin_top = Inches(0.20)

p_fr_h = tf_fr.paragraphs[0]
p_fr_h.text = "🤗 Hugging Face AI Module & Validation:"
p_fr_h.font.name = "Arial"
p_fr_h.font.size = Pt(13.5)
p_fr_h.font.bold = True
p_fr_h.font.color.rgb = NAVY

hf_points = [
    ("Sentence Transformers Cosine Similarity:",
     "Hugging Face all-MiniLM-L6-v2 embedding pipeline calculates 384-dimensional dense semantic vectors to match grocery items with clean Indian alternatives:\nSim(A, B) = (e_A · e_B) / (||e_A|| ||e_B||)."),

    ("Curated Indian Food Dataset Integration:",
     "Embedded 40+ verified Indian whole-food swaps (Ragi flours, Adukale Poha, A2 fermented curd, cold-pressed oils) indexed with calorie, fiber, and gut rating data."),

    ("Domain-Level Non-Food Filter (FoodValidator):",
     "Dual-layer keyword and syntax verification engine prevents non-food pictures (cars, academic notes, hardware) from false gut scoring. Rejects non-edible inputs with clear warning banners.")
]

for h_head, h_body in hf_points:
    p_hh = tf_fr.add_paragraph()
    p_hh.text = h_head
    p_hh.font.name = "Arial"
    p_hh.font.size = Pt(11.5)
    p_hh.font.bold = True
    p_hh.font.color.rgb = PURPLE
    p_hb = tf_fr.add_paragraph()
    p_hb.text = h_body
    p_hb.font.name = "Arial"
    p_hb.font.size = Pt(10)
    p_hb.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 9: TECHNOLOGY STACK (prs.slides[8])
# =============================================================================
s8 = prs.slides[8]
add_template_framing(s8, "Technology Stack & Implementation", "MODERN WEB STANDARDS & RESILIENT ARCHITECTURE")

tech_cards = [
    ("Frontend UI & Rendering", "HTML5 + CSS3 Glassmorphism + Vanilla ES2020+\nZero framework overhead, instant mobile execution, GSAP animations, Lenis smooth scrolling."),
    ("AI & NLP Embeddings", "Hugging Face Transformers.js (all-MiniLM-L6-v2)\nIn-browser zero-shot sentence embeddings, semantic product matching, Indian food dataset."),
    ("Hardware & Vision", "Html5Qrcode (10 Symbologies) + OCR.space REST API\nHardware autofocus, sound chime feedback, canvas-downscaled cloud OCR vision fallback."),
    ("Data Pipeline & Resolvers", "Open Food Facts Elasticsearch Cluster + UPCitemdb\n5-tier product resolution with resilient multi-node fallback architecture."),
    ("Database & State", "PostgreSQL / Supabase Real-Time Client + LocalStorage\nCloud-persisted toxicology tables with client-side seed database for offline scanning."),
    ("Edge Deployment", "Lightweight Python HTTP Server + Cloudflare Argo Tunnel\nQUIC protocol edge deployment enabling secure HTTPS mobile camera access anywhere.")
]

t_w = Inches(5.18)
t_h = Inches(2.80)
t_xs = [Inches(0.8), Inches(6.30), Inches(11.80)]
t_ys = [Inches(1.85), Inches(5.00)]

for idx, (title, desc) in enumerate(tech_cards):
    x = t_xs[idx % 3]
    y = t_ys[idx // 3]
    card = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, t_w, t_h)
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.25)
    tf_c.margin_top = Inches(0.25)
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13.5)
    p_t.font.bold = True
    p_t.font.color.rgb = MVJ_RED
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11)
    p_d.font.color.rgb = BODY_GRAY

p_ph = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(8.00), Inches(16.18), Inches(0.55))
p_ph.fill.solid()
p_ph.fill.fore_color.rgb = LIGHT_BLUE
p_ph.line.color.rgb = BORDER_BLUE
p_ph.line.width = Pt(1)
tf_p = p_ph.text_frame
tf_p.word_wrap = True
tf_p.margin_left = tf_p.margin_right = Inches(0.25)
tf_p.margin_top = Inches(0.08)
p = tf_p.paragraphs[0]
p.text = "Engineering Philosophy: Proven web standards and zero framework bloat. Custom clinical engineering where it counts: evidence weighting, OCR vision, and Hugging Face NLP."
p.font.name = "Arial"
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = NAVY


# =============================================================================
# SLIDE 10: WORKING IMPLEMENTATION & RESULTS (prs.slides[9])
# =============================================================================
s9 = prs.slides[9]
add_template_framing(s9, "Experimental Results & Working Demo", "LIVE SYSTEM VALIDATION & FEATURE WALKTHROUGH")

res_cards = [
    ("📱 1. Live Barcode Scanning & POS Viewfinder",
     "Tested on Indian packaged food items (Maggi Noodles 8901058852787, Adukale Poha 8906095290093, Coca-Cola, Nutella).\n"
     "Hardware camera viewfinder achieves sub-300ms barcode line decoding with instant audio chime feedback and un-inverted orientation."),

    ("📊 2. Evidence-Weighted Results Half-Sheet",
     "Interactive GSAP-animated sliding sheet displays calibrated 0–100 gut score, color-coded health tiers (Gut-Friendly, Caution, High Gut Risk), detected stealth additives, and direct clickable PubMed PMIDs for clinical auditability."),

    ("🔄 3. Hugging Face Semantic Indian Swaps (+Δ)",
     "When an ultra-processed product scores under 60/100, the swaps engine automatically surfaces cleaner Indian alternatives with verified +Δ point improvements (e.g. Instant Noodles -> Millet Noodles +34 pts)."),

    ("🚫 4. Intelligent Non-Food Domain Rejection",
     "Verified with random non-grocery inputs (automotive vehicles, handwritten classroom notes, electronics, furniture).\n"
     "FoodValidator rejects non-food images with descriptive warning banners, preventing absurd false 85/100 Gut-Friendly scores.")
]

for idx, (title, desc) in enumerate(res_cards):
    x = x_coords[idx % 2]
    y = y_coords[idx // 2]
    card = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, grid_h)
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_GREEN if idx < 3 else LIGHT_RED
    card.line.color.rgb = BORDER_GREEN if idx < 3 else BORDER_RED
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.25)
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13.5)
    p_t.font.bold = True
    p_t.font.color.rgb = RGBColor(6, 95, 70) if idx < 3 else RED_ACCENT
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = DARK_GRAY


# =============================================================================
# SLIDE 11: IMPACT & REAL-WORLD USE CASES (prs.slides[10])
# =============================================================================
s10 = prs.slides[10]
add_template_framing(s10, "Impact & Real-World Applications", "CLINICAL, ECONOMIC & CONSUMER EMPOWERMENT")

# Metric Badges Row
metrics = [
    ("1.4B+", "Indian Consumers (Potential Reach)"),
    ("300+", "Cataloged Additives & E-Numbers"),
    ("PubMed", "Evidence-Referenced Database"),
    ("+34 pts", "Average Clean Indian Swap Delta")
]

m_w = Inches(3.85)
m_h = Inches(1.15)
for idx, (m_val, m_lbl) in enumerate(metrics):
    x = Inches(0.8) + idx * (m_w + Inches(0.25))
    m_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.75), m_w, m_h)
    m_box.fill.solid()
    m_box.fill.fore_color.rgb = NAVY if idx % 2 == 0 else MVJ_RED
    m_box.line.fill.background()
    tf_m = m_box.text_frame
    tf_m.word_wrap = True
    p_v = tf_m.paragraphs[0]
    p_v.text = m_val
    p_v.font.name = "Arial"
    p_v.font.size = Pt(22)
    p_v.font.bold = True
    p_v.font.color.rgb = WHITE
    p_v.alignment = PP_ALIGN.CENTER
    p_l = tf_m.add_paragraph()
    p_l.text = m_lbl
    p_l.font.name = "Arial"
    p_l.font.size = Pt(9.5)
    p_l.font.color.rgb = RGBColor(226, 232, 240)
    p_l.alignment = PP_ALIGN.CENTER

impact_cards = [
    ("Point-of-Sale Grocery Scanning (Retail & Mobile)", "Empowers shoppers in supermarket aisles to make instant evidence-informed decisions, unmasking hidden emulsifiers before purchase."),
    ("Clinical GI & Preventive Healthcare Support", "Assists IBD, Crohn's, and ulcerative colitis patients in managing mucosal barrier risk alongside clinician dietary guidance."),
    ("Clean-Label Indian Food Manufacturers", "Provides empirical reformulation benchmarks to Indian FMCG startups to phase out synthetic thickeners and emulsifiers."),
    ("Promotion of Indigenous Superfoods", "Drives dietary transition toward native Indian whole-food staples: Ragi, Jowar, Bajra, Foxtail Millets, and traditional A2 curd.")
]

for idx, (title, desc) in enumerate(impact_cards):
    x = x_coords[idx % 2]
    y = Inches(3.20) + (idx // 2) * Inches(2.60)
    card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, grid_w, Inches(2.35))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.30)
    tf_c.margin_top = Inches(0.25)
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13)
    p_t.font.bold = True
    p_t.font.color.rgb = MVJ_RED
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11)
    p_d.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 12: CONCLUSION & FUTURE SCOPE (prs.slides[11])
# =============================================================================
s11 = prs.slides[11]
add_template_framing(s11, "Conclusion & Future Roadmap", "PROJECT SUMMARY & STRATEGIC ENHANCEMENTS")

concl_cards = [
    ("🏆 Project Conclusions & Key Deliverables:",
     "• Successfully designed and deployed an evidence-weighted gut health platform tailored for the Indian grocery retail ecosystem.\n"
     "• Eliminated arbitrary black-box scoring by grounding all additive risk calculations in peer-reviewed PubMed human clinical and animal models.\n"
     "• Solved Indian retail blind spots with a multi-tier fallback architecture, cloud OCR vision, and Hugging Face semantic matching.\n"
     "• Built an intelligent domain validation filter preventing non-food images from receiving false scores."),

    ("🚀 Future Engineering Scope & Enhancements:",
     "• Standalone Native Mobile App: Package into Android APK and iOS IPA via Capacitor.js with offline SQLite local database sync.\n"
     "• Personalized Microbiome Integration: Connect with user 16S rRNA microbiome stool sequencing test kits to dynamically adapt hazard weights.\n"
     "• Clinician Export Portal: Develop a secure dashboard for gastroenterologists and clinical dietitians to monitor patient additive exposure.\n"
     "• Crowdsourced Indian Product Hub: Community pipeline allowing consumers to upload regional Indian pantry products with instant validation.")
]

for idx, (title, desc) in enumerate(concl_cards):
    x = x_coords[idx % 2]
    card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.85), grid_w, Inches(6.50))
    card.fill.solid()
    card.fill.fore_color.rgb = LIGHT_BLUE if idx == 0 else LIGHT_GREEN
    card.line.color.rgb = BORDER_BLUE if idx == 0 else BORDER_GREEN
    card.line.width = Pt(1.5)
    tf_c = card.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = Inches(0.35)
    tf_c.margin_top = Inches(0.30)
    p_t = tf_c.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(14)
    p_t.font.bold = True
    p_t.font.color.rgb = NAVY if idx == 0 else RGBColor(6, 95, 70)
    p_d = tf_c.add_paragraph()
    p_d.text = desc
    p_d.font.name = "Arial"
    p_d.font.size = Pt(11.5)
    p_d.font.color.rgb = DARK_GRAY


# =============================================================================
# SLIDE 13: REFERENCES (prs.slides[12])
# =============================================================================
s12 = prs.slides[12]
add_template_framing(s12, "References & Scientific Citations", "ACADEMIC BIBLIOGRAPHY & CLINICAL SOURCES")

ref_box = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.85), Inches(16.18), Inches(6.50))
ref_box.fill.solid()
ref_box.fill.fore_color.rgb = CARD_BG
ref_box.line.color.rgb = CARD_BORDER
ref_box.line.width = Pt(1.5)
tf_ref = ref_box.text_frame
tf_ref.word_wrap = True
tf_ref.margin_left = tf_ref.margin_right = Inches(0.40)
tf_ref.margin_top = Inches(0.30)

p_r_title = tf_ref.paragraphs[0]
p_r_title.text = "Peer-Reviewed Scientific & Technical Citations:"
p_r_title.font.name = "Arial"
p_r_title.font.size = Pt(14)
p_r_title.font.bold = True
p_r_title.font.color.rgb = NAVY

references = [
    "[1] B. Chassaing, O. Koren, J. K. Goodrich, A. C. Poole, S. Srinivasan, R. E. Ley, and A. T. Gewirtz, \"Dietary emulsifiers impact the mouse gut microbiota promoting colitis and metabolic syndrome,\" Nature, vol. 519, no. 7541, pp. 92–96, 2015. PMID: 25731162.",
    "[2] J. Suez, Y. Cohen, R. Valdés-Mas, et al., \"Personalized microbiome-dependent effects of non-nutritive sweeteners on human glucose tolerance,\" Cell, vol. 185, no. 18, pp. 3307–3328, 2022. PMID: 35987213.",
    "[3] E. Viennois, D. Merlin, A. T. Gewirtz, and B. Chassaing, \"Dietary Emulsifier-Induced Low-Grade Inflammation Promotes Colon Carcinogenesis,\" Cancer Research, vol. 77, no. 1, pp. 27–40, 2017. PMID: 27821487.",
    "[4] C. A. Monteiro, G. Cannon, M. Lawrence, M. L. da Costa Louzada, and P. P. Machado, \"Ultra-processed foods, diet quality, and health using the NOVA classification system,\" Food and Agriculture Organization of the United Nations (FAO), Rome, 2019.",
    "[5] Food Safety and Standards Authority of India (FSSAI), \"Food Safety and Standards (Food Products Standards and Food Additives) Regulations, 2011,\" Ministry of Health and Family Welfare, Government of India, 2011.",
    "[6] N. Reimers and I. Gurevych, \"Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks,\" in Proc. 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP), 2019, pp. 3982–3992."
]

for ref in references:
    p_ref = tf_ref.add_paragraph()
    p_ref.text = ref
    p_ref.font.name = "Arial"
    p_ref.font.size = Pt(11)
    p_ref.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 14: THANK YOU (Original Slide 16 in template moved to 13)
# =============================================================================
# Remove excess slides beyond slide 14
slides_to_remove = list(range(13, len(prs.slides) - 1))
for s_idx in reversed(slides_to_remove):
    rId = prs.slides._sldIdLst[s_idx].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[s_idx]

ty_slide = prs.slides[len(prs.slides) - 1]

# Upper border line on Thank You slide
upper_line_ty = ty_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.50), Inches(16.18), Inches(0.04))
upper_line_ty.fill.solid()
upper_line_ty.fill.fore_color.rgb = MVJ_RED
upper_line_ty.line.fill.background()

# Down border line on Thank You slide
down_line_ty = ty_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(8.65), Inches(16.18), Inches(0.035))
down_line_ty.fill.solid()
down_line_ty.fill.fore_color.rgb = MVJ_RED
down_line_ty.line.fill.background()

for sh in ty_slide.shapes:
    if sh.has_text_frame:
        t = sh.text_frame.text
        if "principalengg" in t or "+91 80" in t:
            sh.text_frame.text = "Department of Computer Science and Design\nMVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067\nKarnataka, India"
            p = sh.text_frame.paragraphs[0]
            p.font.name = "Arial"
            p.font.size = Pt(13)
            p.font.bold = True
            p.font.color.rgb = DARK_GRAY

output_filename = "GutScan_MVJ_Presentation.pptx"
prs.save(output_filename)
print(f"Presentation saved successfully as '{output_filename}'! Total slides: {len(prs.slides)}")
