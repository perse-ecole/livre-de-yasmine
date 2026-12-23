"""Générateur du livret séparé : Cahier spécial coloriage (1AP) — Traits noirs nets sur fond blanc."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    pages: list[str] = []

    cover = """
    <section class="page cover-page tome5">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title">Cahier Spécial Coloriage</h1>
        <p class="cover-subtitle">1ère Année Primaire (1AP · 6 ans) · Traits noirs nets prêts à imprimer</p>
        <div class="cover-pills"><span class="cover-pill">12 Planches A4</span><span class="cover-pill">Noir &amp; Blanc Éco</span><span class="cover-pill">Animaux &amp; Nature</span></div>
      </div>
      <div class="cover-art-wrap">
        <div class="cover-art-frame"><img src="../assets/illustrations_1AP/coloriage/col1ap_01_yasmine.jpg" alt="Coloriage Yasmine 1AP" /></div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Un cahier spécial de 12 grands coloriages aux traits noirs nets sur fond blanc pour récompenser les premiers efforts en 1AP (chiffres, lettres, animaux et nature).</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1AP · Cahier Spécial Coloriage</p>
      </div>
    </section>
    """
    pages.append(cover)

    items = [
        ("1. Yasmine avec ses jolies chaussures", "col1ap_01_yasmine.jpg", "Récompense 1AP"),
        ("2. Le petit chaton curieux au bord de l'eau", "col1ap_02_chaton.jpg", "Animaux"),
        ("3. La tortue et le papillon dans le pré", "col1ap_03_tortue.jpg", "Nature"),
        ("4. Le petit chien fidèle à la barrière", "col1ap_04_chien.jpg", "Animaux"),
        ("5. Le grand pommier du verger", "col1ap_05_pommier.jpg", "Fruits & Arbres"),
        ("6. Le petit nuage et l'arc-en-ciel", "col1ap_06_nuage.jpg", "Saisons"),
        ("7. Le petit canard sur l'étang", "col1ap_07_canard.jpg", "Animaux"),
        ("8. La famille des trois ours", "col1ap_08_ours.jpg", "Contes"),
        ("9. La petite poule et ses poussins", "col1ap_09_poule.jpg", "Ferme"),
        ("10. Le petit faon dans la forêt", "col1ap_10_bambi.jpg", "Forêt"),
        ("11. Djeha et son fidèle âne", "col1ap_11_djeha.jpg", "Patrimoine"),
        ("12. Les beaux fruits du marché", "col1ap_12_marche.jpg", "Vie quotidienne"),
    ]

    for idx, (title, fname, badge) in enumerate(items, start=2):
        pages.append(f"""
        <section class="page tome5">
          <div class="page-header"><span class="page-kicker">CAHIER DE COLORIAGE · 1AP</span><span class="page-trimestre-pill">{html.escape(badge)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div class="sheet-title-row"><h2 class="sheet-title" style="color:#000;">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">لَوِّنْ بِفَرَحٍ</span></div>
            <div style="flex:1; border:2px solid #000000; border-radius:10px; overflow:hidden; display:flex; align-items:center; justify-content:center; background:#ffffff; padding:3mm;">
              <img src="../assets/illustrations_1AP/coloriage/{fname}" alt="{html.escape(title)}" style="max-width:100%; max-height:195mm; object-fit:contain;" />
            </div>
            <div style="text-align:center; font-size:9.5pt; color:#000; margin-top:2.5mm;">★ Bravo pour ton travail en 1AP ! Colorie ce dessin ★</div>
          </div>
          <div class="page-footer"><span>La Collection de Yasmine · 1AP · Coloriage</span><span class="page-num">{idx}</span></div>
        </section>
        """)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Cahier Spécial Coloriage (1AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "cahier_coloriage_1ap.html"
    pdf_out = out_dir / "Cahier_Coloriage_1AP.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
