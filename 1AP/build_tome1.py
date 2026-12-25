"""Générateur complet du Tome 1 (1AP) : Graphisme 0–9, Mathématiques 100 % Arabe RTL + Appui FR, Sujets modèles & Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from maths_officiel_rtl import build_level_tome1_pages  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome1">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 1</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def writing_line(digit: str, count: int = 8) -> str:
    trace = "".join(f'<span style="color:#b8c7d9; font-size:20pt; font-weight:800; letter-spacing:8mm;">{html.escape(digit)}</span>' for _ in range(count))
    return f"""
    <div style="border:1.5px solid #000000; border-radius:6px; padding:2.5mm 4mm; margin:2mm 0; background:repeating-linear-gradient(to bottom, transparent 0, transparent 5mm, #d9e6f2 5mm, #d9e6f2 5.4mm);">
      <span style="color:#000000; font-size:20pt; font-weight:900; margin-right:6mm;">{html.escape(digit)}</span>{trace}
    </div>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome1">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Mathématiques &amp; Graphisme · 1AP (6 ans)</p>
        <div class="cover-pills" style="display:flex; flex-wrap:wrap; justify-content:center; gap:6px; margin-top:4mm;"><span class="cover-pill" style="padding:3px 10px; border-radius:999px; border:1px solid #cbd5e1; background:#f8fafc;">Programme Algérien 1AP</span><span class="cover-pill" style="padding:3px 10px; border-radius:999px; border:1px solid #cbd5e1; background:#f8fafc;">Arabe RTL + Appui FR</span><span class="cover-pill" style="padding:3px 10px; border-radius:999px; border:1px solid #cbd5e1; background:#f8fafc;">T1–T3 + Corrigés</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:10mm;">
        <div style="border:4px solid #1e6fb8; border-radius:18px; padding:12mm; text-align:center; background:linear-gradient(135deg,#eef7ff 0%,#ffffff 100%); width:100%;">
          <div style="font-size:38pt; font-weight:900; color:#1e6fb8;">1AP · رِيَاضِيَّاتٌ</div>
          <div style="font-size:15pt; font-weight:800; color:#0f3e6e; margin-top:4mm;">Graphisme 0–9 · Calcul · Géométrie · Problèmes</div>
          <div style="font-size:11pt; color:#475569; margin-top:3mm;">Trimestres 1, 2 et 3 · Sujets modèles &amp; Corrigés</div>
        </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Programme algérien de 1ère Année Primaire : écriture guidée des chiffres 0 à 9, fiches progressives en arabe RTL avec appui français, sujets modèles T1–T3 et corrigés.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 1</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. Graphisme des chiffres 0 à 9 (5 pages, 2 chiffres par page)
    pg_graph = pg
    digit_pairs = [
        ("0", "Zéro (صِفْرٌ)", "1", "Un (وَاحِدٌ)"),
        ("2", "Deux (اِثْنَانِ)", "3", "Trois (ثَلَاثَةٌ)"),
        ("4", "Quatre (أَرْبَعَةٌ)", "5", "Cinq (خَمْسَةٌ)"),
        ("6", "Six (سِتَّةٌ)", "7", "Sept (سَبْعَةٌ)"),
        ("8", "Huit (ثَمَانِيَةٌ)", "9", "Neuf (تِسْعَةٌ)"),
    ]
    for d1, l1, d2, l2 in digit_pairs:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Graphisme &amp; Écriture : {d1} et {d2}</h2><span class="sheet-title-ar ar">كِتَابَةُ الْأَرْقَامِ</span></div>
        <div class="tip-box"><strong>Conseil 1AP :</strong> Tiens bien ton crayon et trace chaque chiffre sur les lignes du cahier en suivant le modèle.</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">{html.escape(l1)}</span></div>
          {writing_line(d1)}
          {writing_line(d1)}
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">{html.escape(l2)}</span></div>
          {writing_line(d2)}
          {writing_line(d2)}
          <p style="color:#000000; margin-top:3mm;"><strong>Dessine {d2} étoiles :</strong></p>
          <div class="work-area" style="min-height:14mm; border-color:#000000;"></div>
        </div>
        """
        pages.append(make_page("GRAPHISME 1AP · كِتَابَةٌ", "Trimestre 1", body, pg))
        pg += 1

    # 2. Fiches Maths 100 % Arabe RTL + Sujets modèles (9 fiches + 6 sujets modèles)
    pg_maths = pg
    m_pages, m_ans, pg = build_level_tome1_pages("1AP", pg)
    pages.extend(m_pages)
    all_answers.extend(m_ans)

    # 3. Corrigés (paginés max 14 cartes/page)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card" dir="rtl"><strong>{html.escape(l)}</strong><br/><span dir="ltr">{html.escape(v)}</span></div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 1AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (1AP)</h2>
    <div class="toc-group">
      <div class="toc-row"><span>1. Graphisme &amp; Écriture des chiffres 0 à 9 (5 fiches lignées)</span><span class="toc-pg">p. {pg_graph}</span></div>
      <div class="toc-row"><span>2. Trimestre 1 : Nombres 0–19, repérage &amp; compléments à 10 (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths}</span></div>
      <div class="toc-row"><span>3. Trimestre 2 : Nombres 20–49, dizaines/unités &amp; formes (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 10}</span></div>
      <div class="toc-row"><span>4. Trimestre 3 : Jusqu'à 99 sans retenue, monnaie DA &amp; heure (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 20}</span></div>
      <div class="toc-row"><span>5. 6 Sujets modèles de devoirs &amp; compositions (T1, T2, T3)</span><span class="toc-pg">p. {pg_maths + 30}</span></div>
      <div class="toc-row"><span>6. Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "1AP · Tome 1", toc, 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 1 (1AP) - Maths & Graphisme</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "tome1_1ap.html"
    pdf_out = out_dir / "Tome1_1AP_Mathematiques_et_graphisme.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
