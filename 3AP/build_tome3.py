"""Générateur complet du Tome 3 (3AP) : Arabe (100% vocalisé) & Anglais (Let's Go 3) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome3_extra import STORIES_3AP_AR_EXTRA  # noqa: E402


def build_extra_ar_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """صفحتان للقصة العربية المتصلة (٣ ابتدائي) + صفحة تمارين الفهم والقواعد."""
    all_paras = [p.strip() for p in st["text"].split("\n\n") if p.strip()]
    mid = max(1, (len(all_paras) + 1) // 2)
    p1_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:13.2pt; line-height:2.05; margin-bottom:2.8mm; text-align:right;">{p}</p>' for p in all_paras[:mid])
    p2_paras = "".join(f'<p class="ar" dir="rtl" style="font-size:13.2pt; line-height:2.05; margin-bottom:2.8mm; text-align:right;">{p}</p>' for p in all_paras[mid:])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm; direction:rtl;">
      <div class="story-banner-img" style="width:42mm; height:56mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta" style="text-align:right;">
        <h2 class="ar" dir="rtl" style="font-size:17pt;">{st['title']}</h2>
        <div style="font-size:10.5pt; color:var(--text-muted);">مُطَالَعَةٌ مَشْكُولَةٌ · السَّنَةُ الثَّالِثَةُ ابْتِدَائِيّ</div>
      </div>
    </div>
    <div class="ar-story-box" dir="rtl" style="flex:1;">{p1_paras}</div>
    """
    p1 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · ٣ ابْتِدَائِيّ", "مُطَالَعَةٌ (١/٣)", p1_body, start_pg)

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
      <div class="ex-head"><span class="ex-num">٢</span><span class="ex-consigne ar" dir="rtl">الْقَوَاعِدُ وَالْإِمْلَاءُ (٣ ابْتِدَائِيّ) : {st['lang_q']}</span></div>
      <div class="work-area" style="min-height:16mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
    </div>
    """
    p3 = make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · التَّمَارِينُ", "تَمَارِينُ (٣/٣)", p3_body, start_pg + 2)
    ans = " | ".join(f"س{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | قواعد: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (ص {start_pg+2})", ans)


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
        <span>La Collection de Yasmine · 3AP · Tome 3</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


AR_STORIES_3AP = [
    ("الشَّجَرَةُ الْكَرِيمَةُ", "فِي قَرْيَةٍ جَمِيلَةٍ بِالْجَزَائِرِ، كَانَتْ شَجَرَةُ زَيْتُونٍ كَبِيرَةٌ تُظَلِّلُ السَّاحَةَ وَتُعْطِي النَّاسَ أَجْوَدَ الزَّيْتُونِ كُلَّ عَامٍ. عِنْدَمَا كَبِرَتْ يَاسْمِينُ، تَعَلَّمَتْ أَنَّ السَّقْيَ وَالْعِنَايَةَ بِالشَّجَرَةِ حِفَاظٌ عَلَى نِعْمَةِ اللَّهِ وَجَمَالِ الْبِيئَةِ.", "لِمَاذَا يَجِبُ أَنْ نَعْتَنِيَ بِالْأَشْجَارِ؟", "لِأَنَّهَا تُعْطِينَا الظِّلَّ وَالثِّمَارَ وَتُجَمِّلُ الْبِيئَةَ."),
    ("مُعَلِّمِي الْفَاضِلُ", "يَدْخُلُ الْمُعَلِّمُ الْقِسْمَ كُلَّ صَبَاحٍ بِابْتِسَامَةٍ دَافِئَةٍ، يُعَلِّمُنَا الْقِرَاءَةَ وَالْحِسَابَ وَالْأَخْلَاقَ الْحَسَنَةَ. يَجِبُ عَلَيْنَا احْتِرَامُ الْمُعَلِّمِ وَالِاسْتِمَاعُ إِلَيْهِ بِأَدَبٍ، فَهُوَ الَّذِي يُنِيرُ عُقُولَنَا بِالْعِلْمِ.", "كَيْفَ نُظْهِرُ احْتِرَامَنَا لِلْمُعَلِّمِ؟", "بِالِاسْتِمَاعِ إِلَيْهِ وَالْأَدَبِ وَاجْتِهَادِنَا فِي الدُّرُوسِ."),
    ("قِيمَةُ الْوَقْتِ", "نَظَّمَ أَحْمَدُ وَقْتَهُ بَيْنَ الصَّلَاةِ وَالْمُطَالَعَةِ وَمُرَاجَعَةِ دُرُوسِهِ وَاللَّعِبِ الْمُفِيدِ. فَالْوَقْتُ كَالذَّهَبِ، مَنْ يُنَظِّمُهُ يَنْجَحْ وَيَسْعَدْ فِي حَيَاتِهِ وَمَدْرَسَتِهِ.", "فِيمَ نَظَّمَ أَحْمَدُ وَقْتَهُ؟", "بَيْنَ الصَّلَاةِ وَالْمُطَالَعَةِ وَالدِّرَاسَةِ وَاللَّعِبِ الْمُفِيدِ."),
    ("جَارُنَا الصَّالِحُ", "مَرِضَ الْجَارُ الْكَبِيرُ عَمِّي صَالِحٌ، فَأَسْرَعَتْ أُسْرَةُ يَاسْمِينَ لِزِيَارَتِهِ وَأَحْضَرَتْ لَهُ حَسَاءً سَاخِنًا وَفَوَاكِهَ طَازَجَةً. فَالْإِسْلَامُ يُوصِينَا بِالْإِحْسَانِ إِلَى الْجَارِ.", "مَاذَا فَعَلَتْ أُسْرَةُ يَاسْمِينَ عِنْدَمَا مَرِضَ جَارُهُمْ؟", "زَارَتْهُ وَأَحْضَرَتْ لَهُ الطَّعَامَ وَالْفَوَاكِهَ."),
    ("رِحْلَةٌ إِلَى الْوَاحَةِ", "زَارَتْ يَاسْمِينُ مَعَ عَائِلَتِهَا وَاحَةً خَضْرَاءَ فِي الصَّحْرَاءِ الْجَزَائِرِيَّةِ. رَأَتْ النَّخِيلَ الشَّامِخَةَ وَتَذَوَّقَتْ تَمْرَ دَقْلَةِ نُورٍ اللَّذِيذَ وَشَرِبَتْ مِنَ الْمَاءِ الْعَذْبِ.", "بِمَاذَا تَشْتَهِرُ الْوَاحَةُ فِي الصَّحْرَاءِ؟", "بِالنَّخِيلِ وَالتُّمُورِ اللَّذِيذَةِ وَالْمَاءِ الْعَذْبِ."),
    ("التَّعَاوُنُ فِي حَيِّنَا", "اتَّفَقَ أَطْفَالُ الْحَيِّ عَلَى تَنْظِيفِ الْحَدِيقَةِ وَغَرْسِ أَزْهَارٍ جَدِيدَةٍ. عَمِلَ الْجَمِيعُ بِنَشَاطٍ فَأَصْبَحَ الْحَيُّ جَمِيلًا وَنَظِيفًا، وَأَدْرَكُوا أَنَّ يَدًا وَاحِدَةً لَا تُصَفِّقُ.", "مَا النَّتِيجَةُ الَّتِي حَقَّقَهَا تَعَاوُنُ الْأَطْفَالِ؟", "أَصْبَحَ الْحَيُّ نَظِيفًا وَجَمِيلًا."),
]

AR_GRAMMAR_3AP = [
    ("الْفَصْلُ ١", "أَقْسَامُ الْكَلِمَةِ (اسْمٌ، فِعْلٌ، حَرْفٌ)", "صَنِّفْ: يَاسْمِينُ · يَقْرَأُ · فِي · مَدْرَسَةٌ · ذَهَبَ · إِلَى", "اسْم: ياسمين، مدرسة | فعل: يقرأ، ذهب | حرف: في، إلى"),
    ("الْفَصْلُ ١", "الْفِعْلُ الْمَاضِي وَالْمُضَارِعُ وَالْأَمْرُ", "حَوِّلْ (كَتَبَ) إِلَى الْمُضَارِعِ وَالْأَمْرِ.", "يَكْتُبُ · اُكْتُبْ"),
    ("الْفَصْلُ ١", "الْجُمْلَةُ الْفِعْلِيَّةُ (الْفِعْلُ وَالْفَاعِلُ)", "عَيِّنِ الْفِعْلَ وَالْفَاعِلَ: نَجَحَ التِّلْمِيذُ الْمُجْتَهِدُ.", "الفعل: نَجَحَ | الفاعل: التِّلْمِيذُ"),
    ("الْفَصْلُ ١", "الْمَفْعُولُ بِهِ", "اسْتَخْرِجِ الْمَفْعُولَ بِهِ: شَرِبَتْ يَاسْمِينُ الْحَلِيبَ.", "الْحَلِيبَ"),
    ("الْفَصْلُ ٢", "الْجُمْلَةُ الِاسْمِيَّةُ (الْمُبْتَدَأُ وَالْخَبَرُ)", "حَدِّدِ الْمُبْتَدَأَ وَالْخَبَرَ: الْعِلْمُ نُورٌ · السَّمَاءُ صَافِيَةٌ.", "المبتدأ: العلم، السماء | الخبر: نور، صافية"),
    ("الْفَصْلُ ٢", "حُرُوفُ الْعَطْفِ (وَ، فَ، ثُمَّ)", "أَكْمِلْ: تَوَضَّأْتُ __ صَلَّيْتُ · دَخَلَ الْمُعَلِّمُ __ التَّلَامِيذُ.", "ثُمَّ · وَ"),
    ("الْفَصْلُ ٢", "الصِّفَةُ وَالْمَوْصُوفُ", "أَكْمِلْ بِصِفَةٍ مُنَاسِبَةٍ: قَرَأْتُ قِصَّةً __ · هَذَا بُسْتَانٌ __.", "مُفِيدَةً / جَمِيلَةً · وَاسِعٌ / جَمِيلٌ"),
    ("الْفَصْلُ ٢", "الْأَسْمَاءُ الْمَوْصُولَةُ (الَّذِي، الَّتِي)", "أَكْمِلْ: التِّلْمِيذُ __ يَجْتَهِدُ يَنْجَحُ · الْبِنْتُ __ تَقْرَأُ ذَكِيَّةٌ.", "الَّذِي · الَّتِي"),
    ("الْفَصْلُ ٣", "التَّاءُ الْمَرْبُوطَةُ وَالتَّاءُ الْمَفْتُوحَةُ", "أَكْمِلْ بِـ (ة / ت): مَدْرَسَـ__ · بَيْـ__ · شَجَرَ__ · كَتَبَـ__", "مَدْرَسَةٌ · بَيْتٌ · شَجَرَةٌ · كَتَبَتْ"),
    ("الْفَصْلُ ٣", "أَنْوَاعُ الْجُمُوعِ (مُذَكَّرٌ سَالِمٌ، مُؤَنَّثٌ سَالِمٌ، تَكْسِيرٌ)", "صَنِّفْ: مُعَلِّمُونَ · تِلْمِيذَاتٌ · كُتُبٌ · فَلَّاحُونَ · أَشْجَارٌ · طَبِيبَاتٌ", "مذكر سالم: معلمون، فلاحون | مؤنث سالم: تلميذات، طبيبات | تكسير: كتب، أشجار"),
    ("الْفَصْلُ ٣", "ظَرْفُ الزَّمَانِ وَظَرْفُ الْمَكَانِ", "صَنِّفْ: صَبَاحًا · فَوْقَ · مَسَاءً · تَحْتَ · أَمَامَ · لَيْلًا", "زمان: صباحًا، مساءً، ليلًا | مكان: فوق، تحت، أمام"),
    ("الْفَصْلُ ٣", "هَمْزَةُ الْوَصْلِ وَهَمْزَةُ الْقَطْعِ", "صَنِّفْ: أَحْمَدُ · اسْتَخْرَجَ · إِلَى · انْتَصَرَ", "قطع: أحمد، إلى | وصل: استخرج، انتصر"),
    ("الْفَصْلُ ٣", "الْهَمْزَةُ فِي وَسَطِ الْكَلِمَةِ", "أَكْمِلْ بِالْهَمْزَةِ الصَّحِيحَةِ: فَأْسٌ · بِئْرٌ · مُؤْمِنٌ.", "فَأْسٌ (أ) · بِئْرٌ (ئـ) · مُؤْمِنٌ (ؤ)"),
    ("الْفَصْلُ ٣", "التَّعْبِيرُ الْكِتَابِيُّ (وِصْفُ مَدِينَةٍ)", "صِفْ مَدِينَتَكَ أَوْ قَرْيَتَكَ فِي ٤ جُمَلٍ بِالْعَرَبِيَّةِ.", "تَعْبِيرٌ حُرٌّ."),
    ("الْفَصْلُ ٣", "الْإِمْلَاءُ الشَّامِلُ (٣ ابْتِدَائِيّ)", "تَدَرَّبْ عَلَى كِتَابَةِ: الْجَزَائِرُ وَطَنُنَا الْغَالِي، نَحْمِيهِ بِالْعِلْمِ وَالْعَمَلِ.", "إِمْلَاءٌ مُحَضَّرٌ."),
]

EN_STORIES_3AP = [
    ("At the Supermarket", "Yasmine goes with her mother to the neighborhood market. \"We need two bottles of olive oil, some fresh tomatoes, dates, and warm bread,\" says Mom. Yasmine helps put the healthy items in the basket and says \"Thank you!\" to the cashier.", [("Olive oil", "زَيْتُ الزَّيْتُونِ", "Huile d'olive"), ("Market", "سُوقٌ", "Marché"), ("Cashier", "أَمِينُ الصُّنْدُوقِ", "Caissier")], [("Who does Yasmine go with?", "Her mother."), ("Name two items they buy.", "Olive oil, tomatoes, dates, bread.")]),
    ("Last Weekend in Tipaza", "Last Friday, Yasmine's family visited Tipaza by the sea. The weather was sunny and warm. They saw ancient Roman ruins near the blue water, walked in the green park, and ate grilled fish for lunch. It was a wonderful day!", [("Ruins", "آثَارٌ", "Ruines"), ("Last Friday", "الْجُمُعَةَ الْمَاضِيَةَ", "Vendredi dernier"), ("Park", "حَدِيقَةٌ", "Parc")], [("Where did they go last Friday?", "To Tipaza."), ("What was the weather like?", "Sunny and warm.")]),
    ("Bigger and Faster!", "In science class, the teacher compares animals: \"A cheetah is faster than a horse. A giraffe is taller than a camel. An elephant is bigger than a zebra.\" Yasmine writes all the comparisons neatly in her notebook.", [("Faster", "أَسْرَعُ", "Plus rapide"), ("Taller", "أَطْوَلُ", "Plus grand"), ("Bigger", "أَكْبَرُ", "Plus gros")], [("Which is faster: a cheetah or a horse?", "A cheetah."), ("Which is taller: a giraffe or a camel?", "A giraffe.")]),
    ("Yasmine's Daily Routine", "On school days, Yasmine always wakes up at 6:45. She usually drinks milk and eats dates before leaving. In the afternoon, she does her homework first, and sometimes plays board games with Sami.", [("Always", "دَائِمًا", "Toujours"), ("Usually", "عَادَةً", "D'habitude"), ("Sometimes", "أَحْيَانًا", "Parfois")], [("What does Yasmine do first in the afternoon?", "She does her homework."), ("What time does she wake up?", "At 6:45.")]),
    ("A Visit to the Library", "Next to Yasmine's school, there is a quiet public library. Every Wednesday, Yasmine borrows a new book about space, animals, or inventions. She always keeps the books clean and returns them on time.", [("Library", "مَكْتَبَةٌ", "Bibliothèque"), ("Borrow", "يَسْتَعِيرُ", "Emprunter"), ("Space", "فَضَاءٌ", "Espace")], [("Where is the library?", "Next to Yasmine's school."), ("How often does she borrow a book?", "Every Wednesday.")]),
    ("Our Summer Plans", "Next summer, Sami and Yasmine are going to visit their grandparents in Constantine. They are going to cross the famous bridges, read stories in the garden, and help water the flowers.", [("Next summer", "الصَّيْفَ الْقَادِمَ", "L'été prochain"), ("Bridge", "جِسْرٌ", "Pont"), ("Grandparents", "الْأَجْدَادُ", "Grands-parents")], [("Where are they going to go next summer?", "To Constantine."), ("What are they going to cross?", "The famous bridges.")]),
]

EN_WORKSHOP_3AP = [
    ("Trimestre 1", "Frequency Adverbs (always, usually, sometimes, never)", "Complete: I ___ brush my teeth (100%). I ___ eat candy (0%).", "always · never"),
    ("Trimestre 1", "Daily Routines & Telling Time", "Write in words: 7:15 -> quarter ___ seven · 8:45 -> quarter ___ nine.", "past · to"),
    ("Trimestre 1", "Places in Town (library, hospital, post office, park)", "Where do you buy stamps? Where do doctors work?", "At the post office. / In a hospital."),
    ("Trimestre 1", "Directions (turn left, turn right, go straight)", "Translate: Tourne à droite · Va tout droit.", "Turn right · Go straight."),
    ("Trimestre 2", "Comparatives (-er than)", "Complete: A plane is (fast) ___ than a train. Summer is (hot) ___ than spring.", "faster · hotter"),
    ("Trimestre 2", "Superlatives (the -est)", "Complete: The Sahara is the (big) ___ desert in Africa.", "biggest"),
    ("Trimestre 2", "Past Simple of BE (was / were)", "Complete: Yesterday, I ___ at home. We ___ happy at the zoo.", "was · were"),
    ("Trimestre 2", "Past Simple Regular Verbs (-ed)", "Write in the past: visit -> ___ · play -> ___ · clean -> ___", "visited · played · cleaned"),
    ("Trimestre 3", "Hobbies & Free Time (like + -ing)", "Complete: I like (read) ___ books. He likes (draw) ___ landscapes.", "reading · drawing"),
    ("Trimestre 3", "Healthy Habits & Illnesses", "What should you do when you have a cold?", "Drink warm water, rest, and see a doctor."),
    ("Trimestre 3", "Future with 'Going to'", "Complete: Tomorrow, I am ___ to study English.", "going"),
    ("Trimestre 3", "Writing a Postcard (3AP)", "Write 4 sentences to a friend about your city in Algeria.", "free answer"),
]


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome3">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 3 · 3AP · ARABE & ANGLAIS (LET'S GO 3)</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Arabe (100 % vocalisé) & Anglais (Let's Go 3)</h2>
        <div class="cover-badges">
          <span class="badge">Arabe 3AP 100 % vocalisé</span>
          <span class="badge">Anglais : Let's Go 3</span>
          <span class="badge badge-accent">T1–T3 + Corrigés</span>
        </div>
        <div class="cover-art-frame"><img src="../assets/illustrations_3AP/cover_tome3.jpg" alt="Couverture 3AP Tome 3" /></div>
        <p class="cover-desc">6 récits arabes vocalisés, 12 fiches de grammaire arabe 3AP, 6 histoires en anglais, 12 fiches Let's Go 3 et corrigés complets.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>3e Année Primaire (3AP) · Algérie</span>
        <span>Format A4 · Édition Éducative</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    pg_ar_st = pg
    ar_imgs = [
        "ar_00_olive_tree.jpg", "ar_00_teacher.jpg", "ar_00_time.jpg",
        "ar_00_neighbor.jpg", "ar_00_oasis.jpg", "ar_00_cooperation.jpg",
    ]
    for idx_s, (title, txt, q, a) in enumerate(AR_STORIES_3AP):
        img_fn = ar_imgs[idx_s]
        body = f"""
        <div class="story-banner" style="padding:2.5mm; margin-bottom:3mm; direction:rtl;">
          <div class="story-banner-img" style="width:36mm; height:48mm;"><img src="../assets/illustrations_3AP/tome3/{img_fn}" alt="{html.escape(title)}" /></div>
          <div class="story-meta" style="text-align:right;">
            <h2 class="ar" dir="rtl" style="font-size:17pt;">{title}</h2>
            <div style="font-size:10.5pt; color:var(--text-muted);">الْمَكْتَبَةُ الْعَرَبِيَّةُ · ٣ ابْتِدَائِيّ</div>
          </div>
        </div>
        <div class="ar-story-box" style="flex:1;" dir="rtl">{html.escape(txt)}</div>
        <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">؟</span><span class="ex-consigne ar" style="font-size:11.5pt;">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:24mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
        </div>
        """
        pages.append(make_page("الْمَكْتَبَةُ الْعَرَبِيَّةُ · ٣ ابْتِدَائِيّ", "مُطَالَعَةٌ", body, pg))
        all_answers.append((f"{title} (ص {pg})", a))
        pg += 1

    for st in STORIES_3AP_AR_EXTRA:
        sp, sa = build_extra_ar_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_ar_gr = pg
    for idx, (trim, title, q, a) in enumerate(AR_GRAMMAR_3AP):
        body = f"""
        <div class="sheet-title-row" style="direction:rtl;"><h2 class="sheet-title ar">بِطَاقَةُ {idx+1} — {title}</h2></div>
        <div class="ex-card" style="direction:rtl; text-align:right; margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne ar" style="font-size:12pt;">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:48mm; direction:rtl; text-align:right;">الْإِجَابَةُ :</div>
        </div>
        """
        pages.append(make_page("قَوَاعِدُ اللُّغَةِ الْعَرَبِيَّةِ", trim, body, pg))
        all_answers.append((f"عَرَبِيَّة {idx+1} (ص {pg})", a))
        pg += 1

    pg_en_st = pg
    for title, txt, lex, qs in EN_STORIES_3AP:
        lex_h = "".join(f'<div class="lex-item"><b>{en}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar}</span> · <i>{fr}</i></div>' for en, ar, fr in lex)
        qs_h = "".join(f'<div style="margin-bottom:2mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>' for i, (q, _) in enumerate(qs, 1))
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">قِصَّةٌ بِالْإِنْجِلِيزِيَّةِ</span></div>
        <div class="en-story-box">{html.escape(txt)}</div>
        <div class="lexicon-box"><div class="lexicon-title">Vocabulary Box</div><div class="lexicon-grid">{lex_h}</div></div>
        <div class="ex-card" style="margin-bottom:0;"><div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Comprehension</span></div>{qs_h}</div>
        """
        pages.append(make_page("MY ENGLISH LIBRARY · LET'S GO 3", "English 3AP", body, pg))
        all_answers.append((f"English: {title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    pg_en_ws = pg
    for idx, (trim, title, q, a) in enumerate(EN_WORKSHOP_3AP):
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Let's Go 3 · {idx+1} — {html.escape(title)}</h2></div>
        <div class="ex-card" style="margin-bottom:0;">
          <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">{html.escape(q)}</span></div>
          <div class="work-area" style="min-height:48mm;">Answer:</div>
        </div>
        """
        pages.append(make_page("ENGLISH WORKSHOP · LET'S GO 3", trim, body, pg))
        all_answers.append((f"Let's Go 3 #{idx+1} (p.{pg})", a))
        pg += 1

    from banque_sujets import build_arabe_anglais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_arabe_anglais_devoirs("3AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_ar_en, upgrade_writing_rulings
    pg_lot2 = pg
    d3_pages, d3_ans, pg = build_dictees_ar_en("3AP", pg)
    pages.extend(d3_pages)
    all_answers.extend(d3_ans)

    pg_ans = pg
    chunk_size = 14
    for i in range(0, len(all_answers), chunk_size):
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        body = f"""<div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2></div><div class="ans-grid">{cards}</div>"""
        pages.append(make_page("CORRIGÉS · 3AP TOME 3", "Corrigés", body, pg))
        pg += 1

    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 3 (3AP)</h2>
    <p class="toc-intro">Toute ton année d'Arabe (100 % vocalisé) et d'Anglais (niveau Let's Go 3).</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Partie 1 · Langue Arabe (اللُّغَةُ الْعَرَبِيَّةُ)</span><span>p. {pg_ar_st}</span></div>
      <div class="toc-row"><span>6 récits arabes 100 % vocalisés</span><span class="toc-pg">p. {pg_ar_st}</span></div>
      <div class="toc-row"><span>12 fiches de grammaire et dictée arabe (T1–T3)</span><span class="toc-pg">p. {pg_ar_gr}</span></div>
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Partie 2 · English (Let's Go 3)</span><span>p. {pg_en_st}</span></div>
      <div class="toc-row"><span>My English Library : 6 stories</span><span class="toc-pg">p. {pg_en_st}</span></div>
      <div class="toc-row"><span>English Workshop : 12 worksheets Let's Go 3</span><span class="toc-pg">p. {pg_en_ws}</span></div>
      <div class="toc-row"><span>6 Devoirs Arabe + 3 Tests Anglais (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
      <div class="toc-row"><span>6 Dictées Arabe &amp; Anglais (interlignes T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · Tome 3", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 3 (3AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
""")
    out_dir = ROOT / "3AP"
    html_out = out_dir / "tome3_3ap.html"
    pdf_out = out_dir / "Tome3_3AP_Arabe_et_Anglais.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
