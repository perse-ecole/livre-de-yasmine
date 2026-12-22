"""Générateur complet du Tome 2 (3AP) : Mes Grandes Aventures & Français (Niveau CE2) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402


def make_page(kicker: str, pill: str, body_html: str, page_num: int) -> str:
    return f"""
    <section class="page tome2">
      <div class="page-header">
        <span class="page-kicker">{html.escape(kicker)}</span>
        <span class="page-trimestre-pill">{html.escape(pill)}</span>
      </div>
      <div class="page-content" style="flex:1; display:flex; flex-direction:column;">
        {body_html}
      </div>
      <div class="page-footer">
        <span>La Collection de Yasmine · 3AP · Tome 2</span>
        <span class="page-num">{page_num}</span>
      </div>
    </section>
    """


STORIES_3AP = [
    (
        "Vingt mille lieues sous les mers", "عِشْرُونَ أَلْفَ فَرْسَخٍ تَحْتَ الْبِحَارِ",
        "Le professeur Aronnax, son ami Conseil et Ned Land embarquent à bord du Nautilus, un incroyable sous-marin électrique commandé par le capitaine Nemo.",
        [
            ("Chapitre 1 — Le mystère de l'océan", "Depuis plusieurs mois, les marins du monde entier parlent d'une créature géante qui sillonne les océans à toute vitesse. Le professeur Aronnax, grand savant de la mer, est invité à bord d'une frégate pour résoudre cette énigme.\nUne nuit, une lumière bleue éclaire les vagues. En s'approchant, Aronnax, Conseil et le harponneur Ned Land tombent à l'eau... et découvrent avec stupeur que le monstre est en réalité un gigantesque sous-marin en acier !"),
            ("Chapitre 2 — À bord du Nautilus", "Le mystérieux capitaine Nemo les accueille dans un grand salon vitré donnant directement sur les profondeurs marines ! Aronnax découvre une bibliothèque de douze mille livres et un musée rempli de coquillages rares.\n« Tout ici fonctionne à l'électricité, explique le capitaine Nemo. L'océan nous offre sa lumière, sa chaleur et ses trésors sans jamais polluer la nature. »"),
            ("Chapitre 3 — Les forêts de corail", "Munis de scaphandres autonomes, Aronnax et Nemo marchent sur le sable du fond marin. Autour d'eux nagent des poissons multicolores, des raies majestueuses et des forêts de coraux roses et dorés.\nPlus loin, ils explorent des ruines englouties sous les flots et admirent la beauté silencieuse de la création."),
            ("Chapitre 4 — Le pôle Sud", "Le Nautilus met le cap vers les glaces éternelles de l'Antarctique. Coincés un moment sous une immense banquise, les marins unissent leurs forces pour briser la glace et retrouver l'air libre sous un ciel étoilé."),
            ("Chapitre 5 — Le retour sur la côte", "Après ce long voyage extraordinaire, Aronnax, Conseil et Ned Land retrouvent la terre ferme. Le professeur écrit aussitôt un grand livre pour partager avec les enfants les merveilles cachées des océans."),
        ],
        "La science et le respect de la nature ouvrent les portes de mondes extraordinaires.",
        [("Sous-marin", "غَوَّاصَةٌ", "Submarine"), ("Océan", "مُحِيطٌ", "Ocean"), ("Corail", "مَرْجَانٌ", "Coral"), ("Électricité", "كَهْرَبَاءُ", "Electricity"), ("Savant", "عَالِمٌ", "Scientist"), ("Profondeur", "عُمْقٌ", "Depth")],
        [("Comment s'appelle le sous-marin du capitaine Nemo ?", "Le Nautilus."), ("Quelle énergie fait fonctionner le Nautilus ?", "L'électricité."), ("Que découvre Aronnax dans le grand salon vitré ?", "Les profondeurs de l'océan et une grande bibliothèque.")],
    ),
    (
        "Heidi dans les montagnes", "هَايْدِي فِي الْجِبَالِ",
        "La petite Heidi part vivre chez son grand-père dans un chalet fleuri au sommet des Alpes et apporte la joie autour d'elle.",
        [
            ("Chapitre 1 — Le chalet du grand-père", "Par une belle matinée d'été, la petite Heidi grimpe le sentier verdoyant qui mène au chalet en bois de son grand-père, tout en haut de la montagne. L'air y sent bon le sapin et les fleurs sauvages.\nLe grand-père, qui vit seul depuis longtemps, s'attendrit aussitôt devant le sourire franc et joyeux de sa petite-fille. Il lui prépare un lit douillet rempli de foin parfumé près de la lucarne."),
            ("Chapitre 2 — Les chèvres et les pâturages", "Chaque matin, Heidi accompagne le jeune berger Pierre dans les alpages ensoleillés. Elle apprend à reconnaître les fleurs bleues, écoute le sifflement du vent dans les mélèzes et prend soin des petites chèvres avec une grande douceur."),
            ("Chapitre 3 — L'amitié avec Clara", "Plus tard, Heidi est invitée en ville pour tenir compagnie à Clara, une jeune fille qui ne peut pas marcher. Bien que la montagne lui manque, Heidi devient une amie fidèle pour Clara et lui apprend à lire avec patience."),
            ("Chapitre 4 — L'air pur des sommets", "De retour au chalet, Heidi invite Clara à venir passer l'été à la montagne. Grâce à l'air pur, au lait frais, au soleil et aux encouragements constants de Heidi et du grand-père, Clara reprend des forces chaque jour."),
            ("Chapitre 5 — Les premiers pas", "Un matin, entourée de fleurs et portée par l'amitié de Heidi, Clara réussit à se lever et à faire ses premiers pas sur l'herbe ! Tout le monde pleure de joie devant ce beau miracle d'entraide et d'espérance."),
        ],
        "La bonté, l'amitié sincère et le contact avec la nature guérissent les cœurs.",
        [("Montagne", "جَبَلٌ", "Mountain"), ("Chalet", "كُوخٌ جَبَلِيٌّ", "Chalet"), ("Berger", "رَاعٍ", "Shepherd"), ("Fleur", "زَهْرَةٌ", "Flower"), ("Espoir", "أَمَلٌ", "Hope"), ("Amitié", "صَدَاقَةٌ", "Friendship")],
        [("Où vit le grand-père de Heidi ?", "Dans un chalet en haut de la montagne."), ("Qui est Pierre ?", "Le jeune berger des chèvres."), ("Comment Heidi aide-t-elle Clara ?", "Par son amitié, la lecture et l'air pur de la montagne.")],
    ),
    (
        "Le Magicien d'Oz", "سَاحِرُ أُوز",
        "Emportée par un tourbillon vers un pays merveilleux, Dorothée se lie d'amitié avec l'Épouvantail, le Bûcheron et le Lion pour retrouver sa maison.",
        [
            ("Chapitre 1 — La route de briques jaunes", "Après un grand coup de vent, la petite Dorothée se réveille dans un pays coloré rempli de vergers et de fleurs. Pour rentrer chez elle auprès de sa famille, on lui conseille de suivre la route de briques jaunes jusqu'à la Cité d'Émeraude."),
            ("Chapitre 2 — L'Épouvantail qui voulait réfléchir", "En chemin, elle rencontre un Épouvantail gentil qui rêve d'avoir plus d'intelligence. « Viens avec moi ! » lui dit Dorothée. Tous deux deviennent vite amis."),
            ("Chapitre 3 — Le Bûcheron et le Lion", "Plus loin, ils aident un Bûcheron en fer blanc qui souhaite avoir un cœur plein d'amour, puis un Lion timide qui rêve d'être courageux. Les quatre compagnons avancent ensemble sur la route jaune."),
            ("Chapitre 4 — La Cité d'Émeraude", "Arrivés dans la belle Cité d'Émeraude, ils découvrent que chacun d'eux possédait déjà ce qu'il cherchait : l'Épouvantail avait de bonnes idées, le Bûcheron était déjà plein de tendresse et le Lion avait protégé ses amis avec courage !"),
            ("Chapitre 5 — Rien n'est plus doux que la maison", "Dorothée retrouve enfin sa maison et sa famille. Elle n'oubliera jamais que l'amitié, l'intelligence et le courage sont déjà en nous quand nous aidons les autres."),
        ],
        "L'entraide révèle nos plus belles qualités : intelligence, cœur et courage.",
        [("Chemin", "طَرِيقٌ", "Road"), ("Courage", "شَجَاعَةٌ", "Courage"), ("Cœur", "قَلْبٌ", "Heart"), ("Cité", "مَدِينَةٌ", "City"), ("Émeraude", "زُمُرُّدٌ", "Emerald"), ("Maison", "بَيْتٌ", "Home")],
        [("Quelle route suit Dorothée ?", "La route de briques jaunes."), ("Qui sont ses trois compagnons ?", "L'Épouvantail, le Bûcheron en fer blanc et le Lion."), ("Que comprennent-ils à la fin ?", "Qu'ils possédaient déjà ces qualités en eux.")],
    ),
    (
        "Le Chat Botté", "الْقِطُّ ذُو الْحِذَاءِ",
        "Un chat malin muni de belles bottes aide son jeune maître modeste grâce à son intelligence et sa politesse.",
        [
            ("Chapitre 1 — Un drôle d'héritage", "Un jeune meunier très gentil ne reçoit qu'un chat pour tout héritage. « Ne soyez pas triste, maître ! » dit le chat. « Donnez-moi juste un sac et une paire de bottes solides, et vous verrez ! »"),
            ("Chapitre 2 — L'intelligence au service du bien", "Le Chat Botté est si poli et si rusé qu'il offre au roi de beaux paniers de légumes et de fruits de la part de son maître, en disant qu'il s'agit d'un jeune seigneur généreux."),
            ("Chapitre 3 — L'amitié du roi", "Le roi, touché par tant de prévenance, invite le jeune meunier à monter dans son carrosse royal pour visiter les campagnes dorées et les champs de blé."),
            ("Chapitre 4 — Le vieux château", "En chemin, le Chat Botté réussit par son astuce à libérer un vieux château d'un géant vaniteux qui effrayait tout le village, et y accueille le roi avec un grand banquet de fruits et de gâteaux."),
            ("Chapitre 5 — La gentillesse récompensée", "Le jeune homme devient un dirigeant juste et aimé des villageois, et le Chat Botté continue de veiller sur le château avec humour et fidélité."),
        ],
        "L'intelligence, la politesse et la fidélité ouvrent bien des portes.",
        [("Bottes", "حِذَاءٌ طَوِيلٌ", "Boots"), ("Meunier", "طَحَّانٌ", "Miller"), ("Blé", "قَمْحٌ", "Wheat"), ("Ruse", "ذَكَاءٌ", "Cleverness"), ("Roi", "مَلِكٌ", "King"), ("Village", "قَرْيَةٌ", "Village")],
        [("Que demande le chat à son maître ?", "Un sac et une paire de bottes."), ("Comment le chat aide-t-il son maître ?", "Par son intelligence, sa politesse et son dévouement."), ("Quelle morale retenir ?", "L'esprit vif et la politesse valent plus que la richesse.")],
    ),
    (
        "Alice au pays des merveilles", "أَلِيسُ فِي بِلَادِ الْعَجَائِبِ",
        "En suivant un lapin blanc pressé qui regarde sa montre, Alice découvre un jardin extraordinaire rempli d'énigmes.",
        [
            ("Chapitre 1 — Le lapin à la montre", "Assise sous un grand arbre, Alice lit tranquillement quand passe un lapin blanc portant un gilet et regardant sa montre : « Oh là là, je vais être en retard ! » Curieuse, Alice le suit dans un terrier profond."),
            ("Chapitre 2 — Le jardin fleuri", "Elle arrive devant une petite porte donnant sur un jardin magnifique aux roses blanches et rouges. Tout y semble étonnant : les fleurs parlent doucement et les chats sourient dans les branches !"),
            ("Chapitre 3 — Le goûter du Chapelier", "Alice est invitée à une grande table sous les arbres où l'on sert du thé parfumé et des gâteaux. On lui pose des devinettes amusantes qui font réfléchir."),
            ("Chapitre 4 — La partie de croquet", "Dans le parc royal, Alice garde son calme et sa politesse malgré l'agitation de la Reine qui veut tout commander trop vite."),
            ("Chapitre 5 — Le réveil sous l'arbre", "Tout à coup, Alice rouvre les yeux sous son grand arbre : tout cela était un rêve merveilleux plein d'imagination ! Elle rentre raconter ses aventures à sa sœur."),
        ],
        "L'imagination et la curiosité rendent la lecture passionnante.",
        [("Lapin", "أَرْنَبٌ", "Rabbit"), ("Montre", "سَاعَةٌ", "Watch"), ("Rêve", "حُلْمٌ", "Dream"), ("Thé", "شَايٌ", "Tea"), ("Devinette", "لُغْزٌ", "Riddle"), ("Jardin", "حَدِيقَةٌ", "Garden")],
        [("Qui suit Alice au début de l'histoire ?", "Un lapin blanc avec une montre."), ("Où est-elle invitée à prendre le thé ?", "À la table du Chapelier."), ("Comment se termine l'aventure ?", "Alice se réveille sous l'arbre : c'était un rêve.")],
    ),
    (
        "Les Musiciens de Brême", "مُوسِيقِيُّو بْرِيمَن",
        "Un âne, un chien, un chat et un coq unis par l'amitié montrent que l'entraide donne une force invincible.",
        [
            ("Chapitre 1 — La rencontre sur la route", "Un vieil âne fatigué décide de partir vers la ville de Brême pour jouer de la musique. En chemin, il rencontre un chien, puis un chat, puis un coq, tous désireux de trouver un nouveau départ."),
            ("Chapitre 2 — Une troupe unie", "Au lieu de rester chacun dans son coin, les quatre animaux deviennent amis et marchent ensemble dans la forêt en partageant leurs forces."),
            ("Chapitre 3 — La maison dans les bois", "À la tombée de la nuit, ils aperçoivent une maison éclairée occupée par des bandits qui se partagent des trésors volés."),
            ("Chapitre 4 — Le grand concert", "L'âne se place devant la fenêtre, le chien monte sur son dos, le chat sur le chien et le coq tout en haut ! Tous ensemble, ils poussent un cri si fort que les voleurs s'enfuient aussitôt !"),
            ("Chapitre 5 — Une maison chaleureuse", "Les quatre amis s'installent paisiblement dans la maison, rendent les objets volés aux villageois et vivent heureux dans la solidarité."),
        ],
        "L'union et la solidarité font la force.",
        [("Âne", "حِمَارٌ", "Donkey"), ("Coq", "دِيكٌ", "Rooster"), ("Musique", "مُوسِيقَى", "Music"), ("Forêt", "غَابَةٌ", "Forest"), ("Union", "اتِّحَادٌ", "Unity"), ("Amitié", "صَدَاقَةٌ", "Friendship")],
        [("Quels sont les quatre animaux de l'histoire ?", "L'âne, le chien, le chat et le coq."), ("Vers quelle ville voulaient-ils aller ?", "Brême."), ("Comment chassent-ils les bandits ?", "En montant les uns sur les autres et en criant ensemble.")],
    ),
    (
        "Tarzan, l'enfant de la jungle", "طَرْزَانُ فَتَى الْغَابَةِ",
        "Recueilli tout petit dans une forêt tropicale, Tarzan grandit au milieu des animaux et apprend le respect de la nature, l'agilité et le courage.",
        [
            ("Chapitre 1 — Une cabane au cœur de la forêt", "Au bord d'une grande forêt tropicale où chantent les oiseaux multicolores, une famille construit une cabane en bois perchée près des grands arbres. Après une tempête en mer, le petit garçon reste seul dans cette nature immense mais accueillante.\nDes animaux doux et protecteurs veillent sur lui comme sur leur propre petit. L'enfant apprend vite à écouter le bruissement des feuilles, à reconnaître les fruits comestibles et à grimper avec agilité."),
            ("Chapitre 2 — L'école des arbres et des lianes", "En grandissant, le jeune garçon surnommé Tarzan court aussi vite que le vent et se balance de branche en branche grâce aux lianes solides. Il connaît chaque sentier, chaque cascade et chaque clairière.\nIl parle aux éléphants sages, aide les oiseaux blessés et ne fait jamais de mal aux créatures de la forêt."),
            ("Chapitre 3 — L'arrivée des explorateurs", "Un jour, des voyageurs curieux débarquent sur la plage pour étudier les plantes rares de la forêt. Parmi eux se trouve Jane, une jeune scientifique passionnée qui dessine les fleurs et les papillons dans son carnet.\nCaché derrière les grandes fougères, Tarzan observe ces nouveaux venus avec étonnement."),
            ("Chapitre 4 — Le sauvetage près de la rivière", "Alors qu'un orage éclate soudain, Jane et son père s'égarent près d'une rivière agitée. Sans hésiter, Tarzan bondit des branches, les guide par un chemin sûr jusqu'à la colline et les met à l'abri."),
            ("Chapitre 5 — L'amitié et les livres", "Pour le remercier, Jane apprend à Tarzan à lire les beaux livres qu'elle a apportés. Tarzan découvre ainsi les mots, l'écriture et les histoires du monde entier, tout en restant le gardien fidèle de sa forêt."),
        ],
        "La force physique n'est vraiment grande que lorsqu'elle s'unit à la bonté, au respect de la nature et au savoir.",
        [("Jungle", "غَابَةٌ اسْتِوَائِيَّةٌ", "Jungle"), ("Liane", "نَبَاتٌ مُتَسَلِّقٌ", "Vine"), ("Agilité", "خِفَّةٌ", "Agility"), ("Explorateur", "مُسْتَكْشِفٌ", "Explorer"), ("Nature", "طَبِيعَةٌ", "Nature"), ("Protéger", "يَحْمِي", "Protect")],
        [("Où grandit Tarzan ?", "Dans une grande forêt tropicale au milieu des animaux."), ("Qui lui apprend à lire ?", "Jane, la jeune scientifique."), ("Quelle qualité montre Tarzan pendant l'orage ?", "Le courage et l'entraide.")],
    ),
    (
        "Hercule et les exploits du courage", "هِرَقْلُ وَبُطُولَاتُ الشَّجَاعَةِ",
        "Dans la Grèce antique, le jeune Hercule accomplit des épreuves difficiles non seulement par sa force, mais surtout par son intelligence et sa persévérance.",
        [
            ("Chapitre 1 — La force maîtrisée", "Dans les récits de la Grèce antique, Hercule est célèbre pour sa force extraordinaire. Mais son sage maître lui rappelle chaque jour : « Une grande force sans maîtrise et sans bonté ne sert à rien. Le vrai héros protège les plus faibles. »"),
            ("Chapitre 2 — L'énigme du lion de Némée", "Lors de sa première épreuve, Hercule doit calmer un lion géant qui effraie tout un village. Au lieu d'utiliser des armes inutiles, Hercule observe calmement le terrain, bloque l'issue d'une grotte et réussit à maîtriser l'animal pour ramener la paix."),
            ("Chapitre 3 — Détourner la rivière (les écuries d'Augias)", "Un autre jour, on lui demande de nettoyer d'immenses écuries en une seule journée — une tâche impossible à la main ! Hercule réfléchit : il creuse un canal pour détourner deux rivières voisines. L'eau claire traverse les écuries et les nettoie en quelques heures !"),
            ("Chapitre 4 — Le jardin des pommes d'or", "Pour sa dernière grande mission, Hercule voyage jusqu'aux montagnes lointaines pour rapporter trois pommes d'or. Grâce à sa politesse, sa patience et son respect envers les gardiens rencontrés en chemin, il accomplit sa mission sans violence."),
            ("Chapitre 5 — La leçon du vrai héros", "De retour chez lui, Hercule est applaudi par tous. Il a compris que l'intelligence, la patience et le calme résolvent des problèmes que la force seule ne peut jamais vaincre."),
        ],
        "L'intelligence et la patience sont toujours plus puissantes que la force brute.",
        [("Courage", "شَجَاعَةٌ", "Courage"), ("Rivière", "نَهْرٌ", "River"), ("Sagesse", "حِكْمَةٌ", "Wisdom"), ("Épreuve", "امْتِحَانٌ", "Trial"), ("Paix", "سَلَامٌ", "Peace"), ("Patience", "صَبْرٌ", "Patience")],
        [("Comment Hercule nettoie-t-il les immenses écuries ?", "En détournant l'eau de deux rivières."), ("Quelle est sa dernière mission ?", "Rapporter trois pommes d'or."), ("Que nous apprend l'histoire d'Hercule ?", "Que l'intelligence et la patience valent mieux que la force brute.")],
    ),
]


STORY_IMGS_3AP = {
    "Vingt mille lieues sous les mers": "story_nautilus.jpg",
    "Heidi dans les montagnes": "story_heidi.jpg",
    "Le Magicien d'Oz": "story_oz.jpg",
    "Les Musiciens de Brême": "story_breme.jpg",
}


def build_story_pages(st: tuple, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    title, ar, summary, chapters, moral, lex, qs = st
    img_fn = STORY_IMGS_3AP.get(title)
    img_html = ""
    if img_fn and (ROOT / "assets" / "illustrations_3AP" / "tome2" / img_fn).exists():
        img_html = f'<div class="story-banner" style="padding:2.5mm; margin-bottom:2.5mm;"><div class="story-banner-img" style="width:36mm; height:48mm;"><img src="../assets/illustrations_3AP/tome2/{img_fn}" alt="{html.escape(title)}" /></div><div class="story-meta"><p style="margin:0; font-size:9.6pt;"><b>Présentation :</b> {html.escape(summary)}</p></div></div>'
    else:
        img_html = f'<div class="tip-box"><b>Présentation :</b> {html.escape(summary)}</div>'
    ch1_2 = "".join(
        f'<div class="chapter-card" style="padding:2.6mm 3.8mm; margin-bottom:2.4mm;"><div class="chapter-title">{html.escape(ct)}</div>'
        + "".join(f'<p class="chapter-text" style="font-size:9.4pt; line-height:1.38; margin-bottom:1.2mm;">{html.escape(p)}</p>' for p in txt.split("\n"))
        + "</div>"
        for ct, txt in chapters[:2]
    )
    p1_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
    {img_html}
    {ch1_2}
    """
    p1 = make_page("BIBLIOTHÈQUE · MES GRANDES AVENTURES (3AP)", "Lecture CE2 (1/3)", p1_body, start_pg)

    ch3_5 = "".join(
        f'<div class="chapter-card" style="padding:2.8mm 4mm; margin-bottom:2.8mm;"><div class="chapter-title">{html.escape(ct)}</div>'
        + "".join(f'<p class="chapter-text" style="font-size:9.6pt; line-height:1.4; margin-bottom:1.4mm;">{html.escape(p)}</p>' for p in txt.split("\n"))
        + "</div>"
        for ct, txt in chapters[2:]
    )
    p2_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} — Suite et fin</h2><span class="sheet-title-ar ar">{ar}</span></div>
    {ch3_5}
    """
    p2 = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE", "Lecture CE2 (2/3)", p2_body, start_pg + 1)

    lex_html = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" style="color:var(--tome-primary);">{ar_w}</span> · <i>{html.escape(en)}</i></div>'
        for fr, ar_w, en in lex
    )
    qs_html = "".join(
        f'<div style="margin-bottom:2.5mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>'
        for i, (q, _) in enumerate(qs, 1)
    )
    p3_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} — Lexique & Compréhension</h2><span class="sheet-title-ar ar">{ar}</span></div>
    <div class="tip-box"><b>Morale :</b> {html.escape(moral)}</div>
    <div class="lexicon-box"><div class="lexicon-title">Mini-lexique trilingue (Français · العربية · English)</div><div class="lexicon-grid">{lex_html}</div></div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">?</span><span class="ex-consigne">Questions de compréhension</span></div>
      <div style="font-size:9.6pt;">{qs_html}</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · LEXIQUE & COMPRÉHENSION", "Lecture CE2 (3/3)", p3_body, start_pg + 2)
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(qs, 1))
    return [p1, p2, p3], (f"{title} (p.{start_pg+2})", ans)


def build_french_ce2(start_pg: int) -> tuple[list[str], list[tuple[str, str]]]:
    """24 fiches Français niveau CE2 (T1, T2, T3)."""
    sheets = [
        ("Trimestre 1", "Les types et formes de phrases", "Forme affirmative / négative (ne... pas, ne... jamais).", [("Mets à la forme négative : Yasmine regarde la télé.", "Yasmine ne regarde pas la télé."), ("Indique le type : Range ta chambre ! / Où habites-tu ?", "impérative / interrogative")]),
        ("Trimestre 1", "Le groupe nominal (GN) et ses expansions", "Déterminant + nom + adjectif : une belle fleur rouge.", [("Souligne le nom noyau : un grand arbre vert · la petite maison bleue", "arbre · maison"), ("Enrichis avec un adjectif : un ___ cartable · une ___ histoire", "joli/grand · belle")]),
        ("Trimestre 1", "Le verbe : infinitif et 3 groupes", "1er groupe (-er sauf aller), 2e groupe (-ir/-issons), 3e groupe.", [("Donne l'infinitif et le groupe : nous finissons · ils chantent · tu prends", "finir (2e) · chanter (1er) · prendre (3e)"), ("Trouve l'intrus : chanter · parler · aller · jouer", "aller (3e groupe)")]),
        ("Trimestre 1", "Le sujet et l'accord du verbe", "Qui est-ce qui... ? Le verbe s'accorde toujours avec son sujet.", [("Accorde : Les élèves (écouter) ___ la leçon. Yasmine et Sami (jouer) ___.", "écoutent · jouent"), ("Souligne le sujet : Dans le jardin chantent les oiseaux.", "les oiseaux")]),
        ("Trimestre 1", "Les homophones : a / à et et / est", "a = avait (verbe avoir) ; est = était (verbe être).", [("Complète avec a ou à : Sami ___ un livre ___ lire.", "a · à"), ("Complète avec et ou est : Yasmine ___ gentille ___ polie.", "est · et")]),
        ("Trimestre 1", "L'ordre alphabétique et le dictionnaire", "Range les mots selon la 1re, 2e, 3e lettre.", [("Range : sable · soleil · salade · sucre", "salade · sable -> sable · salade · soleil · sucre"), ("Que signifie « n.f. » dans un dictionnaire ?", "Nom féminin")]),
        ("Trimestre 1", "Le pluriel des noms en -eau, -au, -eu, -al", "Chapeau -> chapeaux ; cheval -> chevaux.", [("Écris au pluriel : un bateau · un journal · un feu", "des bateaux · des journaux · des feux"), ("Écris au singulier : des animaux · des cadeaux", "un animal · un cadeau")]),
        ("Trimestre 1", "Dictée préparée CE2 (Trimestre 1)", "Relis bien les accords sujet-verbe et les homophones a/à, et/est.", [("Copie puis écris sous dictée : Yasmine a un beau cahier à carreaux et elle est très appliquée.", "dictée"), ("Explique pourquoi on écrit « est » dans « elle est ».", "C'est le verbe être (on peut dire : elle était).")]),
        ("Trimestre 2", "Le présent des verbes du 1er et 2e groupe", "Je finis, tu finis, il finit, nous finissons, vous finissez, ils finissent.", [("Conjugue au présent : nous (choisir) · vous (applaudir) · ils (dessiner)", "choisissons · applaudissez · dessinent"), ("Complète : Les fleurs (grandir) ___ au printemps.", "grandissent")]),
        ("Trimestre 2", "Le présent des verbes du 3e groupe fréquents", "Faire, dire, aller, venir, prendre, pouvoir, vouloir.", [("Conjugue : je (faire) · tu (aller) · nous (prendre) · ils (pouvoir)", "fais · vas · prenons · peuvent"), ("Complète : Vous (dire) ___ toujours la vérité.", "dites")]),
        ("Trimestre 2", "Les homophones : on / ont et son / sont", "ont = avaient ; sont = étaient.", [("Complète (on / ont) : ___ joue dehors. Ils ___ fini leurs devoirs.", "On · ont"), ("Complète (son / sont) : Les enfants ___ avec ___ père.", "sont · son")]),
        ("Trimestre 2", "Les compléments du verbe (COD / COI)", "COD : Qui ? Quoi ? COI : À qui ? De qui ? À quoi ?", [("Souligne le COD : Yasmine lit un roman passionnant.", "un roman passionnant"), ("Indique COD ou COI : Je parle à mon ami. / Il mange une datte.", "à mon ami (COI) / une datte (COD)")]),
        ("Trimestre 2", "Les compléments circonstanciels (Lieu, Temps)", "Où ? (CCL) · Quand ? (CCT).", [("Classe : demain · à Alger · dans la classe · ce matin", "CCT: demain, ce matin | CCL: à Alger, dans la classe"), ("Ajoute un CCL : Les élèves travaillent ___.", "en classe / à l'école")]),
        ("Trimestre 2", "L'imparfait de l'indicatif", "Terminaisons : -ais, -ais, -ait, -ions, -iez, -aient.", [("Conjugue à l'imparfait : autrefois, je (lire) · nous (être) · ils (avoir)", "lisais · étions · avaient"), ("Mets à l'imparfait : Le vent souffle fort.", "Le vent soufflait fort.")]),
        ("Trimestre 2", "Féminin des noms et adjectifs particuliers", "Doux -> douce ; blanc -> blanche ; heureux -> heureuse.", [("Mets au féminin : un chat blanc · un garçon heureux · un vent doux", "une chatte blanche · une fille heureuse · une brise douce"), ("Accorde : des histoires (merveilleux) ___", "merveilleuses")]),
        ("Trimestre 2", "Dictée & Rédaction CE2 (Trimestre 2)", "Utilise l'imparfait pour décrire un souvenir ou un paysage.", [("Écris 3 phrases à l'imparfait sur tes dernières vacances.", "libre"), ("Complète : Quand j'étais petit(e), j'(aimer) ___ ...", "aimais")]),
        ("Trimestre 3", "Le futur simple (1er, 2e et 3e groupes)", "Demain : je finirai, j'irai, je ferai, je pourrai, nous serons.", [("Conjugue au futur : demain, tu (aller) · elle (faire) · nous (réussir)", "iras · fera · réussirons"), ("Mets au futur : Aujourd'hui, nous visitons Constantine.", "Demain, nous visiterons Constantine.")]),
        ("Trimestre 3", "Le passé composé (avec avoir)", "J'ai mangé, tu as fini, il a pris, nous avons lu.", [("Conjugue au passé composé : hier, j'(écrire) · nous (visiter) · ils (voir)", "ai écrit · avons visité · ont vu"), ("Mets au passé composé : Yasmine range son bureau.", "Yasmine a rangé son bureau.")]),
        ("Trimestre 3", "Le passé composé (avec être)", "Aller, venir, partir, arriver, tomber, rester : accord avec le sujet !", [("Accorde le participe passé : Yasmine est (partir) ___. Les filles sont (arriver) ___.", "partie · arrivées"), ("Complète : Sami et Omar sont (aller) ___ au stade.", "allés")]),
        ("Trimestre 3", "Les familles de mots (préfixes / suffixes)", "Terre, terrain, enterrer, terrestre · refaire, défaire.", [("Trouve 3 mots de la famille de « fleur ».", "fleuriste, fleuri, fleurir"), ("Ajoute un préfixe pour dire le contraire : possible · heureux · faire", "impossible · malheureux · défaire")]),
        ("Trimestre 3", "Les lettres muettes et doubles consonnes", "Grand -> grande ; petit -> petite ; pomme, carotte, classe.", [("Trouve la lettre muette grâce au féminin : chan__ · lon__ · froi__", "chant · long · froid"), ("Complète : une ca__otte · une po__e · une cla__e", "carotte · pomme · classe")]),
        ("Trimestre 3", "Les connecteurs du récit", "D'abord, puis, ensuite, soudain, enfin.", [("Complète un récit : ___, il ouvre la porte. ___, un oiseau entre. ___, il repart.", "D'abord · Soudain · Enfin"), ("Écris 2 phrases reliées par « mais » ou « parce que ».", "libre")]),
        ("Trimestre 3", "Compréhension d'un texte documentaire", "Les dattiers du Sahara produisent de délicieuses dattes Deglet Nour grâce au soleil et à l'eau des oasis.", [("De quoi a besoin le palmier dattier pour donner de bons fruits ?", "Du soleil et de l'eau des oasis."), ("Trouve dans la phrase un verbe au présent.", "produisent")]),
        ("Trimestre 3", "Rédaction guidée : raconter une aventure (6–8 lignes)", "Respecte les 3 parties : début (situation), péripétie (problème), fin (solution).", [("Rédige une petite histoire de 6 lignes sur un voyage en Algérie.", "libre"), ("Vérifie : majuscules, points, accords et temps du récit.", "auto-vérification")]),
    ]
    pages = []
    answers = []
    for idx, (trim, title, tip, exs) in enumerate(sheets):
        pg = start_pg + idx
        cards = ""
        ans_p = []
        for i, (q, a) in enumerate(exs, 1):
            cards += f'<div class="ex-card"><div class="ex-head"><span class="ex-num">{i}</span><span class="ex-consigne">{html.escape(q)}</span></div><div class="work-area" style="min-height:24mm;">Réponse :</div></div>'
            ans_p.append(f"Ex.{i}: {a}")
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Français CE2 · {idx+1} — {html.escape(title)}</h2><span class="sheet-title-ar ar">تَدْرِيبَاتُ الْفَرَنْسِيَّةِ</span></div>
        <div class="tip-box"><b>Règle CE2 :</b> {html.escape(tip)}</div>
        {cards}
        """
        pages.append(make_page("ATELIER DE FRANÇAIS · NIVEAU CE2", trim, body, pg))
        answers.append((f"Français CE2 Fiche {idx+1} (p.{pg})", " | ".join(ans_p)))
    return pages, answers


def build_answers_pages(start_pg: int, all_answers: list[tuple[str, str]]) -> list[str]:
    pages = []
    chunk_size = 12
    for i in range(0, len(all_answers), chunk_size):
        pg = start_pg + (i // chunk_size)
        chunk = all_answers[i : i + chunk_size]
        cards = "".join(f'<div class="ans-card"><strong>{html.escape(l)}</strong><br/>{html.escape(v)}</div>' for l, v in chunk)
        body = f"""
        <div class="sheet-title-row"><h2 class="sheet-title">Cahier des Corrigés ({(i//chunk_size)+1})</h2><span class="sheet-title-ar ar">دَفْتَرُ التَّصْحِيحِ</span></div>
        <div class="ans-grid">{cards}</div>
        """
        pages.append(make_page("CORRIGÉS · 3AP TOME 2", "Corrigés", body, pg))
    return pages


def main() -> None:
    pages: list[str] = []
    all_answers: list[tuple[str, str]] = []

    cover = """
    <section class="page cover-page tome2">
      <div class="cover-top-bar">
        <span>LA COLLECTION DE YASMINE</span>
        <span>TOME 2 · 3AP · AVENTURES & FRANÇAIS CE2</span>
      </div>
      <div class="cover-body">
        <div class="cover-collection-ar ar">عَالَمِي الصَّغِيرُ لِلْمَعْرِفَةِ</div>
        <h1 class="cover-title">Le Grand Livre de Yasmine</h1>
        <h2 class="cover-subtitle">Mes Grandes Aventures & Français (CE2)</h2>
        <div class="cover-badges">
          <span class="badge">6 Grands Récits (3 pages chacun)</span>
          <span class="badge">Français : Niveau CE2</span>
          <span class="badge badge-accent">Lexique trilingue & Corrigés</span>
        </div>
        <div class="cover-art-frame" style="display:flex; align-items:center; justify-content:center; flex-direction:column; color:var(--tome-primary); padding:10mm;">
          <div style="font-size:36pt; font-weight:900;">3AP · CE2</div>
          <div style="font-size:14pt; font-weight:800;">Lecture immersive, Grammaire, Conjugaison & Rédaction</div>
        </div>
        <p class="cover-desc">Six grands voyages littéraires en 5 chapitres avec lexique trilingue et compréhension, 24 fiches progressives de français niveau CE2 (T1–T3) et corrigés.</p>
        <div class="owner-box">
          <span>Ce livre appartient à :</span>
          <span class="owner-line"></span>
        </div>
      </div>
      <div class="cover-footer">
        <span>3e Année Primaire (3AP) · Algérie</span>
        <span>Format A4 · Édition Éducative</span>
      </div>
    </section>
    """
    pages.append(cover)
    pages.append("<!-- TOC_PLACEHOLDER -->")

    pg = 3
    st_toc = []
    for st in STORIES_3AP:
        st_toc.append((st[0], pg))
        sp, sa = build_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_fr = pg
    fp, fa = build_french_ce2(pg)
    pages.extend(fp)
    all_answers.extend(fa)
    pg += len(fp)

    pg_ans = pg
    ap = build_answers_pages(pg, all_answers)
    pages.extend(ap)

    rows = "".join(f'<div class="toc-row"><span>{html.escape(t)} (5 chapitres + lexique)</span><span class="toc-pg">p. {p}</span></div>' for t, p in st_toc)
    toc_body = f"""
    <h2 class="toc-title">Sommaire — Tome 2 (3AP)</h2>
    <p class="toc-intro">Six grands récits d'aventure et tout ton programme de Français niveau CE2 (Trimestres 1, 2 et 3).</p>
    <div class="toc-group">
      <div class="toc-group-title"><span>Mes grandes aventures (Récits immersifs)</span><span>p. 3</span></div>
      {rows}
    </div>
    <div class="toc-group">
      <div class="toc-group-title"><span>Atelier Français CE2 & Corrigés</span><span>p. {pg_fr}</span></div>
      <div class="toc-row"><span>24 fiches de Français CE2 (grammaire, conjugaison, orthographe, rédaction)</span><span class="toc-pg">p. {pg_fr}</span></div>
      <div class="toc-row"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · Tome 2", toc_body, 2)

    full_html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8" />
  <title>Le Grand Livre de Yasmine — Tome 2 (3AP)</title>
  <link rel="stylesheet" href="../generateur/styles.css" />
</head>
<body>
  {''.join(pages)}
</body>
</html>
"""
    out_dir = ROOT / "3AP"
    html_out = out_dir / "tome2_3ap.html"
    pdf_out = out_dir / "Tome2_3AP_Mes_grandes_aventures.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
