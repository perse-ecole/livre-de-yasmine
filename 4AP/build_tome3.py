"""Générateur complet du Tome 3 (4AP) : Arabe (programme officiel الجيل الثاني 4AP) & Anglais (Let's Go 4) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome3_extra import STORIES_4AP_AR_EXTRA  # noqa: E402


def build_extra_ar_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """صفحتان للقصة العربية المتصلة (٤ ابتدائي) + صفحة تمارين الفهم والإعراب."""
    all_paras = [p.strip() for p in st["text"].split("\n\n") if p.strip()]
    mid = max(1, (len(all_paras) + 1) // 2)
    p1_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:13pt; line-height:2.05; margin-bottom:2.8mm; text-align:right;">{p}</p>' for p in all_paras[:mid])
    p2_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:13pt; line-height:2.05; margin-bottom:2.8mm; text-align:right;">{p}</p>' for p in all_paras[mid:])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm; direction:rtl;">
      <div class="story-banner-img" style="width:42mm; height:56mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta" style="text-align:right;">
        <h2 class="ar" dir="rtl" style="font-size:17pt;">{st['title']}</h2>
        <div style="font-size:10.5pt; color:var(--text-muted);">مُطَالَعَةٌ مُوَجَّهَةٌ · السَّنَةُ الرَّابِعَةُ ابْتِدَائِيّ</div>
      </div>
    </div>
    <div class="ar-story-box" dir="rtl" style="flex:1;">{p1_paras}</div>
    """
    p1 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · ٤ ابْتِدَائِيّ", "مُطَالَعَةٌ (١/٣)", p1_body, start_pg)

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
      <div class="ex-head"><span class="ex-num">٢</span><span class="ex-consigne ar" dir="rtl">الْقَوَاعِدُ وَالْإِعْرَابُ (٤ ابْتِدَائِيّ) : {st['lang_q']}</span></div>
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
      <div class="page-footer"><span>La Collection de Yasmine · 4AP · Tome 3</span><span class="page-num">{page_num}</span></div>
    </section>
    """


AR_LESSONS_4AP = [
    ("الْفَصْلُ ١", "كَانَ وَأَخَوَاتُهَا (الأفعال الناقصة)", "أَدْخِلْ (كَانَ) أَوْ (أَصْبَحَ) عَلَى: الطَّقْسُ بَارِدٌ · التِّلْمِيذُ مُجْتَهِدٌ.", "كَانَ الطَّقْسُ بَارِدًا · أَصْبَحَ التِّلْمِيذُ مُجْتَهِدًا"),
    ("الْفَصْلُ ١", "إِنَّ وَأَخَوَاتُهَا (الحروف الناسخة)", "أَدْخِلْ (إِنَّ) عَلَى: الْعِلْمُ نَافِعٌ · الصِّدْقُ مُنْجٍ.", "إِنَّ الْعِلْمَ نَافِعٌ · إِنَّ الصِّدْقَ مُنْجٍ"),
    ("الْفَصْلُ ١", "الْمُضَافُ وَالْمُضَافُ إِلَيْهِ", "عَيِّنِ الْمُضَافَ إِلَيْهِ وَأَعْرِبْهُ: سَاحَةُ الْمَدْرَسَةِ وَاسِعَةٌ.", "الْمَدْرَسَةِ: مُضَافٌ إِلَيْهِ مَجْرُورٌ وَعَلَامَةُ جَرِّهِ الْكَسْرَةُ"),
    ("الْفَصْلُ ١", "الصِّفَةُ وَالْمَوْصُوفُ", "أَكْمِلْ بِصِفَةٍ مُطَابِقَةٍ: قَرَأْتُ كِتَابًا __ · سَلَّمْتُ عَلَى الْمُعَلِّمِ __.", "مُفِيدًا · الْفَاضِلِ"),
    ("الْفَصْلُ ٢", "أَنْوَاعُ الْجُمُوعِ وَإِعْرَابُهَا", "حَوِّلْ إِلَى جَمْعِ الْمُذَكَّرِ السَّالِمِ: الْمُهَنْدِسُ نَشِيطٌ.", "الْمُهَنْدِسُونَ نَشِيطُونَ"),
    ("الْفَصْلُ ٢", "الْفِعْلُ اللَّازِمُ وَالْفِعْلُ الْمُتَعَدِّي", "صَنِّفْ: نَامَ الطِّفْلُ · كَتَبَ سَامِي الدَّرْسَ.", "نام: لازم | كتب: متعدٍّ"),
    ("الْفَصْلُ ٢", "الْهَمْزَةُ الْمُتَوَسِّطَةُ (سُلَّمُ الْحَرَكَاتِ)", "عَلِّلْ كِتَابَةَ الْهَمْزَةِ فِي: بِئْرٌ · فُؤَادٌ · سَأَلَ.", "بِئْرٌ (مكسور ما قبلها) · فُؤَادٌ (مضموم ما قبلها) · سَأَلَ (مفتوحة بعد فتح)"),
    ("الْفَصْلُ ٢", "الْهَمْزَةُ الْمُتَطَرِّفَةُ", "أَكْمِلْ: سَمَا__ · شَاطِ__ · بَطُ__.", "سَمَاءٌ · شَاطِئٌ · بَطُؤَ"),
    ("الْفَصْلُ ٣", "الْأَلِفُ اللَّيِّنَةُ (المقصورة والممدودة)", "أَكْمِلْ بِـ (ى / ا): دَعَ__ · رَمَ__ · مَشَ__ · نَجَ__.", "دَعَا · رَمَى · مَشَى · نَجَا"),
    ("الْفَصْلُ ٣", "التَّاءُ الْمَفْتُوحَةُ وَالْمَرْبُوطَةُ (مع التعليل)", "لِمَاذَا كُتِبَتِ التَّاءُ مَفْتُوحَةً فِي (مُعَلِّمَاتٌ) وَمَرْبُوطَةً فِي (شَجَرَةٌ)؟", "معلمات: جمع مؤنث سالم | شجرة: اسم مفرد مؤنث"),
    ("الْفَصْلُ ٣", "نَمُوذَجُ إِعْرَابٍ تَطْبِيقِيٍّ (٤ ابْتِدَائِيّ)", "أَعْرِبْ: «يَحْتَرِمُ التِّلْمِيذُ الْمُعَلِّمَ».", "يحترم: فعل مضارع مرفوع | التلميذ: فاعل مرفوع | المعلم: مفعول به منصوب"),
    ("الْفَصْلُ ٣", "وَضْعِيَّةٌ إِدْمَاجِيَّةٌ (تَعْبِيرٌ كِتَابِيٌّ)", "اُكْتُبْ فَقْرَةً مِنْ ٦ أَسْطُرٍ عَنْ حِمَايَةِ الْبِيئَةِ وَنَظَافَةِ الْمَدِينَةِ.", "تَعْبِيرٌ حُرٌّ"),
]

EN_LESSONS_4AP = [
    ("Trimestre 1", "Let's Go 4 · Irregular Past Simple", "Write the past simple: go -> ___ · see -> ___ · eat -> ___ · buy -> ___", "went · saw · ate · bought"),
    ("Trimestre 1", "Let's Go 4 · Describing People & Adjectives", "Complete: She is tall and has ___ hair. He is very ___ (kind/helpful).", "curly/long · kind"),
    ("Trimestre 2", "Let's Go 4 · Adverbs of Manner (-ly)", "Change into adverbs: slow -> ___ · careful -> ___ · happy -> ___", "slowly · carefully · happily"),
    ("Trimestre 2", "Let's Go 4 · Have to / Has to (Obligations)", "Complete: I ___ to do my homework. Yasmine ___ to tidy her room.", "have · has"),
    ("Trimestre 3", "Let's Go 4 · Future Plans & Vacations", "Answer: What are you going to do this summer?", "I am going to visit my family / read books."),
    ("Trimestre 3", "Let's Go 4 · Reading & Writing a Short Story", "Write 5 sentences in the past simple about a trip you enjoyed.", "free answer"),
]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome3">
      <div class="cover-top-bar"><span>LA COLLECTION DE YASMINE</span><span>TOME 3 · 4AP · ARABE (الجيل الثاني) & LET'S GO 4</span></div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Arabe Officiel 4AP & Anglais (Let's Go 4)</h2>
        <div class="cover-badges"><span class="badge">Programme Officiel Arabe 4AP</span><span class="badge">Anglais : Let's Go 4</span><span class="badge badge-accent">الإعراب & Corrigés</span></div>
        <div class="cover-art-frame"><img src="../assets/illustrations_4AP/cover_tome3.jpg" alt="Couverture 4AP Tome 3" /></div>
        <p class="cover-desc">Lectures en arabe, découvertes en anglais et jolis exercices d'écriture pour grandir en deux langues.</p>
        <div class="owner-box"><span>Ce livre appartient à :</span><span class="owner-line"></span></div>
      </div>
      <div class="cover-footer"><span>4e Année Primaire (4AP) · Algérie</span><span>Format A4 · Édition Éducative</span></div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_ar_lib = pg
    for st in STORIES_4AP_AR_EXTRA:
        sp, sa = build_extra_ar_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_ar = pg
    for idx, (trim, title, q, a) in enumerate(AR_LESSONS_4AP):
        body = f"""
        <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar">بِطَاقَةُ {idx+1} — {title}</h2></div>
        <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne ar" style="font-size:12pt;">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:48mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
        </div>
        """
        pages.append(make_page("قَوَاعِدُ اللُّغَةِ الْعَرَبِيَّةِ · ٤ ابْتِدَائِيّ", trim, body, pg))
        all_answers.append((f"عَرَبِيَّة ٤ {idx+1} (ص {pg})", a))
        pg += 1

    pg_en = pg
    for idx, (trim, title, q, a) in enumerate(EN_LESSONS_4AP):
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:48mm;">Answer:</div></div>
        """
        pages.append(make_page("ENGLISH WORKSHOP · LET'S GO 4", trim, body, pg))
        all_answers.append((f"Let's Go 4 #{idx+1} (p.{pg})", a))
        pg += 1

    from banque_sujets import build_arabe_anglais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_arabe_anglais_devoirs("4AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_ar_en, upgrade_writing_rulings
    pg_lot2 = pg
    d3_pages, d3_ans, pg = build_dictees_ar_en("4AP", pg)
    pages.extend(d3_pages)
    all_answers.extend(d3_ans)

    pg_ans = pg
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 4AP TOME 3", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 3 (4AP)</h2>
    <div class="toc-group">
      <div class="toc-group-title"><span>Arabe 4AP & Anglais Let's Go 4</span><span>p. {pg_ar}</span></div>
      <div class="toc-row"><span>12 fiches officielles d'Arabe 4AP (كان وإن، المضاف إليه، الهمزات، الإعراب)</span><span class="toc-pg">p. {pg_ar}</span></div>
      <div class="toc-row"><span>6 fiches English Workshop (Let's Go 4)</span><span class="toc-pg">p. {pg_en}</span></div>
      <div class="toc-row"><span>6 Devoirs Arabe + 3 Tests Anglais (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>6 Dictées Arabe &amp; Anglais (interlignes T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "4AP · Tome 3", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 3 (4AP)</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body>{''.join(pages)}</body></html>""")
    out_dir = ROOT / "4AP"
    html_out = out_dir / "tome3_4ap.html"
    pdf_out = out_dir / "Tome3_4AP_Arabe_et_Anglais.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
