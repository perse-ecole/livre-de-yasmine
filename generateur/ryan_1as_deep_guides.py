"""Contenus pédagogiques approfondis (Cours particulier : prérequis, explications simples, schémas SVG, exemples résolus)."""

DEEP_GUIDES = {
    "physique": [
        # Ch 1: Mécanique
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> مفهوم السرعة المتوسطة (<span class="ltr">v = d / t</span>)، المرجع الأرضي، وتمثيل الشعاع (المبدأ، الحامل، الجهة، الطويلة).</p>
              <p><strong>الفكرة الأساسية بكلمات بسيطة:</strong> تخيّل كرة تتدحرج على جليد أملس تماماً؛ لماذا تواصل حركتها دون أن يدفعها أحد؟ لأنّه لا توجد قوة توقفها! على عكس الاعتقاد الشائع، <strong>القوة لا تصنع الحركة، بل تُغيّر السرعة</strong> (إمّا قيمتها بالزيادة أو النقصان، وإمّا اتجاهها في المسار المنحني).</p>
              <div class="formula">vᵢ = (Mᵢ₋₁Mᵢ₊₁ · السلم) / (2τ) &nbsp;|&nbsp; Δv⃗(Mᵢ) = v⃗(Mᵢ₊₁) − v⃗(Mᵢ₋₁) &nbsp;|&nbsp; ΣF⃗ = 0⃗ ⇔ Δv⃗ = 0⃗</div>
              <div class="svg-wrap">
                <svg width="460" height="125" viewBox="0 0 460 125" xmlns="http://www.w3.org/2000/svg">
                  <rect x="6" y="8" width="140" height="108" rx="8" fill="#f8fafc" stroke="#334155"/>
                  <text x="76" y="26" text-anchor="middle" font-size="11" font-weight="bold">مستقيمة منتظمة</text>
                  <line x1="20" y1="62" x2="130" y2="62" stroke="#111" stroke-width="1.5"/>
                  <circle cx="32" cy="62" r="3" fill="#111"/><circle cx="62" cy="62" r="3" fill="#111"/><circle cx="92" cy="62" r="3" fill="#111"/><circle cx="122" cy="62" r="3" fill="#111"/>
                  <text x="76" y="96" text-anchor="middle" font-size="10">مسافات متساوية ⇐ ΣF = 0</text>
                  <rect x="160" y="8" width="140" height="108" rx="8" fill="#f8fafc" stroke="#334155"/>
                  <text x="230" y="26" text-anchor="middle" font-size="11" font-weight="bold">دائرية منتظمة</text>
                  <circle cx="230" cy="64" r="24" fill="none" stroke="#111" stroke-width="1.5"/>
                  <line x1="230" y1="40" x2="230" y2="60" stroke="#dc2626" stroke-width="2"/>
                  <polygon points="226,56 234,56 230,63" fill="#dc2626"/>
                  <text x="230" y="106" text-anchor="middle" font-size="10">القوة نحو المركز (جاذبة)</text>
                  <rect x="314" y="8" width="140" height="108" rx="8" fill="#f8fafc" stroke="#334155"/>
                  <text x="384" y="26" text-anchor="middle" font-size="11" font-weight="bold">حركة القذيفة</text>
                  <path d="M 330 85 Q 384 30 438 85" fill="none" stroke="#111" stroke-width="1.8"/>
                  <line x1="384" y1="57" x2="384" y2="82" stroke="#dc2626" stroke-width="2"/>
                  <polygon points="380,78 388,78 384,85" fill="#dc2626"/>
                  <text x="384" y="106" text-anchor="middle" font-size="10">أفقياً منتظمة / شاقولياً P⃗</text>
                </svg>
              </div>
              <ul>
                <li><strong>خصائص شعاع القوة <span class="ltr">F⃗</span>:</strong> له نفس حامل واتجاه شعاع تغير السرعة <span class="ltr">Δv⃗</span>.</li>
                <li><strong>في القذيفة (بإهمال الهواء):</strong> أفقياً لا توجد قوة إذن <span class="ltr">v_x</span> ثابتة؛ شاقولياً يخضع الجسم لثقله <span class="ltr">P⃗</span> فقط فتتغير <span class="ltr">v_y</span> بانتظام.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>المثال 1 (حساب السرعة من التصوير المتعاقب):</strong> سجّلنا مواضع كرية كل <span class="ltr">τ = 0.05 s</span> بسلم <span class="ltr">1 cm ↔ 0.1 m</span>. وجدنا <span class="ltr">M₁M₃ = 3.0 cm</span> و <span class="ltr">M₃M₅ = 5.0 cm</span> و <span class="ltr">M₅M₇ = 7.0 cm</span>.</p>
              <p>• <strong>لماذا نضرب في السلم أولاً؟</strong> لأنّ <span class="ltr">3.0 cm</span> هي مسافة على الورقة وليست المسافة الحقيقية! <span class="ltr">d₁ = 3.0 × 0.1 = 0.30 m</span>.<br>
              • <strong>لماذا نقسم على <span class="ltr">2τ</span>؟</strong> لأنّ بين <span class="ltr">M₁</span> و <span class="ltr">M₃</span> فترتين زمنيتين (<span class="ltr">2 × 0.05 = 0.10 s</span>):<br>
              <span class="ltr">v₂ = 0.30 / 0.10 = 3.0 m/s</span>، وبالمثل <span class="ltr">v₄ = (5.0 × 0.1) / 0.10 = 5.0 m/s</span> و <span class="ltr">v₆ = 7.0 m/s</span>.<br>
              • <strong>الاستنتاج:</strong> <span class="ltr">v₄ > v₂</span> على مسار مستقيم ⇒ حركة مستقيمة متسارعة، تخضع لقوة ثابتة في جهة الحركة (<span class="ltr">Δv₃ = 5 − 3 = 2 m/s</span> و <span class="ltr">Δv₅ = 7 − 5 = 2 m/s</span>).</p>
              <p><strong>المثال 2 (تحليل حركة القذيفة — نموذج DZExams YkxZ):</strong> قذفت دراجة/كرة أفقياً من حافة ارتفاع بسرعة <span class="ltr">v₀ = 12 m/s</span>. في غياب الاحتكاك: <span class="ltr">v_x(t) = 12 m/s</span> تبقى ثابتة حتى الوصول للأرض، بينما <span class="ltr">v_y</span> تبدأ من 0 وتزداد نحو الأسفل بفعل الثقل <span class="ltr">P⃗</span>.</p>
            """
        },
        # Ch 2: La mole
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> رمز الذرة والجزيء، النسب المئوية والكسور العشرية، واستعمال القوى العشرية (<span class="ltr">10²³</span>).</p>
              <p><strong>لماذا اخترع الكيميائيون «المول»؟</strong> الذرات صغيرة جداً لدرجة لا يمكن عدّها بالواحدة! مثلما يشتري التاجر البيض بـ«الصندوق» (30 بيضة) أو الورق بـ«الرزمة» (500 ورقة)، يعدّ الكيميائي الذرات والجزيئات بـ«<strong>المول</strong>» حيث يحتوي كل 1 مول على <span class="ltr">N_A = 6.02 × 10²³</span> فرداً كيميائياً.</p>
              <div class="formula">n = m / M &nbsp;|&nbsp; n = N / N_A &nbsp;|&nbsp; n = V_g / V_m &nbsp;|&nbsp; n = (ρ · V) / M (للسوائل)</div>
              <table class="data-table">
                <tr><th>الحالة الفيزيائية</th><th>القانون الأنسب</th><th>وحدات يجب الانتباه إليها</th></tr>
                <tr><td>مادة صلبة (كتلة <span class="ltr">m</span>)</td><td><span class="ltr">n = m / M</span></td><td><span class="ltr">m</span> بالغرام (<span class="ltr">g</span>)، <span class="ltr">M</span> بـ <span class="ltr">g/mol</span></td></tr>
                <tr><td>مادة سائلة (حجم <span class="ltr">V</span> وكثافة)</td><td><span class="ltr">m = ρ · V</span> ثم <span class="ltr">n = m / M</span></td><td>توحيد وحدة الحجم بين <span class="ltr">ρ</span> و <span class="ltr">V</span></td></tr>
                <tr><td>غاز (في شروط معينة)</td><td><span class="ltr">n = V_g / V_m</span></td><td><span class="ltr">V_g</span> باللتر، <span class="ltr">V_m = 22.4 L/mol</span> في الشروط النظامية</td></tr>
              </table>
            """,
            "step2_html": """
              <p><strong>المثال 1 (صلب):</strong> احسب كمية المادة وعدد الجزيئات في <span class="ltr">9 g</span> ماء <span class="ltr">H₂O</span> (<span class="ltr">H=1, O=16</span>).<br>
              1) نحسب الكتلة المولية أولاً: <span class="ltr">M(H₂O) = 2(1) + 16 = 18 g/mol</span>.<br>
              2) كمية المادة: <span class="ltr">n = 9 / 18 = 0.5 mol</span>.<br>
              3) عدد الجزيئات: <span class="ltr">N = n × N_A = 0.5 × 6.02 × 10²³ = 3.01 × 10²³</span> جزيء.</p>
              <p><strong>المثال 2 (سائل):</strong> عيّنة إيثانول <span class="ltr">C₂H₅OH</span> حجمها <span class="ltr">V = 57.5 mL</span> وكتلتها الحجمية <span class="ltr">ρ = 0.8 g/mL</span> (<span class="ltr">M = 46 g/mol</span>).<br>
              • <strong>فخ شائع:</strong> لا تستعمل <span class="ltr">V_m = 22.4</span> لأنّ الإيثانول سائل وليس غازاً! نحسب كتلته أولاً: <span class="ltr">m = 0.8 × 57.5 = 46 g</span> ثم <span class="ltr">n = 46 / 46 = 1 mol</span>.</p>
            """
        },
        # Ch 3: Concentration, dilution, gaz parfait
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> حساب كمية المادة <span class="ltr">n = m / M</span>، والتحويل بين <span class="ltr">mL</span> و <span class="ltr">L</span> و <span class="ltr">m³</span>.</p>
              <p><strong>الفهم الحدسي للتركيز والتمديد:</strong> إذا أذبت ملعقة سكر في كأس ماء، ثم أضفت نفس كمية الماء المقطر، هل تغيّر عدد حبيبات السكر؟ <strong>لا!</strong> كمية المادة <span class="ltr">n</span> تبقى ثابتة تماماً، لكن الحجم تضاعف فينخفض التركيز إلى النصف. هذا هو جوهر قانون التمديد <span class="ltr">C₁V₁ = C₂V₂</span>.</p>
              <div class="formula">C = n / V &nbsp;|&nbsp; C_m = m / V = C · M &nbsp;|&nbsp; C₁ · V₁ = C₂ · V₂ &nbsp;|&nbsp; C₀ = (10 · P · d) / M &nbsp;|&nbsp; PV = nRT</div>
            """,
            "step2_html": """
              <p><strong>المثال 1 (البروتوكول التجريبي للتمديد):</strong> لتحضير <span class="ltr">V₂ = 100 mL</span> بتركيز <span class="ltr">C₂ = 0.1 mol/L</span> من محلول أم <span class="ltr">C₁ = 0.5 mol/L</span>:<br>
              1) نحسب الحجم الواجب أخذه: <span class="ltr">V₁ = (C₂V₂)/C₁ = (0.1×100)/0.5 = 20 mL</span>.<br>
              2) <strong>الخطوات العملية:</strong> نأخذ <span class="ltr">20 mL</span> بماصّة عيارية مزوّدة بإجاصة مصّ، نفرغها في حوجلة عيارية سعتها <span class="ltr">100 mL</span>، نضيف الماء المقطر مع الرجّ ثم نكمل حتى خط العيار.</p>
              <p><strong>المثال 2 (الغاز المثالي — نموذج DZExams UXlQVGRL):</strong> قارورة <span class="ltr">V = 2 L</span> فيها <span class="ltr">O₂</span> عند <span class="ltr">20 °C</span> وضغط <span class="ltr">1.2 bar</span>. نحول الوحدات الدولية أولاً: <span class="ltr">T = 20 + 273 = 293 K</span>، <span class="ltr">P = 1.2 × 10⁵ Pa</span>، <span class="ltr">V = 2 × 10⁻³ m³</span>، ثم نطبق <span class="ltr">n = PV / (RT)</span>.</p>
            """
        }
    ],
    "sciences": [
        # Ch 1: Respiration & Fermentation
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> التغذية والهضم في المتوسط، الغلوكوز كمصدر للطاقة، والكشف عن <span class="ltr">CO₂</span> برائق الكلس.</p>
              <p><strong>الشرح المبسط:</strong> كل خلية حية تشبه محركاً يحتاج إلى وقود (الغلوكوز) لإنتاج الطاقة القابلة للاستعمال. إذا توفر الأكسجين (<span class="ltr">O₂</span>)، تحرق الخلية الغلوكوز <strong>كلياً</strong> (التنفس) وتستخرج كل طاقته. إذا غاب <span class="ltr">O₂</span>، تكتفي الخلية بتفكيكه <strong>جزئياً</strong> (التخمر) فتستخرج طاقة قليلة وتترك الباقي محبوساً في الإيثانول أو حمض اللبن.</p>
              <div class="formula">التنفس (هدم كلي): C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + 2840 kJ</div>
              <div class="formula">التخمر الكحولي (هدم جزئي): C₆H₁₂O₆ → 2 CO₂ + 2 C₂H₅OH + 120 kJ</div>
            """,
            "step2_html": """
              <p><strong>المثال 1 (منهجية استغلال وثيقة — WgsM.pdf):</strong> يعطي جدول قياسات لخميرة في وسطين (1: هوائي، 2: لاهوائي): في (1) استهلكت 100% من الغلوكوز وتضاعفت الكتلة الحيوية 8 مرات؛ في (2) استهلكت نفس الكمية لكن الكتلة تضاعفت مرتين فقط مع تشكل الإيثانول.<br>
              • <strong>التحليل:</strong> نصف الأرقام في كل وسط.<br>
              • <strong>التفسير:</strong> في الوسط الهوائي، الهدم الكلي حرر طاقة كبيرة سمحت بانقسام سريع للخلايا؛ في اللاهوائي، الهدم الجزئي حرر طاقة ضعيفة وبقيت بقية الطاقة الكيميائية الكامنة في جزيئات الإيثانول.</p>
            """
        },
        # Ch 2: Photosynthèse
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> النسغ الناقص (ماء + أملاح) والنسغ الكامل، وأنسجة الورقة والجذر.</p>
              <p><strong>كيف يصنع النبات غذاءه من الهواء والماء؟</strong> النبات «كائن ذاتي التغذية»: يمتص الجذر الماء والأملاح عبر <strong>الأوبار الماصة</strong> فتصعد في <strong>الأوعية الخشبية</strong> نحو الورقة. في الورقة، يدخل <span class="ltr">CO₂</span> عبر <strong>الثغور</strong>، ويلتقط <strong>اليخضور</strong> داخل الصانعات الخضراء الطاقة الضوئية ليحول المادة المعدنية إلى غلوكوز ونشاء!</p>
              <div class="svg-wrap">
                <svg width="450" height="110" viewBox="0 0 450 110" xmlns="http://www.w3.org/2000/svg">
                  <rect x="10" y="15" width="120" height="80" rx="8" fill="#f8fafc" stroke="#111"/>
                  <text x="70" y="42" text-anchor="middle" font-size="11" font-weight="bold">الضوء + اليخضور</text>
                  <text x="70" y="65" text-anchor="middle" font-size="10">طيف أحمر وأزرق</text>
                  <line x1="130" y1="55" x2="165" y2="55" stroke="#111" stroke-width="2"/>
                  <polygon points="160,50 160,60 168,55" fill="#111"/>
                  <rect x="170" y="15" width="130" height="80" rx="8" fill="#f1f5f9" stroke="#111"/>
                  <text x="235" y="42" text-anchor="middle" font-size="11" font-weight="bold">الصانعة الخضراء</text>
                  <text x="235" y="62" text-anchor="middle" font-size="10">CO₂ (ثغور) + H₂O (أوبار)</text>
                  <line x1="300" y1="55" x2="335" y2="55" stroke="#111" stroke-width="2"/>
                  <polygon points="330,50 330,60 338,55" fill="#111"/>
                  <rect x="340" y="15" width="100" height="80" rx="8" fill="#f8fafc" stroke="#111"/>
                  <text x="390" y="45" text-anchor="middle" font-size="11" font-weight="bold">مادة عضوية</text>
                  <text x="390" y="66" text-anchor="middle" font-size="10">غلوكوز/نشاء + O₂</text>
                </svg>
              </div>
            """,
            "step2_html": """
              <p><strong>المثال 1 (منهجية الفرضيات — L2JiYTlw.pdf):</strong> عند إضافة نترات الألمنيوم للتربة، تنخفض كمية <span class="ltr">O₂</span> المنطلقة وينخفض الامتصاص الجذري ودمج <span class="ltr">CO₂</span>.<br>
              • <strong>كيف أصوغ فرضيتين صحيحتين؟</strong> انظر للمتغيرات المقاسة في الشكل (ب): نلاحظ انخفاض الامتصاص الجذري وانخفاض دمج <span class="ltr">CO₂</span>، إذن:<br>
              - الفرضية 1: يثبط نترات الألمنيوم امتصاص الماء والأملاح من الجذور.<br>
              - الفرضية 2: يثبط دمج <span class="ltr">CO₂</span> في المادة العضوية على مستوى الورقة.</p>
            """
        },
        # Ch 3: Régulation
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> مكونات الجهاز العصبي (مراكز + أعصاب)، ودور الدم في نقل الغازات والمغذيات.</p>
              <p><strong>كيف يتكيّف قلبك ورئتاك تلقائياً عند الجري؟</strong> القلب ينبض وحده بفضل نسيجه العقدي، لكن أثناء الجري تحتاج العضلات إلى كمية أكبر من <span class="ltr">O₂</span> والغلوكوز. تلتقط المستقبلات هذا التغير وتنبه <strong>البصلة السيسائية</strong> التي تنشط <strong>العصب الودي</strong> (مسرّع) وتكبح <strong>العصب قرب الودي X</strong> (مبطّئ)، كما تفرز الكظرية هرمون <strong>الأدرينالين</strong> في الدم.</p>
              <div class="formula">التدفق القلبي Qc = Fc (الوتيرة القلبية) × Vs (حجم الضربة)</div>
            """,
            "step2_html": """
              <p><strong>المثال 1 (تحليل تجربة قطع وتنبيه الأعصاب — anZvQlds.pdf):</strong><br>
              • قطع العصب (X) ⇒ يرتفع النبض من 70 إلى 110: يدل أنّ العصب (X) يمارس تبطيئاً دائماً في الراحة.<br>
              • تنبيه العصب الودي ⇒ يرتفع النبض بسرعة: يدل أنّ الودي له مفعول منشّط ومسرّع.<br>
              • قطع العصبين معاً ⇒ يستمر القلب في النبض (بحوالي 95 نبضة/د): يثبت أنّ القلب ذاتي الحركة ولا يتوقف بقطع الأعصاب.</p>
            """
        }
    ],
    "arabe": [
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> أغراض الشعر العربي (المدح، الهجاء، الفخر)، وأنماط النصوص الأساسية.</p>
              <p><strong>الفهم المبسط للعصر:</strong> مع مجيء الإسلام، انتقل الشعر من التفاخر بالقبيلة وشرب الخمر إلى الدفاع عن العقيدة والرسول ﷺ وتهذيب النفوس. لذا نجد في قصائد حسان بن ثابت وكعب بن مالك (الواردة في مواضيع الأرشيف VUpJ و ZHEr) لغةً واضحة قريبة من القرآن الكريم، وروحاً حجاجية لإقناع الخصوم.</p>
              <table class="data-table">
                <tr><th>النمط الغالب</th><th>وظيفته</th><th>أهم مؤشراته للتمثيل</th></tr>
                <tr><td>الحجاجي</td><td>الإقناع والدفاع عن فكرة</td><td>أدوات التوكيد (إنّ، قد)، التعليل (لأنّ، كي)، المقابلة</td></tr>
                <tr><td>الوصفي / السردي</td><td>نقل الوقائع والبطولات</td><td>الأفعال الماضية، النعوت والأحوال، الصور البيانية</td></tr>
              </table>
            """,
            "step2_html": """
              <p><strong>المثال 1 (تطبيق منهجي على قصيدة حسان بن ثابت — VUpJ.pdf):</strong><br>
              • <strong>السؤال:</strong> ما النمط الغالب في الأبيات وما مؤشراته؟<br>
              • <strong>الحل النموذجي:</strong> النمط الغالب هو <strong>الحجاجي</strong> (أو الوصفي حسب المقطع)؛ ومن مؤشراته: توظيف أدوات التوكيد مثل «لقد» و«إنّ»، والربط بالشرط والتعليل مع تقديم الحجة التاريخية، ثم نضع مثالاً حرفياً بين مزدوجتين من النص.</p>
            """
        },
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> المعنى الحقيقي والمعنى المجازي للكلمة.</p>
              <p><strong>خريطة الصور البيانية ببساطة:</strong></p>
              <div class="svg-wrap">
                <svg width="450" height="105" viewBox="0 0 450 105" xmlns="http://www.w3.org/2000/svg">
                  <rect x="10" y="10" width="135" height="82" rx="8" fill="#f8fafc" stroke="#111"/>
                  <text x="77" y="34" text-anchor="middle" font-size="11" font-weight="bold">التشبيه</text>
                  <text x="77" y="54" text-anchor="middle" font-size="10">المشبه + المشبه به معاً</text>
                  <text x="77" y="74" text-anchor="middle" font-size="10">مثال: العلمُ نورٌ (بليغ)</text>
                  <rect x="157" y="10" width="135" height="82" rx="8" fill="#f1f5f9" stroke="#111"/>
                  <text x="224" y="34" text-anchor="middle" font-size="11" font-weight="bold">الاستعارة</text>
                  <text x="224" y="54" text-anchor="middle" font-size="10">حذف أحد الطرفين</text>
                  <text x="224" y="74" text-anchor="middle" font-size="10">مكنية (بكت السماء) / تصريحية</text>
                  <rect x="304" y="10" width="135" height="82" rx="8" fill="#f8fafc" stroke="#111"/>
                  <text x="371" y="34" text-anchor="middle" font-size="11" font-weight="bold">الكناية</text>
                  <text x="371" y="54" text-anchor="middle" font-size="10">تعبير حقيقي مقصوده خفي</text>
                  <text x="371" y="74" text-anchor="middle" font-size="10">مثال: نظيفُ اليد (الأمانة)</text>
                </svg>
              </div>
            """,
            "step2_html": """
              <p><strong>المثال 1 (منهجية شرح الصورة البيانية في البناء اللغوي):</strong><br>
              في الامتحان، لا تكتفِ بتسمية الصورة! اتبع الخطوات الثلاث:<br>
              1) <strong>النوع:</strong> استعارة مكنية.<br>
              2) <strong>الشرح:</strong> شبّه الشاعر المعنوي/الجماد بالإنسان، فذكر المشبه وحذف المشبه به وترك قرينة تدل عليه.<br>
              3) <strong>الأثر البلاغي:</strong> التشخيص أو التجسيم وتقوية المعنى وإبرازه في صورة حسية.</p>
            """
        },
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> الميزان الصرفي (فَعَلَ)، علامات الجر الأصلية والفرعية، وأسلوب الشرط.</p>
              <p><strong>ملخص القواعد الأساسية للفصل الثاني:</strong></p>
              <ul>
                <li><strong>اسم الفاعل:</strong> يدل على من قام بالفعل (ثلاثي: <em>فاعِل</em> ← كاتِب؛ غير ثلاثي: ميم مضمومة وكسر ما قبل الآخر ← <em>مُكْرِم</em>).</li>
                <li><strong>اسم المفعول:</strong> يدل على من وقع عليه الفعل (ثلاثي: <em>مَفْعُول</em> ← مَكْتُوب؛ غير ثلاثي: ميم مضمومة وفتح ما قبل الآخر ← <em>مُكْرَم</em>).</li>
                <li><strong>الممنوع من الصرف:</strong> اسم معرب لا يدخله التنوين ويُجرّ بالفتحة نيابة عن الكسرة (مثل: مساجدَ، صحراءَ، إبراهيمَ، أفضلَ)، ويُجرّ بالكسرة إذا دخلته «ال» أو أُضيف.</li>
              </ul>
            """,
            "step2_html": """
              <p><strong>المثال 1 (إعراب الممنوع من الصرف في جملتين متقابلتين):</strong><br>
              • «تنزّهتُ في <strong>حدائقَ</strong> جميلةٍ»: حدائقَ اسم مجرور بالفتحة نيابة عن الكسرة لأنّه ممنوع من الصرف (صيغة منتهى الجموع).<br>
              • «تنزّهتُ في <strong>الحدائقِ</strong>» أو «<strong>حدائقِ</strong> المدينةِ»: يُجر بالكسرة الظاهرة لدخول «ال» أو الإضافة.</p>
            """
        }
    ],
    "islamia": [
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> أحكام المدّ الطبيعي والفرعي، ومفهوم الإعجاز العلمي والكوني في القرآن.</p>
              <p><strong>الشرح المبسط للتجويد (كيف أفرق بين الأحكام الـ 4 بسهولة؟):</strong> انظر فقط إلى <strong>الحرف الذي يأتي بعد النون الساكنة (نْ) أو التنوين (ـً ـٍ ـٌ)</strong>:</p>
              <table class="data-table">
                <tr><th>الحرف الموالي</th><th>الحكم</th><th>السبب وكيفية النطق</th><th>مثال قرآني (DZExams)</th></tr>
                <tr><td>ء هـ ع ح غ خ</td><td><strong>إظهار حلقي</strong></td><td>نُظهر النون بوضوح من غير غنة زائدة</td><td><span class="rtl-inline">مِنْ حَكِيمٍ</span></td></tr>
                <tr><td>ي ر م ل و ن</td><td><strong>إدغام</strong></td><td>ندخل النون في الحرف الموالي (بغنة مع ينمو، وبلا غنة مع ل ر)</td><td><span class="rtl-inline">مِنْ نِعْمَةٍ / مِنْ وَلِيٍّ</span></td></tr>
                <tr><td>ب</td><td><strong>إقلاب</strong></td><td>نقلب النون ميماً مخفاة مع الغنة</td><td><span class="rtl-inline">مِنْ بَعْدِ</span></td></tr>
                <tr><td>باقي الحروف (15)</td><td><strong>إخفاء حقيقي</strong></td><td>ننطق النون بحالة وسطى بين الإظهار والإدغام مع غنة</td><td><span class="rtl-inline">عَنْ سَيِّئَاتِهِمْ / كُنْتُمْ</span></td></tr>
              </table>
            """,
            "step2_html": """
              <p><strong>المثال 1 (منهجية الإجابة عن سورة الأنعام 95–99 — aTRF.pdf):</strong><br>
              • عند سؤالك عن <strong>دلائل قدرة الله</strong>: استخرج الدليل واشرحه بإيجاز (مثال: فلق الحب والنوى ← إخراج النبات الحي من البذرة الجامدة دليل على القدرة على البعث).<br>
              • عند سؤالك عن <strong>حكم الميم الساكنة</strong> في <span class="rtl-inline">تَرْمِيهِمْ بِحِجَارَةٍ</span>: هنا الحرف الساكن هو <strong>ميم (مْ)</strong> وليس نوناً، وبعدها باء ⇒ الحكم هو <strong>إخفاء شفوي</strong> (وليس إقلاباً!).</p>
            """
        },
        {
            "step1_html": """
              <p><strong>المكتسبات القبلية:</strong> أركان الإسلام، ومفهوم الحلال والحرام في المعاملات.</p>
              <p><strong>الدرس المعمّق:</strong> يربط حديث أبي هريرة رضي الله عنه («إنّ الله طيّب لا يقبل إلا طيّباً») بين <strong>العبادة</strong> و<strong>المعاملة المالية</strong>؛ فالدعاء رغم السفر والانكسار قد يُردّ إذا كان مطعم الإنسان ومشربه وملبسه من حرام! كما يُتمّم الإسلام بناء المجتمع بشعيرتَي <strong>الصلاة والصيام</strong> (تهذيب الفرد) وبعقود الإرفاق مثل <strong>القرض الحسن والعارية</strong> (التكافل بين الناس).</p>
            """,
            "step2_html": """
              <p><strong>المثال 1 (نموذج تحرير بطاقة راوي الحديث + المقارنة الفقهية):</strong><br>
              • <strong>التعريف بأبي هريرة:</strong> عبد الرحمن بن صخر الدوسي، أسلم عام خيبر (7 هـ)، لازم النبي ﷺ فكان أكثر الصحابة رواية للحديث (5374 حديثاً)، توفي سنة 57 هـ.<br>
              • <strong>المقارنة بين القرض والعارية:</strong> في العارية (استعارة كتاب مثلاً) يرد المستعير <em>العين نفسها</em>؛ في القرض الحسن (استلاف 1000 دج) يرد المقترض <em>المثل</em> دون زيادة مشروطة (لأنّ كل قرض جرّ نفعاً مشروطاً فهو ربا).</p>
            """
        }
    ],
    "francais": [
        {
            "step1_html": """
              <p><strong>Prérequis :</strong> Savoir repérer le thème d'un texte, le verbe conjugué et les pronoms personnels.</p>
              <p><strong>Explication simple (comme un cours particulier) :</strong> Imagine qu'un élève ne comprend pas comment les plantes fabriquent l'oxygène. Un <strong>texte explicatif</strong> joue le rôle d'un professeur patient : il ne raconte pas une histoire et ne donne pas son avis (« je pense que... »). Il répond objectivement à <em>Comment ?</em> et <em>Pourquoi ?</em> en utilisant des outils précis appelés <strong>procédés explicatifs</strong>.</p>
              <table class="data-table">
                <tr><th>Procédé</th><th>À quoi sert-il ?</th><th>Mots-outils repères</th></tr>
                <tr><td><strong>Définition</strong></td><td>Donner le sens exact d'un mot scientifique</td><td>est, désigne, signifie, correspond à</td></tr>
                <tr><td><strong>Reformulation</strong></td><td>Redire avec des mots plus simples</td><td>c'est-à-dire, autrement dit, en d'autres termes</td></tr>
                <tr><td><strong>Illustration</strong></td><td>Donner un exemple concret</td><td>par exemple, comme, tel que, notamment</td></tr>
                <tr><td><strong>Énumération</strong></td><td>Lister plusieurs éléments ou étapes</td><td>d'abord, ensuite, deux points (:), tirets</td></tr>
              </table>
            """,
            "step2_html": """
              <p><strong>Exemple résolu 1 (Repérer et justifier la visée) :</strong><br>
              Texte : <em>« L'effet de serre est un phénomène naturel qui retient la chaleur solaire, autrement dit il maintient une température vivable sur Terre. »</em><br>
              • <strong>Étape 1 :</strong> Y a-t-il « je » ou des sentiments ? Non → texte <strong>objectivé</strong> (présent de vérité générale : <em>est, retient, maintient</em>).<br>
              • <strong>Étape 2 :</strong> Repérer les procédés : « <em>est un phénomène...</em> » = <strong>définition</strong> ; « <em>autrement dit</em> » = <strong>reformulation</strong>.<br>
              • <strong>Étape 3 :</strong> Visée = <strong>expliquer objectivement</strong> un phénomène naturel pour le faire comprendre.</p>
            """
        },
        {
            "step1_html": """
              <p><strong>Prérequis :</strong> Identifier le Sujet, le Verbe et le Complément d'Objet Direct (COD) dans une phrase simple.</p>
              <p><strong>Pourquoi utilise-t-on la voix passive en sciences ?</strong> Parce qu'en sciences, l'objet de l'expérience compte plus que la personne qui le manipule ! On préfère dire <em>« L'eau est absorbée par les racines »</em> plutôt que de mettre l'accent sur l'acteur.</p>
              <div class="svg-wrap">
                <svg width="450" height="95" viewBox="0 0 450 95" xmlns="http://www.w3.org/2000/svg">
                  <rect x="10" y="15" width="180" height="65" rx="8" fill="#f8fafc" stroke="#111"/>
                  <text x="100" y="38" text-anchor="middle" font-size="11" font-weight="bold">Voix Active</text>
                  <text x="100" y="58" text-anchor="middle" font-size="10">Les racines absorbent l'eau.</text>
                  <line x1="190" y1="48" x2="245" y2="48" stroke="#1d4ed8" stroke-width="2"/>
                  <polygon points="240,43 240,53 248,48" fill="#1d4ed8"/>
                  <rect x="250" y="15" width="190" height="65" rx="8" fill="#eff6ff" stroke="#1d4ed8"/>
                  <text x="345" y="38" text-anchor="middle" font-size="11" font-weight="bold">Voix Passive (même temps !)</text>
                  <text x="345" y="58" text-anchor="middle" font-size="10">L'eau est absorbée par les racines.</text>
                </svg>
              </div>
            """,
            "step2_html": """
              <p><strong>Méthode infaillible en 3 étapes pour la voix passive :</strong><br>
              Phrase : <em>« Les chercheurs ont découvert un vaccin. »</em><br>
              1) Place le COD en tête : <strong>Un vaccin</strong>.<br>
              2) Regarde le temps du verbe actif (<em>ont découvert</em> = passé composé) et conjugue <strong>être</strong> au même temps : <strong>a été</strong> + participe passé accordé (<strong>découvert</strong>).<br>
              3) Ajoute <strong>par</strong> + sujet : <strong>par les chercheurs</strong>.<br>
              → Résultat : <strong>« Un vaccin a été découvert par les chercheurs. »</strong></p>
            """
        }
    ],
    "anglais": [
        {
            "step1_html": """
              <p><strong>Prerequisites:</strong> Present Simple, Past Simple, personal pronouns (I, we, he, they), and basic modal verbs (will, can).</p>
              <p><strong>Simple Explanation:</strong> Imagine your friend Karim tells you: <em>"I read the news every day."</em> Later, you report his words to your teacher. Because Karim spoke in the past, English moves the verb <strong>one step back in time</strong> (Present → Past) and adjusts the pronoun (I → he): <em>Karim said that he read the news every day.</em></p>
              <table class="data-table">
                <tr><th>Direct Speech</th><th>Reported Speech</th><th>Example</th></tr>
                <tr><td>Present Simple (am/is/play)</td><td>Past Simple (was/played)</td><td>"I am ready" → She said she <strong>was</strong> ready.</td></tr>
                <tr><td>will / can</td><td>would / could</td><td>"I will help" → He said he <strong>would</strong> help.</td></tr>
                <tr><td>Yes/No Question (Do you...?)</td><td>asked + <strong>if</strong> + S + V</td><td>"Do you read?" → She asked <strong>if I read</strong>.</td></tr>
                <tr><td>today / tomorrow</td><td>that day / the next day</td><td>"tomorrow" → <strong>the next day</strong></td></tr>
              </table>
            """,
            "step2_html": """
              <p><strong>Worked Examples (From Simple to Exam Level):</strong><br>
              • <strong>Example 1 (Statement):</strong> <em>Amina said, "I am preparing my survey."</em> → Change <em>I → she</em> and <em>am → was</em>: <strong>Amina said that she was preparing her survey.</strong><br>
              • <strong>Example 2 (Wh-Question):</strong> <em>He asked, "Where do teenagers get news?"</em> → Keep <em>where</em>, remove <em>do</em>, put <em>get</em> in Past Simple (<em>got</em>), and remove the question mark: <strong>He asked where teenagers got news.</strong></p>
            """
        },
        {
            "step1_html": """
              <p><strong>Prerequisites:</strong> Present Simple (including third-person <em>-s</em>) and Future Simple (<em>will + base verb</em>).</p>
              <p><strong>Simple Explanation:</strong> In the unit <em>Back to Nature</em>, we talk about laws of nature (always true) and future environmental warnings. Use <strong>Type 0</strong> when something is a 100% scientific fact (<em>If you heat ice, it melts</em>). Use <strong>Type 1</strong> when an action today has a real consequence in the future (<em>If we plant trees, the air will become cleaner</em>).</p>
              <div class="formula">Type 0: If + Present, Present &nbsp;|&nbsp; Type 1: If + Present, will + Base Verb</div>
            """,
            "step2_html": """
              <p><strong>Worked Example (Avoiding the #1 Algerian Exam Trap):</strong><br>
              Prompt: <em>If factories (not/reduce) smoke, the climate (change).</em><br>
              1) Identify the <em>If</em>-clause: it NEVER takes <em>will</em>! Use Present Simple negative: <strong>do not reduce</strong>.<br>
              2) Identify the main clause (future consequence): use <strong>will change</strong>.<br>
              → Answer: <strong>If factories do not reduce smoke, the climate will change.</strong></p>
            """
        }
    ]
}
