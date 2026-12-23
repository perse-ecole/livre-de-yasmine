"""Module Lot 2 : Interlignes Seyès/Arabe, Grammaire progressive (classes de mots) & Dictées 3 langues (1AP → 5AP)."""
from __future__ import annotations

import html
import re


def upgrade_writing_rulings(html_text: str, default_rtl: bool = False) -> str:
    """Remplace les anciens .work-area par .seyes-area (FR/EN) ou .ar-line-area (AR) selon le contexte."""
    def _repl(m: re.Match[str]) -> str:
        full = m.group(0)
        start = m.start()
        ctx = html_text[max(0, start - 350) : start]
        is_rtl = default_rtl or ('dir="rtl"' in ctx and 'dir="ltr"' not in ctx[-80:])
        target_cls = "ar-line-area" if is_rtl else "seyes-area"
        return full.replace("work-area", target_cls)

    return re.sub(r'<div class="work-area"[^>]*>', _repl, html_text)


def _page_wrap(tome_cls: str, kicker: str, pill: str, level: str, tome_num: int, body_html: str, pg: int, rtl: bool = False) -> str:
    d = ' dir="rtl"' if rtl else ""
    align = "text-align:right;" if rtl else ""
    return f"""
    <section class="page {tome_cls}"{d}>
      <div class="page-header"{d}>
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column; {align}">
        {body_html}
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · {level} · Tome {tome_num}</span><span class="page-num">{pg}</span></div>
    </section>
    """


def build_grammaire_pages(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Construit 2 à 3 fiches visuelles de Grammaire (classes grammaticales) par niveau."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    if level == "1AP":
        specs = [
            ("Trimestre 2", "Grammaire 1AP : Nom propre et Nom commun",
             "Un <strong>nom propre</strong> commence par une majuscule (Yasmine, Alger). Un <strong>nom commun</strong> désigne une chose ou un animal (chat, pomme).",
             ["Yasmine", "chat", "Alger", "table", "Amine", "pomme"],
             ["Noms propres", "Noms communs"],
             "Entoure les noms communs : <b>un livre · Sami · une fleur · Oran · un vélo</b>",
             "Noms propres : Yasmine, Alger, Amine | Noms communs : chat, table, pomme | livre, fleur, vélo"),
            ("Trimestre 3", "Grammaire 1AP : Les petits déterminants (un, une, le, la)",
             "Devant un nom masculin on écrit <b>un / le</b>. Devant un nom féminin on écrit <b>une / la</b>.",
             ["un", "une", "le", "la", "maison", "soleil"],
             ["Déterminants", "Noms"],
             "Complète : ___ lune · ___ cahier · ___ tortue · ___ ballon",
             "Déterminants : un, une, le, la | la lune, un cahier, la tortue, un ballon"),
        ]
    elif level == "2AP":
        specs = [
            ("Trimestre 1", "Grammaire 2AP : Le Déterminant, le Nom et le Verbe",
             '<span style="background:#dbeafe;padding:0.5mm 2mm;border-radius:4px;font-weight:800;">Déterminant</span> (le, la, un, une) + '
             '<span style="background:#dcfce7;padding:0.5mm 2mm;border-radius:4px;font-weight:800;">Nom</span> (chat, jardin) + '
             '<span style="background:#fef3c7;padding:0.5mm 2mm;border-radius:4px;font-weight:800;">Verbe</span> (mange, court).',
             ["une", "chante", "école", "le", "dessine", "jardin"],
             ["Déterminants", "Noms", "Verbes"],
             "Entoure le verbe dans chaque phrase : <b>1) Yasmine lit un conte. &nbsp;|&nbsp; 2) Le chat dort.</b>",
             "Dét : une, le | Noms : école, jardin | Verbes : chante, dessine | lit, dort"),
            ("Trimestre 2", "Grammaire 2AP : Reconnaître le Nom et le Verbe",
             "Le <strong>verbe</strong> indique l'action (il peut se conjuguer : il marche / nous marchons). Le <strong>nom</strong> désigne une personne, un animal ou un objet.",
             ["des", "galope", "cheval", "les", "arrose", "fleur"],
             ["Déterminants", "Noms", "Verbes"],
             "Complète avec un verbe (<b>prépare / joue / brille</b>) : Le soleil ____. Maman ____ le goûter.",
             "Dét : des, les | Noms : cheval, fleur | Verbes : galope, arrose | brille, prépare"),
            ("Trimestre 3", "Grammaire 2AP : Synthèse des classes de mots",
             "Dans une phrase, chaque mot a une nature : <b>Déterminant</b> (mon, ton, les), <b>Nom</b> (ami, livre), <b>Verbe</b> (écrit, sourit).",
             ["mon", "saute", "lapin", "ces", "raconte", "histoire"],
             ["Déterminants", "Noms", "Verbes"],
             "Écris une phrase simple avec <b>1 déterminant + 1 nom + 1 verbe</b> sur les lignes ci-dessous :",
             "Dét : mon, ces | Noms : lapin, histoire | Verbes : saute, raconte"),
        ]
    elif level == "3AP":
        specs = [
            ("Trimestre 1", "Grammaire 3AP : Déterminant, Nom, Verbe & Adjectif",
             "L'<strong>adjectif qualificatif</strong> précise comment est le nom : une <b>grande</b> maison, un <b>petit</b> chat <b>noir</b>.",
             ["petite", "chante", "maison", "une", "rapide", "renard"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Souligne l'adjectif : <b>La mer bleue brille sous le soleil chaud.</b>",
             "Dét : une | Noms : maison, renard | Verbe : chante | Adj : petite, rapide | bleue, chaud"),
            ("Trimestre 2", "Grammaire 3AP : Accorder l'adjectif avec le nom",
             "L'adjectif s'accorde en genre (masculin/féminin) et en nombre (singulier/pluriel) : des fleurs <b>blanches</b>.",
             ["des", "belles", "oiseaux", "volent", "joyeux", "arbres"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Accorde l'adjectif : <b>une robe (vert) → ________ &nbsp;|&nbsp; des cahiers (neuf) → ________</b>",
             "Dét : des | Noms : oiseaux, arbres | Verbe : volent | Adj : belles, joyeux | verte, neufs"),
            ("Trimestre 3", "Grammaire 3AP : Manipuler la phrase et les classes",
             "Remplace le nom par un pronom (<b>il, elle, ils, elles</b>) et vérifie l'accord du verbe.",
             ["nous", "écrivons", "lettre", "longue", "cette", "lisons"],
             ["Déterminants / Pronoms", "Noms", "Verbes", "Adjectifs"],
             "Réécris au pluriel : <b>Le petit élève lit une belle histoire.</b>",
             "Dét/Pron : nous, cette | Noms : lettre | Verbes : écrivons, lisons | Adj : longue | Les petits élèves lisent de belles histoires."),
        ]
    elif level == "4AP":
        specs = [
            ("Trimestre 1", "Grammaire 4AP : Nature et Fonction (Sujet & Verbe)",
             "La <b>nature</b> d'un mot ne change jamais (nom, verbe, adjectif). Sa <b>fonction</b> est son rôle dans la phrase (Sujet : qui fait l'action ?).",
             ["attentif", "observe", "astronome", "les", "brillent", "étoiles"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Souligne le <b>Sujet</b> et entoure le <b>Verbe</b> : <b>Chaque soir, la jeune Yasmine lit son roman.</b>",
             "Dét : les | Noms : astronome, étoiles | Verbes : observe, brillent | Adj : attentif | Sujet : la jeune Yasmine, Verbe : lit"),
            ("Trimestre 2", "Grammaire 4AP : Le Complément d'Objet Direct (COD)",
             "Le <b>COD</b> répond à la question « qui ? » ou « quoi ? » posée après le verbe : Amine prépare <b>son cartable</b>.",
             ["prépare", "lourd", "cartable", "son", "range", "cahiers"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Complète avec un COD : <b>Le boulanger cuit ______. &nbsp;|&nbsp; Yasmine écrit ______.</b>",
             "Dét : son | Noms : cartable, cahiers | Verbes : prépare, range | Adj : lourd | du pain / une lettre"),
            ("Trimestre 3", "Grammaire 4AP : Les compléments circonstanciels (Lieu / Temps)",
             "Le <b>CCL</b> répond à « où ? » et le <b>CCT</b> répond à « quand ? » : <b>Demain</b> (CCT), nous irons <b>au musée</b> (CCL).",
             ["demain", "visiterons", "musée", "ancien", "un", "élèves"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs / Adv."],
             "Indique CCL ou CCT : <b>Dans la forêt (____), les oiseaux chantent dès l'aube (____).</b>",
             "Dét : un | Noms : musée, élèves | Verbe : visiterons | Adj/Adv : ancien, demain | CCL, CCT"),
        ]
    else:  # 5AP
        specs = [
            ("Trimestre 1", "Grammaire 5AP : Synthèse des classes grammaticales",
             "Maîtriser les 5 classes essentielles pour l'entrée au CEM : <b>Déterminant, Nom, Verbe, Adjectif, Adverbe/Pronom</b>.",
             ["courageux", "explorateur", "franchit", "cet", "rapidement", "fleuve"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs / Adv."],
             "Donne la nature de chaque mot souligné : <b>Le <u>jeune</u> héros <u>traverse</u> <u>calmement</u> la <u>rivière</u>.</b>",
             "Dét : cet | Noms : explorateur, fleuve | Verbe : franchit | Adj/Adv : courageux, rapidement | Adj, Verbe, Adv, Nom"),
            ("Trimestre 2", "Grammaire 5AP : Fonctions dans la phrase complexe",
             "Repère <b>Sujet + Verbe + COD + COI + CC</b> et distingue les propositions coordonnées.",
             ["protègent", "précieuse", "oasis", "cette", "habitants", "fidèles"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Analyse : <b>Les habitants protègent l'oasis avec courage.</b> (Sujet / Verbe / COD / CCM)",
             "Dét : cette | Noms : oasis, habitants | Verbe : protègent | Adj : précieuse, fidèles | Sujet: Les habitants, V: protègent, COD: l'oasis, CCM: avec courage"),
            ("Trimestre 3", "Grammaire 5AP : Réécriture & Préparation CEM",
             "Savoir transposer un texte (temps, personne, nombre) sans faute d'accord.",
             ["rédige", "article", "premier", "son", "journaliste", "brillant"],
             ["Déterminants", "Noms", "Verbes", "Adjectifs"],
             "Réécris au pluriel et à l'imparfait : <b>Le jeune élève réussit brillamment son épreuve.</b>",
             "Dét : son | Noms : article, journaliste | Verbe : rédige | Adj : premier, brillant | Les jeunes élèves réussissaient brillamment leurs épreuves."),
        ]

    for trim, title, rule, words, cols, ex2_q, ans in specs:
        ths = "".join(f"<th>{html.escape(c)}</th>" for c in cols)
        empty_row = "".join('<td style="height:10mm;">&nbsp;</td>' for _ in cols)
        words_str = " · ".join(words)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">قَوَاعِدُ اللُّغَةِ</span></div>
        <div class="tip-box">{rule}</div>
        <div class="ex-card" style="margin-bottom:2.5mm;">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Classe les mots suivants dans le tableau : <em>{html.escape(words_str)}</em></span></div>
          <table class="ud-table" dir="ltr" style="width:100%;">
            <tr>{ths}</tr>
            <tr>{empty_row}</tr>
            <tr>{empty_row}</tr>
          </table>
        </div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Application &amp; Écriture :</span></div>
          <p style="margin:0 0 2mm 0; font-size:10pt; color:#000;">{ex2_q}</p>
          <div class="seyes-area" style="flex:1; min-height:42mm;"></div>
        </div>
        """
        pages.append(_page_wrap("tome2", f"GRAMMAIRE · PARCOURS BILINGUE ({level})", trim, level, 2, body, pg))
        answers.append((f"{title} (p.{pg})", ans))
        pg += 1

    return pages, answers, pg


def build_dictees_fr(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """3 dictées progressives Français (T1 mots -> T2/T3 phrases) avec préparation + Seyès + texte parent."""
    bank = {
        "1AP": [
            ("Trimestre 1", "Dictée FR 1 · Mots simples (T1)", "papa · maman · ami · moto · lune · tapis", "papa · maman · ami · moto · lune · tapis"),
            ("Trimestre 2", "Dictée FR 2 · Petits groupes nominaux (T2)", "un chat · une pomme · le vélo · la tortue · il joue", "Un chat joue. La tortue mange une pomme."),
            ("Trimestre 3", "Dictée FR 3 · Courtes phrases (T3)", "Yasmine · école · livre · matin · joyeuse", "Le matin, Yasmine va à l'école avec son livre."),
        ],
        "2AP": [
            ("Trimestre 1", "Dictée FR 1 · Mots fréquents (T1)", "cartable · crayon · jardin · maison · oiseau · fleur", "cartable · crayon · jardin · maison · oiseau · fleur"),
            ("Trimestre 2", "Dictée FR 2 · Phrases simples (T2)", "un jardin · une fleur · elle arrose · matin · joyeuse", "Dans un beau jardin, Yasmine arrose une fleur chaque matin."),
            ("Trimestre 3", "Dictée FR 3 · Paragraphe guidé (T3)", "bibliothèque · histoire · renard · forêt · courageux", "Le renard courageux traverse la forêt. Yasmine lit une belle histoire à la bibliothèque."),
        ],
        "3AP": [
            ("Trimestre 1", "Dictée FR 1 · Mots et accords (T1)", "montagne · rivière · chèvre · village · sentier · soleil", "montagne · rivière · chèvre · village · sentier · soleil"),
            ("Trimestre 2", "Dictée FR 2 · Phrases au présent (T2)", "sous-marin · océan · corail · poissons · merveilleux", "Le grand sous-marin explore l'océan. Des poissons merveilleux nagent près du corail."),
            ("Trimestre 3", "Dictée FR 3 · Récit court (T3)", "boulanger · parfum · pain doré · voisins · sourire", "Très tôt le matin, le boulanger prépare du pain doré. Les voisins arrivent avec le sourire."),
        ],
        "4AP": [
            ("Trimestre 1", "Dictée FR 1 · Orthographe & pluriels (T1)", "chevaliers · château · forêt · mystère · voyageur · boussole", "chevaliers · château · forêt · mystère · voyageur · boussole"),
            ("Trimestre 2", "Dictée FR 2 · Accords sujet-verbe (T2)", "voyageaient · désert · caravane · étoiles · boussole", "Autrefois, les voyageurs traversaient le désert en caravane et observaient les étoiles."),
            ("Trimestre 3", "Dictée FR 3 · Dictée préparée (T3)", "montgolfière · nuages · horizon · aventure · découverte", "La montgolfière s'élève doucement vers les nuages. À l'horizon, une nouvelle aventure commence."),
        ],
        "5AP": [
            ("Trimestre 1", "Dictée FR 1 · Homophones & lexique (T1)", "manuscrit · bibliothèque · savoir · patience · réussite · horizon", "manuscrit · bibliothèque · savoir · patience · réussite · horizon"),
            ("Trimestre 2", "Dictée FR 2 · Passé composé & accords (T2)", "scientifiques · télescope · planète · observé · précision", "Les jeunes scientifiques ont observé les planètes avec précision grâce à leur grand télescope."),
            ("Trimestre 3", "Dictée FR 3 · Préparation CEM (T3)", "persévérance · patrimoine · Algérie · avenir · excellence", "Avec persévérance et curiosité, les élèves préparent leur avenir tout en respectant le patrimoine."),
        ],
    }
    items = bank[level]
    assert len({x[3] for x in items}) == 3
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg
    for trim, title, prep, parent_txt in items:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">إِمْلَاءٌ فَرَنْسِيٌّ</span></div>
        <div class="ex-card" style="margin-bottom:2.5mm;">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Préparation — Mots à retenir avant la dictée :</span></div>
          <p style="margin:0; font-weight:800; font-size:10.5pt; color:#1e3a8a; text-align:center;">{html.escape(prep)}</p>
        </div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Dictée guidée (écris proprement sur la réglure Seyès simplifiée) :</span></div>
          <div class="seyes-area" style="flex:1; min-height:110mm;"></div>
        </div>
        """
        pages.append(_page_wrap("tome2", f"DICTÉE FRANÇAIS · {level}", trim, level, 2, body, pg))
        answers.append((f"Texte parent — {title} (p.{pg})", parent_txt))
        pg += 1
    return pages, answers, pg


def build_dictees_ar_en(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """3 dictées Arabe RTL + 3 dictées Anglais (T1, T2, T3) avec interlignes et textes parents."""
    ar_bank = {
        "1AP": [
            ("Trimestre 1", "إِمْلَاءٌ عَرَبِيٌّ ١ — كَلِمَاتٌ بَسِيطَةٌ", "قَلَمٌ · كِتَابٌ · بَيْتٌ · شَمْسٌ · بَابٌ · وَرْدٌ", "قَلَمٌ · كِتَابٌ · بَيْتٌ · شَمْسٌ · بَابٌ · وَرْدٌ"),
            ("Trimestre 2", "إِمْلَاءٌ عَرَبِيٌّ ٢ — جُمَلٌ قَصِيرَةٌ", "ذَهَبَ · أَمِينُ · مَدْرَسَةٍ · صَبَاحًا · نَشِيطٌ", "ذَهَبَ أَمِينُ إِلَى الْمَدْرَسَةِ صَبَاحًا وَهُوَ نَشِيطٌ."),
            ("Trimestre 3", "إِمْلَاءٌ عَرَبِيٌّ ٣ — التَّاءُ وَالتَّنْوِينُ", "مَدْرَسَةٌ · حَدِيقَةٌ · عُصْفُورٌ · يَاسْمِينُ · جَمِيلَةٌ", "قَرَأَتْ يَاسْمِينُ قِصَّةً جَمِيلَةً فِي حَدِيقَةِ الْمَدْرَسَةِ."),
        ],
        "2AP": [
            ("Trimestre 1", "إِمْلَاءٌ عَرَبِيٌّ ١ — الْقَمَرِيَّةُ وَالشَّمْسِيَّةُ", "الْقَمَرُ · الشَّمْسُ · الْعِلْمُ · النُّورُ · الصَّبَاحُ · الْكِتَابُ", "الْقَمَرُ · الشَّمْسُ · الْعِلْمُ · النُّورُ · الصَّبَاحُ · الْكِتَابُ"),
            ("Trimestre 2", "إِمْلَاءٌ عَرَبِيٌّ ٢ — جُمَلٌ مَشْكُولَةٌ", "تَعَاوَنَ · الْأَصْدِقَاءُ · غَرْسُ · أَشْجَارِ · الزَّيْتُونِ", "تَعَاوَنَ الْأَصْدِقَاءُ عَلَى غَرْسِ أَشْجَارِ الزَّيْتُونِ فِي سَاحَةِ الْحَيِّ."),
            ("Trimestre 3", "إِمْلَاءٌ عَرَبِيٌّ ٣ — فَقْرَةٌ قَصِيرَةٌ", "الْمَكْتَبَةُ · الْمُطَالَعَةُ · مَعْرِفَةٌ · مُفِيدَةٌ · يَاسْمِينُ", "تُحِبُّ يَاسْمِينُ الْمُطَالَعَةَ فِي الْمَكْتَبَةِ لِأَنَّهَا تَزِيدُهَا عِلْمًا وَمَعْرِفَةً."),
        ],
        "3AP": [
            ("Trimestre 1", "إِمْلَاءٌ عَرَبِيٌّ ١ — التَّاءُ الْمَرْبُوطَةُ وَالْمَفْتُوحَةُ", "مَكْتَبَةٌ · بَيْتٌ · مُعَلِّمَاتٌ · شَجَرَةٌ · زَيْتٌ · مَدِينَةٌ", "مَكْتَبَةٌ · بَيْتٌ · مُعَلِّمَاتٌ · شَجَرَةٌ · زَيْتٌ · مَدِينَةٌ"),
            ("Trimestre 2", "إِمْلَاءٌ عَرَبِيٌّ ٢ — الْهَمْزَةُ وَالْجُمْلَةُ الْفِعْلِيَّةُ", "قَرَأَ · سَأَلَ · مَسْأَلَةٌ · التِّلْمِيذُ · بِانْتِبَاهٍ", "قَرَأَ التِّلْمِيذُ الْمَسْأَلَةَ بِانْتِبَاهٍ ثُمَّ سَأَلَ أُسْتَاذَهُ."),
            ("Trimestre 3", "إِمْلَاءٌ عَرَبِيٌّ ٣ — التَّعْبِيرُ وَالْإِمْلَاءُ", "وِلاَيَةٌ · بَلَدِيَّةٌ · نَظَافَةٌ · تَضَامُنٌ · وَطَنٌ", "يَحْرِصُ أَبْنَاءُ بَلَدِيَّتِنَا عَلَى نَظَافَةِ الْحَيِّ وَالتَّضَامُنِ فِيمَا بَيْنَهُمْ."),
        ],
        "4AP": [
            ("Trimestre 1", "إِمْلَاءٌ عَرَبِيٌّ ١ — الْهَمْزَةُ الْمُتَوَسِّطَةُ", "فُؤَادٌ · رَأْسٌ · بِيئَةٌ · سُؤَالٌ · مُؤْمِنٌ · مَائِدَةٌ", "فُؤَادٌ · رَأْسٌ · بِيئَةٌ · سُؤَالٌ · مُؤْمِنٌ · مَائِدَةٌ"),
            ("Trimestre 2", "إِمْلَاءٌ عَرَبِيٌّ ٢ — الْجُمْلَةُ الِاسْمِيَّةُ وَالْفِعْلِيَّةُ", "الصَّحْرَاءُ · الْجَزَائِرِيَّةُ · وَاحَةٌ · نَخِيلٌ · ذَهَبِيَّةٌ", "الصَّحْرَاءُ الْجَزَائِرِيَّةُ وَاسِعَةٌ وَرِمَالُهَا ذَهَبِيَّةٌ تُزَيِّنُهَا الْوَاحَاتُ."),
            ("Trimestre 3", "إِمْلَاءٌ عَرَبِيٌّ ٣ — الْإِعْرَابُ وَالْإِمْلَاءُ", "الْعُلَمَاءُ · ابْتَكَرَ · الْخَوَارِزْمِيُّ · التَّارِيخُ · حَضَارَةٌ", "أَسْهَمَ الْعُلَمَاءُ الْمُسْلِمُونَ فِي بِنَاءِ حَضَارَةٍ عِلْمِيَّةٍ خَالِدَةٍ عَبْرَ التَّارِيخِ."),
        ],
        "5AP": [
            ("Trimestre 1", "إِمْلَاءٌ عَرَبِيٌّ ١ — الْهَمْزَةُ الْمُتَطَرِّفَةُ", "سَمَاءٌ · شَاطِئٌ · لُؤْلُؤٌ · هُدُوءٌ · قَارِئٌ · مَلْجَأٌ", "سَمَاءٌ · شَاطِئٌ · لُؤْلُؤٌ · هُدُوءٌ · قَارِئٌ · مَلْجَأٌ"),
            ("Trimestre 2", "إِمْلَاءٌ عَرَبِيٌّ ٢ — الْأَفْعَالُ الْخَمْسَةُ وَالْإِمْلَاءُ", "يَجْتَهِدُونَ · يَتَعَاوَنُونَ · النَّجَاحُ · الْمُثَابَرَةُ · تَقْيِيمٌ", "التَّلَامِيذُ يَجْتَهِدُونَ فِي دُرُوسِهِمْ وَيَتَعَاوَنُونَ لِيَحْقِّقُوا النَّجَاحَ."),
            ("Trimestre 3", "إِمْلَاءٌ عَرَبِيٌّ ٣ — تَقْيِيمُ الْمُكْتَسَبَاتِ", "الْجَزَائِرُ · التَّارِيخُ · الْمُسْتَقْبَلُ · طُمُوحٌ · إِبْدَاعٌ", "بِالْعِلْمِ وَالْأَخْلَاقِ يَبْنِي الْجِيلُ الصَّاعِدُ مُسْتَقْبَلَ الْجَزَائِرِ بِطُمُوحٍ وَإِبْدَاعٍ."),
        ],
    }
    en_bank = {
        "1AP": [
            ("Trimestre 1", "English Dictation 1 · Basic Words (T1)", "cat · pen · book · red · blue · sun", "cat · pen · book · red · blue · sun"),
            ("Trimestre 2", "English Dictation 2 · Short Phrases (T2)", "a red pen · a blue bag · my mother · my cat", "I have a red pen and a blue bag."),
            ("Trimestre 3", "English Dictation 3 · Simple Sentences (T3)", "hello · name · Yasmine · school · happy", "Hello! My name is Yasmine. I am happy at school."),
        ],
        "2AP": [
            ("Trimestre 1", "English Dictation 1 · Everyday Words (T1)", "apple · desk · pencil · teacher · green · window", "apple · desk · pencil · teacher · green · window"),
            ("Trimestre 2", "English Dictation 2 · Daily Actions (T2)", "reads · garden · flower · morning · friend", "Yasmine reads a book in the garden with her friend."),
            ("Trimestre 3", "English Dictation 3 · Short Story (T3)", "library · clever · rabbit · stars · night", "The clever rabbit looks at the bright stars at night."),
        ],
        "3AP": [
            ("Trimestre 1", "English Dictation 1 · Let's Go 3 Vocabulary (T1)", "breakfast · library · science · bicycle · mountain · weather", "breakfast · library · science · bicycle · mountain · weather"),
            ("Trimestre 2", "English Dictation 2 · Present Tense (T2)", "usually · homework · afternoon · kitchen · helps", "In the afternoon, Amine finishes his homework and helps in the kitchen."),
            ("Trimestre 3", "English Dictation 3 · Mini Paragraph (T3)", "adventure · island · compass · ocean · discovery", "The young explorers take a compass and sail across the blue ocean."),
        ],
        "4AP": [
            ("Trimestre 1", "English Dictation 1 · Let's Go 4 Lexicon (T1)", "museum · continent · desert · camel · telescope · planet", "museum · continent · desert · camel · telescope · planet"),
            ("Trimestre 2", "English Dictation 2 · Past Tense (T2)", "visited · ancient · oasis · yesterday · wonderful", "Yesterday, our family visited a wonderful ancient oasis in the desert."),
            ("Trimestre 3", "English Dictation 3 · Reading & Writing (T3)", "environment · protect · water · trees · future", "We must protect trees and save water for a clean future."),
        ],
        "5AP": [
            ("Trimestre 1", "English Dictation 1 · Let's Go 5 Lexicon (T1)", "experiment · laboratory · universe · invention · journal · history", "experiment · laboratory · universe · invention · journal · history"),
            ("Trimestre 2", "English Dictation 2 · Complex Sentences (T2)", "scientists · discovered · galaxies · centuries · knowledge", "Great scientists studied the sky and shared knowledge across centuries."),
            ("Trimestre 3", "English Dictation 3 · CEM Preparation (T3)", "determination · teamwork · success · celebrate · journey", "With determination and teamwork, Yasmine celebrates her school journey."),
        ],
    }

    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    for trim, title, prep, parent_txt in ar_bank[level]:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="ex-card" dir="rtl" style="margin-bottom:2.5mm;">
          <div class="ex-head" dir="rtl"><span class="ex-num">١</span><span class="ex-consigne ar">التَّحْضِيرُ — كَلِمَاتٌ لِلْحِفْظِ قَبْلَ الْإِمْلَاءِ :</span></div>
          <p class="ar" style="margin:0; font-weight:800; font-size:12pt; color:#0f766e; text-align:center;">{html.escape(prep)}</p>
        </div>
        <div class="ex-card" dir="rtl" style="flex:1; display:flex; flex-direction:column; margin-bottom:0;">
          <div class="ex-head" dir="rtl"><span class="ex-num">٢</span><span class="ex-consigne ar">الْإِمْلَاءُ (اُكْتُبْ بِخَطٍّ وَاضِحٍ مَعَ الشَّكْلِ عَلَى السُّطُورِ) :</span></div>
          <div class="ar-line-area" style="flex:1; min-height:110mm;"></div>
        </div>
        """
        pages.append(_page_wrap("tome3", f"إِمْلَاءٌ عَرَبِيٌّ · {level}", trim, level, 3, body, pg, rtl=True))
        answers.append((f"نَصُّ الْإِمْلَاءِ (الْأَوْلِيَاءُ) — {title} (ص {pg})", parent_txt))
        pg += 1

    for trim, title, prep, parent_txt in en_bank[level]:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">English</span></div>
        <div class="ex-card" style="margin-bottom:2.5mm;">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Preparation — Words to remember:</span></div>
          <p style="margin:0; font-weight:800; font-size:10.5pt; color:#0f766e; text-align:center;">{html.escape(prep)}</p>
        </div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Guided Dictation (write neatly on the Seyès lines):</span></div>
          <div class="seyes-area" style="flex:1; min-height:110mm;"></div>
        </div>
        """
        pages.append(_page_wrap("tome3", f"ENGLISH DICTATION · {level}", trim, level, 3, body, pg))
        answers.append((f"Parent Dictation — {title} (p.{pg})", parent_txt))
        pg += 1

    return pages, answers, pg
