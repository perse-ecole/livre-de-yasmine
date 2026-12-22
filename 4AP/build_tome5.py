"""Générateur complet du Tome 5 (4AP) : Sciences 4AP, Histoire de l'Algérie, Jeux, Diplôme 4AP & Corrigés."""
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


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 5 · 4AP · SCIENCES, HISTOIRE D'ALGÉRIE & JEUX</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Je découvre, je joue, je crée (4AP)</h2>
        <div class="cover-badges"><span class="badge">Sciences 4AP</span><span class="badge">Histoire Islamique de l'Algérie</span><span class="badge badge-accent">Diplôme 4AP & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_4AP/cover_tome5.jpg" alt="Couverture 4AP Tome 5" /></div>
        <p class="cover-desc">Sciences 4AP, histoire de l'Algérie médiévale, sudokus, diplôme 4AP et corrigés.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>4e Année Primaire (4AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    items = [
        ("SCIENCES 4AP", "Trimestre 1", "La circulation sanguine et le cœur", "Le cœur pompe le sang dans tout le corps à travers les artères et les veines.", "Quel organe agit comme une pompe pour faire circuler le sang ?", "Le cœur."),
        ("SCIENCES 4AP", "Trimestre 2", "Le circuit électrique simple", "Un circuit fermé comprend : une pile (générateur), des fils, un interrupteur et une lampe.", "La lampe s'allume-t-elle si l'interrupteur est ouvert ?", "Non, le circuit doit être fermé."),
        ("SCIENCES 4AP", "Trimestre 1", "La respiration et la qualité de l'air", "L'air inspiré apporte le dioxygène (O₂) aux poumons ; l'air expiré rejette le dioxyde de carbone (CO₂). Aérer les salles protège nos poumons.", "Quel gaz essentiel entre dans nos poumons lors de l'inspiration ?", "Le dioxygène (O₂)."),
        ("SCIENCES 4AP", "Trimestre 1", "La digestion et l'équilibre alimentaire", "Les nutriments passent dans le sang au niveau de l'intestin grêle. Une alimentation variée (fruits, légumes, protéines, eau) donne de l'énergie.", "Où les nutriments passent-ils dans le sang ?", "Dans l'intestin grêle."),
        ("SCIENCES 4AP", "Trimestre 2", "Les changements d'état de l'eau", "L'eau passe de l'état solide (glace < 0°C) à liquide (fusion) puis à vapeur à 100°C (évaporation).", "À quelle température l'eau pure gèle-t-elle et bout-elle ?", "Elle gèle à 0 °C et bout à 100 °C."),
        ("SCIENCES 4AP", "Trimestre 3", "Le système solaire, le jour, la nuit et les saisons", "La Terre tourne sur elle-même en 24h (alternance jour/nuit) et autour du Soleil en 365 jours (les 4 saisons). 8 planètes composent le système solaire.", "Quelle est la durée d'une rotation complète de la Terre sur elle-même ?", "24 heures (1 jour)."),
        ("SCIENCES 4AP", "Trimestre 3", "L'eau potable, la pollution et la protection de la nature", "L'eau est vitale : les stations d'épuration traitent l'eau et nous devons trier les déchets et protéger nos forêts.", "Cite deux moyens de réduire la pollution autour de nous.", "Trier les déchets, économiser l'eau, planter des arbres."),
        ("JEUX & LOGIQUE", "4AP", "Défi Logique & Énigmes Scientifiques (4AP)", "Observe bien les indices scientifiques et la progression logique des nombres.", "Complète : 1) Un arbre produit de l'___ grâce à la lumière. 2) Suite logique : 2, 6, 12, 20, ___, ___.", "1) oxygène | 2) 30, 42 (+4, +6, +8, +10, +12)."),
        ("HISTOIRE ALGÉRIE", "4AP", "Les Rostémides (Tahert / Tiaret)", "Fondé au VIIIe siècle par Abderrahmane Ibn Rostom, l'État rostémide fit de Tahert un grand centre de science et de tolérance.", "Quelle ville fut la capitale des Rostémides ?", "Tahert (près de Tiaret)."),
        ("HISTOIRE ALGÉRIE", "4AP", "Les Hammadites (Qal'a des Béni Hammad & Béjaïa)", "Au XIe siècle, les Hammadites bâtirent la Qal'a des Béni Hammad puis firent de Béjaïa un foyer de sciences (où étudia Fibonacci).", "Quelle ville devint un grand centre mathématique sous les Hammadites ?", "Béjaïa."),
        ("HISTOIRE ALGÉRIE", "4AP", "Les Zianides de Tlemcen", "Fondé par Yaghmoracen Ibn Ziane au XIIIe siècle, le royaume zianide fit briller Tlemcen par ses mosquées, ses médersas et ses arts.", "Qui fonda le royaume zianide de Tlemcen ?", "Yaghmoracen Ibn Ziane."),
    ]
    for kicker, pill, title, tip, q, a in items:
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div><div class="tip-box"><b>À retenir :</b> {html.escape(tip)}</div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:42mm;">Réponse :</div></div>"""
        pages.append(make_page(kicker, pill, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    pg_dip = pg
    dip = """<div class="diploma-box"><div><div class="ar" style="font-size:18pt; color:var(--tome-primary); font-weight:700;">شَهَادَةُ نَجَاحٍ · ٤ ابْتِدَائِيّ</div><h2 style="font-size:24pt; color:var(--tome-primary);">DIPLÔME DE RÉUSSITE · 4AP</h2></div><div style="font-size:13pt; line-height:1.9;">Décerné à : <span style="display:inline-block; width:100mm; border-bottom:2px solid var(--tome-primary);"></span><br/>Pour sa réussite aux <b>5 Tomes de 4AP</b>. En route vers la <b>5AP</b> !</div><div><span>Date : ____/____/20____</span></div></div>"""
    pages.append(make_page("DIPLÔME · 4AP", "Bravo !", dip, pg))
    pg += 1

    pg_ans = pg
    cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in all_answers)
    pages.append(make_page("CORRIGÉS · 4AP TOME 5", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés</h2></div><div class="ans-grid">{cards}</div>', pg))

    pages[1] = make_page("SOMMAIRE", "4AP · Tome 5", f'<h2 class="toc-title">Sommaire — Tome 5 (4AP)</h2><div class="toc-group"><div class="toc-row"><span>Sciences 4AP (cœur, électricité, système solaire, environnement)</span><span class="toc-pg">p. 3</span></div><div class="toc-row"><span>Histoire de l\'Algérie (Rostémides, Hammadites, Zianides)</span><span class="toc-pg">p. 7</span></div><div class="toc-row"><span>Diplôme 4AP & Corrigés</span><span class="toc-pg">p. {pg_dip}</span></div></div>', 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 5 (4AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "4AP"
    html_out = out_dir / "tome5_4ap.html"
    pdf_out = out_dir / "Tome5_4AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
