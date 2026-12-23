"""Générateur complet du Tome 2 (5AP) : Mes Grandes Aventures & Français (Niveau CM2) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome2_extra import STORIES_5AP_FR_EXTRA  # noqa: E402


def build_extra_fr_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """2 pages de lecture fluide CM2/5AP illustrées + 1 page pack d'exercices (3 pages par histoire)."""
    all_paras = [p.strip() for p in st["text"].split("\n\n") if p.strip()]
    mid = max(1, (len(all_paras) + 1) // 2)
    p1_paras = "".join(f'<p class="chapter-text" style="font-size:10.5pt; line-height:1.66; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p)}</p>' for p in all_paras[:mid])
    p2_paras = "".join(f'<p class="chapter-text" style="font-size:10.5pt; line-height:1.66; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p)}</p>' for p in all_paras[mid:])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm;">
      <div class="story-banner-img" style="width:42mm; height:56mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta">
        <h2>{html.escape(st['title'])}</h2>
        <div class="story-ar ar" dir="rtl">{st['ar']}</div>
      </div>
    </div>
    <div class="chapter-card" style="padding:4mm 5mm; flex:1;">{p1_paras}</div>
    """
    p1 = make_page("BIBLIOTHÈQUE · 5AP (CM2)", "Lecture (1/3)", p1_body, start_pg)

    p2_img_uri = st["img"].replace(".jpg", "_p2.jpg")
    p2_read_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite du récit</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); margin-bottom:3mm;"><img src="{p2_img_uri}" alt="{html.escape(st['title'])} — suite" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
    <div class="chapter-card" style="padding:4mm 5mm; flex:1;">{p2_paras}</div>
    """
    p2_read = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE (5AP)", "Lecture (2/3)", p2_read_body, start_pg + 1)

    vocab_html = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" dir="rtl" style="color:var(--tome-primary);">{ar}</span></div>'
        for fr, ar in st["vocab"]
    )
    qs_html = "".join(
        f'<div style="margin-bottom:2.5mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:13mm; margin-top:1mm;"></div></div>'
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
      <div style="font-size:9.8pt;">{qs_html}</div>
    </div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Langue &amp; Production écrite (5AP) : {html.escape(st['lang_q'])}</span></div>
      <div class="work-area" style="min-height:18mm;">Réponse :</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · EXERCICES 5AP", "Exercices (3/3)", p3_body, start_pg + 2)
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | Langue: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (p.{start_pg+2})", ans)


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome2">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 5AP · Tome 2</span><span class="page-num">{page_num}</span></div>
    </section>
    """


STORIES_5AP = [
    ("Les Voyages de Marco Polo", "Parti de Venise à 17 ans, Marco Polo parcourt la Route de la Soie, découvre des civilisations fascinantes, des épices, la soie et la boussole.", "L'ouverture sur le monde et le respect des cultures enrichissent l'esprit.", [("Soie", "حَرِيرٌ", "Silk"), ("Route", "طَرِيقٌ", "Route"), ("Culture", "ثَقَافَةٌ", "Culture")], [("À quel âge Marco Polo part-il ?", "À 17 ans."), ("Que découvre-t-il sur la Route de la Soie ?", "De nouvelles civilisations, la soie, les épices.")]),
    ("L'Île mystérieuse", "Cinq naufragés ingénieux utilisent les sciences (chimie, physique, agriculture) pour bâtir une vie prospère sur une île volcanique.", "Les sciences appliquées avec solidarité permettent de tout reconstruire.", [("Ingénieux", "ذَكِيٌّ", "Ingenious"), ("Volcan", "بُرْكَانٌ", "Volcano"), ("Solidarité", "تَضَامُنٌ", "Solidarity")], [("Comment les naufragés réussissent-ils à vivre sur l'île ?", "Grâce aux sciences et à la solidarité.")]),
    ("Oliver Twist", "Le jeune orphelin Oliver garde toujours sa droiture et sa gentillesse malgré la pauvreté, et finit par trouver une famille aimante.", "Rester honnête et bon même dans l'épreuve finit toujours par payer.", [("Honnêteté", "أَمَانَةٌ", "Honesty"), ("Famille", "عَائِلَةٌ", "Family"), ("Bonté", "طِيبَةٌ", "Kindness")], [("Quelle qualité Oliver ne perd-il jamais ?", "Son honnêteté et sa bonté.")]),
    ("Le Petit Prince (Extraits adaptés)", "Un jeune voyageur venu d'une minuscule planète apprend que « l'essentiel est invisible pour les yeux : on ne voit bien qu'avec le cœur ».", "L'amitié et la responsabilité envers ceux qu'on aime sont les vrais trésors.", [("Planète", "كَوْكَبٌ", "Planet"), ("Étoile", "نَجْمَةٌ", "Star"), ("Essentiel", "جَوْهَرِيٌّ", "Essential")], [("Que dit le renard au Petit Prince ?", "On ne voit bien qu'avec le cœur, l'essentiel est invisible pour les yeux.")]),
]

STORY_IMGS_5AP = {
    "Les Voyages de Marco Polo": "story_marcopolo.jpg",
    "L'Île mystérieuse": "story_ile_mysterieuse.jpg",
    "Oliver Twist": "story_oliver.jpg",
    "Le Petit Prince (Extraits adaptés)": "story_petit_prince.jpg",
}

FRENCH_CM2 = [
    ("Trimestre 1", "La phrase complexe (juxtaposition, coordination, subordination)", "Souligne la proposition subordonnée : Je lis le livre que tu m'as prêté.", "que tu m'as prêté"),
    ("Trimestre 1", "Les expansions du nom (adjectif, complément du nom, relative)", "Identifie l'expansion : un cahier de mathématiques · une ville qui brille.", "de mathématiques (CDN) · qui brille (relative)"),
    ("Trimestre 1", "Voix active et voix passive", "Transforme à la voix passive : Le professeur félicite Yasmine.", "Yasmine est félicitée par le professeur."),
    ("Trimestre 1", "Discours direct et discours indirect", "Transforme : Yasmine dit : « J'aime la lecture. » -> Yasmine dit qu'...", "qu'elle aime la lecture."),
    ("Trimestre 2", "Les temps composés : futur antérieur & passé antérieur", "Conjugue : Quand tu (finir) ___ tes devoirs, tu pourras jouer.", "auras fini"),
    ("Trimestre 2", "Le présent du subjonctif (il faut que...)", "Complète : Il faut que nous (être) ___ attentifs et que tu (faire) ___ attention.", "soyons · fasses"),
    ("Trimestre 2", "L'accord du participe passé avec AVOIR (COD placé avant)", "Accorde : Les lettres que j'ai (écrire) ___ sont prêtes.", "écrites"),
    ("Trimestre 2", "Les homophones : quand / quant / qu'en & sans / s'en", "Complète : ___ à moi, je pars ___ hésiter.", "Quant · sans"),
    ("Trimestre 3", "Les figures de style (comparaison et métaphore)", "Identifie : « Courageux comme un lion » · « Le Sahara est une mer de sable ».", "comparaison · métaphore"),
    ("Trimestre 3", "Rédiger un texte argumentatif court (donner son avis)", "Donne 3 arguments pour expliquer pourquoi il faut protéger l'eau.", "libre"),
    ("Trimestre 3", "Rédaction 5AP (10–12 lignes) : un souvenir d'école primaire", "Raconte un moment marquant de ton primaire en soignant les temps et l'orthographe.", "libre"),
    ("Trimestre 3", "Sujet Blanc Français 5AP (Compréhension + Langue + Production)", "Lis un texte sur la Casbah d'Alger, relève 2 adjectifs et écris 4 lignes.", "libre"),
]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome2">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 2 · 5AP · AVENTURES & FRANÇAIS CM2</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mes Grandes Aventures & Français (CM2)</h2>
        <div class="cover-badges"><span class="badge">Littérature & Culture</span><span class="badge">Français : Niveau CM2</span><span class="badge badge-accent">Préparation CEM & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome2.jpg" alt="Couverture 5AP Tome 2" /></div>
        <p class="cover-desc">Grands récits littéraires 5AP, 12 fiches avancées de Français CM2 (T1–T3), sujet blanc et corrigés.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>5e Année Primaire (5AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    for title, txt, moral, lex, qs in STORIES_5AP:
        img_fn = STORY_IMGS_5AP.get(title)
        if img_fn and (ROOT / "assets" / "illustrations_5AP" / "tome2" / img_fn).exists():
            txt_block = f'<div class="story-banner" style="padding:2.5mm; margin-bottom:2.5mm;"><div class="story-banner-img" style="width:36mm; height:48mm;"><img src="../assets/illustrations_5AP/tome2/{img_fn}" alt="{html.escape(title)}" /></div><div class="story-meta"><p class="chapter-text" style="margin:0;">{html.escape(txt)}</p></div></div>'
        else:
            txt_block = f'<div class="chapter-card"><p class="chapter-text">{html.escape(txt)}</p></div>'
        lex_h = "".join(f'<div class="lex-item"><b>{fr}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{en}</i></div>' for fr, ar, en in lex)
        qs_h = "".join(f'<div style="margin-bottom:2mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>' for i, (q, _) in enumerate(qs, 1))
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div>{txt_block}<div class="tip-box"><b>Morale :</b> {html.escape(moral)}</div><div class="lexicon-box"><div class="lexicon-title">Lexique trilingue</div><div class="lexicon-grid">{lex_h}</div></div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Compréhension</span></div>{qs_h}</div>"""
        pages.append(make_page("BIBLIOTHÈQUE · 5AP (CM2)", "Lecture", body, pg))
        all_answers.append((f"{title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    for st in STORIES_5AP_FR_EXTRA:
        sp, sa = build_extra_fr_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_fr = pg
    for idx, (trim, title, q, a) in enumerate(FRENCH_CM2):
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">Français CM2 · {idx+1} — {html.escape(title)}</h2></div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:48mm;">Réponse :</div></div>"""
        pages.append(make_page("ATELIER FRANÇAIS · NIVEAU CM2", trim, body, pg))
        all_answers.append((f"CM2 Fiche {idx+1} (p.{pg})", a))
        pg += 1

    from banque_sujets import build_francais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_francais_devoirs("5AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_fr, build_grammaire_pages, upgrade_writing_rulings
    pg_lot2 = pg
    gr_pages, gr_ans, pg = build_grammaire_pages("5AP", pg)
    pages.extend(gr_pages)
    all_answers.extend(gr_ans)
    df_pages, df_ans, pg = build_dictees_fr("5AP", pg)
    pages.extend(df_pages)
    all_answers.extend(df_ans)

    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i:i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 5AP TOME 2", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "5AP · Tome 2", f'<h2 class="toc-title">Sommaire — Tome 2 (5AP)</h2><div class="toc-group"><div class="toc-row"><span>24 Grands récits littéraires 5AP (avec exercices)</span><span class="toc-pg">p. 3</span></div><div class="toc-row"><span>12 fiches de Français niveau CM2 (T1–T3)</span><span class="toc-pg">p. {pg_fr}</span></div><div class="toc-row"><span>6 Devoirs &amp; Compositions (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div><div class="toc-row"><span>Grammaire CEM &amp; 3 Dictées Seyès (T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div><div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div></div>', 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 2 (5AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>""")
    out_dir = ROOT / "5AP"
    html_out = out_dir / "tome2_5ap.html"
    pdf_out = out_dir / "Tome2_5AP_Mes_grandes_aventures.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
