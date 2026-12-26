# -*- coding: utf-8 -*-
"""
Intégration des sources réelles de l'École La Persévérance (المثابرة) — 1AS TCST (Trimestre 2).
Ajoute :
1) Un encadré de cadrage du programme réel La Persévérance 2026-2027 dans chaque matière.
2) Les 10 sujets authentiques La Persévérance (Devoirs & Compositions 2025/2026) avec corrigés détaillés.
"""


def _pacing_banner(rtl: bool, title: str, body: str) -> str:
    if rtl:
        return (
            f'<div class="box box-tip" dir="rtl">'
            f'<strong>توجيه برنامج ثانوية المثابرة (2026–2027) — {title}</strong><br>{body}'
            f'</div>'
        )
    return (
        f'<div class="box box-tip" dir="ltr">'
        f'<strong>Programme réel La Persévérance (2026–2027) — {title}</strong><br>{body}'
        f'</div>'
    )


MATHS_EVALS = [
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025/2026)",
        "title": "فرض الفصل الثاني في الرياضيات — ثانوية المثابرة (الأستاذة آمال كيبيش)",
        "authentic": True,
        "body_html": """<p><strong>التمرين الأول (08 ن):</strong> <code>ABC</code> مثلث كيفي من المستوي. النقط <code>R, S, T</code> معرفة كما يلي:
<code>AR⃗ = -1/2 AB⃗</code> ، <code>AS⃗ = 1/3 AC⃗</code> ، <code>BT⃗ = 3/5 BC⃗</code>.</p>
<p>1) استعن بشكل توضيحي.<br>
2) بيّن أن: <code>RS⃗ = 1/2 AB⃗ + 1/3 AC⃗</code> و <code>AT⃗ = 2/5 AB⃗ + 3/5 AC⃗</code>.<br>
3) عبّر عن الشعاع <code>RT⃗</code> بدلالة الشعاعين <code>AB⃗</code> و <code>AC⃗</code>.<br>
4) تحقق أن: <code>RS⃗ = 5/9 RT⃗</code>. ماذا تستنتج؟</p>
<p><strong>التمرين الثاني (08 ن):</strong> نعتبر في المستوي المنسوب إلى المعلم المتعامد والمتجانس <code>(O; i⃗, j⃗)</code> النقط:
<code>A(-1; 0)</code> ، <code>B(-3; 3)</code> و <code>D(0; 3)</code>.</p>
<p>1) علّم النقط <code>A, B, D</code>.<br>
2) تحقق أن <code>(-2; 6)</code> هما إحداثيتا النقطة <code>C</code> بحيث يكون الرباعي <code>ABCD</code> متوازي أضلاع.<br>
3) النقطة <code>F</code> منتصف القطعة <code>[AB]</code>، والنقطة <code>H</code> تحقق: <code>3 BH⃗ = BD⃗</code>.<br>
أ- بيّن أن النقط <code>F, H, C</code> في استقامية. ب- ماذا تمثل النقطة <code>H</code> بالنسبة إلى المثلث <code>ABC</code>؟<br>
4) <code>(Δ)</code> المستقيم الذي يشمل <code>A</code> ويوازي <code>(BC)</code>. أ- عيّن ميل <code>(Δ)</code>. ب- اكتب معادلة لـ <code>(Δ)</code>.<br>
5) <code>(Δ')</code> يشمل <code>B</code> ويوازي <code>(AC)</code>. تحقق أن <code>y = -6x - 15</code> هي معادلة للمستقيم <code>(Δ')</code>.<br>
6) حل في <code>ℝ²</code> الجملة: <code>3x - y = -3</code> و <code>6x + y = -15</code>، ثم فسّر النتيجة هندسياً.<br>
7) <code>m</code> وسيط حقيقي، <code>(d_m)</code> المستقيم ذو المعادلة <code>y = (m+1)x - m + 1</code>. عيّن قيمة <code>m</code> حتى:<br>
— يشمل <code>(d_m)</code> النقطة <code>I(-1; 3)</code>.<br>
— يوازي <code>(d_m)</code> المستقيم <code>(Δ')</code>.<br>
— يعامد <code>(d_m)</code> المستقيم <code>(Δ'')</code> ذا المعادلة <code>y = -1/2 x + 4</code>.</p>""",
        "solution_html": """<p><strong>التمرين الأول:</strong><br>
2) <code>RS⃗ = RA⃗ + AS⃗ = 1/2 AB⃗ + 1/3 AC⃗</code>.<br>
<code>AT⃗ = AB⃗ + BT⃗ = AB⃗ + 3/5(BA⃗ + AC⃗) = (1 - 3/5)AB⃗ + 3/5 AC⃗ = 2/5 AB⃗ + 3/5 AC⃗</code>.<br>
3) <code>RT⃗ = RA⃗ + AT⃗ = 1/2 AB⃗ + 2/5 AB⃗ + 3/5 AC⃗ = 9/10 AB⃗ + 3/5 AC⃗</code>.<br>
4) <code>5/9 RT⃗ = 5/9(9/10 AB⃗ + 3/5 AC⃗) = 1/2 AB⃗ + 1/3 AC⃗ = RS⃗</code>.<br>
الاستنتاج: الشعاعان <code>RS⃗</code> و <code>RT⃗</code> مرتبطان خطياً، إذن النقط <code>R, S, T</code> في استقامية.</p>
<p><strong>التمرين الثاني:</strong><br>
2) <code>ABCD</code> متوازي أضلاع ⇔ <code>AB⃗ = DC⃗</code>. لدينا <code>AB⃗ = (-2; 3)</code> ومنه <code>x_C = 0 - 2 = -2</code> و <code>y_C = 3 + 3 = 6</code>، إذن <code>C(-2; 6)</code>.<br>
3) <code>F(-2; 1.5)</code>. لدينا <code>BD⃗ = (3; 0)</code> إذن <code>BH⃗ = (1; 0)</code> ومنه <code>H(-2; 3)</code>.<br>
أ- <code>FC⃗ = (0; 4.5)</code> و <code>FH⃗ = (0; 1.5)</code> ومنه <code>FC⃗ = 3 FH⃗</code>: النقط <code>F, H, C</code> في استقامية.<br>
ب- <code>F</code> منتصف <code>[AB]</code> و <code>FH⃗ = 1/3 FC⃗</code>، إذن <code>H</code> هو <strong>مركز ثقل المثلث <code>ABC</code></strong>.<br>
4) <code>BC⃗ = (1; 3)</code>، إذن ميل <code>(Δ)</code> هو <code>3</code> ومعادلته: <code>y = 3(x + 1) = 3x + 3</code>.<br>
5) <code>AC⃗ = (-1; 6)</code>، ميل <code>(Δ')</code> هو <code>-6</code>، ويشمل <code>B(-3; 3)</code>: <code>y = -6(x + 3) + 3 = -6x - 15</code>.<br>
6) بجمع المعادلتين: <code>9x = -18 ⇒ x = -2</code> و <code>y = -3</code>. التفسير الهندسي: نقطة تقاطع <code>(Δ)</code> و <code>(Δ')</code> هي <code>M(-2; -3)</code>.<br>
7) يشمل <code>I(-1; 3)</code>: <code>3 = -(m+1) - m + 1 = -2m ⇒ m = -3/2</code>.<br>
يوازي <code>(Δ')</code>: <code>m + 1 = -6 ⇒ m = -7</code>.<br>
يعامد <code>(Δ'')</code>: <code>(m + 1)(-1/2) = -1 ⇒ m + 1 = 2 ⇒ m = 1</code>.</p>"""
    },
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025/2026)",
        "title": "اختبار الفصل الثاني في الرياضيات — ثانوية المثابرة (الأستاذة آمال كيبيش)",
        "authentic": True,
        "body_html": """<p><strong>التمرين الأول (09 ن):</strong> المستوي منسوب إلى معلم متعامد ومتجانس <code>(O; i⃗, j⃗)</code>.<br>
I) لتكن <code>f</code> دالة تآلفية يشمل تمثيلها البياني <code>(C_f)</code> النقطتين <code>A(2; -3)</code> و <code>B(-1; 0)</code>.<br>
1) أعط عبارة <code>f(x)</code>. 2) أدرس إشارة <code>f(x)</code> ثم شكّل جدول تغيراتها. 3) أرسم <code>(C_f)</code>.<br>
II) <code>h(x) = |f(x)|</code> على <code>ℝ</code>: اكتب <code>h</code> بدون رمز القيمة المطلقة.<br>
III) نعتبر الدالة <code>g(x) = x² - 2x - 3</code> على <code>ℝ</code>:<br>
1) تحقق أن <code>g(x) = (x - 1)² - 4</code>.<br>
2) أدرس تغيرات <code>g</code> على <code>]-∞; 1]</code> و <code>[1; +∞[</code> ثم شكّل جدول تغيراتها.<br>
3) أدرس تقاطع <code>(C_g)</code> مع محوري الإحداثيات.<br>
4) حل بيانياً <code>f(x) = g(x)</code> و <code>f(x) &lt; g(x)</code>.<br>
5) هل تقبل المتراجحة <code>h(x) &lt; g(x)</code> حلاً في المجال <code>]-1; 3[</code>؟ علّل.</p>
<p><strong>التمرين الثاني (07 ن):</strong> لتكن النقط <code>A(1; 0), B(3; -2), C(3; 2), E(1; 4)</code>.<br>
1) احسب أطوال أضلاع المثلث <code>ABC</code> واستنتج نوعه.<br>
2) جد قيمة <code>α</code> حتى تكون <code>A, B</code> و <code>D(α; α+1)</code> في استقامية.<br>
3) بيّن أن الرباعي <code>ABCE</code> متوازي أضلاع.<br>
4) جد معادلة ديكارتية لـ <code>(Δ)</code> الذي يشمل <code>B</code> ويوازي <code>(AC)</code>، ثم تقاطعه مع محور التراتيب.<br>
5) اكتب معادلة <code>(Δ')</code> الذي يمر بـ <code>O</code> ويوازي <code>3x + 2y + 1 = 0</code>، ثم جد تقاطع <code>(Δ)</code> و <code>(Δ')</code>.</p>
<p><strong>Exercise (04 pts) — Find the value of x:</strong><br>
1) <code>|x| ≥ 10</code> &nbsp;|&nbsp; 2) <code>|x - 3| &lt; 5</code> &nbsp;|&nbsp; 3) <code>|2x - 5| = 3</code> &nbsp;|&nbsp; 4) <code>(4x+2)/(x-3) = 5</code> &nbsp;|&nbsp; 5) <code>(x-7)(x+3)/(x²-9) = 0</code>.</p>""",
        "solution_html": """<p><strong>التمرين الأول:</strong><br>
I) ميل <code>f</code>: <code>a = (0 - (-3))/(-1 - 2) = -1</code> و <code>b = 0 - (-1)(-1) = -1</code>، إذن <code>f(x) = -x - 1</code>. تنعدم عند <code>x = -1</code> (موجبة على <code>]-∞; -1]</code>، سالبة على <code>[-1; +∞[</code>، متناقصة تماماً).<br>
II) <code>h(x) = |-x - 1| = |x + 1|</code>: تساوي <code>x + 1</code> لما <code>x ≥ -1</code>، و <code>-x - 1</code> لما <code>x ≤ -1</code>.<br>
III) 1) <code>(x-1)² - 4 = x² - 2x + 1 - 4 = x² - 2x - 3 = g(x)</code>.<br>
2) متناقصة على <code>]-∞; 1]</code> ومتزايدة على <code>[1; +∞[</code>، قيمتها الحدية الصغرى <code>-4</code> عند <code>x = 1</code>.<br>
3) مع محور التراتيب: <code>(0; -3)</code>. مع محور الفواصل: <code>(x-1)² = 4 ⇒ x = 3</code> أو <code>x = -1</code>، أي <code>(-1; 0)</code> و <code>(3; 0)</code>.<br>
4) <code>f(x) = g(x) ⇔ x² - x - 2 = 0 ⇒ x = -1</code> أو <code>x = 2</code>. وتكون <code>f(x) &lt; g(x)</code> على <code>]-∞; -1[ ∪ ]2; +∞[</code>.<br>
5) على <code>]-1; 3[</code>، <code>h(x) = x + 1 &gt; 0</code> بينما <code>g(x) &lt; 0</code> (تقع تحت محور الفواصل بين جذريها <code>-1</code> و <code>3</code>)، إذن المتراجحة <code>h(x) &lt; g(x)</code> <strong>لا تقبل حلاً</strong> في <code>]-1; 3[</code>.</p>
<p><strong>التمرين الثاني:</strong><br>
1) <code>AB = 2√2</code>، <code>AC = 2√2</code>، <code>BC = 4</code>. بما أن <code>AB² + AC² = 8 + 8 = 16 = BC²</code> و <code>AB = AC</code>، فالمثلث <code>ABC</code> <strong>قائم في A ومتساوي الساقين</strong>.<br>
2) <code>AB⃗ = (2; -2)</code> و <code>AD⃗ = (α-1; α+1)</code>. الاستقامية ⇔ <code>2(α+1) + 2(α-1) = 0 ⇒ 4α = 0 ⇒ α = 0</code>.<br>
3) <code>AB⃗ = (2; -2)</code> و <code>EC⃗ = (2; -2)</code>، إذن <code>AB⃗ = EC⃗</code> فالرباعي <code>ABCE</code> متوازي أضلاع.<br>
4) <code>(Δ): x - y - 5 = 0</code>، يتقاطع مع محور التراتيب في <code>(0; -5)</code>.<br>
5) <code>(Δ'): 3x + 2y = 0</code>. تقاطع <code>(Δ)</code> و <code>(Δ')</code>: <code>x = 2, y = -3</code> أي <code>(2; -3)</code>.</p>
<p><strong>Exercise (04 pts):</strong> 1) <code>x ∈ ]-∞; -10] ∪ [10; +∞[</code> &nbsp;|&nbsp; 2) <code>x ∈ ]-2; 8[</code> &nbsp;|&nbsp; 3) <code>S = {1; 4}</code> &nbsp;|&nbsp; 4) <code>x = 17</code> &nbsp;|&nbsp; 5) الشرط <code>x ≠ ±3</code>، إذن نرفض <code>-3</code> ويبقى الحل الوحيد <code>x = 7</code>.</p>"""
    },
]

PHYSIQUE_EVALS = [
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025/2026)",
        "title": "فرض الفصل الثاني في العلوم الفيزيائية — ثانوية المثابرة (الأستاذة عياش ك.)",
        "authentic": True,
        "body_html": """<p><strong>التمرين الأول (10 ن):</strong> خلال دراسة رمي جُلّة من ارتفاع <code>h</code> بسرعة ابتدائية <code>v₀</code> تصنع زاوية <code>α</code> مع الأفق، نحصل على المسار <code>y(x)</code> (الشكل 1: ينطلق من <code>(0; 1.8m)</code>، يبلغ الذروة <code>S</code> على ارتفاع <code>H</code>، ويسقط عند <code>D = 21m</code>؛ المقياس: كل تدريجة = <code>1m</code> على <code>y</code> و <code>3m</code> على <code>x</code>) والمنحنيين <code>v_x(t)</code> (ثابت عند <code>+1.2</code> تدريجة؛ السلم <code>1</code> تدريجة = <code>10 m/s</code>، و<code>1</code> تدريجة على محور الزمن = <code>0.5 s</code>) و <code>v_y(t)</code> (خط مائل يمر من <code>+1</code> تدريجة عند <code>t=0</code> وينعدم عند <code>t=1s</code>).</p>
<p>1) ماذا يمثل بيان الشكل 1؟ وحدّد قيمة الارتفاع الابتدائي <code>h</code>.<br>
2) ما هي طبيعة حركة مركز الجلة وفق المحورين <code>(Ox)</code> و <code>(Oy)</code>؟ برّر.<br>
3) جد قيمة السرعة الابتدائية <code>v₀</code> واستنتج زاوية القذف <code>α</code>.<br>
4) ما مدلول النقطة <code>S</code>؟ عيّن لحظة المرور بها <code>t_S</code>، واحسب بطريقتين مختلفتين أقصى ارتفاع <code>H</code> والمدى <code>OD</code>.</p>
<p><strong>التمرين الثاني (08 ن):</strong> سرب من 3 طائرات حربية بالنسبة للمرجع السطحي الأرضي: (1) مستقيمة منتظمة، (2) مستقيمة متسارعة بانتظام، (3) منحنية. تترك الطائرة (1) قنبلة من الموضع <code>A</code> تسقط نحو <code>B</code>.</p>
<p>1) مثّل المواضع المتتالية للقنبلة بالنسبة للأرض ثم بالنسبة للطائرة (1)، ومثّل القوة المطبقة عليها.<br>
2) هل مبدأ العطالة محقق في الحالتين؟ وهل يمكن اعتبار كل من الطائرات (1)، (2)، (3) مرجعاً غاليلياً؟ علّل.<br>
3) أين يكون موضع الطائرة (1) لحظة ملامسة القنبلة للأرض في <code>B</code>؟ وماذا يحدث لو كانت الطائرة (1) متسارعة؟</p>
<p><strong>Optionnel (2 pts):</strong> What is another name for Newton's first law of motion? State Newton's first law of motion.</p>""",
        "solution_html": """<p><strong>التمرين الأول:</strong><br>
1) الشكل 1 يمثل مسار مركز الجلة (منحني / قطع مكافئ). الارتفاع الابتدائي من المبدأ هو <code>h ≈ 1.8 m</code>.<br>
2) وفق <code>(Ox)</code>: <code>v_x(t)</code> ثابتة، إذن حركة <strong>مستقيمة منتظمة</strong> (انعدام القوى أفقياً). وفق <code>(Oy)</code>: <code>v_y(t)</code> تتناقص خطياً حتى تنعدم عند الذروة ثم تصبح سالبة، إذن حركة <strong>مستقيمة متباطئة بانتظام صعوداً ثم متسارعة بانتظام نزولاً</strong> تحت تأثير الثقل <code>P⃗</code>.<br>
3) <code>v₀x = 12 m/s</code>، <code>v₀y = 10 m/s</code>، ومنه <code>v₀ = √(12² + 10²) ≈ 15.6 m/s</code>، و <code>tan α = v₀y / v₀x = 10/12 ⇒ α ≈ 39.8°</code>.<br>
4) <code>S</code> هي الذروة (تنعدم فيها <code>v_y</code>) عند <code>t_S = 1 s</code>. حساب <code>H</code> و <code>OD</code> يكون إما بيانياً من الشكل 1 أو بحساب مساحة المثلث/المستطيل تحت منحنيي السرعة.</p>
<p><strong>التمرين الثاني:</strong><br>
1) بالنسبة للأرض: مسار منحني (شبه قطع مكافئ). بالنسبة للطائرة (1): مسار مستقيم شاقولي. القوة الوحيدة المطبقة هي الثقل <code>P⃗</code> شاقولياً نحو الأسفل.<br>
2) القنبلة تخضع للثقل <code>P⃗ ≠ 0⃗</code> فمبدأ العطالة غير محقق. الطائرة (1) وحدها مرجع غاليلي لأنها في حركة مستقيمة منتظمة، أما (2) و(3) فليستا غاليليتين لوجود تسارع.<br>
3) تكون الطائرة (1) عمودياً فوق الموضع <code>B</code> تماماً لأن السرعة الأفقية نفسها. لو كانت متسارعة لتقدّمت الطائرة أمام الموضع <code>B</code>.</p>
<p><strong>Optionnel:</strong> Another name is the <strong>Law of Inertia</strong>. Statement: An object remains at rest or in uniform rectilinear motion unless acted upon by a net external force.</p>"""
    },
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025/2026)",
        "title": "اختبار الفصل الثاني في العلوم الفيزيائية — ثانوية المثابرة (الأستاذة عياش ك.)",
        "authentic": True,
        "body_html": """<p><strong>التمرين الأول (08 ن):</strong> تدرس 3 سيارات <code>(A), (B), (C)</code> عند الانطلاق من السكون حيث تؤثر الطريق بالقوة <code>F₁⃗</code> على العجلة الأمامية <code>R</code> والقوة <code>F₂⃗</code> على العجلة الخلفية <code>R'</code>.<br>
1) ذكّر بنص القانون الثالث لنيوتن، وحدّد المرجع المناسب لدراسة حركة السيارات.<br>
2) ما الشرط اللازم لانطلاق السيارة <code>(A)</code>؟ وحدّد لكل مركبة العجلة المحركة والعجلة المنقادة وطبيعة الدفع.<br>
3) عند الكبح المفاجئ لشاحنة تنقل صناديق: فسّر ارتطام الحمولة بالجدار الداخلي، الآثار السوداء، واندفاع السائق للأمام.</p>
<p><strong>التمرين الثاني (09 ن):</strong> في قارورة مشروب غازي <code>2 L</code> (حمود بوعلام)، قِيس <code>m = 126.5 g</code> من السكروز صيغته <code>C_{x+1}H_{2x}O_x</code> و <code>V = 16 L</code> من غاز <code>CO₂</code>.<br>
1) إذا كانت <code>M = 342 g/mol</code> للسكروز، أوجد <code>x</code> واكتب صيغته الكيميائية.<br>
2) احسب كمية مادة السكروز <code>n</code> وتركيزه المولي <code>c</code> في القارورة، ثم كتلته في كأس سعته <code>220 mL</code>.<br>
3) كم كأساً (<code>220 mL</code>) يمكن استهلاكه يومياً دون تجاوز الحد الصحي <code>25 g</code>؟<br>
4) احسب الحجم المولي <code>V_M</code> عند <code>P = 1 atm</code> و <code>θ = 27°C</code>، ثم استنتج كمية مادة <code>CO₂</code> وكتلته.<br>
<em>المعطيات:</em> <code>M(C)=12, M(H)=1, M(O)=16 g/mol</code>، <code>1 atm = 1.013×10⁵ Pa</code>، <code>R = 8.31 SI</code>.</p>
<p><strong>Optional (2 pts):</strong> How to prepare a solution of 0.2 mol of NaOH? Explain using an illustration.</p>""",
        "solution_html": """<p><strong>التمرين الأول:</strong><br>
1) القانون الثالث لنيوتن (مبدأ الفعلين المتبادلين): إذا أثرت جملة <code>A</code> على جملة <code>B</code> بقوة <code>F_{A/B}⃗</code>، فإن <code>B</code> تؤثر على <code>A</code> بقوة <code>F_{B/A}⃗ = -F_{A/B}⃗</code>. المرجع المناسب: السطحي الأرضي.<br>
2) العجلة المحركة تدفع الطريق للخلف فتدفعها الطريق للأمام (قوة محركة في جهة الحركة)، والمنقادة تتلقى قوة معيقة عكس الحركة. تنطلق السيارة إذا تغلبت القوة المحركة على قوى الاحتكاك المعيقة.<br>
3) الكبح يطبّق قوة معيقة على الشاحنة فتتباطأ بينما تستمر الصناديق والسائق في الحركة للأمام حسب <strong>مبدأ العطالة</strong>؛ والآثار السوداء سببها احتكاك العجلات بالطريق.</p>
<p><strong>التمرين الثاني:</strong><br>
1) <code>12(x+1) + 2x(1) + 16x = 342 ⇒ 30x + 12 = 342 ⇒ x = 11</code>، إذن الصيغة هي <code>C₁₂H₂₂O₁₁</code>.<br>
2) <code>n = 126.5 / 342 ≈ 0.37 mol</code>؛ <code>c = 0.37 / 2 = 0.185 mol/L</code>؛ في <code>220 mL</code>: <code>m' = 126.5 × (0.22 / 2) ≈ 13.92 g</code>.<br>
3) <code>25 / 13.92 ≈ 1.79</code> ← يمكن استهلاك <strong>كأس واحد فقط</strong> يومياً (كأسين = <code>27.8 g &gt; 25 g</code>).<br>
4) <code>T = 27 + 273 = 300 K</code>، <code>V_M = R·T / P = (8.31 × 300) / (1.013 × 10⁵) ≈ 0.0246 m³/mol = 24.6 L/mol</code>.<br>
<code>n(CO₂) = 16 / 24.6 ≈ 0.65 mol</code>، و <code>m(CO₂) = 0.65 × 44 ≈ 28.6 g</code>.</p>
<p><strong>Optional:</strong> Weigh <code>m = 0.2 × 40 = 8 g</code> of solid NaOH, dissolve it in a small amount of distilled water in a volumetric flask, then fill up to the calibration mark and shake.</p>"""
    },
]

SNV_EVALS = [
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025 + تصحيح الأستاذة باريك)",
        "title": "اختبار الفصل الثاني في علوم الطبيعة والحياة — ثانوية المثابرة (الأستاذة باريك)",
        "authentic": True,
        "body_html": """<p><strong>التمرين الأول (07 ن):</strong> تمثل الوثيقة رسماً تخطيطياً يوضّح الآليات التي تسمح بالتغذية الذاتية لنبات الطماطم وتأثير العوامل الخارجية على إنتاج الكتلة الحيوية النباتية وطرق التحكم فيها (مرقمة من 1 إلى 10).<br>
1) تعرّف على البيانات المرقمة (1: الطاقة الضوئية، 2: صانعات خضراء، 3: وعاء خشبي، 4: وبرة ماصة، 5: عوامل مناخية، 6: ثغر ورقي، 7: غاز CO₂، 8: وعاء لحائي، 9: أسمدة، 10: عوامل ترابية).<br>
2) وضّح في نص علمي الآليات التي تسمح بالتغذية الذاتية لنبات الطماطم وتأثير العوامل الخارجية وطرق التحكم فيها.<br>
3) <strong>Terminology:</strong> Identify element 6 and explain its role.</p>
<p><strong>التمرين الثاني (13 ن):</strong> لإنتاج سلالة بقر تجمع غزارة الحليب وإنتاج اللحم، تم تهجين سلالة هولندية (هولشتاين: 30 ل/يوم، 250 كغ) مع سلالة محلية (20 ل/يوم، 350 كغ)، فأعطى الجيل الأول (F₁) أبقاراً غزيرة الحليب (30 ل) ومنتجة للحم (350 كغ). وعند مصالبة أفراد F₁ فيما بينها نتج في الجيل الثاني (F₂):<br>
56.25% غزيرة الحليب ومنتجة للحم | 18.75% غزيرة الحليب وغير منتجة للحم | 18.75% قليلة الحليب ومنتجة للحم | 06.25% قليلة الحليب وغير منتجة للحم.</p>
<p>1) بيّن الصفات الظاهرية لأفراد F₁ واقترح فرضية تفسّر نمطه الظاهري.<br>
2) صادق على صحة الفرضية باستغلال F₂ مدعّماً بتفسير صبغي (الرموز: <code>غا، غ</code> للحليب و <code>ما، م</code> للحم).<br>
3) صنّف الأنماط الظاهرية لـ F₂ إلى: البقرات الباقية للانتقاء، الموجهة للبيع مباشرة، والخاضعة لبرنامج غذائي خاص قبل البيع مع التعليل.</p>""",
        "solution_html": """<p><strong>التمرين الأول (التصحيح الرسمي للأستاذة باريك):</strong><br>
• <strong>النص العلمي:</strong> يمتص نبات الطماطم الماء والأملاح المعدنية (النسغ الناقص) بواسطة الأوبار الماصة، فينتقل عبر الأوعية الخشبية إلى الأوراق أين يدخل غاز <code>CO₂</code> عبر الثغور الورقية لتحدث ظاهرة التركيب الضوئي بالضوء واليخضور وتُركّب المواد العضوية في النسغ الكامل عبر الأوعية اللحائية. وتتأثر الإنتاجية بـ<strong>العوامل الترابية</strong> (التحكم بالحرث والسقي والتسميد) و<strong>العوامل المناخية</strong> (الإضاءة والحرارة وتركيز CO₂، والتحكم بالزراعة المحمية في الدفيئات).<br>
• <strong>Terminology:</strong> Element 6 is the <em>stomata</em> — they allow carbon dioxide (<code>CO₂</code>) to enter the leaf.</p>
<p><strong>التمرين الثاني:</strong><br>
• <strong>F₁:</strong> يحمل الصفات المرغوبة (غزير الحليب مصدرها الهولندية + منتج للحم مصدرها المحلية). <strong>الفرضية:</strong> صفتا غزارة الحليب وإنتاج اللحم سائدتان (<code>غا، ما</code>) وصفتا قلة الحليب وعدم إنتاج اللحم متنحيتان (<code>غ، م</code>).<br>
• <strong>المصادقة من F₂:</strong> النسب <code>9/16 (56.25%)</code>، <code>3/16 (18.75%)</code>، <code>3/16 (18.75%)</code>، <code>1/16 (6.25%)</code> تطابق التوزيع المستقل لصفتين هجينتين، مما يؤكد صحة الفرضية.<br>
• <strong>التصنيف والانتقاء:</strong><br>
— البقرات الباقية: غزيرة الحليب ومنتجة للحم + غزيرة الحليب وغير منتجة للحم (لانتقاء الأفراد النقية المرغوبة).<br>
— الموجهة للبيع مباشرة: قليلة الحليب ومنتجة للحم (مربحة اقتصادياً من حيث اللحم).<br>
— الخاضعة لبرنامج غذائي خاص ثم البيع: قليلة الحليب وغير منتجة للحم (لإكسابها صفة إنتاج اللحم).</p>"""
    },
]

ISLAMIA_EVALS = [
    {
        "badge": "موضوع ثانوية المثابرة — موثّق (2025/2026)",
        "title": "فرض الثلاثي الثاني في التربية الإسلامية — المجمع الدراسي المثابرة (الأستاذ العابد)",
        "authentic": True,
        "body_html": """<p><strong>الوضعية الأولى (12 ن):</strong> قال الله تعالى: ﴿وَعِبَادُ الرَّحْمَٰنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا .......... وَمَن يَفْعَلْ ذَٰلِكَ يَلْقَ أَثَامًا (68)﴾ [الفرقان].<br>
1) أكمل الآيات مع الضبط بالشكل التام.<br>
2) اشرح المفردات الآتية: <em>هوناً</em> – <em>يقتروا</em>.<br>
3) عرّف عباد الرحمن، وبيّن ثوابهم.<br>
4) اذكر أربع صفات يتميزون بها دون شرح.</p>
<p><strong>الوضعية الثانية (08 ن):</strong> قال النبي ﷺ لابن عباس رضي الله عنهما: «احْفَظِ اللَّهَ يَحْفَظْكَ...»<br>
1) كيف يكون حفظ العبد لله، وكيف يكون سؤاله والاستعانة به؟<br>
2) ما تعريف الإيمان لغةً واصطلاحاً؟<br>
3) اذكر ما تعلّمته عن الإيمان بالقدر كلّه، خيره وشرّه، من خلال حديث ابن عباس رضي الله عنهما.</p>""",
        "solution_html": """<p><strong>الوضعية الأولى:</strong><br>
1) تُستظهر الآيات من (63) إلى (68) من سورة الفرقان كاملة كما هي في المصحف الشريف مضبوطة بالشكل.<br>
2) <strong>هوناً:</strong> بسكينة ووقار وتواضع من غير تكبّر. <strong>يقتروا:</strong> يبخلوا ويضيّقوا في الإنفاق.<br>
3) <strong>عباد الرحمن:</strong> هم المؤمنون المخلصون المتصفون بالتواضع والعبادة والأخلاق الحسنة. <strong>ثوابهم:</strong> يجزون الغرفة (أعلى درجات الجنة) بما صبروا، ويلقون فيها تحيةً وسلاماً، خالدين فيها.<br>
4) من صفاتهم: التواضع، الحلم ومقابلة الجهل بالسلام، قيام الليل، الاعتدال في الإنفاق، اجتناب الشرك وقتل النفس والزنا.</p>
<p><strong>الوضعية الثانية:</strong><br>
1) <strong>حفظ العبد لله:</strong> بامتثال أوامره واجتناب نواهيه وحفظ الجوارح والفرائض. <strong>سؤاله والاستعانة به:</strong> بأن يُخصّ الله وحده بالدعاء وطلب العون في الشدائد والرخاء.<br>
2) <strong>الإيمان لغةً:</strong> التصديق المطلق. <strong>اصطلاحاً:</strong> قول باللسان واعتقاد بالقلب وعمل بالجوارح، يزيد بالطاعة وينقص بالمعصية.<br>
3) <strong>الإيمان بالقدر:</strong> أن النفع والضر بيد الله وحده، فلو اجتمعت الأمة على نفعك أو ضرك لن يصيبك إلا ما كتبه الله، وقد رُفعت الأقلام وجفّت الصحف.</p>"""
    },
]

FRANCAIS_EVALS = [
    {
        "badge": "Sujet authentique — École La Persévérance",
        "title": "Devoir du 2ème trimestre — Antigone (Jean Anouilh)",
        "authentic": True,
        "body_html": """<p><strong>Texte support :</strong> Extrait de <em>Antigone</em> de Jean Anouilh (1944) — confrontation entre Créon et Antigone dans le palais de Thèbes la nuit (« CRÉON – Tu sais ce que tu as fait ? Tu as défié une loi proclamée devant tout le peuple... ANTIGONE – Il était mon frère avant d'être ton ennemi... Renoncer, c'est déjà mourir... »).</p>
<p><strong>I. Compréhension de l'écrit (8 pts) :</strong><br>
1) Où se déroule la scène ? Relevez un indice précis.<br>
2) Pourquoi Antigone est-elle convoquée par Créon, et quelle proposition lui fait-il pour la sauver ?<br>
3) Pourquoi Antigone refuse-t-elle cette proposition ? Relevez une phrase qui oppose la loi du roi à celle d'Antigone.<br>
4) Quelle image d'Antigone se dégage de cet extrait ? Justifiez.</p>
<p><strong>II. Vocabulaire du texte théâtral (4 pts) :</strong><br>
1) Relevez deux didascalies et précisez leur rôle.<br>
2) Définissez : <em>un aparté, un monologue, quiproquo, coup de théâtre, dramaturge</em>.</p>
<p><strong>III. Étude de la langue (8 pts) :</strong><br>
1) Relevez deux verbes au conditionnel. Quelle est la valeur du conditionnel dans « Tu pourrais encore te taire, vivre, être heureuse » ?<br>
2) Mettez au conditionnel présent : « Tu te tais et tu vis heureuse. »<br>
3) Transformez une question directe du texte en subordonnée interrogative indirecte introduite par <em>demander</em>.<br>
4) Accordez et justifiez : « Les lois que Créon a proclamées... », « Les paroles qu'Antigone a (dire) », « Les lois qu'elle a (faire) respecter ».</p>""",
        "solution_html": """<p><strong>I. Compréhension :</strong><br>
1) Dans la salle du trône du palais de Thèbes, la nuit (« De hautes colonnes soutiennent la salle du trône. La nuit est avancée. »).<br>
2) Elle a défié l'édit royal en enterrant son frère Polynice. Créon propose d'étouffer l'affaire si elle nie son geste.<br>
3) Elle refuse de se trahir et de vivre « au prix du mensonge ». Opposition : « La loi n'est pas tout. Il y a des règles plus anciennes que les tiennes. »<br>
4) Une figure droite, courageuse, fidèle à sa conscience jusqu'au bout.</p>
<p><strong>II. Vocabulaire théâtral :</strong><br>
• Didascalies : <code>(sans se retourner)</code>, <code>(Elle se redresse fièrement.)</code> — elles guident le jeu des acteurs, la mise en scène et l'émotion.<br>
• Aparté : parole dite à part pour le public sans que les autres personnages l'entendent. Monologue : long discours d'un personnage seul. Quiproquo : malentendu comique ou dramatique. Coup de théâtre : rebondissement imprévu. Dramaturge : auteur de pièces de théâtre.</p>
<p><strong>III. Langue :</strong><br>
• Conditionnel : <code>pourrais</code>, <code>sombrera</code> (non, futur !), <code>serait</code> — valeur de <strong>fait éventuel / hypothétique</strong> (lié à « Si tu te taisais »).<br>
• Transformation : « Tu te tairais et tu vivrais heureuse. »<br>
• Interrogative indirecte : « Créon lui demanda si elle préférait donc la mort. »<br>
• Participes passés : <em>dites</em> (COD <code>qu' = les paroles</code> placé avant <em>avoir</em>), <em>fait</em> (toujours invariable devant un infinitif !).</p>"""
    },
    {
        "badge": "Sujet authentique — École La Persévérance (Mme Sibous, 2025/2026)",
        "title": "Composition du 2ème trimestre — La lettre ouverte (Droits des enfants)",
        "authentic": True,
        "body_html": """<p><strong>Texte support :</strong> <em>Lettre ouverte au Secrétaire général de l'ONU</em> (16 novembre 2023, M. António Guterres), signée par Lloyd Axworthy et Carol Bellamy (adapté de HRW) dénonçant les violations graves des droits des enfants à Gaza et recommandant des mesures concrètes de protection.</p>
<p><strong>I. Compréhension de l'écrit (14 pts) :</strong><br>
1) Complétez la situation de communication : Émetteurs, Récepteur, Message principal, Canal, Objectif.<br>
2) Cochez : une lettre ouverte est adressée à une autorité compétente et peut être consultée par un large public.<br>
3) Relevez 6 mots/expressions renvoyant au champ lexical de « la guerre », la thèse des signataires, 2 arguments et les 2 solutions proposées.<br>
4) Répondez par Vrai/Faux avec justification, puis mettez les verbes à l'impératif présent (2e pers. du singulier <em>tu</em>) : <em>lacer, savoir, prendre, faire, cueillir, vouloir, écrire, être, avoir, souffrir, mettre, aller</em>.</p>
<p><strong>II. Production écrite (6 pts) :</strong><br>
Rédigez soit un résumé par e-mail de la lettre pour un exposé universitaire, soit une lettre ouverte (~120 mots) à une autorité compétente contre le travail des enfants avec arguments et solutions.</p>""",
        "solution_html": """<p><strong>I. Compréhension & Langue :</strong><br>
1) Émetteurs : Lloyd Axworthy et Carol Bellamy ; Récepteur : António Guterres (Secrétaire général de l'ONU) ; Canal : lettre ouverte ; Objectif : exhorter l'ONU à protéger les enfants et à inscrire les responsables sur la « liste de la honte ».<br>
2) Impératif présent (<em>tu</em>) : <strong>Lace</strong>, <strong>Sache</strong>, <strong>Prends</strong>, <strong>Fais</strong>, <strong>Cueille</strong>, <strong>Veuille</strong>, <strong>Écris</strong>, <strong>Sois</strong>, <strong>Aie</strong>, <strong>Souffre</strong>, <strong>Mets</strong>, <strong>Va</strong> (attention : les verbes en -er et <em>aller</em> ne prennent pas de <code>-s</code> à l'impératif 2e pers. singulier !).</p>
<p><strong>II. Grille de production (lettre ouverte) :</strong><br>
Respecter la date, le destinataire, la formule d'appel (« Monsieur le Ministre / Monsieur le Wali... »), l'exposé du problème, 2–3 arguments chiffrés ou factuels, 2 propositions concrètes et la formule de politesse finale.</p>"""
    },
]

ANGLAIS_EVALS = [
    {
        "badge": "Authentic Test — La Persévérance (Mrs Yahiaoui, 2025/2026)",
        "title": "The Second Term English Test — Our Findings Show",
        "authentic": True,
        "body_html": """<p><strong>Reading Comprehension:</strong> <em>Our Findings Show</em> — A report showing that most students prefer group work, interactive lessons help shy learners participate, digital tools motivate learners, and clear instructions improve results.</p>
<p><strong>Tasks (20 pts):</strong><br>
1) Identify the text type (report) and answer 4 comprehension questions + 4 True/False statements.<br>
2) <strong>Lexis:</strong> Synonyms of <em>advancement (§2)</em>, <em>fulfilled (§4)</em>, <em>inspired (§3)</em>; Opposites of <em>covered (§2)</em>, <em>useless (§4)</em>, <em>weakened (§4)</em>.<br>
3) <strong>Reported Speech (5 pts):</strong> Rewrite 10 sentences (Direct ↔ Indirect):<br>
— <em>"Will this article be ready tomorrow?"</em> → He asked...<br>
— <em>The journalist asked whether those findings were reliable that day.</em> → Direct speech.<br>
— <em>"Don't publish this article now."</em> → The journalist told them...<br>
— <em>"I must interview many people."</em> → The reporter said...<br>
4) <strong>Phonetics & Stress:</strong> Final <code>-s</code> (<em>witnesses, behaviors, adults, reporters</em>) and word stress (<em>communication, dramatic, illuminate</em>).</p>""",
        "solution_html": """<p><strong>Official Correction (Mrs Yahiaoui):</strong><br>
1) Text type: <strong>b) a report</strong>. True/False: a) False, b) True, c) False, d) True.<br>
2) Synonyms: <code>improvement</code>, <code>performed</code>, <code>motivated</code>. Opposites: <code>revealed</code>, <code>effective</code>, <code>improved</code>.<br>
3) <strong>Reported Speech:</strong><br>
• He asked <em>if that article would be ready the day after / the next day</em>.<br>
• The journalist asked: <em>"Are these findings reliable today?"</em><br>
• The journalist told them <em>not to publish that article then</em>.<br>
• The reporter said <em>that he had to interview many people</em>.<br>
4) Final <code>-s</code>: <code>/s/</code> adults | <code>/z/</code> behaviors, reporters | <code>/ɪz/</code> witnesses.<br>
Stress: com-mu-ni-<strong>CA</strong>-tion (4th from start / 2nd from end before -tion), dra-<strong>MA</strong>-tic (before -ic), il-<strong>LU</strong>-mi-nate.</p>"""
    },
    {
        "badge": "Authentic Exam — La Persévérance (Mrs Yahiaoui, 2025/2026)",
        "title": "The Second Term English Exam — Environmentally Friendly Actions",
        "authentic": True,
        "body_html": """<p><strong>Reading Comprehension:</strong> <em>Environmentally Friendly Actions and Climate Change</em> (adapted from Daily Telegraph) — greenhouse effect, fossil fuels, 4Rs (Reduce, Reuse, Recycle, Renew), planting trees.</p>
<p><strong>Text Exploration & Written Expression (20 pts):</strong><br>
1) Answer 4 reading questions + 4 True/False.<br>
2) Word formation table (verb / noun / adjective for <em>destroy, pollute, waste</em>).<br>
3) Combine pairs using <em>because</em> and <em>thus</em>.<br>
4) <strong>Conditionals (Types 0, 1, 2):</strong><br>
— If water (evaporate), it (change) from liquid to gas.<br>
— If you (recycle) your wastes, you (reduce) pollution.<br>
— If I (not/be) too short, I (be) a basketball player.<br>
5) <strong>Reported Speech</strong> + Final <code>-ed</code> (<em>polluted, stopped, contaminated, suffered</em>) + Stress (<em>deforestation, preserve, erosion, energy</em>).<br>
6) <strong>Written Expression:</strong> Causes of pollution OR Dangers of deforestation.</p>""",
        "solution_html": """<p><strong>Official Correction (Mrs Yahiaoui):</strong><br>
• Text type: <strong>c) newspaper article</strong>. True/False: a) False, b) True, c) False, d) True.<br>
• Conditionals: a) <code>evaporates / changes</code> (Type 0) | b) <code>recycle / will reduce</code> (Type 1) | c) <code>weren't / would be</code> (Type 2) | d) <code>becomes / put</code> (Type 0).<br>
• Reported Speech: He asked the scientist <em>how they could save the environment</em>. Scientists said <em>that toxic chemicals had contaminated water</em>.<br>
• Final <code>-ed</code>: <code>/t/</code> stopped | <code>/d/</code> suffered | <code>/ɪd/</code> polluted, contaminated.<br>
• Stress: de-for-es-<strong>TA</strong>-tion, pre-<strong>SERVE</strong>, e-<strong>RO</strong>-sion, <strong>EN</strong>-er-gy.</p>"""
    },
]


def apply_perseverance_updates(specs: dict) -> None:
    """Enrichit les 7 SPECs 1AS avec le cadrage et les sujets authentiques de La Persévérance."""
    pacing_notes = {
        "maths": (True, "الأستاذة آمال كيبيش",
                  "تغطية مطابقة لاختبار وفروض ثانوية المثابرة: الدالة التآلفية والقيمة المطلقة |f(x)|، الدالة المربعة، الأشعة والاستقامية، المعادلات الديكارتية للمستقيمات، والمستقيم الوسيطي (d_m)."),
        "physique": (True, "الأستاذة عياش ك.",
                     "التدرج الفعلي للفصل 2 في المثابرة: الحركة والقوة والمرجع (رمي الجلة، قانون نيوتن 1 و 3، القوى الدافعة للمركبات)، من المجهري إلى العياني (كمية المادة، الحجم المولي V_M، تحضير المحاليل)، إضافةً إلى التماسك وانكسار الضوء."),
        "sciences": (True, "الأستاذة باريك",
                     "التدرج الفعلي للفصل 2 في المثابرة (1 ج م ع ت): تأثير العوامل الترابية والمناخية على إنتاج الكتلة الحيوية (التركيب الضوئي، الدفيئات)، والتهجين والانتقاء وتحسين السلالات + استجابة العضوية للجهد العضلي."),
        "arabe": (True, "شعبة العلوم والتكنولوجيا",
                  "محاور الفصل 2 الفعلية: شعر النضال والفتوحات الإسلامية، أضرب الخبر والإنشاء، الطباق والمقابلة، والمفاعيل (المفعول لأجله، المفعول المطلق، الحال، التمييز)."),
        "islamia": (True, "الأستاذ العابد",
                    "تشمل مواضيع الفصل 2 في المثابرة أيضاً: صفات عباد الرحمن (سورة الفرقان 63–68)، وحديث ابن عباس «احفظ الله يحفظك» والإيمان بالقدر خيره وشره."),
        "francais": (False, "Mme Sibous",
                     "Progression réelle T2 à La Persévérance : la lettre ouverte (argumentation et impératif) et le texte théâtral (<em>Antigone</em> de Jean Anouilh : didascalies, conditionnel, interrogative indirecte, accord du participe passé)."),
        "anglais": (False, "Mrs Yahiaoui (2026–2027)",
                    "Term 2 Units at La Persévérance: <em>Our Findings Show</em> (Reported Speech, questionnaires, final -s, stress) &amp; <em>Environmentally Friendly / Back to Nature</em> (4Rs, Conditionals 0/1/2, final -ed) + <em>All about space tourism</em> (leaflet, future progressive, clauses of result/concession)."),
    }

    eval_map = {
        "maths": MATHS_EVALS,
        "physique": PHYSIQUE_EVALS,
        "sciences": SNV_EVALS,
        "islamia": ISLAMIA_EVALS,
        "francais": FRANCAIS_EVALS,
        "anglais": ANGLAIS_EVALS,
    }

    for key, spec in specs.items():
        if key in pacing_notes:
            rtl, teacher, body = pacing_notes[key]
            banner = _pacing_banner(rtl, teacher, body)
            if spec.get("chapters"):
                ch0 = spec["chapters"][0]
                if "La Persévérance" not in ch0["step1_html"] and "المثابرة" not in ch0["step1_html"]:
                    ch0["step1_html"] = banner + ch0["step1_html"]
            if "المثابرة" not in spec.get("sources_note", "") and "La Persévérance" not in spec.get("sources_note", ""):
                spec["sources_note"] = spec.get("sources_note", "") + " + مواضيع وتدرج ثانوية المثابرة (2025–2027)"

        if key in eval_map:
            existing_titles = {e["title"] for e in spec.get("evaluations", [])}
            for ev in eval_map[key]:
                if ev["title"] not in existing_titles:
                    spec["evaluations"].append(ev)
