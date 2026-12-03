from aides import note, fbloc, etapes, fr, fig_cfg, anim_cfg, figc, copie

FIG = fig_cfg('cinematique', 8, 960, 500)
FIGQ = fig_cfg('cinematique', 8, 960, 500, True)
QA = lambda q, bons, mauvais, cols=None: {'q': q, **({'cols': cols} if cols else {}), 'c': [(b, True) for b in bons] + [(m, False) for m in mauvais]}

MISSIONS = [
 {'id': 'C1', 'fig': 1, 'leg': 'Points morts haut et bas', 'q': 'Géométrie', 'titre': 'Course et cylindrée',
  'enonce': 'Détermine la course du piston, puis le volume balayé à chaque tour.',
  'donnees': ['R = 30 mm', 'L = 105 mm', 'alésage D = 40 mm'],
  'champs': [('course', 60, 'mm', .002), ('cylindrée', 75.4, 'cm³', .005)],
  'reso': etapes([
    'Au point mort haut, B est à R + L = 135 mm de O ; au point mort bas, à L − R = 75 mm.',
    'Course = 135 − 75 = <b>60 mm</b> = 2R. La longueur de bielle n’intervient pas.',
    'V = π D² / 4 × course = π × 40² / 4 × 60 = 75 398 mm³ = <b>75,4 cm³</b>.']) + figc('fcC1'),
  'copie': copie('Course = (R + L) − (L − R) = 2R = 60 mm. V = π D²/4 × 2R = 75,4 cm³.')},

 {'id': 'C2', 'fig': 0, 'leg': 'Le maneton A décrit un cercle', 'q': 'Vitesse', 'titre': 'Vitesse du maneton',
  'enonce': 'Le vilebrequin tourne à 900 tr/min. Calcule ω, puis la vitesse du point A.',
  'champs': [('ω', 94.25, 'rad/s', .004), ('V_A', 2.827, 'm/s', .005)],
  'qcms': [QA('Le vecteur V_A est :', ['perpendiculaire à OA'], ['porté par OA', 'porté par AB', 'horizontal en permanence'])],
  'mini_titre': 'pourquoi un tour vaut 2π rad', 'mini': '<div id="mC2"></div>' + fbloc('ω = ' + fr('2π N', '60') + '&emsp;V<sub>A</sub> = R ω&emsp;V<sub>A</sub> ⊥ OA', 'Point d’un solide en rotation'),
  'reso': etapes([
    'Un tour = 2π rad : le périmètre 2πR contient 2π fois le rayon, et un angle en radians vaut arc ÷ rayon.',
    'N = 900 tr/min = 15 tr/s, donc ω = 2π × 900 / 60 = <b>94,25 rad/s</b>.',
    'A décrit un cercle de centre O : V<sub>A</sub> = R ω = 0,030 × 94,25 = <b>2,83 m/s</b>.',
    'Le vecteur est tangent au cercle, donc perpendiculaire à OA.']),
  'copie': copie('ω = 2πN/60 = 94,2 rad/s. A ∈ 1 en rotation d’axe (O, z) : V<sub>A,1/0</sub> = R ω = 2,83 m/s, ⊥ OA.')},

 {'id': 'C3', 'fig': 1, 'leg': 'Un aller-retour par tour', 'q': 'Débit', 'titre': 'Débit théorique de la pompe',
  'enonce': 'La pompe refoule la cylindrée à chaque tour. Calcule son débit théorique.',
  'champs': [('Q_v', 67.86, 'L/min', .005)],
  'qcm': QA('Le débit réel sera :', ['plus faible, à cause des fuites et du remplissage incomplet'], ['plus fort', 'identique']),
  'reso': etapes([
    'Q<sub>v</sub> = V × N = 75,4 cm³ × 900 tr/min = 67 858 cm³/min.',
    '1 L = 1 000 cm³ : Q<sub>v</sub> = <b>67,9 L/min</b>.',
    'Le rendement volumétrique (fuites, clapets) réduit le débit réel.']),
  'copie': copie('Q<sub>v</sub> = V N = 75,4 × 900 = 6,79·10⁴ cm³/min = 67,9 L/min (débit théorique).')},

 {'id': 'C4', 'fig': 2, 'leg': 'Position du piston à θ = 90°', 'q': 'Loi E/S', 'titre': 'Loi entrée-sortie',
  'enonce': 'Écris x<sub>B</sub>(θ) par fermeture géométrique. Calcule x<sub>B</sub> à θ = 90°, puis le déplacement depuis le point mort haut.',
  'champs': [('x_B (θ = 90°)', 100.62, 'mm', .002), ('déplacement depuis le PMH', 34.38, 'mm', .005)],
  'qcm': QA('À un quart de tour, le piston a parcouru :', ['plus de la moitié de la course'], ['exactement la moitié de la course', 'moins de la moitié de la course']),
  'mini_titre': 'fermeture géométrique', 'mini': '<div id="mC4"></div>',
  'reso': etapes([
    'Fermeture : OA + AB = OB. Sur y : R sin θ − L sin β = 0. Sur x : x<sub>B</sub> = R cos θ + L cos β.',
    'D’où <b>x<sub>B</sub> = R cos θ + √(L² − R² sin² θ)</b>.',
    'À θ = 90° : x<sub>B</sub> = 0 + √(105² − 30²) = √13 500 = <b>100,62 mm</b>.',
    'Déplacement : 135 − 100,62 = <b>34,38 mm</b>, plus que 30 mm : l’obliquité de la bielle décale le mouvement.']) + figc('fcC4'),
  'copie': copie('Fermeture géométrique OA + AB + BO = 0 :',
                 'x<sub>B</sub>(θ) = R cos θ + √(L² − R² sin² θ) ; x<sub>B</sub>(90°) = 100,6 mm ; déplacement 34,4 mm > R.')},

 {'id': 'C5', 'fig': 0, 'leg': 'θ = 90° : V_A et V_B', 'q': 'CIR', 'titre': 'Un instant particulier',
  'enonce': 'À θ = 90°, trace les perpendiculaires aux vitesses en A et en B. Que remarques-tu ? Donne V<sub>B</sub>.',
  'champs': [('V_B (θ = 90°)', 2.827, 'm/s', .006)],
  'qcm': QA('À cet instant, la bielle :', ['est en translation instantanée'], ['est en rotation autour de B', 'est immobile']),
  'reso': etapes([
    'À θ = 90°, OA est vertical : V<sub>A</sub> est horizontale.',
    'V<sub>B</sub> est horizontale (piston guidé). Les perpendiculaires en A et en B sont deux verticales : parallèles.',
    'Le CIR de la bielle est rejeté à l’infini : la bielle est en <b>translation instantanée</b>.',
    'Tous ses points ont la même vitesse : V<sub>B</sub> = V<sub>A</sub> = <b>2,83 m/s</b>.']) + figc('fcC5'),
  'copie': copie('À θ = 90°, les normales à V<sub>A</sub> et V<sub>B</sub> sont parallèles : I<sub>2/0</sub> à l’infini, mouvement 2/0 de translation instantanée,',
                 'd’où V<sub>B</sub> = V<sub>A</sub> = 2,83 m/s.')},

 {'id': 'C6', 'fig': 4, 'leg': 'Position à θ = 60°', 'q': 'Loi E/S', 'titre': 'Position à θ = 60°',
  'enonce': 'Calcule x<sub>B</sub> pour θ = 60°.',
  'champs': [('x_B (θ = 60°)', 116.73, 'mm', .002)],
  'reso': etapes([
    'R cos 60° = 15 mm ; R sin 60° = 25,98 mm.',
    'x<sub>B</sub> = 15 + √(105² − 25,98²) = 15 + √10 350 = 15 + 101,73 = <b>116,73 mm</b>.']),
  'copie': copie('x<sub>B</sub>(60°) = 30 cos 60° + √(105² − 30² sin² 60°) = 116,7 mm.')},

 {'id': 'C7', 'fig': 5, 'leg': 'Équiprojectivité à θ = 60°', 'q': 'Graphique', 'titre': 'Équiprojectivité',
  'enonce': 'Les angles sont mesurés sur le tracé. Applique l’équiprojectivité entre A et B pour trouver V<sub>B</sub>.',
  'donnees': ['(V_A, AB) = 15,67°', '(V_B, AB) = 14,33°', 'cos 15,67° = 0,9628', 'cos 14,33° = 0,9689'],
  'champs': [('V_B (θ = 60°)', 2.81, 'm/s', .006)],
  'mini_titre': 'le champ des vitesses d’un solide', 'mini': '<div id="mC7"></div>',
  'reso': etapes([
    'A et B sont deux points de la bielle : leurs vitesses ont la même projection sur AB.',
    'V<sub>A</sub> cos 15,67° = V<sub>B</sub> cos 14,33°.',
    'V<sub>B</sub> = 2,827 × 0,9628 / 0,9689 = <b>2,81 m/s</b>.',
    'Sur le tracé : on reporte la projection de V<sub>A</sub> en B, puis on remonte perpendiculairement à AB jusqu’à l’axe du piston.']) + figc('fcC7') + note('piege', 'on applique l’équiprojectivité entre deux points du <b>même solide</b>. O et B ne conviennent pas : ils n’appartiennent pas au même solide.'),
  'copie': copie('A, B ∈ 2 : V<sub>A,2/0</sub> · AB = V<sub>B,2/0</sub> · AB ⇒ V<sub>B</sub> = V<sub>A</sub> cos 15,67° / cos 14,33° = 2,81 m/s.')},

 {'id': 'C8', 'fig': 6, 'leg': 'Centre instantané de rotation de la bielle', 'q': 'CIR', 'titre': 'Centre instantané de rotation',
  'enonce': 'À θ = 60°, I est à l’intersection de (OA) et de la perpendiculaire à V<sub>B</sub> en B. Calcule IA, la vitesse angulaire de la bielle, puis V<sub>B</sub>.',
  'donnees': ['x_I = x_B = 116,73 mm', 'y_I = x_B × tan 60°'],
  'champs': [('IA', 203.5, 'mm', .004), ('ω_bielle', 13.9, 'rad/s', .006), ('V_B', 2.81, 'm/s', .006)],
  'reso': etapes([
    'y<sub>I</sub> = 116,73 × tan 60° = 202,19 mm, donc OI = √(116,73² + 202,19²) = 233,47 mm.',
    'I est sur (OA), au-delà de A : IA = OI − R = 233,47 − 30 = <b>203,5 mm</b>.',
    'ω<sub>bielle</sub> = V<sub>A</sub> / IA = 2,827 / 0,2035 = <b>13,9 rad/s</b>.',
    'V<sub>B</sub> = ω × IB = 13,9 × 0,2022 = <b>2,81 m/s</b> : même résultat qu’avec l’équiprojectivité.']) + figc('fcC8') + note('astuce', 'deux méthodes graphiques qui concordent : c’est la meilleure validation à écrire sur la copie.', 'Ce que le correcteur attend'),
  'copie': copie('I<sub>2/0</sub> = (OA) ∩ (normale à V<sub>B</sub> en B). IA = 203,5 mm ; ω<sub>2/0</sub> = V<sub>A</sub>/IA = 13,9 rad/s ; V<sub>B</sub> = ω IB = 2,81 m/s.')},

 {'id': 'C9', 'fig': 7, 'leg': 'V_B sur un tour', 'q': 'Analyse', 'titre': 'Vitesse moyenne et vitesse maximale',
  'enonce': 'Calcule la vitesse moyenne du piston. Lis la vitesse maximale sur la courbe, puis calcule le rapport V<sub>max</sub> / V<sub>moy</sub>.',
  'champs': [('V_moy', 1.8, 'm/s', .005), ('V_max / V_moy', 1.63, '', .015)],
  'qcm': QA('La vitesse maximale du piston est atteinte :', ['un peu avant θ = 90°'], ['exactement à θ = 90°', 'au point mort haut']),
  'reso': etapes([
    'Par tour, le piston parcourt 2 × course = 120 mm. À 15 tr/s : V<sub>moy</sub> = 0,120 × 15 = <b>1,8 m/s</b>.',
    'Sur la courbe : V<sub>max</sub> ≈ 2,94 m/s vers θ = 75°.',
    'Rapport : 2,94 / 1,8 = <b>1,63</b>. Le maximum précède 90° à cause de l’obliquité de la bielle.']) + figc('fcC9'),
  'copie': copie('V<sub>moy</sub> = 2 × course × N/60 = 1,8 m/s ; V<sub>max</sub> ≈ 2,94 m/s à θ ≈ 75° ; rapport 1,63.')},

 {'id': 'C10', 'fig': 7, 'leg': 'Courbe simulée', 'q': 'Pédagogie', 'titre': 'Exploitation pédagogique', 'prof': True,
  'enonce': 'En SI, tu fais comparer la courbe simulée à une mesure faite sur une maquette de pompe.',
  'qcm': QA('Quelle compétence travailles-tu en priorité ?', ['valider un modèle par l’écart entre simulation et mesure'], ['dessiner une pièce en CAO', 'choisir un matériau', 'rédiger un cahier des charges']),
  'qcms': [QA('Une source d’écart crédible entre le modèle et la mesure est :', ['les jeux dans les liaisons et la vitesse non constante du moteur'], ['la couleur de la bielle', 'la longueur du câble du capteur'])],
  'reso': etapes([
    'Le référentiel demande de valider un modèle : on compare, on quantifie l’écart, on l’explique.',
    'Sources d’écart réalistes : jeux dans les liaisons, déformations, fréquence de rotation qui fluctue.']) + note('astuce', 'une exploitation pédagogique cite la compétence visée, l’activité de l’élève et le critère de réussite.', 'Ce que le correcteur attend'),
  'copie': copie('Activité : relever V<sub>B</sub>(θ) sur la maquette, superposer à la simulation, calculer l’écart et l’expliquer (jeux, fluctuation de N).')},
]

ANIMS = {
 'mC2': anim_cfg('radian', [(0, 'Un arc aussi long que le rayon correspond à un angle de 1 radian.', 4), (1, 'Le périmètre vaut 2πR : on y place 2π rayons. Un tour = 2π rad.', 5), (2, 'ω (rad/s) = 2π × N (tr/min) / 60.', 4)]),
 'mC4': anim_cfg('cinematique', [(0, 'La manivelle tourne, la bielle transmet, le piston va et vient.', 5), (1, 'Points morts : B à R + L puis à L − R. La course vaut 2R.', 4), (2, 'À mi-tour, B a déjà parcouru plus que R.', 4)]),
 'mC7': anim_cfg('cinematique', [(5, 'A et B appartiennent à la bielle : même projection sur AB.', 5), (6, 'Autre méthode : le CIR, à l’intersection des normales aux vitesses.', 5), (3, 'Cas limite : normales parallèles, translation instantanée.', 4)]),
}
FIGC = [('fcC1', 1, 'Course = 2R'), ('fcC4', 2, 'x_B à θ = 90°'), ('fcC5', 3, 'CIR à l’infini'), ('fcC7', 5, 'Construction de V_B'),
        ('fcC8', 6, 'Construction du CIR'), ('fcC9', 7, 'Vitesse du piston sur un tour')]

S = {'k': 'cinematique', 'fichier': '02b_tp_meca_cinematique.html', 'court': 'Cinématique', 'couleurs': ('#0e7490', '#155e75', '#cffafe'),
     'titre': 'TP 2 — La pompe à piston',
     'sous': 'Un sujet complet sur un seul support : course et cylindrée, débit, loi entrée-sortie, translation instantanée, équiprojectivité, CIR et vitesse maximale du piston.',
     'liens': {'cours': '01_cours_meca_cinematique.html', 'tp1': '02_tp_meca_cinematique.html', 'sujet': '05_sujet_meca_cinematique.html'},
     'intro': note('info', 'prépare une feuille de tracé : les constructions graphiques se font à la règle et au rapporteur, la calculatrice sert à vérifier. Corrigés et rédactions modèles sont ouverts.', 'Mode d’emploi'),
     'fig': FIG, 'figq': FIGQ, 'missions': MISSIONS, 'anims': ANIMS, 'figc': FIGC}
