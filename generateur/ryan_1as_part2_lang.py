"""Génération étoffée des matières littéraires/islamiques 1AS TCST T2 : Arabe, Islamia, Français, Anglais."""
from ryan_1as_builder import build_subject
from ryan_1as_deep_guides import DEEP_GUIDES

ARABE_SPEC = {
    "slug": "arabe",
    "file_prefix": "Arabe",
    "rtl": True,
    "lang": "ar",
    "title_web": "اللغة العربية وآدابها — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "شعر صدر الإسلام والأموي · البلاغة (التشبيه والاستعارة والكناية) · القواعد والصرف",
    "title_print": "اللغة العربية وآدابها — 1 ج م ع ت",
    "subtitle_print": "الفصل الثاني: نصوص صدر الإسلام · البلاغة · اسم الفاعل والمفعول والممنوع من الصرف",
    "tagline_print": "الدرس الذكي (5 خطوات) + 18 تمريناً متدرّجاً + فرض واختبار نموذجي",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع اللغة العربية TCST T2 في الأرشيف (VUpJ, ZHEr, SFM5)",
    "chapters": [
        {
            "title": "منهجية البناء الفكري: الشعر والنثر في صدر الإسلام وبني أمية",
            "step1_html": """
              <p><strong>الهدف:</strong> تحليل قصيدة أو خطبة من صدر الإسلام/العصر الأموي واستخراج الفكرة العامة والأفكار الأساسية والنمط والمؤشرات.</p>
              <ul>
                <li><strong>خصائص شعر صدر الإسلام (حسان بن ثابت نموذجاً):</strong> التأثر بالقرآن الكريم، تهذيب الألفاظ، الدفاع عن الدعوة والرسول ﷺ، ونبذ العصبية القبلية.</li>
                <li><strong>النمط الحجاجي:</strong> الإقناع بالحجة والبرهان (إنّ، قد، لأنّ، إذن، المقابلة).</li>
                <li><strong>النمط الوصفي/السردي:</strong> وصف الوقائع والبطولات (الجمل الفعلية الماضية، النعوت، الأحوال).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>منهجية الإجابة في البناء الفكري:</strong></p>
              <p>1) اقرأ النص مرتين وحدد العصر والموضوع.<br>
              2) في سؤال النمط: اذكر <strong>النمط الغالب + مؤشرين + مثالاً من النص لكل مؤشر</strong>.<br>
              3) في التلخيص: استعمل ضمير الغائب، احذف التكرار، والتزم بتسلسل أفكار الشاعر.</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> ذكر النمط دون تمثيل من النص، أو النسخ الحرفي للأبيات في التلخيص.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اذكر أثرين للقرآن الكريم في لغة الشعر وأغراضه في عصر صدر الإسلام.", "hint": "المعجم الديني وتراجع الهجاء القبلي.", "solution": "1) سهولة الألفاظ وإدخال المصطلحات الإسلامية (التقوى، الجنة، الجهاد). 2) توجيه الشعر للدفاع عن الإسلام والفتوحات.", "rule": "الأدب يتأثر بروح العصر.", "common_error": "خلط صدر الإسلام بالعصر الجاهلي."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "من هو شاعر الرسول ﷺ الذي برز في الرد على المشركين؟ اذكر سمة لأسلوبه.", "hint": "وردت قصيدته في مواضيع الأرشيف (VUpJ / ZHEr).", "solution": "حسان بن ثابت رضي الله عنه؛ يمتاز أسلوبه بجزالة اللفظ وقوة الحجة والتأثر بالقرآن.", "rule": "شعر الدعوة يجمع بين الفصاحة والالتزام.", "common_error": "نسيان ذكر التأثر بالقرآن."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "حدّد مؤشرين للنمط الحجاجي في خطبة إسلامية مع مثال افتراضي لكل مؤشر.", "hint": "التوكيد والتعليل.", "solution": "1) أدوات التوكيد (إنّ الصدق منجاة). 2) روابط التعليل والاستنتاج (لأنّ، إذن، فـ).", "rule": "الحجاج = إقناع بالحجة والمنطق.", "common_error": "عدم تقديم مثال."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "ما القيمتان اللتان يمكن استخراجهما من مدح الصحابة وشجاعتهم؟", "hint": "قيمة دينية وأخرى أخلاقية/اجتماعية.", "solution": "قيمة دينية (نصرة الحق والتمسك بالإسلام)، وقيمة أخلاقية/اجتماعية (الشجاعة، الوفاء، التآخي).", "rule": "القيم تُصاغ مصدراً واضحاً.", "common_error": "الخلط بين الفكرة العامة والقيمة."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "اشرح معنى البيت: «وَأَحْسَنُ مِنْكَ لَمْ تَرَ قَطُّ عَيْنِي * وَأَجْمَلُ مِنْكَ لَمْ تَلِدِ النِّسَاءُ» وبيّن العاطفة السائدة.", "hint": "مدح الرسول ﷺ وكمال خلقه.", "solution": "يؤكد الشاعر أنّ عينيه لم تشهدا أجمل ولا أكمل خَلقاً وخُلقاً من النبي ﷺ؛ والعاطفة هي عاطفة الحب والإجلال الصادق.", "rule": "الشرح ينثر المعنى دون إخلال.", "common_error": "تكرار ألفاظ البيت كما هي."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "لخّص في سطرين بضمير الغائب: «أُوصِيكَ بِالصِّدْقِ وَالْأَمَانَةِ، وَلَا تَغْتَرَّ بِمَالِكَ فَإِنَّهُ زَائِلٌ، وَاتَّقِ اللهَ فَإِنَّ التَّقْوَى هِيَ الثَّرْوَةُ الْبَاقِيَةُ.»", "hint": "اجمع الأفكار في فقرة مترابطة.", "solution": "يدعو الكاتب إلى التحلي بالصدق والأمانة وترك الغرور بالمال لأنّ المال زائل، مؤكداً أنّ تقوى الله هي الثروة الباقية.", "rule": "التلخيص يحافظ على الأفكار الأساسية فقط.", "common_error": "استعمال ضمير المتكلم."}
            ],
            "quiz": [
                {"q": "من خصائص شعر صدر الإسلام:", "options": ["الفخر بالعصبية", "التأثر بالقرآن ومعانيه", "التعقيد اللفظي", "وصف الخمر"], "answer": 1},
                {"q": "لإثبات النمط الغالب يجب ذكر:", "options": ["العنوان", "النمط + مؤشرين + أمثلة من النص", "اسم الشاعر", "عدد الأبيات"], "answer": 1},
                {"q": "الضمير المستعمل في التلخيص هو:", "options": ["المتكلم", "المخاطب", "الغائب", "كل الضمائر"], "answer": 2},
                {"q": "لقّب حسان بن ثابت بـ:", "options": ["شاعر الجاهلية", "شاعر الرسول ﷺ", "شاعر البلاط", "المتنبي"], "answer": 1}
            ]
        },
        {
            "title": "البلاغة: التشبيه، الاستعارة، الكناية والمحسنات البديعية",
            "step1_html": """
              <p><strong>الهدف:</strong> التمييز بين التشبيه والاستعارة والكناية والمحسنات (الطباق والمقابلة والجناس) مع بيان الأثر البلاغي.</p>
              <ul>
                <li><strong>التشبيه البليغ:</strong> المشبه + المشبه به فقط («العلمُ نورٌ»).</li>
                <li><strong>الاستعارة المكنية:</strong> ذكر المشبه وحذف المشبه به («بكت السماء»). <strong>التصريحية:</strong> حذف المشبه وذكر المشبه به («طلع البدر علينا»).</li>
                <li><strong>الطباق:</strong> الجمع بين الكلمة وضدها (إيجاب: ليل/نهار؛ سلب: يعلم/لا يعلم).</li>
              </ul>
            """,
            "step2_html": "<p><strong>مثال محلول:</strong> «ضحكتِ السماءُ بقطرات المطر» ← شبّه السماء بإنسان يضحك، حذف المشبه به وترك قرينة «ضحكت» ⇒ <strong>استعارة مكنية</strong>، أثرها: التشخيص وتقوية المعنى.</p>",
            "mistakes_html": "<strong>خطأ شائع:</strong> الخلط بين التشبيه البليغ والاستعارة (في البليغ يذكر الطرفان معاً).",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ميّز التشبيه البليغ من الاستعارة: 1) «الأمُّ مدرسةٌ» 2) «بكتِ الغيومُ».", "hint": "وجود الطرفين معاً أم حذف أحدهما؟", "solution": "1) تشبيه بليغ. 2) استعارة مكنية.", "rule": "البليغ = طرفان؛ الاستعارة = طرف محذوف.", "common_error": "تسمية «الأم مدرسة» استعارة."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "استخرج الطباق وبيّن نوعه في: «يَعْلَمُونَ وَلَا يَعْلَمُونَ» و«الْخَيْرُ وَالشَّرُّ».", "hint": "إيجاب أم سلب؟", "solution": "«يعلمون / لا يعلمون»: طباق سلب. «الخير / الشر»: طباق إيجاب.", "rule": "طباق السلب يكون بالنفي أو الأمر والنهي.", "common_error": "تسمية الكلمة ونفيها طباق إيجاب."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "اشرح الكناية في: «فلانٌ نظيفُ اليدِ» وبيّن سرّ بلاغتها.", "hint": "صفة الأمانة والعفة.", "solution": "كناية عن صفة النزاهة والأمانة؛ سر بلاغتها الإيجاز وتقديم المعنى مصحوباً بالدليل.", "rule": "الكناية تعبير مجازي مع جواز المعنى الحقيقي.", "common_error": "تحويلها إلى استعارة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "ما الفرق بين الطباق والمقابلة؟ أعط مثالاً للمقابلة.", "hint": "كلمة ضد كلمة مقابل جملة ضد جملة.", "solution": "الطباق بين لفظين متضادين، والمقابلة بين معنيين أو أكثر في جملتين (مثل: فَلْيَضْحَكُوا قَلِيلاً وَلْيَبْكُوا كَثِيراً).", "rule": "المقابلة أوسع من الطباق.", "common_error": "القول إنّ المقابلة بين كلمتين فقط."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "اشرح الاستعارة التصريحية في: «طلع البدرُ علينا» وحدد أركانها.", "hint": "المقصود بالبدر النبي ﷺ.", "solution": "شبّه الرسول ﷺ بالبدر في النور والهداية، حذف المشبه (الرسول) وصرّح بالمشبه به (البدر).", "rule": "التصريحية = التصريح بالمشبه به.", "common_error": "تسميتها استعارة مكنية."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "بيّن نوع المحسن البديعي وأثره في: «أرضُهمْ صَافِيَةٌ وَنُفُوسُهمْ وَافِيَةٌ».", "hint": "تشابه الحروف وتوافق الفاصلتين.", "solution": "جناس ناقص وسجع (صافية / وافية)؛ يحدث جرساً موسيقياً يطرب الأذن.", "rule": "المحسنات اللفظية تضفي إيقاعاً موسيقياً.", "common_error": "اعتباره جناساً تاماً."}
            ],
            "quiz": [
                {"q": "جملة «الجنديُّ أسدٌ في الشجاعة» هي:", "options": ["تشبيه تام", "تشبيه مؤكد", "تشبيه بليغ", "استعارة"], "answer": 1},
                {"q": "تسمى الاستعارة مكنية عند حذف:", "options": ["المشبه", "المشبه به", "الأداة", "وجه الشبه"], "answer": 1},
                {"q": "«العلم والجهل» محسن بديعي نوعه:", "options": ["طباق إيجاب", "طباق سلب", "جناس", "سجع"], "answer": 0},
                {"q": "«كثير الرماد» كناية عن:", "options": ["البخل", "الكرم", "الشجاعة", "الحزن"], "answer": 1}
            ]
        },
        {
            "title": "القواعد والصرف: اسم الفاعل والمفعول والممنوع من الصرف",
            "step1_html": """
              <p><strong>الهدف:</strong> صياغة اسم الفاعل واسم المفعول وإعراب الممنوع من الصرف، وإعراب الجمل البسيطة.</p>
              <ul>
                <li><strong>اسم الفاعل:</strong> ثلاثي ← <span class="rtl-inline">فاعِل</span>؛ غير ثلاثي ← ميم مضمومة وكسر ما قبل الآخر (<span class="rtl-inline">مُكْرِم</span>).</li>
                <li><strong>اسم المفعول:</strong> ثلاثي ← <span class="rtl-inline">مَفْعُول</span>؛ غير ثلاثي ← ميم مضمومة وفتح ما قبل الآخر (<span class="rtl-inline">مُكْرَم</span>).</li>
                <li><strong>الممنوع من الصرف:</strong> يُجرّ بالفتحة نيابة عن الكسرة، ويُجر بالكسرة إذا عُرّف بـ «ال» أو أُضيف.</li>
              </ul>
            """,
            "step2_html": "<p><strong>مثال محلول:</strong> «صلّيتُ في مساجدَ واسعةٍ» ← مساجدَ: اسم مجرور بـ«في» وعلامة جره <strong>الفتحة نيابة عن الكسرة</strong> لأنّه ممنوع من الصرف (صيغة منتهى الجموع).</p>",
            "mistakes_html": "<strong>تنبيه:</strong> في غير الثلاثي انتبه للفرق بين الكسر (اسم الفاعل: مُتْقِن) والفتح (اسم المفعول: مُتْقَن).",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "صُغ اسم الفاعل واسم المفعول من: «عَلِمَ» و«أَتْقَنَ».", "hint": "ثلاثي ثم رباعي.", "solution": "عَلِمَ ← عالِم / مَعْلُوم. أَتْقَنَ ← مُتْقِن / مُتْقَن.", "rule": "ميم مضمومة + كسر للفاعل وفتح للمفعول.", "common_error": "صياغة أتقن على وزن فاعل."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ميّز الكلمة الممنوعة من الصرف: «مَدارِسُ — كُتُبٌ — عُمَرُ — قَلَمٌ».", "hint": "صيغة منتهى الجموع والعلم المعدول.", "solution": "«مدارسُ» (صيغة منتهى الجموع) و«عمرُ» (علم على وزن فُعَل).", "rule": "الممنوع من الصرف لا يُنوّن.", "common_error": "تنوين عُمر."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "أعرب «صحراءَ» و«الصحراءِ» في: «سرتُ في صحراءَ» و«سرتُ في الصحراءِ».", "hint": "التعريف بـ«ال» يردّ الكسرة.", "solution": "الأولى: مجرور بالفتحة نيابة عن الكسرة (ممنوع من الصرف). الثانية: مجرور بالكسرة الظاهرة لدخول «ال».", "rule": "الـ أو الإضافة ترفع المنع من الجر بالكسرة.", "common_error": "جر «صحراءَ» بالكسرة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "استخرج أسلوب الشرط وحدد أركانه في: «مَنْ يَتَّقِ اللَّهَ يَجْعَلْ لَهُ مَخْرَجًا».", "hint": "أداة الشرط + فعل الشرط + جواب الشرط.", "solution": "الأداة: مَنْ (جازمة)؛ فعل الشرط: يَتَّقِ (مجزوم بحذف حرف العلة)؛ الجواب: يَجْعَلْ (مجزوم بالسكون).", "rule": "أدوات الشرط الجازمة تجزم فعلين.", "common_error": "عدم الانتباه لحذف حرف العلة في يتقِ."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "اضبط بالشكل وأعرب «أفضلَ» في: «نلتقي في مكانٍ أفضلَ».", "hint": "نعت لمنعوت مجرور.", "solution": "أفضلَ: نعت مجرور وعلامة جره الفتحة نيابة عن الكسرة لأنّه ممنوع من الصرف (صفة على وزن أفعل).", "rule": "النعت يتبع المنعوت في المحل الإعرابي.", "common_error": "جرّه بالكسرة."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "حوّل الفعل المبني للمعلوم إلى مجهول وحدد نائب الفاعل: «شَهِدَ النَّاسُ فَتْحَ مَكَّةَ».", "hint": "ضم الأول وكسر ما قبل الآخر.", "solution": "«شُهِدَ فَتْحُ مَكَّةَ»؛ «فتحُ»: نائب فاعل مرفوع بالضمة الظاهرة.", "rule": "المفعول به يصير نائب فاعل مرفوعاً.", "common_error": "ترك «فتحَ» منصوباً."}
            ],
            "quiz": [
                {"q": "اسم المفعول من «اِسْتَخْرَجَ»:", "options": ["مُسْتَخْرِج", "مُسْتَخْرَج", "خَارِج", "مَخْرُوج"], "answer": 1},
                {"q": "يُجر الممنوع من الصرف بالكسرة إذا:", "options": ["كان نكرة", "عُرّف بـ «ال» أو أضيف", "كان جمعاً", "وقع فاعلاً"], "answer": 1},
                {"q": "«مَنْ يَجْتَهِدْ يَنْجَحْ»: «يَنْجَحْ» فعل مضارع:", "options": ["مرفوع", "منصوب", "مجزوم (جواب الشرط)", "مبني"], "answer": 2},
                {"q": "كلمة «مَصَابِيح» ممنوعة من الصرف لأنها:", "options": ["علم أعجمي", "صيغة منتهى الجموع", "ألف تأنيث", "صفة على وزن فعلان"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "فرض الفصل الثاني (نموذجي — مقتبس من VUpJ / ZHEr)",
            "title": "فرض الفصل الثاني في اللغة العربية — شعر صدر الإسلام",
            "body_html": "<p><strong>السند:</strong> قال حسان بن ثابت رضي الله عنه:</p><p style='text-align:center;line-height:2.1'>لَقَدْ خَابَ قَوْمٌ غَابَ عَنْهُمْ نَبِيُّهُمْ … وَقَدْ سُرَّ مَنْ يَسْرِي إِلَيْهِمْ وَيَغْتَدِي<br>تَرَحَّلَ عَنْ قَوْمٍ فَضَلَّتْ عُقُولُهُمْ … وَحَلَّ عَلَى قَوْمٍ بِنُورٍ مُجَدَّدِ<br>هَدَاهُمْ بِهِ بَعْدَ الضَّلَالَةِ رَبُّهُمْ … وَأَرْشَدَهُمْ مَنْ يَتْبَعِ الْحَقَّ يَرْشُدِ<br>وَهَلْ يَسْتَوِي ضُلَّالُ قَوْمٍ تَسَفَّهُوا … عَمًى وَهُدَاةٌ يَهْتَدُونَ بِمُهْتَدِ<br>لَقَدْ نَزَلَتْ مِنْهُ عَلَى أَهْلِ يَثْرِبٍ … رِكَابُ هُدًى حَلَّتْ عَلَيْهِمْ بِأَسْعَدِ<br>نَبِيٌّ يَرَى مَا لَا يَرَى النَّاسُ حَوْلَهُ … وَيَتْلُو كِتَابَ اللهِ فِي كُلِّ مَشْهَدِ</p><p>1) خاطب الشاعر في مطلع القصيدة فريقين: حدّدهما وبيّن صفة كلّ منهما.<br>2) استخرج من النص طباقين.<br>3) ما نوع الصورة البيانية في قوله «حَلَّ عَلَى قَوْمٍ بِنُورٍ»؟ اشرحها.<br>4) استخرج من البيت الثالث أسلوب شرط وبيّن عناصره.<br>5) أعرب «مَسَاجِدَ» في «صَلَّى الْمُسْلِمُونَ فِي مَسَاجِدَ كَثِيرَةٍ».</p>",
            "solution_html": '<p>1) قوم غاب عنهم نبيهم (أهل مكة): الخيبة وضلال العقول. وأهل يثرب الذين حلّ بينهم: السرور والهدى والنور.<br>2) خاب ≠ سُرّ؛ الضلالة ≠ الرشد (أرشدهم)؛ ضُلّال ≠ هُداة.<br>3) استعارة تصريحية: شبّه الرسالة بالنور وحذف المشبّه وصرّح بالمشبّه به.<br>4) «مَنْ يَتْبَعِ الْحَقَّ يَرْشُدِ»: مَنْ اسم شرط، «يتبع» فعل الشرط، «يرشد» جواب الشرط (الجواب مجزوم وحُرّك بالكسر مراعاةً للقافية).<br>5) مساجدَ: اسم مجرور بـ«في» وعلامة جره الفتحة نيابة عن الكسرة لأنه ممنوع من الصرف.</p>'
        },
        {
            "badge": "اختبار الفصل الثاني النموذجي (ساعتان — 20 نقطة)",
            "title": "اختبار الفصل الثاني في اللغة العربية — بناء فكري + لغوي + وضعية",
            "body_html": '<p><strong>السند:</strong> «الْعِلْمُ نُورٌ يَهْدِي صَاحِبَهُ، غَيْرَ أَنَّهُ لَا يَنْفَعُ إِذَا فَارَقَتْهُ الْأَمَانَةُ. فَالطَّبِيبُ يَحْتَاجُ إِلَى الْمَعْرِفَةِ لِيُشَخِّصَ الْمَرَضَ، وَيَحْتَاجُ إِلَى الْأَمَانَةِ لِيَصْدُقَ مَرِيضَهُ. وَإِنَّ الْمُجْتَمَعَ لَا يَنْهَضُ بِالْعُلُومِ وَحْدَهَا، بَلْ بِعُلَمَاءَ مُخْلِصِينَ. فَمَنْ طَلَبَ الْعِلْمَ بِإِخْلَاصٍ نَفَعَ نَفْسَهُ وَوَطَنَهُ.»</p><p><strong>البناء الفكري (10 ن):</strong> حدّد الفكرة العامة، والنمط الغالب ومؤشّرين له.<br><strong>البناء اللغوي (6 ن):</strong> صُغ اسم الفاعل من «أَخْلَصَ»، وأعرب جملة الشرط في الفقرة.<br><strong>الوضعية الإدماجية (4 ن):</strong> اكتب فقرة حجاجية تقنع فيها زميلك بأهمية القراءة وتنظيم الوقت موظّفاً استعارة وممنوعاً من الصرف.</p>',
            "solution_html": '<p><strong>البناء الفكري:</strong> لا ينفع العلم إلا إذا اقترن بالأمانة. النمط حجاجي؛ من مؤشراته: التوكيد بـ«إنّ»، وضرب المثال (الطبيب).<br><strong>اللغوي:</strong> أَخْلَصَ ← مُخْلِص. «مَنْ طَلَبَ الْعِلْمَ بِإِخْلَاصٍ نَفَعَ نَفْسَهُ»: مَنْ اسم شرط مبني في محل رفع مبتدأ، «طلب» فعل الشرط و«نفع» جوابه.<br><strong>الوضعية:</strong> تُراعى الملاءمة والانسجام وتوظيف الاستعارة والممنوع من الصرف.</p>'
        }
    ]
}

ISLAMIA_SPEC = {
    "slug": "islamia",
    "file_prefix": "Islamia",
    "rtl": True,
    "lang": "ar",
    "title_web": "العلوم الإسلامية — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "القدرة الإلهية (الأنعام 95–99) · أحكام التجويد · حديث الكسب الحلال · الصلاة والصيام · القرض والإعارة",
    "title_print": "العلوم الإسلامية — 1 ج م ع ت",
    "subtitle_print": "الفصل الثاني: دلائل قدرة الله · التجويد · الكسب الحلال · الشعائر والمعاملات",
    "tagline_print": "الدرس الذكي (5 خطوات) + 12 تمريناً + مواضيع DZExams محقّقة + اختبار فصلي",
    "sources_note": "مواضيع DZExams 1AS T2 الموثّقة (aTRF, blJlaGFv, SEJM, MllW, dzexams-1as-tarbia-islamia.pdf)",
    "chapters": [
        {
            "title": "دلائل قدرة الله في الكون (الأنعام 95–99) وأحكام النون والميم الساكنتين",
            "step1_html": """
              <p><strong>الهدف:</strong> استخراج دلائل القدرة الإلهية من سورة الأنعام وتطبيق أحكام النون الساكنة والتنوين والميم الساكنة بدقة.</p>
              <ul>
                <li><strong>إظهار حلقي:</strong> نْ/تنوين + (ء هـ ع ح غ خ) ← <span class="rtl-inline">مِنْ حَكِيمٍ</span>.</li>
                <li><strong>إدغام:</strong> (يرملون) بغنة (ينمو) ← <span class="rtl-inline">مِنْ نِعْمَةٍ</span>، وبغير غنة (ل ر) ← <span class="rtl-inline">غَفُورٌ رَحِيمٌ</span>.</li>
                <li><strong>إقلاب:</strong> (ب) ← <span class="rtl-inline">مِنْ بَعْدِ</span>. <strong>إخفاء حقيقي:</strong> باقي الحروف (15) ← <span class="rtl-inline">كُنْتُمْ</span>.</li>
                <li><strong>الميم الساكنة:</strong> مع (ب) إخفاء شفوي (<span class="rtl-inline">تَرْمِيهِمْ بِحِجَارَةٍ</span>)، مع (م) إدغام شفوي، مع الباقي إظهار شفوي.</li>
              </ul>
            """,
            "step2_html": "<p><strong>منهجية التحديد:</strong> انظر إلى الحرف الساكن (نْ أو مْ أو تنوين) ثم الحرف الذي بعده مباشرة: مثال «<span class='rtl-inline'>عَنْ سَيِّئَاتِهِمْ</span>» ← نْ + س (ليس من الحلق ولا يرملون ولا ب) ⇒ <strong>إخفاء حقيقي</strong>.</p>",
            "mistakes_html": "<strong>تنبيه:</strong> فرّق بين الإقلاب (نْ + ب) والإخفاء الشفوي (مْ + ب).",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اشرح المفردتين من الأنعام: «مُسْتَوْدَعٌ» و«يَنْعِهِ».", "hint": "موضع الحفظ ونضج الثمر.", "solution": "مُسْتَوْدَعٌ: موضع الاستقرار المؤقت. يَنْعِهِ: نضجه وطيبه.", "rule": "تفسير الألفاظ أساس لفهم الآيات.", "common_error": "خلط المستقر بالمستودع."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اذكر أربعة من دلائل قدرة الله الواردة في سورة الأنعام (95–99).", "hint": "الحب والنوى، الإصباح، الشمس والقمر، النجوم، المطر.", "solution": "فلق الحب والنوى، إخراج الحي من الميت، فلق الإصباح، تسخير الشمس والقمر، جعل النجوم للاهتداء، وإنزال المطر لإخراج النبات.", "rule": "الكون كتاب مفتوح يدل على الخالق.", "common_error": "ذكر دلائل من خارج الآيات المقررة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "حدّد الحكم التجويدي في: 1) <span class='rtl-inline'>مِنْ نِعْمَةٍ</span> 2) <span class='rtl-inline'>مِنْ حَكِيمٍ</span> 3) <span class='rtl-inline'>تَرْمِيهِمْ بِحِجَارَةٍ</span>.", "hint": "تحقق هل الساكن نون أم ميم.", "solution": "1) إدغام بغنة. 2) إظهار حلقي. 3) إخفاء شفوي.", "rule": "يرملون للنون؛ ب للميم إخفاء شفوي.", "common_error": "تسمية ترميهم بحجارة إقلاباً."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "حدّد الحكم في: 1) <span class='rtl-inline'>لَهُمْ مَغْفِرَةٌ</span> 2) <span class='rtl-inline'>أَخَاهُمْ هُودًا</span> 3) <span class='rtl-inline'>كُنْتُمْ شُهَدَاءَ</span>.", "hint": "أحكام الميم الساكنة.", "solution": "1) إدغام شفوي (مْ+م). 2) إظهار شفوي (مْ+هـ). 3) في «كُنْتُمْ»: النون الساكنة قبل التاء إخفاء حقيقي، والميم الساكنة قبل الشين إظهار شفوي.", "rule": "الميم الساكنة لها 3 أحكام فقط.", "common_error": "خلط حكم النون والميم."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "ما العلاقة بين التفكر في الكون وتقوية الإيمان والبحث العلمي؟", "hint": "اربط بين التدبر واكتشاف السنن الكونية.", "solution": "التفكر في دقة الخلق (كحساب الشمس والقمر) يعمّق الإيمان بوحدانية الله ويدفع المسلم إلى دراسة قوانين الكون وتسخيرها في العمران.", "rule": "الإسلام يربط الإيمان بالعلم.", "common_error": "فصل التدبر عن المسؤولية العلمية."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "استخرج حكماً وفائدتين من قوله تعالى: «إِنَّ اللَّهَ فَالِقُ الْحَبِّ وَالنَّوَى».", "hint": "الحكم: وجوب شكر الله وتوحيده.", "solution": "الحكم: وجوب توحيد الله وشكره. الفائدتان: 1) بيان قدرة الله على الإحياء والبعث. 2) تسخير النبات لحياة الإنسان.", "rule": "الأحكام تعبّر عن الوجوب/التحريم/الندب، والفوائد عن العبر.", "common_error": "كتابة فوائد فقط دون أحكام."}
            ],
            "quiz": [
                {"q": "الحكم التجويدي في «مِنْ حَكِيمٍ»:", "options": ["إدغام", "إظهار حلقي", "إخفاء", "إقلاب"], "answer": 1},
                {"q": "عدد حروف الإظهار الحلقي:", "options": ["4", "6", "15", "2"], "answer": 1},
                {"q": "حكم «تَرْمِيهِمْ بِحِجَارَةٍ»:", "options": ["إقلاب", "إخفاء شفوي", "إدغام شفوي", "إظهار حلقي"], "answer": 1},
                {"q": "معنى «فَالِقُ الْإِصْبَاحِ»:", "options": ["مُنزِل المطر", "شاقّ ضياء الصبح عن الظلام", "خالق النجوم", "مُنبت الزرع"], "answer": 1}
            ]
        },
        {
            "title": "الكسب الحلال (حديث أبي هريرة)، الصلاة والصيام، والقرض والإعارة",
            "step1_html": """
              <p><strong>الهدف:</strong> استيعاب شروط قبول الدعاء (الكسب الحلال)، أحكام الصلاة والصيام وأعذار الإفطار، وضوابط القرض والعارية في التكافل.</p>
              <p><strong>الحديث:</strong> عن أبي هريرة رضي الله عنه: «أَيُّهَا النَّاسُ إِنَّ اللَّهَ طَيِّبٌ لَا يَقْبَلُ إِلَّا طَيِّبًا...» (رواه مسلم).</p>
            """,
            "step2_html": "<p><strong>مثال محلول:</strong> عند التعريف بالصحابي: أبو هريرة عبد الرحمن بن صخر الدوسي، أسلم سنة 7 هـ، أكثر الصحابة رواية للحديث (5374 حديثاً)، توفي سنة 57 هـ.</p>",
            "mistakes_html": "<strong>تنبيه:</strong> فرّق بين الإعارة (إباحة الانتفاع بعين مع ردها نفسها كالكتاب) والقرض (دفع مال لمن ينتفع به ويرد مثله).",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اذكر سببَيْن لإجابة الدعاء وسببَيْن لردّه من حديث أبي هريرة.", "hint": "السفر والتضرع مقابل الحرام.", "solution": "الإجابة: السفر، الإلحاح والتضرع. الرد: أكل الحرام، شرب ولبس الحرام.", "rule": "الكسب الطيب شرط قبول العمل.", "common_error": "نسيان السفر."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "عرّف الصيام لغةً وشرعاً.", "hint": "الإمساك عن المفطرات بنية.", "solution": "لغةً: الإمساك المطلق. شرعاً: الإمساك عن المفطرات من طلوع الفجر إلى غروب الشمس بنية التقرب إلى الله.", "rule": "النية ركن في الصيام.", "common_error": "نسيان ذكر النية أو الوقت."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "اذكر ثلاثة أعذار مبيحة للإفطار في رمضان مع بيان الحكم (القضاء أم الفدية).", "hint": "المريض/المسافر مقابل العاجز دائماً.", "solution": "السفر والمرض المرجو برؤه: القضاء. الحامل والمرضع عند الخوف: القضاء. الشيخ الفاني والمريض مرضاً مزمناً: الفدية (إطعام مسكين).", "rule": "رفع الحرج من مقاصد الشريعة.", "common_error": "الخلط بين القضاء والفدية."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "ما الفرق بين القرض والربا في القرض؟", "hint": "كل قرض جرّ نفعاً مشروطاً فهو ربا.", "solution": "القرض الحسن عقد إرفاق وتبرع يُرد فيه المثل دون زيادة مشروطة؛ أمّا اشتراط زيادة فهو ربا محرم.", "rule": "القرض عقد تبرع لا معاوضة ربحية.", "common_error": "خلط هدية المدين دون شرط بالربا."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "بيّن الحكمة التربوية والاجتماعية من الصيام والصلاة معاً.", "hint": "تهذيب النفس والتضامن.", "solution": "يرسّخان مراقبة الله والانضباط والسكينة (تربوياً)، ويقوّيان المساواة والتكافل والشعور بالمحتاجين (اجتماعياً).", "rule": "الشعائر تجمع بين العبادة والأخلاق.", "common_error": "التركيز على الجانب الجسدي فقط."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "ما أثر الكسب الحلال على استقرار الاقتصاد الأسري والمجتمعي؟", "hint": "البركة، الثقة، اختفاء الغش.", "solution": "يُحلّ البركة والطمأنينة في الأسرة، ويُشيع الثقة في المعاملات التجارية ويحارب الغش والرشوة والبطالة.", "rule": "الأخلاق أساس التنمية.", "common_error": "حصر الأثر في الفرد وحده."}
            ],
            "quiz": [
                {"q": "راوي حديث «إن الله طيب لا يقبل إلا طيباً»:", "options": ["أنس بن مالك", "أبو هريرة", "ابن عمر", "عائشة"], "answer": 1},
                {"q": "حكم الكبير العاجز عن الصيام عجزاً دائماً:", "options": ["القضاء", "الإفطار والفدية", "الكفارة", "الصيام"], "answer": 1},
                {"q": "دفع مبلغ مالي لمن ينتفع به ويرد مثله دون زيادة هو:", "options": ["العارية", "القرض الحسن", "البيع", "الوقف"], "answer": 1},
                {"q": "من شروط قبول الدعاء في الحديث:", "options": ["رفع الصوت", "طيب المطعم والمشرب", "ترك العمل", "طول السفر فقط"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (ثانوية قايد أحمد)",
            "title": "فرض الفصل الثاني في العلوم الإسلامية (aTRF)",
            "body_html": "<p>1) استخرج دلائل قدرة الله من الأنعام 95–99.<br>2) حدّد الحكم التجويدي: <span class='rtl-inline'>مِنْ نِعْمَةٍ</span>، <span class='rtl-inline'>مِنْ حَكِيمٍ</span>، <span class='rtl-inline'>عَنْ سَيِّئَاتِهِمْ</span>، <span class='rtl-inline'>تَرْمِيهِمْ بِحِجَارَةٍ</span>.</p>",
            "solution_html": "<p>إدغام بغنة، إظهار حلقي، إخفاء حقيقي، إخفاء شفوي.</p>"
        },
        {
            "badge": "اختبار فصلي نموذجي (ساعة ونصف — 20 نقطة)",
            "title": "اختبار الفصل الثاني النموذجي في العلوم الإسلامية",
            "body_html": "<p><strong>الجزء 1 (12 ن):</strong> انطلاقاً من حديث أبي هريرة «إن الله طيب...»: عرّف بالصحابي، اذكر أسباب إجابة الدعاء، وبيّن علاقة الكسب الحلال باستقرار المجتمع.<br><strong>الجزء 2 (8 ن):</strong> وضّح الفرق بين العارية والقرض الحسن واذكر حكمة تشريع الصيام.</p>",
            "solution_html": "<p>يُصحّح حسب العناصر النموذجية: التعريف الكامل بأبي هريرة، السفر والتضرع وطيب الكسب، التفريق الدقيق بين رد العين (العارية) ورد المثل (القرض).</p>"
        }
    ]
}

FRANCAIS_SPEC = {
    "slug": "francais",
    "file_prefix": "Francais",
    "rtl": False,
    "lang": "fr",
    "title_web": "Français — 1AS TCST (Trimestre 2)",
    "subtitle_web": "Le texte explicatif & de vulgarisation · Procédés explicatifs · Voix passive · Cause/Conséquence",
    "title_print": "Français — 1re Année Secondaire (TCST)",
    "subtitle_print": "Trimestre 2 : Le discours objectivé & le texte explicatif (Programme Algérien)",
    "tagline_print": "Cours intelligent (5 étapes) · 12 exercices progressifs · Devoir & Composition blancs",
    "sources_note": "Cours original aligné au programme officiel algérien 1AS TCST T2 (0 PDF Français dans l'archive RAR)",
    "chapters": [
        {
            "title": "Le texte explicatif et ses procédés (définition, reformulation, illustration)",
            "step1_html": """
              <p><strong>Objectif :</strong> Identifier la visée explicative d'un texte scientifique et repérer les procédés qui facilitent la compréhension.</p>
              <ul>
                <li><strong>Définition :</strong> « est / désigne / signifie... »</li>
                <li><strong>Reformulation :</strong> « c'est-à-dire / autrement dit / en d'autres termes... »</li>
                <li><strong>Illustration :</strong> « par exemple / comme / tel que... »</li>
                <li><strong>Objectivité :</strong> Absence du « je », présent de vérité générale, tournures impersonnelles (« il existe », « on observe »).</li>
              </ul>
            """,
            "step2_html": "<p><strong>Méthode :</strong> Dans <em>« La photosynthèse, c'est-à-dire la fabrication de matière organique..., libère du dioxygène »</em>, « c'est-à-dire » introduit une <strong>reformulation</strong>.</p>",
            "mistakes_html": "<strong>Erreur fréquente :</strong> Confondre définition (verbe être/désigner) et reformulation (c'est-à-dire/autrement dit).",
            "exercises": [
                {"level": "easy", "level_label": "Facile 🟢", "prompt": "Identifiez le procédé : « Les énergies renouvelables, comme le solaire et l'éolien, sont propres. »", "hint": "Regardez « comme ».", "solution": "Illustration (exemple).", "rule": "comme / tel que ⇒ illustration.", "common_error": "Prendre l'exemple pour une définition."},
                {"level": "easy", "level_label": "Facile 🟢", "prompt": "Identifiez le procédé : « L'atmosphère désigne l'enveloppe gazeuse qui entoure la Terre. »", "hint": "Verbe « désigne ».", "solution": "Définition.", "rule": "est / désigne / signifie ⇒ définition.", "common_error": "Confondre avec la reformulation."},
                {"level": "med", "level_label": "Intermédiaire 🟡", "prompt": "Relevez deux marques d'objectivité dans un texte scientifique.", "hint": "Pronoms et temps verbal.", "solution": "1) Effacement de l'énonciateur (pas de « je », emploi du pronom « il » impersonnel). 2) Présent de vérité générale.", "rule": "Le texte explicatif est neutre et objectif.", "common_error": "Oublier le présent de vérité générale."},
                {"level": "med", "level_label": "Intermédiaire 🟡", "prompt": "Remplacez « autrement dit » par un autre marqueur de reformulation dans : « L'eau potable, autrement dit propre à la consommation, est précieuse. »", "hint": "« c'est-à-dire » ou « en d'autres termes ».", "solution": "« L'eau potable, <strong>c'est-à-dire</strong> propre à la consommation, est précieuse. »", "rule": "Reformuler = redire plus simplement.", "common_error": "Mettre « par exemple »."},
                {"level": "hard", "level_label": "Avancé 🔴", "prompt": "Quelle est la visée communicative d'un article expliquant le fonctionnement d'un vaccin ?", "hint": "Informer et faire comprendre.", "solution": "Une visée informative et explicative : faire comprendre un phénomène scientifique de manière claire et objective.", "rule": "Toujours préciser « pour faire comprendre / informer ».", "common_error": "Répondre « raconter une histoire »."},
                {"level": "hard", "level_label": "Avancé 🔴", "prompt": "Rédigez 4 lignes sur l'effet de serre avec 1 définition + 1 reformulation.", "hint": "Définition + « autrement dit ».", "solution": "L'effet de serre est un phénomène naturel qui retient la chaleur solaire dans l'atmosphère. Autrement dit, certains gaz agissent comme une vitre protectrice autour de la Terre.", "rule": "Définition + reformulation = explication claire.", "common_error": "Utiliser « je pense »."}
            ],
            "quiz": [
                {"q": "Le marqueur « autrement dit » introduit :", "options": ["Une cause", "Une reformulation", "Une opposition", "Un but"], "answer": 1},
                {"q": "Le temps verbal dominant dans un texte explicatif est :", "options": ["Le futur", "Le passé simple", "Le présent de vérité générale", "L'imparfait"], "answer": 2},
                {"q": "« Tel que » introduit :", "options": ["Une définition", "Une illustration", "Une conséquence", "Une négation"], "answer": 1},
                {"q": "Dans un texte explicatif objectivé, l'auteur :", "options": ["Exprime ses émotions", "S'efface (pas de « je »)", "Donne des ordres", "Invente une fiction"], "answer": 1}
            ]
        },
        {
            "title": "La voix passive et les rapports logiques (cause / conséquence)",
            "step1_html": """
              <p><strong>Objectif :</strong> Maîtriser la transformation active ↔ passive et exprimer la cause et la conséquence.</p>
              <div class="formula">Actif : Sujet + V + COD &nbsp;⇒&nbsp; Passif : COD + être (même temps) + Participe passé + par + Sujet</div>
            """,
            "step2_html": "<p><strong>Exemple résolu :</strong> « Les racines absorbent l'eau. » → « L'eau <strong>est absorbée</strong> par les racines. » (accord féminin singulier avec « eau »).</p>",
            "mistakes_html": "<strong>Attention :</strong> Au passé composé (« a absorbé ») ⇒ « a été absorbée ».",
            "exercises": [
                {"level": "easy", "level_label": "Facile 🟢", "prompt": "Complétez : « La récolte a augmenté ______ l'irrigation moderne. » (grâce à / à cause de)", "hint": "Effet positif.", "solution": "<strong>grâce à</strong>.", "rule": "grâce à (+), à cause de (-).", "common_error": "Utiliser à cause de."},
                {"level": "easy", "level_label": "Facile 🟢", "prompt": "Identifiez le rapport logique : « Il pleut, donc la terre est humide. »", "hint": "Mot « donc ».", "solution": "La <strong>conséquence</strong>.", "rule": "donc / par conséquent / c'est pourquoi ⇒ conséquence.", "common_error": "Confondre avec la cause."},
                {"level": "med", "level_label": "Intermédiaire 🟡", "prompt": "Mettez au passif : « La chlorophylle capte l'énergie lumineuse. »", "hint": "Féminin singulier.", "solution": "« L'énergie lumineuse <strong>est captée</strong> par la chlorophylle. »", "rule": "Accord du participe passé avec le sujet passif.", "common_error": "Oublier le -e de captée."},
                {"level": "med", "level_label": "Intermédiaire 🟡", "prompt": "Mettez au passif : « Les chercheurs ont découvert un vaccin. »", "hint": "Passé composé.", "solution": "« Un vaccin <strong>a été découvert</strong> par les chercheurs. »", "rule": "Conserver le temps de l'actif sur « être ».", "common_error": "Mettre « est découvert »."},
                {"level": "hard", "level_label": "Avancé 🔴", "prompt": "Reliez par la cause puis par la conséquence : « Pollution de l'air / maladies respiratoires ».", "hint": "parce que / c'est pourquoi.", "solution": "Cause : « Les maladies augmentent parce que l'air est pollué. » Conséquence : « L'air est pollué, c'est pourquoi les maladies augmentent. »", "rule": "Inversion logique cause/conséquence.", "common_error": "Placer « donc » devant la cause."},
                {"level": "hard", "level_label": "Avancé 🔴", "prompt": "Transformez à la voix active : « La planète est réchauffée par les gaz à effet de serre. »", "hint": "Remettez le complément d'agent en sujet.", "solution": "« Les gaz à effet de serre réchauffent la planète. »", "rule": "Passif → Actif : supprimer « être » et « par ».", "common_error": "Changer le temps (présent)."}
            ],
            "quiz": [
                {"q": "À la voix passive, « Les chercheurs ont découvert un vaccin » devient :", "options": ["Un vaccin est découvert...", "Un vaccin a été découvert par les chercheurs.", "Un vaccin fut découvert...", "Un vaccin sera découvert..."], "answer": 1},
                {"q": "« Par conséquent » exprime :", "options": ["La cause", "Le but", "La conséquence", "La concession"], "answer": 2},
                {"q": "Dans « Grâce à la pluie, les plantes poussent », « grâce à » est suivi d'un :", "options": ["Verbe conjugué", "Groupe nominal", "Adverbe", "Pronom relatif"], "answer": 1},
                {"q": "Le participe passé employé avec « être » s'accorde avec :", "options": ["Le COD", "Le sujet", "Le complément d'agent", "Rien"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "Devoir blanc original — 1AS TCST T2",
            "title": "Devoir surveillé T2 — Le dessalement de l'eau de mer",
            "body_html": '<p><strong>Texte : Dessaler l’eau de mer</strong></p><p>Le dessalement est l’ensemble des techniques qui retirent le sel de l’eau de mer, c’est-à-dire qui la rendent propre à la consommation. Les pays où les pluies sont rares y ont de plus en plus recours.</p><p>La technique la plus répandue est l’osmose inverse. L’eau est d’abord filtrée afin d’éliminer le sable et les algues. Une pompe la pousse ensuite, sous une forte pression, à travers une membrane très fine qui retient le sel. Enfin, on ajoute à l’eau obtenue des minéraux avant de la distribuer.</p><p>En Algérie, plusieurs stations installées sur la côte alimentent de grandes villes. Cependant, ce procédé consomme beaucoup d’énergie et rejette une saumure, autrement dit une eau très salée, qu’il faut disperser avec soin.</p><p>1) Quelle est la visée du texte ?<br>2) Relevez une définition et une reformulation.<br>3) Citez les trois étapes de l’osmose inverse.<br>4) Mettez au passif : « Les stations produisent l’eau potable. »</p>',
            "solution_html": '<p>1) Visée explicative : faire comprendre ce qu’est le dessalement.<br>2) Définition : « Le dessalement est l’ensemble des techniques qui retirent le sel de l’eau de mer ». Reformulation : « c’est-à-dire… » ou « autrement dit, une eau très salée ».<br>3) Filtrage, passage sous pression à travers la membrane, ajout de minéraux.<br>4) « L’eau potable est produite par les stations. »</p>'
        },
        {
            "badge": "Composition blanche T2 (2 heures — 20 points)",
            "title": "Composition du 2e Trimestre — Texte explicatif sur l'énergie solaire",
            "body_html": '<p><strong>Texte : L’énergie solaire</strong></p><p>L’énergie solaire est l’énergie que l’on tire du rayonnement du Soleil. On peut l’utiliser de deux manières. Les capteurs thermiques chauffent directement de l’eau, par exemple pour les douches d’une maison. Les panneaux photovoltaïques, eux, transforment la lumière en électricité.</p><p>Cette énergie est dite renouvelable, c’est-à-dire qu’elle ne s’épuise pas à l’échelle d’une vie humaine. De plus, les panneaux ne rejettent pas de fumée pendant leur fonctionnement. Le Sahara algérien reçoit un fort ensoleillement ; c’est pourquoi il offre un grand potentiel.</p><p>Toutefois, les panneaux ne produisent rien la nuit. Il faut donc stocker l’électricité ou la compléter par une autre source.</p><p><strong>Compréhension (14 pts) :</strong><br>1) Relevez deux marques d’objectivité.<br>2) Relevez un procédé d’illustration.<br>3) Relevez un rapport de conséquence.<br>4) Mettez au passif : « Les panneaux photovoltaïques transforment la lumière en électricité. »<br><strong>Production écrite (6 pts) :</strong> Rédigez un paragraphe explicatif de 6 lignes sur l’importance du recyclage, avec une définition et un rapport de conséquence.</p>',
            "solution_html": '<p>1) Emploi de « on » et de la troisième personne, présent de vérité générale, absence de « je ».<br>2) « par exemple pour les douches d’une maison ».<br>3) « c’est pourquoi il offre un grand potentiel » ou « Il faut donc stocker l’électricité ».<br>4) « La lumière est transformée en électricité par les panneaux photovoltaïques. »<br><strong>Production :</strong> vérifier la définition, le connecteur de conséquence et l’objectivité.</p>'
        }
    ]
}

ANGLAIS_SPEC = {
    "slug": "anglais",
    "file_prefix": "Anglais",
    "rtl": False,
    "lang": "en",
    "title_web": "English — 1AS TCST (Term 2)",
    "subtitle_web": "Our Findings Show (Reported Speech) & Back to Nature (Conditionals 0 & 1, Environment)",
    "title_print": "English — 1st Year Secondary (TCST)",
    "subtitle_print": "Term 2: Communication & Press (Reported Speech) · Environment (Conditionals)",
    "tagline_print": "Smart 5-Step Lesson · 12 Progressive Exercises · Term 2 Test & Mock Exam",
    "sources_note": "Original course aligned to the Algerian 1AS TCST Term 2 curriculum (0 English PDFs in RAR archive)",
    "chapters": [
        {
            "title": "Unit: Our Findings Show — Reported Speech (Statements & Questions)",
            "step1_html": """
              <p><strong>Objective:</strong> Report survey findings and interviews accurately.</p>
              <div class="formula">Present Simple → Past Simple &nbsp;|&nbsp; will → would &nbsp;|&nbsp; can → could &nbsp;|&nbsp; tomorrow → the next day</div>
            """,
            "step2_html": "<p><strong>Worked Example:</strong> <em>Ryan said, \"I use the internet.\"</em> → <strong>Ryan said that he used the internet.</strong></p>",
            "mistakes_html": "<strong>Common Mistake:</strong> Never keep <em>do/did</em> or a question mark in reported questions: <em>He asked if I liked reading</em>.",
            "exercises": [
                {"level": "easy", "level_label": "Easy 🟢", "prompt": "Report: <em>Karim said, \"We read newspapers every morning.\"</em>", "hint": "we → they; read → read (past).", "solution": "Karim said that <strong>they read</strong> newspapers every morning.", "rule": "Shift pronouns and tense.", "common_error": "Keeping 'we'."},
                {"level": "easy", "level_label": "Easy 🟢", "prompt": "Report: <em>Amina said, \"I am preparing my project.\"</em>", "hint": "am → was.", "solution": "Amina said that <strong>she was preparing</strong> her project.", "rule": "Present Continuous → Past Continuous.", "common_error": "Keeping 'am'."},
                {"level": "med", "level_label": "Intermediate 🟡", "prompt": "Report: <em>The journalist asked me, \"Do you check your sources?\"</em>", "hint": "Use « if ».", "solution": "The journalist asked me <strong>if I checked</strong> my sources.", "rule": "asked + if + Subject + Verb.", "common_error": "Writing 'if did I check'."},
                {"level": "med", "level_label": "Intermediate 🟡", "prompt": "Report: <em>He asked, \"Where do teenagers get their news?\"</em>", "hint": "Keep 'where', drop 'do'.", "solution": "He asked <strong>where teenagers got</strong> their news.", "rule": "Wh-word + Subject + Past Verb.", "common_error": "Writing 'where did teenagers get'."},
                {"level": "hard", "level_label": "Advanced 🔴", "prompt": "Report: <em>The teacher told us, \"You will present your survey tomorrow.\"</em>", "hint": "will → would; tomorrow → the next day.", "solution": "The teacher told us that <strong>we would present</strong> our survey <strong>the next day</strong>.", "rule": "Shift modals and time expressions.", "common_error": "Forgetting 'tomorrow'."},
                {"level": "hard", "level_label": "Advanced 🔴", "prompt": "Write 3 sentences reporting a mini-survey among 20 classmates about smartphone use.", "hint": "Use « Most students said that... », « Half of them told me... ».", "solution": "I surveyed 20 classmates about smartphones. Most students said that they used them for homework. Only five students told me that they played games every day.", "rule": "Combine quantifiers + reported speech.", "common_error": "Mixing direct quotes inside reported clauses."}
            ],
            "quiz": [
                {"q": "She said, \"I am ready.\" → She said she ______ ready.", "options": ["is", "was", "were", "will be"], "answer": 1},
                {"q": "Which reporting verb requires an object?", "options": ["said", "told", "replied", "answered"], "answer": 1},
                {"q": "\"Can\" in reported speech becomes:", "options": ["can", "could", "will", "would"], "answer": 1},
                {"q": "\"Today\" in reported speech shifts to:", "options": ["yesterday", "that day", "the next day", "now"], "answer": 1}
            ]
        },
        {
            "title": "Unit: Back to Nature — Conditional Types 0 & 1 and Environment",
            "step1_html": """
              <p><strong>Objective:</strong> Express scientific facts (Type 0) and real future warnings/solutions (Type 1).</p>
              <div class="formula">Type 0: If + Present, Present &nbsp;|&nbsp; Type 1: If + Present, will + Base Verb</div>
            """,
            "step2_html": "<p><strong>Worked Example:</strong> <em>If factories dump waste into rivers, fish will die.</em> (Never put <em>will</em> after <em>If</em>!)</p>",
            "mistakes_html": "<strong>Rule:</strong> NEVER write <em>If it will rain</em>; write <em>If it rains</em>.",
            "exercises": [
                {"level": "easy", "level_label": "Easy 🟢", "prompt": "Complete (Type 0): <em>If you heat ice, it ______ (melt).</em>", "hint": "3rd person singular.", "solution": "<strong>melts</strong>.", "rule": "Type 0 = general truth.", "common_error": "Missing -s."},
                {"level": "easy", "level_label": "Easy 🟢", "prompt": "Match: Deforestation / Recycling / Global warming.", "hint": "Trees / Reusing materials / Earth temperature.", "solution": "Deforestation = cutting down trees; Recycling = turning waste into new products; Global warming = rise in Earth's temperature.", "rule": "Master core unit vocabulary.", "common_error": "Confusing recycling and pollution."},
                {"level": "med", "level_label": "Intermediate 🟡", "prompt": "Complete (Type 1): <em>If we ______ (plant) more trees, the air ______ (become) cleaner.</em>", "hint": "Present + will.", "solution": "If we <strong>plant</strong> more trees, the air <strong>will become</strong> cleaner.", "rule": "Type 1: If + Present, will + Verb.", "common_error": "Putting 'will' in the If-clause."},
                {"level": "med", "level_label": "Intermediate 🟡", "prompt": "Complete: <em>If people ______ (not/save) water, future generations ______ (suffer).</em>", "hint": "Negative Present Simple: do not save.", "solution": "If people <strong>do not save</strong> water, future generations <strong>will suffer</strong>.", "rule": "Negative Type 1 uses don't/doesn't.", "common_error": "Writing 'not save' without 'do'."},
                {"level": "hard", "level_label": "Advanced 🔴", "prompt": "Rewrite using « As a result »: <em>Factories release toxic gases. The ozone layer is damaged.</em>", "hint": "Cause. As a result, Effect.", "solution": "Factories release toxic gases. <strong>As a result</strong>, the ozone layer is damaged.", "rule": "Use link words of consequence.", "common_error": "Using 'because' before the effect."},
                {"level": "hard", "level_label": "Advanced 🔴", "prompt": "Write a 4-sentence paragraph proposing 2 solutions to plastic pollution.", "hint": "First / Second / Type 1 conditional.", "solution": "Plastic pollution harms our oceans and cities. First, citizens should use reusable bags. Second, authorities must install recycling bins everywhere. If everyone cooperates, our environment will become cleaner.", "rule": "Modals + Conditionals.", "common_error": "Listing fragments instead of full sentences."}
            ],
            "quiz": [
                {"q": "If we protect forests, wildlife ______ survive.", "options": ["will", "would", "did", "is"], "answer": 0},
                {"q": "Which word means 'cutting down trees'?", "options": ["Recycling", "Deforestation", "Irrigation", "Conservation"], "answer": 1},
                {"q": "Type 0 Conditional expresses:", "options": ["Impossible past", "Scientific facts", "Wishes", "Regrets"], "answer": 1},
                {"q": "Which sentence is grammatically correct?", "options": ["If it will rain, I stay home.", "If it rains, I will stay home.", "If it rained, I will stay home.", "If it rain, I stay."], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "Original Training Test — 1AS TCST Term 2",
            "title": "Term 2 Quiz — Reported Speech & Conditionals",
            "body_html": "<p>1) Report: <em>Amine said, \"Solar energy reduces pollution.\"</em><br>2) Correct the verbs: <em>If people (not/protect) nature, pollution (increase).</em></p>",
            "solution_html": "<p>1) Amine said that solar energy reduced (or reduces) pollution. 2) If people <strong>do not protect</strong> nature, pollution <strong>will increase</strong>.</p>"
        },
        {
            "badge": "Term 2 Mock Exam (2 Hours — 20 Points)",
            "title": "Term 2 Final Mock Exam — Environment & Press",
            "body_html": '<p><strong>Text:</strong> Algeria gets a lot of sunshine, especially in the Sahara. A science teacher in Algiers, Mrs Amel, asked her class to write about clean energy for the school newspaper. Her student Yacine said, “Solar panels can give electricity to villages in the desert.” His classmate Lina added, “We must also save energy at home and at school.” The students explained that solar energy does not produce smoke while the panels are working. However, panels do not work at night, so the electricity has to be stored or completed by other sources. The class decided to publish the article in March.</p><p><strong>Part 1 (14 pts)</strong><br>A. Comprehension: 1) Where does Algeria get a lot of sunshine? 2) Why did the class write about clean energy? 3) Give one problem with solar panels.<br>B. Report: 1) Yacine said, “Solar panels can give electricity to villages in the desert.” 2) Lina said, “We must save energy.”<br>C. Complete (Conditional Type 1): 1) If we (save) energy, we (protect) nature. 2) If the sun (shine), the panels (produce) electricity.<br><strong>Part 2 (6 pts):</strong> Write a short paragraph on how students can keep their school green.</p>',
            "solution_html": '<p>A. 1) Especially in the Sahara. 2) Because their teacher asked them to, for the school newspaper. 3) They do not work at night.<br>B. 1) Yacine said that solar panels could give electricity to villages in the desert. 2) Lina said that they had to save energy.<br>C. 1) save / will protect. 2) shines / will produce.<br>Part 2: clear topic sentence, two or three supporting ideas, correct tenses.</p>'
        }
    ]
}

if __name__ == "__main__":
    from ryan_1as_perseverance import apply_perseverance_updates
    specs = {s["slug"]: s for s in (ARABE_SPEC, ISLAMIA_SPEC, FRANCAIS_SPEC, ANGLAIS_SPEC)}
    for spec in specs.values():
        if spec["slug"] in DEEP_GUIDES:
            for ch, g in zip(spec["chapters"], DEEP_GUIDES[spec["slug"]]):
                ch["step1_html"] = g["step1_html"]
                ch["step2_html"] = g["step2_html"]
        for ev in spec["evaluations"]:
            if ev.get("authentic") is None:
                ev["authentic"] = ("DZExams" in ev["badge"] or "VUpJ" in ev["badge"])
    apply_perseverance_updates(specs)
    for spec in specs.values():
        res = build_subject(spec)
        print("BUILT:", res)
