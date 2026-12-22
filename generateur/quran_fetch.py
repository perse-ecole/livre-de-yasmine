"""Récupère le texte intégral et exact des sourates du Coran (sans aucune coupure) via api.alquran.cloud."""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

CACHE_FILE = Path(__file__).resolve().parent / "quran_cache.json"

TO_AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def fetch_surah(number: int) -> dict:
    cache: dict[str, dict] = {}
    if CACHE_FILE.exists():
        cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    key = str(number)
    if key in cache:
        return cache[key]

    url = f"https://api.alquran.cloud/v1/surah/{number}/quran-simple"
    req = urllib.request.Request(url, headers={"User-Agent": "LivreDeYasmine/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))["data"]

    ayahs = data["ayahs"]
    parts = []
    basmala = "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"
    for idx, a in enumerate(ayahs):
        txt = a["text"].strip()
        # Sur les sourates autres que Al-Fatiha (1), l'API préfixe parfois la basmala dans le verset 1
        if number != 1 and idx == 0 and txt.startswith(basmala):
            txt = txt[len(basmala):].strip()
        num_ar = str(a["numberInSurah"]).translate(TO_AR_DIGITS)
        parts.append(f"{txt} ﴿{num_ar}﴾")

    prefix = f'<div style="font-size:13pt; color:var(--tome-secondary); margin-bottom:1.5mm;">{basmala}</div>' if number != 1 else ""
    entry = {
        "name": data["name"],
        "html": prefix + " ".join(parts),
        "count": len(ayahs),
    }
    cache[key] = entry
    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")
    return entry


if __name__ == "__main__":
    # Sourates 2AP, 3AP, 4AP, 5AP
    for n in [1, 85, 86, 87, 88, 91, 92, 93, 94, 95, 97, 99, 100, 101, 102, 103, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114]:
        s = fetch_surah(n)
        print(n, s["name"], "ayahs:", s["count"])
