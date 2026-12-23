"""Générateur du livret séparé : Cahier spécial coloriage (2AP) — Traits noirs nets sur fond blanc."""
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
        <p class="cover-subtitle">2e Année Primaire (2AP) · Traits noirs nets prêts à imprimer</p>
        <div class="cover-pills"><span class="cover-pill">12 Planches A4</span><span class="cover-pill">Noir &amp; Blanc Éco</span><span class="cover-pill">Récompenses &amp; Contes</span></div>
      </div>
      <div class="cover-art-wrap">
        <div class="cover-art-frame"><img src="../assets/illustrations_2AP/coloriage/coloriage_01_yasmine.jpg" alt="Coloriage Yasmine" /></div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Un livret à part, imprimable en noir et blanc sans gaspiller d'encre, pour récompenser Yasmine après ses séances de Maths, Français, Arabe et Anglais.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 2AP · Cahier Spécial Coloriage</p>
      </div>
    </section>
    """
    pages.append(cover)

    items = [
        ("1. Yasmine prépare ses cubes et ses crayons", "coloriage_01_yasmine.jpg", "Récompense Maths"),
        ("2. Le petit cygne blanc sur le lac", "coloriage_02_canard.jpg", "Le Vilain Petit Canard"),
        ("3. Blanche-Neige et ses amis de la forêt", "coloriage_03_blanche_neige.jpg", "Blanche-Neige"),
        ("4. Le château aux mille rosiers", "coloriage_04_chateau.jpg", "La Belle au bois dormant"),
        ("5. Le carrosse doré de Cendrillon", "coloriage_05_cendrillon.jpg", "Cendrillon"),
        ("6. La lampe merveilleuse d'Aladin", "coloriage_06_aladin.jpg", "Aladin"),
        ("7. Robinson Crusoé sur son île", "coloriage_07_robinson.jpg", "Robinson Crusoé"),
        ("8. Le navire de Sinbad le marin", "coloriage_08_sinbad.jpg", "Sinbad le marin"),
        ("9. Deux chatons en promenade sur le lac", "coloriage_09_chaton.jpg", "الْقِطَّةُ وَالسِّبَاحَةُ"),
        ("10. Le palmier et les dattes de l'oasis", "coloriage_10_pommier.jpg", "شَجَرَةُ الْبُسْتَانِ"),
        ("11. La tortue franchit la ligne d'arrivée", "coloriage_11_tortue.jpg", "Le Lièvre et la Tortue"),
        ("12. Peter Pan au-dessus des toits étoilés", "coloriage_12_peter_pan.jpg", "Peter Pan"),
    ]

    for idx, (title, fname, badge) in enumerate(items, start=2):
        pages.append(f"""
        <section class="page tome5">
          <div class="page-header"><span class="page-kicker">CAHIER DE COLORIAGE · 2AP</span><span class="page-trimestre-pill">{html.escape(badge)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div class="sheet-title-row"><h2 class="sheet-title" style="color:#000;">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">لَوِّنْ بِإِبْدَاعٍ</span></div>
            <div style="flex:1; border:2px solid #000000; border-radius:10px; overflow:hidden; display:flex; align-items:center; justify-content:center; background:#ffffff; padding:3mm;">
              <img src="../assets/illustrations_2AP/coloriage/{fname}" alt="{html.escape(title)}" style="max-width:100%; max-height:195mm; object-fit:contain;" />
            </div>
            <div style="text-align:center; font-size:9.5pt; color:#000; margin-top:2.5mm;">★ Félicitations ! Colorie ce dessin en récompense de ton travail ★</div>
          </div>
          <div class="page-footer"><span>La Collection de Yasmine · 2AP · Coloriage</span><span class="page-num">{idx}</span></div>
        </section>
        """)

    full_html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Cahier Spécial Coloriage (2AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "cahier_coloriage_2ap.html"
    pdf_out = out_dir / "Cahier_Coloriage_2AP.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
