"""Générateur complet du Tome 2 (1AP) : Français CP (Parcours Bilingue), Syllabes, Premiers Récits & Bilans T1–T3."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome2">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 2</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def line_box(text: str) -> str:
    return f"""
    <div style="border:1.5px solid #000000; border-radius:6px; padding:3mm 4mm; margin:2mm 0; background:repeating-linear-gradient(to bottom, transparent 0, transparent 5.5mm, #e2e8f0 5.5mm, #e2e8f0 6mm);">
      <span style="color:#000000; font-size:16pt; font-weight:800;">{html.escape(text)}</span>
      <span style="color:#94a3b8; font-size:16pt; font-weight:700; margin-left:8mm; letter-spacing:4mm;">{html.escape((text + "  ") * 3)}</span>
    </div>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome2">
      <div class="cover-top">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Français · Premiers Récits &amp; Syllabes (1AP)</p>
        <div class="cover-badges"><span class="badge">Français (1AP)</span><span class="badge">Lecture &amp; Écriture</span><span class="badge">Lecture &amp; Exercices</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:4mm 0;">
        <div class="cover-art-frame" style="margin:0 auto;">
          <img src="../assets/illustrations_1AP/cover_tome2.jpg" alt="Yasmine 1AP Tome 2" />
        </div>
      </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">De belles histoires à lire, du vocabulaire et des ateliers de français pour voyager avec les mots.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 2</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. 12 Fiches Sons, Syllabes & Écriture CP (4 par trimestre)
    pg_sons = pg
    sons = [
        ("Trimestre 1", "Les voyelles : a · i · o", "a  i  o", "Entoure « a » : papa · ami · moto · salade", "papa, ami, salade"),
        ("Trimestre 1", "Les voyelles : u · e · é", "u  e  é", "Entoure « é » : école · lune · vélo · plume", "école, vélo"),
        ("Trimestre 1", "La lettre M (ma, mi, mo, mu)", "ma  mi  mo", "Complète : __man · __to · a__i (ma/mo/mi)", "maman ; moto ; ami"),
        ("Trimestre 1", "La lettre L (la, li, lo, lu)", "la  li  lu", "Lis et recopie : la lune · le lilas · le lit", "Lecture + écriture"),
        ("Trimestre 2", "La lettre P (pa, pi, po, pu)", "pa  pi  po", "Relie : papa · pomme · tapis · tulipe (entoure pa/po/pi)", "papa, pomme, tapis, tulipe"),
        ("Trimestre 2", "La lettre T (ta, ti, to, tu)", "ta  ti  to", "Complète : la __ble · la __mate · la tor__e (ta/to/tu)", "table ; tomate ; tortue"),
        ("Trimestre 2", "La lettre R (ra, ri, ro, ru)", "ra  ri  ro", "Trouve 2 mots avec « r » : rat · ami · rose · lit", "rat, rose"),
        ("Trimestre 2", "La lettre S (sa, si, so, su)", "sa  si  so", "Complète avec « un » ou « une » : ___ sac · ___ souris", "un sac ; une souris"),
        ("Trimestre 3", "Les lettres B et D (ba/da)", "ba  da", "Entoure « b » et souligne « d » : banane · domino · ballon · date", "b: banane, ballon | d: domino, date"),
        ("Trimestre 3", "Le son [ou] (ou)", "ou  mou  lou", "Complète : le l__p · la p__le · le hib__ (ou)", "loup ; poule ; hibou"),
        ("Trimestre 3", "Le son [on] (on)", "on  bon  mon", "Entoure les mots avec [on] : ballon · chat · maison · bonbon", "ballon, maison, bonbon"),
        ("Trimestre 3", "Construire une phrase simple", "Yasmine lit.", "Mets en ordre : lit · Yasmine · livre · un → ____________", "Yasmine lit un livre."),
    ]
    for idx, (trim, title, model, q, a) in enumerate(sons, 1):
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">CP Fiche {idx} : {html.escape(title)}</h2><span class="sheet-title-ar">Français CP · {trim}</span></div>
        <div class="ex-card"><div class="ex-head"><span class="ex-num">Écriture guidée sur lignes</span></div>{line_box(model)}{line_box(model)}</div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Je m'entraîne</span><span class="ex-pts">5 pts</span></div><p style="color:#000;">{html.escape(q)}</p><div class="work-area" style="min-height:24mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("PARCOURS BILINGUE CP · 1AP", trim, body, pg))
        all_answers.append((f"CP Fiche {idx} (p.{pg})", a))
        pg += 1

    # 2. 10 Premiers Récits doux (6 ans)
    pg_recits = pg
    recits = [
        ("Trimestre 1", "1. Le petit chat Mimi", "Mimi est un petit chat blanc. Il aime boire du lait tiède le matin. Ensuite, il joue dans le jardin avec une boule de laine bleue. Yasmine caresse doucement Mimi qui ronronne.", "De quelle couleur est Mimi ? Avec quoi joue-t-il ?", "Blanc ; avec une boule de laine bleue."),
        ("Trimestre 1", "2. La pomme rouge de Amine", "Amine va à l'école avec son beau cartable. Dans sa poche, il a une grosse pomme rouge. À la récréation, il partage la pomme avec son ami Sami. Les deux garçons sont très contents.", "Que partage Amine avec Sami à la récréation ?", "Une grosse pomme rouge."),
        ("Trimestre 1", "3. Le soleil et le nuage", "Ce matin, un petit nuage gris cache le soleil. Les fleurs du balcon attendent la lumière. Tout à coup, le vent souffle doucement et chasse le nuage. Le soleil brille de nouveau !", "Qui chasse le petit nuage gris ?", "Le vent."),
        ("Trimestre 2", "4. La tortue Loulou", "Loulou est une petite tortue verte qui marche très lentement. Elle cherche une feuille de salade fraîche pour son déjeuner. Dans l'herbe, elle trouve une belle feuille bien verte et se régale.", "Que mange Loulou pour son déjeuner ?", "Une feuille de salade fraîche."),
        ("Trimestre 2", "5. Le cerf-volant de Yasmine", "Papa fabrique un cerf-volant jaune et bleu pour Yasmine. Ils vont au parc par une belle journée venteuse. Le cerf-volant monte haut dans le ciel bleu comme un oiseau joyeux.", "De quelles couleurs est le cerf-volant ?", "Jaune et bleu."),
        ("Trimestre 2", "6. Les trois canetons", "Sur la mare bleue, trois petits canetons suivent leur maman canne en file indienne. Coin-coin ! Ils apprennent à plonger leur bec dans l'eau claire pour chercher à manger.", "Combien de canetons suivent leur maman ?", "Trois canetons."),
        ("Trimestre 2", "7. Le boulanger du quartier", "Très tôt le matin, le boulanger allume son grand four chaud. Une bonne odeur de pain doré remplit toute la rue. Les voisins viennent acheter des baguettes croustillantes.", "Quelle odeur remplit la rue le matin ?", "Une bonne odeur de pain doré."),
        ("Trimestre 3", "8. La graine magique", "Yasmine met une graine de haricot dans un pot avec du coton humide. Chaque jour, elle observe le pot près de la fenêtre. Après cinq jours, une jolie tige verte apparaît !", "Où Yasmine met-elle la graine de haricot ?", "Dans un pot avec du coton humide."),
        ("Trimestre 3", "9. Le voyage en train", "Samedi, toute la famille monte dans le grand train bleu pour visiter grand-mère. Par la fenêtre, Yasmine voit des collines vertes, des moutons blancs et des oliviers.", "Que voit Yasmine par la fenêtre du train ?", "Des collines vertes, des moutons et des oliviers."),
        ("Trimestre 3", "10. Le goûter de fin d'année", "C'est le dernier jour d'école ! Les élèves de 1AP ont préparé des jus d'orange et des gâteaux au miel. La maîtresse félicite chacun pour ses progrès en lecture.", "Qu'ont préparé les élèves pour la fête ?", "Des jus d'orange et des gâteaux au miel."),
    ]
    fr_imgs = [
        "fr_1ap_01_mimi.jpg", "fr_1ap_02_pomme.jpg", "fr_1ap_03_soleil.jpg", "fr_1ap_04_tortue.jpg",
        "fr_1ap_05_cerf_volant.jpg", "fr_1ap_06_canetons.jpg", "fr_1ap_07_boulanger.jpg",
        "fr_1ap_08_graine.jpg", "fr_1ap_09_train.jpg", "fr_1ap_10_gouter.jpg",
    ]
    for idx_r, (trim, title, txt, q, a) in enumerate(recits):
        img_fn = fr_imgs[idx_r]
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">Lecture 1AP</span></div>
        <div style="display:flex; gap:5mm; align-items:center; margin-bottom:2mm;">
          <div style="width:48mm; height:64mm; flex-shrink:0; border-radius:10px; overflow:hidden; border:1.5px solid #e2cbb5; background:#fff;"><img src="../assets/illustrations_1AP/lectures/{img_fn}" alt="{html.escape(title)}" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
          <div class="tip-box" style="flex:1; font-size:11.5pt; line-height:1.9; color:#000; padding:5mm; margin:0;">{html.escape(txt)}</div>
        </div>
        <div class="ex-card" style="flex:1; margin-top:4mm;">
          <div class="ex-head"><span class="ex-num">Compréhension &amp; Copie</span><span class="ex-pts">4 pts</span></div>
          <p style="color:#000;"><strong>1. {html.escape(q)}</strong></p>
          <div class="work-area" style="min-height:18mm; border-color:#000; margin-bottom:4mm;"></div>
          <p style="color:#000;"><strong>2. Recopie une phrase du texte sur la ligne :</strong></p>
          <div class="work-area" style="min-height:18mm; border-color:#000;"></div>
        </div>
        """
        pages.append(make_page("PREMIERS RÉCITS · 1AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    # 3. 6 Bilans CP T1-T3
    pg_dev = pg
    bilans = [
        ("Trimestre 1", "Bilan CP 1 · Trimestre 1", "Entoure les voyelles : a · m · i · l · o · u · p · é", "a, i, o, u, é"),
        ("Trimestre 1", "Bilan CP 2 · Trimestre 1", "Relie la syllabe au mot : ma → (maman / moto) | li → (lit / lune)", "maman ; lit"),
        ("Trimestre 2", "Bilan CP 3 · Trimestre 2", "Complète avec « un » ou « une » : ___ tortue · ___ tapis · ___ pomme · ___ rat", "une, un, une, un"),
        ("Trimestre 2", "Bilan CP 4 · Trimestre 2", "Remets les syllabes en ordre : ma - to - te → ________ | pa - pa → ________", "tomate ; papa"),
        ("Trimestre 3", "Bilan CP 5 · Trimestre 3", "Complète avec « est » ou « sont » : Le chat ___ blanc. Les fleurs ___ belles.", "est ; sont"),
        ("Trimestre 3", "Bilan Final CP · Trimestre 3", "Écris 2 phrases simples pour dire ce que tu aimes à l'école.", "Production libre"),
    ]
    for trim, title, q, a in bilans:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} (1AP)</h2><span class="sheet-title-ar">Évaluation CP</span></div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Évaluation {trim}</span><span class="ex-pts">10 pts</span></div><p style="color:#000; font-size:11pt;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("BILANS FRANÇAIS CP · 1AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    from langues_lot2 import build_dictees_fr, build_grammaire_pages, upgrade_writing_rulings
    pg_lot2 = pg
    gr_pages, gr_ans, pg = build_grammaire_pages("1AP", pg)
    pages.extend(gr_pages)
    all_answers.extend(gr_ans)
    df_pages, df_ans, pg = build_dictees_fr("1AP", pg)
    pages.extend(df_pages)
    all_answers.extend(df_ans)

    # 4. Corrigés paginés (14 max)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 1AP TOME 2", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title">Sommaire — Tome 2 (1AP · CP)</h2>
    <div class="toc-group">
      <div class="toc-row"><span>1. Sons, Syllabes &amp; Écriture guidée CP (12 fiches T1–T3)</span><span class="toc-pg">p. {pg_sons}</span></div>
      <div class="toc-row"><span>2. Mes 10 premiers récits doux &amp; compréhension</span><span class="toc-pg">p. {pg_recits}</span></div>
      <div class="toc-row"><span>3. 6 Bilans &amp; Évaluations CP (T1, T2, T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>4. Grammaire visuelle &amp; 3 Dictées Seyès (T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
      <div class="toc-row"><span>5. Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "1AP · Tome 2", toc, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 2 (1AP) - Français CP & Premiers Récits</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>""")
    html_out = out_dir / "tome2_1ap.html"
    pdf_out = out_dir / "Tome2_1AP_Mes_premiers_recits_et_francais_CP.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
