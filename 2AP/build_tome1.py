"""Générateur complet du Tome 1 (2AP) : Mathématiques et écriture (T1 + T2 + T3 + Corrigés)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402

ASSETS = ROOT / "assets" / "illustrations_2AP" / "tome1"
CSS_PATH = ROOT / "generateur" / "styles.css"

DIGIT_GUIDES = [
    ("0", "الرقم ٠", "Pars du haut, descends en formant un bel ovale vers la gauche et referme en haut."),
    ("1", "الرقم ١", "Monte légèrement en biais vers la droite, puis descends tout droit jusqu'à la ligne."),
    ("2", "الرقم ٢", "Fais une belle courbe en haut vers la droite, descends en biais puis trace un trait plat."),
    ("3", "الرقم ٣", "Trace deux petites boucles arrondies vers la droite, l'une au-dessus de l'autre."),
    ("4", "الرقم ٤", "Descends en biais vers la gauche, pars à droite horizontalement, puis coupe par un trait vertical."),
    ("5", "الرقم ٥", "Trace un petit trait vers la gauche, descends droit puis fais un joli ventre arrondi."),
    ("6", "الرقم ٦", "Pars du haut, descends en courbe douce vers la gauche et ferme une petite boucle en bas."),
    ("7", "الرقم ٧", "Trace un trait horizontal vers la droite, puis descends en biais jusqu'à la ligne."),
    ("8", "الرقم ٨", "Fais un S souple puis remonte en croisant pour fermer la boucle du haut."),
    ("9", "الرقم ٩", "Trace d'abord un petit rond en haut à gauche, puis descends tout droit avec une légère courbe."),
]


def img_uri(filename: str) -> str:
    return f"../assets/illustrations_2AP/tome1/{filename}"


def make_page(
    kicker: str,
    trimestre: str,
    body_html: str,
    page_num: int,
    extra_class: str = "",
) -> str:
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


def build_digit_page(digit: str, ar_label: str, guide: str, page_num: int) -> str:
    rows = []
    for r in range(7):
        if r < 2:
            cells = "".join(f'<span class="trace-model"><span class="trace-dot"></span>{digit}</span>' for _ in range(8))
        elif r < 5:
            cells = f'<span class="trace-model">{digit}</span>' + "".join(
                f'<span class="trace-ghost">{digit}</span>' for _ in range(7)
            )
        else:
            cells = f'<span class="trace-model">{digit}</span><span class="trace-ghost">{digit}</span>'
        rows.append(f'<div class="trace-row">{cells}</div>')

    body = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title">Graphisme : le chiffre {digit}</h2>
      <span class="sheet-title-ar ar">{ar_label}</span>
    </div>
    <div class="trace-hero">
      <div class="trace-big-digit">{digit}</div>
      <div>
        <div style="font-weight:800; color:var(--tome-primary); margin-bottom:2px;">Comment bien tracer le {digit} :</div>
        <div style="font-size:9.8pt;">{html.escape(guide)}</div>
      </div>
    </div>
    {''.join(rows)}
    <div class="ex-card" style="margin-top:2mm;">
      <div class="ex-head"><span class="ex-num">★</span><span class="ex-consigne">Défi rapide : entoure tous les chiffres {digit} dans la ligne, puis écris le nombre juste avant et juste après.</span></div>
      <div style="display:flex; justify-content:space-between; align-items:center; font-size:11.5pt; font-weight:800; padding:1mm 2mm;">
        <span>{(int(digit)+2)%10} &nbsp; {digit} &nbsp; {(int(digit)+5)%10} &nbsp; {digit} &nbsp; {(int(digit)+7)%10} &nbsp; {digit} &nbsp; {(int(digit)+1)%10}</span>
        <span>Avant : <span class="blank"></span> &nbsp; <b>{digit}</b> &nbsp; Après : <span class="blank"></span></span>
      </div>
    </div>
    """
    return make_page("GRAPHISME & ÉCRITURE · أَكْتُبُ أَرْقَامِي", "Trimestre 1", body, page_num)


def build_t1_sheets(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """20 fiches Trimestre 1 : nombres 0-69, comparaisons, compléments à 10, additions/soustractions."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []

    specs = [
        ("Les nombres de 0 à 10", "الأَعْدَادُ مِنْ ٠ إِلَى ١٠", "Compte, complète les suites et associe chaque quantité.", [
            ("Complète la file numérique", [("0, 1, 2, __, 4, __, 6", "3, 5"), ("10, 9, __, 7, __, 5", "8, 6"), ("2, 4, __, 8, __", "6, 10"), ("1, 3, 5, __, __", "7, 9")]),
            ("Calcule les additions simples", [("3 + 2 =", "5"), ("4 + 4 =", "8"), ("6 + 3 =", "9"), ("5 + 5 =", "10"), ("7 + 2 =", "9"), ("1 + 8 =", "9")]),
        ]),
        ("Les compléments à 10", "مُكَمِّلَاتُ الْعَشَرَةِ", "Trouve ce qui manque pour arriver à 10 !", [
            ("Complète pour obtenir 10", [("6 + __ = 10", "4"), ("3 + __ = 10", "7"), ("8 + __ = 10", "2"), ("1 + __ = 10", "9"), ("5 + __ = 10", "5"), ("4 + __ = 10", "6")]),
            ("Relie mentalement et écris la réponse", [("10 - 2 =", "8"), ("10 - 7 =", "3"), ("10 - 6 =", "4"), ("10 - 9 =", "1"), ("10 - 5 =", "5"), ("10 - 3 =", "7")]),
        ]),
        ("Les nombres de 11 à 20", "الأَعْدَادُ مِنْ ١١ إِلَى ٢٠", "Une dizaine = 10 unités. Décompose comme dans l'exemple : 14 = 10 + 4.", [
            ("Décompose en dizaine et unités", [("12 = 10 + __", "2"), ("17 = 10 + __", "7"), ("15 = __ + 5", "10"), ("19 = 10 + __", "9"), ("10 + 8 = __", "18"), ("10 + 3 = __", "13")]),
            ("Compare avec < , > ou =", [("14 __ 18", "<"), ("19 __ 16", ">"), ("12 __ 10 + 2", "="), ("15 __ 13", ">"), ("11 __ 20", "<"), ("17 __ 10 + 6", ">")]),
        ]),
        ("Additions jusqu'à 20", "الْجَمْعُ حَتَّى ٢٠", "Utilise les compléments à 10 pour calculer vite !", [
            ("Calcule en ligne", [("10 + 4 =", "14"), ("12 + 5 =", "17"), ("14 + 3 =", "17"), ("11 + 8 =", "19"), ("8 + 5 =", "13"), ("9 + 6 =", "15")]),
            ("Trouve le nombre manquant", [("11 + __ = 15", "4"), ("13 + __ = 19", "6"), ("__ + 4 = 18", "14"), ("9 + __ = 14", "5"), ("7 + __ = 13", "6"), ("15 + __ = 20", "5")]),
        ]),
        ("Soustractions jusqu'à 20", "الطَّرْحُ حَتَّى ٢٠", "Recule sur la bande numérique ou barre les unités.", [
            ("Calcule les différences", [("15 - 3 =", "12"), ("18 - 6 =", "12"), ("14 - 4 =", "10"), ("19 - 7 =", "12"), ("16 - 5 =", "11"), ("20 - 8 =", "12")]),
            ("Complète les égalités", [("17 - __ = 12", "5"), ("15 - __ = 10", "5"), ("19 - __ = 11", "8"), ("14 - __ = 9", "5"), ("13 - __ = 8", "5"), ("20 - __ = 15", "5")]),
        ]),
    ]

    # Générer 20 fiches progressives T1 (en variant les thèmes jusqu'à 69)
    extra_themes = [
        ("Les doubles et les moitiés", "الضِّعْفُ وَالنِّصْفُ", "Le double de 4 est 4 + 4 = 8. La moitié de 8 est 4.", 10),
        ("Les nombres de 20 à 39", "مِنْ ٢٠ إِلَى ٣٩", "Lis et écris : 24 = 2 dizaines et 4 unités.", 20),
        ("Comparer et ranger (0 à 39)", "الْمُقَارَنَةُ وَالتَّرْتِيبُ", "Range du plus petit au plus grand (ordre croissant).", 25),
        ("Les nombres de 40 à 59", "مِنْ ٤٠ إِلَى ٥٩", "Décompose en dizaines et unités : 47 = 40 + 7.", 40),
        ("Les nombres de 60 à 69", "مِنْ ٦٠ إِلَى ٦٩", "Attention : 60 + 5 = 65 (soixante-cinq).", 60),
        ("Écrire les nombres en lettres (0–20)", "كِتَابَةُ الأَعْدَادِ بِالْحُرُوفِ", "Associe l'écriture en chiffres et en lettres.", 10),
        ("Calcul mental rapide T1", "الْحِسَابُ الذِّهْنِيُّ", "Ajoute ou enlève 1, 2 ou 10 à chaque nombre.", 30),
        ("Addition posée sans retenue (1)", "الْجَمْعُ الْعَمُودِيُّ", "Aligne bien les unités sous les unités et les dizaines sous les dizaines !", 22),
        ("Addition posée sans retenue (2)", "الْجَمْعُ الْعَمُودِيُّ", "Calcule d'abord la colonne des unités, puis celle des dizaines.", 34),
        ("Soustraction posée sans retenue", "الطَّرْحُ الْعَمُودِيُّ", "Soustrais toujours le petit chiffre du grand chiffre dans chaque colonne.", 45),
        ("Suites numériques (T1)", "الْمُتَتَالِيَاتُ الْعَدَدِيَّةُ", "Observe la règle (+2, +5 ou +10) et continue la suite.", 15),
        ("Encadrer entre deux dizaines", "الْحَصْرُ بَيْنَ عَشَرَتَيْنِ", "Exemple : 30 < 34 < 40.", 32),
        ("Repérage et déplacements", "التَّمَوْقُعُ فِي الْفَضَاءِ", "Utilise : à gauche, à droite, au-dessus, en dessous.", 12),
        ("Tracés à la règle", "الرَّسْمُ بِالْمِسْطَرَةِ", "Relie les points avec soin en tenant bien ta règle.", 18),
        ("Petits problèmes — Trimestre 1", "مَشَاكِلُ حِسَابِيَّةٌ", "Lis l'énoncé, écris l'opération puis réponds par une phrase.", 24),
    ]

    for idx, (title, ar, tip, exs) in enumerate(specs):
        pg = start_pg + idx
        cards = []
        ans_parts = []
        for e_i, (consigne, items) in enumerate(exs, 1):
            pills = "".join(
                f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>'
                for q, _ in items
            )
            cards.append(f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{e_i}</span><span class="ex-consigne">{html.escape(consigne)}</span></div><div class="grid-2">{pills}</div></div>')
            ans_parts.append(f"Ex.{e_i}: " + ", ".join(a for _, a in items))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Astuce de Yasmine :</b> {html.escape(tip)}</div>
        {''.join(cards)}
        """
        pages.append(make_page("MATHÉMATIQUES · SÉRIE 1 (TRIMESTRE 1)", "Trimestre 1", body, pg))
        answers.append((f"T1 Fiche {idx+1} (p.{pg})", " | ".join(ans_parts)))

    for offset, (title, ar, tip, base) in enumerate(extra_themes):
        idx = len(specs) + offset
        pg = start_pg + idx
        a1, b1 = base + 3, base + 12
        a2, b2 = base + 14, base + 21
        p1_items = [
            (f"{base} + 10 =", str(base + 10)),
            (f"{base + 4} + 5 =", str(base + 9)),
            (f"{base + 8} - 3 =", str(base + 5)),
            (f"{base + 11} + 7 =", str(base + 18)),
            (f"{base + 19} - 6 =", str(base + 13)),
            (f"{base + 2} + 6 =", str(base + 8)),
        ]
        op_items = [
            (a1, 13, "+", a1 + 13),
            (b1, 15, "+", b1 + 15),
            (a2 + 20, 12, "-", a2 + 20 - 12),
            (b2 + 16, 11, "-", b2 + 16 - 11),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1_items)
        ops = "".join(
            f'<div class="op-box"><div>{x}</div><div>{op} {y}</div><div class="op-line">&nbsp;</div></div>'
            for x, y, op, _ in op_items
        )
        pb_ans = base + 7 + 11
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Astuce de Yasmine :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcule en ligne</span></div>
          <div class="grid-3">{pills}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Pose et calcule les opérations</span></div>
          <div class="grid-4">{ops}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Petit problème</span></div>
          <div class="problem-box">Yasmine a {base + 7} billes dans sa trousse. Son frère lui en donne encore 11. Combien de billes a-t-elle maintenant ?
            <div class="work-area">Opération : ...................................... &nbsp;&nbsp; Réponse : Elle a .......... billes.</div>
          </div>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · SÉRIE 1 (TRIMESTRE 1)", "Trimestre 1", body, pg))
        ans_str = "Ex.1: " + ", ".join(a for _, a in p1_items) + " | Ex.2: " + ", ".join(str(r) for _, _, _, r in op_items) + f" | Ex.3: {pb_ans} billes"
        answers.append((f"T1 Fiche {idx+1} (p.{pg})", ans_str))

    return pages, answers


def build_t2_sheets(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """20 fiches Trimestre 2 : nombres jusqu'à 99/100+, retenue, mesures (cm, DA), géométrie."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    themes = [
        ("Les nombres de 70 à 79", "مِنْ ٧٠ إِلَى ٧٩", "70 + 6 = 76 (soixante-seize).", 70),
        ("Les nombres de 80 à 89", "مِنْ ٨٠ إِلَى ٨٩", "80 = 4 fois 20 (quatre-vingts).", 80),
        ("Les nombres de 90 à 99", "مِنْ ٩٠ إِلَى ٩٩", "90 + 5 = 95 (quatre-vingt-quinze).", 90),
        ("Le passage à 100 (la centaine)", "الْمِئَةُ (١٠٠)", "99 + 1 = 100. 10 dizaines font 1 centaine !", 90),
        ("Dizaines et unités jusqu'à 99", "الْعَشَرَاتُ وَالْوَحَدَاتُ", "Dans 84, il y a 8 dizaines et 4 unités.", 54),
        ("Comparer et ranger jusqu'à 99", "الْمُقَارَنَةُ حَتَّى ٩٩", "Compare d'abord les dizaines, puis les unités.", 62),
        ("Addition posée avec retenue (1)", "الْجَمْعُ بِالِاحْتِفَاظِ", "Si la somme des unités ≥ 10, écris l'unité et retiens 1 dizaine !", 28),
        ("Addition posée avec retenue (2)", "الْجَمْعُ بِالِاحْتِفَاظِ", "N'oublie jamais d'ajouter la retenue dans la colonne des dizaines.", 37),
        ("Addition posée avec retenue (3)", "الْجَمْعُ بِالِاحْتِفَاظِ", "Vérifie ton résultat en estimant l'ordre de grandeur.", 46),
        ("Soustraction posée (avec échange)", "الطَّرْحُ بِالِاسْتِعَارَةِ", "Si tu ne peux pas enlever les unités, emprunte 1 dizaine = 10 unités.", 53),
        ("Soustraction posée (entraînement)", "تَدْرِيبٌ عَلَى الطَّرْحِ", "Vérifie ta soustraction en faisant l'addition inverse !", 61),
        ("Les doubles de 10 à 50", "أَضْعَافُ الأَعْدَادِ", "Double de 25 = 25 + 25 = 50.", 25),
        ("La monnaie algérienne (Dinars)", "الْعُمْلَةُ الْجَزَائِرِيَّةُ (دج)", "Compte les pièces : 10 DA, 20 DA, 50 DA, 100 DA.", 50),
        ("Rendre la monnaie (en DA)", "إِرْجَاعُ الصَّرْفِ", "Un cahier coûte 65 DA. Tu donnes 100 DA : on te rend 35 DA.", 65),
        ("Mesurer des longueurs (en cm)", "قِيَاسُ الأَطْوَالِ (سم)", "Place toujours le 0 de la règle au tout début du segment.", 18),
        ("Comparer des masses (g et kg)", "مُقَارَنَةُ الْكُتَلِ", "1 kilogramme (kg) = 1 000 grammes (g).", 35),
        ("Figures : carré et rectangle", "الْمُرَبَّعُ وَالْمُسْتَطِيلُ", "Le carré a 4 côtés égaux ; le rectangle a 4 angles droits.", 42),
        ("Figures : le triangle", "الْمُثَلَّثُ", "Un triangle a 3 côtés et 3 sommets.", 33),
        ("Symétrie et quadrillage", "التَّنَاظُرُ وَالشَّبَكَةُ", "Compte les carreaux de chaque côté de l'axe.", 48),
        ("Problèmes — Trimestre 2", "مَشَاكِلُ الْفَصْلِ الثَّانِي", "Souligne les nombres utiles dans la question avant de calculer.", 56),
    ]

    for idx, (title, ar, tip, base) in enumerate(themes):
        pg = start_pg + idx
        p1_items = [
            (f"{base} + 9 =", str(base + 9)),
            (f"{base + 7} + 8 =", str(base + 15)),
            (f"{base + 15} - 7 =", str(base + 8)),
            (f"100 - {min(base, 90)} =", str(100 - min(base, 90))),
            (f"{base + 3} + 19 =", str(base + 22)),
            (f"{base + 20} - 11 =", str(base + 9)),
        ]
        a1, b1 = (base % 40) + 27, (base % 30) + 18
        a2, b2 = (base % 35) + 48, (base % 25) + 29
        op_items = [
            (a1, b1, "+", a1 + b1),
            (a2, b2, "+", a2 + b2),
            (a1 + 35, 19, "-", a1 + 35 - 19),
            (a2 + 24, 17, "-", a2 + 24 - 17),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1_items)
        ops = "".join(f'<div class="op-box"><div>{x}</div><div>{op} {y}</div><div class="op-line">&nbsp;</div></div>' for x, y, op, _ in op_items)
        pb_ans = (base % 50) + 25 + 18
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Astuce de Yasmine :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcul réfléchi</span></div>
          <div class="grid-3">{pills}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Pose et calcule</span></div>
          <div class="grid-4">{ops}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Situation problème</span></div>
          <div class="problem-box">À la librairie d'Alger, Yasmine achète un cahier à {(base % 50) + 25} DA et un stylo à 18 DA. Combien paie-t-elle en tout ?
            <div class="work-area">Opération : ...................................... &nbsp;&nbsp; Réponse : Elle paie .......... DA.</div>
          </div>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · SÉRIE 2 (TRIMESTRE 2)", "Trimestre 2", body, pg))
        ans_str = "Ex.1: " + ", ".join(a for _, a in p1_items) + " | Ex.2: " + ", ".join(str(r) for _, _, _, r in op_items) + f" | Ex.3: {pb_ans} DA"
        answers.append((f"T2 Fiche {idx+1} (p.{pg})", ans_str))

    return pages, answers


def build_t3_sheets(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """20 fiches Trimestre 3 : nombres jusqu'à 999, multiplication (2, 5, 10), heure, problèmes."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    themes = [
        ("Les centaines : 100 à 500", "الْمِئَاتُ مِنْ ١٠٠ إِلَى ٥٠٠", "2 centaines + 4 dizaines + 3 unités = 243.", 210),
        ("Les nombres jusqu'à 999", "الأَعْدَادُ حَتَّى ٩٩٩", "Lis d'abord les centaines, puis les dizaines et unités : 648.", 420),
        ("Décomposer un nombre à 3 chiffres", "تَفْكِيكُ الْعَدَدِ", "537 = 500 + 30 + 7.", 350),
        ("Comparer et ranger jusqu'à 999", "مُقَارَنَةُ الأَعْدَادِ", "Compare d'abord le chiffre des centaines !", 510),
        ("Addition à 3 chiffres sans retenue", "جَمْعُ ٣ أَرْقَامٍ", "Aligne centaines, dizaines et unités bien en colonne.", 230),
        ("Addition à 3 chiffres avec retenue", "الْجَمْعُ بِالِاحْتِفَاظِ", "10 dizaines = 1 centaine que tu retiens dans la colonne des centaines.", 345),
        ("Soustraction à 3 chiffres", "طَرْحُ ٣ أَرْقَامٍ", "Vérifie toujours ton résultat par l'addition !", 460),
        ("De l'addition à la multiplication", "مِنَ الْجَمْعِ إِلَى الضَّرْبِ", "4 + 4 + 4 = 3 × 4 = 12.", 120),
        ("La table de 2 (les doubles)", "جَدْوَلُ الضَّرْبِ فِي ٢", "Multiplier par 2, c'est prendre le double !", 200),
        ("La table de 5", "جَدْوَلُ الضَّرْبِ فِي ٥", "Tous les résultats finissent par 0 ou 5 !", 250),
        ("La table de 10", "جَدْوَلُ الضَّرْبِ فِي ١٠", "Pour multiplier par 10, on ajoute un 0 à droite du nombre.", 300),
        ("Révision tables 2, 5 et 10", "مُرَاجَعَةُ الْجَدَاوِلِ", "Entraîne-toi à répondre en moins de 3 secondes.", 180),
        ("Lire l'heure (heure pile et demie)", "قِرَاءَةُ السَّاعَةِ", "La petite aiguille indique les heures, la grande indique les minutes.", 150),
        ("Le calendrier et les durées", "التَّقْوِيمُ وَالْمُدَدُ", "1 semaine = 7 jours ; 1 heure = 60 minutes.", 240),
        ("Les solides (cube, pavé, boule)", "الْمُجَسَّمَاتُ", "Un cube a 6 faces carrées et 8 sommets.", 310),
        ("Partager en parts égales", "التَّقْسِيمُ بِالتَّسَاوِي", "Partager 12 bonbons entre 2 enfants : chacun en reçoit 6.", 140),
        ("Calcul mental jusqu'à 999", "الْحِسَابُ الذِّهْنِيُّ", "Ajoute 100 ou enlève 100 en changeant seulement le chiffre des centaines.", 520),
        ("Problèmes de multiplication", "مَشَاكِلُ الضَّرْبِ", "Quand on répète plusieurs fois la même quantité, on multiplie !", 220),
        ("Problèmes à 2 étapes", "مَشَاكِلُ بِخُطْوَتَيْنِ", "Calcule d'abord le total, puis ce qui reste.", 360),
        ("Grand bilan annuel 2AP", "الْحَصِيلَةُ السَّنَوِيَّةُ", "Bravo Yasmine ! Vérifie toutes tes compétences de 2AP.", 480),
    ]

    for idx, (title, ar, tip, base) in enumerate(themes):
        pg = start_pg + idx
        p1_items = [
            (f"{base} + 100 =", str(base + 100)),
            (f"{base + 45} - 20 =", str(base + 25)),
            (f"2 × {(idx % 8) + 2} =", str(2 * ((idx % 8) + 2))),
            (f"5 × {(idx % 7) + 2} =", str(5 * ((idx % 7) + 2))),
            (f"10 × {(idx % 9) + 1} =", str(10 * ((idx % 9) + 1))),
            (f"{base + 9} + 11 =", str(base + 20)),
        ]
        op_items = [
            (base + 124, 138, "+", base + 124 + 138),
            (base + 217, 146, "+", base + 217 + 146),
            (base + 340, 125, "-", base + 340 - 125),
            (base + 285, 139, "-", base + 285 - 139),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1_items)
        ops = "".join(f'<div class="op-box"><div>{x}</div><div>{op} {y}</div><div class="op-line">&nbsp;</div></div>' for x, y, op, _ in op_items)
        nb_boites = (idx % 5) + 3
        pb_ans = nb_boites * 5
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Astuce de Yasmine :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcul mental et tables (2, 5, 10)</span></div>
          <div class="grid-3">{pills}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Pose et calcule jusqu'à 999</span></div>
          <div class="grid-4">{ops}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Problème</span></div>
          <div class="problem-box">Yasmine prépare {nb_boites} paquets de 5 dattes chacun pour le goûter. Combien de dattes a-t-elle préparées en tout ?
            <div class="work-area">Opération : ...... × ...... = ...... &nbsp;&nbsp; Réponse : Elle a préparé .......... dattes.</div>
          </div>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · SÉRIE 3 (TRIMESTRE 3)", "Trimestre 3", body, pg))
        ans_str = "Ex.1: " + ", ".join(a for _, a in p1_items) + " | Ex.2: " + ", ".join(str(r) for _, _, _, r in op_items) + f" | Ex.3: {pb_ans} dattes"
        answers.append((f"T3 Fiche {idx+1} (p.{pg})", ans_str))

    return pages, answers


def build_exams(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """3 Examens blancs (T1, T2, T3) de 2 pages chacun."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    exam_defs = [
        ("Examen Blanc — Trimestre 1", "امْتِحَانُ الْفَصْلِ الأَوَّلِ", "Trimestre 1", [
            ("Complète : 14 + 5 = __ ; 19 - 7 = __ ; 36 + 22 = __ ; 58 - 14 = __", "19 ; 12 ; 58 ; 44"),
            ("Compare avec <, > ou = : 47 __ 52 ; 63 __ 36 ; 20 + 8 __ 28", "< ; > ; ="),
            ("Pose et calcule : 24 + 35 = __ ; 67 - 24 = __", "59 ; 43"),
            ("Problème : Sami a 25 billes. Yasmine lui donne 14 billes. Combien en a-t-il ?", "39 billes"),
        ]),
        ("Examen Blanc — Trimestre 2", "امْتِحَانُ الْفَصْلِ الثَّانِي", "Trimestre 2", [
            ("Écris en chiffres : quatre-vingt-six = __ ; soixante-quinze = __ ; cent = __", "86 ; 75 ; 100"),
            ("Calcule avec retenue : 48 + 27 = __ ; 65 + 29 = __ ; 82 - 36 = __", "75 ; 94 ; 46"),
            ("Monnaie : Tu achètes un livre à 75 DA et tu donnes 100 DA. Combien te rend-on ?", "25 DA"),
            ("Problème : Un fleuriste prépare 28 roses rouges et 34 roses blanches. Total ?", "62 roses"),
        ]),
        ("Examen Blanc — Trimestre 3 (Synthèse 2AP)", "الِامْتِحَانُ السَّنَوِيُّ الشَّامِلُ", "Trimestre 3", [
            ("Décompose : 472 = __ + __ + __ ; 805 = __ + __", "400+70+2 ; 800+5"),
            ("Calcule : 346 + 228 = __ ; 654 - 219 = __", "574 ; 435"),
            ("Tables : 2 × 7 = __ ; 5 × 6 = __ ; 10 × 9 = __", "14 ; 30 ; 90"),
            ("Problème : Yasmine achète 4 boîtes de 5 crayons. Elle donne 3 crayons à son ami. Combien lui en reste-t-il ?", "4×5=20 ; 20-3=17 crayons"),
        ]),
    ]

    for i, (title, ar, trim, qs) in enumerate(exam_defs):
        pg1 = start_pg + i * 2
        pg2 = pg1 + 1
        blocks1 = "".join(
            f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{j}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area">Ta réponse :</div></div>'
            for j, (q, _) in enumerate(qs[:2], 1)
        )
        blocks2 = "".join(
            f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{j}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:28mm;">Opérations et phrase réponse :</div></div>'
            for j, (q, _) in enumerate(qs[2:], 3)
        )
        body1 = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} (1/2)</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Note : .... / 20</b> — Prends ton temps, relis chaque consigne et vérifie tes calculs.</div>
        {blocks1}
        """
        body2 = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} (2/2)</h2><span class="sheet-title-ar ar">{ar}</span></div>
        {blocks2}
        <div class="ex-card" style="background:#fffdf2; border-color:#f4cb7a;">
          <b>Auto-évaluation :</b> &nbsp; ☐ Très facile &nbsp;&nbsp; ☐ J'ai un peu hésité &nbsp;&nbsp; ☐ À revoir avec maman/papa
        </div>
        """
        pages.append(make_page("EXAMENS BLANCS · 2AP", trim, body1, pg1))
        pages.append(make_page("EXAMENS BLANCS · 2AP", trim, body2, pg2))
        answers.append((f"{title} (p.{pg1}–{pg2})", " | ".join(f"Q{k}: {a}" for k, (_, a) in enumerate(qs, 1))))

    return pages, answers


def build_notebook_pages(start_pg: int) -> list[str]:
    """4 pages d'atelier de dictée de nombres et cahier ligné."""
    pages = []
    for k in range(4):
        pg = start_pg + k
        lines = "".join('<div class="trace-row"></div>' for _ in range(11))
        title = "Atelier : dictée de nombres et écriture" if k < 2 else "Mon cahier d'entraînement libre"
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">كُرَّاسُ التَّدْرِيبِ</span></div>
        <div class="tip-box">Écris proprement les nombres dictés ou entraîne-toi à poser tes opérations sur les lignes.</div>
        {lines}
        """
        pages.append(make_page("ATELIER & CAHIER LIGNÉ", "Révision", body, pg))
    return pages


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    """Regroupe tous les corrigés par blocs de 14 cartes par page."""
    pages = []
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(
            f'<div class="ans-card"><strong>{html.escape(label)}</strong><br/>{html.escape(val)}</div>'
            for label, val in chunk
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i // chunk_size) + 1})</h2><span class="sheet-title-ar ar">دَفْتَرُ التَّصْحِيحِ</span></div>
        <div class="tip-box">Utilise ces réponses avec tes parents pour vérifier ton travail et comprendre tes erreurs.</div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · PARENTS & ÉLÈVE", "Corrigés", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    # Page 1 : Couverture
    cover = f"""
    <section class="page cover-page">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 1 · 2AP · ÉDITION COMPLÈTE T1–T3</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques et Écriture (0 à 999)</h2>
        <div class="cover-badges">
          <span class="badge">Programme Algérien 2AP</span>
          <span class="badge">Trimestres 1, 2 & 3</span>
          <span class="badge badge-accent">Corrigés inclus</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome1.jpg')}" alt="Yasmine étudiant les mathématiques" />
        </div>
        <p class="cover-desc">Graphisme complet des chiffres 0 à 9, 60 fiches progressives sur toute l'année, 3 examens blancs trimestriels, cahier ligné et corrigés complets.</p>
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

    # Réserver la page 2 pour le Sommaire (remplie à la fin avec les numéros exacts)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    # Section T1 + Graphisme 0-9 (p.3..13)
    pg = 3
    t1_open = f"""
    <section class="page section-page">
      <div class="page-header">
        <span class="page-kicker">OUVERTURE · TRIMESTRE 1</span>
        <span class="page-trimestre-pill">Trimestre 1</span>
      </div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 1</span>
        <h2 class="section-title">Premiers pas & Nombres de 0 à 69</h2>
        <div class="section-ar ar">الْفَصْلُ الأَوَّلُ : الأَرْقَامُ وَالأَعْدَادُ</div>
        <div class="section-img-box"><img src="{img_uri('t1_ouverture.jpg')}" alt="Yasmine au Trimestre 1" /></div>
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
    pages.append(t1_open)
    pg_t1_start = pg
    pg += 1

    pg_graph_start = pg
    for digit, ar_lbl, guide in DIGIT_GUIDES:
        pages.append(build_digit_page(digit, ar_lbl, guide, pg))
        pg += 1

    pg_s1_start = pg
    s1_pages, s1_ans = build_t1_sheets(pg)
    pages.extend(s1_pages)
    all_answers.extend(s1_ans)
    pg += len(s1_pages)

    # Ouverture T2
    pg_t2_start = pg
    t2_open = f"""
    <section class="page section-page">
      <div class="page-header">
        <span class="page-kicker">OUVERTURE · TRIMESTRE 2</span>
        <span class="page-trimestre-pill">Trimestre 2</span>
      </div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 2</span>
        <h2 class="section-title">Dizaines, Retenues & Géométrie</h2>
        <div class="section-ar ar">الْفَصْلُ الثَّانِي : الْعَمَلِيَّاتُ وَالْهَنْدَسَةُ</div>
        <div class="section-img-box"><img src="{img_uri('t2_ouverture.jpg')}" alt="Yasmine au Trimestre 2" /></div>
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
    pages.append(t2_open)
    pg += 1

    s2_pages, s2_ans = build_t2_sheets(pg)
    pages.extend(s2_pages)
    all_answers.extend(s2_ans)
    pg += len(s2_pages)

    # Ouverture T3
    pg_t3_start = pg
    t3_open = f"""
    <section class="page section-page">
      <div class="page-header">
        <span class="page-kicker">OUVERTURE · TRIMESTRE 3</span>
        <span class="page-trimestre-pill">Trimestre 3</span>
      </div>
      <div class="section-hero">
        <span class="section-tag">Trimestre 3</span>
        <h2 class="section-title">Jusqu'à 999, Multiplication & Heure</h2>
        <div class="section-ar ar">الْفَصْلُ الثَّالِثُ : الْمِئَاتُ وَالضَّرْبُ</div>
        <div class="section-img-box"><img src="{img_uri('t3_ouverture.jpg')}" alt="Yasmine au Trimestre 3" /></div>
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
    pages.append(t3_open)
    pg += 1

    s3_pages, s3_ans = build_t3_sheets(pg)
    pages.extend(s3_pages)
    all_answers.extend(s3_ans)
    pg += len(s3_pages)

    # Examens blancs
    pg_exam_start = pg
    exam_pages, exam_ans = build_exams(pg)
    pages.extend(exam_pages)
    all_answers.extend(exam_ans)
    pg += len(exam_pages)

    # Atelier & Cahier ligné
    pg_note_start = pg
    note_pages = build_notebook_pages(pg)
    pages.extend(note_pages)
    pg += len(note_pages)

    # Corrigés
    pg_ans_start = pg
    ans_pages = build_answers_pages(pg, all_answers)
    pages.extend(ans_pages)
    pg += len(ans_pages)

    # Sommaire exact (page 2)
    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (2AP)</h2>
    <p class="toc-intro">Toute ton année de Mathématiques et d'Écriture, du 1er au 3e trimestre, avec les corrigés à la fin.</p>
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
      <div class="toc-group-title"><span>Évaluation, Entraînement & Corrigés</span><span>p. {pg_exam_start}</span></div>
      <div class="toc-row"><span>3 Examens blancs trimestriels (T1, T2, T3)</span><span class="toc-pg">p. {pg_exam_start}</span></div>
      <div class="toc-row"><span>Atelier de dictée de nombres et cahier ligné</span><span class="toc-pg">p. {pg_note_start}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans_start}</span></div>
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
