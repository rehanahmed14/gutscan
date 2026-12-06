import os, re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GutScan AI • MVJ College of Engineering Presentation</title>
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

        /* Top Edge Crimson Bar with Orange Chevron Accent */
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

        /* MVJ Content Slide Header */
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

        /* UPPER BORDER LINE (Authentic MVJ Template Upper Horizontal Divider) */
        .mvj-upper-border-line {
            height: 3px;
            width: calc(100% - 88px);
            margin: 0 44px;
            background: linear-gradient(90deg, var(--mvj-crimson) 0%, var(--mvj-orange) 45%, var(--mvj-crimson) 100%);
            flex-shrink: 0;
        }

        /* Slide Body Content Area */
        .slide-body {
            flex: 1;
            padding: 18px 44px 14px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            overflow: hidden;
            background: #FFFFFF;
        }

        /* DOWN BORDER LINE (Authentic MVJ Template Down Horizontal Divider) */
        .mvj-down-border-line {
            height: 3px;
            width: calc(100% - 88px);
            margin: 0 44px;
            background: linear-gradient(90deg, var(--mvj-crimson) 0%, var(--mvj-orange) 65%, var(--mvj-crimson) 100%);
            flex-shrink: 0;
        }

        /* MVJ Template Slide Footer */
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
        .slide-footer::after {
            content: '';
            position: absolute;
            right: 0;
            bottom: 0;
            width: 45px;
            height: 100%;
            background: var(--mvj-orange);
            clip-path: polygon(40% 100%, 100% 0, 100% 100%);
            pointer-events: none;
        }
        .footer-left {
            font-weight: 800;
            color: var(--mvj-crimson);
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .footer-left::before {
            content: '❖';
            color: var(--mvj-orange);
            font-size: 0.8rem;
        }
        .footer-center {
            text-align: center;
            max-width: 68%;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
            color: #64748B;
        }
        .footer-right {
            font-family: 'JetBrains Mono', monospace;
            font-weight: 700;
            color: var(--text-dark);
            background: #F1F5F9;
            padding: 2px 8px;
            border-radius: 4px;
            margin-right: 18px;
        }

        /* ===================================================================== */
        /* SLIDE 0: TITLE SLIDE (PROPER MVJ TEMPLATE)                            */
        /* ===================================================================== */
        .slide-title-page {
            display: flex;
            flex-direction: column;
            height: 100%;
            padding: 16px 44px 0;
            background: #FFFFFF;
        }
        .mvj-title-header {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            margin-bottom: 10px;
        }
        .mvj-title-header img {
            height: 68px;
            width: auto;
            margin-bottom: 4px;
        }
        .mvj-autonomous-badge {
            font-size: 0.85rem;
            font-weight: 800;
            color: var(--mvj-crimson);
            letter-spacing: 0.05em;
            text-transform: uppercase;
        }

        .title-hero-content {
            text-align: center;
            margin: 8px 0 14px;
        }
        .title-hero-heading {
            font-size: 2.15rem;
            font-weight: 900;
            color: var(--mvj-crimson);
            letter-spacing: -0.02em;
            line-height: 1.15;
            margin-bottom: 4px;
        }
        .title-hero-sub {
            font-size: 1.12rem;
            font-weight: 800;
            color: var(--mvj-navy);
            margin-bottom: 4px;
        }
        .title-hero-desc {
            font-size: 0.82rem;
            color: var(--text-body);
            max-width: 950px;
            margin: 0 auto;
            line-height: 1.35;
        }

        .title-panels-grid {
            display: grid;
            grid-template-columns: 1.1fr 1fr;
            gap: 20px;
            flex: 1;
            margin-bottom: 12px;
        }
        .title-panel {
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            padding: 14px 20px;
            display: flex;
            flex-direction: column;
        }
        .title-panel.guide-panel {
            background: #FFFFFF;
        }
        .panel-header-title {
            font-size: 0.85rem;
            font-weight: 800;
            color: var(--mvj-crimson);
            text-transform: uppercase;
            letter-spacing: 0.04em;
            margin-bottom: 10px;
            padding-bottom: 6px;
            border-bottom: 1.5px solid #E2E8F0;
        }
        .students-list {
            display: flex;
            flex-direction: column;
            gap: 6px;
            flex: 1;
            justify-content: space-around;
        }
        .student-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            font-size: 0.86rem;
            padding: 4px 8px;
            border-radius: 6px;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
        }
        .student-name {
            font-weight: 600;
            color: var(--text-dark);
        }
        .student-usn {
            font-family: 'JetBrains Mono', monospace;
            font-weight: 700;
            color: var(--mvj-navy);
            background: #EFF6FF;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 0.8rem;
        }

        .guide-info-box {
            display: flex;
            flex-direction: column;
            gap: 4px;
            flex: 1;
            justify-content: center;
        }
        .guide-name {
            font-size: 1.05rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .guide-desig {
            font-size: 0.84rem;
            color: var(--text-muted);
            margin-bottom: 6px;
        }
        .guide-dept-badge {
            font-size: 0.82rem;
            font-weight: 800;
            color: var(--mvj-navy);
            background: #F1F5F9;
            padding: 6px 12px;
            border-radius: 6px;
            margin-bottom: 6px;
            border-left: 3px solid var(--mvj-crimson);
        }
        .guide-college-info {
            font-size: 0.78rem;
            color: var(--text-muted);
            line-height: 1.35;
        }

        /* ===================================================================== */
        /* SLIDE 1: PROBLEM STATEMENT                                            */
        /* ===================================================================== */
        .ps-headline-card {
            background: var(--color-red-light);
            border-left: 5px solid var(--color-red);
            border-radius: 8px;
            padding: 10px 18px;
            margin-bottom: 16px;
            font-size: 0.88rem;
            color: #991B1B;
            line-height: 1.45;
            flex-shrink: 0;
        }
        .ps-headline-card strong {
            color: #7F1D1D;
            font-weight: 800;
        }
        .ps-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
            flex: 1;
        }
        .ps-card {
            background: #FFFFFF;
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            padding: 14px 18px;
            display: flex;
            gap: 12px;
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .ps-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 18px -4px rgba(220, 38, 38, 0.12);
            border-color: #FCA5A5;
        }
        .ps-icon-badge {
            width: 32px;
            height: 32px;
            border-radius: 8px;
            background: #FEE2E2;
            color: var(--color-red);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1rem;
            font-weight: 900;
            flex-shrink: 0;
        }
        .ps-card-content h4 {
            font-size: 0.98rem;
            font-weight: 800;
            color: var(--text-dark);
            margin-bottom: 4px;
        }
        .ps-card-content p {
            font-size: 0.82rem;
            color: var(--text-body);
            line-height: 1.4;
        }

        /* ===================================================================== */
        /* SLIDE 2: PROPOSED SOLUTION                                            */
        /* ===================================================================== */
        .sol-banner {
            font-size: 1.05rem;
            font-weight: 700;
            color: var(--mvj-navy);
            margin-bottom: 14px;
            flex-shrink: 0;
        }
        .sol-banner span {
            color: var(--color-purple);
        }
        .sol-flow-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
            flex: 1;
            margin-bottom: 14px;
        }
        .sol-step-card {
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            padding: 14px 16px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }
        .sol-step-card.primary {
            background: var(--color-purple-light);
            border-color: #D8B4FE;
        }
        .sol-check-badge {
            width: 26px;
            height: 26px;
            border-radius: 50%;
            background: var(--color-green);
            color: #fff;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.85rem;
            font-weight: 900;
        }
        .sol-step-title {
            font-size: 0.94rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .sol-step-desc {
            font-size: 0.80rem;
            color: var(--text-body);
            line-height: 1.4;
        }
        .sol-callout {
            background: linear-gradient(135deg, #F0FDF4, #ECFDF5);
            border: 1.5px solid #A7F3D0;
            border-radius: 10px;
            padding: 10px 18px;
            display: flex;
            align-items: center;
            gap: 12px;
            font-size: 0.84rem;
            color: #065F46;
            flex-shrink: 0;
        }
        .sol-callout strong {
            color: #047857;
            font-size: 0.90rem;
        }

        /* ===================================================================== */
        /* SLIDE 3: COMPARISON TABLE                                             */
        /* ===================================================================== */
        .comparison-table-wrapper {
            flex: 1;
            margin-bottom: 12px;
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            overflow: hidden;
            display: flex;
        }
        table.comp-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.80rem;
            text-align: left;
        }
        table.comp-table th {
            background: #F1F5F9;
            color: #1E293B;
            padding: 9px 12px;
            font-weight: 800;
            border-bottom: 2px solid #CBD5E1;
        }
        table.comp-table th.col-highlight {
            background: var(--color-purple);
            color: #FFFFFF;
            font-size: 0.86rem;
            text-align: center;
        }
        table.comp-table td {
            padding: 8px 12px;
            border-bottom: 1px solid var(--border-light);
            color: var(--text-body);
            font-weight: 500;
        }
        table.comp-table tr:hover td {
            background: #F8FAFC;
        }
        table.comp-table td.col-highlight {
            background: var(--color-purple-light);
            color: #6B21A8;
            font-weight: 700;
            text-align: center;
            border-left: 2px solid #E9D5FF;
            border-right: 2px solid #E9D5FF;
        }
        .tbl-badge-yes { color: #059669; font-weight: 700; }
        .tbl-badge-no { color: #DC2626; font-weight: 700; }
        .tbl-badge-part { color: #D97706; font-weight: 700; }

        .diff-callout-card {
            background: var(--color-blue-light);
            border: 1.5px solid #BAE6FD;
            border-radius: 8px;
            padding: 10px 16px;
            display: flex;
            align-items: center;
            gap: 12px;
            font-size: 0.82rem;
            color: #0369A1;
            flex-shrink: 0;
        }
        .diff-callout-card strong {
            color: #0284C7;
            font-weight: 800;
        }

        /* ===================================================================== */
        /* SLIDE 4: SYSTEM ARCHITECTURE                                          */
        /* ===================================================================== */
        .pipeline-wrapper {
            margin-bottom: 14px;
            flex-shrink: 0;
        }
        .pipeline-title {
            font-size: 0.88rem;
            font-weight: 800;
            color: var(--text-dark);
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .pipeline-stages {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 6px;
        }
        .pipe-stage {
            flex: 1;
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 8px;
            padding: 8px 6px;
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 3px;
            min-height: 72px;
            justify-content: center;
        }
        .stage-num-badge {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            background: #2563EB;
            color: #fff;
            font-size: 0.70rem;
            font-weight: 800;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .stage-name {
            font-size: 0.76rem;
            font-weight: 800;
            color: var(--text-dark);
            line-height: 1.2;
        }
        .stage-sub {
            font-size: 0.64rem;
            color: var(--text-muted);
            line-height: 1.1;
        }
        .pipe-arrow {
            color: #94A3B8;
            font-weight: 900;
            font-size: 1rem;
        }

        .branches-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
            flex: 1;
        }
        .branch-card {
            background: #FFFFFF;
            border: 1.5px solid var(--border-light);
            border-radius: 8px;
            padding: 10px 12px;
            display: flex;
            flex-direction: column;
            gap: 5px;
        }
        .branch-header {
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .branch-letter {
            width: 20px;
            height: 20px;
            border-radius: 5px;
            background: var(--color-purple);
            color: #fff;
            font-size: 0.72rem;
            font-weight: 800;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .branch-name {
            font-size: 0.82rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .branch-desc {
            font-size: 0.74rem;
            color: var(--text-body);
            line-height: 1.35;
        }

        /* ===================================================================== */
        /* SLIDE 5: TECH STACK                                                   */
        /* ===================================================================== */
        .tech-table-wrapper {
            flex: 1;
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            overflow: hidden;
            margin-bottom: 12px;
            display: flex;
        }
        table.tech-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 0.80rem;
        }
        table.tech-table td {
            padding: 8px 14px;
            border-bottom: 1px solid var(--border-light);
        }
        .tech-layer-badge {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 3px 9px;
            border-radius: 5px;
            font-weight: 800;
            font-size: 0.75rem;
        }
        .badge-ui { background: #E0E7FF; color: #3730A3; }
        .badge-vis { background: #DCFCE7; color: #166534; }
        .badge-api { background: #FEF3C7; color: #92400E; }
        .badge-db { background: #EDE9FE; color: #5B21B6; }
        .badge-sci { background: #FCE7F3; color: #9D174D; }
        .badge-dep { background: #E0F2FE; color: #075985; }

        .phil-callout {
            background: #FFFBEB;
            border: 1.5px solid #FDE68A;
            border-radius: 8px;
            padding: 10px 16px;
            font-size: 0.82rem;
            color: #92400E;
            line-height: 1.4;
            flex-shrink: 0;
        }
        .phil-callout strong {
            color: #78350F;
            font-weight: 800;
        }

        /* ===================================================================== */
        /* SLIDE 6: IMPACT & USE CASES                                           */
        /* ===================================================================== */
        .impact-top-grid {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 10px;
            margin-bottom: 12px;
            flex-shrink: 0;
        }
        .impact-domain-card {
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 8px;
            padding: 10px 8px;
            text-align: center;
            display: flex;
            flex-direction: column;
            gap: 4px;
        }
        .impact-icon {
            font-size: 1.25rem;
        }
        .impact-domain-title {
            font-size: 0.80rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .impact-domain-desc {
            font-size: 0.68rem;
            color: var(--text-body);
            line-height: 1.25;
        }

        .impact-pillars-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 14px;
            flex: 1;
        }
        .pillar-card {
            background: #FFFFFF;
            border: 1.5px solid var(--border-light);
            border-radius: 10px;
            padding: 14px 16px;
            display: flex;
            flex-direction: column;
            gap: 6px;
        }
        .pillar-card:hover {
            border-color: #93C5FD;
            box-shadow: 0 6px 16px -3px rgba(37, 99, 235, 0.1);
        }
        .pillar-header {
            font-size: 0.95rem;
            font-weight: 800;
            color: var(--mvj-navy);
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .pillar-desc {
            font-size: 0.80rem;
            color: var(--text-body);
            line-height: 1.45;
        }

        /* ===================================================================== */
        /* SLIDE 7: THANK YOU SLIDE                                              */
        /* ===================================================================== */
        .ty-layout {
            display: flex;
            align-items: center;
            justify-content: space-between;
            height: 100%;
            padding: 20px 40px;
            gap: 40px;
        }
        .ty-left {
            flex: 1.2;
            display: flex;
            flex-direction: column;
            gap: 16px;
        }
        .ty-big-title {
            font-size: 3.4rem;
            font-weight: 900;
            color: var(--mvj-crimson);
            letter-spacing: -0.03em;
            line-height: 1;
        }
        .ty-sub {
            font-size: 1.15rem;
            font-weight: 700;
            color: var(--mvj-navy);
        }
        .ty-desc {
            font-size: 0.86rem;
            color: var(--text-body);
            line-height: 1.45;
        }
        .ty-right {
            flex: 1;
            background: var(--panel-bg);
            border: 1.5px solid var(--border-light);
            border-radius: 12px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 12px;
        }
        .ty-college-title {
            font-size: 1.1rem;
            font-weight: 800;
            color: var(--text-dark);
        }
        .ty-dept {
            font-size: 0.92rem;
            font-weight: 700;
            color: var(--mvj-crimson);
        }
        .ty-address {
            font-size: 0.82rem;
            color: var(--text-muted);
            line-height: 1.4;
        }

        /* Print / PDF Mode */
        @media print {
            body {
                background: #fff;
                padding: 0;
            }
            .pres-toolbar, .ambient-aurora {
                display: none !important;
            }
            .presentation-stage {
                margin: 0;
                padding: 0;
                max-width: 100%;
            }
            .slide-frame {
                box-shadow: none;
                border-radius: 0;
                page-break-after: always;
                height: 100vh;
                aspect-ratio: auto;
            }
            .slide {
                position: relative;
                opacity: 1 !important;
                visibility: visible !important;
                display: flex !important;
                transform: none !important;
                page-break-after: always;
                height: 100vh;
            }
        }
    </style>
</head>
<body>

    <div class="ambient-aurora">
        <div class="aurora-orb orb-1"></div>
        <div class="aurora-orb orb-2"></div>
    </div>

    <!-- Presentation Top Control Bar -->
    <header class="pres-toolbar">
        <div class="pres-brand-pill">
            <span class="badge-mvj">MVJCE</span>
            <span>GutScan AI</span>
        </div>
        <div class="pres-controls">
            <button class="tool-btn" id="prev-btn" title="Previous Slide (Left Arrow / PageUp)">◀ Prev</button>
            <div class="slide-counter" id="slide-counter">01 / 08</div>
            <button class="tool-btn" id="next-btn" title="Next Slide (Right Arrow / Space / PageDown)">Next ▶</button>
            <button class="tool-btn" id="fullscreen-btn" title="Toggle Fullscreen (F)">⛶ Fullscreen</button>
            <button class="tool-btn" onclick="window.print()" title="Print / Save to PDF">⎙ Print / PDF</button>
        </div>
    </header>

    <!-- Presentation Stage -->
    <main class="presentation-stage">
        <div class="slide-frame">

            <!-- ============================================================= -->
            <!-- SLIDE 0: TITLE SLIDE (PROPER MVJ TEMPLATE)                    -->
            <!-- ============================================================= -->
            <section class="slide active" id="slide-0" data-index="1">
                <div class="mvj-top-bar"></div>
                
                <div class="slide-title-page">
                    <div class="mvj-title-header">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                        <div class="mvj-autonomous-badge">An Autonomous Institution</div>
                    </div>

                    <!-- Upper Border Line -->
                    <div class="mvj-upper-border-line" style="margin: 0 0 10px 0; width: 100%;"></div>

                    <div class="title-hero-content">
                        <h1 class="title-hero-heading">GUTSCAN AI</h1>
                        <h2 class="title-hero-sub">Evidence-Weighted Gut Microbiome Food Additive Intelligence &amp; Clean Indian Alternatives Platform</h2>
                        <p class="title-hero-desc">A Mobile-First Architectural Framework for Molecular Xenobiotic Additive Audit, Mucosal Risk Quantification, and Real-Time FSSAI Alternative Mapping</p>
                    </div>

                    <!-- Side-by-Side 5 Members & Faculty Guide Panels -->
                    <div class="title-panels-grid">
                        <div class="title-panel">
                            <div class="panel-header-title">Submitted By:</div>
                            <div class="students-list">
                                <div class="student-row">
                                    <span class="student-name">1. [Student Name 1]</span>
                                    <span class="student-usn">USN: [1MJ21CS001]</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">2. [Student Name 2]</span>
                                    <span class="student-usn">USN: [1MJ21CS002]</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">3. [Student Name 3]</span>
                                    <span class="student-usn">USN: [1MJ21CS003]</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">4. [Student Name 4]</span>
                                    <span class="student-usn">USN: [1MJ21CS004]</span>
                                </div>
                                <div class="student-row">
                                    <span class="student-name">5. [Student Name 5]</span>
                                    <span class="student-usn">USN: [1MJ21CS005]</span>
                                </div>
                            </div>
                        </div>

                        <div class="title-panel guide-panel">
                            <div class="panel-header-title">Under the Guidance Of:</div>
                            <div class="guide-info-box">
                                <div class="guide-name">[Faculty Guide Name]</div>
                                <div class="guide-desig">[Assistant Professor / Project Guide]</div>
                                <div class="guide-dept-badge">DEPARTMENT OF COMPUTER SCIENCE &amp; ENGINEERING</div>
                                <div class="guide-college-info">
                                    MVJ College of Engineering, Near ITPB, Whitefield, Bangalore - 560 067<br>
                                    Academic Year 2025 – 2026
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- Down Border Line -->
                <div class="mvj-down-border-line"></div>

                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">01 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 1: PROBLEM STATEMENT                                    -->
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
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="ps-headline-card">
                        <strong>Problem Formulation:</strong> Over 70% of commercial packaged foods incorporate synthetic amphiphilic emulsifiers, non-nutritive sweeteners, and chemical stabilizers (FSSAI INS / EU E-numbers). Preclinical and human clinical data confirm these additives solubilize the intestinal MUC2 protective mucus layer, inducing gut dysbiosis and micro-inflammation. Current dietary tools completely fail to quantify this molecular toxicity.
                    </div>

                    <div class="ps-grid">
                        <div class="ps-card">
                            <div class="ps-icon-badge">❌</div>
                            <div class="ps-card-content">
                                <h4>[1.0] Fragmented &amp; Macro-Centric Dietary Myopia</h4>
                                <p>Existing consumer platforms (MyFitnessPal, HealthifyMe) exclusively compute caloric intake and macronutrient splits (Carbohydrates, Fats, Proteins). They completely ignore non-caloric xenobiotics that trigger systemic mucosal degradation.</p>
                            </div>
                        </div>

                        <div class="ps-card">
                            <div class="ps-icon-badge">❌</div>
                            <div class="ps-card-content">
                                <h4>[2.0] Stealth Emulsifiers &amp; MUC2 Degradation</h4>
                                <p>Chemical detergents (Polysorbate 80, CMC E466, PGPR E476) act as detergents, reducing mucus thickness by up to 50% and facilitating direct bacterial translocation across epithelial membranes into blood.</p>
                            </div>
                        </div>

                        <div class="ps-card">
                            <div class="ps-icon-badge">❌</div>
                            <div class="ps-card-content">
                                <h4>[3.0] Deterministic Absence in Generative AI</h4>
                                <p>Generic Large Language Models (ChatGPT, Claude) lack verifiable biochemical databases. When queried, they produce non-deterministic hallucinations, cannot parse complex ingredient labels, and lack clinical evidence weighting.</p>
                            </div>
                        </div>

                        <div class="ps-card">
                            <div class="ps-icon-badge">❌</div>
                            <div class="ps-card-content">
                                <h4>[4.0] Indian Retail &amp; Barcode Disconnect</h4>
                                <p>Western barcode tools (Yuka, Open Food Facts raw) possess negligible coverage of Indian EAN-13 barcodes (prefix 890). Furthermore, their alternative engines suggest expensive European products rather than affordable Indian whole foods.</p>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">02 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 2: PROPOSED SOLUTION                                    -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-2" data-index="3">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">PROPOSED SOLUTION &amp; SCIENTIFIC PILLARS</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Our Solution – GutScan AI Framework</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="sol-banner">
                        One Scan. Zero Guesswork. <span>Complete, Verifiable Gut Health Intelligence.</span>
                    </div>

                    <div class="sol-flow-grid">
                        <div class="sol-step-card primary">
                            <div class="sol-check-badge">✔</div>
                            <div class="sol-step-title">Evidence-Weighted Score</div>
                            <div class="sol-step-desc">Rigorous 1–100 gut score calculated by weighting human clinical trials (w = 1.0), animal models (w = 0.7), and in vitro assays (w = 0.4) with prebiotic fiber bonuses.</div>
                        </div>

                        <div class="sol-step-card">
                            <div class="sol-check-badge">✔</div>
                            <div class="sol-step-title">Molecular Additive Audit</div>
                            <div class="sol-step-desc">Instant detection of standardized E-numbers and stealth emulsifiers using regex word-boundary matching against curated PubMed toxicology databases.</div>
                        </div>

                        <div class="sol-step-card">
                            <div class="sol-check-badge">✔</div>
                            <div class="sol-step-title">Clean Indian Swaps (+Δ)</div>
                            <div class="sol-step-desc">Real-time category query for FSSAI-compliant Indian whole foods (millets, traditional fermented foods) with computed score improvements (+34 pts).</div>
                        </div>

                        <div class="sol-step-card">
                            <div class="sol-check-badge">✔</div>
                            <div class="sol-step-title">Dual Hardware &amp; OCR Engine</div>
                            <div class="sol-step-desc">10-symbology camera barcode scanning (Indian EAN-13, UPC) with integrated OCR.space cloud vision fallback for unindexed regional packets.</div>
                        </div>
                    </div>

                    <div class="sol-callout">
                        <span style="font-size: 1.25rem;">💡</span>
                        <div>
                            <strong>Core Innovation: Multi-Tier Resilient Architecture + Agentic Pipeline</strong><br>
                            Automatically arbitrates between local verified cache, Open Food Facts Elasticsearch cluster, regional Indian nodes, and high-res OCR vision. The user never picks a mode or suffers failed lookups.
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">03 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 3: COMPARISON WITH EXISTING APPROACHES                  -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-3" data-index="4">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">COMPETITIVE BENCHMARK &amp; DIFFERENTIATION</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Comparison with Existing Approaches</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="comparison-table-wrapper">
                        <table class="comp-table">
                            <thead>
                                <tr>
                                    <th style="width: 25%;">Feature / Capability</th>
                                    <th style="width: 18%;">Generic Diet Apps<br><span style="font-weight: 500; font-size: 0.72rem; color: #64748B;">(MyFitnessPal)</span></th>
                                    <th style="width: 18%;">Western Scanners<br><span style="font-weight: 500; font-size: 0.72rem; color: #64748B;">(Yuka / OpenFood)</span></th>
                                    <th style="width: 18%;">Generic AI<br><span style="font-weight: 500; font-size: 0.72rem; color: #64748B;">(ChatGPT / LLMs)</span></th>
                                    <th class="col-highlight" style="width: 21%;">GutScan AI<br><span style="font-weight: 600; font-size: 0.74rem;">(Our Solution)</span></th>
                                </tr>
                            </thead>
                            <tbody>
                                <tr>
                                    <td><strong>Live Camera Barcode + OCR Fallback</strong></td>
                                    <td><span class="tbl-badge-no">❌ Manual log only</span></td>
                                    <td><span class="tbl-badge-yes">✔ Barcode only</span></td>
                                    <td><span class="tbl-badge-no">❌ Text prompt only</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ 10 Symbologies + Cloud OCR</span></td>
                                </tr>
                                <tr>
                                    <td><strong>Gut Microbiome &amp; MUC2 Mucosa Focus</strong></td>
                                    <td><span class="tbl-badge-no">❌ Macros / Calories only</span></td>
                                    <td><span class="tbl-badge-part">⚠️ Generic Health Score</span></td>
                                    <td><span class="tbl-badge-part">⚠️ Unverified Text Output</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ Dedicated MUC2 Mucosal Model</span></td>
                                </tr>
                                <tr>
                                    <td><strong>Evidence Hierarchy (Human/Animal/In Vitro)</strong></td>
                                    <td><span class="tbl-badge-no">❌ No scientific weights</span></td>
                                    <td><span class="tbl-badge-no">❌ Arbitrary static deductions</span></td>
                                    <td><span class="tbl-badge-no">❌ Hallucinates claims</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ Rigorous Multi-Tier Weighting</span></td>
                                </tr>
                                <tr>
                                    <td><strong>Indian EAN-13 (890...) Barcode Database</strong></td>
                                    <td><span class="tbl-badge-part">⚠️ Crowdsourced / Incomplete</span></td>
                                    <td><span class="tbl-badge-no">❌ High failure rate in India</span></td>
                                    <td><span class="tbl-badge-no">❌ No real-time scan DB</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ Native Multi-Tier Indian Engine</span></td>
                                </tr>
                                <tr>
                                    <td><strong>Geo-Filtered Indian Clean Swaps (+Δ)</strong></td>
                                    <td><span class="tbl-badge-no">❌ None</span></td>
                                    <td><span class="tbl-badge-no">❌ Recommends European brands</span></td>
                                    <td><span class="tbl-badge-part">⚠️ Vague unverified tips</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ Automated Indian Swaps with +Δ</span></td>
                                </tr>
                                <tr>
                                    <td><strong>Auditable PubMed Citations &amp; Trace</strong></td>
                                    <td><span class="tbl-badge-no">❌ None</span></td>
                                    <td><span class="tbl-badge-no">❌ Proprietary black-box</span></td>
                                    <td><span class="tbl-badge-no">❌ Hallucinated paper titles</span></td>
                                    <td class="col-highlight"><span class="tbl-badge-yes">✔ Direct PMID Links &amp; Audit Trace</span></td>
                                </tr>
                            </tbody>
                        </table>
                    </div>

                    <div class="diff-callout-card">
                        <span style="font-size: 1.25rem;">🚀</span>
                        <div>
                            <strong>What makes GutScan AI definitively different:</strong><br>
                            Microbiome-specific molecular model + Native Indian retail localization + Multi-tier fault-tolerant ingestion + Real-time clean alternative rescoring.
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">04 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 4: SYSTEM ARCHITECTURE                                  -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-4" data-index="5">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">MODULAR ARCHITECTURAL BLUEPRINT</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">System Architecture &amp; Processing Pipeline</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="pipeline-wrapper">
                        <div class="pipeline-title">
                            <span>●</span> Six-Stage Data &amp; Scoring Pipeline:
                        </div>
                        <div class="pipeline-stages">
                            <div class="pipe-stage">
                                <div class="stage-num-badge">1</div>
                                <div class="stage-name">Ingestion</div>
                                <div class="stage-sub">EAN-13 / Snap Scan<br>OCR Upload</div>
                            </div>
                            <div class="pipe-arrow">➔</div>
                            <div class="pipe-stage">
                                <div class="stage-num-badge">2</div>
                                <div class="stage-name">Multi-Tier API</div>
                                <div class="stage-sub">Local ➔ OFF World<br>Elasticsearch ➔ UPC</div>
                            </div>
                            <div class="pipe-arrow">➔</div>
                            <div class="pipe-stage">
                                <div class="stage-num-badge">3</div>
                                <div class="stage-name">Additive Parser</div>
                                <div class="stage-sub">Regex &amp; E-Number<br>Normalization</div>
                            </div>
                            <div class="pipe-arrow">➔</div>
                            <div class="pipe-stage">
                                <div class="stage-num-badge">4</div>
                                <div class="stage-name">Scoring Engine</div>
                                <div class="stage-sub">Clinical Weights<br>+ Fiber Bonus</div>
                            </div>
                            <div class="pipe-arrow">➔</div>
                            <div class="pipe-stage">
                                <div class="stage-num-badge">5</div>
                                <div class="stage-name">Swaps Engine</div>
                                <div class="stage-sub">Category Search<br>Re-scoring (+Δ)</div>
                            </div>
                            <div class="pipe-arrow">➔</div>
                            <div class="pipe-stage">
                                <div class="stage-num-badge">6</div>
                                <div class="stage-name">Output Sheet</div>
                                <div class="stage-sub">Half-Sheet UI<br>&amp; Audit Trace</div>
                            </div>
                        </div>
                    </div>

                    <div style="font-size: 0.88rem; font-weight: 800; color: var(--text-dark); margin-bottom: 8px;">
                        <span>●</span> Four Specialist Engine Branches:
                    </div>

                    <div class="branches-grid">
                        <div class="branch-card">
                            <div class="branch-header">
                                <span class="branch-letter">A</span>
                                <span class="branch-name">Barcode Hardware Decoder</span>
                            </div>
                            <div class="branch-desc">Html5Qrcode engine supporting 10 symbologies (EAN-13, EAN-8, UPC-A, Code-128) with hardware viewfinder &amp; un-inverted natural camera orientation.</div>
                        </div>

                        <div class="branch-card">
                            <div class="branch-header">
                                <span class="branch-letter">B</span>
                                <span class="branch-name">Computer Vision OCR Engine</span>
                            </div>
                            <div class="branch-desc">OCR.space cloud engine with client-side canvas downscaling under 1MB, optimized for structured ingredient label text parsing.</div>
                        </div>

                        <div class="branch-card">
                            <div class="branch-header">
                                <span class="branch-letter">C</span>
                                <span class="branch-name">Molecular Toxicology Database</span>
                            </div>
                            <div class="branch-desc">Curated molecular toxicology tables linking chemical additives directly to peer-reviewed PubMed studies (Chassaing, Suez, Viennois).</div>
                        </div>

                        <div class="branch-card">
                            <div class="branch-header">
                                <span class="branch-letter">D</span>
                                <span class="branch-name">Indian Swaps Engine</span>
                            </div>
                            <div class="branch-desc">Geo-filtered FSSAI database providing instant score delta comparison (+Δ) against millet snacks, clean yogurts, and traditional items.</div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">05 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 5: TECHNOLOGY STACK                                     -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-5" data-index="6">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">TECHNICAL ARCHITECTURE &amp; SPECIFICATIONS</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Technology Stack &amp; Specifications</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="tech-table-wrapper">
                        <table class="tech-table">
                            <tbody>
                                <tr>
                                    <td style="width: 22%;"><span class="tech-layer-badge badge-ui">Frontend UI</span></td>
                                    <td style="width: 48%; font-weight: 700; color: #1E293B;">HTML5 + CSS3 Cosmic Glassmorphism + Vanilla ES2020+ JavaScript</td>
                                    <td style="width: 30%; color: #64748B;">Zero framework overhead, instant 60 FPS mobile execution.</td>
                                </tr>
                                <tr>
                                    <td><span class="tech-layer-badge badge-vis">Vision &amp; Hardware</span></td>
                                    <td style="font-weight: 700; color: #1E293B;">Html5Qrcode (10 Symbologies) + Web Audio API + OCR.space REST API</td>
                                    <td style="color: #64748B;">Hardware camera autofocus, sound chime, cloud label text extraction.</td>
                                </tr>
                                <tr>
                                    <td><span class="tech-layer-badge badge-api">Data Pipeline</span></td>
                                    <td style="font-weight: 700; color: #1E293B;">Open Food Facts Elasticsearch Cluster + Regional v0/v2 APIs + UPCitemdb</td>
                                    <td style="color: #64748B;">High-speed &lt;300ms product resolution with 5-tier fallback resiliency.</td>
                                </tr>
                                <tr>
                                    <td><span class="tech-layer-badge badge-db">Database &amp; State</span></td>
                                    <td style="font-weight: 700; color: #1E293B;">PostgreSQL / Supabase Real-Time Client + LocalStorage + SessionStorage</td>
                                    <td style="color: #64748B;">Cloud toxicology persistence with zero-latency offline seed fallback.</td>
                                </tr>
                                <tr>
                                    <td><span class="tech-layer-badge badge-sci">Scientific Base</span></td>
                                    <td style="font-weight: 700; color: #1E293B;">NOVA Ultra-Processing Scale + Curated PubMed Microbiota Index</td>
                                    <td style="color: #64748B;">Clinical trial evidence hierarchy (Human, Animal, In Vitro).</td>
                                </tr>
                                <tr>
                                    <td><span class="tech-layer-badge badge-dep">Deployment</span></td>
                                    <td style="font-weight: 700; color: #1E293B;">Lightweight Portable HTTP Server + PWA-Ready Asset Architecture</td>
                                    <td style="color: #64748B;">Runs anywhere on desktop, iOS Safari, or Android Chrome.</td>
                                </tr>
                            </tbody>
                        </table>
                    </div>

                    <div class="phil-callout">
                        <strong>⚙️ Core Engineering Philosophy:</strong><br>
                        Proven open-source tools and web standards everywhere. Custom scientific engineering where it matters — the evidence-weighted scoring algorithm, multi-tier API fallback, and real-time Indian alternative rescoring.
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">06 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 6: IMPACT & USE CASES                                   -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-6" data-index="7">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">REAL-WORLD IMPLEMENTATION &amp; CLINICAL IMPACT</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Impact Analysis &amp; Real-World Implementation</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="impact-top-grid">
                        <div class="impact-domain-card">
                            <div class="impact-icon">🛒</div>
                            <div class="impact-domain-title">Consumer Health</div>
                            <div class="impact-domain-desc">Everyday grocery shoppers avoid stealth detergents and inflammatory additives.</div>
                        </div>

                        <div class="impact-domain-card">
                            <div class="impact-icon">🩺</div>
                            <div class="impact-domain-title">Preventive Care</div>
                            <div class="impact-domain-desc">Patients with IBD, IBS, and metabolic syndrome protect mucosal barrier integrity.</div>
                        </div>

                        <div class="impact-domain-card">
                            <div class="impact-icon">🌾</div>
                            <div class="impact-domain-title">Indian Food Market</div>
                            <div class="impact-domain-desc">Drives demand for clean-label Indian millet brands and traditional fermented foods.</div>
                        </div>

                        <div class="impact-domain-card">
                            <div class="impact-icon">🔬</div>
                            <div class="impact-domain-title">Clinical Research</div>
                            <div class="impact-domain-desc">Provides structured, evidence-weighted additive impact metrics for nutritionists.</div>
                        </div>

                        <div class="impact-domain-card">
                            <div class="impact-icon">🏷️</div>
                            <div class="impact-domain-title">Label Transparency</div>
                            <div class="impact-domain-desc">Exposes deceptive 'diet/healthy' marketing claims with FSSAI/INS alignment.</div>
                        </div>
                    </div>

                    <div class="impact-pillars-grid">
                        <div class="pillar-card">
                            <div class="pillar-header">
                                <span>👥</span> Social Impact
                            </div>
                            <div class="pillar-desc">
                                Democratizes complex microbiome science into simple, actionable 0–100 scores for every Indian household regardless of scientific background.
                            </div>
                        </div>

                        <div class="pillar-card">
                            <div class="pillar-header">
                                <span>📈</span> Economic Impact
                            </div>
                            <div class="pillar-desc">
                                Mitigates long-term national healthcare expenditure on chronic gastrointestinal disorders, metabolic syndrome, and systemic inflammation.
                            </div>
                        </div>

                        <div class="pillar-card">
                            <div class="pillar-header">
                                <span>🌱</span> Public Health &amp; Trust
                            </div>
                            <div class="pillar-desc">
                                Transforms passive consumer purchasing into evidence-grounded decisions, holding commercial food manufacturers accountable to clean-label standards.
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">07 / 08</div>
                </div>
            </section>

            <!-- ============================================================= -->
            <!-- SLIDE 7: THANK YOU SLIDE (MVJ TEMPLATE)                       -->
            <!-- ============================================================= -->
            <section class="slide" id="slide-7" data-index="8">
                <div class="mvj-top-bar"></div>
                <div class="slide-header">
                    <div class="slide-header-left">
                        <span class="slide-category-eyebrow">CONCLUSION &amp; ACKNOWLEDGEMENTS</span>
                        <div class="slide-title-group">
                            <span class="title-glyph">❖</span>
                            <h2 class="slide-title">Thank You</h2>
                        </div>
                    </div>
                    <div class="mvj-header-logo">
                        <img src="mvj_logo.png" alt="MVJ College of Engineering Logo" onerror="this.src='https://upload.wikimedia.org/wikipedia/en/thumb/e/ef/MVJ_College_of_Engineering_logo.png/320px-MVJ_College_of_Engineering_logo.png'">
                    </div>
                </div>
                <div class="mvj-upper-border-line"></div>

                <div class="slide-body">
                    <div class="ty-layout">
                        <div class="ty-left">
                            <div class="ty-big-title">THANK YOU</div>
                            <div class="ty-sub">GutScan AI • Clean Food Intelligence Platform</div>
                            <p class="ty-desc">
                                We sincerely thank the faculty, evaluators, and administration of MVJ College of Engineering for their continuous mentorship and guidance throughout this project.
                            </p>
                        </div>

                        <div class="ty-right">
                            <div class="ty-college-title">MVJ College of Engineering</div>
                            <div class="ty-dept">Department of Computer Science &amp; Engineering</div>
                            <div class="ty-address">
                                Near ITPB, Whitefield, Bangalore - 560 067<br>
                                Karnataka, India<br>
                                Academic Year 2025 – 2026
                            </div>
                        </div>
                    </div>
                </div>

                <div class="mvj-down-border-line"></div>
                <div class="slide-footer">
                    <div class="footer-left">An Autonomous Institute</div>
                    <div class="footer-center">Affiliated to VTU, Belagavi, Approved By AICTE, New Delhi, Recognized by UGC under 2(f) &amp; 12(B), Accredited by NBA &amp; NAAC</div>
                    <div class="footer-right">08 / 08</div>
                </div>
            </section>

        </div>
    </main>

    <!-- Interactive Navigation Scripts -->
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

        // Touch Swipe Navigation for mobile/touchpads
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
    f.write(html_content)

print(f"presentation.html created successfully! Size: {len(html_content)} bytes")
