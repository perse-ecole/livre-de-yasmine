"""Générateur complet du Tome 1 (2AP) : Révision 0–69, Mathématiques 100 % Arabe RTL + Appui FR, Sujets modèles & Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from maths_officiel_rtl import build_level_tome1_pages  # noqa: E402


def img_uri(filename: str) -> str:
    return f"../assets/illustrations_2AP/tome1/{filename}"


def make_page(kicker: str, trimestre: str, body_html: str, page_num: int, extra_class: str = "") -> str:
    return f"""
    <section class="page {extra_class}">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(trimestre)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 2AP · Algérie</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def build_graphisme_review_pages(start_pg: int) -> list[str]:
    """2 pages d'entrée en 2AP : révision 1AP (nombres 0–69, dizaines/unités, doubles & moitiés)."""
    p1_body = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Entrée en 2AP : Nombres de 0 à 69 (Dizaines &amp; Unités)</h2>
      <span class="sheet-title-ar ar" dir="rtl">الْأَعْدَادُ مِنْ 0 إِلَى 69</span>
    </div>
    <div class="tip-box">
      <strong>Rappel 2AP :</strong> 1 dizaine = 10 unités. Exemple : <b>47</b> = 4 dizaines + 7 unités = 40 + 7.
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Décompose ou recompose les nombres :</span></div>
      <div class="grid-3">
        <div class="math-pill"><span>38 = 30 +</span><span class="blank"></span></div>
        <div class="math-pill"><span>54 = ___ + 4</span><span class="blank"></span></div>
        <div class="math-pill"><span>6 d + 9 u =</span><span class="blank"></span></div>
        <div class="math-pill"><span>40 + 7 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>2 d + 5 u =</span><span class="blank"></span></div>
        <div class="math-pill"><span>61 = 60 +</span><span class="blank"></span></div>
      </div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Compare avec &lt; , &gt; ou = :</span></div>
      <div class="grid-3">
        <div class="math-pill"><span>39 __ 41</span><span class="blank"></span></div>
        <div class="math-pill"><span>64 __ 46</span><span class="blank"></span></div>
        <div class="math-pill"><span>50 + 8 __ 58</span><span class="blank"></span></div>
        <div class="math-pill"><span>27 __ 32</span><span class="blank"></span></div>
        <div class="math-pill"><span>69 __ 65</span><span class="blank"></span></div>
        <div class="math-pill"><span>40 + 3 __ 34</span><span class="blank"></span></div>
      </div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Complète les suites de 5 en 5 et de 10 en 10 :</span></div>
      <div style="font-size:10.5pt; font-weight:700; line-height:2;">
        <div>15 · 20 · 25 · <span class="blank"></span> · 35 · <span class="blank"></span> · 45 · <span class="blank"></span></div>
        <div>18 · 28 · 38 · <span class="blank"></span> · 58 · <span class="blank"></span></div>
      </div>
    </div>
    <div class="tip-box" style="margin-top:auto; border-left:4px solid var(--tome-accent); background:#fffaf0;">
      <strong>📚 Lexique bilingue (FR / AR) :</strong> Unité = <span class="ar" dir="rtl">الْوَحْدَةُ</span> &nbsp;|&nbsp; Dizaine = <span class="ar" dir="rtl">الْعَشَرَةُ</span> &nbsp;|&nbsp; Comparer = <span class="ar" dir="rtl">الْمُقَارَنَةُ</span>
    </div>
    """
    p2_body = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Entrée en 2AP : Doubles, Moitiés &amp; Compléments à 10</h2>
      <span class="sheet-title-ar ar" dir="rtl">الضِّعْفُ وَالنِّصْفُ وَمُكَمِّلَاتُ 10</span>
    </div>
    <div class="tip-box">
      <strong>Astuce :</strong> Le double d'un nombre, c'est ce nombre ajouté à lui-même (ex. double de 6 = 6 + 6 = 12).
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcule les doubles et les moitiés :</span></div>
      <div class="grid-3">
        <div class="math-pill"><span>Double de 5 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>Double de 8 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>Double de 10 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>Moitié de 14 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>Moitié de 18 =</span><span class="blank"></span></div>
        <div class="math-pill"><span>Moitié de 20 =</span><span class="blank"></span></div>
      </div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Complète à la dizaine supérieure :</span></div>
      <div class="grid-3">
        <div class="math-pill"><span>24 + __ = 30</span><span class="blank"></span></div>
        <div class="math-pill"><span>37 + __ = 40</span><span class="blank"></span></div>
        <div class="math-pill"><span>42 + __ = 50</span><span class="blank"></span></div>
        <div class="math-pill"><span>56 + __ = 60</span><span class="blank"></span></div>
        <div class="math-pill"><span>19 + __ = 20</span><span class="blank"></span></div>
        <div class="math-pill"><span>63 + __ = 70</span><span class="blank"></span></div>
      </div>
    </div>
    <div class="tip-box" style="margin-top:auto; border-left:4px solid var(--tome-accent); background:#fffaf0;">
      <strong>📚 Lexique bilingue (FR / AR) :</strong> Double = <span class="ar" dir="rtl">الضِّعْفُ</span> &nbsp;|&nbsp; Moitié = <span class="ar" dir="rtl">النِّصْفُ</span> &nbsp;|&nbsp; Addition = <span class="ar" dir="rtl">الْجَمْعُ</span>
    </div>
    """
    return [
        make_page("RÉVISION 0–9 & ENTRÉE 2AP", "Trimestre 1", p1_body, start_pg),
        make_page("RÉVISION 0–9 & ENTRÉE 2AP", "Trimestre 1", p2_body, start_pg + 1),
    ]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = f"""
    <section class="page cover-page">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 1 · 2AP · ÉDITION COMPLÈTE T1–T3</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques et Écriture (0 à 999)</h2>
        <div class="cover-badges">
          <span class="badge">Programme Algérien 2AP</span>
          <span class="badge">Arabe RTL + Appui FR</span>
          <span class="badge badge-accent">Corrigés inclus</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome1.jpg')}" alt="Yasmine étudiant les mathématiques" />
        </div>
        <p class="cover-desc">Programme algérien 2AP : révision d'entrée 0–69, 30 fiches progressives en arabe RTL avec appui français (T1–T3), 6 sujets modèles et cahier des corrigés complet.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>2e Année Primaire (2AP) · Algérie</span>
        <span>Format A4 · Édition Illustrée</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_graph = pg
    graph_pages = build_graphisme_review_pages(pg)
    pages.extend(graph_pages)
    pg += len(graph_pages)

    pg_maths = pg
    m_pages, m_ans, pg = build_level_tome1_pages("2AP", pg)
    pages.extend(m_pages)
    all_answers.extend(m_ans)

    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card" dir="rtl"><strong>{html.escape(l)}</strong><br/><span dir="ltr">{html.escape(v)}</span></div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 2AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (2AP)</h2>
    <p class="toc-intro">Toute ton année de Mathématiques en arabe RTL avec appui français, du 1er au 3e trimestre, et les corrigés à la fin.</p>
    <div class="toc-group">
      <div class="toc-row"><span>1. Révision d'entrée 2AP : Nombres 0–69, Doubles &amp; Moitiés (2 fiches)</span><span class="toc-pg">p. {pg_graph}</span></div>
      <div class="toc-row"><span>2. Trimestre 1 : Nombres 0–69, alignement &amp; addition avec retenue (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths}</span></div>
      <div class="toc-row"><span>3. Trimestre 2 : Centaines 100–999, angle droit, multiplication &amp; dinar (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 10}</span></div>
      <div class="toc-row"><span>4. Trimestre 3 : Tables 2, 3, 4, 5, 10, solides, capacités &amp; problèmes à 2 étapes (10 fiches RTL)</span><span class="toc-pg">p. {pg_maths + 20}</span></div>
      <div class="toc-row"><span>5. 6 Sujets modèles de devoirs &amp; compositions (T1, T2, T3)</span><span class="toc-pg">p. {pg_maths + 30}</span></div>
      <div class="toc-row"><span>6. Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "2AP · T1–T3", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 1 (2AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "2AP"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_out = out_dir / "tome1_2ap.html"
    pdf_out = out_dir / "Tome1_2AP_Mathematiques_et_ecriture.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
