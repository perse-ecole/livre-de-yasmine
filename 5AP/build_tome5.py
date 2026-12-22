"""Générateur complet du Tome 5 (5AP) : Sciences 5AP, Histoire contemporaine d'Algérie, Diplôme Primaire & Corrigés."""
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
      <div class="page-footer"><span>La Collection de Yasmine · 5AP · Tome 5</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 5 · 5AP · SCIENCES, ALGÉRIE & DIPLÔME PRIMAIRE</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Je découvre, je joue, je crée (5AP)</h2>
        <div class="cover-badges"><span class="badge">Sciences 5AP</span><span class="badge">Histoire Contemporaine d'Algérie</span><span class="badge badge-accent">Diplôme Fin de Primaire & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome5.jpg" alt="Couverture 5AP Tome 5" /></div>
        <p class="cover-desc">Sciences 5AP, histoire contemporaine de l'Algérie (Émir Abdelkader, Révolution, Indépendance), diplôme de fin de primaire et corrigés.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>5e Année Primaire (5AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    items = [
        ("SCIENCES 5AP", "Trimestre 1", "Les muscles, les articulations et le mouvement", "Les muscles se contractent et tirent sur les os autour des articulations (coude, genou) pour créer le mouvement.", "Cite deux articulations de ton corps.", "Le coude, le genou, l'épaule, la cheville."),
        ("SCIENCES 5AP", "Trimestre 2", "Les écosystèmes et l'équilibre naturel", "Un écosystème réunit des êtres vivants (faune, flore) et leur milieu (sol, eau, climat). Protéger les forêts prévient la désertification.", "Pourquoi le Barrage Vert en Algérie est-il important ?", "Pour stopper l'avancée du désert et protéger les terres."),
        ("SCIENCES 5AP", "Trimestre 3", "Sécurité électrique et énergies propres", "Ne jamais toucher une prise ou un appareil électrique avec les mains mouillées. L'eau conduit l'électricité !", "Quelle règle d'or faut-il respecter avec l'électricité ?", "Ne jamais toucher avec les mains mouillées."),
        ("SCIENCES 5AP", "Trimestre 2", "La reproduction et la protection des espèces", "Les animaux ovipares pondent des œufs ; les vivipares mettent au monde des petits. Préserver les habitats protège la biodiversité algérienne.", "Quelle est la différence entre un animal ovipare et un animal vivipare ?", "L'ovipare pond des œufs, le vivipare donne naissance à des petits."),
        ("SCIENCES 5AP", "Trimestre 3", "Les énergies renouvelables en Algérie", "Le Sahara algérien possède un immense potentiel d'énergie solaire, complété par l'énergie éolienne, qui ne polluent pas l'atmosphère.", "Pourquoi l'énergie solaire est-elle dite renouvelable ?", "Parce que le Soleil est une source inépuisable et propre."),
        ("JEUX & LOGIQUE", "5AP → CEM", "Défis de Logique & Culture Générale (Préparation CEM)", "Mobilise tes connaissances en maths et en sciences pour résoudre ces défis.", "Résous : 1) Un cycliste parcourt 24 km en 2 heures. Quelle est sa vitesse moyenne ? 2) Suite : 3, 9, 27, ___. 3) Quel est l'organe qui pompe le sang ?", "1) 12 km/h | 2) 81 (×3) | 3) Le cœur."),
        ("HISTOIRE ALGÉRIE", "5AP", "L'Émir Abdelkader et les résistances populaires", "L'Émir Abdelkader fonda l'État algérien moderne au XIXe siècle et résista courageusement, suivi par Lalla Fatma N'Soumer, El Mokrani et Cheikh Bouamama.", "Cite deux grandes figures de la résistance populaire algérienne.", "L'Émir Abdelkader, Lalla Fatma N'Soumer, El Mokrani..."),
        ("HISTOIRE ALGÉRIE", "5AP", "La Glorieuse Révolution du 1er Novembre 1954", "Le 1er Novembre 1954, le peuple algérien déclencha la guerre de libération nationale pour recouvrer sa souveraineté et sa liberté.", "Quelle est la date du déclenchement de la Révolution algérienne ?", "Le 1er Novembre 1954."),
        ("HISTOIRE ALGÉRIE", "5AP", "Le 5 Juillet 1962 : L'Indépendance de l'Algérie", "Après d'immenses sacrifices, l'Algérie recouvre son indépendance le 5 Juillet 1962. Aujourd'hui, les jeunes construisent l'avenir par le savoir et le travail.", "Quelle date célèbre l'Indépendance de l'Algérie ?", "Le 5 Juillet 1962."),
    ]
    for kicker, pill, title, tip, q, a in items:
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div><div class="tip-box"><b>À retenir (5AP) :</b> {html.escape(tip)}</div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:42mm;">Réponse :</div></div>"""
        pages.append(make_page(kicker, pill, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    pg_dip = pg
    dip = """<div class="diploma-box"><div><div class="ar" style="font-size:18pt; color:var(--tome-primary); font-weight:700;">شَهَادَةُ نَجَاحٍ · نِهَايَةُ التَّعْلِيمِ الِابْتِدَائِيِّ</div><h2 style="font-size:23pt; color:var(--tome-primary);">DIPLÔME DE FIN DE PRIMAIRE · 5AP → CEM</h2></div><div style="font-size:13pt; line-height:1.9;">Décerné avec grande fierté à :<br/><span style="display:inline-block; width:100mm; border-bottom:2px solid var(--tome-primary); margin:3mm 0;"></span><br/>pour avoir brillamment achevé toute la collection <b>2AP → 5AP</b>.<br/><b style="color:var(--tome-accent);">En route vers le Collège (CEM) !</b></div><div><span>Date : ____/____/20____</span></div></div>"""
    pages.append(make_page("DIPLÔME DE FIN DE PRIMAIRE", "Félicitations !", dip, pg))
    pg += 1

    pg_ans = pg
    cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in all_answers)
    pages.append(make_page("CORRIGÉS · 5AP TOME 5", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés</h2></div><div class="ans-grid">{cards}</div>', pg))

    pages[1] = make_page("SOMMAIRE", "5AP · Tome 5", f'<h2 class="toc-title">Sommaire — Tome 5 (5AP)</h2><div class="toc-group"><div class="toc-row"><span>Sciences 5AP (mouvement, écosystèmes, sécurité électrique)</span><span class="toc-pg">p. 3</span></div><div class="toc-row"><span>Histoire contemporaine de l\'Algérie (Résistance, 1er Nov, 5 Juillet)</span><span class="toc-pg">p. 6</span></div><div class="toc-row"><span>Diplôme de fin de Primaire (5AP → CEM) & Corrigés</span><span class="toc-pg">p. {pg_dip}</span></div></div>', 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 5 (5AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "5AP"
    html_out = out_dir / "tome5_5ap.html"
    pdf_out = out_dir / "Tome5_5AP_Je_decouvre_je_joue_je_cree.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
