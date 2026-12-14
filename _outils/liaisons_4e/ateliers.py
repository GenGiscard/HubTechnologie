# Défi final de chaque TP : construire soi-même, de A à Z, le diagramme vu dans la partie.
LIAISONS = [('pivot', 'pivot'), ('glis', 'glissière'), ('pg', 'pivot glissant'), ('hel', 'hélicoïdale'), ('rot', 'rotule'),
            ('ap', 'appui plan'), ('enc', 'encastrement'), ('sc', 'sphère-cylindre'), ('cp', 'cylindre-plan'), ('sp', 'sphère-plan')]
T_LIA = [{'k': k, 'lab': l} for k, l in LIAISONS]
T_MVT = [{'k': 'rot', 'lab': 'rotation'}, {'k': 'tra', 'lab': 'translation'}, {'k': 'fixe', 'lab': 'aucun mouvement'}]
T_TRANS = T_LIA[:4] + [{'k': 'chaine', 'lab': 'pignons et chaîne'}, {'k': 'engr', 'lab': 'engrenage'}, {'k': 'cour', 'lab': 'poulies et courroie'}, {'k': 'crem', 'lab': 'pignon-crémaillère'}]

def C(id, txt, intrus=False):
    return {'id': id, 'txt': txt, 'forme': 'cercle', **({'intrus': True} if intrus else {})}

DEFIS = {
 'a': dict(titre='Défi final : le graphe des mouvements de la trottinette',
   enonce='Construis le graphe des mouvements de la trottinette. Pose seulement les ensembles utiles, puis relie deux ensembles quand ils se touchent et indique le mouvement possible entre eux.',
   cfg={'noeuds': [C('cadre', 'cadre + plateau'), C('guidon', 'guidon + fourche'), C('rav', 'roue avant'), C('rar', 'roue arrière'), C('casque', 'casque', True), C('sol', 'trottoir', True)],
        'types': T_MVT, 'attendu': {'liens': [['cadre', 'guidon', 'rot'], ['guidon', 'rav', 'rot'], ['cadre', 'rar', 'rot']]}},
   reso='Trois liens, tous en <b>rotation</b> : cadre et guidon (pour tourner), guidon et roue avant, cadre et roue arrière. Le casque et le trottoir ne font pas partie de l’objet.'),
 'b': dict(titre='Défi final : le graphe des liaisons de la lampe de bureau',
   enonce='La lampe a un socle, un bras, un avant-bras et une tête orientable dans tous les sens. Construis son graphe des liaisons avec les liaisons normalisées.',
   cfg={'noeuds': [C('socle', 'socle'), C('bras', 'bras'), C('avb', 'avant-bras'), C('tete', 'tête'), C('ampoule', 'ampoule', True), C('prise', 'prise', True)],
        'types': T_LIA, 'attendu': {'liens': [['socle', 'bras', 'pivot'], ['bras', 'avb', 'pivot'], ['avb', 'tete', 'rot']]}},
   reso='Socle–bras : <b>pivot</b>. Bras–avant-bras : <b>pivot</b>. Avant-bras–tête : <b>rotule</b> (orientable dans tous les sens). L’ampoule est vissée dans la tête : même classe, ce n’est pas un cercle à part.'),
 'c': dict(titre='Défi final : le graphe du serre-joint',
   enonce='Un serre-joint : une barre avec un mors fixe, un mors mobile qui coulisse sur la barre, une vis qui se visse dans le mors mobile, et un patin articulé au bout de la vis. Construis le graphe des liaisons.',
   cfg={'noeuds': [C('barre', 'barre + mors fixe'), C('mors', 'mors mobile'), C('vis', 'vis + poignée'), C('patin', 'patin'), C('poignee', 'poignée seule', True), C('bois', 'planche serrée', True)],
        'types': T_LIA, 'attendu': {'liens': [['barre', 'mors', 'glis'], ['mors', 'vis', 'hel'], ['vis', 'patin', 'rot']]}},
   reso='Barre–mors mobile : <b>glissière</b>. Mors mobile–vis : <b>hélicoïdale</b>. Vis–patin : <b>rotule</b>. La poignée est fixée sur la vis : elle est dans la même classe.'),
 'd': dict(titre='Défi final : le graphe du tiroir à coulisses',
   enonce='Un tiroir de bureau sort grâce à une coulisse intermédiaire à billes : le meuble guide la coulisse, la coulisse guide le tiroir. La poignée est vissée sur le tiroir. Construis le graphe.',
   cfg={'noeuds': [C('meuble', 'meuble'), C('coul', 'coulisse intermédiaire'), C('tiroir', 'tiroir + poignée'), C('poig', 'poignée seule', True), C('bille', 'une bille', True)],
        'types': T_LIA, 'attendu': {'liens': [['meuble', 'coul', 'glis'], ['coul', 'tiroir', 'glis']]}},
   reso='Deux <b>glissières</b> à la suite : meuble–coulisse, puis coulisse–tiroir. Les billes réalisent la glissière : on ne les dessine pas dans le graphe.'),
 'e': dict(titre='Défi final : le graphe de transmission du vélo',
   enonce='Construis le graphe du vélo : le cadre porte le pédalier et la roue arrière, et le pédalier entraîne la roue arrière. Choisis la bonne liaison ou la bonne transmission pour chaque lien.',
   cfg={'noeuds': [C('cadre', 'cadre'), C('ped', 'pédalier + plateau'), C('roue', 'roue arrière + pignon'), C('guidon', 'guidon', True), C('selle', 'selle', True)],
        'types': T_TRANS, 'attendu': {'liens': [['cadre', 'ped', 'pivot'], ['cadre', 'roue', 'pivot'], ['ped', 'roue', 'chaine']]}},
   reso='Cadre–pédalier : <b>pivot</b>. Cadre–roue arrière : <b>pivot</b>. Pédalier–roue : <b>pignons et chaîne</b>. Le guidon et la selle ne participent pas à cette transmission.'),
 'f': dict(titre='Défi final : le graphe du portail coulissant motorisé',
   enonce='Le portail roule sur un rail fixé au sol. Le moteur, fixé au bâti, fait tourner un pignon qui engrène sur une crémaillère vissée sous le portail. Construis le graphe complet.',
   cfg={'noeuds': [C('bati', 'bâti + rail + moteur'), C('portail', 'portail + crémaillère'), C('pignon', 'pignon'), C('telec', 'télécommande', True), C('crem', 'crémaillère seule', True)],
        'types': T_TRANS, 'attendu': {'liens': [['bati', 'portail', 'glis'], ['bati', 'pignon', 'pivot'], ['pignon', 'portail', 'crem']]}},
   reso='Bâti–portail : <b>glissière</b>. Bâti–pignon : <b>pivot</b>. Pignon–portail : <b>pignon-crémaillère</b>. La crémaillère est vissée sur le portail : même classe.'),
}

def mission(k):
    d = DEFIS[k]
    return {'id': 'm' + k.upper() + 'Z', 'q': 'Défi', 'titre': d['titre'], 'enonce': d['enonce'],
            'schema': f'<div class="atelier" id="at_m{k.upper()}Z"></div>', 'atelier': d['cfg'],
            'reso': d['reso'] + '<br>Recopie ton graphe sur ton cahier.'}
