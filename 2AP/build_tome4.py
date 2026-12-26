"""مُوَلِّدُ الْجُزْءِ الرَّابِعِ الْمُوسَّعِ (٢ ابْتِدَائِيّ): إِسْلَامِي وَتَارِيخُهُ (~64 صَفْحَةً بِالْعَرَبِيَّةِ الْمَشْكُولَةِ)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from quran_fetch import fetch_surah  # noqa: E402
from data_tome4 import PRACTICE_LESSONS, SOURATES, STORIES_AR  # noqa: E402

SOURATE_NUMS_2AP = [1, 112, 113, 114, 110, 111, 108, 109, 107, 106, 105, 103, 102, 101]


def img_uri(filename: str) -> str:
    return f"../assets/illustrations_2AP/tome4/{filename}"


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome4 ar" style="direction:rtl; text-align:right;">
      <div class="page-header">
        <span class="page-kicker" style="letter-spacing:0;">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>سِلْسِلَةُ يَاسْمِينَ التَّعْلِيمِيَّةُ · السَّنَةُ الثَّانِيَةُ ابْتِدَائِيّ · الْجَزَائِرُ</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


def build_sourate_page(s: dict, surah_num: int, pg: int) -> str:
    verses_html = fetch_surah(surah_num)["html"]
    body = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title ar">{s['ar']}</h2>
      <span class="sheet-title-ar ar">الْقُرْآنُ الْكَرِيمُ</span>
    </div>
    <div class="quran-card">
      <div class="quran-ar">{verses_html}</div>
      <div class="quran-fr ar" style="font-size:12pt; line-height:1.9;"><b>مَعْنَى السُّورَةِ :</b> {html.escape(s['meaning'])}</div>
    </div>
    <div class="tip-box ar" style="border-left:none; border-right:4px solid var(--tome-accent); font-size:11.5pt; line-height:1.85;">
      <b>مَاذَا أَتَعَلَّمُ؟</b> {html.escape(s['lesson'])}
    </div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">★</span><span class="ex-consigne ar" style="font-size:11.5pt;">مُتَابَعَةُ الْحِفْظِ وَالتِّلَاوَةِ</span></div>
      <div style="font-size:11pt; display:flex; justify-content:space-between; padding:1mm 2mm;">
        <span>☐ اسْتَمَعْتُ إِلَى السُّورَةِ</span>
        <span>☐ قَرَأْتُهَا بِتَجْوِيدٍ</span>
        <span>☐ حَفِظْتُهَا عَنْ ظَهْرِ قَلْبٍ!</span>
      </div>
    </div>
    """
    return make_page("دَفْتَرُ الْقُرْآنِ الْكَرِيمِ", "الْقُرْآنُ الْكَرِيمُ", body, pg)


def build_quran_exercises(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    exs = [
        ("تَمَارِينُ سُورَتَيِ الْفَاتِحَةِ وَالْإِخْلَاصِ", [
            ("أَكْمِلِ الْآيَاتِ الْكَرِيمَةَ : الْحَمْدُ لِلَّهِ رَبِّ ___ · قُلْ هُوَ اللَّهُ ___", "الْعَالَمِينَ · أَحَدٌ"),
            ("مَا مَعْنَى اسْمِ اللَّهِ «الصَّمَدُ» فِي سُورَةِ الْإِخْلَاصِ؟", "الَّذِي تَحْتَاجُ إِلَيْهِ جَمِيعُ الْمَخْلُوقَاتِ."),
        ]),
        ("تَمَارِينُ الْمُعَوِّذَتَيْنِ (الْفَلَقِ وَالنَّاسِ)", [
            ("مَتَى نَقْرَأُ سُورَتَيِ الْفَلَقِ وَالنَّاسِ؟", "فِي الصَّبَاحِ وَالْمَسَاءِ وَقَبْلَ النَّوْمِ."),
            ("أَكْمِلْ : قُلْ أَعُوذُ بِرَبِّ ___ · قُلْ أَعُوذُ بِرَبِّ ___", "الْفَلَقِ · النَّاسِ"),
        ]),
        ("تَمَارِينُ سُورَتَيِ النَّصْرِ وَالْمَسَدِ", [
            ("مَاذَا نَفْعَلُ عِنْدَمَا يَنْصُرُنَا اللَّهُ وَيُنْعِمُ عَلَيْنَا (سُورَةُ النَّصْرِ)؟", "نُسَبِّحُ بِحَمْدِهِ وَنَسْتَغْفِرُهُ."),
            ("مَا الدَّرْسُ الَّذِي نَتَعَلَّمُهُ مِنْ سُورَةِ الْمَسَدِ؟", "الْإِيمَانُ وَالْأَخْلَاقُ أَهَمُّ مِنَ الْمَالِ وَلَا نُؤْذِي أَحَدًا."),
        ]),
        ("تَمَارِينُ سُورَتَيِ الْكَوْثَرِ وَالْكَافِرُونَ", [
            ("أَكْمِلْ : إِنَّا أَعْطَيْنَاكَ ___ · فَصَلِّ لِرَبِّكَ ___", "الْكَوْثَرَ · وَانْحَرْ"),
            ("مَاذَا تُعَلِّمُنَا سُورَةُ الْكَافِرُونَ؟", "الِاعْتِزَازَ بِالْإِسْلَامِ وَعِبَادَةَ اللَّهِ وَحْدَهُ."),
        ]),
        ("تَمَارِينُ سُورَتَيِ الْمَاعُونِ وَقُرَيْشٍ", [
            ("مَنِ الَّذِينَ نُسَاعِدُهُمْ كَمَا فِي سُورَةِ الْمَاعُونِ؟", "الْيَتِيمُ وَالْمِسْكِينُ وَالْجِيرَانُ."),
            ("اذْكُرْ نِعْمَتَيْنِ فِي سُورَةِ قُرَيْشٍ نَشْكُرُ اللَّهَ عَلَيْهِمَا.", "نِعْمَةُ الطَّعَامِ وَنِعْمَةُ الْأَمْنِ."),
        ]),
        ("تَمَارِينُ سُورَتَيِ الْفِيلِ وَالْعَصْرِ", [
            ("مَاذَا أَرْسَلَ اللَّهُ لِيَحْمِيَ الْكَعْبَةَ فِي سُورَةِ الْفِيلِ؟", "طَيْرًا أَبَابِيلَ تَرْمِيهِمْ بِحِجَارَةٍ مِنْ سِجِّيلٍ."),
            ("اذْكُرْ أَرْبَعَ صِفَاتٍ لِلنَّاجِحِينَ فِي سُورَةِ الْعَصْرِ.", "الْإِيمَانُ، الْعَمَلُ الصَّالِحُ، التَّوَاصِي بِالْحَقِّ، الصَّبْرُ."),
        ]),
        ("تَمَارِينُ سُورَتَيِ التَّكَاثُرِ وَالْقَارِعَةِ", [
            ("مَا النِّعَمُ الَّتِي نَشْكُرُ اللَّهَ عَلَيْهَا وَلَا نُسْرِفُ فِيهَا؟", "الْمَاءُ وَالطَّعَامُ وَالصِّحَّةُ وَالْوَقْتُ."),
            ("كَيْفَ نُثَقِّلُ مِيزَانَ حَسَنَاتِنَا كَمَا فِي سُورَةِ الْقَارِعَةِ؟", "بِالصَّلَاةِ وَالصَّدَقَةِ وَبِرِّ الْوَالِدَيْنِ."),
        ]),
    ]
    pages = []
    answers = []
    for idx, (ar_t, qs) in enumerate(exs):
        pg = start_pg + idx
        cards = ""
        ans_p = []
        for i, (q, a) in enumerate(qs, 1):
            cards += f"""
            <div class="ex-card">
              <div class="ex-head"><span class="ex-num">{i}</span><span class="ex-consigne ar" style="font-size:11.5pt;">{html.escape(q)}</span></div>
              <div class="work-area" style="min-height:26mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
            </div>
            """
            ans_p.append(f"ت{i}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title ar">{html.escape(ar_t)}</h2></div>
        <div class="tip-box ar" style="border-left:none; border-right:4px solid var(--tome-accent);">رَاجِعِ السُّوَرَ السَّابِقَةَ جَيِّدًا قَبْلَ الْإِجَابَةِ.</div>
        {cards}
        """
        pages.append(make_page("تَمَارِينُ الْقُرْآنِ الْكَرِيمِ", "تَدْرِيبَاتٌ", body, pg))
        answers.append((f"{ar_t} (ص {pg})", " | ".join(ans_p)))
    return pages, answers


def build_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """كل قصة في صفحتين كاملتين باللغة العربية المشكولة."""
    p1_paras = "".join(f"<p style='margin:0 0 3mm 0;'>{html.escape(p)}</p>" for p in st["p1"].split("\n"))
    p2_paras = "".join(f"<p style='margin:0 0 2.5mm 0;'>{html.escape(p)}</p>" for p in st["p2"].split("\n"))

    p1_body = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title ar">{st['title']}</h2>
      <span class="sheet-title-ar ar">قِصَصٌ وَعِبَرٌ (١/٢)</span>
    </div>
    <div class="ar-story-box" style="flex:1; font-size:15pt; line-height:2.15; border-right-color:var(--tome-primary); border-color:var(--tome-border);">
      {p1_paras}
    </div>
    """
    p1 = make_page("السِّيرَةُ وَقَصَصُ الْأَنْبِيَاءِ وَالْعُلَمَاءِ", "قِصَصٌ وَعِبَرٌ (١/٢)", p1_body, start_pg)

    qs_html = "".join(
        f'<div style="margin-bottom:2.2mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>'
        for i, (q, _) in enumerate(st["qs"], 1)
    )
    p2_body = f"""
    <div class="sheet-title-row">
      <h2 class="sheet-title ar">{st['title']} — التَّتِمَّةُ وَالْفَهْمُ</h2>
      <span class="sheet-title-ar ar">قِصَصٌ وَعِبَرٌ (٢/٢)</span>
    </div>
    <div class="ar-story-box" style="margin-bottom:3mm; font-size:13.5pt; line-height:1.95; border-right-color:var(--tome-primary); border-color:var(--tome-border);">
      {p2_paras}
    </div>
    <div class="tip-box ar" style="border-left:none; border-right:4px solid var(--tome-accent); font-size:11.5pt;">
      <b>الْعِبْرَةُ مِنَ الْقِصَّةِ :</b> {html.escape(st['moral'])}
    </div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar" style="font-size:11.5pt;">أَسْئِلَةُ الْفَهْمِ</span></div>
      <div style="font-size:11pt;">{qs_html}</div>
    </div>
    """
    p2 = make_page("السِّيرَةُ وَقَصَصُ الْأَنْبِيَاءِ وَالْعُلَمَاءِ", "قِصَصٌ وَعِبَرٌ (٢/٢)", p2_body, start_pg + 1)

    ans = " | ".join(f"س{i}: {a}" for i, (_, a) in enumerate(st["qs"], 1))
    return [p1, p2], (f"{st['title']} (ص {start_pg+1})", ans)


def build_practice_pages(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    pages = []
    answers = []
    for idx, (ar_t, content, q, a) in enumerate(PRACTICE_LESSONS):
        pg = start_pg + idx
        trim = f"الْفَصْلُ {(idx // 3) + 1}" if idx < 9 else "الْفَصْلُ ٣"
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title ar">{html.escape(ar_t)}</h2></div>
        <div class="ex-card" style="background:#f8fcf9;">
          <div class="ex-head"><span class="ex-num">★</span><span class="ex-consigne ar" style="font-size:12pt;">أَتَعَلَّمُ وَأَحْفَظُ</span></div>
          <div class="ar" style="font-size:13pt; font-weight:600; line-height:2.05;">{html.escape(content)}</div>
        </div>
        <div class="ex-card">
          <div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar" style="font-size:11.5pt;">أَخْتَبِرُ مَعْلُومَاتِي : {html.escape(q)}</span></div>
          <div class="work-area" style="min-height:30mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
        </div>
        """
        pages.append(make_page("التَّرْبِيَةُ الْإِسْلَامِيَّةُ فِي حَيَاتِي", trim, body, pg))
        answers.append((f"{ar_t} (ص {pg})", a))
    return pages, answers


def build_exams_ar(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    exams = [
        ("تَقْيِيمُ الْفَصْلِ الْأَوَّلِ (٢٠/٢٠)", [
            ("أَكْمِلْ بِـ (بِسْمِ اللَّهِ / الْحَمْدُ لِلَّهِ) : عِنْدَ بِدَايَةِ الْأَكْلِ أَقُولُ ___، وَعِنْدَ الِانْتِهَاءِ أَقُولُ ___", "بِسْمِ اللَّهِ · الْحَمْدُ لِلَّهِ"),
            ("رَتِّبْ خُطُوَاتِ الْوُضُوءِ : غَسْلُ الْوَجْهِ · غَسْلُ الْكَفَّيْنِ · الْمَضْمَضَةُ", "غَسْلُ الْكَفَّيْنِ -> الْمَضْمَضَةُ -> غَسْلُ الْوَجْهِ"),
        ]),
        ("تَقْيِيمُ الْفَصْلِ الثَّانِي (٢٠/٢٠)", [
            ("ارْبُطْ كُلَّ صَلَاةٍ بِعَدَدِ رَكَعَاتِهَا : الصُّبْحُ · الْمَغْرِبُ · الظُّهْرُ", "الصُّبْحُ ٢ · الْمَغْرِبُ ٣ · الظُّهْرُ ٤"),
            ("مَنْ أَوَّلُ مَنْ آمَنَ بِالنَّبِيِّ ﷺ؟ وَمَنْ رَافَقَهُ فِي الْهِجْرَةِ؟", "خَدِيجَةُ رَضِيَ اللَّهُ عَنْهَا · أَبُو بَكْرٍ الصِّدِّيقُ رَضِيَ اللَّهُ عَنْهُ"),
        ]),
        ("تَقْيِيمُ الْفَصْلِ الثَّانِي — مَدْرَسَةُ الْمُثَابَرَةِ (٢٠٢٥/٢٠٢٦)", [
            ("أَجِبْ بِصَحِيحٍ أَوْ خَطَأٍ : الْوُضُوءُ يَجْعَلُنِي طَاهِرًا وَنَظِيفًا (___) · الْوَقْتُ ثَمِينٌ أَقْضِيهِ فِي اللَّعِبِ وَاللَّهْوِ (___) · يُوصِينَا اللَّهُ تَعَالَى بِمُسَاعَدَةِ الْفُقَرَاءِ وَالْمَسَاكِينِ (___) · لَا يَجِبُ أَنْ أُكْرِمَ الْيَتِيمَ (___)", "صحيح · خطأ · صحيح · خطأ"),
            ("صَنِّفْ فِي جَدْوَلٍ (أَرْكَانُ الْإِيمَانِ / أَسْمَاءُ اللَّهِ الْحُسْنَى) : الْإِيمَانُ بِاللَّهِ · الْخَالِقُ · الْإِيمَانُ بِالْكُتُبِ · الْإِيمَانُ بِالْمَلَائِكَةِ · الْوَاحِدُ · الرَّازِقُ · الْإِيمَانُ بِالرُّسُلِ · الْقَادِرُ", "أركان الإيمان: الإيمان بالله، الكتب، الملائكة، الرسل | أسماء الله: الخالق، الواحد، الرازق، القادر"),
            ("أَكْمِلِ الْحَدِيثَ بِـ (خَطَايَاهُ – جَسَدِهِ – الْوُضُوءَ) : قَالَ ﷺ «مَنْ تَوَضَّأَ فَأَحْسَنَ ___ خَرَجَتْ ___ مِنْ ___» + اِسْتِظْهَارُ سُورَةِ الْمَاعُونِ", "الْوُضُوءَ · خَطَايَاهُ · جَسَدِهِ"),
        ]),
        ("التَّقْيِيمُ السَّنَوِيُّ الشَّامِلُ (٢٠/٢٠)", [
            ("اذْكُرْ عَالِمَيْنِ مُسْلِمَيْنِ تَعَرَّفْتَ عَلَيْهِمَا فِي هَذَا الْكِتَابِ.", "ابْنُ الْهَيْثَمِ · عَبَّاسُ بْنُ فِرْنَاسٍ · الْخَوَارِزْمِيُّ"),
            ("اذْكُرْ أَرْكَانَ الْإِسْلَامِ الْخَمْسَةَ.", "الشَّهَادَتَانِ، الصَّلَاةُ، الزَّكَاةُ، الصَّوْمُ، الْحَجُّ"),
        ]),
    ]
    pages = []
    answers = []
    for idx, (title, qs) in enumerate(exams):
        pg = start_pg + idx
        cards = ""
        ans_p = []
        for i, (q, a) in enumerate(qs, 1):
            cards += f"""
            <div class="ex-card">
              <div class="ex-head"><span class="ex-num">{i}</span><span class="ex-consigne ar" style="font-size:11.5pt;">{html.escape(q)}</span></div>
              <div class="work-area" style="min-height:26mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
            </div>
            """
            ans_p.append(f"س{i}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title ar">{title}</h2></div>
        <div class="tip-box ar" style="border-left:none; border-right:4px solid var(--tome-accent);">النُّقْطَةُ: .... / ٢٠ — أَجِبْ بِخَطٍّ جَمِيلٍ وَوَاضِحٍ.</div>
        {cards}
        """
        pages.append(make_page("تَقْيِيمَاتٌ وَمُرَاجَعَةٌ", "تَقْيِيمٌ", body, pg))
        answers.append((f"{title} (ص {pg})", " | ".join(ans_p)))
    return pages, answers


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    pages = []
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(
            f'<div class="ans-card ar" style="font-size:10.5pt; line-height:1.75;"><strong>{html.escape(lbl)}</strong><br/>{html.escape(val)}</div>'
            for lbl, val in chunk
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title ar">دَفْتَرُ التَّصْحِيحِ ({(i//chunk_size)+1})</h2></div>
        <div class="tip-box ar" style="border-left:none; border-right:4px solid var(--tome-accent);">إِجَابَاتُ تَمَارِينِ الْقُرْآنِ الْكَرِيمِ وَالسِّيرَةِ وَالتَّرْبِيَةِ الْإِسْلَامِيَّةِ.</div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("دَفْتَرُ التَّصْحِيحِ", "التَّصْحِيحُ", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = f"""
    <section class="page cover-page tome4 ar" style="direction:rtl;">
      <div class="cover-top-bar">
        <span>سِلْسِلَةُ يَاسْمِينَ التَّعْلِيمِيَّةُ</span>
        <span>الْجُزْءُ الرَّابِعُ · ٢ ابْتِدَائِيّ · إِسْلَامِي وَتَارِيخُهُ</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title ar">كِتَابُ يَاسْمِينَ الْكَبِيرُ</h1>
        <h2 class="cover-subtitle ar">إِسْلَامِي وَتَارِيخُهُ</h2>
        <div class="cover-badges">
          <span class="badge">١٤ سُورَةً مَشْكُولَةً</span>
          <span class="badge">١٢ قِصَّةً مُفَصَّلَةً</span>
          <span class="badge badge-accent">١٠ دُرُوسٍ + تَقْيِيمَاتٌ + التَّصْحِيحُ</span>
        </div>
        <div class="cover-art-frame">
          <img src="{img_uri('cover_tome4.jpg')}" alt="مَسْجِدٌ وَوَاحَةٌ جَمِيلَةٌ" />
        </div>
        <p class="cover-desc ar">١٤ سُورَةً مَشْكُولَةً مَعَ شَرْحٍ وَتَمَارِينَ، ١٢ قِصَّةً مُفَصَّلَةً مِنَ السِّيرَةِ وَالْأَنْبِيَاءِ وَالْعُلَمَاءِ، دُرُوسُ الْوُضُوءِ وَالصَّلَاةِ وَالْأَعْيَادِ وَالتَّقْيِيمَاتُ.</p>
        <div class="owner-box">
          <span>هَذَا الْكِتَابُ مِلْكٌ لِـ :</span>
          <span class="owner-line" style="margin-left:0; margin-right:10px;"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>السَّنَةُ الثَّانِيَةُ ابْتِدَائِيّ · الْجَزَائِرُ</span>
        <span>طَبْعَةٌ مُصَوَّرَةٌ · A4</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_quran = pg
    for s, s_num in zip(SOURATES, SOURATE_NUMS_2AP):
        pages.append(build_sourate_page(s, s_num, pg))
        pg += 1

    pg_q_ex = pg
    q_ex_pages, q_ex_ans = build_quran_exercises(pg)
    pages.extend(q_ex_pages)
    all_answers.extend(q_ex_ans)
    pg += len(q_ex_pages)

    pg_stories = pg
    for st in STORIES_AR:
        s_pages, sa = build_story_pages(st, pg)
        pages.extend(s_pages)
        all_answers.append(sa)
        pg += len(s_pages)

    pg_prac = pg
    prac_pages, prac_ans = build_practice_pages(pg)
    pages.extend(prac_pages)
    all_answers.extend(prac_ans)
    pg += len(prac_pages)

    pg_exam = pg
    exam_pages, exam_ans = build_exams_ar(pg)
    pages.extend(exam_pages)
    all_answers.extend(exam_ans)
    pg += len(exam_pages)

    pg_ans = pg
    ans_pages = build_answers_pages(pg, all_answers)
    pages.extend(ans_pages)
    pg += len(ans_pages)

    toc_body = f"""
    <h2 class="toc-title ar">فَهْرَسُ الْكِتَابِ — الْجُزْءُ الرَّابِعُ</h2>
    <p class="toc-intro ar">مُوسُوعَةٌ شَامِلَةٌ لِلْقُرْآنِ الْكَرِيمِ، وَسِيرَةِ النَّبِيِّ ﷺ، وَقَصَصِ الْأَنْبِيَاءِ وَالْعُلَمَاءِ، وَالتَّرْبِيَةِ الْإِسْلَامِيَّةِ.</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>دَفْتَرُ الْقُرْآنِ الْكَرِيمِ (١٤ سُورَةً مَشْكُولَةً)</span><span>ص {pg_quran}</span></div>
      <div class="toc-row"><span>الْفَاتِحَةُ، الْإِخْلَاصُ، الْمُعَوِّذَتَانِ، النَّصْرُ، الْمَسَدُ، الْكَوْثَرُ، الْكَافِرُونَ، الْمَاعُونُ، قُرَيْشٍ، الْفِيلُ، الْعَصْرُ، التَّكَاثُرُ، الْقَارِعَةُ</span><span class="toc-pg">ص {pg_quran}</span></div>
      <div class="toc-row"><span>٧ بِطَاقَاتِ تَمَارِينَ لِفَهْمِ السُّوَرِ وَحِفْظِهَا</span><span class="toc-pg">ص {pg_q_ex}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>قَصَصُ السِّيرَةِ وَالْأَنْبِيَاءِ وَالْعُلَمَاءِ (١٢ قِصَّةً مُفَصَّلَةً)</span><span>ص {pg_stories}</span></div>
      <div class="toc-row"><span>عَامُ الْفِيلِ، خَدِيجَةُ، أَبُو بَكْرٍ الصِّدِّيقُ، عُمَرُ بْنُ الْخَطَّابِ</span><span class="toc-pg">ص {pg_stories}</span></div>
      <div class="toc-row"><span>قَصَصُ الْأَنْبِيَاءِ: نُوحٌ، إِبْرَاهِيمُ، يُوسُفُ، مُوسَى، سُلَيْمَانُ عَلَيْهِمُ السَّلَامُ</span><span class="toc-pg">ص {pg_stories + 8}</span></div>
      <div class="toc-row"><span>عُلَمَاءُ الْمُسْلِمِينَ: ابْنُ الْهَيْثَمِ، ابْنُ فِرْنَاسٍ، الْخَوَارِزْمِيُّ</span><span class="toc-pg">ص {pg_stories + 18}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>التَّرْبِيَةُ الْإِسْلَامِيَّةُ، التَّقْيِيمَاتُ وَالتَّصْحِيحُ</span><span>ص {pg_prac}</span></div>
      <div class="toc-row"><span>١٠ دُرُوسٍ تَطْبِيقِيَّةٍ (الْأَرْكَانُ، الْوُضُوءُ، الصَّلَاةُ، رَمَضَانُ، الْأَعْيَادُ، الْآدَابُ)</span><span class="toc-pg">ص {pg_prac}</span></div>
      <div class="toc-row"><span>٣ تَقْيِيمَاتٍ فَصْلِيَّةٍ (١، ٢، ٣)</span><span class="toc-pg">ص {pg_exam}</span></div>
      <div class="toc-row"><span>دَفْتَرُ التَّصْحِيحِ الْكَامِلُ</span><span class="toc-pg">ص {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("فَهْرَسُ الْكِتَابِ", "٢ ابْتِدَائِيّ", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8" />
  <title>كِتَابُ يَاسْمِينَ الْكَبِيرُ — الْجُزْءُ الرَّابِعُ</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "2AP"
    html_out = out_dir / "tome4_2ap.html"
    pdf_out = out_dir / "Tome4_2AP_Mon_Islam_et_son_histoire.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
