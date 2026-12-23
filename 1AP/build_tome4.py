"""Générateur complet du Tome 4 (1AP) : Éducation Islamique & Civique 1AP (100 % arabe RTL, sourates intégrales & évaluations)."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from quran_fetch import fetch_surah  # noqa: E402

SOURATES_1AP = [
    (1, "سُورَةُ الْفَاتِحَةِ"),
    (114, "سُورَةُ النَّاسِ"),
    (113, "سُورَةُ الْفَلَقِ"),
    (112, "سُورَةُ الْإِخْلَاصِ"),
    (108, "سُورَةُ الْكَوْثَرِ"),
    (110, "سُورَةُ النَّصْرِ"),
]


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome4">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 4</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome4">
      <div class="cover-top">
        <div class="cover-badge">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-main-title ar" dir="rtl">دِينِي وَمَدَنِيَّتِي (١ ابْتِدَائِيّ)</h1>
        <p class="cover-subtitle ar" dir="rtl">سُوَرُ الْقُرْآنِ كَامِلَةً · التَّرْبِيَةُ الْإِسْلَامِيَّةُ وَالْمَدَنِيَّةُ</p>
        <div class="cover-pills"><span class="cover-pill">٦ سُوَرٍ كَامِلَةً</span><span class="cover-pill">بَرْنَامَجُ ١ ابْتِدَائِيّ</span><span class="cover-pill">١٠٠٪ عَرَبِيّ</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:10mm;">
        <div style="border:4px solid #b45309; border-radius:18px; padding:12mm; text-align:center; background:linear-gradient(135deg,#fffbeb 0%,#ffffff 100%); width:100%;">
          <div class="ar" dir="rtl" style="font-size:34pt; font-weight:900; color:#b45309;">١ ابْتِدَائِيّ · إِسْلَامِيَّةٌ</div>
          <div class="ar" dir="rtl" style="font-size:15pt; font-weight:800; color:#78350f; margin-top:4mm;">الْفَاتِحَةُ، النَّاسُ، الْفَلَقُ، الْإِخْلَاصُ، الْكَوْثَرُ، النَّصْرُ</div>
          <div class="ar" dir="rtl" style="font-size:12pt; color:#475569; margin-top:3mm;">الْحَدِيثُ الشَّرِيفُ، السِّيرَةُ، الْعَلَمُ الْوَطَنِيُّ وَالتَّقْوِيمَاتُ</div>
        </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc ar" dir="rtl">كِتَابٌ مُوَجَّهٌ لِتَلَامِيذِ السَّنَةِ الْأُولَى ابْتِدَائِيّ : ٦ سُوَرٍ قُرْآنِيَّةٍ كَامِلَةٍ، ٤ بِطَاقَاتِ تَمَارِينَ قُرْآنِيَّةٍ، ١٢ دَرْسًا فِي التَّرْبِيَةِ الْإِسْلَامِيَّةِ وَالْمَدَنِيَّةِ، ٤ تَقْوِيمَاتٍ وَدَفْتَرُ التَّصْحِيحِ.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 4</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. 6 Sourates complètes 1AP
    pg_quran = pg
    for s_num, s_name in SOURATES_1AP:
        data = fetch_surah(s_num)
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(s_name)}</h2><span class="sheet-title-ar ar">سُورَةٌ كَامِلَةٌ</span></div>
        <div class="tip-box ar" dir="rtl" style="text-align:center; font-size:15pt; line-height:2.45; color:#000; padding:6mm;">
          {data['html']}
        </div>
        <div class="ex-card" dir="rtl" style="margin-top:4mm; text-align:right;">
          <div class="ex-head"><span class="ex-num">مُتَابَعَةُ الْحِفْظِ</span></div>
          <p class="ar" style="color:#000;">☐ قَرَأْتُهَا مَعَ وَالِدَيَّ &nbsp;&nbsp; ☐ حَفِظْتُهَا كَامِلَةً بِإِتْقَانٍ</p>
        </div>
        """
        pages.append(make_page("الْقُرْآنُ الْكَرِيمُ · 1AP", "حِفْظٌ", body, pg))
        pg += 1

    # 2. 4 Fiches d'exercices Coran
    pg_qex = pg
    q_exs = [
        ("تَمَارِينُ سُورَةِ الْفَاتِحَةِ", "أَكْمِلْ : الْحَمْدُ لِلَّهِ رَبِّ ______ · مَالِكِ يَوْمِ ______", "الْعَالَمِينَ / الدِّينِ"),
        ("تَمَارِينُ سُورَةِ الْإِخْلَاصِ", "أَكْمِلْ : قُلْ هُوَ اللَّهُ ______ · اللَّهُ ______ · لَمْ يَلِدْ وَلَمْ ______", "أَحَدٌ / الصَّمَدُ / يُولَدْ"),
        ("تَمَارِينُ الْمُعَوِّذَتَيْنِ (الْفَلَقِ وَالنَّاسِ)", "بِمَنْ نَسْتَعِيذُ فِي سُورَتَيِ الْفَلَقِ وَالنَّاسِ؟", "نَسْتَعِيذُ بِاللَّهِ رَبِّ النَّاسِ وَرَبِّ الْفَلَقِ"),
        ("تَمَارِينُ الْكَوْثَرِ وَالنَّصْرِ", "مَاذَا أَعْطَى اللَّهُ لِنَبِيِّنَا مُحَمَّدٍ ﷺ فِي سُورَةِ الْكَوْثَرِ؟", "الْكَوْثَرَ (نَهْرٌ وَخَيْرٌ كَثِيرٌ فِي الْجَنَّةِ)"),
    ]
    for title, q, a in q_exs:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2></div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right;"><div class="ex-head"><span class="ex-num">أَسْئِلَةُ الْفَهْمِ وَالْحِفْظِ</span></div><p class="ar" style="color:#000; font-size:12pt; line-height:2.2;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("تَمَارِينُ الْقُرْآنِ · 1AP", "الْقُرْآنُ", body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 3. 12 Leçons Éducation Islamique & Civique 1AP
    pg_lessons = pg
    lessons = [
        ("Trimestre 1", "١. الْبَسْمَلَةُ وَالْحَمْدَلَةُ", "أَقُولُ «بِسْمِ اللَّهِ» عِنْدَ بِدَايَةِ كُلِّ عَمَلٍ، وَ«الْحَمْدُ لِلَّهِ» بَعْدَ الْأَكْلِ وَالشُّرْبِ.", "مَاذَا أَقُولُ قَبْلَ الْأَكْلِ وَبَعْدَهُ؟", "قَبْلَهُ: بِسْمِ اللَّهِ؛ بَعْدَهُ: الْحَمْدُ لِلَّهِ"),
        ("Trimestre 1", "٢. أَرْكَانُ الْإِسْلَامِ الْخَمْسَةُ", "الشَّهَادَتَانِ، إِقَامُ الصَّلَاةِ، إِيتَاءُ الزَّكَاةِ، صَوْمُ رَمَضَانَ، وَحَجُّ الْبَيْتِ.", "كَمْ عَدَدُ أَرْكَانِ الْإِسْلَامِ؟ اذْكُرِ الرُّكْنَ الْأَوَّلَ.", "خَمْسَةٌ؛ الشَّهَادَتَانِ"),
        ("Trimestre 1", "٣. طَاعَةُ الْوَالِدَيْنِ وَاحْتِرَامُهُمَا", "أُطِيعُ أَبِي وَأُمِّي وَأُحْسِنُ إِلَيْهِمَا وَأَدْعُو لَهُمَا بِالْخَيْرِ دَائِمًا.", "كَيْفَ أُعَامِلُ وَالِدَيَّ فِي الْبَيْتِ؟", "بِالطَّاعَةِ وَالِاحْتِرَامِ وَالْأَدَبِ"),
        ("Trimestre 1", "٤. الصِّدْقُ فِي الْقَوْلِ", "المُؤْمِنُ يَقُولُ الصِّدْقَ دَائِمًا وَلَا يَكْذِبُ أَبَدًا، فَاللَّهُ يُحِبُّ الصَّادِقِينَ.", "هَلْ يَكْذِبُ التِّلْمِيذُ الصَّالِحُ؟ لِمَاذَا؟", "لَا، لِأَنَّ الصِّدْقَ يَهْدِي إِلَى الْخَيْرِ"),
        ("Trimestre 2", "٥. النَّظَافَةُ وَالطَّهَارَةُ", "الإِسْلَامُ يَأْمُرُنَا بِنَظَافَةِ الْجِسْمِ وَالثِّيَابِ وَالْمَدْرَسَةِ وَالْبَيْتِ.", "اذْكُرْ ثَلَاثَةَ أَشْيَاءَ تُحَافِظُ عَلَى نَظَافَتِهَا.", "الْجِسْمُ، الثِّيَابُ، الْقِسْمُ"),
        ("Trimestre 2", "٦. آدَابُ التَّحِيَّةِ", "أُفْشِي السَّلَامَ وَأَقُولُ: «السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ» عِنْدَمَا أَلْتَقِي بِغَيْرِي.", "مَا هِيَ تَحِيَّةُ الْإِسْلَامِ الْكَامِلَةُ؟", "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"),
        ("Trimestre 2", "٧. مَوْلِدُ نَبِيِّنَا مُحَمَّدٍ ﷺ", "وُلِدَ نَبِيُّنَا مُحَمَّدٌ ﷺ فِي مَكَّةَ الْمُكَرَّمَةِ يَوْمَ الْإِثْنَيْنِ ١٢ رَبِيعٍ الْأَوَّلِ. أُمُّهُ آمِنَةُ وَأَبُوهُ عَبْدُ اللَّهِ.", "أَيْنَ وُلِدَ النَّبِيُّ ﷺ وَمَا اسْمُ أُمِّهِ؟", "فِي مَكَّةَ؛ أُمُّهُ آمِنَةُ بِنْتُ وَهْبٍ"),
        ("Trimestre 2", "٨. قِصَّةُ نَبِيِّ اللَّهِ آدَمَ وَنُوحٍ عَلَيْهِمَا السَّلَامُ", "خَلَقَ اللَّهُ آدَمَ عَلَيْهِ السَّلَامُ أَوَّلَ الْبَشَرِ، وَأَرْسَلَ نُوحًا عَلَيْهِ السَّلَامُ لِيَدْعُوَ قَوْمَهُ إِلَى عِبَادَةِ اللَّهِ وَحْدَهُ.", "مَنْ أَوَّلُ الْبَشَرِ الَّذِينَ خَلَقَهُمُ اللَّهُ؟", "آدَمُ عَلَيْهِ السَّلَامُ"),
        ("Trimestre 3", "٩. الرِّفْقُ بِالْحَيَوَانِ وَالنَّبَاتِ", "نَرْحَمُ الْحَيَوَانَاتِ وَلَا نُؤْذِيهَا، وَنَسْقِي النَّبَاتَاتِ فِي الْحَدِيقَةِ.", "كَيْفَ نَتَعَامَلُ مَعَ الْقِطَطِ وَالْعَصَافِيرِ؟", "بِالرَّحْمَةِ وَالرِّفْقِ وَإِطْعَامِهَا"),
        ("Trimestre 3", "١٠. أَتَعَرَّفُ عَلَى هُوِيَّتِي وَعَلَمِي (مَدَنِيَّةٌ)", "اِسْمِي وَطَنِي الْجَزَائِرُ. عَلَمُنَا أَخْضَرُ وَأَبْيَضُ وَفِيهِ نَجْمَةٌ وَهِلَالٌ أَحْمَرَانِ.", "مَا هِيَ أَلْوَانُ الْعَلَمِ الْوَطَنِيِّ الْجَزَائِرِيِّ؟", "الْأَخْضَرُ وَالْأَبْيَضُ وَالْأَحْمَرُ"),
        ("Trimestre 3", "١١. أَحْتَرِمُ مُعَلِّمِي وَأَصْدِقَائِي (مَدَنِيَّةٌ)", "أَسْتَمِعُ لِشَرْحِ الْمُعَلِّمَةِ بِانْتِبَاهٍ وَأَتَعَاوَنُ مَعَ زُمَلَائِي فِي الْقِسْمِ.", "كَيْفَ تَتَصَرَّفُ دَاخِلَ الْقِسْمِ؟", "أَجْلِسُ بِهُدُوءٍ وَأَرْفَعُ يَدِي قَبْلَ الْكَلَامِ"),
        ("Trimestre 3", "١٢. النِّظَامُ فِي الطَّرِيقِ وَالْمَدْرَسَةِ (مَدَنِيَّةٌ)", "أَعْبُرُ الطَّرِيقَ مِنْ مَمَرِّ الرَّاجِلِينَ وَأَحْتَرِمُ إِشَارَاتِ الْمُرُورِ.", "مِنْ أَيْنَ نَعْبُرُ الطَّرِيقَ بِأَمَانٍ؟", "مِنْ مَمَرِّ الرَّاجِلِينَ"),
    ]
    for trim, title, summary, q, a in lessons:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="tip-box ar" dir="rtl" style="text-align:right; font-size:12pt; line-height:2.15; color:#000;">{html.escape(summary)}</div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right; margin-top:4mm;"><div class="ex-head"><span class="ex-num">تَمْرِينٌ</span></div><p class="ar" style="color:#000; font-size:11.5pt;">{html.escape(q)}</p><div class="work-area" style="min-height:34mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("إِسْلَامِيَّةٌ وَمَدَنِيَّةٌ · 1AP", trim, body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 4. 4 Évaluations T1-T3
    pg_eval = pg
    evals = [
        ("Trimestre 1", "تَقْوِيمُ الْفَصْلِ الْأَوَّلِ", "١) أَكْمِلْ أَرْكَانَ الْإِسْلَامِ : الشَّهَادَتَانِ، ______، الزَّكَاةُ، ______، الْحَجُّ. ٢) مَاذَا نَقُولُ قَبْلَ الْأَكْلِ؟", "الصَّلَاةُ، صَوْمُ رَمَضَانَ | بِسْمِ اللَّهِ"),
        ("Trimestre 2", "تَقْوِيمُ الْفَصْلِ الثَّانِي", "١) مَا هِيَ تَحِيَّةُ الْإِسْلَامِ؟ ٢) أَيْنَ وُلِدَ النَّبِيُّ مُحَمَّدٌ ﷺ؟", "السَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ | مَكَّةُ"),
        ("Trimestre 3", "تَقْوِيمُ الْفَصْلِ الثَّالِثِ", "١) اذْكُرْ أَلْوَانَ الْعَلَمِ الْجَزَائِرِيِّ. ٢) مِنَ أَيْنَ يَعْبُرُ التِّلْمِيذُ الطَّرِيقَ؟", "الأخضر والأبيض والأحمر | مَمَرُّ الرَّاجِلِينَ"),
        ("Trimestre 3", "الِاخْتِبَارُ الشَّامِلُ (١ ابْتِدَائِيّ)", "١) أَكْمِلْ : قُلْ هُوَ اللَّهُ ______. ٢) كَيْفَ نُعَامِلُ الْحَيَوَانَ وَالْوَالِدَيْنِ؟", "أَحَدٌ | نَرْحَمُ الْحَيَوَانَ وَنُطِيعُ الْوَالِدَيْنِ"),
    ]
    for trim, title, q, a in evals:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right;"><div class="ex-head"><span class="ex-num">اِخْتِبَارٌ تَقْوِيمِيٌّ</span><span class="ex-pts">١٠ ن</span></div><p class="ar" style="color:#000; font-size:12pt; line-height:2.2;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("تَقْوِيمَاتٌ · 1AP", trim, body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 5. Corrigés paginés (14 max)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card" dir="rtl" style="text-align:right;"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · التَّصْحِيحِ · 1AP TOME 4", "التَّصْحِيحُ", f'<div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">دَفْتَرُ التَّصْحِيحِ ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title ar" dir="rtl">فَهْرَسُ الْجُزْءِ الرَّابِعِ (١ ابْتِدَائِيّ)</h2>
    <div class="toc-group" dir="rtl">
      <div class="toc-row"><span>١. سُوَرُ الْقُرْآنِ كَامِلَةً (الْفَاتِحَةُ، النَّاسُ، الْفَلَقُ، الْإِخْلَاصُ، الْكَوْثَرُ، النَّصْرُ)</span><span class="toc-pg">ص {pg_quran}</span></div>
      <div class="toc-row"><span>٢. تَمَارِينُ الْقُرْآنِ الْكَرِيمِ (٤ بِطَاقَاتٍ)</span><span class="toc-pg">ص {pg_qex}</span></div>
      <div class="toc-row"><span>٣. دُرُوسُ التَّرْبِيَةِ الْإِسْلَامِيَّةِ وَالْمَدَنِيَّةِ (١٢ دَرْسًا)</span><span class="toc-pg">ص {pg_lessons}</span></div>
      <div class="toc-row"><span>٤. التَّقْوِيمَاتُ الْفَصْلِيَّةُ وَالِاخْتِبَارُ الشَّامِلُ (٤ نَمَاذِجَ)</span><span class="toc-pg">ص {pg_eval}</span></div>
      <div class="toc-row"><span>٥. دَفْتَرُ التَّصْحِيحِ الْكَامِلُ</span><span class="toc-pg">ص {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("الْفَهْرَسُ · 1AP", "١ ابْتِدَائِيّ", toc, 2)

    full_html = f"""<!DOCTYPE html><html lang="ar"><head><meta charset="utf-8" /><title>Tome 4 (1AP) - Islam & Civique</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>"""
    html_out = out_dir / "tome4_1ap.html"
    pdf_out = out_dir / "Tome4_1AP_Mon_Islam_et_education_civique.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
