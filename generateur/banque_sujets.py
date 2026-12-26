"""Banque complète de Devoirs, Exercices & Compositions par Trimestre (T1, T2, T3) pour 2AP, 3AP, 4AP, 5AP."""
from __future__ import annotations

import html
from typing import Callable


def _rtl(text: str) -> str:
    return f'<span dir="rtl" style="unicode-bidi:isolate;">{html.escape(text)}</span>'


def _ex_block(title: str, pts: str, content_html: str, work_height: str = "14mm") -> str:
    return f"""
    <div class="ex-card" style="margin-bottom:2.8mm;">
      <div class="ex-head"><span class="ex-num">{html.escape(title)}</span><span class="ex-pts">{html.escape(pts)}</span></div>
      <div style="color:#000000; font-size:9.8pt; line-height:1.55;">{content_html}</div>
      <div class="work-area" style="min-height:{work_height}; border-color:#000000; margin-top:1.5mm;"></div>
    </div>
    """


def _ar_ex_block(title: str, pts: str, content_html: str, work_height: str = "14mm") -> str:
    return f"""
    <div class="ex-card" dir="rtl" style="margin-bottom:2.8mm; text-align:right;">
      <div class="ex-head" dir="rtl"><span class="ex-num">{html.escape(title)}</span><span class="ex-pts">{html.escape(pts)}</span></div>
      <div style="color:#000000; font-size:10.5pt; line-height:2.1;">{content_html}</div>
      <div class="work-area" style="min-height:{work_height}; border-color:#000000; margin-top:1.5mm;"></div>
    </div>
    """


# ==============================================================================
# 1. BANQUE DEVOIRS & COMPOSITIONS — MATHÉMATIQUES (TOME 1 : 2AP → 5AP)
# ==============================================================================

MATHS_BANK: dict[str, list[tuple[str, str, str, list[tuple[str, str, str]], str]]] = {
    "2AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "اِخْتِبَارُ الرِّيَاضِيَّاتِ (ف ١)",
            [
                ("Ex. 1 : Écris en chiffres ou en lettres", "2.5 pts", "a) Soixante-quatorze = ____ · b) Quatre-vingt-neuf = ____ · c) 58 = ____________________", "10mm"),
                ("Ex. 2 : Compare avec < , > ou =", "2.5 pts", "47 ___ 74 &nbsp;|&nbsp; 80 + 5 ___ 85 &nbsp;|&nbsp; 69 ___ 96 &nbsp;|&nbsp; 50 + 12 ___ 60", "10mm"),
                ("Ex. 3 : Calcul mental & décomposition", "2.5 pts", "35 + 10 = ____ &nbsp;|&nbsp; 68 − 20 = ____ &nbsp;|&nbsp; 74 = ___ dizaines et ___ unités", "10mm"),
                ("Problème (T1)", "2.5 pts", "Yasmine a 38 billes. Elle gagne 17 billes à la récréation. Combien a-t-elle de billes en tout ?", "16mm"),
            ],
            "74 ; 89 ; cinquante-huit | < ; = ; < ; > | 45 ; 48 ; 7d 4u | 38 + 17 = 55 billes",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "اِمْتِحَانُ الْفَصْلِ الْأَوَّلِ",
            [
                ("Ex. 1 : Range du plus petit au plus grand", "2.5 pts", "92 · 45 · 19 · 84 · 67 → ________________________________________", "10mm"),
                ("Ex. 2 : Pose et calcule", "2.5 pts", "46 + 28 = ____ &nbsp;|&nbsp; 75 − 32 = ____ &nbsp;|&nbsp; 59 + 14 = ____", "14mm"),
                ("Ex. 3 : Géométrie — Alignement", "2.5 pts", "Trace à la règle un segment [AB] de 6 cm, puis place le point M au milieu.", "14mm"),
                ("Problème (T1)", "2.5 pts", "Un boulanger prépare 65 croissants le matin. Il en vend 42. Combien lui en reste-t-il ?", "14mm"),
            ],
            "19 < 45 < 67 < 84 < 92 | 74 ; 43 ; 73 | Segment 6 cm (milieu à 3 cm) | 65 − 42 = 23 croissants",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "اِخْتِبَارُ الرِّيَاضِيَّاتِ (ف ٢)",
            [
                ("Ex. 1 : Nombres jusqu'à 500", "2.5 pts", "Écris en chiffres : Trois cent vingt-sept = ____ · Quatre cent neuf = ____ · 200 + 60 + 4 = ____", "10mm"),
                ("Ex. 2 : Pose et calcule avec retenue", "2.5 pts", "148 + 235 = ____ &nbsp;|&nbsp; 362 − 148 = ____", "16mm"),
                ("Ex. 3 : La monnaie (Dinar algérien)", "2.5 pts", "Un cahier coûte 85 DA et un stylo 45 DA. Combien paie-t-on avec un billet de 200 DA ? Combien rend le vendeur ?", "12mm"),
                ("Problème (T2)", "2.5 pts", "Dans la bibliothèque de 2AP, il y a 124 livres en arabe et 98 livres en français. Combien de livres y a-t-il en total ?", "14mm"),
            ],
            "327 ; 409 ; 264 | 383 ; 214 | Total 130 DA, rendu 70 DA | 124 + 98 = 222 livres",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "اِمْتِحَانُ الْفَصْلِ الثَّانِي",
            [
                ("Ex. 1 : Encadre à la dizaine près", "2.5 pts", "____ < 247 < ____ &nbsp;|&nbsp; ____ < 382 < ____ &nbsp;|&nbsp; ____ < 195 < ____", "10mm"),
                ("Ex. 2 : Double et moitié", "2.5 pts", "Double de 15 = ____ · Double de 40 = ____ · Moitié de 24 = ____ · Moitié de 50 = ____", "10mm"),
                ("Ex. 3 : Figures planes", "2.5 pts", "Combien de sommets et de côtés a un rectangle ? Dessine un triangle rectangle à l'équerre.", "14mm"),
                ("Problème (T2)", "2.5 pts", "Un jardinier plante 4 rangées de 8 oliviers. Combien d'oliviers a-t-il plantés ?", "14mm"),
            ],
            "240-250 ; 380-390 ; 190-200 | 30 ; 80 ; 12 ; 25 | 4 sommets, 4 côtés | 4 × 8 = 32 oliviers",
        ),
        (
            "Trimestre 3", "Devoir 3 · Trimestre 3", "اِخْتِبَارُ الرِّيَاضِيَّاتِ (ف ٣)",
            [
                ("Ex. 1 : Nombres jusqu'à 999", "2.5 pts", "700 + 80 + 9 = ____ · Neuf cent soixante-cinq = ____ · Précédent de 800 = ____ · Suivant de 599 = ____", "10mm"),
                ("Ex. 2 : Tables de multiplication (2, 3, 4, 5)", "2.5 pts", "3 × 7 = ____ · 4 × 6 = ____ · 5 × 9 = ____ · 2 × 8 = ____", "10mm"),
                ("Ex. 3 : Lecture de l'heure et durées", "2.5 pts", "L'école commence à 8 h 00 et la récréation est à 10 h 00. Combien d'heures se sont écoulées ?", "12mm"),
                ("Problème (T3)", "2.5 pts", "Maman achète 5 paquets de 6 yaourts. Yasmine et son frère en mangent 4. Combien de yaourts reste-t-il ?", "16mm"),
            ],
            "789 ; 965 ; 799 ; 600 | 21 ; 24 ; 45 ; 16 | 2 heures | 5 × 6 = 30 ; 30 − 4 = 26 yaourts",
        ),
        (
            "Trimestre 3", "Composition Finale · Trimestre 3", "اِمْتِحَانُ الْفَصْلِ الثَّالِثِ",
            [
                ("Ex. 1 : Calcule en ligne et en colonnes", "2.5 pts", "458 + 376 = ____ &nbsp;|&nbsp; 914 − 458 = ____ &nbsp;|&nbsp; 5 × 8 = ____", "16mm"),
                ("Ex. 2 : Mesures (m, cm, kg, L)", "2.5 pts", "1 m = ____ cm &nbsp;|&nbsp; 200 cm = ____ m &nbsp;|&nbsp; Complète avec kg ou L : Une bouteille d'eau = 1 __ ; Un sac de farine = 5 __", "10mm"),
                ("Ex. 3 : Symétrie", "2.5 pts", "Cite un objet de la classe qui possède un axe de symétrie :", "10mm"),
                ("Problème de synthèse (T3)", "2.5 pts", "Un autocar transporte 45 élèves. À l'arrêt, 12 élèves descendent et 18 montent. Combien y a-t-il d'élèves maintenant ?", "16mm"),
            ],
            "834 ; 456 ; 40 | 100 cm ; 2 m ; L ; kg | Tableau/cahier/papillon | 45 − 12 + 18 = 51 élèves",
        ),
    ],
    "3AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "فَرْضُ الرِّيَاضِيَّاتِ (ف ١)",
            [
                ("Ex. 1 : Nombres jusqu'à 9 999", "2.5 pts", "Écris en chiffres : Quatre mille deux cent trente-cinq = ____ · 6 000 + 400 + 8 = ____", "10mm"),
                ("Ex. 2 : Compare et range", "2.5 pts", "3 450 ___ 3 540 &nbsp;|&nbsp; 7 099 ___ 7 100 &nbsp;|&nbsp; Range décroissant : 4 120 · 4 210 · 4 021", "10mm"),
                ("Ex. 3 : Conversions de longueurs", "2.5 pts", "3 m = ____ cm &nbsp;|&nbsp; 450 cm = ____ m ____ cm &nbsp;|&nbsp; 5 km = ____ m", "10mm"),
                ("Problème (T1)", "2.5 pts", "Un libraire reçoit 1 450 cahiers le lundi et 2 380 cahiers le mardi. Combien de cahiers a-t-il reçus ?", "14mm"),
            ],
            "4 235 ; 6 408 | < ; < ; 4 210 > 4 120 > 4 021 | 300 cm ; 4 m 50 cm ; 5 000 m | 3 830 cahiers",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ",
            [
                ("Ex. 1 : Additions & Soustractions posées", "2.5 pts", "3 648 + 2 574 = ____ &nbsp;|&nbsp; 8 040 − 3 565 = ____", "16mm"),
                ("Ex. 2 : Périmètre d'un polygone", "2.5 pts", "Un terrain rectangulaire mesure 18 m de long et 12 m de large. Calcule son périmètre.", "12mm"),
                ("Ex. 3 : Multiples & Calcul mental", "2.5 pts", "34 × 10 = ____ · 7 × 100 = ____ · 450 + 550 = ____", "10mm"),
                ("Problème (T1)", "2.5 pts", "Une école compte 645 élèves. 318 sont des filles. Combien y a-t-il de garçons ?", "14mm"),
            ],
            "6 222 ; 4 475 | P = (18+12)×2 = 60 m | 340 ; 700 ; 1 000 | 645 − 318 = 327 garçons",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "فَرْضُ الرِّيَاضِيَّاتِ (ف ٢)",
            [
                ("Ex. 1 : Grands nombres 3AP (jusqu'à 99 999)", "2.5 pts", "Écris en lettres : 45 600 = ________________________ · Décompose : 72 305 = ______________", "10mm"),
                ("Ex. 2 : Multiplication posée", "2.5 pts", "346 × 7 = ____ &nbsp;|&nbsp; 254 × 23 = ____", "16mm"),
                ("Ex. 3 : Masses (kg et g)", "2.5 pts", "4 kg = ____ g &nbsp;|&nbsp; 2 500 g = ____ kg ____ g &nbsp;|&nbsp; 1 kg 350 g + 650 g = ____ kg", "10mm"),
                ("Problème (T2)", "2.5 pts", "Un camion transporte 18 caisses de 24 kg d'oranges. Quelle est la masse totale des oranges ?", "14mm"),
            ],
            "Quarante-cinq mille six cents ; 70000+2000+300+5 | 2 422 ; 5 842 | 4000 g ; 2kg 500g ; 2 kg | 432 kg",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي",
            [
                ("Ex. 1 : Encadre au millier près", "2.5 pts", "____ < 34 780 < ____ &nbsp;|&nbsp; ____ < 89 120 < ____", "10mm"),
                ("Ex. 2 : Droites perpendiculaires & parallèles", "2.5 pts", "Trace deux droites (d1) et (d2) perpendiculaires en O à l'aide de l'équerre.", "14mm"),
                ("Ex. 3 : Capacités & Durées", "2.5 pts", "3 L = ____ cL &nbsp;|&nbsp; 2 h 15 min = ____ min", "10mm"),
                ("Problème (T2)", "2.5 pts", "Un commerçant vend 15 cartons de 12 bouteilles d'huile à 600 DA la bouteille ? Non : combien de bouteilles vend-il en tout ? S'il vend chaque carton 7 200 DA, quelle somme reçoit-il pour 4 cartons ?", "14mm"),
            ],
            "34000-35000 ; 89000-90000 | Angle droit 90° | 300 cL ; 135 min | 180 bouteilles ; 28 800 DA",
        ),
        (
            "Trimestre 3", "Devoir 3 · Trimestre 3", "فَرْضُ الرِّيَاضِيَّاتِ (ف ٣)",
            [
                ("Ex. 1 : Initiation à la division (partage équitable)", "2.5 pts", "48 ÷ 6 = ____ &nbsp;|&nbsp; 63 ÷ 7 = ____ &nbsp;|&nbsp; 55 ÷ 8 = ____ (reste ____)", "12mm"),
                ("Ex. 2 : Solides géométriques", "2.5 pts", "Combien de faces, d'arêtes et de sommets possède un cube ?", "10mm"),
                ("Ex. 3 : Multiplications rapides", "2.5 pts", "125 × 4 = ____ &nbsp;|&nbsp; 250 × 2 = ____ &nbsp;|&nbsp; 18 × 100 = ____", "10mm"),
                ("Problème (T3)", "2.5 pts", "On partage équitablement 75 billes entre 5 enfants. Combien de billes reçoit chaque enfant ?", "14mm"),
            ],
            "8 ; 9 ; 6 reste 7 | 6 faces, 12 arêtes, 8 sommets | 500 ; 500 ; 1 800 | 75 ÷ 5 = 15 billes",
        ),
        (
            "Trimestre 3", "Composition Finale · Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ",
            [
                ("Ex. 1 : Les 4 opérations", "2.5 pts", "24 580 + 18 745 = ____ &nbsp;|&nbsp; 60 000 − 24 350 = ____ &nbsp;|&nbsp; 428 × 15 = ____", "16mm"),
                ("Ex. 2 : Problème de géométrie", "2.5 pts", "Un jardin carré a un côté de 25 m. Quel est son périmètre ?", "10mm"),
                ("Ex. 3 : Proportionnalité simple", "2.5 pts", "1 stylo coûte 35 DA. Complète : 2 stylos = ____ DA · 5 stylos = ____ DA · 10 stylos = ____ DA", "10mm"),
                ("Problème de synthèse (T3)", "2.5 pts", "Une coopérative récolte 96 kg de dattes et les met dans des caisses de 8 kg. Combien de caisses remplit-elle ? Si elle vend chaque caisse 1 500 DA, combien gagne-t-elle ?", "16mm"),
            ],
            "43 325 ; 35 650 ; 6 420 | P = 100 m | 70 ; 175 ; 350 DA | 12 caisses ; 18 000 DA",
        ),
    ],
    "4AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "فَرْضُ الرِّيَاضِيَّاتِ (ف ١)",
            [
                ("Ex. 1 : Grands nombres (Millions)", "2.5 pts", "Écris en chiffres : Deux millions quatre cent mille cinquante = __________ · Chiffre des centaines de mille dans 3 745 210 : ____", "10mm"),
                ("Ex. 2 : Multiples et diviseurs", "2.5 pts", "Entoure les multiples de 5 : 24 · 35 · 70 · 82 · 105 · Entoure les multiples de 2 et 3 à la fois : 12 · 15 · 18 · 21", "10mm"),
                ("Ex. 3 : Conversions & Angles", "2.5 pts", "4 L 25 cL = ____ cL &nbsp;|&nbsp; Quelle est la mesure d'un angle droit ? ____°", "10mm"),
                ("Problème (T1)", "2.5 pts", "Une usine fabrique 1 250 bouteilles par heure. Combien en fabrique-t-elle en 8 heures ?", "14mm"),
            ],
            "2 400 050 ; 7 | 35, 70, 105 ; 12, 18 | 425 cL ; 90° | 10 000 bouteilles",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ",
            [
                ("Ex. 1 : Calcul posé", "2.5 pts", "458 920 + 374 580 = ____ &nbsp;|&nbsp; 900 000 − 456 780 = ____", "16mm"),
                ("Ex. 2 : Multiplication par 2 chiffres", "2.5 pts", "347 × 28 = ____ &nbsp;|&nbsp; 605 × 43 = ____", "16mm"),
                ("Ex. 3 : Droites & Parallélogramme", "2.5 pts", "Trace un rectangle ABCD de 6 cm de long et 3 cm de large. Calcule son périmètre.", "12mm"),
                ("Problème (T1)", "2.5 pts", "Un père achète une tablette à 28 500 DA et 3 livres à 650 DA l'un. Il paie avec 35 000 DA. Combien lui rend-on ?", "14mm"),
            ],
            "833 500 ; 443 220 | 9 716 ; 26 015 | P = 18 cm | 28500 + 1950 = 30450 ; rendu 4 550 DA",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "فَرْضُ الرِّيَاضِيَّاتِ (ف ٢)",
            [
                ("Ex. 1 : Division euclidienne", "2.5 pts", "Pose et calcule : 846 ÷ 6 = ____ &nbsp;|&nbsp; 975 ÷ 15 = ____", "16mm"),
                ("Ex. 2 : Aires (Carré & Rectangle)", "2.5 pts", "Calcule l'aire d'un carré de 9 m de côté et d'un rectangle de 14 m sur 5 m.", "12mm"),
                ("Ex. 3 : Fractions simples", "2.5 pts", "Écris en chiffres : Trois quarts = ____ · Un demi = ____ · Calcule 1/4 de 200 DA = ____ DA", "10mm"),
                ("Problème (T2)", "2.5 pts", "Un agriculteur récolte 1 440 kg de pommes et les range dans des caisses de 12 kg. Combien de caisses obtient-il ?", "14mm"),
            ],
            "141 ; 65 | 81 m² ; 70 m² | 3/4 ; 1/2 ; 50 DA | 120 caisses",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي",
            [
                ("Ex. 1 : Comparaison de fractions", "2.5 pts", "Compare avec < , > ou = : 3/5 ___ 4/5 &nbsp;|&nbsp; 6/6 ___ 1 &nbsp;|&nbsp; 7/4 ___ 1", "10mm"),
                ("Ex. 2 : Durées", "2.5 pts", "Un train part à 8 h 40 et arrive à 11 h 15. Quelle est la durée du trajet ?", "12mm"),
                ("Ex. 3 : Division avec reste", "2.5 pts", "Effectue 738 ÷ 8 et vérifie avec l'égalité : 738 = (8 × ___) + ___", "14mm"),
                ("Problème (T2)", "2.5 pts", "Un champ rectangulaire mesure 80 m sur 45 m. On veut l'entourer d'un grillage en laissant un portail de 4 m. Quelle longueur de grillage faut-il ?", "14mm"),
            ],
            "< ; = ; > | 2 h 35 min | 738 = (8 × 92) + 2 | P = 250 m ; 250 − 4 = 246 m",
        ),
        (
            "Trimestre 3", "Devoir 3 · Trimestre 3", "فَرْضُ الرِّيَاضِيَّاتِ (ف ٣)",
            [
                ("Ex. 1 : Fractions décimales & Nombres décimaux", "2.5 pts", "Écris sous forme décimale : 25/10 = ____ · 142/100 = ____ · 7 + 3/10 = ____", "10mm"),
                ("Ex. 2 : Opérations sur les décimaux", "2.5 pts", "14,5 + 8,75 = ____ &nbsp;|&nbsp; 25,4 − 12,15 = ____", "14mm"),
                ("Ex. 3 : Proportionnalité", "2.5 pts", "3 cahiers coûtent 240 DA. Combien coûtent 6 cahiers ? 9 cahiers ? 1 cahier ?", "12mm"),
                ("Problème (T3)", "2.5 pts", "Une pièce de tissu mesure 12,5 m. La couturière utilise 4,75 m pour une robe et 3,25 m pour une jupe. Quelle longueur reste-t-il ?", "14mm"),
            ],
            "2,5 ; 1,42 ; 7,3 | 23,25 ; 13,25 | 480 DA ; 720 DA ; 80 DA | 12,5 − 8,0 = 4,5 m",
        ),
        (
            "Trimestre 3", "Composition Finale · Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ",
            [
                ("Ex. 1 : Calcul complet", "2.5 pts", "34,8 × 10 = ____ &nbsp;|&nbsp; 4,56 × 100 = ____ &nbsp;|&nbsp; 936 ÷ 12 = ____", "12mm"),
                ("Ex. 2 : Géométrie — Cercle & Triangle", "2.5 pts", "Trace un cercle de centre O et de rayon 3 cm. Quel est son diamètre ?", "12mm"),
                ("Ex. 3 : Conversions", "2.5 pts", "3,5 km = ____ m &nbsp;|&nbsp; 2 400 g = ____ kg &nbsp;|&nbsp; 1,5 L = ____ mL", "10mm"),
                ("Problème de synthèse 4AP (T3)", "2.5 pts", "Un magasin vend des packs de 6 bouteilles d'eau à 180 DA. Une école achète 25 packs pour une sortie. 1) Combien de bouteilles a-t-elle ? 2) Combien paie-t-elle ?", "16mm"),
            ],
            "348 ; 456 ; 78 | Diamètre = 6 cm | 3 500 m ; 2,4 kg ; 1 500 mL | 150 bouteilles ; 4 500 DA",
        ),
    ],
    "5AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "فَرْضُ الرِّيَاضِيَّاتِ (ف ١)",
            [
                ("Ex. 1 : Grands nombres & Décimaux", "2.5 pts", "Range croissant : 12,4 · 12,04 · 12,45 · 12,39 → ________________________", "10mm"),
                ("Ex. 2 : Multiplication & Division décimales", "2.5 pts", "24,5 × 6 = ____ &nbsp;|&nbsp; 18,4 × 1,5 = ____ &nbsp;|&nbsp; 45,6 ÷ 10 = ____", "14mm"),
                ("Ex. 3 : Conversions d'aires", "2.5 pts", "2 m² = ____ dm² &nbsp;|&nbsp; 1 hectare (ha) = ____ m²", "10mm"),
                ("Problème (T1)", "2.5 pts", "Un terrain rectangulaire de 45 m sur 28 m est vendu 4 000 DA le m². Quel est son prix total ?", "14mm"),
            ],
            "12,04 < 12,39 < 12,4 < 12,45 | 147 ; 27,6 ; 4,56 | 200 dm² ; 10 000 m² | 1 260 m² × 4 000 = 5 040 000 DA",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ",
            [
                ("Ex. 1 : Fractions & Nombres décimaux", "2.5 pts", "Décompose : 34/10 = ___ + ___/10 &nbsp;|&nbsp; Calcule 2/5 de 450 km = ____ km", "12mm"),
                ("Ex. 2 : Géométrie — Droites & Triangles", "2.5 pts", "Trace un triangle équilatéral ABC de 4 cm de côté. Quelle est la somme de ses côtés ?", "14mm"),
                ("Ex. 3 : Calcul rapide", "2.5 pts", "12,5 × 100 = ____ &nbsp;|&nbsp; 345 ÷ 100 = ____ &nbsp;|&nbsp; 0,5 × 60 = ____", "10mm"),
                ("Problème (T1)", "2.5 pts", "Une voiture consomme 6,5 L d'essence aux 100 km. Quelle quantité consomme-t-elle pour un trajet de 400 km ?", "14mm"),
            ],
            "3 + 4/10 ; 180 km | P = 12 cm | 1 250 ; 3,45 ; 30 | 26 L",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "فَرْضُ الرِّيَاضِيَّاتِ (ف ٢)",
            [
                ("Ex. 1 : Pourcentages", "2.5 pts", "Calcule 20 % de 1 500 DA = ____ DA · Une veste à 4 000 DA est soldée à −15 %. Quel est son nouveau prix ?", "14mm"),
                ("Ex. 2 : Vitesse moyenne", "2.5 pts", "Un train roule à 90 km/h pendant 3 h 30 min. Quelle distance parcourt-il ?", "12mm"),
                ("Ex. 3 : Échelles", "2.5 pts", "Sur une carte à l'échelle 1/100 000, deux villes sont séparées par 7 cm. Quelle est la distance réelle en km ?", "12mm"),
                ("Problème (T2)", "2.5 pts", "Un commerçant achète 50 kg de pommes à 160 DA/kg. Il jette 5 kg abîmés et vend le reste à 220 DA/kg. Fait-il un bénéfice ?", "14mm"),
            ],
            "300 DA ; 3 400 DA | 315 km | 7 km | Achat 8000 DA ; Vente 45×220=9900 DA ; Bénéfice = 1 900 DA",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي",
            [
                ("Ex. 1 : Proportionnalité (tableau)", "2.5 pts", "4 L d'huile d'olive coûtent 3 600 DA. Combien coûtent 1 L, 6 L et 10 L ?", "12mm"),
                ("Ex. 2 : Durées et horaires", "2.5 pts", "Un match débute à 14 h 45 et dure 1 h 50 min (avec mi-temps). À quelle heure se termine-t-il ?", "12mm"),
                ("Ex. 3 : Division décimale", "2.5 pts", "Pose et calcule jusqu'au dixième : 147 ÷ 4 = ____ &nbsp;|&nbsp; 324 ÷ 12 = ____", "14mm"),
                ("Problème (T2)", "2.5 pts", "Un réservoir contient 600 L d'eau. On en utilise 35 % pour arroser le jardin. Combien de litres reste-t-il ?", "14mm"),
            ],
            "900 ; 5 400 ; 9 000 DA | 16 h 35 | 36,75 ; 27 | Utilisé 210 L ; reste 390 L",
        ),
        (
            "Trimestre 3", "Sujet Blanc تقييم المكتسبات · T3 (1)", "تَقْيِيمُ الْمُكْتَسَبَاتِ (١)",
            [
                ("Ex. 1 : Volumes (Cube & Pavé droit)", "2.5 pts", "Calcule le volume d'un aquarium (pavé droit) de 50 cm × 30 cm × 40 cm en cm³ puis en Litres.", "14mm"),
                ("Ex. 2 : Aire du disque / Périmètre cercle", "2.5 pts", "Calcule le périmètre d'un cercle de diamètre 10 cm (π ≈ 3,14).", "10mm"),
                ("Ex. 3 : Moyenne arithmétique", "2.5 pts", "Notes de Yasmine : 16 · 18 · 15 · 19. Quelle est sa moyenne ?", "12mm"),
                ("Situation-Problème CEM (T3)", "2.5 pts", "Un verger carré de 60 m de côté produit 4 kg de clémentines par m². On met la récolte dans des caisses de 15 kg. Combien de caisses faut-il ?", "16mm"),
            ],
            "60 000 cm³ = 60 L | P = 31,4 cm | Moyenne = 17 | Aire 3600 m² ; 14 400 kg ; 960 caisses",
        ),
        (
            "Trimestre 3", "Sujet Blanc تقييم المكتسبات · T3 (2)", "تَقْيِيمُ الْمُكْتَسَبَاتِ (٢)",
            [
                ("Ex. 1 : Synthèse Calcul CEM", "2.5 pts", "45 % de 800 = ____ &nbsp;|&nbsp; 3/4 + 1/4 = ____ &nbsp;|&nbsp; 15,6 ÷ 1,2 = ____", "12mm"),
                ("Ex. 2 : Géométrie — Aire composée", "2.5 pts", "Un terrain est formé d'un carré de 20 m de côté et d'un rectangle de 30 m sur 20 m. Calcule son aire totale.", "12mm"),
                ("Ex. 3 : Conversions globales", "2.5 pts", "3,2 t = ____ kg &nbsp;|&nbsp; 4,5 ha = ____ m² &nbsp;|&nbsp; 2 h 45 min = ____ min", "10mm"),
                ("Situation-Problème Entrée CEM", "2.5 pts", "Une coopérative achète 120 livres à 350 DA l'unité. Le libraire accorde une remise de 10 %. Combien paie la coopérative ?", "16mm"),
            ],
            "360 ; 1 ; 13 | 400 + 600 = 1 000 m² | 3 200 kg ; 45 000 m² ; 165 min | 42 000 − 4 200 = 37 800 DA",
        ),
    ],
}


def build_maths_devoirs(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère les 6 pages de Devoirs & Compositions de Maths (T1, T2, T3) pour un niveau."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg
    for trim, title, ar_title, exs, ans in MATHS_BANK[level]:
        blocks = "".join(_ex_block(t, pts, c, h) for t, pts, c, h in exs)
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)} ({level})</h2>
          <span class="sheet-title-ar ar" dir="rtl">{html.escape(ar_title)}</span>
        </div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{blocks}</div>
        """
        page_html = f"""
        <section class="page tome1">
          <div class="page-header"><span class="page-kicker">DEVOIRS &amp; COMPOSITIONS · {level}</span><span class="page-trimestre-pill">{html.escape(trim)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body}</div>
          <div class="page-footer"><span>La Collection de Yasmine · {level} · Tome 1</span><span class="page-num">{pg}</span></div>
        </section>
        """
        pages.append(page_html)
        answers.append((f"{title} ({level})", ans))
        pg += 1
    return pages, answers, pg


# ==============================================================================
# 2. BANQUE DEVOIRS & COMPOSITIONS — FRANÇAIS (TOME 2 : 2AP → 5AP)
# ==============================================================================

FRANCAIS_BANK: dict[str, list[tuple[str, str, str, str, list[tuple[str, str, str]], str]]] = {
    "2AP": [
        (
            "Trimestre 1", "Bilan CE1 · Trimestre 1 (1)", "Le cartable de Yasmine",
            "Ce matin, Yasmine prépare son cartable rose. Elle range sa trousse bleue, ses crayons de couleur et son livre de lecture. Maman lui donne une pomme rouge pour le goûter.",
            [
                ("1. Compréhension : De quelle couleur est le cartable et que donne Maman ?", "2 pts", "Couleur du cartable : ________ | Maman donne : ________", "10mm"),
                ("2. Grammaire : Complète avec « un » ou « une »", "2 pts", "____ trousse · ____ crayon · ____ livre · ____ pomme", "10mm"),
                ("3. Orthographe : Entoure les mots qui ont le son [u] (ou)", "2 pts", "trousse · cartable · couleur · rouge · livre", "8mm"),
            ],
            "Rose ; une pomme rouge | une, un, un, une | trousse, couleur, rouge",
        ),
        (
            "Trimestre 1", "Bilan CE1 · Trimestre 1 (2)", "Au verger d'oliviers",
            "Samedi, Amine visite le verger de son grand-père. Les oliviers sont grands et verts. Les oiseaux chantent dans les branches pendant que le grand-père arrose les jeunes plants.",
            [
                ("1. Compréhension : Quand Amine visite-t-il le verger ? Que fait son grand-père ?", "2 pts", "Jour : ________ | Action du grand-père : ________", "10mm"),
                ("2. Grammaire : Souligne le verbe et entoure le sujet", "2 pts", "Les oiseaux chantent. / Amine visite le verger.", "10mm"),
                ("3. Production courte : Écris une phrase avec le mot « arbre ».", "2 pts", "Ma phrase : ________________________________________", "12mm"),
            ],
            "Samedi ; il arrose les plants | chantent (Les oiseaux) ; visite (Amine)",
        ),
        (
            "Trimestre 2", "Bilan CE1 · Trimestre 2 (1)", "La pluie d'hiver",
            "Aujourd'hui, de gros nuages gris couvrent le ciel. Il pleut doucement sur les toits. Yasmine met son imperméable jaune et ses bottes pour aller à l'école sans se mouiller.",
            [
                ("1. Compréhension : Pourquoi Yasmine met-elle son imperméable ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Conjugaison : Complète avec « est » ou « sont »", "2 pts", "Les nuages ____ gris. | L'imperméable ____ jaune. | Les bottes ____ propres.", "10mm"),
                ("3. Pluriel des noms : Mets au pluriel", "2 pts", "un nuage → des ________ | une botte → des ________ | un toit → des ________", "10mm"),
            ],
            "Pour ne pas se mouiller | sont ; est ; sont | nuages ; bottes ; toits",
        ),
        (
            "Trimestre 2", "Bilan CE1 · Trimestre 2 (2)", "Le petit chaton gris",
            "Un petit chaton dort dans un panier près de la fenêtre. Il a les pattes blanches et une longue queue. Quand Yasmine rentre, il saute joyeusement pour jouer avec une pelote de laine.",
            [
                ("1. Compréhension : Où dort le chaton et avec quoi joue-t-il ?", "2 pts", "Où : ________ | Avec quoi : ________", "10mm"),
                ("2. Féminin / Masculin : Transforme au féminin", "2 pts", "un petit chat → une ________ ________ | un ami gentil → une ________ ________", "10mm"),
                ("3. Conjugaison : Conjugue « jouer » au présent", "2 pts", "Je ________ · Tu ________ · Nous ________ · Ils ________", "10mm"),
            ],
            "Dans un panier ; une pelote | petite chatte ; amie gentille | joue, joues, jouons, jouent",
        ),
        (
            "Trimestre 2", "Composition CE1 · École La Persévérance (Mme Drif)", "Petit Indien (Ann Rocard)",
            "Petit Indien, avec son arc et son carquois, n'a peur de rien. Quand il traverse le grand bois, il sifflote sur le chemin. Plume vole, sa flèche s'envole, le loup des forêts vite disparaît.",
            [
                ("1. Compréhension : Quel est le titre, l'auteur et la forme du texte (poème / BD) ?", "2.5 pts", "Titre : ________ | Auteur : ________ | Forme : ________", "10mm"),
                ("2. Lexique & Orthographe : Contraires de « petit, le jour, apparaît » + 2 mots avec le son [k]", "2.5 pts", "Contraires : ________ ; ________ ; ________ | Son [k] : ________ ; ________", "10mm"),
                ("3. Grammaire, Conjugaison & Dictée : Souligne sujet/adjectif dans « il traverse le grand bois », mets « Il sifflote sur le chemin » à l'imparfait (nous) + Dictée (L'Averse)", "5 pts", "Imparfait (nous) : Nous ________________ | Infinitif : ________", "14mm"),
            ],
            "Petit Indien ; Ann Rocard ; un poème | grand ; la nuit ; disparaît ; arc, carquois | sujet: il ; adj: grand ; Nous sifflotions (siffloter) | Dictée : Un arbre tremble sous le vent...",
        ),
        (
            "Trimestre 3", "Bilan CE1 · Trimestre 3 (1)", "La fête de fin d'année",
            "En juin, les élèves préparent la fête de l'école. Yasmine récite un joli poème sur la nature. Ses parents applaudissent fièrement dans la cour décorée de guirlandes.",
            [
                ("1. Compréhension : Que fait Yasmine pendant la fête ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Vocabulaire : Donne le contraire de", "2 pts", "joli ≠ ________ | content ≠ ________ | grand ≠ ________", "10mm"),
                ("3. Conjugaison : « avoir » et « être » au présent", "2 pts", "Nous ________ prêts. | Vous ________ de beaux cahiers. | J'____ un livre.", "10mm"),
            ],
            "Elle récite un poème | laid ; triste ; petit | sommes ; avez ; ai",
        ),
        (
            "Trimestre 3", "Bilan CE1 · Trimestre 3 (2)", "Les vacances au bord de la mer",
            "En été, la famille part à Tipaza. Le sable est chaud et l'eau est bleue. Yasmine construit un grand château de sable avec son frère et ramasse des coquillages.",
            [
                ("1. Compréhension : Où va la famille et que construit Yasmine ?", "2 pts", "Lieu : ________ | Construction : ________", "10mm"),
                ("2. Ordre alphabétique : Range ces mots", "2 pts", "mer · sable · château · été → ____________________________________", "10mm"),
                ("3. Production écrite : Écris 3 phrases sur ce que tu aimes faire en vacances.", "2 pts", "Rédaction :", "16mm"),
            ],
            "À Tipaza ; un château de sable | château · été · mer · sable",
        ),
    ],
    "3AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "Ma nouvelle école",
            "Je m'appelle Yasmine. J'ai huit ans et je suis en troisième année primaire. Mon école est grande et propre. Dans la cour, il y a des arbres et un drapeau national. J'aime beaucoup ma maîtresse.",
            [
                ("1. Compréhension : Quel âge a Yasmine et en quelle classe est-elle ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Remplace le sujet par « il » ou « elle »", "2 pts", "Yasmine aime sa maîtresse. → ____ | L'arbre est grand. → ____", "10mm"),
                ("3. Ponctuation : Mets . ou ?", "2 pts", "Mets . ou ? : Quel âge as-tu __ | Mon école est grande __", "8mm"),
            ],
            "8 ans, en 3AP | Elle ; Il | ? ; .",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "La bibliothèque du quartier",
            "Chaque jeudi après-midi, Karim va à la bibliothèque avec sa sœur. Ils choisissent des contes illustrés et des livres d'animaux. La bibliothécaire leur conseille de lire en silence.",
            [
                ("1. Compréhension : Quand Karim va-t-il à la bibliothèque et que choisit-il ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Conjugaison : Mets les verbes au présent", "2 pts", "Karim (choisir) ________ un livre. | Nous (aimer) ________ lire.", "10mm"),
                ("3. Production écrite : Écris 3 phrases pour présenter ton livre préféré.", "2 pts", "Rédaction :", "16mm"),
            ],
            "Jeudi après-midi ; des contes et livres d'animaux | choisit ; aimons",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "L'eau, un trésor précieux",
            "L'eau est indispensable à la vie des humains, des animaux et des plantes. À la maison, nous ne devons pas gaspiller l'eau potable. Il faut fermer le robinet quand on se brosse les dents.",
            [
                ("1. Compréhension : Pourquoi faut-il économiser l'eau ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Trouve dans le texte un nom au pluriel et un adjectif", "2 pts", "Nom au pluriel : ________ | Adjectif : ________", "10mm"),
                ("3. Conjugaison : Mets au futur simple", "2 pts", "Demain, je (fermer) ________ le robinet. | Tu (protéger) ________ la nature.", "10mm"),
            ],
            "Car elle est indispensable à la vie | humains/animaux/plantes ; précieux/potable | fermerai ; protégeras",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "Le fennec du Sahara",
            "Le fennec est un petit renard qui vit dans le Sahara algérien. Il a un pelage couleur sable et de très grandes oreilles qui lui permettent de supporter la chaleur. Il sort surtout la nuit.",
            [
                ("1. Compréhension : À quoi servent les grandes oreilles du fennec ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Orthographe : Accorde l'adjectif entre parenthèses", "2 pts", "une (petit) ________ gazelle | des oreilles (grand) ________", "10mm"),
                ("3. Production écrite : Décris un animal d'Algérie en 4 lignes.", "2 pts", "Rédaction :", "16mm"),
            ],
            "À supporter la chaleur | petite ; grandes",
        ),
        (
            "Trimestre 3", "Devoir 3 · Trimestre 3", "Une journée à la ferme",
            "Hier, les élèves ont visité une ferme près de Blida. Ils ont observé les vaches, les moutons et les poules. Le fermier leur a expliqué comment on fabrique le fromage et le beurre.",
            [
                ("1. Compréhension : Qu'a expliqué le fermier aux élèves ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Vocabulaire : Trouve le synonyme de « content » et l'antonyme de « loin »", "2 pts", "Synonyme : ________ | Antonyme : ________", "10mm"),
                ("3. Conjugaison : Souligne les verbes au passé composé", "2 pts", "Les élèves ont visité la ferme. Le fermier explique son métier.", "10mm"),
            ],
            "Comment fabriquer le fromage et le beurre | heureux/joyeux ; près | ont visité",
        ),
        (
            "Trimestre 3", "Composition Finale · Trimestre 3", "Le printemps en Kabylie",
            "Au printemps, les montagnes du Djurdjura se couvrent de fleurs colorées. Les cerisiers fleurissent et les ruisseaux chantent. Les familles organisent de joyeux pique-niques sous les oliviers.",
            [
                ("1. Compréhension : Quelle saison est décrite et où se passe la scène ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Relève un CCT (complément circonstanciel de temps) et un CCL (lieu)", "2 pts", "CCT : ________ | CCL : ________", "10mm"),
                ("3. Production écrite : Raconte une sortie en famille au printemps (4 à 5 lignes).", "2 pts", "Rédaction :", "16mm"),
            ],
            "Le printemps en Kabylie (Djurdjura) | Au printemps ; sous les oliviers / en Kabylie",
        ),
    ],
    "4AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "La Casbah d'Alger",
            "La Casbah est un quartier historique célèbre d'Alger. Ses ruelles étroites, ses maisons blanches et ses portes en bois sculpté racontent des siècles d'histoire. Elle est classée au patrimoine mondial de l'UNESCO.",
            [
                ("1. Compréhension : Cite deux caractéristiques des maisons de la Casbah.", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Entoure le COD dans chaque phrase", "2 pts", "Les touristes visitent la Casbah. | L'artisan sculpte le bois.", "10mm"),
                ("3. Orthographe : Complète avec « a » ou « à »", "2 pts", "La Casbah ___ des ruelles étroites. Nous allons ___ Alger.", "8mm"),
            ],
            "Maisons blanches, portes en bois sculpté | la Casbah ; le bois | a ; à",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "Le métier de pompier",
            "Le pompier exerce un métier courageux. Dès que l'alarme sonne, il enfile sa tenue ignifugée et monte dans le camion rouge. Il éteint les incendies et secourt les personnes en danger.",
            [
                ("1. Compréhension : Pourquoi dit-on que le métier de pompier est courageux ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Conjugaison : Mets au présent puis au futur simple", "2 pts", "Il (finir) ________ son intervention : Présent = ____ | Futur = ____", "10mm"),
                ("3. Production écrite : Quel métier veux-tu exercer plus tard et pourquoi ? (5 lignes)", "2 pts", "Rédaction :", "16mm"),
            ],
            "Il éteint les incendies et secourt les gens | finit ; finira",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "Protégeons les forêts !",
            "En été, la chaleur augmente le risque d'incendie dans nos forêts. Pour protéger les cèdres et les chênes, il est interdit d'allumer des feux en plein air ou de jeter des bouteilles en verre.",
            [
                ("1. Compréhension : Cite deux gestes interdits en forêt l'été.", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Indique si l'adjectif souligné est épithète ou attribut", "2 pts", "La forêt est <u>précieuse</u>. → ____ | Un <u>grand</u> cèdre → ____", "10mm"),
                ("3. Orthographe : « et » ou « est »", "2 pts", "Le chêne ___ robuste ___ il abrite les oiseaux.", "8mm"),
            ],
            "Allumer des feux ; jeter du verre | attribut ; épithète | est ; et",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "Ibn Sina, médecin génial",
            "Ibn Sina, appelé Avicenne en Europe, était un grand savant musulman. Dès son jeune âge, il a étudié la médecine et écrit le célèbre « Canon de la médecine », utilisé pendant des siècles.",
            [
                ("1. Compréhension : Quel livre célèbre Ibn Sina a-t-il écrit ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Conjugaison : Mets les verbes à l'imparfait", "2 pts", "Ibn Sina (lire) ________ beaucoup. | Les savants (écrire) ________ des livres.", "10mm"),
                ("3. Production écrite : Présente un savant ou une personnalité que tu admires (5 lignes).", "2 pts", "Rédaction :", "16mm"),
            ],
            "Le Canon de la médecine | lisait ; écrivaient",
        ),
        (
            "Trimestre 3", "Devoir 3 · Trimestre 3", "La solidarité à l'école",
            "Quand notre camarade Samy s'est cassé la jambe, toute la classe s'est mobilisée. Chaque soir, un élève lui apportait les leçons et les devoirs pour qu'il ne prenne aucun retard.",
            [
                ("1. Compréhension : Comment la classe a-t-elle aidé Samy ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Transforme à la forme négative", "2 pts", "Samy prend du retard. → ____________________________________", "10mm"),
                ("3. Vocabulaire : Donne deux mots de la même famille que « solidarité »", "2 pts", "Mots : ________________ , ________________", "8mm"),
            ],
            "En lui apportant les leçons et devoirs | Samy ne prend pas de retard | solidaire, solidairement",
        ),
        (
            "Trimestre 3", "Composition Finale · Trimestre 3", "Voyage à Tamanrasset",
            "Au cœur du Hoggar, Tamanrasset offre des paysages spectaculaires au coucher du soleil. Les montagnes de l'Assekrem prennent une couleur dorée inoubliable sous un ciel pur et étoilé.",
            [
                ("1. Compréhension : Quel spectacle offre l'Assekrem au coucher du soleil ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Donne la nature et la fonction des mots soulignés", "2 pts", "<u>Les montagnes</u> prennent <u>une couleur dorée</u>.", "10mm"),
                ("3. Production écrite : Décris une ville ou un paysage d'Algérie que tu aimerais visiter (6 lignes).", "2 pts", "Rédaction :", "16mm"),
            ],
            "Couleur dorée sous un ciel étoilé | Les montagnes (GN sujet) ; une couleur dorée (GN COD)",
        ),
    ],
    "5AP": [
        (
            "Trimestre 1", "Devoir 1 · Trimestre 1", "Le lion de l'Atlas",
            "Autrefois, le lion de l'Atlas peuplait les montagnes d'Afrique du Nord. Reconnaissable à sa crinière sombre et épaisse, il symbolisait la force et la noblesse. Aujourd'hui, il est protégé dans des parcs.",
            [
                ("1. Compréhension : À quoi reconnaissait-on le lion de l'Atlas ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Relève dans le texte un complément de nom et un adjectif qualificatif", "2 pts", "Complément de nom : ________ | Adjectif : ________", "10mm"),
                ("3. Conjugaison : Mets la première phrase au présent de l'indicatif", "2 pts", "Aujourd'hui, le lion ________ les montagnes.", "10mm"),
            ],
            "À sa crinière sombre et épaisse | de l'Atlas / d'Afrique ; sombre/épaisse | peuple",
        ),
        (
            "Trimestre 1", "Composition 1 · Trimestre 1", "L'alimentation équilibrée",
            "Pour rester en bonne santé, notre corps a besoin d'une alimentation variée : des fruits et légumes riches en vitamines, des protéines pour les muscles et beaucoup d'eau pure chaque jour.",
            [
                ("1. Compréhension : Quel est le rôle des fruits, légumes et protéines ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Remplace le COD par un pronom (le, la, les)", "2 pts", "L'enfant mange <u>les fruits</u>. → L'enfant ____ mange.", "10mm"),
                ("3. Production écrite : Rédige un court paragraphe (6 lignes) pour conseiller une bonne hygiène de vie.", "2 pts", "Rédaction :", "16mm"),
            ],
            "Vitamines et muscles | les",
        ),
        (
            "Trimestre 2", "Devoir 2 · Trimestre 2", "Les énergies propres au Sahara",
            "L'Algérie investit dans les centrales solaires au Sahara. Grâce aux rayons intenses du soleil, les panneaux photovoltaïques produisent de l'électricité propre sans rejeter de gaz polluants.",
            [
                ("1. Compréhension : Quel est l'avantage des panneaux photovoltaïques ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Transforme à la voix passive (ou identifie sujet/COD)", "2 pts", "Les panneaux produisent l'électricité. → L'électricité ________________________", "10mm"),
                ("3. Orthographe : Accorde le participe passé", "2 pts", "Les centrales sont (installer) ________ au Sud. | L'énergie est (produire) ________ proprement.", "10mm"),
            ],
            "Ils produisent de l'électricité propre sans polluer | est produite par les panneaux | installées ; produite",
        ),
        (
            "Trimestre 2", "Composition 2 · Trimestre 2", "La lecture, fenêtre sur le monde",
            "Lire un livre développe l'imagination, enrichit le vocabulaire et améliore l'orthographe. Que ce soit un roman d'aventures ou une encyclopédie scientifique, chaque page nous rend plus curieux et plus savants.",
            [
                ("1. Compréhension : Cite trois bienfaits de la lecture mentionnés dans le texte.", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Conjugaison : Mets au passé composé puis au futur simple", "2 pts", "Nous (choisir) ________ un roman : Passé composé = ________ | Futur = ________", "10mm"),
                ("3. Production écrite : Explique en 6 à 8 lignes pourquoi tu aimes lire.", "2 pts", "Rédaction :", "16mm"),
            ],
            "Imagination, vocabulaire, orthographe | avons choisi ; choisirons",
        ),
        (
            "Trimestre 3", "Sujet Blanc Entrée CEM · T3 (1)", "Le tremblement de terre : agir avec calme",
            "Lors d'un séisme, il faut garder son sang-froid. À l'intérieur d'un bâtiment, on s'abrite sous une table solide loin des fenêtres. Ensuite, on évacue par les escaliers sans jamais prendre l'ascenseur.",
            [
                ("1. Compréhension : Cite deux consignes de sécurité pendant et après un séisme.", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Transforme en phrase impérative (2e pers. pluriel)", "2 pts", "Vous devez garder votre sang-froid. → ________________________", "10mm"),
                ("3. Orthographe : Homophones « son / sont » et « ces / ses »", "2 pts", "Les élèves ____ calmes. Chacun prend ____ sac et ____ affaires.", "10mm"),
            ],
            "S'abriter sous une table ; prendre les escaliers | Gardez votre sang-froid ! | sont ; son ; ses",
        ),
        (
            "Trimestre 3", "Sujet Blanc Entrée CEM · T3 (2)", "En route vers le CEM !",
            "Après cinq années d'efforts à l'école primaire, Yasmine se prépare à entrer au collège (CEM). Elle sait désormais analyser un texte, résoudre des problèmes complexes et travailler avec méthode et persévérance.",
            [
                ("1. Compréhension : Quelles compétences Yasmine a-t-elle acquises ?", "2 pts", "Réponse : ________________________________________", "10mm"),
                ("2. Grammaire : Analyse : « Yasmine analyse un texte difficile avec méthode. »", "2 pts", "Sujet : ________ | Verbe : ________ | COD : ________ | CC de manière : ________", "10mm"),
                ("3. Production écrite (Synthèse CEM) : Rédige 8 lignes pour parler de ton passage au CEM et de tes objectifs.", "2 pts", "Rédaction :", "16mm"),
            ],
            "Analyser un texte, résoudre des problèmes, travailler avec méthode | Yasmine ; analyse ; un texte difficile ; avec méthode",
        ),
    ],
}


def build_francais_devoirs(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère les 6 pages de Devoirs & Compositions de Français (T1, T2, T3) pour un niveau."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg
    for trim, title, texte_titre, texte_body, exs, ans in FRANCAIS_BANK[level]:
        blocks = "".join(_ex_block(t, pts, c, h) for t, pts, c, h in exs)
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)} ({level})</h2>
          <span class="sheet-title-ar">Français · {html.escape(trim)}</span>
        </div>
        <div class="tip-box" style="margin-bottom:3mm;">
          <strong>Texte : {html.escape(texte_titre)}</strong><br/>
          <span style="color:#000000;">{html.escape(texte_body)}</span>
        </div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{blocks}</div>
        """
        page_html = f"""
        <section class="page tome2">
          <div class="page-header"><span class="page-kicker">DEVOIRS &amp; COMPOSITIONS · {level}</span><span class="page-trimestre-pill">{html.escape(trim)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body}</div>
          <div class="page-footer"><span>La Collection de Yasmine · {level} · Tome 2</span><span class="page-num">{pg}</span></div>
        </section>
        """
        pages.append(page_html)
        answers.append((f"{title} ({level})", ans))
        pg += 1
    return pages, answers, pg


# ==============================================================================
# 3. BANQUE DEVOIRS & COMPOSITIONS — ARABE (RTL) & ANGLAIS (TOME 3 : 2AP → 5AP)
# ==============================================================================

ARABE_BANK: dict[str, list[tuple[str, str, str, str, list[tuple[str, str, str]], str]]] = {
    "2AP": [
        (
            "Trimestre 1", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (١)", "فِي سَاحَةِ الْمَدْرَسَةِ",
            "دَقَّ الْجَرَسُ، فَاصْطَفَّ التَّلَامِيذُ فِي السَّاحَةِ بِانْتِظَامٍ. رَفَعْنَا الْعَلَمَ الْوَطَنِيَّ وَأَنْشَدْنَا النَّشِيدَ، ثُمَّ دَخَلْنَا الْقِسْمَ بِهُدُوءٍ.",
            [
                ("١- الْفَهْمُ : أَيْنَ اصْطَفَّ التَّلَامِيذُ وَمَاذَا رَفَعُوا؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : أَكْمِلْ بِـ «هَذَا» أَوْ «هَذِهِ»", "٤ ن", "____ قِسْمٌ جَمِيلٌ · ____ سَاحَةٌ وَاسِعَةٌ · ____ عَلَمٌ وَطَنِيٌّ", "10mm"),
                ("٣- الْإِمْلَاءُ : أَكْمِلْ بِـ (ة) أَوْ (ت)", "٣ ن", "مَدْرَسَــ___ · بَيْــ___ · سَاحَــ___ · بِنْــ___", "8mm"),
            ],
            "فِي السَّاحَةِ؛ رَفَعُوا الْعَلَمَ | هَذَا، هَذِهِ، هَذَا | مَدْرَسَة، بَيْت، سَاحَة، بِنْت",
        ),
        (
            "Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ", "عَائِلَةُ يَاسْمِينَ",
            "تَسْكُنُ يَاسْمِينُ مَعَ أُسْرَتِهَا السَّعِيدَةِ. يُسَاعِدُ الْأَبُ أَبْنَاءَهُ فِي الْمُرَاجَعَةِ، وَتُحَضِّرُ الْأُمُّ طَعَامًا لَذِيذًا وَمُفِيدًا.",
            [
                ("١- الْفَهْمُ : كَيْفَ يُسَاعِدُ الْأَبُ أَبْنَاءَهُ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : ضَعْ «أَنَا» أَوْ «نَحْنُ»", "٤ ن", "____ أُرَاجِعُ دُرُوسِي · ____ نُحِبُّ عَائِلَتَنَا · ____ أُسَاعِدُ أُمِّي", "10mm"),
                ("٣- الْكِتَابَةُ : رَتِّبِ الْكَلِمَاتِ لِتَكْوِينِ جُمْلَةٍ مُفِيدَةٍ", "٣ ن", "يَاسْمِينُ - دُرُوسَهَا - كُلَّ - تُرَاجِعُ - يَوْمٍ ← ____________________________", "10mm"),
            ],
            "فِي الْمُرَاجَعَةِ | أَنَا، نَحْنُ، أَنَا | تُرَاجِعُ يَاسْمِينُ دُرُوسَهَا كُلَّ يَوْمٍ",
        ),
        (
            "Trimestre 2", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٢)", "النَّظَافَةُ مِنَ الْإِيمَانِ",
            "يَغْسِلُ كَرِيمٌ يَدَيْهِ قَبْلَ الْأَكْلِ وَبَعْدَهُ، وَيُحَافِظُ عَلَى نَظَافَةِ كُتُبِهِ وَثِيَابِهِ، لِأَنَّ النَّظَافَةَ تَحْمِي الْجِسْمَ مِنَ الْأَمْرَاضِ.",
            [
                ("١- الْفَهْمُ : لِمَاذَا يُحَافِظُ كَرِيمٌ عَلَى النَّظَافَةِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : هَاتِ ضِدَّ : قَبْلَ ≠ ______ · نَظِيفٌ ≠ ______", "٤ ن", "الْمُرَادِفُ : تَحْمِي = ______", "10mm"),
                ("٣- التَّعْبِيرُ : اُكْتُبْ جُمْلَتَيْنِ عَنْ نَظَافَةِ الْقِسْمِ", "٣ ن", "التَّعْبِيرُ :", "14mm"),
            ],
            "لِأَنَّهَا تَحْمِي مِنَ الْأَمْرَاضِ | بَعْدَ؛ وَسِخٌ؛ تَقِي/تَحْفَظُ",
        ),
        (
            "Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي", "شَجَرَةُ الزَّيْتُونِ",
            "فِي بَيْتِ جَدِّي شَجَرَةُ زَيْتُونٍ مُبَارَكَةٌ. تُعْطِينَا زَيْتًا صَافِيًا وَثِمَارًا لَذِيذَةً، وَتَبْقَى خَضْرَاءَ طُولَ السَّنَةِ.",
            [
                ("١- الْفَهْمُ : مَاذَا تُعْطِينَا شَجَرَةُ الزَّيْتُونِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : اِسْتَخْرِجْ مِنَ النَّصِّ : كَلِمَةً بِهَا تَاءٌ مَرْبُوطَةٌ (____) وَتَاءٌ مَفْتُوحَةٌ (____)", "٤ ن", "حَوِّلْ إِلَى الْمُؤَنَّثِ : جَدِّي ← ______ · فَلَّاحٌ ← ______", "10mm"),
                ("٣- التَّرْكِيبُ : أَكْمِلْ بِـ «فِي» أَوْ «عَلَى»", "٣ ن", "الْعُصْفُورُ ____ الشَّجَرَةِ · نَجْلِسُ ____ الْحَدِيقَةِ", "8mm"),
            ],
            "زَيْتًا صَافِيًا وَثِمَارًا لَذِيذَةً | شَجَرَة؛ بَيْت؛ جَدَّتِي؛ فَلَّاحَة | عَلَى؛ فِي",
        ),
        (
            "Trimestre 2", "اِخْتِبَارُ مَدْرَسَةِ الْمُثَابَرَةِ · ف ٢ (الأُسْتَاذَةُ غَبَّاش)", "تَنْظِيفُ الْحَيِّ",
            "اِتَّفَقَ عُمَرُ مَعَ أَصْدِقَائِهِ عَلَى اللِّقَاءِ بَعْدَ الْعَصْرِ لِلَّعِبِ فِي سَاحَةِ الْحَيِّ. وَفِي طَرِيقِهِمْ، شَاهَدُوا الْكَثِيرَ مِنَ النُّفَايَاتِ مُنْتَشِرَةً فِي كُلِّ مَكَانٍ، فَقَالَ عُمَرُ: مَا رَأْيُكُمْ أَنْ نَتَعَاوَنَ جَمِيعًا فِي تَنْظِيفِ حَيِّنَا؟ عَمِلَ الْأَطْفَالُ بِجِدٍّ وَنَشَاطٍ حَتَّى أَصْبَحَ الْحَيُّ نَظِيفًا وَجَمِيلًا.",
            [
                ("١- الْبِنَاءُ الْفِكْرِيُّ : مَا الْعُنْوَانُ الْمُنَاسِبُ وَكَيْفَ أَصْبَحَ الْحَيُّ؟ هَاتِ مُرَادِفَ «الْقُمَامَات» وَضِدَّ «الْقَلِيل»", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : اِسْتَخْرِجْ (فِعْل / اِسْم إِشَارَة / حَرْف جَرّ / اِسْم مَجْرُور) وَأَكْمِلْ : هُوَ نَظَّفَ ← هِيَ ____ / هُمْ ____", "٤ ن", "الِاسْتِخْرَاجُ وَالتَّحْوِيلُ :", "10mm"),
                ("٣- الْوَضْعِيَّةُ وَالْإِمْلَاءُ : أَكْمِلْ (الشَّارِع، الشُّجَيْرَات، النُّفَايَات، لِتَنْظِيف) + إِمْلَاء «حَدِيقَةُ التَّجَارِبِ»", "٣ ن", "فِي يَوْمِ الْبِيئَةِ، اجْتَمَعَ السُّكَّانُ ____ الْحَيِّ، فَرِيقٌ يَكْنُسُ ____، وَفَرِيقٌ يَجْمَعُ ____، وَأَطْفَالٌ يَغْرِسُونَ ____.", "12mm"),
            ],
            "تنظيف الحي؛ صار نظيفًا وجميلًا؛ النفايات؛ الكثير | فعل: قال، اسم إشارة: هذه، حرف جر: في، اسم مجرور: طريق؛ نظّفت / نظّفوا | لتنظيف، الشارع، النفايات، الشجيرات",
        ),
        (
            "Trimestre 3", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٣)", "فَصْلُ الرَّبِيعِ",
            "جَاءَ الرَّبِيعُ فَتَفَتَّحَتِ الْأَزْهَارُ الْمُلَوَّنَةُ، وَغَرَّدَتِ الْعَصَافِيرُ فَوْقَ الْأَغْصَانِ. خَرَجَ الْأَطْفَالُ يَلْعَبُونَ بِفَرَحٍ فِي الْمُرُوجِ الْخَضْرَاءِ.",
            [
                ("١- الْفَهْمُ : مَاذَا حَدَثَ لِلْأَزْهَارِ وَالْعَصَافِيرِ فِي الرَّبِيعِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : حَوِّلْ إِلَى الْجَمْعِ : عُصْفُورٌ ← ______ · زَهْرَةٌ ← ______", "٤ ن", "ضَعْ «هُوَ» أَوْ «هِيَ» : ____ تَلْعَبُ · ____ يُغَرِّدُ", "10mm"),
                ("٣- التَّعْبِيرُ : صِفْ حَدِيقَةً فِي الرَّبِيعِ بِجُمْلَتَيْنِ", "٣ ن", "التَّعْبِيرُ :", "14mm"),
            ],
            "تَفَتَّحَتِ الْأَزْهَارُ وَغَرَّدَتِ الْعَصَافِيرُ | عَصَافِيرُ؛ أَزْهَارٌ | هِيَ؛ هُوَ",
        ),
        (
            "Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ", "وَسَائِلُ النَّقْلِ",
            "سَافَرَ أَمِينُ مَعَ أُسْرَتِهِ إِلَى وَهْرَانَ بِالْقِطَارِ السَّرِيعِ. شَاهَدَ مِنَ النَّافِذَةِ الْجِبَالَ وَالْحُقُولَ، وَقَالَ : مَا أَجْمَلَ بِلَادَنَا الْجَزَائِرَ!",
            [
                ("١- الْفَهْمُ : بِمَاذَا سَافَرَ أَمِينُ وَإِلَى أَيْنَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- اللُّغَةُ : اِسْتَخْرِجْ جُمْلَةً تَعَجُّبِيَّةً مِنَ النَّصِّ", "٣ ن", "الْجُمْلَةُ : ________________________________________", "8mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٣ جُمَلٍ عَنْ رِحْلَةٍ قُمْتَ بِهَا مَعَ عَائِلَتِكَ", "٤ ن", "الْإِنْتَاجُ :", "16mm"),
            ],
            "بِالْقِطَارِ إِلَى وَهْرَانَ | مَا أَجْمَلَ بِلَادَنَا الْجَزَائِرَ!",
        ),
    ],
    "3AP": [
        (
            "Trimestre 1", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (١)", "التَّعَاوُنُ فِي الْحَيِّ",
            "فِي يَوْمِ الْعُطْلَةِ، اِجْتَمَعَ أَبْنَاءُ الْحَيِّ لِتَنْظِيفِ الشَّارِعِ وَغَرْسِ الشُّجَيْرَاتِ. شَكَرَ الْجِيرَانُ الْأَطْفَالَ عَلَى هَذَا الْعَمَلِ النَّبِيلِ.",
            [
                ("١- الْفَهْمُ : مَتَى اجْتَمَعَ أَبْنَاءُ الْحَيِّ وَلِمَاذَا؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : صَنِّفْ فِي جَدْوَلٍ (اِسْم / فِعْل / حَرْف)", "٤ ن", "اِجْتَمَعَ · الْحَيِّ · فِي · شَكَرَ · الْعَمَلِ · عَلَى", "10mm"),
                ("٣- الْإِمْلَاءُ : عَلِّلْ كِتَابَةَ التَّاءِ الْمَفْتُوحَةِ فِي : «بَيْتٌ» وَالتَّاءِ الْمَرْبُوطَةِ فِي : «شَجَرَةٌ»", "٣ ن", "التَّعْلِيلُ :", "10mm"),
            ],
            "يَوْمَ الْعُطْلَةِ لِتَنْظِيفِ الشَّارِعِ | أَسْمَاء: الْحَيِّ، الْعَمَلِ؛ أَفْعَال: اجْتَمَعَ، شَكَرَ؛ حُرُوف: فِي، عَلَى | بَيْتٌ: تَاءٌ مَفْتُوحَةٌ لِأَنَّهُ اِسْمٌ ثُلَاثِيٌّ سَاكِنُ الْوَسَطِ؛ شَجَرَةٌ: تَاءٌ مَرْبُوطَةٌ لِأَنَّهُ اِسْمٌ مُفْرَدٌ مُؤَنَّثٌ",
        ),
        (
            "Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ", "الْكِتَابُ خَيْرُ جَلِيسٍ",
            "قَرَأَتْ يَاسْمِينُ قِصَّةً مُفِيدَةً فِي مَكْتَبَةِ الْمَدْرَسَةِ. تُعَلِّمُنَا الْقِرَاءَةُ الْكَلِمَاتِ الْجَدِيدَةَ وَتَزِيدُنَا عِلْمًا وَأَدَبًا.",
            [
                ("١- الْفَهْمُ : مَا فَائِدَةُ الْقِرَاءَةِ حَسَبَ النَّصِّ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ مَا تَحْتَهُ خَطٌّ (أَوْ حَدِّدْ نَوْعَ الْجُمْلَةِ)", "٣ ن", "نَوْعُ جُمْلَةِ «قَرَأَتْ يَاسْمِينُ قِصَّةً» : ______ | حَوِّلْ «قَرَأَ» إِلَى الْمُضَارِعِ : ______", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ فَقْرَةً مِنْ ٤ أَسْطُرٍ عَنْ أَهَمِّيَّةِ الْمُطَالَعَةِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "تُعَلِّمُنَا الْكَلِمَاتِ الْجَدِيدَةَ وَتَزِيدُنَا عِلْمًا | جُمْلَةٌ فِعْلِيَّةٌ؛ يَقْرَأُ",
        ),
        (
            "Trimestre 2", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٢)", "حِرْفَةُ صِنَاعَةِ الْفَخَّارِ",
            "يَصْنَعُ الْحِرَفِيُّ الْجَزَائِرِيُّ أَوَانِيَ فَخَّارِيَّةً رَائِعَةً مِنَ الطِّينِ، ثُمَّ يُزَيِّنُهَا بِأَلْوَانٍ زَاهِيَةٍ وَنُقُوشٍ تَقْلِيدِيَّةٍ أَصِيلَةٍ.",
            [
                ("١- الْفَهْمُ : مِمَّ يَصْنَعُ الْحِرَفِيُّ الْأَوَانِيَ الْفَخَّارِيَّةَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : حَوِّلْ إِلَى الْأَمْرِ : يَصْنَعُ ← ______ · يَشْكُرُ ← ______", "٤ ن", "اِسْتَخْرِجْ جَمْعَ تَكْسِيرٍ : ______", "10mm"),
                ("٣- التَّعْبِيرُ : اُكْتُبْ ٣ أَسْطُرٍ عَنْ حِرْفَةٍ تَقْلِيدِيَّةٍ فِي بِلَادِنَا", "٣ ن", "التَّعْبِيرُ :", "14mm"),
            ],
            "مِنَ الطِّينِ | اِصْنَعْ؛ اُشْكُرْ؛ أَوَانِي / أَلْوَان / نُقُوش",
        ),
        (
            "Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي", "الرِّيَاضَةُ وَالصِّحَّةُ",
            "تُقَوِّي الرِّيَاضَةُ الْعَضَلَاتِ وَتُنَشِّطُ الدَّوْرَةَ الدَّمَوِيَّةَ. يُمَارِسُ التَّلَامِيذُ الْجَرْيَ وَكُرَةَ الْقَدَمِ بِنَشَاطٍ كُلَّ أُسْبُوعٍ.",
            [
                ("١- الْفَهْمُ : اُذْكُرْ فَائِدَتَيْنِ لِلرِّيَاضَةِ مِنَ النَّصِّ", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : حَوِّلِ الْجُمْلَةَ الْفِعْلِيَّةَ إِلَى اِسْمِيَّةٍ", "٣ ن", "تُقَوِّي الرِّيَاضَةُ الْعَضَلَاتِ ← ____________________________________", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٤ أَسْطُرٍ عَنْ رِيَاضَتِكَ الْمُفَضَّلَةِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "تُقَوِّي الْعَضَلَاتِ وَتُنَشِّطُ الدَّوْرَةَ الدَّمَوِيَّةَ | الرِّيَاضَةُ تُقَوِّي الْعَضَلَاتِ",
        ),
        (
            "Trimestre 3", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٣)", "التَّوْفِيرُ وَالِاقْتِصَادُ",
            "شَرَحَتِ الْمُعَلِّمَةُ لِتَلَامِيذِ السَّنَةِ الثَّالِثَةِ أَهَمِّيَّةَ الِاقْتِصَادِ فِي اسْتِعْمَالِ الْكَهْرَبَاءِ وَالْمَاءِ لِحِمَايَةِ ثَرَوَاتِ الْوَطَنِ.",
            [
                ("١- الْفَهْمُ : لِمَاذَا نَقْتَصِدُ فِي الْمَاءِ وَالْكَهْرَبَاءِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : ضَعِ الْأَسْمَاءَ الْمَوْصُولَةَ (الَّذِي / الَّتِي)", "٤ ن", "الْمُعَلِّمَةُ ____ شَرَحَتِ الدَّرْسَ | التِّلْمِيذُ ____ يُحَافِظُ عَلَى الْمَاءِ", "10mm"),
                ("٣- الْإِمْلَاءُ : اِسْتَخْرِجْ كَلِمَةً بِهَا هَمْزَةُ قَطْعٍ (____) وَهَمْزَةُ وَصْلٍ (____)", "٣ ن", "الْإِجَابَةُ :", "8mm"),
            ],
            "لِحِمَايَةِ ثَرَوَاتِ الْوَطَنِ | الَّتِي؛ الَّذِي | أَهَمِّيَّة (قطع)؛ اسْتِعْمَال (وصل)",
        ),
        (
            "Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ", "عُطْلَةٌ فِي الْوَاحَةِ",
            "زَارَتْ أُسْرَةُ يَاسْمِينَ وَاحَةَ بَسْكَرَةَ فِي الرَّبِيعِ. أُعْجِبُوا بِبَسَاتِينِ النَّخِيلِ الْبَاسِقَةِ وَبِكَرَمِ أَهْلِ الصَّحْرَاءِ الطَّيِّبِينَ.",
            [
                ("١- الْفَهْمُ : بِمَاذَا أُعْجِبَتِ الْأُسْرَةُ فِي بَسْكَرَةَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : حَوِّلْ إِلَى الْمُثَنَّى : نَخْلَةٌ ← ______ · زَائِرٌ ← ______", "٣ ن", "أَسْنِدْ «زَارَ» إِلَى الضَّمِيرِ «هُمْ» : ______", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٥ أَسْطُرٍ تَصِفُ فِيهَا مَدِينَةً جَزَائِرِيَّةً زُرْتَهَا", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "بِبَسَاتِينِ النَّخِيلِ وَكَرَمِ الْأَهْلِ | نَخْلَتَانِ؛ زَائِرَانِ؛ زَارُوا",
        ),
    ],
    "4AP": [
        (
            "Trimestre 1", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (١)", "حُبُّ الْوَطَنِ",
            "الْوَطَنُ هُوَ الْبَيْتُ الْكَبِيرُ الَّذِي يَحْتَضِنُنَا. يَجِبُ عَلَى كُلِّ تِلْمِيذٍ أَنْ يَجْتَهِدَ فِي دِرَاسَتِهِ لِيَبْنِيَ مُسْتَقْبَلَ الْجَزَائِرِ بِالْعِلْمِ وَالْأَخْلَاقِ.",
            [
                ("١- الْفَهْمُ : كَيْفَ يَخْدِمُ التِّلْمِيذُ وَطَنَهُ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ مَا تَحْتَهُ خَطٌّ", "٤ ن", "<u>الْوَطَنُ</u> <u>جَمِيلٌ</u> (مُبْتَدَأ وَخَبَر) · يَجْتَهِدُ <u>التِّلْمِيذُ</u> (فَاعِل)", "10mm"),
                ("٣- الْإِمْلَاءُ : عَيِّنْ سَبَبَ كِتَابَةِ الْهَمْزَةِ عَلَى الْأَلِفِ فِي «سَأَلَ»", "٣ ن", "التَّعْلِيلُ :", "8mm"),
            ],
            "بِالِاجْتِهَادِ فِي الدِّرَاسَةِ وَالْعِلْمِ وَالْأَخْلَاقِ | الْوَطَنُ: مبتدأ مرفوع؛ جَمِيلٌ: خبر مرفوع؛ التِّلْمِيذُ: فاعل مرفوع | مفتوحة وما قبلها مفتوح",
        ),
        (
            "Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ", "الْبِئْرُ وَالْجَارُ الصَّالِحُ",
            "تَقَاسَمَ الْجِيرَانُ مَاءَ الْبِئْرِ فِي قَرْيَتِهِمْ بِالتَّسَاوِي أَيَّامَ الْجَفَافِ، فَعَمَّتِ الْمَحَبَّةُ وَسَادَ التَّكَافُلُ بَيْنَ الْجَمِيعِ.",
            [
                ("١- الْفَهْمُ : مَا نَتِيجَةُ تَقَاسُمِ الْمَاءِ بَيْنَ الْجِيرَانِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَدْخِلْ «كَانَ» عَلَى الْجُمْلَةِ : الْجَارُ مُتَعَاوِنٌ ← __________________", "٣ ن", "أَعْرِبْ «الْمَاءَ» فِي «تَقَاسَمَ الْجَارُ الْمَاءَ» : ______", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٦ أَسْطُرٍ عَنْ فَضْلِ التَّعَاوُنِ بَيْنَ الْجِيرَانِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "عَمَّتِ الْمَحَبَّةُ وَالتَّكَافُلُ | كَانَ الْجَارُ مُتَعَاوِنًا؛ الْمَاءَ: مفعول به منصوب",
        ),
        (
            "Trimestre 2", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٢)", "جَمَالُ طَبِيعَةِ تِيكْجِدَةَ",
            "تُعَدُّ جِبَالُ تِيكْجِدَةَ لُؤْلُؤَةً طَبِيعِيَّةً تَكْسُوهَا الثُّلُوجُ شِتَاءً وَتَتَلَأْلَأُ فِيهَا الْيَنَابِيعُ رَبِيعًا، وَيَقْصِدُهَا الزُّوَّارُ مِنَ الْوَطَنِ كُلِّهِ.",
            [
                ("١- الْفَهْمُ : مَاذَا يَزْدَانُ فِي تِيكْجِدَةَ شِتَاءً وَرَبِيعًا؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : اِسْتَخْرِجْ جَارًّا وَمَجْرُورًا (____) وَظَرْفَ زَمَانٍ (____)", "٤ ن", "حَوِّلْ إِلَى جَمْعِ الْمُذَكَّرِ السَّالِمِ : الزَّائِرُ ← ______", "10mm"),
                ("٣- الْإِمْلَاءُ : عَلِّلْ كِتَابَةَ الْهَمْزَةِ فِي «لُؤْلُؤَة»", "٣ ن", "التَّعْلِيلُ :", "8mm"),
            ],
            "تَكْسُوهَا الثُّلُوجُ شِتَاءً وَتَتَلَأْلَأُ الْيَنَابِيعُ رَبِيعًا | مِنَ الْوَطَنِ؛ شِتَاءً/رَبِيعًا؛ الزَّائِرُونَ | سَاكِنَةٌ وَمَا قَبْلَهَا مَضْمُومٌ",
        ),
        (
            "Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي", "اِخْتِرَاعُ الْبُوصَلَةِ",
            "اِسْتَعَانَ الْبَحَّارَةُ قَدِيمًا بِالنُّجُومِ لِمَعْرِفَةِ الِاتِّجَاهَاتِ، ثُمَّ تَطَوَّرَتِ الْبُوصَلَةُ الَّتِي سَاعَدَتِ الْعُلَمَاءَ وَالْمُسَافِرِينَ عَلَى عُبُورِ الْمُحِيطَاتِ بِأَمَانٍ.",
            [
                ("١- الْفَهْمُ : كَيْفَ سَاعَدَتِ الْبُوصَلَةُ الْبَحَّارَةَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ : الْبُوصَلَةُ مُفِيدَةٌ · اِسْتَخْرِجْ فِعْلًا مَاضِيًا مَبْنِيًّا", "٣ ن", "الْإِجَابَةُ :", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٦ أَسْطُرٍ عَنِ اخْتِرَاعٍ غَيَّرَ حَيَاةَ الْإِنْسَانِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "سَاعَدَتْهُمْ عَلَى عُبُورِ الْمُحِيطَاتِ بِأَمَانٍ | مبتدأ مرفوع وخبر مرفوع؛ اِسْتَعَانَ/تَطَوَّرَتْ",
        ),
        (
            "Trimestre 3", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٣)", "صِنَاعَةُ الْوَرَقِ وَالتَّدْوِيرُ",
            "يُصْنَعُ الْوَرَقُ مِنْ خَشَبِ الْأَشْجَارِ، لِذَلِكَ تَقُومُ الْمَصَانِعُ الْحَدِيثَةُ بِإِعَادَةِ تَدْوِيرِ الْوَرَقِ الْمُسْتَعْمَلِ لِلْحِفَاظِ عَلَى الْغَابَاتِ وَتَقْلِيلِ النُّفَايَاتِ.",
            [
                ("١- الْفَهْمُ : مَا فَائِدَةُ إِعَادَةِ تَدْوِيرِ الْوَرَقِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَدْخِلْ «لَمْ» عَلَى «يُحَافِظُ» وَاضْبِطْهُ بِالشَّكْلِ", "٤ ن", "لَمْ ______ عَلَى الْغَابَاتِ | اِسْتَخْرِجْ مُضَافًا إِلَيْهِ : ______", "10mm"),
                ("٣- الْإِمْلَاءُ : أَكْمِلِ الْمُضَارِعَ بِالْوَاوِ أَوِ الْيَاءِ", "٣ ن", "دَعَا ← يَدْعُــ__ · مَشَى ← يَمْشِــ__", "8mm"),
            ],
            "الْحِفَاظُ عَلَى الْغَابَاتِ وَتَقْلِيلُ النُّفَايَاتِ | لَمْ يُحَافِظْ؛ الْأَشْجَارِ / الْوَرَقِ | يَدْعُو؛ يَمْشِي",
        ),
        (
            "Trimestre 3", "اِخْتِبَارُ الْفَصْلِ الثَّالِثِ", "الْحَاسُوبُ وَالْعِلْمُ",
            "أَصْبَحَ الْحَاسُوبُ وَسِيلَةً ضَرُورِيَّةً فِي التَّعْلِيمِ وَالْبَحْثِ الْعِلْمِيِّ، لَكِنَّ اسْتِعْمَالَهُ يَتَطَلَّبُ تَنْظِيمَ الْوَقْتِ حَتَّى لَا يُؤَثِّرَ فِي الصِّحَّةِ وَالدِّرَاسَةِ.",
            [
                ("١- الْفَهْمُ : مَا الشَّرْطُ لِاسْتِعْمَالِ الْحَاسُوبِ بِشَكْلٍ صَحِيحٍ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : عَيِّنْ اسْمَ «أَصْبَحَ» وَخَبَرَهَا فِي : «أَصْبَحَ الْحَاسُوبُ وَسِيلَةً»", "٣ ن", "اِسْمُ أَصْبَحَ : ______ | خَبَرُهَا : ______", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٦ أَسْطُرٍ عَنْ فَوَائِدِ الْحَاسُوبِ وَأَضْرَارِ الْإِفْرَاطِ فِيهِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "تَنْظِيمُ الْوَقْتِ | الْحَاسُوبُ؛ وَسِيلَةً",
        ),
    ],
    "5AP": [
        (
            "Trimestre 1", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (١)", "طَلَبُ الْعِلْمِ فَرِيضَةٌ",
            "إِنَّ الْعِلْمَ نُورٌ يَهْدِي الْأُمَمَ إِلَى الرُّقِيِّ وَالِازْدِهَارِ. فَقَدْ بَرَعَ الْعُلَمَاءُ الْمُسْلِمُونَ فِي الطِّبِّ وَالْفَلَكِ وَالرِّيَاضِيَّاتِ لِأَنَّهُمْ أَخْلَصُوا فِي الْبَحْثِ.",
            [
                ("١- الْفَهْمُ : فِي أَيِّ مَجَالَاتٍ بَرَعَ الْعُلَمَاءُ الْمُسْلِمُونَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ مَا تَحْتَهُ خَطٌّ : «إِنَّ <u>الْعِلْمَ</u> <u>نُورٌ</u>»", "٤ ن", "الْإِعْرَابُ : ________________________________________", "10mm"),
                ("٣- الصَّرْفُ : حَوِّلْ «يَهْدِي» إِلَى جَمْعِ الْمُذَكَّرِ مَعَ «أَنْتُمْ»", "٣ ن", "أَنْتُمْ ____________", "8mm"),
            ],
            "فِي الطِّبِّ وَالْفَلَكِ وَالرِّيَاضِيَّاتِ | الْعِلْمَ: اسم إن منصوب؛ نُورٌ: خبر إن مرفوع | تَهْدُونَ",
        ),
        (
            "Trimestre 1", "اِخْتِبَارُ الْفَصْلِ الْأَوَّلِ", "الصَّدَاقَةُ الْحَقِيقِيَّةُ",
            "الصَّدِيقُ الْوَفِيُّ هُوَ الَّذِي يَقِفُ بِجَانِبِكَ فِي الشَّدَائِدِ وَيَنْصَحُكَ بِالْخَيْرِ. إِنَّ الصَّدَاقَةَ الصَّادِقَةَ كَنْزٌ لَا يُقَدَّرُ بِثَمَنٍ.",
            [
                ("١- الْفَهْمُ : بِمَاذَا شَبَّهَ الْكَاتِبُ الصَّدَاقَةَ الصَّادِقَةَ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ : الْوَفِيُّ (نَعْت) · تَحْتَوِي الْفَقْرَةُ عَلَى فِعْلٍ مِثَالٍ، اِسْتَخْرِجْهُ", "٣ ن", "الْإِجَابَةُ :", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٨ أَسْطُرٍ عَنْ صِفَاتِ الصَّدِيقِ الصَّالِحِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "بِكَنْزٍ لَا يُقَدَّرُ بِثَمَنٍ | الْوَفِيُّ: نعت حقيقي مرفوع؛ يَقِفُ (وَقَفَ: مثال)",
        ),
        (
            "Trimestre 2", "فَرْضُ اللُّغَةِ الْعَرَبِيَّةِ (٢)", "الثَّوْرَةُ التَّحْرِيرِيَّةُ الْكُبْرَى",
            "ضَحَّى الشُّهَدَاءُ الْأَبْرَارُ بِأَرْوَاحِهِمْ لِتَحْيَا الْجَزَائِرُ حُرَّةً مُسْتَقِلَّةً. وَقَدْ خَرَجَ الشَّعْبُ الْجَزَائِرِيُّ يَوْمَ الْخَامِسِ مِنْ جُوِيلِيَةَ ١٩٦٢ مُبْتَهِجًا بِالنَّصْرِ.",
            [
                ("١- الْفَهْمُ : لِمَاذَا ضَحَّى الشُّهَدَاءُ بِأَرْوَاحِهِمْ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ «مُبْتَهِجًا» (حَال) · عَيِّنْ نَوْعَ الْفِعْلِ «ضَحَّى»", "٤ ن", "الْإِعْرَابُ : ________________________________________", "10mm"),
                ("٣- الْإِمْلَاءُ : عَلِّلْ كِتَابَةَ الْهَمْزَةِ فِي «الشُّهَدَاءُ» وَ«الشَّيْءُ»", "٣ ن", "التَّعْلِيلُ :", "8mm"),
            ],
            "لِتَحْيَا الْجَزَائِرُ حُرَّةً مُسْتَقِلَّةً | مُبْتَهِجًا: حال منصوبة؛ ضَحَّى: فعل ناقص | متطرفة بعد مد/ساكن",
        ),
        (
            "Trimestre 2", "اِخْتِبَارُ الْفَصْلِ الثَّانِي", "أَخْطَارُ التَّلَوُّثِ الْبِيئِيِّ",
            "تُعَانِي الْمُدُنُ الْكُبْرَى مِنْ دُخَانِ الْمَصَانِعِ وَالسَّيَّارَاتِ، مِمَّا يُهَدِّدُ صِحَّةَ الْإِنْسَانِ وَالْكَائِنَاتِ الْحَيَّةِ. فَلْنَتَعَاوَنْ جَمِيعًا لِغَرْسِ الْأَشْجَارِ.",
            [
                ("١- الْفَهْمُ : مَا أَسْبَابُ التَّلَوُّثِ فِي الْمُدُنِ الْكُبْرَى؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : اِسْتَخْرِجْ جَمْعَ مُؤَنَّثٍ سَالِمًا (____) وَفِعْلًا مُضَارِعًا مَجْزُومًا (____)", "٣ ن", "أَعْرِبْ : «السَّيَّارَاتِ» / «صِحَّةَ»", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٨ أَسْطُرٍ تَدْعُو فِيهَا إِلَى حِمَايَةِ الْبِيئَةِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "دُخَانُ الْمَصَانِعِ وَالسَّيَّارَاتِ | السَّيَّارَاتِ / الْكَائِنَاتِ؛ لْنَتَعَاوَنْ | صِحَّةَ: مفعول به منصوب",
        ),
        (
            "Trimestre 3", "نَمُوذَجُ تَقْيِيمِ الْمُكْتَسَبَاتِ (١)", "الطَّاقَاتُ الْمُتَجَدِّدَةُ",
            "تَتَّجِهُ دُوَلُ الْعَالَمِ الْيَوْمَ نَحْوَ الطَّاقَةِ الشَّمْسِيَّةِ وَطَاقَةِ الرِّيَاحِ، لِأَنَّهَا طَاقَاتٌ نَظِيفَةٌ لَا تَنْفَدُ وَلَا تُلَوِّثُ الْغِلَافَ الْجَوِّيَّ.",
            [
                ("١- الْفَهْمُ : لِمَاذَا تَتَّجِهُ الدُّوَلُ نَحْوَ الطَّاقَاتِ الْمُتَجَدِّدَةِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ مَا تَحْتَهُ خَطٌّ : «تَتَّجِهُ <u>دُوَلُ</u> الْعَالَمِ» · «طَاقَاتٌ <u>نَظِيفَةٌ</u>»", "٤ ن", "الْإِعْرَابُ : ________________________________________", "10mm"),
                ("٣- التَّحْوِيلُ : حَوِّلْ إِلَى الْمُثَنَّى : «هَذَا الْمُهَنْدِسُ يَبْتَكِرُ» ← ________________________", "٣ ن", "التَّحْوِيلُ :", "8mm"),
            ],
            "لِأَنَّهَا نَظِيفَةٌ وَلَا تَنْفَدُ | دُوَلُ: فاعل مرفوع؛ نَظِيفَةٌ: نعت مرفوع | هَذَانِ الْمُهَنْدِسَانِ يَبْتَكِرَانِ",
        ),
        (
            "Trimestre 3", "نَمُوذَجُ تَقْيِيمِ الْمُكْتَسَبَاتِ (٢)", "اِسْتِعْدَادًا لِلْمُتَوَسِّطِ",
            "هَا قَدْ أَشْرَفَتِ السَّنَةُ الدِّرَاسِيَّةُ عَلَى نِهَايَتِهَا، وَأَصْبَحَ تَلَامِيذُ الْخَامِسَةِ مُسْتَعِدِّينَ لِلِانْتِقَالِ إِلَى الْمَرْحَلَةِ الْمُتَوَسِّطَةِ بِعَزِيمَةٍ قَوِيَّةٍ وَطُمُوحٍ كَبِيرٍ.",
            [
                ("١- الْفَهْمُ : بِمَاذَا يَنْتَقِلُ تَلَامِيذُ الْخَامِسَةِ إِلَى الْمُتَوَسِّطِ؟", "٣ ن", "الْجَوَابُ : ________________________________________", "10mm"),
                ("٢- الْبِنَاءُ اللُّغَوِيُّ : أَعْرِبْ : أَصْبَحَ تَلَامِيذُ الْخَامِسَةِ <u>مُسْتَعِدِّينَ</u>", "٣ ن", "الْإِعْرَابُ : ________________________________________", "10mm"),
                ("٣- الْوَضْعِيَّةُ الْإِدْمَاجِيَّةُ : اُكْتُبْ ٨ إِلَى ١٠ أَسْطُرٍ عَنْ مَشَاعِرِكَ وَأَهْدَافِكَ عِنْدَ دُخُولِ الْمُتَوَسِّطِ", "٤ ن", "التَّعْبِيرُ :", "16mm"),
            ],
            "بِعَزِيمَةٍ قَوِيَّةٍ وَطُمُوحٍ كَبِيرٍ | مُسْتَعِدِّينَ: خبر أصبح منصوب بالياء لأنه جمع مذكر سالم",
        ),
    ],
}

ANGLAIS_BANK: dict[str, list[tuple[str, str, str, list[tuple[str, str, str]], str]]] = {
    "2AP": [
        ("Trimestre 1", "English Test 1 (Let's Go 2)", "Hello! My name is Yasmine. I am seven years old. I have a pink schoolbag and two blue pencils.", [("1. Answer: How old is Yasmine?", "3 pts", "Answer: ________________________", "10mm"), ("2. Match/Write: 7 = ______ · 10 = ______", "3 pts", "Words: ________ , ________", "10mm")], "7 years old | seven, ten"),
        ("Trimestre 2", "English Test 2 (Let's Go 2)", "Look at my family: This is my father, my mother, and my little brother Amine. We love our home.", [("1. Answer: Who is Amine?", "3 pts", "Answer: ________________________", "10mm"), ("2. Circle the colors: red · book · green · pen · yellow", "3 pts", "Colors: ________________________", "10mm")], "Her little brother | red, green, yellow"),
        ("Trimestre 3", "English Final Test (Let's Go 2)", "It is sunny today! Yasmine plays in the garden with her white cat. She likes apples and oranges.", [("1. Answer: What is the weather like?", "3 pts", "Answer: ________________________", "10mm"), ("2. Write 2 fruits you like in English:", "3 pts", "I like ________________________", "12mm")], "It is sunny | apples, oranges, bananas..."),
    ],
    "3AP": [
        ("Trimestre 1", "English Exam · Term 1 (3AP)", "Hello! My name is Karim. I am eight years old. I live in Algiers. I am in Primary 3. My favourite subject is Maths.", [("1. True/False: Karim is 9 years old. (___) / He lives in Algiers. (___)", "3 pts", "Answers: ________", "10mm"), ("2. Complete with (am / is / are): I ____ 8. She ____ my sister.", "3 pts", "Answers: ________", "10mm")], "False ; True | am ; is"),
        ("Trimestre 2", "English Exam · Term 2 (3AP)", "On Friday, Yasmine visits her grandparents in the countryside. She sees sheep, cows, and olive trees.", [("1. Answer: When does Yasmine visit her grandparents?", "3 pts", "Answer: ________________________", "10mm"), ("2. Plural: one cat → two ____ · one tree → three ____", "3 pts", "Answers: ________", "10mm")], "On Friday | cats ; trees"),
        ("Trimestre 3", "English Exam · Term 3 (3AP)", "My school has twelve classrooms, a library, and a big yard. Every morning, we greet our teacher politely.", [("1. Answer: What does the school have?", "3 pts", "Answer: ________________________", "10mm"), ("2. Write 3 sentences introducing yourself:", "4 pts", "Writing:", "16mm")], "12 classrooms, a library, a big yard"),
    ],
    "4AP": [
        ("Trimestre 1", "English Exam · Term 1 (4AP)", "Hi! I'm Lina. I wake up at 7:00 a.m., brush my teeth, and have breakfast. Then I walk to school with my friend.", [("1. Answer: What time does Lina wake up?", "3 pts", "Answer: ________________________", "10mm"), ("2. Complete with (in / on / at): ___ 7 o'clock · ___ Monday · ___ Algeria", "3 pts", "Answers: ________", "10mm")], "At 7:00 a.m. | at ; on ; in"),
        ("Trimestre 2", "English Exam · Term 2 (4AP)", "Algeria is a large country in North Africa. Its capital is Algiers. The Sahara desert is in the south.", [("1. Answer: Where is the Sahara desert located?", "3 pts", "Answer: ________________________", "10mm"), ("2. Comparative: Algiers is (big) ______ than Tipaza.", "3 pts", "Answer: ________", "10mm")], "In the south of Algeria | bigger"),
        ("Trimestre 3", "English Exam · Term 3 (4AP)", "Last weekend, my family went to the mountains. We saw green cedar trees and took lovely photos.", [("1. Answer: Where did the family go last weekend?", "3 pts", "Answer: ________________________", "10mm"), ("2. Write 4 lines about your favourite hobby:", "4 pts", "Writing:", "16mm")], "To the mountains"),
    ],
    "5AP": [
        ("Trimestre 1", "English Exam · Term 1 (5AP)", "Hello! I am Yasmine, a 5th-grade pupil. My favourite hobbies are reading science books and playing chess.", [("1. Answer: What are Yasmine's favourite hobbies?", "3 pts", "Answer: ________________________", "10mm"), ("2. Put in the Present Continuous: She (read) ______ a book now.", "3 pts", "Answer: ________", "10mm")], "Reading science books and playing chess | is reading"),
        ("Trimestre 2", "English Exam · Term 2 (5AP)", "We must protect our planet! We can plant trees, save water, and recycle paper and plastic bottles.", [("1. Answer: Give two ways to protect the planet:", "3 pts", "Answer: ________________________", "10mm"), ("2. Complete with (must / mustn't): We ____ waste water. We ____ keep our school clean.", "3 pts", "Answers: ________", "10mm")], "Plant trees, save water, recycle | mustn't ; must"),
        ("Trimestre 3", "English Exam · Term 3 (5AP · CEM Prep)", "Next September, I will go to middle school (CEM). I will study new subjects like Physics and History. I am very excited!", [("1. Answer: When will the pupil go to middle school?", "3 pts", "Answer: ________________________", "10mm"), ("2. Write 5 lines about your dream job in the future:", "4 pts", "Writing:", "16mm")], "Next September"),
    ],
}


def build_arabe_anglais_devoirs(level: str, start_pg: int) -> tuple[list[str], list[tuple[str, str]], int]:
    """Génère les 6 pages de Devoirs & Compositions d'Arabe (RTL) + 3 pages d'Anglais (T1, T2, T3)."""
    pages: list[str] = []
    answers: list[tuple[str, str]] = []
    pg = start_pg

    for trim, title, texte_titre, texte_body, exs, ans in ARABE_BANK[level]:
        blocks = "".join(_ar_ex_block(t, pts, c, h) for t, pts, c, h in exs)
        body = f"""
        <div class="sheet-title-row" dir="rtl">
          <h2 class="sheet-title ar">{html.escape(title)} ({level})</h2>
          <span class="sheet-title-ar">{html.escape(trim)}</span>
        </div>
        <div class="tip-box" dir="rtl" style="text-align:right; margin-bottom:3mm;">
          <strong style="font-size:11pt;">السَّنَدُ : {html.escape(texte_titre)}</strong><br/>
          <span style="color:#000000; font-size:11pt; line-height:2.15;">{html.escape(texte_body)}</span>
        </div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{blocks}</div>
        """
        page_html = f"""
        <section class="page tome3">
          <div class="page-header"><span class="page-kicker">DEVOIRS ARABE · {level}</span><span class="page-trimestre-pill">{html.escape(trim)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body}</div>
          <div class="page-footer"><span>La Collection de Yasmine · {level} · Tome 3</span><span class="page-num">{pg}</span></div>
        </section>
        """
        pages.append(page_html)
        answers.append((f"{title} ({level})", ans))
        pg += 1

    for trim, title, texte_body, exs, ans in ANGLAIS_BANK[level]:
        blocks = "".join(_ex_block(t, pts, c, h) for t, pts, c, h in exs)
        body = f"""
        <div class="sheet-title-row">
          <h2 class="sheet-title">{html.escape(title)} ({level})</h2>
          <span class="sheet-title-ar">{html.escape(trim)}</span>
        </div>
        <div class="tip-box" style="margin-bottom:3.5mm;">
          <strong>Reading Text:</strong><br/>
          <span style="color:#000000; font-size:10.5pt; line-height:1.7;">{html.escape(texte_body)}</span>
        </div>
        <div style="display:flex; flex-direction:column; flex:1; justify-content:space-between;">{blocks}</div>
        """
        page_html = f"""
        <section class="page tome3">
          <div class="page-header"><span class="page-kicker">ENGLISH COMPOSITIONS · {level}</span><span class="page-trimestre-pill">{html.escape(trim)}</span></div>
          <div class="page-content" style="flex:1; display:flex; flex-direction:column;">{body}</div>
          <div class="page-footer"><span>La Collection de Yasmine · {level} · Tome 3</span><span class="page-num">{pg}</span></div>
        </section>
        """
        pages.append(page_html)
        answers.append((f"{title} ({level})", ans))
        pg += 1

    return pages, answers, pg
