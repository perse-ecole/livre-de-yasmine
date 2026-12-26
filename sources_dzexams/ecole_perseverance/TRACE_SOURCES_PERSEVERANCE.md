# Traçabilité des Sources Réelles — École La Persévérance (المثابرة) 2025–2027

Dépôt local des sources : `sources_dzexams/ecole_perseverance/`

## 1. Ryan — 1AS TCST (Trimestre 2, 2026–2027)
Module d'intégration : `generateur/ryan_1as_perseverance.py` (appelé par `ryan_1as_part1_sci.py` et `ryan_1as_part2_lang.py`).

| Matière | Fichier(s) source(s) | Enseignant(e) | Intégration dans `1AS/<matière>/` |
|---|---|---|---|
| Mathématiques | `فرض.docx`, `exemm (3).pdf` | Mme Amal Kibiche | 2 sujets authentiques (Devoir T2 vecteurs/droites + Compo T2 fonctions/géométrie/EN) + cadrage T2 |
| Sciences Physiques | `Devoir 2 phys 1as.pdf`, `Examen 2 physique 1as.pdf`, `التوزيع_السنوي_العلوم_الفيزيائية...pdf` | Ayache K. | 2 sujets authentiques (Devoir T2 jet de projectile/inertie + Compo T2 Newton 3/Hamoud Boualem/NaOH) + cadrage T2 |
| SNV (Sciences) | `compo 2-1AS - SVT - 2025.pdf`, `compo 2-1AS - SVT- Correction - 2025.pdf`, `Répartition_SVT_-1AS_-2026.pdf` | Mme Barik | Compo T2 authentique + barème officiel (Tomate/Facteurs externes + Hybridation bovine) + cadrage T2 |
| Sciences Islamiques | `تربية اسلامية.pdf` | Pr. El-Abed | Devoir T2 authentique (Sourate Al-Fourqane 63-68 + Hadith Ibn Abbas) + cadrage T2 |
| Français | `devoir 2 eme trimestre 1 as.docx`, `composition 1as francais.docx` | Mme Sibous | 2 sujets authentiques (Devoir *Antigone* + Compo *Lettre ouverte ONU*) + cadrage T2 |
| Anglais | `1as our findings show 2026.pdf`, `1as environmentally friendly 2026.pdf`, `1AS YEARLY PLANNING   2026 2027.docx` | Mrs Yahiaoui | 2 sujets authentiques avec corrigés officiels + cadrage T2 (*Our findings*, *Environment*, *Space tourism*) |
| Langue Arabe | `التوزيع_السنوي_لغة_عربية...pdf`, `تدرج_الفصل_الأول...pdf` | — | Cadrage T2 réel (شعر النضال والفتوحات، الخبر والإنشاء، الطباق والمقابلة، الحال والتمييز والمفعول لأجله والمطلق) |
| Histoire-Géo (archives conservées) | `فرض 1 ف 2 المثابرة - Copie - Copie.pdf`, `اختبار فصل 1 سنة 1.pdf` | — | Archivés dans `sources_dzexams/ecole_perseverance/1AS/` (portail 1AS centré sur les 7 matières principales) |

## 2. Yasmine — 2AP / CE1 (Trimestre 2, 2025–2026)

| Tome / Matière | Fichier(s) source(s) | Enseignant(e) | Intégration |
|---|---|---|---|
| Tome 1 — Maths | `اختبار الفصل الثاني في مادة الرياضيات 2ap.pdf` | Mmes Temmal & Ghabbache | `generateur/maths_2ap_onps.py` (Sujet modèle T2 La Persévérance) |
| Tome 2 — Français CE1 | `sujet de composition CE1 2ème trim.docx` | Mme Drif | `generateur/banque_sujets.py` (`FRANCAIS_BANK["2AP"]` : *Petit Indien* + dictée *L'Averse*) |
| Tome 3 — Arabe & Dictée | `اختبار الفصل الثاني في اللغة العربية^.docx`, `...تصحيح.docx`, `اختبار الفصل الثاني في الكتابة والاملاء.docx`, `كتابة واملاء سنة 2.docx` | Mme Ghabbache | `generateur/banque_sujets.py` (`ARABE_BANK["2AP"]` : *تنظيف الحي* + تصحيح رسمي + إملاء *حديقة التجارب*) |
| Tome 4 — Éduc. Islamique | `اختبار الفصل الثاني في التربية الاسلامية ^.docx` | Mmes Ghabbache & Temmal | `2AP/build_tome4.py` (`build_exams_ar` : تقييم الفصل الثاني — الوضوء، أركان الإيمان، سورة الماعون) |
