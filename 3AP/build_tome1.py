"""Générateur complet du Tome 1 (3AP) : Mathématiques et Géométrie (T1 + T2 + T3 + Examens + Corrigés)."""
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
        <span>La Collection de Yasmine · 3AP · Algérie</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def build_sheets(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """45 fiches progressives 3AP (15 T1, 15 T2, 15 T3) conformes au programme algérien."""
    themes = [
        # T1 (0 - 999, puis 1 000 - 99 999)
        ("Trimestre 1", "Révision : les nombres jusqu'à 999", "مُرَاجَعَةُ الْأَعْدَادِ حَتَّى ٩٩٩", "Décompose : 748 = 700 + 40 + 8.", 320),
        ("Trimestre 1", "Le millier (1 000) et la dizaine de mille (10 000)", "الْأَلْفُ وَعَشَرَةُ آلَافٍ", "10 centaines = 1 millier (1 000) ; 10 milliers = 10 000.", 10000),
        ("Trimestre 1", "Lire et écrire jusqu'à 99 999", "الْأَعْدَادُ حَتَّى ٩٩٩٩٩", "45 280 = 45 milliers + 2 centaines + 8 dizaines.", 24500),
        ("Trimestre 1", "Comparer et ranger jusqu'à 99 999", "الْمُقَارَنَةُ وَالتَّرْتِيبُ", "Compare d'abord les dizaines de mille, puis les milliers, centaines, dizaines, unités.", 31500),
        ("Trimestre 1", "Encadrer au millier et à la dizaine de mille", "الْحَصْرُ", "20 000 < 24 500 < 30 000.", 24500),
        ("Trimestre 1", "Addition posée jusqu'à 99 999", "الْجَمْعُ الْعَمُودِيُّ", "Aligne bien unités, dizaines, centaines, milliers et dizaines de mille !", 13400),
        ("Trimestre 1", "Soustraction posée jusqu'à 99 999", "الطَّرْحُ الْعَمُودِيُّ", "Vérifie chaque soustraction par l'addition inverse.", 28500),
        ("Trimestre 1", "Calcul mental : +100, +1 000, +10 000", "الْحِسَابُ الذِّهْنِيُّ", "Pour ajouter 10 000, augmente le chiffre des dizaines de mille de 1.", 41200),
        ("Trimestre 1", "Mesures de longueurs : m, dm, cm, mm", "قِيَاسُ الْأَطْوَالِ", "1 m = 100 cm ; 1 cm = 10 mm.", 150),
        ("Trimestre 1", "Le kilomètre (km) et le mètre (m)", "الْكِيلُومِتْرُ وَالْمِتْرُ", "1 km = 1 000 m.", 1200),
        ("Trimestre 1", "Droites perpendiculaires et angle droit", "الزَّاوِيَةُ الْقَائِمَةُ", "Utilise l'équerre pour vérifier si un angle est droit.", 210),
        ("Trimestre 1", "Tables de multiplication (2, 3, 4, 5)", "جَدَاوِلُ الضَّرْبِ ٢–٥", "Révise bien chaque table pour calculer sans hésiter.", 300),
        ("Trimestre 1", "Doubles et moitiés jusqu'à 1 000", "الضِّعْفُ وَالنِّصْفُ", "Le double de 250 est 500 ; la moitié de 600 est 300.", 250),
        ("Trimestre 1", "La monnaie algérienne (billets 200, 500, 1 000, 2 000 DA)", "الْعُمْلَةُ الْجَزَائِرِيَّةُ", "Additionne les billets et pièces en Dinars (DA).", 1500),
        ("Trimestre 1", "Problèmes — Trimestre 1", "مَشَاكِلُ الْفَصْلِ ١", "Lis la question, choisis l'opération et rédige la réponse.", 1400),
        # T2 (Multiplication, Masses, Capacités, Symétrie)
        ("Trimestre 2", "Tables de multiplication (6, 7, 8, 9)", "جَدَاوِلُ الضَّرْبِ ٦–٩", "Astuce : 6 × 7 = 42 ; 7 × 8 = 56 ; 9 × 8 = 72.", 400),
        ("Trimestre 2", "Multiplier par 10, 100, 1 000", "الضَّرْبُ فِي ١٠ و ١٠٠", "24 × 100 = 2 400 : on ajoute deux zéros à droite.", 240),
        ("Trimestre 2", "Multiplier par un nombre à 1 chiffre (posée)", "الضَّرْبُ الْعَمُودِيُّ (١)", "Multiplie d'abord les unités, puis les dizaines, puis les centaines.", 315),
        ("Trimestre 2", "Multiplication posée avec retenue", "الضَّرْبُ بِالِاحْتِفَاظِ", "N'oublie pas d'ajouter la retenue après avoir multiplié !", 426),
        ("Trimestre 2", "Multiplier par un nombre à 2 chiffres (intro)", "الضَّرْبُ فِي رَقْمَيْنِ", "Décompose : 24 × 12 = (24 × 10) + (24 × 2).", 180),
        ("Trimestre 2", "Mesures de masses : kg et g", "قِيَاسُ الْكُتَلِ", "1 kg = 1 000 g ; 1/2 kg = 500 g.", 500),
        ("Trimestre 2", "Mesures de capacités : le Litre (L) et cL", "قِيَاسُ السَّعَاتِ", "1 L = 100 cL ; une bouteille d'eau fait souvent 1 L ou 1,5 L.", 200),
        ("Trimestre 2", "Le périmètre d'un polygone", "مُحِيطُ الْمُضَلَّعِ", "Le périmètre est la somme des longueurs de tous les côtés.", 120),
        ("Trimestre 2", "Périmètre du carré et du rectangle", "مُحِيطُ الْمُرَبَّعِ وَالْمُسْتَطِيلِ", "Carré : côté × 4. Rectangle : (Longueur + largeur) × 2.", 160),
        ("Trimestre 2", "Les triangles (quelconque, rectangle, isocèle)", "أَنْوَاعُ الْمُثَلَّثَاتِ", "Un triangle rectangle possède un angle droit (90°).", 330),
        ("Trimestre 2", "La symétrie axiale sur quadrillage", "التَّنَاظُرُ الْمِحْوَرِيُّ", "Deux points symétriques sont à égale distance de l'axe.", 220),
        ("Trimestre 2", "Lecture de tableaux et graphiques", "قِرَاءَةُ الْجَدَاوِلِ", "Croise la ligne et la colonne pour trouver la bonne information.", 350),
        ("Trimestre 2", "Suites numériques et logique (3AP)", "الْمُتَتَالِيَاتُ", "Trouve l'opération cachée (+25, ×2, -100...).", 450),
        ("Trimestre 2", "Problèmes de multiplication (T2)", "مَشَاكِلُ الضَّرْبِ", "Quand chaque boîte contient la même quantité, on multiplie.", 260),
        ("Trimestre 2", "Problèmes de mesures (DA, kg, m)", "مَشَاكِلُ الْقِيَاسِ", "Convertis toujours dans la même unité avant d'additionner !", 1250),
        # T3 (Partage/Division, Heure/Durées, Solides, Bilan)
        ("Trimestre 3", "Introduction à la division : partage équitable", "الْقِسْمَةُ وَالتَّقْسِيمُ", "Partager 24 bonbons entre 4 amis : 24 ÷ 4 = 6.", 240),
        ("Trimestre 3", "Lien entre multiplication et division", "الضَّرْبُ وَالْقِسْمَةُ", "Si 6 × 7 = 42, alors 42 ÷ 6 = 7 et 42 ÷ 7 = 6.", 420),
        ("Trimestre 3", "Division avec reste (encadrement)", "الْقِسْمَةُ مَعَ الْبَاقِي", "26 ÷ 4 = 6 et il reste 2, car (4 × 6) + 2 = 26.", 260),
        ("Trimestre 3", "Moitié, tiers et quart d'un nombre", "النِّصْفُ وَالثُّلُثُ وَالرُّبْعُ", "Quart de 20 = 20 ÷ 4 = 5 ; tiers de 18 = 18 ÷ 3 = 6.", 180),
        ("Trimestre 3", "Lire l'heure précise (minutes et quart)", "قِرَاءَةُ السَّاعَةِ", "15 min = et quart ; 30 min = et demie ; 45 min = moins le quart.", 140),
        ("Trimestre 3", "Calculer des durées (heures et minutes)", "حِسَابُ الْمُدَدِ", "1 h = 60 min. De 8 h 15 à 9 h 45, il s'écoule 1 h 30 min.", 190),
        ("Trimestre 3", "Le calendrier : jours, mois, années", "التَّقْوِيمُ", "1 année = 12 mois = 365 jours (366 les années bissextiles).", 365),
        ("Trimestre 3", "Les solides : cube, pavé droit, cylindre, cône", "الْمُجَسَّمَاتُ", "Observe les faces, les arêtes et les sommets de chaque solide.", 280),
        ("Trimestre 3", "Reproduction de figures géométriques", "إِنْشَاءُ الْأَشْكَالِ", "Utilise règle et équerre avec précision.", 310),
        ("Trimestre 3", "Problèmes à 2 ou 3 étapes (1)", "مَشَاكِلُ مُتَعَدِّدَةُ الْخُطُوَاتِ", "Écris chaque étape numérotée : 1) ... 2) ...", 540),
        ("Trimestre 3", "Problèmes à 2 ou 3 étapes (2)", "مَشَاكِلُ مُتَعَدِّدَةُ الْخُطُوَاتِ", "Vérifie toujours si ta réponse est logique.", 620),
        ("Trimestre 3", "Calcul rapide : les 4 opérations", "الْحِسَابُ السَّرِيعُ", "Entraîne-toi sur +, -, × et ÷.", 750),
        ("Trimestre 3", "Défis logiques de mathématiques", "تَحَدِّيَاتُ الذَّكَاءِ", "Réfléchis bien avant de poser le crayon !", 810),
        ("Trimestre 3", "Révision générale 3AP (1)", "مُرَاجَعَةٌ شَامِلَةٌ", "Nombres jusqu'à 99 999 et géométrie.", 19500),
        ("Trimestre 3", "Révision générale 3AP (2)", "مُرَاجَعَةٌ شَامِلَةٌ", "Mesures, durées, multiplication, division et problèmes.", 27500),
    ]

    pages = []
    answers = []
    for idx, (trim, title, ar, tip, base) in enumerate(themes):
        pg = start_pg + idx
        p1 = [
            (f"{base} + 100 =", str(base + 100)),
            (f"{base + 250} - 120 =", str(base + 130)),
            (f"{(idx % 7) + 3} × {(idx % 8) + 2} =", str(((idx % 7) + 3) * ((idx % 8) + 2))),
            (f"{((idx % 6) + 2) * 5} ÷ 5 =", str((idx % 6) + 2)),
            (f"10 × {(idx % 9) + 12} =", str(10 * ((idx % 9) + 12))),
            (f"{base} + 1 000 =", str(base + 1000)),
        ]
        a1, b1 = base + 345, (base % 500) + 187
        a2, b2 = base + 1240, (base % 400) + 365
        ops = [
            (a1, b1, "+", a1 + b1),
            (a2, b2, "-", a2 - b2),
            ((idx % 80) + 24, (idx % 7) + 3, "×", ((idx % 80) + 24) * ((idx % 7) + 3)),
            (a1 + 420, 258, "+", a1 + 420 + 258),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1)
        op_boxes = "".join(f'<div class="op-box"><div>{x}</div><div>{op} {y}</div><div class="op-line">&nbsp;</div></div>' for x, y, op, _ in ops)
        n_cahiers = (idx % 6) + 4
        prix = 85
        pb_ans = n_cahiers * prix
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Astuce de Yasmine (3AP) :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcul mental et automatismes</span></div>
          <div class="grid-3">{pills}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Pose et calcule</span></div>
          <div class="grid-4">{op_boxes}</div>
        </div>
        <div class="ex-card" style="margin-bottom:2mm;">
          <div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Problème</span></div>
          <div class="problem-box">Yasmine achète {n_cahiers} cahiers à {prix} DA l'unité pour la rentrée. Combien paie-t-elle en tout ?
            <div class="work-area" style="min-height:18mm;">Opération et réponse :</div>
          </div>
        </div>
        <div class="tip-box" style="margin-bottom:0; font-size:8.8pt; border-left:4px solid var(--tome-accent); background:#fffaf0;">
          <b>📚 Lexique FR / AR :</b> Dizaine de mille = <span class="ar" dir="rtl">عَشَرَةُ آلَافٍ</span> · Multiplication = <span class="ar" dir="rtl">الضَّرْبُ</span> · Division = <span class="ar" dir="rtl">الْقِسْمَةُ</span> · Périmètre = <span class="ar" dir="rtl">الْمُحِيطُ</span>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · 3AP", trim, body, pg))
        ans = "Ex.1: " + ", ".join(a for _, a in p1) + " | Ex.2: " + ", ".join(str(r) for _, _, _, r in ops) + f" | Ex.3: {pb_ans} DA"
        answers.append((f"Fiche {idx+1} (p.{pg})", ans))
    return pages, answers


def build_exams(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    exams = [
        ("Examen Blanc — Trimestre 1 (3AP)", "Trimestre 1", [
            ("Décompose : 4 629 = __ + __ + __ + __ ; Range dans l'ordre croissant : 3 450, 3 045, 3 540", "4000+600+20+9 ; 3045 < 3450 < 3540"),
            ("Calcule : 2 458 + 1 375 = __ ; 5 420 - 2 185 = __ ; Convertis : 3 km = __ m", "3 833 ; 3 235 ; 3 000 m"),
            ("Problème : Un boulanger cuit 1 250 pains le matin et 840 l'après-midi. Il en vend 1 650. Combien en reste-t-il ?", "1250+840=2090 ; 2090-1650=440 pains"),
        ]),
        ("Examen Blanc — Trimestre 2 (3AP)", "Trimestre 2", [
            ("Calcule : 47 × 6 = __ ; 138 × 5 = __ ; 36 × 100 = __", "282 ; 690 ; 3 600"),
            ("Géométrie : Calcule le périmètre d'un rectangle de 12 cm de long et 8 cm de large.", "(12 + 8) × 2 = 40 cm"),
            ("Problème : Un camion transporte 6 caisses de 145 kg chacune. Quelle est la masse totale ?", "145 × 6 = 870 kg"),
        ]),
        ("Examen Blanc — Trimestre 3 (Synthèse 3AP)", "Trimestre 3", [
            ("Partage : 56 ÷ 7 = __ ; 48 ÷ 6 = __ ; Le tiers de 27 = __", "8 ; 8 ; 9"),
            ("Durée : Un train part d'Alger à 8 h 20 et arrive à 11 h 50. Quelle est la durée du trajet ?", "3 h 30 min"),
            ("Problème : Yasmine achète 4 livres à 250 DA chacun et un stylo à 75 DA. Elle donne 1 500 DA. Combien lui rend-on ?", "4×250=1000 ; 1000+75=1075 ; 1500-1075=425 DA"),
        ]),
    ]
    pages = []
    answers = []
    for i, (title, trim, qs) in enumerate(exams):
        pg = start_pg + i
        cards = "".join(
            f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{j}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:24mm;">Réponse :</div></div>'
            for j, (q, _) in enumerate(qs, 1)
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">امْتِحَانٌ تَجْرِيبِيٌّ</span></div>
        <div class="tip-box"><b>Note : .... / 20</b> — Relis bien chaque énoncé et vérifie tes calculs.</div>
        {cards}
        """
        pages.append(make_page("EXAMENS BLANCS · 3AP", trim, body, pg))
        answers.append((f"{title} (p.{pg})", " | ".join(f"Q{k}: {a}" for k, (_, a) in enumerate(qs, 1))))
    return pages, answers


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    pages = []
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2><span class="sheet-title-ar ar">دَفْتَرُ التَّصْحِيحِ</span></div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · 3AP TOME 1", "Corrigés", body, pg))
    return pages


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
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques & Géométrie (3AP)</h2>
        <div class="cover-badges">
          <span class="badge">Programme Algérien 3AP</span>
          <span class="badge">Nombres jusqu'à 99 999 · × et ÷</span>
          <span class="badge badge-accent">Examens & Corrigés</span>
        </div>
        <div class="cover-art-frame"><img src="../assets/illustrations_3AP/cover_tome1.jpg" alt="Couverture 3AP Tome 1" /></div>
        <p class="cover-desc">45 fiches progressives sur toute l'année (T1, T2, T3), 3 examens blancs trimestriels et cahier des corrigés complet.</p>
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
    from maths_sujets_varies import render_maths_fiches
    s_pages, s_ans, pg = render_maths_fiches("3AP", pg)
    pages.extend(s_pages)
    all_answers.extend(s_ans)

    pg_exam = pg
    e_pages, e_ans = build_exams(pg)
    pages.extend(e_pages)
    all_answers.extend(e_ans)
    pg += len(e_pages)

    from banque_sujets import build_maths_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_maths_devoirs("3AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    pg_ans = pg
    a_pages = build_answers_pages(pg, all_answers)
    pages.extend(a_pages)

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (3AP)</h2>
    <p class="toc-intro">Toute ton année de Mathématiques en 3AP (Trimestres 1, 2 et 3) avec examens blancs et corrigés.</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 1 · Nombres jusqu'à 9 999 &amp; Longueurs</span><span>p. 3</span></div>
      <div class="toc-row"><span>10 fiches variées (milliers, +, −, m/km, angle droit, dinars DA)</span><span class="toc-pg">p. 3</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 2 · Jusqu'à 99 999, × posée, Périmètres &amp; Masses</span><span>p. 13</span></div>
      <div class="toc-row"><span>10 fiches variées (tables 6–9, × posée, kg/L, périmètres, symétrie)</span><span class="toc-pg">p. 13</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Trimestre 3 · Division, Heure précise &amp; Proportionnalité</span><span>p. 23</span></div>
      <div class="toc-row"><span>10 fiches variées (partage/division, heure/durées, solides, bilans)</span><span class="toc-pg">p. 23</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Examens Blancs & Corrigés</span><span>p. {pg_exam}</span></div>
      <div class="toc-row"><span>3 Examens blancs trimestriels (T1, T2, T3)</span><span class="toc-pg">p. {pg_exam}</span></div>
      <div class="toc-row"><span>6 Devoirs &amp; Compositions officiels (T1, T2, T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · T1–T3", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 1 (3AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "3AP"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_out = out_dir / "tome1_3ap.html"
    pdf_out = out_dir / "Tome1_3AP_Mathematiques_et_Geometrie.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
