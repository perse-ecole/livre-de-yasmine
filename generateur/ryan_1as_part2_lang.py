"""Génération des matières littéraires/islamiques 1AS TCST T2 : Arabe, Islamia, Français, Anglais."""
from ryan_1as_builder import build_subject

ARABE_SPEC = {
    "slug": "arabe",
    "file_prefix": "Arabe",
    "rtl": True,
    "lang": "ar",
    "title_web": "اللغة العربية وآدابها — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "الأدب في صدر الإسلام والأموي · البلاغة (التشبيه والاستعارة) · القواعد والصرف",
    "title_print": "اللغة العربية وآدابها — 1 ج م ع ت",
    "subtitle_print": "الفصل الثاني: نصوص صدر الإسلام · البلاغة · اسم الفاعل والمفعول والممنوع من الصرف",
    "tagline_print": "الدرس الذكي (5 خطوات) + منهجية البناء الفكري واللغوي + تطبيقات",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع اللغة العربية 1AS TCST T2 في أرشيف DZExams",
    "chapters": [
        {
            "title": "منهجية البناء الفكري: الشعر في صدر الإسلام وبني أمية",
            "step1_html": """
              <p><strong>الهدف:</strong> تحليل نص شعري من عصر صدر الإسلام أو العصر الأموي، واستخراج الفكرة العامة والأفكار الأساسية والقيم.</p>
              <ul>
                <li><strong>خصائص شعر صدر الإسلام:</strong> التأثر بالقرآن الكريم، تهذيب الألفاظ، الدفاع عن الدعوة والفتوحات، ونبذ العصبية القبلية.</li>
                <li><strong>أنماط النصوص الشائعة في الفصل الثاني:</strong> النمط الحجاجي (الإقناع بالحجة والدليل)، والنمط الوصفي/السردي في شعر الحماسة والطبيعة.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>كيف أجيب عن أسئلة البناء الفكري بذكاء؟</strong></p>
              <p><strong>الخطوة 1:</strong> اقرأ النص مرتين وحدد العصر (جاهلي / إسلامي / أموي) والموضوع (مدح، رثاء، فخر، زهد).</p>
              <p><strong>الخطوة 2:</strong> في سؤال «النمط»، اذكر النمط + مؤشرين مع التمثيل من النص (مثال: الحجاج ← أدوات التوكيد + التعليل).</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> ذكر النمط دون تقديم مؤشرات أو أمثلة من النص مما يُضيع نصف العلامة.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "اذكر أثرين للقرآن الكريم في لغة الشعر وأغراضه في عصر صدر الإسلام.",
                    "hint": "فكّر في المعجم الديني وفي تراجع الهجاء القبلي.",
                    "solution": "1) سهولة الألفاظ وهجر الغريب الوحشي وإدخال مصطلحات إسلامية (الجنة، الجهاد، التقوى). 2) توجيه الشعر لخدمة الدعوة والرد على خصومها.",
                    "rule": "الأدب مرآة لعصره وقيمه.",
                    "common_error": "الخلط بين خصائص العصر الجاهلي وصدر الإسلام."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "حدّد مؤشرين للنمط الحجاجي في خطبة أو قصيدة ذات طابع إقناعي.",
                    "hint": "أدوات التوكيد والربط المنطقي.",
                    "solution": "استعمال أدوات التوكيد (<span class='rtl-inline'>إنّ، قد، لام التوكيد</span>) وروابط التعليل والاستنتاج (<span class='rtl-inline'>لأنّ، إذن، فـ</span>) مع الاستشهاد بالحجج.",
                    "rule": "كل نمط يُثبت بمؤشرين + مثالين من النص.",
                    "common_error": "ذكر اسم النمط فقط دون تمثيل."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "لخّص مضمون ثلاثة أبيات شعرية بأسلوبك الخاص في فقرة متماسكة (لا تتجاوز 3 أسطر).",
                    "hint": "استعمل ضمير الغائب وتجنب النسخ الحرفي لألفاظ الشاعر.",
                    "solution": "يُصاغ التلخيص بضمير الغائب، مع الجمع بين الأفكار الأساسية في النص وحذف الشواهد والتكرار، واحترام تسلسل المعاني.",
                    "rule": "التلخيص يعيد بناء المعنى بأسلوبك دون إخلال.",
                    "common_error": "التحدث بضمير المتكلم (يقول الشاعر: أنا...) بدل التلخيص المباشر."
                }
            ],
            "quiz": [
                {"q": "من خصائص شعر صدر الإسلام:", "options": ["الفخر بالقبيلة والعصبية", "التأثر بألفاظ القرآن ومعانيه", "تعقيد الألفاظ", "وصف الخمر"], "answer": 1},
                {"q": "لإثبات النمط الغالب في البكالوريا والثانوي يجب ذكر:", "options": ["العنوان فقط", "النمط + مؤشراته + التمثيل من النص", "اسم الشاعر", "عدد الأبيات"], "answer": 1}
            ]
        },
        {
            "title": "البلاغة: التشبيه، الاستعارة والكناية",
            "step1_html": """
              <p><strong>الهدف:</strong> التمييز بدقة بين التشبيه (بأركانه الأربعة) والاستعارة (المكنية والتصريحية) والكناية مع بيان أثرها البلاغي.</p>
              <ul>
                <li><strong>التشبيه التام:</strong> المشبه + أداة التشبيه + المشبه به + وجه الشبه (مثال: العلمُ كالنورِ في الهداية).</li>
                <li><strong>الاستعارة:</strong> تشبيه حُذف أحد طرفيه (المشبه به ← مكنية، المشبه ← تصريحية).</li>
                <li><strong>أثرها البلاغي:</strong> تقوية المعنى وتوضيحه، التشخيص أو التجسيم، وإثارة خيال القارئ.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> اشرح الصورة البيانية: «ضحكتِ السماءُ بقطراتِ المطر».</p>
              <p><strong>الخطوة 1:</strong> هل الضحك حقيقي للسماء؟ لا، هو تعبير مجازي.</p>
              <p><strong>الخطوة 2:</strong> شبّه الشاعر السماء بإنسان يضحك، فذكر المشبه (السماء) وحذف المشبه به (الإنسان) وترك قرينة تدل عليه (ضحكت) ⇒ <strong>استعارة مكنية</strong>.</p>
              <p><strong>الأثر البلاغي:</strong> تشخيص الطبيعة وبعث الحياة فيها.</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> تصنيف الاستعارة تشبيهاً بليغاً! تذكّر: في التشبيه البليغ يوجد <strong>الطرفان معاً</strong> (المشبه والمشبه به)، مثل: «العلمُ نورٌ».",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "حدّد نوع الصورة البيانية في كل جملة: 1) «الأمُّ مدرسةٌ» 2) «بكتِ الغيومُ».",
                    "hint": "تأمل وجود الطرفين في الأولى وحذف المشبه به في الثانية.",
                    "solution": "1) تشبيه بليغ (ذكر المشبه الأم والمشبه به مدرسة وحذفت الأداة ووجه الشبه). 2) استعارة مكنية (شبه الغيوم بالإنسان الذي يبكي).",
                    "rule": "تشبيه بليغ = طرفان مذكوران | استعارة = طرف محذوف.",
                    "common_error": "اعتبار «الأم مدرسة» استعارة."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "اشرح الكناية في قولنا: «فلانٌ نظيفُ اليدِ» وبيّن سرّ بلاغتها.",
                    "hint": "المعنى الحقيقي ممكن لكن المقصود معنى ملازم له.",
                    "solution": "كناية عن صفة الأمانة والنزاهة والعفة. سر بلاغتها: الإتيان بالمعنى مصحوباً بالدليل في إيجاز وتجسيم.",
                    "rule": "الكناية تعبير أريد به لازم معناه مع جواز إرادة المعنى الأصلي.",
                    "common_error": "الخلط بين الكناية والاستعارة (في الكناية المعنى الحقيقي ممكن)."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "بيّن نوع الاستعارة في: «طلعَ البدرُ علينا» (في الترحيب بالرسول ﷺ) واشرحها.",
                    "hint": "المقصود بالبدر هنا إنسان، فهل ذُكر المشبه أم المشبه به؟",
                    "solution": "استعارة تصريحية: شبّه الرسول ﷺ بالبدر في الإشراق والهداية، فحذف المشبه وصرّح بالمشبه به (البدر).",
                    "rule": "التصريحية يُصرَّح فيها بالمشبه به ويُحذف المشبه.",
                    "common_error": "تسميتها استعارة مكنية."
                }
            ],
            "quiz": [
                {"q": "جملة «الجنديُّ أسدٌ في الشجاعة» هي:", "options": ["تشبيه تام", "تشبيه مؤكد", "تشبيه بليغ", "استعارة مكنية"], "answer": 1},
                {"q": "تسمى الاستعارة مكنية عندما يُحذف:", "options": ["المشبه", "المشبه به", "الأداة فقط", "وجه الشبه"], "answer": 1}
            ]
        },
        {
            "title": "القواعد والصرف: المشتقات (اسم الفاعل والمفعول) والممنوع من الصرف",
            "step1_html": """
              <p><strong>الهدف:</strong> صياغة اسم الفاعل واسم المفعول وإعراب الممنوع من الصرف بعلامته الفرعية.</p>
              <ul>
                <li><strong>اسم الفاعل:</strong> من الثلاثي على وزن <span class="rtl-inline">فاعِل</span> (كاتِب)، ومن غير الثلاثي بإبدال حرف المضارعة ميماً مضمومة وكسر ما قبل الآخر (<span class="rtl-inline">مُجْتَهِد</span>).</li>
                <li><strong>اسم المفعول:</strong> من الثلاثي على وزن <span class="rtl-inline">مَفْعُول</span> (مَكْتُوب)، ومن غير الثلاثي ميم مضمومة وفتح ما قبل الآخر (<span class="rtl-inline">مُحْتَرَم</span>).</li>
                <li><strong>الممنوع من الصرف:</strong> اسم لا يُنوّن ويُجر بالفتحة نيابة عن الكسرة إلا إذا عُرّف بـ «ال» أو أضيف.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> أعرب كلمة «مساجدَ» في: «صلّيتُ في مساجدَ واسعةٍ» و «صلّيتُ في المساجدِ».</p>
              <p><strong>الأولى:</strong> اسم مجرور بـ«في» وعلامة جره <strong>الفتحة نيابة عن الكسرة</strong> لأنّه ممنوع من الصرف (صيغة منتهى الجموع).</p>
              <p><strong>الثانية:</strong> اسم مجرور بـ«في» وعلامة جره <strong>الكسرة الظاهرة</strong> لأنّه معرّف بـ «ال».</p>
            """,
            "mistakes_html": "<strong>تنبيه:</strong> في غير الثلاثي، الكسر قبل الآخر لاسم الفاعل (مُكْرِم) والفتح لاسم المفعول (مُكْرَم).",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "صُغ اسم الفاعل واسم المفعول من الفعلين: «عَلِمَ» و«أَتْقَنَ».",
                    "hint": "الأول ثلاثي والثاني رباعي (مضارعه يُتْقِنُ).",
                    "solution": "عَلِمَ ← عالِم / مَعْلُوم. أَتْقَنَ ← مُتْقِن / مُتْقَن.",
                    "rule": "الثلاثي: فاعل/مفعول | غير الثلاثي: ميم مضمومة + كسر/فتح ما قبل الآخر.",
                    "common_error": "صياغة اسم الفاعل من غير الثلاثي على وزن فاعل."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "استخرج الممنوع من الصرف وبيّن سبب منعه في: «سافرتُ إلى صحراءَ شاسعةٍ مع إبراهيمَ».",
                    "hint": "ابحث عن ألف التأنيث الممدودة والعلم الأعجمي.",
                    "solution": "«صحراءَ»: اسم مختوم بألف التأنيث الممدودة. «إبراهيمَ»: علم أعجمي زائد على ثلاثة أحرف.",
                    "rule": "الممنوع من الصرف يُجر بالفتحة نيابة عن الكسرة.",
                    "common_error": "تنوين العلم الأعجمي أو الاسم المختوم بألف ممدودة زائدة."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "اضبط بالشكل وأعرب «أفضلَ» في: «نلتقي في مكانٍ أفضلَ».",
                    "hint": "«أفضل» صفة على وزن أفعل (ممنوع من الصرف) تصف نكرة مجرورة.",
                    "solution": "أفضلَ: نعت مجرور وعلامة جره الفتحة نيابة عن الكسرة لأنّه ممنوع من الصرف (صفة على وزن أفعل).",
                    "rule": "النعت يتبع المنعوت في الإعراب لا في نوع الحركة الفرعية.",
                    "common_error": "جر «أفضل» بالكسرة أو جعله منصوباً."
                }
            ],
            "quiz": [
                {"q": "اسم المفعول من الفعل «اِسْتَخْرَجَ» هو:", "options": ["مُسْتَخْرِج", "مُسْتَخْرَج", "خَارِج", "مَخْرُوج"], "answer": 1},
                {"q": "يُجرّ الممنوع من الصرف بالكسرة الظاهرة إذا:", "options": ["كان نكرة", "عُرّف بـ «ال» أو أضيف", "كان جمعاً", "وقع فاعلاً"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع نموذجي للفصل الثاني — 1 ج م ع ت",
            "title": "نموذج فرض الفصل الثاني في اللغة العربية (بناء فكري + لغوي)",
            "body_html": "<p><strong>السند:</strong> نص في الحكمة والدعوة إلى العلم والأخلاق.<br>1) استخرج من النص قيمة تربوية وأخرى اجتماعية.<br>2) حدّد نوع الصورة البيانية في: «العلمُ مصباحُ العقولِ».<br>3) أعرب كلمة «مصابيحَ» في جملة: «اهتدينا بمصابيحَ مضيئةٍ».</p>",
            "solution_html": "<p>1) قيمة تربوية: طلب العلم؛ قيمة اجتماعية: التعاون ونفع الناس.<br>2) تشبيه بليغ (العلم مشبه، مصباح مشبه به).<br>3) مصابيحَ: اسم مجرور بالباء وعلامة جره الفتحة نيابة عن الكسرة لأنّه ممنوع من الصرف (صيغة منتهى الجموع).</p>"
        }
    ]
}

ISLAMIA_SPEC = {
    "slug": "islamia",
    "file_prefix": "Islamia",
    "rtl": True,
    "lang": "ar",
    "title_web": "العلوم الإسلامية — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "القرآن والقدرة الإلهية · حديث الكسب الحلال · الصلاة والصيام · أحكام النون الساكنة والتنوين",
    "title_print": "العلوم الإسلامية — 1 ج م ع ت",
    "subtitle_print": "الفصل الثاني: دلائل قدرة الله · الكسب الحلال · شعائر الإسلام · أحكام التجويد",
    "tagline_print": "الدرس الذكي (5 خطوات) + نصوص شرعية مضبوطة + مواضيع DZExams محقّقة",
    "sources_note": "مواضيع DZExams 1AS T2 الموثّقة (aTRF / blJlaGFv / dzexams-1as-tarbia-islamia.pdf)",
    "chapters": [
        {
            "title": "من دلائل قدرة الله تعالى في الكون (الأنعام 95–99) وأحكام النون الساكنة",
            "step1_html": """
              <p><strong>الهدف:</strong> استخراج دلائل قدرة الله من سورة الأنعام (95–99) وتطبيق أحكام النون الساكنة والتنوين بدقة.</p>
              <ul>
                <li><strong>دلائل القدرة الإلهية:</strong> فلق الحب والنوى، إخراج الحي من الميت، فلق الإصباح، جعل الشمس والقمر حسباناً، والنجوم للاهتداء.</li>
                <li><strong>أحكام النون الساكنة والتنوين:</strong>
                  <br>• <strong>الإظهار الحلقي:</strong> عند (ء هـ ع ح غ خ) ← مثل: <span class="rtl-inline">مِنْ حَكِيمٍ</span>.
                  <br>• <strong>الإدغام:</strong> عند (يرملون) بغنة (ينمو) أو بغير غنة (ل ر) ← مثل: <span class="rtl-inline">لَهُمْ مَغْفِرَةٌ / مِنْ نِعْمَةٍ</span>.
                  <br>• <strong>الإقلاب:</strong> عند (ب) ← قلب النون ميماً مخفاة.
                  <br>• <strong>الإخفاء الحقيقي:</strong> عند باقي الحروف (15 حرفاً) ← مثل: <span class="rtl-inline">كُنْتُمْ</span>.
                </li>
              </ul>
            """,
            "step2_html": """
              <p><strong>منهجية تحديد حكم التجويد في الامتحان:</strong></p>
              <p><strong>الخطوة 1:</strong> ابحث عن النون الساكنة (نْ) أو التنوين (ـً ـٍ ـٌ) أو الميم الساكنة.</p>
              <p><strong>الخطوة 2:</strong> انظر إلى <strong>الحرف الذي يليها مباشرة</strong> (ولو في الكلمة الموالية)، ثم طبّق القاعدة:</p>
              <p>مثال من موضوع DZExams: «<span class="rtl-inline">مِنْ حَكِيمٍ</span>» ← بعد النون الساكنة جاء حرف «ح» (من حروف الحلق) ⇒ <strong>إظهار حلقي</strong>.</p>
            """,
            "mistakes_html": "<strong>تنبيه مهم:</strong> في أحكام الميم الساكنة: قبل «ب» يسمى <strong>إخفاءً شفوياً</strong> (مثل: تَرْمِيهِمْ بِحِجَارَةٍ)، وقبل «م» إدغاماً شفوياً، وقبل الباقي إظهاراً شفوياً.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "اشرح الكلمتين القرآنيتين: «مُسْتَوْدَعٌ» و«يَنْعِهِ» (الواردتين في سورة الأنعام).",
                    "hint": "الأولى تتعلق بموضع حفظ الشيء أو الجنين، والثانية بنضج الثمار.",
                    "solution": "«مُسْتَوْدَعٌ»: موضع الاستقرار المؤقت (كالرحم أو القبر). «يَنْعِهِ»: نضجه وطيبه عند الإثمار.",
                    "rule": "فهم المفردات القرآنية يثبّت استنباط الفوائد.",
                    "common_error": "الخلط بين المستقر والمستودع."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "بيّن نوع الحكم التجويدي في: 1) <span class='rtl-inline'>مِنْ نِعْمَةٍ</span> 2) <span class='rtl-inline'>كُنْتُمْ</span> 3) <span class='rtl-inline'>تَرْمِيهِمْ بِحِجَارَةٍ</span>.",
                    "hint": "حدّد أولاً هل الحرف الساكن نون أم ميم.",
                    "solution": "1) إدغام بغنة (نْ + ن). 2) إخفاء حقيقي (نْ + ت). 3) إخفاء شفوي (مْ + ب).",
                    "rule": "نْ + حروف ينمو = إدغام بغنة | مْ + ب = إخفاء شفوي.",
                    "common_error": "تسمية «ترميهم بحجارة» إقلاباً (الإقلاب للنون الساكنة فقط)."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "استخرج 3 فوائد وأحكام من آيات فلق الحب والنوى (الأنعام 95–99) واربطها بمسؤولية المسلم تجاه الكون.",
                    "hint": "اربط بين إبداع الخلق ووجوب الشكر والتدبر وحفظ البيئة.",
                    "solution": "1) إثبات وحدانية الله وقدرته على البعث. 2) وجوب التفكر في آيات الله الكونية. 3) شكر الله على تسخير الشمس والقمر والنجوم والنبات لخدمة الإنسان.",
                    "rule": "القرآن يدعو إلى الإيمان القائم على التأمل والعلم.",
                    "common_error": "سرد الآيات نثراً دون صياغة فوائد مركّزة."
                }
            ],
            "quiz": [
                {"q": "الحكم التجويدي في «مِنْ حَكِيمٍ» هو:", "options": ["إدغام", "إظهار حلقي", "إخفاء", "إقلاب"], "answer": 1},
                {"q": "عدد حروف الإظهار الحلقي هو:", "options": ["4", "6", "15", "2"], "answer": 1}
            ]
        },
        {
            "title": "الكسب الحلال (حديث أبي هريرة) وشعيرتا الصلاة والصيام",
            "step1_html": """
              <p><strong>الهدف:</strong> استيعاب أهمية الكسب الحلال وأثره في قبول الدعاء، ومعرفة أحكام الصلاة والصيام.</p>
              <p><strong>الحديث النبوي:</strong> عن أبي هريرة رضي الله عنه قال: قال رسول الله ﷺ: «أَيُّهَا النَّاسُ إِنَّ اللَّهَ طَيِّبٌ لَا يَقْبَلُ إِلَّا طَيِّبًا...» (رواه مسلم).</p>
              <ul>
                <li><strong>الكسب الحلال:</strong> تحصيل الرزق بطرق مشروعة بعيدة عن الغش والربا والسرقة.</li>
                <li><strong>أسباب إجابة الدعاء المستنبطة من الحديث:</strong> طيب المطعم والملبس، السفر، التضرع وإلحاح الدعاء («يا رب يا رب»).</li>
                <li><strong>الصلاة والصيام:</strong> عبادتان تهذّبان النفس وتعلّمان الانضباط والتقوى والتكافل.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول (من موضوع DZExams blJlaGFv):</strong> ما المقصود بالكسب الحلال وما أثره على الفرد والمجتمع؟</p>
              <p><strong>الجواب النموذجي:</strong> الكسب الحلال هو المال المكتسب بالعمل المشروع دون ظلم أو غش؛ أثره على الفرد: البركة وطمأنينة القلب وقبول الدعاء؛ وعلى المجتمع: شيوع الثقة والأمان وتقليص الآفات.</p>
            """,
            "mistakes_html": "<strong>لا تنسَ:</strong> عند التعريف بالصحابي راوي الحديث اذكر اسمه الكامل بإيجاز (أبو هريرة عبد الرحمن بن صخر الدوسي)، إسلامه، ومكانته في رواية الحديث.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "اذكر سببَيْن لإجابة الدعاء وسببَيْن لردّه من خلال حديث أبي هريرة رضي الله عنه.",
                    "hint": "تأمل حال المسافر أشعث أغبر، ثم حال مطعمه ومشربه.",
                    "solution": "أسباب الإجابة: السفر والانكسار، التضرع وإلحاح الدعاء. أسباب الرد: أكل الحرام، شرب الحرام، ولبس الحرام.",
                    "rule": "طيب الكسب شرط أساس لقبول العمل والدعاء.",
                    "common_error": "نسيان ذكر أنّ السفر من أسباب إجابة الدعاء."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "اذكر ثلاثة أعذار مبيحة للإفطار في شهر رمضان مع بيان الحكم المترتب على كل عذر.",
                    "hint": "المرض والسفر والحمل/الرضاع والشيخوخة.",
                    "solution": "1) المسافر والمريض مرضاً يُرجى شفاؤه: يفطر ويقضي. 2) الحامل والمرضع إذا خافتا على نفسيهما أو ولديهما: تفطران وتقضيان. 3) العاجز عن الصيام لكبر أو مرض مزمن: يفطر ويطعم مسكيناً عن كل يوم (الفدية).",
                    "rule": "الإسلام دين يسر ورفع حرج.",
                    "common_error": "التسوية بين القضاء والفدية دون تفريق."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "بيّن الحكمة التربوية والاجتماعية من تشريع الصيام في حياة الشاب المسلم.",
                    "hint": "اربط بين الصيام وتقوية الإرادة والشعور بالفقراء.",
                    "solution": "تربوياً: تقوية الإرادة وضبط الشهوات وتنمية مراقبة الله (التقوى). اجتماعياً: غرس روح التكافل والتضامن والرفق بالمحتاجين.",
                    "rule": "الشعائر التعبدية تجمع بين تزكية الروح وإصلاح المجتمع.",
                    "common_error": "الاختصار على الجانب الصحي فقط."
                }
            ],
            "quiz": [
                {"q": "راوي حديث «إن الله طيب لا يقبل إلا طيباً» هو:", "options": ["أنس بن مالك", "أبو هريرة", "ابن عمر", "عائشة رضي الله عنها"], "answer": 1},
                {"q": "حكم الكبير العاجز عن الصيام عجزاً دائماً هو:", "options": ["القضاء لاحقاً", "الإفطار والفدية (إطعام مسكين)", "الكفارة المغلظة", "الصيام بالقوة"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (ثانوية قايد أحمد 2024/2025)",
            "title": "فرض الفصل الثاني في العلوم الإسلامية (المصدر: aTRF... / dzexams-1as-tarbia-islamia.pdf)",
            "body_html": "<p><strong>الجزء الأول:</strong> استخراج دلائل قدرة الله من سورة الأنعام 95–99.<br><strong>الجزء الثاني:</strong> بيّن نوع الحكم التجويدي في: <span class='rtl-inline'>مِنْ نِعْمَةٍ</span>، <span class='rtl-inline'>مِنْ حَكِيمٍ</span>، <span class='rtl-inline'>عَنْ سَيِّئَاتِهِمْ</span>، <span class='rtl-inline'>كُنْتُمْ شُهَدَاءَ</span>.</p>",
            "solution_html": "<p><span class='rtl-inline'>مِنْ نِعْمَةٍ</span>: إدغام بغنة | <span class='rtl-inline'>مِنْ حَكِيمٍ</span>: إظهار حلقي | <span class='rtl-inline'>عَنْ سَيِّئَاتِهِمْ</span>: إخفاء حقيقي | <span class='rtl-inline'>كُنْتُمْ شُهَدَاءَ</span>: إظهار شفوي (مْ + ش).</p>"
        }
    ]
}

FRANCAIS_SPEC = {
    "slug": "francais",
    "file_prefix": "Francais",
    "rtl": False,
    "lang": "fr",
    "title_web": "Français — 1AS TCST (Trimestre 2)",
    "subtitle_web": "Le texte explicatif & de vulgarisation scientifique · Objectivité · Procédés explicatifs",
    "title_print": "Français — 1re Année Secondaire (TCST)",
    "subtitle_print": "Trimestre 2 : Le discours objectivé & le texte explicatif (Programme Algérien)",
    "tagline_print": "Cours intelligent (5 étapes) · Méthode · Exercices progressifs · Corrigés",
    "sources_note": "Cours original aligné au programme officiel algérien 1AS TCST T2 (0 PDF Français dans l'archive RAR)",
    "chapters": [
        {
            "title": "Le texte explicatif et ses procédés (définition, reformulation, illustration)",
            "step1_html": """
              <p><strong>Objectif :</strong> Identifier la visée informative/explicative d'un texte scientifique et repérer les procédés utilisés pour faire comprendre un phénomène.</p>
              <ul>
                <li><strong>Visée :</strong> Expliquer un phénomène (« comment ? » et « pourquoi ? ») de façon neutre et objective.</li>
                <li><strong>Procédés explicatifs clés :</strong>
                  <br>• <em>La définition :</em> « est / désigne / signifie... »
                  <br>• <em>La reformulation :</em> « c'est-à-dire / autrement dit / en d'autres termes... »
                  <br>• <em>L'illustration :</em> « par exemple / comme / tel que... »
                  <br>• <em>L'énumération :</em> lister des éléments (deux points, tirets, virgules).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>Méthode résolue pas à pas :</strong> Repérez le procédé dans la phrase :<br>
              <em>« La photosynthèse, c'est-à-dire la fabrication de matière organique par les plantes grâce à la lumière, libère du dioxygène. »</em></p>
              <p><strong>Étape 1 :</strong> Repérer le connecteur <strong>« c'est-à-dire »</strong>.<br>
              <strong>Étape 2 :</strong> Conclure qu'il s'agit d'une <strong>reformulation</strong> qui clarifie un terme scientifique pour le lecteur.</p>
            """,
            "mistakes_html": "<strong>Erreur fréquente à éviter :</strong> Confondre la <em>définition</em> (verbe être / désigner) et la <em>reformulation</em> (c'est-à-dire / autrement dit).",
            "exercises": [
                {
                    "level": "easy", "level_label": "Facile 🟢",
                    "prompt": "Identifiez le procédé explicatif : « Les énergies renouvelables, comme le solaire et l'éolien, sont inépuisables. »",
                    "hint": "Regardez le mot introducteur « comme ».",
                    "solution": "Il s'agit d'une <strong>illustration</strong> (exemple) introduite par « comme ».",
                    "rule": "comme / par exemple / tel que ⇒ illustration.",
                    "common_error": "Prendre un exemple pour une définition complète."
                },
                {
                    "level": "med", "level_label": "Intermédiaire 🟡",
                    "prompt": "Relevez deux marques d'objectivité dans un texte scientifique (pronoms, temps verbaux).",
                    "hint": "L'auteur s'efface-t-il ? Quel temps exprime une vérité générale ?",
                    "solution": "1) Absence du « je » / emploi du pronom neutre « il » ou « on » et de tournures impersonnelles (« il existe », « il faut »). 2) Emploi du <strong>présent de vérité générale</strong>.",
                    "rule": "Un texte explicatif est objectivé : pas de sentiments personnels.",
                    "common_error": "Dire que « on » est toujours subjectif alors qu'en sciences il a valeur générale."
                },
                {
                    "level": "hard", "level_label": "Avancé 🔴",
                    "prompt": "Rédigez en 4 lignes une courte explication de l'effet de serre en utilisant obligatoirement une définition et une reformulation.",
                    "hint": "Structure : Définition + « autrement dit... » + conséquence.",
                    "solution": "L'effet de serre est un phénomène naturel qui retient une partie de la chaleur solaire dans l'atmosphère. Autrement dit, certains gaz jouent le rôle d'une vitre protectrice autour de la Terre, permettant une température favorable à la vie.",
                    "rule": "Enchaîner définition + reformulation rend l'explication claire.",
                    "common_error": "Utiliser « je pense que » dans un texte explicatif."
                }
            ],
            "quiz": [
                {"q": "Le marqueur « autrement dit » introduit :", "options": ["Une cause", "Une reformulation", "Une opposition", "Un but"], "answer": 1},
                {"q": "Le temps verbal dominant dans un texte explicatif est :", "options": ["Le futur simple", "Le passé simple", "Le présent de vérité générale", "L'imparfait"], "answer": 2}
            ]
        },
        {
            "title": "La voix passive et les rapports logiques (cause / conséquence)",
            "step1_html": """
              <p><strong>Objectif :</strong> Transformer une phrase active en phrase passive pour mettre en valeur l'objet de l'action scientifique, et exprimer la cause et la conséquence.</p>
              <div class="formula">Actif : Sujet + Verbe + COD &nbsp;⇒&nbsp; Passif : COD + être (même temps) + Participe passé + par + Sujet</div>
              <ul>
                <li><strong>Cause :</strong> parce que, car, puisque, grâce à (+ positif), à cause de (+ négatif).</li>
                <li><strong>Conséquence :</strong> donc, par conséquent, c'est pourquoi, si bien que.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>Exemple résolu :</strong> Mettez à la voix passive : <em>« Les racines absorbent l'eau du sol. »</em></p>
              <p>1) COD = « L'eau du sol » devient sujet.<br>2) « absorbent » (présent) ⇒ « est absorbée » (accord féminin singulier avec « eau »).<br>3) Résultat : <strong>« L'eau du sol est absorbée par les racines. »</strong></p>
            """,
            "mistakes_html": "<strong>Attention :</strong> Au passé composé actif (« a absorbé »), l'auxiliaire « être » se met au passé composé : « <strong>a été absorbée</strong> ».",
            "exercises": [
                {
                    "level": "easy", "level_label": "Facile 🟢",
                    "prompt": "Complétez avec « grâce à » ou « à cause de » : « La récolte a augmenté ______ l'irrigation moderne. »",
                    "hint": "Le résultat est-il positif ou négatif ?",
                    "solution": "<strong>grâce à</strong> (cause à effet positif).",
                    "rule": "grâce à = cause positive | à cause de = cause négative.",
                    "common_error": "Utiliser « à cause de » pour un succès."
                },
                {
                    "level": "med", "level_label": "Intermédiaire 🟡",
                    "prompt": "Transformez à la voix passive : « La chlorophylle capte l'énergie lumineuse. »",
                    "hint": "« énergie lumineuse » est féminin singulier.",
                    "solution": "« L'énergie lumineuse <strong>est captée</strong> par la chlorophylle. »",
                    "rule": "Accord du participe passé avec le sujet passif.",
                    "common_error": "Oublier le « e » du féminin à « captée »."
                },
                {
                    "level": "hard", "level_label": "Avancé 🔴",
                    "prompt": "Exprimez le même fait par la conséquence puis par la cause : « Pollution de l'air / maladies respiratoires ».",
                    "hint": "Utilisez « c'est pourquoi » puis « parce que ».",
                    "solution": "Conséquence : « L'air est pollué, <strong>c'est pourquoi</strong> les maladies respiratoires augmentent. » Cause : « Les maladies respiratoires augmentent <strong>parce que</strong> l'air est pollué. »",
                    "rule": "Cause et conséquence inversent l'ordre logique de la phrase.",
                    "common_error": "Mettre « donc » devant la cause."
                }
            ],
            "quiz": [
                {"q": "À la voix passive, « Les chercheurs ont découvert un vaccin » devient :", "options": ["Un vaccin est découvert...", "Un vaccin a été découvert par les chercheurs.", "Un vaccin fut découvert...", "Un vaccin sera découvert..."], "answer": 1},
                {"q": "« Par conséquent » exprime :", "options": ["La cause", "Le but", "La conséquence", "La concession"], "answer": 2}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "Devoir blanc original — Programme 1AS TCST T2",
            "title": "Sujet d'entraînement T2 — Texte explicatif sur le dessalement de l'eau de mer",
            "body_html": "<p><strong>Texte :</strong> Le dessalement désigne le procédé qui permet de transformer l'eau salée en eau potable, c'est-à-dire propre à la consommation. En Algérie, plusieurs stations fonctionnent par osmose inverse.<br>1) Quelle est la visée du texte ?<br>2) Relevez une définition et une reformulation.<br>3) Réécrivez à la forme passive : « Les stations produisent l'eau potable. »</p>",
            "solution_html": "<p>1) Visée explicative / informative.<br>2) Définition : « Le dessalement désigne le procédé... » ; Reformulation : « c'est-à-dire propre à la consommation ».<br>3) « L'eau potable est produite par les stations. »</p>"
        }
    ]
}

ANGLAIS_SPEC = {
    "slug": "anglais",
    "file_prefix": "Anglais",
    "rtl": False,
    "lang": "en",
    "title_web": "English — 1AS TCST (Term 2)",
    "subtitle_web": "Our Findings Show (Reported Speech) & Back to Nature (Conditionals 0/1 & Environment)",
    "title_print": "English — 1st Year Secondary (TCST)",
    "subtitle_print": "Term 2: Communication & Press (Reported Speech) · Environment (Conditionals)",
    "tagline_print": "Smart 5-Step Lesson · Grammar · Progressive Practice · Answer Key",
    "sources_note": "Original course aligned to the Algerian 1AS TCST Term 2 curriculum (0 English PDFs in RAR archive)",
    "chapters": [
        {
            "title": "Unit: Our Findings Show — Reported Speech (Statements & Questions)",
            "step1_html": """
              <p><strong>Objective:</strong> Report survey results and interviews accurately using Reported Speech.</p>
              <div class="formula">Direct: Present Simple → Reported: Past Simple &nbsp;|&nbsp; "will" → "would" &nbsp;|&nbsp; "can" → "could"</div>
              <ul>
                <li><strong>Reporting verbs:</strong> <em>said (that), told + object (that), asked if / wh-word</em>.</li>
                <li><strong>Pronoun & time shifts:</strong> I → he/she, today → that day, tomorrow → the next day.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>Step-by-step Worked Example:</strong> Report: <em>Ryan said, "I use the internet for my studies."</em></p>
              <p>1) Change pronoun: <strong>I → he</strong>.<br>2) Backshift tense: <strong>use → used</strong>.<br>3) Answer: <strong>Ryan said that he used the internet for his studies.</strong></p>
            """,
            "mistakes_html": "<strong>Common Mistake:</strong> Never put a question mark or auxiliary <em>do/did</em> in a reported question: <em>She asked where I lived</em> (NOT <em>where did I live</em>).",
            "exercises": [
                {
                    "level": "easy", "level_label": "Easy 🟢",
                    "prompt": "Report the statement: <em>Karim said, \"We read newspapers every morning.\"</em>",
                    "hint": "Change « we » to « they » and « read » to Past Simple « read ».",
                    "solution": "Karim said (that) <strong>they read</strong> newspapers every morning.",
                    "rule": "Present Simple shifts to Past Simple when the reporting verb is in the past.",
                    "common_error": "Keeping « we » unchanged."
                },
                {
                    "level": "med", "level_label": "Intermediate 🟡",
                    "prompt": "Report the Yes/No question: <em>The journalist asked me, \"Do you check your sources?\"</em>",
                    "hint": "Use « if » and drop « do ».",
                    "solution": "The journalist asked me <strong>if I checked</strong> my sources.",
                    "rule": "Yes/No reported question = asked + if + Subject + Verb.",
                    "common_error": "Writing « if did I check »."
                },
                {
                    "level": "hard", "level_label": "Advanced 🔴",
                    "prompt": "Report: <em>The teacher told the students, \"You will present your survey tomorrow.\"</em>",
                    "hint": "Shift « will » → « would » and « tomorrow » → « the next day ».",
                    "solution": "The teacher told the students that <strong>they would present</strong> their survey <strong>the next day</strong>.",
                    "rule": "told + person + (that)...; will → would.",
                    "common_error": "Using « said the students » instead of « told the students »."
                }
            ],
            "quiz": [
                {"q": "She said, \"I am ready.\" → She said she ______ ready.", "options": ["is", "was", "were", "will be"], "answer": 1},
                {"q": "Which reporting verb requires an object (e.g. 'me')?", "options": ["said", "told", "replied", "answered"], "answer": 1}
            ]
        },
        {
            "title": "Unit: Back to Nature — Conditional Types 0 & 1 and Cause/Effect",
            "step1_html": """
              <p><strong>Objective:</strong> Express scientific facts (Type 0) and real future consequences (Type 1) related to pollution and climate change.</p>
              <div class="formula">Type 0 (Fact): If + Present, Present &nbsp;|&nbsp; Type 1 (Real Future): If + Present, will + Verb</div>
              <ul>
                <li><strong>Environment vocabulary:</strong> global warming, recycling, deforestation, renewable energy, greenhouse gases.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>Worked Example:</strong> Put the verbs in the right tense: <em>If factories (dump) waste into rivers, fish (die).</em></p>
              <p>This is a scientific/general truth (Type 0) or real warning (Type 1): <strong>If factories dump waste into rivers, fish die / will die.</strong></p>
            """,
            "mistakes_html": "<strong>Rule to remember:</strong> NEVER put <strong>will</strong> inside the <em>If</em>-clause! Say <em>If it rains</em>, NOT <em>If it will rain</em>.",
            "exercises": [
                {
                    "level": "easy", "level_label": "Easy 🟢",
                    "prompt": "Complete (Type 0): <em>If you heat ice, it ______ (melt).</em>",
                    "hint": "Scientific fact ⇒ Present Simple.",
                    "solution": "If you heat ice, it <strong>melts</strong>.",
                    "rule": "Type 0 uses Present Simple in both clauses.",
                    "common_error": "Forgetting the third-person '-s' on 'melts'."
                },
                {
                    "level": "med", "level_label": "Intermediate 🟡",
                    "prompt": "Complete (Type 1): <em>If we ______ (plant) more trees, the air ______ (become) cleaner.</em>",
                    "hint": "If + Present Simple, will + stem.",
                    "solution": "If we <strong>plant</strong> more trees, the air <strong>will become</strong> cleaner.",
                    "rule": "Type 1: If + Present, will + base verb.",
                    "common_error": "Putting 'will' after 'If'."
                },
                {
                    "level": "hard", "level_label": "Advanced 🔴",
                    "prompt": "Write a 4-sentence paragraph proposing 2 solutions to reduce plastic pollution in your city.",
                    "hint": "Use « First, ... », « Second, ... » and a Type 1 conditional sentence.",
                    "solution": "Plastic pollution harms our oceans and streets. First, citizens should use reusable bags instead of plastic ones. Second, municipalities must install recycling bins in every neighborhood. If everyone cooperates, our city will become cleaner and healthier.",
                    "rule": "Combine modals (should/must) + Conditionals in persuasive writing.",
                    "common_error": "Writing isolated bullet points instead of a coherent paragraph."
                }
            ],
            "quiz": [
                {"q": "If we protect forests, wildlife ______ survive.", "options": ["will", "would", "did", "is"], "answer": 0},
                {"q": "Which word means 'cutting down trees'?", "options": ["Recycling", "Deforestation", "Irrigation", "Conservation"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "Original Training Test — 1AS TCST Term 2",
            "title": "Term 2 Mock Exam — Back to Nature & Reported Speech",
            "body_html": "<p><strong>Task 1:</strong> Rewrite in Reported Speech: <em>Amine said, \"Solar energy reduces pollution.\"</em><br><strong>Task 2:</strong> Put the verbs in the correct form: <em>If people (not/save) water, future generations (suffer).</em></p>",
            "solution_html": "<p><strong>Task 1:</strong> Amine said that solar energy reduced (or reduces, general truth) pollution.<br><strong>Task 2:</strong> If people <strong>do not save</strong> water, future generations <strong>will suffer</strong>.</p>"
        }
    ]
}

if __name__ == "__main__":
    for spec in (ARABE_SPEC, ISLAMIA_SPEC, FRANCAIS_SPEC, ANGLAIS_SPEC):
        res = build_subject(spec)
        print("BUILT:", res)
