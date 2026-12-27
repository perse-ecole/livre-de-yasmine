"""Générateur complet du Tome 3 (1AP) : Arabe 1AP (28 lettres vocalisées, récits, devoirs) & Anglais Let's Go 1."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome3">
      <div class="page-header"><span class="page-kicker">{html.escape(kicker)}</span><span class="page-trimestre-pill">{html.escape(pill)}</span></div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body_html}</div>
      <div class="page-footer"><span>La Collection de Yasmine · 1AP · Tome 3</span><span class="page-num">{page_num}</span></div>
    </section>
    """


def ar_line(syl: str) -> str:
    return f"""
    <div dir="rtl" style="border:1.5px solid #000000; border-radius:6px; padding:2.5mm 4mm; margin:2mm 0; text-align:right; background:repeating-linear-gradient(to bottom, transparent 0, transparent 6mm, #e2e8f0 6mm, #e2e8f0 6.5mm);">
      <span class="ar" style="color:#000000; font-size:18pt; font-weight:800;">{html.escape(syl)}</span>
      <span class="ar" style="color:#94a3b8; font-size:18pt; margin-right:8mm; letter-spacing:3mm;">{html.escape((syl + "   ") * 2)}</span>
    </div>
    """


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_dir.mkdir(parents=True, exist_ok=True)
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome3">
      <div class="cover-top">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <p class="cover-subtitle">Arabe 1AP (100 % vocalisé) &amp; Anglais (Let's Go 1)</p>
        <div class="cover-badges"><span class="badge">الْحُرُوفُ الْعَرَبِيَّةُ (٢٨)</span><span class="badge">Anglais : Let's Go 1</span><span class="badge">Lecture &amp; Exercices</span></div>
      </div>
      <div class="cover-art-wrap" style="display:flex; align-items:center; justify-content:center; padding:4mm 0;">
        <div class="cover-art-frame" style="margin:0 auto;">
          <img src="../assets/illustrations_1AP/cover_tome3.jpg" alt="Yasmine 1AP Tome 3" />
        </div>
      </div>
      </div>
      <div class="cover-bottom">
        <p class="cover-desc">Lectures en arabe, découvertes en anglais et jolis exercices d'écriture pour grandir en deux langues.</p>
        <p class="cover-footer-line">La Collection de Yasmine · 1ère Année Primaire (1AP) · Tome 3</p>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")
    pg = 3

    # 1. Les 28 lettres arabes (14 fiches, 2 lettres par fiche)
    pg_letters = pg
    letters = [
        ("Trimestre 1", "مَ · مُ · مِ  |  بَ · بُ · بِ", "الْمِيمُ (م) وَالْبَاءُ (ب)", "أَكْمِلْ بِـ (م) أَوْ (ب) : __دْرَسَة · __يْت · قَلَ__ · كِتَا__", "مَدْرَسَة، بَيْت، قَلَم، كِتَاب"),
        ("Trimestre 1", "رَ · رُ · رِ  |  لَ · لُ · لِ", "الرَّاءُ (ر) وَاللَّامُ (ل)", "أَكْمِلْ بِـ (ر) أَوْ (ل) : __سُول · قَ__م · __بَن · نُـو__", "رَسُول، قَلَم، لَبَن، نُور"),
        ("Trimestre 1", "تَ · تُ · تِ  |  دَ · دُ · دِ", "التَّاءُ (ت) وَالدَّالُ (د)", "صَنِّفْ : تُفَّاحَة · دَرْس · بَيْت · أَسَد", "ت: تفاحة، بيت | د: درس، أسد"),
        ("Trimestre 1", "نَ · نُ · نِ  |  سَ · سُ · سِ", "النُّونُ (ن) وَالسِّينُ (س)", "رَتِّبِ الْحُرُوفَ : ب - ن - ع ← ______ | م - س - ا ← ______", "عِنَب ; اِسْم"),
        ("Trimestre 2", "جَ · جُ · جِ  |  حَ · حُ · حِ", "الْجِيمُ (ج) وَالْحَاءُ (ح)", "أَكْمِلْ : __مَل · __لِيب · شَ__رَة · بَ__ر", "جَمَل، حَلِيب، شَجَرَة، بَحْر"),
        ("Trimestre 2", "خَ · خُ · خِ  |  عَ · عُ · عِ", "الْخَاءُ (خ) وَالْعَيْنُ (ع)", "اِخْتَرْ : (خُبْز / عُبْز) · (عِلْم / خِلْم)", "خُبْز ; عِلْم"),
        ("Trimestre 2", "غَ · غُ · غِ  |  فَ · فُ · فِ", "الْغَيْنُ (غ) وَالْفَاءُ (ف)", "أَكْمِلْ : __زَال · __رَاشَة · __يْمَة · مِفْـتَاح", "غَزَال، فَرَاشَة، غَيْمَة"),
        ("Trimestre 2", "قَ · قُ · قِ  |  كَ · كُ · كِ", "الْقَافُ (ق) وَالْكَافُ (ك)", "أَكْمِلْ بِـ (ق) أَوْ (ك) : __مَر · __تَاب · صَدِيـ__ · سَمَـ__", "قَمَر، كِتَاب، صَدِيق، سَمَك"),
        ("Trimestre 2", "شَ · شُ · شِ  |  صَ · صُ · صِ", "الشِّينُ (ش) وَالصَّادُ (ص)", "أَكْمِلْ : __مْس · __قْر · __جَرَة · عُ__فُور", "شَمْس، صَقْر، شَجَرَة، عُصْفُور"),
        ("Trimestre 3", "ضَ · ضُ · ضِ  |  طَ · طُ · طِ", "الضَّادُ (ض) وَالطَّاءُ (ط)", "أَكْمِلْ : __فْدَع · __ائِرَة · أَرْ__ · قِـ__", "ضِفْدَع، طَائِرَة، أَرْض، قِطّ"),
        ("Trimestre 3", "ظَ · ظُ · ظِ  |  ذَ · ذُ · ذِ", "الظَّاءُ (ظ) وَالذَّالُ (ذ)", "أَكْمِلْ : __بْي · __ئْب · نَـ__افَة · تِلْمِيـ__", "ظَبْي، ذِئْب، نَظَافَة، تِلْمِيذ"),
        ("Trimestre 3", "زَ · زُ · زِ  |  ثَ · ثُ · ثِ", "الزَّايُ (ز) وَالثَّاءُ (ث)", "أَكْمِلْ : __هْرَة · __عْلَب · __يْتُون · مُثَلَّـ__", "زَهْرَة، ثَعْلَب، زَيْتُون، مُثَلَّث"),
        ("Trimestre 3", "هَـ · هُـ · هِـ  |  وَ · وُ · وِ", "الْهَاءُ (هـ) وَالْوَاوُ (و)", "أَكْمِلْ : __لَال · __رْدَة · نَـ__ر · دَلْـ__", "هِلَال، وَرْدَة، نَهْر، دَلْو"),
        ("Trimestre 3", "أَ · أُ · إِ  |  يَ · يُ · يِ", "الْأَلِفُ (أ) وَالْيَاءُ (ي)", "أَكْمِلْ : __سَد · __د · أَرْنَـب · يَاسْمِيـن", "أَسَد، يَد"),
    ]
    for trim, syl, title, q, a in letters:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="ex-card" dir="rtl">{ar_line(syl)}{ar_line(syl)}</div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right;"><div class="ex-head"><span class="ex-num">تَمْرِينٌ تَطْبِيقِيٌّ</span></div><p class="ar" style="color:#000; font-size:12pt;">{html.escape(q)}</p><div class="work-area" style="min-height:22mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("الْحُرُوفُ الْعَرَبِيَّةُ · 1AP", trim, body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 2. 6 Mini-récits arabes 1AP + 6 Devoirs Arabe T1-T3
    pg_ar_recits = pg
    ar_stories = [
        ("Trimestre 1", "١. مَدْرَسَتِي الْجَمِيلَةُ", "دَخَلَتْ يَاسْمِينُ الْقِسْمَ بِفَرَحٍ. سَلَّمَتْ عَلَى الْمُعَلِّمَةِ وَالْأَصْدِقَاءِ، ثُمَّ فَتَحَتْ كِتَابَ الْقِرَاءَةِ.", "عَلَى مَنْ سَلَّمَتْ يَاسْمِينُ؟", "عَلَى الْمُعَلِّمَةِ وَالْأَصْدِقَاءِ"),
        ("Trimestre 1", "٢. عَائِلَتِي السَّعِيدَةُ", "أَبِي يَعْمَلُ فِي الْحَقْلِ وَأُمِّي تُحَضِّرُ الْفَطُورَ. نَحْنُ نَتَعَاوَنُ فِي الْبَيْتِ بِحُبٍّ وَنِظَامٍ.", "أَيْنَ يَعْمَلُ الْأَبُ؟", "فِي الْحَقْلِ"),
        ("Trimestre 2", "٣. نَظَافَةُ الْحَيِّ", "نَظَّفَ أَمِينُ وَرِفَاقُهُ سَاحَةَ الْحَيِّ وَغَرَسُوا أَشْجَارَ الزَّيْتُونِ الصَّغِيرَةَ.", "مَاذَا غَرَسَ الْأَطْفَالُ؟", "أَشْجَارَ الزَّيْتُونِ"),
        ("Trimestre 2", "٤. الْغَذَاءُ الصِّحِّيُّ", "تَأْكُلُ يَاسْمِينُ التُّفَّاحَ وَالْخُضَرَ وَتَشْرَبُ الْحَلِيبَ الطَّازَجَ كُلَّ صَبَاحٍ.", "مَاذَا تَشْرَبُ يَاسْمِينُ كُلَّ صَبَاحٍ؟", "الْحَلِيبَ الطَّازَجَ"),
        ("Trimestre 3", "٥. فِي الْمَزْرَعَةِ", "شَاهَدَتْ يَاسْمِينُ فِي مَزْرَعَةِ جَدِّهَا الْخَرُوفَ الْأَبْيَضَ وَالدَّجَاجَ وَالْعَصَافِيرَ.", "أَيْنَ شَاهَدَتْ يَاسْمِينُ الْخَرُوفَ؟", "فِي مَزْرَعَةِ جَدِّهَا"),
        ("Trimestre 3", "٦. عُطْلَةُ الصَّيْفِ", "نَجَحَتْ يَاسْمِينُ فِي السَّنَةِ الْأُولَى ابْتِدَائِيّ! فَرِحَتِ الْعَائِلَةُ كَثِيرًا وَقَالَتْ: إِلَى السَّنَةِ الثَّانِيَةِ!", "لِمَاذَا فَرِحَتِ الْعَائِلَةُ؟", "لِأَنَّ يَاسْمِينَ نَجَحَتْ"),
    ]
    ar_imgs = [
        "ar_1ap_01_ecole.jpg", "ar_1ap_02_famille.jpg", "ar_1ap_03_quartier.jpg",
        "ar_1ap_04_sante.jpg", "ar_1ap_05_ferme.jpg", "ar_1ap_06_ete.jpg",
    ]
    for idx_r, (trim, title, txt, q, a) in enumerate(ar_stories):
        img_fn = ar_imgs[idx_r]
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div style="display:flex; gap:5mm; align-items:center; direction:rtl; margin-bottom:2mm;">
          <div style="width:48mm; height:64mm; flex-shrink:0; border-radius:10px; overflow:hidden; border:1.5px solid #bfe3d7; background:#fff;"><img src="../assets/illustrations_1AP/lectures/{img_fn}" alt="{html.escape(title)}" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
          <div class="tip-box ar" dir="rtl" style="flex:1; text-align:right; font-size:13pt; line-height:2.2; color:#000; padding:5mm; margin:0;">{html.escape(txt)}</div>
        </div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right; margin-top:4mm;">
          <div class="ex-head"><span class="ex-num">فَهْمُ النَّصِّ وَالْإِمْلَاءُ</span></div>
          <p class="ar" style="color:#000; font-size:12pt;"><strong>١. {html.escape(q)}</strong></p>
          <div class="work-area" style="min-height:18mm; border-color:#000; margin-bottom:4mm;"></div>
          <p class="ar" style="color:#000; font-size:12pt;"><strong>٢. اُكْتُبْ جُمْلَةً مِنَ النَّصِّ بِخَطٍّ جَمِيلٍ :</strong></p>
          <div class="work-area" style="min-height:18mm; border-color:#000;"></div>
        </div>
        """
        pages.append(make_page("قِرَاءَةٌ مَشْكُولَةٌ · 1AP", trim, body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 3. 6 Devoirs Arabe 1AP (T1-T3)
    pg_ar_dev = pg
    ar_devs = [
        ("Trimestre 1", "فَرْضُ الْعَرَبِيَّةِ (ف ١)", "١) حَوِّطْ حَرْفَ (م) : قَلَم · مَدْرَسَة · بَيْت · مُعَلِّم  |  ٢) رَتِّبْ : بَ - ا - بٌ ← ______", "قلم، مدرسة، معلم | بَابٌ"),
        ("Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ", "١) أَكْمِلْ بِالْمَدِّ (ا / و / ي) : كِتَــ__ب · نُــ__ر · تِـيـ__ن  |  ٢) حَوِّطْ حَرْفَ (ب) فِي كَلِمَةِ : بَابٌ", "كِتَاب، نُور، تِين | بَ، بٌ"),
        ("Trimestre 2", "فَرْضُ الْعَرَبِيَّةِ (ف ٢)", "١) أَكْمِلْ بِـ «هَذَا» أَوْ «هَذِهِ» : ____ قَلَمٌ · ____ شَجَرَةٌ  |  ٢) ضَعْ تَنْوِينًا (ٌ) : وَلَد__ · بِنْت__", "هَذَا، هَذِهِ | وَلَدٌ، بِنْتٌ"),
        ("Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي", "١) اِسْتَخْرِجْ كَلِمَةً بِهَا (لْ) قَمَرِيَّة وَأُخْرَى شَمْسِيَّة : الْقَمَرُ · الشَّمْسُ", "القمر (قمرية)؛ الشمس (شمسية)"),
        ("Trimestre 3", "فَرْضُ الْعَرَبِيَّةِ (ف ٣)", "١) حَوِّلْ إِلَى الْمُؤَنَّثِ : مُعَلِّمٌ ← ______ · تِلْمِيذٌ ← ______  |  ٢) رَتِّبْ : تَقْرَأُ - يَاسْمِينُ - كِتَابًا", "مُعَلِّمَةٌ، تِلْمِيذَةٌ | تَقْرَأُ يَاسْمِينُ كِتَابًا"),
        ("Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ", "١) أَكْمِلْ بِـ (ة) أَوْ (ت) : مَدْرَسَــ__ · بَيْــ__  |  ٢) اُكْتُبْ جُمْلَةً تُعَبِّرُ عَنْ حُبِّكَ لِلْوَطَنِ", "مَدْرَسَةٌ، بَيْتٌ | أُحِبُّ وَطَنِي الْجَزَائِرَ"),
    ]
    for trim, title, q, a in ar_devs:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)} (1AP)</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right;"><div class="ex-head"><span class="ex-num">تَقْوِيمٌ فِي اللُّغَةِ الْعَرَبِيَّةِ</span><span class="ex-pts">١٠ ن</span></div><p class="ar" style="color:#000; font-size:12pt; line-height:2.2;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("فُرُوضٌ وَاخْتِبَارَاتٌ · 1AP", trim, body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    # 4. Anglais Let's Go 1 (6 fiches + 3 tests T1-T3)
    pg_en = pg
    en_1ap = [
        ("Trimestre 1", "Let's Go 1 · Unit 1: Hello & Greetings", "Trace and read: Hello! My name is Yasmine. What is your name?", "Hello! My name is..."),
        ("Trimestre 1", "Let's Go 1 · Unit 2: Numbers 1 to 10", "Count and write: 1 (one) · 2 (two) · 3 (____) · 5 (____) · 10 (____)", "three ; five ; ten"),
        ("Trimestre 2", "Let's Go 1 · Unit 3: Colors", "Match the colors: Red (أَحْمَرُ) · Blue (أَزْرَقُ) · Green (أَخْضَرُ) · Yellow (أَصْفَرُ)", "Red, Blue, Green, Yellow"),
        ("Trimestre 2", "Let's Go 1 · Unit 4: My Family", "Circle the family words: Mother · Father · Pen · Sister · Brother", "Mother, Father, Sister, Brother"),
        ("Trimestre 3", "Let's Go 1 · Unit 5: Classroom Objects", "Complete: It is a p__n. It is a b__ok. It is a b__g.", "pen ; book ; bag"),
        ("Trimestre 3", "Let's Go 1 · Unit 6: Animals", "Write the animal in English: قِطَّةٌ = ______ · عُصْفُورٌ = ______ · سَمَكَةٌ = ______", "Cat, Bird, Fish"),
        ("Trimestre 1", "English Test · Term 1 (1AP)", "1. Match: Hello! → (Goodbye / Hi!) | 2. Write number 4 = ____", "Hi! ; four"),
        ("Trimestre 2", "English Test · Term 2 (1AP)", "1. Color the sun: ____ (yellow/blue) | 2. Who is she? My m__ther.", "yellow ; mother"),
        ("Trimestre 3", "English Final Test · Term 3 (1AP)", "1. Complete: I have a red b__k. | 2. Write 2 animals in English:", "book ; cat, bird..."),
    ]
    for trim, title, q, a in en_1ap:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">English Activity (1AP)</span><span class="ex-pts">10 pts</span></div><p style="color:#000; font-size:11pt; line-height:1.8;">{html.escape(q)}</p><div class="work-area" style="min-height:48mm; border-color:#000;"></div></div>
        """
        pages.append(make_page("ENGLISH · LET'S GO 1", trim, body, pg))
        all_answers.append((f"{title} (p.{pg})", a))
        pg += 1

    from langues_lot2 import build_dictees_ar_en, upgrade_writing_rulings
    pg_lot2 = pg
    d3_pages, d3_ans, pg = build_dictees_ar_en("1AP", pg)
    pages.extend(d3_pages)
    all_answers.extend(d3_ans)

    # 5. Corrigés paginés (14 max)
    pg_ans = pg
    for i in range(0, len(all_answers), 14):
        chunk = all_answers[i : i + 14]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        pages.append(make_page("CORRIGÉS · 1AP TOME 3", "Corrigés", f'<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({i//14+1})</h2></div><div class="ans-grid">{cards}</div>', pg))
        pg += 1

    toc = f"""
    <h2 class="toc-title">Sommaire — Tome 3 (1AP)</h2>
    <div class="toc-group">
      <div class="toc-row"><span>1. Les 28 lettres arabes 100 % vocalisées (14 fiches T1–T3)</span><span class="toc-pg">p. {pg_letters}</span></div>
      <div class="toc-row"><span>2. 6 Mini-récits arabes vocalisés (1AP)</span><span class="toc-pg">p. {pg_ar_recits}</span></div>
      <div class="toc-row"><span>3. 6 Devoirs &amp; Compositions d'Arabe (T1–T3)</span><span class="toc-pg">p. {pg_ar_dev}</span></div>
      <div class="toc-row"><span>4. English Let's Go 1 (6 fiches + 3 Tests T1–T3)</span><span class="toc-pg">p. {pg_en}</span></div>
      <div class="toc-row"><span>5. 6 Dictées Arabe &amp; Anglais (interlignes T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
      <div class="toc-row"><span>6. Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "1AP · Tome 3", toc, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8" /><title>Tome 3 (1AP) - Arabe & Anglais</title><link rel="stylesheet" href="../generateur/styles.css" /></head><body><main>{"".join(pages)}</main></body></html>""")
    html_out = out_dir / "tome3_1ap.html"
    pdf_out = out_dir / "Tome3_1AP_Arabe_et_Anglais.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
