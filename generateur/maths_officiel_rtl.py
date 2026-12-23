"""Générateur officiel unifié des Tomes 1 (Mathématiques 1AP → 5AP) :
- 100 % Arabe RTL + Appui FR discret sous les problèmes
- Chiffres occidentaux 0–9 uniformes
- Tableaux de numération dir="ltr" (cases vides pour l'élève, sans abréviations U/D/C/M)
- Chronomaths 2 colonnes (/ 6 exact)
- Vraies horloges, bandes numériques et schémas géométriques SVG dir="ltr"
- 30 fiches progressives uniques (10/trimestre) + 6 Sujets Modèles (نَمَاذِجُ فُرُوضٍ وَاخْتِبَارَاتٍ) par niveau
"""
from __future__ import annotations

import html
import math

from maths_1ap_onps import get_1ap_onps_data
from maths_2ap_onps import get_2ap_onps_data
from maths_3ap_onps import get_3ap_onps_data
from maths_4ap_onps import get_4ap_onps_data
from maths_5ap_onps import get_5ap_onps_data


def clock_svg(hour: int, minute: int) -> str:
    ticks = []
    for k in range(12):
        ang = math.radians(k * 30 - 90)
        r1 = 41 if k % 3 == 0 else 43
        w = 2.4 if k % 3 == 0 else 1.2
        x1, y1 = 50 + r1 * math.cos(ang), 50 + r1 * math.sin(ang)
        x2, y2 = 50 + 46 * math.cos(ang), 50 + 46 * math.sin(ang)
        ticks.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#000" stroke-width="{w}"/>')
    h_ang = math.radians(((hour % 12) + minute / 60.0) * 30 - 90)
    m_ang = math.radians(minute * 6 - 90)
    hx, hy = 50 + 21 * math.cos(h_ang), 50 + 21 * math.sin(h_ang)
    mx, my = 50 + 35 * math.cos(m_ang), 50 + 35 * math.sin(m_ang)
    return (
        f'<svg dir="ltr" style="direction:ltr;" width="76" height="76" viewBox="0 0 100 100">'
        f'<circle cx="50" cy="50" r="46" fill="#fff" stroke="#000" stroke-width="2.6"/>'
        f'{"".join(ticks)}'
        f'<text x="50" y="18" text-anchor="middle" font-size="10" font-weight="bold">12</text>'
        f'<text x="84" y="53.5" text-anchor="middle" font-size="10" font-weight="bold">3</text>'
        f'<text x="50" y="89" text-anchor="middle" font-size="10" font-weight="bold">6</text>'
        f'<text x="16" y="53.5" text-anchor="middle" font-size="10" font-weight="bold">9</text>'
        f'<line x1="50" y1="50" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#000" stroke-width="4.4" stroke-linecap="round"/>'
        f'<line x1="50" y1="50" x2="{mx:.1f}" y2="{my:.1f}" stroke="#000" stroke-width="2.1" stroke-linecap="round"/>'
        f'<circle cx="50" cy="50" r="3.6" fill="#000"/></svg>'
    )


def rect_svg(L: int, l: int, unit: str = "cm") -> str:
    return (
        f'<div dir="ltr" style="direction:ltr; unicode-bidi:isolate; text-align:center;">'
        f'<svg dir="ltr" style="direction:ltr;" width="136" height="66" viewBox="0 0 150 75">'
        f'<rect x="20" y="15" width="106" height="42" fill="none" stroke="#000" stroke-width="2.2"/>'
        f'<text x="73" y="11" text-anchor="middle" font-size="10" font-weight="bold" direction="ltr" unicode-bidi="embed">{L}\u200e {unit}</text>'
        f'<text x="139" y="39" text-anchor="middle" font-size="10" font-weight="bold" direction="ltr" unicode-bidi="embed">{l}\u200e {unit}</text></svg></div>'
    )


def square_svg(c: int, unit: str = "m") -> str:
    return (
        f'<div dir="ltr" style="direction:ltr; unicode-bidi:isolate; text-align:center;">'
        f'<svg dir="ltr" style="direction:ltr;" width="70" height="64" viewBox="0 0 76 70">'
        f'<rect x="14" y="8" width="46" height="46" fill="none" stroke="#000" stroke-width="2.2"/>'
        f'<text x="37" y="66" text-anchor="middle" font-size="10" font-weight="bold" direction="ltr" unicode-bidi="embed">{c}\u200e {unit}</text></svg></div>'
    )


def triangle_pair_svg() -> str:
    return (
        '<div style="display:flex; justify-content:space-around; align-items:center;">'
        '<svg dir="ltr" width="64" height="60" viewBox="0 0 80 75"><polygon points="12,65 12,12 66,65" fill="none" stroke="#000" stroke-width="2.4"/></svg>'
        '<svg dir="ltr" width="64" height="60" viewBox="0 0 80 75"><polygon points="15,65 40,12 65,65" fill="none" stroke="#000" stroke-width="2.4"/></svg>'
        '</div>'
    )


def circle_svg(d: int, unit: str = "cm") -> str:
    return (
        f'<div dir="ltr" style="direction:ltr; unicode-bidi:isolate; text-align:center;">'
        f'<svg dir="ltr" style="direction:ltr;" width="72" height="72" viewBox="0 0 76 76">'
        f'<circle cx="38" cy="38" r="30" fill="none" stroke="#000" stroke-width="2.2"/>'
        f'<line x1="8" y1="38" x2="68" y2="38" stroke="#000" stroke-width="1.5" stroke-dasharray="3,2"/>'
        f'<text x="38" y="33" text-anchor="middle" font-size="9.5" font-weight="bold" direction="ltr" unicode-bidi="embed">D = {d}\u200e {unit}</text></svg></div>'
    )


def frac_bar_svg(parts: int) -> str:
    w = 112 // parts
    rects = "".join(f'<rect x="{4 + i * w}" y="6" width="{w}" height="28" fill="none" stroke="#000" stroke-width="2"/>' for i in range(parts))
    return f'<svg dir="ltr" style="direction:ltr;" width="124" height="40" viewBox="0 0 124 40">{rects}</svg>'


def place_table(headers: list[str]) -> str:
    ths = "".join(f'<th class="ar">{html.escape(h)}</th>' if h != "," else "<th>,</th>" for h in headers)
    tds = "".join("<td>,</td>" if h == "," else "<td>&nbsp;</td>" for h in headers)
    return f'<table class="ud-table" dir="ltr"><tr>{ths}</tr><tr>{tds}</tr></table>'


def bande_num(vals: list[str]) -> str:
    cells = "".join(f"<span>{html.escape(v) if v else '&nbsp;'}</span>" for v in vals)
    return f'<div class="bande-num">{cells}</div>'


def chrono_block(items: list[str]) -> str:
    n = len(items)
    pills_list = []
    for q in items:
        if "مِنْ" in q:
            pills_list.append(
                f'<div class="math-pill" dir="rtl" style="border-color:#000; color:#000; unicode-bidi:isolate;">'
                f'<span class="ar">{html.escape(q)}</span><span class="blank"></span></div>'
            )
        else:
            pills_list.append(
                f'<div class="math-pill" dir="ltr" style="border-color:#000; color:#000; unicode-bidi:isolate;">'
                f'<span>{html.escape(q)}</span><span class="blank"></span></div>'
            )
    pills = "".join(pills_list)
    return f"""
    <div class="ex-card" dir="rtl" style="margin-bottom:2.2mm;">
      <div class="chrono-box" dir="rtl">
        <span class="ar">⏱️ حِسَابٌ ذِهْنِيٌّ سَرِيعٌ</span>
        <span>الْوَقْتُ : ___ د ___ ث &nbsp;|&nbsp; النَّتِيجَةُ : ___ / {n}</span>
      </div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:1.8mm; direction:ltr;">{pills}</div>
    </div>
    """


def render_rtl_page(level: str, trim: str, kicker: str, title_ar: str, body_html: str, pg: int) -> str:
    return f"""
    <section class="page tome1" dir="rtl">
      <div class="page-header" dir="rtl">
        <span class="page-kicker ar">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill ar">{html.escape(trim)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column; text-align:right;">
        <div class="sheet-title-row" dir="rtl">
          <h2 class="sheet-title ar">{html.escape(title_ar)}</h2>
          <span class="sheet-title-ar" dir="ltr" style="font-size:8.5pt;">{level} · Maths</span>
        </div>
        {body_html}
      </div>
      <div class="page-footer"><span>مَجْمُوعَةُ يَاسْمِينَ · {level} · الْجُزْءُ 1</span><span class="page-num">{pg}</span></div>
    </section>
    """


def _fiche_std(
    chrono: list[str],
    ex1_q: str, ex1_html: str,
    ex2_q: str, ex2_html: str,
    ex3_q: str, ex3_html: str,
    pb_ar: str, pb_fr: str,
) -> str:
    return chrono_block(chrono) + f"""
    <div class="ex-card" dir="rtl" style="margin-bottom:2.2mm;">
      <div class="ex-head" dir="rtl"><span class="ex-num">1</span><span class="ex-consigne ar">{ex1_q}</span></div>
      {ex1_html}
    </div>
    <div style="display:grid; grid-template-columns:1fr 1fr; gap:2.5mm; margin-bottom:2.2mm;">
      <div class="ex-card" dir="rtl" style="margin-bottom:0;">
        <div class="ex-head" dir="rtl"><span class="ex-num">2</span><span class="ex-consigne ar">{ex2_q}</span></div>
        {ex2_html}
      </div>
      <div class="ex-card" dir="rtl" style="margin-bottom:0;">
        <div class="ex-head" dir="rtl"><span class="ex-num">3</span><span class="ex-consigne ar">{ex3_q}</span></div>
        {ex3_html}
      </div>
    </div>
    <div class="ex-card" dir="rtl" style="flex:1; margin-bottom:0;">
      <div class="ex-head" dir="rtl"><span class="ex-num">4</span><span class="ex-consigne ar">الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ :</span></div>
      <p class="ar" style="color:#000; font-size:10pt; line-height:1.75; margin:0 0 1mm 0;">{pb_ar}</p>
      <p dir="ltr" style="color:#475569; font-size:8.2pt; margin:0 0 1.5mm 0; text-align:left;"><em>Appui FR : {html.escape(pb_fr)}</em></p>
      <div class="math-grid-area" style="min-height:20mm;" dir="rtl">الْحَلُّ وَالْعَمَلِيَّاتُ :</div>
    </div>
    """


def _sujet_modele(exs: list[tuple[str, str, str]], pb_ar: str, pb_fr: str) -> str:
    cards = []
    for idx, (q_ar, content_html, min_h) in enumerate(exs, 1):
        cards.append(f"""
        <div class="ex-card" dir="rtl" style="margin-bottom:2.2mm;">
          <div class="ex-head" dir="rtl"><span class="ex-num">{idx}</span><span class="ex-consigne ar">{q_ar}</span></div>
          {content_html}
          {f'<div class="math-grid-area" style="min-height:{min_h};" dir="rtl"></div>' if min_h else ''}
        </div>
        """)
    cards.append(f"""
    <div class="ex-card" dir="rtl" style="flex:1; margin-bottom:0;">
      <div class="ex-head" dir="rtl"><span class="ex-num">{len(exs) + 1}</span><span class="ex-consigne ar">الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ :</span></div>
      <p class="ar" style="color:#000; font-size:10pt; line-height:1.75; margin:0 0 1mm 0;">{pb_ar}</p>
      <p dir="ltr" style="color:#475569; font-size:8.2pt; margin:0 0 1.5mm 0; text-align:left;"><em>Appui FR : {html.escape(pb_fr)}</em></p>
      <div class="math-grid-area" style="min-height:22mm;" dir="rtl">الْحَلُّ وَالْعَمَلِيَّاتُ :</div>
    </div>
    """)
    return "".join(cards)


def build_level_tome1_pages(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Construit 30 fiches progressives uniques (10/trimestre) + 6 Sujets Modèles 100 % RTL pour un niveau."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    tbl_1ap = place_table(["عَشَرَات", "وَحَدَات"])
    tbl_2ap = place_table(["مِئَات", "عَشَرَات", "وَحَدَات"])
    tbl_3ap = place_table(["آلَاف", "مِئَات", "عَشَرَات", "وَحَدَات"])
    tbl_3ap_dm = place_table(["عَشَرَاتُ الْآلَافِ", "آلَاف", "مِئَات", "عَشَرَات", "وَحَدَات"])
    tbl_4ap_t1 = place_table(["مِئَاتُ الْآلَافِ", "عَشَرَاتُ الْآلَافِ", "آلَاف", "مِئَات", "عَشَرَات", "وَحَدَات"])
    tbl_5ap_dec = place_table(["عَشَرَات", "وَحَدَات", ",", "أَجْزَاءُ 10", "أَجْزَاءُ 100"])

    if level == "1AP":
        specs, sujets = get_1ap_onps_data(clock_svg, rect_svg, square_svg, triangle_pair_svg, bande_num, tbl_1ap, tbl_2ap)
    elif level == "2AP":
        specs, sujets = get_2ap_onps_data(clock_svg, rect_svg, square_svg, triangle_pair_svg, bande_num, tbl_1ap, tbl_2ap)
    elif level == "3AP":
        specs, sujets = get_3ap_onps_data(clock_svg, rect_svg, square_svg, triangle_pair_svg, bande_num, tbl_1ap, tbl_2ap)
    elif level == "4AP":
        specs, sujets = get_4ap_onps_data(clock_svg, rect_svg, square_svg, triangle_pair_svg, bande_num, tbl_1ap, tbl_2ap)
    else:
        specs, sujets = get_5ap_onps_data(clock_svg, rect_svg, square_svg, triangle_pair_svg, bande_num, tbl_1ap, tbl_2ap)

    # Contrôle anti-doublon strict (titres et énoncés de problèmes)
    titles = [s[1] for s in specs] + [s[1] for s in sujets]
    problems = [s[9] for s in specs] + [s[-3] for s in sujets]
    if len(set(titles)) != len(titles):
        raise ValueError(f"[{level}] Doublon détecté dans les titres de fiches !")
    if len(set(problems)) != len(problems):
        raise ValueError(f"[{level}] Doublon détecté dans les énoncés de problèmes !")

    for trim, title_ar, chrono, e1_q, e1_h, e2_q, e2_h, e3_q, e3_h, pb_ar, pb_fr, ans in specs:
        assert len(chrono) == 6, f"[{level}] Chrono '{title_ar}' doit avoir 6 items"
        body = _fiche_std(chrono, e1_q, e1_h, e2_q, e2_h, e3_q, e3_h, pb_ar, pb_fr)
        pages.append(render_rtl_page(level, trim, f"الرِّيَاضِيَّاتُ · {level}", title_ar, body, pg))
        answers.append((f"{title_ar} (ص {pg})", ans))
        pg += 1

    for s in sujets:
        if len(s) == 6:
            trim_ar, title_ar, exs, pb_ar, pb_fr, ans = s
        else:
            trim_ar, title_ar, e1_q, e1_h, e2_q, e2_h, e3_q, e3_h, pb_ar, pb_fr, ans = s
            exs = [(e1_q, e1_h, 24), (e2_q, e2_h, 24), (e3_q, e3_h, 24)]
        body = _sujet_modele(exs, pb_ar, pb_fr)
        pages.append(render_rtl_page(level, trim_ar, f"نَمَاذِجُ فُرُوضٍ وَاخْتِبَارَاتٍ · {level}", title_ar, body, pg))
        answers.append((f"{title_ar} (ص {pg})", ans))
        pg += 1

    return pages, answers, pg
