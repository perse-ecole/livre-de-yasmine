"""Ajouts pédagogiques et ergonomiques 2AP : Chronomaths, Numération bilingue, Problèmes 2 étapes, Seyès, Dictées, Grammaire & Quiz."""
from __future__ import annotations

import html


def build_2ap_maths_ajouts(start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère 10 pages : Chronomaths (T1-T3), Numération bilingue FR/AR & Problèmes à double opération (FR + AR)."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    # 1. Chronomaths (3 pages : T1, T2, T3 — 3 mini-séries de 10 calculs par page)
    chrono_data = [
        ("Trimestre 1", "Chronomaths T1 · Additions & Compléments à 10", [
            ("Série A (0–20)", ["5+4=", "7+3=", "8+2=", "6+5=", "9+1=", "10+4=", "12+3=", "15+2=", "8+6=", "9+7="], "9,10,10,11,10,14,15,17,14,16"),
            ("Série B (Soustractions)", ["10−3=", "10−6=", "9−4=", "12−2=", "15−5=", "18−4=", "14−3=", "19−7=", "20−5=", "16−8="], "7,4,5,10,10,14,11,12,15,8"),
            ("Série C (Dizaines)", ["20+10=", "30+20=", "40+5=", "50+8=", "60−10=", "35+10=", "48−10=", "24+5=", "59−9=", "60+9="], "30,50,45,58,50,45,38,29,50,69"),
        ]),
        ("Trimestre 2", "Chronomaths T2 · Doubles, Retenues & jusqu'à 500", [
            ("Série A (Doubles & Moitiés)", ["Double 7=", "Double 9=", "Double 15=", "Double 25=", "Double 40=", "Moitié 12=", "Moitié 18=", "Moitié 30=", "Moitié 50=", "Moitié 100="], "14,18,30,50,80,6,9,15,25,50"),
            ("Série B (Calculs rapides)", ["38+12=", "47+15=", "64−14=", "85−25=", "100+40=", "200+75=", "350+50=", "400−100=", "120+80=", "250−50="], "50,62,50,60,140,275,400,300,200,200"),
            ("Série C (Tables 2 et 5)", ["2×4=", "2×7=", "2×9=", "5×3=", "5×6=", "5×8=", "5×10=", "2×10=", "5×7=", "2×6="], "8,14,18,15,30,40,50,20,35,12"),
        ]),
        ("Trimestre 3", "Chronomaths T3 · Centaines & Tables 2, 3, 4, 5", [
            ("Série A (Tables 3 et 4)", ["3×4=", "3×6=", "3×8=", "3×9=", "4×3=", "4×5=", "4×7=", "4×8=", "4×9=", "3×7="], "12,18,24,27,12,20,28,32,36,21"),
            ("Série B (Jusqu'à 999)", ["500+300=", "750+50=", "800−200=", "999−99=", "450+150=", "620−20=", "300+450=", "900−450=", "840+60=", "999+0="], "800,800,600,900,600,600,750,450,900,999"),
            ("Série C (Défi Champion)", ["5×9=", "4×6=", "3×5=", "2×8=", "10×7=", "45+55=", "120+180=", "500−250=", "88+12=", "100−35="], "45,24,15,16,70,100,300,250,100,65"),
        ]),
    ]
    for trim, title, series in chrono_data:
        blocks = ""
        ans_parts = []
        for s_title, items, s_ans in series:
            pills = "".join(f'<div class="math-pill" style="border-color:#000; color:#000;"><span>{html.escape(q)}</span><span class="blank"></span></div>' for q in items)
            blocks += f"""
            <div class="ex-card" style="margin-bottom:2.5mm;">
              <div class="chrono-box"><span>⏱️ {html.escape(s_title)}</span><span>Temps : ___ min ___ s &nbsp;|&nbsp; Score : ___ / 10</span></div>
              <div class="grid-5" style="display:grid; grid-template-columns:repeat(5, 1fr); gap:2mm;">{pills}</div>
            </div>
            """
            ans_parts.append(f"{s_title}: {s_ans}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">حِسَابٌ ذِهْنِيٌّ سَرِيعٌ</span></div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{blocks}</div>
        """
        pages.append(f"""<section class="page tome1"><div class="page-header"><span class="page-kicker">CHRONOMATHS · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 1</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", " | ".join(ans_parts)))
        pg += 1

    # 2. Numération bilingue FR/AR (<, >, = et Chiffres <-> Lettres)
    num_data = [
        ("Trimestre 1", "Numération Bilingue T1 (0–69)", "27 ___ 72  |  40 + 8 ___ 48  |  59 ___ 61  |  35 ___ 53", "< ; = ; < ; <",
         "38 → trente-huit (ثَمَانِيَةٌ وَثَلَاثُونَ) | Cinquante-quatre = ____ | سِتُّونَ = ____", "54 ; 60"),
        ("Trimestre 2", "Numération Bilingue T2 (0–500)", "145 ___ 154  |  200 + 30 ___ 230  |  389 ___ 398  |  410 ___ 401", "< ; = ; < ; >",
         "246 → ________________________ | مِئَتَانِ وَخَمْسُونَ = ____ | Trois cent neuf = ____", "deux cent quarante-six ; 250 ; 309"),
        ("Trimestre 3", "Numération Bilingue T3 (0–999)", "675 ___ 765  |  800 + 90 + 4 ___ 894  |  990 ___ 909  |  512 ___ 521", "< ; = ; > ; <",
         "784 → ________________________ | تِسْعُمِئَةٍ وَخَمْسَةٌ = ____ | Six cent quarante = ____", "sept cent quatre-vingt-quatre ; 905 ; 640"),
    ]
    for trim, title, q_cmp, a_cmp, q_let, a_let in num_data:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">الْأَعْدَادُ وَالْمُقَارَنَةُ</span></div>
        <div class="ex-card" style="margin-bottom:3mm;">
          <div class="ex-head"><span class="ex-num">1. Compare avec &lt; , &gt; ou = (قَارِنْ بِـ &lt; أَوْ &gt; أَوْ =)</span><span class="ex-pts">4 pts</span></div>
          <p style="color:#000; font-size:11pt; font-weight:700;">{html.escape(q_cmp)}</p>
          <div class="math-grid-area" style="min-height:18mm;"></div>
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">2. Chiffres ↔ Lettres FR &amp; AR (بِالْأَرْقَامِ وَالْحُرُوفِ)</span><span class="ex-pts">6 pts</span></div>
          <p style="color:#000; font-size:10.5pt; line-height:1.9;">{html.escape(q_let)}</p>
          <div class="math-grid-area" style="min-height:36mm;"></div>
        </div>
        """
        pages.append(f"""<section class="page tome1"><div class="page-header"><span class="page-kicker">NUMÉRATION BILINGUE · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 1</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", f"1) {a_cmp} | 2) {a_let}"))
        pg += 1

    # 3. Problèmes à double opération bilingues FR + AR (4 pages = 8 problèmes)
    probs = [
        ("Trimestre 2", "Problèmes à 2 étapes · T2 (1)",
         "Yasmine achète un cahier à 85 DA et un stylo à 45 DA. Elle paie avec un billet de 200 DA. Combien lui rend le vendeur ?",
         "اِشْتَرَتْ يَاسْمِينُ كُرَّاسًا بِـ ٨٥ دج وَقَلَمًا بِـ ٤٥ دج، وَدَفَعَتْ ٢٠٠ دج. كَمْ يَرُدُّ لَهَا الْبَائِعُ؟", "85+45=130 ; 200−130=70 DA",
         "Dans un bus, il y a 34 passagers. Au premier arrêt, 12 montent et 8 descendent. Combien y a-t-il de passagers ?",
         "فِي الْحَافِلَةِ ٣٤ رَاكِبًا. صَعِدَ ١٢ رَاكِبًا وَنَزَلَ ٨. كَمْ رَاكِبًا أَصْبَحَ فِي الْحَافِلَةِ؟", "34+12=46 ; 46−8=38 passagers"),
        ("Trimestre 2", "Problèmes à 2 étapes · T2 (2)",
         "Un boulanger prépare 120 pains le matin et 80 l'après-midi. Il en vend 145. Combien de pains reste-t-il ?",
         "حَضَّرَ الْخَبَّازُ ١٢٠ خُبْزَةً صَبَاحًا وَ٨٠ مَسَاءً، وَبَاعَ ١٤٥ خُبْزَةً. كَمْ بَقِيَ لَهُ؟", "120+80=200 ; 200−145=55 pains",
         "Amine a 45 billes. Son ami Karim lui en donne 25. Amine en perd ensuite 14. Combien de billes a-t-il ?",
         "عِنْدَ أَمِينَ ٤٥ كُرَةً، أَعْطَاهُ كَرِيمٌ ٢٥ كُرَةً، ثُمَّ ضَاعَتْ مِنْهُ ١٤ كُرَةً. كَمْ بَقِيَ مَعَهُ؟", "45+25=70 ; 70−14=56 billes"),
        ("Trimestre 3", "Problèmes à 2 étapes · T3 (1)",
         "Maman achète 4 boîtes de 6 gâteaux chacune. Les enfants mangent 9 gâteaux. Combien de gâteaux reste-t-il ?",
         "اِشْتَرَتِ الْأُمُّ ٤ عُلَبٍ فِي كُلِّ عُلْبَةٍ ٦ حَلْوَيَاتٍ. أَكَلَ الْأَطْفَالُ ٩ حَلْوَيَاتٍ. كَمْ بَقِيَ؟", "4×6=24 ; 24−9=15 gâteaux",
         "Un verger compte 3 rangées de 10 oliviers et 15 figuiers. Combien d'arbres y a-t-il en tout ?",
         "فِي الْبُسْتَانِ ٣ صُفُوفٍ مِنَ الزَّيْتُونِ (١٠ فِي كُلِّ صَفٍّ) وَ١٥ شَجَرَةَ تِينٍ. مَا مَجْمُوعُ الْأَشْجَارِ؟", "3×10=30 ; 30+15=45 arbres"),
        ("Trimestre 3", "Problèmes à 2 étapes · T3 (2)",
         "Un libraire vend 5 livres à 100 DA l'un et un dictionnaire à 350 DA. Quelle somme totale reçoit-il ?",
         "بَاعَ الْكَتَبِيُّ ٥ كُتُبٍ بِـ ١٠٠ دج لِلْكِتَابِ وَقَامُوسًا بِـ ٣٥٠ دج. كَمْ قَبَضَ فِي الْمَجْمُوعِ؟", "5×100=500 ; 500+350=850 DA",
         "Une citerne contient 500 L d'eau. On arrose avec 150 L le matin et 125 L le soir. Combien de litres reste-t-il ?",
         "فِي الْخَزَّانِ ٥٠٠ ل مِنَ الْمَاءِ، اِسْتُعْمِلَ ١٥٠ ل صَبَاحًا وَ١٢٥ ل مَسَاءً. كَمْ لِتْرًا بَقِيَ؟", "150+125=275 ; 500−275=225 L"),
    ]
    for trim, title, fr1, ar1, ans1, fr2, ar2, ans2 in probs:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar" dir="rtl">مَسَائِلُ بِمَرْحَلَتَيْنِ</span></div>
        <div class="ex-card" style="margin-bottom:3mm;">
          <div class="ex-head"><span class="ex-num">Problème 1 (FR / AR)</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#000; margin-bottom:1mm;">{html.escape(fr1)}</p>
          <p class="ar" dir="rtl" style="color:#0f3e6e; text-align:right; font-size:10.5pt;">{html.escape(ar1)}</p>
          <div class="math-grid-area" style="min-height:24mm;">1) _______________________ &nbsp;&nbsp; 2) _______________________</div>
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Problème 2 (FR / AR)</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#000; margin-bottom:1mm;">{html.escape(fr2)}</p>
          <p class="ar" dir="rtl" style="color:#0f3e6e; text-align:right; font-size:10.5pt;">{html.escape(ar2)}</p>
          <div class="math-grid-area" style="min-height:24mm;">1) _______________________ &nbsp;&nbsp; 2) _______________________</div>
        </div>
        """
        pages.append(f"""<section class="page tome1"><div class="page-header"><span class="page-kicker">PROBLÈMES DOUBLE OPÉRATION · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 1</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", f"P1: {ans1} | P2: {ans2}"))
        pg += 1

    return pages, answers, pg


def build_2ap_francais_ajouts(start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère 8 pages pour Tome 2 (2AP) : Leçon visuelle Grammaire (Nom/Verbe/Déterminant), 6 Dictées Seyès & Quiz Points de langue."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    # 1. Leçon très visuelle de Grammaire (Nom, Verbe, Déterminant) + Exercices Seyès (2 pages)
    body_gram1 = """
    <div class="sheet-title-row"><h2 class="sheet-title">Leçon Visuelle : Les Classes de Mots</h2><span class="sheet-title-ar">Grammaire CE1</span></div>
    <div class="tip-box"><strong>Astuce :</strong> Dans une phrase, chaque mot a un rôle précis comme les pièces d'un puzzle !</div>
    <div style="display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; margin-bottom:3.5mm;">
      <div class="ex-card" style="border:2px solid #2563eb; background:#eff6ff; text-align:center;">
        <div style="font-size:12pt; font-weight:900; color:#1d4ed8;">1. LE DÉTERMINANT</div>
        <p style="color:#000; font-size:9.5pt;">C'est le petit mot devant le nom.<br/><strong>le · la · l' · les<br/>un · une · des</strong></p>
      </div>
      <div class="ex-card" style="border:2px solid #16a34a; background:#f0fdf4; text-align:center;">
        <div style="font-size:12pt; font-weight:900; color:#15803d;">2. LE NOM</div>
        <p style="color:#000; font-size:9.5pt;">Il désigne une personne, un animal ou une chose.<br/><strong>chat · école · Yasmine · pomme</strong></p>
      </div>
      <div class="ex-card" style="border:2px solid #dc2626; background:#fef2f2; text-align:center;">
        <div style="font-size:12pt; font-weight:900; color:#b91c1c;">3. LE VERBE</div>
        <p style="color:#000; font-size:9.5pt;">Il indique l'action.<br/><strong>mange · court · lit · joue · dort</strong></p>
      </div>
    </div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">Exemple &amp; Observation</span></div>
      <p style="font-size:12pt; color:#000; text-align:center; margin:4mm 0;">
        <span style="color:#1d4ed8; font-weight:900;">Le</span> (déterminant) &nbsp;
        <span style="color:#15803d; font-weight:900;">chat</span> (nom) &nbsp;
        <span style="color:#b91c1c; font-weight:900;">dort</span> (verbe).
      </p>
      <p style="color:#000;"><strong>Recopie la phrase modèle sur les lignes Seyès en respectant la hauteur des lettres :</strong></p>
      <div class="seyes-area" style="min-height:28mm;"></div>
    </div>
    """
    pages.append(f"""<section class="page tome2"><div class="page-header"><span class="page-kicker">GRAMMAIRE VISUELLE · 2AP</span><span class="page-trimestre-pill">Trimestre 2</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body_gram1}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 2</span><span class="page-num">{pg}</span></div></section>""")
    pg += 1

    body_gram2 = """
    <div class="sheet-title-row"><h2 class="sheet-title">Application : Nom, Verbe &amp; Déterminant</h2><span class="sheet-title-ar">Exercices</span></div>
    <div class="ex-card" style="margin-bottom:3mm;">
      <div class="ex-head"><span class="ex-num">1. Classe ces mots dans les 3 familles</span><span class="ex-pts">4 pts</span></div>
      <p style="color:#000;">Mots : <strong>une · court · livre · les · chante · fleur · un · saute</strong></p>
      <div class="seyes-area" style="min-height:24mm;">Déterminants : ___________________ | Noms : ___________________ | Verbes : ___________________</div>
    </div>
    <div class="ex-card" style="flex:1;">
      <div class="ex-head"><span class="ex-num">2. Construis 2 phrases (Déterminant + Nom + Verbe)</span><span class="ex-pts">6 pts</span></div>
      <p style="color:#000;">Écris tes deux phrases sur la réglure Seyès :</p>
      <div class="seyes-area" style="min-height:42mm;"></div>
    </div>
    """
    pages.append(f"""<section class="page tome2"><div class="page-header"><span class="page-kicker">GRAMMAIRE VISUELLE · 2AP</span><span class="page-trimestre-pill">Trimestre 2</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body_gram2}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 2</span><span class="page-num">{pg}</span></div></section>""")
    answers.append((f"Grammaire Classes de mots (p.{pg})", "Dét: une,les,un | Noms: livre,fleur | Verbes: court,chante,saute"))
    pg += 1

    # 2. Dictées progressives FR sur réglure Seyès (3 pages : T1, T2, T3)
    dictees_fr = [
        ("Trimestre 1", "Dictées Progressives T1 (Mots simples)", "Dictée 1 (Sons ou / on) : un loup · une poule · un ballon · une maison · bonbon", "Dictée 2 (École) : un livre · une trousse · un crayon · la table · l'école"),
        ("Trimestre 2", "Dictées Progressives T2 (Courtes phrases)", "Dictée 3 : Le petit chat joue dans le jardin.", "Dictée 4 : Yasmine lit une belle histoire avec maman."),
        ("Trimestre 3", "Dictées Progressives T3 (Petits paragraphes)", "Dictée 5 : En été, la famille part à la mer. Le sable est chaud et les enfants sont heureux.", "Dictée 6 : Les oiseaux chantent sur les oliviers. Le printemps est arrivé avec de jolies fleurs."),
    ]
    for trim, title, d1, d2 in dictees_fr:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">Dictée Seyès</span></div>
        <div class="tip-box"><strong>Pour le parent :</strong> Lisez chaque mot/phrase lentement. L'enfant écrit sur les lignes Seyès sans regarder le modèle (caché).</div>
        <div class="ex-card" style="margin-bottom:3mm;">
          <div class="ex-head"><span class="ex-num">Séance 1</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#475569; font-size:8.5pt;"><em>Texte parent : {html.escape(d1)}</em></p>
          <div class="seyes-area" style="min-height:34mm;"></div>
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Séance 2</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#475569; font-size:8.5pt;"><em>Texte parent : {html.escape(d2)}</em></p>
          <div class="seyes-area" style="min-height:34mm;"></div>
        </div>
        """
        pages.append(f"""<section class="page tome2"><div class="page-header"><span class="page-kicker">DICTÉES SEYÈS · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 2</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", "Auto-correction avec le texte parent"))
        pg += 1

    # 3. Quiz Ludiques Points de Langue (3 pages : T1, T2, T3)
    quizzes = [
        ("Trimestre 1", "Quiz Points de Langue · Trimestre 1", [
            ("Q1 — Quel mot commence par une voyelle ? (A: livre · B: arbre · C: table)", "B (arbre)"),
            ("Q2 — Quel déterminant convient devant « pomme » ? (A: un · B: le · C: une)", "C (une)"),
            ("Q3 — Dans « La lune brille. », quel est le verbe ? (A: La · B: lune · C: brille)", "C (brille)"),
        ]),
        ("Trimestre 2", "Quiz Points de Langue · Trimestre 2", [
            ("Q1 — Quel est le pluriel de « un cheval / un chat » ? (chats / chattes)", "des chats"),
            ("Q2 — Complète : Les enfants ____ contents. (A: est · B: sont · C: a)", "B (sont)"),
            ("Q3 — Quel mot est un NOM ? (A: chante · B: une · C: cartable)", "C (cartable)"),
        ]),
        ("Trimestre 3", "Quiz Points de Langue · Trimestre 3", [
            ("Q1 — Quel est le féminin de « un ami gentil » ?", "une amie gentille"),
            ("Q2 — Conjugue au présent : Nous (jouer) ____ dans la cour.", "jouons"),
            ("Q3 — Trouve le contraire de « grand » : (A: joli · B: petit · C: haut)", "B (petit)"),
        ]),
    ]
    for trim, title, qs in quizzes:
        q_html = "".join(
            f'<div class="ex-card" style="margin-bottom:3mm;"><div class="ex-head"><span class="ex-num">Q{idx}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="seyes-area" style="min-height:16mm;">Ma réponse :</div></div>'
            for idx, (q, _) in enumerate(qs, 1)
        )
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">Quiz Ludique</span></div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{q_html}</div>
        """
        pages.append(f"""<section class="page tome2"><div class="page-header"><span class="page-kicker">QUIZ LANGUE · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 2</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", " | ".join(a for _, a in qs)))
        pg += 1

    return pages, answers, pg


def build_2ap_arabe_anglais_ajouts(start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère 8 pages pour Tome 3 (2AP) : 6 Dictées Arabe (.ar-line-area), 6 Dictées Anglais (.seyes-area) & Quiz Langues."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    # 1. Dictées progressives Arabe (3 pages : T1, T2, T3)
    ar_dict = [
        ("Trimestre 1", "إِمْلَاءٌ تَدْرِيجِيٌّ · الْفَصْلُ الْأَوَّلُ", "إِمْلَاء ١ (كَلِمَاتٌ مَشْكُولَةٌ) : مَدْرَسَةٌ · كِتَابٌ · قَلَمٌ · حَقِيبَةٌ · مُعَلِّمَةٌ", "إِمْلَاء ٢ (الْمَدُّ وَالتَّنْوِينُ) : عُصْفُورٌ · سَمَاءٌ · نُورٌ · تُفَّاحَةٌ · أَرْنَبٌ"),
        ("Trimestre 2", "إِمْلَاءٌ تَدْرِيجِيٌّ · الْفَصْلُ الثَّانِي", "إِمْلَاء ٣ (جُمَلٌ قَصِيرَةٌ) : تَقْرَأُ يَاسْمِينُ كِتَابًا جَمِيلًا فِي الْمَكْتَبَةِ.", "إِمْلَاء ٤ (الشَّمْسِيَّةُ وَالْقَمَرِيَّةُ) : الشَّمْسُ سَاطِعَةٌ وَالْقَمَرُ مُنِيرٌ."),
        ("Trimestre 3", "إِمْلَاءٌ تَدْرِيجِيٌّ · الْفَصْلُ الثَّالِثُ", "إِمْلَاء ٥ (فَقْرَةٌ) : جَاءَ الرَّبِيعُ فَتَفَتَّحَتِ الْأَزْهَارُ وَغَرَّدَتِ الْعَصَافِيرُ.", "إِمْلَاء ٦ (فَقْرَةٌ) : نُحَافِظُ عَلَى نَظَافَةِ مَدْرَسَتِنَا وَنَسْقِي الْأَشْجَارَ."),
    ]
    for trim, title, d1, d2 in ar_dict:
        body = f"""
        <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">{html.escape(title)}</h2><span class="sheet-title-ar">{trim}</span></div>
        <div class="tip-box ar" dir="rtl" style="text-align:right;">يُمْلِي الْوَلِيُّ الْكَلِمَاتِ بِبُطْءٍ، وَيَكْتُبُ التِّلْمِيذُ عَلَى الْأَسْطُرِ مَعَ الشَّكْلِ التَّامِّ.</div>
        <div class="ex-card" dir="rtl" style="margin-bottom:3mm; text-align:right;">
          <div class="ex-head"><span class="ex-num">الْحِصَّةُ الْأُولَى</span></div>
          <p class="ar" style="color:#475569; font-size:9pt;"><em>لِلْوَلِيِّ : {html.escape(d1)}</em></p>
          <div class="ar-line-area" style="min-height:36mm;"></div>
        </div>
        <div class="ex-card" dir="rtl" style="flex:1; text-align:right;">
          <div class="ex-head"><span class="ex-num">الْحِصَّةُ الثَّانِيَةُ</span></div>
          <p class="ar" style="color:#475569; font-size:9pt;"><em>لِلْوَلِيِّ : {html.escape(d2)}</em></p>
          <div class="ar-line-area" style="min-height:36mm;"></div>
        </div>
        """
        pages.append(f"""<section class="page tome3"><div class="page-header"><span class="page-kicker">إِمْلَاءٌ عَرَبِيٌّ · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (ص {pg})", "تصحيح ذاتي مع الولي"))
        pg += 1

    # 2. Dictées progressives Anglais sur réglure Seyès (3 pages : T1, T2, T3)
    en_dict = [
        ("Trimestre 1", "English Dictation · Term 1 (Words)", "Dictation 1 (Colors & Numbers): red · blue · green · seven · ten", "Dictation 2 (School): book · pen · bag · desk · ruler"),
        ("Trimestre 2", "English Dictation · Term 2 (Short Sentences)", "Dictation 3: This is my mother and my father.", "Dictation 4: I have two blue pencils and a pink bag."),
        ("Trimestre 3", "English Dictation · Term 3 (Mini Paragraphs)", "Dictation 5: It is sunny today. Yasmine plays with her white cat.", "Dictation 6: I like apples and oranges. My school is big and clean."),
    ]
    for trim, title, d1, d2 in en_dict:
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar">Seyès Writing</span></div>
        <div class="ex-card" style="margin-bottom:3mm;">
          <div class="ex-head"><span class="ex-num">Session 1</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#475569; font-size:8.5pt;"><em>Parent reads: {html.escape(d1)}</em></p>
          <div class="seyes-area" style="min-height:34mm;"></div>
        </div>
        <div class="ex-card" style="flex:1;">
          <div class="ex-head"><span class="ex-num">Session 2</span><span class="ex-pts">5 pts</span></div>
          <p style="color:#475569; font-size:8.5pt;"><em>Parent reads: {html.escape(d2)}</em></p>
          <div class="seyes-area" style="min-height:34mm;"></div>
        </div>
        """
        pages.append(f"""<section class="page tome3"><div class="page-header"><span class="page-kicker">ENGLISH DICTATION · 2AP</span><span class="page-trimestre-pill">{trim}</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg}</span></div></section>""")
        answers.append((f"{title} (p.{pg})", "Self-check with parent script"))
        pg += 1

    # 3. Quiz Points de Langue Arabe (RTL) & Anglais (2 pages)
    body_ar_quiz = """
    <div class="sheet-title-row" dir="rtl"><h2 class="sheet-title ar">مُسَابَقَةُ اللُّغَةِ الْعَرَبِيَّةِ (Quiz)</h2><span class="sheet-title-ar">2AP</span></div>
    <div class="ex-card" dir="rtl" style="margin-bottom:3mm; text-align:right;"><div class="ex-head"><span class="ex-num">١</span><span class="ex-consigne">مَا هُوَ اِسْمُ الْإِشَارَةِ الصَّحِيحُ لِـ «مَدْرَسَةٌ»؟ (هَذَا / هَذِهِ)</span></div><div class="ar-line-area" style="min-height:18mm;"></div></div>
    <div class="ex-card" dir="rtl" style="margin-bottom:3mm; text-align:right;"><div class="ex-head"><span class="ex-num">٢</span><span class="ex-consigne">أَيُّ كَلِمَةٍ تَبْدَأُ بِـ «ال» الشَّمْسِيَّةِ؟ (الْقَمَرُ / الشَّمْسُ / الْبَيْتُ)</span></div><div class="ar-line-area" style="min-height:18mm;"></div></div>
    <div class="ex-card" dir="rtl" style="flex:1; text-align:right;"><div class="ex-head"><span class="ex-num">٣</span><span class="ex-consigne">أَكْمِلْ بِـ (ة) أَوْ (ت) : وَرْدَ__ · بِنْ__ · سَيَّارَ__</span></div><div class="ar-line-area" style="min-height:18mm;"></div></div>
    """
    pages.append(f"""<section class="page tome3"><div class="page-header"><span class="page-kicker">QUIZ ARABE · 2AP</span><span class="page-trimestre-pill">T1–T3</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body_ar_quiz}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg}</span></div></section>""")
    answers.append((f"Quiz Arabe (ص {pg})", "١) هَذِهِ | ٢) الشَّمْسُ | ٣) وَرْدَة، بِنْت، سَيَّارَة"))
    pg += 1

    body_en_quiz = """
    <div class="sheet-title-row"><h2 class="sheet-title">English Language Quiz (Let's Go 2)</h2><span class="sheet-title-ar">T1–T3</span></div>
    <div class="ex-card" style="margin-bottom:3mm;"><div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Choose (am / is / are): I ____ seven. She ____ my sister.</span></div><div class="seyes-area" style="min-height:18mm;"></div></div>
    <div class="ex-card" style="margin-bottom:3mm;"><div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Odd one out (Barrer l'intrus): apple · banana · ruler · orange</span></div><div class="seyes-area" style="min-height:18mm;"></div></div>
    <div class="ex-card" style="flex:1;"><div class="ex-head"><span class="ex-num">3</span><span class="ex-consigne">Plural: one cat → two ____ | one book → three ____</span></div><div class="seyes-area" style="min-height:18mm;"></div></div>
    """
    pages.append(f"""<section class="page tome3"><div class="page-header"><span class="page-kicker">ENGLISH QUIZ · 2AP</span><span class="page-trimestre-pill">T1–T3</span></div><div class="page-content" style="flex:1;display:flex;flex-direction:column;">{body_en_quiz}</div><div class="page-footer"><span>La Collection de Yasmine · 2AP · Tome 3</span><span class="page-num">{pg}</span></div></section>""")
    answers.append((f"English Quiz (p.{pg})", "1) am, is | 2) ruler | 3) cats, books"))
    pg += 1

    return pages, answers, pg
