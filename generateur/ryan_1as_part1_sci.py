"""Génération étoffée des matières scientifiques 1AS TCST T2 : Maths (avec 30 exos T2-C1 V3.2), Physique, SNV."""
from ryan_1as_builder import build_subject
from t2_c1_v32_data import V32_EXERCISES
from ryan_1as_deep_guides import DEEP_GUIDES

MATHS_SPEC = {
    "slug": "maths",
    "file_prefix": "Maths",
    "rtl": True,
    "lang": "ar",
    "title_web": "الرياضيات — 1 ج م ع ت (الفصل الثاني)",
    "subtitle_web": "الدوال، الدوال الناطقة (نموذج T2-C1 V3.2 بـ 30 تمريناً)، الحصر والقيمة المطلقة، الأشعة والمعالم",
    "title_print": "الرياضيات — السنة الأولى ثانوي (1 ج م ع ت)",
    "subtitle_print": "الفصل الثاني: عموميات على الدوال · الدوال الناطقة (T2-C1 V3.2) · الحصر والقيمة المطلقة · الأشعة والمعالم",
    "tagline_print": "الدرس الذكي (5 خطوات) + 48 تمريناً متدرّجاً + مواضيع DZExams + اختبار فصلي نموذجي",
    "sources_note": "نموذج T2-C1 V3.2 (30 تمريناً وحلاً) + مواضيع DZExams 1AS TCST T2 محقّقة (aVRkT3Qw, bE9NQ1ov)",
    "chapters": [
        {
            "title": "عموميات على الدوال، التغيرات والشفعية",
            "step1_html": """
              <p><strong>الهدف:</strong> تحديد مجموعة تعريف دالة، قراءة الصور والسوابق بيانياً وحسابياً، تشكيل جدول التغيرات وتحديد القيم الحدية وشفعية الدالة.</p>
              <p><strong>لماذا هذا الدرس مهم؟</strong> لأنّ الدوال هي لغة التغيّر في الرياضيات والفيزياء وعلوم الطبيعة طوال المرحلة الثانوية.</p>
              <div class="formula">f : D_f → ℝ &nbsp;|&nbsp; y = f(x) &nbsp;⇐&nbsp; y صورة x ، و x سابقة لـ y</div>
              <ul>
                <li><strong>مجموعة التعريف <span class="ltr">D_f</span>:</strong> مجموعة قيم <span class="ltr">x</span> التي تقبل حساب <span class="ltr">f(x)</span>.</li>
                <li><strong>اتجاه التغير:</strong> متزايدة إذا كان <span class="ltr">x₁ < x₂ ⇒ f(x₁) ≤ f(x₂)</span>؛ متناقصة إذا انعكس الترتيب.</li>
                <li><strong>الدالة الزوجية:</strong> <span class="ltr">D_f</span> متناظر بالنسبة إلى 0 و <span class="ltr">f(−x) = f(x)</span> (تناظر بالنسبة لمحور التراتيب).</li>
                <li><strong>الدالة الفردية:</strong> <span class="ltr">D_f</span> متناظر بالنسبة إلى 0 و <span class="ltr">f(−x) = −f(x)</span> (تناظر بالنسبة للمبدأ O).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول خطوة بخطوة:</strong> لتكن <span class="ltr">g(x) = (x³ + 2x) / (|x| + 2)</span> المعرفة على <span class="ltr">ℝ</span>. ادرس شفعية <span class="ltr">g</span>.</p>
              <p><strong>الخطوة 1:</strong> <span class="ltr">D_g = ℝ</span> متناظرة بالنسبة إلى 0.<br>
              <strong>الخطوة 2:</strong> <span class="ltr">g(−x) = ((−x)³ + 2(−x)) / (|−x| + 2) = −(x³ + 2x) / (|x| + 2) = −g(x)</span>.<br>
              <strong>النتيجة:</strong> <span class="ltr">g</span> دالة <strong>فردية</strong>.</p>
              <p><strong>💡 نصيحة:</strong> لإيجاد السوابق بيانياً للعدد <span class="ltr">k</span>، ارسم المستقيم الأفقي <span class="ltr">y = k</span> واقرأ فواصل نقط تقاطعه مع المنحنى <span class="ltr">(C_f)</span>.</p>
            """,
            "mistakes_html": "<strong>أخطاء شائعة:</strong> الخلط بين الصورة والسابقة، أو نسيان التحقق من تناظر <span class='ltr'>D_f</span> عند دراسة الشفعية.",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "لتكن <span class='ltr'>f(x) = x² − 4x + 3</span>. احسب <span class='ltr'>f(0)</span> و <span class='ltr'>f(2)</span>، ثم أوجد سوابق <span class='ltr'>3</span>.",
                    "hint": "حل المعادلة <span class='ltr'>x² − 4x + 3 = 3</span>.",
                    "solution": "<span class='ltr'>f(0)=3</span>، <span class='ltr'>f(2)=−1</span>. السوابق: <span class='ltr'>x(x−4)=0 ⇒ x=0</span> أو <span class='ltr'>x=4</span>.",
                    "rule": "سابقة k هي حلول f(x) = k.",
                    "common_error": "تعويض 3 مكان x بدل حل المعادلة."
                },
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "عيّن مجموعة تعريف <span class='ltr'>u(x) = √(2x − 6)</span>.",
                    "hint": "ما تحت الجذر التربيعي يجب أن يكون موجباً أو معدوماً (<span class='ltr'>≥ 0</span>).",
                    "solution": "<span class='ltr'>2x − 6 ≥ 0 ⇔ x ≥ 3</span>، إذن <span class='ltr'>D_u = [3 ; +∞[</span>.",
                    "rule": "√A معرّفة ⇔ A ≥ 0.",
                    "common_error": "وضع > 0 بدل ≥ 0."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "ادرس شفعية <span class='ltr'>h(x) = x⁴ − 3x² + 1</span> على <span class='ltr'>ℝ</span> و <span class='ltr'>k(x) = 2x / (x² − 1)</span> على <span class='ltr'>ℝ \\ {−1, 1}</span>.",
                    "hint": "<span class='ltr'>(−x)⁴ = x⁴</span> و <span class='ltr'>(−x)² = x²</span>.",
                    "solution": "<span class='ltr'>h(−x) = h(x)</span> ⇒ زوجية. <span class='ltr'>k(−x) = −k(x)</span> ⇒ فردية.",
                    "rule": "زوجية: f(−x)=f(x) | فردية: f(−x)=−f(x).",
                    "common_error": "نسيان علامة الناقص في (−x)²."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "بين أنّ <span class='ltr'>f(x) = x² − 4x + 5 = (x − 2)² + 1</span>، ثم استنتج القيمة الحدية الصغرى لـ <span class='ltr'>f</span>.",
                    "hint": "تذكّر أنّ <span class='ltr'>(x − 2)² ≥ 0</span> دوماً.",
                    "solution": "<span class='ltr'>(x−2)²+1 = x²−4x+4+1 = x²−4x+5</span>. وبما أنّ <span class='ltr'>(x−2)² ≥ 0</span> فإنّ <span class='ltr'>f(x) ≥ 1</span> وتبلغ <span class='ltr'>1</span> عند <span class='ltr'>x = 2</span> (قيمة حدية صغرى).",
                    "rule": "الشكل النموذجي يكشف القيمة الحدية فوراً.",
                    "common_error": "القول إنّ القيمة الصغرى هي 2 بدل 1."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "دالة <span class='ltr'>f</span> متزايدة تماماً على <span class='ltr'>[−3 ; 1]</span> ومتناقصة تماماً على <span class='ltr'>[1 ; 5]</span>. قارن بين <span class='ltr'>f(−2)</span> و <span class='ltr'>f(0)</span> ثم بين <span class='ltr'>f(2)</span> و <span class='ltr'>f(4)</span>.",
                    "hint": "المتزايدة تحفظ الترتيب، والمتناقصة تعكسه.",
                    "solution": "<span class='ltr'>−2 < 0</span> على <span class='ltr'>[−3;1]</span> ⇒ <span class='ltr'>f(−2) < f(0)</span>. <span class='ltr'>2 < 4</span> على <span class='ltr'>[1;5]</span> ⇒ <span class='ltr'>f(2) > f(4)</span>.",
                    "rule": "المتزايدة تحفظ الترتيب؛ المتناقصة تعكسه.",
                    "common_error": "المقارنة عبر مجالين مختلفين في الرتابة."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "ادرس اتجاه تغير <span class='ltr'>f(x) = −2x² + 3</span> على <span class='ltr'>[0 ; +∞[</span> باستعمال التعريف (بفرض <span class='ltr'>0 ≤ a < b</span>).",
                    "hint": "ابدأ من <span class='ltr'>0 ≤ a < b</span>، ربّع، اضرب في <span class='ltr'>−2</span> (اقلب المتباينة!) ثم أضف 3.",
                    "solution": "<span class='ltr'>0 ≤ a < b ⇒ a² < b² ⇒ −2a² > −2b² ⇒ −2a²+3 > −2b²+3 ⇒ f(a) > f(b)</span>، إذن <span class='ltr'>f</span> متناقصة تماماً على <span class='ltr'>[0 ; +∞[</span>.",
                    "rule": "الضرب في عدد سالب يقلب اتجاه المتباينة.",
                    "common_error": "نسيان قلب المتباينة عند الضرب في −2."
                }
            ],
            "quiz": [
                {"q": "إذا كانت <span class='ltr'>f</span> دالة زوجية و <span class='ltr'>f(3) = −5</span> فإنّ <span class='ltr'>f(−3)</span> يساوي:", "options": ["5", "−5", "3", "0"], "answer": 1},
                {"q": "سابقة العدد 7 بالدالة <span class='ltr'>f(x) = 2x + 1</span> هي:", "options": ["15", "3", "4", "−3"], "answer": 1},
                {"q": "مجموعة تعريف <span class='ltr'>√(x − 5)</span> هي:", "options": ["]5;+∞[", "[5;+∞[", "ℝ \\ {5}", "[0;+∞["], "answer": 1},
                {"q": "منحنى الدالة الفردية متناظر بالنسبة إلى:", "options": ["محور الفواصل", "محور التراتيب", "المبدأ O", "المستقيم y=x"], "answer": 2}
            ]
        },
        {
            "title": "الدوال الناطقة وجدول الإشارة (نموذج T2-C1 V3.2 — 30 تمريناً كاملاً)",
            "step1_html": """
              <p><strong>الهدف:</strong> إتقان تعيين مجموعة تعريف الدالة الناطقة <span class="ltr">f(x) = P(x)/Q(x)</span>، القيم الممنوعة، جدول الإشارة، حل المعادلات والمتراجحات، والتفكيك التناظري.</p>
              <div class="formula">f(x) = P(x) / Q(x) &nbsp;&nbsp;مع&nbsp;&nbsp; Q(x) ≠ 0</div>
              <ul>
                <li><strong>الشرط الأساسي:</strong> القسمة على الصفر مستحيلة، لذا نستبعد جذور المقام ونضع عندها خطين <span class="ltr">||</span>.</li>
                <li><strong>حل معادلة <span class="ltr">P(x)/Q(x) = 0</span>:</strong> يكافئ <span class="ltr">P(x) = 0</span> مع <span class="ltr">Q(x) ≠ 0</span> (لا نقبل أبداً قيمة ممنوعة كحل!).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال موجّه:</strong> حلّ في <span class="ltr">ℝ \\ {−2}</span> المتراجحة <span class="ltr">(x − 1)/(x + 2) ≥ 0</span>.</p>
              <p>1) المقام ينعدم عند <span class="ltr">−2</span> (قيمة ممنوعة <span class="ltr">||</span>).<br>
              2) البسط ينعدم عند <span class="ltr">1</span>.<br>
              3) الإشارات: على <span class="ltr">]−∞ ; −2[</span> موجب (+)؛ على <span class="ltr">]−2 ; 1[</span> سالب (−)؛ على <span class="ltr">[1 ; +∞[</span> موجب (+).<br>
              4) <strong>الحل:</strong> <span class="ltr">S = ]−∞ ; −2[ ∪ [1 ; +∞[</span>.</p>
            """,
            "mistakes_html": "<strong>تنبيه T2-C1 V3.2:</strong> لا تختزل <span class='ltr'>(x−2)</span> قبل تحديد <span class='ltr'>D_f</span>! والمجال عند القيمة الممنوعة مفتوح دائماً.",
            "exercises": V32_EXERCISES,
            "quiz": [
                {"q": "مجموعة تعريف <span class='ltr'>f(x) = (x+1)/(x²+4)</span> هي:", "options": ["ℝ \\ {−2, 2}", "ℝ \\ {−1}", "ℝ", "ℝ \\ {0}"], "answer": 2},
                {"q": "عند القيمة الممنوعة في جدول الإشارة نضع:", "options": ["صفر 0", "خطاً مزدوجاً ||", "علامة +", "فراغاً"], "answer": 1},
                {"q": "حلّ المعادلة <span class='ltr'>(x² − 1)/(x − 1) = 0</span> في <span class='ltr'>ℝ \\ {1}</span> هو:", "options": ["{−1 ; 1}", "{1}", "{−1}", "∅"], "answer": 2},
                {"q": "إذا كان المقام <span class='ltr'>2 − x</span> فإنّ إشارته على <span class='ltr'>]2 ; +∞[</span> هي:", "options": ["موجبة +", "سالبة −", "معدومة", "متغيرة"], "answer": 1}
            ]
        },
        {
            "title": "الحصر، المجالات، المسافة والقيمة المطلقة",
            "step1_html": """
              <p><strong>الهدف:</strong> الربط بين الحصر، المجال، المركز <span class="ltr">c</span>، نصف القطر <span class="ltr">r</span>، المسافة <span class="ltr">d(x ; c)</span> والقيمة المطلقة <span class="ltr">|x − c| ≤ r</span>.</p>
              <div class="formula">x ∈ [c − r ; c + r] &nbsp;⇔&nbsp; |x − c| ≤ r &nbsp;⇔&nbsp; d(x ; c) ≤ r</div>
              <ul>
                <li><strong>حساب المركز ونصف القطر من المجال <span class="ltr">[a ; b]</span>:</strong> <span class="ltr">c = (a + b)/2</span> و <span class="ltr">r = (b − a)/2</span>.</li>
                <li><strong>جذر التربيع:</strong> <span class="ltr">√(A²) = |A|</span> (وليس <span class="ltr">A</span> فقط!).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول (من موضوع DZExams aVRkT3Qw):</strong> أعد كتابة الحصر <span class="ltr">−7 < x < −3</span> على شكل مجال وقيمة مطلقة ومسافة.</p>
              <p>1) المجال: <span class="ltr">]−7 ; −3[</span>.<br>
              2) المركز: <span class="ltr">c = (−7 + (−3))/2 = −5</span>. نصف القطر: <span class="ltr">r = (−3 − (−7))/2 = 2</span>.<br>
              3) القيمة المطلقة: <span class="ltr">|x − (−5)| < 2 ⇔ |x + 5| < 2</span>.<br>
              4) المسافة: <span class="ltr">d(x ; −5) < 2</span>.</p>
            """,
            "mistakes_html": "<strong>تنبيه مهم:</strong> انتبه لإشارة الناقص في <span class='ltr'>|x − c|</span>: إذا كان <span class='ltr'>|2x − 10| ≤ 4</span> نقسم أولاً على 2 لنحصل على <span class='ltr'>|x − 5| ≤ 2</span>!",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "أوجد المركز <span class='ltr'>c</span> ونصف القطر <span class='ltr'>r</span> للمجال <span class='ltr'>[−1 ; 7]</span> ثم اكتبه بالقيمة المطلقة.",
                    "hint": "<span class='ltr'>c=(a+b)/2</span> و <span class='ltr'>r=(b−a)/2</span>.",
                    "solution": "<span class='ltr'>c = (−1+7)/2 = 3</span>، <span class='ltr'>r = (7−(−1))/2 = 4</span>. القيمة المطلقة: <span class='ltr'>|x − 3| ≤ 4</span>.",
                    "rule": "c=(a+b)/2 و r=(b−a)/2.",
                    "common_error": "طرح a من b عند حساب c."
                },
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "بسّط العبارة <span class='ltr'>A(x) = √(x² − 6x + 9)</span> دون رمز الجذر التربيعي.",
                    "hint": "تعرّف على المتطابقة الشهيرة <span class='ltr'>(x − 3)²</span>.",
                    "solution": "<span class='ltr'>A(x) = √((x−3)²) = |x − 3|</span>.",
                    "rule": "√(X²) = |X|.",
                    "common_error": "كتابة x − 3 دون قيمة مطلقة."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "حلّ في <span class='ltr'>ℝ</span> المتراجحة <span class='ltr'>|2x − 10| ≤ 4</span> واكتب الحل على شكل مجال.",
                    "hint": "اقسم الطرفين على 2 أو فكّك <span class='ltr'>−4 ≤ 2x − 10 ≤ 4</span>.",
                    "solution": "<span class='ltr'>|x − 5| ≤ 2 ⇒ −2 ≤ x − 5 ≤ 2 ⇒ 3 ≤ x ≤ 7 ⇒ S = [3 ; 7]</span>.",
                    "rule": "|X| ≤ r ⇔ −r ≤ X ≤ r.",
                    "common_error": "نسيان قسمة نصف القطر 4 على 2."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "إذا كان <span class='ltr'>d(x ; −9) < 5</span>، اكتب الحصر والمجال الموافقين.",
                    "hint": "<span class='ltr'>c = −9</span> و <span class='ltr'>r = 5</span>.",
                    "solution": "الحصر: <span class='ltr'>−14 < x < −4</span>؛ المجال: <span class='ltr'>]−14 ; −4[</span>.",
                    "rule": "[c−r ; c+r].",
                    "common_error": "إغلاق المجال رغم وجود < تماماً."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "حلّ في <span class='ltr'>ℝ</span> المعادلة <span class='ltr'>|x − 2| + |x + 1| = 5</span>.",
                    "hint": "ادرس 3 مجالات: <span class='ltr'>x ≤ −1</span>، <span class='ltr'>−1 < x < 2</span>، <span class='ltr'>x ≥ 2</span>.",
                    "solution": "على <span class='ltr'>x ≤ −1</span>: <span class='ltr'>−(x−2)−(x+1)=5 ⇒ −2x+1=5 ⇒ x=−2</span> (مقبول). على <span class='ltr'>[−1;2]</span>: <span class='ltr'>3=5</span> (مستحيل). على <span class='ltr'>x ≥ 2</span>: <span class='ltr'>2x−1=5 ⇒ x=3</span> (مقبول). <span class='ltr'>S = {−2 ; 3}</span>.",
                    "rule": "كتابة عبارة دون رمز القيمة المطلقة تتطلب جدول إشارة لكل عبارة.",
                    "common_error": "عدم التحقق من انتماء الحل للمجال المدروس."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "ليكن <span class='ltr'>I = [1 ; 5]</span> و <span class='ltr'>J = ]3 ; 8]</span>. عيّن <span class='ltr'>I ∩ J</span> و <span class='ltr'>I ∪ J</span>.",
                    "hint": "التقاطع: العناصر المشتركة؛ الاتحاد: كل العناصر.",
                    "solution": "<span class='ltr'>I ∩ J = ]3 ; 5]</span> و <span class='ltr'>I ∪ J = [1 ; 8]</span>.",
                    "rule": "التقاطع يأخذ الشروط الأضيق والاتحاد يضم المجالين.",
                    "common_error": "إغلاق 3 في التقاطع رغم كون 3 ∉ J."
                }
            ],
            "quiz": [
                {"q": "المجال الموافق لـ <span class='ltr'>|x + 2| ≤ 3</span> هو:", "options": ["[−1 ; 5]", "[−5 ; 1]", "[−3 ; 3]", "[−2 ; 3]"], "answer": 1},
                {"q": "مركز المجال <span class='ltr'>[−4 ; 10]</span> هو:", "options": ["7", "3", "6", "−3"], "answer": 1},
                {"q": "<span class='ltr'>√((−5)²)</span> يساوي:", "options": ["−5", "5", "25", "±5"], "answer": 1},
                {"q": "إذا كان <span class='ltr'>I = [0;4]</span> و <span class='ltr'>J = [2;6]</span> فإنّ <span class='ltr'>I ∩ J</span> هو:", "options": ["[0;6]", "[2;4]", "[0;2]", "[4;6]"], "answer": 1}
            ]
        },
        {
            "title": "الأشعة، المعالم ومعادلة مستقيم",
            "step1_html": """
              <p><strong>الهدف:</strong> حساب مركبتي شعاع، التحقق من التوازي والاستقامية بالارتباط الخطي، وكتابة معادلة مستقيم.</p>
              <div class="formula">AB⃗(x_B − x_A ; y_B − y_A) &nbsp;|&nbsp; الارتباط الخطي: x·y' − x'·y = 0</div>
              <ul>
                <li><strong>منتصف قطعة [AB]:</strong> <span class="ltr">I((x_A+x_B)/2 ; (y_A+y_B)/2)</span>.</li>
                <li><strong>معادلة مستقيم:</strong> <span class="ltr">ax + by + c = 0</span> (شعاع التوجيه <span class="ltr">u⃗(−b ; a)</span>) أو <span class="ltr">y = mx + p</span> (شعاع التوجيه <span class="ltr">(1 ; m)</span>).</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> <span class="ltr">A(−2 ; 2)</span>، <span class="ltr">B(3 ; 5)</span>، <span class="ltr">C(4 ; 0)</span>. اكتب معادلة <span class="ltr">(Δ)</span> الموازي لـ <span class="ltr">(AC)</span> ويشمل <span class="ltr">B</span>.</p>
              <p>1) <span class="ltr">AC⃗(6 ; −2)</span>.<br>
              2) <span class="ltr">M(x;y) ∈ (Δ) ⇔ BM⃗(x−3 ; y−5)</span> مرتبط خطياً مع <span class="ltr">AC⃗(6 ; −2)</span>:<br>
              <span class="ltr">−2(x−3) − 6(y−5) = 0 ⇒ x + 3y − 18 = 0</span>.</p>
            """,
            "mistakes_html": "<strong>خطأ شائع:</strong> حساب <span class='ltr'>x_A − x_B</span> بدل <span class='ltr'>x_B − x_A</span> (النهاية ناقص البداية دائماً).",
            "exercises": [
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "احسب مركبتي <span class='ltr'>AB⃗</span> حيث <span class='ltr'>A(1 ; −3)</span> و <span class='ltr'>B(4 ; 2)</span> ثم منتصف <span class='ltr'>[AB]</span>.",
                    "hint": "النهاية ناقص البداية.",
                    "solution": "<span class='ltr'>AB⃗(3 ; 5)</span> والمنتصف <span class='ltr'>M(2.5 ; −0.5)</span>.",
                    "rule": "AB⃗(x_B−x_A ; y_B−y_A).",
                    "common_error": "نسيان ناقص (−3)."
                },
                {
                    "level": "easy", "level_label": "سهل 🟢",
                    "prompt": "عيّن إحداثيي <span class='ltr'>D</span> بحيث يكون <span class='ltr'>ABCD</span> متوازي أضلاع إذا كان <span class='ltr'>A(1;2)</span>، <span class='ltr'>B(4;3)</span>، <span class='ltr'>C(5;0)</span>.",
                    "hint": "<span class='ltr'>AB⃗ = DC⃗</span> (انتبه لترتيب الرؤوس!).",
                    "solution": "<span class='ltr'>AB⃗(3 ; 1) = DC⃗(5−x_D ; 0−y_D) ⇒ x_D = 2, y_D = −1</span> ⇒ <span class='ltr'>D(2 ; −1)</span>.",
                    "rule": "ABCD متوازي أضلاع ⇔ AB⃗ = DC⃗.",
                    "common_error": "كتابة AB⃗ = CD⃗ فينعكس موضع D."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "هل النقط <span class='ltr'>A(−1 ; 2)</span>، <span class='ltr'>B(1 ; 6)</span>، <span class='ltr'>C(3 ; 10)</span> في استقامية؟",
                    "hint": "طبّق <span class='ltr'>xy' − x'y = 0</span> على <span class='ltr'>AB⃗</span> و <span class='ltr'>AC⃗</span>.",
                    "solution": "<span class='ltr'>AB⃗(2;4)</span> و <span class='ltr'>AC⃗(4;8)</span>: <span class='ltr'>2×8 − 4×4 = 0</span> ⇒ في استقامية.",
                    "rule": "xy' − x'y = 0 ⇔ استقامية.",
                    "common_error": "الجمع بدل الطرح في المحدّد."
                },
                {
                    "level": "med", "level_label": "متوسط 🟡",
                    "prompt": "اكتب معادلة المستقيم <span class='ltr'>(AB)</span> المار من <span class='ltr'>A(2 ; 1)</span> و <span class='ltr'>B(4 ; 5)</span>.",
                    "hint": "معامل التوجيه <span class='ltr'>a = (y_B−y_A)/(x_B−x_A)</span>.",
                    "solution": "<span class='ltr'>a = (5−1)/(4−2) = 2</span>؛ نعوّض <span class='ltr'>A</span> في <span class='ltr'>y = 2x + b ⇒ 1 = 4 + b ⇒ b = −3</span>. المعادلة: <span class='ltr'>y = 2x − 3</span>.",
                    "rule": "a = Δy / Δx.",
                    "common_error": "قلب البسط والمقام في حساب a."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "أوجد تقاطع <span class='ltr'>(D₁): y = 2x − 1</span> و <span class='ltr'>(D₂): y = −x + 5</span>.",
                    "hint": "ساوِ العبارتين.",
                    "solution": "<span class='ltr'>2x − 1 = −x + 5 ⇒ x = 2, y = 3</span> ⇒ <span class='ltr'>H(2 ; 3)</span>.",
                    "rule": "حل جملة المعادلتين يعطي نقطة التقاطع.",
                    "common_error": "التعويض في معادلة واحدة دون التأكد."
                },
                {
                    "level": "hard", "level_label": "متقدّم 🔴",
                    "prompt": "عيّن قيمة <span class='ltr'>m</span> حتى يكون الشعاعان <span class='ltr'>u⃗(m ; 3)</span> و <span class='ltr'>v⃗(4 ; m+1)</span> مرتبطين خطياً.",
                    "hint": "حلّ <span class='ltr'>m(m + 1) − 12 = 0</span>.",
                    "solution": "<span class='ltr'>m² + m − 12 = 0 ⇔ (m − 3)(m + 4) = 0 ⇒ m = 3</span> أو <span class='ltr'>m = −4</span>.",
                    "rule": "الارتباط الخطي يؤدي إلى معادلة جبرية.",
                    "common_error": "الاقتصار على حل موجب واحد."
                }
            ],
            "quiz": [
                {"q": "الشعاعان <span class='ltr'>u⃗(2 ; −3)</span> و <span class='ltr'>v⃗(−4 ; 6)</span>:", "options": ["غير مرتبطين", "مرتبطان خطياً", "متعامدان", "متساويان"], "answer": 1},
                {"q": "شعاع توجيه المستقيم <span class='ltr'>y = 3x − 2</span> هو:", "options": ["(1 ; 3)", "(3 ; 1)", "(1 ; −2)", "(−3 ; 1)"], "answer": 0},
                {"q": "منتصف <span class='ltr'>[AB]</span> لـ <span class='ltr'>A(2;4)</span> و <span class='ltr'>B(6;−2)</span> هو:", "options": ["(4 ; 1)", "(2 ; 3)", "(8 ; 2)", "(4 ; 3)"], "answer": 0},
                {"q": "المستقيمان <span class='ltr'>y = 2x + 1</span> و <span class='ltr'>y = 2x − 5</span>:", "options": ["متقاطعان", "متوازيان", "متعامدان", "منطبقان"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (باتنة — 2025/02/13)",
            "title": "الفرض الثلاثي الثاني في الرياضيات (bE9NQ1ov.pdf)",
            "body_html": "<p><strong>التمرين 1:</strong> لتكن <span class='ltr'>g(x) = (x³ + 2x)/(|x| + 2)</span> على <span class='ltr'>ℝ</span>. ادرس شفعية <span class='ltr'>g</span>.<br><strong>التمرين 2:</strong> <span class='ltr'>A(−2;2)</span>، <span class='ltr'>OB⃗(3;5)</span>، <span class='ltr'>CA⃗(−6;2)</span>. جد <span class='ltr'>B</span> وبيّن أنّ <span class='ltr'>C(4;0)</span> واكتب معادلة <span class='ltr'>(Δ)</span> المار من <span class='ltr'>B</span> والموازي لـ <span class='ltr'>(AC)</span>.</p>",
            "solution_html": "<p><strong>ت1:</strong> <span class='ltr'>g(−x)=−g(x)</span> إذن <span class='ltr'>g</span> فردية. <strong>ت2:</strong> <span class='ltr'>B(3;5)</span>، <span class='ltr'>C(4;0)</span>، معادلة <span class='ltr'>(Δ)</span>: <span class='ltr'>y = (−1/3)x + 6</span>.</p>"
        },
        {
            "badge": "موضوع DZExams موثّق (المسيلة — أولاد دراج)",
            "title": "الفرض الأول للثلاثي الثاني — الحصر والقيمة المطلقة (aVRkT3Qw.pdf)",
            "body_html": "<p>لتكن <span class='ltr'>A(x)=√(x²−6x+9)</span> و <span class='ltr'>B(x)=|2x−6|−|x+4|</span>. 1) اكتب <span class='ltr'>A(x)</span> دون جذر. 2) حلّ <span class='ltr'>B(x)=0</span>.</p>",
            "solution_html": "<p>1) <span class='ltr'>A(x)=|x−3|</span>. 2) بدراسة المجالات <span class='ltr'>]−∞;−4[</span>، <span class='ltr'>[−4;3[</span>، <span class='ltr'>[3;+∞[</span> نجد <span class='ltr'>S = {2/3 ; 10}</span>.</p>"
        },
        {
            "badge": "اختبار فصلي نموذجي شامل (المدة: ساعتان — 20 نقطة)",
            "title": "اختبار الفصل الثاني النموذجي في الرياضيات — 1 ج م ع ت",
            "body_html": """
              <p><strong>التمرين الأول (6 ن):</strong> حلّ في <span class="ltr">ℝ</span> المتراجحة <span class="ltr">(2x − 4)/(x + 3) ≤ 0</span> ثم استنتج حلول <span class="ltr">(2x − 4)/(x + 3) > 0</span>.</p>
              <p><strong>التمرين الثاني (7 ن):</strong> لتكن <span class="ltr">f(x) = (3x − 1)/(x − 1)</span> المعرفة على <span class="ltr">ℝ \\ {1}</span>.<br>
              1) بيّن أنّ <span class="ltr">f(x) = 3 + 2/(x − 1)</span>.<br>
              2) ادرس اتجاه تغير <span class="ltr">f</span> على <span class="ltr">]1 ; +∞[</span> وعلى <span class="ltr">]−∞ ; 1[</span>.</p>
              <p><strong>التمرين الثالث (7 ن):</strong> <span class="ltr">A(1 ; 2)</span>، <span class="ltr">B(3 ; 6)</span>، <span class="ltr">C(−1 ; −2)</span>.<br>
              1) بيّن أنّ <span class="ltr">A, B, C</span> في استقامية. 2) اكتب معادلة <span class="ltr">(AB)</span>.</p>
            """,
            "solution_html": """
              <p><strong>التمرين 1 (6 ن):</strong> القيمة الممنوعة <span class="ltr">−3</span>، جذر البسط <span class="ltr">2</span>. <span class="ltr">S₁ = ]−3 ; 2]</span>، و <span class="ltr">S₂ = ]−∞ ; −3[ ∪ ]2 ; +∞[</span>.</p>
              <p><strong>التمرين 2 (7 ن):</strong> <span class="ltr">3 + 2/(x−1) = (3x−3+2)/(x−1) = (3x−1)/(x−1)</span>. الدالة متناقصة تماماً على كل من المجالين <span class="ltr">]−∞;1[</span> و <span class="ltr">]1;+∞[</span>.</p>
              <p><strong>التمرين 3 (7 ن):</strong> <span class="ltr">AB⃗(2;4)</span>، <span class="ltr">AC⃗(−2;−4) = −AB⃗</span> ⇒ استقامية. معادلة <span class="ltr">(AB)</span>: <span class="ltr">y = 2x</span>.</p>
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
    "subtitle_web": "الميكانيك (القوة والحركات ومبدأ العطالة) + الكيمياء (المول، التركيز المولي، التمديد والغاز المثالي)",
    "title_print": "العلوم الفيزيائية — السنة الأولى ثانوي (1 ج م ع ت)",
    "subtitle_print": "الفصل الثاني: القوة والحركات · كمية المادة · التركيز المولي والتمديد والغاز المثالي",
    "tagline_print": "الدرس الذكي (5 خطوات) + 18 تمريناً متدرّجاً + موضوع DZExams UXlQVGRL + اختبار فصلي",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع الفيزياء TCST T2 في الأرشيف (UXlQVGRL, NldUNTdw, RDZQdE02)",
    "chapters": [
        {
            "title": "القوة والحركات المستقيمة والمنحنية (مبدأ العطالة)",
            "step1_html": """
              <p><strong>الهدف:</strong> ربط تغيّر شعاع السرعة <span class="ltr">Δv⃗</span> بمجموع القوى <span class="ltr">ΣF⃗</span> وتطبيق مبدأ العطالة على الحركات المستقيمة والدائرية والقذيفة.</p>
              <div class="formula">vᵢ = (Mᵢ₋₁Mᵢ₊₁ · السلم) / (2τ) &nbsp;|&nbsp; Δv⃗(Mᵢ) = v⃗(Mᵢ₊₁) − v⃗(Mᵢ₋₁) &nbsp;|&nbsp; ΣF⃗ = 0⃗ ⇔ Δv⃗ = 0⃗</div>
              <ul>
                <li><strong>مبدأ العطالة:</strong> يحافظ الجسم على سكونه أو حركته المستقيمة المنتظمة ما لم تؤثر فيه قوة تغيّر حالته.</li>
                <li><strong>الحركة الدائرية المنتظمة:</strong> قيمة السرعة ثابتة لكن الحامل يتغير، فالقوة دوماً جاذبة نحو المركز.</li>
                <li><strong>حركة القذيفة:</strong> أفقياً منتظمة (<span class="ltr">v_x</span> ثابتة)، وشاقولياً متغيرة تحت تأثير الثقل <span class="ltr">P⃗</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> تصوير متعاقب بـ <span class="ltr">τ = 0.1 s</span> وسلم <span class="ltr">1 cm ↔ 0.5 m</span>: <span class="ltr">M₁M₃ = 4 cm</span> و <span class="ltr">M₃M₅ = 8 cm</span> و <span class="ltr">M₅M₇ = 12 cm</span>. احسب <span class="ltr">v₂</span> و <span class="ltr">v₄</span> و <span class="ltr">v₆</span>.</p>
              <p><span class="ltr">v₂ = (4×0.5)/0.2 = 10 m/s</span> و <span class="ltr">v₄ = (8×0.5)/0.2 = 20 m/s</span> و <span class="ltr">v₆ = (12×0.5)/0.2 = 30 m/s</span>. بما أنّ <span class="ltr">Δv₃ = Δv₅ = 10 m/s</span> ⇒ حركة مستقيمة متسارعة بانتظام تخضع لقوة ثابتة في جهة الحركة.</p>
            """,
            "mistakes_html": "<strong>تنبيه:</strong> لا تنسَ التحويل بالسلم والقسمة على <span class='ltr'>2τ</span> عند حساب السرعة اللحظية <span class='ltr'>vᵢ</span>.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "تتحرك سيارة بسرعة ثابتة <span class='ltr'>72 km/h</span> على طريق مستقيم أفقي. حوّل السرعة إلى <span class='ltr'>m/s</span> واستنتج محصلة القوى.", "hint": "اقسم على <span class='ltr'>3.6</span>.", "solution": "<span class='ltr'>72 / 3.6 = 20 m/s</span>. الحركة مستقيمة منتظمة إذن <span class='ltr'>ΣF⃗ = 0⃗</span> حسب مبدأ العطالة.", "rule": "km/h ÷ 3.6 = m/s.", "common_error": "الضرب في 3.6 بدل القسمة."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ما اتجاه القوة المؤثرة في جسم يتحرك حركة دائرية منتظمة؟", "hint": "تأمل منحى تغير شعاع السرعة <span class='ltr'>Δv⃗</span>.", "solution": "القوة موجّهة دوماً نحو مركز المسار الدائري (قوة جاذبة مركزية).", "rule": "القوة دوماً في نفس جهة Δv⃗.", "common_error": "الظن أنّ القوة مماسية للمسار."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "في تسجيل متعاقب (<span class='ltr'>τ=0.04 s</span>، السلم <span class='ltr'>1 cm → 0.2 m</span>): <span class='ltr'>M₀M₂ = 2.4 cm</span>. احسب <span class='ltr'>v₁</span>.", "hint": "<span class='ltr'>2τ = 0.08 s</span>.", "solution": "<span class='ltr'>v₁ = (2.4 × 0.2) / 0.08 = 6 m/s</span>.", "rule": "vᵢ = d / (2τ).", "common_error": "القسمة على τ فقط."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "إذا توقف الجسم فجأة عن التأثر بأي قوة وهو يتحرك بسرعة <span class='ltr'>5 m/s</span>، كيف يواصل حركته نظرياً؟", "hint": "طبّق مبدأ العطالة.", "solution": "يواصل حركته بحركة <strong>مستقيمة منتظمة</strong> وبنفس السرعة <span class='ltr'>5 m/s</span>.", "rule": "غياب القوى لا يوقف الجسم بل يحفظ سرعته.", "common_error": "القول إنه يتوقف فوراً."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "قذيفة تُطلق أفقياً من ارتفاع <span class='ltr'>h</span> بسرعة <span class='ltr'>v₀ = 10 m/s</span>. قارن بين <span class='ltr'>v_x</span> و <span class='ltr'>v_y</span> أثناء السقوط.", "hint": "ما القوة المؤثرة أفقياً؟ وما القوة شاقولياً؟", "solution": "أفقياً لا توجد قوة إذن <span class='ltr'>v_x = 10 m/s</span> ثابتة؛ شاقولياً يؤثر الثقل <span class='ltr'>P⃗</span> نحو الأسفل فتزداد <span class='ltr'>v_y</span> بانتظام.", "rule": "الحركة المنحنية للقذيفة محصلة حركتين مستقلتين.", "common_error": "جعل v_x تتناقص مع الزمن في غياب الاحتكاك."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "انطلق جسم من السكون فبلغت سرعته <span class='ltr'>v₂ = 4 m/s</span> و <span class='ltr'>v₄ = 8 m/s</span> و <span class='ltr'>v₆ = 12 m/s</span> (<span class='ltr'>τ = 0.1 s</span>). احسب <span class='ltr'>Δv₃</span> و <span class='ltr'>Δv₅</span> واستنتج هل القوة ثابتة.", "hint": "<span class='ltr'>Δv₃ = v₄ − v₂</span> و <span class='ltr'>Δv₅ = v₆ − v₄</span>.", "solution": "<span class='ltr'>Δv₃ = 8 − 4 = 4 m/s</span> و <span class='ltr'>Δv₅ = 12 − 8 = 4 m/s</span>. القيمتان متساويتان خلال مدّتين متساويتين، والحركة مستقيمة، إذن القوة ثابتة خلال هذه المدّة.", "rule": "Δv ثابت ⇔ القوة ثابتة.", "common_error": "الخلط بين v و Δv."}
            ],
            "quiz": [
                {"q": "إذا كانت <span class='ltr'>Δv⃗ = 0⃗</span> فإنّ الحركة:", "options": ["دائرية منتظمة", "مستقيمة منتظمة أو سكون", "متسارعة", "منحنية"], "answer": 1},
                {"q": "في القذيفة (بإهمال الهواء)، المركبة الأفقية للسرعة <span class='ltr'>v_x</span>:", "options": ["تزداد", "تنقص", "تبقى ثابتة", "تنعدم"], "answer": 2},
                {"q": "وحدة <span class='ltr'>72 km/h</span> بالمتر/ثانية هي:", "options": ["20 m/s", "259.2 m/s", "10 m/s", "36 m/s"], "answer": 0},
                {"q": "في الحركة الدائرية المنتظمة، القوة المطبقة:", "options": ["معدومة", "مماسية", "مركزية (نحو المركز)", "نحو الخارج"], "answer": 2}
            ]
        },
        {
            "title": "من المجهري إلى العياني: كمية المادة (المول) والكتلة المولية",
            "step1_html": """
              <p><strong>الهدف:</strong> حساب كمية المادة <span class="ltr">n</span> لمادة صلبة/سائلة أو غازية والربط مع عدد الأفراد الكيميائية <span class="ltr">N</span>.</p>
              <div class="formula">n = m / M &nbsp;|&nbsp; n = N / N_A &nbsp;|&nbsp; n = V_g / V_m &nbsp;|&nbsp; d = M / 29</div>
              <ul>
                <li><span class="ltr">N_A = 6.02 × 10²³ mol⁻¹</span>، و <span class="ltr">V_m = 22.4 L/mol</span> في الشروط النظامية.</li>
                <li>كثافة غاز بالنسبة للهواء: <span class="ltr">d = M(غاز) / 29</span>.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> احسب كمية المادة في <span class="ltr">9 g</span> من <span class="ltr">H₂O</span> (<span class="ltr">H=1, O=16</span>).<br>
              <span class="ltr">M(H₂O) = 18 g/mol ⇒ n = 9 / 18 = 0.5 mol</span>.</p>
            """,
            "mistakes_html": "<strong>تذكّر:</strong> الكتلة <span class='ltr'>m</span> بالغرام، والحجم الغازي <span class='ltr'>V_g</span> باللتر.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "احسب <span class='ltr'>M(CO₂)</span> وكمية المادة في <span class='ltr'>22 g</span> منه (<span class='ltr'>C=12, O=16</span>).", "hint": "<span class='ltr'>12 + 2×16</span>.", "solution": "<span class='ltr'>M = 44 g/mol</span>، <span class='ltr'>n = 22/44 = 0.5 mol</span>.", "rule": "n = m/M.", "common_error": "نسيان ×2 للأكسجين."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "احسب كمية المادة في <span class='ltr'>5.6 L</span> من غاز في الشروط النظامية (<span class='ltr'>V_m = 22.4 L/mol</span>).", "hint": "<span class='ltr'>n = V_g / V_m</span>.", "solution": "<span class='ltr'>n = 5.6 / 22.4 = 0.25 mol</span>.", "rule": "n = V_g / V_m.", "common_error": "الضرب بدل القسمة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "احسب كثافة غاز البوتان <span class='ltr'>C₄H₁₀</span> بالنسبة للهواء (<span class='ltr'>C=12, H=1</span>).", "hint": "<span class='ltr'>d = M / 29</span>.", "solution": "<span class='ltr'>M = 4×12 + 10 = 58 g/mol</span>؛ <span class='ltr'>d = 58 / 29 = 2</span> (أثقل من الهواء).", "rule": "d = M / 29.", "common_error": "وضع وحدة للكثافة (الكثافة بدون وحدة)."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "احسب كتلة <span class='ltr'>0.4 mol</span> من الغلوكوز <span class='ltr'>C₆H₁₂O₆</span> (<span class='ltr'>M = 180 g/mol</span>).", "hint": "<span class='ltr'>m = n × M</span>.", "solution": "<span class='ltr'>m = 0.4 × 180 = 72 g</span>.", "rule": "m = n × M.", "common_error": "القسمة بدل الضرب."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "عيّنة من الأكسجين <span class='ltr'>O₂</span> تحتوي على <span class='ltr'>3.01 × 10²³</span> جزيء. احسب كمية مادتها ثم كتلتها (<span class='ltr'>O=16</span>).", "hint": "اقسم على <span class='ltr'>N_A = 6.02 × 10²³</span>.", "solution": "<span class='ltr'>n = (3.01×10²³)/(6.02×10²³) = 0.5 mol</span>. <span class='ltr'>M(O₂)=32 g/mol ⇒ m = 0.5 × 32 = 16 g</span>.", "rule": "الربط بين N و n و m.", "common_error": "استعمال M(O)=16 بدل M(O₂)=32."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "سائل الإيثانول كتلته الحجمية <span class='ltr'>ρ = 0.8 g/mL</span> و <span class='ltr'>M = 46 g/mol</span>. احسب كمية المادة في <span class='ltr'>115 mL</span> منه.", "hint": "احسب <span class='ltr'>m = ρ × V</span> أولاً.", "solution": "<span class='ltr'>m = 0.8 × 115 = 92 g</span> ⇒ <span class='ltr'>n = 92 / 46 = 2 mol</span>.", "rule": "للسوائل: m = ρ · V ثم n = m / M.", "common_error": "استعمال V_m للسوائل!"}
            ],
            "quiz": [
                {"q": "كمية المادة في <span class='ltr'>11.2 L</span> من غاز في الشروط النظامية:", "options": ["0.5 mol", "2 mol", "1 mol", "0.25 mol"], "answer": 0},
                {"q": "وحدة الكتلة المولية هي:", "options": ["mol/g", "g/mol", "mol/L", "g/L"], "answer": 1},
                {"q": "كثافة غاز بالنسبة للهواء تُحسب بـ:", "options": ["M × 29", "M / 29", "29 / M", "M / 22.4"], "answer": 1},
                {"q": "عدد أفوغادرو <span class='ltr'>N_A</span> يساوي تقريباً:", "options": ["6.02 × 10²³", "6.02 × 10⁻²³", "22.4", "8.314"], "answer": 0}
            ]
        },
        {
            "title": "التركيز المولي، قانون التمديد وقانون الغاز المثالي",
            "step1_html": """
              <p><strong>الهدف:</strong> حساب التركيز المولي <span class="ltr">C</span> والكتلي <span class="ltr">C_m</span>، تطبيق التمديد <span class="ltr">C₁V₁ = C₂V₂</span>، واستعمال <span class="ltr">PV = nRT</span>.</p>
              <div class="formula">C = n/V = C_m/M &nbsp;|&nbsp; C₁V₁ = C₂V₂ &nbsp;|&nbsp; C₀ = (10 · P · d) / M &nbsp;|&nbsp; PV = nRT</div>
            """,
            "step2_html": """
              <p><strong>مثال محلول:</strong> لتحضير <span class="ltr">100 mL</span> بتركيز <span class="ltr">0.1 mol/L</span> من محلول أم <span class="ltr">0.5 mol/L</span>:<br>
              <span class="ltr">V₁ = (0.1 × 100) / 0.5 = 20 mL</span> بالماصة العيارية في حوجلة <span class="ltr">100 mL</span> ثم نكمل بالماء المقطر.</p>
            """,
            "mistakes_html": "<strong>تنبيه:</strong> في <span class='ltr'>PV = nRT</span>: <span class='ltr'>P</span> بالباسكال، <span class='ltr'>V</span> بـ <span class='ltr'>m³</span> (<span class='ltr'>1 L = 10⁻³ m³</span>)، و <span class='ltr'>T(K) = θ + 273</span>.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "نذيب <span class='ltr'>0.2 mol</span> في <span class='ltr'>500 mL</span> ماء. احسب <span class='ltr'>C</span>.", "hint": "<span class='ltr'>500 mL = 0.5 L</span>.", "solution": "<span class='ltr'>C = 0.2 / 0.5 = 0.4 mol/L</span>.", "rule": "C = n/V (V باللتر).", "common_error": "القسمة على 500."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "محلول غلوكوز تركيزه الكتلي <span class='ltr'>C_m = 0.9 g/L</span> (<span class='ltr'>M = 180 g/mol</span>). احسب تركيزه المولي <span class='ltr'>C</span>.", "hint": "<span class='ltr'>C = C_m / M</span>.", "solution": "<span class='ltr'>C = 0.9 / 180 = 0.005 mol/L = 5 mmol/L</span>.", "rule": "C_m = C × M.", "common_error": "الضرب بدل القسمة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "مدّدنا <span class='ltr'>25 mL</span> من محلول <span class='ltr'>0.8 mol/L</span> ليصبح الحجم <span class='ltr'>200 mL</span>. احسب <span class='ltr'>C₂</span> ومعامل التمديد <span class='ltr'>F</span>.", "hint": "<span class='ltr'>F = V₂ / V₁</span>.", "solution": "<span class='ltr'>F = 200/25 = 8</span> ⇒ <span class='ltr'>C₂ = 0.8/8 = 0.1 mol/L</span>.", "rule": "n₁ = n₂ أثناء التمديد.", "common_error": "خلط حجم الماء المضاف بـ V₂."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "قارورة حمض تجاري <span class='ltr'>HCl</span>: <span class='ltr'>d = 1.2</span>، <span class='ltr'>p = 36%</span>، <span class='ltr'>M = 36.5 g/mol</span>. احسب تركيزه المولي <span class='ltr'>C₀</span>.", "hint": "<span class='ltr'>C₀ = (10 · p · d) / M</span>.", "solution": "<span class='ltr'>C₀ = (10 × 36 × 1.2) / 36.5 ≈ 11.84 mol/L</span>.", "rule": "قانون التركيز للمحلول التجاري.", "common_error": "نسيان العامل 10 في البسط."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "احسب الضغط <span class='ltr'>P</span> لـ <span class='ltr'>0.1 mol</span> غاز في <span class='ltr'>2.49 L</span> عند <span class='ltr'>27 °C</span> (<span class='ltr'>R = 8.314</span>).", "hint": "<span class='ltr'>T = 300 K</span> و <span class='ltr'>V = 2.49 × 10⁻³ m³</span>.", "solution": "<span class='ltr'>P = (0.1 × 8.314 × 300) / (2.49×10⁻³) ≈ 1.0 × 10⁵ Pa</span>.", "rule": "PV = nRT بالوحدات الدولية.", "common_error": "ترك V باللتر."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "احسب الحجم المولي <span class='ltr'>V_m</span> لغاز مثالي عند <span class='ltr'>20 °C</span> وضغط <span class='ltr'>1.2 bar = 1.2 × 10⁵ Pa</span>.", "hint": "<span class='ltr'>V_m = (R · T) / P</span> (بـ <span class='ltr'>m³/mol</span> ثم ×1000 للّتر).", "solution": "<span class='ltr'>T = 293 K</span>؛ <span class='ltr'>V_m = (8.314 × 293) / (1.2×10⁵) ≈ 0.0203 m³/mol = 20.3 L/mol</span>.", "rule": "الحجم المولي يتغير بتغير P و T.", "common_error": "افتراض V_m = 22.4 خارج الشروط النظامية."}
            ],
            "quiz": [
                {"q": "عند التمديد، كمية المادة للمذاب:", "options": ["تزداد", "تنقص", "تبقى محفوظة", "تنعدم"], "answer": 2},
                {"q": "درجة الحرارة <span class='ltr'>27 °C</span> بالكلفن تساوي:", "options": ["246 K", "300 K", "273 K", "327 K"], "answer": 1},
                {"q": "العلاقة بين التركيز المولي <span class='ltr'>C</span> والكتلي <span class='ltr'>C_m</span> هي:", "options": ["C_m = C · M", "C = C_m · M", "C_m = C / M", "C_m = C + M"], "answer": 0},
                {"q": "الزجاجية الأدق لأخذ حجم <span class='ltr'>10 mL</span> عند التمديد هي:", "options": ["كأس بيشر", "ماصة عيارية", "أنبوب اختبار", "قمع"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (UXlQVGRL.pdf — 2023/02/19)",
            "title": "الفرض 02 للفصل 02 في الفيزياء (1 ج م ع ت) — الغليسيمي، HCl التجاري والغاز المثالي",
            "body_html": "<p><strong>ت1:</strong> الغليسيمي الطبيعي <span class='ltr'>≤ 1.0 g/L</span>. شخص لديه غلوكوز <span class='ltr'>7 mmol/L</span> (<span class='ltr'>M=180 g/mol</span>). هل هو مصاب بالسكري؟<br><strong>ت2:</strong> قارورة <span class='ltr'>HCl</span>: <span class='ltr'>d=1.2, p=36%, M=36.5</span>. احسب <span class='ltr'>C₀</span> ثم التركيز بعد تمديده 10 مرات.<br><strong>ت3:</strong> قارورة <span class='ltr'>2 L</span> تحوي <span class='ltr'>O₂</span> عند <span class='ltr'>20 °C</span> و <span class='ltr'>1.2 bar</span>. احسب <span class='ltr'>V_m</span> و <span class='ltr'>n</span>.</p>",
            "solution_html": "<p><strong>ت1:</strong> <span class='ltr'>C_m = 0.007 × 180 = 1.26 g/L > 1.0 g/L</span> ⇒ نعم مصاب بارتفاع السكر.<br><strong>ت2:</strong> <span class='ltr'>C₀ = 11.84 mol/L</span>، بعد التمديد 10 مرات: <span class='ltr'>C' = 1.184 mol/L</span>.<br><strong>ت3:</strong> <span class='ltr'>V_m = 20.3 L/mol</span>، إذن <span class='ltr'>n = 2 / 20.3 ≈ 0.0985 mol</span>.</p>"
        },
        {
            "badge": "اختبار فصلي نموذجي شامل (ساعتان — 20 نقطة)",
            "title": "اختبار الفصل الثاني النموذجي — ميكانيك + كيمياء",
            "body_html": "<p><strong>ت1 (ميكانيك 10 ن):</strong> تسجيل متعاقب لقذيفة أفقية (<span class='ltr'>τ = 0.05 s</span>). <span class='ltr'>v_x = 8 m/s</span> ثابتة. فسّر ذلك وما طبيعة حركتها شاقولياً؟<br><strong>ت2 (كيمياء 10 ن):</strong> نذيب <span class='ltr'>4 g</span> من <span class='ltr'>NaOH</span> (<span class='ltr'>M = 40 g/mol</span>) في <span class='ltr'>500 mL</span> ماء. احسب <span class='ltr'>n</span> و <span class='ltr'>C</span> ثم الحجم اللازم أخذه لتحضير <span class='ltr'>100 mL</span> بتركيز <span class='ltr'>0.05 mol/L</span>.</p>",
            "solution_html": "<p><strong>ت1:</strong> أفقياً القوة معدومة فالحركة مستقيمة منتظمة؛ شاقولياً يخضع للثقل فالحركة متسارعة.<br><strong>ت2:</strong> <span class='ltr'>n = 4/40 = 0.1 mol</span>؛ <span class='ltr'>C = 0.1/0.5 = 0.2 mol/L</span>؛ <span class='ltr'>V₁ = (0.05×100)/0.2 = 25 mL</span>.</p>"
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
    "tagline_print": "الدرس الذكي (5 خطوات) + 18 تمريناً متدرّجاً + مواضيع DZExams + اختبار فصلي",
    "sources_note": "البرنامج الرسمي 1AS TCST T2 + مواضيع SNV TCST T2 (L2JiYTlw, RHAzaS9x, anZvQlds, WUMvSk9Q)",
    "chapters": [
        {
            "title": "تحويل الطاقة الكيميائية الكامنة: التنفس والتخمر",
            "step1_html": """
              <p><strong>الهدف:</strong> المقارنة الدقيقة بين التنفس (هدم كلي هوائي) والتخمر (هدم جزئي لاهوائي) وحساب المردود الطاقوي.</p>
              <div class="formula">التنفس: C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + طاقة كبيرة (2840 kJ)</div>
              <div class="formula">التخمر الكحولي: C₆H₁₂O₆ → 2 CO₂ + 2 C₂H₅OH + طاقة ضعيفة (120 kJ)</div>
            """,
            "step2_html": "<p><strong>منهجية التحليل والتفسير:</strong> في الوثائق التجريبية، صِف تغير المنحنى أولاً (يرتفع/ينخفض/يثبت) ثم قدّم السبب العلمي (استهلاك <span class='ltr'>O₂</span> أو تراكم حمض اللبن/الإيثانول).</p>",
            "mistakes_html": "<strong>خطأ شائع:</strong> الخلط بين التحليل (ماذا يحدث؟) والتفسير (لماذا يحدث؟).",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "قارن بين التنفس والتخمر من حيث: وجود <span class='ltr'>O₂</span>، نوع الهدم، والنواتج.", "hint": "الكلي ينتج مواد معدنية، الجزئي يترك مادة عضوية.", "solution": "التنفس: هوائي، هدم كلي، نواتج معدنية + طاقة كبيرة. التخمر: لاهوائي، هدم جزئي، <span class='ltr'>CO₂</span> + إيثانول + طاقة ضعيفة.", "rule": "التنفس يحرّر طاقة أكبر بكثير.", "common_error": "نسيان CO₂ في التخمر."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اذكر مؤشرين يدلان على حدوث التخمر الكحولي عند الخميرة.", "hint": "غاز يعكّر ماء الكلس + رائحة كحولية.", "solution": "انطلاق <span class='ltr'>CO₂</span> (يعكّر رائق الكلس) وتشكل الإيثانول.", "rule": "رائق الكلس يكشف عن CO₂.", "common_error": "القول إنّ الخميرة تمتص O₂ أثناء التخمر."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "لماذا يشعر الرياضي بتشنج عضلي أثناء جهد عنيف ونقص <span class='ltr'>O₂</span>؟", "hint": "تراكم ناتج التخمر اللبني.", "solution": "تلجأ العضلة إلى التخمر اللبني مما يؤدي إلى تراكم حمض اللبن المسبّب للتعب والتشنج.", "rule": "تخمر العضلة = تخمر لبني.", "common_error": "ذكر الإيثانول في العضلة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "في تجربة الخميرة، لماذا يتوقف النمو عند نفاد الغلوكوز رغم وجود <span class='ltr'>O₂</span>؟", "hint": "ما دور الغلوكوز؟", "solution": "الغلوكوز هو مادة الأيض (مصدر الكربون والطاقة)، وبنفاده تتوقف عملية التنفس وإنتاج الطاقة اللازمة للتكاثر.", "rule": "الركيزة العضوية ضرورية لإنتاج الطاقة.", "common_error": "الاكتفاء بذكر الأكسجين وحده."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "نضع <span class='ltr'>180 g</span> غلوكوز في وسطين (أ هوائي، ب لاهوائي). لماذا كتلة الخميرة في (أ) أكبر بـ 10 مرات من (ب)؟", "hint": "قارن بين 2840 kJ و 120 kJ.", "solution": "الهدم الكلي في (أ) يحرّر طاقة كبيرة للتكاثر، أمّا في (ب) فمعظم الطاقة تبقى مخزّنة في الإيثانول الناتج.", "rule": "النمو يتناسب طردياً مع الطاقة المتحررة.", "common_error": "إهمال مصير الطاقة المتبقية في الإيثانول."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "اقترح تجربة بسيطة تثبت أنّ البذور المنتشة تتنفس وتستهلك <span class='ltr'>O₂</span>.", "hint": "وعاء مغلق + بذور منتشة + رائق الكلس + مقياس O₂ أو أنبوب ملوّن.", "solution": "نضع بذوراً منتشة في حيز مغلق مع مسبار <span class='ltr'>O₂</span> ورائق الكلس: نلاحظ تناقص <span class='ltr'>O₂</span> وتعكر رائق الكلس، عكس البذور الجافة أو الميتة.", "rule": "التجربة الشاهدة ضرورية للإثبات العلمي.", "common_error": "نسيان الشاهد في البروتوكول التجريبي."}
            ],
            "quiz": [
                {"q": "الوسط اللاهوائي يعني غياب:", "options": ["CO₂", "O₂", "الماء", "الغلوكوز"], "answer": 1},
                {"q": "الناتج العضوي للتخمر الكحولي:", "options": ["حمض اللبن", "الإيثانول", "النشاء", "اليخضور"], "answer": 1},
                {"q": "المردود الطاقوي للتنفس مقارنة بالتخمر:", "options": ["أقل", "مساوٍ", "أكبر بكثير", "معدوم"], "answer": 2},
                {"q": "للكشف عن غاز CO₂ نستعمل:", "options": ["ماء اليود", "رائق الكلس", "محلول فهلنغ", "حمض الآزوت"], "answer": 1}
            ]
        },
        {
            "title": "التركيب الضوئي وتحويل الطاقة الضوئية إلى كيميائية",
            "step1_html": """
              <p><strong>الهدف:</strong> فهم آلية التركيب الضوئي، دور اليخضور (طيف الامتصاص وطيف النشاط)، الثغور الورقية، والعوامل المحددة للإنتاج الحيوي.</p>
              <div class="formula">6 CO₂ + 6 H₂O —(ضوء + يخضور)—→ C₆H₁₂O₆ + 6 O₂</div>
            """,
            "step2_html": "<p><strong>مثال محلول:</strong> عند تسليط ضوء أخضر فقط على نبات مائي، ينخفض انطلاق فقاعات <span class='ltr'>O₂</span>. التفسير: اليخضور يعكس الإشعاعات الخضراء ولا يمتصها، بينما يمتص أساساً الأحمر والأزرق/البنفسجي.</p>",
            "mistakes_html": "<strong>تنبيه:</strong> النبات يتنفس ليلاً ونهاراً، لكنه يركّب ضوئياً نهاراً فقط.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "اذكر الشروط الأربعة الأساسية للتركيب الضوئي.", "hint": "مادتان معدنيتان + عاملان.", "solution": "الضوء، اليخضور، <span class='ltr'>CO₂</span>، والماء والأملاح المعدنية.", "rule": "تغذية ذاتية = مادة معدنية ← مادة عضوية.", "common_error": "جعل O₂ شرطاً."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ما البنية المسؤولة عن امتصاص الماء والأملاح المعدنية؟ وعن دخول <span class='ltr'>CO₂</span>؟", "hint": "في الجذور وفي الأوراق.", "solution": "الأوبار الماصة (الماء والأملاح) والثغور الورقية (<span class='ltr'>CO₂</span> وطرح <span class='ltr'>O₂</span>).", "rule": "الأوبار للنسغ الناقص، الثغور للمبادلات الغازية.", "common_error": "الخلط بين الثغور والأوبار الماصة."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "تطابق طيف امتصاص اليخضور مع طيف نشاط التركيب الضوئي: ماذا تستنتج؟", "hint": "الإشعاعات الممتصة هي الفعالة.", "solution": "نستنتج أنّ اليخضور هو اللاقط الضوئي المسؤول عن امتصاص الإشعاعات الحمراء والبنفسجية الفعالة في التركيب الضوئي.", "rule": "تطابق الطيفين يثبت دور اليخضور.", "common_error": "القول إنّ الضوء الأخضر هو الأكثر فعالية."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "لماذا تغطي طبقة شمعية سميكة الورقة يقلل من إنتاجية القمح؟ (مقتبس من RHAzaS9x.pdf)", "hint": "تأثيرها على نفوذ الضوء وانسداد الثغور.", "solution": "تقلل نفوذ الإشعاعات الضوئية إلى اليخضور وتسدّ الثغور فتعيق دخول <span class='ltr'>CO₂</span>، مما يخفض شدة التركيب الضوئي والإنتاجية.", "rule": "إعاقة الضوء أو CO₂ تخفض التركيب الضوئي.", "common_error": "التركيز على الضوء وإغفال انسداد الثغور."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "في تجربة الشباك الملونة (Y1RrRW9O.pdf)، أعطت الشباك الحمراء أكبر كتلة جافة مقارنة بالصفراء والرمادية. فسر ذلك.", "hint": "اربط بلون الضوء النافذ وامتصاص اليخضور.", "solution": "الشباك الحمراء تسمح بمرور الإشعاعات الحمراء التي يمتصها اليخضور بقوة، فتزداد شدة التركيب الضوئي وتراكم الكتلة الحيوية.", "rule": "التركيب الضوئي مصدر الكتلة الحيوية.", "common_error": "الظن أنّ الشباك الحمراء ترفع الحرارة فقط."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "كيف نرفع مردود سلالة قمح غير مقاومة للجفاف بالتهجين والانتقاء؟", "hint": "التهجين بين سلالتين مرغوبتين.", "solution": "نهجّن بين سلالة غزيرة الإنتاج وسلالة مقاومة للجفاف، ثم ننتقي السلالة الهجينة التي تجمع الصفتين ونكثرها باللمة.", "rule": "تحسين الإنتاج يجمع العوامل الترابية/المناخية والوراثية.", "common_error": "نسيان خطوة الانتقاء بعد التهجين."}
            ],
            "quiz": [
                {"q": "الإشعاعات الأكثر فعالية في التركيب الضوئي:", "options": ["الخضراء", "الحمراء والزرقاء/البنفسجية", "تحت الحمراء", "الصفراء"], "answer": 1},
                {"q": "تنفذ الغازات <span class='ltr'>CO₂/O₂</span> عبر:", "options": ["الأوبار الماصة", "الثغور الورقية", "اللحاء", "الأوعية الخشبية"], "answer": 1},
                {"q": "يتلون النشاء مع ماء اليود باللون:", "options": ["الأحمر الآجوري", "الأزرق البنفسجي", "الأصفر", "الأخضر"], "answer": 1},
                {"q": "النسغ الكامل الغني بالمواد العضوية ينتقل عبر:", "options": ["الأوعية الخشبية", "الأوعية اللحائية", "الأوبار الماصة", "البشرة"], "answer": 1}
            ]
        },
        {
            "title": "التحكم العصبي والهرموني في الوتيرة القلبية والتنفسية",
            "step1_html": """
              <p><strong>الهدف:</strong> فهم عمل البصلة السيسائية، الأعصاب الودية وقرب الودية، والأدرينالين في تكييف الوتيرة القلبية والتنفسية.</p>
              <ul>
                <li><strong>المعصّب الودي:</strong> يسرّع القلب أثناء الجهد. <strong>المعصّب قرب الودي (العصب X):</strong> يبطّئ القلب أثناء الراحة.</li>
                <li><strong>الأدرينالين:</strong> هرمون تفرزه الكظرية في الدم عند الانفعال أو الجهد فيسرّع الوتيرتين.</li>
              </ul>
            """,
            "step2_html": "<p><strong>مثال محلول:</strong> عند قطع العصب (X) يرتفع النبض من 70 إلى 110 نبضة/دقيقة ⇒ العصب (X) يمارس كبحاً وتبطيئاً دائماً للقلب في الراحة.</p>",
            "mistakes_html": "<strong>تذكّر:</strong> النسيج العقدي يولّد النبض ذاتياً، والأعصاب تعدّله فقط.",
            "exercises": [
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ما دور العصب الودي والعصب قرب الودي (X)؟", "hint": "تأثير متضاد.", "solution": "الودي يسرّع النبض، وقرب الودي (X) يبطّئه.", "rule": "تنظيم عصبي مزدوج.", "common_error": "عكس الدورين."},
                {"level": "easy", "level_label": "سهل 🟢", "prompt": "ما اسم المركز العصبي المنظّم للوتيرة القلبية والتنفسية؟", "hint": "في الدماغ الخلفي.", "solution": "البصلة السيسائية.", "rule": "البصلة السيسائية مركز إعاشي.", "common_error": "ذكر المخيخ."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "فسّر ارتفاع التدفق الدموي والوتيرة التنفسية أثناء الركض.", "hint": "حاجة العضلة لـ O₂ والغلوكوز.", "solution": "لتزويد العضلات بـ <span class='ltr'>O₂</span> والغلوكوز لإنتاج الطاقة، وطرح <span class='ltr'>CO₂</span> الزائد.", "rule": "التنسيق القلبي-التنفسي يلبّي حاجة العضلة.", "common_error": "إهمال طرح CO₂."},
                {"level": "med", "level_label": "متوسط 🟡", "prompt": "عند حقن الأدرينالين في الدم، كيف تتغير الوتيرة القلبية؟", "hint": "هرمون التنبيه والطوارئ.", "solution": "ترتفع الوتيرة القلبية والتنفسية بسرعة.", "rule": "التنظيم الهرموني يآزر الودي.", "common_error": "القول إنه يبطّئ القلب."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "احسب التدفق القلبي (<span class='ltr'>Qc = Fc × Vs</span>) إذا كان <span class='ltr'>Fc = 75 نبضة/د</span> وحجم الضربة <span class='ltr'>Vs = 70 mL</span>.", "hint": "اضرب ثم حوّل إلى اللتر/دقيقة.", "solution": "<span class='ltr'>Qc = 75 × 70 = 5250 mL/min = 5.25 L/min</span>.", "rule": "التدفق القلبي = الوتيرة × حجم الضربة.", "common_error": "نسيان التحويل للتر."},
                {"level": "hard", "level_label": "متقدّم 🔴", "prompt": "لماذا يستمر قلب معزول موضوع في سائل فيزيولوجي في النبض دون أعصاب؟", "hint": "الحركة الذاتية للقلب.", "solution": "لأنّ القلب يتميز بحركة ذاتية بفضل النسيج العقدي؛ ودور الأعصاب هو تعديل الوتيرة فقط.", "rule": "القلب ذاتي الحركة.", "common_error": "الظن أنّ البصلة السيسائية هي من ينشئ النبض."}
            ],
            "quiz": [
                {"q": "المركز المنظم للوتيرة القلبية والتنفسية:", "options": ["المخيخ", "البصلة السيسائية", "النخاع الشوكي", "العين"], "answer": 1},
                {"q": "العصب الذي يبطّئ ضربات القلب:", "options": ["الودي", "قرب الودي (X)", "الوركي", "البصري"], "answer": 1},
                {"q": "هرمون الأدرينالين تفرزه:", "options": ["البنكرياس", "الغدة الكظرية", "الغدة الدرقية", "الكبد"], "answer": 1},
                {"q": "التدفق القلبي يساوي:", "options": ["Fc + Vs", "Fc × Vs", "Fc / Vs", "Vs / Fc"], "answer": 1}
            ]
        }
    ],
    "evaluations": [
        {
            "badge": "موضوع DZExams موثّق (L2JiYTlw.pdf)",
            "title": "فرض الفصل الثاني — تأثير نترات الألمنيوم على التركيب الضوئي",
            "body_html": "<p>تم تزويد نبات بتراكيز متزايدة من نترات الألمنيوم، فلوحظ تناقص انطلاق <span class='ltr'>O₂</span> وتناقص الامتصاص الجذري ودمج <span class='ltr'>CO₂</span>. اقترح فرضيتين لتفسير نقص اصطناع المادة العضوية.</p>",
            "solution_html": "<p>الفرضية 1: نترات الألمنيوم تثبّط الامتصاص الجذري للماء والأملاح المعدنية. الفرضية 2: تثبّط دمج <span class='ltr'>CO₂</span> في المادة العضوية على مستوى الصانعات الخضراء.</p>"
        },
        {
            "badge": "اختبار فصلي نموذجي شامل (ساعتان — 20 نقطة)",
            "title": "اختبار الفصل الثاني النموذجي في علوم الطبيعة والحياة",
            "body_html": "<p><strong>التمرين 1 (10 ن):</strong> قارن بين نمو الخميرة في وسط هوائي ووسط لاهوائي.<br><strong>التمرين 2 (10 ن):</strong> فسر لماذا ترتفع وتيرة القلب والتنفس أثناء سباق الجري وما دور البصلة السيسائية والأدرينالين.</p>",
            "solution_html": "<p><strong>ت1:</strong> الهدم الكلي في الوسط الهوائي ينتج طاقة عالية تسمح بتكاثر أسرع؛ اللاهوائي ينتج طاقة ضعيفة لبقاء طاقة في الإيثانول.<br><strong>ت2:</strong> البصلة السيسائية ترسل رسائل ودية مسرّعة مع إفراز الأدرينالين لتلبية حاجة العضلات للغلوكوز و<span class='ltr'>O₂</span>.</p>"
        }
    ]
}

if __name__ == "__main__":
    from ryan_1as_perseverance import apply_perseverance_updates
    specs = {s["slug"]: s for s in (MATHS_SPEC, PHYSIQUE_SPEC, SNV_SPEC)}
    for spec in specs.values():
        if spec["slug"] in DEEP_GUIDES:
            for ch, g in zip(spec["chapters"], DEEP_GUIDES[spec["slug"]]):
                ch["step1_html"] = g["step1_html"]
                ch["step2_html"] = g["step2_html"]
        for ev in spec["evaluations"]:
            if ev.get("authentic") is None:
                ev["authentic"] = ("DZExams" in ev["badge"])
    apply_perseverance_updates(specs)
    for spec in specs.values():
        res = build_subject(spec)
        print("BUILT:", res)
