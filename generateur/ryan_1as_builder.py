"""Générateur unifié — LE GRAND LIVRE DE RYAN (1AS TCST — Algérie, T2).
Produit pour chaque matière :
  1) Un cours numérique interactif responsive (HTML + JS localStorage + QCM + indices + révélation)
  2) Deux PDFs A4 N&B économiques :
     - 1AS_<Slug>_T2_Cours_Exercices.pdf
     - 1AS_<Slug>_T2_Corriges_Evaluations.pdf
"""
from __future__ import annotations
import html
import json
from pathlib import Path
from typing import Any
from build_pdf import html_to_pdf

ROOT_1AS = Path(r"f:\Livre de Yasmine\1AS")

PRINT_CSS = """
@page {
    size: A4;
    margin: 14mm 13mm 14mm 13mm;
    @bottom-center {
        content: "الكتاب الشامل لريان — 1 ج م ع ت · الفصل الثاني  |  صفحة " counter(page);
        font-size: 8.5pt;
        color: #444;
        font-family: "DejaVu Sans", "Noto Naskh Arabic", Arial, sans-serif;
    }
}
@page :first { margin: 12mm; @bottom-center { content: none; } }
* { box-sizing: border-box; }
html, body { max-width: 100%; overflow-x: hidden; }
body {
    font-family: "DejaVu Sans", "Noto Naskh Arabic", Arial, sans-serif;
    font-size: 9.7pt;
    line-height: 1.66;
    color: #111;
    margin: 0;
    padding: 0;
}
body.rtl { direction: rtl; text-align: right; }
body.ltr-page { direction: ltr; text-align: left; }
.ltr {
    direction: ltr;
    unicode-bidi: isolate;
    display: inline-block;
    font-family: "DejaVu Sans", Arial, sans-serif;
    margin: 0 0.7mm;
}
.rtl-inline {
    direction: rtl;
    unicode-bidi: isolate;
    display: inline-block;
    margin: 0 0.7mm;
}
.formula {
    direction: ltr;
    text-align: center;
    font-weight: bold;
    font-size: 10.2pt;
    padding: 2.4mm 3.8mm;
    border: 1px solid #222;
    border-right: 4px solid #111;
    background: #f6f6f6;
    margin: 2.2mm 0;
    page-break-inside: avoid;
}
.cover-page {
    width: 100%;
    height: 266mm;
    border: 3px double #111;
    padding: 14mm;
    text-align: center;
    position: relative;
    page-break-after: always;
}
.cover-top { font-size: 10.5pt; font-weight: bold; margin-bottom: 10mm; }
.cover-title {
    font-size: 21pt;
    font-weight: bold;
    line-height: 1.45;
    border-top: 2px solid #111;
    border-bottom: 2px solid #111;
    padding: 6mm 2mm;
    margin: 12mm 0 6mm 0;
}
.cover-sub { font-size: 11.5pt; color: #222; margin-bottom: 8mm; }
.badge {
    display: inline-block;
    border: 1px solid #111;
    padding: 1.5mm 4mm;
    margin: 1.2mm;
    font-size: 9pt;
    background: #f4f4f4;
}
.cover-summary {
    border: 1px solid #333;
    padding: 4.5mm 5.5mm;
    margin: 12mm auto 0 auto;
    width: 96%;
    background: #fafafa;
    font-size: 9.6pt;
    line-height: 1.85;
}
.cover-info {
    position: absolute;
    bottom: 12mm;
    left: 14mm;
    right: 14mm;
    border: 1.2px solid #111;
    padding: 3.5mm 5mm;
    background: #f7f7f7;
    font-size: 9.8pt;
    line-height: 1.8;
}
.page-break { page-break-before: always; }
h1.part-title {
    font-size: 14pt;
    border-bottom: 2px solid #111;
    border-right: 5px solid #111;
    padding: 1.8mm 3.5mm;
    margin: 0 0 3mm 0;
    background: #f4f4f4;
}
body.ltr-page h1.part-title {
    border-right: none;
    border-left: 5px solid #111;
}
h2.lesson-title {
    font-size: 12.2pt;
    background: #f2f2f2;
    color: #111;
    border: 1.2px solid #111;
    border-right: 5px solid #111;
    padding: 2mm 3.8mm;
    margin: 0 0 2.6mm 0;
    page-break-after: avoid;
}
body.ltr-page h2.lesson-title {
    border-right: 1.2px solid #111;
    border-left: 5px solid #111;
}
h3.sec-title {
    font-size: 10.2pt;
    background: #f6f6f6;
    border-right: 3px solid #333;
    padding: 1.2mm 2.8mm;
    margin: 2.6mm 0 1.5mm 0;
    page-break-after: avoid;
}
body.ltr-page h3.sec-title {
    border-right: none;
    border-left: 3px solid #333;
}
.box { border: 1px solid #444; padding: 2.3mm 3.3mm; margin: 1.7mm 0; background: #fcfcfc; page-break-inside: avoid; }
.guided { border: 1px solid #444; border-right: 3.5px solid #222; padding: 2.3mm 3.3mm; margin: 1.7mm 0; background: #f7f7f7; page-break-inside: avoid; }
.warn { border: 1px solid #333; border-right: 3.5px solid #555; padding: 2.1mm 3.3mm; margin: 1.7mm 0; background: #f2f2f2; page-break-inside: avoid; }
.exo { border: 1px dashed #333; padding: 2.1mm 3.2mm; margin: 1.7mm 0; page-break-inside: avoid; }
.corr-item { border: 1px solid #666; border-right: 3.5px solid #111; padding: 2.3mm 3.3mm; margin: 1.9mm 0; background: #fafafa; page-break-inside: avoid; }
body.ltr-page .guided, body.ltr-page .warn, body.ltr-page .corr-item {
    border-right: 1px solid #444;
    border-left: 3.5px solid #222;
}
.lines { border-bottom: 1px dotted #888; height: 5.5mm; margin: 0.7mm 0; }
table.data-table { width: 100%; border-collapse: collapse; margin: 2mm 0; font-size: 9pt; page-break-inside: avoid; }
table.data-table th, table.data-table td { border: 1px solid #222; padding: 1.4mm 2mm; text-align: center; }
table.data-table th { background: #ececec; font-weight: bold; }
.toc-row { display: flex; justify-content: space-between; border-bottom: 1px dotted #777; padding: 1.7mm 2mm; font-size: 9.8pt; }
"""

WEB_CSS = """
:root {
    --bg: #f4f7fb;
    --card: #ffffff;
    --ink: #132033;
    --muted: #52627a;
    --accent: #1d4ed8;
    --accent-soft: #eff6ff;
    --ok: #15803d;
    --ok-soft: #f0fdf4;
    --warn: #b45309;
    --warn-soft: #fffbeb;
    --hard: #b91c1c;
    --border: #dce4f0;
}
* { box-sizing: border-box; }
html, body { max-width: 100%; overflow-x: hidden; }
body {
    margin: 0;
    font-family: "Segoe UI", "DejaVu Sans", "Noto Naskh Arabic", Arial, sans-serif;
    background: var(--bg);
    color: var(--ink);
    line-height: 1.75;
}
body.rtl { direction: rtl; text-align: right; }
body.ltr-page { direction: ltr; text-align: left; }
.ltr { direction: ltr; unicode-bidi: isolate; display: inline-block; font-family: "Consolas", "DejaVu Sans", monospace; background: #f1f5f9; padding: 0 5px; border-radius: 4px; }
.rtl-inline { direction: rtl; unicode-bidi: isolate; display: inline-block; }
.topbar {
    position: sticky; top: 0; z-index: 50;
    background: #0f172a; color: #fff;
    padding: 12px 18px;
    display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between;
    box-shadow: 0 2px 10px rgba(0,0,0,0.15);
}
.topbar a { color: #e2e8f0; text-decoration: none; font-size: 0.92rem; padding: 6px 11px; border-radius: 8px; background: rgba(255,255,255,0.08); }
.topbar a:hover { background: rgba(255,255,255,0.18); }
.topbar .brand { font-weight: 700; font-size: 1rem; color: #93c5fd; }
.container { max-width: 980px; margin: 22px auto 60px auto; padding: 0 14px; }
.hero {
    background: linear-gradient(135deg, #1e3a8a, #0f172a);
    color: #fff; border-radius: 16px; padding: 22px; margin-bottom: 20px;
}
.hero h1 { margin: 0 0 8px 0; font-size: 1.55rem; }
.hero p { margin: 0 0 14px 0; color: #cbd5e1; }
.hero-actions { display: flex; flex-wrap: wrap; gap: 10px; }
.btn {
    display: inline-flex; align-items: center; gap: 6px;
    border: none; border-radius: 10px; padding: 9px 14px;
    font-size: 0.9rem; font-weight: 600; cursor: pointer; text-decoration: none;
}
.btn-primary { background: #3b82f6; color: #fff; }
.btn-light { background: #fff; color: #0f172a; }
.btn-outline { background: transparent; border: 1px solid var(--border); color: var(--ink); }
.btn-ok { background: var(--ok); color: #fff; }
.progress-card {
    background: var(--card); border: 1px solid var(--border); border-radius: 14px;
    padding: 14px 18px; margin-bottom: 20px;
}
.progress-bar-wrap { background: #e2e8f0; border-radius: 999px; height: 12px; overflow: hidden; margin-top: 8px; }
.progress-bar { background: linear-gradient(90deg, #2563eb, #16a34a); height: 100%; width: 0%; transition: width 0.3s ease; }
.chapter-tabs { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 18px; }
.tab-btn {
    border: 1px solid var(--border); background: var(--card); color: var(--ink);
    padding: 8px 14px; border-radius: 10px; cursor: pointer; font-weight: 600;
}
.tab-btn.active { background: var(--accent); color: #fff; border-color: var(--accent); }
.card {
    background: var(--card); border: 1px solid var(--border); border-radius: 14px;
    padding: 18px; margin-bottom: 16px; box-shadow: 0 2px 8px rgba(15,23,42,0.04);
}
.step-badge {
    display: inline-block; font-size: 0.82rem; font-weight: 700;
    padding: 3px 10px; border-radius: 999px; background: var(--accent-soft); color: var(--accent);
    margin-bottom: 8px;
}
.formula {
    direction: ltr; text-align: center; font-weight: 700; font-size: 1.05rem;
    background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px;
    padding: 10px 14px; margin: 10px 0; overflow-x: auto;
}
.guided { background: #f8fafc; border-inline-start: 4px solid var(--accent); padding: 12px 14px; border-radius: 8px; margin: 10px 0; }
.warn { background: var(--warn-soft); border-inline-start: 4px solid var(--warn); padding: 12px 14px; border-radius: 8px; margin: 10px 0; }
.exo-card {
    border: 1px solid var(--border); border-radius: 12px; padding: 14px; margin: 12px 0; background: #fff;
}
.lvl { font-size: 0.78rem; font-weight: 700; padding: 2px 8px; border-radius: 6px; margin-inline-end: 6px; }
.lvl-easy { background: var(--ok-soft); color: var(--ok); }
.lvl-med { background: var(--warn-soft); color: var(--warn); }
.lvl-hard { background: #fef2f2; color: var(--hard); }
.exo-actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.reveal-box { display: none; margin-top: 10px; padding: 11px 13px; border-radius: 8px; background: #f8fafc; border: 1px dashed #94a3b8; }
.reveal-box.open { display: block; }
.quiz-q { border: 1px solid var(--border); border-radius: 12px; padding: 14px; margin: 10px 0; }
.quiz-opt { display: block; margin: 6px 0; padding: 7px 10px; border: 1px solid var(--border); border-radius: 8px; cursor: pointer; }
.quiz-opt.correct { background: var(--ok-soft); border-color: var(--ok); }
.quiz-opt.wrong { background: #fef2f2; border-color: var(--hard); }
table.data-table { width: 100%; border-collapse: collapse; margin: 10px 0; font-size: 0.92rem; overflow-x: auto; display: block; }
table.data-table th, table.data-table td { border: 1px solid #cbd5e1; padding: 7px 10px; text-align: center; }
table.data-table th { background: #f1f5f9; }
@media (max-width: 640px) {
    .hero h1 { font-size: 1.25rem; }
    .card { padding: 14px; }
}
"""


def build_subject(spec: dict[str, Any]) -> dict[str, Any]:
    """Génère HTML interactif + 2 PDFs (Cours/Exos & Corrigés/Évaluations) pour une matière 1AS."""
    slug = spec["slug"]
    out_dir = ROOT_1AS / slug
    out_dir.mkdir(parents=True, exist_ok=True)
    is_rtl = spec.get("rtl", True)
    lang = spec.get("lang", "ar")
    body_cls = "rtl" if is_rtl else "ltr-page"
    dir_attr = "rtl" if is_rtl else "ltr"

    pdf_cours_name = f"1AS_{spec['file_prefix']}_T2_Cours_Exercices.pdf"
    pdf_corr_name = f"1AS_{spec['file_prefix']}_T2_Corriges_Evaluations.pdf"

    # 1. Build Print HTML (Cours & Exercices)
    cours_parts = [
        f"""<!DOCTYPE html><html lang="{lang}" dir="{dir_attr}"><head><meta charset="utf-8">
<style>{PRINT_CSS}</style></head><body class="{body_cls}">
<div class="cover-page">
  <div class="cover-top">الكتاب الشامل لريان — السنة الأولى ثانوي جذع مشترك علوم وتكنولوجيا (1 ج م ع ت) · الفصل الثاني</div>
  <div class="cover-title">{spec['title_print']}<br><small style="font-size:13pt;">{spec['subtitle_print']}</small></div>
  <div class="cover-sub">{spec['tagline_print']}</div>
  <div>
    <span class="badge">الخطوة 1: أفهم الدرس</span>
    <span class="badge">الخطوة 2: أتعلم الطريقة</span>
    <span class="badge">الخطوة 3: أتدرب</span>
    <span class="badge">الخطوة 5: أختبر نفسي</span>
  </div>
  <div class="cover-summary">
    <strong>محتوى هذا الدفتر (الطبعة الاقتصادية أبيض/أسود):</strong><br>
    {''.join(f"• {c['title']}<br>" for c in spec['chapters'])}
    • فروض واختبارات نموذجية + مواضيع حقيقية من DZExams مصنّفة ومحقّقة.
  </div>
  <div class="cover-info">
    <strong>الهدف التربوي:</strong> يقرأ ريان الدرس بوضوح، يتقن الطريقة بالمثال المحلول، يتدرّج في التمارين، ثم يتحقّق من فهمه في دفتر التصحيح المنفصل.
  </div>
</div>
<h1 class="part-title">فهرس المحاور والوحدات — الفصل الثاني</h1>
<div class="box">
  {''.join(f'<div class="toc-row"><span><strong>{i+1}. {c["title"]}</strong></span><span>{len(c["exercises"])} تمارين + اختبار</span></div>' for i, c in enumerate(spec["chapters"]))}
  <div class="toc-row"><span><strong>التقييم الشامل (فروض واختبارات الفصل الثاني)</strong></span><span>نموذجان + مواضيع DZExams</span></div>
</div>
"""
    ]

    # 2. Build Print HTML (Corrigés & Évaluations)
    corr_parts = [
        f"""<!DOCTYPE html><html lang="{lang}" dir="{dir_attr}"><head><meta charset="utf-8">
<style>{PRINT_CSS}</style></head><body class="{body_cls}">
<div class="cover-page">
  <div class="cover-top">الكتاب الشامل لريان — 1 ج م ع ت · دفتر التصحيح والتقييم (منفصل)</div>
  <div class="cover-title">{spec['title_print']}<br><small style="font-size:13pt;">التصحيحات المفصّلة + تذكير القواعد + حلول الفروض والاختبارات</small></div>
  <div class="cover-sub">الخطوة 4: أصحّح أخطائي — لا يُفتح إلا بعد المحاولة!</div>
  <div class="cover-summary">
    <strong>إرشاد مهم لريان:</strong><br>
    • حاول في التمرين باستعمال التلميح أولاً قبل النظر إلى الحل.<br>
    • إذا أخطأت، اقرأ «تذكير القاعدة» و«سبب الخطأ الشائع» ثم أعد حل التمرين من جديد.
  </div>
  <div class="cover-info">المصدر التربوي: {spec['sources_note']}</div>
</div>
"""
    ]

    for ch_idx, ch in enumerate(spec["chapters"], 1):
        cours_parts.append(f'<div class="page-break"></div>')
        cours_parts.append(f'<h2 class="lesson-title">المحور {ch_idx}: {ch["title"]}</h2>')
        cours_parts.append(f'<h3 class="sec-title">الخطوة 1 — أفهم الدرس</h3>')
        cours_parts.append(f'<div class="box">{ch["step1_html"]}</div>')
        cours_parts.append(f'<h3 class="sec-title">الخطوة 2 — أتعلم الطريقة (مثال محلول خطوة بخطوة)</h3>')
        cours_parts.append(f'<div class="guided">{ch["step2_html"]}</div>')
        if ch.get("mistakes_html"):
            cours_parts.append(f'<div class="warn">{ch["mistakes_html"]}</div>')
        cours_parts.append(f'<h3 class="sec-title">الخطوة 3 — أتدرب (تمارين متدرّجة)</h3>')
        for ex_idx, ex in enumerate(ch["exercises"], 1):
            cours_parts.append(
                f'<div class="exo"><strong>تمرين {ex_idx} ({ex["level_label"]}):</strong> {ex["prompt"]}'
                f'<div class="lines"></div><div class="lines"></div><div class="lines"></div></div>'
            )
        cours_parts.append(f'<h3 class="sec-title">الخطوة 5 — أختبر نفسي (اختبار سريع للمحور {ch_idx})</h3>')
        for q_idx, q in enumerate(ch["quiz"], 1):
            opts = " &nbsp;|&nbsp; ".join(f"({chr(65+j)}) {o}" for j, o in enumerate(q["options"]))
            cours_parts.append(f'<div class="box"><strong>س{q_idx}:</strong> {q["q"]}<br><small>{opts}</small></div>')

        # Corrigés for this chapter
        corr_parts.append(f'<h1 class="part-title">تصحيح المحور {ch_idx}: {ch["title"]}</h1>')
        for ex_idx, ex in enumerate(ch["exercises"], 1):
            corr_parts.append(
                f'<div class="corr-item"><strong>حل تمرين {ex_idx}:</strong> {ex["solution"]}'
                f'<br><small><strong>تذكير القاعدة:</strong> {ex["rule"]} | <strong>خطأ شائع:</strong> {ex["common_error"]}</small></div>'
            )
        corr_parts.append('<div class="box"><strong>إجابات الاختبار السريع:</strong> ' +
                          " · ".join(f"س{qi+1}: ({chr(65+q['answer'])}) {q['options'][q['answer']]}" for qi, q in enumerate(ch["quiz"])) +
                          "</div>")

    # Evaluations (Devoir blanc, Composition blanche, DZExams T2)
    cours_parts.append('<div class="page-break"></div>')
    cours_parts.append('<h1 class="part-title">الخطوة 5 — التقييم الشامل (فروض واختبارات الفصل الثاني)</h1>')
    corr_parts.append('<div class="page-break"></div>')
    corr_parts.append('<h1 class="part-title">تصحيح الفروض والاختبارات الشاملة (الفصل الثاني)</h1>')
    for ev in spec["evaluations"]:
        cours_parts.append(f'<h2 class="lesson-title">{ev["title"]} <small>({ev["badge"]})</small></h2>')
        cours_parts.append(f'<div class="box">{ev["body_html"]}</div>')
        corr_parts.append(f'<h2 class="lesson-title">تصحيح: {ev["title"]}</h2>')
        corr_parts.append(f'<div class="corr-item">{ev["solution_html"]}</div>')

    cours_parts.append("</body></html>")
    corr_parts.append("</body></html>")

    cours_html_path = out_dir / "_print_cours.html"
    corr_html_path = out_dir / "_print_corriges.html"
    cours_html_path.write_text("\n".join(cours_parts), encoding="utf-8")
    corr_html_path.write_text("\n".join(corr_parts), encoding="utf-8")

    html_to_pdf(cours_html_path, out_dir / pdf_cours_name)
    html_to_pdf(corr_html_path, out_dir / pdf_corr_name)

    # 3. Build Interactive Web HTML (Mode Numérique)
    chapters_json = json.dumps(spec["chapters"], ensure_ascii=False)
    evals_json = json.dumps(spec["evaluations"], ensure_ascii=False)
    web_html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dir_attr}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{spec['title_web']} — كتاب ريان 1AS</title>
<style>{WEB_CSS}</style>
</head>
<body class="{body_cls}">
<header class="topbar">
  <span class="brand">RYAN · 1AS TCST · 1 ج م ع ت</span>
  <nav style="display:flex;flex-wrap:wrap;gap:6px;">
    <a href="../index.html">🏠 بوابة ريان 1AS</a>
    <a href="../../index.html">📚 البوابة الرئيسية</a>
    <a href="{pdf_cours_name}" target="_blank">📄 PDF الدرس والتمارين</a>
    <a href="{pdf_corr_name}" target="_blank">✅ PDF التصحيح</a>
  </nav>
</header>

<main class="container">
  <section class="hero">
    <h1>{spec['title_web']}</h1>
    <p>{spec['subtitle_web']} — {spec['sources_note']}</p>
    <div class="hero-actions">
      <a class="btn btn-primary" href="{pdf_cours_name}" target="_blank">⬇️ تحميل كتاب الدرس والتمارين (A4 N&B)</a>
      <a class="btn btn-light" href="{pdf_corr_name}" target="_blank">⬇️ تحميل دفتر التصحيح المنفصل</a>
    </div>
  </section>

  <section class="progress-card">
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
      <strong>📊 متابعة تقدّم ريان في المادة (حفظ محلي تلقائي)</strong>
      <span id="prog-text">0%</span>
    </div>
    <div class="progress-bar-wrap"><div id="prog-bar" class="progress-bar"></div></div>
  </section>

  <div class="chapter-tabs" id="chapter-tabs"></div>
  <div id="chapter-view"></div>

  <section class="card" id="evals-section">
    <span class="step-badge">الخطوة 5 — أختبر نفسي (تقييم الفصل الثاني)</span>
    <h2 style="margin-top:0;">فروض واختبارات الفصل الثاني (تدريب + DZExams موثّقة)</h2>
    <div id="evals-view"></div>
  </section>
</main>

<script>
const SUBJECT_SLUG = {json.dumps(slug)};
const CHAPTERS = {chapters_json};
const EVALS = {evals_json};
const STORAGE_KEY = "ryan_1as_t2_progress_v1";

function loadState() {{
  try {{ return JSON.parse(localStorage.getItem(STORAGE_KEY) || "{{}}"); }} catch {{ return {{}}; }}
}}
function saveState(st) {{
  localStorage.setItem(STORAGE_KEY, JSON.stringify(st));
  updateProgress();
}}
function toggleItem(id, val) {{
  const st = loadState();
  if (!st[SUBJECT_SLUG]) st[SUBJECT_SLUG] = {{}};
  st[SUBJECT_SLUG][id] = val;
  saveState(st);
}}
function updateProgress() {{
  const st = loadState()[SUBJECT_SLUG] || {{}};
  let total = 0, doneEx = 0, retryEx = 0, passedQ = 0, failedQ = 0;
  CHAPTERS.forEach((c, ci) => {{
    c.exercises.forEach((_, ei) => {{
      total++;
      const v = st[`ex_${{ci}}_${{ei}}`];
      if (v === "done") doneEx++;
      else if (v === "retry") retryEx++;
    }});
    c.quiz.forEach((_, qi) => {{
      total++;
      const qv = st[`qq_${{ci}}_${{qi}}`];
      if (qv === "passed") passedQ++;
      else if (qv === "failed") failedQ++;
    }});
  }});
  const doneTotal = doneEx + passedQ;
  const pct = total ? Math.round((doneTotal / total) * 100) : 0;
  document.getElementById("prog-bar").style.width = pct + "%";
  document.getElementById("prog-text").textContent =
    `✅ ناجح: ${{doneTotal}}/${{total}} (${{pct}}%) · 🔁 للمراجعة: ${{retryEx}} · ❌ أخطاء اختبار: ${{failedQ}}`;
}}

function renderTabs(activeIdx) {{
  const wrap = document.getElementById("chapter-tabs");
  wrap.innerHTML = "";
  CHAPTERS.forEach((c, idx) => {{
    const b = document.createElement("button");
    b.className = "tab-btn" + (idx === activeIdx ? " active" : "");
    b.textContent = `${{idx + 1}}. ${{c.title}}`;
    b.onclick = () => renderChapter(idx);
    wrap.appendChild(b);
  }});
}}

function renderChapter(idx) {{
  renderTabs(idx);
  const c = CHAPTERS[idx];
  const st = loadState()[SUBJECT_SLUG] || {{}};
  let exHtml = c.exercises.map((ex, ei) => {{
    const key = `ex_${{idx}}_${{ei}}`;
    const status = st[key] || "";
    const lvlCls = ex.level === "easy" ? "lvl-easy" : (ex.level === "med" ? "lvl-med" : "lvl-hard");
    return `
      <div class="exo-card">
        <div><span class="lvl ${{lvlCls}}">${{ex.level_label}}</span><strong>تمرين ${{ei+1}}:</strong> ${{ex.prompt}}</div>
        <div class="exo-actions">
          <button class="btn btn-outline" onclick="toggleReveal('hint_${{idx}}_${{ei}}')">💡 تلميح / Indice</button>
          <button class="btn btn-primary" onclick="toggleReveal('sol_${{idx}}_${{ei}}')">👁️ أظهر الحل / Corrigé</button>
          <button class="btn ${{status==='done'?'btn-ok':'btn-outline'}}" onclick="markEx('${{key}}','done',${{idx}})">✅ فهمتُه</button>
          <button class="btn ${{status==='retry'?'btn-light':'btn-outline'}}" onclick="markEx('${{key}}','retry',${{idx}})">🔁 أُعيده لاحقاً</button>
        </div>
        <div id="hint_${{idx}}_${{ei}}" class="reveal-box"><strong>تلميح:</strong> ${{ex.hint}}</div>
        <div id="sol_${{idx}}_${{ei}}" class="reveal-box">
          <strong>الحل المفصّل:</strong> ${{ex.solution}}
          <hr style="border:none;border-top:1px solid #cbd5e1;margin:8px 0;">
          <small><strong>القاعدة:</strong> ${{ex.rule}} | <strong>تجنّب:</strong> ${{ex.common_error}}</small>
        </div>
      </div>`;
  }}).join("");

  let quizHtml = c.quiz.map((q, qi) => `
    <div class="quiz-q" id="qbox_${{idx}}_${{qi}}">
      <strong>سؤال ${{qi+1}}:</strong> ${{q.q}}
      ${{q.options.map((opt, oi) => `<label class="quiz-opt" onclick="checkQuiz(${{idx}},${{qi}},${{oi}},${{q.answer}})">${{opt}}</label>`).join("")}}
      <div id="qfb_${{idx}}_${{qi}}" style="font-size:0.9rem;margin-top:6px;"></div>
    </div>`).join("");

  document.getElementById("chapter-view").innerHTML = `
    <section class="card">
      <span class="step-badge">الخطوة 1 — أفهم الدرس</span>
      <h2 style="margin-top:0;">${{c.title}}</h2>
      ${{c.step1_html}}
    </section>
    <section class="card">
      <span class="step-badge">الخطوة 2 — أتعلم الطريقة</span>
      <div class="guided">${{c.step2_html}}</div>
      ${{c.mistakes_html ? `<div class="warn">${{c.mistakes_html}}</div>` : ""}}
    </section>
    <section class="card">
      <span class="step-badge">الخطوة 3 و 4 — أتدرب وأصحح أخطائي</span>
      ${{exHtml}}
    </section>
    <section class="card">
      <span class="step-badge">الخطوة 5 — اختبار المحور التفاعلي</span>
      ${{quizHtml}}
    </section>`;
}}

function toggleReveal(id) {{
  document.getElementById(id).classList.toggle("open");
}}
function markEx(key, val, chIdx) {{
  toggleItem(key, val);
  renderChapter(chIdx);
}}
function checkQuiz(chIdx, qi, chosen, answer) {{
  const box = document.getElementById(`qbox_${{chIdx}}_${{qi}}`);
  const opts = box.querySelectorAll(".quiz-opt");
  opts.forEach((o, i) => {{
    o.classList.remove("correct", "wrong");
    if (i === answer && chosen === answer) o.classList.add("correct");
    else if (i === chosen && chosen !== answer) o.classList.add("wrong");
  }});
  const fb = document.getElementById(`qfb_${{chIdx}}_${{qi}}`);
  const isOk = (chosen === answer);
  fb.textContent = isOk
    ? "✅ أحسنت! إجابة صحيحة — تم احتسابها في التقدّم."
    : "❌ إجابة خاطئة — لم تُحتسب. راجع الخطوة 1 وحاول مجدداً.";
  toggleItem(`qq_${{chIdx}}_${{qi}}`, isOk ? "passed" : "failed");
}}

function renderEvals() {{
  const wrap = document.getElementById("evals-view");
  wrap.innerHTML = EVALS.map((ev, i) => `
    <div class="exo-card">
      <span class="lvl lvl-med">${{ev.badge}}</span>
      <h3 style="margin:6px 0;">${{ev.title}}</h3>
      <div>${{ev.body_html}}</div>
      <div class="exo-actions">
        <button class="btn btn-primary" onclick="toggleReveal('ev_sol_${{i}}')">👁️ أظهر التصحيح النموذجي</button>
      </div>
      <div id="ev_sol_${{i}}" class="reveal-box">${{ev.solution_html}}</div>
    </div>`).join("");
}}

renderChapter(0);
renderEvals();
updateProgress();
</script>
</body></html>"""
    (out_dir / "index.html").write_text(web_html, encoding="utf-8")
    return {
        "slug": slug,
        "title": spec["title_web"],
        "chapters": len(spec["chapters"]),
        "exercises": sum(len(c["exercises"]) for c in spec["chapters"]),
        "pdf_cours": f"{slug}/{pdf_cours_name}",
        "pdf_corriges": f"{slug}/{pdf_corr_name}",
    }
