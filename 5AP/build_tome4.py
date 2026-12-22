"""مُوَلِّدُ الْجُزْءِ الرَّابِعِ (٥ ابْتِدَائِيّ): إِسْلَامِي وَتَارِيخُهُ (بِالْعَرَبِيَّةِ كَامِلَةً مَعَ السُّوَرِ كَامِلَةً)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from quran_fetch import fetch_surah  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome4 ar" style="direction:rtl; text-align:right;">
      <div class="page-header"><span class="page-kicker" style="letter-spacing:0;">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>سِلْسِلَةُ يَاسْمِينَ · ٥ ابْتِدَائِيّ · الْجَزَائِرُ</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome4 ar" style="direction:rtl;">
      <div class="cover-top-bar"><span>سِلْسِلَةُ يَاسْمِينَ التَّعْلِيمِيَّةُ</span><span>الْجُزْءُ الرَّابِعُ · ٥ ابْتِدَائِيّ · إِسْلَامِي وَتَارِيخُهُ</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title ar">كِتَابُ يَاسْمِينَ الْكَبِيرُ</h1>
        <h2 class="cover-subtitle ar">إِسْلَامِي وَتَارِيخُهُ (٥ ابْتِدَائِيّ)</h2>
        <div class="cover-badges"><span class="badge">الْقُرْآنُ الْكَرِيمُ كَامِلًا</span><span class="badge">حَجَّةُ الْوَدَاعِ وَالْفُتُوحَاتُ</span><span class="badge badge-accent">تَقْيِيمُ الْمُكْتَسَبَاتِ + التَّصْحِيحُ</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome4.jpg" alt="Couverture 5AP Tome 4" /></div>
        <p class="cover-desc ar">سُوَرُ الْقُرْآنِ كَامِلَةً دُونَ نَقْصٍ، السِّيرَةُ وَالْعُلَمَاءُ، التَّرْبِيَةُ الْإِسْلَامِيَّةُ ٥ ابْتِدَائِيّ وَمَوْضُوعُ تَقْيِيمِ الْمُكْتَسَبَاتِ.</p>
        <div class="owner-box"><span>هَذَا الْكِتَابُ مِلْكٌ لِـ :</span><span class="owner-line" style="margin-left:0; margin-right:10px;"></span></div>
      </div>
      <div class="cover-footer"><span>السَّنَةُ الْخَامِسَةُ ابْتِدَائِيّ · الْجَزَائِرُ</span><span>طَبْعَةٌ مُصَوَّرَةٌ · A4</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    sourates_5ap = [
        (96, "سُورَةُ الْعَلَقِ", "أَوَّلُ مَا نَزَلَ مِنَ الْقُرْآنِ الْكَرِيمِ، وَتَدْعُو إِلَى الْقِرَاءَةِ وَالْعِلْمِ وَالتَّقَرُّبِ إِلَى اللَّهِ."),
        (98, "سُورَةُ الْبَيِّنَةِ", "تُبَيِّنُ فَضْلَ الْإِيمَانِ وَإِخْلَاصِ الْعِبَادَةِ لِلَّهِ وَإِقَامِ الصَّلَاةِ وَإِيتَاءِ الزَّكَاةِ."),
        (89, "سُورَةُ الْفَجْرِ", "تُذَكِّرُنَا بِعَظَمَةِ اللَّهِ وَإِكْرَامِ الْيَتِيمِ وَإِطْعَامِ الْمِسْكِينِ وَجَزَاءِ النَّفْسِ الْمُطْمَئِنَّةِ."),
        (90, "سُورَةُ الْبَلَدِ", "تَحُثُّنَا عَلَى فِعْلِ الْخَيْرِ وَالصَّبْرِ وَالتَّرَاحُمِ وَإِطْعَامِ الْيَتِيمِ وَالْمِسْكِينِ."),
    ]
    pg = 3
    for s_num, title, meaning in sourates_5ap:
        verses = fetch_surah(s_num)["html"]
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title ar">{title}</h2></div><div class="quran-card"><div class="quran-ar" style="font-size:12.5pt; line-height:1.85;">{verses}</div><div class="quran-fr ar"><b>مَعْنَى السُّورَةِ :</b> {html.escape(meaning)}</div></div>"""
        pages.append(make_page("دَفْتَرُ الْقُرْآنِ · ٥ ابْتِدَائِيّ", "الْقُرْآنُ", body, pg))
        pg += 1

    stories = [
        ("حَجَّةُ الْوَدَاعِ وَخُطْبَةُ النَّبِيِّ ﷺ", "فِي السَّنَةِ الْعَاشِرَةِ لِلْهِجْرَةِ، حَجَّ النَّبِيُّ ﷺ وَخَطَبَ فِي الْمُسْلِمِينَ خُطْبَةً عَظِيمَةً أَوْصَى فِيهَا بِالْمُسَاوَاةِ بَيْنَ النَّاسِ، وَرَدِّ الْأَمَانَاتِ، وَحُقُوقِ النِّسَاءِ، وَالْتِزَامِ كِتَابِ اللَّهِ وَسُنَّتِهِ.", "اذْكُرْ وَصِيَّتَيْنِ مِنْ وَصَايَا حَجَّةِ الْوَدَاعِ.", "الْمُسَاوَاةُ بَيْنَ النَّاسِ وَالتَّمَسُّكُ بِالْقُرْآنِ وَالسُّنَّةِ."),
        ("عُقْبَةُ بْنُ نَافِعٍ وَنَشْرُ الْإِسْلَامِ فِي الْمَغْرِبِ", "قَادَ عُقْبَةُ بْنُ نَافِعٍ الْفَتْحَ الْإِسْلَامِيَّ فِي شَمَالِ إِفْرِيقْيَا وَبَنَى مَدِينَةَ الْقَيْرَوَانِ لِتَكُونَ مَنَارَةً لِلْعِلْمِ وَالْإِيمَانِ.", "مَا الْمَدِينَةُ الَّتِي بَنَاهَا عُقْبَةُ بْنُ نَافِعٍ؟", "مَدِينَةُ الْقَيْرَوَانِ."),
        ("طَارِقُ بْنُ زِيَادٍ", "قَائِدٌ مُسْلِمٌ شُجَاعٌ مِنْ أَبْنَاءِ الْمَغْرِبِ الْكَبِيرِ، عَبَرَ الْمَضِيقَ الَّذِي سُمِّيَ بِاسْمِهِ «جَبَلُ طَارِقٍ» لِنَشْرِ الْعَدْلِ وَالْعِلْمِ فِي الْأَنْدَلُسِ.", "مَا اسْمُ الْمَضِيقِ الَّذِي سُمِّيَ بِاسْمِهِ؟", "مَضِيقُ جَبَلِ طَارِقٍ."),
        ("ابْنُ خَلْدُونَ مُؤَسِّسُ عِلْمِ الِاجْتِمَاعِ", "عَالِمٌ وَمُؤَرِّخٌ كَبِيرٌ، كَتَبَ «الْمُقَدِّمَةَ» فِي قَلْعَةِ بَنِي سَلَامَةَ بِالْجَزَائِرِ (وِلَايَةُ تِيَارَتَ)، وَأَسَّسَ عِلْمَ الِاجْتِمَاعِ وَالْعُمْرَانِ.", "أَيْنَ أَلَّفَ ابْنُ خَلْدُونَ كِتَابَهُ «الْمُقَدِّمَةَ»؟", "فِي قَلْعَةِ بَنِي سَلَامَةَ بِالْجَزَائِرِ (تِيَارَتَ)."),
        ("جُغْرَافِيَا الْجَزَائِرِ : السُّكَّانُ وَالْمَوَارِدُ الِاقْتِصَادِيَّةُ (٥ ابْتِدَائِيّ)", "يَتَرَكَّزُ مُعْظَمُ سُكَّانِ الْجَزَائِرِ فِي الشَّرِيطِ السَّاحِلِيِّ وَالتَّلِّيِّ لِتَوَفُّرِ السُّهُولِ وَالْأَمْطَارِ وَالْخَدَمَاتِ. وَتَزْخَرُ بِلَادُنَا بِمَوَارِدَ طَبِيعِيَّةٍ غَنِيَّةٍ : الْفِلَاحَةُ، الطَّاقَةُ الشَّمْسِيَّةُ، وَالْمَحْرُوقَاتُ وَالْمَعَادِنُ.", "لِمَاذَا يَتَرَكَّزُ مُعْظَمُ السُّكَّانِ فِي الشَّمَالِ؟", "لِتَوَفُّرِ السُّهُولِ الْخِصْبَةِ وَالْمَنَاخِ الْمُعْتَدِلِ وَفُرَصِ الْعَمَلِ."),
        ("التَّرْبِيَةُ الْمَدَنِيَّةُ ٥ : الْمُؤَسَّسَاتُ الْعُمُومِيَّةُ وَالْمُوَاطَنَةُ", "تَخْدِمُ الْمُؤَسَّسَاتُ الْعُمُومِيَّةُ (الْمَدْرَسَةُ، الْمُسْتَشْفَى، الْبَلَدِيَّةُ، الْبَرِيدُ) جَمِيعَ الْمُوَاطِنِينَ. وَيَحْرِصُ التِّلْمِيذُ الصَّالِحُ عَلَى حُقُوقِهِ وَيُؤَدِّي وَاجِبَاتِهِ وَيُشَارِكُ فِي الْعَمَلِ التَّطَوُّعِيِّ وَحِمَايَةِ الْبِيئَةِ.", "اذْكُرْ ثَلَاثَ مُؤَسَّسَاتٍ عُمُومِيَّةٍ وَوَاجِبًا مِنْ وَاجِبَاتِ الْمُوَاطِنِ الصَّالِحِ.", "الْمَدْرَسَةُ، الْمُسْتَشْفَى، الْبَلَدِيَّةُ · احْتِرَامُ الْقَانُونِ وَحِمَايَةُ الْبِيئَةِ."),
    ]
    pg_st = pg
    for title, txt, q, a in stories:
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title ar">{title}</h2></div><div class="ar-story-box" style="flex:1;">{html.escape(txt)}</div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar">{html.escape(q)}</span></div><div class="work-area" style="min-height:28mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div></div>"""
        pages.append(make_page("السِّيرَةُ وَالتَّارِيخُ · ٥ ابْتِدَائِيّ", "قِصَصٌ", body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    pg_ans = pg
    cards = "".join(f'<div class="ans-card ar"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in all_answers)
    pages.append(make_page("دَفْتَرُ التَّصْحِيحِ", "التَّصْحِيحُ", f'<div class="sheet-title-row"><h2 class="sheet-title ar">دَفْتَرُ التَّصْحِيحِ</h2></div><div class="ans-grid">{cards}</div>', pg))

    pages[1] = make_page("فَهْرَسُ الْكِتَابِ", "٥ ابْتِدَائِيّ", f'<h2 class="toc-title ar">فَهْرَسُ الْجُزْءِ الرَّابِعِ (٥ ابْتِدَائِيّ)</h2><div class="toc-group"><div class="toc-row"><span>سُوَرُ الْقُرْآنِ كَامِلَةً (الْعَلَقُ، الْبَيِّنَةُ، الْفَجْرُ، الْبَلَدُ)</span><span class="toc-pg">ص 3</span></div><div class="toc-row"><span>السِّيرَةُ وَالْجُغْرَافْيَا وَالْمَدَنِيَّةُ (تَقْيِيمُ الْمُكْتَسَبَاتِ)</span><span class="toc-pg">ص {pg_st}</span></div><div class="toc-row"><span>دَفْتَرُ التَّصْحِيحِ</span><span class="toc-pg">ص {pg_ans}</span></div></div>', 2)

    full_html = f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8" /><title>Tome 4 (5AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>"""
    out_dir = ROOT / "5AP"
    html_out = out_dir / "tome4_5ap.html"
    pdf_out = out_dir / "Tome4_5AP_Mon_Islam_et_son_histoire.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
