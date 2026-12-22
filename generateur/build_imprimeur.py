"""Générateur prépresse universel (Couverture, Intérieur, Corrigés) pour La Collection de Yasmine (2AP → 5AP)."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(r"f:\Livre de Yasmine")
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def split_sections(html_text: str) -> tuple[str, list[str]]:
    head_match = re.search(r"(<head>.*?</head>)", html_text, re.S)
    head = head_match.group(1) if head_match else "<head><meta charset='utf-8'/></head>"
    sections = re.findall(r"(<section class=\"page[^\"]*\"[^>]*>.*?</section>)", html_text, re.S)
    return head, sections


def detect_cover_is_landscape(cover_html: str, html_dir: Path) -> bool:
    m = re.search(r'<img[^>]+src="([^"]+)"', cover_html)
    if not m:
        return False
    src = m.group(1)
    img_path = (html_dir / src).resolve()
    if not img_path.exists():
        return False
    try:
        with Image.open(img_path) as im:
            return im.size[0] > im.size[1]
    except Exception:
        return False


def is_corriges_page(sec_html: str) -> bool:
    if re.search(r'class="page-kicker"[^>]*>[^<]*(CORRIG|التَّصْحِيحِ)', sec_html, re.I):
        return True
    return False


def wrap_doc(head_html: str, sections: list[str], extra_css: str = "") -> str:
    head_mod = head_html.replace("../generateur/styles.css", "../../generateur/print_press.css")
    if "../../generateur/print_press.css" not in head_mod:
        head_mod = head_mod.replace("</head>", '<link rel="stylesheet" href="../../generateur/print_press.css" /></head>')
    if extra_css:
        head_mod = head_mod.replace("</head>", f"<style>{extra_css}</style></head>")
    return f"<!DOCTYPE html>\n<html lang=\"fr\">\n{head_mod}\n<body>\n" + "\n".join(sections) + "\n</body>\n</html>"


def add_mirror_classes(sections: list[str]) -> list[str]:
    out = []
    for idx, sec in enumerate(sections, start=1):
        cls = "page-recto" if (idx % 2 == 1) else "page-verso"
        sec2 = re.sub(r'^(<section class="page[^"]*)(")', rf"\1 {cls}\2", sec, count=1)
        out.append(sec2)
    return out


def render_pdf(html_path: Path, pdf_path: Path) -> None:
    html_to_pdf(html_path, pdf_path)
    size_kb = pdf_path.stat().st_size // 1024
    print(f"PDF généré : {pdf_path.name} ({size_kb} Ko)")


def build_tome_imprimeur(level: str, tome_num: int) -> None:
    lvl_dir = ROOT / level
    src_html = lvl_dir / f"tome{tome_num}_{level.lower()}.html"
    if not src_html.exists():
        print(f"[SKIP] {src_html} introuvable")
        return

    imp_dir = lvl_dir / "imprimeur"
    imp_dir.mkdir(parents=True, exist_ok=True)

    html_text = src_html.read_text(encoding="utf-8")
    head, sections = split_sections(html_text)
    if not sections:
        print(f"[ERR] Aucune page trouvée dans {src_html}")
        return

    cover_sec = sections[0]
    corriges_secs = [s for s in sections[1:] if is_corriges_page(s)]
    interior_secs = [s for s in sections[1:] if not is_corriges_page(s)]

    # Adapter le cadre de couverture selon l'orientation réelle de l'image (portrait vs paysage)
    cov_is_land = detect_cover_is_landscape(cover_sec, lvl_dir)
    cover_extra = ".cover-art-frame { width: 158mm !important; height: 118mm !important; }" if cov_is_land else ""

    # Ajuster chemins relatifs ../assets -> ../../assets car on est dans <NIVEAU>/imprimeur/
    def fix_paths(s: str) -> str:
        return s.replace("../assets/", "../../assets/")

    cov_html = fix_paths(wrap_doc(head, [cover_sec], cover_extra))
    int_html = fix_paths(wrap_doc(head, add_mirror_classes(interior_secs)))
    cor_html = fix_paths(wrap_doc(head, add_mirror_classes(corriges_secs))) if corriges_secs else ""

    cov_path = imp_dir / f"tome{tome_num}_couverture.html"
    int_path = imp_dir / f"tome{tome_num}_interieur.html"
    cor_path = imp_dir / f"tome{tome_num}_corriges.html"

    cov_path.write_text(cov_html, encoding="utf-8")
    int_path.write_text(int_html, encoding="utf-8")
    render_pdf(cov_path, imp_dir / f"Tome{tome_num}_{level}_Couverture.pdf")
    render_pdf(int_path, imp_dir / f"Tome{tome_num}_{level}_Interieur_Imprimeur.pdf")
    if cor_html:
        cor_path.write_text(cor_html, encoding="utf-8")
        render_pdf(cor_path, imp_dir / f"Tome{tome_num}_{level}_Corriges_Parents.pdf")


if __name__ == "__main__":
    lvl = sys.argv[1] if len(sys.argv) > 1 else "2AP"
    tomes = [int(x) for x in sys.argv[2:]] if len(sys.argv) > 2 else [1, 2, 3, 4, 5]
    for t in tomes:
        build_tome_imprimeur(lvl, t)
