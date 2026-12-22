"""مُوَلِّدُ الْجُزْءِ الرَّابِعِ (٤ ابْتِدَائِيّ): إِسْلَامِي وَتَارِيخُهُ (بِالْعَرَبِيَّةِ كَامِلَةً)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from quran_fetch import fetch_surah  # noqa: E402

SOURATE_NUMS_4AP = [87, 88, 91, 92]


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome4 ar" style="direction:rtl; text-align:right;">
      <div class="page-header"><span class="page-kicker" style="letter-spacing:0;">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>سِلْسِلَةُ يَاسْمِينَ · ٤ ابْتِدَائِيّ · الْجَزَائِرُ</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome4 ar" style="direction:rtl;">
      <div class="cover-top-bar"><span>سِلْسِلَةُ يَاسْمِينَ التَّعْلِيمِيَّةُ</span><span>الْجُزْءُ الرَّابِعُ · ٤ ابْتِدَائِيّ · إِسْلَامِي وَتَارِيخُهُ</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title ar">كِتَابُ يَاسْمِينَ الْكَبِيرُ</h1>
        <h2 class="cover-subtitle ar">إِسْلَامِي وَتَارِيخُهُ (٤ ابْتِدَائِيّ)</h2>
        <div class="cover-badges"><span class="badge">الْقُرْآنُ الْكَرِيمُ</span><span class="badge">السِّيرَةُ وَالْفُتُوحَاتُ</span><span class="badge badge-accent">الْعُلَمَاءُ + التَّصْحِيحُ</span></div>
        <div class="cover-art-frame" style="display:flex; align-items:center; justify-content:center; flex-direction:column; color:var(--tome-primary); padding:10mm;">
          <div class="ar" style="font-size:32pt; font-weight:800;">٤ ابْتِدَائِيّ · إِسْلَامِي</div>
          <div class="ar" style="font-size:15pt; font-weight:700;">الْأَعْلَى وَالشَّمْسُ وَاللَّيْلُ · بَدْرٌ وَأُحُدٌ · صَلَاحُ الدِّينِ وَابْنُ بَطُّوطَةَ</div>
        </div>
        <p class="cover-desc ar">سُوَرُ الْمُقَرَّرِ، السِّيرَةُ النَّبَوِيَّةُ فِي الْمَدِينَةِ، قَصَصُ الْأَنْبِيَاءِ وَالْعُلَمَاءِ، وَدُرُوسُ التَّرْبِيَةِ الْإِسْلَامِيَّةِ ٤ ابْتِدَائِيّ.</p>
        <div class="owner-box"><span>هَذَا الْكِتَابُ مِلْكٌ لِـ :</span><span class="owner-line" style="margin-left:0; margin-right:10px;"></span></div>
      </div>
      <div class="cover-footer"><span>السَّنَةُ الرَّابِعَةُ ابْتِدَائِيّ · الْجَزَائِرُ</span><span>طَبْعَةٌ مُصَوَّرَةٌ · A4</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    sourates = [
        ("سُورَةُ الْأَعْلَى", "سَبِّحِ اسْمَ رَبِّكَ الْأَعْلَى ﴿١﴾ الَّذِي خَلَقَ فَسَوَّىٰ ﴿٢﴾ ... قَدْ أَفْلَحَ مَنْ تَزَكَّىٰ ﴿١٤﴾ وَذَكَرَ اسْمَ رَبِّهِ فَصَلَّىٰ ﴿١٥﴾", "نُسَبِّحُ اللَّهَ وَنُطَهِّرُ قُلُوبَنَا بِالصَّدَقَةِ وَالصَّلَاةِ."),
        ("سُورَةُ الْغَاشِيَةِ", "أَفَلَا يَنْظُرُونَ إِلَى الْإِبِلِ كَيْفَ خُلِقَتْ ﴿١٧﴾ وَإِلَى السَّمَاءِ كَيْفَ رُفِعَتْ ﴿١٨﴾ وَإِلَى الْجِبَالِ كَيْفَ نُصِبَتْ ﴿١٩﴾", "التَّفَكُّرُ فِي مَخْلُوقَاتِ اللَّهِ (الْإِبِلُ، السَّمَاءُ، الْجِبَالُ) يَزِيدُ إِيمَانَنَا."),
        ("سُورَةُ الشَّمْسِ", "وَالشَّمْسِ وَضُحَاهَا ﴿١﴾ وَالْقَمَرِ إِذَا تَلَاهَا ﴿٢﴾ ... قَدْ أَفْلَحَ مَنْ زَكَّاهَا ﴿٩﴾", "مَنْ يُطَهِّرُ نَفْسَهُ بِالطَّاعَةِ وَالْأَخْلَاقِ الْحَسَنَةِ يَفْلَحُ فِي الدُّنْيَا وَالْآخِرَةِ."),
        ("سُورَةُ اللَّيْلِ", "فَأَمَّا مَنْ أَعْطَىٰ وَاتَّقَىٰ ﴿٥﴾ وَصَدَّقَ بِالْحُسْنَىٰ ﴿٦﴾ فَسَنُيَسِّرُهُ لِلْيُسْرَىٰ ﴿٧﴾", "الْكَرَمُ وَالتَّقْوَى يَفْتَحَانِ أَبْوَابَ الْخَيْرِ وَالتَّيْسِيرِ."),
    ]
    pg = 3
    for (title, _verses, meaning), s_num in zip(sourates, SOURATE_NUMS_4AP):
        verses = fetch_surah(s_num)["html"]
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title ar">{title}</h2></div><div class="quran-card"><div class="quran-ar" style="font-size:13pt; line-height:1.9;">{verses}</div><div class="quran-fr ar"><b>مَعْنَى السُّورَةِ :</b> {html.escape(meaning)}</div></div>"""
        pages.append(make_page("دَفْتَرُ الْقُرْآنِ · ٤ ابْتِدَائِيّ", "الْقُرْآنُ", body, pg))
        pg += 1

    stories = [
        ("غَزْوَةُ بَدْرٍ الْكُبْرَى وَفَتْحُ مَكَّةَ", "نَصَرَ اللَّهُ الْمُسْلِمِينَ فِي بَدْرٍ بِصَبْرِهِمْ وَثَبَاتِهِمْ، وَعِنْدَمَا فَتَحَ النَّبِيُّ ﷺ مَكَّةَ عَفَا عَنْ أَهْلِهَا قَائِلًا: «اذْهَبُوا فَأَنْتُمُ الطُّلَقَاءُ».", "مَاذَا قَالَ النَّبِيُّ ﷺ لِأَهْلِ مَكَّةَ يَوْمَ الْفَتْحِ؟", "اذْهَبُوا فَأَنْتُمُ الطُّلَقَاءُ."),
        ("نَبِيُّ اللَّهِ أَيُّوبُ عَلَيْهِ السَّلَامُ", "ابْتُلِيَ أَيُّوبُ عَلَيْهِ السَّلَامُ بِالْمَرَضِ سَنَوَاتٍ طَوِيلَةً، فَصَبَرَ وَشَكَرَ اللَّهَ، فَشَفَاهُ اللَّهُ وَأَعَادَ إِلَيْهِ صِحَّتَهُ وَأَهْلَهُ.", "بِمَاذَا ضَرَبَ أَيُّوبُ عَلَيْهِ السَّلَامُ أَرْوَعَ مِثَالٍ؟", "بِالصَّبْرِ وَالشُّكْرِ."),
        ("صَلَاحُ الدِّينِ الْأَيُّوبِيُّ", "قَائِدٌ مُسْلِمٌ شُجَاعٌ وَعَادِلٌ، وَحَّدَ الْمُسْلِمِينَ وَحَرَّرَ بَيْتَ الْمَقْدِسِ وَعَامَلَ الْجَمِيعَ بِرَحْمَةٍ وَنُبْلٍ.", "مَا الْمَدِينَةُ الْمُقَدَّسَةُ الَّتِي حَرَّرَهَا صَلَاحُ الدِّينِ؟", "بَيْتُ الْمَقْدِسِ (الْقُدْسُ)."),
        ("ابْنُ بَطُّوطَةَ أَمِيرُ الرَّحَّالَةِ", "رَحَّالَةٌ مُسْلِمٌ جَابَ الْعَالَمَ ثَلَاثِينَ عَامًا، وَوَصَفَ مَدُنَ الْجَزَائِرِ وَالشَّرْقِ وَالْهِنْدِ فِي كِتَابِهِ «تُحْفَةُ النُّظَّارِ».", "كَمْ سَنَةً قَضَاهَا ابْنُ بَطُّوطَةَ فِي التَّرْحَالِ؟", "نَحْوَ ثَلَاثِينَ عَامًا."),
        ("خَالِدُ بْنُ الْوَلِيدِ سَيْفُ اللَّهِ الْمَسْلُولُ", "صَحَابِيٌّ جَلِيلٌ وَقَائِدٌ عَسْكَرِيٌّ عَبْقَرِيٌّ، لَقَّبَهُ النَّبِيُّ ﷺ بِـ«سَيْفِ اللَّهِ الْمَسْلُولِ». تَمَيَّزَ بِالذَّكَاءِ وَالتَّخْطِيطِ السَّلِيمِ وَالشَّجَاعَةِ وَالتَّوَاضُعِ، وَأَنْقَذَ جَيْشَ الْمُسْلِمِينَ فِي مُؤْتَةَ بِحِكْمَةٍ عَظِيمَةٍ.", "بِمَاذَا لَقَّبَ النَّبِيُّ ﷺ خَالِدَ بْنَ الْوَلِيدِ رَضِيَ اللَّهُ عَنْهُ؟", "سَيْفُ اللَّهِ الْمَسْلُولُ."),
        ("الْخُلَفَاءُ الرَّاشِدُونَ : أَبُو بَكْرٍ وَعُمَرُ وَعَلِيٌّ", "قَادَ الْخُلَفَاءُ الرَّاشِدُونَ الْأُمَّةَ بِالْعَدْلِ وَالشُّورَى وَالْعِلْمِ : أَبُو بَكْرٍ الصِّدِّيقُ بِصِدْقِهِ وَثَبَاتِهِ، وَعُمَرُ الْفَارُوقُ بِعَدْلِهِ وَرَحْمَتِهِ، وَعَلِيُّ بْنُ أَبِي طَالِبٍ بِعِلْمِهِ وَشَجَاعَتِهِ.", "مَا أَهَمُّ الْقِيَمِ الَّتِي حَكَمَ بِهَا الْخُلَفَاءُ الرَّاشِدُونَ؟", "الْعَدْلُ وَالشُّورَى وَالصِّدْقُ وَالْعِلْمُ."),
    ]
    pg_st = pg
    for title, txt, q, a in stories:
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title ar">{title}</h2></div><div class="ar-story-box" style="flex:1;">{html.escape(txt)}</div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar">{html.escape(q)}</span></div><div class="work-area" style="min-height:28mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div></div>"""
        pages.append(make_page("السِّيرَةُ وَالتَّارِيخُ · ٤ ابْتِدَائِيّ", "قِصَصٌ", body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    pg_ans = pg
    cards = "".join(f'<div class="ans-card ar"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in all_answers)
    pages.append(make_page("دَفْتَرُ التَّصْحِيحِ", "التَّصْحِيحُ", f'<div class="sheet-title-row"><h2 class="sheet-title ar">دَفْتَرُ التَّصْحِيحِ</h2></div><div class="ans-grid">{cards}</div>', pg))

    toc_body = f"""<h2 class="toc-title ar">فَهْرَسُ الْجُزْءِ الرَّابِعِ (٤ ابْتِدَائِيّ)</h2><div class="toc-group"><div class="toc-row"><span>سُوَرُ الْقُرْآنِ (الْأَعْلَى، الْغَاشِيَةُ، الشَّمْسُ، اللَّيْلُ)</span><span class="toc-pg">ص 3</span></div><div class="toc-row"><span>السِّيرَةُ وَالتَّارِيخُ (بَدْرٌ وَالْفَتْحُ، أَيُّوبُ، صَلَاحُ الدِّينِ، ابْنُ بَطُّوطَةَ)</span><span class="toc-pg">ص {pg_st}</span></div><div class="toc-row"><span>دَفْتَرُ التَّصْحِيحِ</span><span class="toc-pg">ص {pg_ans}</span></div></div>"""
    pages[1] = make_page("فَهْرَسُ الْكِتَابِ", "٤ ابْتِدَائِيّ", toc_body, 2)

    full_html = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8" /><title>Tome 4 (4AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "4AP"
    html_out = out_dir / "tome4_4ap.html"
    pdf_out = out_dir / "Tome4_4AP_Mon_Islam_et_son_histoire.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
