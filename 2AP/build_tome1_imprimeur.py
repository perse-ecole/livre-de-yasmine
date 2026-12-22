"""Générateur prépresse Imprimeur (A4 + 3mm fond perdu = 216x303mm, marges en miroir, #000) pour Tome 1 (2AP)."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
sys.path.insert(0, str(ROOT / "2AP"))

from build_pdf import html_to_pdf  # noqa: E402
import build_tome1 as t1  # noqa: E402


def apply_mirror_classes(pages_html: list[str]) -> list[str]:
    """Ajoute page-recto (impaire) ou page-verso (paire) à chaque .page."""
    out = []
    for idx, p in enumerate(pages_html):
        side = "page-recto" if (idx % 2 == 0) else "page-verso"
        p_mod = re.sub(r'class="page([^"]*)"', rf'class="page\1 {side}"', p, count=1)
        # Chemin relatif vers assets depuis 2AP/imprimeur/
        p_mod = p_mod.replace("../assets/", "../../assets/")
        out.append(p_mod)
    return out


def wrap_doc(title: str, pages: list[str]) -> str:
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>{title}</title>
  <link rel="stylesheet" href="../../generateur/print_press.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""


def main() -> None:
    # Construire les sections depuis build_tome1 (sans modifier Tome 1 web)
    cover = f"""
    <section class="page cover-page">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 1 · 2AP · ÉDITION IMPRIMEUR T1–T3</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques et Écriture (0 à 999)</h2>
        <div class="cover-badges">
          <span class="badge">Programme Algérien 2AP</span>
          <span class="badge">Trimestres 1, 2 & 3</span>
          <span class="badge badge-accent">Livret Corrigés Parents séparé</span>
        </div>
        <div class="cover-art-frame">
          <img src="../../assets/illustrations_2AP/tome1/cover_tome1.jpg" alt="Yasmine étudiant les mathématiques" />
        </div>
        <p class="cover-desc">Graphisme complet des chiffres 0 à 9, 60 fiches progressives sur toute l'année, 3 examens blancs trimestriels et cahier ligné.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>2e Année Primaire (2AP) · Algérie</span>
        <span>Format A4 · Édition Imprimeur 300 DPI</span>
      </div>
    </section>
    """

    # Construire l'intérieur à partir des générateurs de build_tome1 (numérotation à partir de la page 1 = Sommaire)
    interior_pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    interior_pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 2

    pg_t1_start = pg
    t1_open = f"""
    <section class="page section-page">
      <div class="page-header"><span class="page-kicker">OUVERTURE · TRIMESTRE 1</span><span class="page-trimestre-pill">Trimestre 1</span></div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 1</span>
        <h2 class="section-title">Premiers pas & Nombres de 0 à 69</h2>
        <div class="section-ar ar">الْفَصْلُ الأَوَّلُ : الأَرْقَامُ وَالأَعْدَادُ</div>
        <div class="section-img-box"><img src="../assets/illustrations_2AP/tome1/t1_ouverture.jpg" alt="Yasmine au Trimestre 1" /></div>
        <div class="section-objectives">
          <h4>Au programme de ce trimestre :</h4>
          <ul>
            <li>Tracer parfaitement les 10 chiffres de <b>0 à 9</b></li>
            <li>Lire, écrire, comparer et ranger les nombres de <b>0 à 69</b></li>
            <li>Maîtriser les compléments à 10, doubles et additions/soustractions sans retenue</li>
          </ul>
        </div>
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · 2AP</span><span class="page-num">{pg}</span></div>
    </section>
    """
    interior_pages.append(t1_open)
    pg += 1

    pg_graph_start = pg
    for digit, ar_lbl, guide in t1.DIGIT_GUIDES:
        interior_pages.append(t1.build_digit_page(digit, ar_lbl, guide, pg))
        pg += 1

    pg_s1_start = pg
    s1_p, s1_a = t1.build_t1_sheets(pg)
    interior_pages.extend(s1_p)
    all_answers.extend(s1_a)
    pg += len(s1_p)

    pg_t2_start = pg
    t2_open = f"""
    <section class="page section-page">
      <div class="page-header"><span class="page-kicker">OUVERTURE · TRIMESTRE 2</span><span class="page-trimestre-pill">Trimestre 2</span></div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 2</span>
        <h2 class="section-title">Dizaines, Retenues & Géométrie</h2>
        <div class="section-ar ar">الْفَصْلُ الثَّانِي : الْعَمَلِيَّاتُ وَالْهَنْدَسَةُ</div>
        <div class="section-img-box"><img src="../assets/illustrations_2AP/tome1/t2_ouverture.jpg" alt="Yasmine au Trimestre 2" /></div>
        <div class="section-objectives">
          <h4>Au programme de ce trimestre :</h4>
          <ul>
            <li>Maîtriser les nombres jusqu'à <b>99</b> et passer à <b>100</b></li>
            <li>Poser des additions avec retenue et des soustractions avec échange</li>
            <li>Compter la monnaie en <b>Dinars (DA)</b>, mesurer en cm et tracer des figures</li>
          </ul>
        </div>
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · 2AP</span><span class="page-num">{pg}</span></div>
    </section>
    """
    interior_pages.append(t2_open)
    pg += 1

    s2_p, s2_a = t1.build_t2_sheets(pg)
    interior_pages.extend(s2_p)
    all_answers.extend(s2_a)
    pg += len(s2_p)

    pg_t3_start = pg
    t3_open = f"""
    <section class="page section-page">
      <div class="page-header"><span class="page-kicker">OUVERTURE · TRIMESTRE 3</span><span class="page-trimestre-pill">Trimestre 3</span></div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 3</span>
        <h2 class="section-title">Jusqu'à 999, Multiplication & Heure</h2>
        <div class="section-ar ar">الْفَصْلُ الثَّالِثُ : الْمِئَاتُ وَالضَّرْبُ</div>
        <div class="section-img-box"><img src="../assets/illustrations_2AP/tome1/t3_ouverture.jpg" alt="Yasmine au Trimestre 3" /></div>
        <div class="section-objectives">
          <h4>Au programme de ce trimestre :</h4>
          <ul>
            <li>Lire, décomposer et calculer avec les nombres jusqu'à <b>999</b></li>
            <li>Découvrir la multiplication : tables de <b>2, 5 et 10</b></li>
            <li>Lire l'heure et résoudre des problèmes à 1 ou 2 étapes</li>
          </ul>
        </div>
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · 2AP</span><span class="page-num">{pg}</span></div>
    </section>
    """
    interior_pages.append(t3_open)
    pg += 1

    s3_p, s3_a = t1.build_t3_sheets(pg)
    interior_pages.extend(s3_p)
    all_answers.extend(s3_a)
    pg += len(s3_p)

    pg_exam_start = pg
    ex_p, ex_a = t1.build_exams(pg)
    interior_pages.extend(ex_p)
    all_answers.extend(ex_a)
    pg += len(ex_p)

    pg_note_start = pg
    note_p = t1.build_notebook_pages(pg)
    interior_pages.extend(note_p)

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (2AP)</h2>
    <p class="toc-intro">Cahier de l'élève (Trimestres 1, 2 et 3). Les corrigés sont regroupés dans le livret séparé « Corrigés Parents ».</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 1 · Premiers pas & Nombres de 0 à 69</span><span>p. {pg_t1_start}</span></div>
      <div class="toc-row"><span>Graphisme complet : les chiffres de 0 à 9 (10 fiches)</span><span class="toc-pg">p. {pg_graph_start}</span></div>
      <div class="toc-row"><span>Mathématiques Série 1 (20 fiches progressives T1)</span><span class="toc-pg">p. {pg_s1_start}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 2 · Dizaines, Retenues & Géométrie</span><span>p. {pg_t2_start}</span></div>
      <div class="toc-row"><span>Mathématiques Série 2 : jusqu'à 100, dinars, cm, figures (20 fiches)</span><span class="toc-pg">p. {pg_t2_start + 1}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 3 · Jusqu'à 999, Multiplication & Heure</span><span>p. {pg_t3_start}</span></div>
      <div class="toc-row"><span>Mathématiques Série 3 : centaines, tables 2/5/10, problèmes (20 fiches)</span><span class="toc-pg">p. {pg_t3_start + 1}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Évaluation & Entraînement</span><span>p. {pg_exam_start}</span></div>
      <div class="toc-row"><span>3 Examens blancs trimestriels (T1, T2, T3)</span><span class="toc-pg">p. {pg_exam_start}</span></div>
      <div class="toc-row"><span>Atelier de dictée de nombres et cahier ligné</span><span class="toc-pg">p. {pg_note_start}</span></div>
    </div>
    """
    interior_pages[0] = t1.make_page("MES REPÈRES · SOMMAIRE", "2AP · T1–T3", toc_body, 1)

    # Livret Corrigés Parents (numéroté 1..N)
    ans_pages = t1.build_answers_pages(1, all_answers)

    out_dir = ROOT / "2AP" / "imprimeur"
    out_dir.mkdir(parents=True, exist_ok=True)

    # 1. Couverture
    cov_html = out_dir / "tome1_couverture.html"
    cov_html.write_text(wrap_doc("Tome 1 (2AP) — Couverture Imprimeur", [cover]), encoding="utf-8")
    html_to_pdf(cov_html, out_dir / "Tome1_2AP_Couverture.pdf")

    # 2. Intérieur Imprimeur
    int_html = out_dir / "tome1_interieur.html"
    int_html.write_text(wrap_doc("Tome 1 (2AP) — Intérieur Imprimeur", apply_mirror_classes(interior_pages)), encoding="utf-8")
    html_to_pdf(int_html, out_dir / "Tome1_2AP_Interieur_Imprimeur.pdf")

    # 3. Corrigés Parents
    cor_html = out_dir / "tome1_corriges.html"
    cor_html.write_text(wrap_doc("Tome 1 (2AP) — Corrigés Parents", apply_mirror_classes(ans_pages)), encoding="utf-8")
    html_to_pdf(cor_html, out_dir / "Tome1_2AP_Corriges_Parents.pdf")


if __name__ == "__main__":
    main()
