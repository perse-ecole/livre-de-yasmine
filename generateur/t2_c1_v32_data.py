V32_EXERCISES = [
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F01:</strong> عيّن <span class=\"ltr\">D<sub>f</sub></span> لـ <span class=\"ltr\">f(x) = 1/(x − 5)</span>.<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F01:</strong> نبحث عن مجموعة تعريف <span class=\"ltr\">f(x) = 1/(x−5)</span>. شرط الوجود هو عدم انعدام المقام: <span class=\"ltr\">x − 5 ≠ 0</span>، أي <span class=\"ltr\">x ≠ 5</span>. إذن <strong><span class=\"ltr\">D<sub>f</sub> = R \\ {5}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F02:</strong> عيّن <span class=\"ltr\">D<sub>f</sub></span> لـ <span class=\"ltr\">f(x) = (x+1)/(x+4)</span>.<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F02:</strong> بالنسبة إلى <span class=\"ltr\">f(x) = (x+1)/(x+4)</span>، نضع <span class=\"ltr\">x + 4 ≠ 0 ⇔ x ≠ −4</span>. نستبعد القيمة الممنوعة <span class=\"ltr\">−4</span>، فنحصل على <strong><span class=\"ltr\">D<sub>f</sub> = R \\ {−4}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F03:</strong> عيّن <span class=\"ltr\">D<sub>f</sub></span> لـ <span class=\"ltr\">f(x) = 2/(x² + 3)</span>.<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F03:</strong> في <span class=\"ltr\">f(x) = 2/(x²+3)</span>، نعلم أنّ <span class=\"ltr\">x² ≥ 0</span> لكل <span class=\"ltr\">x ∈ R</span>، بإضافة <span class=\"ltr\">3</span> نجد <span class=\"ltr\">x² + 3 ≥ 3 &gt; 0</span>. المقام لا ينعدم أبداً، إذن <strong><span class=\"ltr\">D<sub>f</sub> = R</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F04:</strong> احسب <span class=\"ltr\">f(0)</span> و<span class=\"ltr\">f(2)</span> لـ <span class=\"ltr\">f(x) = (x+1)/(x−1)</span>.<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F04:</strong> مجموعة التعريف هي <span class=\"ltr\">R \\ {1}</span>. بما أنّ <span class=\"ltr\">0</span> و<span class=\"ltr\">2</span> يختلفان عن <span class=\"ltr\">1</span>، نحسب: <span class=\"ltr\">f(0) = (0+1)/(0−1) = <strong>−1</strong></span>، و<span class=\"ltr\">f(2) = (2+1)/(2−1) = <strong>3</strong></span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F05:</strong> هل <span class=\"ltr\">3</span> ينتمي إلى مجموعة تعريف <span class=\"ltr\">(x+2)/(x−3)</span>؟<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F05:</strong> نعوّض <span class=\"ltr\">x = 3</span> في مقام <span class=\"ltr\">(x+2)/(x−3)</span> فنجد <span class=\"ltr\">3 − 3 = 0</span>. القسمة على الصفر غير معرّفة، لذا <strong>لا، <span class=\"ltr\">3</span> لا ينتمي إلى مجموعة التعريف</strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F06:</strong> حلّ في <span class=\"ltr\">R \\ {1}</span> المعادلة <span class=\"ltr\">(x − 4)/(x − 1) = 0</span>.<div class=\"lines\">",
    "hint": "عيّن القيم التي تعدم المقام واستثنِها من ℝ.",
    "solution": "<p><strong>C1-F06:</strong> على <span class=\"ltr\">R \\ {1}</span>، ينعدم الكسر إذا وفقط إذا انعدم بسطه: <span class=\"ltr\">x − 4 = 0 ⇔ x = 4</span>. وبما أنّ <span class=\"ltr\">4 ≠ 1</span> فهو مقبول: <strong><span class=\"ltr\">S = {4}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F07:</strong> حلّ في <span class=\"ltr\">R \\ {0}</span> المعادلة <span class=\"ltr\">(2x + 6)/x = 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-F07:</strong> على <span class=\"ltr\">R \\ {0}</span>، نحلّ <span class=\"ltr\">2x + 6 = 0 ⇔ 2x = −6 ⇔ x = −3</span>. وبما أنّ <span class=\"ltr\">−3 ≠ 0</span>، فإنّ <strong><span class=\"ltr\">S = {−3}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F08:</strong> ادرس إشارة المقام <span class=\"ltr\">x + 2</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-F08:</strong> نحلّ <span class=\"ltr\">x + 2 = 0 ⇔ x = −2</span>. معامل <span class=\"ltr\">x</span> موجب (<span class=\"ltr\">1 &gt; 0</span>)؛ جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>−2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>x + 2</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n</table> سالب على <span class=\"ltr\">]−∞;−2[</span> وموجب على <span class=\"ltr\">]−2;+∞[</span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F09:</strong> ادرس إشارة البسط <span class=\"ltr\">3 − x</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-F09:</strong> نحلّ <span class=\"ltr\">3 − x = 0 ⇔ x = 3</span>. معامل <span class=\"ltr\">x</span> سالب (<span class=\"ltr\">−1 &lt; 0</span>)؛ جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>3</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>3 − x</span></th><td></td><td><span class='ltr'>+</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>−</span></td><td></td></tr>\n</table> موجب على <span class=\"ltr\">]−∞;3[</span> وسالب على <span class=\"ltr\">]3;+∞[</span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "easy",
    "level_label": "سهل 🟢",
    "prompt": "<strong>C1-F10:</strong> اكتب <span class=\"ltr\">1 + 2/(x−1)</span> على شكل كسر واحد.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-F10:</strong> على <span class=\"ltr\">R \\ {1}</span>، نكتب <span class=\"ltr\">1 = (x−1)/(x−1)</span> ثم نجمع البسطين: <span class=\"ltr\">[(x−1)+2]/(x−1) = <strong>(x+1)/(x−1)</strong></span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M01:</strong> عيّن <span class=\"ltr\">D<sub>f</sub></span> لـ <span class=\"ltr\">(x+1)/(x² − 4)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M01:</strong> نحلّل المقام بمتطابقة الفرق بين مربعين: <span class=\"ltr\">x² − 4 = (x−2)(x+2)</span>. ينعدم عند <span class=\"ltr\">−2</span> و<span class=\"ltr\">2</span>، إذن <strong><span class=\"ltr\">D<sub>f</sub> = R \\ {−2 ; 2}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M02:</strong> اكتب <span class=\"ltr\">(2x + 5)/(x + 1)</span> على الشكل <span class=\"ltr\">α + β/(x + 1)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M02:</strong> على <span class=\"ltr\">R \\ {−1}</span>، نُظهر <span class=\"ltr\">(x+1)</span> في البسط: <span class=\"ltr\">2x + 5 = 2(x+1) + 3</span>. بالقسمة نحصل على <strong><span class=\"ltr\">2 + 3/(x+1)</span></strong> (أي <span class=\"ltr\">α = 2, β = 3</span>).</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M03:</strong> حلّ في <span class=\"ltr\">R \\ {−2}</span> المتراجحة <span class=\"ltr\">(x − 1)/(x + 2) ≥ 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M03:</strong> جذر البسط <span class=\"ltr\">1</span> (مغلق لأنّ <span class=\"ltr\">≥ 0</span>)، قيمة ممنوعة <span class=\"ltr\">−2</span> (مفتوح دائماً). جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>−2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>1</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>x − 1</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>x + 2</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>(x−1)/(x+2)</span></th><td></td><td><strong>+</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>−</strong></td><td><span class='ltr'>0</span></td><td><strong>+</strong></td><td></td></tr>\n</table> <strong><span class=\"ltr\">S = ]−∞ ; −2[ ∪ [1 ; +∞[</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M04:</strong> حلّ في <span class=\"ltr\">R \\ {3}</span> المتراجحة <span class=\"ltr\">(2x + 4)/(x − 3) &lt; 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M04:</strong> جذر البسط <span class=\"ltr\">2x+4 = 0 ⇔ x = −2</span>، قيمة ممنوعة <span class=\"ltr\">x = 3</span>. لأنّ المتراجحة تامة (<span class=\"ltr\">&lt; 0</span>)، نفتح المجالين: <strong><span class=\"ltr\">S = ]−2 ; 3[</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M05:</strong> اختزل <span class=\"ltr\">(x² − 9)/(x − 3)</span> على <span class=\"ltr\">R \\ {3}</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M05:</strong> على <span class=\"ltr\">R \\ {3}</span>، <span class=\"ltr\">(x²−9)/(x−3) = (x−3)(x+3)/(x−3) = <strong>x + 3</strong></span> مع التنبيه إلى بقاء <span class=\"ltr\">3</span> خارج مجموعة التعريف.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M06:</strong> حلّ في <span class=\"ltr\">R \\ {1}</span> المعادلة <span class=\"ltr\">(x² − 1)/(x − 1) = 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M06:</strong> على <span class=\"ltr\">R \\ {1}</span>، <span class=\"ltr\">(x−1)(x+1) = 0</span> تعطي <span class=\"ltr\">x = 1</span> (مرفوض لأنّه قيمة ممنوعة) أو <span class=\"ltr\">x = −1</span>. إذن <strong><span class=\"ltr\">S = {−1}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M07:</strong> أنشئ جدول إشارة <span class=\"ltr\">(x + 3)/(2 − x)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M07:</strong> جذر البسط <span class=\"ltr\">−3</span>، قيمة ممنوعة <span class=\"ltr\">2</span>. جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>−3</span></td><td><span class='ltr'></span></td><td><span class='ltr'>2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>x + 3</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>2 − x</span></th><td></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>−</span></td><td></td></tr>\n<tr><th><span class='ltr'>(x+3)/(2−x)</span></th><td></td><td><strong>−</strong></td><td><span class='ltr'>0</span></td><td><strong>+</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>−</strong></td><td></td></tr>\n</table> سالب على <span class=\"ltr\">]−∞;−3[</span>، موجب على <span class=\"ltr\">]−3;2[</span>، سالب على <span class=\"ltr\">]2;+∞[</span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M08:</strong> حدّد شعاع الانسحاب المرتبط بـ <span class=\"ltr\">y = 2 + 3/(x − 1)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M08:</strong> العبارة <span class=\"ltr\">y = 2 + 3/(x−1)</span> تُستنتج من <span class=\"ltr\">y = 3/x</span> بالانسحاب الذي شعاعه <strong><span class=\"ltr\">u→(1 ; 2)</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M09:</strong> قارن بين <span class=\"ltr\">f(x) = (x+1)/(x−2)</span> و<span class=\"ltr\">0</span> عند <span class=\"ltr\">x = 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M09:</strong> <span class=\"ltr\">0 ∈ R \\ {2}</span>. نحسب <span class=\"ltr\">f(0) = (0+1)/(0−2) = −1/2</span>، وبما أنّ <span class=\"ltr\">−1/2 &lt; 0</span> فإنّ <strong><span class=\"ltr\">f(0) &lt; 0</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "med",
    "level_label": "متوسط 🟡",
    "prompt": "<strong>C1-M10:</strong> بسّط <span class=\"ltr\">1/(x − 1) − 1/(x + 1)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-M10:</strong> على <span class=\"ltr\">R \\ {−1 ; 1}</span>، نوحّد المقامات: <span class=\"ltr\">[(x+1) − (x−1)] / (x²−1) = <strong>2 / (x² − 1)</strong></span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A01:</strong> عيّن <span class=\"ltr\">D<sub>f</sub></span> لـ <span class=\"ltr\">(x − 1)/(x² − 5x + 6)</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A01:</strong> نحلّل المقام: <span class=\"ltr\">x² − 5x + 6 = (x−2)(x−3)</span>. القيمتان الممنوعتان هما <span class=\"ltr\">2</span> و<span class=\"ltr\">3</span>، إذن <strong><span class=\"ltr\">D<sub>f</sub> = R \\ {2 ; 3}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A02:</strong> بيّن أنّ <span class=\"ltr\">(3x − 2)/(x − 1) = 3 + 1/(x − 1)</span> واستنتج تغيّراتها.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A02:</strong> نتحقّق أنّ <span class=\"ltr\">3 + 1/(x−1) = (3x−2)/(x−1)</span>. بما أنّ <span class=\"ltr\">1 &gt; 0</span>، الدالة <strong>متناقصة تماماً</strong> على <span class=\"ltr\">]−∞;1[</span> وعلى <span class=\"ltr\">]1;+∞[</span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A03:</strong> حلّ في <span class=\"ltr\">R \\ {−1 ; 2}</span> المتراجحة <span class=\"ltr\">(x − 3)/((x+1)(x−2)) ≤ 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A03:</strong> جذر البسط <span class=\"ltr\">3</span> (مغلق)، قيمتان ممنوعتان <span class=\"ltr\">−1</span> و<span class=\"ltr\">2</span> (مفتوحتان). جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>−1</span></td><td><span class='ltr'></span></td><td><span class='ltr'>2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>3</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>x − 3</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>−</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>(x+1)(x−2)</span></th><td></td><td><span class='ltr'>+</span></td><td class='dbl'><span class='ltr'>‖</span></td><td><span class='ltr'>−</span></td><td class='dbl'><span class='ltr'>‖</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>الكسر</span></th><td></td><td><strong>−</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>+</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>−</strong></td><td><span class='ltr'>0</span></td><td><strong>+</strong></td><td></td></tr>\n</table> <strong><span class=\"ltr\">S = ]−∞ ; −1[ ∪ ]2 ; 3]</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A04:</strong> حلّ في <span class=\"ltr\">R \\ {2}</span> المعادلة <span class=\"ltr\">(x² − 3x + 2)/(x − 2) = 0</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A04:</strong> على <span class=\"ltr\">R \\ {2}</span>، <span class=\"ltr\">x² − 3x + 2 = (x−1)(x−2) = 0</span>. نستبعد <span class=\"ltr\">x = 2</span> لأنّه ممنوع، فتبقى <strong><span class=\"ltr\">S = {1}</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A05:</strong> ادرس شفعية <span class=\"ltr\">f(x) = x / (x² + 1)</span> على <span class=\"ltr\">R</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A05:</strong> <span class=\"ltr\">D<sub>f</sub> = R</span> متناظرة حول <span class=\"ltr\">0</span>، و<span class=\"ltr\">f(−x) = (−x)/((x)²+1) = −f(x)</span>؛ إذن <span class=\"ltr\">f</span> <strong>دالة فردية</strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A06:</strong> ادرس شفعية <span class=\"ltr\">g(x) = 1 / (x² − 4)</span> على <span class=\"ltr\">R \\ {−2 ; 2}</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A06:</strong> <span class=\"ltr\">D<sub>g</sub> = R \\ {−2 ; 2}</span> متناظرة حول <span class=\"ltr\">0</span>، و<span class=\"ltr\">g(−x) = 1/(x²−4) = g(x)</span>؛ إذن <span class=\"ltr\">g</span> <strong>دالة زوجية</strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A07:</strong> قارن <span class=\"ltr\">f(x) = (2x+1)/(x+1)</span> مع <span class=\"ltr\">2</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A07:</strong> نحسب الفرق على <span class=\"ltr\">R \\ {−1}</span>: <span class=\"ltr\">f(x) − 2 = −1/(x+1)</span>. يكون <span class=\"ltr\">f(x) &lt; 2</span> إذا كان <span class=\"ltr\">x &gt; −1</span>، و<span class=\"ltr\">f(x) &gt; 2</span> إذا كان <span class=\"ltr\">x &lt; −1</span>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A08:</strong> حلّ في <span class=\"ltr\">R \\ {0}</span> المتراجحة <span class=\"ltr\">1/x ≤ 2</span>.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A08:</strong> نكتب <span class=\"ltr\">1/x − 2 ≤ 0 ⇔ (1 − 2x)/x ≤ 0</span> على <span class=\"ltr\">R \\ {0}</span>. جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>0</span></td><td><span class='ltr'></span></td><td><span class='ltr'>1/2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>1 − 2x</span></th><td></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>−</span></td><td></td></tr>\n<tr><th><span class='ltr'>x</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>(1−2x)/x</span></th><td></td><td><strong>−</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>+</strong></td><td><span class='ltr'>0</span></td><td><strong>−</strong></td><td></td></tr>\n</table> <strong><span class=\"ltr\">S = ]−∞ ; 0[ ∪ [1/2 ; +∞[</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A09:</strong> عيّن قيم <span class=\"ltr\">x</span> التي تجعل <span class=\"ltr\">(x+2)/(x−4)</span> معرّفة وموجبة.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A09:</strong> المطلوب إيجابية <strong>تامّة</strong> (<span class=\"ltr\">&gt; 0</span>) لـ <span class=\"ltr\">(x+2)/(x−4)</span>. جذر البسط <span class=\"ltr\">−2</span> (مفتوح لأنّ <span class=\"ltr\">f(−2)=0</span>)، قيمة ممنوعة <span class=\"ltr\">4</span> (مفتوح). جدول الإشارة:<table class='sign-table'><tr><th><span class='ltr'>x</span></th><td><span class='ltr'>−∞</span></td><td><span class='ltr'></span></td><td><span class='ltr'>−2</span></td><td><span class='ltr'></span></td><td><span class='ltr'>4</span></td><td><span class='ltr'></span></td><td><span class='ltr'>+∞</span></td></tr><tr><th><span class='ltr'>x + 2</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>x − 4</span></th><td></td><td><span class='ltr'>−</span></td><td><span class='ltr'>|</span></td><td><span class='ltr'>−</span></td><td><span class='ltr'>0</span></td><td><span class='ltr'>+</span></td><td></td></tr>\n<tr><th><span class='ltr'>(x+2)/(x−4)</span></th><td></td><td><strong>+</strong></td><td><span class='ltr'>0</span></td><td><strong>−</strong></td><td class='dbl'><span class='ltr'>‖</span></td><td><strong>+</strong></td><td></td></tr>\n</table> <strong><span class=\"ltr\">S = ]−∞ ; −2[ ∪ ]4 ; +∞[</span></strong>.</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  },
  {
    "level": "hard",
    "level_label": "متقدّم 🔴",
    "prompt": "<strong>C1-A10:</strong> مسألة: نسبة <span class=\"ltr\">(20 + x)/(40 + x)</span> في تمرين تركيبي — ادرس شروط وجودها.<div class=\"lines\">",
    "hint": "حدّد أولاً القيمة الممنوعة (التي تعدم المقام) ثم ادرس إشارة البسط والمقام.",
    "solution": "<p><strong>C1-A10:</strong> شرط الوجود الجبري: <span class=\"ltr\">40 + x ≠ 0 ⇔ <strong>D = R \\ {−40}</strong></span> (وفي المسائل الواقعية ذات المقادير الموجبة يُشترط عادةً <span class=\"ltr\">x ≥ 0</span>).</p>",
    "rule": "نموذج T2-C1 V3.2 — الدوال الناطقة: Q(x) ≠ 0 والمجال مفتوح دائماً عند القيمة الممنوعة.",
    "common_error": "إغلاق المجال عند القيمة الممنوعة أو الخلط بين جذر البسط وجذر المقام."
  }
]
