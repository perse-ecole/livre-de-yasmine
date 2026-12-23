"""Générateur complet du Tome 2 (4AP) : Mes Grandes Aventures & Français (Niveau CM1) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome2_extra import STORIES_4AP_FR_EXTRA  # noqa: E402


def build_extra_fr_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """2 pages de lecture fluide CM1/4AP illustrées + 1 page pack d'exercices (3 pages par histoire)."""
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
    p1 = make_page("BIBLIOTHÈQUE · 4AP (CM1)", "Lecture (1/3)", p1_body, start_pg)

    p2_img_uri = st["img"].replace(".jpg", "_p2.jpg")
    p2_read_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite du récit</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); margin-bottom:3mm;"><img src="{p2_img_uri}" alt="{html.escape(st['title'])} — suite" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
    <div class="chapter-card" style="padding:4mm 5mm; flex:1;">{p2_paras}</div>
    """
    p2_read = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE (4AP)", "Lecture (2/3)", p2_read_body, start_pg + 1)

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
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Langue &amp; Production écrite (4AP) : {html.escape(st['lang_q'])}</span></div>
      <div class="work-area" style="min-height:18mm;">Réponse :</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · EXERCICES 4AP (CM1)", "Exercices (3/3)", p3_body, start_pg + 2)
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | Langue: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (p.{start_pg+2})", ans)


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome2">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 4AP · Tome 2</span><span class="page-num">{page_num}</span></div>
    </section>
    """


STORIES_4AP = [
    ("Cosette (Les Misérables)", "La petite Cosette, courageuse malgré les épreuves, retrouve espoir et tendresse grâce à Jean Valjean qui devient son protecteur.", "La générosité et la bonté peuvent illuminer toute une vie.", [("Courage", "شَجَاعَةٌ", "Courage"), ("Poupée", "دُمْيَةٌ", "Doll"), ("Espoir", "أَمَلٌ", "Hope")], [("Qui vient aider Cosette ?", "Jean Valjean."), ("Quelle morale retenir ?", "La générosité transforme une vie.")]),
    ("Le Comte de Monte-Cristo", "Edmond Dantès, injustement enfermé au château d'If, garde espoir grâce au sage abbé Faria qui lui enseigne les sciences et les langues.", "Le savoir et la patience sont les véritables trésors de l'esprit.", [("Liberté", "حُرِّيَّةٌ", "Freedom"), ("Savoir", "عِلْمٌ", "Knowledge"), ("Patience", "صَبْرٌ", "Patience")], [("Qui enseigne les sciences à Edmond ?", "L'abbé Faria."), ("Que retient-on de son histoire ?", "La patience et l'instruction libèrent l'esprit.")]),
    ("L'Odyssée d'Ulysse", "Après un long voyage sur la mer Méditerranée, le rusé Ulysse surmonte mille obstacles par son intelligence pour retrouver sa famille.", "L'intelligence et l'amour de sa famille donnent la force de rentrer chez soi.", [("Voyage", "رِحْلَةٌ", "Odyssey"), ("Sagesse", "حِكْمَةٌ", "Wisdom"), ("Foyer", "وَطَنٌ", "Home")], [("Comment Ulysse surmonte-t-il les obstacles ?", "Par son intelligence et sa ruse."), ("Que cherche-t-il à retrouver ?", "Sa famille et son foyer.")]),
    ("David Copperfield", "Le jeune David traverse des moments difficiles mais réussit grâce à sa persévérance, sa politesse et son amour de la lecture à devenir un grand écrivain.", "Le travail honnête et la persévérance mènent toujours à la réussite.", [("Écrivain", "كَاتِبٌ", "Writer"), ("Effort", "جُهْدٌ", "Effort"), ("Lecture", "مُطَالَعَةٌ", "Reading")], [("Quel métier exerce David à la fin ?", "Écrivain."), ("Qu'est-ce qui l'aide à réussir ?", "Son travail et son amour de la lecture.")]),
    ("Don Quichotte de la Manche", "Un vieux chevalier rêveur, accompagné de son fidèle Sancho Pança, veut défendre la justice et protéger les plus faibles à travers l'Espagne.", "Vouloir défendre la justice est noble, surtout avec du bon sens.", [("Chevalier", "فَارِسٌ", "Knight"), ("Moulin", "طَاحُونَةٌ", "Windmill"), ("Justice", "عَدْلٌ", "Justice")], [("Comment s'appelle le compagnon de Don Quichotte ?", "Sancho Pança."), ("Que veut-il défendre ?", "La justice.")]),
    ("Les Trois Mousquetaires", "Le jeune d'Artagnan quitte sa région pour rejoindre les célèbres mousquetaires Athos, Porthos et Aramis. Ensemble, unis par la devise « Un pour tous, tous pour un ! », ils défendent l'honneur, la loyauté et la vérité face aux complots.", "La loyauté, l'amitié fidèle et le sens de l'honneur rendent une équipe invincible.", [("Amitié", "صَدَاقَةٌ", "Friendship"), ("Loyauté", "وَفَاءٌ", "Loyalty"), ("Devise", "شِعَارٌ", "Motto")], [("Quelle est la célèbre devise des mousquetaires ?", "Un pour tous, tous pour un !"), ("Cite les noms des trois mousquetaires.", "Athos, Porthos et Aramis.")]),
    ("Andromède et la constellation étoilée", "Dans les légendes anciennes de la Méditerranée, Andromède garde son courage et sa sérénité face à une grande épreuve au bord de la mer. Secourue avec bravoure, son nom est gravé pour toujours parmi les belles étoiles du ciel nocturne.", "Le courage et l'espérance brillent comme des étoiles dans la nuit.", [("Étoile", "نَجْمَةٌ", "Star"), ("Constellation", "كَوْكَبَةٌ", "Constellation"), ("Courage", "شَجَاعَةٌ", "Courage")], [("Où brille le nom d'Andromède aujourd'hui ?", "Dans le ciel, comme une constellation d'étoiles."), ("Quelle qualité montre Andromède ?", "Le courage et la sérénité.")]),
    ("Achille et le cheval de Troie", "Après de longues années devant les hauts remparts de Troie, les héros comprennent que la force d'Achille ne suffit pas sans l'intelligence d'Ulysse. Ils construisent un immense cheval de bois qui permet de mettre fin au long siège.", "La ruse et la réflexion l'emportent là où la force seule échoue.", [("Cheval", "حِصَانٌ", "Horse"), ("Rempart", "سُورٌ", "Rampart"), ("Stratégie", "خُطَّةٌ", "Strategy")], [("Quel objet célèbre est construit pour entrer dans Troie ?", "Un grand cheval de bois."), ("Quelle leçon nous donne cet épisode ?", "L'intelligence et la stratégie complètent le courage.")]),
    ("Harry Potter et la carte effacée", "Dans la grande bibliothèque d'une école mystérieuse, le jeune Harry découvre une vieille carte dont l'encre s'est effacée. Avec ses amis Hermione et Ron, il rassemble les indices cachés dans les livres anciens et prouve que la curiosité et l'entraide résolvent toutes les énigmes.", "L'amitié, la lecture et l'entraide éclairent les mystères les plus difficiles.", [("Bibliothèque", "مَكْتَبَةٌ", "Library"), ("Carte", "خَرِيطَةٌ", "Map"), ("Énigme", "لُغْزٌ", "Riddle")], [("Où Harry trouve-t-il la carte effacée ?", "Dans la grande bibliothèque de l'école."), ("Qu'est-ce qui aide les trois amis à réussir ?", "La lecture, la curiosité et l'entraide.")]),
]

STORY_IMGS_4AP = {
    "Cosette (Les Misérables)": "story_cosette.jpg",
    "Le Comte de Monte-Cristo": "story_montecristo.jpg",
    "L'Odyssée d'Ulysse": "story_ulysse.jpg",
    "David Copperfield": "story_copperfield.jpg",
    "Don Quichotte de la Manche": "story_donquichotte.jpg",
    "Les Trois Mousquetaires": "story_mousquetaires.jpg",
    "Andromède et la constellation étoilée": "story_andromede.jpg",
    "Achille et le cheval de Troie": "story_achille.jpg",
    "Harry Potter et la carte effacée": "story_harry.jpg",
}

FRENCH_CM1 = [
    ("Trimestre 1", "Les classes grammaticales (nature des mots)", "Indique la nature : Yasmine (nom propre) · lit (verbe) · vite (adverbe).", "nom · verbe · adverbe"),
    ("Trimestre 1", "Les déterminants (articles, possessifs, démonstratifs)", "Complète : ___ livre (à moi) · ___ histoire (démonstratif).", "mon · cette"),
    ("Trimestre 1", "L'attribut du sujet (avec être, paraître, sembler)", "Souligne l'attribut : Yasmine semble heureuse. Ce pays est magnifique.", "heureuse · magnifique"),
    ("Trimestre 1", "L'accord du participe passé avec être", "Accorde : Les lettres sont (envoyer) ___. Elles sont (arriver) ___.", "envoyées · arrivées"),
    ("Trimestre 1", "Les homophones : ce / se et ces / ses", "Complète : Il ___ lève tôt. ___ cahiers sont à lui.", "se · Ses"),
    ("Trimestre 1", "Les registres de langue (familier, courant, soutenu)", "Classe : un bouquin · un livre · un ouvrage.", "familier · courant · soutenu"),
    ("Trimestre 2", "Le passé simple (il / ils — récits)", "Conjugue au passé simple : Soudain, il (ouvrir) ___ la porte et ils (partir) ___.", "ouvrit · partirent"),
    ("Trimestre 2", "Emploi de l'imparfait et du passé simple", "Imparfait = description/durée ; Passé simple = action soudaine.", "La pluie tombait (imp.) quand l'éclair brilla (p.s.)."),
    ("Trimestre 2", "Le plus-que-parfait (temps composé)", "Conjugue : Quand j'arrivai, elle (finir) ___ déjà son devoir.", "avait fini"),
    ("Trimestre 2", "Les compléments circonstanciels (Lieu, Temps, Manière)", "Trouve le CCM : Il parle avec douceur. Elle travaille sérieusement.", "avec douceur · sérieusement"),
    ("Trimestre 2", "Les propositions indépendantes, coordonnées, juxtaposées", "Relie par une conjonction de coordination (mais, ou, et, donc, or, ni, car).", "Il lit car il aime les histoires."),
    ("Trimestre 2", "Les homophones : ou / où et mais / mes", "Complète : ___ vas-tu ? Veux-tu du thé ___ du lait ?", "Où · ou"),
    ("Trimestre 3", "L'impératif présent (conseils, consignes)", "Conjugue à l'impératif : (finir) ___ ton travail ! (être) ___ poli !", "Finis · Sois"),
    ("Trimestre 3", "Le conditionnel présent (politesse & souhait)", "Conjugue : Je (vouloir) ___ un renseignement. Nous (aimer) ___ voyager.", "voudrais · aimerions"),
    ("Trimestre 3", "Sens propre et sens figuré", "« Avoir un cœur d'or » est-il au sens propre ou figuré ?", "Sens figuré."),
    ("Trimestre 3", "Les synonymes, antonymes et homonymes", "Trouve un homonyme de « mer » et « vert ».", "mère / maire · verre / ver"),
    ("Trimestre 3", "Rédiger un dialogue (guillemets et tirets)", "Rédige un dialogue de 4 répliques entre Yasmine et son amie.", "libre"),
    ("Trimestre 3", "Rédaction CM1 : décrire un paysage d'Algérie (8–10 lignes)", "Décris la mer, les montagnes ou le Sahara avec des adjectifs riches.", "libre"),
]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome2">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 2 · 4AP · AVENTURES & FRANÇAIS CM1</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mes Grandes Aventures & Français (CM1)</h2>
        <div class="cover-badges"><span class="badge">5 Grands Récits Littéraires</span><span class="badge">Français : Niveau CM1</span><span class="badge badge-accent">Corrigés inclus</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_4AP/cover_tome2.jpg" alt="Couverture 4AP Tome 2" /></div>
        <p class="cover-desc">Grands classiques adaptés 4AP avec lexique trilingue et compréhension, 18 fiches de Français niveau CM1 (T1–T3) et corrigés.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>4e Année Primaire (4AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    for title, txt, moral, lex, qs in STORIES_4AP:
        img_fn = STORY_IMGS_4AP.get(title)
        if img_fn and (ROOT / "assets" / "illustrations_4AP" / "tome2" / img_fn).exists():
            txt_block = f'<div class="story-banner" style="padding:2.5mm; margin-bottom:2.5mm;"><div class="story-banner-img" style="width:36mm; height:48mm;"><img src="../assets/illustrations_4AP/tome2/{img_fn}" alt="{html.escape(title)}" /></div><div class="story-meta"><p class="chapter-text" style="margin:0;">{html.escape(txt)}</p></div></div>'
        else:
            txt_block = f'<div class="chapter-card"><p class="chapter-text">{html.escape(txt)}</p></div>'
        lex_h = "".join(f'<div class="lex-item"><b>{fr}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{en}</i></div>' for fr, ar, en in lex)
        qs_h = "".join(f'<div style="margin-bottom:2mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>' for i, (q, _) in enumerate(qs, 1))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">رِوَايَةٌ مُبَسَّطَةٌ</span></div>
        {txt_block}
        <div class="tip-box"><b>Morale :</b> {html.escape(moral)}</div>
        <div class="lexicon-box"><div class="lexicon-title">Lexique trilingue</div><div class="lexicon-grid">{lex_h}</div></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Compréhension</span></div>{qs_h}</div>
        """
        pages.append(make_page("BIBLIOTHÈQUE · 4AP (CM1)", "Lecture", body, pg))
        all_answers.append((f"{title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    for st in STORIES_4AP_FR_EXTRA:
        sp, sa = build_extra_fr_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_fr = pg
    for idx, (trim, title, q, a) in enumerate(FRENCH_CM1):
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Français CM1 · {idx+1} — {html.escape(title)}</h2></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:48mm;">Réponse :</div></div>
        """
        pages.append(make_page("ATELIER FRANÇAIS · NIVEAU CM1", trim, body, pg))
        all_answers.append((f"CM1 Fiche {idx+1} (p.{pg})", a))
        pg += 1

    from banque_sujets import build_francais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_francais_devoirs("4AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_fr, build_grammaire_pages, upgrade_writing_rulings
    pg_lot2 = pg
    gr_pages, gr_ans, pg = build_grammaire_pages("4AP", pg)
    pages.extend(gr_pages)
    all_answers.extend(gr_ans)
    df_pages, df_ans, pg = build_dictees_fr("4AP", pg)
    pages.extend(df_pages)
    all_answers.extend(df_ans)

    pg_ans = pg
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 4AP TOME 2", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 2 (4AP)</h2>
    <div class="toc-group">
      <div class="toc-group-title"><span>Grands récits & Français CM1</span><span>p. 3</span></div>
      <div class="toc-row"><span>5 Grands récits littéraires (Cosette, Monte-Cristo, Ulysse, David Copperfield, Don Quichotte)</span><span class="toc-pg">p. 3</span></div>
      <div class="toc-row"><span>18 fiches de Français niveau CM1 (T1–T3)</span><span class="toc-pg">p. {pg_fr}</span></div>
      <div class="toc-row"><span>6 Devoirs &amp; Compositions (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>Grammaire &amp; 3 Dictées Seyès (T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "4AP · Tome 2", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 2 (4AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>""")
    out_dir = ROOT / "4AP"
    html_out = out_dir / "tome2_4ap.html"
    pdf_out = out_dir / "Tome2_4AP_Mes_grandes_aventures.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
