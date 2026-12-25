"""Générateur complet du Tome 2 (3AP) : Mes Grandes Aventures & Français (Niveau CE2) + Corrigés."""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "generateur"))
from build_pdf import html_to_pdf  # noqa: E402
from stories_tome2_extra import STORIES_3AP_FR_EXTRA  # noqa: E402


def build_extra_fr_story_pages(st: dict, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    """2 pages de lecture fluide (3AP) illustrées + 1 page pack d'exercices (3 pages par histoire)."""
    all_paras = [p.strip() for p in st["text"].split("\n\n") if p.strip()]
    mid = max(1, (len(all_paras) + 1) // 2)
    p1_paras = "".join(f'<p class="chapter-text" style="font-size:10.6pt; line-height:1.68; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p)}</p>' for p in all_paras[:mid])
    p2_paras = "".join(f'<p class="chapter-text" style="font-size:10.6pt; line-height:1.68; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p)}</p>' for p in all_paras[mid:])
    p1_body = f"""
    <div class="story-banner" style="padding:2.8mm; margin-bottom:3mm;">
      <div class="story-banner-img" style="width:42mm; height:56mm;"><img src="{st['img']}" alt="{html.escape(st['title'])}" /></div>
      <div class="story-meta">
        <h2>{html.escape(st['title'])}</h2>
        <div class="story-ar ar" dir="rtl">{st['ar']}</div>
      </div>
    </div>
    <div class="chapter-card" style="padding:4mm 5mm; flex:1;">{p1_paras}</div>
    """
    p1 = make_page("BIBLIOTHÈQUE · CONTES & RÉCITS (3AP)", "Lecture CE2 (1/3)", p1_body, start_pg)

    p2_img_uri = st["img"].replace(".jpg", "_p2.jpg")
    p2_read_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Suite du récit</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div style="width:100%; height:44mm; border-radius:10px; overflow:hidden; border:1.5px solid var(--tome-border); margin-bottom:3mm;"><img src="{p2_img_uri}" alt="{html.escape(st['title'])} — suite" style="width:100%; height:100%; object-fit:cover; display:block;" /></div>
    <div class="chapter-card" style="padding:4mm 5mm; flex:1;">{p2_paras}</div>
    """
    p2_read = make_page("BIBLIOTHÈQUE · SUITE DE L'HISTOIRE (3AP)", "Lecture CE2 (2/3)", p2_read_body, start_pg + 1)

    vocab_html = "".join(
        f'<div class="lex-item"><b>{html.escape(fr)}</b><br/><span class="ar" dir="rtl" style="color:var(--tome-primary);">{ar}</span></div>'
        for fr, ar in st["vocab"]
    )
    qs_html = "".join(
        f'<div style="margin-bottom:2.6mm;"><b>{i}.</b> {html.escape(q)}<div class="work-area" style="min-height:14mm; margin-top:1mm;"></div></div>'
        for i, (q, _) in enumerate(st["questions"], 1)
    )
    p3_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(st['title'])} — Exercices</h2><span class="sheet-title-ar ar" dir="rtl">{st['ar']}</span></div>
    <div class="lexicon-box" style="margin-bottom:3mm;">
      <div class="lexicon-title">Vocabulaire clé (Français / العربية)</div>
      <div class="lexicon-grid">{vocab_html}</div>
    </div>
    <div class="ex-card">
      <div class="ex-head"><span class="ex-num">1</span><span class="ex-consigne">Compréhension du texte</span></div>
      <div style="font-size:9.8pt;">{qs_html}</div>
    </div>
    <div class="ex-card" style="margin-bottom:0;">
      <div class="ex-head"><span class="ex-num">2</span><span class="ex-consigne">Langue &amp; Grammaire (3AP) : {html.escape(st['lang_q'])}</span></div>
      <div class="work-area" style="min-height:16mm;">Réponse :</div>
    </div>
    """
    p3 = make_page("BIBLIOTHÈQUE · EXERCICES DE LECTURE (3AP)", "Exercices (3/3)", p3_body, start_pg + 2)
    ans = " | ".join(f"Q{i}: {a}" for i, (_, a) in enumerate(st["questions"], 1)) + f" | Langue: {st['lang_a']}"
    return [p1, p2_read, p3], (f"{st['title']} (p.{start_pg+2})", ans)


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
            ("Chapitre 1 — La route de briques jaunes", "Après un grand coup de vent qui soulève sa petite maison au-dessus des nuages, Dorothée se réveille au milieu d'un pays éclatant de couleurs. Partout poussent des vergers fleuris, des rivières scintillent au soleil et des oiseaux bleus chantent dans les haies.\n« Pour retrouver ta famille, lui explique une bonne fée souriante, suis cette longue route de briques jaunes jusqu'à la Cité d'Émeraude. » Le cœur rempli d'espoir, Dorothée attache ses souliers argentés et se met en route."),
            ("Chapitre 2 — L'Épouvantail qui voulait réfléchir", "En traversant un grand champ de blé doré, Dorothée entend une petite voix polie : « Bonjour ! Peux-tu m'aider à descendre de ce poteau ? » C'est un Épouvantail en paille au visage doux et rieur.\n« Je rêve d'avoir plus d'intelligence pour comprendre le monde », confie-t-il. « Viens avec moi ! » répond Dorothée avec enthousiasme. Dès les premiers pas, l'Épouvantail trouve déjà des astuces malignes pour éviter les flaques et choisir les meilleurs sentiers."),
            ("Chapitre 3 — Le Bûcheron et le Lion", "Dans une forêt silencieuse, les deux amis entendent un bruit métallique : un Bûcheron en fer blanc est bloqué par la rouille ! Dorothée huile ses articulations avec soin, et le Bûcheron les remercie les larmes aux yeux : « J'aimerais tant avoir un cœur plein de tendresse ! »\nPlus loin surgit un grand Lion qui pousse un rugissement... mais avoue vite en rougissant qu'il est très timide ! « Accompagne-nous », sourit Dorothée. Les quatre compagnons forment désormais une équipe soudée."),
            ("Chapitre 4 — La Cité d'Émeraude", "Au bout de longs jours de marche, les hautes tours vertes de la Cité d'Émeraude brillent devant eux ! En chemin, chacun a déjà prouvé sa valeur : l'Épouvantail a résolu toutes les énigmes, le Bûcheron a consolé tous les animaux blessés, et le Lion a courageusement protégé ses amis face aux ravins profonds.\nDans le grand palais, le sage d'Oz leur révèle en souriant ce qu'ils avaient déjà compris : l'intelligence, la bonté du cœur et le courage étaient en eux depuis le premier jour !"),
            ("Chapitre 5 — Rien n'est plus doux que la maison", "Même si la Cité d'Émeraude est splendide, Dorothée pense tendrement à sa tante, à son oncle et à son jardin familier. En fermant les yeux et en formulant un vœu sincère, elle est ramenée doucement chez elle par une brise chaude.\nSur le seuil de sa maison, elle serre sa famille dans ses bras et promet de ne jamais oublier ses trois fidèles amis."),
        ],
        "L'entraide révèle nos plus belles qualités : intelligence, cœur et courage.",
        [("Chemin", "طَرِيقٌ", "Road"), ("Courage", "شَجَاعَةٌ", "Courage"), ("Cœur", "قَلْبٌ", "Heart"), ("Cité", "مَدِينَةٌ", "City"), ("Émeraude", "زُمُرُّدٌ", "Emerald"), ("Maison", "بَيْتٌ", "Home")],
        [("Quelle route suit Dorothée ?", "La route de briques jaunes."), ("Qui sont ses trois compagnons ?", "L'Épouvantail, le Bûcheron en fer blanc et le Lion."), ("Que comprennent-ils à la fin ?", "Qu'ils possédaient déjà ces qualités en eux.")],
    ),
    (
        "Le Chat Botté", "الْقِطُّ ذُو الْحِذَاءِ",
        "Un chat malin muni de belles bottes aide son jeune maître modeste grâce à son intelligence et sa politesse.",
        [
            ("Chapitre 1 — Un drôle d'héritage", "À la mort d'un vieux meunier, son plus jeune fils ne reçoit qu'un simple chat tigré pour tout héritage. Assis sur un sac de farine, le jeune homme soupire : « Que vais-je devenir sans moulin ? »\nÀ sa grande surprise, le chat se redresse sur ses deux pattes et lui répond d'une voix assurée : « Ne soyez pas triste, maître ! Donnez-moi seulement un sac en toile et une bonne paire de bottes en cuir, et je vous montrerai ce que vaut un esprit vif ! »"),
            ("Chapitre 2 — L'intelligence au service du bien", "Une fois chaussé de ses magnifiques bottes cirées, le Chat Botté parcourt les vergers et les jardins. Il cueille les plus belles figues, les grappes de raisin dorées et les melons parfumés, puis se présente au palais royal avec une révérence parfaite.\n« Sire, dit-il au roi, mon généreux maître vous offre ces fruits frais de ses vergers ! » Pendant plusieurs semaines, le roi s'émerveille de la politesse et de la prévenance de ce mystérieux visiteur."),
            ("Chapitre 3 — L'amitié du roi", "Un bel après-midi d'été, le roi et sa fille partent se promener en carrosse le long de la rivière. Le Chat Botté, qui a tout prévu, invite son maître à saluer le cortège royal. Touché par la gentillesse et la modestie du jeune meunier, le roi le fait monter à ses côtés pour admirer les collines dorées et les grands champs de blé."),
            ("Chapitre 4 — Le vieux château", "Tout au bout de la vallée se dresse un grand château appartenant à un géant vaniteux et colérique qui effrayait les paysans. Le Chat Botté frappe poliment à la porte et lance un défi au géant : « On raconte que vous savez vous transformer en lion ! Mais saurez-vous devenir une toute petite souris ? »\nPiqué dans son orgueil, le géant se change en souris... et le chat malin l'enferme aussitôt dans une cage dorée avant d'offrir le château libéré aux villageois et au roi !"),
            ("Chapitre 5 — La gentillesse récompensée", "Le roi, admirant la bonté du jeune meunier et l'ingéniosité de son compagnon, les nomme gardiens de toute la vallée. Les paysans travaillent désormais dans la joie, et le Chat Botté continue de veiller sur la paix du royaume avec humour et fidélité."),
        ],
        "L'intelligence, la politesse et la fidélité ouvrent bien des portes.",
        [("Bottes", "حِذَاءٌ طَوِيلٌ", "Boots"), ("Meunier", "طَحَّانٌ", "Miller"), ("Blé", "قَمْحٌ", "Wheat"), ("Ruse", "ذَكَاءٌ", "Cleverness"), ("Roi", "مَلِكٌ", "King"), ("Village", "قَرْيَةٌ", "Village")],
        [("Que demande le chat à son maître ?", "Un sac et une paire de bottes."), ("Comment le chat aide-t-il son maître ?", "Par son intelligence, sa politesse et son dévouement."), ("Quelle morale retenir ?", "L'esprit vif et la politesse valent plus que la richesse.")],
    ),
    (
        "Alice au pays des merveilles", "أَلِيسُ فِي بِلَادِ الْعَجَائِبِ",
        "En suivant un lapin blanc pressé qui regarde sa montre, Alice découvre un jardin extraordinaire rempli d'énigmes.",
        [
            ("Chapitre 1 — Le lapin à la montre", "Par un après-midi tiède et paisible, Alice est assise sur l'herbe fraîche à l'ombre d'un grand saule pleureur. Tandis que sa grande sœur lit un livre sans images, Alice commence à s'ennuyer doucement.\nSoudain passe devant elle un lapin blanc vêtu d'un joli gilet à carreaux ! Il tire une grosse montre dorée de sa poche et s'écrie : « Oh là là ! Je vais être terriblement en retard ! » Étonnée de voir un lapin parler, Alice se lève d'un bond et le suit jusque dans un profond terrier."),
            ("Chapitre 2 — Le jardin fleuri", "Après une longue descente douce comme une plume, Alice arrive dans une salle ronde éclairée par de petites lanternes. Sur une table de verre repose une minuscule clé dorée qui ouvre une porte pas plus haute qu'une tasse !\nEn se penchant, Alice aperçoit le plus beau jardin du monde : des fontaines d'eau claire, des parterres de tulipes multicolores, des fleurs qui chuchotent des poèmes et un gros chat rayé qui sourit tranquillement sur une branche."),
            ("Chapitre 3 — Le goûter du Chapelier", "En suivant un sentier bordé de champignons géants, Alice découvre une longue table dressée sous les arbres. Le Chapelier fou et le Lièvre de Mars y servent du thé parfumé à la menthe et de délicieux petits gâteaux.\n« Prends place, jeune voyageuse ! » lui disent-ils. Pendant tout le goûter, ils lui posent des devinettes drôles et des jeux de mots qui font travailler son imagination et la font beaucoup rire."),
            ("Chapitre 4 — La partie de croquet", "Plus loin s'étend le grand parc royal où la Reine organise une partie de croquet très agitée. Tout le monde court dans tous les sens sans respecter les règles ! Alice garde son calme, répond avec politesse et courage, et refuse de se laisser impressionner par les cris inutiles."),
            ("Chapitre 5 — Le réveil sous l'arbre", "Alors que des feuilles dorées tourbillonnent autour d'elle, Alice sent une brise douce sur ses joues et rouvre les yeux... Elle est toujours allongée sous son grand saule, la tête posée sur les genoux de sa sœur ! Tout ce voyage extraordinaire était un merveilleux rêve plein de poésie et de fantaisie."),
        ],
        "L'imagination et la curiosité rendent la lecture passionnante.",
        [("Lapin", "أَرْنَبٌ", "Rabbit"), ("Montre", "سَاعَةٌ", "Watch"), ("Rêve", "حُلْمٌ", "Dream"), ("Thé", "شَايٌ", "Tea"), ("Devinette", "لُغْزٌ", "Riddle"), ("Jardin", "حَدِيقَةٌ", "Garden")],
        [("Qui suit Alice au début de l'histoire ?", "Un lapin blanc avec une montre."), ("Où est-elle invitée à prendre le thé ?", "À la table du Chapelier."), ("Comment se termine l'aventure ?", "Alice se réveille sous l'arbre : c'était un rêve.")],
    ),
    (
        "Les Musiciens de Brême", "مُوسِيقِيُّو بْرِيمَن",
        "Un âne, un chien, un chat et un coq unis par l'amitié montrent que l'entraide donne une force invincible.",
        [
            ("Chapitre 1 — La rencontre sur la route", "Un vieil âne gris qui a travaillé dur toute sa vie apprend que son maître ne veut plus le nourrir. Sans se décourager, il prépare son baluchon et décide de partir vers la grande ville de Brême : « Là-bas, je deviendrai musicien et je jouerai du luth ! »\nSur la route poussiéreuse, il rencontre un chien de chasse essoufflé, puis un vieux chat tigré assis sur un muret, et enfin un coq qui chante à pleins poumons sur une barrière. « Venez avec moi à Brême ! propose l'âne avec chaleur. Ensemble, nous formerons un bel orchestre ! »"),
            ("Chapitre 2 — Une troupe unie", "Les quatre compagnons se mettent en marche côte à côte sous les grands chênes de la forêt. Quand l'âne porte les sacs de provisions, le chien monte la garde, le chat repère les bons sentiers dans l'obscurité et le coq veille depuis les hautes branches.\nAu lieu de se plaindre de leurs vieux jours, ils chantent et se racontent des histoires joyeuses. Leur amitié rend le long chemin beaucoup plus léger et agréable."),
            ("Chapitre 3 — La maison dans les bois", "À la tombée de la nuit, le vent devient frais. Perché en haut d'un sapin, le coq aperçoit une petite lumière chaude qui brille au milieu des bois. Les quatre amis s'approchent silencieusement d'une maison en pierre.\nL'âne regarde par la fenêtre éclairée et chuchote à ses amis : « À l'intérieur se trouvent des brigands attablés autour d'un grand feu, en train de se partager des sacs de pièces d'or et des objets volés aux villageois ! »"),
            ("Chapitre 4 — Le grand concert", "Il faut chasser ces voleurs et rendre les biens aux habitants ! Les quatre amis mettent au point un plan ingénieux. Sans faire de bruit, l'âne pose ses sabots sur le rebord de la fenêtre, le chien grimpe sur le dos de l'âne, le chat saute sur le dos du chien, et le coq se perche tout en haut sur la tête du chat !\nAu signal « Trois ! », ils poussent ensemble leur plus belle musique : l'âne brait, le chien aboie, le chat miaule et le coq chante de toutes ses forces ! Effrayés par ce vacarme gigantesque, les brigands s'enfuient dans la nuit et ne reviennent jamais."),
            ("Chapitre 5 — Une maison chaleureuse", "Les quatre musiciens entrent alors dans la maison bien chauffée. Dès le lendemain matin, ils rapportent tous les coffres et les objets volés aux villageois reconnaissants.\nPour les remercier de leur courage, tout le village leur offre la maison des bois, où les quatre amis vivent paisiblement dans la solidarité et la musique."),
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
    "Le Chat Botté": "story_chat_botte.jpg",
    "Alice au pays des merveilles": "story_alice.jpg",
    "Les Musiciens de Brême": "story_breme.jpg",
    "Tarzan, l'enfant de la jungle": "story_tarzan.jpg",
    "Hercule et les exploits du courage": "story_hercule.jpg",
}

STORY_IMGS_3AP_P2 = {
    "Vingt mille lieues sous les mers": "story_nautilus_p2.jpg",
    "Heidi dans les montagnes": "story_heidi_p2.jpg",
    "Le Magicien d'Oz": "story_oz_p2.jpg",
    "Le Chat Botté": "story_chat_botte_p2.jpg",
    "Alice au pays des merveilles": "story_alice_p2.jpg",
    "Les Musiciens de Brême": "story_breme_p2.jpg",
    "Tarzan, l'enfant de la jungle": "story_tarzan_p2.jpg",
    "Hercule et les exploits du courage": "story_hercule_p2.jpg",
}


def build_story_pages(st: tuple, start_pg: int) -> tuple[list[str], tuple[str, str]]:
    title, ar, summary, chapters, moral, lex, qs = st
    img_fn = STORY_IMGS_3AP.get(title)
    img_html = ""
    if img_fn and (ROOT / "assets" / "illustrations_3AP" / "tome2" / img_fn).exists():
        img_html = f'<div class="story-banner" style="padding:2.5mm; margin-bottom:2.5mm;"><div class="story-banner-img" style="width:36mm; height:48mm;"><img src="../assets/illustrations_3AP/tome2/{img_fn}" alt="{html.escape(title)}" /></div><div class="story-meta"><p style="margin:0; font-size:9.6pt;"><b>Présentation :</b> {html.escape(summary)}</p></div></div>'
    else:
        img_html = f'<div class="tip-box"><b>Présentation :</b> {html.escape(summary)}</div>'
    ch1_2_paras = []
    for _, txt in chapters[:2]:
        for p in txt.split("\n"):
            if p.strip():
                ch1_2_paras.append(f'<p class="chapter-text" style="font-size:10.6pt; line-height:1.68; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p.strip())}</p>')
    ch1_2 = f'<div class="chapter-card" style="padding:4mm 5mm; flex:1;">{"".join(ch1_2_paras)}</div>'
    p1_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)}</h2><span class="sheet-title-ar ar">{ar}</span></div>
    {img_html}
    {ch1_2}
    """
    p1 = make_page("BIBLIOTHÈQUE · MES GRANDES AVENTURES (3AP)", "Lecture CE2 (1/3)", p1_body, start_pg)

    ch3_5_paras = []
    for _, txt in chapters[2:]:
        for p in txt.split("\n"):
            if p.strip():
                ch3_5_paras.append(f'<p class="chapter-text" style="font-size:10.6pt; line-height:1.68; margin-bottom:2.8mm; text-indent:6mm;">{html.escape(p.strip())}</p>')
    ch3_5 = f'<div class="chapter-card" style="padding:4mm 5mm; flex:1;">{"".join(ch3_5_paras)}</div>'
    p2_img = STORY_IMGS_3AP_P2.get(title)
    p2_img_html = ""
    if p2_img and (ROOT / "assets" / "illustrations_3AP" / "tome2" / p2_img).exists():
        p2_img_html = f'<div style="width:100%; height:42mm; border-radius:10px; overflow:hidden; border:2px solid var(--tome-border); margin-bottom:2.5mm;"><img src="../assets/illustrations_3AP/tome2/{p2_img}" alt="{html.escape(title)} — suite" style="width:100%; height:100%; object-fit:cover;" /></div>'
    p2_body = f"""
    <div class="sheet-title-row"><h2 class="sheet-title">{html.escape(title)} — Suite du récit</h2><span class="sheet-title-ar ar">{ar}</span></div>
    {p2_img_html}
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
        ("Trimestre 1", "Les homophones : a / à et et / est", "On peut remplacer « a » par « avait » (verbe avoir) ; on peut remplacer « est » par « était » (verbe être).", [("Complète avec a ou à : Sami ___ un livre ___ lire.", "a · à"), ("Complète avec et ou est : Yasmine ___ gentille ___ polie.", "est · et")]),
        ("Trimestre 1", "L'ordre alphabétique et le dictionnaire", "Range les mots selon la 1re, 2e, 3e lettre.", [("Range : sable · soleil · salade · sucre", "salade · sable -> sable · salade · soleil · sucre"), ("Que signifie « n.f. » dans un dictionnaire ?", "Nom féminin")]),
        ("Trimestre 1", "Le pluriel des noms en -eau, -au, -eu, -al", "Chapeau -> chapeaux ; cheval -> chevaux.", [("Écris au pluriel : un bateau · un journal · un feu", "des bateaux · des journaux · des feux"), ("Écris au singulier : des animaux · des cadeaux", "un animal · un cadeau")]),
        ("Trimestre 1", "Dictée préparée CE2 (Trimestre 1)", "Relis bien les accords sujet-verbe et les homophones a/à, et/est.", [("Copie puis écris sous dictée : Yasmine a un beau cahier à carreaux et elle est très appliquée.", "dictée"), ("Explique pourquoi on écrit « est » dans « elle est ».", "C'est le verbe être (on peut dire : elle était).")]),
        ("Trimestre 2", "Le présent des verbes du 1er et 2e groupe", "Je finis, tu finis, il finit, nous finissons, vous finissez, ils finissent.", [("Conjugue au présent : nous (choisir) · vous (applaudir) · ils (dessiner)", "choisissons · applaudissez · dessinent"), ("Complète : Les fleurs (grandir) ___ au printemps.", "grandissent")]),
        ("Trimestre 2", "Le présent des verbes du 3e groupe fréquents", "Faire, dire, aller, venir, prendre, pouvoir, vouloir.", [("Conjugue : je (faire) · tu (aller) · nous (prendre) · ils (pouvoir)", "fais · vas · prenons · peuvent"), ("Complète : Vous (dire) ___ toujours la vérité.", "dites")]),
        ("Trimestre 2", "Les homophones : on / ont et son / sont", "On peut remplacer « ont » par « avaient » ; on peut remplacer « sont » par « étaient ».", [("Complète (on / ont) : ___ joue dehors. Ils ___ fini leurs devoirs.", "On · ont"), ("Complète (son / sont) : Les enfants ___ avec ___ père.", "sont · son")]),
        ("Trimestre 2", "Les compléments du verbe (COD / COI)", "COD : Qui ? Quoi ? COI : À qui ? De qui ? À quoi ?", [("Souligne le COD : Yasmine lit un roman passionnant.", "un roman passionnant"), ("Indique COD ou COI : Je parle à mon ami. / Il mange une datte.", "à mon ami (COI) / une datte (COD)")]),
        ("Trimestre 2", "Les compléments circonstanciels (Lieu, Temps)", "Où ? (CCL) · Quand ? (CCT).", [("Classe : demain · à Alger · dans la classe · ce matin", "CCT: demain, ce matin | CCL: à Alger, dans la classe"), ("Ajoute un CCL : Les élèves travaillent ___.", "en classe / à l'école")]),
        ("Trimestre 2", "L'imparfait de l'indicatif", "Terminaisons : -ais, -ais, -ait, -ions, -iez, -aient.", [("Conjugue à l'imparfait : autrefois, je (lire) · nous (être) · ils (avoir)", "lisais · étions · avaient"), ("Mets à l'imparfait : Le vent souffle fort.", "Le vent soufflait fort.")]),
        ("Trimestre 2", "Féminin des noms et adjectifs particuliers", "Doux -> douce ; blanc -> blanche ; heureux -> heureuse.", [("Mets au féminin : un chat blanc · un garçon heureux · un vent doux", "une chatte blanche · une fille heureuse · une brise douce"), ("Accorde : des histoires (merveilleux) ___", "merveilleuses")]),
        ("Trimestre 2", "Dictée & Rédaction CE2 (Trimestre 2)", "Utilise l'imparfait pour décrire un souvenir ou un paysage.", [("Écris 3 phrases à l'imparfait sur tes dernières vacances.", "libre"), ("Complète : Quand j'étais petit(e), j'(aimer) ___ ...", "aimais")]),
        ("Trimestre 3", "Le futur simple (1er, 2e et 3e groupes)", "Demain : je finirai, j'irai, je ferai, je pourrai, nous serons.", [("Conjugue au futur : demain, tu (aller) · elle (faire) · nous (réussir)", "iras · fera · réussirons"), ("Mets au futur : Aujourd'hui, nous visitons Constantine.", "Demain, nous visiterons Constantine.")]),
        ("Trimestre 3", "Le passé composé (avec avoir)", "J'ai mangé, tu as fini, il a pris, nous avons lu.", [("Conjugue au passé composé : hier, j'(écrire) · nous (visiter) · ils (voir)", "ai écrit · avons visité · ont vu"), ("Mets au passé composé : Yasmine range son bureau.", "Yasmine a rangé son bureau.")]),
        ("Trimestre 3", "Le passé composé (avec être)", "Aller, venir, partir, arriver, tomber, rester : accord avec le sujet !", [("Accorde le participe passé : Yasmine est (partir) ___. Les filles sont (arriver) ___.", "partie · arrivées"), ("Complète : Sami et Omar sont (aller) ___ au stade.", "allés")]),
        ("Trimestre 3", "Les familles de mots (préfixes / suffixes)", "Terre, terrain, enterrer, terrestre · refaire, défaire.", [("Trouve 3 mots de la famille de « fleur ».", "fleuriste, fleuri, fleurir"), ("Ajoute un préfixe pour dire le contraire : possible · heureux · faire", "impossible · malheureux · défaire")]),
        ("Trimestre 3", "Les lettres muettes et doubles consonnes", "Grand -> grande ; petit -> petite ; pomme, carotte, classe.", [("Trouve la lettre muette grâce au féminin : peti__ · lon__ · froi__", "petit (t) · long (g) · froid (d)"), ("Complète : une ca__otte · une po__e · une cla__e", "carotte · pomme · classe")]),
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
        <div class="cover-art-frame"><img src="../assets/illustrations_3AP/cover_tome2.jpg" alt="Couverture 3AP Tome 2" /></div>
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

    for st in STORIES_3AP_FR_EXTRA:
        st_toc.append((st["title"], pg))
        sp, sa = build_extra_fr_story_pages(st, pg)
        pages.extend(sp)
        all_answers.append(sa)
        pg += len(sp)

    pg_fr = pg
    fp, fa = build_french_ce2(pg)
    pages.extend(fp)
    all_answers.extend(fa)
    pg += len(fp)

    from banque_sujets import build_francais_devoirs
    pg_dev = pg
    dev_pages, dev_ans, pg = build_francais_devoirs("3AP", pg)
    pages.extend(dev_pages)
    all_answers.extend(dev_ans)

    from langues_lot2 import build_dictees_fr, build_grammaire_pages, upgrade_writing_rulings
    pg_lot2 = pg
    gr_pages, gr_ans, pg = build_grammaire_pages("3AP", pg)
    pages.extend(gr_pages)
    all_answers.extend(gr_ans)
    df_pages, df_ans, pg = build_dictees_fr("3AP", pg)
    pages.extend(df_pages)
    all_answers.extend(df_ans)

    pg_ans = pg
    ap = build_answers_pages(pg, all_answers)
    pages.extend(ap)

    rows = "".join(f'<div class="toc-row" style="font-size:8.6pt; padding:1.1mm 1.5mm; margin:0;"><span>{html.escape(t)}</span><span class="toc-pg">p. {p}</span></div>' for t, p in st_toc)
    toc_body = f"""
    <h2 class="toc-title" style="margin-bottom:1.5mm;">Sommaire — Tome 2 (3AP)</h2>
    <p class="toc-intro" style="margin-bottom:2.5mm; font-size:9.3pt;">28 grands récits d'aventure &amp; contes illustrés et tout ton programme de Français niveau CE2 (Trimestres 1, 2 et 3).</p>
    <div class="toc-group" style="padding:2.5mm 3mm; margin-bottom:2.5mm;">
      <div class="toc-group-title" style="margin-bottom:1.5mm;"><span>Mes grandes aventures (28 récits)</span><span>p. 3</span></div>
      <div style="display:grid; grid-template-columns:1fr 1fr; column-gap:4mm; row-gap:0.4mm;">
        {rows}
      </div>
    </div>
    <div class="toc-group" style="padding:2.5mm 3mm; margin-bottom:0;">
      <div class="toc-group-title" style="margin-bottom:1.5mm;"><span>Atelier Français CE2 &amp; Corrigés</span><span>p. {pg_fr}</span></div>
      <div style="display:grid; grid-template-columns:1fr 1fr; column-gap:4mm;">
        <div class="toc-row" style="font-size:8.6pt; padding:1mm 1.5mm;"><span>24 fiches de Français CE2 (T1–T3)</span><span class="toc-pg">p. {pg_fr}</span></div>
        <div class="toc-row" style="font-size:8.6pt; padding:1mm 1.5mm;"><span>6 Devoirs &amp; Compositions (T1–T3)</span><span class="toc-pg">p. {pg_dev}</span></div>
        <div class="toc-row" style="font-size:8.6pt; padding:1mm 1.5mm;"><span>Grammaire &amp; 3 Dictées Seyès (T1–T3)</span><span class="toc-pg">p. {pg_lot2}</span></div>
        <div class="toc-row" style="font-size:8.6pt; padding:1mm 1.5mm;"><span>Cahier des corrigés complet</span><span class="toc-pg">p. {pg_ans}</span></div>
      </div>
    </div>
    """
    pages[1] = make_page("MES REPÈRES · SOMMAIRE", "3AP · Tome 2", toc_body, 2)

    full_html = upgrade_writing_rulings(f"""<!DOCTYPE html>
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
""")
    out_dir = ROOT / "3AP"
    html_out = out_dir / "tome2_3ap.html"
    pdf_out = out_dir / "Tome2_3AP_Mes_grandes_aventures.pdf"
    html_out.write_text(full_html, encoding="utf-8")
    print(f"HTML généré : {html_out} ({len(pages)} pages)")
    html_to_pdf(html_out, pdf_out)


if __name__ == "__main__":
    main()
