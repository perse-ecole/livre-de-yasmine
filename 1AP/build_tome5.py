"""Générateur complet du Tome 5 (1AP) : Éveil Scientifique 1AP, Lexiques Trilingues, Jeux, Sudokus 4×4, Diplôme 1AP & Corrigés."""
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
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 5</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Éveil Scientifique, Nature &amp; Jeux · 1AP</p>
        <div class="cover-pills"><span class="cover-pill">Éveil 1AP (الجيل الثاني)</span><span class="cover-pill">Jeux &amp; Sudokus 4×4</span><span class="cover-pill">Diplôme 1AP → 2AP</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:10mm;">
        <div style="border:4px solid #6c3483; border-radius:18px; padding:12mm; text-align:center; background:linear-gradient(135deg,#f7f1fb 0%,#ffffff 100%); width:100%;">
          <div style="font-size:34pt; font-weight:900; color:#6c3483;">1AP · عُلُومٌ وَأَلْعَابٌ</div>
          <div style="font-size:15pt; font-weight:800; color:#4a235a; margin-top:4mm;">Les 5 Sens · Animaux · Plantes · Saisons · Jeux</div>
          <div style="font-size:11pt; color:#475569; margin-top:3mm;">Trimestres 1, 2 et 3 · Diplôme &amp; Corrigés</div>
        </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Programme officiel d'éveil scientifique 1AP : les 5 sens, hygiène, animaux et plantes, jour/nuit, saisons, boîtes à mots trilingues, mots mêlés, Sudokus 4×4, évaluations et Diplôme 1AP.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 5</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. 8 Leçons Éveil Scientifique 1AP
    pg_sci = pg
    lessons = [
        ("Trimestre 1", "1. Les cinq sens (الْحَوَاسُّ الْخَمْسُ)", "Nous voyons avec les yeux, entendons avec les oreilles, sentons avec le nez, goûtons avec la langue et touchons avec la peau.", "Avec quel organe entendons-nous la maîtresse ?", "Avec les oreilles."),
        ("Trimestre 1", "2. L'hygiène du corps et des dents", "Se laver les mains avant de manger et se brosser les dents matin et soir garde le corps propre et fort.", "Quand faut-il se brosser les dents ?", "Matin et soir (après les repas)."),
        ("Trimestre 1", "3. L'alimentation saine", "Les fruits, les légumes et le lait nous donnent de l'énergie pour bien grandir et jouer.", "Entoure les aliments sains : pomme · bonbon · carotte · lait", "pomme, carotte, lait"),
        ("Trimestre 2", "4. Les animaux et leurs petits", "La poule a des poussins, la brebis a un agneau, la vache a un veau et la chatte a des chatons.", "Comment appelle-t-on le petit de la poule et celui de la brebis ?", "Le poussin ; l'agneau."),
        ("Trimestre 2", "5. Les plantes ont besoin d'eau et de lumière", "Pour pousser, une plante verte a besoin d'eau, de terre et de la lumière du soleil.", "De quoi a besoin une graine pour germer ?", "D'eau et de lumière/chaleur."),
        ("Trimestre 2", "6. Jour et Nuit", "Le jour, le soleil éclaire la Terre. La nuit, on voit la lune et les étoiles briller dans le ciel.", "Que voit-on dans le ciel la nuit ?", "La lune et les étoiles."),
        ("Trimestre 3", "7. Les quatre saisons", "En automne les feuilles tombent ; en hiver il fait froid ; au printemps les fleurs s'ouvrent ; en été il fait chaud.", "En quelle saison fleurissent les arbres ?", "Au printemps."),
        ("Trimestre 3", "8. Les objets qui flottent ou coulent", "Un bouchon en liège ou un bateau en papier flotte sur l'eau ; un caillou ou une clé coule au fond.", "Une bille en verre flotte-t-elle ou coule-t-elle ?", "Elle coule."),
    ]
    for trim, title, tip, q, a in lessons:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">تَرْبِيَةٌ عِلْمِيَّةٌ</span></div>
        <div class="tip-box"><strong>À retenir (1AP) :</strong> {html.escape(tip)}</div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Question</span><span class="ex-pts">5 pts</span></div><p style="color:#000; font-size:11pt;">{html.escape(q)}</p><div class="work-area" style="min-height:42mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("ÉVEIL SCIENTIFIQUE · 1AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    # 2. 4 Lexiques Trilingues FR · AR · EN (1AP)
    pg_lex = pg
    lex_list = [
        ("Boîte à Mots 1 : Mon Corps", [("Œil", "عَيْنٌ", "Eye"), ("Main", "يَدٌ", "Hand"), ("Oreille", "أُذُنٌ", "Ear"), ("Nez", "أَنْفٌ", "Nose")], "Je vois avec mon ______ et je touche avec ma ______.", "œil / main"),
        ("Boîte à Mots 2 : Les Animaux", [("Chat", "قِطٌّ", "Cat"), ("Oiseau", "عُصْفُورٌ", "Bird"), ("Mouton", "خَرُوفٌ", "Sheep"), ("Poisson", "سَمَكَةٌ", "Fish")], "Le ______ nage dans l'eau et l'______ vole.", "poisson / oiseau"),
        ("Boîte à Mots 3 : La Nature", [("Soleil", "شَمْسٌ", "Sun"), ("Lune", "قَمَرٌ", "Moon"), ("Arbre", "شَجَرَةٌ", "Tree"), ("Fleur", "زَهْرَةٌ", "Flower")], "Le ______ brille le jour et la ______ éclaire la nuit.", "soleil / lune"),
        ("Boîte à Mots 4 : Les Saisons", [("Printemps", "رَبِيعٌ", "Spring"), ("Été", "صَيْفٌ", "Summer"), ("Automne", "خَرِيفٌ", "Autumn"), ("Hiver", "شِتَاءٌ", "Winter")], "Il neige en ______ et il fait chaud en ______.", "hiver / été"),
    ]
    for title, pairs, fq, fa in lex_list:
        items = "".join(f'<div class="lex-item"><strong>{html.escape(fr)}</strong> · <span dir="rtl" style="unicode-bidi:isolate;font-weight:700;">{html.escape(ar)}</span><br/><span style="color:#444;">🇬🇧 {html.escape(en)}</span></div>' for fr, ar, en in pairs)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">مُفْرَدَاتٌ ١ ابْتِدَائِيّ</span></div>
        <div class="lexicon-box"><div class="lexicon-title">Mots en 3 langues (FR · AR · EN)</div><div class="lexicon-grid">{items}</div></div>
        <div class="ex-card" style="flex:1; margin-top:4mm;"><div class="ex-head"><span class="ex-num">Complète la phrase</span></div><p style="color:#000; font-size:11pt;">{html.escape(fq)}</p><div class="work-area" style="min-height:30mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("LEXIQUE TRILINGUE · 1AP", "Vocabulaire", body, pg))
        all_answers.append((f"{title} (p.{pg})", fa))
        pg += 1

    # 3. 4 Sudokus 4x4 + 2 Mots mêlés + 3 Évaluations T1-T3
    pg_games = pg
    sudokus = [
        ("Sudoku 4×4 · Niveau 1", [[1, 0, 3, 0], [0, 4, 0, 2], [2, 0, 4, 0], [0, 3, 0, 1]], "L1:1,2,3,4 | L2:3,4,1,2"),
        ("Sudoku 4×4 · Niveau 2", [[0, 2, 0, 4], [4, 0, 2, 0], [0, 1, 0, 3], [3, 0, 1, 0]], "L1:1,2,3,4 | L2:4,3,2,1"),
        ("Sudoku 4×4 · Niveau 3 (Grille A)", [[0, 0, 2, 0], [0, 0, 4, 3], [3, 2, 1, 0], [1, 0, 0, 0]], "4321 / 2143 / 3214 / 1432"),
        ("Sudoku 4×4 · Niveau 4 (Grille B)", [[4, 0, 1, 3], [0, 0, 0, 0], [0, 1, 0, 0], [3, 4, 2, 0]], "4213 / 1342 / 2134 / 3421"),
    ]
    for title, grid, sol in sudokus:
        trs = "".join("<tr>" + "".join(f'<td style="color:#000;">{c if c>0 else "&nbsp;"}</td>' for c in r) + "</tr>" for r in grid)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} (1AP)</h2><span class="sheet-title-ar ar">سُودُوكُو</span></div>
        <div class="tip-box"><strong>Règle :</strong> Utilise les chiffres <strong>1, 2, 3, 4</strong> sans répétition sur chaque ligne, colonne et carré 2×2.</div>
        <div class="ex-card" style="flex:1; display:flex; align-items:center; justify-content:center;"><table class="sudoku-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX DE LOGIQUE · 1AP", "Sudoku", body, pg))
        all_answers.append((f"{title} (p.{pg})", sol))
        pg += 1

    mots = [
        ("Mots mêlés : Les 5 Sens", ["YEUXNEZAB", "OREILLECD", "LANGUEPEAU", "MAINDENTS"], "YEUX, NEZ, OREILLE, LANGUE, PEAU, MAIN, DENTS", "7 mots en ligne"),
        ("Mots mêlés : La Nature", ["SOLEILMER", "LUNEARBRE", "FLEUREAUK", "PLUIENUIT"], "SOLEIL, MER, LUNE, ARBRE, FLEUR, EAU, PLUIE, NUIT", "8 mots en ligne"),
    ]
    for title, rows, words_txt, ans in mots:
        trs = "".join("<tr>" + "".join(f"<td>{ch}</td>" for ch in r) + "</tr>" for r in rows)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">كَلِمَاتٌ</span></div>
        <div class="tip-box"><strong>Retrouve :</strong> {html.escape(words_txt)}</div>
        <div class="ex-card" style="flex:1; display:flex; align-items:center; justify-content:center;"><table class="word-grid">{trs}</table></div>
        """
        pages.append(make_page("JEUX ÉDUCATIFS · 1AP", "Jeu", body, pg))
        all_answers.append((f"{title} (p.{pg})", ans))
        pg += 1

    pg_eval = pg
    evals = [
        ("Trimestre 1", "Évaluation Éveil · Trimestre 1", "1) Relie : Yeux → (Vue / Ouïe) | Oreilles → (Goût / Ouïe). 2) Cite 2 fruits bons pour la santé.", "Vue ; Ouïe | pomme, orange, banane..."),
        ("Trimestre 2", "Évaluation Éveil · Trimestre 2", "1) Quel est le petit de la vache ? 2) De quoi a besoin une fleur pour pousser ?", "Le veau | Eau, terre, soleil"),
        ("Trimestre 3", "Évaluation Finale · Trimestre 3", "1) Cite les 4 saisons. 2) Le bois flotte-t-il ou coule-t-il ?", "Automne, Hiver, Printemps, Été | Il flotte"),
    ]
    for trim, title, q, a in evals:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">Évaluation {trim}</span><span class="ex-pts">10 pts</span></div><p style="color:#000; font-size:11pt;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("ÉVALUATIONS ÉVEIL · 1AP", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    # 4. Diplôme 1AP -> 2AP
    pg_dip = pg
    dip = """
    <div class="diploma-box">
      <div><div style="font-size:12pt;font-weight:900;color:#d4a017;letter-spacing:2px;">LA COLLECTION DE YASMINE · 1AP → 2AP</div>
      <h2 style="font-size:24pt;color:#6c3483;margin:4mm 0;">Diplôme de 1ère Année Primaire</h2></div>
      <p style="font-size:12pt;line-height:1.7;color:#000;">Décerné avec fierté à <strong>Yasmine</strong> pour avoir réussi son année de 1AP (Chiffres, Lecture CP, Arabe vocalisé, Éducation Islamique &amp; Éveil). En route vers la 2AP !</p>
      <div style="display:flex;justify-content:space-around;margin-top:6mm;color:#000;"><div><strong>Date</strong><br/>____ / ____ / 202_</div><div><strong>Signature des Parents</strong><br/>__________________</div></div>
    </div>
    """
    pages.append(make_page("DIPLÔME · 1AP", "Bravo !", dip, pg))
    pg += 1

    # 5. Corrigés paginés (14 max)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 1AP TOME 5", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title">Sommaire — Tome 5 (1AP)</h2>
    <div class="toc-group">
      <div class="toc-row"><span>1. Éveil Scientifique 1AP (8 leçons T1–T3)</span><span class="toc-pg">p. {pg_sci}</span></div>
      <div class="toc-row"><span>2. Boîtes à mots trilingues FR · AR · EN (4 fiches)</span><span class="toc-pg">p. {pg_lex}</span></div>
      <div class="toc-row"><span>3. Sudokus 4×4 &amp; Mots mêlés (6 jeux)</span><span class="toc-pg">p. {pg_games}</span></div>
      <div class="toc-row"><span>4. Évaluations trimestrielles (3 sujets)</span><span class="toc-pg">p. {pg_eval}</span></div>
      <div class="toc-row"><span>5. Diplôme 1AP → 2AP &amp; Cahier des Corrigés</span><span class="toc-pg">p. {pg_dip}–{pg - 1}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "1AP · Tome 5", toc, 2)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 5 (1AP) - Éveil & Jeux</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "tome5_1ap.html"
    pdf_out = out_dir / "Tome5_1AP_Eveil_et_jeux.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
