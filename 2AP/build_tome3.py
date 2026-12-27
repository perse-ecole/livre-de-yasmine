"""Générateur complet du Tome 3 (2AP) : Arabe (100% vocalisé) & Anglais (Let's Go 2) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from data_tome3 import ARABIC_STORIES, ENGLISH_STORIES  # noqa: E402
from stories_tome3_extra import STORIES_2AP_AR_EXTRA  # noqa: E402



def _ar_level_badge(word_count: int) -> tuple[str, str, str]:
    if word_count < 110:
        return "★ سَهْلٌ", "#dcfce7", "#166534"
    if word_count < 155:
        return "★★ مُتَوَسِّطٌ", "#fef3c7", "#92400e"
    return "★★★ طَوِيلٌ", "#fee2e2", "#991b1b"


def _ar_faces_avis_html() -> str:
    return """
    <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0; padding:2.5mm 4mm;">
      <div class="ex-head" style="margin-bottom:1.5mm;"><span class="ex-num">★</span><span class="ex-consigne ar" dir="rtl">رَأْيِي فِي الْقِصَّةِ : لَوِّنِ الْوَجْهَ الَّذِي يُعَبِّرُ عَنْ رَأْيِكَ!</span></div>
      <svg dir="ltr" width="200" height="52" viewBox="0 0 210 58" style="display:block; margin:1mm auto;">
        <g transform="translate(35,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <path d="M -8 10 Q 0 2 8 10" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
        <g transform="translate(105,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <line x1="-8" y1="8" x2="8" y2="8" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
        <g transform="translate(175,29)">
          <circle cx="0" cy="0" r="20" fill="#fff" stroke="#000" stroke-width="2"/>
          <circle cx="-6.5" cy="-4.5" r="2.2" fill="#000"/><circle cx="6.5" cy="-4.5" r="2.2" fill="#000"/>
          <path d="M -9 5 Q 0 14 9 5" fill="none" stroke="#000" stroke-width="2" stroke-linecap="round"/>
        </g>
      </svg>
      <div class="ar" style="direction:ltr; unicode-bidi:isolate; display:flex; justify-content:space-around; font-size:9.5pt; font-weight:700; color:#475569; width:200px; margin:0 auto;">
        <span>قَلِيلًا</span><span>جَيِّدٌ</span><span>أَعْجَبَتْنِي!</span>
      </div>
    </div>
    """


def build_extra_ar_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """صفحتان للقصّة العربيّة المشكولة (١٤ ن) + صفحة تمارين (سؤالان + تلوين الرّأي)."""
    wc = len((st["text"] + " " + st.get("text_p2", "")).split())
    lvl_lbl, lvl_bg, lvl_fg = _ar_level_badge(wc)
    badge_html = f'<span class="ar" style="background:{lvl_bg}; color:{lvl_fg}; border:1px solid {lvl_fg}33; border-radius:999px; padding:1px 8px; font-size:9pt; font-weight:800;">{lvl_lbl}</span>'

    paras = "".join(f'<p class="ar" dir="rtl" style="font-size:14pt; line-height:2.15; margin-bottom:3mm; text-align:right;">{p}</p>' for p in st["text"].split("\n\n"))
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3.5mm; direction:rtl;">
      <div class="story-banner-img" style="width:45mm; height:60mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta" style="text-align:right;">
        <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
          <h2 class="ar" dir="rtl" style="font-size:17pt; margin:0;">{st['title']}</h2>{badge_html}
        </div>
        <div style="font-size:10.5pt; color:var(--text-muted); margin-top:2mm;">مُطَالَعَةٌ مَشْكُولَةٌ · السَّنَةُ الثَّانِيَةُ ابْتِدَائِيّ</div>
      </div>
    </div>
    <div class="ar-story-box" dir="rtl" style="flex:1; padding:4.5mm 5mm;">{paras}</div>
    """
    p1 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · قِصَصُ ٢ ابْتِدَائِيّ", "مُطَالَعَةٌ (١/٣)", p1_body, start_pg)

    paras2 = "".join(f'<p class="ar" dir="rtl" style="font-size:14pt; line-height:2.15; margin-bottom:3mm; text-align:right;">{p}</p>' for p in st.get("text_p2", "").split("\n\n") if p.strip())
    img2 = st.get("img_p2", st["img"].replace(".jpg", "_p2.jpg"))
    p2_read_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" dir="rtl">{st['title']} — تَتِمَّةُ الْقِصَّةِ</h2><span>{badge_html}</span></div>
    <div style="width:100%; height:54mm; border-radius:10px; overflow:hidden; border:2px solid var(--tome-border); margin-bottom:3.5mm; text-align:center; background:#f4fbf8;">
      <img src="{img2}" alt="{html.escape(st['title'])} — تابع" style="height:100%; width:auto; max-width:100%; object-fit:contain;" />
    </div>
    <div class="ar-story-box" dir="rtl" style="flex:1; padding:4.5mm 5mm;">{paras2}</div>
    """
    p2_read = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · تَتِمَّةٌ", "مُطَالَعَةٌ (٢/٣)", p2_read_body, start_pg + 1)

    vocab_html = "".join(
        f'<div class="lex-item" style="direction:rtl; text-align:right;"><span class="ar" dir="rtl" style="font-size:11.5pt; color:var(--tome-primary); font-weight:700;">{ar}</span><br/><small>{html.escape(fr)}</small></div>'
        for ar, fr in st["vocab"]
    )
    q1_text, q1_ans = st["questions"][0]
    p3_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" dir="rtl">{st['title']} — الْفَهْمُ وَالرَّأْيُ</h2></div>
    <div class="lexicon-box" style="direction:rtl; text-align:right; margin-bottom:3mm;">
      <div class="lexicon-title ar" dir="rtl">الْمُفْرَدَاتُ الْأَسَاسِيَّةُ</div>
      <div class="lexicon-grid">{vocab_html}</div>
    </div>
    <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:3mm;">
      <div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar" dir="rtl">سُؤَالَانِ حَوْلَ الْقِصَّةِ</span></div>
      <div style="margin-bottom:3mm; direction:rtl; text-align:right;" class="ar"><b>١.</b> {q1_text}<div class="ar-line-area" style="min-height:16mm; margin-top:1mm;"></div></div>
      <div style="margin-bottom:1mm; direction:rtl; text-align:right;" class="ar"><b>٢.</b> مَاذَا أَعْجَبَكَ فِي هَذِهِ الْقِصَّةِ؟<div class="ar-line-area" style="min-height:16mm; margin-top:1mm;"></div></div>
    </div>
    {_ar_faces_avis_html()}
    """
    p3 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · التَّمَارِينُ", "تَمَارِينُ (٣/٣)", p3_body, start_pg + 2)
    ans = f"س١: {q1_ans} | س٢: إِجَابَةٌ شَخْصِيَّةٌ"
    return [p1, p2_read, p3], (f"{st['title']} (ص {start_pg+2})", ans)



def img_uri(filename: str) -> str:
    if filename.startswith("lectures/"):
        return f"../assets/illustrations_2AP/{filename}"
    return f"../assets/illustrations_2AP/tome3/{filename}"


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome3">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 2AP · Tome 3</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def build_arabic_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    wc = len((st["p1"] + " " + st["p2"]).split())
    lvl_lbl, lvl_bg, lvl_fg = _ar_level_badge(wc)
    badge_html = f'<span class="ar" style="background:{lvl_bg}; color:{lvl_fg}; border:1px solid {lvl_fg}33; border-radius:999px; padding:1px 8px; font-size:9pt; font-weight:800;">{lvl_lbl}</span>'

    p1_paras = "".join(f"<p style='font-size:14pt; line-height:2.15; margin:0 0 3mm 0;'>{html.escape(p)}</p>" for p in st["p1"].split("\n"))
    p2_paras = "".join(f"<p style='font-size:14pt; line-height:2.15; margin:0 0 3mm 0;'>{html.escape(p)}</p>" for p in st["p2"].split("\n"))

    img_block = (
        f'<div style="width:100%; height:54mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); background:#f8fcf9; margin-bottom:3mm;">'
        f'<img src="{img_uri(st["img"])}" alt="{html.escape(st["fr_title"])}" style="width:100%; height:100%; object-fit:contain; display:block;" /></div>'
        if st.get("img") else ""
    )
    p1_body = f"""
    <div class="sheet-title-row" style="direction:rtl;">
      <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
        <h2 class="sheet-title ar" style="font-size:16pt; margin:0;">{st['title']}</h2>{badge_html}
      </div>
      <span class="sheet-title-ar ar" style="font-size:12pt;">قِصَّةٌ مَشْكُولَةٌ</span>
    </div>
    {img_block}
    <div class="ar-story-box" style="flex:1;">
      <div class="ar-story-title">{st['title']} (١/٣)</div>
      {p1_paras}
    </div>
    """
    p1 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ", "مُطَالَعَةٌ (١/٣)", p1_body, start_pg)

    p2_read_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" style="font-size:16pt;">{st['title']} — تَتِمَّةُ الْقِصَّةِ</h2><span>{badge_html}</span></div>
    <div class="ar-story-box" style="flex:1;">
      <div class="ar-story-title">{st['title']} (٢/٣)</div>
      {p2_paras}
    </div>
    <div class="tip-box ar" style="text-align:right; font-size:12pt; border-left:none; border-right:4px solid var(--tome-accent); margin-top:3mm; margin-bottom:0;">
      <b>الْعِبْرَةُ مِنَ الْقِصَّةِ :</b> {st['moral']}
    </div>
    """
    p2_read = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · تَتِمَّةٌ", "مُطَالَعَةٌ (٢/٣)", p2_read_body, start_pg + 1)

    words_html = "".join(
        f'<div class="lex-item" style="direction:rtl; text-align:right;"><span class="ar" style="font-size:11.5pt; color:var(--tome-primary); font-weight:700;">{ar}</span></div>'
        for ar, _ in st["words"]
    )
    q1_text, q1_ans = st["questions"][0]
    p3_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" style="font-size:16pt;">{st['title']} — الْفَهْمُ وَالرَّأْيُ</h2></div>
    <div class="lexicon-box" style="direction:rtl; text-align:right; margin-bottom:3mm;">
      <div class="lexicon-title ar">مُفْرَدَاتُ الْقِصَّةِ</div>
      <div class="lexicon-grid">{words_html}</div>
    </div>
    <div class="ex-card" style="margin-bottom:3mm; direction:rtl; text-align:right;">
      <div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar" style="font-size:12pt;">سُؤَالَانِ حَوْلَ الْقِصَّةِ</span></div>
      <div style="margin-bottom:3mm;" class="ar"><b>١.</b> {q1_text}<div class="ar-line-area" style="min-height:16mm; margin-top:1mm;"></div></div>
      <div style="margin-bottom:1mm;" class="ar"><b>٢.</b> مَاذَا أَعْجَبَكَ فِي هَذِهِ الْقِصَّةِ؟<div class="ar-line-area" style="min-height:16mm; margin-top:1mm;"></div></div>
    </div>
    {_ar_faces_avis_html()}
    """
    p3 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · الْفَهْمُ", "تَمَارِينُ (٣/٣)", p3_body, start_pg + 2)
    ans = f"س١: {q1_ans} | س٢: إِجَابَةٌ شَخْصِيَّةٌ"
    return [p1, p2_read, p3], (f"{st['title']} (ص {start_pg+2})", ans)



def build_arabic_exercises(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """16 fiches de langue arabe 100% vocalisées (T1, T2, T3)."""
    sheets = [
        ("Trimestre 1", "الْحُرُوفُ الْمُتَشَابِهَةُ", "Lettres proches", [
            ("أَكْمِلْ بِالْحَرْفِ الْمُنَاسِبِ (ب / ت / ث) : __يْتٌ · __مْرٌ · __وْبٌ", "بَيْتٌ · تَمْرٌ · ثَوْبٌ"),
            ("أَكْمِلْ بِـ (ج / ح / خ) : __مَلٌ · __لِيبٌ · __بْزٌ", "جَمَلٌ · حَلِيبٌ · خُبْزٌ"),
        ]),
        ("Trimestre 1", "الْحَرَكَاتُ الْقَصِيرَةُ", "Voyelles courtes (َ ُ ِ)", [
            ("اضْبُطْ أَوَاخِرَ الْكَلِمَاتِ : كَتَب · قَلَم · بِنْت", "كَتَبَ · قَلَمٌ · بِنْتٍ"),
            ("صَنِّفْ حَسَبَ الْحَرَكَةِ الْأُولَى : أَسَدٌ · عُمَرُ · إِبْرِيقٌ", "فَتْحَة: أَسَدٌ | ضَمَّة: عُمَرُ | كَسْرَة: إِبْرِيقٌ"),
        ]),
        ("Trimestre 1", "الْمَدُّ بِالْأَلِفِ وَالْوَاوِ وَالْيَاءِ", "Voyelles longues", [
            ("اسْتَخْرِجْ حَرْفَ الْمَدِّ : كِتَابٌ · عُصْفُورٌ · حَلِيبٌ", "كِتَابٌ (ا) · عُصْفُورٌ (و) · حَلِيبٌ (ي)"),
            ("أَكْمِلْ بِمَدٍّ مُنَاسِبٍ : بَ__بٌ · نُ__رٌ · تِ__نٌ", "بَابٌ · نُورٌ · تِينٌ"),
        ]),
        ("Trimestre 1", "السُّكُونُ وَالْمَقَاطِعُ الصَّوْتِيَّةُ", "Le Soukoun et les syllabes", [
            ("قَطِّعْ إِلَى مَقَاطِعَ صَوْتِيَّةٍ : مَدْرَسَةٌ · بُسْتَانٌ", "مَدْ/رَ/سَ/ةٌ · بُسْ/تَا/نٌ"),
            ("ضَعِ السُّكُونَ فِي مَكَانِهِ : يَـلـعَـبُ · شَـمـسٌ", "يَلْعَبُ (لْ) · شَمْسٌ (مْ)"),
        ]),
        ("Trimestre 1", "اللَّامُ الْقَمَرِيَّةُ وَاللَّامُ الشَّمْسِيَّةُ", "Al-Qamariya & Al-Shamsiya", [
            ("صَنِّفِ الْكَلِمَاتِ : الْقَمَرُ · الشَّمْسُ · الْكِتَابُ · النَّجْمُ", "قَمَرِيَّة: الْقَمَرُ، الْكِتَابُ | شَمْسِيَّة: الشَّمْسُ، النَّجْمُ"),
            ("أَدْخِلْ (الْـ) عَلَى : سَمَاءٌ · بَيْتٌ", "السَّمَاءُ · الْبَيْتُ"),
        ]),
        ("Trimestre 2", "التَّنْوِينُ (فَتْحٌ، ضَمٌّ، كَسْرٌ)", "Le Tanwin", [
            ("نَوِّنِ الْكَلِمَاتِ بِالْفَتْحِ وَالضَّمِّ : قَلَمٌ -> قَلَمًا", "قَلَمًا / قَلَمٌ · كِتَابًا / كِتَابٌ"),
            ("اخْتَرِ الْكِتَابَةَ الصَّحِيحَةَ : مَدْرَسَةً أَمْ مَدْرَسَتًا؟", "مَدْرَسَةً"),
        ]),
        ("Trimestre 2", "الشَّدَّةُ", "La Shadda (consonne doublée)", [
            ("فُكَّ التَّضْعِيفَ كَالْمِثَالِ (مُعَلِّمٌ = لْ + لِ) : سُلَّمٌ · رُمَّانٌ", "لْ+لَ · مْ+مَا"),
            ("ضَعِ الشَّدَّةَ عَلَى الْحَرْفِ الْمُنَاسِبِ : تُفَاحٌ · قِطَةٌ", "تُفَّاحٌ (فّ) · قِطَّةٌ (طّ)"),
        ]),
        ("Trimestre 2", "التَّاءُ الْمَرْبُوطَةُ وَالتَّاءُ الْمَفْتُوحَةُ", "Ta marbouta & maftouha", [
            ("أَكْمِلْ بِـ (ة / ت) : حَدِيقَ__ · بَنَا__ · زَهْرَ__ · بَيْ__", "حَدِيقَةٌ · بَنَاتٌ · زَهْرَةٌ · بَيْتٌ"),
            ("لِمَاذَا كُتِبَتْ تَاءً مَفْتُوحَةً فِي (بَيْتٌ)؟", "لِأَنَّهُ اسْمٌ ثُلَاثِيٌّ سَاكِنُ الْوَسَطِ."),
        ]),
        ("Trimestre 2", "الْمُفْرَدُ وَالْمُثَنَّى وَالْجَمْعُ", "Singulier, duel et pluriel", [
            ("حَوِّلْ إِلَى الْمُثَنَّى : كِتَابٌ -> __ · زَهْرَةٌ -> __", "كِتَابَانِ · زَهْرَتَانِ"),
            ("حَوِّلْ إِلَى الْجَمْعِ : مُعَلِّمٌ -> __ · تِلْمِيذٌ -> __", "مُعَلِّمُونَ · تَلَامِيذُ"),
        ]),
        ("Trimestre 2", "ضَمَائِرُ الْمُتَكَلِّمِ وَالْمُخَاطَبِ", "Les pronoms (أنا، نحن، أنت)", [
            ("أَكْمِلْ بِـ (أَنَا / نَحْنُ) : __ أَقْرَأُ الْقِصَّةَ · __ نُحِبُّ الْمَدْرَسَةَ", "أَنَا · نَحْنُ"),
            ("أَكْمِلْ بِـ (أَنْتَ / أَنْتِ) : __ تِلْمِيذٌ مُجْتَهِدٌ · __ تِلْمِيذَةٌ ذَكِيَّةٌ", "أَنْتَ · أَنْتِ"),
        ]),
        ("Trimestre 3", "الْجُمْلَةُ الِاسْمِيَّةُ وَالْجُمْلَةُ الْفِعْلِيَّةُ", "Phrase nominale & verbale", [
            ("حَدِّدْ نَوْعَ الْجُمْلَةِ : السَّمَاءُ صَافِيَةٌ · يَقْرَأُ سَامِي الدَّرْسَ", "اسْمِيَّةٌ · فِعْلِيَّةٌ"),
            ("حَوِّلْ إِلَى جُمْلَةٍ فِعْلِيَّةٍ : يَاسْمِينُ تَرْسُمُ زَهْرَةً -> __", "تَرْسُمُ يَاسْمِينُ زَهْرَةً."),
        ]),
        ("Trimestre 3", "أَسْمَاءُ الْإِشَارَةِ", "Les démonstratifs (هذا، هذه، هؤلاء)", [
            ("أَكْمِلْ بِـ (هَذَا / هَذِهِ / هَؤُلَاءِ) : __ قَلَمٌ · __ حَدِيقَةٌ · __ تَلَامِيذُ", "هَذَا · هَذِهِ · هَؤُلَاءِ"),
            ("كَوِّنْ جُمْلَةً تَبْدَأُ بِـ « هَذِهِ »", "مِثَالٌ: هَذِهِ مَدْرَسَتِي الْجَمِيلَةُ."),
        ]),
        ("Trimestre 3", "حُرُوفُ الْجَرِّ", "Les prépositions (في، على، إلى، من)", [
            ("أَكْمِلْ بِحَرْفِ جَرٍّ مُنَاسِبٍ : ذَهَبَتْ يَاسْمِينُ __ الْمَكْتَبَةِ · الْكِتَابُ __ الطَّاوِلَةِ", "إِلَى · عَلَى"),
            ("ضَعْ « فِي » فِي جُمْلَةٍ مُفِيدَةٍ", "مِثَالٌ: التِّلْمِيذُ فِي الْقِسْمِ."),
        ]),
        ("Trimestre 3", "أَدَوَاتُ الِاسْتِفْهَامِ", "Les mots interrogatifs (من، أين، متى، هل)", [
            ("اخْتَرْ أَدَاةَ الِاسْتِفْهَامِ : __ تَسْكُنُ؟ · __ كَتَبَ الدَّرْسَ؟", "أَيْنَ · مَنْ"),
            ("أَجِبْ عَنِ السُّؤَالِ : هَلْ تُحِبُّ الْمُطَالَعَةَ؟", "نَعَمْ، أُحِبُّ الْمُطَالَعَةَ."),
        ]),
        ("Trimestre 3", "تَرْتِيبُ الْكَلِمَاتِ وَالْجُمَلِ", "Remettre en ordre", [
            ("رَتِّبْ لِتَكْوِينِ جُمْلَةٍ : الْبُسْتَانَ · سَقَى · الْجَدُّ · صَبَاحًا", "سَقَى الْجَدُّ الْبُسْتَانَ صَبَاحًا."),
            ("رَتِّبْ : نَظِيفَةً · عَلَى · نُحَافِظُ · مَدْرَسَتِنَا", "نُحَافِظُ عَلَى مَدْرَسَتِنَا نَظِيفَةً."),
        ]),
        ("Trimestre 3", "التَّعْبِيرُ الْكِتَابِيُّ", "Production écrite en arabe", [
            ("صِفْ عُطْلَتَكَ مَعَ الْعَائِلَةِ فِي ٣ جُمَلٍ مُفِيدَةٍ", "تَعْبِيرٌ حُرٌّ."),
            ("أَكْمِلْ : فِي الصَّبَاحِ أَسْتَيْقِظُ __، ثُمَّ __، وَأَذْهَبُ إِلَى __", "مُبَكِّرًا · أَتَنَاوَلُ فُطُورِي · الْمَدْرَسَةِ"),
        ]),
    ]
    pages = []
    answers = []
    for idx, (trim, ar_t, fr_t, exs) in enumerate(sheets):
        pg = start_pg + idx
        cards = ""
        ans_p = []
        for e_i, (q, a) in enumerate(exs, 1):
            cards += f"""
            <div class="ex-card">
              <div class="ex-head" style="justify-content:space-between;"><span class="ex-num">{e_i}</span><span class="ar" style="font-size:12pt; font-weight:700; direction:rtl; text-align:right; flex:1;">{html.escape(q)}</span></div>
              <div class="work-area" style="min-height:22mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
            </div>
            """
            ans_p.append(f"ت{e_i}: {a}")
        trim_ar = {"Trimestre 1": "الْفَصْلُ ١", "Trimestre 2": "الْفَصْلُ ٢", "Trimestre 3": "الْفَصْلُ ٣"}[trim]
        body = f"""
        <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar">بِطَاقَةُ اللُّغَةِ {idx+1} — {ar_t}</h2></div>
        {cards}
        """
        pages.append(make_page("تَمَارِينُ اللُّغَةِ الْعَرَبِيَّةِ", trim_ar, body, pg))
        answers.append((f"بِطَاقَةُ اللُّغَةِ {idx+1} (ص {pg})", " | ".join(ans_p)))
    return pages, answers


def build_english_story_page(st: dict, pg: int) -> tuple[str, tuple[str, str]]:
    paras = "".join(f"<p style='margin:0 0 2.2mm 0;'>{html.escape(p)}</p>" for p in st["text"].split("\n"))
    lex = "".join(
        f'<div class="lex-item"><b>{html.escape(en)}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{html.escape(fr)}</i></div>'
        for en, ar, fr in st["lex"]
    )
    qs = "".join(
        f'<div style="margin-bottom:2mm;"><b>{i}.</b> {html.escape(q)} <div style="border-bottom:1.2px dotted #7bb8a5; height:5mm;"></div></div>'
        for i, (q, _) in enumerate(st["qs"], 1)
    )
    img_block = (
        f'<div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); background:#f8fcf9; margin-bottom:2.5mm;">'
        f'<img src="{img_uri(st["img"])}" alt="{html.escape(st["title"])}" style="width:100%; height:100%; object-fit:contain; display:block;" /></div>'
        if st.get("img") else ""
    )
    body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])}</h2><span class="sheet-title-ar ar">قِصَّةٌ بِالْإِنْجِلِيزِيَّةِ</span></div>
    {img_block}
    <div class="en-story-box">{paras}</div>
    <div class="lexicon-box">
      <div class="lexicon-title">Vocabulary Box (English · العربية · Français)</div>
      <div class="lexicon-grid">{lex}</div>
    </div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Reading Comprehension</span></div>
      <div style="font-size:9.4pt;">{qs}</div>
    </div>
    """
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(st["qs"], 1))
    return make_page("MY ENGLISH LIBRARY · LET'S GO 2", "English Reading", body, pg), (f"English: {st['title']} (p.{pg})", ans)


def build_english_workshop(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """16 fiches English Workshop niveau Let's Go 2 (T1, T2, T3)."""
    sheets = [
        ("Trimestre 1", "Greetings & Feelings", "Hello! How are you? I'm great / happy / tired / hungry.", [("Complete: A: Hello, Yasmine! How ___ you? B: I ___ fine, thank you!", "are · am"), ("Match feelings: happy · sleepy · thirsty · excited", "joyeux · endormi · assoiffé · enthousiaste")]),
        ("Trimestre 1", "This / That & These / Those", "Use this/these for near objects, that/those for far objects.", [("Choose: (This / These) is my ruler. (That / Those) are blue kites.", "This · Those"), ("Complete: ___ is a pencil (near). ___ are books (far).", "This · Those")]),
        ("Trimestre 1", "Singular and Plural Nouns", "Regular: +s or +es (box -> boxes). Irregular: child -> children, foot -> feet.", [("Write the plural: cat · book · box · bus · child · foot", "cats · books · boxes · buses · children · feet"), ("Circle the irregular plural: books · children · pens", "children")]),
        ("Trimestre 1", "School Supplies & Classroom", "Pen, pencil case, eraser, ruler, desk, whiteboard, scissors.", [("Unscramble: l-r-u-e-r · k-d-e-s · p-n-e", "ruler · desk · pen"), ("Write 2 classroom commands (e.g., Open your book!)", "Open your book! / Listen carefully!")]),
        ("Trimestre 1", "Colors & Numbers (1 to 100)", "Count by tens: ten, twenty, thirty, forty, fifty, ..., one hundred.", [("Write in words: 15 · 20 · 45 · 100", "fifteen · twenty · forty-five · one hundred"), ("What color is the Algerian flag?", "Green, white, and red.")]),
        ("Trimestre 2", "Occupations (Jobs)", "He is a doctor. She is a teacher. Who is he? He's a pilot.", [("Complete with a or an: ___ baker · ___ engineer · ___ pilot · ___ artist", "a · an · a · an"), ("Answer: Who helps sick people in a hospital?", "A doctor / a nurse.")]),
        ("Trimestre 2", "Family & Rooms of the House", "Mother, father, sister, brother, living room, kitchen, bedroom.", [("Where do we cook food? Where do we sleep?", "In the kitchen. / In the bedroom."), ("Write 2 sentences about your family.", "free answer")]),
        ("Trimestre 2", "Prepositions of Place", "In, on, under, next to, behind, in front of.", [("Complete: The cat is ___ the chair. The books are ___ the bag.", "on/under · in"), ("Translate into French: next to · behind", "à côté de · derrière")]),
        ("Trimestre 2", "Can and Can't (Abilities)", "I can swim. Can a bird fly? Yes, it can. Can a fish walk? No, it can't.", [("Answer: Can you ride a bicycle? Can an elephant jump?", "Yes, I can. / No, it can't."), ("Write 2 things you can do well.", "free answer")]),
        ("Trimestre 2", "Animals & Habitats", "Lion, giraffe, monkey, camel, dolphin, eagle.", [("Match animal and habitat: camel · dolphin · monkey", "desert · sea · jungle"), ("Describe a giraffe in one sentence.", "A giraffe is tall and eats leaves.")]),
        ("Trimestre 3", "Healthy Food & Drinks", "Bread, honey, dates, milk, apples, oranges, mint tea, water.", [("Use There is / There are: ___ a banana. ___ five dates.", "There is · There are"), ("Circle healthy foods: apple · water · too much candy · dates", "apple · water · dates")]),
        ("Trimestre 3", "Telling the Time", "What time is it? It's seven o'clock. It's half past three (3:30).", [("Write the time: 8:00 -> It's ___ · 4:30 -> It's ___", "eight o'clock · half past four"), ("What time do you go to school?", "At quarter to eight / 8:00.")]),
        ("Trimestre 3", "Daily Routines (Present Simple)", "I wake up, wash my face, pray, eat breakfast, go to school.", [("Put in order: go to school · wake up · eat breakfast", "wake up -> eat breakfast -> go to school"), ("Complete with -s: Yasmine (read) ___ a book every evening.", "reads")]),
        ("Trimestre 3", "Weather & Seasons", "Sunny, rainy, windy, cloudy, snowy. Spring, summer, autumn, winter.", [("Match season & weather: Summer -> ___ · Winter -> ___", "hot and sunny · cold and snowy"), ("What do you wear when it's cold?", "A coat, a hat, and a scarf.")]),
        ("Trimestre 3", "Clothes & Shopping", "Shirt, dress, coat, shoes, socks, hat. How much is it?", [("Complete: How ___ is this notebook? It's 50 dinars.", "much"), ("Write the plural: one shoe -> two ___ · one dress -> two ___", "shoes · dresses")]),
        ("Trimestre 3", "Writing Mini-Paragraphs", "Introduce yourself in 4 sentences: name, age, country, favorite hobby.", [("Complete: My name is ___. I am ___ years old. I live in ___.", "Yasmine · 7 · Algeria"), ("Write 2 sentences about your favorite season.", "free answer")]),
    ]
    pages = []
    answers = []
    for idx, (trim, title, tip, exs) in enumerate(sheets):
        pg = start_pg + idx
        cards = ""
        ans_p = []
        for e_i, (q, a) in enumerate(exs, 1):
            cards += f"""
            <div class="ex-card">
              <div class="ex-head"><span class="ex-num">{e_i}</span><span class="ex-consigne">{html.escape(q)}</span></div>
              <div class="work-area" style="min-height:22mm;">Answer:</div>
            </div>
            """
            ans_p.append(f"Ex.{e_i}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">English Workshop {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">تَدْرِيبَاتُ الْإِنْجِلِيزِيَّةِ</span></div>
        <div class="tip-box"><b>Let's Go 2 Rule:</b> {html.escape(tip)}</div>
        {cards}
        """
        pages.append(make_page("ENGLISH WORKSHOP · LET'S GO 2", trim, body, pg))
        answers.append((f"English Sheet {idx+1} (p.{pg})", " | ".join(ans_p)))
    return pages, answers


def build_writing_pages(start_pg: int) -> list[str]:
    ar_models = [
        ("الْخَطُّ وَالْإِمْلَاءُ (١) — الْفَصْلُ ١", "تَقْرَأُ يَاسْمِينُ كِتَابًا مُفِيدًا فِي الْمَكْتَبَةِ.", "مَدْرَسَتِي جَمِيلَةٌ وَنَظِيفَةٌ."),
        ("الْخَطُّ وَالْإِمْلَاءُ (٢) — الْفَصْلُ ٢", "سَقَى الْجَدُّ أَشْجَارَ الْبُسْتَانِ صَبَاحًا.", "التَّعَاوُنُ يَجْعَلُ الْعَمَلَ سَهْلًا."),
        ("الْخَطُّ وَالْإِمْلَاءُ (٣) — الْفَصْلُ ٣", "نُحَافِظُ عَلَى الْمَاءِ فَهُوَ نِعْمَةٌ عَظِيمَةٌ.", "الصِّدْقُ وَالْأَمَانَةُ مِنْ أَخْلَاقِ الْمُسْلِمِ."),
        ("الْخَطُّ وَالْإِمْلَاءُ (٤) — إِمْلَاءٌ شَامِلٌ", "بِلَادِي الْجَزَائِرُ جَمِيلَةٌ وَعَزِيزَةٌ عَلَى قَلْبِي.", "أُحِبُّ الْعِلْمَ وَأَحْتَرِمُ وَالِدَيَّ وَمُعَلِّمَتِي."),
    ]
    en_models = [
        ("English Dialogue & Writing (1) — At School", "A: Hello! What is this?  B: It is my new blue backpack!", "Open your book and write neatly."),
        ("English Dialogue & Writing (2) — Animals", "A: Can a monkey climb trees?  B: Yes, it can!", "The giraffe eats green leaves."),
        ("English Dialogue & Writing (3) — Time & Routines", "A: What time do you wake up?  B: At seven o'clock!", "I eat a healthy breakfast every morning."),
        ("English Dialogue & Writing (4) — Seasons", "A: What is your favorite season?  B: I love spring!", "Spring in Algeria is sunny and mild."),
    ]
    pages = []
    for i, (title, m1, m2) in enumerate(ar_models):
        pg = start_pg + i
        lines1 = "".join('<div class="trace-row" style="height:10mm;"></div>' for _ in range(4))
        lines2 = "".join('<div class="trace-row" style="height:10mm;"></div>' for _ in range(4))
        body = f"""
        <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar">{title}</h2></div>
        <div class="ex-card" style="direction:rtl; text-align:right;">
          <div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne ar" style="font-size:12pt;">أَنْقُلُ بِخَطٍّ جَمِيلٍ : {m1}</span></div>
          {lines1}
        </div>
        <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">٢</span><span class="ex-consigne ar" style="font-size:12pt;">إِمْلَاءٌ مُحَضَّرٌ (يُمْلِيهِ الْوَالِدَانِ) : {m2}</span></div>
          {lines2}
        </div>
        """
        pages.append(make_page("كُرَّاسُ الْخَطِّ وَالْإِمْلَاءِ", "إِمْلَاءٌ", body, pg))

    for i, (title, d1, d2) in enumerate(en_models):
        pg = start_pg + 4 + i
        lines1 = "".join('<div class="trace-row" style="height:10mm;"></div>' for _ in range(4))
        lines2 = "".join('<div class="trace-row" style="height:10mm;"></div>' for _ in range(4))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{title}</h2><span class="sheet-title-ar ar">تَدْرِيبٌ عَلَى الْكِتَابَةِ</span></div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Read & Copy the Dialogue: {html.escape(d1)}</span></div>
          {lines1}
        </div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Dictation Practice: {html.escape(d2)}</span></div>
          {lines2}
        </div>
        """
        pages.append(make_page("ENGLISH HANDWRITING & DIALOGUES", "Let's Go 2", body, pg))
    return pages


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    pages = []
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(
            f'<div class="ans-card"><strong>{html.escape(lbl)}</strong><br/>{html.escape(val)}</div>'
            for lbl, val in chunk
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2><span class="sheet-title-ar ar">دَفْتَرُ التَّصْحِيحِ</span></div>
        <div class="tip-box">Corrigés complets des bibliothèques et exercices d'arabe et d'anglais.</div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · TOME 3", "Corrigés", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = f"""
    <section class="page cover-page tome3">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 3 · 2AP · ARABE & ANGLAIS</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mes Bibliothèques Arabe et Anglaise</h2>
        <div class="cover-badges">
          <span class="badge">Arabe 100 % vocalisé</span>
          <span class="badge">Anglais : Let's Go 2</span>
          <span class="badge badge-accent">Lecture &amp; Exercices</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome3.jpg')}" alt="Yasmine apprenant l'arabe et l'anglais" />
        </div>
        <p class="cover-desc">Lectures en arabe, découvertes en anglais et jolis exercices d'écriture pour grandir en deux langues.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>2e Année Primaire (2AP) · Algérie</span>
        <span>Format A4 · Édition Illustrée</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    ar_open = f"""
    <section class="page section-page tome3">
      <div class="page-header">
        <span class="page-kicker">OUVERTURE · BIBLIOTHÈQUE ARABE</span>
        <span class="page-trimestre-pill">اللُّغَةُ الْعَرَبِيَّةُ</span>
      </div>
      <div class="section-hero">
        <span class="section-tag">Bibliothèque Arabe</span>
        <h2 class="section-title">Lire et comprendre avec plaisir</h2>
        <div class="section-ar ar">مَكْتَبَتِي الْعَرَبِيَّةُ الْمَشْكُولَةُ</div>
        <div class="section-img-box"><img src="{img_uri('ar_ouverture.jpg')}" alt="Yasmine étudiant l'arabe" /></div>
        <div class="section-objectives">
          <h4>Au programme de la partie Arabe :</h4>
          <ul>
            <li>28 histoires 100 % vocalisées (تشكيل كامل) avec morale et lexique</li>
            <li>16 fiches d'exercices progressifs (T1, T2, T3)</li>
            <li>Atelier d'écriture et dictées préparées</li>
          </ul>
        </div>
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg}</span></div>
    </section>
    """
    pages.append(ar_open)
    pg_ar_lib = pg + 1
    pg += 1

    for st in ARABIC_STORIES:
        s_pages, s_ans = build_arabic_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(s_ans)
        pg += len(s_pages)

    for st in STORIES_2AP_AR_EXTRA:
        s_pages, s_ans = build_extra_ar_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(s_ans)
        pg += len(s_pages)

    pg_ar_ex = pg
    ar_ex_pages, ar_ex_ans = build_arabic_exercises(pg)
    pages.extend(ar_ex_pages)
    all_answers.extend(ar_ex_ans)
    pg += len(ar_ex_pages)

    pg_en_open = pg
    en_open = f"""
    <section class="page section-page tome3">
      <div class="page-header">
        <span class="page-kicker">OUVERTURE · MY ENGLISH LIBRARY</span>
        <span class="page-trimestre-pill">Let's Go 2</span>
      </div>
      <div class="section-hero">
        <span class="section-tag">English Section</span>
        <h2 class="section-title">My English Library & Workshop</h2>
        <div class="section-ar ar">مَكْتَبَتِي الْإِنْجِلِيزِيَّةُ</div>
        <div class="section-img-box"><img src="{img_uri('en_ouverture.jpg')}" alt="Yasmine learning English" /></div>
        <div class="section-objectives">
          <h4>In this English part (Let's Go 2):</h4>
          <ul>
            <li>8 fun stories with trilingual vocabulary boxes</li>
            <li>16 progressive worksheets covering Terms 1, 2, and 3</li>
            <li>Handwriting and mini-paragraph practice</li>
          </ul>
        </div>
      </div>
      <div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg_en_open}</span></div>
    </section>
    """
    pages.append(en_open)
    pg += 1

    pg_en_lib = pg
    for st in ENGLISH_STORIES:
        e_page, e_ans = build_english_story_page(st, pg)
        pages.append(e_page)
        all_answers.append(e_ans)
        pg += 1

    pg_en_ex = pg
    en_ex_pages, en_ex_ans = build_english_workshop(pg)
    pages.extend(en_ex_pages)
    all_answers.extend(en_ex_ans)
    pg += len(en_ex_pages)

    pg_write = pg
    write_pages = build_writing_pages(pg)
    pages.extend(write_pages)
    pg += len(write_pages)

    from banque_sujets import build_arabe_anglais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_arabe_anglais_devoirs("2AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from ajouts_2ap import build_2ap_arabe_anglais_ajouts
    pg_aj = pg
    aj_pages, aj_ans, pg = build_2ap_arabe_anglais_ajouts(pg)
    pages.extend(aj_pages)
    all_answers.extend(aj_ans)

    from langues_lot2 import build_dictees_ar_en, upgrade_writing_rulings
    pg_lot2 = pg
    d3_pages, d3_ans, pg = build_dictees_ar_en("2AP", pg)
    pages.extend(d3_pages)
    all_answers.extend(d3_ans)

    pg_ans = pg
    ans_pages = build_answers_pages(pg, all_answers)
    pages.extend(ans_pages)
    pg += len(ans_pages)

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 3 (2AP)</h2>
    <p class="toc-intro">Toute ton année d'Arabe (100 % vocalisé) et d'Anglais (niveau Let's Go 2), du 1er au 3e trimestre.</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Partie 1 · Langue Arabe (اللُّغَةُ الْعَرَبِيَّةُ)</span><span>p. 3</span></div>
      <div class="toc-row"><span>Bibliothèque arabe : 28 récits 100 % vocalisés + lexique</span><span class="toc-pg">p. {pg_ar_lib}</span></div>
      <div class="toc-row"><span>Exercices de langue arabe (16 fiches T1–T3)</span><span class="toc-pg">p. {pg_ar_ex}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Partie 2 · English (Let's Go 2)</span><span>p. {pg_en_lib}</span></div>
      <div class="toc-row"><span>My English Library : 8 fun stories + vocabulary</span><span class="toc-pg">p. {pg_en_lib}</span></div>
      <div class="toc-row"><span>English Workshop : Let's Go 2 (16 worksheets T1–T3)</span><span class="toc-pg">p. {pg_en_ex}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Écriture bilingue & Corrigés</span><span>p. {pg_write}</span></div>
      <div class="toc-row"><span>Cahier d'écriture & dictée (Arabe et Anglais)</span><span class="toc-pg">p. {pg_write}</span></div>
      <div class="toc-row"><span>6 Devoirs Arabe + 3 Tests Anglais (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>Dictées progressives (AR/EN) &amp; Quiz Langues</span><span class="toc-pg">p. {pg_aj}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "2AP · Tome 3", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 3 (2AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
""")
    out_dir = ROOT / "2AP"
    html_out = out_dir / "tome3_2ap.html"
    pdf_out = out_dir / "Tome3_2AP_Arabe_et_Anglais.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
