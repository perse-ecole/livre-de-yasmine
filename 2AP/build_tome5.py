"""Générateur complet et enrichi du Tome 5 (2AP) : Je découvre, je joue, je crée (~58 pages A4)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def img_uri(filename: str) -> str:
    return f"../assets/illustrations_2AP/tome5/{filename}"


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome5">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 2AP · Tome 5</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def build_science_pages(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    lessons = [
        ("Trimestre 1", "Les 5 sens et mon corps", "الْحَوَاسُّ الْخَمْسُ", "La vue (les yeux), l'ouïe (les oreilles), l'odorat (le nez), le goût (la langue) et le toucher (la peau).", "Relie chaque sens à son organe : entendre -> ___ · sentir -> ___ · voir -> ___", "oreilles · nez · yeux"),
        ("Trimestre 1", "Mon squelette et mes dents", "الْعِظَامُ وَالْأَسْنَانُ", "Le squelette soutient notre corps (206 os). Les dents servent à couper et mâcher : il faut les brosser après chaque repas.", "Pourquoi faut-il se brosser les dents le soir avant de dormir ?", "Pour éviter les caries et garder des dents saines."),
        ("Trimestre 1", "L'alimentation saine et l'hygiène", "التَّغْذِيَةُ الصِّحِّيَةُ", "Mange des fruits, des légumes, du lait, du pain, des dattes et bois beaucoup d'eau. Évite l'excès de sucre.", "Classe en sain / à limiter : pomme · bonbons · eau · dattes", "Sain: pomme, eau, dattes | À limiter: bonbons"),
        ("Trimestre 1", "La germination de la graine", "إِنْبَاتُ الْبَذْرَةِ", "Une graine contient une minuscule plante endormie. Avec de l'eau, de la chaleur et de la terre, elle germe !", "Mets dans l'ordre : feuille · racine · graine · tige", "graine -> racine -> tige -> feuille"),
        ("Trimestre 2", "Les besoins des plantes vertes", "حَاجَاتُ النَّبَاتِ", "Pour grandir, une plante verte a besoin de quatre choses : eau, lumière du soleil, air et sels minéraux de la terre.", "Que se passe-t-il si on place une plante dans un placard noir sans lumière ?", "Elle jaunit et s'affaiblit."),
        ("Trimestre 2", "Les animaux et leur alimentation", "تَغْذِيَةُ الْحَيَوَانَاتِ", "Herbivores (vache, mouton, gazelle) mangent des plantes ; carnivores (lion, aigle) mangent de la viande ; omnivores (ours) mangent des deux.", "Classe : mouton · lion · gazelle · aigle · chameau", "Herbivores: mouton, gazelle, chameau | Carnivores: lion, aigle"),
        ("Trimestre 2", "La chaîne alimentaire dans la nature", "السِّلْسِلَةُ الْغِذَائِيَّةُ", "Dans la nature, les êtres vivants dépendent les uns des autres : herbe -> sauterelle -> oiseau -> renard.", "Complète : feuille verte -> chenille -> ___", "oiseau / hérisson"),
        ("Trimestre 2", "L'eau et ses 3 états", "حَالَاتُ الْمَاءِ الثَّلَاثُ", "L'eau existe sous 3 formes : solide (glace à 0 °C), liquide (eau du robinet) et gazeuse (vapeur quand elle bout).", "À quelle température l'eau gèle-t-elle ?", "À 0 °C."),
        ("Trimestre 3", "L'air et le vent autour de nous", "الْهَوَاءُ وَالرِّيَاحُ", "On ne voit pas l'air, mais il est partout ! Le vent est de l'air qui se déplace : il fait tourner les éoliennes et gonfle les voiles.", "Cite deux preuves que l'air existe autour de nous.", "Le vent fait bouger les feuilles, on respire, le ballon se gonfle."),
        ("Trimestre 3", "Les aimants et les métaux", "الْمِغْنَاطِيسُ", "Un aimant attire les objets en fer ou en acier (trombone, clou), mais n'attire pas le bois, le plastique ni le papier.", "Entoure ce que l'aimant attire : clé en fer · gomme · règle en bois · clou", "clé en fer · clou"),
        ("Trimestre 3", "L'ombre et la lumière", "الظِّلُّ وَالضَّوْءُ", "Quand la lumière du soleil ou d'une lampe rencontre un objet opaque, elle crée une ombre derrière lui.", "À quel moment de la journée ton ombre est-elle la plus courte ?", "À midi, quand le soleil est haut."),
        ("Trimestre 3", "Protéger la planète et recycler", "حِمَايَةُ الْبِيئَةِ", "Trier les déchets (papier, plastique, verre), économiser l'eau et planter des arbres protège la Terre.", "Cite deux gestes simples que tu fais pour protéger la nature.", "Ne pas jeter par terre, fermer le robinet, trier les déchets."),
    ]
    pages = []
    answers = []
    for i, (trim, title, ar, tip, q, a) in enumerate(lessons):
        pg = start_pg + i
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Sciences {i+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Je retiens :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:28mm;">Réponse :</div>
        </div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Expérience ou observation à la maison :</span></div>
          <div class="work-area" style="min-height:36mm;">Ce que j'ai observé :</div>
        </div>
        """
        pages.append(make_page("SCIENCES & ÉVEIL · التَّرْبِيَةُ الْعِلْمِيَّةُ", trim, body, pg))
        answers.append((f"Sciences {i+1} (p.{pg})", a))
    return pages, answers


def build_algeria_pages(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    lessons = [
        ("Mon pays, l'Algérie & son drapeau", "بِلَادِي الْجَزَائِرُ", "L'Algérie est le plus grand pays d'Afrique. Sa capitale est Alger. Notre drapeau est vert (espérance), blanc (paix) avec un croissant et une étoile rouges.", "Quelles sont les trois couleurs du drapeau algérien ?", "Vert, blanc et rouge."),
        ("Les grandes régions d'Algérie", "مَنَاطِقُ الْجَزَائِرِ", "Au nord : la côte méditerranéenne et le Tell fertile. Au centre : les Hauts-Plateaux. Au sud : le grand Sahara et ses oasis.", "Dans quelle région se trouvent les grandes dunes de sable et les oasis ?", "Dans le Sahara (Sud)."),
        ("Alger, la capitale blanche", "الْجَزَائِرُ الْعَاصِمَةُ", "Alger (« El-Bahdja ») possède la célèbre Casbah historique, le Jardin d'Essai du Hamma et le Mémorial du Martyr (Maqam Echahid).", "Cite deux lieux célèbres d'Alger.", "La Casbah, le Jardin d'Essai, Maqam Echahid."),
        ("Constantine et Tlemcen", "قَسَنْطِينَةُ وَتِلِمْسَانُ", "Constantine est la « ville des ponts suspendus » au-dessus du Rhummel. Tlemcen est la « perle du Maghreb » célèbre pour ses monuments et ses cascades.", "Quel est le surnom de Constantine ?", "La ville des ponts suspendus."),
        ("Oran et Béjaïa sur la côte", "وَهْرَانُ وَبِجَايَةُ", "Oran brille par son front de mer, sa mosquée et le fort de Santa Cruz. Béjaïa offre le parc naturel de Gouraya et les falaises du Cap Carbon.", "Sur quelle mer donnent Oran et Béjaïa ?", "La mer Méditerranée."),
        ("Ghardaïa et le Grand Hoggar", "غَرْدَايَةُ وَالْهُقَّارُ", "Ghardaïa et la vallée du M'zab sont célèbres pour leur architecture traditionnelle. Tamanrasset abrite le massif du Hoggar et le mont Tahat (plus haut sommet).", "Quel est le plus haut sommet d'Algérie ?", "Le mont Tahat (dans le Hoggar)."),
        ("Nos fêtes nationales", "أَعْيَادُنَا الْوَطَنِيَّةُ", "Le 1er Novembre (déclenchement de la Révolution de 1954) et le 5 Juillet (fête de l'Indépendance en 1962) rappellent le courage de nos héros.", "Que célèbre-t-on le 5 Juillet en Algérie ?", "La fête de l'Indépendance (1962)."),
        ("Patrimoine, artisanat & citoyenneté", "تُرَاثُنَا وَمُوَاطَنَتُنَا", "Nos richesses : dattes Deglet Nour, huile d'olive, poterie de Kabylie, tapis de Ghardaïa, couscous. Être bon citoyen, c'est respecter l'école, les aînés et la nature.", "Cite deux trésors de l'artisanat ou de la cuisine algérienne.", "Couscous, dattes Deglet Nour, poterie, tapis..."),
    ]
    pages = []
    answers = []
    for i, (title, ar, tip, q, a) in enumerate(lessons):
        pg = start_pg + i
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
        <div class="tip-box"><b>Découverte :</b> {html.escape(tip)}</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:28mm;">Réponse :</div>
        </div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Écris ce que tu aimerais visiter ou découvrir dans cette région :</span></div>
          <div class="work-area" style="min-height:28mm;">Mon carnet de voyage :</div>
        </div>
        """
        pages.append(make_page("MON PAYS, L'ALGÉRIE · وَطَنِي الْجَزَائِرُ", "Culture 2AP", body, pg))
        answers.append((f"Algérie {i+1} (p.{pg})", a))
    return pages, answers


def build_trilingual_boxes(start_pg: int) -> list[str]:
    themes = [
        ("À l'école", [("Cahier", "دَفْتَرٌ", "Notebook"), ("Crayon", "قَلَمُ رَصَاصٍ", "Pencil"), ("Règle", "مِسْطَرَةٌ", "Ruler"), ("Livre", "كِتَابٌ", "Book"), ("Tableau", "سَبُّورَةٌ", "Board"), ("École", "مَدْرَسَةٌ", "School")]),
        ("La nature", [("Soleil", "شَمْسٌ", "Sun"), ("Lune", "قَمَرٌ", "Moon"), ("Arbre", "شَجَرَةٌ", "Tree"), ("Fleur", "زَهْرَةٌ", "Flower"), ("Mer", "بَحْرٌ", "Sea"), ("Montagne", "جَبَلٌ", "Mountain")]),
        ("Les animaux", [("Chat", "قِطٌّ", "Cat"), ("Oiseau", "عُصْفُورٌ", "Bird"), ("Cheval", "حِصَانٌ", "Horse"), ("Mouton", "خَرُوفٌ", "Sheep"), ("Lion", "أَسَدٌ", "Lion"), ("Poisson", "سَمَكَةٌ", "Fish")]),
        ("Aliments sains", [("Eau", "مَاءٌ", "Water"), ("Lait", "حَلِيبٌ", "Milk"), ("Pain", "خُبْزٌ", "Bread"), ("Dattes", "تَمْرٌ", "Dates"), ("Pomme", "تُفَّاحَةٌ", "Apple"), ("Miel", "عَسَلٌ", "Honey")]),
        ("La maison", [("Porte", "بَابٌ", "Door"), ("Fenêtre", "نَافِذَةٌ", "Window"), ("Table", "طَاوِلَةٌ", "Table"), ("Chaise", "كُرْسِيٌّ", "Chair"), ("Lit", "سَرِيرٌ", "Bed"), ("Cuisine", "مَطْبَخٌ", "Kitchen")]),
        ("Les métiers", [("Médecin", "طَبِيبٌ", "Doctor"), ("Enseignant", "مُعَلِّمٌ", "Teacher"), ("Boulanger", "خَبَّازٌ", "Baker"), ("Pilote", "طَيَّارٌ", "Pilot"), ("Ingénieur", "مُهَنْدِسٌ", "Engineer"), ("Jardinier", "بُسْتَانِيٌّ", "Gardener")]),
        ("Les couleurs", [("Rouge", "أَحْمَرُ", "Red"), ("Vert", "أَخْضَرُ", "Green"), ("Bleu", "أَزْرَقُ", "Blue"), ("Jaune", "أَصْفَرُ", "Yellow"), ("Blanc", "أَبْيَضُ", "White"), ("Noir", "أَسْوَدُ", "Black")]),
        ("Les saisons", [("Printemps", "الرَّبِيعُ", "Spring"), ("Été", "الصَّيْفُ", "Summer"), ("Automne", "الْخَرِيفُ", "Autumn"), ("Hiver", "الشِّتَاءُ", "Winter"), ("Pluie", "مَطَرٌ", "Rain"), ("Nuage", "سَحَابَةٌ", "Cloud")]),
    ]
    pages = []
    for i in range(0, len(themes), 2):
        pg = start_pg + (i // 2)
        blocks = ""
        for t_title, words in themes[i : i + 2]:
            items = "".join(
                f'<div class="lex-item"><b>{fr}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{en}</i></div>'
                for fr, ar, en in words
            )
            blocks += f'<div class="lexicon-box"><div class="lexicon-title">{t_title}</div><div class="lexicon-grid">{items}</div></div>'
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Boîtes à mots trilingues ({(i//2)+1})</h2><span class="sheet-title-ar ar">مُفْرَدَاتٌ بِثَلَاثِ لُغَاتٍ</span></div>
        <div class="tip-box">Lis chaque mot en français, en arabe et en anglais, puis entraîne-toi à les épeler !</div>
        {blocks}
        """
        pages.append(make_page("BOÎTES À MOTS TRILINGUES", "Vocabulaire", body, pg))
    return pages


def build_games_pages(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    pages = []
    answers = []

    # 3 Mots mêlés
    grids = [
        ("Mots mêlés — La Nature", ["SOLEIL", "LUNE", "ARBRE", "FLEUR", "EAU"], [
            "S O L E I L A R", "F L E U R B M L", "A R B R E X E U", "K E A U T P N N", "P V I N O S T E"
        ]),
        ("Mots mêlés — L'École", ["LIVRE", "STYLO", "ECOLE", "REGLE", "SAC"], [
            "E C O L E S A C", "L I V R E M P R", "S T Y L O K N E", "D R E G L E T G", "M A T H S A P L"
        ]),
        ("Mots mêlés — L'Algérie", ["ALGER", "ORAN", "SAHARA", "ATLAS", "OASIS"], [
            "A L G E R O A S", "O R A N T L A S", "S A H A R A K I", "M E R B E L A S", "O A S I S P N E"
        ]),
    ]
    for i, (title, words, rows) in enumerate(grids):
        pg = start_pg + i
        trs = "".join("<tr>" + "".join(f"<td>{ch}</td>" for ch in r.split()) + "</tr>" for r in rows)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">كَلِمَاتٌ مُتَقَاطِعَةٌ</span></div>
        <div class="tip-box">Retrouve et entoure ces mots cachés : <b>{' · '.join(words)}</b></div>
        <div class="ex-card" style="text-align:center;"><table class="word-grid">{trs}</table></div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">★</span><span class="ex-consigne">Écris une phrase avec deux de ces mots :</span></div>
          <div class="work-area" style="min-height:22mm;">Ma phrase :</div>
        </div>
        """
        pages.append(make_page("JEUX DE MOTS · MOTS MÊLÉS", "Jeux", body, pg))
        answers.append((f"{title} (p.{pg})", ", ".join(words)))

    # 3 Mots à compléter (une case par lettre)
    crosswords = [
        ("Mots à compléter — Les Animaux", [
            ("1. (4 lettres) : Il miaule et aime le lait.", 4),
            ("2. (4 lettres) : Le roi des animaux.", 4),
            ("3. (7 lettres) : Il vit dans le désert avec une bosse.", 7),
            ("4. (6 lettres) : Il chante dans les arbres.", 6),
        ], "1:CHAT | 2:LION | 3:CHAMEAU | 4:OISEAU"),
        ("Mots à compléter — À la Maison", [
            ("1. (3 lettres) : On y dort.", 3),
            ("2. (5 lettres) : On l'ouvre pour entrer.", 5),
            ("3. (5 lettres) : On y pose les cahiers.", 5),
            ("4. (6 lettres) : On s'assoit dessus.", 6),
        ], "1:LIT | 2:PORTE | 3:TABLE | 4:CHAISE"),
        ("Mots à compléter — En Anglais", [
            ("1. Traduis « Soleil » (3 lettres).", 3),
            ("2. Traduis « Chat » (3 lettres).", 3),
            ("3. Traduis « Livre » (4 lettres).", 4),
            ("4. Traduis « Eau » (5 lettres).", 5),
        ], "1:SUN | 2:CAT | 3:BOOK | 4:WATER"),
    ]
    for i, (title, clues, sol) in enumerate(crosswords):
        pg = start_pg + 3 + i
        clue_cards = "".join(
            f'<div style="margin-bottom:4mm;"><b>{html.escape(c)}</b>'
            f'<div style="display:flex;gap:2.5mm;margin-top:2mm;">'
            + "".join('<span style="display:inline-block;width:9mm;height:9mm;border:1.5px solid #000;border-radius:1.5mm;background:#fff;"></span>' for _ in range(n_letters))
            + "</div></div>"
            for c, n_letters in clues
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">أَكْمِلِ الْكَلِمَاتِ</span></div>
        <div class="tip-box">Trouve le mot exact correspondant à chaque définition et écris une lettre dans chaque case.</div>
        <div class="ex-card" style="margin-bottom:0;">{clue_cards}</div>
        """
        pages.append(make_page("JEUX DE MOTS · MOTS À COMPLÉTER", "Jeux", body, pg))
        answers.append((f"{title} (p.{pg})", sol))

    # 4 Sudokus 4x4 progressifs (tous vérifiés avec règle 2x2)
    sudokus = [
        ("Sudoku 4×4 — Grille 1", [["1","","3",""],["","4","","2"],["2","","4",""],["","3","","1"]], "L1:1,2,3,4 | L2:3,4,1,2 | L3:2,1,4,3 | L4:4,3,2,1"),
        ("Sudoku 4×4 — Grille 2", [["2","4","",""],["1","3","","4"],["","2","4",""],["","1","",""]], "L1:2,4,1,3 | L2:1,3,2,4 | L3:3,2,4,1 | L4:4,1,3,2"),
        ("Sudoku 4×4 — Grille 3", [["","","2","1"],["","","3",""],["2","","4",""],["3","4","","2"]], "L1:4,3,2,1 | L2:1,2,3,4 | L3:2,1,4,3 | L4:3,4,1,2"),
        ("Sudoku 4×4 — Grille 4", [["3","","",""],["4","","3","1"],["","3","4",""],["","4","1",""]], "L1:3,1,2,4 | L2:4,2,3,1 | L3:1,3,4,2 | L4:2,4,1,3"),
    ]
    for i, (title, grid, sol) in enumerate(sudokus):
        pg = start_pg + 6 + i
        trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in grid)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">سُودُوكُو لِلْأَذْكِيَاءِ</span></div>
        <div class="tip-box">Chaque ligne, chaque colonne et <b>chaque petit carré 2×2</b> doit contenir les chiffres <b>1, 2, 3 et 4</b> une seule fois !</div>
        <div class="ex-card" style="padding:8mm; text-align:center;"><table class="sudoku-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX DE LOGIQUE · SUDOKU", "Logique", body, pg))
        answers.append((f"{title} (p.{pg})", sol))

    # 2 Messages secrets
    secrets = [
        ("Message secret n°1 (Code A=1, B=2, C=3...)", "Décode : 2-18-1-22-15 / 25-1-19-13-9-14-5 ! (E=5, I=9, M=13, N=14, O=15, R=18, S=19, V=22, Y=25)", "BRAVO YASMINE !"),
        ("Message secret n°2 (Miroir & Découverte)", "Lis à l'envers : ! EIRÉGLA'L EMIA'J", "J'AIME L'ALGÉRIE !"),
    ]
    for i, (title, clue, sol) in enumerate(secrets):
        pg = start_pg + 10 + i
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">رَسَائِلُ سِرِّيَّةٌ</span></div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">🔑</span><span class="ex-consigne">{html.escape(clue)}</span></div>
          <div class="work-area" style="min-height:28mm;">Message décodé :</div>
        </div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">✎</span><span class="ex-consigne">Invente ton propre message secret pour un ami :</span></div>
          <div class="work-area" style="min-height:28mm;">Mon message codé :</div>
        </div>
        """
        pages.append(make_page("MESSAGES SECRETS", "Jeux", body, pg))
        answers.append((f"Message secret {i+1} (p.{pg})", sol))

    return pages, answers


def build_adventure_pages(start_pg: int) -> list[str]:
    steps = [
        ("Le Secret du Jardin d'Oran — Étape 1", "Tu te promènes dans le jardin fleuri de ton grand-père à Oran. Sous un oranger, tu découvres une petite boîte sculptée contenant une énigme : « Pour ouvrir le coffre de la sagesse, observe et choisis avec soin ! »", "Choix : Un sentier mène au vieux puits (A) et un autre à la petite bibliothèque du jardin (B). Que choisis-tu et pourquoi ?"),
        ("Le Secret du Jardin d'Oran — Étape 2", "Près du puits, tu comptes 3 rangées de 5 galets bleus (15 galets) et tu trouves une clé dorée ! Sur une pierre est gravée une suite : 10, 20, 30, __, 50.", "Complète la suite puis explique comment tu continues ton chemin :"),
        ("Le Secret du Jardin d'Oran — Étape 3", "Dans la bibliothèque du jardin, tu ouvres un beau livre sur les savants musulmans (Ibn al-Haytham et Al-Khwarizmi). Un marque-page indique : « Cherche la boussole près du rosier ! »", "Décris ce que tu trouves sous le rosier en 2 ou 3 phrases :"),
        ("Le Secret du Jardin d'Oran — Dénouement", "Grâce à ta clé dorée, ta boussole et ta patience, le coffre s'ouvre doucement ! À l'intérieur brille un beau carnet neuf, des crayons et un panier de dattes Deglet Nour à partager avec ta famille.", "Écris la fin de ton aventure et ce que tu offres à tes proches :"),
    ]
    pages = []
    for i, (title, story, prompt) in enumerate(steps):
        pg = start_pg + i
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">مُغَامَرَتِي التَّفَاعُلِيَّةُ</span></div>
        <div class="chapter-card"><p class="chapter-text">{html.escape(story)}</p></div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">★</span><span class="ex-consigne">{html.escape(prompt)}</span></div>
          <div class="work-area" style="min-height:42mm;">Mon histoire :</div>
        </div>
        """
        pages.append(make_page("AVENTURE DONT TU ES L'HÉROÏNE", "Création", body, pg))
    return pages


def build_passport_and_diploma(start_pg: int) -> list[str]:
    p1_body = """
    <div class="sheet-title-row"><h2 class="sheet-title">Mon Passeport de Lecture (2AP)</h2><span class="sheet-title-ar ar">جَوَازُ الْمُطَالَعَةِ</span></div>
    <div class="tip-box">Coche chaque Tome terminé et note ton livre ou ta sourate préférée de l'année !</div>
    <div class="ex-card">☐ <b>Tome 1</b> : Mathématiques et Écriture (T1–T3)<div class="work-area" style="min-height:14mm;">Mon avis :</div></div>
    <div class="ex-card">☐ <b>Tome 2</b> : Mes Grandes Aventures & Français<div class="work-area" style="min-height:14mm;">Mon histoire préférée :</div></div>
    <div class="ex-card">☐ <b>Tome 3</b> : Mes Bibliothèques Arabe et Anglaise<div class="work-area" style="min-height:14mm;">Ce que j'ai appris :</div></div>
    <div class="ex-card">☐ <b>Tome 4</b> : إِسْلَامِي وَتَارِيخُهُ (Coran, Sîra & Pratique)<div class="work-area" style="min-height:14mm;">Ma sourate préférée :</div></div>
    <div class="ex-card" style="margin-bottom:0;">☐ <b>Tome 5</b> : Je découvre, je joue, je crée<div class="work-area" style="min-height:14mm;">Mon jeu préféré :</div></div>
    """
    p1 = make_page("PASSEPORT DE RÉUSSITE", "Bilan 2AP", p1_body, start_pg)

    p2_body = """
    <div class="diploma-box">
      <div>
        <div class="ar" style="font-size:18pt; color:var(--tome-primary); font-weight:700;">شَهَادَةُ نَجَاحٍ وَتَفَوُّقٍ</div>
        <h2 style="font-size:24pt; color:var(--tome-primary); margin:2mm 0;">DIPLÔME DE RÉUSSITE · 2AP</h2>
        <p style="color:var(--text-muted); font-weight:700;">La Collection de Yasmine — عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</p>
      </div>
      <div style="font-size:13pt; line-height:1.9;">
        Ce diplôme est décerné avec fierté à :<br/>
        <span style="display:inline-block; width:110mm; border-bottom:2px solid var(--tome-primary); height:9mm; margin:3mm 0;"></span><br/>
        pour avoir accompli avec courage, curiosité et sérieux<br/>
        l'ensemble des <b>5 Tomes de la 2e Année Primaire (2AP)</b>.<br/>
        <b style="color:var(--tome-accent);">Félicitations ! En route vers la 3AP !</b>
      </div>
      <div style="display:flex; justify-content:space-around; font-size:10pt; font-weight:800; color:var(--text-muted);">
        <span>Date : ____ / ____ / 20____</span>
        <span>Signature des parents : ______________</span>
      </div>
    </div>
    """
    p2 = make_page("DIPLÔME OFFICIEL · 2AP", "Bravo !", p2_body, start_pg + 1)
    return [p1, p2]


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    pages = []
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(
            f'<div class="ans-card"><strong>{html.escape(lbl)}</strong><br/>{html.escape(val)}</div>'
            for lbl, val in chunk
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2><span class="sheet-title-ar ar">دَفْتَرُ التَّصْحِيحِ</span></div>
        <div class="tip-box">Corrigés des fiches de sciences, Algérie, jeux de mots, sudokus et énigmes.</div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · TOME 5", "Corrigés", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = f"""
    <section class="page cover-page tome5">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 5 · 2AP · DÉCOUVERTE & JEUX</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Je découvre, je joue, je crée</h2>
        <div class="cover-badges">
          <span class="badge">12 fiches Sciences · 8 fiches Algérie</span>
          <span class="badge">Mots mêlés, croisés & Sudokus</span>
          <span class="badge badge-accent">Aventure, Diplôme & Corrigés</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome5.jpg')}" alt="Yasmine explorant la nature et les jeux" />
        </div>
        <p class="cover-desc">12 fiches de sciences (T1–T3), 8 fiches sur l'Algérie, 4 pages trilingues, 12 pages de jeux et logique, aventure interactive, passeport, diplôme et corrigés.</p>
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
    pg_sci = pg
    sci_p, sci_a = build_science_pages(pg)
    pages.extend(sci_p)
    all_answers.extend(sci_a)
    pg += len(sci_p)

    pg_alg = pg
    alg_p, alg_a = build_algeria_pages(pg)
    pages.extend(alg_p)
    all_answers.extend(alg_a)
    pg += len(alg_p)

    pg_tri = pg
    tri_p = build_trilingual_boxes(pg)
    pages.extend(tri_p)
    pg += len(tri_p)

    pg_gam = pg
    gam_p, gam_a = build_games_pages(pg)
    pages.extend(gam_p)
    all_answers.extend(gam_a)
    pg += len(gam_p)

    pg_adv = pg
    adv_p = build_adventure_pages(pg)
    pages.extend(adv_p)
    pg += len(adv_p)

    pg_dip = pg
    dip_p = build_passport_and_diploma(pg)
    pages.extend(dip_p)
    pg += len(dip_p)

    pg_ans = pg
    ans_p = build_answers_pages(pg, all_answers)
    pages.extend(ans_p)
    pg += len(ans_p)

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 5 (2AP)</h2>
    <p class="toc-intro">Explore les sciences et notre beau pays l'Algérie, relève des défis de logique et décroche ton diplôme de 2AP !</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Découvertes : Sciences & Algérie</span><span>p. {pg_sci}</span></div>
      <div class="toc-row"><span>Sciences et éveil (12 fiches complètes T1–T3)</span><span class="toc-pg">p. {pg_sci}</span></div>
      <div class="toc-row"><span>Mon pays, l'Algérie : régions, villes, fêtes et patrimoine (8 fiches)</span><span class="toc-pg">p. {pg_alg}</span></div>
      <div class="toc-row"><span>Boîtes à mots trilingues (8 thèmes : Français · العربية · English)</span><span class="toc-pg">p. {pg_tri}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Jeux, Aventure, Diplôme & Corrigés</span><span>p. {pg_gam}</span></div>
      <div class="toc-row"><span>Mots mêlés, Mots croisés, Sudokus 4×4 et Messages secrets (12 pages)</span><span class="toc-pg">p. {pg_gam}</span></div>
      <div class="toc-row"><span>L'aventure dont tu es l'héroïne (Le Jardin d'Oran, 4 étapes)</span><span class="toc-pg">p. {pg_adv}</span></div>
      <div class="toc-row"><span>Passeport de lecture & Diplôme officiel 2AP</span><span class="toc-pg">p. {pg_dip}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "2AP · Tome 5", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 5 (2AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "2AP"
    html_out = out_dir / "tome5_2ap.html"
    pdf_out = out_dir / "Tome5_2AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
