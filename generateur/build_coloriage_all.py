"""Générateur unifié des Cahiers Spéciaux Coloriage (1AP → 5AP) — 24 pages B&W prêtes à imprimer (traits noirs nets IA)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402

PLATES_23 = [
    ("1. Yasmine prépare ses cahiers et ses crayons", "../assets/illustrations_2AP/coloriage/coloriage_01_yasmine.jpg", "Découverte"),
    ("2. Le petit cygne blanc sur le lac", "../assets/illustrations_2AP/coloriage/coloriage_02_canard.jpg", "Le Vilain Petit Canard"),
    ("3. Blanche-Neige et ses amis de la forêt", "../assets/illustrations_2AP/coloriage/coloriage_03_blanche_neige.jpg", "Blanche-Neige"),
    ("4. Le château aux mille rosiers", "../assets/illustrations_2AP/coloriage/coloriage_04_chateau.jpg", "La Belle au bois dormant"),
    ("5. Le carrosse doré de Cendrillon", "../assets/illustrations_2AP/coloriage/coloriage_05_cendrillon.jpg", "Cendrillon"),
    ("6. La lampe merveilleuse d'Aladin", "../assets/illustrations_2AP/coloriage/coloriage_06_aladin.jpg", "Aladin"),
    ("7. Robinson Crusoé sur son île", "../assets/illustrations_2AP/coloriage/coloriage_07_robinson.jpg", "Robinson Crusoé"),
    ("8. Le navire de Sinbad le marin", "../assets/illustrations_2AP/coloriage/coloriage_08_sinbad.jpg", "Sinbad le marin"),
    ("9. Deux chatons en promenade sur le lac", "../assets/illustrations_2AP/coloriage/coloriage_09_chaton.jpg", "الْقِطَّةُ وَالسِّبَاحَةُ"),
    ("10. Le beau pommier du verger", "../assets/illustrations_2AP/coloriage/coloriage_10_pommier.jpg", "شَجَرَةُ التُّفَّاحِ"),
    ("11. La tortue franchit la ligne d'arrivée", "../assets/illustrations_2AP/coloriage/coloriage_11_tortue.jpg", "Le Lièvre et la Tortue"),
    ("12. Peter Pan au-dessus des toits étoilés", "../assets/illustrations_2AP/coloriage/coloriage_12_peter_pan.jpg", "Peter Pan"),
    ("13. Le petit chaton curieux dans le jardin", "../assets/illustrations_1AP/coloriage/col1ap_02_chaton.jpg", "Récit 1AP/2AP"),
    ("14. La tortue Loulou et sa feuille de salade", "../assets/illustrations_1AP/coloriage/col1ap_03_tortue.jpg", "La Tortue Loulou"),
    ("15. Le chien fidèle devant la maison", "../assets/illustrations_1AP/coloriage/col1ap_04_chien.jpg", "الْكَلْبُ الْوَفِيُّ"),
    ("16. Le pommier généreux du verger", "../assets/illustrations_1AP/coloriage/col1ap_05_pommier.jpg", "شَجَرَةُ التُّفَّاحِ"),
    ("17. Le soleil et le petit nuage", "../assets/illustrations_1AP/coloriage/col1ap_06_nuage.jpg", "الْغَيْمَةُ الْخَجُولَةُ"),
    ("18. Les trois canetons sur la mare", "../assets/illustrations_1AP/coloriage/col1ap_07_canard.jpg", "Les Trois Canetons"),
    ("19. Boucle d'Or et les trois ours", "../assets/illustrations_1AP/coloriage/col1ap_08_ours.jpg", "Boucle d'Or"),
    ("20. La petite poule rousse à la ferme", "../assets/illustrations_1AP/coloriage/col1ap_09_poule.jpg", "La Petite Poule Rousse"),
    ("21. Bambi le petit faon dans la forêt", "../assets/illustrations_1AP/coloriage/col1ap_10_bambi.jpg", "Bambi"),
    ("22. Djeha et son fidèle âne", "../assets/illustrations_1AP/coloriage/col1ap_11_djeha.jpg", "Djeha"),
    ("23. Le marché coloré du quartier", "../assets/illustrations_1AP/coloriage/col1ap_12_marche.jpg", "يَوْمُ السُّوقِ"),
]


def build_level_coloriage(level: str) -> None:
    out_dir = ROOT / level
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []

    cover = f"""
    <section class="page cover-page" style="background:#ffffff; border:2.5px solid #000000; display:flex; flex-direction:column; justify-content:space-between; text-align:center; padding:12mm;">
      <div style="border-bottom:2px solid #000000; padding-bottom:5mm;">
        <div class="cover-collection-ar ar" style="color:#000000; font-size:14pt; margin-bottom:2mm;">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title" style="color:#000000; margin:2mm 0;">Cahier Spécial Coloriage de Yasmine</h1>
        <h2 class="cover-subtitle" style="color:#000000; margin:2mm 0;">{level} · 24 Pages A4 · Traits noirs nets prêts à imprimer</h2>
      </div>
      <div style="flex:1; display:flex; align-items:center; justify-content:center; padding:6mm 0;">
        <div style="border:2px solid #000000; border-radius:12px; padding:4mm; background:#ffffff; display:inline-flex; align-items:center; justify-content:center;">
          <img src="../assets/illustrations_1AP/coloriage/col1ap_01_yasmine.jpg" alt="Coloriage Yasmine" style="max-width:140mm; max-height:145mm; object-fit:contain;" />
        </div>
      </div>
      <div style="border-top:2px solid #000000; padding-top:4mm;">
        <p style="color:#000000; font-size:10.5pt; margin:0 0 2mm 0;">Livret à part (noir &amp; blanc éco, 0 % gaspillage d'encre) : 23 grandes planches à colorier inspirées des récits de la collection.</p>
        <p style="color:#000000; font-weight:800; font-size:10pt; margin:0;">La Collection de Yasmine · {level} · Cahier Spécial Coloriage</p>
      </div>
    </section>
    """
    pages.append(cover)

    for idx, (title, rel_src, badge) in enumerate(PLATES_23, start=2):
        pages.append(f"""
        <section class="page" style="background:#ffffff; border:none;">
          <div class="page-header" style="border-bottom:1.5px solid #000000;"><span class="page-kicker" style="color:#000000;">CAHIER SPÉCIAL COLORIAGE · {level}</span><span class="page-trimestre-pill" style="background:#ffffff; color:#000000; border:1.5px solid #000000;">{html.escape(badge)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column; justify-content:space-between;">
            <div class="sheet-title-row"><h2 class="sheet-title" style="color:#000000;">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl" style="color:#000000;">لَوِّنْ بِإِبْدَاعٍ</span></div>
            <div style="flex:1; border:2px solid #000000; border-radius:10px; overflow:hidden; display:flex; align-items:center; justify-content:center; background:#ffffff; padding:3mm;">
              <img src="{rel_src}" alt="{html.escape(title)}" style="max-width:100%; max-height:200mm; object-fit:contain;" />
            </div>
            <div style="text-align:center; font-size:9.5pt; color:#000000; margin-top:2.5mm; font-weight:700;">★ Bravo ! Colorie ce dessin en récompense de ton travail ★</div>
          </div>
          <div class="page-footer" style="border-top:1px solid #000000; color:#000000;"><span>La Collection de Yasmine · {level} · Coloriage</span><span class="page-num">{idx}</span></div>
        </section>
        """)

    html_out = out_dir / f"cahier_coloriage_{level.lower()}.html"
    pdf_out = out_dir / f"Cahier_Coloriage_{level}.pdf"
    html_out.write_text(
        f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Cahier Spécial Coloriage ({level})</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>',
        encoding="utf-8",
    )
    print(f"Coloriage {level}: {len(pages)} pages")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    for lvl in ["1AP", "2AP", "3AP", "4AP", "5AP"]:
        build_level_coloriage(lvl)
