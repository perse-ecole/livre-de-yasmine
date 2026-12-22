"""Générateur complet du Tome 5 (5AP) : Sciences 5AP, Prépa CEM, Lexique trilingue, Jeux, Sudokus, Sujets تقييم المكتسبات & Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome5">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 5AP · Tome 5</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def rtl_span(text: str) -> str:
    return f'<span dir="rtl" style="unicode-bidi:isolate; font-weight:700;">{html.escape(text)}</span>'


def word_grid_html(rows: list[str]) -> str:
    trs = []
    for r in rows:
        tds = "".join(f"<td>{html.escape(ch)}</td>" for ch in r)
        trs.append(f"<tr>{tds}</tr>")
    return f'<table class="word-grid">{"".join(trs)}</table>'


def sudoku_html(grid: list[list[int]]) -> str:
    trs = []
    for r_idx, row in enumerate(grid):
        tds = []
        for c_idx, val in enumerate(row):
            style_parts = []
            if r_idx in (1, 3):
                style_parts.append("border-bottom:2.5px solid #000000;")
            if c_idx == 2:
                style_parts.append("border-right:2.5px solid #000000;")
            style = "".join(style_parts)
            cell = str(val) if val > 0 else "&nbsp;"
            color = "#000000" if val > 0 else "transparent"
            tds.append(f'<td style="{style} color:{color};">{cell}</td>')
        trs.append(f"<tr>{''.join(tds)}</tr>")
    return f'<table class="sudoku-grid">{"".join(trs)}</table>'


def lex_box(title: str, pairs: list[tuple[str, str, str]]) -> str:
    items = "".join(
        f'<div class="lex-item"><strong>{html.escape(fr)}</strong> · {rtl_span(ar)}<br/><span style="color:#444;">🇬🇧 {html.escape(en)}</span></div>'
        for fr, ar, en in pairs
    )
    return f"""
    <div class="lexicon-box">
      <div class="lexicon-title">{html.escape(title)}</div>
      <div class="lexicon-grid">{items}</div>
    </div>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Sciences 5AP, Prépa CEM &amp; تقييم المكتسبات</p>
        <div class="cover-pills"><span class="cover-pill">Sciences 5AP (الجيل الثاني)</span><span class="cover-pill">Entrée au CEM</span><span class="cover-pill">T1–T3 + Corrigés</span></div>
      </div>
      <div class="cover-art-wrap">
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome5.jpg" alt="Couverture 5AP Tome 5" /></div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">9 leçons de sciences 5AP, 4 fiches d'exercices CEM, 4 lexiques trilingues, jeux logiques, 4 Sudokus experts, 4 sujets blancs تقييم المكتسبات, diplôme et corrigés.</p>
        <p class="cover-footer-line">La Collection de Yasmine · Programme officiel algérien (5AP) · Tome 5</p>
      </div>
    </section>
    """

    sections: list[tuple[str, str, str, list[tuple[str, str]]]] = []

    # --- 9 LEÇONS SCIENCES 5AP & PRÉPA CEM ---
    lessons = [
        (
            "SCIENCES 5AP · BIOLOGIE", "Trimestre 1",
            "1. Digestion & Nutrition Équilibrée",
            "الهضم والتغذية المتوازنة",
            "Les aliments suivent le tube digestif : bouche → œsophage → estomac → intestin grêle (où les nutriments passent dans le sang). Une alimentation variée prévient les carences.",
            [
                ("1. Où les nutriments passent-ils dans le sang ?", "Dans l'intestin grêle"),
                ("2. Cite les 3 grandes familles d'aliments (bâtisseurs, énergétiques, protecteurs) :", "Protéines (bâtisseurs), glucides/lipides (énergétiques), vitamines/fibres (protecteurs)"),
                ("3. Pourquoi bien mâcher les aliments dans la bouche ?", "Pour faciliter le travail de l'estomac"),
            ],
            [("Digestion", "هَضْمٌ", "Digestion"), ("Nutriment", "مُغَذٍّ", "Nutrient"), ("Équilibre", "تَوَازُنٌ", "Balance")],
        ),
        (
            "SCIENCES 5AP · BIOLOGIE", "Trimestre 1",
            "2. Système Nerveux, Sens & Sommeil",
            "الجهاز العصبي والحواس",
            "Le cerveau reçoit les messages des 5 organes des sens via les nerfs et commande les mouvements. Un enfant de 10 ans a besoin de 9 à 10 heures de sommeil pour mémoriser ses leçons.",
            [
                ("1. Quel organe commande les mouvements volontaires et la réflexion ?", "Le cerveau"),
                ("2. Relie chaque sens à son organe (vue / ouïe / toucher) :", "Vue → œil | Ouïe → oreille | Toucher → peau"),
                ("3. Pourquoi le sommeil est-il indispensable avant une évaluation ?", "Il repose le cerveau et consolide la mémoire"),
            ],
            [("Cerveau", "دِمَاغٌ", "Brain"), ("Nerf", "عَصَبٌ", "Nerve"), ("Sommeil", "نَوْمٌ", "Sleep")],
        ),
        (
            "SCIENCES 5AP · PHYSIQUE", "Trimestre 1",
            "3. L'Air, l'Atmosphère & la Combustion",
            "الهواء والاحتراق",
            "L'air est un mélange de gaz : ~78 % d'azote, ~21 % d'oxygène et ~1 % d'autres gaz. Sans oxygène, une bougie s'éteint : l'oxygène est indispensable à la combustion.",
            [
                ("1. Quel gaz représente environ 21 % de l'air ?", "L'oxygène (O2)"),
                ("2. Que se passe-t-il si on recouvre une bougie allumée avec un bocal ?", "Elle s'éteint quand l'oxygène est consommé"),
                ("3. Cite un danger des chauffages mal entretenus en hiver :", "L'intoxication au monoxyde de carbone (CO)"),
            ],
            [("Air", "هَوَاءٌ", "Air"), ("Oxygène", "أُكْسِجِين", "Oxygen"), ("Combustion", "اِحْتِرَاقٌ", "Combustion")],
        ),
        (
            "SCIENCES 5AP · CHIMIE", "Trimestre 2",
            "4. Mélanges, Solutions & Séparation",
            "المخاليط والمحاليل",
            "Un mélange homogène (eau + sel) ne laisse pas voir ses constituants. Un mélange hétérogène (eau + sable) peut être séparé par décantation ou filtration.",
            [
                ("1. L'eau + le sucre bien mélangés forment-ils un mélange homogène ou hétérogène ?", "Homogène"),
                ("2. Quelle technique utilise un papier filtre pour retenir le sable ?", "La filtration"),
                ("3. Comment récupérer le sel dissous dans l'eau de mer ?", "Par évaporation de l'eau"),
            ],
            [("Mélange", "مَخْلُوطٌ", "Mixture"), ("Filtration", "تَرْشِيحٌ", "Filtration"), ("Dissolution", "ذَوَبَانٌ", "Dissolution")],
        ),
        (
            "SCIENCES 5AP · OPTIQUE", "Trimestre 2",
            "5. Lumière, Ombres & Éclipses",
            "الضوء والظلال والكسوف",
            "La lumière se propage en ligne droite. Lorsqu'un objet opaque bloque la lumière, il forme une ombre. La Lune entre Terre et Soleil crée une éclipse solaire.",
            [
                ("1. Comment se propage la lumière dans un milieu transparent ?", "En ligne droite"),
                ("2. Quelle est la différence entre un objet transparent et un objet opaque ?", "Le transparent laisse passer la lumière, l'opaque la bloque"),
                ("3. Quel astre se place entre la Terre et le Soleil lors d'une éclipse de Soleil ?", "La Lune"),
            ],
            [("Lumière", "ضَوْءٌ", "Light"), ("Ombre", "ظِلٌّ", "Shadow"), ("Éclipse", "كُسُوفٌ", "Eclipse")],
        ),
        (
            "SCIENCES 5AP · ÉCOLOGIE", "Trimestre 2",
            "6. Biodiversité & Parcs Nationaux d'Algérie",
            "التنوع البيولوجي بالجزائر",
            "L'Algérie protège sa faune et sa flore dans des parcs nationaux : El Kala, Djurdjura, Chréa, Tassili n'Ajjer et Ahaggar. Préserver la biodiversité assure l'équilibre des écosystèmes.",
            [
                ("1. Cite deux parcs nationaux algériens :", "El Kala, Djurdjura, Tassili n'Ajjer, Chréa, Ahaggar"),
                ("2. Qu'est-ce que la biodiversité ?", "La diversité des espèces vivantes (animaux, plantes) dans un milieu"),
                ("3. Pourquoi protéger les espèces menacées comme la gazelle de l'Atlas ?", "Pour éviter leur extinction et préserver l'équilibre naturel"),
            ],
            [("Biodiversité", "تَنَوُّعٌ بِيُولُوجِيٌّ", "Biodiversity"), ("Parc", "حَظِيرَةٌ وَطَنِيَّةٌ", "National park"), ("Espèce", "نَوْعٌ", "Species")],
        ),
        (
            "SCIENCES 5AP · SÉCURITÉ", "Trimestre 3",
            "7. Électricité Domestique & Sécurité",
            "الأمن الكهربائي",
            "Le courant du secteur (220 V) est dangereux. Un disjoncteur protège la maison contre les courts-circuits et les surcharges. Ne jamais utiliser d'appareil électrique près de l'eau.",
            [
                ("1. Quel appareil coupe automatiquement le courant en cas de court-circuit ?", "Le disjoncteur (ou fusible)"),
                ("2. Quelle est la tension du courant domestique en Algérie ?", "220 Volts"),
                ("3. Comment économiser l'électricité à la maison ?", "Éteindre les lumières inutiles, utiliser des ampoules LED"),
            ],
            [("Disjoncteur", "قَاطِعٌ آلِيٌّ", "Breaker"), ("Sécurité", "أَمْنٌ", "Safety"), ("Économie", "اِقْتِصَادٌ", "Saving")],
        ),
        (
            "SCIENCES 5AP · PRÉVENTION", "Trimestre 3",
            "8. Catastrophes Naturelles & Prévention",
            "الكوارث الطبيعية والوقاية",
            "Face aux séismes et aux inondations, la prévention sauve des vies : ne pas construire dans les oueds, connaître les gestes qui protègent (s'abriter sous une table solide, couper le gaz).",
            [
                ("1. Cite deux risques naturels étudiés en 5AP :", "Séisme et inondation"),
                ("2. Quel est le premier réflexe lors d'un séisme à l'intérieur ?", "S'abriter sous une table solide ou près d'un mur porteur, loin des vitres"),
                ("3. Pourquoi ne faut-il pas utiliser l'ascenseur après un séisme ?", "Risque de coupure de courant ou de blocage"),
            ],
            [("Séisme", "زِلْزَالٌ", "Earthquake"), ("Inondation", "فَيَضَانٌ", "Flood"), ("Prévention", "وِقَايَةٌ", "Prevention")],
        ),
        (
            "MÉTHODOLOGIE · PRÉPA CEM", "Trimestre 3",
            "9. Méthode CEM : Graphique & Hypothèse",
            "منهجية التعليم المتوسط",
            "Au CEM, on observe un fait, on pose une question, on formule une hypothèse puis on vérifie par une expérience ou un graphique avant de conclure.",
            [
                ("1. Remets dans l'ordre la démarche scientifique : Conclusion · Observation · Hypothèse · Expérience :", "Observation → Hypothèse → Expérience → Conclusion"),
                ("2. Sur un graphique température/temps, la courbe monte de 20 °C à 100 °C. Que fait l'eau ?", "Elle chauffe jusqu'à l'ébullition"),
                ("3. Qu'est-ce qu'une hypothèse ?", "Une explication provisoire à vérifier par l'expérience"),
            ],
            [("Hypothèse", "فَرَضِيَّةٌ", "Hypothesis"), ("Expérience", "تَجْرِبَةٌ", "Experiment"), ("Graphique", "مُنْحَنًى بَيَانِيٌّ", "Graph")],
        ),
    ]

    for kicker, pill, title, ar_title, summary, qs, lex in lessons:
        q_html = "".join(
            f'<div style="margin-bottom:2.5mm; color:#000000;"><strong>{html.escape(q)}</strong>'
            f'<div class="work-area" style="min-height:8mm; border-color:#000000; margin-top:1mm;"></div></div>'
            for q, _ in qs
        )
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        <div class="tip-box"><strong>À retenir (5AP) :</strong> {html.escape(summary)}</div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Questions de compréhension &amp; Prépa CEM</span><span class="ex-pts">3 pts</span></div>
          {q_html}
        </div>
        {lex_box("Lexique Trilingue (FR · AR · EN)", lex)}
        """
        sections.append((kicker, pill, body, qs))

    # --- 4 FICHES D'EXERCICES SCIENCES 5AP ---
    fiches = [
        (
            "EXERCICES SCIENCES 5AP · N° 1", "Trimestre 1",
            "Fiche 1 : Nutrition & Efforts physiques",
            "التغذية والمجهود العضلي",
            "Un élève saute le petit-déjeuner avant le cours de sport. Il se sent fatigué à 10 h.",
            [
                ("1. Explique pourquoi son corps manque d'énergie :", "Il n'a pas reçu assez de glucides au petit-déjeuner."),
                ("2. Compose un petit-déjeuner sain et équilibré pour un élève de 5AP :", "Lait/yaourt + pain complet + fruit frais + eau."),
                ("3. Quel organe consomme le plus de dioxygène pendant la course ?", "Les muscles (et le cœur travaille plus vite)."),
            ],
        ),
        (
            "EXERCICES SCIENCES 5AP · N° 2", "Trimestre 2",
            "Fiche 2 : Séparer un mélange complexe",
            "فصل مكونات خليط",
            "Défi TP : Tu as un mélange d'eau, de sable et de sel. Tu veux obtenir de l'eau claire puis du sel sec.",
            [
                ("1. Quelle étape réalise-t-on en premier pour enlever le sable ?", "La décantation puis la filtration."),
                ("2. L'eau filtrée a-t-elle encore un goût salé ? Pourquoi ?", "Oui, car le sel est dissous (mélange homogène) et traverse le filtre."),
                ("3. Comment récupérer les cristaux de sel à la fin ?", "Par évaporation de l'eau salée."),
            ],
        ),
        (
            "EXERCICES SCIENCES 5AP · N° 3", "Trimestre 2",
            "Fiche 3 : Ombres, Saisons & Éclipses",
            "الظلال والكسوف والخسوف",
            "Expérience : On éclaire une balle de tennis avec une lampe torche dans une pièce sombre.",
            [
                ("1. Quand l'ombre de la balle grandit-elle : quand on la rapproche ou l'éloigne de la lampe ?", "Quand on la rapproche de la lampe."),
                ("2. Quelle est la position Terre-Lune-Soleil lors d'une éclipse de Lune ?", "Soleil — Terre — Lune (la Terre projette son ombre sur la Lune)."),
                ("3. Pourquoi ne faut-il jamais regarder une éclipse solaire directement sans lunettes spéciales ?", "Danger grave pour la rétine de l'œil."),
            ],
        ),
        (
            "EXERCICES SCIENCES 5AP · N° 4", "Trimestre 3",
            "Fiche 4 : Prévention & Écocitoyenneté 5AP",
            "الوقاية والمواطنة البيئية",
            "Situation : Une classe de 5AP prépare une campagne de sensibilisation sur la sécurité domestique et le climat.",
            [
                ("1. Pourquoi aérer la chambre 10 minutes chaque matin même en hiver ?", "Pour renouveler l'oxygène et évacuer le CO2 et l'humidité."),
                ("2. Que faire en cas d'odeur de gaz à la maison ?", "Ne pas allumer de lumière/flamme, fermer le robinet de gaz, ouvrir les fenêtres et sortir."),
                ("3. Cite 2 avantages du tri des déchets (papier, plastique, verre) :", "Économie de matières premières et réduction de la pollution."),
            ],
        ),
    ]
    for kicker, pill, title, ar_title, sit, qs in fiches:
        q_html = "".join(
            f'<div style="margin-bottom:3.5mm; color:#000000;"><strong>{html.escape(q)}</strong>'
            f'<div class="work-area" style="min-height:14mm; border-color:#000000; margin-top:1.5mm;"></div></div>'
            for q, _ in qs
        )
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        <div class="tip-box"><strong>Situation :</strong> {html.escape(sit)}</div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Analyse scientifique 5AP</span><span class="ex-pts">6 pts</span></div>
          {q_html}
        </div>
        """
        sections.append((kicker, pill, body, qs))

    # --- 4 BOÎTES À MOTS TRILINGUES PRÉPA CEM ---
    word_boxes = [
        (
            "LEXIQUE CEM · N° 1", "Vocabulaire",
            "Boîte à Mots 1 : Biologie & Santé (Prépa CEM)",
            "الْبِيُولُوجْيَا وَالصِّحَّةُ",
            [
                ("Nutriment", "مُغَذٍّ", "Nutrient"), ("Estomac", "مَعِدَةٌ", "Stomach"),
                ("Intestin", "مِعًى", "Intestine"), ("Cerveau", "دِمَاغٌ", "Brain"),
                ("Muscle", "عَضَلَةٌ", "Muscle"), ("Immunité", "مَنَاعَةٌ", "Immunity"),
            ],
            "Complète : Les aliments arrivent dans l'______, puis passent dans l'______ où les ______ rejoignent le sang.",
            "estomac / intestin / nutriments",
        ),
        (
            "LEXIQUE CEM · N° 2", "Vocabulaire",
            "Boîte à Mots 2 : Physique & Chimie (Prépa CEM)",
            "الْفِيزْيَاءُ وَالْكِيمْيَاءُ",
            [
                ("Azote", "آزُوت", "Nitrogen"), ("Filtration", "تَرْشِيحٌ", "Filtration"),
                ("Solution", "مَحْلُولٌ", "Solution"), ("Dissolution", "ذَوَبَانٌ", "Dissolution"),
                ("Pression", "ضَغْطٌ", "Pressure"), ("Masse", "كُتْلَةٌ", "Mass"),
            ],
            "Complète : Le sel dans l'eau forme une ______ après ______. Pour séparer le sable, on utilise la ______.",
            "solution / dissolution / filtration",
        ),
        (
            "LEXIQUE CEM · N° 3", "Vocabulaire",
            "Boîte à Mots 3 : Optique & Astronomie",
            "الضَّوْءُ وَالْفَلَكُ",
            [
                ("Lumière", "ضَوْءٌ", "Light"), ("Rayon", "شُعَاعٌ", "Ray"),
                ("Transparent", "شَفَّافٌ", "Transparent"), ("Opaque", "عَاتِمٌ", "Opaque"),
                ("Éclipse", "كُسُوفٌ", "Eclipse"), ("Galaxie", "مَجَرَّةٌ", "Galaxy"),
            ],
            "Complète : Une vitre est ______, tandis qu'un mur est ______. Un ______ lumineux voyage en ligne droite.",
            "transparente / opaque / rayon",
        ),
        (
            "LEXIQUE CEM · N° 4", "Vocabulaire",
            "Boîte à Mots 4 : Méthodologie & Synthèse CEM",
            "مَنْهَجِيَّةُ الْمُتَوَسِّطِ",
            [
                ("Observation", "مُلَاحَظَةٌ", "Observation"), ("Hypothèse", "فَرَضِيَّةٌ", "Hypothesis"),
                ("Expérience", "تَجْرِبَةٌ", "Experiment"), ("Résultat", "نَتِيجَةٌ", "Result"),
                ("Conclusion", "اِسْتِنْتَاجٌ", "Conclusion"), ("Mesure", "قِيَاسٌ", "Measurement"),
            ],
            "Complète : Avant l'______, le chercheur propose une ______, puis il note chaque ______ pour écrire sa ______.",
            "expérience / hypothèse / mesure / conclusion",
        ),
    ]
    for kicker, pill, title, ar_title, pairs, fill_q, fill_ans in word_boxes:
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        {lex_box("Vocabulaire scientifique bilingue et anglais", pairs)}
        <div class="ex-card" style="flex:1; margin-top:4mm;">
          <div class="ex-head"><span class="ex-num">Application CEM : Phrases &amp; Rédaction courte</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#000000; font-size:10.5pt; line-height:1.7;"><strong>1. {html.escape(fill_q)}</strong></p>
          <div class="work-area" style="min-height:14mm; border-color:#000000; margin-bottom:4mm;"></div>
          <p style="color:#000000; font-size:10.5pt;"><strong>2. Rédige 2 phrases scientifiques en utilisant au moins 3 mots de la boîte :</strong></p>
          <div class="work-area" style="min-height:22mm; border-color:#000000;"></div>
        </div>
        """
        sections.append((kicker, pill, body, [(title, fill_ans)]))

    # --- 4 JEUX ÉDUCATIFS & LOGIQUE CEM ---
    ws1 = [
        "DIGESTIONXZ",
        "ESTOMACNERF",
        "CERVEAUSANG",
        "POUMONCOEUR",
        "MUSCLEVITAM",
        "INTESTINABC",
        "SANTENUTRIW",
        "SOMMEILOPQR",
    ]
    body_ws1 = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 1 : Mots mêlés — Corps Humain 5AP</h2>
      <div class="sheet-ar" dir="rtl">جِسْمُ الْإِنْسَانِ</div>
    </div>
    <div class="tip-box"><strong>Règle :</strong> Retrouve et entoure horizontalement les <strong>9 mots</strong> : <strong>DIGESTION · ESTOMAC · NERF · CERVEAU · POUMON · COEUR · MUSCLE · INTESTIN · SOMMEIL</strong>.</div>
    <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center;">
      {word_grid_html(ws1)}
      <p style="text-align:center; color:#000000; margin-top:4mm;">Bonus : Quel organe relie l'estomac au passage des nutriments dans le sang ?</p>
      <div class="work-area" style="min-height:10mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX CEM · N° 1", "Jeu", body_ws1, [("Mots mêlés Corps", "9 mots en ligne + intestin grêle")]))

    ws2 = [
        "OXYGENEAZOT",
        "LUMIEREOMBR",
        "FILTRATIONE",
        "ECLIPSEVENT",
        "SOLUTIONSAB",
        "RAYONOPAQUE",
        "DISJONCTEUR",
        "SEISMECIRCU",
    ]
    body_ws2 = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 2 : Mots mêlés — Physique, Air &amp; Optique</h2>
      <div class="sheet-ar" dir="rtl">الْفِيزْيَاءُ وَالضَّوْءُ</div>
    </div>
    <div class="tip-box"><strong>Règle :</strong> Retrouve et entoure horizontalement les <strong>8 mots</strong> : <strong>OXYGENE · LUMIERE · FILTRATION · ECLIPSE · SOLUTION · RAYON · OPAQUE · DISJONCTEUR</strong>.</div>
    <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center;">
      {word_grid_html(ws2)}
      <p style="text-align:center; color:#000000; margin-top:4mm;">Bonus : Quelle est la proportion d'azote dans l'air ?</p>
      <div class="work-area" style="min-height:10mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX CEM · N° 2", "Jeu", body_ws2, [("Mots mêlés Physique", "8 mots en ligne + 78 % d'azote")]))

    body_code = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 3 : Le Message Codé d'Al-Biruni</h2>
      <div class="sheet-ar" dir="rtl">رِسَالَةُ الْبِيرُونِي</div>
    </div>
    <div class="tip-box"><strong>Code :</strong> A=1, C=3, D=4, E=5, I=9, L=12, M=13, N=14, O=15, P=16, R=18, S=19, T=20, U=21, V=22.</div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">Déchiffre la devise du savant</span><span class="ex-pts">4 pts</span></div>
      <p style="color:#000000; font-size:11pt; line-height:1.9;">
        <strong>12 - 1</strong> &nbsp;&nbsp; <strong>19 - 3 - 9 - 5 - 14 - 3 - 5</strong> &nbsp;&nbsp; <strong>15 - 21 - 22 - 18 - 5</strong> &nbsp;&nbsp; <strong>12 - 5</strong> &nbsp;&nbsp; <strong>13 - 15 - 14 - 4 - 5</strong>
      </p>
      <div class="work-area" style="min-height:16mm; border-color:#000000; margin-bottom:5mm;"></div>
      <div class="ex-head"><span class="ex-num">Enquête logique : Les 3 élèves de 5AP</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; font-size:10.5pt; line-height:1.6;">
        Yasmine, Amine et Lina présentent chacun un exposé : Astronomie, Biologie ou Électricité. Yasmine ne présente pas l'Électricité. Amine choisit le thème du Système Nerveux. Qui présente l'Électricité ?
      </p>
      <div class="work-area" style="min-height:16mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX CEM · N° 3", "Logique", body_code, [("Message codé Al-Biruni", "LA SCIENCE OUVRE LE MONDE | Lina : Électricité")]))

    body_logic = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 4 : Défis Logiques Prépa CEM</h2>
      <div class="sheet-ar" dir="rtl">تَحَدِّي الْمُتَوَسِّطِ</div>
    </div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">Défi A : Proportions en laboratoire</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; line-height:1.6;">
        Pour préparer une solution, on dissout 15 g de sel dans 250 mL d'eau. Combien de sel faut-il pour <strong>1 litre (1 000 mL)</strong> d'eau ?
      </p>
      <div class="work-area" style="min-height:14mm; border-color:#000000;"></div>
      <div class="ex-head" style="margin-top:4mm;"><span class="ex-num">Défi B : Suites numériques CEM</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; line-height:1.8;">
        1) 1,5 · 3,0 · 4,5 · 6,0 · ____ · ____<br/>
        2) 1 · 4 · 9 · 16 · 25 · ____ · ____ (indice : carrés !)
      </p>
      <div class="ex-head" style="margin-top:4mm;"><span class="ex-num">Défi C : Vitesse de la lumière</span><span class="ex-pts">2 pts</span></div>
      <p style="color:#000000;">La lumière du Soleil met environ 8 minutes pour atteindre la Terre. Si le Soleil s'éteignait à 12 h 00, à quelle heure s'en apercevrait-on sur Terre ?</p>
      <div class="work-area" style="min-height:12mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX CEM · N° 4", "Logique", body_logic, [("Défis Logique CEM", "60 g de sel | 7,5 ; 9,0 | 36 ; 49 | 12 h 08")]))

    # --- 4 SUDOKUS 6x6 EXPERTS ---
    sudokus = [
        (
            "SUDOKU 6×6 · NIVEAU 1 (ÉCHAUFFEMENT)",
            [
                [1, 0, 3, 0, 5, 6],
                [0, 5, 6, 1, 0, 3],
                [3, 1, 0, 5, 6, 0],
                [0, 4, 5, 2, 0, 1],
                [2, 0, 1, 6, 3, 0],
                [0, 6, 4, 0, 1, 2],
            ],
            "L1: 1,2,3,4,5,6 | L2: 4,5,6,1,2,3",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 2 (RÉFLEXION)",
            [
                [0, 2, 0, 4, 0, 6],
                [4, 0, 6, 0, 2, 0],
                [0, 1, 2, 0, 6, 4],
                [5, 0, 0, 2, 0, 1],
                [0, 4, 5, 0, 1, 0],
                [6, 0, 1, 3, 0, 5],
            ],
            "L1: 1,2,3,4,5,6 | L2: 4,5,6,1,2,3",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 3 (EXPERT)",
            [
                [6, 0, 4, 0, 3, 0],
                [0, 3, 0, 6, 0, 4],
                [4, 0, 6, 0, 2, 0],
                [0, 2, 0, 4, 0, 6],
                [2, 0, 5, 0, 4, 0],
                [0, 4, 0, 2, 0, 5],
            ],
            "L1: 6,1,4,5,3,2 | L2: 5,3,2,6,1,4",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 4 (MAÎTRE CEM)",
            [
                [0, 3, 0, 5, 0, 1],
                [5, 0, 1, 0, 3, 0],
                [0, 1, 0, 3, 0, 5],
                [3, 0, 5, 0, 1, 0],
                [0, 5, 0, 1, 0, 2],
                [1, 0, 2, 0, 5, 0],
            ],
            "L1: 2,3,4,5,6,1 | L2: 5,6,1,2,3,4",
        ),
    ]
    for idx, (s_title, grid, sol) in enumerate(sudokus, start=1):
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(s_title)}</h2>
          <div class="sheet-ar" dir="rtl">سُودُوكُو الْمُتَوَسِّطِ</div>
        </div>
        <div class="tip-box"><strong>Règle du Sudoku 6×6 :</strong> Complète chaque ligne, colonne et bloc (3×2) avec les chiffres de <strong>1 à 6</strong> sans répétition.</div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center; align-items:center;">
          {sudoku_html(grid)}
          <p style="color:#000000; font-size:9.5pt; margin-top:5mm;">Chronomètre-toi : objectif moins de 6 minutes !</p>
        </div>
        """
        sections.append((f"LOGIQUE 5AP · SUDOKU {idx}", "Sudoku", body, [(f"Sudoku 5AP #{idx}", sol)]))

    # --- 4 SUJETS BLANCS تقييم المكتسبات & SYNTHÈSE CEM ---
    evals = [
        (
            "تَقْيِيمُ الْمُكْتَسَبَاتِ · SUJET 1", "تقييم المكتسبات",
            "Sujet Blanc 1 : Corps Humain & Santé (5AP)",
            "تقييم المكتسبات 1",
            [
                ("Critère 1 (3 pts) — Numérote dans l'ordre du trajet alimentaire : Estomac (__) · Bouche (__) · Intestin grêle (__) · Œsophage (__).", "Bouche (1) · Œsophage (2) · Estomac (3) · Intestin grêle (4)"),
                ("Critère 2 (4 pts) — Explique pourquoi un enfant doit dormir 9–10 h et limiter les boissons sucrées :", "Le sommeil consolide la mémoire/croissance ; trop de sucre nuit aux dents et à l'équilibre."),
                ("Critère 3 (3 pts) — Quel est le rôle du système nerveux face à un danger (objet brûlant) ?", "Il transmet l'alerte au cerveau qui commande le retrait immédiat de la main."),
            ],
        ),
        (
            "تَقْيِيمُ الْمُكْتَسَبَاتِ · SUJET 2", "تقييم المكتسبات",
            "Sujet Blanc 2 : Air, Mélanges & Lumière (5AP)",
            "تقييم المكتسبات 2",
            [
                ("Critère 1 (3 pts) — Cite les 2 gaz principaux de l'air avec leurs proportions :", "Azote (~78 %) et Oxygène (~21 %)."),
                ("Critère 2 (4 pts) — Comment séparer un mélange eau + huile + sable ?", "1) Filtration pour le sable ; 2) Décantation/ampoule à décanter pour séparer l'huile de l'eau."),
                ("Critère 3 (3 pts) — Explique la différence entre une éclipse solaire et une éclipse lunaire :", "Solaire : la Lune est entre Soleil et Terre | Lunaire : la Terre est entre Soleil et Lune."),
            ],
        ),
        (
            "تَقْيِيمُ الْمُكْتَسَبَاتِ · SUJET 3", "تقييم المكتسبات",
            "Sujet Blanc 3 : Environnement, Énergie & Sécurité",
            "تقييم المكتسبات 3",
            [
                ("Critère 1 (4 pts) — Donne 2 gestes de prévention face aux séismes et 2 face aux inondations :", "Séisme : s'abriter sous table solide, couper le gaz | Inondation : ne pas traverser un oued en crue, monter aux étages."),
                ("Critère 2 (3 pts) — Quel rôle jouent les parcs nationaux algériens (El Kala, Tassili) ?", "Protéger les espèces animales/végétales rares et les paysages naturels."),
                ("Critère 3 (3 pts) — Pourquoi installer un disjoncteur différentiel dans une maison ?", "Pour couper le courant en une fraction de seconde en cas de fuite ou court-circuit."),
            ],
        ),
        (
            "SYNTHÈSE CEM · SUJET 4", "Entrée au CEM",
            "Défi Synthèse CEM : Analyse de Graphique & Rédaction",
            "اِسْتِعْدَادُ الْمُتَوَسِّطِ",
            [
                ("Données : Fréquence cardiaque d'un élève : Au repos = 75 bpm · Marche = 100 bpm · Course = 150 bpm · 5 min après l'arrêt = 80 bpm.", "Observation : Le rythme cardiaque double pendant la course puis redescend au repos."),
                ("Question 1 (4 pts) — Formule une hypothèse expliquant pourquoi le cœur bat plus vite pendant la course :", "Les muscles ont besoin de plus d'oxygène et de nutriments apportés par le sang."),
                ("Question 2 (4 pts) — Rédige une conclusion de 3 lignes sur les bienfaits du sport pour le cœur :", "La pratique régulière du sport renforce le muscle cardiaque et améliore la capacité respiratoire."),
            ],
        ),
    ]
    for kicker, pill, title, ar_title, exs in evals:
        ex_html = "".join(
            f'<div class="ex-card" style="margin-bottom:3mm;">'
            f'<div class="ex-head"><span class="ex-num">{html.escape(q)}</span></div>'
            f'<div class="work-area" style="min-height:18mm; border-color:#000000;"></div></div>'
            for q, _ in exs
        )
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{ex_html}</div>
        """
        sections.append((kicker, pill, body, exs))

    # Assemblage des pages
    pages: list[str] = [cover, "<!-- TOC_PLACEHOLDER -->"]
    all_answers: list[tuple[str, str]] = []
    pg = 3

    section_starts: dict[str, int] = {}
    for idx, (kicker, pill, body, ans_list) in enumerate(sections):
        if idx == 0:
            section_starts["sciences"] = pg
        elif idx == 9:
            section_starts["fiches"] = pg
        elif idx == 13:
            section_starts["lexique"] = pg
        elif idx == 17:
            section_starts["jeux"] = pg
        elif idx == 25:
            section_starts["evals"] = pg
        pages.append(make_page(kicker, pill, body, pg))
        all_answers.extend(ans_list)
        pg += 1

    # Diplôme 5AP -> CEM
    diploma_pg = pg
    dip = """
    <div class="diploma-box">
      <div><div style="font-size:12pt;font-weight:900;color:#d4a017;letter-spacing:2px;">LA COLLECTION DE YASMINE · 5AP → CEM</div>
      <h2 style="font-size:24pt;color:#6c3483;margin:4mm 0;">Diplôme d'Honneur de Fin de Primaire</h2></div>
      <p style="font-size:12pt;line-height:1.7;color:#000000;">Décerné à <strong>Yasmine</strong> pour avoir brillamment achevé le cycle primaire (2AP → 5AP), validé le programme de Sciences, la Méthodologie CEM et les sujets تقييم المكتسبات. Cap sur le CEM !</p>
      <div style="display:flex;justify-content:space-around;margin-top:6mm;color:#000000;"><div><strong>Date</strong><br/>____ / ____ / 202_</div><div><strong>Signature des Parents</strong><br/>__________________</div></div>
    </div>
    """
    pages.append(make_page("DIPLÔME DE FIN DE PRIMAIRE", "Félicitations !", dip, pg))
    pg += 1

    # Corrigés paginés (14 cartes max par page)
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(
            f'<div class="ans-card"><strong>{html.escape(q[:55])}</strong><br/><span style="color:#000000;">{html.escape(a)}</span></div>'
            for q, a in chunk
        )
        pages.append(
            make_page(
                "CORRIGÉS · 5AP TOME 5",
                "Corrigés",
                f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i // 14 + 1})</h2></div><div class="ans-grid">{cards}</div>',
                pg,
            )
        )
        pg += 1

    toc = f"""
    <div class="toc-title">Sommaire · Tome 5 (5AP · Prépa CEM)</div>
    <div class="toc-group">
      <h3>Sciences 5AP, Préparation CEM &amp; تقييم المكتسبات</h3>
      <div class="toc-row"><span>1. Sciences 5AP &amp; Méthodologie CEM (9 leçons complètes)</span><span class="toc-pg">p. {section_starts['sciences']}</span></div>
      <div class="toc-row"><span>2. Fiches d'exercices &amp; d'analyse scientifique (4 fiches)</span><span class="toc-pg">p. {section_starts['fiches']}</span></div>
      <div class="toc-row"><span>3. Boîtes à mots trilingues Prépa CEM (4 fiches)</span><span class="toc-pg">p. {section_starts['lexique']}</span></div>
      <div class="toc-row"><span>4. Mots mêlés, Message codé, Logique CEM &amp; 4 Sudokus experts</span><span class="toc-pg">p. {section_starts['jeux']}</span></div>
      <div class="toc-row"><span>5. Sujets Blancs تقييم المكتسبات &amp; Défi Synthèse CEM (4 sujets)</span><span class="toc-pg">p. {section_starts['evals']}</span></div>
      <div class="toc-row"><span>6. Diplôme de Fin de Primaire &amp; Cahier des Corrigés</span><span class="toc-pg">p. {diploma_pg}–{pg - 1}</span></div>
    </div>
    """
    pages[1] = make_page("SOMMAIRE · TOME 5", "5AP", toc, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8" /><title>Tome 5 (5AP) - Sciences, Synthèse &amp; Prépa CEM</title><link rel="stylesheet" href="../generateur/styles.css" /></head>
<body><main>{"".join(pages)}</main></body>
</html>"""

    html_out = out_dir / "tome5_5ap.html"
    pdf_out = out_dir / "Tome5_5AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
