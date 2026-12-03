from aides import note, fbloc, etapes, fr, fig_cfg, anim_cfg, figc, copie

FIG = fig_cfg('dynamique', 8, 960, 500)
FIGQ = fig_cfg('dynamique', 8, 960, 500, True)
QA = lambda q, bons, mauvais, cols=None: {'q': q, **({'cols': cols} if cols else {}), 'c': [(b, True) for b in bons] + [(m, False) for m in mauvais]}

MISSIONS = [
 {'id': 'D1', 'fig': 1, 'leg': 'Loi de vitesse en trapèze', 'q': 'Cinématique', 'titre': 'La loi de mouvement',
  'enonce': 'La cabine monte de 10 m : accélération jusqu’à 1 m/s en 2 s, vitesse constante, puis freinage symétrique.',
  'champs': [('a', 0.5, 'm/s²', .005), ('distance pendant l’accélération', 1, 'm', .005), ('durée totale de la montée', 12, 's', .005)],
  'mini_titre': 'mouvement uniformément varié', 'mini': fbloc('v = a t&emsp;x = ' + fr('1', '2') + ' a t²&emsp;distance = aire sous v(t)', 'Phase d’accélération constante'),
  'reso': etapes([
    'a = Δv / Δt = 1 / 2 = <b>0,5 m/s²</b>.',
    'Distance d’accélération : ½ × 0,5 × 2² = <b>1 m</b> (aire du triangle sous la courbe).',
    'Le freinage est symétrique : 1 m en 2 s. Il reste 10 − 2 = 8 m à 1 m/s, soit 8 s.',
    'Durée totale : 2 + 8 + 2 = <b>12 s</b>.']) + figc('fcD1'),
  'copie': copie('Phase 1 : a = 0,5 m/s², d<sub>1</sub> = ½ a t² = 1 m. Phase 3 identique. Phase 2 : 8 m à 1 m/s, 8 s. Durée : 12 s.')},

 {'id': 'D2', 'fig': 2, 'leg': 'Cabine isolée pendant l’accélération', 'q': 'PFD', 'titre': 'Tension du câble côté cabine',
  'enonce': 'Isole la cabine pendant la phase d’accélération en montée. Écris le PFD sur la verticale.',
  'donnees': ['m₁ = 900 kg', 'a = 0,5 m/s² vers le haut', 'g = 9,81 N/kg'],
  'champs': [('T_1', 9279, 'N', .004)],
  'mini_titre': 'principe fondamental de la dynamique', 'mini': '<div id="mD2"></div>',
  'reso': etapes([
    'Actions extérieures sur la cabine : tension T<sub>1</sub> vers le haut, poids m<sub>1</sub>g vers le bas.',
    'Axe vertical orienté vers le haut : T<sub>1</sub> − m<sub>1</sub>g = m<sub>1</sub>a.',
    'T<sub>1</sub> = m<sub>1</sub>(g + a) = 900 × 10,31 = <b>9 279 N</b>.',
    'Le câble tire plus que le poids : c’est ce surplus qui accélère la cabine.']),
  'copie': copie('Cabine isolée, PFD en projection sur y (vers le haut) : T<sub>1</sub> − m<sub>1</sub>g = m<sub>1</sub>a ⇒ T<sub>1</sub> = m<sub>1</sub>(g + a) = 9 279 N.')},

 {'id': 'D3', 'fig': 3, 'leg': 'Contrepoids isolé', 'q': 'PFD', 'titre': 'Tension du câble côté contrepoids',
  'enonce': 'Pendant ce temps, le contrepoids descend avec la même accélération. Calcule T<sub>2</sub>.',
  'donnees': ['m₂ = 700 kg', 'a = 0,5 m/s² vers le bas'],
  'champs': [('T_2', 6517, 'N', .004)],
  'qcm': QA('Pourquoi T₂ est-il plus petit que m₂g ?', ['le contrepoids accélère vers le bas : son poids l’emporte sur la tension'], ['le câble glisse sur la poulie', 'le contrepoids est plus léger que la cabine']),
  'reso': etapes([
    'On oriente l’axe dans le sens du mouvement du contrepoids : vers le bas.',
    'm<sub>2</sub>g − T<sub>2</sub> = m<sub>2</sub>a, donc T<sub>2</sub> = m<sub>2</sub>(g − a) = 700 × 9,31 = <b>6 517 N</b>.',
    'Le contrepoids accélère vers le bas : la résultante est dirigée vers le bas, donc T<sub>2</sub> < m<sub>2</sub>g = 6 867 N.']) + note('piege', 'les deux brins n’ont pas la même tension pendant l’accélération : écrire T<sub>1</sub> = T<sub>2</sub> revient à oublier l’inertie de la poulie et des masses.'),
  'copie': copie('Contrepoids isolé, axe vers le bas : m<sub>2</sub>g − T<sub>2</sub> = m<sub>2</sub>a ⇒ T<sub>2</sub> = m<sub>2</sub>(g − a) = 6 517 N.')},

 {'id': 'D4', 'fig': 4, 'leg': 'Poulie motrice isolée', 'q': 'PFD', 'titre': 'Couple sur la poulie',
  'enonce': 'Isole la poulie motrice et écris le théorème du moment dynamique sur son axe.',
  'donnees': ['R = 0,30 m', 'J_p = 4 kg·m²', 'T₁ = 9 279 N ; T₂ = 6 517 N'],
  'champs': [('ω̇_p', 1.667, 'rad/s²', .005), ('C_p', 835.3, 'N·m', .005)],
  'mini_titre': 'rotation autour d’un axe fixe', 'mini': '<div id="mD4"></div>',
  'reso': etapes([
    'Le câble ne glisse pas : ω̇<sub>p</sub> = a / R = 0,5 / 0,30 = <b>1,667 rad/s²</b>.',
    'Moments sur l’axe, sens de la montée positif : C<sub>p</sub> + T<sub>2</sub>R − T<sub>1</sub>R = J<sub>p</sub> ω̇<sub>p</sub>.',
    'C<sub>p</sub> = (T<sub>1</sub> − T<sub>2</sub>)R + J<sub>p</sub>ω̇<sub>p</sub> = 2 762 × 0,30 + 4 × 1,667 = 828,6 + 6,7 = <b>835,3 N·m</b>.',
    'L’inertie propre de la poulie ne pèse que 1 % : ce sont les masses qui coûtent cher.']) + figc('fcD4') + note('piege', 'ne note pas a l’accélération angulaire. a est l’accélération linéaire du câble (m/s²). L’accélération angulaire s’écrit ω̇ = dω/dt, ou α (rad/s²). Le lien : a = R ω̇.', 'Notation'),
  'copie': copie('Poulie isolée, TMD sur son axe : C<sub>p</sub> − (T<sub>1</sub> − T<sub>2</sub>)R = J<sub>p</sub> a/R',
                 '⇒ C<sub>p</sub> = 2 762 × 0,30 + 4 × 1,667 = 835 N·m.')},

 {'id': 'D5', 'fig': 5, 'leg': 'Chaîne de transmission', 'q': 'Motorisation', 'titre': 'Vitesse et couple moteur au démarrage',
  'enonce': 'Ramène la vitesse et le couple sur l’arbre moteur, en tenant compte du rendement et de l’inertie du moteur.',
  'donnees': ['réducteur 1/40 ; η = 0,85', 'J_m = 0,02 kg·m²', 'v = 1 m/s ; R = 0,30 m'],
  'champs': [('N_m en régime établi', 1273, 'tr/min', .005), ('C_m au démarrage', 25.9, 'N·m', .006)],
  'mini_titre': 'radians, tours et vitesses', 'mini': '<div id="mD5"></div>',
  'reso': etapes([
    'ω<sub>p</sub> = v / R = 3,33 rad/s ; ω<sub>m</sub> = 40 × 3,33 = 133,3 rad/s.',
    'Un tour = 2π rad : N<sub>m</sub> = 133,3 / 2π = 21,2 tr/s, soit × 60 = <b>1 273 tr/min</b>.',
    'Couple que le réducteur doit fournir à la poulie, ramené au moteur : C<sub>p</sub> / (40 × η) = 835,3 / 34 = 24,57 N·m.',
    'Le rotor doit aussi s’accélérer lui-même : J<sub>m</sub> × ω̇<sub>m</sub> = 0,02 × (40 × 1,667) = 1,33 N·m.',
    'C<sub>m</sub> = 24,57 + 1,33 = <b>25,9 N·m</b>.']) + figc('fcD5') + note('astuce', 'le rendement divise le couple demandé côté charge. Le multiplier est l’erreur la plus fréquente relevée par le jury.', 'Ce que le correcteur attend'),
  'copie': copie('ω<sub>m</sub> = 40 v/R = 133 rad/s (1 273 tr/min).',
                 'C<sub>m</sub> = C<sub>p</sub>/(k⁻¹ η) + J<sub>m</sub> ω̇<sub>m</sub> = 835,3/34 + 0,02 × 66,7 = 25,9 N·m.')},

 {'id': 'D6', 'fig': 0, 'leg': 'Montée à vitesse constante', 'q': 'Motorisation', 'titre': 'Régime établi',
  'enonce': 'À vitesse constante, les tensions valent les poids. Calcule le couple moteur et la puissance utile au moteur.',
  'champs': [('C_m', 17.31, 'N·m', .006), ('P_m', 2308, 'W', .006)],
  'reso': etapes([
    'a = 0 : T<sub>1</sub> = m<sub>1</sub>g = 8 829 N ; T<sub>2</sub> = m<sub>2</sub>g = 6 867 N.',
    'C<sub>p</sub> = (8 829 − 6 867) × 0,30 = 588,6 N·m.',
    'C<sub>m</sub> = 588,6 / 34 = <b>17,31 N·m</b>.',
    'P<sub>m</sub> = C<sub>m</sub> ω<sub>m</sub> = 17,31 × 133,3 = <b>2 308 W</b>.',
    'Vérification énergétique : (m<sub>1</sub> − m<sub>2</sub>) g v / η = 1 962 × 1 / 0,85 = 2 308 W.']),
  'copie': copie('Régime établi : C<sub>m</sub> = (m<sub>1</sub> − m<sub>2</sub>) g R / (40 η) = 17,3 N·m ; P<sub>m</sub> = C<sub>m</sub> ω<sub>m</sub> = 2,31 kW.')},

 {'id': 'D7', 'fig': 0, 'leg': 'Le rôle du contrepoids', 'q': 'Analyse', 'titre': 'Et sans contrepoids ?',
  'enonce': 'Refais le calcul du régime établi sans contrepoids. Compare.',
  'champs': [('C_m sans contrepoids', 77.9, 'N·m', .006), ('rapport des couples', 4.5, '', .01)],
  'qcm': QA('Le contrepoids sert surtout à :', ['réduire le couple et la puissance du moteur'], ['freiner la cabine', 'augmenter la vitesse maximale', 'guider la cabine']),
  'reso': etapes([
    'Sans contrepoids : C<sub>m</sub> = 900 × 9,81 × 0,30 / 34 = <b>77,9 N·m</b>.',
    'Rapport : 77,9 / 17,31 = <b>4,5</b>. La puissance passe de 2,3 kW à 10,4 kW.',
    'Le contrepoids équilibre la cabine et une partie de la charge : le moteur ne soulève plus que la différence.']),
  'copie': copie('Sans contrepoids, C<sub>m</sub> = 77,9 N·m, soit 4,5 fois plus : le contrepoids permet un moteur 4,5 fois moins puissant.')},

 {'id': 'D8', 'fig': 0, 'leg': 'Contributions à l’inertie équivalente', 'q': 'Inertie', 'titre': 'Inertie équivalente sur l’arbre moteur',
  'enonce': 'Ramène toutes les inerties sur l’arbre moteur (rendement ignoré pour ce calcul).',
  'donnees': ['J_m = 0,02 kg·m²', 'J_p = 4 kg·m²', 'm₁ + m₂ = 1 600 kg', 'R = 0,30 m ; rapport 1/40'],
  'champs': [('J_éq', 0.1125, 'kg·m²', .006)],
  'qcm': QA('Quelle part pèse le plus ?', ['les masses en translation'], ['le rotor du moteur', 'la poulie']),
  'mini_titre': 'énergie cinétique et inertie ramenée', 'mini': fbloc('½ J<sub>éq</sub> ω<sub>m</sub>² = ½ J<sub>m</sub> ω<sub>m</sub>² + ½ J<sub>p</sub> ω<sub>p</sub>² + ½ (m<sub>1</sub> + m<sub>2</sub>) v²', 'On écrit que l’énergie cinétique totale est la même'),
  'reso': etapes([
    'On égale les énergies cinétiques, avec ω<sub>p</sub> = ω<sub>m</sub> / 40 et v = R ω<sub>m</sub> / 40.',
    'J<sub>éq</sub> = J<sub>m</sub> + J<sub>p</sub> / 40² + (m<sub>1</sub> + m<sub>2</sub>)(R / 40)².',
    '= 0,02 + 4 / 1 600 + 1 600 × (0,0075)² = 0,02 + 0,0025 + 0,09 = <b>0,1125 kg·m²</b>.',
    'Vérification : J<sub>éq</sub> × ω̇<sub>m</sub> = 0,1125 × 66,7 = 7,5 N·m, couple d’accélération à ajouter au régime établi (hors rendement).']) + figc('fcD8'),
  'copie': copie('E<sub>c</sub> = ½ J<sub>éq</sub> ω<sub>m</sub>² ⇒ J<sub>éq</sub> = J<sub>m</sub> + J<sub>p</sub>k² + (m<sub>1</sub>+m<sub>2</sub>)(Rk)² = 0,1125 kg·m², avec k = 1/40.')},

 {'id': 'D9', 'fig': 7, 'leg': 'Arrêt d’urgence en descente', 'q': 'Sécurité', 'titre': 'L’arrêt d’urgence',
  'enonce': 'La cabine descend à 1 m/s. Le frein l’arrête en 0,5 s. Calcule la distance d’arrêt et la tension du câble côté cabine.',
  'champs': [('distance d’arrêt', 0.25, 'm', .01), ('T_1 pendant le freinage', 10629, 'N', .005)],
  'reso': etapes([
    'Décélération : 1 / 0,5 = 2 m/s². Distance = v² / (2a) = 1 / 4 = <b>0,25 m</b>.',
    'La cabine descend en ralentissant : son accélération est dirigée <b>vers le haut</b>, de 2 m/s².',
    'T<sub>1</sub> − m<sub>1</sub>g = m<sub>1</sub> × 2, donc T<sub>1</sub> = 900 × 11,81 = <b>10 629 N</b>.',
    'C’est la tension la plus forte du cycle : c’est elle qui dimensionne le câble.']) + figc('fcD9'),
  'copie': copie('d = v²/(2a) = 0,25 m. Accélération vers le haut pendant le freinage : T<sub>1</sub> = m<sub>1</sub>(g + 2) = 10,6 kN, cas dimensionnant du câble.')},

 {'id': 'D10', 'fig': 0, 'leg': 'Chaîne de puissance', 'q': 'Pédagogie', 'titre': 'Exploitation pédagogique', 'prof': True,
  'enonce': 'Tu construis une séance de terminale STI2D sur le choix d’une motorisation à partir de cet ascenseur.',
  'qcm': QA('Quelle démarche proposer aux élèves ?', ['comparer le couple calculé avec et sans contrepoids, puis choisir un moteur au catalogue'], ['apprendre par cœur la formule de l’inertie équivalente', 'mesurer la masse de la cabine', 'calculer seulement la vitesse de la cabine']),
  'qcms': [QA('Quel critère d’évaluation est observable ?', ['le moteur choisi fournit le couple de démarrage avec une marge justifiée'], ['l’élève a bien participé', 'le compte rendu est long'])],
  'reso': etapes([
    'La comparaison avec et sans contrepoids donne du sens au calcul : elle justifie un choix de conception.',
    'Le choix au catalogue mobilise le couple de démarrage, la vitesse et la puissance.',
    'Un critère observable : le moteur retenu couvre le couple maximal avec une marge argumentée.']) + note('astuce', 'précise toujours ce que fait l’élève, ce qu’il produit et comment tu évalues.', 'Ce que le correcteur attend'),
  'copie': copie('Activité : à partir du dossier de l’ascenseur, les élèves calculent C<sub>m</sub> avec et sans contrepoids, puis choisissent un moteur.',
                 'Critère : couple de démarrage couvert avec une marge justifiée.')},
]

ANIMS = {
 'mD2': anim_cfg('dynamique', [(2, 'On isole la cabine : tension du câble et poids.', 4), (2, 'Axe orienté vers le haut, dans le sens de l’accélération.', 4), (3, 'Même méthode pour le contrepoids, axe vers le bas.', 4)]),
 'mD5': anim_cfg('radian', [(1, 'Un tour = 2π rad : le périmètre contient 2π rayons.', 5), (2, 'ω (rad/s) = 2π × N (tr/min) / 60.', 4), (3, 'Câble sans glissement : v = R ω et a = R ω̇.', 5)]),
 'mD4': anim_cfg('dynamique', [(4, 'Poulie isolée : deux tensions et le couple du réducteur.', 4), (4, 'Somme des moments = J × ω̇, accélération angulaire en rad/s².', 4), (5, 'Le couple remonte au moteur, divisé par le rapport et le rendement.', 4)]),
}
FIGC = [('fcD1', 1, 'Aire sous la courbe = distance'), ('fcD4', 4, 'Moments sur l’axe de la poulie'), ('fcD5', 5, 'Couple ramené au moteur'),
        ('fcD8', 6, 'Inertie équivalente'), ('fcD9', 7, 'Freinage en descente')]

S = {'k': 'dynamique', 'fichier': '02b_tp_meca_dynamique.html', 'court': 'Dynamique', 'couleurs': ('#b45309', '#7c2d12', '#ffedd5'),
     'titre': 'TP 2 — L’ascenseur à contrepoids',
     'sous': 'Un sujet complet sur un seul support : loi de mouvement, PFD sur chaque solide, couple de démarrage, rendement, régime établi, inertie équivalente et arrêt d’urgence.',
     'liens': {'cours': '01_cours_meca_dynamique.html', 'tp1': '02_tp_meca_dynamique.html', 'sujet': '05_sujet_meca_dynamique.html'},
     'intro': note('info', 'isole un solide à la fois et oriente ton axe dans le sens du mouvement. Les corrigés et rédactions modèles sont ouverts : utilise-les pour te corriger.', 'Mode d’emploi'),
     'fig': FIG, 'figq': FIGQ, 'missions': MISSIONS, 'anims': ANIMS, 'figc': FIGC}
