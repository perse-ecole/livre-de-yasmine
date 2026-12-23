"""Générateur complet du Tome 1 (1AP) : Mathématiques 1AP, Graphisme 0–9, Devoirs T1–T3 & Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome1">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 1</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def writing_line(digit: str, count: int = 8) -> str:
    trace = "".join(f'<span style="color:#b8c7d9; font-size:20pt; font-weight:800; letter-spacing:8mm;">{html.escape(digit)}</span>' for _ in range(count))
    return f"""
    <div style="border:1.5px solid #000000; border-radius:6px; padding:2.5mm 4mm; margin:2mm 0; background:repeating-linear-gradient(to bottom, transparent 0, transparent 5mm, #d9e6f2 5mm, #d9e6f2 5.4mm);">
      <span style="color:#000000; font-size:20pt; font-weight:900; margin-right:6mm;">{html.escape(digit)}</span>{trace}
    </div>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome1">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Mathématiques &amp; Graphisme · 1AP (6 ans)</p>
        <div class="cover-pills"><span class="cover-pill">Programme 1AP (الجيل الثاني)</span><span class="cover-pill">Chiffres 0–9 &amp; 0–99</span><span class="cover-pill">T1–T3 + Corrigés</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:10mm;">
        <div style="border:4px solid #1e6fb8; border-radius:18px; padding:12mm; text-align:center; background:linear-gradient(135deg,#eef7ff 0%,#ffffff 100%); width:100%;">
          <div style="font-size:38pt; font-weight:900; color:#1e6fb8;">1AP · رِيَاضِيَّاتٌ</div>
          <div style="font-size:15pt; font-weight:800; color:#0f3e6e; margin-top:4mm;">Graphisme 0–9 · Calcul · Géométrie · Problèmes</div>
          <div style="font-size:11pt; color:#475569; margin-top:3mm;">Trimestres 1, 2 et 3 · Devoirs &amp; Corrigés</div>
        </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Programme officiel algérien de 1ère Année Primaire : écriture guidée des chiffres 0 à 9, dénombrement jusqu'à 99, additions, soustractions, repérage spatial, lexique FR/AR et devoirs T1–T3.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 1</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. Graphisme des chiffres 0 à 9 (5 pages, 2 chiffres par page)
    pg_graph = pg
    digit_pairs = [
        ("0", "Zéro (صِفْرٌ)", "1", "Un (وَاحِدٌ)"),
        ("2", "Deux (اِثْنَانِ)", "3", "Trois (ثَلَاثَةٌ)"),
        ("4", "Quatre (أَرْبَعَةٌ)", "5", "Cinq (خَمْسَةٌ)"),
        ("6", "Six (سِتَّةٌ)", "7", "Sept (سَبْعَةٌ)"),
        ("8", "Huit (ثَمَانِيَةٌ)", "9", "Neuf (تِسْعَةٌ)"),
    ]
    for d1, l1, d2, l2 in digit_pairs:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Graphisme &amp; Écriture : {d1} et {d2}</h2><span class="sheet-title-ar ar">كِتَابَةُ الْأَرْقَامِ</span></div>
        <div class="tip-box"><strong>Conseil 1AP :</strong> Tiens bien ton crayon et trace chaque chiffre sur les lignes du cahier en suivant le modèle.</div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">{html.escape(l1)}</span></div>
          {writing_line(d1)}
          {writing_line(d1)}
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">{html.escape(l2)}</span></div>
          {writing_line(d2)}
          {writing_line(d2)}
          <p style="color:#000000; margin-top:3mm;"><strong>Dessine {d2} étoiles :</strong></p>
          <div class="work-area" style="min-height:14mm; border-color:#000000;"></div>
        </div>
        """
        pages.append(make_page("GRAPHISME 1AP · كِتَابَةٌ", "Trimestre 1", body, pg))
        pg += 1

    # 2. 18 Fiches progressives Maths 1AP (6 par trimestre)
    pg_t1 = pg
    fiches_1ap = [
        # T1 (0-19)
        ("Trimestre 1", "Dénombrer de 1 à 10", "Compte et complète : 1 · 2 · ___ · 4 · ___ · 6 · ___ · 8 · ___ · 10", "3, 5, 7, 9", "Entoure le plus grand : (5 / 8) · (9 / 3) · (7 / 10)", "8 ; 9 ; 10"),
        ("Trimestre 1", "Repérage spatial : devant / derrière / sur / sous", "Complète : Le livre est ____ la table. Le cartable est ____ la chaise.", "sur / sous", "Dessine une balle à GAUCHE d'une boîte et un crayon à DROITE.", "Dessin gauche/droite"),
        ("Trimestre 1", "Comparer avec < , > ou =", "Compare : 4 ___ 7 | 9 ___ 6 | 5 ___ 5 | 8 ___ 2", "< ; > ; = ; >", "Range du plus petit au plus grand : 8 · 2 · 9 · 4 · 1", "1 < 2 < 4 < 8 < 9"),
        ("Trimestre 1", "Compléments à 10", "Complète : 5 + ___ = 10 | 7 + ___ = 10 | 4 + ___ = 10 | 8 + ___ = 10", "5 ; 3 ; 6 ; 2", "Amine a 6 billes. Combien lui manque-t-il pour avoir 10 billes ?", "4 billes"),
        ("Trimestre 1", "Nombres de 11 à 19", "10 + 3 = ___ | 10 + 7 = ___ | 15 = 10 + ___ | 19 = 10 + ___", "13 ; 17 ; 5 ; 9", "Écris en chiffres : douze = ___ · seize = ___ · dix-huit = ___", "12 ; 16 ; 18"),
        ("Trimestre 1", "Petites additions jusqu'à 19", "6 + 3 = ___ | 8 + 4 = ___ | 12 + 5 = ___ | 10 + 9 = ___", "9 ; 12 ; 17 ; 19", "Problème : Yasmine a 7 bonbons. Elle en reçoit 5. Combien en a-t-elle ?", "12 bonbons"),
        # T2 (20-69)
        ("Trimestre 2", "Les dizaines entières (10 à 60)", "10 · 20 · ___ · 40 · ___ · 60 | 3 dizaines = ___ · 5 dizaines = ___", "30, 50 | 30, 50", "Calcule : 20 + 10 = ___ | 40 + 20 = ___ | 50 − 10 = ___", "30 ; 60 ; 40"),
        ("Trimestre 2", "Nombres jusqu'à 49 : Dizaines & Unités", "34 = ___ dizaines et ___ unités | 48 = ___ d et ___ u", "3d 4u ; 4d 8u", "Compare : 29 ___ 31 | 45 ___ 39 | 40 + 7 ___ 47", "< ; > ; ="),
        ("Trimestre 2", "Soustractions simples", "9 − 4 = ___ | 15 − 5 = ___ | 18 − 6 = ___ | 20 − 10 = ___", "5 ; 10 ; 12 ; 10", "Problème : Dans un panier il y a 16 pommes. On mange 4 pommes. Combien reste-t-il ?", "12 pommes"),
        ("Trimestre 2", "Nombres de 50 à 69", "Écris en chiffres : cinquante-trois = ___ · soixante-deux = ___ · soixante-neuf = ___", "53 ; 62 ; 69", "Range du plus grand au plus petit : 54 · 68 · 49 · 61", "68 > 61 > 54 > 49"),
        ("Trimestre 2", "Addition posée sans retenue", "Pose et calcule : 23 + 14 = ___ | 41 + 25 = ___ | 32 + 16 = ___", "37 ; 66 ; 48", "Vérifie : 50 + 18 = ___ | 30 + 29 = ___", "68 ; 59"),
        ("Trimestre 2", "Formes géométriques (Carré, Triangle, Cercle)", "Combien de côtés a un triangle ? ___ | Un carré ? ___", "3 ; 4", "Trace un carré et un triangle à la règle dans la case.", "Tracé propre"),
        # T3 (70-99)
        ("Trimestre 3", "Nombres de 70 à 99", "70 + 5 = ___ | 80 + 9 = ___ | 90 + 4 = ___ | 99 − 1 = ___", "75 ; 89 ; 94 ; 98", "Écris en chiffres : soixante-douze = ___ · quatre-vingt-cinq = ___", "72 ; 85"),
        ("Trimestre 3", "Doubles et moitiés simples", "Double de 3 = ___ · Double de 5 = ___ · Double de 10 = ___", "6 ; 10 ; 20", "Moitié de 4 = ___ · Moitié de 8 = ___ · Moitié de 10 = ___", "2 ; 4 ; 5"),
        ("Trimestre 3", "Addition posée avec retenue (1AP)", "Pose et calcule : 28 + 15 = ___ | 37 + 26 = ___", "43 ; 63", "Calcule en ligne : 45 + 9 = ___ | 68 + 6 = ___", "54 ; 74"),
        ("Trimestre 3", "Soustraction posée simple", "Pose et calcule : 68 − 24 = ___ | 89 − 35 = ___ | 75 − 40 = ___", "44 ; 54 ; 35", "Problème : Un bus a 48 places. 23 sont occupées. Combien de places sont libres ?", "25 places"),
        ("Trimestre 3", "La monnaie (Pièces de 5, 10, 20, 50 DA)", "20 DA + 10 DA + 5 DA = ___ DA | 50 DA + 20 DA = ___ DA", "35 DA ; 70 DA", "Un crayon coûte 25 DA. Yasmine paie avec 50 DA. Combien lui rend-on ?", "25 DA"),
        ("Trimestre 3", "Lire l'heure (heure pile)", "L'école commence à 8 h 00 et finit le matin à 11 h 00. Combien d'heures d'école ?", "3 heures", "Dessine une horloge qui indique 9 h 00.", "Horloge 9h00"),
    ]
    for idx, (trim, title, q1, a1, q2, a2) in enumerate(fiches_1ap, 1):
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Fiche {idx} : {html.escape(title)}</h2><span class="sheet-title-ar ar">رِيَاضِيَّاتُ ١ ابْتِدَائِيّ</span></div>
        <div class="ex-card" style="margin-bottom:3mm;"><div class="ex-head"><span class="ex-num">Exercice 1</span><span class="ex-pts">5 pts</span></div><p style="color:#000000;">{html.escape(q1)}</p><div class="work-area" style="min-height:18mm; border-color:#000000;"></div></div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Exercice 2</span><span class="ex-pts">5 pts</span></div><p style="color:#000000;">{html.escape(q2)}</p><div class="work-area" style="min-height:24mm; border-color:#000000;"></div></div>
        """
        pages.append(make_page("MATHÉMATIQUES · 1AP", trim, body, pg))
        all_answers.append((f"Maths Fiche {idx} (p.{pg})", f"1) {a1} | 2) {a2}"))
        pg += 1

    # 3. 6 Devoirs & Compositions T1-T3 (1AP)
    pg_dev = pg
    devoirs_1ap = [
        ("Trimestre 1", "Devoir 1 · Trimestre 1", "1) Complète : 0 · 1 · __ · 3 · __ · 5 · __ · 7 · __ · 9", "2) Compare (<, >, =) : 6 __ 9 | 8 __ 4 | 5 __ 5", "3) Problème : Karim a 4 pommes et reçoit 3 pommes. Total = __", "2,4,6,8 | <,>,= | 7 pommes"),
        ("Trimestre 1", "Composition 1 · Trimestre 1", "1) Écris en chiffres : cinq = __ · neuf = __ · douze = __", "2) Calcule : 5 + 4 = __ | 10 + 6 = __ | 9 − 3 = __", "3) Problème : Yasmine a 10 billes, elle en donne 4 à sa sœur. Reste = __", "5,9,12 | 9,16,6 | 6 billes"),
        ("Trimestre 2", "Devoir 2 · Trimestre 2", "1) Décompose : 36 = __ d + __ u | 52 = __ d + __ u", "2) Calcule : 24 + 13 = __ | 48 − 15 = __", "3) Problème : Dans une classe il y a 15 filles et 14 garçons. Total = __", "3d6u ; 5d2u | 37 ; 33 | 29 élèves"),
        ("Trimestre 2", "Composition 2 · Trimestre 2", "1) Range croissant : 45 · 19 · 63 · 28 → ____________", "2) Calcule : 30 + 20 = __ | 65 − 25 = __", "3) Trace un carré de 4 cm de côté à la règle.", "19<28<45<63 | 50 ; 40 | Carré 4 cm"),
        ("Trimestre 3", "Devoir 3 · Trimestre 3", "1) Écris en chiffres : soixante-quinze = __ · quatre-vingt-neuf = __", "2) Calcule : 47 + 25 = __ | 86 − 34 = __", "3) Un cahier coûte 35 DA et une gomme 15 DA. Prix total = __ DA", "75 ; 89 | 72 ; 52 | 50 DA"),
        ("Trimestre 3", "Composition Finale · Trimestre 3", "1) Compare (<, >, =) : 78 __ 87 | 90 + 6 __ 96", "2) Double de 8 = __ · Moitié de 14 = __ · 59 + 18 = __", "3) Problème : Maman achète 65 oranges et utilise 22 pour le jus. Reste = __", "< ; = | 16 ; 7 ; 77 | 43 oranges"),
    ]
    for trim, title, q1, q2, q3, ans in devoirs_1ap:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} (1AP)</h2><span class="sheet-title-ar ar">تَقْوِيمُ الرِّيَاضِيَّاتِ</span></div>
        <div class="ex-card" style="margin-bottom:2.5mm;"><div class="ex-head"><span class="ex-num">Exercice 1</span><span class="ex-pts">3 pts</span></div><p style="color:#000;">{html.escape(q1)}</p><div class="work-area" style="min-height:12mm; border-color:#000;"></div></div>
        <div class="ex-card" style="margin-bottom:2.5mm;"><div class="ex-head"><span class="ex-num">Exercice 2</span><span class="ex-pts">3.5 pts</span></div><p style="color:#000;">{html.escape(q2)}</p><div class="work-area" style="min-height:14mm; border-color:#000;"></div></div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Problème</span><span class="ex-pts">3.5 pts</span></div><p style="color:#000;">{html.escape(q3)}</p><div class="work-area" style="min-height:18mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("DEVOIRS & COMPOSITIONS · 1AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", ans))
        pg += 1

    # 4. Corrigés paginés (14 cartes max)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 1AP TOME 1", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title">Sommaire — Tome 1 (1AP)</h2>
    <div class="toc-group">
      <div class="toc-row"><span>1. Graphisme &amp; Écriture des chiffres 0 à 9 (5 fiches lignées)</span><span class="toc-pg">p. {pg_graph}</span></div>
      <div class="toc-row"><span>2. Trimestre 1 : Nombres 0–19, repérage &amp; compléments à 10 (6 fiches)</span><span class="toc-pg">p. {pg_t1}</span></div>
      <div class="toc-row"><span>3. Trimestre 2 : Nombres 20–69, dizaines/unités &amp; formes (6 fiches)</span><span class="toc-pg">p. {pg_t1 + 6}</span></div>
      <div class="toc-row"><span>4. Trimestre 3 : Jusqu'à 99, retenue, monnaie DA &amp; heure (6 fiches)</span><span class="toc-pg">p. {pg_t1 + 12}</span></div>
      <div class="toc-row"><span>5. 6 Devoirs &amp; Compositions officiels (T1, T2, T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>6. Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "1AP · Tome 1", toc, 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 1 (1AP) - Maths & Graphisme</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "tome1_1ap.html"
    pdf_out = out_dir / "Tome1_1AP_Mathematiques_et_graphisme.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
