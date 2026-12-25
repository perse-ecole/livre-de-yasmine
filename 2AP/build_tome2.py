"""Générateur complet du Tome 2 (2AP) : Mes grandes aventures (Récits + Français Mot de passe CE1 + Corrigés)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome2 import STORIES  # noqa: E402
from stories_tome2_extra import STORIES_2AP_FR_EXTRA  # noqa: E402


def build_extra_fr_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """2 pages de récit illustrées + 1 page pack d'exercices (compréhension, lexique FR/AR, langue 2AP)."""
    paras = "".join(f'<p class="chapter-text" style="font-size:12pt; line-height:1.68; margin-bottom:3mm;">{html.escape(p)}</p>' for p in st["text"].split("\n\n"))
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3.5mm;">
      <div class="story-banner-img" style="width:45mm; height:60mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta">
        <h2>{html.escape(st['title'])}</h2>
        <div class="story-ar ar" dir="rtl">{st['ar']}</div>
      </div>
    </div>
    <div class="chapter-card" style="flex:1; padding:4.5mm 5mm;">{paras}</div>
    """
    p1 = make_page("BIBLIOTHÈQUE · CONTES & RÉCITS (2AP)", "Lecture (1/3)", p1_body, start_pg)

    paras2 = "".join(f'<p class="chapter-text" style="font-size:12pt; line-height:1.68; margin-bottom:3mm;">{html.escape(p)}</p>' for p in st.get("text_p2", "").split("\n\n") if p.strip())
    img2 = st.get("img_p2", st["img"].replace(".jpg", "_p2.jpg"))
    p2_read_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite et fin</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div style="width:100%; height:58mm; border-radius:10px; overflow:hidden; border:2px solid var(--tome-border); margin-bottom:4mm; text-align:center; background:#fffaf5;">
      <img src="{img2}" alt="{html.escape(st['title'])} — suite" style="height:100%; width:auto; max-width:100%; object-fit:contain;" />
    </div>
    <div class="chapter-card" style="flex:1; padding:4.5mm 5mm;">{paras2}</div>
    """
    p2_read = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", "Lecture (2/3)", p2_read_body, start_pg + 1)

    vocab_html = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" dir="rtl" style="color:var(--tome-primary);">{ar}</span></div>'
        for fr, ar in st["vocab"]
    )
    qs_html = "".join(
        f'<div style="margin-bottom:2.6mm;"><b>{i}.</b> {html.escape(q)}<div class="seyes-area" style="min-height:16mm; margin-top:1mm;"></div></div>'
        for i, (q, _) in enumerate(st["questions"], 1)
    )
    p3_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Exercices</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div class="lexicon-box" style="margin-bottom:3mm;">
      <div class="lexicon-title">Vocabulaire clé (Français / العربية)</div>
      <div class="lexicon-grid">{vocab_html}</div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Compréhension du texte</span></div>
      <div style="font-size:9.6pt;">{qs_html}</div>
    </div>
    <div class="ex-card" style="margin-bottom:0; flex:1;">
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Langue &amp; Grammaire (2AP) : {html.escape(st['lang_q'])}</span></div>
      <div class="seyes-area" style="min-height:18mm;">Réponse :</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · EXERCICES DE LECTURE", "Exercices (3/3)", p3_body, start_pg + 2)
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | Langue: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (p.{start_pg+2})", ans)


def img_uri(filename: str) -> str:
    return f"../assets/illustrations_2AP/tome2/{filename}"


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome2">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 2AP · Tome 2</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def format_chapter(title: str, text: str, font_pt: str = "9.5pt") -> str:
    paras = "".join(
        f'<p class="chapter-text" style="font-size:{font_pt}; line-height:1.38; margin-bottom:1.4mm;">{html.escape(p)}</p>'
        for p in text.split("\n")
    )
    return f'<div class="chapter-card" style="padding:2.8mm 4mm; margin-bottom:2.8mm;"><div class="chapter-title" style="margin-bottom:1mm;">{html.escape(title)}</div>{paras}</div>'


def build_story_pages(story: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """Chaque récit occupe 4 pages A4 complètes :
    p.1: illustration + Ch.1-2 | p.2: Ch.3-4 | p.3: Ch.5 + Morale + Lexique trilingue | p.4: Compréhension + Expression + Dessin.
    """
    ch1_2 = "".join(format_chapter(t, txt, "9.2pt") for t, txt in story["chapters"][:2])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm;">
      <div class="story-banner-img" style="width:40mm; height:53mm;"><img src="{img_uri(story['img'])}" alt="{html.escape(story['title'])}" /></div>
      <div class="story-meta">
        <h2>{html.escape(story['title'])}</h2>
        <div class="story-ar ar">{story['ar']}</div>
        <p>{html.escape(story['summary'])}</p>
      </div>
    </div>
    {ch1_2}
    """
    p1 = make_page("BIBLIOTHÈQUE · MES GRANDES AVENTURES", "Lecture 2AP (1/4)", p1_body, start_pg)

    ch3_4 = "".join(format_chapter(t, txt, "9.8pt") for t, txt in story["chapters"][2:4])
    img_p2_html = ""
    if story.get("img_p2"):
        img_p2_html = f'<div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:2px solid #e7d8c9; margin-bottom:3mm;"><img src="{img_uri(story["img_p2"])}" alt="{html.escape(story["title"])} — illustration" style="width:100%; height:100%; object-fit:cover; object-position:center 25%;" /></div>'
    p2_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Suite du récit</h2><span class="sheet-title-ar ar">{story['ar']}</span></div>
    {img_p2_html}
    {ch3_4}
    """
    p2 = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", "Lecture 2AP (2/4)", p2_body, start_pg + 1)

    ch5 = format_chapter(story["chapters"][4][0], story["chapters"][4][1], "9.8pt")
    img2_html = ""
    if story.get("img2"):
        img2_html = f'<div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:2px solid #e7d8c9; margin-bottom:3mm;"><img src="{img_uri(story["img2"])}" alt="{html.escape(story["title"])} — suite" style="width:100%; height:100%; object-fit:cover;" /></div>'
    lex_items = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{html.escape(en)}</i></div>'
        for fr, ar, en in story["lexicon"]
    )
    p3_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Dénouement & Lexique</h2><span class="sheet-title-ar ar">{story['ar']}</span></div>
    {img2_html}
    {ch5}
    <div class="tip-box" style="margin-bottom:3mm;"><b>Morale de l'histoire :</b> {html.escape(story['moral'])}</div>
    <div class="lexicon-box" style="margin-bottom:0;">
      <div class="lexicon-title">Mini-lexique trilingue (Français · العربية · English)</div>
      <div class="lexicon-grid">{lex_items}</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · DÉNOUEMENT & LEXIQUE", "Lecture 2AP (3/4)", p3_body, start_pg + 2)

    q_items = "".join(
        f'<div style="margin-bottom:3mm;"><b>{i}.</b> {html.escape(q)} <div style="border-bottom:1.2px dotted #b69884; height:5.5mm;"></div></div>'
        for i, (q, _) in enumerate(story["questions"], 1)
    )
    p4_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Comprendre & Créer</h2><span class="sheet-title-ar ar">{story['ar']}</span></div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Questions de compréhension</span></div>
      <div style="font-size:9.8pt;">{q_items}</div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">✎</span><span class="ex-consigne">Mon avis : quel moment de cette histoire as-tu préféré et pourquoi ?</span></div>
      <div class="work-area" style="min-height:18mm;">Écris 2 ou 3 phrases :</div>
    </div>
    <div class="draw-write-box" style="height:64mm; margin-bottom:0;">Dessine ta scène préférée de « {html.escape(story['title'])} »</div>
    """
    p4 = make_page("BIBLIOTHÈQUE · COMPRÉHENSION & CRÉATION", "Lecture 2AP (4/4)", p4_body, start_pg + 3)

    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(story["questions"], 1))
    return [p1, p2, p3, p4], (f"{story['title']} (p.{start_pg + 3})", ans)


def build_fables_pages(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    fables = [
        ("Le Corbeau et le Renard", "Le corbeau tient un fromage dans son bec. Le renard le flatte en lui demandant de chanter. Le corbeau ouvre le bec, le fromage tombe ! Morale : méfie-toi des flatteurs.", "Pourquoi le fromage tombe-t-il ?", "Parce que le corbeau ouvre son bec pour chanter."),
        ("La Cigale et la Fourmi", "La cigale chante tout l'été pendant que la fourmi travaille et fait des réserves de grains. En hiver, la fourmi a de quoi manger. Morale : il faut travailler et prévoir.", "Que fait la fourmi pendant l'été ?", "Elle travaille et prépare ses réserves."),
        ("Le Lièvre et la Tortue", "Le lièvre se moque de la tortue qui marche lentement. Pendant la course, le lièvre s'endort sûr de gagner, mais la tortue avance sans s'arrêter et gagne ! Morale : rien ne sert de courir, il faut partir à point.", "Qui gagne la course ?", "La tortue, car elle reste régulière."),
        ("Le Lion et le Rat", "Un petit rat réveille un grand lion, mais le lion le laisse partir. Plus tard, le rat ronge les cordes d'un filet pour libérer le lion. Morale : on a souvent besoin d'un plus petit que soi.", "Comment le rat aide-t-il le lion ?", "Il ronge les cordes du filet."),
        ("Le Chêne et le Roseau", "Le grand chêne se moque du petit roseau qui plie au moindre vent. Mais un jour, une terrible tempête arrache le chêne rigide, tandis que le roseau souple se relève. Morale : la souplesse et l'humilité valent mieux que l'orgueil.", "Pourquoi le roseau résiste-t-il à la tempête ?", "Parce qu'il est souple et plie sans casser."),
        ("La Poule aux œufs d'or", "Un paysan possède une poule merveilleuse qui pond un œuf d'or chaque jour. Mais par impatience et avidité, il veut tout prendre d'un coup et perd ce trésor pour toujours. Morale : l'avidité fait tout perdre ; sachons nous contenter de ce que nous avons.", "Quelle leçon retient-on de cette fable ?", "La patience et la gratitude valent mieux que l'avidité."),
    ]
    pages = []
    answers = []
    for i in range(0, len(fables), 2):
        pg = start_pg + (i // 2)
        cards = ""
        ans_parts = []
        for title, txt, q, a in fables[i : i + 2]:
            cards += f"""
            <div class="chapter-card">
              <div class="chapter-title">{html.escape(title)}</div>
              <p class="chapter-text">{html.escape(txt)}</p>
              <div style="margin-top:2.5mm; font-size:9.3pt;"><b>Question :</b> {html.escape(q)} <span class="blank" style="min-width:65mm;"></span></div>
            </div>
            """
            ans_parts.append(f"{title}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Petites Fables et Morales ({(i//2)+1})</h2><span class="sheet-title-ar ar">حِكَمٌ وَقِصَصٌ قَصِيرَةٌ</span></div>
        <div class="tip-box">Lis chaque fable à voix haute, puis explique la morale avec tes propres mots.</div>
        {cards}
        """
        pages.append(make_page("FABLES & SAGESSE", "Lecture 2AP", body, pg))
        answers.append((f"Fables {(i//2)+1} (p.{pg})", " | ".join(ans_parts)))
    return pages, answers


def build_french_ce1_sheets(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """24 fiches de Français niveau 'Mot de passe CE1' réparties sur T1 (8), T2 (8), T3 (8)."""
    sheets_data = [
        # T1
        ("Trimestre 1", "Les sons [ou] et [on]", "Mots : loup, ballon, mouton, bonbon, route, pont.", [("Complète avec ou / on : un m__ton, un b__b__, une r__te, un p__t", "mouton, bonbon, route, pont"), ("Entoure l'intrus : chou · bijou · salon · hibou", "salon")]),
        ("Trimestre 1", "Les sons [an/en] et [in]", "Mots : maman, enfant, lapin, matin, vent, jardin.", [("Complète avec an / en / in : un enf__t, un lap__, le v__t, le jard__", "enfant, lapin, vent, jardin"), ("Écris un mot avec [in] et un mot avec [an]", "libre (ex: matin, maman)")]),
        ("Trimestre 1", "Les sons [oi], [ch] et [gn]", "Mots : étoile, chat, montagne, poisson, chemin, agneau.", [("Complète : une ét__le, un __emin, la monta__e, un p__sson", "étoile, chemin, montagne, poisson"), ("Classe dans le bon son : roi · cheval · peigne", "oi: roi | ch: cheval | gn: peigne")]),
        ("Trimestre 1", "Les graphies [o], [au], [eau]", "Mots : vélo, jaune, bateau, chapeau, moto, cadeau.", [("Complète avec au ou eau : un bat___, un chap___, j__ne, un cad___", "bateau, chapeau, jaune, cadeau"), ("Mets au pluriel : un bateau -> des ___", "des bateaux")]),
        ("Trimestre 1", "La phrase : majuscule et point", "Une phrase commence par une majuscule, a un sens et finit par un point (. ? !).", [("Remets en ordre : lit · Yasmine · un · livre · .", "Yasmine lit un livre."), ("Ajoute le point (. ou ?) : Où vas-tu __ · Il fait beau __", "? · .")]),
        ("Trimestre 1", "Les trois types de phrases", "Déclarative (.), interrogative (?), exclamative (!).", [("Indique le type : Quelle belle histoire ! / Aimes-tu lire ?", "exclamative / interrogative"), ("Transforme en question : Tu viens à l'école.", "Viens-tu à l'école ?")]),
        ("Trimestre 1", "Le nom et le déterminant", "Le déterminant (le, la, un, une, des, les) accompagne le nom.", [("Souligne le nom : la petite fleur · un grand arbre · les cahiers", "fleur · arbre · cahiers"), ("Ajoute un déterminant : __ soleil · __ maison · __ étoiles", "le/un · la/une · les/des")]),
        ("Trimestre 1", "Singulier et pluriel des noms", "En général, on ajoute un -s au pluriel (un livre -> des livres).", [("Écris au pluriel : une pomme · un chat · la table", "des pommes · des chats · les tables"), ("Écris au singulier : des fleurs · les crayons", "une fleur · le crayon")]),
        # T2
        ("Trimestre 2", "Masculin et féminin", "Masculin : un / le. Féminin : une / la. Souvent on ajoute -e au féminin.", [("Mets au féminin : un ami · un voisin · un lion", "une amie · une voisine · une lionne"), ("Mets au masculin : une maîtresse · une chanteuse", "un maître · un chanteur")]),
        ("Trimestre 2", "L'adjectif qualificatif", "L'adjectif précise comment est le nom : une robe bleue, un grand jardin.", [("Trouve l'adjectif : un chat gris · une fleur parfumée · un long voyage", "gris · parfumée · long"), ("Accorde l'adjectif : une petite (vert) pomme -> ___", "verte")]),
        ("Trimestre 2", "Le verbe et son sujet", "Le verbe indique l'action. Pour trouver le sujet, on demande : Qui est-ce qui... ?", [("Souligne le verbe : Yasmine écrit une lettre. Les oiseaux chantent.", "écrit · chantent"), ("Trouve le sujet : Le vent souffle fort.", "Le vent")]),
        ("Trimestre 2", "Le présent des verbes en -er (1)", "Je chante, tu chantes, il/elle chante.", [("Conjugue au présent : je (parler) · tu (jouer) · elle (regarder)", "parle · joues · regarde"), ("Complète : Yasmine (dessiner) ___ un palmier.", "dessine")]),
        ("Trimestre 2", "Le présent des verbes en -er (2)", "Nous chantons, vous chantez, ils/elles chantent.", [("Conjugue : nous (aimer) · vous (marcher) · ils (écouter)", "aimons · marchez · écoutent"), ("Choisis le bon pronom : ___ rangeons nos livres.", "Nous")]),
        ("Trimestre 2", "Le verbe ÊTRE au présent", "Je suis, tu es, il/elle est, nous sommes, vous êtes, ils/elles sont.", [("Complète : Je ___ contente. Nous ___ en 2AP. Ils ___ sages.", "suis · sommes · sont"), ("Relie : Tu -> es · Vous -> êtes · Elle -> est", "Tu es · Vous êtes · Elle est")]),
        ("Trimestre 2", "Le verbe AVOIR au présent", "J'ai, tu as, il/elle a, nous avons, vous avez, ils/elles ont.", [("Complète : J'___ un beau livre. Tu ___ 7 ans. Elles ___ des billes.", "ai · as · ont"), ("Complète : Nous ___ de la chance. Vous ___ un joli cartable.", "avons · avez")]),
        ("Trimestre 2", "Les contraires et les synonymes", "Contraire : grand ≠ petit. Synonyme : joyeux = heureux.", [("Trouve le contraire : chaud · ouvrir · rapide · propre", "froid · fermer · lent · sale"), ("Trouve un synonyme : joli · parler · commencer", "beau · dire · débuter")]),
        # T3
        ("Trimestre 3", "Le futur simple (verbes en -er)", "Demain, je chanterai, tu chanteras, il chantera, nous chanterons.", [("Conjugue au futur : demain, je (visiter) · tu (voyager) · il (trouver)", "visiterai · voyageras · trouvera"), ("Complète : L'an prochain, nous (passer) ___ en 3AP.", "passerons")]),
        ("Trimestre 3", "Le futur d'ÊTRE et AVOIR", "Je serai, tu auras, il sera, nous aurons...", [("Complète au futur : Demain, je (être) ___ prête et j'(avoir) ___ mon stylo.", "serai · aurai"), ("Conjugue : Ils (être) ___ heureux. Vous (avoir) ___ un diplôme.", "seront · aurez")]),
        ("Trimestre 3", "L'imparfait (découverte)", "Autrefois, je chantais, tu chantais, il chantait, ils chantaient.", [("Complète à l'imparfait : Avant, Yasmine (aimer) ___ les contes.", "aimait"), ("Conjugue : Les marins (naviguer) ___ sur les vagues.", "naviguaient")]),
        ("Trimestre 3", "Les accords dans le groupe nominal", "Le déterminant, le nom et l'adjectif s'accordent en genre et en nombre.", [("Mets au pluriel : un grand arbre vert -> ___", "des grands arbres verts"), ("Mets au féminin : un petit garçon poli -> ___", "une petite fille polie")]),
        ("Trimestre 3", "La lettre C (c / ç) et la lettre G (g / gu)", "Devant a, o, u on écrit ç pour le son [s] (garçon) et gu pour le son [g] (guitare).", [("Complète avec c ou ç : un gar__on, un __adeau, une le__on, un __itron", "garçon, cadeau, leçon, citron"), ("Complète avec g ou gu : une __itare, une __irafe, une va__e", "guitare, girafe, vague")]),
        ("Trimestre 3", "La valeur de la lettre S (s / ss)", "Entre deux voyelles, il faut deux s (ss) pour faire le son [s] : poisson ≠ poison.", [("Complète avec s ou ss : une ta__e, une mai__on, un poi__on, une ro__e", "tasse, maison, poisson, rose"), ("Entoure les mots où l'on entend [z] : valise · classe · désert", "valise · désert")]),
        ("Trimestre 3", "Les mots invariables utiles", "Toujours, jamais, souvent, beaucoup, demain, hier, avec, dans, sous.", [("Complète : Le chat dort ___ le tapis. Yasmine lit ___ le soir.", "sous/sur · souvent/toujours"), ("Écris une phrase avec « beaucoup » et « avec ».", "libre")]),
        ("Trimestre 3", "Production d'écrit : raconter une suite", "Utilise : D'abord..., Ensuite..., Enfin... pour raconter une petite histoire.", [("Remets les connecteurs : ___, elle ouvre le livre. ___, elle lit. ___, elle sourit.", "D'abord · Ensuite · Enfin"), ("Écris 3 phrases pour raconter ton aventure préférée.", "libre")]),
    ]

    pages = []
    answers = []
    for idx, (trim, title, tip, exs) in enumerate(sheets_data):
        pg = start_pg + idx
        cards = ""
        ans_parts = []
        for e_i, (q, a) in enumerate(exs, 1):
            cards += f"""
            <div class="ex-card">
              <div class="ex-head"><span class="ex-num">{e_i}</span><span class="ex-consigne">{html.escape(q)}</span></div>
              <div class="work-area" style="min-height:22mm;">Réponse :</div>
            </div>
            """
            ans_parts.append(f"Ex.{e_i}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Atelier Français {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">تَدْرِيبَاتُ اللُّغَةِ الْفَرَنْسِيَّةِ</span></div>
        <div class="tip-box"><b>Règle (Mot de passe CE1) :</b> {html.escape(tip)}</div>
        {cards}
        """
        pages.append(make_page("ATELIER DE FRANÇAIS · MOT DE PASSE CE1", trim, body, pg))
        answers.append((f"Français Fiche {idx+1} (p.{pg})", " | ".join(ans_parts)))
    return pages, answers


def build_creative_pages(start_pg: int) -> list[str]:
    prompts = [
        ("Mon île au trésor", "Dessine ton île mystérieuse avec sa plage, ses palmiers et la croix du trésor, puis raconte en 4 phrases qui y arrive."),
        ("Mon voyage en montgolfière", "Dessine le paysage que tu vois depuis ta montgolfière, puis décris ce que tu observes."),
        ("Mon héros ou mon héroïne", "Invente un personnage courageux et gentil, dessine-le et présente ses qualités."),
        ("La fin que j'invente", "Imagine une nouvelle fin joyeuse pour l'une des histoires du livre."),
    ]
    pages = []
    for i, (title, consigne) in enumerate(prompts):
        pg = start_pg + i
        lines = "".join('<div class="trace-row" style="height:11mm;"></div>' for _ in range(5))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Dessiner et Écrire : {html.escape(title)}</h2><span class="sheet-title-ar ar">أَرْسُمُ وَأَكْتُبُ</span></div>
        <div class="tip-box">{html.escape(consigne)}</div>
        <div class="draw-write-box">Espace pour ton dessin</div>
        {lines}
        """
        pages.append(make_page("CRÉATION · DESSINER ET ÉCRIRE", "Expression", body, pg))

    dictees = [
        ("Dictée préparée n°1 (Sons complexes & pluriels)", "Les petits oiseaux chantent dans le grand jardin fleuri. Yasmine lit deux beaux livres."),
        ("Dictée préparée n°2 (Présent, futur & accords)", "Demain, nous voyagerons en train avec nos amis. Elles seront très heureuses."),
    ]
    for j, (d_title, d_txt) in enumerate(dictees):
        pg = start_pg + len(prompts) + j
        lines = "".join('<div class="trace-row" style="height:10.5mm;"></div>' for _ in range(7))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(d_title)}</h2><span class="sheet-title-ar ar">إِمْلَاءٌ مُحَضَّرٌ</span></div>
        <div class="tip-box"><b>Texte à préparer :</b> « {html.escape(d_txt)} »</div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">✎</span><span class="ex-consigne">Cache le modèle avant d'écrire la dictée :</span></div>
          {lines}
        </div>
        """
        pages.append(make_page("DICTÉES PRÉPARÉES · MOT DE PASSE CE1", "Dictée", body, pg))
    return pages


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
        <div class="tip-box">Vérifie tes réponses de compréhension et tes exercices de français avec tes parents.</div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · TOME 2", "Corrigés", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = f"""
    <section class="page cover-page tome2">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 2 · 2AP · ÉDITION ILLUSTRÉE</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mes Grandes Aventures & Français</h2>
        <div class="cover-badges">
          <span class="badge">13 Grands Récits &amp; 20 Contes</span>
          <span class="badge">Français : Mot de passe CE1</span>
          <span class="badge badge-accent">Lexique trilingue & Corrigés</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome2.jpg')}" alt="Yasmine lisant des aventures" />
        </div>
        <p class="cover-desc">Des récits d'aventure en 5 chapitres fidèlement illustrés, un mini-lexique trilingue, des fables, 24 fiches de français (T1–T3) et les corrigés.</p>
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
    story_toc = []
    for st in STORIES:
        story_toc.append((st["title"], pg))
        s_pages, s_ans = build_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(s_ans)
        pg += len(s_pages)

    for st in STORIES_2AP_FR_EXTRA:
        story_toc.append((st["title"], pg))
        s_pages, s_ans = build_extra_fr_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(s_ans)
        pg += len(s_pages)

    pg_fables = pg
    fab_pages, fab_ans = build_fables_pages(pg)
    pages.extend(fab_pages)
    all_answers.extend(fab_ans)
    pg += len(fab_pages)

    pg_fr = pg
    fr_pages, fr_ans = build_french_ce1_sheets(pg)
    pages.extend(fr_pages)
    all_answers.extend(fr_ans)
    pg += len(fr_pages)

    pg_crea = pg
    crea_pages = build_creative_pages(pg)
    pages.extend(crea_pages)
    pg += len(crea_pages)

    from banque_sujets import build_francais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_francais_devoirs("2AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from ajouts_2ap import build_2ap_francais_ajouts
    pg_aj = pg
    aj_pages, aj_ans, pg = build_2ap_francais_ajouts(pg)
    pages.extend(aj_pages)
    all_answers.extend(aj_ans)

    from langues_lot2 import build_dictees_fr, build_grammaire_pages, upgrade_writing_rulings
    pg_lot2 = pg
    gr_pages, gr_ans, pg = build_grammaire_pages("2AP", pg)
    pages.extend(gr_pages)
    all_answers.extend(gr_ans)
    df_pages, df_ans, pg = build_dictees_fr("2AP", pg)
    pages.extend(df_pages)
    all_answers.extend(df_ans)

    pg_ans = pg
    ans_pages = build_answers_pages(pg, all_answers)
    pages.extend(ans_pages)
    pg += len(ans_pages)

    story_rows = "".join(
        f'<div class="toc-row" style="font-size:8.3pt; padding:1mm 1.5mm; margin:0;"><span>{html.escape(t)}</span><span class="toc-pg">p. {p}</span></div>'
        for t, p in story_toc
    )
    toc_body = f"""
    <h2 class="toc-title" style="margin-bottom:1.5mm;">Sommaire — Tome 2 (2AP)</h2>
    <p class="toc-intro" style="margin-bottom:2.5mm; font-size:9.3pt;">33 grands récits illustrés (aventures, contes &amp; fables avec exercices), des poésies et tout ton programme de Français niveau « Mot de passe CE1 » (T1, T2, T3).</p>
    <div class="toc-group" style="padding:2.5mm 3mm; margin-bottom:2.5mm;">
      <div class="toc-group-title" style="margin-bottom:1.5mm;"><span>Mes grandes aventures (33 récits)</span><span>p. 3</span></div>
      <div style="display:grid; grid-template-columns:1fr 1fr; column-gap:4mm; row-gap:0.3mm;">
        {story_rows}
      </div>
    </div>
    <div class="toc-group" style="padding:2.5mm 3mm; margin-bottom:0;">
      <div class="toc-group-title" style="margin-bottom:1.5mm;"><span>Fables, Atelier Français &amp; Corrigés</span><span>p. {pg_fables}</span></div>
      <div style="display:grid; grid-template-columns:1fr 1fr; column-gap:4mm;">
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>Petites fables et morales</span><span class="toc-pg">p. {pg_fables}</span></div>
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>Français CE1 (24 fiches T1–T3)</span><span class="toc-pg">p. {pg_fr}</span></div>
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>Dessiner et écrire mes aventures</span><span class="toc-pg">p. {pg_crea}</span></div>
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>6 Bilans &amp; Compositions CE1 (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>Grammaire visuelle, 6 Dictées Seyès &amp; Quiz</span><span class="toc-pg">p. {pg_aj}</span></div>
        <div class="toc-row" style="font-size:8.5pt; padding:1mm 1.5mm;"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
      </div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "2AP · Tome 2", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 2 (2AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
""")
    out_dir = ROOT / "2AP"
    html_out = out_dir / "tome2_2ap.html"
    pdf_out = out_dir / "Tome2_2AP_Mes_grandes_aventures.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
