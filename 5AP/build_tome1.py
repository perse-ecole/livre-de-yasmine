"""Générateur complet du Tome 1 (5AP) : Mathématiques & Géométrie (Pourcentages, Volumes, Échelles, تقييم المكتسبات)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 5AP · Algérie</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 1 · 5AP · PRÉPARATION CEM</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mathématiques & Géométrie (5AP)</h2>
        <div class="cover-badges"><span class="badge">Pourcentages · Échelles · Volumes</span><span class="badge">Fractions & Décimaux avancés</span><span class="badge badge-accent">Sujets تقييم المكتسبات & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome1.jpg" alt="Couverture 5AP Tome 1" /></div>
        <p class="cover-desc">24 fiches progressives (T1–T3), 3 sujets complets types تقييم المكتسبات et cahier des corrigés détaillés.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>5e Année Primaire (5AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    themes = [
        ("Trimestre 1", "Les grands nombres (milliards & millions)", "1 250 000 + 750 000 = 2 000 000.", 250000),
        ("Trimestre 1", "Opérations sur les nombres décimaux (+, -, ×)", "3,4 × 2,5 = 8,50 (compte le total de chiffres après la virgule).", 145),
        ("Trimestre 1", "Division décimale et quotient approché", "25 ÷ 4 = 6,25.", 125),
        ("Trimestre 1", "Addition et soustraction de fractions (même dénominateur puis différents)", "1/2 + 1/4 = 2/4 + 1/4 = 3/4.", 120),
        ("Trimestre 1", "Multiplier une fraction par un nombre", "Les 3/4 de 200 DA = (200 ÷ 4) × 3 = 150 DA.", 200),
        ("Trimestre 1", "Angles (aigu, droit, obtus, plat) & rapporteur", "Un angle droit = 90° ; un angle plat = 180°.", 90),
        ("Trimestre 1", "Symétrie, médiatrice et bissectrice", "La médiatrice coupe un segment perpendiculairement en son milieu.", 160),
        ("Trimestre 1", "Problèmes T1 : fractions et décimaux", "Pose clairement chaque étape du raisonnement.", 480),
        ("Trimestre 2", "La proportionnalité et la règle de trois", "4 cahiers -> 320 DA ; 1 cahier -> 80 DA ; 7 cahiers -> 560 DA.", 320),
        ("Trimestre 2", "Les pourcentages (%) : remises et augmentations", "20 % de 1 500 DA = (1 500 × 20) ÷ 100 = 300 DA.", 1500),
        ("Trimestre 2", "Vitesse moyenne, distance et temps", "Distance = Vitesse × Temps (d = v × t).", 80),
        ("Trimestre 2", "Échelles de cartes et plans (1/10 000)", "À l'échelle 1/100, 5 cm sur le plan = 500 cm = 5 m en réalité.", 500),
        ("Trimestre 2", "Aire du triangle, du losange et du disque", "Aire du triangle = (Base × hauteur) ÷ 2.", 24),
        ("Trimestre 2", "Périmètre du cercle (circonférence = π × D)", "Avec π ≈ 3,14 : si D = 10 cm, P ≈ 31,4 cm.", 10),
        ("Trimestre 2", "Conversions d'aires (km², ha, m², cm²)", "1 hectare (ha) = 10 000 m² ; 1 m² = 10 000 cm².", 10000),
        ("Trimestre 2", "Problèmes T2 : pourcentages et géométrie", "Vérifie toujours les unités avant de calculer.", 2400),
        ("Trimestre 3", "Les solides : patrons du cube et du pavé droit", "Un cube a 6 faces, 12 arêtes et 8 sommets.", 12),
        ("Trimestre 3", "Volume du cube et du pavé droit (cm³, m³)", "V(pavé) = L × l × h ; 1 dm³ = 1 Litre.", 60),
        ("Trimestre 3", "Durées complexes (addition et soustraction sexagésimale)", "1 h = 60 min ; 1 min = 60 s.", 180),
        ("Trimestre 3", "Statistiques : moyenne, tableaux et diagrammes", "Moyenne = somme des notes ÷ nombre de notes.", 16),
        ("Trimestre 3", "Problèmes de synthèse : budget familial & achats", "Calcule le prix après remise puis la monnaie rendue.", 3500),
        ("Trimestre 3", "Problèmes de synthèse : géométrie & agriculture", "Aire du terrain -> récolte totale -> bénéfice.", 4500),
        ("Trimestre 3", "Entraînement intensif au calcul rapide", "× 0,5 = ÷ 2 ; × 0,25 = ÷ 4 ; × 100.", 640),
        ("Trimestre 3", "Grand bilan annuel 5AP (Prêt pour le CEM !)", "Toutes les compétences clés de la 5AP.", 5000),
    ]

    pg = 3
    for idx, (trim, title, tip, base) in enumerate(themes):
        p1 = [
            (f"10 % de {base} =", str(base // 10)),
            (f"50 % de {base} =", str(base // 2)),
            (f"3,5 × 10 =", "35"),
            (f"48,6 ÷ 10 =", "4,86"),
            (f"3/4 de 100 =", "75"),
            (f"{base} + 250 =", str(base + 250)),
        ]
        pills = "".join(f'<div class="math-pill"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q, _ in p1)
        a_tri, h_tri = (idx % 6) + 10, (idx % 4) + 6
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">رِيَاضِيَّاتٌ · ٥ ابْتِدَائِيّ</span></div>
        <div class="tip-box"><b>Méthode 5AP :</b> {html.escape(tip)}</div>
        <div class="ex-card"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Calcul mental & automatismes</span></div><div class="grid-3">{pills}</div></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Situation problème</span></div>
          <div class="problem-box">Un terrain triangulaire mesure {a_tri} m de base et {h_tri} m de hauteur. Calcule son aire. Un arbre produit 25 kg d'olives par 3 m² : combien de kg récolte-t-on ?
            <div class="work-area" style="min-height:36mm;">Solutions détaillées :</div>
          </div>
        </div>
        """
        pages.append(make_page("MATHÉMATIQUES · 5AP", trim, body, pg))
        aire = (a_tri * h_tri) / 2
        ans = "Ex.1: " + ", ".join(a for _, a in p1) + f" | Ex.2: Aire={aire}m², Récolte={(aire/3)*25:.1f}kg"
        all_answers.append((f"Fiche {idx+1} (p.{pg})", ans))
        pg += 1

    pg_exam = pg
    exams = [
        ("Sujet Type تقييم المكتسبات — 1 (5AP)", "Trimestre 1", [("Calcule : 45,6 × 3,2 = __ ; 12,48 ÷ 4 = __ ; 2/5 + 1/5 = __", "145,92 ; 3,12 ; 3/5"), ("Un pantalon coûte 2 000 DA. Le vendeur fait une remise de 15 %. Quel est le nouveau prix ?", "Remise=300 DA ; Nouveau prix=1 700 DA")]),
        ("Sujet Type تقييم المكتسبات — 2 (5AP)", "Trimestre 2", [("Une voiture roule à 80 km/h pendant 2 h 30 min. Quelle distance parcourt-elle ?", "80 × 2,5 = 200 km"), ("Calcule le périmètre d'un cercle de diamètre 20 cm (π = 3,14).", "62,8 cm")]),
        ("Sujet Type Examen Final 5AP → CEM", "Trimestre 3", [("Un réservoir en pavé droit mesure 5 m × 3 m × 2 m. Quel est son volume en m³ puis en Litres ?", "30 m³ = 30 000 L"), ("Sur un plan à l'échelle 1/500, une rue mesure 8 cm. Quelle est sa longueur réelle en mètres ?", "8 × 500 = 4 000 cm = 40 m")]),
    ]
    for title, trim, qs in exams:
        cards = "".join(f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{j}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:32mm;">Réponse :</div></div>' for j, (q, _) in enumerate(qs, 1))
        pages.append(make_page("ÉVALUATION · تَقْيِيمُ الْمُكْتَسَبَاتِ", trim, f'<div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div>{cards}', pg))
        all_answers.append((f"{title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    from banque_sujets import build_maths_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_maths_devoirs("5AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    pg_ans = pg
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 5AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "5AP · Tome 1", f'<h2 class="toc-title">Sommaire — Tome 1 (5AP)</h2><div class="toc-group"><div class="toc-row"><span>Trimestre 1 : Décimaux, Fractions, Angles (8 fiches)</span><span class="toc-pg">p. 3</span></div><div class="toc-row"><span>Trimestre 2 : Pourcentages, Vitesse, Échelles, Cercle (8 fiches)</span><span class="toc-pg">p. 11</span></div><div class="toc-row"><span>Trimestre 3 : Volumes, Statistiques, Problèmes CEM (8 fiches)</span><span class="toc-pg">p. 19</span></div><div class="toc-row"><span>3 Sujets تقييم المكتسبات & Corrigés</span><span class="toc-pg">p. {pg_exam}</span></div><div class="toc-row"><span>6 Devoirs &amp; Compositions officiels (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div></div>', 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 1 (5AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "5AP"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_out = out_dir / "tome1_5ap.html"
    pdf_out = out_dir / "Tome1_5AP_Mathematiques_et_Geometrie.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
