"""Contenu des trois évaluations de mécanique SI (valeurs recalculées, différentes des TP)."""

def ch(lab, rep, u='', pts=1, tol=.01, dec=2):
    return {'lab': lab, 'rep': rep, 'u': u, 'pts': pts, 'tol': tol, 'dec': dec}
def qc(q, bonne, autres, pts=1):
    return {'q': q, 'c': [bonne] + autres, 'r': 0, 'pts': pts}

HAYON = "()=>T2.hayonParams({xP:1.0,xPp:0.6})"
HAYON_RAZ = "()=>T2.hayonParams({xP:0.9,xPp:0.6})"
def fh(ph): return {'fn': 'statique', 'ph': ph, 'H': 520, 'avant': HAYON, 'apres': HAYON_RAZ}

STATIQUE = {
 'cle': 'statique', 'fb': 'meca_statique_si', 'code': 'HAYON24', 'titre': 'Statique — le hayon élévateur',
 'sous': '8 activités sur un hayon de camion : isoler, écrire les moments, tracer le triangle des forces, vérifier le vérin et l’axe.',
 'acts': [
  {'titre': 'Le solide à deux actions', 'max': 2, 'consigne': 'Observe le hayon. Le vérin CD est monté sur deux rotules et son poids est négligé.', 'fig': fh(0),
   'qcm': [qc('Quel solide est soumis à deux actions seulement ?', 'le vérin CD', ['le plateau', 'la charge', 'le châssis']),
           qc('Ces deux actions sont :', 'opposées et portées par la droite CD', ['perpendiculaires à CD', 'verticales', 'de même sens'])],
   'corr': 'Deux rotules, poids négligé : deux actions seulement. À l’équilibre, elles sont opposées et portées par la droite qui joint leurs points d’application : CD.'},
  {'titre': 'Compter les inconnues', 'max': 2, 'consigne': 'On isole le plateau avec sa charge.', 'fig': fh(1),
   'champs': [ch('nombre d’inconnues statiques', 3, '', 1, 0)],
   'qcm': [qc('Le problème plan du plateau est :', 'isostatique : autant d’inconnues que d’équations', ['hyperstatique', 'impossible à résoudre'])],
   'corr': 'Pivot en O : 2 inconnues, la direction et la valeur de l’action. Vérin : direction CD connue, il reste sa valeur. 3 inconnues, 3 équations dans le plan : isostatique.'},
  {'titre': 'Longueur et bras de levier', 'max': 2, 'consigne': 'Calcule la longueur CD. Puis choisis la bonne définition du bras de levier du vérin par rapport à O.', 'fig': fh(0),
   'donnees': ['C (0,10 ; −0,50) m', 'D (0,40 ; 0) m'],
   'champs': [ch('CD', 0.583, 'm', 1, .01, 3)],
   'qcm': [qc('Le bras de levier du vérin par rapport à O est :', 'la distance de O à la droite CD, à l’équerre', ['la distance OD', 'la longueur CD'])],
   'corr': 'De C à D : 0,30 m à l’horizontale, 0,50 m à la verticale. CD = √(0,30² + 0,50²) = 0,583 m. Le bras de levier est la distance la plus courte de O à la droite CD : 0,343 m.'},
  {'titre': 'Effort dans le vérin', 'max': 3, 'consigne': 'Isole le plateau. Calcule le moment des poids en O, puis l’effort F<sub>CD</sub> du vérin.', 'fig': fh(8),
   'donnees': ['P = 4 500 N à 1,00 m de O', 'plateau : 600 N à 0,60 m de O', 'vérin : bras de levier 0,343 m'],
   'champs': [ch('moment des poids', 4860, 'N·m', 1, .005, 0), ch('F<sub>CD</sub>', 14169, 'N', 2, .01, 0)],
   'corr': 'Moments en O : 4 500 × 1,00 + 600 × 0,60 = 4 860 N·m. À l’équilibre : F<sub>CD</sub> × 0,343 = 4 860, donc F<sub>CD</sub> = 14 169 N.'},
  {'titre': 'Action de l’articulation O', 'max': 3, 'consigne': 'On trace le triangle des forces à l’échelle 1 cm pour 2 000 N. Le côté qui le referme mesure 5,1 cm : c’est l’action en O.', 'fig': fh(1),
   'donnees': ['poids réunis : 5 100 N', 'F<sub>CD</sub> = 14 169 N, parallèle à CD', 'échelle : 1 cm pour 2 000 N'],
   'champs': [ch('longueur des poids', 2.55, 'cm', 1, .025, 2), ch('longueur du vérin', 7.08, 'cm', 1, .015, 2), ch('action en O', 10200, 'N', 1, .02, 0)],
   'corr': 'Poids : 5 100 ÷ 2 000 = 2,55 cm. Vérin : 14 169 ÷ 2 000 = 7,1 cm. Action en O : 5,1 × 2 000 = 10 200 N (10 141 N par le calcul exact, valeur utilisée ensuite).'},
  {'titre': 'Résolution graphique', 'max': 2, 'consigne': 'On néglige le poids du plateau : il reste trois actions.', 'fig': fh(0),
   'donnees': ['droite de P : verticale de G', 'droite du vérin : (CD)'],
   'qcm': [qc('Où se trouve le point de concours I ?', 'à l’intersection de la droite CD prolongée et de la verticale de la charge', ['au point O', 'au milieu du plateau']), qc('Trois forces non parallèles en équilibre ont des droites d’action :', 'concourantes en un même point', ['parallèles', 'confondues'])],
   'corr': 'Trois forces non parallèles : droites d’action concourantes. On prolonge CD jusqu’à la verticale de la charge : c’est I. La droite d’action de R<sub>O</sub> est (OI).'},
  {'titre': 'Le vérin convient-il ?', 'max': 3, 'consigne': 'Calcule la surface du piston et la pression nécessaire. Conclus.', 'fig': fh(5),
   'donnees': ['F<sub>CD</sub> = 14 169 N', 'piston : Ø 32 mm', 'pression maximale : 200 bar', '1 MPa = 10 bar'],
   'champs': [ch('S', 804.2, 'mm²', 1, .006, 1), ch('p', 176.2, 'bar', 1, .01, 1)],
   'qcm': [qc('Conclusion :', 'le vérin convient', ['le vérin ne convient pas', 'on ne peut pas conclure'])],
   'corr': 'S = π × 32² / 4 = 804,2 mm². p = 14 169 / 804,2 = 17,62 MPa = 176,2 bar, inférieur à 200 bar : le vérin convient.'},
  {'titre': 'L’axe de l’articulation O', 'max': 3, 'consigne': 'L’axe travaille en cisaillement double. Calcule τ et τ<sub>adm</sub>, puis conclus.', 'fig': fh(6),
   'donnees': ['‖R<sub>O</sub>‖ = 10 141 N', 'axe : d = 12 mm', 'Re = 235 MPa', 's = 3 ; τ<sub>adm</sub> = 0,5 Re / s'],
   'champs': [ch('τ', 44.83, 'MPa', 1, .01), ch('τ<sub>adm</sub>', 39.17, 'MPa', 1, .006)],
   'qcm': [qc('Conclusion :', 'l’axe ne convient pas : il faut un diamètre plus grand', ['l’axe convient', 'l’axe convient de justesse'])],
   'corr': 'Deux sections : S = 2 × π × 12² / 4 = 226,2 mm². τ = 10 141 / 226,2 = 44,8 MPa. τ<sub>adm</sub> = 0,5 × 235 / 3 = 39,2 MPa. τ > τ<sub>adm</sub> : le coefficient de sécurité n’est pas respecté. Il faut un axe plus gros : avec d = 14 mm, τ = 32,9 MPa.'},
 ]}

def fd(ph): return {'fn': 'dynamique', 'ph': ph, 'H': 500}
DYNAMIQUE = {
 'cle': 'dynamique', 'fb': 'meca_dynamique_si', 'code': 'ASCEN37', 'titre': 'Dynamique — l’ascenseur à contrepoids',
 'sous': '8 activités sur un ascenseur : loi de mouvement, PFD sur chaque solide, couple moteur, régime établi et arrêt d’urgence.',
 'acts': [
  {'titre': 'La loi de mouvement', 'max': 2, 'consigne': 'La cabine monte. Elle atteint sa vitesse de croisière avec une accélération constante.', 'fig': fd(0),
   'donnees': ['v = 1,2 m/s atteinte en 2 s'],
   'champs': [ch('a', 0.6, 'm/s²', 1, .01), ch('distance pendant l’accélération', 1.2, 'm', 1, .01)],
   'corr': 'a = Δv / Δt = 1,2 / 2 = 0,6 m/s². Distance = ½ a t² = ½ × 0,6 × 2² = 1,2 m (aire du triangle sous v(t)).'},
  {'titre': 'Tension côté cabine', 'max': 2, 'consigne': 'Isole la cabine pendant l’accélération en montée et écris le PFD sur la verticale.', 'fig': fd(2),
   'donnees': ['m<sub>1</sub> = 1 000 kg', 'a = 0,6 m/s² vers le haut', 'g = 9,81 N/kg'],
   'champs': [ch('T<sub>1</sub>', 10410, 'N', 2, .005, 0)],
   'corr': 'T<sub>1</sub> − m<sub>1</sub>g = m<sub>1</sub>a, donc T<sub>1</sub> = 1 000 × (9,81 + 0,6) = 10 410 N.'},
  {'titre': 'Tension côté contrepoids', 'max': 3, 'consigne': 'Le contrepoids descend avec la même accélération.', 'fig': fd(3),
   'donnees': ['m<sub>2</sub> = 800 kg', 'a = 0,6 m/s² vers le bas'],
   'champs': [ch('T<sub>2</sub>', 7368, 'N', 2, .005, 0)],
   'qcm': [qc('T<sub>2</sub> est plus petit que m<sub>2</sub>g parce que :', 'le contrepoids accélère vers le bas', ['le câble glisse', 'le contrepoids est immobile'])],
   'corr': 'Axe vers le bas : m<sub>2</sub>g − T<sub>2</sub> = m<sub>2</sub>a, T<sub>2</sub> = 800 × (9,81 − 0,6) = 7 368 N. La résultante est dirigée vers le bas : T<sub>2</sub> < m<sub>2</sub>g.'},
  {'titre': 'Couple sur la poulie', 'max': 3, 'consigne': 'Le câble ne glisse pas. Isole la poulie et écris le théorème du moment dynamique.', 'fig': fd(4),
   'donnees': ['R = 0,25 m', 'J<sub>p</sub> = 3 kg·m²', 'T<sub>1</sub> = 10 410 N', 'T<sub>2</sub> = 7 368 N', 'a = 0,6 m/s²'],
   'champs': [ch('ω̇<sub>p</sub>', 2.4, 'rad/s²', 1, .01), ch('C<sub>p</sub>', 767.7, 'N·m', 2, .005, 1)],
   'corr': 'ω̇<sub>p</sub> = a / R = 0,6 / 0,25 = 2,4 rad/s². C<sub>p</sub> = (T<sub>1</sub> − T<sub>2</sub>) R + J<sub>p</sub> ω̇<sub>p</sub> = 3 042 × 0,25 + 3 × 2,4 = 767,7 N·m.'},
  {'titre': 'Le moteur au démarrage', 'max': 3, 'consigne': 'Ramène la vitesse de régime et le couple de démarrage sur l’arbre moteur.', 'fig': fd(0),
   'donnees': ['réducteur 1/30, rendement 0,9', 'J<sub>m</sub> = 0,015 kg·m²', 'v = 1,2 m/s ; R = 0,25 m', 'C<sub>p</sub> = 767,7 N·m ; ω̇<sub>p</sub> = 2,4 rad/s²'],
   'champs': [ch('N<sub>m</sub> en régime établi', 1375, 'tr/min', 1, .006, 0), ch('C<sub>m</sub> au démarrage', 29.51, 'N·m', 2, .015)],
   'corr': 'ω<sub>p</sub> = 1,2 / 0,25 = 4,8 rad/s ; ω<sub>m</sub> = 30 × 4,8 = 144 rad/s ; un tour = 2π rad, donc N<sub>m</sub> = 144 × 60 / 2π = 1 375 tr/min. C<sub>m</sub> = 767,7 / (30 × 0,9) + 0,015 × (30 × 2,4) = 28,43 + 1,08 = 29,5 N·m.'},
  {'titre': 'Montée à vitesse constante', 'max': 2, 'consigne': 'En régime établi, les tensions valent les poids. Calcule le couple et la puissance du moteur.', 'fig': fd(0),
   'donnees': ['m<sub>1</sub> = 1 000 kg ; m<sub>2</sub> = 800 kg', 'R = 0,25 m', 'réducteur 1/30, rendement 0,9', 'ω<sub>m</sub> = 144 rad/s'],
   'champs': [ch('C<sub>m</sub>', 18.17, 'N·m', 1, .01), ch('P<sub>m</sub>', 2616, 'W', 1, .01, 0)],
   'corr': 'C<sub>m</sub> = (1 000 − 800) × 9,81 × 0,25 / (30 × 0,9) = 18,17 N·m. P<sub>m</sub> = 18,17 × 144 = 2 616 W.'},
  {'titre': 'Radians et notations', 'max': 2, 'consigne': 'Deux questions de cours sur la rotation.', 'fig': {'fn': 'radian', 'ph': 1, 'H': 500, 'T': 6},
   'qcm': [qc('Un tour de poulie correspond à un angle de :', '2π rad', ['π rad', '1 rad', '60 rad']),
           qc('L’accélération angulaire de la poulie se note :', 'ω̇ (ou α), en rad/s²', ['a, en m/s²', 'ω, en rad/s', 'v, en m/s'])],
   'corr': 'Le périmètre 2πR contient 2π rayons : un tour = 2π rad. a désigne l’accélération linéaire du câble (m/s²) ; l’accélération angulaire s’écrit ω̇ = dω/dt ou α (rad/s²), avec a = R ω̇.'},
  {'titre': 'L’arrêt d’urgence', 'max': 3, 'consigne': 'La cabine descend à 1,2 m/s. Le frein l’arrête en 0,4 s avec une décélération constante.', 'fig': fd(0),
   'donnees': ['m<sub>1</sub> = 1 000 kg', 'g = 9,81 N/kg'],
   'champs': [ch('décélération', 3, 'm/s²', 1, .01), ch('distance d’arrêt', 0.24, 'm', 1, .02), ch('T<sub>1</sub> pendant le freinage', 12810, 'N', 1, .005, 0)],
   'corr': 'Décélération = 1,2 / 0,4 = 3 m/s². Distance = v² / (2a) = 1,44 / 6 = 0,24 m. La cabine ralentit en descendant : accélération vers le haut, T<sub>1</sub> = 1 000 × (9,81 + 3) = 12 810 N.'},
 ]}

POMPE = "()=>T2.pompeParams({R:35,L:120,N:1200,D:45})"
POMPE_RAZ = "()=>T2.pompeParams({R:30,L:105,N:900,D:40})"
def fc(ph): return {'fn': 'cinematique', 'ph': ph, 'H': 500, 'avant': POMPE, 'apres': POMPE_RAZ}
CINEMATIQUE = {
 'cle': 'cinematique', 'fb': 'meca_cinematique_si', 'code': 'POMPE58', 'titre': 'Cinématique — la pompe à piston',
 'sous': '8 activités sur une pompe bielle-manivelle : course, vitesses, loi entrée-sortie, équiprojectivité et CIR.',
 'acts': [
  {'titre': 'Course et cylindrée', 'max': 2, 'consigne': 'Détermine la course du piston et le volume balayé par tour.', 'fig': fc(1),
   'donnees': ['R = 35 mm', 'L = 120 mm', 'alésage D = 45 mm'],
   'champs': [ch('course', 70, 'mm', 1, .005, 0), ch('cylindrée', 111.3, 'cm³', 1, .01, 1)],
   'corr': 'Course = (R + L) − (L − R) = 2R = 70 mm. V = π D² / 4 × course = π × 45² / 4 × 70 = 111 330 mm³ = 111,3 cm³.'},
  {'titre': 'Vitesse du maneton', 'max': 2, 'consigne': 'Calcule la vitesse angulaire du vilebrequin, puis la vitesse du point A.', 'fig': fc(0),
   'donnees': ['N = 1 200 tr/min', 'R = 35 mm'],
   'champs': [ch('ω', 125.66, 'rad/s', 1, .005), ch('V<sub>A</sub>', 4.398, 'm/s', 1, .01, 3)],
   'corr': 'Un tour = 2π rad : ω = 2π × 1 200 / 60 = 125,66 rad/s. V<sub>A</sub> = R ω = 0,035 × 125,66 = 4,40 m/s.'},
  {'titre': 'Débit théorique', 'max': 2, 'consigne': 'La pompe refoule sa cylindrée à chaque tour.', 'fig': fc(0),
   'donnees': ['V = 111,3 cm³', 'N = 1 200 tr/min'],
   'champs': [ch('Q<sub>v</sub>', 133.6, 'L/min', 2, .01, 1)],
   'corr': 'Q<sub>v</sub> = 111,3 cm³ × 1 200 = 133 600 cm³/min = 133,6 L/min.'},
  {'titre': 'Loi entrée-sortie', 'max': 3, 'consigne': 'x<sub>B</sub> = R cos θ + √(L² − R² sin² θ). Calcule les positions du piston.', 'fig': fc(2),
   'donnees': ['R = 35 mm', 'L = 120 mm'],
   'champs': [ch('x<sub>B</sub> au point mort haut (θ = 0)', 155, 'mm', 1, .003, 0), ch('x<sub>B</sub> à θ = 90°', 114.78, 'mm', 1, .003), ch('déplacement depuis le PMH', 40.22, 'mm', 1, .006)],
   'corr': 'θ = 0 : x<sub>B</sub> = R + L = 155 mm. θ = 90° : x<sub>B</sub> = √(120² − 35²) = 114,78 mm. Déplacement : 40,22 mm, plus que la moitié de la course (35 mm).'},
  {'titre': 'Un instant particulier', 'max': 2, 'consigne': 'θ = 90° : OA est vertical, V<sub>A</sub> est horizontale, le piston se déplace horizontalement.', 'fig': fc(2),
   'qcm': [qc('À cet instant, la bielle :', 'est en translation instantanée', ['tourne autour de B', 'est immobile'])],
   'champs': [ch('V<sub>B</sub> à θ = 90°', 4.398, 'm/s', 1, .01, 3)],
   'corr': 'Les perpendiculaires aux vitesses en A et en B sont parallèles : CIR à l’infini, translation instantanée. Tous les points ont la même vitesse : V<sub>B</sub> = V<sub>A</sub> = 4,40 m/s.'},
  {'titre': 'Équiprojectivité à θ = 60°', 'max': 3, 'consigne': 'Calcule x<sub>B</sub>, puis applique l’équiprojectivité entre A et B.', 'fig': fc(4),
   'donnees': ['V<sub>A</sub> = 4,398 m/s', '(V<sub>A</sub>, AB) = 15,37° ; cos = 0,9642', '(V<sub>B</sub>, AB) = 14,63° ; cos = 0,9676'],
   'champs': [ch('x<sub>B</sub> à θ = 60°', 133.61, 'mm', 1, .003), ch('V<sub>B</sub>', 4.383, 'm/s', 2, .0025, 3)],
   'corr': 'x<sub>B</sub> = 35 cos 60° + √(120² − (35 sin 60°)²) = 17,5 + 116,11 = 133,61 mm. A et B sont sur la bielle : V<sub>A</sub> cos 15,37° = V<sub>B</sub> cos 14,63°, V<sub>B</sub> = 4,398 × 0,9642 / 0,9676 = 4,38 m/s.'},
  {'titre': 'Centre instantané de rotation', 'max': 3, 'consigne': 'À θ = 60°, I est à l’intersection de (OA) et de la perpendiculaire à V<sub>B</sub> en B.', 'fig': fc(4),
   'donnees': ['x<sub>I</sub> = 133,61 mm', 'y<sub>I</sub> = 231,42 mm', 'R = 35 mm', 'V<sub>A</sub> = 4,398 m/s'],
   'champs': [ch('IA', 232.2, 'mm', 1, .005, 1), ch('ω<sub>bielle</sub>', 18.94, 'rad/s', 1, .01), ch('V<sub>B</sub> = ω × IB', 4.383, 'm/s', 1, .0025, 3)],
   'corr': 'OI = √(133,61² + 231,42²) = 267,2 mm ; I est au-delà de A sur (OA) : IA = 267,2 − 35 = 232,2 mm. ω = 4,398 / 0,2322 = 18,94 rad/s. V<sub>B</sub> = 18,94 × 0,2314 = 4,38 m/s.'},
  {'titre': 'Vitesse moyenne du piston', 'max': 3, 'consigne': 'Le piston fait un aller-retour par tour.', 'fig': fc(0),
   'donnees': ['course = 70 mm', 'N = 1 200 tr/min'],
   'champs': [ch('V<sub>moy</sub>', 2.8, 'm/s', 1, .01)],
   'qcm': [qc('La vitesse maximale du piston est atteinte :', 'un peu avant θ = 90°', ['exactement à θ = 90°', 'au point mort haut']),
           qc('En un tour de vilebrequin, l’angle parcouru vaut :', '2π rad', ['π rad', '360 rad'])],
   'corr': 'Par tour : 2 × 70 = 140 mm ; 20 tr/s : V<sub>moy</sub> = 0,140 × 20 = 2,8 m/s. L’obliquité de la bielle place le maximum un peu avant 90°. Un tour = 2π rad = 360°.'},
 ]}

EVALS = [STATIQUE, DYNAMIQUE, CINEMATIQUE]
