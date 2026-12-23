"""Générateur officiel unifié des Tomes 1 (Mathématiques 1AP → 5AP) :
- 100 % Arabe RTL + Appui FR discret sous les problèmes
- Chiffres occidentaux 0–9 uniformes
- Tableaux de numération dir="ltr" (cases vides pour l'élève, sans abréviations U/D/C/M)
- Chronomaths 2 colonnes (/ 6 exact)
- Vraies horloges, bandes numériques et schémas géométriques SVG dir="ltr"
- 9 fiches progressives + 6 Sujets Modèles (نَمَاذِجُ فُرُوضٍ وَاخْتِبَارَاتٍ) par niveau
"""
from __future__ import annotations

import html


def clock_svg(hour: int, minute: int) -> str:
    import math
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
        f'<svg dir="ltr" width="80" height="80" viewBox="0 0 100 100">'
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
        f'<svg dir="ltr" width="72" height="72" viewBox="0 0 76 76">'
        f'<circle cx="38" cy="38" r="30" fill="none" stroke="#000" stroke-width="2.2"/>'
        f'<line x1="8" y1="38" x2="68" y2="38" stroke="#000" stroke-width="1.5" stroke-dasharray="3,2"/>'
        f'<text x="38" y="33" text-anchor="middle" font-size="9.5" font-weight="bold">D = {d} {unit}</text></svg>'
    )


def frac_bar_svg(parts: int) -> str:
    w = 112 // parts
    rects = "".join(f'<rect x="{4 + i * w}" y="6" width="{w}" height="28" fill="none" stroke="#000" stroke-width="2"/>' for i in range(parts))
    return f'<svg dir="ltr" width="124" height="40" viewBox="0 0 124 40">{rects}</svg>'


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
    """Construit 9 fiches progressives + 6 Sujets Modèles (T1, T2, T3) 100 % RTL pour un niveau."""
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
        specs = [
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ مِنَ 1 إِلَى 9 وَالتَّمَوْضُعُ",
             ["2 + 1 =", "3 + 2 =", "4 + 1 =", "5 − 2 =", "6 + 3 =", "9 − 4 ="],
             "أَكْمِلِ الشَّرِيطَ الْعَدَدِيَّ :", bande_num(["1", "2", "", "4", "", "6", "7", "", "9"]),
             "قَارِنْ بِـ (&lt; أَوْ &gt; أَوْ =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 ___ 8<br/>9 ___ 4<br/>7 ___ 7</p>',
             "اِقْرَأِ السَّاعَةَ التَّامَّةَ :", f'<div style="text-align:center;">{clock_svg(8,0)}<br/><strong>____ : 00</strong></div>',
             "عِنْدَ يَاسْمِينَ 5 أَقْلَامٍ، أَضَافَتْ لَهَا أُمُّهَا 3 أَقْلَامٍ. كَمْ قَلَمًا صَارَ عِنْدَهَا؟",
             "Yasmine a 5 crayons. Sa maman lui en ajoute 3. Combien en a-t-elle ?",
             "3,5,8 | <,>,= | 8:00 | 8 crayons"),
            ("الْفَصْلُ الْأَوَّلُ", "الْعَدَدُ 0 وَمُكَمِّلَاتُ 10",
             ["5 + 5 =", "7 + 3 =", "6 + 4 =", "8 + 2 =", "9 + 1 =", "10 − 0 ="],
             "أَكْمِلْ إِلَى 10 :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 + ___ = 10 &nbsp;|&nbsp; 8 + ___ = 10 &nbsp;|&nbsp; 3 + ___ = 10</p>',
             "التَّمَوْضُعُ (فَوْقَ / تَحْتَ) :", '<p class="ar">اُكْتُبْ : الْكِتَابُ ______ الطَّاوِلَةِ.<br/>الْمِحْفَظَةُ ______ الْكُرْسِيِّ.</p>',
             "رَتِّبْ تَصَاعُدِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">9 · 2 · 7 · 0 · 5<br/>____ &lt; ____ &lt; ____ &lt; ____ &lt; ____</p>',
             "فِي السَّلَّةِ 10 حَبَّاتِ بُرْتُقَالٍ، أَكَلَ أَمِينُ 3 حَبَّاتٍ. كَمْ حَبَّةً بَقِيَتْ؟",
             "Dans le panier il y a 10 oranges. Amine en mange 3. Combien en reste-t-il ?",
             "6,2,7 | فوق/تحت | 0<2<5<7<9 | 7 oranges"),
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ مِنَ 10 إِلَى 19",
             ["10 + 2 =", "10 + 5 =", "10 + 8 =", "12 + 3 =", "15 + 4 =", "19 − 5 ="],
             "فَكِّكِ الْأَعْدَادَ مِثْلَ : 14 = 10 + 4", '<div class="ar-line-area" style="min-height:14mm;">16 = ____ + ____ &nbsp;|&nbsp; 19 = ____ + ____</div>',
             "أَكْمِلِ الشَّرِيطَ :", bande_num(["11", "12", "", "14", "", "16"]),
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(10,0)}<br/><strong>____ : 00</strong></div>',
             "قَرَأَتْ يَاسْمِينُ 11 صَفْحَةً صَبَاحًا وَ 6 صَفَحَاتٍ مَسَاءً. كَمْ صَفْحَةً قَرَأَتْ؟",
             "Yasmine lit 11 pages le matin et 6 pages le soir. Combien de pages lit-elle ?",
             "10+6 ; 10+9 | 13,15 | 10:00 | 17 pages"),
            ("الْفَصْلُ الثَّانِي", "الْأَعْدَادُ إِلَى 49 (الْعَشَرَاتُ وَالْوَحَدَاتُ)",
             ["20 + 4 =", "30 + 7 =", "40 + 5 =", "25 + 10 =", "49 − 9 =", "30 − 10 ="],
             "أَدْخِلِ الْعَدَدَ (36) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "سَمِّ الشَّكْلَيْنِ :", '<div style="text-align:center;"><svg dir="ltr" width="52" height="52" viewBox="0 0 60 60"><rect x="10" y="10" width="40" height="40" fill="none" stroke="#000" stroke-width="2.2"/></svg> <svg dir="ltr" width="52" height="52" viewBox="0 0 60 60"><polygon points="30,8 8,52 52,52" fill="none" stroke="#000" stroke-width="2.2"/></svg></div>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">38 ___ 41<br/>29 ___ 24<br/>40 + 5 ___ 45</p>',
             "جَمَعَ سَامِي 22 صَدَفَةً وَجَمَعَتْ أُخْتُهُ 15 صَدَفَةً. كَمْ صَدَفَةً جَمَعَا مَعًا؟",
             "Sami ramasse 22 coquillages et sa sœur 15. Combien en ont-ils ensemble ?",
             "3|6 ستة وثلاثون | مربع/مثلث | <,>,= | 37 coquillages"),
            ("الْفَصْلُ الثَّانِي", "الْجَمْعُ دُونَ احْتِفَاظٍ إِلَى 49",
             ["12 + 11 =", "23 + 14 =", "31 + 15 =", "20 + 26 =", "44 − 12 =", "38 − 15 ="],
             "أَكْمِلِ الشَّرِيطَ الْعَدَدِيَّ :", bande_num(["38", "39", "", "41", "", "43"]),
             "احْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">24 + 13 = ____<br/>32 + 16 = ____</p>',
             "الْمُسْتَطِيلُ وَالدَّائِرَةُ :", '<div style="text-align:center;"><svg dir="ltr" width="66" height="42" viewBox="0 0 70 45"><rect x="6" y="8" width="58" height="28" fill="none" stroke="#000" stroke-width="2"/></svg> <svg dir="ltr" width="44" height="44" viewBox="0 0 50 50"><circle cx="25" cy="25" r="18" fill="none" stroke="#000" stroke-width="2"/></svg></div>',
             "فِي الْحَافِلَةِ 25 رَاكِبًا، صَعِدَ 14 رَاكِبًا آخَرَ. كَمْ رَاكِبًا أَصْبَحَ فِي الْحَافِلَةِ؟",
             "Dans le bus il y a 25 passagers. 14 montent encore. Combien y a-t-il de passagers ?",
             "40,42 | 37,48 | مستطيل/دائرة | 39 passagers"),
            ("الْفَصْلُ الثَّانِي", "الطَّرْحُ دُونَ احْتِفَاظٍ وَالضِّعْفُ",
             ["4 + 4 =", "6 + 6 =", "8 + 8 =", "28 − 12 =", "39 − 14 =", "46 − 23 ="],
             "أَكْمِلِ الضِّعْفَ وَالنِّصْفَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">7 + 7 = ____ &nbsp;|&nbsp; 9 + 9 = ____ &nbsp;|&nbsp; 10 + 10 = ____</p>',
             "اِحْسُبِ الطَّرْحَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">47 − 21 = ____<br/>35 − 13 = ____</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(2,0)}<br/><strong>____ : 00</strong></div>',
             "عِنْدَ رَيَّانَ 36 كُرَةً، أَعْطَى لِأَخِيهِ 12 كُرَةً. كَمْ كُرَةً بَقِيَتْ عِنْدَهُ؟",
             "Rayane a 36 billes et en donne 12 à son frère. Combien lui en reste-t-il ?",
             "14,18,20 | 26,22 | 2:00 | 24 billes"),
            ("الْفَصْلُ الثَّالِثُ", "الْأَعْدَادُ إِلَى 99 (دُونَ احْتِفَاظٍ)",
             ["50 + 8 =", "60 + 4 =", "70 + 9 =", "80 + 5 =", "90 + 7 =", "99 − 9 ="],
             "أَدْخِلِ الْعَدَدَ (74) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(4,0)}<br/><strong>____ : 00</strong></div>',
             "رَتِّبْ تَنَازُلِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">65 · 92 · 58 · 81<br/>___ &gt; ___ &gt; ___ &gt; ___</p>',
             "بَاعَ الْخَبَّازُ 54 خُبْزَةً صَبَاحًا وَ 35 خُبْزَةً مَسَاءً. كَمْ خُبْزَةً بَاعَ فِي الْيَوْمِ؟",
             "Le boulanger vend 54 pains le matin et 35 le soir. Combien de pains vend-il ?",
             "7|4 أربعة وسبعون | 4:00 | 92>81>65>58 | 89 pains"),
            ("الْفَصْلُ الثَّالِثُ", "الْعَمَلِيَّاتُ إِلَى 99 وَالنُّقُودُ",
             ["62 + 24 =", "71 + 18 =", "86 − 32 =", "95 − 41 =", "50 + 30 =", "90 − 20 ="],
             "فَكِّكْ كَمَا فِي الْمِثَالِ : 83 = 80 + 3", '<div class="ar-line-area" style="min-height:14mm;">67 = ____ + ____ &nbsp;|&nbsp; 94 = ____ + ____</div>',
             "احْسُبِ الْمَبْلَغَ :", '<p class="ar" style="text-align:center;">50 دج + 20 دج + 10 دج = ____ دج<br/>20 دج + 20 دج + 5 دج = ____ دج</p>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">78 ___ 87<br/>60 + 5 ___ 65</p>',
             "ثَمَنُ الدُّمْيَةِ 65 دج وَثَمَنُ الْكُرَةِ 32 دج. مَا هُوَ الثَّمَنُ الْإِجْمَالِيُّ؟",
             "La poupée coûte 65 DA et le ballon 32 DA. Quel est le prix total ?",
             "60+7, 90+4 | 80 DA, 45 DA | <,= | 97 DA"),
            ("الْفَصْلُ الثَّالِثُ", "الْأَطْوَالُ وَتَثْبِيتُ الْأَعْدَادِ إِلَى 99",
             ["43 + 34 =", "52 + 26 =", "78 − 25 =", "89 − 34 =", "60 + 39 =", "98 − 18 ="],
             "أَكْمِلِ الشَّرِيطَ الْعَدَدِيَّ :", bande_num(["87", "88", "", "90", "", "92"]),
             "قِسْ طُولَ الْقِطْعَةِ :", '<div style="text-align:center;padding:4mm 0;"><svg dir="ltr" width="110" height="24" viewBox="0 0 120 24"><line x1="10" y1="12" x2="100" y2="12" stroke="#000" stroke-width="2.5"/><circle cx="10" cy="12" r="2.5"/><circle cx="100" cy="12" r="2.5"/></svg><br/>AB = ____ cm</div>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(6,0)}<br/><strong>____ : 00</strong></div>',
             "فِي مَكْتَبَةِ الْقِسْمِ 78 كِتَابًا، أَعَارَتِ الْمُعَلِّمَةُ 24 كِتَابًا. كَمْ كِتَابًا بَقِيَ؟",
             "La bibliothèque a 78 livres. La maîtresse en prête 24. Combien en reste-t-il ?",
             "89,91 | 6:00 | 54 livres"),
        ]
        sujets = [
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الْأَوَّلُ",
             [("أَكْمِلِ الشَّرِيطَ الْعَدَدِيَّ :", bande_num(["4", "5", "", "7", "", "9"]), ""),
              ("قَارِنْ بِـ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">8 ___ 12 &nbsp;|&nbsp; 15 ___ 11 &nbsp;|&nbsp; 10 + 4 ___ 14</p>', ""),
              ("فَكِّكِ الْأَعْدَادَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">13 = 10 + ___ &nbsp;|&nbsp; 17 = 10 + ___</p>', "")],
             "قَطَفَتْ سَلْمَى 7 زَهَرَاتٍ حَمْرَاءَ وَ 5 زَهَرَاتٍ بَيْضَاءَ. كَمْ زَهْرَةً قَطَفَتْ؟",
             "Salma cueille 7 fleurs rouges et 5 fleurs blanches. Combien de fleurs en tout ?",
             "6,8 | <,>,= | 3,7 | 12 fleurs"),
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الْأَوَّلُ",
             [("اُحْسُبْ مَا يَلِي :", '<p dir="ltr" style="text-align:center;font-weight:800;">6 + 4 = ___ &nbsp;|&nbsp; 12 + 5 = ___ &nbsp;|&nbsp; 18 − 6 = ___</p>', ""),
              ("رَتِّبْ تَصَاعُدِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">16 · 9 · 19 · 3 · 11 &rarr; ___ &lt; ___ &lt; ___ &lt; ___ &lt; ___</p>', ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(9,0)} <strong>____ : 00</strong></div>', "")],
             "عِنْدَ يُوسُفَ 15 حَلْوَى، أَكَلَ 4 حَلْوَيَاتٍ. كَمْ حَلْوَى بَقِيَتْ مَعَهُ؟",
             "Youssef a 15 bonbons et en mange 4. Combien lui en reste-t-il ?",
             "10,17,12 | 3<9<11<16<19 | 9:00 | 11 bonbons"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّانِي",
             [("أَدْخِلْ (42) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("اُحْسُبْ دُونَ احْتِفَاظٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">23 + 15 = ___ &nbsp;|&nbsp; 48 − 24 = ___</p>', ""),
              ("أَكْمِلْ :", bande_num(["29", "30", "", "32", "", "34"]), "")],
             "فِي مَزْرَعَةٍ 24 خَرُوفًا وَ 13 مَاعِزًا. مَا هُوَ مَجْمُوعُ الْحَيَوَانَاتِ؟",
             "Dans une ferme il y a 24 moutons et 13 chèvres. Combien d'animaux en tout ?",
             "4|2 اثنان وأربعون | 38,24 | 31,33 | 37 animaux"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّانِي",
             [("قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">39 ___ 43 &nbsp;|&nbsp; 20 + 8 ___ 28 &nbsp;|&nbsp; 45 ___ 35</p>', ""),
              ("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">31 + 17 = ___ &nbsp;|&nbsp; 46 − 12 = ___</p>', ""),
              ("سَمِّ الشَّكْلَ :", '<div style="text-align:center;"><svg dir="ltr" width="52" height="52" viewBox="0 0 60 60"><rect x="10" y="10" width="40" height="40" fill="none" stroke="#000" stroke-width="2.2"/></svg></div>', "8mm")],
             "اِشْتَرَتْ مَرْيَمُ قَلَمًا بِـ 15 دج وَكُرَّاسًا بِـ 30 دج. كَمْ دَفَعَتْ؟",
             "Meriem achète un stylo à 15 DA et un cahier à 30 DA. Combien paie-t-elle ?",
             "<,=,> | 48,34 | مربع | 45 DA"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّالِثُ",
             [("أَدْخِلْ (85) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">54 + 23 = ___ &nbsp;|&nbsp; 89 − 35 = ___</p>', ""),
              ("رَتِّبْ تَنَازُلِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">72 · 95 · 64 · 88 &rarr; ___ &gt; ___ &gt; ___ &gt; ___</p>', "")],
             "جَمَعَ الْفَلَّاحُ 52 كِيلُوغْرَامًا مِنَ التُّفَّاحِ، وَبَاعَ مِنْهَا 21 كِيلُوغْرَامًا. كَمْ بَقِيَ؟",
             "Le fermier récolte 52 kg de pommes et en vend 21 kg. Combien reste-t-il ?",
             "8|5 خمسة وثمانون | 77,54 | 95>88>72>64 | 31 kg"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّالِثُ",
             [("أَكْمِلِ الشَّرِيطَ :", bande_num(["91", "92", "", "94", "", "96"]), ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(11,0)} <strong>____ : 00</strong></div>', ""),
              ("احْسُبِ الْمَبْلَغَ :", '<p class="ar" style="text-align:center;">50 دج + 20 دج + 20 دج + 5 دج = ____ دج</p>', "")],
             "فِي حَدِيقَةِ الْمَدْرَسَةِ 43 شَجَرَةً، غَرَسَ التَّلَامِيذُ 25 شَجَرَةً جَدِيدَةً. كَمْ شَجَرَةً أَصْبَحَتْ؟",
             "Dans le jardin il y a 43 arbres. Les élèves en plantent 25. Combien y en a-t-il ?",
             "93,95 | 11:00 | 95 DA | 68 arbres"),
        ]

    elif level == "2AP":
        specs = [
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ إِلَى 69 (وَحَدَاتٌ وَعَشَرَاتٌ)",
             ["20 + 15 =", "34 + 12 =", "40 + 25 =", "58 − 8 =", "69 − 20 =", "35 + 14 ="],
             "أَكْمِلِ الشَّرِيطَ، ثُمَّ أَدْخِلِ الْعَدَدَ (54) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             bande_num(["51", "52", "", "54", "", "56"]) + f'<div style="display:flex;gap:3mm;align-items:center;margin-top:2mm;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">47 ___ 64<br/>50 + 9 ___ 59<br/>62 ___ 26</p>',
             "قِسْ طُولَ الْقِطْعَةِ بِالْمِسْطَرَةِ :", '<div style="text-align:center;padding:4mm 0;"><svg dir="ltr" width="120" height="24" viewBox="0 0 130 24"><line x1="10" y1="12" x2="110" y2="12" stroke="#000" stroke-width="2.5"/><circle cx="10" cy="12" r="2.5"/><circle cx="110" cy="12" r="2.5"/></svg><br/>AB = ____ cm</div>',
             "غَرَسَ الْفَلَّاحُ 35 شَجَرَةَ زَيْتُونٍ وَ 24 شَجَرَةَ تِينٍ. كَمْ شَجَرَةً غَرَسَ؟",
             "Le fermier plante 35 oliviers et 24 figuiers. Combien d'arbres plante-t-il ?",
             "53,55 | 5|4 أربعة وخمسون | <,=,> | 59 arbres"),
            ("الْفَصْلُ الْأَوَّلُ", "الْجَمْعُ بِالِاحْتِفَاظِ إِلَى 69 وَالِاسْتِقَامِيَّةُ",
             ["18 + 15 =", "27 + 16 =", "38 + 14 =", "29 + 25 =", "46 + 17 =", "35 + 28 ="],
             "رَتِّبِ الْأَعْدَادَ تَصَاعُدِيًّا : 68 · 39 · 54 · 41 · 27", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; ____ &lt; ____ &lt; ____ &lt; ____</div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">28 + 17 = ____<br/>39 + 24 = ____</p>',
             "اِرْسُمْ مُسْتَقِيمًا يَمُرُّ بِالنُّقَطِ عَلَى اسْتِقَامَةٍ :", '<div style="text-align:center;"><svg dir="ltr" width="120" height="44" viewBox="0 0 130 45"><circle cx="20" cy="30" r="3"/><circle cx="65" cy="20" r="3"/><circle cx="110" cy="10" r="3"/></svg></div>',
             "عِنْدَ كَرِيمٍ 28 دج وَأَعْطَاهُ أَبُوهُ 35 دج. كَمْ دِينَارًا صَارَ مَعَهُ؟",
             "Karim a 28 DA et son père lui donne 35 DA. Combien d'argent a-t-il ?",
             "27<39<41<54<68 | 45,63 | 63 DA"),
            ("الْفَصْلُ الْأَوَّلُ", "الطَّرْحُ دُونَ احْتِفَاظٍ وَمُكَمِّلَاتُ الْعَشَرَةِ",
             ["68 − 24 =", "57 − 32 =", "49 − 18 =", "65 − 40 =", "26 + 4 =", "53 + 7 ="],
             "احْصُرْ بَيْنَ عَشَرَتَيْنِ مُتَتَالِيَتَيْنِ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; 47 &lt; ____ &nbsp;|&nbsp; ____ &lt; 63 &lt; ____</div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">67 − 23 = ____<br/>59 − 34 = ____</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(8,30)}<br/><strong>____ : ____</strong></div>',
             "فِي الصُّنْدُوقِ 68 قَلَمًا، وَزَّعَ الْمُعَلِّمُ 25 قَلَمًا. كَمْ قَلَمًا بَقِيَ فِي الصُّنْدُوقِ؟",
             "Dans la boîte il y a 68 crayons. Le maître en distribue 25. Combien en reste-t-il ?",
             "40-50, 60-70 | 44,25 | 8:30 | 43 crayons"),
            ("الْفَصْلُ الثَّانِي", "الْمِئَاتُ (100–999) وَالزَّاوِيَةُ الْقَائِمَةُ",
             ["100 + 45 =", "200 + 80 =", "350 + 50 =", "400 − 100 =", "2 × 6 =", "5 × 4 ="],
             "أَكْمِلِ الشَّرِيطَ، ثُمَّ أَدْخِلِ الْعَدَدَ (247) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             bande_num(["245", "246", "", "248", "", "250"]) + f'<div style="display:flex;gap:3mm;align-items:center;margin-top:2mm;">{tbl_2ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(3,0)}<br/><strong>____ : ____</strong></div>',
             "عَيِّنِ الزَّاوِيَةَ الْقَائِمَةَ بِالْكُوسِ :", triangle_pair_svg(),
             "اِشْتَرَى أَمِينُ 3 كُرَّاسَاتٍ بِـ 50 دج لِلْكُرَّاسِ، وَمِقْلَمَةً بِـ 120 دج. كَمْ دَفَعَ؟",
             "Amine achète 3 cahiers à 50 DA l'un et une trousse à 120 DA. Combien paie-t-il ?",
             "247,249 | 2|4|7 مئتان وسبعة وأربعون | 3:00 | 270 DA"),
            ("الْفَصْلُ الثَّانِي", "تَقْدِيمُ الضَّرْبِ وَالطَّرْحُ دُونَ احْتِفَاظٍ",
             ["2 × 8 =", "5 × 7 =", "10 × 6 =", "3 × 4 =", "485 − 123 =", "690 − 240 ="],
             "حَوِّلِ الْجَمْعَ الْمُتَكَرِّرَ إِلَى ضَرْبٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 + 5 + 5 + 5 = ___ × ___ = ___<br/>3 + 3 + 3 = ___ × ___ = ___</p>',
             "مُحِيطُ الْمُسْتَطِيلِ (بالسنتيمتر) :", rect_svg(12, 8, "cm"),
             "حَوِّلْ إِلَى السَّنْتِمِتْرِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">2 m = ____ cm<br/>4 m 30 cm = ____ cm</p>',
             "فِي مَكْتَبَةِ الْقِسْمِ 145 كِتَابًا عَرَبِيًّا وَ 124 كِتَابًا فَرَنْسِيًّا. كَمْ كِتَابًا فِي الْمَكْتَبَةِ؟",
             "La bibliothèque de classe compte 145 livres en arabe et 124 en français. Total ?",
             "4×5=20, 3×3=9 | P=40cm | 200cm, 430cm | 269 livres"),
            ("الْفَصْلُ الثَّانِي", "الْجَمْعُ بِالِاحْتِفَاظِ إِلَى 999 وَالدِّينَارُ",
             ["245 + 135 =", "368 + 214 =", "500 + 250 =", "2 × 9 =", "5 × 5 =", "10 × 8 ="],
             "أَدْخِلِ الْعَدَدَ (509) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_2ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "احْسُبِ الْمَبْلَغَ :", '<p class="ar" style="text-align:center;">200 دج + 100 دج + 50 دج = ____ دج<br/>500 دج + 200 دج = ____ دج</p>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">640 ___ 604<br/>399 ___ 400</p>',
             "دَفَعَتْ يَاسْمِينُ 345 دج ثَمَنَ قِصَّةٍ وَ 185 دج ثَمَنَ أَلْوَانٍ. كَمْ دَفَعَتْ؟",
             "Yasmine paie 345 DA pour un livre et 185 DA pour des crayons. Combien paie-t-elle ?",
             "5|0|9 خمسمئة وتسعة | 350,700 | >,< | 530 DA"),
            ("الْفَصْلُ الثَّالِثُ", "جَدَاوِلُ الضَّرْبِ (2، 3، 4، 5) وَالْمُجَسَّمَاتُ",
             ["3 × 7 =", "4 × 6 =", "5 × 9 =", "2 × 9 =", "4 × 8 =", "3 × 6 ="],
             "أَدْخِلِ الْعَدَدَ (785) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_2ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(9,30)}<br/><strong>____ : ____</strong></div>',
             "الْمُكَعَّبُ :", '<p class="ar">كَمْ وَجْهًا لِلْمُكَعَّبِ؟ ____<br/>كَمْ حَرْفًا لَهُ؟ ____</p>',
             "حَضَّرَتِ الْأُمُّ 4 عُلَبٍ فِي كُلٍّ مِنْهَا 6 حَلْوَيَاتٍ، وَأَكَلَ الْأَطْفَالُ 7 حَلْوَيَاتٍ. كَمْ بَقِيَ؟",
             "Maman prépare 4 boîtes de 6 gâteaux. Les enfants en mangent 7. Combien reste-t-il ?",
             "7|8|5 سبعمئة وخمسة وثمانون | 9:30 | 6 وجوه، 12 حرفا | 17 gâteaux"),
            ("الْفَصْلُ الثَّالِثُ", "الْأَعْدَادُ إِلَى 999 وَحَلُّ الْمَسَائِلِ",
             ["500 + 400 =", "850 − 250 =", "999 − 90 =", "450 + 150 =", "5 × 8 =", "4 × 9 ="],
             "احْصُرْ بَيْنَ مِئَتَيْنِ مُتَتَالِيَتَيْنِ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; 642 &lt; ____ &nbsp;|&nbsp; ____ &lt; 819 &lt; ____</div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">458 + 376 = ____<br/>785 − 243 = ____</p>',
             "سَعَةُ الْقَارُورَاتِ :", '<p class="ar">لِمَلْءِ إِنَاءٍ سَعَتُهُ 2 ل، كَمْ قَارُورَةً سَعَتُهَا 50 سل نَحْتَاجُ؟ ____</p>',
             "فِي خَزَّانٍ 500 ل مِنَ الْمَاءِ. اِسْتُعْمِلَ 150 ل صَبَاحًا وَ 120 ل مَسَاءً. كَمْ لِتْرًا بَقِيَ؟",
             "Un réservoir contient 500 L. On utilise 150 L le matin et 120 L le soir. Combien reste-t-il ?",
             "600-700, 800-900 | 834, 542 | 4 قارورات | 230 L"),
            ("الْفَصْلُ الثَّالِثُ", "الضَّرْبُ فِي 10 وَالْكُتَلُ وَالطَّرْحُ بِالِاحْتِفَاظِ",
             ["14 × 10 =", "27 × 10 =", "53 × 10 =", "420 − 150 =", "635 − 280 =", "4 × 7 ="],
             "فَكِّكِ الْأَعْدَادَ مِثْلَ : 643 = 600 + 40 + 3", '<div class="ar-line-area" style="min-height:13mm;">829 = ____ + ____ + ____ &nbsp;|&nbsp; 905 = ____ + ____</div>',
             "حَوِّلِ الْكُتَلَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">2 kg = ____ g<br/>1 kg 500 g = ____ g</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(5,15)}<br/><strong>____ : ____</strong></div>',
             "بَاعَ تَاجِرٌ 385 دَفْتَرًا مِنْ أَصْلِ 620 دَفْتَرًا كَانَتْ عِنْدَهُ. كَمْ دَفْتَرًا بَقِيَ؟",
             "Un marchand vend 385 cahiers sur les 620 qu'il avait. Combien en reste-t-il ?",
             "800+20+9, 900+5 | 2000g, 1500g | 5:15 | 235 cahiers"),
        ]
        sujets = [
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الْأَوَّلُ",
             [("أَدْخِلْ (63) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_1ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">38 + 26 = ___ &nbsp;|&nbsp; 67 − 24 = ___</p>', ""),
              ("قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">59 ___ 61 &nbsp;|&nbsp; 40 + 8 ___ 48</p>', "")],
             "عِنْدَ مَرْيَمَ 36 خَرَزَةً وَعِنْدَ أُخْتِهَا 28 خَرَزَةً. كَمْ خَرَزَةً عِنْدَهُمَا مَعًا؟",
             "Meriem a 36 perles et sa sœur 28. Combien de perles ont-elles ensemble ?",
             "6|3 ثلاثة وستون | 64,43 | <,= | 64 perles"),
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الْأَوَّلُ",
             [("أَكْمِلِ الشَّرِيطَ الْعَدَدِيَّ :", bande_num(["47", "48", "", "50", "", "52"]), ""),
              ("رَتِّبْ تَنَازُلِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">29 · 65 · 43 · 58 &rarr; ___ &gt; ___ &gt; ___ &gt; ___</p>', ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(7,0)} <strong>____ : 00</strong></div>', "")],
             "فِي مَرْأَبٍ 65 سَيَّارَةً، خَرَجَتْ مِنْهُ 21 سَيَّارَةً. كَمْ سَيَّارَةً بَقِيَتْ؟",
             "Dans un parking il y a 65 voitures. 21 sortent. Combien en reste-t-il ?",
             "49,51 | 65>58>43>29 | 7:00 | 44 voitures"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّانِي",
             [("أَدْخِلْ (416) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_2ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("حَوِّلْ إِلَى ضَرْبٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 + 4 + 4 + 4 + 4 = ___ × ___ = ___</p>', ""),
              ("عَيِّنِ الزَّاوِيَةَ الْقَائِمَةَ :", triangle_pair_svg(), "")],
             "اِشْتَرَى الْأَبُ 5 صَنَادِيقَ عَصِيرٍ، فِي كُلِّ صُنْدُوقٍ 6 قَارُورَاتٍ. كَمْ قَارُورَةً اشْتَرَى؟",
             "Papa achète 5 caisses de 6 bouteilles de jus. Combien de bouteilles achète-t-il ?",
             "4|1|6 أربعمئة وستة عشر | 5×4=20 | 30 bouteilles"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّانِي",
             [("اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">346 + 278 = ___ &nbsp;|&nbsp; 795 − 342 = ___</p>', ""),
              ("احْسُبْ مُحِيطَ الْمُسْتَطِيلِ :", rect_svg(10, 6, "cm"), "6mm"),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 m 20 cm = ____ cm</p>', "")],
             "مَعَ أَحْمَدَ 500 دج، اِشْتَرَى مَقْلَمَةً بِـ 240 دج وَقَلَمًا بِـ 80 دج. كَمْ بَقِيَ مَعَهُ؟",
             "Ahmed a 500 DA. Il achète une trousse à 240 DA et un stylo à 80 DA. Combien reste-t-il ?",
             "624,453 | P=32cm | 320cm | 180 DA"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّالِثُ",
             [("أَدْخِلْ (892) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_2ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 × 7 = ___ &nbsp;|&nbsp; 5 × 9 = ___ &nbsp;|&nbsp; 840 − 365 = ___</p>', ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(10,45)} <strong>____ : ____</strong></div>', "")],
             "فِي مَكْتَبَةٍ 850 كِتَابًا، بِيعَ مِنْهَا 275 كِتَابًا صَبَاحًا وَ 125 مَسَاءً. كَمْ كِتَابًا بَقِيَ؟",
             "Une librairie a 850 livres. Elle en vend 275 le matin et 125 le soir. Combien en reste-t-il ?",
             "8|9|2 ثمانمئة واثنان وتسعون | 28,45,475 | 10:45 | 450 livres"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّالِثُ",
             [("احْصُرْ بَيْنَ مِئَتَيْنِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">___ &lt; 538 &lt; ___ &nbsp;|&nbsp; ___ &lt; 914 &lt; ___</p>', ""),
              ("حَوِّلِ الْكُتَلَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 kg = ____ g &nbsp;|&nbsp; 2 kg 350 g = ____ g</p>', ""),
              ("الْمُكَعَّبُ :", '<p class="ar" style="text-align:center;">عَدَدُ الْأَوْجُهِ : ____ &nbsp;|&nbsp; عَدَدُ الرُّؤُوسِ : ____</p>', "")],
             "نَظَّمَتِ الْمَدْرَسَةُ رِحْلَةً فِي 4 حَافِلَاتٍ، فِي كُلِّ حَافِلَةٍ 35 تِلْمِيذًا. كَمْ تِلْمِيذًا شَارَكَ؟",
             "L'école organise une sortie avec 4 bus de 35 élèves chacun. Combien d'élèves ?",
             "500-600, 900-1000 | 4000g, 2350g | 6,8 | 140 élèves"),
        ]

    elif level == "3AP":
        specs = [
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ إِلَى 9 999 وَالْأَطْوَالُ",
             ["3 400 + 600 =", "5 000 − 1 000 =", "45 × 10 =", "7 × 100 =", "1 200 + 800 =", "9 999 + 1 ="],
             "أَدْخِلِ الْعَدَدَ (4835) فِي الْجَدْوَلِ، ثُمَّ احْصُرْهُ بَيْنَ أَلْفَيْنِ مُتَتَالِيَيْنِ :",
             f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_3ap}<div class="math-grid-area" dir="ltr" style="flex:1;min-height:14mm;text-align:center;">____ &lt; 4 835 &lt; ____</div></div>',
             "حَوِّلِ الْأَطْوَالَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 km = ____ m<br/>4 m 50 cm = ____ cm</p>',
             "قِسْ وَارْسُمْ :", '<p class="ar">اُرْسُمْ مُسْتَقِيمَيْنِ مُتَعَامِدَيْنِ بِالْكُوسِ.</p>',
             "بَاعَ مَكْتَبِيٌّ 1450 كُرَّاسًا يَوْمَ الْأَحَدِ وَ 2380 كُرَّاسًا يَوْمَ الْإِثْنَيْنِ. كَمْ كُرَّاسًا بَاعَ؟",
             "Un libraire vend 1450 cahiers dimanche et 2380 lundi. Combien de cahiers vend-il ?",
             "4|8|3|5 , 4000<4835<5000 | 3000m, 450cm | 3830 cahiers"),
            ("الْفَصْلُ الْأَوَّلُ", "الْجَمْعُ وَالطَّرْحُ إِلَى 9 999 وَالتَّنَاظُرُ",
             ["2 450 + 1 350 =", "6 800 − 2 300 =", "3 000 + 4 500 =", "8 750 − 750 =", "25 × 100 =", "8 × 8 ="],
             "أَدْخِلِ الْعَدَدَ (6042) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_3ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 586 + 2 749 = ____<br/>7 320 − 3 685 = ____</p>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 809 ___ 5 890<br/>7 000 + 40 ___ 7 040</p>',
             "فِي مَخْزَنٍ 5 400 كيسِ سَمِيدٍ، بَاعَ التَّاجِرُ 1 850 كِيسًا. كَمْ كِيسًا بَقِيَ؟",
             "Un dépôt contient 5 400 sacs de semoule. Le vendeur en vend 1 850. Combien reste-t-il ?",
             "6|0|4|2 ستة آلاف واثنان وأربعون | 7335, 3635 | <,= | 3550 sacs"),
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ إِلَى 99 999 (عَشَرَاتُ الْآلَافِ)",
             ["10 000 + 4 000 =", "25 000 + 5 000 =", "40 000 − 10 000 =", "34 × 1 000 =", "9 × 7 =", "6 × 9 ="],
             "أَدْخِلِ الْعَدَدَ (35640) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             f'{tbl_3ap_dm}<div class="ar-line-area" style="min-height:13mm;">بِالْحُرُوفِ :</div>',
             "رَتِّبْ تَصَاعُدِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">42 500 · 19 800 · 42 050<br/>____ &lt; ____ &lt; ____</p>',
             "حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 km = ____ m<br/>600 cm = ____ m</p>',
             "جَمَعَ فَلَّاحٌ 18 500 كغ مِنَ الْبَطَاطَا فِي الشَّهْرِ الْأَوَّلِ وَ 24 700 كغ فِي الشَّهْرِ الثَّانِي. مَا هُوَ الْإِنْتَاجُ؟",
             "Un agriculteur récolte 18 500 kg de pommes de terre puis 24 700 kg. Total ?",
             "3|5|6|4|0 | 19800<42050<42500 | 5000m, 6m | 43 200 kg"),
            ("الْفَصْلُ الثَّانِي", "الْآلَافُ، الضَّرْبُ وَالْمُحِيطُ",
             ["34 × 10 =", "7 × 100 =", "8 × 7 =", "9 × 6 =", "4 500 + 500 =", "6 000 − 1 200 ="],
             "أَدْخِلِ الْعَدَدَ (7209) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_3ap}<div class="ar-line-area" style="flex:1;min-height:14mm;">بِالْحُرُوفِ :</div></div>',
             "احْسُبْ مُحِيطَ الْمُسْتَطِيلِ :", rect_svg(18, 12, "m") + '<div dir="ltr" style="text-align:center;font-weight:800;">P = ____ m</div>',
             "حَوِّلِ الْكُتَلَ وَالسَّعَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 kg = ____ g<br/>2 L = ____ cL</p>',
             "نَقَلَتْ شَاحِنَةٌ 6 صَنَادِيقَ، كُتْلَةُ كُلِّ صُنْدُوقٍ 145 كغ. مَا هِيَ الْكُتْلَةُ الْإِجْمَالِيَّةُ؟",
             "Un camion transporte 6 caisses de 145 kg chacune. Quelle est la masse totale ?",
             "7|2|0|9 سبعة آلاف ومئتان وتسعة | P=60m | 3000g, 200cL | 870 kg"),
            ("الْفَصْلُ الثَّانِي", "الضَّرْبُ الْعَمُودِيُّ وَالْمُرَبَّعُ",
             ["25 × 4 =", "120 × 3 =", "45 × 20 =", "80 × 30 =", "7 × 9 =", "6 × 8 ="],
             "أَدْخِلِ الْعَدَدَ (84920) فِي الْجَدْوَلِ وَفَكِّكْهُ :",
             f'{tbl_3ap_dm}<div class="ar-line-area" style="min-height:13mm;">التَّفْكِيكُ :</div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">234 × 5 = ____<br/>148 × 12 = ____</p>',
             "احْسُبْ مُحِيطَ الْمُرَبَّعِ :", f'<div style="text-align:center;">{square_svg(15,"m")}<br/><strong dir="ltr">P = ____ × 4 = ____ m</strong></div>',
             "يَتَقَاضَى عَامِلٌ 2 450 دج فِي الْيَوْمِ. كَمْ يَتَقَاضَى فِي 15 يَوْمًا؟",
             "Un ouvrier gagne 2 450 DA par jour. Combien gagne-t-il en 15 jours ?",
             "8|4|9|2|0 | 1170, 1776 | P=60m | 36 750 DA"),
            ("الْفَصْلُ الثَّانِي", "مُضَاعَفَاتُ 2، 5، 10 وَالْأَعْدَادُ إِلَى 99 999",
             ["15 × 10 =", "200 × 4 =", "99 000 + 999 =", "50 000 − 15 000 =", "8 × 6 =", "9 × 9 ="],
             "احْصُرْ بَيْنَ عَشَرَتَيْ آلَافٍ مُتَتَالِيَتَيْنِ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; 67 420 &lt; ____</div>',
             "ضَعْ دَائِرَةً حَوْلَ مُضَاعَفَاتِ 5 :", '<p dir="ltr" style="text-align:center;font-weight:800;">12 · 25 · 40 · 33 · 75 · 84</p>',
             "حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 kg 250 g = ____ g<br/>3 L 50 cL = ____ cL</p>',
             "اِشْتَرَى تَاجِرٌ 24 عُلْبَةَ حَلْوَى بِـ 350 دج لِلْعُلْبَةِ، وَدَفَعَ 10 000 دج. كَمْ يَرُدُّ لَهُ الْبَائِعُ؟",
             "Un marchand achète 24 boîtes à 350 DA l'une et paie 10 000 DA. Combien lui rend-on ?",
             "60000-70000 | 25,40,75 | 4250g, 350cL | 1 600 DA"),
            ("الْفَصْلُ الثَّالِثُ", "الْقِسْمَةُ الْبَسِيطَةُ وَالْمُدَدُ",
             ["48 ÷ 6 =", "63 ÷ 7 =", "56 ÷ 8 =", "27 ÷ 3 =", "125 × 4 =", "250 × 2 ="],
             "أَكْمِلْ مُسَاوَاةَ الْقِسْمَةِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">38 = (5 × ___) + ___ &nbsp;|&nbsp; 47 = (6 × ___) + ___</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(2,15)}<br/><strong>____ : ____</strong></div>',
             "الْمُدَدُ :", '<p dir="ltr" style="text-align:center;font-weight:800;">2 h 15 min = ____ min<br/>90 min = __ h __ min</p>',
             "وَزَّعَتِ الْمُعَلِّمَةُ 75 قَلَمًا بِالتَّسَاوِي عَلَى 5 تَلَامِيذَ. كَمْ قَلَمًا أَخَذَ كُلُّ تِلْمِيذٍ؟",
             "La maîtresse partage 75 crayons entre 5 élèves. Combien de crayons reçoit chacun ?",
             "(5×7)+3, (6×7)+5 | 2:15 | 135min, 1h30 | 15 crayons"),
            ("الْفَصْلُ الثَّالِثُ", "الْأَشْكَالُ الْمَأْلُوفَةُ وَالتَّمَرُّنُ عَلَى الْقِسْمَةِ",
             ["72 ÷ 8 =", "81 ÷ 9 =", "42 ÷ 6 =", "54 ÷ 9 =", "100 ÷ 4 =", "36 ÷ 4 ="],
             "أَكْمِلِ الْجَدْوَلَ :", f'{tbl_3ap_dm}<div class="ar-line-area" style="min-height:13mm;">الْعَدَدُ (90 508) بِالْحُرُوفِ :</div>',
             "اُحْسُبِ الْقِسْمَةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">84 ÷ 4 = ____<br/>96 ÷ 3 = ____</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(10,45)}<br/><strong>____ : ____</strong></div>',
             "فِي مَدْرَسَةٍ 96 تِلْمِيذًا، نُرِيدُ تَوْزِيعَهُمْ عَلَى 4 أَفْوَاجٍ مُتَسَاوِيَةٍ. كَمْ تِلْمِيذًا فِي كُلِّ فَوْجٍ؟",
             "Dans une école il y a 96 élèves à répartir en 4 groupes égaux. Combien par groupe ?",
             "9|0|5|0|8 | 21, 32 | 10:45 | 24 élèves"),
            ("الْفَصْلُ الثَّالِثُ", "حَلُّ الْمَسَائِلِ وَالْمُحِيطُ وَالْمُدَدُ",
             ["350 × 2 =", "4 × 250 =", "64 ÷ 8 =", "49 ÷ 7 =", "12 000 + 8 000 =", "75 000 − 25 000 ="],
             "قَارِنْ (&lt; ، &gt; ، =) :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">45 890 ___ 45 980 &nbsp;|&nbsp; 80 000 + 500 ___ 80 500</div>',
             "احْسُبْ مُحِيطَ الْمُسْتَطِيلِ :", rect_svg(24, 16, "m") + '<div dir="ltr" style="text-align:center;font-weight:800;">P = ____ m</div>',
             "الْمُدَدُ :", '<p dir="ltr" style="text-align:center;font-weight:800;">1 h 45 min = ____ min<br/>150 min = __ h __ min</p>',
             "اِنْطَلَقَ الْقِطَارُ عَلَى السَّاعَةِ 8:15 وَوَصَلَ بَعْدَ سَاعَتَيْنِ وَ 30 دَقِيقَةً. مَتَى وَصَلَ؟",
             "Le train part à 8h15 et arrive après 2h30 de trajet. À quelle heure arrive-t-il ?",
             "<,= | P=80m | 105min, 2h30 | 10h45"),
        ]
        sujets = [
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الْأَوَّلُ",
             [("أَدْخِلْ (7 540) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'<div style="display:flex;gap:3mm;align-items:center;">{tbl_3ap}<div class="ar-line-area" style="flex:1;min-height:12mm;">بِالْحُرُوفِ :</div></div>', ""),
              ("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 475 + 2 846 = ___ &nbsp;|&nbsp; 8 240 − 3 615 = ___</p>', ""),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 km = ____ m &nbsp;|&nbsp; 7 m 25 cm = ____ cm</p>', "")],
             "قَطَعَتْ شَاحِنَةٌ 1 250 م فِي الصَّبَاحِ وَ 2 450 م فِي الْمَسَاءِ. مَا هِيَ الْمَسَافَةُ الْكُلِّيَّةُ؟",
             "Un camion parcourt 1 250 m le matin et 2 450 m le soir. Distance totale ?",
             "7|5|4|0 | 6321, 4625 | 4000m, 725cm | 3 700 m"),
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الْأَوَّلُ",
             [("أَدْخِلْ (28 910) فِي الْجَدْوَلِ :", tbl_3ap_dm, ""),
              ("رَتِّبْ تَنَازُلِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">18 400 · 28 910 · 9 999 · 30 000</p>', "8mm"),
              ("اُرْسُمْ مُسْتَقِيمَيْنِ مُتَعَامِدَيْنِ :", "", "14mm")],
             "عِنْدَ بَائِعِ الْخُضَرِ 2 500 كغ مِنَ الْبَطَاطَا، بَاعَ 1 350 كغ. كَمْ كِيلُوغْرَامًا بَقِيَ؟",
             "Un marchand a 2 500 kg de pommes de terre et en vend 1 350 kg. Combien reste-t-il ?",
             "2|8|9|1|0 | 30000>28910>18400>9999 | 1 150 kg"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّانِي",
             [("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">345 × 6 = ___ &nbsp;|&nbsp; 128 × 14 = ___</p>', ""),
              ("احْسُبْ مُحِيطَ الْمُسْتَطِيلِ :", rect_svg(22, 14, "m"), "6mm"),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 kg = ____ g &nbsp;|&nbsp; 4 L = ____ cL</p>', "")],
             "اِشْتَرَتْ مُدِيرَةُ الْمَدْرَسَةِ 8 عُلَبِ طَبَاشِيرَ، فِي كُلِّ عُلْبَةٍ 125 قِطْعَةً. كَمْ قِطْعَةً اشْتَرَتْ؟",
             "La directrice achète 8 boîtes de 125 craies chacune. Combien de craies en tout ?",
             "2070, 1792 | P=72m | 5000g, 400cL | 1 000 craies"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّانِي",
             [("أَدْخِلْ (64 052) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'{tbl_3ap_dm}<div class="ar-line-area" style="min-height:12mm;">بِالْحُرُوفِ :</div>', ""),
              ("قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">64 052 ___ 64 502 &nbsp;|&nbsp; 40 × 100 ___ 4 000</p>', ""),
              ("احْسُبْ مُحِيطَ الْمُرَبَّعِ :", square_svg(25, "m"), "6mm")],
             "حَقْلٌ مُرَبَّعُ الشَّكْلِ طُولُ ضِلْعِهِ 45 م. نُرِيدُ إِحَاطَتَهُ بِسِيَاجٍ. مَا هُوَ طُولُ السِّيَاجِ؟",
             "Un champ carré a 45 m de côté. On veut le clôturer. Quelle longueur de clôture faut-il ?",
             "6|4|0|5|2 | <,= | P=100m | 180 m"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّالِثُ",
             [("أَكْمِلْ مُسَاوَاةَ الْقِسْمَةِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">53 = (7 × ___) + ___ &nbsp;|&nbsp; 68 = (8 × ___) + ___</p>', ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(4,45)} <strong>____ : ____</strong></div>', ""),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 h = ____ min &nbsp;|&nbsp; 125 min = __ h __ min</p>', "")],
             "وَزَّعَ بُسْتَانِيٌّ 84 شَتْلَةً عَلَى 6 صُفُوفٍ مُتَسَاوِيَةٍ. كَمْ شَتْلَةً فِي كُلِّ صَفٍّ؟",
             "Un jardinier répartit 84 plants en 6 rangées égales. Combien de plants par rangée ?",
             "(7×7)+4, (8×8)+4 | 4:45 | 180min, 2h05 | 14 plants"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّالِثُ",
             [("احْصُرْ بَيْنَ أَلْفَيْنِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">___ &lt; 18 650 &lt; ___ &nbsp;|&nbsp; ___ &lt; 72 310 &lt; ___</p>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">450 × 10 = ___ &nbsp;|&nbsp; 96 ÷ 8 = ___</p>', ""),
              ("حَوِّلِ السَّعَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 L 30 cL = ____ cL</p>', "")],
             "مَلَأَ فَلَّاحٌ 8 دِلَاءٍ سَعَةُ كُلِّ دَلْوٍ 12 لِتْرًا، مِنْ بَرْمِيلٍ بِهِ 150 لِتْرًا. كَمْ لِتْرًا بَقِيَ؟",
             "Un fermier remplit 8 seaux de 12 L depuis un tonneau de 150 L. Combien reste-t-il ?",
             "18000-19000, 72000-73000 | 4500,12 | 530cL | 54 L"),
        ]

    elif level == "4AP":
        specs = [
            ("الْفَصْلُ الْأَوَّلُ", "الْأَعْدَادُ إِلَى 999 999 وَالضَّرْبُ",
             ["125 × 8 =", "450 × 20 =", "34 × 100 =", "600 000 + 40 000 =", "900 000 − 250 000 =", "15 × 30 ="],
             "أَدْخِلِ الْعَدَدَ (345620) فِي جَدْوَلِ الْمَرَاتِبِ وَاكْتُبْهُ بِالْحُرُوفِ :",
             f'{tbl_4ap_t1}<div class="ar-line-area" style="min-height:13mm;">بِالْحُرُوفِ :</div>',
             "الزَّوَايَا (حَادَّة / قَائِمَة / مُنْفَرِجَة) :", '<p class="ar" style="text-align:center;">45° : ______ | 90° : ______<br/>120° : ______</p>',
             "حَوِّلِ الْكُتَلَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4 t = ____ kg<br/>2 t 5 q = ____ kg</p>',
             "يُصْنَعُ فِي مَصْنَعٍ 145 عُلْبَةً فِي السَّاعَةِ، كُلُّ عُلْبَةٍ بِهَا 24 قِطْعَةً. كَمْ قِطْعَةً تُصْنَعُ فِي السَّاعَةِ؟",
             "Une usine produit 145 boîtes de 24 pièces par heure. Combien de pièces par heure ?",
             "3|4|5|6|2|0 | حادة، قائمة، منفرجة | 4000kg, 2500kg | 3480 pièces"),
            ("الْفَصْلُ الْأَوَّلُ", "الْمَلَايِينُ وَالْمُضَاعَفَاتُ",
             ["1 000 000 − 1 =", "250 × 40 =", "3 500 × 10 =", "800 000 + 200 000 =", "12 × 50 =", "75 × 4 ="],
             "اُكْتُبْ بِالْأَرْقَامِ : مِلْيُونَانِ وَخَمْسُمِئَةِ أَلْفٍ وَثَلَاثُمِئَةٍ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ ____ ____</div>',
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">364 × 25 = ____<br/>408 × 32 = ____</p>',
             "مُضَاعَفَاتُ 2 وَ 5 وَ 10 :", '<p class="ar" style="text-align:center;">هَلِ الْعَدَدُ 450 مُضَاعَفٌ لِـ 2 وَ 5 وَ 10؟ ______</p>',
             "تُنْتِجُ مَطْبَعَةٌ 1 250 كِتَابًا فِي الْيَوْمِ. كَمْ كِتَابًا تُنْتِجُ فِي 28 يَوْمًا؟",
             "Une imprimerie produit 1 250 livres par jour. Combien en 28 jours ?",
             "2 500 300 | 9100, 13056 | نعم | 35 000 livres"),
            ("الْفَصْلُ الْأَوَّلُ", "التَّوَازِي وَالتَّعَامُدُ وَالْأَطْوَالُ",
             ["45 × 100 =", "600 × 50 =", "1 200 ÷ 10 =", "750 000 + 50 000 =", "250 × 4 =", "18 × 20 ="],
             "احْصُرْ بَيْنَ مِئَتَيْ أَلْفٍ مُتَتَالِيَتَيْنِ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; 462 800 &lt; ____ &nbsp;|&nbsp; ____ &lt; 819 200 &lt; ____</div>',
             "حَوِّلِ الْأَطْوَالَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">6 km 400 m = ____ m<br/>850 mm = ____ cm</p>',
             "الْهَنْدَسَةُ :", '<p class="ar">اُرْسُمْ مُسْتَقِيمَيْنِ مُتَوَازِيَيْنِ الْبُعْدُ بَيْنَهُمَا 2 cm.</p>',
             "قَطَعَ سَائِقٌ مَسَافَةَ 320 كم ذَهَابًا وَنَفْسَ الْمَسَافَةِ إِيَابًا كُلَّ أُسْبُوعٍ. مَا هِيَ الْمَسَافَةُ فِي 4 أَسَابِيعَ؟",
             "Un chauffeur parcourt 320 km aller et 320 km retour chaque semaine. Distance en 4 semaines ?",
             "400000-500000, 800000-900000 | 6400m, 85cm | 2 560 km"),
            ("الْفَصْلُ الثَّانِي", "الْكُسُورُ، الْقِسْمَةُ وَالْمِسَاحَةُ",
             ["840 ÷ 2 =", "900 ÷ 3 =", "1/2 مِنْ 180 =", "1/4 مِنْ 200 =", "25 × 12 =", "3 500 + 1 500 ="],
             "أَدْخِلِ الْعَدَدَ (608415) فِي جَدْوَلِ الْمَرَاتِبِ :", tbl_4ap_t1,
             "الْكُسُورُ : لَوِّنْ 3/4 الشَّكْلِ وَقَارِنْ بِـ 1 :", f'<div style="text-align:center;">{frac_bar_svg(4)}<br/><strong dir="ltr">3/4 ___ 1 &nbsp;|&nbsp; 4/4 ___ 1</strong></div>',
             "احْسُبْ مِسَاحَةَ الْمُرَبَّعِ :", f'<div style="text-align:center;">{square_svg(9,"m")}<br/><strong dir="ltr">A = ____ × ____ = ____ m²</strong></div>',
             "جَنَى فَلَّاحٌ 948 لِتْرًا مِنْ زَيْتِ الزَّيْتُونِ وَوَزَّعَهَا فِي دِلَاءٍ سَعَةُ كُلِّ وَاحِدٍ 6 لِتْرَاتٍ. كَمْ دَلْوًا مَلَأَ؟",
             "Un agriculteur répartit 948 L d'huile d'olive dans des bidons de 6 L. Combien de bidons remplit-il ?",
             "6|0|8|4|1|5 | <, = | 81 m² | 158 bidons"),
            ("الْفَصْلُ الثَّانِي", "الْقِسْمَةُ الْإِقْلِيدِيَّةُ وَمِسَاحَةُ الْمُسْتَطِيلِ",
             ["720 ÷ 8 =", "630 ÷ 7 =", "1/5 مِنْ 250 =", "3/4 مِنْ 100 =", "48 × 11 =", "1 000 ÷ 8 ="],
             "أَنْجِزِ الْقِسْمَةَ الْإِقْلِيدِيَّةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">745 ÷ 5 = ____ (r = ___)<br/>864 ÷ 12 = ____ (r = ___)</p>',
             "احْسُبْ مِسَاحَةَ الْمُسْتَطِيلِ :", rect_svg(16, 9, "m") + '<div dir="ltr" style="text-align:center;font-weight:800;">A = ____ m²</div>',
             "الْكُسُورُ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5/3 ___ 1 &nbsp;|&nbsp; 2/5 ___ 4/5</p>',
             "قَسَّمَتْ جَمْعِيَّةٌ 1 260 كُرَّاسًا بِالتَّسَاوِي عَلَى 15 قِسْمًا. كَمْ كُرَّاسًا أَخَذَ كُلُّ قِسْمٍ؟",
             "Une association partage 1 260 cahiers également entre 15 classes. Combien par classe ?",
             "149 (r=0), 72 (r=0) | 144 m² | >,< | 84 cahiers"),
            ("الْفَصْلُ الثَّانِي", "التَّنَاسُبِيَّةُ وَالْمُجَسَّمَاتُ",
             ["3/10 مِنْ 500 =", "1/3 مِنْ 270 =", "450 ÷ 9 =", "125 × 8 =", "36 × 25 =", "960 ÷ 12 ="],
             "أَكْمِلْ جَدْوَلَ التَّنَاسُبِيَّةِ (ثَمَنُ 3 أَقْلَامٍ 90 دج) :", '<table class="ud-table" dir="ltr"><tr><th>عَدَدُ الْأَقْلَامِ</th><th>3</th><th>6</th><th>9</th><th>15</th></tr><tr><th>الثَّمَنُ (دج)</th><td>90</td><td>&nbsp;</td><td>&nbsp;</td><td>&nbsp;</td></tr></table>',
             "سَمِّ الْمُجَسَّمَ :", '<p class="ar">مُجَسَّمٌ لَهُ 6 أَوْجُهٍ مُسْتَطِيلَةٍ وَ 12 حَرْفًا : ____________</p>',
             "قَارِنِ الْكُسُورَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">1/2 ___ 2/4<br/>7/8 ___ 5/8</p>',
             "تَسْتَهْلِكُ سَيَّارَةٌ 6 لِتْرَاتٍ مِنَ الْبِنْزِينِ لِقَطْعِ 100 كم. كَمْ تَسْتَهْلِكُ لِقَطْعِ 350 كم؟",
             "Une voiture consomme 6 L d'essence pour 100 km. Combien pour 350 km ?",
             "180,270,450 | متوازي المستطيلات | =,> | 21 L"),
            ("الْفَصْلُ الثَّالِثُ", "الْأَعْدَادُ الْعَشَرِيَّةُ وَالسَّعَاتُ",
             ["2,5 + 1,5 =", "4,8 − 1,2 =", "3,45 × 10 =", "0,78 × 100 =", "10 − 2,5 =", "780 ÷ 12 ="],
             "اُكْتُبِ الْكُسُورَ الْعَشَرِيَّةَ عَلَى شَكْلِ أَعْدَادٍ عَشَرِيَّةٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">24/10 = ____ &nbsp;|&nbsp; 135/100 = ____ &nbsp;|&nbsp; 8 + 6/100 = ____</p>',
             "قَارِنِ الْأَعْدَادَ الْعَشَرِيَّةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5,4 ___ 5,39<br/>7,8 ___ 7,80</p>',
             "حَوِّلِ السَّعَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">2,5 L = ____ mL<br/>450 cL = ____ L</p>',
             "اِشْتَرَتْ يَاسْمِينُ كُرَّاسًا بِـ 125,50 دج وَقَلَمًا بِـ 45,25 دج، وَدَفَعَتْ 200 دج. كَمْ يَرُدُّ لَهَا الْبَائِعُ؟",
             "Yasmine achète un cahier à 125,50 DA et un stylo à 45,25 DA. Elle paie 200 DA. Combien lui rend-on ?",
             "2,4 ; 1,35 ; 8,06 | >,= | 2500mL, 4,5L | 29,25 DA"),
            ("الْفَصْلُ الثَّالِثُ", "جَمْعُ وَطَرْحُ الْأَعْدَادِ الْعَشَرِيَّةِ",
             ["12,4 + 3,6 =", "8,75 − 2,5 =", "0,5 × 10 =", "45 ÷ 10 =", "1,25 + 0,75 =", "20 − 4,5 ="],
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">34,75 + 18,6 = ____<br/>52,4 − 17,85 = ____</p>',
             "رَتِّبْ تَصَاعُدِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">4,5 · 4,05 · 4,55 · 4,1<br/>___ &lt; ___ &lt; ___ &lt; ___</p>',
             "اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(6,45)}<br/><strong>____ : ____</strong></div>',
             "طُولُ حَبْلٍ 15,5 م، قَطَعَ مِنْهُ النَّجَّارُ 4,75 م ثُمَّ 3,25 م. كَمْ بَقِيَ مِنَ الْحَبْلِ؟",
             "Une corde mesure 15,5 m. Le menuisier en coupe 4,75 m puis 3,25 m. Combien reste-t-il ?",
             "53,35 ; 34,55 | 4,05<4,1<4,5<4,55 | 6:45 | 7,5 m"),
            ("الْفَصْلُ الثَّالِثُ", "التَّنَاظُرُ وَالْمُدَدُ وَالْمَسَاحَاتُ",
             ["1,5 × 100 =", "640 ÷ 10 =", "3,2 + 4,8 =", "9,5 − 3,25 =", "3/4 مِنْ 400 =", "50 × 24 ="],
             "احْصُرْ بَيْنَ عَدَدَيْنِ طَبِيعِيَّيْنِ مُتَتَالِيَيْنِ :", '<div class="math-grid-area" dir="ltr" style="min-height:12mm;text-align:center;">____ &lt; 6,78 &lt; ____ &nbsp;|&nbsp; ____ &lt; 19,04 &lt; ____</div>',
             "احْسُبِ الْمُدَّةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">14 h 20 min − 11 h 45 min = __ h __ min</p>',
             "احْسُبْ مِسَاحَةَ الْمُرَبَّعِ :", square_svg(12, "m") + '<div dir="ltr" style="text-align:center;font-weight:800;">A = ____ m²</div>',
             "مُسْتَطِيلٌ طُولُهُ 24 م وَعَرْضُهُ نِصْفُ طُولِهِ. اُحْسُبْ مُحِيطَهُ ثُمَّ مِسَاحَتَهُ.",
             "Un rectangle mesure 24 m de long et sa largeur vaut la moitié. Calcule son périmètre et son aire.",
             "6-7, 19-20 | 2h35 | 144 m² | P=72m, A=288m²"),
        ]
        sujets = [
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الْأَوَّلُ",
             [("أَدْخِلْ (725 408) فِي الْجَدْوَلِ وَاكْتُبْهُ بِالْحُرُوفِ :", f'{tbl_4ap_t1}<div class="ar-line-area" style="min-height:12mm;">بِالْحُرُوفِ :</div>', ""),
              ("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">45 890 + 38 645 = ___ &nbsp;|&nbsp; 248 × 35 = ___</p>', ""),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 t 4 q = ____ kg &nbsp;|&nbsp; 5 km 200 m = ____ m</p>', "")],
             "يَتَقَاضَى عَامِلٌ 42 500 دج شَهْرِيًّا، يَصْرِفُ 31 800 دج وَيَدَّخِرُ الْبَاقِيَ. كَمْ يَدَّخِرُ فِي 6 أَشْهُرٍ؟",
             "Un ouvrier gagne 42 500 DA par mois et dépense 31 800 DA. Combien épargne-t-il en 6 mois ?",
             "7|2|5|4|0|8 | 84535, 8680 | 3400kg, 5200m | 64 200 DA"),
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الْأَوَّلُ",
             [("احْصُرْ بَيْنَ أَلْفَيْنِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">___ &lt; 548 920 &lt; ___</p>', ""),
              ("صَنِّفِ الزَّوَايَا :", '<p class="ar" style="text-align:center;">30° : ____ &nbsp;|&nbsp; 90° : ____ &nbsp;|&nbsp; 135° : ____</p>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">504 × 23 = ___ &nbsp;|&nbsp; 600 000 − 145 800 = ___</p>', "")],
             "اِشْتَرَى تَاجِرٌ 36 صُنْدُوقَ تَمْرٍ وَزْنُ كُلِّ صُنْدُوقٍ 15 كغ. بَاعَ 280 كغ. كَمْ بَقِيَ؟",
             "Un commerçant achète 36 caisses de dattes de 15 kg et en vend 280 kg. Combien reste-t-il ?",
             "548000-549000 | حادة، قائمة، منفرجة | 11592, 454200 | 260 kg"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّانِي",
             [("أَنْجِزِ الْقِسْمَةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">936 ÷ 8 = ___ &nbsp;|&nbsp; 1 456 ÷ 14 = ___</p>', ""),
              ("لَوِّنْ 2/5 وَقَارِنْ بِـ 1 :", f'<div style="text-align:center;">{frac_bar_svg(5)}<br/><strong dir="ltr">2/5 ___ 1</strong></div>', ""),
              ("احْسُبْ مِسَاحَةَ الْمُرَبَّعِ :", square_svg(15, "m"), "5mm")],
             "قَطَعَتْ مَدْرَسَةٌ 756 كِتَابًا لِتَوْزِيعِهَا عَلَى 18 قِسْمًا بِالتَّسَاوِي. كَمْ كِتَابًا لِكُلِّ قِسْمٍ؟",
             "Une école répartit 756 livres également entre 18 classes. Combien par classe ?",
             "117, 104 | < | 225 m² | 42 livres"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّانِي",
             [("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">2/3 مِنْ 300 = ___ &nbsp;|&nbsp; 3/4 مِنْ 160 = ___</p>', ""),
              ("احْسُبْ مِسَاحَةَ الْمُسْتَطِيلِ :", rect_svg(25, 12, "m"), "6mm"),
              ("أَكْمِلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">840 = (12 × ___) + ___</p>', "")],
             "حَقْلٌ مُسْتَطِيلٌ طُولُهُ 60 م وَعَرْضُهُ 40 م. اُحْسُبْ مِسَاحَتَهُ ثُمَّ مُحِيطَهُ.",
             "Un champ rectangulaire mesure 60 m sur 40 m. Calcule son aire puis son périmètre.",
             "200, 120 | 300 m² | 70, 0 | A=2400m², P=200m"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 1 — الْفَصْلُ الثَّالِثُ",
             [("حَوِّلْ إِلَى أَعْدَادٍ عَشَرِيَّةٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">45/10 = ___ &nbsp;|&nbsp; 208/100 = ___</p>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">14,65 + 8,4 = ___ &nbsp;|&nbsp; 25,3 − 9,75 = ___</p>', ""),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3,5 L = ____ mL &nbsp;|&nbsp; 720 cL = ____ L</p>', "")],
             "اِشْتَرَى أَبٌ قَمِيصًا بِـ 1 450,50 دج وَحِذَاءً بِـ 2 350,25 دج، وَدَفَعَ 4 000 دج. كَمْ يَرُدُّ لَهُ؟",
             "Un père achète une chemise à 1 450,50 DA et des chaussures à 2 350,25 DA sur 4 000 DA. Rendu ?",
             "4,5 ; 2,08 | 23,05 ; 15,55 | 3500mL, 7,2L | 199,25 DA"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ اخْتِبَارٍ 2 — الْفَصْلُ الثَّالِثُ",
             [("قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">12,4 ___ 12,38 &nbsp;|&nbsp; 9,50 ___ 9,5</p>', ""),
              ("احْسُبِ الْمُدَّةَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">10 h 15 min + 2 h 50 min = __ h __ min</p>', ""),
              ("اِقْرَأِ السَّاعَةَ :", f'<div style="text-align:center;">{clock_svg(1,30)} <strong>____ : ____</strong></div>', "")],
             "مَسْبَحٌ مُسْتَطِيلٌ طُولُهُ 25 م وَعَرْضُهُ 10 م. أُحِيطَ بِشَرِيطٍ مَرَّتَيْنِ. مَا هُوَ طُولُ الشَّرِيطِ؟",
             "Une piscine de 25 m sur 10 m est entourée de ruban deux fois. Longueur totale ?",
             ">,= | 13h05 | 1:30 | 140 m"),
        ]

    else:  # 5AP
        specs = [
            ("الْفَصْلُ الْأَوَّلُ", "الْكَسْرُ وَالْأَعْدَادُ الْعَشَرِيَّةُ",
             ["3,4 × 2 =", "48,6 ÷ 10 =", "3/4 مِنْ 200 =", "1/2 + 1/4 =", "8,4 − 2,75 =", "345 ÷ 100 ="],
             "أَدْخِلِ الْعَدَدَ الْعَشَرِيَّ (24,75) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :",
             f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:13mm;margin-top:2mm;">التَّفْكِيكُ :</div>',
             "صَنِّفِ الزَّوَايَا :", '<p class="ar" style="text-align:center;">35° : ______ | 135° : ______<br/>180° : ______</p>',
             "احْسُبْ مِسَاحَةَ الْمُسْتَطِيلِ :", rect_svg(15, 8, "m") + '<div dir="ltr" style="text-align:center;font-weight:800;">A = ____ m²</div>',
             "اِشْتَرَى كَهْرَبَائِيٌّ 18 مِتْرًا مِنَ السِّلْكِ بِثَمَنِ 145,50 دج لِلْمِتْرِ الْوَاحِدِ. مَا هُوَ الثَّمَنُ الْإِجْمَالِيُّ؟",
             "Un électricien achète 18 m de fil à 145,50 DA le mètre. Quel est le prix total ?",
             "2|4|,|7|5 ; 20+4+0,7+0,05 | حادة، منفرجة، مستقيمة | 120 m² | 2619 DA"),
            ("الْفَصْلُ الْأَوَّلُ", "ضَرْبُ وَقِسْمَةُ الْأَعْدَادِ الْعَشَرِيَّةِ",
             ["4,5 × 100 =", "67,8 ÷ 100 =", "0,25 × 4 =", "1,5 × 6 =", "9,6 ÷ 3 =", "12,5 × 2 ="],
             "اُحْسُبْ عَمُودِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">24,6 × 3,5 = ____<br/>148,5 ÷ 15 = ____</p>',
             "رَتِّبْ تَنَازُلِيًّا :", '<p dir="ltr" style="text-align:center;font-weight:800;">8,5 · 8,05 · 8,54 · 8,45<br/>___ &gt; ___ &gt; ___ &gt; ___</p>',
             "حَوِّلِ الْأَطْوَالَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3,45 km = ____ m<br/>650 m = ____ km</p>',
             "اِشْتَرَتْ خَيَّاطَةٌ 12,5 م مِنَ الْقُمَاشِ بِـ 320 دج لِلْمِتْرِ وَ 4 بَكَرَاتِ خَيْطٍ بِـ 45 دج لِلْوَاحِدَةِ. كَمْ دَفَعَتْ؟",
             "Une couturière achète 12,5 m de tissu à 320 DA/m et 4 bobines à 45 DA. Total ?",
             "86,1 ; 9,9 | 8,54>8,5>8,45>8,05 | 3450m, 0,65km | 4 180 DA"),
            ("الْفَصْلُ الْأَوَّلُ", "الْكَسْرُ وَمِسَاحَةُ الْمُثَلَّثِ",
             ["2/3 مِنْ 180 =", "5/4 + 3/4 =", "7/10 + 13/10 =", "0,125 × 1 000 =", "15,4 − 6,8 =", "2,5 × 40 ="],
             "اُكْتُبْ عَلَى شَكْلِ عَدَدٍ طَبِيعِيٍّ + كَسْرٍ أَصْغَرَ مِنَ 1 :", '<p dir="ltr" style="text-align:center;font-weight:800;">17/5 = ___ + ___/5 &nbsp;|&nbsp; 29/4 = ___ + ___/4</p>',
             "مِسَاحَةُ الْمُثَلَّثِ الْقَائِمِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">b = 12 cm, h = 8 cm<br/>A = (b × h) ÷ 2 = ____ cm²</p>',
             "قَارِنْ (&lt; ، &gt; ، =) :", '<p dir="ltr" style="text-align:center;font-weight:800;">3/2 ___ 1 &nbsp;|&nbsp; 0,75 ___ 3/4</p>',
             "فِي مَخْزَنٍ 480 قِنْطَارًا مِنَ الْقَمْحِ، بِيعَ 3/4 الْكَمِّيَّةِ. كَمْ قِنْطَارًا بَقِيَ؟",
             "Un silo contient 480 q de blé. On vend les 3/4 de la quantité. Combien reste-t-il ?",
             "3+2/5, 7+1/4 | 48 cm² | >,= | 120 q"),
            ("الْفَصْلُ الثَّانِي", "النِّسْبَةُ الْمِئَوِيَّةُ، الدَّائِرَةُ وَالتَّنَاسُبِيَّةُ",
             ["10 % مِنْ 800 =", "25 % مِنْ 400 =", "3,5 × 10 =", "48,6 ÷ 10 =", "1,5 + 2,5 =", "100 − 12,5 ="],
             "أَدْخِلِ الْعَدَدَ الْعَشَرِيَّ (60,08) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :",
             f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:13mm;margin-top:2mm;">التَّفْكِيكُ :</div>',
             "احْسُبْ مُحِيطَ الدَّائِرَةِ (π ≈ 3,14) :", f'<div style="text-align:center;">{circle_svg(10,"cm")}<br/><strong dir="ltr">P = π × D = ____ cm</strong></div>',
             "التَّنَاسُبِيَّةُ :", '<p class="ar" style="text-align:center;">ثَمَنُ 4 ل زَيْتٍ 3600 دج.<br/>1 ل = ____ دج | 6 ل = ____ دج</p>',
             "ثَمَنُ مِعْطَفٍ 4000 دج. خَفَّضَ التَّاجِرُ ثَمَنَهُ بِـ 15 %. اُحْسُبْ مَبْلَغَ التَّخْفِيضِ ثُمَّ الثَّمَنَ الْجَدِيدَ.",
             "Un manteau coûte 4000 DA. Le vendeur fait une remise de 15 %. Calcule la remise puis le nouveau prix.",
             "6|0|,|0|8 ; 60+0,08 | 31,4 cm | 900, 5400 | 600 DA, 3400 DA"),
            ("الْفَصْلُ الثَّانِي", "التَّنَاسُبِيَّةُ وَسُلَّمُ التَّصْمِيمَاتِ",
             ["20 % مِنْ 500 =", "75 % مِنْ 200 =", "5 % مِنْ 1 000 =", "3,14 × 20 =", "180 ÷ 0,5 =", "0,4 × 0,5 ="],
             "أَكْمِلْ جَدْوَلَ التَّنَاسُبِيَّةِ :", '<table class="ud-table" dir="ltr"><tr><th>الْمُدَّةُ (h)</th><th>2</th><th>4</th><th>6</th><th>9</th></tr><tr><th>الْمَسَافَةُ (km)</th><td>180</td><td>&nbsp;</td><td>&nbsp;</td><td>&nbsp;</td></tr></table>',
             "مِقْيَاسُ الرَّسْمِ :", '<p class="ar" style="text-align:center;">السُّلَّمُ 1/1000 : الطُّولُ عَلَى الْخَرِيطَةِ 4 cm.<br/>الطُّولُ الْحَقِيقِيُّ = ____ m</p>',
             "احْسُبْ مُحِيطَ الدَّائِرَةِ :", f'<div style="text-align:center;">{circle_svg(20,"cm")}<br/><strong dir="ltr">P = ____ cm</strong></div>',
             "تَضُمُّ مَدْرَسَةٌ 450 تِلْمِيذًا، 60 % مِنْهُمْ بَنَاتٌ. اُحْسُبْ عَدَدَ الْبَنَاتِ ثُمَّ عَدَدَ الذُّكُورِ.",
             "Une école compte 450 élèves dont 60 % de filles. Calcule le nombre de filles puis de garçons.",
             "360,540,810 | 40 m | 62,8 cm | 270 filles, 180 garçons"),
            ("الْفَصْلُ الثَّانِي", "مِسَاحَاتُ الْأَشْكَالِ الْمُرَكَّبَةِ وَالنِّسَبُ",
             ["30 % مِنْ 600 =", "12 % مِنْ 500 =", "4,5 × 0,2 =", "81 ÷ 0,9 =", "7,25 + 2,75 =", "15,5 × 4 ="],
             "أَدْخِلِ الْعَدَدَ الْعَشَرِيَّ (85,42) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :",
             f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:13mm;margin-top:2mm;">التَّفْكِيكُ :</div>',
             "حَوِّلِ الْمِسَاحَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4,5 m² = ____ dm²<br/>2,3 ha = ____ a</p>',
             "مِسَاحَةُ الْمُرَبَّعِ وَالْمُثَلَّثِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">مربع ضلعه 10 m : A = ____ m²<br/>مثلث (b=10 m, h=6 m) : A = ____ m²</p>',
             "أَرْضٌ مُسْتَطِيلَةٌ طُولُهَا 80 م وَعَرْضُهَا 50 م، بُنِيَ عَلَيْهَا مَنْزِلٌ مِسَاحَتُهُ 450 م². مَا هِيَ الْمِسَاحَةُ الْبَاقِيَةُ؟",
             "Terrain de 80 m sur 50 m avec une maison de 450 m². Quelle surface reste libre ?",
             "8|5|,|4|2 ; 80+5+0,4+0,02 | 450dm², 230a | 100m², 30m² | 3 550 m²"),
            ("الْفَصْلُ الثَّالِثُ", "الْحُجُومُ، السُّرْعَةُ وَتَقْيِيمُ الْمُكْتَسَبَاتِ",
             ["50 % مِنْ 1 500 =", "48 × 0,5 =", "84 × 0,25 =", "35 ÷ 0,5 =", "2,4 × 1 000 =", "15,6 ÷ 1,2 ="],
             "حَوِّلِ الْمِسَاحَاتِ وَالْحُجُومَ :", '<div class="math-grid-area" dir="ltr" style="min-height:14mm;text-align:center;">3 ha = ____ m² &nbsp;|&nbsp; 2,5 m² = ____ dm² &nbsp;|&nbsp; 30 m³ = ____ L</div>',
             "حَجْمُ مُتَوَازِي الْمُسْتَطِيلَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">L=5 m, l=3 m, h=2 m<br/>V = ____ m³ = ____ L</p>',
             "السُّرْعَةُ الْمُتَوَسِّطَةُ :", '<p class="ar" style="text-align:center;">تَسِيرُ سَيَّارَةٌ بِـ 80 km/h مُدَّةَ 3 h.<br/>الْمَسَافَةُ = ____ km</p>',
             "قَطَعَ قِطَارٌ مَسَافَةَ 400 كم بِسُرْعَةِ 100 كم/سا، اِنْطَلَقَ عَلَى السَّاعَةِ 8:00. مَتَى يَصِلُ؟",
             "Un train parcourt 400 km à 100 km/h en partant à 8h00. À quelle heure arrive-t-il ?",
             "30000m², 250dm², 30000L | 30m³, 30000L | 240km | 12h00"),
            ("الْفَصْلُ الثَّالِثُ", "السُّرْعَةُ الْمُتَوَسِّطَةُ وَالْمُكَـعَّبُ",
             ["120 ÷ 0,5 =", "36 × 0,25 =", "75 % مِنْ 800 =", "4,2 × 5 =", "9,9 ÷ 0,3 =", "10 − 0,05 ="],
             "حَجْمُ الْمُكَعَّبِ (طُولُ حَرْفِهِ 4 m) :", '<div class="math-grid-area" dir="ltr" style="min-height:13mm;text-align:center;">V = c × c × c = ____ m³ = ____ L</div>',
             "احْسُبِ السُّرْعَةَ الْمُتَوَسِّطَةَ :", '<p class="ar" style="text-align:center;">المَسَافَةُ 270 km فِي 3 h.<br/>v = ____ km/h</p>',
             "حَوِّلِ الْحُجُومَ :", '<p dir="ltr" style="text-align:center;font-weight:800;">4,5 dm³ = ____ L<br/>2 500 L = ____ m³</p>',
             "خَزَّانٌ عَلَى شَكْلِ مُتَوَازِي مُسْتَطِيلَاتٍ (L=4 m, l=2 m, h=1,5 m) مُمْتَلِئٌ إِلَى 2/3. كَمْ لِتْرًا بِهِ؟",
             "Un réservoir (4 m × 2 m × 1,5 m) est rempli aux 2/3. Combien de litres contient-il ?",
             "64m³, 64000L | 90 km/h | 4,5L, 2,5m³ | 8 000 L"),
            ("الْفَصْلُ الثَّالِثُ", "مُرَاجَعَةٌ شَامِلَةٌ — تَقْيِيمُ الْمُكْتَسَبَاتِ (CEM)",
             ["40 % مِنْ 250 =", "3,6 × 100 =", "45 ÷ 1,5 =", "2/5 مِنْ 500 =", "12,45 + 7,55 =", "100 ÷ 0,25 ="],
             "أَدْخِلِ الْعَدَدَ (70,35) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :",
             f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:13mm;margin-top:2mm;">التَّفْكِيكُ :</div>',
             "احْسُبْ مُحِيطَ الدَّائِرَةِ :", f'<div style="text-align:center;">{circle_svg(14,"cm")}<br/><strong dir="ltr">P = ____ cm</strong></div>',
             "الْمُدَدُ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3 h 25 min − 1 h 50 min = __ h __ min</p>',
             "يَمْلِكُ فَلَّاحٌ حَقْلًا مُسْتَطِيلًا (120 م × 80 م). زَرَعَ 40 % مِنْهُ قَمْحًا وَالْبَاقِي شَعِيرًا. مَا مِسَاحَةُ الشَّعِيرِ؟",
             "Un champ mesure 120 m × 80 m. 40 % en blé et le reste en orge. Aire d'orge ?",
             "7|0|,|3|5 ; 70+0,3+0,05 | 43,96 cm | 1h35 | 5 760 m²"),
        ]
        sujets = [
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ تَقْيِيمٍ 1 — الْفَصْلُ الْأَوَّلُ",
             [("أَدْخِلْ (45,62) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :", f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:11mm;margin-top:2mm;">التَّفْكِيكُ :</div>', ""),
              ("ضَعْ وَاحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">34,8 × 2,5 = ___ &nbsp;|&nbsp; 126,4 − 48,75 = ___</p>', ""),
              ("احْسُبْ مِسَاحَةَ الْمُسْتَطِيلِ :", rect_svg(18, 12, "m"), "5mm")],
             "اِشْتَرَى بَائِعٌ 45 كغ مِنَ التُّفَّاحِ بِـ 180,50 دج لِلْكِيلُوغْرَامِ، وَبَاعَهُ بِـ 9 500 دج. مَا هُوَ رِبْحُهُ؟",
             "Un marchand achète 45 kg de pommes à 180,50 DA/kg et revend le tout 9 500 DA. Bénéfice ?",
             "4|5|,|6|2 ; 40+5+0,6+0,02 | 87 ; 77,65 | 216 m² | 1 377,50 DA"),
            ("الْفَصْلُ الْأَوَّلُ", "نَمُوذَجُ تَقْيِيمٍ 2 — الْفَصْلُ الْأَوَّلُ",
             [("حَوِّلْ إِلَى كُسُورٍ أَوْ أَعْدَادٍ عَشَرِيَّةٍ :", '<p dir="ltr" style="text-align:center;font-weight:800;">345/100 = ___ &nbsp;|&nbsp; 12,4 = ___ / 10</p>', ""),
              ("صَنِّفِ الزَّوَايَا :", '<p class="ar" style="text-align:center;">40° : ____ &nbsp;|&nbsp; 90° : ____ &nbsp;|&nbsp; 145° : ____</p>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">3/5 مِنْ 450 = ___ &nbsp;|&nbsp; 2/3 مِنْ 240 = ___</p>', "")],
             "يَقْرَأُ طَالِبٌ 24 صَفْحَةً فِي الْيَوْمِ. بَعْدَ 15 يَوْمًا بَقِيَ لَهُ 1/4 الْكِتَابِ. كَمْ صَفْحَةً فِي الْكِتَابِ؟",
             "Un élève lit 24 pages/jour. Après 15 jours il reste 1/4 du livre. Pages totales ?",
             "3,45 ; 124/10 | حادة، قائمة، منفرجة | 270, 160 | 480 pages"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ تَقْيِيمٍ 1 — الْفَصْلُ الثَّانِي",
             [("أَدْخِلْ (19,04) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :", f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:11mm;margin-top:2mm;">التَّفْكِيكُ :</div>', ""),
              ("احْسُبْ مُحِيطَ الدَّائِرَةِ :", circle_svg(12, "cm"), "5mm"),
              ("النِّسْبَةُ الْمِئَوِيَّةُ :", '<p dir="ltr" style="text-align:center;font-weight:800;">25 % مِنْ 600 = ___ &nbsp;|&nbsp; 15 % مِنْ 2 000 = ___</p>', "")],
             "ثَمَنُ دَرَّاجَةٍ 12 000 دج. خُفِّضَ ثَمَنُهَا بِـ 20 %. مَا هُوَ الثَّمَنُ الْجَدِيدُ؟",
             "Un vélo coûte 12 000 DA. Il bénéficie d'une remise de 20 %. Nouveau prix ?",
             "1|9|,|0|4 ; 10+9+0,04 | 37,68 cm | 150, 300 | 9 600 DA"),
            ("الْفَصْلُ الثَّانِي", "نَمُوذَجُ تَقْيِيمٍ 2 — الْفَصْلُ الثَّانِي",
             [("أَكْمِلْ جَدْوَلَ التَّنَاسُبِيَّةِ :", '<table class="ud-table" dir="ltr"><tr><th>عَدَدُ الْعُلَبِ</th><th>5</th><th>10</th><th>15</th></tr><tr><th>الْكُتْلَةُ (kg)</th><td>12</td><td>&nbsp;</td><td>&nbsp;</td></tr></table>', ""),
              ("حَوِّلِ الْمِسَاحَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">5 ha = ____ m² &nbsp;|&nbsp; 3,2 m² = ____ dm²</p>', ""),
              ("اُحْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">45,6 ÷ 1,2 = ___</p>', "")],
             "مَسَافَةٌ عَلَى خَرِيطَةٍ بِسُلَّمِ 1/50000 هِيَ 6 سم. اُحْسُبِ الْمَسَافَةَ الْحَقِيقِيَّةَ بِالْكِيلُومِتْرِ.",
             "Sur une carte au 1/50 000, la distance est 6 cm. Calcule la distance réelle en km.",
             "24,36 | 50000m², 320dm² | 38 | 3 km"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ تَقْيِيمِ الْمُكْتَسَبَاتِ 1 (CEM)",
             [("حَجْمُ مُتَوَازِي الْمُسْتَطِيلَاتِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">L=6 m, l=4 m, h=2,5 m &rarr; V = ____ m³ = ____ L</p>', ""),
              ("السُّرْعَةُ :", '<p class="ar" style="text-align:center;">تَقْطَعُ حَافِلَةٌ 360 km فِي 4 h. سُرْعَتُهَا = ____ km/h</p>', ""),
              ("حَوِّلْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">12,5 m³ = ____ L &nbsp;|&nbsp; 450 dm³ = ____ m³</p>', "")],
             "اِنْطَلَقَتْ سَيَّارَةٌ عَلَى السَّاعَةِ 7:30 بِسُرْعَةِ 90 كم/سا وَوَصَلَتْ عَلَى السَّاعَةِ 11:00. مَا هِيَ الْمَسَافَةُ؟",
             "Une voiture part à 7h30 à 90 km/h et arrive à 11h00. Quelle distance parcourt-elle ?",
             "60m³, 60000L | 90 km/h | 12500L, 0,45m³ | 315 km"),
            ("الْفَصْلُ الثَّالِثُ", "نَمُوذَجُ تَقْيِيمِ الْمُكْتَسَبَاتِ 2 (CEM)",
             [("أَدْخِلْ (80,45) فِي الْجَدْوَلِ، ثُمَّ فَكِّكْهُ :", f'{tbl_5ap_dec}<div class="ar-line-area" style="min-height:11mm;margin-top:2mm;">التَّفْكِيكُ :</div>', ""),
              ("احْسُبْ :", '<p dir="ltr" style="text-align:center;font-weight:800;">35 % مِنْ 1 200 = ___ &nbsp;|&nbsp; 4/5 مِنْ 250 = ___</p>', ""),
              ("مِسَاحَةُ الْمُثَلَّثِ :", '<p dir="ltr" style="text-align:center;font-weight:800;">b = 14 m, h = 9 m &rarr; A = ____ m²</p>', "")],
             "أَرْضٌ مُرَبَّعَةُ الشَّكْلِ مُحِيطُهَا 160 م. اُحْسُبْ طُولَ ضِلْعِهَا ثُمَّ مِسَاحَتَهَا، وَمَسَاحَةَ 25 % مِنْهَا.",
             "Un terrain carré a un périmètre de 160 m. Calcule son côté, son aire, et 25 % de son aire.",
             "8|0|,|4|5 ; 80+0,4+0,05 | 420, 200 | 63 m² | c=40m, A=1600m², 25%=400m²"),
        ]

    for trim, title_ar, chrono, e1_q, e1_h, e2_q, e2_h, e3_q, e3_h, pb_ar, pb_fr, ans in specs:
        body = _fiche_std(chrono, e1_q, e1_h, e2_q, e2_h, e3_q, e3_h, pb_ar, pb_fr)
        pages.append(render_rtl_page(level, trim, f"الرِّيَاضِيَّاتُ · {level}", title_ar, body, pg))
        answers.append((f"{title_ar} (ص {pg})", ans))
        pg += 1

    for trim_ar, title_ar, exs, pb_ar, pb_fr, ans in sujets:
        body = _sujet_modele(exs, pb_ar, pb_fr)
        pages.append(render_rtl_page(level, trim_ar, f"نَمَاذِجُ فُرُوضٍ وَاخْتِبَارَاتٍ · {level}", title_ar, body, pg))
        answers.append((f"{title_ar} (ص {pg})", ans))
        pg += 1

    return pages, answers, pg
