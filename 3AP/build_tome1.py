"""Générateur complet du Tome 1 (3AP) : Mathématiques 100 % Arabe RTL + Appui FR, Sujets modèles & Corrigés."""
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
    <section class="page">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 3AP · Algérie</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 1 · 3AP · ÉDITION COMPLÈTE T1–T3</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques &amp; Géométrie (3AP)</h2>
        <div class="cover-badges">
          <span class="badge">Programme Algérien 3AP</span>
          <span class="badge">Jusqu'à 99 999 · × et ÷</span>
          <span class="badge badge-accent">Arabe RTL + Appui FR</span>
        </div>
        <div class="cover-art-frame"><img src="../assets/illustrations_3AP/cover_tome1.jpg" alt="Couverture 3AP Tome 1" /></div>
        <p class="cover-desc">30 fiches progressives en arabe RTL avec appui français (T1, T2, T3), 6 sujets modèles de devoirs et compositions, et cahier des corrigés complet.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>3e Année Primaire (3AP) · Algérie</span>
        <span>Format A4 · Édition Éducative</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_maths = pg
    m_pages, m_ans, pg = build_level_tome1_pages("3AP", pg)
    pages.extend(m_pages)
    all_answers.extend(m_ans)

    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card" dir="rtl"><strong>{html.escape(l)}</strong><br/><span dir="ltr">{html.escape(v)}</span></div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 3AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (3AP)</h2>
    <div class="toc-group">
      <div class="toc-group-title"><span>Mathématiques 3AP (T1, T2, T3)</span><span>p. {pg_maths}</span></div>
      <div class="toc-row"><span>Trimestre 1 : Nombres jusqu'à 99 999, longueurs &amp; opérations (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths}</span></div>
      <div class="toc-row"><span>Trimestre 2 : Multiplication posée, périmètre, masses &amp; capacités (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 10}</span></div>
      <div class="toc-row"><span>Trimestre 3 : Division simple, durées, lecture de l'heure &amp; problèmes (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 20}</span></div>
      <div class="toc-row"><span>6 Sujets modèles de devoirs &amp; compositions (T1, T2, T3)</span><span class="toc-pg">p. {pg_maths + 30}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · Tome 1", toc_body, 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 1 (3AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "3AP"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_out = out_dir / "tome1_3ap.html"
    pdf_out = out_dir / "Tome1_3AP_Mathematiques_et_Geometrie.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
