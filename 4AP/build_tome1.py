"""Générateur complet du Tome 1 (4AP) : Mathématiques & Géométrie (Grands nombres, Fractions, Décimaux, Aires, Corrigés)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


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
        <span>La Collection de Yasmine · 4AP · Algérie</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 1 · 4AP · ÉDITION COMPLÈTE T1–T3</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques & Géométrie (4AP)</h2>
        <div class="cover-badges">
          <span class="badge">Millions · Fractions · Décimaux</span>
          <span class="badge">Aires & Proportionnalité</span>
          <span class="badge badge-accent">3 Examens Blancs & Corrigés</span>
        </div>
        <div class="cover-art-frame"><img src="../assets/illustrations_4AP/cover_tome1.jpg" alt="Couverture 4AP Tome 1" /></div>
        <p class="cover-desc">30 fiches progressives conformes au programme algérien 4AP (T1–T3), 3 examens blancs et corrigés complets.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>4e Année Primaire (4AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    themes = [
        ("Trimestre 1", "Les grands nombres jusqu'au million", "345 670 = 345 milliers et 670 unités.", 12500),
        ("Trimestre 1", "Comparer et ranger les grands nombres", "Compare le nombre de chiffres, puis de gauche à droite.", 45200),
        ("Trimestre 1", "Addition et soustraction des grands nombres", "Aligne toujours les unités sous les unités.", 24680),
        ("Trimestre 1", "Multiplication par 2 chiffres (posée)", "N'oublie pas le zéro de décalage à la 2e ligne !", 134),
        ("Trimestre 1", "Multiples et diviseurs (2, 3, 5, 10)", "Un multiple de 5 finit par 0 ou 5 ; de 3 si la somme des chiffres est multiple de 3.", 120),
        ("Trimestre 1", "Division euclidienne (diviseur à 1 chiffre)", "245 ÷ 5 = 49 ; 137 ÷ 4 = 34 reste 1.", 245),
        ("Trimestre 1", "Droites parallèles et perpendiculaires", "Deux droites parallèles ne se coupent jamais.", 180),
        ("Trimestre 1", "Mesures de longueurs (km, m, dm, cm, mm)", "2,5 km = 2 500 m ; 4 m = 400 cm.", 350),
        ("Trimestre 1", "Mesures de masses (t, q, kg, g)", "1 tonne (t) = 1 000 kg ; 1 quintal (q) = 100 kg.", 1000),
        ("Trimestre 1", "Problèmes T1 : grands nombres et 4 opérations", "Rédige chaque étape clairement.", 1500),
        ("Trimestre 2", "Découvrir les fractions simples (1/2, 1/3, 1/4)", "Dans 3/4, 3 est le numérateur et 4 le dénominateur.", 120),
        ("Trimestre 2", "Fractions égales à 1 ou supérieures à 1", "4/4 = 1 ; 5/4 = 1 + 1/4.", 160),
        ("Trimestre 2", "Fractions décimales (dixièmes, centièmes)", "1/10 = 0,1 ; 25/100 = 0,25.", 250),
        ("Trimestre 2", "Passer de la fraction au nombre décimal", "3 + 4/10 = 3,4 ; 5 + 7/100 = 5,07.", 340),
        ("Trimestre 2", "Comparer et ranger des nombres décimaux", "Compare d'abord la partie entière, puis les dixièmes !", 420),
        ("Trimestre 2", "Addition et soustraction de nombres décimaux", "Aligne toujours les virgules l'une sous l'autre !", 125),
        ("Trimestre 2", "La proportionnalité (tableaux simples)", "Si 1 cahier coûte 80 DA, 5 cahiers coûtent 5 × 80 = 400 DA.", 80),
        ("Trimestre 2", "Aire du carré et du rectangle (cm², m²)", "Aire du carré = c × c ; Aire du rectangle = L × l.", 12),
        ("Trimestre 2", "Le cercle : centre, rayon et diamètre", "Diamètre = 2 × rayon.", 14),
        ("Trimestre 2", "Problèmes T2 : fractions et aires", "N'oublie pas l'unité (cm² ou m²) pour les aires !", 240),
        ("Trimestre 3", "Division à 2 chiffres (diviseur simple : 10, 12, 15, 25)", "Estime le quotient avant de multiplier.", 360),
        ("Trimestre 3", "Multiplier un décimal par 10, 100, 1 000", "3,45 × 10 = 34,5 ; on décale la virgule à droite.", 345),
        ("Trimestre 3", "Mesures de capacités (L, dL, cL, mL)", "1 L = 1 000 mL.", 500),
        ("Trimestre 3", "Calculer des durées (h, min, s)", "1 min = 60 s ; 1 h = 60 min.", 180),
        ("Trimestre 3", "Les quadrilatères (losange, parallélogramme)", "Le losange a 4 côtés égaux.", 200),
        ("Trimestre 3", "Symétrie et agrandissement de figures", "Multiplie toutes les dimensions par 2 pour doubler une figure.", 150),
        ("Trimestre 3", "Lecture de graphiques en bâtons", "Repère l'axe horizontal et l'axe vertical.", 400),
        ("Trimestre 3", "Problèmes de proportionnalité et durées", "Utilise un tableau de proportionnalité.", 320),
        ("Trimestre 3", "Problèmes complexes à plusieurs étapes", "Calcule d'abord les grandeurs intermédiaires.", 850),
        ("Trimestre 3", "Grand bilan annuel 4AP", "Toutes les compétences de 4AP réunies.", 950),
    ]

    pg = 3
    for idx, (trim, title, tip, base) in enumerate(themes):
        p1 = [
            (f"{base} × 10 =", str(base * 10)),
            (f"{base + 240} + 1 500 =", str(base + 1740)),
            (f"1/2 de {max(20, (base % 100) * 2)} =", str(max(10, base % 100))),
            (f"2,5 + 1,4 =", "3,9"),
            (f"7,8 - 2,3 =", "5,5"),
            (f"25 × 4 =", "100"),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1)
        a1, b1 = (base % 300) + 125, (idx % 12) + 13
        ops = [
            (a1, b1, "×", a1 * b1),
            (base + 4520, 1875, "+", base + 4520 + 1875),
            (base + 5400, 2345, "-", base + 5400 - 2345),
            (((idx % 8) + 12) * 5, 5, "÷", (idx % 8) + 12),
        ]
        op_boxes = "".join(f'<div class="op-box"><div>{x}</div><div>{op} {y}</div><div class="op-line">&nbsp;</div></div>' for x, y, op, _ in ops)
        l_rect, w_rect = (idx % 6) + 8, (idx % 4) + 5
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">رِيَاضِيَّاتٌ · ٤ ابْتِدَائِيّ</span></div>
        <div class="tip-box"><b>Astuce 4AP :</b> {html.escape(tip)}</div>
        <div class="ex-card"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcul rapide</span></div><div class="grid-3">{pills}</div></div>
        <div class="ex-card"><div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Opérations</span></div><div class="grid-4">{op_boxes}</div></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Problème</span></div>
          <div class="problem-box">Un jardin rectangulaire mesure {l_rect} m de long et {w_rect} m de large. Calcule son périmètre et son aire.
            <div class="work-area" style="min-height:20mm;">Périmètre et Aire :</div>
          </div>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · 4AP", trim, body, pg))
        ans = "Ex.1: " + ", ".join(a for _, a in p1) + f" | Ex.3: P={(l_rect+w_rect)*2}m, A={l_rect*w_rect}m²"
        all_answers.append((f"Fiche {idx+1} (p.{pg})", ans))
        pg += 1

    pg_exam = pg
    exams = [
        ("Examen Blanc T1 (4AP)", "Trimestre 1", [("Écris en chiffres : deux cent quarante-cinq mille trente = __", "245 030"), ("Calcule : 246 × 34 = __ ; 368 ÷ 4 = __", "8 364 ; 92"), ("Un terrain carré a 15 m de côté. Quel est son périmètre ?", "60 m")]),
        ("Examen Blanc T2 (4AP)", "Trimestre 2", [("Écris en décimal : 4 + 5/10 = __ ; 12 + 8/100 = __", "4,5 ; 12,08"), ("Calcule : 14,75 + 8,6 = __ ; 25,4 - 11,85 = __", "23,35 ; 13,55"), ("Calcule l'aire d'un rectangle de 14 cm sur 6 cm.", "84 cm²")]),
        ("Examen Blanc T3 (4AP)", "Trimestre 3", [("Proportionnalité : 3 kg de dattes coûtent 900 DA. Combien coûtent 5 kg ?", "1 500 DA"), ("Calcule : 4,56 × 100 = __ ; 2 h 40 min + 1 h 35 min = __", "456 ; 4 h 15 min"), ("Un cercle a un rayon de 4,5 cm. Quel est son diamètre ?", "9 cm")]),
    ]
    for title, trim, qs in exams:
        cards = "".join(f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{j}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:24mm;">Réponse :</div></div>' for j, (q, _) in enumerate(qs, 1))
        pages.append(make_page("EXAMENS BLANCS · 4AP", trim, f'<div class="sheet-title-row"><h2 class="sheet-title">{title}</h2></div>{cards}', pg))
        all_answers.append((f"{title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    from banque_sujets import build_maths_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_maths_devoirs("4AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    pg_ans = pg
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 4AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (4AP)</h2>
    <div class="toc-group">
      <div class="toc-group-title"><span>Mathématiques 4AP (T1, T2, T3)</span><span>p. 3</span></div>
      <div class="toc-row"><span>Trimestre 1 : Grands nombres, × à 2 chiffres, division, mesures (10 fiches)</span><span class="toc-pg">p. 3</span></div>
      <div class="toc-row"><span>Trimestre 2 : Fractions, nombres décimaux, proportionnalité, aires (10 fiches)</span><span class="toc-pg">p. 13</span></div>
      <div class="toc-row"><span>Trimestre 3 : Division à 2 chiffres, durées, graphiques, bilans (10 fiches)</span><span class="toc-pg">p. 23</span></div>
      <div class="toc-row"><span>3 Examens blancs trimestriels & Corrigés</span><span class="toc-pg">p. {pg_exam}</span></div>
      <div class="toc-row"><span>6 Devoirs &amp; Compositions officiels (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "4AP · Tome 1", toc_body, 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 1 (4AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "4AP"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_out = out_dir / "tome1_4ap.html"
    pdf_out = out_dir / "Tome1_4AP_Mathematiques_et_Geometrie.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
