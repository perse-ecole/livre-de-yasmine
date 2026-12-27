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



def _level_badge(word_count: int) -> tuple[str, str, str]:
    if word_count < 320:
        return "★ Facile", "#dcfce7", "#166534"
    if word_count < 700:
        return "★★ Moyen", "#fef3c7", "#92400e"
    return "★★★ Long", "#fee2e2", "#991b1b"


def _faces_avis_html() -> str:
    return """
    <div class="ex-card" style="margin-bottom:2.5mm; padding:2.5mm 4mm;">
      <div class="ex-head" style="margin-bottom:1.5mm;"><span class="ex-num">★</span><span class="ex-consigne">Mon avis : colorie le visage qui correspond à ce que tu as ressenti !</span></div>
      <svg width="200" height="52" viewBox="0 0 210 58" style="display:block; margin:1mm auto;">
        <g transform="translate(35,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <path d="M -8 10 Q 0 2 8 10" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
        <g transform="translate(105,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <line x1="-8" y1="8" x2="8" y2="8" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
        <g transform="translate(175,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <path d="M -9 5 Q 0 14 9 5" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
      </svg>
      <div style="display:flex; justify-content:space-around; font-size:8.8pt; font-weight:700; color:#475569; width:200px; margin:0 auto;">
        <span>Pas trop</span><span>Bien</span><span>J'ai adoré !</span>
      </div>
    </div>
    """


def _paginate_paragraphs(paras: list[str], first_limit: int = 125, next_limit: int = 175) -> list[list[str]]:
    chunks: list[list[str]] = []
    cur: list[str] = []
    cur_words = 0
    limit = first_limit
    for para in paras:
        pw = len(para.split())
        if cur and cur_words + pw > limit:
            chunks.append(cur)
            cur = [para]
            cur_words = pw
            limit = next_limit
        else:
            cur.append(para)
            cur_words += pw
    if cur:
        chunks.append(cur)
    return chunks or [[]]


def build_extra_fr_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """Pages de récit 14 pt (interligne 1.78) + 1 page exercices (2 questions dont avis + 3 visages)."""
    all_paras = [x.strip() for x in (st["text"] + "\n\n" + st.get("text_p2", "")).split("\n\n") if x.strip()]
    total_words = sum(len(x.split()) for x in all_paras)
    lvl_lbl, lvl_bg, lvl_fg = _level_badge(total_words)
    badge_html = f'<span style="background:{lvl_bg}; color:{lvl_fg}; border:1px solid {lvl_fg}33; border-radius:999px; padding:1px 7px; font-size:8.5pt; font-weight:800;">{lvl_lbl}</span>'

    chunks = _paginate_paragraphs(all_paras, first_limit=120, next_limit=165)
    total_pages = len(chunks) + 1
    out_pages: list[str] = []
    img2 = st.get("img_p2", st["img"].replace(".jpg", "_p2.jpg"))

    for idx_c, ch_paras in enumerate(chunks):
        pg = start_pg + idx_c
        p_html = "".join(f'<p style="font-size:14pt; line-height:1.78; margin:0 0 3.2mm 0; color:#111;">{html.escape(par)}</p>' for par in ch_paras)
        if idx_c == 0:
            body = f"""
            <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm;">
              <div class="story-banner-img" style="width:40mm; height:53mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
              <div class="story-meta">
                <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                  <h2 style="margin:0;">{html.escape(st['title'])}</h2>{badge_html}
                </div>
                <div class="story-ar ar" dir="rtl">{st['ar']}</div>
              </div>
            </div>
            <div class="chapter-card" style="flex:1; padding:4.5mm 5.5mm;">{p_html}</div>
            """
            out_pages.append(make_page("BIBLIOTHÈQUE · CONTES & RÉCITS (2AP)", f"Lecture ({idx_c+1}/{total_pages})", body, pg))
        elif idx_c == 1:
            body = f"""
            <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite</h2><span class="sheet-title-ar">{badge_html}</span></div>
            <div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:2px solid var(--tome-border); margin-bottom:3mm; text-align:center; background:#fffaf5;">
              <img src="{img2}" alt="{html.escape(st['title'])} — suite" style="height:100%; width:auto; max-width:100%; object-fit:contain;" />
            </div>
            <div class="chapter-card" style="flex:1; padding:4.5mm 5.5mm;">{p_html}</div>
            """
            out_pages.append(make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", f"Lecture ({idx_c+1}/{total_pages})", body, pg))
        else:
            body = f"""
            <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite et fin</h2><span class="sheet-title-ar">{badge_html}</span></div>
            <div class="chapter-card" style="flex:1; padding:5mm 6mm;">{p_html}</div>
            """
            out_pages.append(make_page("BIBLIOTHÈQUE · SUITE ET FIN", f"Lecture ({idx_c+1}/{total_pages})", body, pg))

    ex_pg = start_pg + len(chunks)
    vocab_html = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" dir="rtl" style="color:var(--tome-primary);">{ar}</span></div>'
        for fr, ar in st["vocab"]
    )
    q1_text, q1_ans = st["questions"][0]
    p3_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Comprendre &amp; Mon avis</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div class="lexicon-box" style="margin-bottom:3mm;">
      <div class="lexicon-title">Vocabulaire clé (Français / العربية)</div>
      <div class="lexicon-grid">{vocab_html}</div>
    </div>
    <div class="ex-card" style="margin-bottom:3mm;">
      <div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">2 questions sur l'histoire</span></div>
      <div style="font-size:10.5pt;">
        <div style="margin-bottom:3mm;"><b>1.</b> {html.escape(q1_text)}<div class="seyes-area" style="min-height:16mm; margin-top:1mm;"></div></div>
        <div style="margin-bottom:1mm;"><b>2.</b> Qu'est-ce que tu as aimé dans cette histoire ?<div class="seyes-area" style="min-height:16mm; margin-top:1mm;"></div></div>
      </div>
    </div>
    {_faces_avis_html()}
    """
    out_pages.append(make_page("BIBLIOTHÈQUE · COMPRÉHENSION & MON AVIS", f"Questions ({total_pages}/{total_pages})", p3_body, ex_pg))
    ans = f"Q1: {q1_ans} | Q2: Réponse personnelle"
    return out_pages, (f"{st['title']} (p.{ex_pg})", ans)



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
    """Chaque grand récit : 1 chapitre par page en 14 pt (interligne 1.80) + 1 page Lexique/2 Questions/Visages."""
    total_words = sum(len(txt.split()) for _, txt in story["chapters"])
    lvl_lbl, lvl_bg, lvl_fg = _level_badge(total_words)
    badge_html = f'<span style="background:{lvl_bg}; color:{lvl_fg}; border:1px solid {lvl_fg}33; border-radius:999px; padding:1px 7px; font-size:8.5pt; font-weight:800;">{lvl_lbl}</span>'

    pages: list[str] = []
    chs = story["chapters"]
    total_pgs = len(chs) + 1  # 5 chapitres + 1 page questions/visages

    for idx_ch, (ch_title, ch_txt) in enumerate(chs):
        pg = start_pg + idx_ch
        ch_html = f'<h3 style="margin:0 0 2.5mm 0; color:var(--tome-primary); font-size:12.5pt;">{html.escape(ch_title)}</h3><p style="font-size:14pt; line-height:1.80; margin:0; color:#111;">{html.escape(ch_txt)}</p>'
        if idx_ch == 0:
            body = f"""
            <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm;">
              <div class="story-banner-img" style="width:38mm; height:50mm;"><img src="{img_uri(story['img'])}" alt="{html.escape(story['title'])}" /></div>
              <div class="story-meta">
                <div style="display:flex; align-items:center; gap:6px; flex-wrap:wrap;">
                  <h2 style="margin:0;">{html.escape(story['title'])}</h2>{badge_html}
                </div>
                <div class="story-ar ar">{story['ar']}</div>
                <p style="font-size:10pt; line-height:1.45;">{html.escape(story['summary'])}</p>
              </div>
            </div>
            <div class="chapter-card" style="padding:4.5mm 5.5mm; flex:1;">{ch_html}</div>
            """
            pages.append(make_page("BIBLIOTHÈQUE · MES GRANDES AVENTURES", f"Lecture ({idx_ch+1}/{total_pgs})", body, pg))
        elif idx_ch == 2 and story.get("img_p2"):
            img_p2_html = f'<div style="width:100%; height:42mm; border-radius:10px; overflow:hidden; border:2px solid #e7d8c9; margin-bottom:3mm;"><img src="{img_uri(story["img_p2"])}" alt="{html.escape(story["title"])} — illustration" style="width:100%; height:100%; object-fit:cover; object-position:center 25%;" /></div>'
            body = f"""
            <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Suite</h2><span class="sheet-title-ar">{badge_html}</span></div>
            {img_p2_html}
            <div class="chapter-card" style="padding:4.5mm 5.5mm; flex:1;">{ch_html}</div>
            """
            pages.append(make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", f"Lecture ({idx_ch+1}/{total_pgs})", body, pg))
        elif idx_ch == 4:
            img2_html = f'<div style="width:100%; height:36mm; border-radius:10px; overflow:hidden; border:2px solid #e7d8c9; margin-bottom:3mm;"><img src="{img_uri(story["img2"])}" alt="{html.escape(story["title"])} — fin" style="width:100%; height:100%; object-fit:cover;" /></div>' if story.get("img2") else ""
            body = f"""
            <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Fin du récit</h2><span class="sheet-title-ar">{badge_html}</span></div>
            {img2_html}
            <div class="chapter-card" style="padding:4.5mm 5.5mm; flex:1;">{ch_html}</div>
            <div class="tip-box" style="margin-top:3mm; margin-bottom:0;"><b>Morale de l'histoire :</b> {html.escape(story['moral'])}</div>
            """
            pages.append(make_page("BIBLIOTHÈQUE · DÉNOUEMENT", f"Lecture ({idx_ch+1}/{total_pgs})", body, pg))
        else:
            body = f"""
            <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Suite</h2><span class="sheet-title-ar">{badge_html}</span></div>
            <div class="chapter-card" style="padding:5mm 6mm; flex:1;">{ch_html}</div>
            """
            pages.append(make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", f"Lecture ({idx_ch+1}/{total_pgs})", body, pg))

    lex_items = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" dir="rtl" style="color:var(--tome-primary);">{ar}</span> · <i>{html.escape(en)}</i></div>'
        for fr, ar, en in story["lexicon"]
    )
    q1_text, q1_ans = story["questions"][0]
    p_end = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(story['title'])} — Comprendre &amp; Mon avis</h2><span class="sheet-title-ar ar">{story['ar']}</span></div>
    <div class="lexicon-box" style="margin-bottom:3mm;">
      <div class="lexicon-title">Mini-lexique trilingue (Français · العربية · English)</div>
      <div class="lexicon-grid">{lex_items}</div>
    </div>
    <div class="ex-card" style="margin-bottom:3mm;">
      <div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">2 questions sur l'histoire</span></div>
      <div style="font-size:10.5pt;">
        <div style="margin-bottom:3mm;"><b>1.</b> {html.escape(q1_text)}<div class="seyes-area" style="min-height:16mm; margin-top:1mm;"></div></div>
        <div style="margin-bottom:1mm;"><b>2.</b> Qu'est-ce que tu as aimé dans cette histoire ?<div class="seyes-area" style="min-height:16mm; margin-top:1mm;"></div></div>
      </div>
    </div>
    {_faces_avis_html()}
    """
    pages.append(make_page("BIBLIOTHÈQUE · COMPRÉHENSION & MON AVIS", f"Questions ({total_pgs}/{total_pgs})", p_end, start_pg + len(chs)))
    ans = f"Q1: {q1_ans} | Q2: Réponse personnelle"
    return pages, (f"{story['title']} (p.{start_pg + len(chs)})", ans)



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
        <p class="cover-desc">De belles histoires à lire, du vocabulaire et des ateliers de français pour voyager avec les mots.</p>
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
        _w = sum(len(t.split()) for _, t in st["chapters"])
        _lvl = _level_badge(_w)[0].split()[0]
        story_toc.append((f"{st['title']} ({_lvl})", pg))
        s_pages, s_ans = build_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(s_ans)
        pg += len(s_pages)

    for st in STORIES_2AP_FR_EXTRA:
        _w = len((st["text"] + " " + st.get("text_p2", "")).split())
        _lvl = _level_badge(_w)[0].split()[0]
        story_toc.append((f"{st['title']} ({_lvl})", pg))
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
