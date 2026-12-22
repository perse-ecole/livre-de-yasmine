"""Compile un fichier HTML A4 en PDF haute définition via Google Chrome headless."""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
]


def find_browser() -> Path:
    """Retourne le premier exécutable Chromium disponible."""
    for candidate in CHROME_CANDIDATES:
        if candidate.exists():
            return candidate
    raise FileNotFoundError("Aucun navigateur Chromium (Chrome/Edge) trouvé.")


def html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    """Compile un fichier HTML en PDF A4 vectoriel."""
    browser = find_browser()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    file_url = html_path.resolve().as_uri()
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path.resolve()}",
        file_url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"Échec génération PDF ({res.returncode}): {res.stderr}")
    print(f"PDF généré : {pdf_path} ({pdf_path.stat().st_size // 1024} Ko)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile HTML A4 -> PDF")
    parser.add_argument("html", type=Path, help="Chemin du fichier HTML source")
    parser.add_argument("pdf", type=Path, help="Chemin du fichier PDF de sortie")
    args = parser.parse_args()
    html_to_pdf(args.html, args.pdf)


if __name__ == "__main__":
    main()
