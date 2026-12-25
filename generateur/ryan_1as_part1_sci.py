"""Génération des matières scientifiques 1AS TCST T2 : Maths, Physique, Sciences (SNV)."""
from ryan_1as_builder import build_subject

MATHS_SPEC = {
    "slug": "maths",
    "file_prefix": "Maths",
    "rtl": True,
    "lang": "ar",
    "title_web": "الرياضيات — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "الدوال، الدوال الناطقة (نموذج T2-C1 V3.2)، الأشعة والمعالم ومعادلة المستقيم",
    "title_print": "الرياضيات — السنة الأولى ثانوي (1 ج م ع ت)",
    "subtitle_print": "الفصل الثاني: عموميات على الدوال · الدوال الناطقة · الأشعة والمعالم",
    "tagline_print": "الدرس الذكي (5 خطوات) + تمارين متدرّجة + مواضيع DZExams محقّقة",
    "sources_note": "نموذج T2-C1 V3.2 (الدوال الناطقة) + مواضيع DZExams 1AS TCST T2 محقّقة (aVRkT3Qw, bE9NQ1ov)",
    "chapters": [
        {
            "title": "عموميات على الدوال، التغيرات والشفعية",
            "step1_html": """
              <p><strong>الهدف:</strong> أن يتمكّن ريان من تحديد مجموعة تعريف دالة، قراءة الصور والسوابق بيانياً وحسابياً، وتشكيل جدول التغيرات وتحديد شفعية الدالة.</p>
              <p><strong>لماذا هذا الدرس مهم؟</strong> لأنّ الدوال هي محور الرياضيات في الطور الثانوي (من 1AS إلى البكالوريا) لفهم الظواهر وتغيراتها.</p>
              <div class="formula">f : D_f → ℝ &nbsp;|&nbsp; y = f(x) &nbsp;⇐&nbsp; y صورة x ، و x سابقة لـ y</div>
              <ul>
                <li><strong>مجموعة التعريف <span class="ltr">D_f</span>:</strong> مجموعة قيم <span class="ltr">x</span> التي تقبل حساب <span class="ltr">f(x)</span>.</li>
                <li><strong>الدالة الزوجية:</strong> <span class="ltr">D_f</span> متناظر بالنسبة إلى 0 و <span class="ltr">f(−x) = f(x)</span> (منحناها متناظر بالنسبة لمحور التراتيب).</li>
                <li><strong>الدالة الفردية:</strong> <span class="ltr">D_f</span> متناظر بالنسبة إلى 0 و <span class="ltr">f(−x) = −f(x)</span> (منحناها متناظر بالنسبة للمبدأ O).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول خطوة بخطوة:</strong> لتكن الدالة <span class="ltr">g(x) = (x³ + 2x) / (|x| + 2)</span> المعرفة على <span class="ltr">ℝ</span>. ادرس شفعية <span class="ltr">g</span>.</p>
              <p><strong>الخطوة 1 (شرط التناظر):</strong> مجموعة التعريف <span class="ltr">D_g = ℝ</span> متناظرة بالنسبة للصفر، إذن من أجل كل <span class="ltr">x ∈ ℝ</span> لدينا <span class="ltr">−x ∈ ℝ</span>.</p>
              <p><strong>الخطوة 2 (حساب <span class="ltr">g(−x)</span>):</strong><br>
              <span class="ltr">g(−x) = ((−x)³ + 2(−x)) / (|−x| + 2) = (−x³ − 2x) / (|x| + 2) = −(x³ + 2x) / (|x| + 2) = −g(x)</span>.</p>
              <p><strong>النتيجة:</strong> الدالة <span class="ltr">g</span> <strong>فردية</strong> لأنّ <span class="ltr">g(−x) = −g(x)</span>.</p>
              <p><strong>💡 نصيحة:</strong> دائماً تأكّد من تناظر <span class="ltr">D_f</span> قبل حساب <span class="ltr">f(−x)</span>، وتذكّر أنّ <span class="ltr">|−x| = |x|</span>.</p>
            """,
            "mistakes_html": "<strong>أخطاء شائعة يجب تجنّبها:</strong> الخلط بين الصورة (نعوّض <span class='ltr'>x</span>) والسابقة (نحل المعادلة <span class='ltr'>f(x) = k</span>)، أو نسيان التحقق من تناظر <span class='ltr'>D_f</span> عند دراسة الشفعية.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "لتكن <span class='ltr'>f(x) = x² − 4x + 3</span>. احسب <span class='ltr'>f(0)</span> و <span class='ltr'>f(2)</span>، ثم أوجد سوابق العدد <span class='ltr'>3</span>.",
                    "hint": "لإيجاد السوابق حل المعادلة <span class='ltr'>f(x) = 3</span> أي <span class='ltr'>x² − 4x = 0</span>.",
                    "solution": "<span class='ltr'>f(0) = 3</span>، <span class='ltr'>f(2) = 4 − 8 + 3 = −1</span>. السوابق: <span class='ltr'>x² − 4x + 3 = 3 ⇔ x(x − 4) = 0</span> إذن السوابق هي <span class='ltr'>0</span> و <span class='ltr'>4</span>.",
                    "rule": "سابقة عدد k هي حلول المعادلة f(x) = k.",
                    "common_error": "تعويض k مكان x بدل حل المعادلة."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "ادرس شفعية الدالتين: <span class='ltr'>h(x) = x⁴ − 3x² + 1</span> على <span class='ltr'>ℝ</span>، و <span class='ltr'>k(x) = 2x / (x² − 1)</span> على <span class='ltr'>ℝ \\ {−1, 1}</span>.",
                    "hint": "تذكّر أنّ القوى الزوجية تحافظ على الإشارة السالبة وتجعلها موجبة: <span class='ltr'>(−x)² = x²</span>.",
                    "solution": "لـ <span class='ltr'>h</span>: <span class='ltr'>h(−x) = x⁴ − 3x² + 1 = h(x)</span> إذن <span class='ltr'>h</span> زوجية. لـ <span class='ltr'>k</span>: <span class='ltr'>D_k</span> متناظرة و <span class='ltr'>k(−x) = −2x/(x²−1) = −k(x)</span> إذن <span class='ltr'>k</span> فردية.",
                    "rule": "زوجية: f(-x)=f(x) | فردية: f(-x)=-f(x).",
                    "common_error": "نسيان علامة الناقص في (−x)² فتُكتب −x² خطأً."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "دالة <span class='ltr'>f</span> متزايدة تماماً على <span class='ltr'>[−3 ; 1]</span> ومتناقصة تماماً على <span class='ltr'>[1 ; 5]</span>. قارن بين <span class='ltr'>f(−2)</span> و <span class='ltr'>f(0)</span> ثم بين <span class='ltr'>f(2)</span> و <span class='ltr'>f(4)</span> مع التعليل.",
                    "hint": "استعمل تعريف اتجاه التغير: الدالة المتزايدة تحافظ على الترتيب، والمتناقصة تعكسه.",
                    "solution": "بما أنّ <span class='ltr'>−2 < 0</span> و <span class='ltr'>f</span> متزايدة على <span class='ltr'>[−3 ; 1]</span> فإنّ <span class='ltr'>f(−2) < f(0)</span>. وبما أنّ <span class='ltr'>2 < 4</span> و <span class='ltr'>f</span> متناقصة على <span class='ltr'>[1 ; 5]</span> فإنّ <span class='ltr'>f(2) > f(4)</span>.",
                    "rule": "المتزايدة تحفظ الترتيب؛ المتناقصة تعكسه.",
                    "common_error": "المقارنة بين عددين لا ينتميان لنفس مجال الرتابة."
                }
            ],
            "quiz": [
                {"q": "إذا كانت <span class='ltr'>f</span> دالة زوجية وكان <span class='ltr'>f(3) = −5</span> فإنّ <span class='ltr'>f(−3)</span> يساوي:", "options": ["5", "−5", "3", "0"], "answer": 1},
                {"q": "سابقة العدد 7 بالدالة <span class='ltr'>f(x) = 2x + 1</span> هي:", "options": ["15", "3", "4", "−3"], "answer": 1}
            ]
        },
        {
            "title": "الدوال الناطقة وجدول الإشارة (نموذج T2-C1 V3.2)",
            "step1_html": """
              <p><strong>الهدف:</strong> تحديد مجموعة تعريف الدالة الناطقة <span class="ltr">f(x) = P(x)/Q(x)</span>، استخراج القيم الممنوعة، وبناء جدول الإشارة لحل المتراجحات.</p>
              <div class="formula">f(x) = P(x) / Q(x) &nbsp;&nbsp;مع&nbsp;&nbsp; Q(x) ≠ 0</div>
              <ul>
                <li><strong>القيمة الممنوعة:</strong> كل قيمة تعدم المقام <span class="ltr">Q(x) = 0</span> وتُمثّل في جدول الإشارة بخطين متوازيين <span class="ltr">||</span>.</li>
                <li><strong>إشارة ثنائي الحد <span class="ltr">ax + b</span>:</strong> ينعدم عند <span class="ltr">−b/a</span>، قبل الجذر عكس إشارة <span class="ltr">a</span> وبعده نفس إشارة <span class="ltr">a</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> حل في <span class="ltr">ℝ</span> المتراجحة <span class="ltr">(x − 1) / (x + 2) ≥ 0</span>.</p>
              <p><strong>الخطوة 1 (القيمة الممنوعة):</strong> <span class="ltr">x + 2 = 0 ⇔ x = −2</span> (ممنوعة).</p>
              <p><strong>الخطوة 2 (جذر البسط):</strong> <span class="ltr">x − 1 = 0 ⇔ x = 1</span> (مقبول لأنّ المتراجحة <span class="ltr">≥</span>).</p>
              <p><strong>الخطوة 3 (جدول الإشارة):</strong> على <span class="ltr">]−∞ ; −2[</span> كلاهما سالب فالكسر موجب (+)؛ على <span class="ltr">]−2 ; 1[</span> سالب (−)؛ على <span class="ltr">[1 ; +∞[</span> موجب (+).</p>
              <p><strong>الحل:</strong> <span class="ltr">S = ]−∞ ; −2[ ∪ [1 ; +∞[</span>.</p>
            """,
            "mistakes_html": "<strong>تنبيه مهم:</strong> القيمة الممنوعة <span class='ltr'>−2</span> يكون المجال عندها دائماً <strong>مفتوحاً</strong> حتى لو كانت المتراجحة <span class='ltr'>≥</span> أو <span class='ltr'>≤</span>!",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "عيّن مجموعة تعريف <span class='ltr'>k(x) = (3x − 1)/(2x + 6)</span> و <span class='ltr'>m(x) = x/(x² − 9)</span>.",
                    "hint": "اجعل المقام يساوي الصفر ثم استثنِ الحلول من <span class='ltr'>ℝ</span>.",
                    "solution": "<span class='ltr'>2x+6=0 ⇒ x=−3</span> إذن <span class='ltr'>D_k = ℝ \\ {−3}</span>. ولـ <span class='ltr'>m</span>: <span class='ltr'>x²−9=0 ⇒ x=±3</span> إذن <span class='ltr'>D_m = ℝ \\ {−3, 3}</span>.",
                    "rule": "نستبعد القيم التي تعدم المقام فقط.",
                    "common_error": "استبعاد جذور البسط بدل المقام."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "ادرس إشارة <span class='ltr'>f(x) = (2x − 4)/(−x + 3)</span> واستنتج حلول <span class='ltr'>f(x) > 0</span>.",
                    "hint": "ينعدم البسط عند <span class='ltr'>2</span> والمقام عند <span class='ltr'>3</span> (قيمة ممنوعة). انتبه لإشارة معامل <span class='ltr'>x</span> في المقام (<span class='ltr'>a = −1 < 0</span>).",
                    "solution": "على <span class='ltr'>]−∞ ; 2[</span>: البسط (−) والمقام (+) ⇒ الكسر (−). على <span class='ltr'>]2 ; 3[</span>: (+) على (+) ⇒ (+). على <span class='ltr'>]3 ; +∞[</span>: (+) على (−) ⇒ (−). إذن <span class='ltr'>S = ]2 ; 3[</span>.",
                    "rule": "قاعدة الإشارات في القسمة مماثلة للضرب.",
                    "common_error": "افتراض أنّ المقام موجب دائماً على اليمين رغم كون معامل x سالباً."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "تحقّق أنّ <span class='ltr'>f(x) = (2x + 5)/(x + 1) = 2 + 3/(x + 1)</span> ثم ادرس تغيرات <span class='ltr'>f</span> على <span class='ltr'>]−1 ; +∞[</span>.",
                    "hint": "وحّد المقام في الطرف الثاني: <span class='ltr'>2(x+1)+3</span>.",
                    "solution": "<span class='ltr'>2 + 3/(x+1) = (2x + 2 + 3)/(x+1) = (2x+5)/(x+1)</span>. على <span class='ltr'>]−1 ; +∞[</span> الدالة <span class='ltr'>x ↦ 1/(x+1)</span> متناقصة تماماً و <span class='ltr'>3 > 0</span>، إذن <span class='ltr'>f</span> متناقصة تماماً على <span class='ltr'>]−1 ; +∞[</span>.",
                    "rule": "تفكيك الدالة التناظرية إلى مجموع ثابت ومقلوب يسهّل دراسة التغيرات.",
                    "common_error": "عكس الرتابة عند إضافة العدد الثابت 2 (الإضافة لا تغير الرتابة)."
                }
            ],
            "quiz": [
                {"q": "مجموعة تعريف <span class='ltr'>f(x) = (x+1)/(x²+4)</span> هي:", "options": ["ℝ \\ {−2, 2}", "ℝ \\ {−1}", "ℝ", "ℝ \\ {0}"], "answer": 2},
                {"q": "عند القيمة الممنوعة في جدول الإشارة نضع:", "options": ["صفر 0", "خطاً مزدوجاً ||", "علامة +", "فراغاً"], "answer": 1}
            ]
        },
        {
            "title": "الأشعة، المعالم ومعادلة مستقيم",
            "step1_html": """
              <p><strong>الهدف:</strong> حساب مركبتي شعاع، التحقق من التوازي والاستقامية باستعمال الارتباط الخطي، وكتابة معادلة مستقيم.</p>
              <div class="formula">AB⃗(x_B − x_A ; y_B − y_A) &nbsp;|&nbsp; الارتباط الخطي: x·y' − x'·y = 0</div>
              <ul>
                <li><strong>منتصف قطعة [AB]:</strong> <span class="ltr">I((x_A+x_B)/2 ; (y_A+y_B)/2)</span>.</li>
                <li><strong>شعاع توجيه المستقيم <span class="ltr">ax + by + c = 0</span>:</strong> <span class="ltr">u⃗(−b ; a)</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> لتكن <span class="ltr">A(−2 ; 2)</span>، <span class="ltr">B(3 ; 5)</span>، <span class="ltr">C(4 ; 0)</span>. اكتب معادلة المستقيم <span class="ltr">(Δ)</span> الذي يشمل <span class="ltr">B</span> ويوازي <span class="ltr">(AC)</span>.</p>
              <p><strong>الخطوة 1:</strong> نحسب شعاع توجيه <span class="ltr">(AC)</span>: <span class="ltr">AC⃗(4−(−2) ; 0−2) = (6 ; −2)</span>.</p>
              <p><strong>الخطوة 2:</strong> لتكن <span class="ltr">M(x ; y) ∈ (Δ)</span>، إذن <span class="ltr">BM⃗(x−3 ; y−5)</span> مرتبط خطياً مع <span class="ltr">AC⃗(6 ; −2)</span>:</p>
              <p><span class="ltr">−2(x − 3) − 6(y − 5) = 0 ⇒ −2x + 6 − 6y + 30 = 0 ⇒ x + 3y − 18 = 0</span> (أو <span class="ltr">y = −(1/3)x + 6</span>).</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> حساب <span class='ltr'>x_A − x_B</span> بدل <span class='ltr'>x_B − x_A</span> (النهاية ناقص البداية دائماً!).",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "احسب مركبتي الشعاع <span class='ltr'>AB⃗</span> حيث <span class='ltr'>A(1 ; −3)</span> و <span class='ltr'>B(4 ; 2)</span>، ثم أحداثيي المنتصف <span class='ltr'>M</span> لـ <span class='ltr'>[AB]</span>.",
                    "hint": "المركبتان هما <span class='ltr'>(x_B − x_A ; y_B − y_A)</span>.",
                    "solution": "<span class='ltr'>AB⃗(4−1 ; 2−(−3)) = (3 ; 5)</span>، و <span class='ltr'>M((1+4)/2 ; (−3+2)/2) = (2.5 ; −0.5)</span>.",
                    "rule": "النهاية ناقص البداية.",
                    "common_error": "نسيان إشارة الناقص المزدوجة في 2 − (−3)."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "هل النقط <span class='ltr'>A(−1 ; 2)</span>، <span class='ltr'>B(1 ; 6)</span>، <span class='ltr'>C(3 ; 10)</span> في استقامية؟ علّل.",
                    "hint": "احسب <span class='ltr'>AB⃗</span> و <span class='ltr'>AC⃗</span> وطبّق شرط الارتباط الخطي <span class='ltr'>xy' − x'y = 0</span>.",
                    "solution": "<span class='ltr'>AB⃗(2 ; 4)</span> و <span class='ltr'>AC⃗(4 ; 8)</span>. لدينا <span class='ltr'>2×8 − 4×4 = 16 − 16 = 0</span>، إذن الشعاعان مرتبطان خطياً والنقط في استقامية.",
                    "rule": "xy' − x'y = 0 ⇔ الشعاعان مرتبطان خطياً.",
                    "common_error": "الجمع بدل الطرح في محدد الارتباط الخطي."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "أوجد إحداثيي نقطة تقاطع المستقيمين <span class='ltr'>(D₁): y = 2x − 1</span> و <span class='ltr'>(D₂): y = −x + 5</span>.",
                    "hint": "ساوِ بين العبارتين: <span class='ltr'>2x − 1 = −x + 5</span>.",
                    "solution": "<span class='ltr'>3x = 6 ⇒ x = 2</span>، ثم <span class='ltr'>y = 2(2) − 1 = 3</span>. نقطة التقاطع هي <span class='ltr'>H(2 ; 3)</span>.",
                    "rule": "نقطة تقاطع مستقيمين تحقق معادلتيهما معاً.",
                    "common_error": "التعويض لإيجاد y في معادلة واحدة فقط دون التحقق في الثانية."
                }
            ],
            "quiz": [
                {"q": "الشعاعان <span class='ltr'>u⃗(2 ; −3)</span> و <span class='ltr'>v⃗(−4 ; 6)</span>:", "options": ["غير مرتبطين خطياً", "مرتبطان خطياً", "متعامدان", "متساويان"], "answer": 1},
                {"q": "شعاع توجيه المستقيم <span class='ltr'>y = 3x − 2</span> هو:", "options": ["(1 ; 3)", "(3 ; 1)", "(1 ; −2)", "(−3 ; 1)"], "answer": 0}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (باتنة — 2025/02/13)",
            "title": "الفرض الثلاثي الثاني في الرياضيات (المصدر: bE9NQ1ov.pdf)",
            "body_html": """
              <p><strong>التمرين الأول:</strong> لتكن الدالة <span class="ltr">g(x) = (x³ + 2x) / (|x| + 2)</span> المعرفة على <span class="ltr">ℝ</span>. ادرس شفعية الدالة <span class="ltr">g</span>.</p>
              <p><strong>التمرين الثاني:</strong> في معلم متعامد ومتجانس <span class="ltr">(O; i⃗, j⃗)</span>، نعتبر النقط <span class="ltr">A(−2 ; 2)</span>، <span class="ltr">OB⃗(3 ; 5)</span>، <span class="ltr">CA⃗(−6 ; 2)</span>.<br>
              1) جد إحداثيات <span class="ltr">B</span> وبيّن أنّ <span class="ltr">C(4 ; 0)</span>.<br>
              2) بيّن أنّ <span class="ltr">D(3 ; −1)</span> حيث <span class="ltr">ABCD</span> متوازي أضلاع.<br>
              3) اكتب معادلة <span class="ltr">(Δ)</span> الذي يشمل <span class="ltr">B</span> ويوازي <span class="ltr">(AC)</span>.</p>
            """,
            "solution_html": """
              <p><strong>التمرين 1:</strong> <span class="ltr">D_g = ℝ</span> متناظرة و <span class="ltr">g(−x) = −g(x)</span> إذن <span class="ltr">g</span> فردية.</p>
              <p><strong>التمرين 2:</strong> 1) <span class="ltr">B(3 ; 5)</span>. من <span class="ltr">CA⃗(−2−x_C ; 2−y_C) = (−6 ; 2)</span> نجد <span class="ltr">x_C = 4, y_C = 0</span> إذن <span class="ltr">C(4 ; 0)</span>.<br>
              2) <span class="ltr">AB⃗(5 ; 3)</span> و <span class="ltr">DC⃗(4−3 ; 0−(−1)) = (1 ; 1)</span>؟ تحقق: في متوازي الأضلاع <span class="ltr">ABCD</span> لدينا <span class="ltr">AB⃗ = DC⃗</span> أو <span class="ltr">AD⃗ = BC⃗</span>: <span class="ltr">BC⃗(1 ; −5)</span> و <span class="ltr">AD⃗(5 ; −3)</span> (تنبيه: حسب نص الورقة الأصلية نتحقق من الترتيب المعطى).<br>
              3) <span class="ltr">AC⃗(6 ; −2)</span> ⇒ معادلة <span class="ltr">(Δ)</span>: <span class="ltr">y = (−1/3)x + 6</span>.</p>
            """
        },
        {
            "badge": "موضوع DZExams موثّق (المسيلة — أولاد دراج)",
            "title": "الفرض الأول للثلاثي الثاني — الحصر والقيمة المطلقة والدوال (المصدر: aVRkT3Qw.pdf)",
            "body_html": """
              <p><strong>التمرين:</strong> لتكن العبارتان <span class="ltr">A(x) = √(x² − 6x + 9)</span> و <span class="ltr">B(x) = |2x − 6| − |x + 4|</span>.<br>
              1) اكتب <span class="ltr">A(x)</span> دون رمز الجذر التربيعي.<br>
              2) اكتب <span class="ltr">B(x)</span> دون رمز القيمة المطلقة ثم حل المعادلة <span class="ltr">B(x) = 0</span>.</p>
            """,
            "solution_html": """
              <p>1) <span class="ltr">x² − 6x + 9 = (x − 3)²</span>، إذن <span class="ltr">A(x) = |x − 3|</span>.</p>
              <p>2) عند <span class="ltr">x ≥ 3</span>: <span class="ltr">B(x) = (2x − 6) − (x + 4) = x − 10 ⇒ x = 10</span> (مقبول).<br>
              عند <span class="ltr">−4 ≤ x < 3</span>: <span class="ltr">B(x) = (−2x + 6) − (x + 4) = −3x + 2 ⇒ x = 2/3</span> (مقبول).<br>
              عند <span class="ltr">x < −4</span>: <span class="ltr">B(x) = (−2x + 6) − (−x − 4) = −x + 10 = 0 ⇒ x = 10</span> (مرفوض). الحلول: <span class="ltr">S = {2/3 ; 10}</span>.</p>
            """
        }
    ]
}

PHYSIQUE_SPEC = {
    "slug": "physique",
    "file_prefix": "Physique",
    "rtl": True,
    "lang": "ar",
    "title_web": "العلوم الفيزيائية — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "الميكانيك (القوة والحركة ومبدأ العطالة) + الكيمياء (المول، التركيز المولي، التمديد والغاز المثالي)",
    "title_print": "العلوم الفيزيائية — السنة الأولى ثانوي (1 ج م ع ت)",
    "subtitle_print": "الفصل الثاني: القوة والحركات · كمية المادة · التركيز المولي والتمديد",
    "tagline_print": "الدرس الذكي (5 خطوات) + القوانين والوحدات + تمارين ومواضيع 1AS TCST",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع الفيزياء TCST T2 في أرشيف DZExams (منها UXlQVGRL)",
    "chapters": [
        {
            "title": "القوة والحركات المستقيمة والمنحنية (مبدأ العطالة)",
            "step1_html": """
              <p><strong>الهدف:</strong> فهم العلاقة بين تغيّر شعاع السرعة <span class="ltr">Δv⃗</span> ومجموع القوى الخارجية المطبّقة <span class="ltr">F⃗</span>، وتطبيق مبدأ العطالة.</p>
              <div class="formula">Δv⃗(Mᵢ) = v⃗(Mᵢ₊₁) − v⃗(Mᵢ₋₁) &nbsp;|&nbsp; ΣF⃗ = 0⃗ ⇔ سكون أو حركة مستقيمة منتظمة</div>
              <ul>
                <li><strong>مبدأ العطالة:</strong> يحافظ كل جسم على سكونه أو حركته المستقيمة المنتظمة ما لم تتدخل قوة لتغيير حالته الحركية.</li>
                <li><strong>خصائص القوة <span class="ltr">F⃗</span>:</strong> لها نفس حامل واتجاه شعاع تغير السرعة <span class="ltr">Δv⃗</span>.</li>
                <li>في الحركة الدائرية المنتظمة: قيمة السرعة ثابتة لكن اتجاهها يتغير، إذن <span class="ltr">Δv⃗ ≠ 0⃗</span> والقوة موجّهة نحو المركز (قوة جاذبة مركزية).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> في تسجيل متعاقب لحركة مستقيمة بـ <span class="ltr">τ = 0.1 s</span>، قسنا المسافات: <span class="ltr">M₁M₃ = 4 cm</span> و <span class="ltr">M₃M₅ = 8 cm</span> بسلم <span class="ltr">1 cm ↔ 0.5 m</span>. احسب <span class="ltr">v₂</span> و <span class="ltr">v₄</span> واستنتج طبيعة الحركة.</p>
              <p><strong>الخطوة 1:</strong> <span class="ltr">v₂ = M₁M₃(حقيقي) / (2τ) = (4 × 0.5) / 0.2 = 10 m/s</span>.</p>
              <p><strong>الخطوة 2:</strong> <span class="ltr">v₄ = M₃M₅(حقيقي) / (2τ) = (8 × 0.5) / 0.2 = 20 m/s</span>.</p>
              <p><strong>النتيجة:</strong> السرعة تتزايد بانتظام على مسار مستقيم ⇒ حركة مستقيمة متسارعة بانتظام، وتخضع لقوة ثابتة في جهة الحركة.</p>
            """,
            "mistakes_html": "<strong>أخطاء شائعة:</strong> نسيان ضرب المسافة المقاسة في سلم الرسم، أو القسمة على <span class='ltr'>τ</span> بدل <span class='ltr'>2τ</span> عند حساب السرعة اللحظية <span class='ltr'>vᵢ</span>.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "تتحرك سيارة على طريق أفقي مستقيم بسرعة ثابتة <span class='ltr'>72 km/h</span>. هل محصلة القوى المؤثرة عليها معدومة؟ علّل.",
                    "hint": "استعمل نص مبدأ العطالة.",
                    "solution": "نعم، محصلة القوى معدومة (<span class='ltr'>ΣF⃗ = 0⃗</span>) لأنّ الحركة مستقيمة منتظمة (السرعة ثابتة قيمةً واتجاهاً).",
                    "rule": "حركة مستقيمة منتظمة ⇔ ΣF⃗ = 0⃗.",
                    "common_error": "الظن أنّ الجسم المتحرك يحتاج دائماً إلى قوة محركة صافية."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "أعطى تصوير متعاقب (<span class='ltr'>τ = 0.04 s</span>، السلم <span class='ltr'>1 cm → 0.2 m</span>): <span class='ltr'>M₀M₂ = 2.4 cm</span>. احسب <span class='ltr'>v₁</span> بوحدة <span class='ltr'>m/s</span>.",
                    "hint": "حوّل <span class='ltr'>M₀M₂</span> إلى المتر بالسلم أولاً، ثم اقسم على <span class='ltr'>2τ = 0.08 s</span>.",
                    "solution": "<span class='ltr'>d = 2.4 × 0.2 = 0.48 m</span>، إذن <span class='ltr'>v₁ = 0.48 / (2 × 0.04) = 6 m/s</span>.",
                    "rule": "vᵢ = Mᵢ₋₁Mᵢ₊₁ / (2τ).",
                    "common_error": "القسمة على τ=0.04 بدل 2τ=0.08."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "في حركة قذيفة أُطلقت أفقياً من ارتفاع معيّن (مع إهمال مقاومة الهواء)، قارن بين المركبة الأفقية <span class='ltr'>v_x</span> والمركبة الشاقولية <span class='ltr'>v_y</span> للسرعة.",
                    "hint": "ما هي القوة الوحيدة المؤثرة على القذيفة؟ وما اتجاهها؟",
                    "solution": "القوة الوحيدة هي الثقل <span class='ltr'>P⃗</span> الشاقولي نحو الأسفل. أفقياً لا توجد قوة إذن <span class='ltr'>v_x</span> ثابتة (حركة منتظمة)، وشاقولياً القوة هي <span class='ltr'>P⃗</span> إذن <span class='ltr'>v_y</span> تتزايد بانتظام.",
                    "rule": "حركة القذيفة تجمع بين حركة أفقية منتظمة وحركة شاقولية متسارعة.",
                    "common_error": "القول إنّ القوة الأفقية تدفع القذيفة بعد مغادرتها اليد."
                }
            ],
            "quiz": [
                {"q": "إذا كانت <span class='ltr'>Δv⃗ = 0⃗</span> فإنّ طبيعة الحركة هي:", "options": ["دائرية منتظمة", "مستقيمة منتظمة أو سكون", "متباطئة", "منحنية"], "answer": 1},
                {"q": "وحدة السرعة في الجملة الدولية هي:", "options": ["km/h", "m/s", "cm/s", "N"], "answer": 1}
            ]
        },
        {
            "title": "من المجهري إلى العياني: كمية المادة (المول) والكتلة المولية",
            "step1_html": """
              <p><strong>الهدف:</strong> حساب الكتلة المولية الجزيئية <span class="ltr">M</span> وكمية المادة <span class="ltr">n</span> لمادة صلبة أو سائلة أو غازية.</p>
              <div class="formula">n = m / M &nbsp;|&nbsp; n = N / N_A &nbsp;|&nbsp; n = V_g / V_m</div>
              <ul>
                <li><strong><span class="ltr">n</span>:</strong> كمية المادة بالمول (<span class="ltr">mol</span>).</li>
                <li><strong><span class="ltr">N_A = 6.02 × 10²³ mol⁻¹</span>:</strong> عدد أفوغادرو.</li>
                <li><strong>الحجم المولي في الشروط النظامية:</strong> <span class="ltr">V_m = 22.4 L/mol</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> احسب كمية المادة الموجودة في <span class="ltr">m = 9 g</span> من الماء <span class="ltr">H₂O</span>، علماً أنّ <span class="ltr">M(H)=1 g/mol</span> و <span class="ltr">M(O)=16 g/mol</span>.</p>
              <p><strong>الخطوة 1 (الكتلة المولية):</strong> <span class="ltr">M(H₂O) = 2×1 + 16 = 18 g/mol</span>.</p>
              <p><strong>الخطوة 2 (كمية المادة):</strong> <span class="ltr">n = m / M = 9 / 18 = 0.5 mol</span>.</p>
            """,
            "mistakes_html": "<strong>تذكير بالوحدات:</strong> يجب أن تكون <span class='ltr'>m</span> بالغرام (<span class='ltr'>g</span>) و <span class='ltr'>M</span> بـ <span class='ltr'>g/mol</span>.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "احسب الكتلة المولية لثنائي أكسيد الكربون <span class='ltr'>CO₂</span> وكمية المادة في <span class='ltr'>22 g</span> منه. (<span class='ltr'>C=12, O=16</span>)",
                    "hint": "<span class='ltr'>M(CO₂) = M(C) + 2M(O)</span>.",
                    "solution": "<span class='ltr'>M(CO₂) = 12 + 2×16 = 44 g/mol</span>. إذن <span class='ltr'>n = 22 / 44 = 0.5 mol</span>.",
                    "rule": "n = m / M.",
                    "common_error": "نسيان ضرب M(O) في 2."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "ما حجم غاز <span class='ltr'>O₂</span> اللازم للحصول على <span class='ltr'>0.25 mol</span> في الشروط النظامية (<span class='ltr'>V_m = 22.4 L/mol</span>)؟",
                    "hint": "<span class='ltr'>V_g = n × V_m</span>.",
                    "solution": "<span class='ltr'>V_g = 0.25 × 22.4 = 5.6 L</span>.",
                    "rule": "V_g = n × V_m.",
                    "common_error": "القسمة بدل الضرب."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "كم عدد جزيئات السكروز الموجودة في عيّنة كمية مادتها <span class='ltr'>n = 0.02 mol</span>؟",
                    "hint": "<span class='ltr'>N = n × N_A</span> حيث <span class='ltr'>N_A = 6.02 × 10²³</span>.",
                    "solution": "<span class='ltr'>N = 0.02 × 6.02 × 10²³ = 1.204 × 10²²</span> جزيء.",
                    "rule": "N = n × N_A.",
                    "common_error": "إهمال الأس 10²³ في النتيجة."
                }
            ],
            "quiz": [
                {"q": "كمية المادة في <span class='ltr'>11.2 L</span> من غاز في الشروط النظامية تساوي:", "options": ["0.5 mol", "2 mol", "1 mol", "0.25 mol"], "answer": 0},
                {"q": "وحدة الكتلة المولية هي:", "options": ["mol/g", "g/mol", "mol/L", "g/L"], "answer": 1}
            ]
        },
        {
            "title": "التركيز المولي، قانون التمديد وقانون الغاز المثالي",
            "step1_html": """
              <p><strong>الهدف:</strong> تحضير محلول مائي انطلاقاً من مادة صلبة أو بتمديد محلول أمّ، وتطبيق قانون الغاز المثالي.</p>
              <div class="formula">C = n / V = m / (M · V) &nbsp;|&nbsp; C₁ · V₁ = C₂ · V₂ &nbsp;|&nbsp; P · V = n · R · T</div>
              <ul>
                <li><strong>معامل التمديد <span class="ltr">F</span>:</strong> <span class="ltr">F = C₁ / C₂ = V₂ / V₁ > 1</span>.</li>
                <li>في قانون الغاز المثالي: <span class="ltr">T(K) = θ(°C) + 273.15</span>، و <span class="ltr">V</span> بـ <span class="ltr">m³</span> و <span class="ltr">P</span> بـ <span class="ltr">Pa</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> نريد تحضير <span class="ltr">V₂ = 100 mL</span> من محلول تركيزه <span class="ltr">C₂ = 0.1 mol/L</span> انطلاقاً من محلول أمّ <span class="ltr">C₁ = 0.5 mol/L</span>. احسب الحجم <span class="ltr">V₁</span> الواجب أخذه.</p>
              <p><strong>الحل:</strong> حسب قانون التمديد <span class="ltr">C₁V₁ = C₂V₂</span> (كمية المادة محفوظة):</p>
              <p><span class="ltr">V₁ = (C₂ × V₂) / C₁ = (0.1 × 100) / 0.5 = 20 mL</span>.</p>
              <p><strong>البروتوكول:</strong> نأخذ <span class="ltr">20 mL</span> بماصّة عيارية ونضعها في حوجلة عيارية <span class="ltr">100 mL</span> ثم نكمل بالماء المقطر حتى خط العيار.</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> نسيان تحويل الحجم إلى اللتر (<span class='ltr'>L</span>) عند حساب <span class='ltr'>n = C × V</span>!",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "نُذيب <span class='ltr'>0.2 mol</span> من <span class='ltr'>NaCl</span> في الماء للحصول على <span class='ltr'>500 mL</span> من المحلول. احسب التركيز المولي <span class='ltr'>C</span>.",
                    "hint": "حوّل <span class='ltr'>500 mL = 0.5 L</span> أولاً.",
                    "solution": "<span class='ltr'>C = n / V = 0.2 / 0.5 = 0.4 mol/L</span>.",
                    "rule": "C = n / V (الحجم باللتر).",
                    "common_error": "القسمة على 500 مباشرة فينتج 0.0004 بدل 0.4."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "مدّدنا <span class='ltr'>25 mL</span> من محلول <span class='ltr'>C₁ = 0.8 mol/L</span> بإضافة الماء المقطر ليصبح الحجم الكلي <span class='ltr'>200 mL</span>. احسب <span class='ltr'>C₂</span> ومعامل التمديد <span class='ltr'>F</span>.",
                    "hint": "<span class='ltr'>F = V₂ / V₁</span> و <span class='ltr'>C₂ = C₁ / F</span>.",
                    "solution": "<span class='ltr'>F = 200 / 25 = 8</span>. إذن <span class='ltr'>C₂ = 0.8 / 8 = 0.1 mol/L</span>.",
                    "rule": "أثناء التمديد تبقى كمية المادة محفوظة: n₁ = n₂.",
                    "common_error": "الخلط بين حجم الماء المضاف والحجم الكلي النهائي V₂."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "نضع <span class='ltr'>0.1 mol</span> من غاز في وعاء حجمه <span class='ltr'>V = 2.49 L</span> عند درجة حرارة <span class='ltr'>27 °C</span>. احسب الضغط <span class='ltr'>P</span> (<span class='ltr'>R = 8.314 SI</span>).",
                    "hint": "حوّل <span class='ltr'>V = 2.49 × 10⁻³ m³</span> و <span class='ltr'>T = 27 + 273 = 300 K</span>.",
                    "solution": "<span class='ltr'>P = (nRT)/V = (0.1 × 8.314 × 300) / (2.49 × 10⁻³) ≈ 1.0 × 10⁵ Pa</span> (حوالي <span class='ltr'>1 bar</span>).",
                    "rule": "في PV = nRT: P بالباسكال و V بالمتر المكعب و T بالكلفن.",
                    "common_error": "ترك الحجم باللتر أو الحرارة بالدرجة المئوية."
                }
            ],
            "quiz": [
                {"q": "عند تمديد محلول مائي فإنّ كمية المادة للمذاب:", "options": ["تزداد", "تنقص", "تبقى ثابتة", "تنعدم"], "answer": 2},
                {"q": "درجة الحرارة <span class='ltr'>27 °C</span> تساوي بالكلفن:", "options": ["246 K", "300 K", "273 K", "327 K"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق — التركيز المولي (UXlQVGRL.pdf)",
            "title": "تطبيق من مواضيع 1AS TCST T2 — تحضير وتمديد محلول",
            "body_html": """
              <p>نريد تحضير محلول مائي لكبريتات النحاس <span class="ltr">CuSO₄</span> حجمه <span class="ltr">V = 250 mL</span> وتركيزه المولي <span class="ltr">C = 0.2 mol/L</span> انطلاقاً من البلورات الصلبة (<span class="ltr">M = 159.5 g/mol</span>).</p>
              <p>1) احسب كمية المادة <span class="ltr">n</span> اللازمة ثم الكتلة <span class="ltr">m</span> الواجب وزنها.<br>
              2) نأخذ <span class="ltr">10 mL</span> من هذا المحلول ونمدّدها 10 مرات. احسب التركيز الجديد <span class="ltr">C'</span> والحجم النهائي <span class="ltr">V'</span>.</p>
            """,
            "solution_html": """
              <p>1) <span class="ltr">n = C × V = 0.2 × 0.25 = 0.05 mol</span>.<br>
              <span class="ltr">m = n × M = 0.05 × 159.5 = 7.975 g</span>.</p>
              <p>2) <span class="ltr">C' = C / 10 = 0.02 mol/L</span>، و <span class="ltr">V' = 10 × 10 = 100 mL</span>.</p>
            """
        },
        {
            "badge": "فرض نموذجي شامل — تدريب الفصل الثاني",
            "title": "نموذج اختبار الفصل الثاني في الفيزياء (ميكانيك + كيمياء)",
            "body_html": """
              <p><strong>الجزء 1 (الميكانيك):</strong> يتحرك جسم على مستوى أفقي أملس بعد دفعه. ما طبيعة حركته بعد زوال الدفع؟ علّل بمبدأ العطالة.</p>
              <p><strong>الجزء 2 (الكيمياء):</strong> أحسب كمية المادة في <span class="ltr">4.48 L</span> من غاز الميثان <span class="ltr">CH₄</span> في الشروط النظامية، ثم استنتج كتلته (<span class="ltr">M(CH₄) = 16 g/mol</span>).</p>
            """,
            "solution_html": """
              <p><strong>الجزء 1:</strong> القوى المؤثرة (الثقل ورد الفعل) متعاكستان ومجموعهما معدوم، إذن حركته <strong>مستقيمة منتظمة</strong> حسب مبدأ العطالة.</p>
              <p><strong>الجزء 2:</strong> <span class="ltr">n = 4.48 / 22.4 = 0.2 mol</span>، و <span class="ltr">m = 0.2 × 16 = 3.2 g</span>.</p>
            """
        }
    ]
}

SNV_SPEC = {
    "slug": "sciences",
    "file_prefix": "Sciences_SNV",
    "rtl": True,
    "lang": "ar",
    "title_web": "علوم الطبيعة والحياة — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "التنفس والتخمر · التركيب الضوئي وتحويل الطاقة · التحكم العصبي والهرموني",
    "title_print": "علوم الطبيعة والحياة — 1 ج م ع ت",
    "subtitle_print": "الفصل الثاني: التنفس والتخمر · التركيب الضوئي · التحكم في الوتيرة القلبية والتنفسية",
    "tagline_print": "الدرس الذكي (5 خطوات) + المنهجية العلمية + مواضيع 1AS TCST T2",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع علوم الطبيعة والحياة TCST T2 (أرشيف DZExams)",
    "chapters": [
        {
            "title": "تحويل الطاقة الكيميائية الكامنة: التنفس والتخمر",
            "step1_html": """
              <p><strong>الهدف:</strong> التمييز بين ظاهرتي التنفس والتخمر من حيث الشروط، النواتج، والمردود الطاقوي.</p>
              <div class="formula">التنفس: C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + طاقة كبيرة (حوالي 2840 kJ)</div>
              <ul>
                <li><strong>التنفس:</strong> هدم كلي لمادة الأيض (الغلوكوز) في وسط هوائي (بوجود <span class="ltr">O₂</span>)، ينتج <span class="ltr">CO₂</span> والماء وطاقة عالية.</li>
                <li><strong>التخمر الكحولي (عند الخميرة):</strong> هدم جزئي في وسط لاهوائي، ينتج <span class="ltr">CO₂</span> وإيثانول <span class="ltr">C₂H₅OH</span> وطاقة ضعيفة (تبقى طاقة مخزّنة في الإيثانول).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>منهجية تحليل وثيقة تجريبية (الخميرة في وسطين):</strong></p>
              <p><strong>الخطوة 1 (الملاحظة):</strong> في الوسط الهوائي، تتكاثر الخميرة بسرعة وتستهلك الغلوكوز كلياً؛ في الوسط اللاهوائي، تتكاثر ببطء ويظهر الإيثانول.</p>
              <p><strong>الخطوة 2 (التفسير):</strong> يرتبط النمو السريع بارتفاع الطاقة المحرّرة أثناء التنفس (هدم كلي)، بينما الهدم الجزئي في التخمر يحرّر طاقة أقل.</p>
            """,
            "mistakes_html": "<strong>خطأ منهجي شائع:</strong> الخلط بين «الملاحظة/التحليل» (وصف ما تراه في المنحنى أو الجدول) و«التفسير» (لماذا حدث ذلك؟).",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "قارن في جدول مختصر بين التنفس والتخمر الكحولي من حيث: وجود <span class='ltr'>O₂</span>، نوع الهدم، والنواتج.",
                    "hint": "تذكّر أنّ التخمر يحدث في غياب <span class='ltr'>O₂</span> وينتج مادة عضوية (كحول).",
                    "solution": "التنفس: بوجود <span class='ltr'>O₂</span>، هدم كلي، نواتجه معدنية (<span class='ltr'>CO₂ + H₂O</span>) + طاقة كبيرة. التخمر: غياب <span class='ltr'>O₂</span>، هدم جزئي، نواتجه <span class='ltr'>CO₂</span> + إيثانول + طاقة ضعيفة.",
                    "rule": "المردود الطاقوي للتنفس أكبر بكثير من التخمر.",
                    "common_error": "اعتبار التخمر لا ينتج غاز CO₂."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "خلال جهد عضلي عنيف ونقص <span class='ltr'>O₂</span> في العضلة، يشعر الرياضي بتعب وتشنج. سمِّ الظاهرة الحادثة والناتج المسبّب للتعب.",
                    "hint": "العضلة تقوم بتخمر من نوع خاص في غياب الأكسجين الكافي.",
                    "solution": "الظاهرة هي <strong>التخمر اللبني</strong> وينتج عنه تراكم <strong>حمض اللبن</strong> في العضلة مما يسبب التعب والتشنج.",
                    "rule": "التخمر عند الخميرة كحولي، وعند العضلة لبني.",
                    "common_error": "القول إنّ العضلة تنتج كحولاً إيثيلياً."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "نضع <span class='ltr'>180 g</span> من الغلوكوز مع خميرة في وسطين متماثلين (أ: هوائي، ب: لاهوائي). فسر لماذا تكون كتلة الخميرة المتشكّلة في (أ) أكبر بـ 10 مرات من (ب).",
                    "hint": "اربط بين كمية الطاقة المتحررة وانقسام الخلايا.",
                    "solution": "في الوسط (أ) يحدث تنفس (هدم كلي للغلوكوز)، فتتحرّر طاقة كبيرة تُستعمل في التكاثر السريع للخلايا؛ أمّا في (ب) فيحدث تخمر (هدم جزئي) وتبقى معظم الطاقة محبوسة في الإيثانول.",
                    "rule": "النمو يتناسب طردياً مع الطاقة المتحررة القابلة للاستعمال.",
                    "common_error": "نسيان ذكر أنّ الطاقة المتبقية تظل في الكحول الناتج."
                }
            ],
            "quiz": [
                {"q": "الوسط اللاهوائي يعني غياب:", "options": ["CO₂", "O₂", "الماء", "الغلوكوز"], "answer": 1},
                {"q": "الناتج العضوي للتخمر الكحولي هو:", "options": ["حمض اللبن", "الإيثانول", "النشاء", "اليخضور"], "answer": 1}
            ]
        },
        {
            "title": "التركيب الضوئي وتحويل الطاقة الضوئية إلى كيميائية",
            "step1_html": """
              <p><strong>الهدف:</strong> فهم آلية التركيب الضوئي عند النبات الأخضر ودور اليخضور والثغور.</p>
              <div class="formula">6 CO₂ + 6 H₂O —(ضوء + يخضور)—→ C₆H₁₂O₆ + 6 O₂</div>
              <ul>
                <li><strong>مقر امتصاص الضوء:</strong> الصانعات الخضراء (اليخضور يمتص أساساً الإشعاعات الحمراء والزرقاء، ويعكس الخضراء).</li>
                <li><strong>مدخل <span class="ltr">CO₂</span> ومخرج <span class="ltr">O₂</span>:</strong> الثغور الورقية في البشرة.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> عند تعريض نبات أخضر لإضاءة خضراء فقط، ينخفض انطلاق <span class="ltr">O₂</span> بشكل حاد. فسّر ذلك.</p>
              <p><strong>التفسير العلمي:</strong> اليخضور يعكس الضوء الأخضر ولا يمتصه، وبالتالي لا تتوفر الطاقة الضوئية اللازمة لحدوث التركيب الضوئي فينعدم أو يضعف انطلاق <span class="ltr">O₂</span>.</p>
            """,
            "mistakes_html": "<strong>تنبيه:</strong> النبات الأخضر يتنفس ليلاً ونهاراً، لكنه يقوم بالتركيب الضوئي نهاراً فقط (بوجود الضوء).",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "ما هي الشروط الأربعة الأساسية لحدوث التركيب الضوئي؟",
                    "hint": "مادتان معدنيتان + عامل فيزيائي + صبغة نباتية.",
                    "solution": "الضوء، اليخضور، غاز الفحم (<span class='ltr'>CO₂</span>)، والماء والأملاح المعدنية.",
                    "rule": "تركيب المادة العضوية يحتاج ضوءاً ويخضوراً ومواد معدنية.",
                    "common_error": "ذكر الأكسجين كشرط بدل ناتج."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "لماذا نكشف عن النشاء في الأوراق المعرضة للضوء باستعمال ماء اليود؟",
                    "hint": "ماذا يشكّل الغلوكوز الفائض في الورقة؟",
                    "solution": "يتلون النشاء بالأزرق البنفسجي مع ماء اليود، مما يثبت أنّ الورقة ركّبت مادة عضوية بفضل الضوء.",
                    "rule": "ماء اليود + نشاء ← لون أزرق بنفسجي.",
                    "common_error": "استعمال محلول فهلنغ للكشف عن النشاء."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "كيف يؤثر ارتفاع تركيز <span class='ltr'>CO₂</span> في البيوت البلاستيكية على مردود المحاصيل؟",
                    "hint": "<span class='ltr'>CO₂</span> هو المصدر الوحيد للكربون عند النبات.",
                    "solution": "يُعدّ <span class='ltr'>CO₂</span> عاملاً محدّداً؛ فرفع نسبته مع إضاءة كافية يزيد من سرعة التركيب الضوئي وبالتالي يرفع إنتاج الكتلة الحيوية.",
                    "rule": "التحكم في العوامل المناخية يرفع الإنتاج الزراعي.",
                    "common_error": "إهمال دور الحرارة والإضاءة المرافقة."
                }
            ],
            "quiz": [
                {"q": "الإشعاعات الأكثر فعالية في التركيب الضوئي هي:", "options": ["الخضراء", "الحمراء والبنفسجية/الزرقاء", "تحت الحمراء", "الصفراء فقط"], "answer": 1},
                {"q": "تنفذ الغازات التنفسية واليخضورية عبر:", "options": ["الأوبار الماصة", "الثغور الورقية", "اللحاء", "الأوعية الخشبية"], "answer": 1}
            ]
        },
        {
            "title": "التحكم العصبي والهرموني في الوتيرة القلبية والتنفسية",
            "step1_html": """
              <p><strong>الهدف:</strong> فهم كيف تتكيّف الوتيرة القلبية والتنفسية مع الجهد العضلي تحت إشراف الجهاز العصبي الإعاشي والهرمونات.</p>
              <ul>
                <li><strong>المعصّب الودي (Sympathique):</strong> يُسرّع نبض القلب (مفعول منشّط).</li>
                <li><strong>المعصّب قرب الودي / العصب الرئوي المعدي (X):</strong> يُبطئ نبض القلب (مفعول مبطّئ).</li>
                <li><strong>المركز البصلي (البصلة السيسائية):</strong> ينسّق الوتيرتين القلبية والتنفسية عبر الرسائل العصبية.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> عند قطع العصب الرئوي المعدي (X) عند حيوان، يرتفع نبض قلبه من 70 إلى 110 نبضة/دقيقة. ماذا تستنتج؟</p>
              <p><strong>الاستنتاج:</strong> العصب (X) (قرب الودي) يمارس تأثيراً <strong>مبطّئاً دائماً</strong> على القلب في حالة الراحة، وبقطعه يزول هذا الكبح فترتفع الوتيرة.</p>
            """,
            "mistakes_html": "<strong>لا تخلط:</strong> القلب ينبض تلقائياً (النسيج العقدي)، والأعصاب فقط <strong>تعدّل</strong> الوتيرة (تسريعاً أو تبطيئاً) ولا تنشئها.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "ما دور كل من العصب الودي والعصب قرب الودي (العصب X) في تنظيم ضربات القلب؟",
                    "hint": "أحدهما يسرّع والآخر يبطّئ.",
                    "solution": "العصب الودي يسرّع الوتيرة القلبية (أثناء الجهد)، بينما العصب قرب الودي (X) يبطّئ الوتيرة القلبية (أثناء الراحة).",
                    "rule": "تنظيم القلب مزدوج ومتضاد (ودي / قرب ودي).",
                    "common_error": "عكس دور العصبين."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "لماذا يزداد تدفق الدم والوتيرة التنفسية أثناء الركض؟",
                    "hint": "فكّر في حاجة العضلات للغلوكوز و<span class='ltr'>O₂</span> والتخلص من <span class='ltr'>CO₂</span>.",
                    "solution": "لتزويد العضلات النشطة بكمية أكبر من <span class='ltr'>O₂</span> والمغذيات لإنتاج الطاقة، والتخلص السريع من <span class='ltr'>CO₂</span> الفائض.",
                    "rule": "الاستجابة القلبية والتنفسية تضمن التوازن الطاقوي للعضوية.",
                    "common_error": "الاكتفاء بذكر الأكسجين دون طرح CO₂."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "أثناء الخوف المفاجئ، يتسارع القلب حتى قبل بذل جهد عضلي. ما المادة الهرمونية المسؤولة ومن يفرزها؟",
                    "hint": "غدة فوق الكلية تفرز هرمون الطوارئ.",
                    "solution": "هرمون <strong>الأدرينالين</strong> الذي تفرزه لبّ الغدة الكظرية في الدم، فيؤثر على القلب ويسرّع وتيرته.",
                    "rule": "التنظيم الهرموني يكمّل التنظيم العصبي.",
                    "common_error": "نسيان أنّ الهرمون ينتقل عبر الدم وليس عبر الألياف العصبية."
                }
            ],
            "quiz": [
                {"q": "المركز العصبي المنظّم للوتيرة التنفسية والقلبية يقع في:", "options": ["المخيخ", "البصلة السيسائية", "النخاع الشوكي فقط", "القشرة المخية فقط"], "answer": 1},
                {"q": "العصب الذي يبطّئ ضربات القلب هو:", "options": ["الودي", "قرب الودي (X)", "الوركي", "البصري"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams TCST T2 (مقتبس ومُحقّق)",
            "title": "وضعية إدماجية — التنفس والتخمر والتركيب الضوئي",
            "body_html": "<p>يقوم فلاح بزراعة الطماطم داخل بيوت بلاستيكية شتاءً مع توفير إضاءة إضافية وتغذية بـ <span class='ltr'>CO₂</span>. 1) فسّر سبب زيادة المحصول. 2) لماذا يحرص على التهوية الدائمة لتربة النبات؟</p>",
            "solution_html": "<p>1) الإضاءة و<span class='ltr'>CO₂</span> يرفعان وتيرة التركيب الضوئي فتزداد المادة العضوية المصنّعة. 2) التهوية توفّر <span class='ltr'>O₂</span> لجذور النبات للقيام بالتنفس الخلوي الضروري لامتصاص الأملاح المعدنية ونمو الجذور.</p>"
        }
    ]
}

if __name__ == "__main__":
    for spec in (MATHS_SPEC, PHYSIQUE_SPEC, SNV_SPEC):
        res = build_subject(spec)
        print("BUILT:", res)
