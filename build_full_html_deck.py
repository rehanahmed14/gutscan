import os

html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GutScan AI • MVJ College of Engineering Technical Presentation</title>
    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --mvj-crimson: #C33726;
            --mvj-red: #B83220;
            --mvj-dark-red: #8B2014;
            --mvj-orange: #F18B17;
            --mvj-amber: #D35400;
            --mvj-navy: #1E3A8A;
            --mvj-dark-blue: #1A365D;
            --bg-canvas: #09090E;
            --bg-slide: #FFFFFF;
            --text-dark: #0F172A;
            --text-muted: #64748B;
            --text-body: #334155;
            --border-light: #E2E8F0;
            --panel-bg: #F8FAFC;
            --color-purple: #7E22CE;
            --color-purple-light: #FAF5FF;
            --color-blue: #0284C7;
            --color-blue-light: #F0F9FF;
            --color-green: #10B981;
            --color-green-light: #F0FDF4;
            --color-red: #DC2626;
            --color-red-light: #FEF2F2;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
        }

        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-canvas);
            color: var(--text-dark);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            overflow-x: hidden;
            user-select: none;
        }

        /* Ambient Background Glow */
        .ambient-aurora {
            position: fixed;
            inset: 0;
            pointer-events: none;
            z-index: 0;
            overflow: hidden;
        }
        .aurora-orb {
            position: absolute;
            border-radius: 50%;
            filter: blur(140px);
            opacity: 0.22;
        }
        .orb-1 { width: 650px; height: 650px; background: #C33726; top: -180px; left: -120px; }
        .orb-2 { width: 550px; height: 550px; background: #1E3A8A; bottom: -120px; right: -100px; }

        /* Floating Toolbar */
        .pres-toolbar {
            position: fixed;
            top: 14px;
            left: 50%;
            transform: translateX(-50%);
            display: flex;
            align-items: center;
            gap: 12px;
            background: rgba(18, 18, 28, 0.88);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.12);
            padding: 7px 18px;
            border-radius: 9999px;
            z-index: 100;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6);
        }

        .pres-brand-pill {
            display: flex;
            align-items: center;
            gap: 8px;
            color: #fff;
            font-size: 0.85rem;
            font-weight: 700;
            padding-right: 12px;
            border-right: 1px solid rgba(255, 255, 255, 0.15);
        }
        .pres-brand-pill span.badge-mvj {
            background: var(--mvj-crimson);
            padding: 2px 7px;
            border-radius: 4px;
            font-size: 0.7rem;
            font-weight: 800;
        }

        .pres-controls {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .tool-btn {
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.14);
            color: #E2E8F0;
            padding: 5px 12px;
            border-radius: 6px;
            font-size: 0.8rem;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
            transition: all 0.2s ease;
        }
        .tool-btn:hover {
            background: rgba(255, 255, 255, 0.2);
            color: #fff;
        }
        .slide-counter {
            font-family: 'JetBrains Mono', monospace;
            font-size: 0.82rem;
            font-weight: 700;
            color: #E2E8F0;
            padding: 0 8px;
        }

        /* Presentation Stage & Slide Container (16:9 Aspect Ratio) */
        .presentation-stage {
            position: relative;
            z-index: 10;
            width: 100%;
            max-width: 1320px;
            margin: 62px auto 30px;
            padding: 0 20px;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .slide-frame {
            position: relative;
            width: 100%;
            aspect-ratio: 16 / 9;
            background: var(--bg-slide);
            border-radius: 12px;
            box-shadow: 0 25px 65px -12px rgba(0, 0, 0, 0.8), 0 0 0 1px rgba(255, 255, 255, 0.08);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        /* Slide Items */
        .slide {
            position: absolute;
            inset: 0;
            display: flex;
            flex-direction: column;
            padding: 0;
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
            transition: opacity 0.35s ease, transform 0.35s ease;
            transform: scale(0.99);
        }
        .slide.active {
            opacity: 1;
            visibility: visible;
            pointer-events: auto;
            transform: scale(1);
        }

        /* ===================================================================== */
        /* AUTHENTIC MVJ TEMPLATE FRAMING (TOP BAR, BORDERS, FOOTER)             */
        /* ===================================================================== */

        .mvj-top-bar {
            height: 6px;
            width: 100%;
            background: var(--mvj-crimson);
            position: relative;
            flex-shrink: 0;
        }
        .mvj-top-bar::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            width: 55px;
            height: 100%;
            background: var(--mvj-orange);
            clip-path: polygon(0 0, 100% 0, 80% 100%, 0 100%);
        }

        .slide-header {
            height: 82px;
            padding: 10px 44px 8px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            background: #FFFFFF;
            flex-shrink: 0;
        }
        .slide-header-left {
            display: flex;
            flex-direction: column;
            gap: 2px;
        }
        .slide-category-eyebrow {
            font-size: 0.72rem;
            text-transform: uppercase;
            font-weight: 800;
            color: var(--mvj-crimson);
            letter-spacing: 0.06em;
        }
        .slide-title-group {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .title-glyph {
            color: var(--mvj-crimson);
            font-size: 1.25rem;
        }
        .slide-title {
            font-size: 1.55rem;
            font-weight: 800;
            color: var(--mvj-navy);
            letter-spacing: -0.02em;
        }
        .mvj-header-logo {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .mvj-header-logo img {
            height: 48px;
            width: auto;
            object-fit: contain;
        }

        .mvj-upper-border-line {
            height: 3px;
            width: calc(100% - 88px);
            margin: 0 44px;
            background: linear-gradient(90deg, var(--mvj-crimson) 0%, var(--mvj-orange) 45%, var(--mvj-crimson) 100%);
            flex-shrink: 0;
        }

        .slide-body {
            flex: 1;
            padding: 16px 44px 12px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            overflow: hidden;
            background: #FFFFFF;
            gap: 12px;
        }

        .mvj-down-border-line {
            height: 3px;
            width: calc(100% - 88px);
            margin: 0 44px;
            background: linear-gradient(90deg, var(--mvj-crimson) 0%, var(--mvj-orange) 65%, var(--mvj-crimson) 100%);
            flex-shrink: 0;
        }

        .slide-footer {
            height: 44px;
            padding: 6px 44px;
            background: #FFFFFF;
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: 0.70rem;
            color: var(--text-muted);
            font-weight: 500;
            position: relative;
            flex-shrink: 0;
        }
        .slide-footer::before {
            content: '';
            position: absolute;
            left: 0;
            bottom: 0;
            height: 4px;
            width: 100%;
            background: var(--mvj-crimson);
        }
        .footer-left { font-weight: 700; color: var(--mvj-crimson); }
        .footer-center { text-align: center; max-width: 75%; }
        .footer-right { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--text-dark); }

        /* ===================================================================== */
        /* SLIDE 1 (TITLE SLIDE) SPECIFIC STYLES                                */
        /* ===================================================================== */
        .title-slide-body {
            flex: 1;
            padding: 14px 44px 10px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            background: #FFFFFF;
        }
        .title-hero-logo {
            display: flex;
            flex-direction: column;
            align-items: center;
            text-align: center;
            margin-bottom: 6px;
        }
        .title-hero-logo img {
            height: 82px;
            width: auto;
            object-fit: contain;
            margin-bottom: 4px;
        }
        .title-hero-logo .autonomous-badge {
            font-size: 0.85rem;
            font-weight: 800;
            color: var(--mvj-crimson);
            text-transform: uppercase;
            letter-spacing: 0.12em;
        }

        .title-hero-content {
            text-align: center;
            margin: 4px 0 10px;
        }
        .title-hero-heading {
            font-size: 2.3rem;
            font-weight: 900;
            color: var(--mvj-crimson);
            letter-spacing: -0.02em;
            margin-bottom: 4px;
            text-transform: uppercase;
        }
        .title-hero-sub {
            font-size: 1.05rem;
            font-weight: 700;
            color: var(--mvj-navy);
            margin-bottom: 6px;
            line-height: 1.35;
        }
        .title-hero-desc {
            font-size: 0.82rem;
            color: var(--text-muted);
            max-width: 900px;
            margin: 0 auto;
            line-height: 1.4;
        }

        .title-panels-grid {
            display: grid;
            grid-template-columns: 1.15fr 1fr;
            gap: 20px;
            margin-top: 6px;
        }
        .title-panel {
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            padding: 12px 18px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }
        .title-panel.guide-panel {
            background: #FFFFFF;
        }
        .panel-header-title {
            font-size: 0.88rem;
            font-weight: 800;
            color: var(--mvj-crimson);
            text-transform: uppercase;
            letter-spacing: 0.05em;
            padding-bottom: 4px;
            border-bottom: 1.5px solid var(--border-light);
        }

        .students-list {
            display: flex;
            flex-direction: column;
            gap: 4px;
        }
        .student-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 3px 6px;
            border-radius: 4px;
            font-size: 0.84rem;
            color: var(--text-dark);
        }
        .student-row:nth-child(odd) {
            background: rgba(0, 0, 0, 0.025);
        }
        .student-name { font-weight: 600; color: var(--text-dark); }
        .student-usn { font-family: 'JetBrains Mono', monospace; font-weight: 700; color: var(--mvj-navy); font-size: 0.80rem; }

        .guide-info-box {
            display: flex;
            flex-direction: column;
            gap: 3px;
        }
        .guide-name {
            font-size: 1.05rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .guide-desig {
            font-size: 0.82rem;
            color: var(--text-muted);
            font-weight: 600;
        }
        .guide-dept-badge {
            font-size: 0.84rem;
            font-weight: 800;
            color: var(--mvj-navy);
            margin-top: 4px;
            text-transform: uppercase;
        }
        .guide-college-info {
            font-size: 0.74rem;
            color: var(--text-muted);
            line-height: 1.35;
        }

        /* Generic Card Grids & Layouts */
        .card-grid-2x2 {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
            flex: 1;
        }
        .card-grid-3col {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 12px;
            flex: 1;
        }
        .info-card {
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 8px;
            padding: 14px 18px;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        .info-card.card-blue { background: var(--color-blue-light); border-color: #BAE6FD; }
        .info-card.card-green { background: var(--color-green-light); border-color: #BBF7D0; }
        .info-card.card-red { background: var(--color-red-light); border-color: #FECACA; }
        .info-card.card-purple { background: var(--color-purple-light); border-color: #E9D5FF; }

        .card-title {
            font-size: 0.98rem;
            font-weight: 800;
            color: var(--text-dark);
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .card-title.c-red { color: var(--mvj-crimson); }
        .card-title.c-navy { color: var(--mvj-navy); }
        .card-title.c-green { color: #065F46; }
        .card-title.c-purple { color: var(--color-purple); }

        .card-body-text {
            font-size: 0.82rem;
            color: var(--text-body);
            line-height: 1.45;
        }

        .banner-highlight {
            border-radius: 8px;
            padding: 10px 16px;
            font-size: 0.84rem;
            line-height: 1.45;
            display: flex;
            flex-direction: column;
            gap: 2px;
        }
        .banner-highlight.bh-red { background: var(--color-red-light); border: 1.5px solid #FCA5A5; color: var(--mvj-crimson); }
        .banner-highlight.bh-blue { background: var(--color-blue-light); border: 1.5px solid #BAE6FD; color: var(--mvj-navy); }
        .banner-highlight.bh-green { background: var(--color-green-light); border: 1.5px solid #BBF7D0; color: #065F46; }

        /* Comparison Table */
        .comp-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.78rem;
            background: #fff;
            border-radius: 8px;
            overflow: hidden;
            box-shadow: 0 1px 3px rgba(0,0,0,0.08);
        }
        .comp-table th {
            background: var(--mvj-navy);
            color: #fff;
            padding: 8px 10px;
            font-weight: 700;
            text-align: center;
        }
        .comp-table th.th-highlight {
            background: var(--mvj-crimson);
        }
        .comp-table td {
            padding: 7px 10px;
            border-bottom: 1px solid var(--border-light);
            color: var(--text-body);
        }
        .comp-table td.col-gutscan {
            background: var(--color-green-light);
            font-weight: 700;
            color: #065F46;
            text-align: center;
        }
        .comp-table td.col-center {
            text-align: center;
        }
        .comp-table tr:nth-child(even) td:not(.col-gutscan) {
            background: var(--panel-bg);
        }

        /* Pipeline Steps Row */
        .pipeline-row {
            display: grid;
            grid-template-columns: repeat(6, 1fr);
            gap: 8px;
            margin-bottom: 8px;
        }
        .pipeline-step {
            background: var(--mvj-navy);
            color: #fff;
            border-radius: 6px;
            padding: 8px 10px;
            display: flex;
            flex-direction: column;
            gap: 2px;
        }
        .pipeline-step.step-alt { background: var(--mvj-crimson); }
        .pipe-title { font-size: 0.76rem; font-weight: 800; }
        .pipe-desc { font-size: 0.65rem; color: #E2E8F0; line-height: 1.25; }

        /* Metrics Row */
        .metrics-row {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
            margin-bottom: 6px;
        }
        .metric-card {
            background: var(--mvj-navy);
            color: #fff;
            border-radius: 8px;
            padding: 10px 14px;
            text-align: center;
        }
        .metric-card.m-alt { background: var(--mvj-crimson); }
        .metric-val { font-size: 1.6rem; font-weight: 900; }
        .metric-label { font-size: 0.72rem; color: #E2E8F0; }

        /* References List */
        .ref-list {
            display: flex;
            flex-direction: column;
            gap: 8px;
            font-size: 0.76rem;
            color: var(--text-body);
            line-height: 1.45;
        }
        .ref-item {
            padding: 6px 12px;
            background: var(--panel-bg);
            border-left: 3px solid var(--mvj-crimson);
            border-radius: 0 4px 4px 0;
        }
    </style>
</head>
<body>

    <!-- Ambient Glow Orbs -->
    <div class="ambient-aurora">
        <div class="aurora-orb orb-1"></div>
        <div class="aurora-orb orb-2"></div>
    </div>

    <!-- Floating Navigation Bar -->
    <header class="pres-toolbar">
        <div class="pres-brand-pill">
            <span class="badge-mvj">MVJCE</span>
            <span>GutScan AI Technical Presentation</span>
        </div>
        <div class="pres-controls">
            <button type="button" class="tool-btn" id="prev-btn" title="Previous Slide (← / PageUp)">◀ Prev</button>
            <span class="slide-counter" id="slide-counter">01 / 14</span>
            <button type="button" class="tool-btn" id="next-btn" title="Next Slide (→ / Space / PageDown)">Next ▶</button>
            <button type="button" class="tool-btn" id="fullscreen-btn" title="Toggle Fullscreen (F)">⛶ Fullscreen</button>
        </div>
    </header>

    <!-- Presentation Stage -->
    <main class="presentation-stage">
        <div class="slide-frame">

            <!-- ============================================================= -->
            <!-- SLIDE 1: TITLE SLIDE                                          -->
            <!-- ============================================================= -->
            <section class="slide active" id="slide-0" data-index="1">
                <div class="mvj-top-bar"></div>
                
                <div class="title-slide-body">
                    <div class="title-hero-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                        <span class="autonomous-badge">An Autonomous Institution</span>
                    </div>

                    <div class="mvj-upper-border-line" style="margin: 0 0 8px 0; width: 100%;"></div>

                    <div class="title-hero-content">
                        <h1 class="title-hero-heading">GUTSCAN AI</h1>
                        <h2 class="title-hero-sub">Evidence-Weighted Gut Microbiome Food Additive Intelligence &amp; Clean Indian Alternatives Platform</h2>
                        <p class="title-hero-desc">A Mobile-First Architectural Framework for Molecular Xenobiotic Additive Audit, Mucosal Risk Quantification, and Real-Time FSSAI Alternative Mapping</p>
                    </div>

                    <div class="title-panels-grid">
                        <div class="title-panel">
                            <div class="panel-header-title">Submitted By:</div>
                            <div class="students-list">
                                <div class="student-row">
                                    <span class="student-name">1. Shreedeep K Rai</span>
                                    <span class="student-usn">USN: 1MJ25CG039</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">2. Rehan Ahmed</span>
                                    <span class="student-usn">USN: 1MJ25CG032</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">3. Prajwal Nayak</span>
                                    <span class="student-usn">USN: 1MJ25CG025</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">4. Raghavendra Raju Naik</span>
                                    <span class="student-usn">USN: 1MJ25CG030</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">5. Nikhil Hegde</span>
                                    <span class="student-usn">USN: 1MJ25CG020</span>
                                </div>
                            </div>
                        </div>

                        <div class="title-panel guide-panel">
                            <div class="panel-header-title">Under the Guidance Of:</div>
                            <div class="guide-info-box">
                                <div class="guide-name">Dr. G Prathapkumar</div>
                                <div class="guide-desig">Associate Professor / Project Guide</div>
                                <div class="guide-dept-badge">DEPARTMENT OF COMPUTER SCIENCE AND DESIGN</div>
                                <div class="guide-college-info">
                                    MVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067<br>
                                    Academic Year 2025 – 2026
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">01 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 2: PROBLEM STATEMENT                                    -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-1" data-index="2">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">PROBLEM FORMULATION &amp; CLINICAL NEED</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">The Problem + Why Current Tools Fail</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="banner-highlight bh-red">
                        <strong>Problem Formulation:</strong> Over 70% of commercial packaged foods incorporate synthetic amphiphilic emulsifiers, non-nutritive sweeteners, and chemical stabilizers (FSSAI INS / EU E-numbers). Preclinical and human clinical data confirm these additives solubilize the intestinal MUC2 protective mucus layer, inducing gut dysbiosis and micro-inflammation. Current dietary tools completely fail to quantify this molecular toxicity.
                    </div>

                    <div class="card-grid-2x2">
                        <div class="info-card">
                            <div class="card-title c-red">❌ Fragmented &amp; Macro-Centric Dietary Myopia</div>
                            <p class="card-body-text">Existing consumer platforms (MyFitnessPal, HealthifyMe) exclusively compute caloric intake and macronutrient splits (Carbohydrates, Fats, Proteins). They completely ignore non-caloric xenobiotics that trigger systemic mucosal degradation.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">❌ Stealth Emulsifiers &amp; MUC2 Degradation</div>
                            <p class="card-body-text">Chemical detergents (Polysorbate 80, CMC E466, PGPR E476) reduce protective mucus thickness by up to 50%, facilitating direct bacterial translocation across epithelial membranes into circulation.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">❌ Deterministic Absence in Generative AI</div>
                            <p class="card-body-text">Generic Large Language Models (ChatGPT, Claude) lack verifiable biochemical databases. When queried, they produce non-deterministic hallucinations, cannot parse complex ingredient labels, and lack clinical evidence weighting.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">❌ Indian Retail &amp; Barcode Disconnect</div>
                            <p class="card-body-text">Western barcode tools (Yuka, Open Food Facts raw) possess negligible coverage of Indian EAN-13 barcodes (prefix 890). Furthermore, their alternative engines suggest expensive European products rather than affordable Indian whole foods.</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">02 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 3: LITERATURE SURVEY                                    -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-2" data-index="3">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">ACADEMIC LITERATURE REVIEW &amp; RESEARCH FOUNDATION</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Literature Survey &amp; Scientific Foundation</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="banner-highlight bh-blue">
                        <strong>Research Foundation:</strong> GutScan AI translates findings from published, peer-reviewed human clinical trials and in vivo gastroenterology research into an automated algorithmic evidence audit:
                    </div>

                    <div class="card-grid-2x2">
                        <div class="info-card card-blue">
                            <div class="card-title c-navy">📄 Chassaing et al. — Nature (2015)</div>
                            <p class="card-body-text"><strong>Title:</strong> Dietary emulsifiers impact mouse gut microbiota promoting colitis and metabolic syndrome.<br>
                            <strong>Key Finding:</strong> Common synthetic emulsifiers (Polysorbate 80, Carboxymethylcellulose) directly alter microbial diversity, reduce MUC2 mucosal thickness by ~50%, and enable bacterial encroachment.<br>
                            <strong>GutScan Translation:</strong> Direct Tier-2 evidence rating and 15–20 pt hazard penalty for synthetic emulsifiers.</p>
                        </div>
                        <div class="info-card card-blue">
                            <div class="card-title c-navy">📄 Suez et al. — Cell (2022)</div>
                            <p class="card-body-text"><strong>Title:</strong> Personalized microbiome-dependent effects of non-nutritive sweeteners on human glucose tolerance.<br>
                            <strong>Key Finding:</strong> Randomized double-blind clinical trial demonstrating sucralose and saccharin induce distinct microbiome and metabolomic shifts, directly impairing human glycemic control.<br>
                            <strong>GutScan Translation:</strong> Tier-1 clinical human evidence weight (1.0) applied to artificial sweeteners.</p>
                        </div>
                        <div class="info-card card-blue">
                            <div class="card-title c-navy">📄 Viennois et al. — Cancer Research (2017)</div>
                            <p class="card-body-text"><strong>Title:</strong> Dietary emulsifier-induced low-grade inflammation promotes colon carcinogenesis.<br>
                            <strong>Key Finding:</strong> Chronic dietary emulsifier exposure induced low-grade mucosal inflammation, altered gut bacterial ecology, and accelerated colorectal tumor development in murine models.<br>
                            <strong>GutScan Translation:</strong> Justified compounding penalty logic for additive cocktails.</p>
                        </div>
                        <div class="info-card card-blue">
                            <div class="card-title c-navy">📄 Monteiro et al. (2019) &amp; FSSAI Standards</div>
                            <p class="card-body-text"><strong>Title:</strong> Ultra-processed foods, diet quality, and health using the NOVA classification.<br>
                            <strong>Key Finding:</strong> Defined NOVA 4 ultra-processed foods characterized by 5+ industrial formulations substances. Cross-referenced with Indian FSSAI INS numbering nomenclature.<br>
                            <strong>GutScan Translation:</strong> Baseline NOVA 4 risk deductions and Indian INS regex mapping engine.</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">03 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 4: OBJECTIVES & SCOPE                                   -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-3" data-index="4">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">METHODOLOGICAL GOALS &amp; ENGINEERING MILESTONES</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Project Objectives &amp; Technical Scope</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="card-grid-2x2">
                        <div class="info-card card-green">
                            <div class="card-title c-green">🎯 Objective 1 — Multi-Symbology Ingestion &amp; Hardware Acceleration</div>
                            <p class="card-body-text">Develop a zero-latency, hardware-accelerated camera barcode ingestion pipeline supporting 10 barcode symbologies (EAN-13, EAN-8, UPC-A, Code-128) optimized for Indian retail. Implement client-side canvas downscaling and automated OCR.space cloud vision fallback for regional unindexed packaging packets.</p>
                        </div>
                        <div class="info-card card-purple">
                            <div class="card-title c-purple">🎯 Objective 2 — Evidence-Weighted Biological Scoring Formulation</div>
                            <p class="card-body-text">Formulate a deterministic, evidence-weighted 1–100 gut health scoring algorithm. Differentiate biochemical toxicity by clinical hierarchy: Human Randomized Trials (Weight: 1.0), Animal in vivo models (Weight: 0.7), and in vitro cell assays (Weight: 0.4), coupled with prebiotic dietary fiber offset bonuses.</p>
                        </div>
                        <div class="info-card card-purple">
                            <div class="card-title c-purple">🎯 Objective 3 — Hugging Face NLP Module &amp; Semantic Indian Swaps</div>
                            <p class="card-body-text">Incorporate Hugging Face Transformers.js in-browser sentence embeddings and an FSSAI-grounded Indian Food dataset. Compute cosine similarity vectors between ultra-processed snacks and traditional clean-label alternatives (millets, fermented foods, A2 dairy), delivering calculated score improvement (+Δ points).</p>
                        </div>
                        <div class="info-card card-green">
                            <div class="card-title c-green">🎯 Objective 4 — Domain-Level Non-Food Computer Vision Validation</div>
                            <p class="card-body-text">Engineer an intelligent domain validation filter (FoodValidator) to inspect OCR tokens and file contexts. Automatically reject non-edible inputs (automotive photos, academic lecture notes, electronics, furniture) with dedicated explanatory notices, preventing false gut-friendly ratings.</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">04 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 5: OUR SOLUTION                                         -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-4" data-index="5">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">PROPOSED SYSTEM &amp; VALUE PROPOSITION</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Our Solution – GutScan AI Platform</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="card-grid-2x2">
                        <div class="info-card">
                            <div class="card-title c-red">✓ Evidence-Weighted Score (1–100 Scale)</div>
                            <p class="card-body-text">Calculates a biological 1–100 score prioritizing peer-reviewed human clinical trials (1.0 weight) over animal models (0.7) and in vitro assays (0.4), with prebiotic dietary fiber rewards.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">✓ Molecular Xenobiotic Additive Audit</div>
                            <p class="card-body-text">High-speed regex boundary parser detects standardized INS codes (e.g., INS 476, INS 433, INS 466) and chemical names against a curated PubMed-referenced gastrointestinal database.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">✓ Clean Indian Swaps Engine (+Δ Points)</div>
                            <p class="card-body-text">Real-time category query mapping ultra-processed packaged items to indigenous, clean-label Indian alternatives (Ragi chips, A2 curd, millet noodles) with computed score improvement.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">✓ Multi-Tier Resilient Ingestion &amp; OCR Vision</div>
                            <p class="card-body-text">Zero-latency camera decoding across 10 symbologies (Indian EAN-13, UPC) with automatic OCR.space vision fallback for regional, unindexed Indian consumer packets.</p>
                        </div>
                    </div>

                    <div class="banner-highlight bh-green">
                        <strong>ℹ Core Innovation: Fault-Tolerant Hybrid Architecture &amp; Edge Intelligence</strong><br>
                        Automatically arbitrates between local verified cache, Open Food Facts Elasticsearch cluster, regional Indian nodes, and client-side OCR vision. The consumer never experiences a failed lookup.
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">05 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 6: COMPARISON TABLE                                     -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-5" data-index="6">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">COMPETITIVE BENCHMARKING &amp; CLINICAL VALIDATION</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Comparison with Existing Approaches</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <table class="comp-table">
                        <thead>
                            <tr>
                                <th>Feature / Capability</th>
                                <th>Generic Diet Apps<br>(MyFitnessPal)</th>
                                <th>Western Scanners<br>(Yuka / OpenFood)</th>
                                <th>Generic AI Wrappers<br>(ChatGPT / Claude)</th>
                                <th class="th-highlight">GutScan AI<br>(Our Solution)</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td><strong>Live Camera Barcode + OCR Fallback</strong></td>
                                <td class="col-center">✗ Manual typing only</td>
                                <td class="col-center">✓ Barcode only</td>
                                <td class="col-center">✗ Text prompt only</td>
                                <td class="col-gutscan">✓ 10 Symbologies + Cloud Vision OCR</td>
                            </tr>
                            <tr>
                                <td><strong>Gut Microbiome &amp; MUC2 Mucosa Focus</strong></td>
                                <td class="col-center">✗ Macros &amp; calories only</td>
                                <td class="col-center">⚠ Generic health score</td>
                                <td class="col-center">⚠ Unverified text output</td>
                                <td class="col-gutscan">✓ Dedicated MUC2 Mucosal Barrier Model</td>
                            </tr>
                            <tr>
                                <td><strong>Evidence Hierarchy (Human / Animal / In Vitro)</strong></td>
                                <td class="col-center">✗ No scientific weights</td>
                                <td class="col-center">✗ Arbitrary static deductions</td>
                                <td class="col-center">⚠ Hallucinates dietary claims</td>
                                <td class="col-gutscan">✓ Rigorous Multi-Tier Weighting (1.0/0.7/0.4)</td>
                            </tr>
                            <tr>
                                <td><strong>Indian EAN-13 (890...) Barcode Database</strong></td>
                                <td class="col-center">⚠ Incomplete crowdsource</td>
                                <td class="col-center">✗ High failure rate in India</td>
                                <td class="col-center">✗ No live retail barcode lookup</td>
                                <td class="col-gutscan">✓ Native Multi-Tier Indian Engine + Fallback</td>
                            </tr>
                            <tr>
                                <td><strong>Geo-Filtered Indian Clean Swaps (+Δ)</strong></td>
                                <td class="col-center">✗ None</td>
                                <td class="col-center">✗ Recommends EU brands</td>
                                <td class="col-center">⚠ Vague unverified tips</td>
                                <td class="col-gutscan">✓ Automated Indian Swaps with +Δ Points</td>
                            </tr>
                            <tr>
                                <td><strong>Auditable PubMed Citations &amp; Trace</strong></td>
                                <td class="col-center">✗ None</td>
                                <td class="col-center">✗ Proprietary black-box</td>
                                <td class="col-center">⚠ Hallucinated paper titles</td>
                                <td class="col-gutscan">✓ Direct PMID Links &amp; Verifiable Audit Trace</td>
                            </tr>
                        </tbody>
                    </table>

                    <div class="banner-highlight bh-red">
                        <strong>Key Differentiator:</strong> Microbiome-Specific Molecular Model + Native Indian Retail Localization + Multi-Tier Fault-Tolerant Ingestion + Real-Time Swaps.
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">06 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 7: SYSTEM ARCHITECTURE                                  -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-6" data-index="7">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">SYSTEM DESIGN &amp; PIPELINE ARCHITECTURE</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">System Architecture &amp; Data Pipeline</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="pipeline-row">
                        <div class="pipeline-step">
                            <div class="pipe-title">1. Ingestion</div>
                            <div class="pipe-desc">EAN-13 / Snap Scan / OCR Upload</div>
                        </div>
                        <div class="pipeline-step step-alt">
                            <div class="pipe-title">2. Multi-Tier API</div>
                            <div class="pipe-desc">Local → OFF World → Elastic → UPC</div>
                        </div>
                        <div class="pipeline-step">
                            <div class="pipe-title">3. Additive Parser</div>
                            <div class="pipe-desc">Regex &amp; INS / E-Number Mapping</div>
                        </div>
                        <div class="pipeline-step step-alt">
                            <div class="pipe-title">4. Scoring Engine</div>
                            <div class="pipe-desc">Evidence Weights + Fiber Bonus</div>
                        </div>
                        <div class="pipeline-step">
                            <div class="pipe-title">5. Swaps Engine</div>
                            <div class="pipe-desc">Category Query → HF Re-scoring (+Δ)</div>
                        </div>
                        <div class="pipeline-step step-alt">
                            <div class="pipe-title">6. Output Sheet</div>
                            <div class="pipe-desc">Interactive Drawer &amp; PubMed Audit</div>
                        </div>
                    </div>

                    <div class="card-grid-2x2">
                        <div class="info-card">
                            <div class="card-title c-navy">Branch A: Html5Qrcode Barcode Decoder</div>
                            <p class="card-body-text">Zero-latency hardware camera engine supporting 10 barcode symbologies (EAN-13, EAN-8, UPC-A, Code-128). Hardware-accelerated viewfinder with automatic torch and autofocus support.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-navy">Branch B: Computer Vision OCR Engine</div>
                            <p class="card-body-text">OCR.space cloud vision integration with client-side canvas downscaling under 1 MB. Extracts structured packaging text from regional packets lacking registered retail barcodes.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-navy">Branch C: Curated Microbial Toxicology DB</div>
                            <p class="card-body-text">Relational PostgreSQL / Supabase dataset mapping chemical food additives to peer-reviewed PubMed studies. Encodes specific mucosal hazard weights and clinical evidence classifications.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-navy">Branch D: Hugging Face Semantic Swaps Engine</div>
                            <p class="card-body-text">Transformers.js sentence embedding model matching ultra-processed query items with prebiotic-dense Indian whole-food alternatives, computing exact score improvements (+Δ points).</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">07 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 8: MATHEMATICAL FORMULATION & AI MODULE                  -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-7" data-index="8">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">ALGORITHMIC RIGOR &amp; HUGGING FACE NLP INTEGRATION</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Mathematical Formulation &amp; AI Module</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="banner-highlight bh-blue">
                        <div style="font-size: 0.88rem; font-weight: 800; color: var(--mvj-navy); margin-bottom: 2px;">
                            Mathematical Formulation — Evidence-Weighted Biological Scoring Engine:
                        </div>
                        <div style="font-family: 'JetBrains Mono', monospace; font-size: 1.05rem; font-weight: 800; color: var(--mvj-crimson); margin: 3px 0;">
                            Score = max(0, min(100,  100  -  Δ_NOVA  -  Σ [ Hazard_i × Weight_tier(i) ]  +  Bonus_fiber ))
                        </div>
                        <div style="font-size: 0.74rem; color: var(--text-dark);">
                            Where: Base = 100 pts | Δ_NOVA = 15 pts deduction for NOVA 4 ultra-processed foods | Bonus_fiber = +2 pts per gram of dietary fiber (capped at +10 pts).
                        </div>
                    </div>

                    <div class="card-grid-2x2">
                        <div class="info-card">
                            <div class="card-title c-red">🔬 Tiered Clinical Evidence Hierarchy:</div>
                            <div style="display: flex; flex-direction: column; gap: 6px; font-size: 0.78rem;">
                                <div><strong>Tier 1: Human Clinical Evidence (Weight: 1.0)</strong><br><span style="color: var(--text-muted);">Double-blind randomized controlled trials showing gut barrier dysfunction or glycemic impairment (e.g. Sucralose, Aspartame, CMC).</span></div>
                                <div><strong>Tier 2: Animal In Vivo Models (Weight: 0.7)</strong><br><span style="color: var(--text-muted);">Controlled rodent models demonstrating MUC2 degradation, bacterial encroachment, or colitis (e.g. Polysorbate 80, PGPR, Carrageenan).</span></div>
                                <div><strong>Tier 3: In Vitro Assays (Weight: 0.4)</strong><br><span style="color: var(--text-muted);">Cell-culture mucosal toxicity and surfactant dissolution tests (e.g. Sodium Benzoate, Potassium Sorbate).</span></div>
                            </div>
                        </div>

                        <div class="info-card">
                            <div class="card-title c-purple">🤗 Hugging Face AI Module &amp; Validation:</div>
                            <div style="display: flex; flex-direction: column; gap: 6px; font-size: 0.78rem;">
                                <div><strong>Sentence Transformers Cosine Similarity:</strong><br><span style="color: var(--text-muted);">Hugging Face all-MiniLM-L6-v2 embeddings calculate 384-dimensional dense vectors to match snacks with clean Indian alternatives: Sim(A, B) = (e_A · e_B) / (||e_A|| ||e_B||).</span></div>
                                <div><strong>Curated Indian Food Dataset Integration:</strong><br><span style="color: var(--text-muted);">Embedded 40+ verified Indian whole-food swaps (Ragi flours, Adukale Poha, A2 fermented curd, cold-pressed oils) indexed with calorie, fiber, and gut ratings.</span></div>
                                <div><strong>Domain-Level Non-Food Filter (FoodValidator):</strong><br><span style="color: var(--text-muted);">Dual-layer keyword and syntax verification engine prevents non-food pictures (cars, academic notes, hardware) from false gut scoring.</span></div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">08 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 9: TECHNOLOGY STACK                                     -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-8" data-index="9">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">MODERN WEB STANDARDS &amp; RESILIENT ARCHITECTURE</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Technology Stack &amp; Implementation</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="card-grid-3col">
                        <div class="info-card">
                            <div class="card-title c-red">Frontend UI &amp; Rendering</div>
                            <p class="card-body-text">HTML5 + CSS3 Glassmorphism + Vanilla ES2020+.<br>Zero framework overhead, instant mobile execution, GSAP animations, Lenis smooth scrolling.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">AI &amp; NLP Embeddings</div>
                            <p class="card-body-text">Hugging Face Transformers.js (all-MiniLM-L6-v2).<br>In-browser zero-shot sentence embeddings, semantic product matching, Indian food dataset.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Hardware &amp; Vision</div>
                            <p class="card-body-text">Html5Qrcode (10 Symbologies) + OCR.space API.<br>Hardware autofocus, sound chime feedback, canvas-downscaled cloud OCR vision fallback.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Data Pipeline &amp; Resolvers</div>
                            <p class="card-body-text">Open Food Facts Elastic Cluster + UPCitemdb.<br>5-tier product resolution with resilient multi-node fallback architecture.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Database &amp; State</div>
                            <p class="card-body-text">PostgreSQL / Supabase Real-Time Client.<br>Cloud-persisted toxicology tables with client-side seed database for offline scanning.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Edge Deployment</div>
                            <p class="card-body-text">Lightweight Python HTTP + Cloudflare Tunnel.<br>QUIC protocol edge deployment enabling secure HTTPS mobile camera access anywhere.</p>
                        </div>
                    </div>

                    <div class="banner-highlight bh-blue" style="padding: 6px 14px;">
                        <strong>Engineering Philosophy:</strong> Proven web standards and zero framework bloat. Custom clinical engineering where it counts: evidence weighting, OCR vision, and Hugging Face NLP.
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">09 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 10: WORKING IMPLEMENTATION & RESULTS                    -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-9" data-index="10">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">LIVE SYSTEM VALIDATION &amp; FEATURE WALKTHROUGH</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Experimental Results &amp; Working Demo</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="card-grid-2x2">
                        <div class="info-card card-green">
                            <div class="card-title c-green">📱 1. Live Barcode Scanning &amp; POS Viewfinder</div>
                            <p class="card-body-text">Verified on Indian packaged grocery items (Maggi Noodles 8901058852787, Adukale Poha 8906095290093, Coca-Cola, Nutella). Hardware camera viewfinder achieves sub-300ms barcode decoding with audio chime feedback and un-inverted orientation.</p>
                        </div>
                        <div class="info-card card-green">
                            <div class="card-title c-green">📊 2. Evidence-Weighted Results Half-Sheet</div>
                            <p class="card-body-text">Interactive GSAP-animated sliding sheet displays calibrated 0–100 gut score, color-coded health tiers (Gut-Friendly, Caution, High Gut Risk), detected stealth additives, and direct clickable PubMed PMIDs for clinical auditability.</p>
                        </div>
                        <div class="info-card card-green">
                            <div class="card-title c-green">🔄 3. Hugging Face Semantic Indian Swaps (+Δ)</div>
                            <p class="card-body-text">When an ultra-processed product scores under 60/100, the swaps engine automatically surfaces cleaner Indian alternatives with verified +Δ point improvements (e.g. Instant Noodles → Millet Noodles +34 pts).</p>
                        </div>
                        <div class="info-card card-red">
                            <div class="card-title c-red">🚫 4. Intelligent Non-Food Domain Rejection</div>
                            <p class="card-body-text">Verified with random non-grocery inputs (automotive vehicles, handwritten classroom notes, electronics, furniture). FoodValidator rejects non-food images with descriptive warning banners, preventing absurd false 85/100 Gut-Friendly scores.</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">10 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 11: IMPACT & REAL-WORLD USE CASES                       -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-10" data-index="11">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">CLINICAL, ECONOMIC &amp; CONSUMER EMPOWERMENT</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Impact &amp; Real-World Applications</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="metrics-row">
                        <div class="metric-card">
                            <div class="metric-val">1.4B+</div>
                            <div class="metric-label">Indian Consumers (Potential Reach)</div>
                        </div>
                        <div class="metric-card m-alt">
                            <div class="metric-val">300+</div>
                            <div class="metric-label">Cataloged Additives &amp; E-Numbers</div>
                        </div>
                        <div class="metric-card">
                            <div class="metric-val">PubMed</div>
                            <div class="metric-label">Evidence-Referenced Database</div>
                        </div>
                        <div class="metric-card m-alt">
                            <div class="metric-val">+34 pts</div>
                            <div class="metric-label">Average Clean Indian Swap Delta</div>
                        </div>
                    </div>

                    <div class="card-grid-2x2">
                        <div class="info-card">
                            <div class="card-title c-red">Point-of-Sale Grocery Scanning (Retail &amp; Mobile)</div>
                            <p class="card-body-text">Empowers shoppers in supermarket aisles to make instant evidence-informed decisions, unmasking hidden emulsifiers before purchase.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Clinical GI &amp; Preventive Healthcare Support</div>
                            <p class="card-body-text">Assists IBD, Crohn's, and ulcerative colitis patients in managing mucosal barrier risk alongside clinician dietary guidance.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Clean-Label Indian Food Manufacturers</div>
                            <p class="card-body-text">Provides empirical reformulation benchmarks to Indian FMCG startups to phase out synthetic thickeners and emulsifiers.</p>
                        </div>
                        <div class="info-card">
                            <div class="card-title c-red">Promotion of Indigenous Superfoods</div>
                            <p class="card-body-text">Drives dietary transition toward native Indian whole-food staples: Ragi, Jowar, Bajra, Foxtail Millets, and traditional A2 curd.</p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">11 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 12: CONCLUSION & FUTURE SCOPE                           -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-11" data-index="12">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">RESEARCH SUMMARY &amp; STRATEGIC ENHANCEMENTS</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Conclusion &amp; Future Roadmap</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="card-grid-2x2">
                        <div class="info-card card-blue">
                            <div class="card-title c-navy">🏆 Project Conclusions &amp; Key Deliverables</div>
                            <p class="card-body-text">
                                • Successfully designed and deployed an evidence-weighted gut health platform tailored for the Indian grocery retail ecosystem.<br><br>
                                • Eliminated arbitrary black-box scoring by grounding all additive risk calculations in peer-reviewed PubMed human clinical and animal models.<br><br>
                                • Solved Indian retail blind spots with a multi-tier fallback architecture, cloud OCR vision, and Hugging Face semantic matching.<br><br>
                                • Built an intelligent domain validation filter preventing non-food images from receiving false scores.
                            </p>
                        </div>

                        <div class="info-card card-green">
                            <div class="card-title c-green">🚀 Future Engineering Scope &amp; Enhancements</div>
                            <p class="card-body-text">
                                • <strong>Standalone Native Mobile App:</strong> Package into Android APK and iOS IPA via Capacitor.js with offline SQLite local database sync.<br><br>
                                • <strong>Personalized Microbiome Integration:</strong> Connect with user 16S rRNA microbiome stool sequencing test kits to dynamically adapt hazard weights.<br><br>
                                • <strong>Clinician Export Portal:</strong> Develop a secure dashboard for gastroenterologists and clinical dietitians to monitor patient additive exposure.<br><br>
                                • <strong>Crowdsourced Indian Product Hub:</strong> Community pipeline allowing consumers to upload regional Indian pantry products with instant validation.
                            </p>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">12 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 13: REFERENCES                                          -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-12" data-index="13">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">ACADEMIC BIBLIOGRAPHY &amp; CLINICAL SOURCES</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">References &amp; Scientific Citations</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="ref-list">
                        <div class="ref-item">
                            <strong>[1]</strong> B. Chassaing, O. Koren, J. K. Goodrich, et al., "Dietary emulsifiers impact the mouse gut microbiota promoting colitis and metabolic syndrome," <em>Nature</em>, vol. 519, no. 7541, pp. 92–96, 2015. PMID: 25731162.
                        </div>
                        <div class="ref-item">
                            <strong>[2]</strong> J. Suez, Y. Cohen, R. Valdés-Mas, et al., "Personalized microbiome-dependent effects of non-nutritive sweeteners on human glucose tolerance," <em>Cell</em>, vol. 185, no. 18, pp. 3307–3328, 2022. PMID: 35987213.
                        </div>
                        <div class="ref-item">
                            <strong>[3]</strong> E. Viennois, D. Merlin, A. T. Gewirtz, and B. Chassaing, "Dietary Emulsifier-Induced Low-Grade Inflammation Promotes Colon Carcinogenesis," <em>Cancer Research</em>, vol. 77, no. 1, pp. 27–40, 2017. PMID: 27821487.
                        </div>
                        <div class="ref-item">
                            <strong>[4]</strong> C. A. Monteiro, G. Cannon, M. Lawrence, et al., "Ultra-processed foods, diet quality, and health using the NOVA classification system," <em>Food and Agriculture Organization of the United Nations (FAO)</em>, Rome, 2019.
                        </div>
                        <div class="ref-item">
                            <strong>[5]</strong> Food Safety and Standards Authority of India (FSSAI), "Food Safety and Standards (Food Products Standards and Food Additives) Regulations, 2011," Ministry of Health and Family Welfare, Government of India, 2011.
                        </div>
                        <div class="ref-item">
                            <strong>[6]</strong> N. Reimers and I. Gurevych, "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks," in <em>Proc. 2019 Conference on Empirical Methods in Natural Language Processing (EMNLP)</em>, 2019, pp. 3982–3992.
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">13 / 14</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 14: THANK YOU                                           -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-13" data-index="14">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">DEPARTMENT OF COMPUTER SCIENCE AND DESIGN</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Thank You</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body" style="align-items: center; justify-content: center; text-align: center;">
                    <div style="max-width: 720px; padding: 20px; display: flex; flex-direction: column; align-items: center; gap: 12px;">
                        <h2 style="font-size: 2.8rem; font-weight: 900; color: var(--mvj-crimson); letter-spacing: -0.02em;">THANK YOU</h2>
                        <h3 style="font-size: 1.3rem; font-weight: 800; color: var(--mvj-navy);">Questions &amp; Discussion</h3>
                        <p style="font-size: 0.95rem; color: var(--text-muted); line-height: 1.5; margin-top: 6px;">
                            GutScan AI: Evidence-Weighted Gut Microbiome Food Additive Intelligence &amp; Indian Swaps Engine
                        </p>
                        <div style="margin-top: 14px; padding: 12px 24px; background: var(--panel-bg); border: 1.5px solid var(--border-light); border-radius: 8px;">
                            <strong style="color: var(--mvj-crimson); font-size: 0.92rem;">DEPARTMENT OF COMPUTER SCIENCE AND DESIGN</strong><br>
                            <span style="font-size: 0.84rem; color: var(--text-dark); font-weight: 600;">MVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067</span><br>
                            <span style="font-size: 0.78rem; color: var(--text-muted);">Karnataka, India • Academic Year 2025 – 2026</span>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">14 / 14</div>
                </div>
            </section>

        </div>
    </main>

    <!-- Navigation Logic -->
    <script>
        const slides = document.querySelectorAll('.slide');
        const counter = document.getElementById('slide-counter');
        const prevBtn = document.getElementById('prev-btn');
        const nextBtn = document.getElementById('next-btn');
        const fullscreenBtn = document.getElementById('fullscreen-btn');
        let currentIdx = 0;

        function showSlide(index) {
            if (index < 0) index = 0;
            if (index >= slides.length) index = slides.length - 1;
            
            slides.forEach((s, i) => {
                s.classList.toggle('active', i === index);
            });
            
            currentIdx = index;
            const currentNum = String(currentIdx + 1).padStart(2, '0');
            const totalNum = String(slides.length).padStart(2, '0');
            counter.textContent = `${currentNum} / ${totalNum}`;

            prevBtn.disabled = currentIdx === 0;
            nextBtn.disabled = currentIdx === slides.length - 1;
        }

        prevBtn.addEventListener('click', () => showSlide(currentIdx - 1));
        nextBtn.addEventListener('click', () => showSlide(currentIdx + 1));

        fullscreenBtn.addEventListener('click', () => {
            if (!document.fullscreenElement) {
                document.documentElement.requestFullscreen().catch(err => {
                    console.log('Fullscreen request error:', err);
                });
            } else {
                document.exitFullscreen();
            }
        });

        // Keyboard Navigation
        document.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
                e.preventDefault();
                showSlide(currentIdx + 1);
            } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
                e.preventDefault();
                showSlide(currentIdx - 1);
            } else if (e.key === 'Home') {
                e.preventDefault();
                showSlide(0);
            } else if (e.key === 'End') {
                e.preventDefault();
                showSlide(slides.length - 1);
            } else if (e.key.toLowerCase() === 'f') {
                e.preventDefault();
                fullscreenBtn.click();
            }
        });

        // Touch Swipe Navigation for mobile
        let touchStartX = 0;
        let touchEndX = 0;
        document.addEventListener('touchstart', e => {
            touchStartX = e.changedTouches[0].screenX;
        }, {passive: true});
        document.addEventListener('touchend', e => {
            touchEndX = e.changedTouches[0].screenX;
            if (touchStartX - touchEndX > 50) {
                showSlide(currentIdx + 1);
            } else if (touchEndX - touchStartX > 50) {
                showSlide(currentIdx - 1);
            }
        }, {passive: true});

        showSlide(0);
    </script>
</body>
</html>
"""

with open("presentation.html", "w", encoding="utf-8") as f:
    f.write(html_code)

print("Generated complete 14-slide presentation.html successfully!")
