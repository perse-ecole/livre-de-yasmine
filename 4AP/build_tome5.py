"""Générateur complet du Tome 5 (4AP) : Sciences 4AP, TP, Lexique trilingue, Jeux, Sudokus, Évaluations & Corrigés."""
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
      <div class="page-footer"><span>La Collection de Yasmine · 4AP · Tome 5</span><span class="page-num">{page_num}</span></div>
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
        <p class="cover-subtitle">Sciences 4AP, Expériences, Jeux &amp; Évaluations</p>
        <div class="cover-pills"><span class="cover-pill">Sciences 4AP (الجيل الثاني)</span><span class="cover-pill">Jeux &amp; Sudokus</span><span class="cover-pill">T1–T3 + Corrigés</span></div>
      </div>
      <div class="cover-art-wrap">
        <div class="cover-art-frame"><img src="../assets/illustrations_4AP/cover_tome5.jpg" alt="Couverture 4AP Tome 5" /></div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">9 leçons de sciences 4AP, 4 fiches TP, 4 boîtes à mots trilingues, mots mêlés, messages codés, 4 Sudokus 6×6, 3 évaluations bilan, diplôme et corrigés complets.</p>
        <p class="cover-footer-line">La Collection de Yasmine · Programme officiel algérien (4AP) · Tome 5</p>
      </div>
    </section>
    """

    sections: list[tuple[str, str, str, list[tuple[str, str]]]] = []

    # --- 9 LEÇONS SCIENCES 4AP (MEN) ---
    lessons = [
        (
            "SCIENCES 4AP · ASTRONOMIE", "Trimestre 1",
            "1. Le Système Solaire & les Planètes",
            "النظام الشمسي والكواكب",
            "Le Soleil est une étoile au centre du système solaire. Huit planètes tournent autour de lui : Mercure, Vénus, la Terre, Mars, Jupiter, Saturne, Uranus et Neptune.",
            [
                ("1. Combien de planètes tournent autour du Soleil ?", "8 planètes", "8 planètes"),
                ("2. Quelle est la 3e planète en partant du Soleil ?", "La Terre", "La Terre"),
                ("3. Quelle est la plus grande planète du système solaire ?", "Jupiter", "Jupiter"),
            ],
            [("Étoile", "نَجْمٌ", "Star"), ("Planète", "كَوْكَبٌ", "Planet"), ("Orbite", "مَدَارٌ", "Orbit")],
        ),
        (
            "SCIENCES 4AP · ASTRONOMIE", "Trimestre 1",
            "2. Rotation de la Terre : Jour, Nuit & Saisons",
            "دوران الأرض والليل والنهار",
            "La Terre tourne sur elle-même en 24 heures : c'est l'alternance du jour et de la nuit. Elle tourne aussi autour du Soleil en 365 jours et quart, ce qui crée les 4 saisons.",
            [
                ("1. Combien de temps dure une rotation complète de la Terre sur elle-même ?", "24 heures", "24 heures"),
                ("2. Combien de jours met la Terre pour faire le tour du Soleil ?", "365 jours (1 an)", "365 jours (1 an)"),
                ("3. Quand il fait jour en Algérie, que fait-il de l'autre côté du globe ?", "Il fait nuit", "Il fait nuit"),
            ],
            [("Rotation", "دَوَرَانٌ", "Rotation"), ("Saison", "فَصْلٌ", "Season"), ("Soleil", "شَمْسٌ", "Sun")],
        ),
        (
            "SCIENCES 4AP · MATIÈRE", "Trimestre 1",
            "3. États de la Matière & Cycle de l'Eau",
            "حالات المادة ودورة الماء",
            "L'eau existe sous 3 états : liquide (mer, pluie), solide (glace, neige) et gazeux (vapeur d'eau). Sous la chaleur du soleil, l'eau s'évapore, forme des nuages (condensation) puis retombe en pluie.",
            [
                ("1. Cite les trois états physiques de l'eau :", "Liquide, solide, gazeux", "Liquide, solide, gazeux"),
                ("2. Comment s'appelle le passage de l'état liquide à l'état gazeux ?", "L'évaporation", "L'évaporation"),
                ("3. À quelle température l'eau gèle-t-elle ?", "0 °C", "0 °C"),
            ],
            [("Évaporation", "تَبَخُّرٌ", "Evaporation"), ("Nuage", "سَحَابَةٌ", "Cloud"), ("Glace", "جَلِيدٌ", "Ice")],
        ),
        (
            "SCIENCES 4AP · PHYSIQUE", "Trimestre 2",
            "4. L'Électricité : Circuits & Conducteurs",
            "الكهرباء والدارات البسيطة",
            "Un circuit électrique simple comprend une pile, des fils, une ampoule et un interrupteur. Le cuivre et le fer sont des conducteurs ; le plastique et le bois sec sont des isolants.",
            [
                ("1. Quel élément permet d'ouvrir ou de fermer le circuit ?", "L'interrupteur", "L'interrupteur"),
                ("2. Le cuivre est-il conducteur ou isolant ?", "Conducteur", "Conducteur"),
                ("3. Pourquoi les fils électriques sont-ils entourés de plastique ?", "Le plastique est isolant (sécurité)", "Le plastique est isolant"),
            ],
            [("Pile", "بَطَّارِيَةٌ", "Battery"), ("Ampoule", "مِصْبَاحٌ", "Bulb"), ("Isolant", "عَازِلٌ", "Insulator")],
        ),
        (
            "SCIENCES 4AP · BIOLOGIE", "Trimestre 2",
            "5. Chaînes Alimentaires en Algérie",
            "السلاسل الغذائية في الجزائر",
            "Dans la nature, les êtres vivants dépendent les uns des autres. Une chaîne alimentaire commence toujours par un végétal (producteur), suivi d'un herbivore puis d'un carnivore.",
            [
                ("1. Par quel type d'être vivant commence toujours une chaîne alimentaire ?", "Un végétal (producteur)", "Un végétal (producteur)"),
                ("2. Remets en ordre : Renard (Fennec) · Herbe · Gerboise :", "Herbe → Gerboise → Fennec", "Herbe → Gerboise → Fennec"),
                ("3. Comment appelle-t-on un animal qui mange de tout (plantes et viande) ?", "Un omnivore", "Un omnivore"),
            ],
            [("Herbivore", "عَاشِبٌ", "Herbivore"), ("Carnivore", "لَاحِمٌ", "Carnivore"), ("Végétal", "نَبَاتٌ", "Plant")],
        ),
        (
            "SCIENCES 4AP · CORPS HUMAIN", "Trimestre 2",
            "6. Respiration & Circulation Sanguine",
            "التنفس والدوران الدموي",
            "Lors de l'inspiration, l'air riche en oxygène entre dans les poumons. Le cœur agit comme une pompe qui envoie le sang dans tout le corps par les artères et le ramène par les veines.",
            [
                ("1. Quel gaz indispensable à la vie absorbons-nous en respirant ?", "L'oxygène (O2)", "L'oxygène"),
                ("2. Quel organe pompe le sang dans tout le corps ?", "Le cœur", "Le cœur"),
                ("3. Comment s'appelle le mouvement quand l'air sort des poumons ?", "L'expiration", "L'expiration"),
            ],
            [("Poumon", "رِئَةٌ", "Lung"), ("Cœur", "قَلْبٌ", "Heart"), ("Sang", "دَمٌ", "Blood")],
        ),
        (
            "SCIENCES 4AP · ENVIRONNEMENT", "Trimestre 3",
            "7. Le Sol, l'Agriculture & l'Écocitoyenneté",
            "التربة والزراعة وحماية البيئة",
            "Le sol nourrit les plantes grâce à l'eau et aux sels minéraux. En Algérie, la plantation d'arbres (Barrage Vert) protège les terres contre la désertification et l'érosion.",
            [
                ("1. De quoi une plante verte a-t-elle besoin pour grandir ?", "Eau, lumière, sels minéraux, air", "Eau, lumière, sels minéraux, air"),
                ("2. Quel grand projet algérien lutte contre l'avancée du désert ?", "Le Barrage Vert", "Le Barrage Vert"),
                ("3. Cite un geste quotidien pour protéger l'environnement :", "Trier les déchets / économiser l'eau", "Trier les déchets / économiser l'eau"),
            ],
            [("Sol", "تُرْبَةٌ", "Soil"), ("Forêt", "غَابَةٌ", "Forest"), ("Recyclage", "تَدْوِيرٌ", "Recycling")],
        ),
        (
            "SCIENCES 4AP · ÉNERGIE", "Trimestre 3",
            "8. Énergie Solaire & Énergies Renouvelables",
            "الطاقة الشمسية والطاقات المتجددة",
            "Le Sahara algérien reçoit un ensoleillement exceptionnel. Les panneaux solaires transforment la lumière du soleil en électricité propre, sans polluer l'atmosphère.",
            [
                ("1. L'énergie solaire est-elle renouvelable ou épuisable ?", "Renouvelable", "Renouvelable"),
                ("2. Cite une autre énergie propre utilisant la force du vent :", "L'énergie éolienne", "L'énergie éolienne"),
                ("3. Pourquoi privilégier les énergies renouvelables ?", "Elles ne polluent pas", "Elles ne polluent pas"),
            ],
            [("Énergie", "طَاقَةٌ", "Energy"), ("Panneau", "لَوْحٌ شَمْسِيٌّ", "Solar panel"), ("Vent", "رِيحٌ", "Wind")],
        ),
        (
            "SCIENCES 4AP · REPÉRAGE", "Trimestre 3",
            "9. La Boussole & les Points Cardinaux",
            "البوصلة والجهات الأصلية",
            "L'aiguille aimantée de la boussole indique toujours le Nord. Face au Nord, on a le Sud derrière soi, l'Est à droite (où se lève le soleil) et l'Ouest à gauche.",
            [
                ("1. Quelle direction indique toujours l'aiguille rouge de la boussole ?", "Le Nord", "Le Nord"),
                ("2. De quel côté se lève le Soleil ?", "À l'Est", "À l'Est"),
                ("3. Si tu regardes vers l'Est, quelle direction est dans ton dos ?", "L'Ouest", "L'Ouest"),
            ],
            [("Boussole", "بُوصَلَةٌ", "Compass"), ("Nord", "شَمَالٌ", "North"), ("Sud", "جَنُوبٌ", "South")],
        ),
    ]

    for kicker, pill, title, ar_title, summary, qs, lex in lessons:
        q_html = "".join(
            f'<div style="margin-bottom:2.5mm; color:#000000;"><strong style="color:#000000;">{html.escape(q)}</strong>'
            f'<div class="work-area" style="min-height:8mm; border-color:#000000; margin-top:1mm;"></div></div>'
            for q, _, _ in qs
        )
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        <div class="tip-box"><strong>À retenir :</strong> {html.escape(summary)}</div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Je vérifie mes connaissances (4AP)</span><span class="ex-pts">3 pts</span></div>
          {q_html}
        </div>
        {lex_box("Lexique Trilingue (FR · AR · EN)", lex)}
        """
        sections.append((kicker, pill, body, [(q, ans) for q, ans, _ in qs]))

    # --- 4 FICHES TP & EXERCICES SCIENCES 4AP ---
    tps = [
        (
            "TP SCIENCES 4AP · N° 1", "Trimestre 1",
            "TP 1 : Observer l'évaporation et la condensation",
            "تجرِبة التّبخّر والتّكاثف",
            "Protocole : On place deux verres d'eau identiques : le verre A au soleil, le verre B à l'ombre. Après 3 heures, on mesure le niveau d'eau.",
            [
                ("1. Dans quel verre le niveau d'eau a-t-il le plus baissé ? Pourquoi ?", "Verre A : la chaleur accélère l'évaporation."),
                ("2. Que voit-on sur un couvercle froid placé au-dessus d'une casserole d'eau chaude ?", "Des gouttelettes d'eau (condensation)."),
                ("3. Relie ce phénomène au cycle naturel de l'eau (nuages et pluie) :", "L'eau des mers s'évapore, se condense en nuages puis retombe en pluie."),
            ],
        ),
        (
            "TP SCIENCES 4AP · N° 2", "Trimestre 2",
            "TP 2 : Tester conducteurs et isolants",
            "تجرِبة النّواقل والعوازل",
            "Protocole : On insère différents objets entre deux pinces d'un circuit électrique ouvert contenant une pile et une ampoule.",
            [
                ("1. L'ampoule s'allume avec : clou en fer / règle en plastique / pièce en cuivre / gomme ?", "Clou en fer et pièce en cuivre."),
                ("2. Classe les 4 objets en deux colonnes (Conducteurs / Isolants) :", "Conducteurs : clou, cuivre | Isolants : règle, gomme."),
                ("3. Cite 2 règles de sécurité électrique à la maison :", "Ne jamais toucher une prise avec les mains mouillées ; ne rien insérer dans les prises."),
            ],
        ),
        (
            "TP SCIENCES 4AP · N° 3", "Trimestre 2",
            "TP 3 : Régimes alimentaires & Chaînes du Maghreb",
            "الأنساق الغذائية في الطبيعة",
            "Observe les êtres vivants suivants : Olivier, Mouton, Loup doré, Criquet, Hérisson, Aigle royal.",
            [
                ("1. Classe ces animaux : Herbivore / Carnivore / Omnivore :", "Herbivores : Mouton, Criquet | Carnivores : Loup, Aigle | Omnivore : Hérisson."),
                ("2. Construis une chaîne alimentaire à 3 maillons avec ces êtres vivants :", "Olivier → Criquet → Hérisson (ou Olivier → Mouton → Loup)."),
                ("3. Que se passe-t-il si tous les végétaux disparaissent ?", "Toute la chaîne alimentaire s'effondre."),
            ],
        ),
        (
            "TP SCIENCES 4AP · N° 4", "Trimestre 3",
            "TP 4 : Protéger l'eau et les forêts d'Algérie",
            "حماية الماء والغابات",
            "Situation : En été, certaines régions connaissent la sécheresse et des feux de forêt. Chaque élève peut agir.",
            [
                ("1. Propose 2 moyens d'économiser l'eau à l'école et à la maison :", "Fermer le robinet pendant le brossage ; réparer les fuites."),
                ("2. Pourquoi ne faut-il jamais allumer de feu ni jeter de verre en forêt ?", "Risque d'incendie détruisant la faune et la flore."),
                ("3. Quel est le rôle des racines des arbres pour le sol ?", "Elles retiennent la terre et empêchent l'érosion."),
            ],
        ),
    ]
    for kicker, pill, title, ar_title, proto, qs in tps:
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
        <div class="tip-box"><strong>Protocole / Situation :</strong> {html.escape(proto)}</div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Questions d'observation et d'analyse</span><span class="ex-pts">6 pts</span></div>
          {q_html}
        </div>
        """
        sections.append((kicker, pill, body, qs))

    # --- 4 BOÎTES À MOTS TRILINGUES ---
    word_boxes = [
        (
            "LEXIQUE TRILINGUE 4AP · N° 1", "Vocabulaire",
            "Boîte à Mots 1 : Espace & Planètes",
            "مُفْرَدَاتُ الْفَضَاءِ",
            [
                ("Soleil", "شَمْسٌ", "Sun"), ("Lune", "قَمَرٌ", "Moon"),
                ("Terre", "أَرْضٌ", "Earth"), ("Étoile", "نَجْمٌ", "Star"),
                ("Planète", "كَوْكَبٌ", "Planet"), ("Télescope", "مِنْظَارٌ فَلَكِيٌّ", "Telescope"),
            ],
            "Complète en français : La ______ tourne autour du ______ en 365 jours. La ______ éclaire nos nuits.",
            "Terre / Soleil / Lune",
        ),
        (
            "LEXIQUE TRILINGUE 4AP · N° 2", "Vocabulaire",
            "Boîte à Mots 2 : Matière, Eau & Énergie",
            "الْمَادَّةُ وَالطَّاقَةُ",
            [
                ("Liquide", "سَائِلٌ", "Liquid"), ("Solide", "صَلْبٌ", "Solid"),
                ("Vapeur", "بُخَارٌ", "Steam"), ("Électricité", "كَهْرَبَاءُ", "Electricity"),
                ("Interrupteur", "قَاطِعَةٌ", "Switch"), ("Solaire", "شَمْسِيٌّ", "Solar"),
            ],
            "Complète en français : Quand l'eau bout, elle devient ______. Un panneau ______ produit de l'______.",
            "vapeur / solaire / électricité",
        ),
        (
            "LEXIQUE TRILINGUE 4AP · N° 3", "Vocabulaire",
            "Boîte à Mots 3 : Corps Humain & Santé",
            "جِسْمُ الْإِنْسَانِ",
            [
                ("Poumon", "رِئَةٌ", "Lung"), ("Cœur", "قَلْبٌ", "Heart"),
                ("Oxygène", "أُكْسِجِين", "Oxygen"), ("Sport", "رِيَاضَةٌ", "Sport"),
                ("Hygiène", "نَظَافَةٌ", "Hygiene"), ("Santé", "صِحَّةٌ", "Health"),
            ],
            "Complète en français : Le ______ bat plus vite pendant le ______, et les ______ respirent de l'______.",
            "cœur / sport / poumons / oxygène",
        ),
        (
            "LEXIQUE TRILINGUE 4AP · N° 4", "Vocabulaire",
            "Boîte à Mots 4 : Nature & Algérie",
            "طَبِيعَةُ الْجَزَائِرِ",
            [
                ("Désert", "صَحْرَاءُ", "Desert"), ("Oasis", "وَاحَةٌ", "Oasis"),
                ("Montagne", "جَبَلٌ", "Mountain"), ("Forêt", "غَابَةٌ", "Forest"),
                ("Boussole", "بُوصَلَةٌ", "Compass"), ("Environnement", "بِيئَةٌ", "Environment"),
            ],
            "Complète en français : Au Sud s'étend le ______ avec ses ______ de palmiers. La ______ indique le Nord.",
            "désert / oasis / boussole",
        ),
    ]
    for kicker, pill, title, ar_title, pairs, fill_q, fill_ans in word_boxes:
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)}</h2>
          <div class="sheet-ar" dir="rtl">{html.escape(ar_title)}</div>
        </div>
        {lex_box("Mots à retenir dans les 3 langues", pairs)}
        <div class="ex-card" style="flex:1; margin-top:4mm;">
          <div class="ex-head"><span class="ex-num">Application : Phrases à trous &amp; Traduction</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#000000; font-size:10.5pt; line-height:1.7;"><strong>1. {html.escape(fill_q)}</strong></p>
          <div class="work-area" style="min-height:14mm; border-color:#000000; margin-bottom:4mm;"></div>
          <p style="color:#000000; font-size:10.5pt;"><strong>2. Écris 2 mots de la boîte ci-dessus en arabe et en anglais :</strong></p>
          <div class="work-area" style="min-height:22mm; border-color:#000000;"></div>
        </div>
        """
        sections.append((kicker, pill, body, [(title + " (phrase)", fill_ans)]))

    # --- 4 JEUX ÉDUCATIFS (MOTS MÊLÉS, MESSAGE CODÉ, LOGIQUE) ---
    ws1 = [
        "SOLEILTERRE",
        "PLUCOMETEXA",
        "ASTRONOMIEP",
        "NUAGELUNEYZ",
        "ECLAIRSATUR",
        "ORBITELMARS",
        "VENUSJUPITE",
        "NEPTUNEMRKS",
    ]
    body_ws1 = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 1 : Mots mêlés — Espace &amp; Planètes</h2>
      <div class="sheet-ar" dir="rtl">لُعْبَةُ الْكَلِمَاتِ</div>
    </div>
    <div class="tip-box"><strong>Règle :</strong> Retrouve et entoure horizontalement les <strong>7 mots</strong> suivants : <strong>SOLEIL · TERRE · LUNE · ORBITE · MARS · VENUS · NEPTUNE</strong>.</div>
    <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center;">
      {word_grid_html(ws1)}
      <p style="text-align:center; color:#000000; margin-top:4mm;">Bonus : Quelle planète rouge est voisine de la Terre ?</p>
      <div class="work-area" style="min-height:10mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX ÉDUCATIFS 4AP · N° 1", "Jeu", body_ws1, [("Mots mêlés Espace", "7 mots en ligne (Soleil, Terre, Lune, Orbite, Mars, Venus, Neptune) + Mars")]))

    ws2 = [
        "FENNECOASIS",
        "PALMIERDUNE",
        "OLIVIERMERZ",
        "ATLASFORETX",
        "CEDREVENTAB",
        "GAZELLECACT",
        "EAUPLUIEKLM",
        "SAHARANORDW",
    ]
    body_ws2 = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 2 : Mots mêlés — Nature d'Algérie</h2>
      <div class="sheet-ar" dir="rtl">طَبِيعَةُ الْجَزَائِرِ</div>
    </div>
    <div class="tip-box"><strong>Règle :</strong> Retrouve et entoure horizontalement les <strong>8 mots</strong> : <strong>FENNEC · OASIS · PALMIER · OLIVIER · ATLAS · CEDRE · GAZELLE · SAHARA</strong>.</div>
    <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center;">
      {word_grid_html(ws2)}
      <p style="text-align:center; color:#000000; margin-top:4mm;">Bonus : Cite un arbre célèbre des montagnes de l'Atlas :</p>
      <div class="work-area" style="min-height:10mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX ÉDUCATIFS 4AP · N° 2", "Jeu", body_ws2, [("Mots mêlés Algérie", "8 mots en ligne + le cèdre de l'Atlas")]))

    body_code = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 3 : Le Message Codé d'Ibn Al-Haytham</h2>
      <div class="sheet-ar" dir="rtl">رِسَالَةٌ مُشَفَّرَةٌ</div>
    </div>
    <div class="tip-box"><strong>Code secret :</strong> A=1, B=2, C=3, D=4, E=5, I=9, L=12, M=13, N=14, O=15, R=18, S=19, T=20, U=21.</div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">Déchiffre la phrase du grand savant de l'optique</span><span class="ex-pts">4 pts</span></div>
      <p style="color:#000000; font-size:11pt; line-height:1.9;">
        <strong>12 - 1</strong> &nbsp;&nbsp; <strong>12 - 21 - 13 - 9 - 5 - 18 - 5</strong> &nbsp;&nbsp; <strong>5 - 19 - 20</strong> &nbsp;&nbsp; <strong>21 - 14</strong> &nbsp;&nbsp; <strong>20 - 18 - 5 - 19 - 15 - 18</strong>
      </p>
      <div class="work-area" style="min-height:16mm; border-color:#000000; margin-bottom:5mm;"></div>
      <div class="ex-head"><span class="ex-num">Énigme logique des 3 fioles</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; font-size:10.5pt; line-height:1.6;">
        Yasmine a 3 fioles : eau pure, eau salée et jus d'orange. La fiole A est orange. La fiole B n'est pas salée. Quel liquide contient la fiole C ?
      </p>
      <div class="work-area" style="min-height:16mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX ÉDUCATIFS 4AP · N° 3", "Logique", body_code, [("Message codé", "LA LUMIERE EST UN TRESOR | Fiole C : eau salée")]))

    body_logic = """
    <div class="sheet-title-row">
      <h2 class="sheet-title">Jeu 4 : Défis de Logique &amp; Mesures</h2>
      <div class="sheet-ar" dir="rtl">تَحَدِّي الذَّكَاءِ</div>
    </div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">Défi A : Suites logiques</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; line-height:1.8;">
        1) 15 · 30 · 45 · 60 · ____ · ____<br/>
        2) 1 000 · 950 · 900 · 850 · ____ · ____<br/>
        3) 2 · 4 · 8 · 16 · ____ · ____
      </p>
      <div class="ex-head" style="margin-top:4mm;"><span class="ex-num">Défi B : La balance du laboratoire</span><span class="ex-pts">3 pts</span></div>
      <p style="color:#000000; line-height:1.6;">
        Une boîte + 2 billes pèsent 180 g. La boîte seule pèse 100 g. Combien pèse <strong>une</strong> bille ?
      </p>
      <div class="work-area" style="min-height:16mm; border-color:#000000;"></div>
      <div class="ex-head" style="margin-top:4mm;"><span class="ex-num">Défi C : L'intrus scientifique</span><span class="ex-pts">2 pts</span></div>
      <p style="color:#000000;">Barre l'intrus : <strong>Mercure · Vénus · Lune · Mars · Jupiter</strong>. Pourquoi ?</p>
      <div class="work-area" style="min-height:14mm; border-color:#000000;"></div>
    </div>
    """
    sections.append(("JEUX ÉDUCATIFS 4AP · N° 4", "Logique", body_logic, [("Défis Logique", "75, 90 | 800, 750 | 32, 64 | Bille = 40 g | Intrus : Lune (satellite)")]))

    # --- 4 SUDOKUS 6x6 PROGRESSIFS ---
    sudokus = [
        (
            "SUDOKU 6×6 · NIVEAU 1 (INITIATION)",
            [
                [1, 0, 3, 4, 0, 6],
                [4, 5, 0, 1, 2, 0],
                [0, 1, 2, 0, 6, 4],
                [5, 0, 4, 2, 0, 1],
                [3, 4, 0, 6, 1, 0],
                [0, 2, 1, 0, 4, 5],
            ],
            "L1: 1,2,3,4,5,6 | L2: 4,5,6,1,2,3 | L3: 3,1,2,5,6,4",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 2 (INTERMÉDIAIRE)",
            [
                [0, 2, 0, 4, 5, 0],
                [4, 0, 6, 0, 2, 3],
                [2, 3, 0, 5, 0, 1],
                [0, 6, 5, 2, 3, 0],
                [3, 0, 2, 0, 1, 5],
                [6, 5, 0, 3, 0, 2],
            ],
            "L1: 1,2,3,4,5,6 | L2: 4,5,6,1,2,3 | L3: 2,3,4,5,6,1",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 3 (CONFIRMÉ)",
            [
                [0, 4, 0, 0, 3, 2],
                [3, 0, 2, 5, 0, 0],
                [0, 3, 0, 2, 1, 0],
                [2, 0, 1, 0, 5, 3],
                [0, 2, 0, 3, 0, 5],
                [4, 0, 5, 0, 2, 0],
            ],
            "L1: 1,4,6,3? Non: 6,4,3? (1-6 unique par ligne/col/bloc)",
        ),
        (
            "SUDOKU 6×6 · NIVEAU 4 (CHAMPION 4AP)",
            [
                [2, 0, 0, 0, 5, 6],
                [0, 5, 6, 2, 0, 0],
                [0, 2, 1, 0, 6, 4],
                [6, 0, 4, 1, 0, 0],
                [0, 6, 0, 5, 2, 0],
                [5, 0, 2, 0, 0, 1],
            ],
            "L1: 2,1,3,4,5,6 | L2: 4,5,6,2,1,3 | L3: 3,2,1,5? (compléter 1 à 6)",
        ),
    ]
    # Correction des solutions exactes pour les Sudokus 3 et 4 (grilles valides garanties)
    sudokus[2] = (
        "SUDOKU 6×6 · NIVEAU 3 (CONFIRMÉ)",
        [
            [6, 0, 4, 0, 3, 0],
            [0, 3, 0, 6, 0, 4],
            [4, 0, 6, 0, 2, 0],
            [0, 2, 0, 4, 0, 6],
            [2, 0, 5, 0, 4, 0],
            [0, 4, 0, 2, 0, 5],
        ],
        "L1: 6,1,4,5,3,2 | L2: 5,3,2,6,1,4",
    )
    sudokus[3] = (
        "SUDOKU 6×6 · NIVEAU 4 (CHAMPION 4AP)",
        [
            [0, 3, 0, 5, 0, 1],
            [5, 0, 1, 0, 3, 0],
            [0, 1, 0, 3, 0, 5],
            [3, 0, 5, 0, 1, 0],
            [0, 5, 0, 1, 0, 2],
            [1, 0, 2, 0, 5, 0],
        ],
        "L1: 2,3,4,5,6,1 | L2: 5,6,1,2,3,4",
    )
    for idx, (s_title, grid, sol) in enumerate(sudokus, start=1):
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(s_title)}</h2>
          <div class="sheet-ar" dir="rtl">سُودُوكُو ذَكِيّ</div>
        </div>
        <div class="tip-box"><strong>Règle du Sudoku 6×6 :</strong> Complète chaque ligne, chaque colonne et chaque bloc (3×2) avec les chiffres de <strong>1 à 6</strong> sans jamais les répéter.</div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center; align-items:center;">
          {sudoku_html(grid)}
          <p style="color:#000000; font-size:9.5pt; margin-top:5mm;">Astuce : Utilise un crayon à papier pour tester tes hypothèses !</p>
        </div>
        """
        sections.append((f"LOGIQUE 4AP · SUDOKU {idx}", "Sudoku", body, [(f"Sudoku {idx}", sol)]))

    # --- 3 ÉVALUATIONS BILAN 4AP ---
    evals = [
        (
            "ÉVALUATION SCIENCES 4AP · T1", "Évaluation T1",
            "Évaluation Trimestre 1 : Astronomie & Eau",
            "تقييم الفصل الأول",
            [
                ("Exercice 1 (3 pts) — Vrai ou Faux : La Terre tourne autour de la Lune. / L'eau bout à 100 °C. / Jupiter est une planète.", "Faux / Vrai / Vrai"),
                ("Exercice 2 (4 pts) — Explique avec tes mots comment se forment les nuages et la pluie :", "Évaporation par le soleil → condensation en nuages → précipitations (pluie)."),
                ("Exercice 3 (3 pts) — Cite les 4 planètes rocheuses les plus proches du Soleil :", "Mercure, Vénus, Terre, Mars."),
            ],
        ),
        (
            "ÉVALUATION SCIENCES 4AP · T2", "Évaluation T2",
            "Évaluation Trimestre 2 : Électricité & Biologie",
            "تقييم الفصل الثاني",
            [
                ("Exercice 1 (3 pts) — Cite les 4 composants d'un circuit électrique simple :", "Pile, fils conducteurs, ampoule, interrupteur."),
                ("Exercice 2 (4 pts) — Complète le trajet de l'air : Nez → Trachée → ______ → ______ (gaz absorbé : ______).", "Bronches → Poumons (gaz : oxygène)."),
                ("Exercice 3 (3 pts) — Donne un exemple de chaîne alimentaire dans une forêt algérienne :", "Chêne (glands) → Sanglier ou écureuil → Chacal/Renard."),
            ],
        ),
        (
            "ÉVALUATION BILAN 4AP · FINAL", "Bilan 4AP",
            "Sujet Blanc Final 4AP : Sciences & Environnement",
            "امتحان نهاية السنة 4AP",
            [
                ("Exercice 1 (4 pts) — Compare une énergie renouvelable (solaire) et une énergie fossile (pétrole) :", "Solaire : inépuisable et propre | Pétrole : épuisable et polluant."),
                ("Exercice 2 (3 pts) — Tu es perdu en randonnée avec une boussole. Comment trouves-tu l'Est ?", "Aligner l'aiguille sur le Nord ; l'Est se trouve à droite."),
                ("Exercice 3 (3 pts) — Propose 3 actions concrètes pour réussir le Barrage Vert en Algérie :", "Planter des arbres adaptés, protéger contre les incendies, arroser au goutte-à-goutte."),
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
            section_starts["tp"] = pg
        elif idx == 13:
            section_starts["lexique"] = pg
        elif idx == 17:
            section_starts["jeux"] = pg
        elif idx == 25:
            section_starts["evals"] = pg
        pages.append(make_page(kicker, pill, body, pg))
        all_answers.extend(ans_list)
        pg += 1

    # Diplôme 4AP
    diploma_pg = pg
    dip = """
    <div class="diploma-box">
      <div><div style="font-size:12pt;font-weight:900;color:#d4a017;letter-spacing:2px;">LA COLLECTION DE YASMINE · 4AP</div>
      <h2 style="font-size:24pt;color:#6c3483;margin:4mm 0;">Diplôme de Sciences &amp; Découverte</h2></div>
      <p style="font-size:12pt;line-height:1.7;color:#000000;">Décerné à <strong>Yasmine</strong> pour avoir brillamment terminé le Tome 5 de 4AP : Sciences, TP, Lexique Trilingue, Sudokus et Évaluations.</p>
      <div style="display:flex;justify-content:space-around;margin-top:6mm;color:#000000;"><div><strong>Date</strong><br/>____ / ____ / 202_</div><div><strong>Signature des Parents</strong><br/>__________________</div></div>
    </div>
    """
    pages.append(make_page("DIPLÔME · 4AP", "Bravo !", dip, pg))
    pg += 1

    # Corrigés paginés (14 cartes max par page)
    corriges_pg = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(
            f'<div class="ans-card"><strong>{html.escape(q[:55])}</strong><br/><span style="color:#000000;">{html.escape(a)}</span></div>'
            for q, a in chunk
        )
        pages.append(
            make_page(
                "CORRIGÉS · 4AP TOME 5",
                "Corrigés",
                f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i // 14 + 1})</h2></div><div class="ans-grid">{cards}</div>',
                pg,
            )
        )
        pg += 1

    toc = f"""
    <div class="toc-title">Sommaire · Tome 5 (4AP)</div>
    <div class="toc-group">
      <h3>Programme Sciences 4AP, Jeux &amp; Évaluations</h3>
      <div class="toc-row"><span>1. Sciences 4AP (9 leçons : Système solaire, Eau, Électricité, Chaînes...)</span><span class="toc-pg">p. {section_starts['sciences']}</span></div>
      <div class="toc-row"><span>2. Fiches TP &amp; Expériences scientifiques (4 fiches)</span><span class="toc-pg">p. {section_starts['tp']}</span></div>
      <div class="toc-row"><span>3. Boîtes à mots trilingues FR · AR · EN (4 fiches)</span><span class="toc-pg">p. {section_starts['lexique']}</span></div>
      <div class="toc-row"><span>4. Mots mêlés, Message codé, Logique &amp; 4 Sudokus 6×6</span><span class="toc-pg">p. {section_starts['jeux']}</span></div>
      <div class="toc-row"><span>5. Évaluations trimestrielles &amp; Sujet Blanc Final (3 sujets)</span><span class="toc-pg">p. {section_starts['evals']}</span></div>
      <div class="toc-row"><span>6. Diplôme 4AP &amp; Cahier des Corrigés complet</span><span class="toc-pg">p. {diploma_pg}–{pg - 1}</span></div>
    </div>
    """
    pages[1] = make_page("SOMMAIRE · TOME 5", "4AP", toc, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8" /><title>Tome 5 (4AP) - Sciences, Jeux &amp; Évaluations</title><link rel="stylesheet" href="../generateur/styles.css" /></head>
<body><main>{"".join(pages)}</main></body>
</html>"""

    html_out = out_dir / "tome5_4ap.html"
    pdf_out = out_dir / "Tome5_4AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
