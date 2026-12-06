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
MVJ_AMBER = RGBColor(211, 84, 0)      # #D35400
NAVY = RGBColor(30, 58, 138)          # #1E3A8A Classic Blue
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
PURPLE = RGBColor(126, 34, 206)       # #7E22CE
LIGHT_PURPLE = RGBColor(250, 245, 255)
BLUE = RGBColor(2, 132, 199)          # #0284C7
LIGHT_BLUE = RGBColor(240, 249, 255)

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
# SLIDE 1: TITLE SLIDE (prs.slides[0]) - AUTHENTIC MVJ TEMPLATE WITH 5 MEMBERS & GUIDE
# =============================================================================
s0 = prs.slides[0]

# Add Upper Border Line below the centered MVJ logo & Autonomous Institution text
upper_line0 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.50), Inches(16.18), Inches(0.04))
upper_line0.fill.solid()
upper_line0.fill.fore_color.rgb = MVJ_RED
upper_line0.line.fill.background()

# Title and Subtitle Box
t_box = s0.shapes.add_textbox(Inches(0.8), Inches(2.68), Inches(16.18), Inches(1.7))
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

# LEFT PANEL: SUBMITTED BY (5 MEMBERS WITH DEDICATED NAME & USN SLOTS)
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
    ("1.  [Student Name 1]", "USN:  [1MJ21CS001]"),
    ("2.  [Student Name 2]", "USN:  [1MJ21CS002]"),
    ("3.  [Student Name 3]", "USN:  [1MJ21CS003]"),
    ("4.  [Student Name 4]", "USN:  [1MJ21CS004]"),
    ("5.  [Student Name 5]", "USN:  [1MJ21CS005]")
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
p_g_name.text = "[Faculty Guide Name]"
p_g_name.font.name = "Arial"
p_g_name.font.size = Pt(13)
p_g_name.font.bold = True
p_g_name.font.color.rgb = DARK_GRAY

p_g_desig = tf_r.add_paragraph()
p_g_desig.text = "[Assistant Professor / Project Guide]\nDepartment of Computer Science & Engineering\n"
p_g_desig.font.name = "Arial"
p_g_desig.font.size = Pt(11)
p_g_desig.font.color.rgb = BODY_GRAY

p_dept_head = tf_r.add_paragraph()
p_dept_head.text = "DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING"
p_dept_head.font.name = "Arial"
p_dept_head.font.size = Pt(11.5)
p_dept_head.font.bold = True
p_dept_head.font.color.rgb = NAVY

p_dept_addr = tf_r.add_paragraph()
p_dept_addr.text = "MVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067\nAcademic Year 2025 – 2026"
p_dept_addr.font.name = "Arial"
p_dept_addr.font.size = Pt(10)
p_dept_addr.font.color.rgb = BODY_GRAY

# DOWN BORDER LINE ON TITLE SLIDE
down_line0 = s0.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(8.65), Inches(16.18), Inches(0.035))
down_line0.fill.solid()
down_line0.fill.fore_color.rgb = MVJ_RED
down_line0.line.fill.background()


# =============================================================================
# SLIDE 2: PROBLEM STATEMENT (prs.slides[1]) - RESTORING USER'S PREFERRED RICH SLIDE
# =============================================================================
s1 = prs.slides[1]
add_template_framing(s1, "The Problem + Why Current Tools Fail", "PROBLEM FORMULATION & CLINICAL NEED")

# Core Problem Banner Card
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

# 4 Problem Cards (2x2 Grid with high-contrast cards)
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
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.5)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.28)
    tf.margin_top = Inches(0.20)
    
    pt = tf.paragraphs[0]
    pt.text = title
    pt.font.name = "Arial"
    pt.font.size = Pt(13)
    pt.font.bold = True
    pt.font.color.rgb = DARK_GRAY
    
    pd = tf.add_paragraph()
    pd.text = "\n" + desc
    pd.font.name = "Arial"
    pd.font.size = Pt(11)
    pd.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 3: PROPOSED SOLUTION (prs.slides[2]) - RESTORING USER'S PREFERRED RICH SLIDE
# =============================================================================
s2 = prs.slides[2]
add_template_framing(s2, "Our Solution – GutScan AI Framework", "PROPOSED SOLUTION & SCIENTIFIC PILLARS")

# Sub-headline
sub_box = s2.shapes.add_textbox(Inches(0.8), Inches(1.65), Inches(16.18), Inches(0.55))
tf = sub_box.text_frame
p = tf.paragraphs[0]
p.text = "One Scan. Zero Guesswork. Complete, Verifiable Gut Health Intelligence."
p.font.name = "Arial"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = NAVY

# 4 Solution Step Cards
sol_cards = [
    ("✔ Evidence-Weighted Score",
     "Rigorous 1–100 gut score calculated by weighting human clinical trials (w = 1.0), animal models (w = 0.7), and in vitro assays (w = 0.4) with prebiotic fiber bonuses."),
    
    ("✔ Molecular Additive Audit",
     "Instant detection of standardized E-numbers and stealth emulsifiers using regex word-boundary matching against curated PubMed toxicology databases."),
    
    ("✔ Clean Indian Swaps (+Δ)",
     "Real-time category query for FSSAI-compliant Indian whole foods (millets, traditional fermented foods) with computed score improvements (+34 pts)."),
    
    ("✔ Dual Hardware & OCR Engine",
     "10-symbology camera barcode scanning (Indian EAN-13, UPC) with integrated OCR.space cloud vision fallback for unindexed regional packets.")
]

card_w = Inches(3.86)
gap = Inches(0.24)
start_x = Inches(0.8)
start_y = Inches(2.35)

for i, (title, desc) in enumerate(sol_cards):
    c = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x + i * (card_w + gap), start_y, card_w, Inches(4.35))
    c.fill.solid()
    c.fill.fore_color.rgb = LIGHT_PURPLE if i == 0 else CARD_BG
    c.line.color.rgb = PURPLE if i == 0 else CARD_BORDER
    c.line.width = Pt(1.5)
    
    tf = c.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.25)
    tf.margin_top = Inches(0.28)
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Arial"
    p1.font.size = Pt(13.5)
    p1.font.bold = True
    p1.font.color.rgb = PURPLE if i == 0 else DARK_GRAY
    
    p2 = tf.add_paragraph()
    p2.text = "\n" + desc
    p2.font.name = "Arial"
    p2.font.size = Pt(11)
    p2.font.color.rgb = BODY_GRAY

# Callout banner at bottom
c_banner = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.95), Inches(16.18), Inches(1.4))
c_banner.fill.solid()
c_banner.fill.fore_color.rgb = LIGHT_GREEN
c_banner.line.color.rgb = GREEN
c_banner.line.width = Pt(1.5)
tf = c_banner.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.3)
tf.margin_top = Inches(0.18)
p = tf.paragraphs[0]
p.text = "💡 Core Innovation: Multi-Tier Resilient Architecture + Agentic Pipeline\nAutomatically arbitrates between local verified cache, Open Food Facts Elasticsearch cluster, regional Indian nodes, and high-res OCR vision. The user never picks a mode or suffers failed lookups."
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = RGBColor(4, 120, 87)
p.font.bold = True


# =============================================================================
# SLIDE 4: COMPARISON WITH EXISTING APPROACHES (prs.slides[3])
# =============================================================================
s3 = prs.slides[3]
add_template_framing(s3, "Comparison with Existing Approaches", "COMPETITIVE BENCHMARK & DIFFERENTIATION")

# Create Comparison Table
rows = 7
cols = 5
tbl_shape = s3.shapes.add_table(rows, cols, Inches(0.8), Inches(1.75), Inches(16.18), Inches(4.9))
tbl = tbl_shape.table

# Set Column Widths
tbl.columns[0].width = Inches(3.60)
tbl.columns[1].width = Inches(3.10)
tbl.columns[2].width = Inches(3.10)
tbl.columns[3].width = Inches(3.10)
tbl.columns[4].width = Inches(3.28)

headers = ["Feature / Capability", "Generic Diet Apps\n(MyFitnessPal)", "Western Scanners\n(Yuka / OpenFood)", "Generic AI\n(ChatGPT / LLMs)", "GutScan AI\n(Our Solution)"]
data = [
    ["Live Camera Barcode + OCR Fallback", "❌ Manual log only", "✔ Barcode only", "❌ Text prompt only", "✔ 10 Symbologies + Cloud OCR"],
    ["Gut Microbiome & MUC2 Mucosa Focus", "❌ Macros / Calories only", "⚠️ Generic Health Score", "⚠️ Unverified Text Output", "✔ Dedicated MUC2 Mucosal Model"],
    ["Evidence Hierarchy (Human/Animal/In Vitro)", "❌ No scientific weights", "❌ Arbitrary static deductions", "❌ Hallucinates dietary claims", "✔ Rigorous Multi-Tier Weighting"],
    ["Indian EAN-13 (890...) Barcode Database", "⚠️ Crowdsourced / Incomplete", "❌ High failure rate in India", "❌ No real-time scan database", "✔ Native Multi-Tier Indian Engine"],
    ["Geo-Filtered Indian Clean Swaps (+Δ)", "❌ None", "❌ Recommends European brands", "⚠️ Vague unverified tips", "✔ Automated Indian Swaps with +Δ"],
    ["Auditable PubMed Citations & Trace", "❌ None", "❌ Proprietary black-box", "❌ Hallucinated paper titles", "✔ Direct PMID Links & Audit Trace"]
]

for col_idx, h in enumerate(headers):
    cell = tbl.cell(0, col_idx)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = PURPLE if col_idx == 4 else CARD_BORDER
    p = cell.text_frame.paragraphs[0]
    p.font.name = "Arial"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = WHITE if col_idx == 4 else DARK_GRAY
    p.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT

for row_idx, r_data in enumerate(data):
    for col_idx, val in enumerate(r_data):
        cell = tbl.cell(row_idx + 1, col_idx)
        cell.text = val
        cell.fill.solid()
        if col_idx == 4:
            cell.fill.fore_color.rgb = LIGHT_PURPLE
        else:
            cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else CARD_BG
            
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        p.font.size = Pt(10.5)
        p.font.color.rgb = PURPLE if col_idx == 4 else DARK_GRAY
        p.font.bold = True if col_idx == 4 or col_idx == 0 else False
        p.alignment = PP_ALIGN.CENTER if col_idx > 0 else PP_ALIGN.LEFT

# Comparison callout box
comp_banner = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.95), Inches(16.18), Inches(1.3))
comp_banner.fill.solid()
comp_banner.fill.fore_color.rgb = LIGHT_BLUE
comp_banner.line.color.rgb = BLUE
comp_banner.line.width = Pt(1.5)
tf = comp_banner.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.3)
tf.margin_top = Inches(0.18)
p = tf.paragraphs[0]
p.text = "🚀 What makes GutScan AI definitively different:\nMicrobiome-specific molecular model + Native Indian retail localization + Multi-tier fault-tolerant ingestion + Real-time clean alternative rescoring."
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = RGBColor(3, 105, 161)
p.font.bold = True


# =============================================================================
# SLIDE 5: SYSTEM ARCHITECTURE (prs.slides[4]) - 6 STAGES + 4 BRANCHES
# =============================================================================
s4 = prs.slides[4]
add_template_framing(s4, "System Architecture & Processing Pipeline", "MODULAR ARCHITECTURAL BLUEPRINT")

# Six-Stage Pipeline title
p_tx = s4.shapes.add_textbox(Inches(0.8), Inches(1.62), Inches(16.0), Inches(0.45))
p_tx.text_frame.paragraphs[0].text = "● Six-Stage Data & Scoring Pipeline:"
p_tx.text_frame.paragraphs[0].font.name = "Arial"
p_tx.text_frame.paragraphs[0].font.size = Pt(13)
p_tx.text_frame.paragraphs[0].font.bold = True
p_tx.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY

stages = [
    ("1. Ingestion", "EAN-13 / Snap Scan\nOCR Upload"),
    ("2. Multi-Tier API", "Local ➔ OFF World\nElasticsearch ➔ UPC"),
    ("3. Additive Parser", "Regex & E-Number\nNormalization"),
    ("4. Scoring Engine", "Clinical Weights\n+ Fiber Bonus"),
    ("5. Swaps Engine", "Category Search\nRe-scoring (+Δ)"),
    ("6. Output Sheet", "Half-Sheet UI\n& Audit Trace")
]

stage_w = Inches(2.46)
gap = Inches(0.28)
start_x = Inches(0.8)
start_y = Inches(2.15)

for i, (name, sub) in enumerate(stages):
    c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x + i * (stage_w + gap), start_y, stage_w, Inches(1.5))
    c.fill.solid()
    c.fill.fore_color.rgb = CARD_BG
    c.line.color.rgb = BLUE if i == 0 else CARD_BORDER
    c.line.width = Pt(1.5)
    
    tf = c.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.18)
    p1 = tf.paragraphs[0]
    p1.text = name
    p1.font.name = "Arial"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = BLUE if i == 0 else DARK_GRAY
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.name = "Arial"
    p2.font.size = Pt(10)
    p2.font.color.rgb = MUTED_GRAY
    p2.alignment = PP_ALIGN.CENTER

# 4 Specialist Branches Title
b_tx = s4.shapes.add_textbox(Inches(0.8), Inches(3.95), Inches(16.0), Inches(0.45))
b_tx.text_frame.paragraphs[0].text = "● Four Specialist Engine Branches:"
b_tx.text_frame.paragraphs[0].font.name = "Arial"
b_tx.text_frame.paragraphs[0].font.size = Pt(13)
b_tx.text_frame.paragraphs[0].font.bold = True
b_tx.text_frame.paragraphs[0].font.color.rgb = DARK_GRAY

branches = [
    ("Branch A: Barcode Hardware Decoder", 
     "Html5Qrcode engine supporting 10 symbologies (EAN-13, EAN-8, UPC-A, Code-128) with hardware viewfinder & un-inverted natural camera orientation."),
    
    ("Branch B: Computer Vision OCR Engine", 
     "OCR.space cloud engine with client-side canvas downscaling under 1MB, optimized for structured ingredient label text parsing."),
    
    ("Branch C: Molecular Toxicology Database", 
     "Curated molecular toxicology tables linking chemical additives directly to peer-reviewed PubMed studies (Chassaing, Suez, Viennois)."),
    
    ("Branch D: Indian Swaps Engine", 
     "Geo-filtered FSSAI database providing instant score delta comparison (+Δ) against millet snacks, clean yogurts, and traditional items.")
]

b_w = Inches(3.86)
b_gap = Inches(0.24)
b_start_y = Inches(4.50)

for i, (title, desc) in enumerate(branches):
    c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, start_x + i * (b_w + b_gap), b_start_y, b_w, Inches(3.85))
    c.fill.solid()
    c.fill.fore_color.rgb = WHITE
    c.line.color.rgb = CARD_BORDER
    c.line.width = Pt(1.5)
    
    tf = c.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.25)
    tf.margin_top = Inches(0.25)
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Arial"
    p1.font.size = Pt(12.5)
    p1.font.bold = True
    p1.font.color.rgb = PURPLE
    
    p2 = tf.add_paragraph()
    p2.text = "\n" + desc
    p2.font.name = "Arial"
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 6: TECHNOLOGY STACK (prs.slides[5])
# =============================================================================
s5 = prs.slides[5]
add_template_framing(s5, "Technology Stack & Specifications", "TECHNICAL ARCHITECTURE & SPECIFICATIONS")

# Tech Stack Table
rows = 6
cols = 3
tbl_shape = s5.shapes.add_table(rows, cols, Inches(0.8), Inches(1.75), Inches(16.18), Inches(4.9))
tbl = tbl_shape.table

tbl.columns[0].width = Inches(3.00)
tbl.columns[1].width = Inches(7.58)
tbl.columns[2].width = Inches(5.60)

tech_data = [
    ["Frontend UI", "HTML5 + CSS3 Cosmic Glassmorphism + Vanilla ES2020+ JavaScript", "Zero framework overhead, instant 60 FPS mobile execution."],
    ["Vision & Hardware", "Html5Qrcode (10 Symbologies) + Web Audio API + OCR.space REST API", "Hardware camera autofocus, sound chime, cloud label text extraction."],
    ["Data Pipeline", "Open Food Facts Elasticsearch Cluster + Regional v0/v2 APIs + UPCitemdb", "High-speed <300ms product resolution with 5-tier fallback resiliency."],
    ["Database & State", "PostgreSQL / Supabase Real-Time Client + LocalStorage + SessionStorage", "Cloud toxicology persistence with zero-latency offline seed fallback."],
    ["Scientific Base", "NOVA Ultra-Processing Scale + Curated PubMed Microbiota Index", "Clinical trial evidence hierarchy (Human, Animal, In Vitro)."],
    ["Deployment", "Lightweight Portable HTTP Server + PWA-Ready Asset Architecture", "Runs anywhere on desktop, iOS Safari, or Android Chrome."]
]

for row_idx, r_data in enumerate(tech_data):
    for col_idx, val in enumerate(r_data):
        cell = tbl.cell(row_idx, col_idx)
        cell.text = val
        cell.fill.solid()
        cell.fill.fore_color.rgb = WHITE if row_idx % 2 == 0 else CARD_BG
        p = cell.text_frame.paragraphs[0]
        p.font.name = "Arial"
        p.font.size = Pt(10.5)
        p.font.color.rgb = NAVY if col_idx == 0 else DARK_GRAY
        p.font.bold = True if col_idx == 0 else False

# Engineering Philosophy banner
phil_banner = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(6.95), Inches(16.18), Inches(1.4))
phil_banner.fill.solid()
phil_banner.fill.fore_color.rgb = RGBColor(255, 251, 235) # #FFFBEB
phil_banner.line.color.rgb = RGBColor(253, 230, 138)
phil_banner.line.width = Pt(1.5)
tf = phil_banner.text_frame
tf.word_wrap = True
tf.margin_left = Inches(0.3)
tf.margin_top = Inches(0.18)
p = tf.paragraphs[0]
p.text = "⚙️ Core Engineering Philosophy:\nProven open-source tools and web standards everywhere. Custom scientific engineering where it matters — the evidence-weighted scoring algorithm, multi-tier API fallback, and real-time Indian alternative rescoring."
p.font.name = "Arial"
p.font.size = Pt(11.5)
p.font.color.rgb = RGBColor(146, 64, 14)
p.font.bold = True


# =============================================================================
# SLIDE 7: IMPACT & USE CASES (prs.slides[6]) - 5 DOMAINS + 3 MACRO PILLARS
# =============================================================================
s6 = prs.slides[6]
add_template_framing(s6, "Impact Analysis & Real-World Implementation", "REAL-WORLD IMPLEMENTATION & CLINICAL IMPACT")

# 5 Domain Cards across top
domains = [
    ("🛒 Consumer Health", "Everyday grocery shoppers avoid stealth detergents and inflammatory additives."),
    ("🩺 Preventive Care", "Patients with IBD, IBS, and metabolic syndrome protect mucosal barrier integrity."),
    ("🌾 Indian Food Market", "Drives demand for clean-label Indian millet brands and traditional fermented foods."),
    ("🔬 Clinical Research", "Provides structured, evidence-weighted additive impact metrics for nutritionists."),
    ("🏷️ Label Transparency", "Exposes deceptive 'diet/healthy' marketing claims with FSSAI/INS alignment.")
]

d_w = Inches(3.06)
d_gap = Inches(0.22)
d_start_x = Inches(0.8)
d_start_y = Inches(1.75)

for i, (title, desc) in enumerate(domains):
    c = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, d_start_x + i * (d_w + d_gap), d_start_y, d_w, Inches(2.2))
    c.fill.solid()
    c.fill.fore_color.rgb = CARD_BG
    c.line.color.rgb = CARD_BORDER
    c.line.width = Pt(1.5)
    
    tf = c.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.2)
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Arial"
    p1.font.size = Pt(11.5)
    p1.font.bold = True
    p1.font.color.rgb = DARK_GRAY
    p1.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = "\n" + desc
    p2.font.name = "Arial"
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = BODY_GRAY
    p2.alignment = PP_ALIGN.CENTER

# 3 Pillar Cards across bottom
pillars = [
    ("👥 Social Impact", 
     "Democratizes complex microbiome science into simple, actionable 0–100 scores for every Indian household regardless of scientific background."),
    
    ("📈 Economic Impact", 
     "Mitigates long-term national healthcare expenditure on chronic gastrointestinal disorders, metabolic syndrome, and systemic inflammation."),
    
    ("🌱 Public Health & Trust", 
     "Transforms passive consumer purchasing into evidence-grounded decisions, holding commercial food manufacturers accountable to clean-label standards.")
]

pil_w = Inches(5.22)
pil_gap = Inches(0.26)
pil_start_y = Inches(4.25)

for i, (title, desc) in enumerate(pillars):
    c = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, d_start_x + i * (pil_w + pil_gap), pil_start_y, pil_w, Inches(4.1))
    c.fill.solid()
    c.fill.fore_color.rgb = WHITE
    c.line.color.rgb = CARD_BORDER
    c.line.width = Pt(1.5)
    
    tf = c.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.3)
    tf.margin_top = Inches(0.28)
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = "Arial"
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = NAVY
    
    p2 = tf.add_paragraph()
    p2.text = "\n" + desc
    p2.font.name = "Arial"
    p2.font.size = Pt(11.5)
    p2.font.color.rgb = BODY_GRAY


# =============================================================================
# SLIDE 8: THANK YOU SLIDE (Original Slide 16 in template moved to 7)
# =============================================================================
slides_to_remove = list(range(7, len(prs.slides) - 1))
for s_idx in reversed(slides_to_remove):
    rId = prs.slides._sldIdLst[s_idx].rId
    prs.part.drop_rel(rId)
    del prs.slides._sldIdLst[s_idx]

# Clean up text on Thank You slide & ensure upper / down border lines
ty_slide = prs.slides[7]

# Upper border line on Thank You slide
upper_line7 = ty_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.50), Inches(16.18), Inches(0.04))
upper_line7.fill.solid()
upper_line7.fill.fore_color.rgb = MVJ_RED
upper_line7.line.fill.background()

# Down border line on Thank You slide
down_line7 = ty_slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(8.65), Inches(16.18), Inches(0.035))
down_line7.fill.solid()
down_line7.fill.fore_color.rgb = MVJ_RED
down_line7.line.fill.background()

for sh in ty_slide.shapes:
    if sh.has_text_frame:
        t = sh.text_frame.text
        if "principalengg" in t or "+91 80" in t:
            sh.text_frame.text = "Department of Computer Science & Engineering\nMVJ College of Engineering, Bangalore - 560 067\nKarnataka, India"
            p = sh.text_frame.paragraphs[0]
            p.font.name = "Arial"
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = DARK_GRAY

output_filename = "GutScan_MVJ_Presentation.pptx"
prs.save(output_filename)
print(f"Presentation saved successfully as '{output_filename}'! Total slides: {len(prs.slides)}")
