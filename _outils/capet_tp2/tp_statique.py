from aides import note, fbloc, etapes, fr, fig_cfg, anim_cfg, figc, copie

FIG = fig_cfg('statique', 9, 960, 520)
FIGQ = fig_cfg('statique', 9, 960, 520, True)
QA = lambda q, bons, mauvais, cols=None: {'q': q, **({'cols': cols} if cols else {}), 'c': [(b, True) for b in bons] + [(m, False) for m in mauvais]}

MISSIONS = [
 {'id': 'S1', 'fig': 0, 'leg': 'Hayon élévateur : géométrie et données', 'q': 'Modéliser', 'titre': 'Choisir le bon isolement',
  'enonce': 'Avant tout calcul, on repère le solide à deux actions et on compte les inconnues du plateau isolé.',
  'qcm': QA('Quel solide est soumis à deux actions seulement ?', ['le vérin CD'], ['le plateau', 'la charge', 'le châssis']),
  'champs': [('nombre d’inconnues statiques sur le plateau isolé', 3, '', .001)],
  'qcms': [QA('Le problème du plateau isolé est :', ['isostatique : 3 inconnues, 3 équations'], ['hyperstatique', 'impossible à résoudre sans la méthode graphique'], 1)],
  'mini_titre': 'solides à deux et trois actions', 'mini': '<div id="mS1"></div>',
  'reso': etapes([
    'Le vérin est lié par deux <b>rotules</b> (C et D) et son poids est négligé : il ne subit que deux actions.',
    'Un solide en équilibre sous deux actions : elles sont <b>opposées</b> et portées par la droite qui joint leurs points d’application, ici <b>CD</b>.',
    'Conséquence : l’action du vérin sur le plateau a une <b>direction connue</b>. Il ne reste qu’une inconnue, son intensité F<sub>CD</sub>.',
    'En O, la liaison pivot cache <b>deux inconnues</b> : la direction et la valeur de l’action. Total : <b>3 inconnues</b> pour <b>3 équations</b> dans le plan.']) + figc('fcS1'),
  'copie': copie('<b>Isolement du vérin CD.</b> Liaisons rotules en C et D, poids négligé : le vérin est soumis à deux actions mécaniques.',
                 'D’après le PFS, elles sont directement opposées, de support (CD).',
                 '<b>Isolement du plateau.</b> Inconnues : direction et valeur de l’action en O, et F<sub>CD</sub> (direction connue). 3 inconnues, 3 équations : problème isostatique.')},

 {'id': 'S2', 'fig': 0, 'leg': 'Points C et D', 'q': 'Géométrie', 'titre': 'Longueur et bras de levier du vérin',
  'enonce': 'Calcule la longueur CD. Puis trace le hayon à l’échelle 1 cm pour 0,10 m et mesure à l’équerre la distance de O à la droite CD : c’est le bras de levier du vérin.',
  'donnees': ['C (0,10 ; −0,50)', 'D (0,40 ; 0)', 'coordonnées en m'],
  'champs': [('CD', 0.583, 'm', .01), ('bras de levier mesuré', 0.343, 'm', .06)],
  'mini_titre': 'longueur d’un segment, bras de levier',
  'mini': fbloc('CD = √(Δx² + Δy²)', 'Théorème de Pythagore') + fbloc('bras de levier = distance la plus courte', 'Toujours à l’équerre'),
  'reso': etapes([
    'De C à D : 0,40 − 0,10 = 0,30 m à l’horizontale et 0,50 m à la verticale.',
    'CD = √(0,30² + 0,50²) = √0,34 = <b>0,583 m</b>.',
    'Sur le dessin à l’échelle, on prolonge la droite CD. On place l’équerre : un côté sur CD, l’autre passe par O.',
    'On mesure environ 3,4 cm, soit <b>0,34 m</b>. La valeur exacte est 0,343 m : on l’utilise pour la suite.']) + note('piege', 'le bras de levier n’est ni OD (0,40 m), ni CD. C’est la distance la plus courte de O à la droite.'),
  'copie': copie('CD = √(0,30² + 0,50²) = 0,583 m. Bras de levier du vérin par rapport à O, mesuré à l’équerre : d = 0,34 m.')},

 {'id': 'S3', 'fig': 8, 'leg': 'Bras de levier par rapport à O', 'q': 'Moments', 'titre': 'Effort dans le vérin',
  'enonce': 'À l’équilibre, le vérin fait tourner le plateau dans un sens, les poids dans l’autre : les moments en O sont égaux. Calcule le moment des poids, puis F<sub>CD</sub>.',
  'donnees': ['P = 6 000 N à 0,90 m de O', 'plateau : 800 N à 0,60 m de O', 'vérin : bras de levier 0,343 m'],
  'champs': [('moment des poids', 5880, 'N·m', .005), ('F_CD', 17143, 'N', .01)],
  'mini_titre': 'le moment d’une force dans le plan', 'mini': '<div id="mS3"></div>',
  'reso': etapes([
    'On choisit le point <b>O</b> : l’action de l’articulation y passe, son moment est nul.',
    'Moment de la charge : 6 000 × 0,90 = 5 400 N·m. Moment du plateau : 800 × 0,60 = 480 N·m.',
    'Total : 5 400 + 480 = <b>5 880 N·m</b>.',
    'Moment du vérin : F<sub>CD</sub> × 0,343.',
    'Équilibre : F<sub>CD</sub> = 5 880 ÷ 0,343 = <b>17 143 N</b>.']) + figc('fcS3') + note('piege', 'prendre OD = 0,40 m comme bras de levier donne 14 700 N : le vérin choisi serait trop petit.'),
  'copie': copie('Plateau isolé, moments en O :',
                 'F<sub>CD</sub> × 0,343 = 6 000 × 0,90 + 800 × 0,60 = 5 880 N·m',
                 'F<sub>CD</sub> = 5 880 / 0,343 = <b>1,71·10⁴ N</b>.')},

 {'id': 'S4', 'fig': 1, 'leg': 'Plateau isolé : l’action en O est inconnue', 'q': 'Triangle', 'titre': 'Action de l’articulation O',
  'enonce': 'Trace le triangle des forces à l’échelle 1 cm pour 2 000 N : d’abord les poids réunis, puis le vérin, parallèle à CD. Le côté qui referme le triangle est l’action en O.',
  'donnees': ['poids réunis : 6 000 + 800 = 6 800 N, vers le bas', 'F_CD = 17 143 N, parallèle à CD'],
  'champs': [('longueur des poids', 3.4, 'cm', .015), ('longueur du vérin', 8.57, 'cm', .02), ('action en O', 11841, 'N', .03)],
  'qcm': QA('Dans quel sens le châssis agit-il sur le plateau, en O ?', ['vers le bas et vers la gauche'], ['vers le haut', 'à l’horizontale vers la droite']),
  'reso': etapes([
    'Poids : 6 800 ÷ 2 000 = <b>3,4 cm</b>, vertical, vers le bas.',
    'Vérin : 17 143 ÷ 2 000 = <b>8,6 cm</b>, parallèle à CD, vers le haut. On part de la pointe des poids.',
    'On referme le triangle : le dernier côté mesure 5,9 cm.',
    'Action en O : 5,9 × 2 000 = <b>11 800 N</b> (11 841 N par le calcul exact, valeur utilisée ensuite).',
    'La flèche va vers le bas et vers la gauche : le vérin pousse plus fort que les poids, le châssis <b>retient</b> le plateau.']) + figc('fcS4'),
  'copie': copie('Triangle des forces, échelle 1 cm ↔ 2 000 N : poids 3,4 cm ; vérin 8,6 cm, parallèle à CD.',
                 'Côté qui ferme : 5,9 cm, donc R<sub>O</sub> = 1,18·10⁴ N, dirigée vers le bas et vers la gauche.')},

 {'id': 'S5', 'fig': 4, 'leg': 'Charge seule : trois forces concourantes', 'q': 'Graphique', 'titre': 'Résolution graphique',
  'enonce': 'On néglige ici le poids du plateau : il reste trois actions. Trouve le point de concours I, puis lis les intensités sur le triangle des forces.',
  'donnees': ['droite d’action de P : x = 0,90 m', 'droite (CD) passant par D (0,40 ; 0)', 'échelle : 1 mm ↔ 50 N'],
  'champs': [('y_I', 0.833, 'm', .03), ('F_CD (charge seule)', 15744, 'N', .02), ('‖R_O‖ (charge seule)', 11039, 'N', .02)],
  'mini_titre': 'trois forces non parallèles', 'mini': '<div id="mS5"></div>',
  'reso': etapes([
    'Trois forces non parallèles en équilibre : leurs droites d’action sont <b>concourantes</b> en un point I.',
    'On prolonge la droite CD et on trace la verticale de la charge, x = 0,90 m.',
    'Elles se croisent en I. On lit y<sub>I</sub> ≈ <b>0,83 m</b>. La droite d’action de R<sub>O</sub> est donc (OI).',
    'Triangle des forces : on trace P (120 mm), puis une parallèle à (OI) et une parallèle à (CD). Le triangle se ferme.',
    'Lecture : F<sub>CD</sub> ≈ 315 mm ≈ <b>15 744 N</b> ; R<sub>O</sub> ≈ 221 mm ≈ <b>11 039 N</b>.']) + figc('fcS5') + note('astuce', 'le triangle doit être <b>fermé</b> et les flèches doivent se suivre. Un triangle « ouvert » ou des flèches qui se rencontrent : il y a une erreur.', 'À vérifier'),
  'copie': copie('Plateau soumis à 3 actions non parallèles : supports concourants en I (0,90 ; 0,833).',
                 'Support de R<sub>O</sub> : (OI). Triangle des forces fermé à l’échelle 1 mm ↔ 50 N :',
                 'F<sub>CD</sub> ≈ 1,57·10⁴ N, R<sub>O</sub> ≈ 1,10·10⁴ N.')},

 {'id': 'S6', 'fig': 5, 'leg': 'Pression dans la chambre du vérin', 'q': 'Valider', 'titre': 'Le vérin convient-il ?',
  'enonce': 'Avec F<sub>CD</sub> = 17 143 N, calcule la pression nécessaire dans le vérin. Compare à la pression maximale de la centrale.',
  'donnees': ['piston : Ø 40 mm', 'pression maximale : 160 bar'],
  'champs': [('S', 1257, 'mm²', .005), ('p', 136.4, 'bar', .006)],
  'qcm': QA('Conclusion :', ['le vérin convient : 136 bar < 160 bar'], ['le vérin ne convient pas', 'on ne peut pas conclure sans le débit']),
  'mini_titre': 'pression, surface, unités', 'mini': fbloc('p = ' + fr('F', 'S') + '&emsp;S = ' + fr('π d²', '4') + '&emsp;1 MPa = 1 N/mm² = 10 bar', 'Pression dans un vérin'),
  'reso': etapes([
    'S = π × 40² / 4 = <b>1 257 mm²</b>.',
    'p = F / S = 17 143 / 1 257 = 13,64 N/mm² = 13,64 MPa.',
    '1 MPa = 10 bar, donc <b>p = 136,4 bar</b>.',
    '136,4 bar < 160 bar : le vérin <b>convient</b>, avec une marge de 15 %.']) + figc('fcS6'),
  'copie': copie('S = π d²/4 = 1 257 mm² ; p = F<sub>CD</sub>/S = 13,6 MPa = 136 bar < 160 bar : le vérin convient.')},

 {'id': 'S7', 'fig': 6, 'leg': 'Axe en O : deux sections cisaillées', 'q': 'Valider', 'titre': 'L’axe de l’articulation O',
  'enonce': 'L’axe en O travaille en cisaillement double. Calcule la contrainte τ et la contrainte admissible, puis conclus.',
  'donnees': ['‖R_O‖ = 11 841 N', 'axe : d = 14 mm', 'acier S235 : Re = 235 MPa', 's = 3 ; τ_adm = 0,5 Re / s'],
  'champs': [('τ', 38.46, 'MPa', .008), ('τ_adm', 39.17, 'MPa', .006)],
  'qcm': QA('Conclusion :', ['l’axe convient de justesse : τ < τ_adm'], ['l’axe ne convient pas', 'l’axe est très surdimensionné']),
  'mini_titre': 'cisaillement simple et double', 'mini': '<div id="mS7"></div>',
  'reso': etapes([
    'Cisaillement double : l’effort se partage entre <b>deux sections</b>. S = 2 × π × 14² / 4 = 2 × 153,9 = 307,9 mm².',
    'τ = 11 841 / 307,9 = <b>38,5 MPa</b>.',
    'τ<sub>adm</sub> = 0,5 × 235 / 3 = <b>39,2 MPa</b>.',
    '38,5 < 39,2 : l’axe <b>convient</b>, mais sans marge. Le coefficient de sécurité réel vaut 0,5 × 235 / 38,5 = 3,05.']) + figc('fcS7') + note('piege', 'oublier le facteur 2 du cisaillement double donne τ = 77 MPa et une conclusion fausse.'),
  'copie': copie('Cisaillement double : τ = ‖R<sub>O</sub>‖ / (2 π d²/4) = 11 841 / 307,9 = 38,5 MPa.',
                 'τ<sub>adm</sub> = 0,5 Re / s = 39,2 MPa. τ < τ<sub>adm</sub> : l’axe résiste, coefficient réel 3,05.')},

 {'id': 'S8', 'fig': 0, 'leg': 'La caisse est poussée jusqu’à x = 1,40 m', 'q': 'Limite', 'titre': 'Et si la charge est en bout ?',
  'enonce': 'Le cariste pose la caisse en x = 1,40 m. Recalcule la pression, puis la charge maximale admissible à cette position.',
  'donnees': ['P = 6 000 N en x = 1,40 m', 'P_p = 800 N en x = 0,60 m', 'p_max = 160 bar ; S = 1 257 mm²'],
  'champs': [('p', 206, 'bar', .01), ('P_max en bout', 4583, 'N', .01)],
  'qcm': QA('Que faut-il afficher sur le hayon ?', ['la charge maximale selon la position sur le plateau'], ['rien : 6 000 N est toujours admissible', 'une pression minimale']),
  'reso': etapes([
    'Moment des poids : 1,40 × 6 000 + 0,60 × 800 = 8 880 N·m.',
    'F<sub>CD</sub> = 8 880 / 0,343 = 25 889 N, puis p = 25 889 / 1 257 = 20,6 MPa = <b>206 bar</b> : trop élevé.',
    'Effort maximal du vérin : F<sub>max</sub> = 16 MPa × 1 257 mm² = 20 106 N.',
    'Charge maximale : P<sub>max</sub> × 1,40 + 480 = 20 106 × 0,343, donc P<sub>max</sub> = (6 896 − 480) / 1,40 = <b>4 583 N</b>.',
    'D’où l’abaque de charge collé sur les hayons réels : la charge admissible baisse quand on s’éloigne de l’articulation.']) + figc('fcS8'),
  'copie': copie('En x = 1,40 m : F<sub>CD</sub> = 2,59·10⁴ N, p = 206 bar > 160 bar : le vérin cale.',
                 'F<sub>max</sub> = p<sub>max</sub> S = 20,1 kN ⇒ P<sub>max</sub> = 4,58 kN en bout de plateau.')},

 {'id': 'S9', 'fig': 2, 'leg': 'Le vérin isolé', 'q': 'Pédagogie', 'titre': 'Exploitation pédagogique', 'prof': True,
  'enonce': 'Tu prépares une séance de STI2D sur le solide soumis à deux actions, à partir de ce hayon.',
  'qcm': QA('Quelle activité d’entrée est la plus pertinente ?', ['faire isoler le vérin et constater que les deux actions sont portées par CD'], ['faire calculer directement la contrainte dans l’axe O', 'donner la formule de la pression à apprendre', 'commencer par la résolution graphique complète']),
  'qcms': [QA('Quel prérequis faut-il vérifier avant ?', ['le modèle des liaisons (rotule, pivot) et le bilan des actions'], ['le calcul intégral', 'la loi d’Ohm', 'la cotation fonctionnelle'])],
  'reso': etapes([
    'On part d’une situation simple et observable : le vérin, deux rotules, deux actions.',
    'L’élève isole, fait le bilan, puis découvre la règle : actions opposées, portées par CD.',
    'Ce résultat débloque ensuite l’étude du plateau : c’est la progression naturelle du sujet.',
    'Prérequis : savoir modéliser les liaisons et faire un bilan des actions extérieures.']) + note('astuce', 'une proposition pédagogique doit citer une compétence du programme, une activité concrète de l’élève et un moyen d’évaluer.', 'Ce que le correcteur attend'),
  'copie': copie('Séance « solide soumis à deux actions » (CO6.1) : les élèves isolent le vérin du hayon, recensent les actions en C et D,',
                 'constatent qu’elles sont opposées et portées par CD. Évaluation : isolement d’un second vérin sur une autre machine.')},
]

ANIMS = {
 'mS1': anim_cfg('statique', [(2, 'Deux rotules et un poids négligé : le vérin ne subit que deux actions.', 4), (2, 'À l’équilibre, ces deux actions sont opposées et portées par CD.', 4), (1, 'Sur le plateau, F_CD a donc une direction connue : une seule inconnue.', 4), (1, 'En O : direction et valeur inconnues. En tout, 3 inconnues pour 3 équations.', 4)], 960, 520),
 'mS3': anim_cfg('statique', [(8, 'Moment = force × distance de O à la droite d’action.', 4), (8, 'Le vérin fait tourner le plateau vers le haut, avec un bras de 0,343 m.', 4), (8, 'Les poids le font tourner vers le bas : 5 880 N·m.', 4), (3, 'À l’équilibre : F_CD = 17 143 N.', 4)], 960, 520),
 'mS5': anim_cfg('statique', [(4, 'Trois forces non parallèles : elles concourent en un même point I.', 5), (4, 'On trace la force connue, puis les deux directions : le triangle se ferme.', 5)], 960, 520),
 'mS7': anim_cfg('statique', [(6, 'L’oreille du plateau est prise entre les deux joues de la chape.', 4), (6, 'L’axe est coupé en deux sections : chacune reprend la moitié de l’effort.', 4)], 960, 520),
}
FIGC = [('fcS1', 2, 'Le vérin : deux actions opposées portées par CD'), ('fcS3', 8, 'Moments en O'), ('fcS4', 3, 'Résultats sur le plateau'),
        ('fcS5', 4, 'Point de concours et triangle fermé'), ('fcS6', 5, 'p = F / S'), ('fcS7', 6, 'Deux sections cisaillées'), ('fcS8', 7, 'Pression hors limite en bout de plateau')]

S = {'k': 'statique', 'fichier': '02b_tp_meca_statique.html', 'court': 'Statique', 'couleurs': ('#1e40af', '#1e3a8a', '#dbeafe'),
     'titre': 'TP 2 — Le hayon élévateur de camion',
     'sous': 'Un sujet complet sur un seul support : solide à deux actions, moments, triangle des forces, pression du vérin, cisaillement de l’axe et limite de charge.',
     'liens': {'cours': '01_cours_meca_statique.html', 'tp1': '02_tp_meca_statique.html', 'sujet': '05_sujet_meca_statique.html'},
     'intro': note('info', 'pose chaque étape sur ta copie avant de saisir le résultat. Les corrigés détaillés et les rédactions modèles sont ouverts : utilise-les pour te corriger, pas pour démarrer.', 'Mode d’emploi'),
     'fig': FIG, 'figq': FIGQ, 'missions': MISSIONS, 'anims': ANIMS, 'figc': FIGC}
