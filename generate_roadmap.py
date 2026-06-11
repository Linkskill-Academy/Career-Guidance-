#!/usr/bin/env python3
import os
import base64
from weasyprint import HTML, CSS

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(SCRIPT_DIR, "Logo1.png")
OUTPUT_PATH = os.path.join(SCRIPT_DIR, "Manager_Ready_Roadmap_Oppiliappan.pdf")

# Encode logo as base64
with open(LOGO_PATH, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode()
logo_data_uri = f"data:image/png;base64,{logo_b64}"

HTML_CONTENT = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}

  body {{
    font-family: 'Inter', sans-serif;
    background: #F8F9FC;
    color: #333;
    font-size: 10pt;
    line-height: 1.6;
  }}

  /* ===== PAGE SETUP ===== */
  .page {{
    width: 210mm;
    min-height: 297mm;
    background: #ffffff;
    position: relative;
    page-break-after: always;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}
  .page:last-child {{ page-break-after: avoid; }}

  .page-content {{
    flex: 1;
    padding: 18mm 16mm 10mm 16mm;
  }}

  /* ===== FOOTER ===== */
  .footer {{
    border-top: 2px solid #F5A623;
    padding: 4mm 16mm;
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: #ffffff;
    min-height: 14mm;
  }}
  .footer-logo {{ height: 22px; object-fit: contain; }}
  .footer-center {{
    font-style: italic;
    color: #1B4B8A;
    font-size: 8pt;
    font-weight: 500;
    text-align: center;
  }}
  .footer-page {{
    font-size: 8pt;
    color: #888;
    font-weight: 400;
  }}

  /* ===== COVER PAGE ===== */
  .cover {{
    background: #1B4B8A;
    min-height: 297mm;
    position: relative;
    display: flex;
    flex-direction: column;
  }}
  .cover-bg {{
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background-image: url('https://images.unsplash.com/photo-1512453979798-5ea266f8880c?w=1200&q=80');
    background-size: cover;
    background-position: center;
    opacity: 0.4;
  }}
  .cover-overlay {{
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: rgba(27,75,138,0.62);
  }}
  .cover-inner {{
    position: relative;
    z-index: 2;
    flex: 1;
    display: flex;
    flex-direction: column;
    padding: 14mm 16mm 4mm 16mm;
  }}
  .cover-header {{
    display: flex;
    justify-content: flex-end;
    margin-bottom: 6mm;
  }}
  .cover-logo {{ height: 36px; }}
  .cover-gold-rule {{
    height: 3px;
    background: linear-gradient(to right, #F5A623, transparent);
    margin-bottom: 18mm;
    border-radius: 2px;
  }}
  .cover-main {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }}
  .cover-title {{
    font-size: 32pt;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.15;
    letter-spacing: -0.5px;
    margin-bottom: 5mm;
  }}
  .cover-subtitle {{
    font-size: 13pt;
    font-weight: 600;
    color: #F5A623;
    margin-bottom: 3mm;
  }}
  .cover-tagline {{
    font-size: 10pt;
    color: #d0dff5;
    margin-bottom: 12mm;
    font-weight: 300;
    letter-spacing: 0.5px;
  }}
  .cover-quote-box {{
    background: rgba(27,75,138,0.72);
    border: 1px solid rgba(245,166,35,0.4);
    border-radius: 14px;
    padding: 8mm 12mm;
    max-width: 130mm;
    margin: 0 auto 12mm auto;
  }}
  .cover-quote {{
    font-size: 15pt;
    font-style: italic;
    color: #ffffff;
    line-height: 1.5;
    font-weight: 500;
  }}
  .cover-badge {{
    background: #F5A623;
    color: #1B4B8A;
    font-weight: 800;
    font-size: 9pt;
    padding: 3mm 8mm;
    border-radius: 30px;
    display: inline-block;
    margin-bottom: 12mm;
    letter-spacing: 0.3px;
    text-transform: uppercase;
  }}
  .cover-footer-text {{
    text-align: center;
    color: rgba(255,255,255,0.82);
    font-size: 9pt;
    margin-top: auto;
    padding-bottom: 6mm;
  }}
  .cover-footer-text strong {{ color: #ffffff; font-weight: 600; }}

  /* ===== HEADINGS ===== */
  .section-heading {{
    font-size: 17pt;
    font-weight: 800;
    color: #1B4B8A;
    margin-bottom: 5mm;
    line-height: 1.2;
  }}
  .section-subheading {{
    font-size: 13pt;
    font-weight: 700;
    color: #1B4B8A;
    margin-bottom: 4mm;
    margin-top: 6mm;
  }}

  /* ===== GOLD DIVIDER ===== */
  .gold-divider {{
    height: 2px;
    background: linear-gradient(to right, #F5A623, #f5c66355);
    margin: 6mm 0;
    border-radius: 2px;
  }}

  /* ===== BODY TEXT ===== */
  .body-text {{
    color: #555;
    font-size: 9.5pt;
    line-height: 1.75;
    margin-bottom: 4mm;
  }}

  /* ===== PAGE 2 — GOAL CARDS ===== */
  .cards-row {{
    display: flex;
    gap: 5mm;
    margin-top: 3mm;
  }}
  .goal-card {{
    flex: 1;
    background: #ffffff;
    border-left: 4px solid #1B4B8A;
    border-radius: 12px;
    padding: 5mm 5mm 5mm 5mm;
    box-shadow: 0 2px 10px rgba(27,75,138,0.10);
    position: relative;
  }}
  .goal-number {{
    font-size: 22pt;
    font-weight: 900;
    color: #F5A623;
    line-height: 1;
    margin-bottom: 1mm;
  }}
  .goal-title {{
    font-size: 9.5pt;
    font-weight: 700;
    color: #1B4B8A;
    margin-bottom: 2mm;
  }}
  .goal-desc {{ font-size: 8.5pt; color: #666; line-height: 1.6; }}

  /* ===== PAGE 3 — STRENGTHS ===== */
  .strengths-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4mm;
    margin-bottom: 4mm;
  }}
  .strength-card {{
    background: #EEF3FB;
    border-radius: 12px;
    padding: 5mm;
    box-shadow: 0 1px 6px rgba(27,75,138,0.08);
  }}
  .strength-num {{ font-size: 16pt; font-weight: 900; color: #F5A623; line-height: 1; margin-bottom: 1mm; }}
  .strength-title {{ font-size: 9pt; font-weight: 700; color: #1B4B8A; margin-bottom: 2mm; }}
  .strength-desc {{ font-size: 8pt; color: #666; line-height: 1.6; }}
  .strength-image {{
    float: right;
    width: 42mm;
    height: 42mm;
    object-fit: cover;
    border-radius: 12px;
    margin-left: 4mm;
    margin-bottom: 3mm;
    box-shadow: 0 2px 10px rgba(0,0,0,0.12);
  }}

  /* Role pills */
  .roles-wrap {{ display: flex; flex-wrap: wrap; gap: 3mm; margin: 3mm 0; }}
  .role-pill {{
    border: 1.5px solid #F5A623;
    color: #1B4B8A;
    background: #ffffff;
    border-radius: 20px;
    padding: 2mm 5mm;
    font-size: 8.5pt;
    font-weight: 600;
  }}
  .roles-note {{ font-size: 8pt; color: #888; font-style: italic; margin-top: 2mm; }}

  /* ===== PAGE 4 — ROADMAP ===== */
  .roadmap-header-banner {{
    position: relative;
    border-radius: 12px;
    overflow: hidden;
    margin-bottom: 5mm;
    height: 28mm;
  }}
  .roadmap-banner-bg {{
    position: absolute; top:0;left:0;right:0;bottom:0;
    background-image: url('https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=1200&q=80');
    background-size: cover; background-position: center;
    opacity: 0.35;
  }}
  .roadmap-banner-overlay {{
    position: absolute; top:0;left:0;right:0;bottom:0;
    background: rgba(27,75,138,0.82);
  }}
  .roadmap-banner-inner {{
    position: relative; z-index: 2;
    padding: 5mm 8mm;
    display: flex; flex-direction: column; justify-content: center; height: 100%;
  }}
  .roadmap-banner-inner .section-heading {{ color: #fff; margin-bottom: 1mm; }}
  .roadmap-note {{
    color: #F5A623;
    font-size: 8.5pt;
    font-weight: 500;
  }}
  .phase-block {{ margin-bottom: 5mm; border-radius: 12px; overflow: hidden; box-shadow: 0 2px 10px rgba(27,75,138,0.10); }}
  .phase-header {{
    background: #1B4B8A;
    padding: 3mm 6mm;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .phase-label {{
    font-size: 10pt;
    font-weight: 800;
    color: #F5A623;
  }}
  .phase-title {{ font-size: 10pt; font-weight: 700; color: #fff; }}
  .phase-weeks {{ font-size: 8.5pt; color: rgba(255,255,255,0.8); font-weight: 400; }}
  .phase-body {{
    background: #ffffff;
    padding: 4mm 6mm;
  }}
  .phase-body ul {{ list-style: none; padding: 0; margin: 0; }}
  .phase-body ul li {{
    padding: 1mm 0 1mm 5mm;
    font-size: 8.5pt;
    color: #555;
    line-height: 1.55;
    position: relative;
  }}
  .phase-body ul li::before {{
    content: '·';
    position: absolute;
    left: 0;
    color: #F5A623;
    font-size: 14pt;
    line-height: 1;
    top: 0.5mm;
  }}
  .phase-deliverable {{
    background: #ECFDF5;
    padding: 2.5mm 6mm;
    font-size: 8.5pt;
    color: #065f46;
    font-weight: 600;
  }}

  /* ===== PAGE 5 — LINKEDIN + PROGRAMS ===== */
  .linkedin-cards {{ display: flex; gap: 5mm; margin: 3mm 0; }}
  .linkedin-card-before {{
    flex: 1; background: #FEF2F2;
    border-left: 2px solid #ef4444;
    border-radius: 12px; padding: 5mm;
  }}
  .linkedin-card-after {{
    flex: 1; background: #ECFDF5;
    border-left: 2px solid #22c55e;
    border-radius: 12px; padding: 5mm;
  }}
  .lc-label-red {{
    display: inline-block;
    background: #ef4444; color: #fff;
    font-size: 7pt; font-weight: 700;
    padding: 1mm 3mm; border-radius: 4px; margin-bottom: 2mm;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .lc-label-green {{
    display: inline-block;
    background: #22c55e; color: #fff;
    font-size: 7pt; font-weight: 700;
    padding: 1mm 3mm; border-radius: 4px; margin-bottom: 2mm;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .lc-text-red {{ color: #7f1d1d; font-size: 9pt; font-weight: 600; line-height: 1.5; }}
  .lc-text-green {{ color: #14532d; font-size: 9pt; font-weight: 600; line-height: 1.5; }}

  /* Program cards */
  .program-cards {{ display: flex; gap: 5mm; margin: 3mm 0; }}
  .program-card-starter {{
    flex: 1;
    background: #fff;
    border: 2px solid #F5A623;
    border-radius: 12px;
    padding: 6mm;
    box-shadow: 0 2px 10px rgba(245,166,35,0.12);
  }}
  .program-card-full {{
    flex: 1;
    background: #EEF3FB;
    border: 2px solid #1B4B8A;
    border-radius: 12px;
    padding: 6mm;
    box-shadow: 0 2px 10px rgba(27,75,138,0.10);
  }}
  .prog-badge-gold {{
    display: block; text-align: center;
    background: #F5A623; color: #1B4B8A;
    font-size: 7pt; font-weight: 800;
    padding: 1.5mm 4mm; border-radius: 20px;
    margin: 0 auto 3mm auto; width: fit-content;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .prog-badge-navy {{
    display: block; text-align: center;
    background: #1B4B8A; color: #fff;
    font-size: 7pt; font-weight: 800;
    padding: 1.5mm 4mm; border-radius: 20px;
    margin: 0 auto 3mm auto; width: fit-content;
    text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .prog-title {{ text-align: center; font-size: 12pt; font-weight: 800; color: #1B4B8A; margin-bottom: 1mm; }}
  .prog-price-gold {{ text-align: center; font-size: 20pt; font-weight: 900; color: #F5A623; margin-bottom: 1mm; }}
  .prog-price-navy {{ text-align: center; font-size: 20pt; font-weight: 900; color: #1B4B8A; margin-bottom: 1mm; }}
  .prog-duration {{ text-align: center; font-size: 8pt; color: #777; margin-bottom: 3mm; }}
  .prog-divider {{ border: none; border-top: 1px solid #e5e7eb; margin: 2mm 0; }}
  .prog-includes {{ list-style: none; padding: 0; margin: 0; }}
  .prog-includes li {{
    font-size: 8pt; color: #555;
    padding: 1mm 0 1mm 5mm; position: relative; line-height: 1.5;
  }}
  .prog-includes li::before {{
    content: '●';
    position: absolute; left: 0;
    color: #F5A623; font-size: 6pt; top: 2mm;
  }}
  .prog-note {{
    font-style: italic; color: #F5A623;
    font-size: 7.5pt; margin-top: 3mm; text-align: center;
    font-weight: 500;
  }}
  .cta-box {{
    border: 2px solid #F5A623;
    background: #fff;
    border-radius: 12px;
    padding: 5mm 8mm;
    text-align: center;
    margin-top: 4mm;
  }}
  .cta-heading {{ font-size: 12pt; font-weight: 800; color: #1B4B8A; margin-bottom: 2mm; }}
  .cta-sub {{ font-size: 8pt; color: #888; }}

  /* ===== BONUS DAY PAGES ===== */
  .day-banner {{
    position: relative;
    height: 32mm;
    border-radius: 0;
    overflow: hidden;
    margin: -18mm -16mm 5mm -16mm;
  }}
  .day-banner-bg {{
    position: absolute; top:0;left:0;right:0;bottom:0;
    background-size: cover; background-position: center;
    opacity: 0.35;
  }}
  .day-banner-overlay {{
    position: absolute; top:0;left:0;right:0;bottom:0;
    background: rgba(27,75,138,0.72);
  }}
  .day-banner-inner {{
    position: relative; z-index: 2;
    height: 100%; display: flex; flex-direction: column;
    align-items: center; justify-content: center;
    padding: 4mm 16mm;
  }}
  .day-badge {{
    background: #F5A623; color: #1B4B8A;
    font-size: 7pt; font-weight: 800;
    padding: 1mm 4mm; border-radius: 20px;
    margin-bottom: 2mm; text-transform: uppercase; letter-spacing: 0.5px;
  }}
  .day-heading {{ font-size: 18pt; font-weight: 900; color: #fff; margin-bottom: 1mm; }}
  .day-subheading {{ font-size: 10pt; font-weight: 600; color: #F5A623; }}

  /* Task cards */
  .task-card {{
    background: #F8F9FC;
    border-radius: 12px;
    padding: 4mm 5mm;
    margin-bottom: 3mm;
    display: flex;
    gap: 4mm;
    align-items: flex-start;
    box-shadow: 0 1px 5px rgba(27,75,138,0.07);
  }}
  .task-num {{
    font-size: 18pt; font-weight: 900;
    color: #F5A623; line-height: 1; min-width: 10mm;
  }}
  .task-body {{ flex: 1; }}
  .task-q {{ font-size: 9.5pt; font-weight: 700; color: #1B4B8A; margin-bottom: 1mm; }}
  .task-desc {{ font-size: 8.5pt; color: #666; line-height: 1.6; }}

  .day-bottom-strip {{
    background: #F5A623;
    margin: 4mm -16mm -10mm -16mm;
    padding: 4mm 16mm;
    font-size: 9pt;
    color: #fff;
    font-weight: 600;
    text-align: center;
    border-radius: 0;
  }}

  /* Day accent image */
  .day-accent-img {{
    float: right;
    width: 32mm; height: 32mm;
    object-fit: cover;
    border-radius: 12px;
    margin-left: 4mm;
    margin-bottom: 3mm;
    box-shadow: 0 2px 8px rgba(0,0,0,0.13);
  }}

  /* Project brief card */
  .project-brief {{
    border-radius: 12px;
    overflow: hidden;
    box-shadow: 0 2px 12px rgba(27,75,138,0.12);
    margin-bottom: 4mm;
  }}
  .project-brief-header {{
    background: #1B4B8A;
    padding: 3mm 6mm;
    font-size: 10pt; font-weight: 800; color: #F5A623;
    letter-spacing: 0.5px;
  }}
  .project-brief-body {{ background: #fff; padding: 5mm 6mm; }}
  .brief-title {{ font-size: 11pt; font-weight: 800; color: #1B4B8A; margin-bottom: 2mm; }}
  .brief-label-gray {{ font-size: 8pt; font-weight: 700; color: #555; margin: 2mm 0 1mm 0; text-transform: uppercase; letter-spacing: 0.3px; }}
  .brief-label-gold {{ font-size: 8pt; font-weight: 700; color: #F5A623; margin: 2mm 0 1mm 0; text-transform: uppercase; letter-spacing: 0.3px; }}
  .brief-label-green {{ font-size: 8pt; font-weight: 700; color: #059669; margin: 2mm 0 1mm 0; }}
  .brief-text {{ font-size: 8.5pt; color: #555; line-height: 1.65; }}
  .brief-columns {{ font-size: 8pt; color: #1B4B8A; font-weight: 600; font-style: italic; line-height: 1.7; }}

  /* CTA final */
  .cta-final {{
    border: 2px solid #1B4B8A;
    background: #FFF8E7;
    border-radius: 12px;
    padding: 5mm 8mm;
    text-align: center;
    margin-top: 3mm;
  }}
  .cta-final-heading {{ font-size: 13pt; font-weight: 800; color: #1B4B8A; margin-bottom: 2mm; }}
  .cta-final-para {{ font-size: 8.5pt; color: #555; line-height: 1.65; margin-bottom: 3mm; }}
  .pills-row {{ display: flex; gap: 4mm; justify-content: center; margin: 3mm 0; }}
  .pill-gold {{ background: #F5A623; color: #1B4B8A; font-weight: 700; font-size: 8.5pt; padding: 2mm 6mm; border-radius: 20px; }}
  .pill-navy {{ background: #1B4B8A; color: #fff; font-weight: 700; font-size: 8.5pt; padding: 2mm 6mm; border-radius: 20px; }}
  .cta-action {{ font-size: 10pt; font-weight: 800; color: #1B4B8A; margin: 2mm 0 1mm 0; }}
  .cta-tiny {{ font-size: 7.5pt; color: #888; }}

  @page {{
    size: A4;
    margin: 0;
  }}
  @media print {{
    .page {{ page-break-after: always; }}
    .page:last-child {{ page-break-after: avoid; }}
  }}
</style>
</head>
<body>

<!-- ==================== PAGE 1 — COVER ==================== -->
<div class="page cover">
  <div class="cover-bg"></div>
  <div class="cover-overlay"></div>
  <div class="cover-inner">
    <div class="cover-header">
      <img src="{logo_data_uri}" class="cover-logo" alt="Linkskill Logo">
    </div>
    <div class="cover-gold-rule"></div>
    <div class="cover-main">
      <div class="cover-title">Your Manager-Ready<br>Transformation Plan</div>
      <div class="cover-subtitle">Prepared exclusively for Oppiliappan Kasinathan</div>
      <div class="cover-tagline">Supply Chain Professional → Analytics Manager</div>
      <div class="cover-quote-box">
        <div class="cover-quote">"You are not starting over.<br>You are levelling up."</div>
      </div>
      <div class="cover-badge">✦ Includes Your FREE 3-Day Kickstart — Starts Today ✦</div>
    </div>
    <div class="cover-footer-text">
      <strong>Prepared by Sreemathy Sampath | Linkskill Academy</strong><br>
      Proof Over Paperwork
    </div>
  </div>
  <!-- Cover footer -->
  <div class="footer" style="border-top: 2px solid #F5A623; background: rgba(27,75,138,0.7); position: relative; z-index: 3;">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center" style="color: #F5A623;">Proof Over Paperwork</span>
    <span class="footer-page" style="color: #ccc;">1</span>
  </div>
</div>

<!-- ==================== PAGE 2 ==================== -->
<div class="page">
  <div class="page-content">
    <div class="section-heading">You Are Already Ahead</div>
    <p class="body-text">
      Based on our conversation, I want you to see yourself clearly. You have years of real supply chain experience, an 18-month AI/ML/Data Science course almost complete, hands-on projects in SQL and hypothesis testing, and the self-awareness to know exactly what needs work. That combination is rare. This program is not about starting over — it is about packaging everything you already have and positioning it for the manager role you deserve.
    </p>
    <div class="gold-divider"></div>
    <div class="section-subheading">What You Want — Heard Clearly</div>
    <div class="cards-row">
      <div class="goal-card">
        <div class="goal-number">01</div>
        <div class="goal-title">Project-Led Technical Growth</div>
        <div class="goal-desc">You self-study SQL, Python/Colab and n8n. I guide exactly what projects to build, which datasets to use, and how to frame every output for maximum employer impact.</div>
      </div>
      <div class="goal-card">
        <div class="goal-number">02</div>
        <div class="goal-title">Automation Side Hustle</div>
        <div class="goal-desc">We design your side hustle together — niche selection, automation workflow build, offer creation, and strategy to approach your first paying client.</div>
      </div>
      <div class="goal-card">
        <div class="goal-number">03</div>
        <div class="goal-title">Communication &amp; Executive Storytelling</div>
        <div class="goal-desc">You will present data insights to top management with clarity, confidence, and executive presence — not just reports, but decisions.</div>
      </div>
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">2</span>
  </div>
</div>

<!-- ==================== PAGE 3 ==================== -->
<div class="page">
  <div class="page-content">
    <div class="section-heading">Your Unfair Advantages</div>
    <img src="https://images.unsplash.com/photo-1557804506-669a67965ba0?w=600&q=80" class="strength-image" alt="Professional presenting">
    <div class="strengths-grid">
      <div class="strength-card">
        <div class="strength-num">1</div>
        <div class="strength-title">Domain Authority</div>
        <div class="strength-desc">Your SCM experience is not background — it is the qualification. Most data candidates have zero business context. You have years of it.</div>
      </div>
      <div class="strength-card">
        <div class="strength-num">2</div>
        <div class="strength-title">Real Project Work</div>
        <div class="strength-desc">SQL and hypothesis testing projects already done. We polish, reframe, and present them powerfully.</div>
      </div>
      <div class="strength-card">
        <div class="strength-num">3</div>
        <div class="strength-title">Self-Aware &amp; Coachable</div>
        <div class="strength-desc">You already identified the gap. That puts you ahead of 80% of candidates who discover this only after failed interviews.</div>
      </div>
      <div class="strength-card">
        <div class="strength-num">4</div>
        <div class="strength-title">Manager Mindset</div>
        <div class="strength-desc">You want to lead, not just code. Right ambition, right level — and it pays significantly more.</div>
      </div>
    </div>
    <div class="gold-divider"></div>
    <div class="section-subheading">Roles Built Exactly For You</div>
    <div class="roles-wrap">
      <span class="role-pill">Supply Chain Analytics Manager</span>
      <span class="role-pill">Demand Planning Manager</span>
      <span class="role-pill">Operations Analytics Manager</span>
      <span class="role-pill">SCM Business Intelligence Lead</span>
      <span class="role-pill">Digital Transformation Manager</span>
      <span class="role-pill">Operations Excellence Manager</span>
    </div>
    <p class="roles-note">Dubai market: AED 120,000 – AED 300,000+ per year for experienced profiles in these roles.</p>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">3</span>
  </div>
</div>

<!-- ==================== PAGE 4 — ROADMAP ==================== -->
<div class="page">
  <div class="page-content">
    <div class="roadmap-header-banner">
      <div class="roadmap-banner-bg" style="background-image: url('https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=1200&q=80');"></div>
      <div class="roadmap-banner-overlay"></div>
      <div class="roadmap-banner-inner">
        <div class="section-heading" style="color:#fff; margin-bottom:1mm;">Your Coaching Roadmap</div>
        <div class="roadmap-note">2 live sessions per week &nbsp;|&nbsp; 24 sessions total &nbsp;|&nbsp; WhatsApp support throughout</div>
      </div>
    </div>

    <div class="phase-block">
      <div class="phase-header">
        <span class="phase-label">Phase 1</span>
        <span class="phase-title">Build Your Proof</span>
        <span class="phase-weeks">Weeks 1–4</span>
      </div>
      <div class="phase-body">
        <ul>
          <li>SQL projects using real supply chain datasets — you build, I review and frame the business impact</li>
          <li>Spreadsheet dashboard: inventory or demand planning scenario</li>
          <li>Python/Colab project: one applied SCM problem (forecasting or segmentation)</li>
          <li>n8n automation: one workflow solving a real business repetitive task</li>
        </ul>
      </div>
      <div class="phase-deliverable">★ Deliverable: 3 portfolio-ready projects with business impact narratives — GitHub ready</div>
    </div>

    <div class="phase-block">
      <div class="phase-header">
        <span class="phase-label">Phase 2</span>
        <span class="phase-title">Build Your Side Hustle</span>
        <span class="phase-weeks">Weeks 5–8</span>
      </div>
      <div class="phase-body">
        <ul>
          <li>Identify your automation niche: logistics, trading, HR, or finance teams</li>
          <li>Design 2 automation workflows clients will pay for</li>
          <li>Build your offer: workflow demo + before/after impact + one-pager pitch</li>
          <li>Strategy: how to approach your first 3 clients</li>
        </ul>
      </div>
      <div class="phase-deliverable">★ Deliverable: 1 live automation offer with pitch document — ready to sell</div>
    </div>

    <div class="phase-block">
      <div class="phase-header">
        <span class="phase-label">Phase 3</span>
        <span class="phase-title">Communication &amp; Career Launch</span>
        <span class="phase-weeks">Weeks 9–12</span>
      </div>
      <div class="phase-body">
        <ul>
          <li>Resume rebuilt — ATS optimised, manager-level narrative, SCM + analytics framing</li>
          <li>LinkedIn transformation — headline, summary, featured section, full positioning</li>
          <li>BLUF method: present insights like a manager, not an analyst</li>
          <li>Mock interviews — SCM analytics manager specific, recorded and reviewed</li>
          <li>Salary negotiation language for Dubai market</li>
        </ul>
      </div>
      <div class="phase-deliverable">★ Deliverable: Manager-ready resume + LinkedIn + 2 mock interview sessions completed</div>
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">4</span>
  </div>
</div>

<!-- ==================== PAGE 5 — LINKEDIN + PROGRAMS ==================== -->
<div class="page">
  <div class="page-content">
    <div class="section-heading">Your New LinkedIn Identity</div>
    <div class="linkedin-cards">
      <div class="linkedin-card-before">
        <span class="lc-label-red">Today</span>
        <div class="lc-text-red">Supply Chain Professional |<br>Completed Data Science Course</div>
      </div>
      <div class="linkedin-card-after">
        <span class="lc-label-green">After This Program</span>
        <div class="lc-text-green">Supply Chain Professional | Data Science &amp; Analytics | SQL · Python · ML | Demand Forecasting &amp; Operations Analytics Manager</div>
      </div>
    </div>

    <div class="gold-divider"></div>
    <div class="section-subheading">Choose Your Starting Point</div>

    <div class="program-cards">
      <div class="program-card-starter">
        <span class="prog-badge-gold">Start Here</span>
        <div class="prog-title">30-Day Kickstart</div>
        <div class="prog-price-gold">₹10,000</div>
        <div class="prog-duration">30 days &nbsp;|&nbsp; 8 sessions &nbsp;|&nbsp; Twice a week</div>
        <hr class="prog-divider">
        <ul class="prog-includes">
          <li>Project direction — first 2 projects assigned</li>
          <li>Resume rebuild <em>(value ₹8,000)</em></li>
          <li>LinkedIn transformation</li>
          <li>WhatsApp support throughout</li>
        </ul>
        <div class="prog-note">₹10,000 adjusts toward the Full Program if you upgrade anytime.</div>
      </div>
      <div class="program-card-full">
        <span class="prog-badge-navy">Most Recommended</span>
        <div class="prog-title">12-Week Full Transformation</div>
        <div class="prog-price-navy">₹30,000</div>
        <div class="prog-duration">12 weeks &nbsp;|&nbsp; 24 sessions &nbsp;|&nbsp; Twice a week</div>
        <hr class="prog-divider">
        <ul class="prog-includes">
          <li>Everything in Starter, plus:</li>
          <li>All 3 project phases fully guided</li>
          <li>Automation side hustle build</li>
          <li>Communication &amp; executive presence coaching</li>
          <li>Mock interviews + salary negotiation</li>
          <li>Full career launch strategy</li>
        </ul>
      </div>
    </div>

    <div class="cta-box">
      <div class="cta-heading">Ready to begin? Reply to this message<br>and we start this week.</div>
      <div class="cta-sub">Sreemathy Sampath &nbsp;|&nbsp; Linkskill Academy &nbsp;|&nbsp; @sreemathysampath</div>
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">5</span>
  </div>
</div>

<!-- ==================== PAGE 6 — BONUS DAY 1 ==================== -->
<div class="page">
  <div class="page-content">
    <div class="day-banner">
      <div class="day-banner-bg" style="background-image: url('https://images.unsplash.com/photo-1434030216411-0b793f4b4173?w=1200&q=80');"></div>
      <div class="day-banner-overlay"></div>
      <div class="day-banner-inner">
        <div class="day-badge">FREE BONUS — DAY 1 OF 3</div>
        <div class="day-heading">Day 1 — The Honest Audit</div>
        <div class="day-subheading">Wednesday, June 11</div>
      </div>
    </div>

    <img src="https://images.unsplash.com/photo-1488190211105-8b0e65b80b4e?w=400&q=80" class="day-accent-img" alt="Person thinking">

    <p class="body-text">
      Before we build anything, we need to see exactly where you stand today. Most professionals skip this step — and that is exactly why they stay stuck. Your honest answers today will shape everything we do together. Take 30 minutes and answer these 5 questions. Voice note or text — whatever feels natural.
    </p>

    <div class="task-card">
      <div class="task-num">01</div>
      <div class="task-body">
        <div class="task-q">Your Tools Today</div>
        <div class="task-desc">List every tool you currently use at work — Excel, ERP system, any reporting tool, anything. Do not filter. Just list everything.</div>
      </div>
    </div>
    <div class="task-card">
      <div class="task-num">02</div>
      <div class="task-body">
        <div class="task-q">Your Resume Right Now</div>
        <div class="task-desc">Send me your current resume exactly as it is. No changes, no polishing, no updating first. I want to see the raw version.</div>
      </div>
    </div>
    <div class="task-card">
      <div class="task-num">03</div>
      <div class="task-body">
        <div class="task-q">Your LinkedIn Today</div>
        <div class="task-desc">Take a screenshot of your LinkedIn profile headline and summary section right now and send it to me.</div>
      </div>
    </div>
    <div class="task-card">
      <div class="task-num">04</div>
      <div class="task-body">
        <div class="task-q">Your Course Projects</div>
        <div class="task-desc">List every project you have completed in your 18-month course — just the title and which tools you used. Even small ones count.</div>
      </div>
    </div>
    <div class="task-card">
      <div class="task-num">05</div>
      <div class="task-body">
        <div class="task-q">Your Dream Role</div>
        <div class="task-desc">In one paragraph — describe what your ideal workday looks like 2 years from now. Not the job title. The actual day. What are you doing, who are you talking to, what problems are you solving?</div>
      </div>
    </div>

    <div class="day-bottom-strip">
      Send your answers to Sreemathy on WhatsApp tonight. Day 2 follows tomorrow.
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">6</span>
  </div>
</div>

<!-- ==================== PAGE 7 — BONUS DAY 2 ==================== -->
<div class="page">
  <div class="page-content">
    <div class="day-banner">
      <div class="day-banner-bg" style="background-image: url('https://images.unsplash.com/photo-1552664730-d307ca884978?w=1200&q=80');"></div>
      <div class="day-banner-overlay"></div>
      <div class="day-banner-inner">
        <div class="day-badge">FREE BONUS — DAY 2 OF 3</div>
        <div class="day-heading">Day 2 — The Reframe Session</div>
        <div class="day-subheading">Thursday, June 12</div>
      </div>
    </div>

    <p class="body-text">
      Based on what you shared yesterday, today we do one powerful thing — we reframe how you present yourself. Same experience, same projects, completely different story. This is what separates candidates who get interviews from those who do not.
    </p>

    <div class="task-card">
      <div class="task-num">1</div>
      <div class="task-body">
        <div class="task-q">Reframe Your Best Project</div>
        <div class="task-desc">
          Take your strongest project from the course. Write how you would currently describe it in one sentence. Then rewrite it using this formula:<br>
          <em>'I [action verb] [what you analysed] using [tool] — resulting in [business insight or impact].'</em><br><br>
          <strong>Before:</strong> Hypothesis testing project on sales data<br>
          <strong>After:</strong> Identified 23% demand variability in sales data using statistical analysis — insight applicable to inventory buffer planning and cost reduction.
        </div>
      </div>
    </div>

    <div class="task-card">
      <div class="task-num">2</div>
      <div class="task-body">
        <div class="task-q">Rewrite Your LinkedIn Headline</div>
        <div class="task-desc">
          Using this structure, rewrite your LinkedIn headline right now and update it live:<br>
          <em>[Your Domain] Professional | [Skill 1] · [Skill 2] · [Skill 3] | [Target Role]</em><br><br>
          <strong>Example:</strong> Supply Chain Professional | Data Science &amp; Analytics | SQL · Python · ML | Demand Forecasting &amp; Operations Analytics Manager<br><br>
          Screenshot your updated headline and send it to me.
        </div>
      </div>
    </div>

    <div class="task-card">
      <div class="task-num">3</div>
      <div class="task-body">
        <div class="task-q">Your Impact Statement</div>
        <div class="task-desc">
          Write one paragraph about yourself for your LinkedIn About section. Start with this line:<br>
          <em>'I bridge the gap between supply chain operations and data intelligence...'</em><br>
          Complete the paragraph in your own words — your experience, your skills, your goal.
        </div>
      </div>
    </div>

    <div class="day-bottom-strip">
      Send Sreemathy your rewritten project description, new LinkedIn headline screenshot, and About draft. Day 3 arrives tomorrow — your first real project.
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">7</span>
  </div>
</div>

<!-- ==================== PAGE 8 — BONUS DAY 3 ==================== -->
<div class="page">
  <div class="page-content">
    <div class="day-banner">
      <div class="day-banner-bg" style="background-image: url('https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=1200&q=80');"></div>
      <div class="day-banner-overlay"></div>
      <div class="day-banner-inner">
        <div class="day-badge">FREE BONUS — DAY 3 OF 3</div>
        <div class="day-heading">Day 3 — Your First Project Brief</div>
        <div class="day-subheading">Friday, June 13</div>
      </div>
    </div>

    <p class="body-text">
      Today you get your first real project brief — exactly the way I assign projects inside the full program. This is not a tutorial. This is a real business problem. Build it, frame it, and send it to me by Sunday. This is what your portfolio starts to look like.
    </p>

    <div class="project-brief">
      <div class="project-brief-header">PROJECT BRIEF 01</div>
      <div class="project-brief-body">
        <div class="brief-title">Supply Chain Performance Dashboard</div>

        <div class="brief-label-gray">Business Problem</div>
        <div class="brief-text">A mid-size trading company in Dubai wants to track supplier delivery performance. They need to identify which suppliers are consistently late, average delay in days, and the financial impact of those delays on the business.</div>

        <div class="brief-label-gray">Your Task — Build this in Excel or Google Sheets</div>

        <div class="brief-label-gold">Dataset to Create</div>
        <div class="brief-columns">
          Supplier Name &nbsp;|&nbsp; Order Date &nbsp;|&nbsp; Expected Delivery Date &nbsp;|&nbsp; Actual Delivery Date &nbsp;|&nbsp; Order Value AED &nbsp;|&nbsp; Delay in Days (calculated) &nbsp;|&nbsp; On-Time Y/N (calculated)<br>
          <span style="font-weight:400; color:#666;">Use minimum 20 rows of realistic dummy data.</span>
        </div>

        <div class="brief-label-gold">Outputs Required</div>
        <div class="brief-text">
          1. Summary table: average delay per supplier<br>
          2. On-time delivery rate % per supplier<br>
          3. Bar chart: supplier vs average delay days<br>
          4. One insight sentence at top of sheet:<br>
          &nbsp;&nbsp;&nbsp;<em>'Supplier X has the highest average delay of Y days, impacting AED Z worth of orders.'</em>
        </div>

        <div class="brief-label-green">★ How to Present This</div>
        <div class="brief-text">
          Do not say <em>'I built a dashboard.'</em><br>
          Say: <em>'I analysed supplier delivery performance for a trading company and identified the top 3 delay contributors — enabling procurement to prioritise vendor reviews and reduce supply chain costs.'</em>
        </div>

        <div style="margin-top:3mm; font-size:8.5pt; color:#1B4B8A; font-weight:700;">
          Submit by: Sunday June 15 &nbsp;·&nbsp; Send screenshot to Sreemathy on WhatsApp.
        </div>
      </div>
    </div>

    <div class="cta-final">
      <div class="cta-final-heading">Liked These 3 Days?</div>
      <div class="cta-final-para">This is exactly what the full program feels like — structured, specific, and built entirely around your goals. Every session has a purpose. Every project builds your portfolio. Every week moves you closer to that manager role.</div>
      <div class="pills-row">
        <span class="pill-gold">30-Day Kickstart — ₹10,000</span>
        <span class="pill-navy">12-Week Full Program — ₹30,000</span>
      </div>
      <div class="cta-action">Reply to this message and we begin.</div>
      <div class="cta-tiny">Sreemathy Sampath &nbsp;|&nbsp; Linkskill Academy &nbsp;|&nbsp; @sreemathysampath</div>
    </div>
  </div>
  <div class="footer">
    <img src="{logo_data_uri}" class="footer-logo" alt="Linkskill Logo">
    <span class="footer-center">Proof Over Paperwork</span>
    <span class="footer-page">8</span>
  </div>
</div>

</body>
</html>"""

print("Generating PDF...")
html = HTML(string=HTML_CONTENT, base_url=SCRIPT_DIR)
html.write_pdf(OUTPUT_PATH)
print(f"PDF saved: {OUTPUT_PATH}")
