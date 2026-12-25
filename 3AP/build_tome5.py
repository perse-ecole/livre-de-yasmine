"""Générateur complet du Tome 5 (3AP) : Je découvre, je joue, je crée (Sciences 3AP, Géographie Algérie, Jeux, Diplôme, Corrigés)."""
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
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 3AP · Tome 5</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 5 · 3AP · DÉCOUVERTE, ALGÉRIE & JEUX</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Je découvre, je joue, je crée (3AP)</h2>
        <div class="cover-badges">
          <span class="badge">Sciences 3AP</span>
          <span class="badge">Découvertes & Nature 3AP</span>
          <span class="badge badge-accent">Jeux, Diplôme & Corrigés</span>
        </div>
        <div class="cover-art-frame"><img src="../assets/illustrations_3AP/cover_tome5.jpg" alt="Couverture 3AP Tome 5" /></div>
        <p class="cover-desc">Sciences 3AP, géographie et histoire de l'Algérie, boîtes à mots trilingues, mots mêlés, sudokus, aventure interactive, diplôme 3AP et corrigés.</p>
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
    pg_sci = pg
    sciences = [
        ("Trimestre 1", "La respiration et les poumons", "L'air entre par le nez, passe par la trachée et gonfle nos deux poumons.", "Quel gaz indispensable inspirons-nous ?", "L'oxygène."),
        ("Trimestre 1", "La digestion des aliments", "Les aliments passent par la bouche, l'œsophage, l'estomac puis les intestins.", "Pourquoi faut-il bien mâcher les aliments ?", "Pour faciliter la digestion."),
        ("Trimestre 2", "La reproduction et le cycle des plantes", "Graine -> germination -> plante adulte -> fleur -> fruit avec de nouvelles graines.", "Quelle partie de la plante donne le fruit ?", "La fleur."),
        ("Trimestre 2", "Le cycle de l'eau dans la nature", "Évaporation (soleil) -> condensation (nuages) -> précipitations (pluie/neige) -> rivières et mers.", "Comment se forment les nuages ?", "Par condensation de la vapeur d'eau."),
        ("Trimestre 3", "Les sources d'énergie propres", "L'énergie solaire (Soleil) et l'énergie éolienne (vent) sont renouvelables et protègent notre planète.", "Cite deux énergies renouvelables abondantes en Algérie.", "L'énergie solaire et l'énergie éolienne."),
        ("Trimestre 3", "Les états de la matière et les mélanges (3AP)", "La matière existe à l'état solide (glace, bois) ou liquide (eau, huile). Certains solides comme le sel se dissolvent dans l'eau.", "Cite deux solides solubles dans l'eau et un liquide non miscible avec l'eau.", "Solubles : sel, sucre. Non miscible : l'huile."),
    ]
    for trim, title, tip, q, a in sciences:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">التَّرْبِيَةُ الْعِلْمِيَّةُ</span></div>
        <div class="tip-box"><b>À retenir (3AP) :</b> {html.escape(tip)}</div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:42mm;">Réponse :</div></div>
        """
        pages.append(make_page("SCIENCES & TECHNOLOGIE · 3AP", trim, body, pg))
        all_answers.append((f"Sciences: {title} (p.{pg})", a))
        pg += 1

    pg_alg = pg
    geo = [
        ("Les paysages de ma commune et de ma wilaya", "Autour de notre école, on observe des quartiers, des champs, des collines ou la mer. Savoir se repérer avec les 4 points cardinaux aide à lire un plan.", "Cite deux paysages ou repères proches de ton école.", "Réponse libre (quartier, parc, colline, rue...)."),
        ("Protéger l'eau et les forêts autour de nous", "L'eau potable est précieuse : on ferme le robinet quand on se brosse les dents et on ne jette jamais de déchets dans la nature ou les forêts.", "Donne deux gestes simples pour économiser l'eau à la maison.", "Fermer le robinet, réparer les fuites, arroser le soir."),
        ("L'artisanat et le patrimoine de ma région", "En Algérie, chaque région possède un savoir-faire : poterie, tissage de tapis, dinanderie en cuivre ou travail du bois et du cuir.", "Cite un objet d'artisanat traditionnel algérien.", "La poterie, le tapis traditionnel, les bijoux d'argent."),
        ("Les animaux et leur milieu de vie", "Chaque animal vit dans un milieu adapté : le fennec dans le désert, l'aigle en montagne, la cigogne près des plaines humides.", "Où vit le fennec ?", "Dans le désert (Sahara)."),
    ]
    for title, tip, q, a in geo:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">الِاكْتِشَافُ وَالْبِيئَةُ</span></div>
        <div class="tip-box"><b>Découverte :</b> {html.escape(tip)}</div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:42mm;">Réponse :</div></div>
        """
        pages.append(make_page("DÉCOUVERTES & NATURE · 3AP", "3AP", body, pg))
        all_answers.append((f"Découverte: {title} (p.{pg})", a))
        pg += 1

    pg_games = pg
    sudokus = [
        ("Sudoku 4×4 — Défi 3AP (1)", [["2","","4",""],["","1","","3"],["3","","1",""],["","4","","2"]], "2341 / 4123 / 3214 / 1432"),
        ("Sudoku 4×4 — Défi 3AP (2 · Grille A)", [["","","2",""],["","","4","3"],["3","2","1",""],["1","","",""]], "4321 / 2143 / 3214 / 1432"),
    ]
    for title, grid, sol in sudokus:
        trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in grid)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">سُودُوكُو</span></div>
        <div class="ex-card" style="padding:8mm; text-align:center;"><table class="sudoku-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX DE LOGIQUE · 3AP", "Logique", body, pg))
        all_answers.append((f"{title} (p.{pg})", sol))
        pg += 1

    # Sudokus 6x6 progressifs 3AP
    sudokus_6 = [
        ("Sudoku 6×6 — Initiation 3AP (Grille C)", [[4,0,5,2,0,6],[0,3,0,4,0,0],[1,0,2,0,6,0],[3,0,4,0,0,2],[5,2,0,6,0,1],[0,0,0,5,0,3]], "415236 / 236415 / 152364 / 364152 / 523641 / 641523"),
        ("Sudoku 6×6 — Champion 3AP (Grille D)", [[3,0,0,5,6,2],[5,0,0,0,0,0],[1,4,5,0,2,3],[0,0,3,1,0,5],[0,0,0,2,0,1],[0,3,0,4,0,6]], "314562 / 562314 / 145623 / 623145 / 456231 / 231456"),
    ]
    for title, grid, sol in sudokus_6:
        trs = "".join("<tr>" + "".join(f'<td style="color:#000;">{c if c>0 else "&nbsp;"}</td>' for c in row) + "</tr>" for row in grid)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">سُودُوكُو ٦×٦</span></div>
        <div class="tip-box"><strong>Règle :</strong> Complète chaque ligne, colonne et bloc (3×2) avec les chiffres de <strong>1 à 6</strong> sans répétition.</div>
        <div class="ex-card" style="padding:6mm; text-align:center; flex:1; display:flex; align-items:center; justify-content:center;"><table class="sudoku-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX DE LOGIQUE · 3AP", "Sudoku 6×6", body, pg))
        all_answers.append((f"{title} (p.{pg})", sol))
        pg += 1

    # Mots mêlés & Message codé 3AP
    mots_meles = [
        ("Mots mêlés : Corps Humain & Santé", ["POUMONCOEUR", "ESTOMACNEZX", "DENTSSANTEY", "EAUFRUITSAB", "SPORTMUSCLE", "MAINSPROPRE"], "POUMON, COEUR, ESTOMAC, NEZ, DENTS, SANTE, EAU, FRUITS, SPORT, MUSCLE, MAINS", "11 mots (POUMON, COEUR, ESTOMAC, NEZ, DENTS, SANTE, EAU, FRUITS, SPORT, MUSCLE, MAINS)"),
        ("Mots mêlés : Nature & Algérie 3AP", ["SOLEILPLUIE", "ARBREFORETX", "OLIVIERDUNE", "FENNECMERAB", "MONTAGNEVAL", "FLEURGRANGE"], "SOLEIL, PLUIE, ARBRE, FORET, OLIVIER, DUNE, FENNEC, MER, MONTAGNE, FLEUR", "10 mots (SOLEIL, PLUIE, ARBRE, FORET, OLIVIER, DUNE, FENNEC, MER, MONTAGNE, FLEUR)"),
    ]
    for title, rows, words_txt, ans in mots_meles:
        trs = "".join("<tr>" + "".join(f"<td>{ch}</td>" for ch in r) + "</tr>" for r in rows)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">كَلِمَاتٌ مَخْفِيَّةٌ</span></div>
        <div class="tip-box"><strong>Mots à retrouver :</strong> {html.escape(words_txt)}</div>
        <div class="ex-card" style="flex:1; display:flex; flex-direction:column; justify-content:center; align-items:center;"><table class="word-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX ÉDUCATIFS · 3AP", "Jeu", body, pg))
        all_answers.append((f"{title} (p.{pg})", ans))
        pg += 1

    # 3 Lexiques trilingues FR · AR · EN (3AP)
    lexiques_3ap = [
        ("Boîte à Mots 1 : Corps Humain & Santé", [("Poumon", "رِئَةٌ", "Lung"), ("Estomac", "مَعِدَةٌ", "Stomach"), ("Cœur", "قَلْبٌ", "Heart"), ("Santé", "صِحَّةٌ", "Health")], "Le ______ bat et les ______ respirent l'air.", "cœur / poumons"),
        ("Boîte à Mots 2 : Eau & Plantes", [("Graine", "بَذْرَةٌ", "Seed"), ("Fleur", "زَهْرَةٌ", "Flower"), ("Nuage", "سَحَابَةٌ", "Cloud"), ("Pluie", "مَطَرٌ", "Rain")], "La ______ arrose la ______ qui pousse.", "pluie / graine"),
        ("Boîte à Mots 3 : Énergie & Nature", [("Soleil", "شَمْسٌ", "Sun"), ("Vent", "رِيحٌ", "Wind"), ("Forêt", "غَابَةٌ", "Forest"), ("Mer", "بَحْرٌ", "Sea")], "Le ______ et le ______ donnent des énergies propres.", "soleil / vent"),
    ]
    for title, pairs, fill_q, fill_a in lexiques_3ap:
        items = "".join(f'<div class="lex-item"><strong>{html.escape(fr)}</strong> · <span dir="rtl" style="unicode-bidi:isolate;font-weight:700;">{html.escape(ar)}</span><br/><span style="color:#444;">🇬🇧 {html.escape(en)}</span></div>' for fr, ar, en in pairs)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">مُفْرَدَاتٌ ثُلَاثِيَّةٌ</span></div>
        <div class="lexicon-box"><div class="lexicon-title">Vocabulaire FR · AR · EN (3AP)</div><div class="lexicon-grid">{items}</div></div>
        <div class="ex-card" style="flex:1; margin-top:4mm;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Complète : {html.escape(fill_q)}</span></div><div class="work-area" style="min-height:28mm; border-color:#000000;">Réponse :</div></div>
        """
        pages.append(make_page("LEXIQUE TRILINGUE · 3AP", "Vocabulaire", body, pg))
        all_answers.append((f"{title} (p.{pg})", fill_a))
        pg += 1

    pg_dev = pg
    evals_3ap = [
        ("Trimestre 1", "Devoir Sciences 3AP · Trimestre 1 (1)", "1. Quel organe permet à l'air d'entrer dans les poumons ?", "La trachée (via le nez).", "2. Cite 3 règles d'hygiène alimentaire pour protéger l'estomac.", "Bien mâcher, se laver les mains, manger varié."),
        ("Trimestre 1", "Composition Sciences 3AP · Trimestre 1 (2)", "1. Classe : pain · pomme · poisson (bâtisseur / énergétique / protecteur).", "Poisson=bâtisseur | Pain=énergétique | Pomme=protecteur.", "2. Que se passe-t-il lors de l'inspiration ?", "La cage thoracique se soulève et l'air entre."),
        ("Trimestre 2", "Devoir Sciences 3AP · Trimestre 2 (1)", "1. Remets en ordre le cycle de la plante : Fleur · Graine · Fruit · Germination.", "Graine → Germination → Fleur → Fruit.", "2. De quoi a besoin une graine pour germer ?", "Eau, chaleur et air."),
        ("Trimestre 2", "Composition Sciences 3AP · Trimestre 2 (2)", "1. Explique comment l'eau de la mer forme les nuages.", "Évaporation par le soleil puis condensation.", "2. Cite 2 mélanges : un homogène et un hétérogène.", "Eau+sel (homogène) ; eau+sable (hétérogène)."),
        ("Trimestre 3", "Devoir Sciences 3AP · Trimestre 3 (1)", "1. Cite deux énergies propres utilisées en Algérie.", "Solaire et éolienne.", "2. Pourquoi ne faut-il pas jeter de plastique dans la mer ou la forêt ?", "Il pollue et met des siècles à disparaître."),
        ("Trimestre 3", "Composition Finale Sciences 3AP · Trimestre 3 (2)", "1. Associe l'animal à son milieu : Fennec · Cigogne · Chèvre de montagne.", "Fennec→Sahara | Cigogne→Plaine | Chèvre→Montagne.", "2. Cite 2 gestes écocitoyens à l'école.", "Jeter dans la poubelle, économiser l'eau et le papier."),
    ]
    for trim, title, q1, a1, q2, a2 in evals_3ap:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">تَقْوِيمُ الْعُلُومِ</span></div>
        <div class="ex-card" style="margin-bottom:3mm;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q1)}</span></div><div class="work-area" style="min-height:28mm; border-color:#000000;">Réponse :</div></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">{html.escape(q2)}</span></div><div class="work-area" style="min-height:28mm; border-color:#000000;">Réponse :</div></div>
        """
        pages.append(make_page("DEVOIRS SCIENCES & CIVIQUE · 3AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", f"1) {a1} 2) {a2}"))
        pg += 1

    pg_dip = pg
    dip_body = """
    <div class="diploma-box">
      <div>
        <div class="ar" style="font-size:18pt; color:var(--tome-primary); font-weight:700;">شَهَادَةُ نَجَاحٍ وَتَفَوُّقٍ</div>
        <h2 style="font-size:24pt; color:var(--tome-primary); margin:2mm 0;">DIPLÔME DE RÉUSSITE · 3AP</h2>
        <p style="color:var(--text-muted); font-weight:700;">La Collection de Yasmine — عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</p>
      </div>
      <div style="font-size:13pt; line-height:1.9;">
        Ce diplôme est décerné avec fierté à :<br/>
        <span style="display:inline-block; width:110mm; border-bottom:2px solid var(--tome-primary); height:9mm; margin:3mm 0;"></span><br/>
        pour avoir accompli avec brio les <b>5 Tomes de 3e Année Primaire (3AP)</b>.<br/>
        <b style="color:var(--tome-accent);">Félicitations ! En route vers la 4AP !</b>
      </div>
      <div style="display:flex; justify-content:space-around; font-size:10pt; font-weight:800; color:var(--text-muted);">
        <span>Date : ____ / ____ / 20____</span>
        <span>Signature : ______________</span>
      </div>
    </div>
    """
    pages.append(make_page("DIPLÔME OFFICIEL · 3AP", "Bravo !", dip_body, pg))
    pg += 1

    pg_ans = pg
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 3AP TOME 5", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 5 (3AP)</h2>
    <div class="toc-group">
      <div class="toc-group-title"><span>Sciences, Découvertes &amp; Jeux</span><span>p. {pg_sci}</span></div>
      <div class="toc-row"><span>6 fiches de Sciences 3AP (respiration, digestion, cycle de l'eau, énergie, espace)</span><span class="toc-pg">p. {pg_sci}</span></div>
      <div class="toc-row"><span>4 fiches Découvertes, Environnement &amp; Patrimoine (3AP)</span><span class="toc-pg">p. {pg_alg}</span></div>
      <div class="toc-row"><span>Jeux de logique (Sudokus 4×4 &amp; 6×6, Mots mêlés)</span><span class="toc-pg">p. {pg_games}</span></div>
      <div class="toc-row"><span>3 Boîtes à mots trilingues FR · AR · EN</span><span class="toc-pg">p. {pg_games + 6}</span></div>
      <div class="toc-row"><span>6 Devoirs &amp; Compositions Sciences 3AP (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>Diplôme officiel 3AP & Corrigés</span><span class="toc-pg">p. {pg_dip}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · Tome 5", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 5 (3AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "3AP"
    html_out = out_dir / "tome5_3ap.html"
    pdf_out = out_dir / "Tome5_3AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
