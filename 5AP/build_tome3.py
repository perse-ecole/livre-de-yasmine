"""Générateur complet du Tome 3 (5AP) : Arabe (programme officiel الجيل الثاني 5AP + تقييم المكتسبات) & Let's Go 5."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome3_extra import STORIES_5AP_AR_EXTRA  # noqa: E402


def build_extra_ar_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """صفحتان للقصة العربية المتصلة (٥ ابتدائي) + صفحة تمارين الفهم والإعراب."""
    all_paras = [p.strip() for p in st["text"].split("\n\n") if p.strip()]
    mid = max(1, (len(all_paras) + 1) // 2)
    p1_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:12.8pt; line-height:2.05; margin-bottom:2.6mm; text-align:right;">{p}</p>' for p in all_paras[:mid])
    p2_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:12.8pt; line-height:2.05; margin-bottom:2.6mm; text-align:right;">{p}</p>' for p in all_paras[mid:])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm; direction:rtl;">
      <div class="story-banner-img" style="width:42mm; height:56mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta" style="text-align:right;">
        <h2 class="ar" dir="rtl" style="font-size:17pt;">{st['title']}</h2>
        <div style="font-size:10.5pt; color:var(--text-muted);">مُطَالَعَةٌ مُوَجَّهَةٌ · السَّنَةُ الْخَامِسَةُ ابْتِدَائِيّ</div>
      </div>
    </div>
    <div class="ar-story-box" dir="rtl" style="flex:1;">{p1_paras}</div>
    """
    p1 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · ٥ ابْتِدَائِيّ", "مُطَالَعَةٌ (١/٣)", p1_body, start_pg)

    p2_img_uri = st["img"].replace(".jpg", "_p2.jpg")
    p2_read_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" dir="rtl">{st['title']} — تَتِمَّةُ الْقِصَّةِ</h2></div>
    <div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); margin-bottom:3mm;"><img src="{p2_img_uri}" alt="{html.escape(st['title'])} — تابع" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
    <div class="ar-story-box" dir="rtl" style="flex:1;">{p2_paras}</div>
    """
    p2_read = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · تَتِمَّةُ الْقِصَّةِ", "مُطَالَعَةٌ (٢/٣)", p2_read_body, start_pg + 1)

    vocab_html = "".join(
        f'<div class="lex-item" style="direction:rtl; text-align:right;"><span class="ar" dir="rtl" style="font-size:11.5pt; color:var(--tome-primary); font-weight:700;">{ar}</span><br/><small>{html.escape(fr)}</small></div>'
        for ar, fr in st["vocab"]
    )
    qs_html = "".join(
        f'<div style="margin-bottom:2.4mm; direction:rtl; text-align:right;" class="ar"><b>{i}.</b> {q}<div class="work-area" style="min-height:13mm; margin-top:1mm;"></div></div>'
        for i, (q, _) in enumerate(st["questions"], 1)
    )
    p3_body = f"""
    <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar" dir="rtl">{st['title']} — التَّمَارِينُ</h2></div>
    <div class="lexicon-box" style="direction:rtl; text-align:right; margin-bottom:3mm;">
      <div class="lexicon-title ar" dir="rtl">الْمُفْرَدَاتُ الْأَسَاسِيَّةُ</div>
      <div class="lexicon-grid">{vocab_html}</div>
    </div>
    <div class="ex-card" style="direction:rtl; text-align:right;">
      <div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne ar" dir="rtl">أَسْئِلَةُ الْفَهْمِ</span></div>
      {qs_html}
    </div>
    <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">٢</span><span class="ex-consigne ar" dir="rtl">الْقَوَاعِدُ وَالْإِعْرَابُ (٥ ابْتِدَائِيّ) : {st['lang_q']}</span></div>
      <div class="work-area" style="min-height:16mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
    </div>
    """
    p3 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · التَّمَارِينُ", "تَمَارِينُ (٣/٣)", p3_body, start_pg + 2)
    ans = " | ".join(f"س{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | إعراب/قواعد: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (ص {start_pg+2})", ans)


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome3">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 5AP · Tome 3</span><span class="page-num">{page_num}</span></div>
    </section>
    """


AR_LESSONS_5AP = [
    ("الْفَصْلُ ١", "النَّكِرَةُ وَالْمَعْرِفَةُ", "صَنِّفْ: كِتَابٌ · الْكِتَابُ · يَاسْمِينُ · هَذَا · مَدْرَسَةٌ.", "نكرة: كتاب، مدرسة | معرفة: الكتاب، ياسمين، هذا"),
    ("الْفَصْلُ ١", "أَنْوَاعُ الْخَبَرِ (مُفْرَدٌ، جُمْلَةٌ، شِبْهُ جُمْلَةٍ)", "حَدِّدْ نَوْعَ الْخَبَرِ: الْعِلْمُ نُورٌ · الطَّائِرُ يُغَرِّدُ · الْكِتَابُ فَوْقَ الطَّاوِلَةِ.", "مفرد · جملة فعلية · شبه جملة"),
    ("الْفَصْلُ ١", "الْمَفْعُولُ الْمُطْلَقُ وَالْمَفْعُولُ لِأَجْلِهِ", "أَعْرِبْ: اجْتَهَدَ التِّلْمِيذُ اجْتِهَادًا رَغْبَةً فِي النَّجَاحِ.", "اجتهادًا: مفعول مطلق | رغبةً: مفعول لأجله"),
    ("الْفَصْلُ ١", "الْحَالُ وَالتَّمْيِيزُ", "عَيِّنِ الْحَالَ: عَادَ التِّلْمِيذُ إِلَى بَيْتِهِ مَسْرُورًا.", "مَسْرُورًا: حال منصوبة"),
    ("الْفَصْلُ ٢", "الْأَفْعَالُ الْخَمْسَةُ وَإِعْرَابُهَا", "أَعْرِبْ: التَّلَامِيذُ يَجْتَهِدُونَ · لَمْ يَتَأَخَّرُوا.", "يجتهدون: ثبوت النون | يتأخروا: حذف النون"),
    ("الْفَصْلُ ٢", "الْأَسْمَاءُ الْخَمْسَةُ (أَبٌ، أَخٌ، حَمٌ، فُو، ذُو)", "أَكْمِلْ: جَاءَ أَبُو__ · رَأَيْتُ أَبَا__ · سَلَّمْتُ عَلَى أَبِي__.", "أبوك · أباك · أبيك"),
    ("الْفَصْلُ ٢", "الْفِعْلُ الصَّحِيحُ وَالْفِعْلُ الْمُعْتَلُّ", "صَنِّفْ: كَتَبَ · وَعَدَ · قَالَ · سَعَى · سَأَلَ.", "صحيح: كتب، سأل | معتل: وعد (مثال)، قال (أجوف)، سعى (ناقص)"),
    ("الْفَصْلُ ٢", "الْمُجَرَّدُ وَالْمَزِيدُ مِنَ الْأَفْعَالِ", "جَرِّدِ الْأَفْعَالَ: اسْتَخْرَجَ · أَكْرَمَ · تَعَاوَنَ.", "خرج · كرم · عون"),
    ("الْفَصْلُ ٣", "الِاسْمُ الْمَقْصُورُ وَالْمَنْقُوصُ وَالْمَمْدُودُ", "صَنِّفْ: الْفَتَى · الْقَاضِي · السَّمَاءُ.", "مقصور: الفتى | منقوص: القاضي | ممدود: السماء"),
    ("الْفَصْلُ ٣", "أُسْلُوبُ التَّعَجُّبِ وَأُسْلُوبُ الشَّرْطِ", "تَعَجَّبْ مِنْ جَمَالِ الْجَزَائِرِ، وَكَوِّنْ جُمْلَةَ شَرْطٍ بِـ (مَنْ).", "مَا أَجْمَلَ الْجَزَائِرَ! · مَنْ يَجْتَهِدْ يَنْجَحْ."),
    ("الْفَصْلُ ٣", "نَمُوذَجُ تَقْيِيمِ الْمُكْتَسَبَاتِ (الْبِنَاءُ اللُّغَوِيُّ)", "أَعْرِبْ مَا تَحْتَهُ خَطٌّ: «إِنَّ الْمُجْتَهِدِينَ نَاجِحُونَ».", "المجتهدين: اسم إن منصوب بالياء | ناجحون: خبر إن مرفوع بالواو"),
    ("الْفَصْلُ ٣", "الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ (٥ ابْتِدَائِيّ)", "اُكْتُبْ نَصًّا مِنْ ٨ أَسْطُرٍ عَنْ أَهَمِّيَّةِ الْعِلْمِ وَدَوْرِهِ فِي بِنَاءِ الْوَطَنِ.", "تَعْبِيرٌ حُرٌّ"),
]

EN_LESSONS_5AP = [
    ("Trimestre 1", "Let's Go 5 · Past Continuous (was/were + -ing)", "Complete: Yesterday at 5 PM, I (read) ___ a book while Sami (draw) ___.", "was reading · was drawing"),
    ("Trimestre 1", "Let's Go 5 · Modal Verbs (should / shouldn't / must)", "Complete: We ___ respect our teachers. You ___ waste water.", "must/should · shouldn't"),
    ("Trimestre 2", "Let's Go 5 · Future with 'Will' & Predictions", "Answer: What will you do when you go to middle school (CEM)?", "I will study hard and make new friends."),
    ("Trimestre 2", "Let's Go 5 · Comparatives & Superlatives (more / most)", "Complete: Reading is (interesting) ___ than watching TV.", "more interesting"),
    ("Trimestre 3", "Let's Go 5 · Environmental Protection Project", "Write 4 sentences on how to keep our school and city clean.", "free answer"),
    ("Trimestre 3", "Let's Go 5 · Final Review & Mini-Essay", "Introduce yourself, your family, your country Algeria, and your dream job.", "free answer"),
]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome3">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 3 · 5AP · ARABE (تقييم المكتسبات) & LET'S GO 5</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Arabe Officiel 5AP & Anglais (Let's Go 5)</h2>
        <div class="cover-badges"><span class="badge">Programme Officiel 5AP</span><span class="badge">Anglais : Let's Go 5</span><span class="badge badge-accent">تقييم المكتسبات & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_5AP/cover_tome3.jpg" alt="Couverture 5AP Tome 3" /></div>
        <p class="cover-desc">12 fiches officielles d'arabe 5AP (préparation تقييم المكتسبات), 6 fiches Let's Go 5 et corrigés complets.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>5e Année Primaire (5AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_ar_lib = pg
    for st in STORIES_5AP_AR_EXTRA:
        sp, sa = build_extra_ar_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_ar = pg
    for idx, (trim, title, q, a) in enumerate(AR_LESSONS_5AP):
        body = f"""<div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar">بِطَاقَةُ {idx+1} — {title}</h2></div><div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;"><div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne ar" style="font-size:12pt;">{html.escape(q)}</span></div><div class="work-area" style="min-height:48mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div></div>"""
        pages.append(make_page("قَوَاعِدُ اللُّغَةِ الْعَرَبِيَّةِ · ٥ ابْتِدَائِيّ", trim, body, pg))
        all_answers.append((f"عَرَبِيَّة ٥ {idx+1} (ص {pg})", a))
        pg += 1

    pg_en = pg
    for idx, (trim, title, q, a) in enumerate(EN_LESSONS_5AP):
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div><div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:48mm;">Answer:</div></div>"""
        pages.append(make_page("ENGLISH WORKSHOP · LET'S GO 5", trim, body, pg))
        all_answers.append((f"Let's Go 5 #{idx+1} (p.{pg})", a))
        pg += 1

    from banque_sujets import build_arabe_anglais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_arabe_anglais_devoirs("5AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_ar_en, upgrade_writing_rulings
    pg_lot2 = pg
    d3_pages, d3_ans, pg = build_dictees_ar_en("5AP", pg)
    pages.extend(d3_pages)
    all_answers.extend(d3_ans)

    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i:i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 5AP TOME 3", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "5AP · Tome 3", f'<h2 class="toc-title">Sommaire — Tome 3 (5AP)</h2><div class="toc-group"><div class="toc-row"><span>20 récits arabes 5AP (تقييم المكتسبات &amp; تمارين)</span><span class="toc-pg">p. {pg_ar_lib}</span></div><div class="toc-row"><span>12 fiches officielles Arabe 5AP (تقييم المكتسبات)</span><span class="toc-pg">p. {pg_ar}</span></div><div class="toc-row"><span>6 fiches English Workshop (Let\'s Go 5)</span><span class="toc-pg">p. {pg_en}</span></div><div class="toc-row"><span>6 Devoirs Arabe + 3 Tests Anglais (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div><div class="toc-row"><span>6 Dictées Arabe &amp; Anglais (interlignes T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div><div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div></div>', 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 3 (5AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>""")
    out_dir = ROOT / "5AP"
    html_out = out_dir / "tome3_5ap.html"
    pdf_out = out_dir / "Tome3_5AP_Arabe_et_Anglais.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
