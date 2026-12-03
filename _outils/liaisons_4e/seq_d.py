# Partie 4 — Les solutions technologiques : comment fabrique-t-on une liaison ?
from gen import note, fbloc, etapes
import json

def tech_anim(phases, droite):
    """phases : (clé techno, texte, titre carte, couleur carte, sous-titre)."""
    ks = json.dumps([p[0] for p in phases]); ph = ','.join('{t:%s,d:5.5}' % json.dumps(p[1]) for p in phases)
    cartes = json.dumps([[p[2], p[3], p[4]] for p in phases])
    return r'''{W:960,H:540,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const k=%s[ph], C=%s[ph];
  LIA.techno(c,k,T,300,280,1.05);
  D.carte(c,620,150,310,%d,C[1],{f:'#fff',actif:true}); D.t(c,C[0],775,190,{s:21,c:C[1],w:900}); if(C[2]) D.t(c,C[2],775,226,{s:14,c:'#475569',w:700});
 }}''' % (ph, ks, cartes, droite)

VERT, ROUGE, BLEU = '#16a34a', '#dc2626', '#0f4c81'
D_ENC = tech_anim([
 ('boulon', 'Vis et écrou : on peut desserrer et séparer les pièces sans rien abîmer.', 'démontable', VERT, 'vis + écrou'),
 ('goupille', 'Goupille : une tige enfoncée dans un trou commun. On peut la chasser.', 'démontable', VERT, 'goupille'),
 ('soudure', 'Soudure : le métal fond et les pièces ne font plus qu’une.', 'non démontable', ROUGE, 'soudure'),
 ('colle', 'Collage : une couche de colle relie les deux surfaces.', 'non démontable', ROUGE, 'collage'),
 ('rivet', 'Rivet : on écrase le bout de la tige pour former une deuxième tête.', 'non démontable', ROUGE, 'rivetage')], 100)
D_PIV = tech_anim([
 ('direct', 'Contact direct : l’arbre frotte dans l’alésage. Usure et chaleur.', 'à éviter', ROUGE, 'sauf à petite vitesse'),
 ('coussinet', 'Coussinet : une bague en bronze ou en plastique qui glisse bien.', 'coussinet', BLEU, 'simple et pas cher'),
 ('roulement', 'Roulements : des billes roulent entre deux bagues. Très peu de frottement.', 'roulements', VERT, 'vitesses élevées'),
 ('roulface', 'Un roulement vu de face : la bague intérieure tourne avec l’arbre.', 'roulement à billes', VERT, 'vue de face'),
 ('arrets', 'Pour un pivot, on bloque la translation : épaulement d’un côté, circlip de l’autre.', 'arrêts axiaux', BLEU, 'pivot = rotation seule')], 100)
D_GLIS = tech_anim([
 ('aronde', 'Queue d’aronde : la forme en trapèze empêche le coulisseau de tourner et de sortir.', 'queue d’aronde', BLEU, 'machines-outils'),
 ('rail', 'Rail et patin à billes : le patin roule sur le rail, très précis.', 'rail + patin', VERT, 'imprimantes 3D, robots'),
 ('clavette', 'Clavette : elle empêche le moyeu de tourner sur l’arbre, mais il peut coulisser.', 'clavette', BLEU, 'arbre + moyeu')], 100)
D_HEL = tech_anim([
 ('vispas', 'Un tour d’écrou = une avance d’un pas. Ici, compte les tours.', 'le pas', BLEU, 'distance pour 1 tour'),
 ('vispas', 'Distance parcourue = nombre de tours × pas.', 'd = n × pas', VERT, 'exemple : 4 tours × 2 mm = 8 mm')], 100)

TAB = '''<table class="t"><tr><th>Liaison</th><th>Solutions courantes</th></tr>
<tr><td><b>Encastrement</b></td><td>vis, goupille (démontables) ; soudure, collage, rivet (non démontables)</td></tr>
<tr><td><b>Pivot</b></td><td>coussinet ou roulements + épaulement et circlip</td></tr>
<tr><td><b>Glissière</b></td><td>queue d’aronde, rail + patin, clavette</td></tr>
<tr><td><b>Hélicoïdale</b></td><td>vis et écrou (filetage + taraudage)</td></tr></table>'''

COURS = {
 'sections': [
  {'id': 'enc', 'court': 'Encastrement', 'titre': 'Réaliser un encastrement',
   'chapo': 'Deux familles : on peut démonter, ou on ne peut plus séparer les pièces.',
   'html': '<div id="anD1"></div>' + fbloc('Démontable : sans rien abîmer · Non démontable : il faut casser', 'À retenir')},
  {'id': 'piv', 'court': 'Pivot', 'titre': 'Réaliser une liaison pivot',
   'chapo': 'Il faut laisser tourner l’arbre, et bloquer tout le reste.',
   'html': '<div id="anD2"></div>' + etapes(['Guider la rotation : coussinet ou roulements.', 'Bloquer la translation : épaulement et circlip.']) + note('info', 'arbre = la pièce qui tourne ; alésage = le trou dans lequel il tourne.')},
  {'id': 'glis', 'court': 'Glissière', 'titre': 'Réaliser une liaison glissière',
   'chapo': 'La forme des pièces empêche toute rotation, seule la translation reste.',
   'html': '<div id="anD3"></div>' + note('astuce', 'un arbre rond seul dans un trou rond donne un pivot glissant. Il faut une forme qui bloque la rotation.')},
  {'id': 'hel', 'court': 'Hélicoïdale', 'titre': 'Réaliser une liaison hélicoïdale',
   'chapo': 'Une vis (filetage) dans un écrou (taraudage). Le pas règle l’avance.',
   'html': '<div id="anD4"></div>' + fbloc('d = n × pas', 'Formule') + etapes(['d : distance parcourue, en mm.', 'n : nombre de tours.', 'pas : avance pour un tour, en mm.'])},
  {'id': 'choix', 'court': 'Récapitulatif', 'titre': 'Quelle solution pour quelle liaison ?',
   'chapo': 'Le tableau des solutions les plus courantes.',
   'html': TAB},
 ],
 'objectifs': '<ul><li>Distinguer assemblage démontable et non démontable.</li><li>Reconnaître les solutions qui réalisent un pivot, une glissière, une hélicoïdale.</li><li>Calculer une distance avec le pas d’une vis.</li></ul>',
 'competences': '<ul><li>Associer des solutions techniques à des fonctions.</li><li>Identifier les composants d’un objet technique.</li><li>Effectuer un calcul simple.</li></ul>',
 'questions': '<p>Partie 4 sur 6. Durée conseillée : une à deux séances.</p>',
 'trace': '''<ul><li>Un encastrement est démontable (vis, goupille) ou non démontable (soudure, collage, rivet).</li>
<li>Un pivot est guidé par un coussinet ou des roulements ; la translation est bloquée par un épaulement et un circlip.</li>
<li>Une glissière utilise une forme qui empêche la rotation : queue d’aronde, rail et patin, clavette.</li>
<li>Une hélicoïdale est réalisée par une vis et un écrou : d = n × pas.</li></ul>''',
 'anims': {'anD1': D_ENC, 'anD2': D_PIV, 'anD3': D_GLIS, 'anD4': D_HEL},
}

TK = ['boulon', 'goupille', 'soudure', 'colle', 'rivet', 'direct', 'coussinet', 'roulement', 'roulface', 'arrets', 'aronde', 'rail', 'clavette', 'vispas']
D_FIG = r'''{W:960,H:460,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const ks=%s; LIA.techno(c,ks[ph],T,480,225,1.15,{noms:![5,6,7,8].includes(ph)}); }}''' % (','.join('{t:"%d"}' % i for i in range(len(TK))), json.dumps(TK))
def F(k, leg): return (D_FIG, TK.index(k), leg)
DEM = lambda bon: {'q': 'Cet assemblage est :', 'cols': 2, 'c': [('démontable', bon), ('non démontable', not bon)]}

MISSIONS = [
 {'id': 'D1', 'fig': F('boulon', 'Assemblage 1'), 'q': 'Encastrement', 'titre': 'Vis et écrou', 'enonce': 'Deux plaques sont serrées par une vis et un écrou.', 'qcm': DEM(True),
  'reso': etapes(['On peut desserrer l’écrou et retirer la vis.', 'Les pièces ne sont pas abîmées : démontable.'])},
 {'id': 'D2', 'fig': F('soudure', 'Assemblage 2'), 'q': 'Encastrement', 'titre': 'La soudure', 'enonce': 'Deux plaques de métal sont soudées bout à bout.', 'qcm': DEM(False),
  'reso': etapes(['Le métal a fondu : les pièces ne font qu’une.', 'Il faudrait couper : non démontable.'])},
 {'id': 'D3', 'fig': F('rivet', 'Assemblage 3'), 'q': 'Encastrement', 'titre': 'Le rivet', 'enonce': 'Le bout de la tige est écrasé pour former une tête.', 'qcm': DEM(False),
  'reso': etapes(['Pour séparer les pièces, il faut percer le rivet.', 'Non démontable.'])},
 {'id': 'D4', 'fig': F('goupille', 'Assemblage 4'), 'q': 'Encastrement', 'titre': 'La goupille', 'enonce': 'Une tige traverse le moyeu et l’arbre.', 'qcm': DEM(True),
  'qcms': [{'q': 'Nom de la tige :', 'cols': 4, 'c': [('goupille', True), ('rivet', False), ('clavette', False), ('circlip', False)]}],
  'reso': etapes(['C’est une goupille : on peut la chasser avec un chasse-goupille.', 'Assemblage démontable.'])},
 {'id': 'D5', 'fig': F('roulement', 'Guidage en rotation'), 'q': 'Pivot', 'titre': 'Quel composant ?', 'enonce': 'Entre l’arbre et le bâti, on voit des billes entre deux bagues.',
  'qcm': {'q': 'Ce composant est :', 'cols': 2, 'c': [('un roulement à billes', True), ('un coussinet', False), ('une goupille', False), ('une clavette', False)]},
  'reso': etapes(['Des billes qui roulent entre deux bagues : roulement à billes.'])},
 {'id': 'D6', 'fig': F('coussinet', 'Guidage en rotation'), 'q': 'Pivot', 'titre': 'La bague marron', 'enonce': 'Une bague mince est placée entre l’arbre et le bâti.',
  'qcm': {'q': 'Ce composant est :', 'cols': 2, 'c': [('un coussinet', True), ('un roulement', False), ('un circlip', False), ('un rivet', False)]},
  'qcms': [{'q': 'Souvent en :', 'cols': 3, 'c': [('bronze', True), ('verre', False), ('bois', False)]}],
  'reso': etapes(['Une bague lisse qui frotte peu : coussinet.', 'Souvent en bronze ou en plastique.'])},
 {'id': 'D7', 'fig': F('direct', 'Arbre dans un alésage'), 'q': 'Pivot', 'titre': 'Pourquoi un roulement ?', 'enonce': 'Ici, l’arbre frotte directement dans le bâti.',
  'qcm': {'q': 'On ajoute un roulement pour :', 'c': [('réduire le frottement et l’usure', True), ('empêcher l’arbre de tourner', False), ('rendre la pièce plus lourde', False), ('remplacer la soudure', False)]},
  'reso': etapes(['Le frottement direct chauffe et use les pièces.', 'Les billes roulent : beaucoup moins de frottement.'])},
 {'id': 'D8', 'fig': F('arrets', 'Arrêts axiaux'), 'q': 'Pivot', 'titre': 'Le rôle du circlip', 'enonce': 'Un anneau noir est clipsé dans une rainure de l’arbre.',
  'qcm': {'q': 'Il sert à :', 'c': [('bloquer la translation de l’arbre', True), ('faire tourner l’arbre', False), ('lubrifier', False), ('décorer', False)]},
  'reso': etapes(['L’épaulement bloque d’un côté, le circlip de l’autre.', 'L’arbre ne peut plus que tourner : pivot.'])},
 {'id': 'D9', 'fig': F('aronde', 'Vue en bout'), 'q': 'Glissière', 'titre': 'La forme en trapèze', 'enonce': 'Le coulisseau orange s’emboîte dans le bâti bleu.',
  'qcm': {'q': 'Liaison réalisée :', 'cols': 3, 'c': [('glissière', True), ('pivot', False), ('appui plan', False)]},
  'reso': etapes(['La queue d’aronde empêche de tourner et de sortir.', 'Seule la translation reste : glissière.'])},
 {'id': 'D10', 'fig': F('clavette', 'Arbre, moyeu et clavette'), 'q': 'Glissière', 'titre': 'La clavette', 'enonce': 'Le moyeu bleu peut coulisser le long de l’arbre.',
  'qcm': {'q': 'Liaison moyeu / arbre :', 'cols': 3, 'c': [('glissière', True), ('pivot', False), ('pivot glissant', False)]},
  'reso': etapes(['La clavette empêche le moyeu de tourner sur l’arbre.', 'Il peut seulement coulisser : glissière.'])},
 {'id': 'D11', 'fig': F('vispas', 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Avance de l’écrou', 'enonce': 'Le pas de la vis est 2 mm. On fait 5 tours d’écrou.',
  'donnees': ['pas = 2 mm', 'n = 5 tours'], 'champs': [('d', 10, 'mm', .01)],
  'mini_titre': 'le pas', 'mini': '<div id="mD11"></div>',
  'reso': etapes(['d = n × pas', 'd = 5 × 2 = 10 mm'])},
 {'id': 'D12', 'fig': F('vispas', 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Combien de tours ?', 'enonce': 'Le pas est 1,5 mm. L’écrou doit avancer de 6 mm.',
  'donnees': ['pas = 1,5 mm', 'd = 6 mm'], 'champs': [('n', 4, 'tours', .01)],
  'reso': etapes(['n = d ÷ pas', 'n = 6 ÷ 1,5 = 4 tours'])},
 {'id': 'D13', 'fig': F('vispas', 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Trouver le pas', 'enonce': 'En 10 tours, l’écrou avance de 12,5 mm.',
  'donnees': ['n = 10 tours', 'd = 12,5 mm'], 'champs': [('pas', 1.25, 'mm', .01)],
  'reso': etapes(['pas = d ÷ n', 'pas = 12,5 ÷ 10 = 1,25 mm'])},
 {'id': 'D14', 'fig': F('rail', 'Guidage linéaire'), 'q': 'Glissière', 'titre': 'Rail et patin', 'enonce': 'Sur une imprimante 3D, la tête se déplace sur ce rail.',
  'qcm': {'q': 'Liaison patin / rail :', 'cols': 3, 'c': [('glissière', True), ('pivot', False), ('hélicoïdale', False)]},
  'reso': etapes(['Le patin roule sur le rail sans pouvoir tourner.', 'Une seule translation : glissière.'])},
 {'id': 'D15', 'fig': F('colle', 'Assemblage 5'), 'q': 'Encastrement', 'titre': 'La couche jaune',
  'enonce': 'Les deux pièces sont tenues par une couche de colle.', 'qcm': DEM(False),
  'qcms': [{'q': 'Liaison obtenue :', 'cols': 2, 'c': [('encastrement', True), ('pivot', False), ('glissière', False), ('appui plan', False)]}],
  'champs': [('degrés de liberté', 0, '', .001)],
  'reso': etapes(['Pour séparer les pièces, il faut casser la colle : non démontable.', 'Plus aucun mouvement : encastrement, 0 degré de liberté.'])},
 {'id': 'D16', 'fig': F('roulface', 'Roulement vu de face'), 'q': 'Pivot', 'titre': 'À l’intérieur du roulement',
  'enonce': 'Voici un roulement vu de face. Que sont les petites sphères ?',
  'qcm': {'q': 'Les petites sphères sont :', 'cols': 2, 'c': [('des billes', True), ('des vis', False), ('des rivets', False), ('des goupilles', False)]},
  'qcms': [{'q': 'Elles servent à :', 'c': [('rouler au lieu de frotter', True), ('bloquer la rotation', False), ('serrer l’arbre', False)]}],
  'reso': etapes(['Les billes roulent entre la bague intérieure et la bague extérieure.', 'Rouler frotte beaucoup moins que glisser : moins d’usure, moins de chaleur.'])},
 {'id': 'D17', 'fig': F('boulon', 'Assemblage 1'), 'q': 'Encastrement', 'titre': 'Démonter le boulon',
  'enonce': 'On veut séparer les deux plaques sans rien casser.',
  'qcm': {'q': 'Il faut :', 'c': [('dévisser l’écrou puis retirer la vis', True), ('percer la vis', False), ('casser une plaque', False), ('chauffer les plaques', False)]},
  'reso': etapes(['La vis et l’écrou se dévissent : on récupère toutes les pièces.', 'C’est pour cela qu’un boulon est un assemblage démontable.'])},
 {'id': 'D18', 'fig': F('vispas', 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Une vis fine',
  'enonce': 'Le pas vaut 2,5 mm. On fait 8 tours. De combien avance l’écrou ?',
  'donnees': ['pas = 2,5 mm', 'n = 8 tours'], 'champs': [('d', 20, 'mm', .05)],
  'reso': etapes(['d = n × pas.', 'd = 8 × 2,5 = 20 mm.'])},
 {'id': 'D19', 'fig': F('rail', 'Guidage linéaire'), 'q': 'Glissière', 'titre': 'Le patin sur son rail',
  'enonce': 'Le patin roule le long du rail. Combien de degrés de liberté ?',
  'champs': [('degrés de liberté', 1, '', .001)],
  'qcm': {'q': 'Liaison patin / rail :', 'cols': 2, 'c': [('glissière', True), ('pivot', False), ('pivot glissant', False), ('appui plan', False)]},
  'reso': etapes(['Le patin avance et recule le long du rail, sans tourner.', 'Une seule translation : glissière, 1 degré de liberté.'])},
 {'id': 'D20', 'fig': F('roulement', 'Guidage en rotation'), 'q': 'Pivot', 'titre': 'Quelle liaison ?',
  'enonce': 'Les roulements guident l’arbre. Des arrêts bloquent aussi sa translation. Quelle liaison obtient-on ?',
  'qcm': {'q': 'Liaison arbre / bâti :', 'cols': 2, 'c': [('pivot', True), ('glissière', False), ('pivot glissant', False), ('encastrement', False)]},
  'champs': [('degrés de liberté', 1, '', .001)],
  'reso': etapes(['L’arbre peut tourner autour de son axe.', 'Les arrêts bloquent la translation : pivot, 1 degré de liberté.'])},
 {'id': 'D21', 'fig': F('aronde', 'Vue en bout'), 'q': 'Glissière', 'titre': 'Le coulisseau prisonnier',
  'enonce': 'Pourquoi le coulisseau ne peut-il pas sortir par le haut ?',
  'qcm': {'q': 'Parce que :', 'c': [('sa forme en trapèze est plus large en bas', True), ('il est collé', False), ('il est vissé', False), ('il est trop lourd', False)]},
  'reso': etapes(['Le bas du coulisseau est plus large que l’ouverture du haut.', 'Il ne peut que glisser le long de la queue d’aronde : glissière.'])},
]

TP = {'titre': 'TP — Les solutions technologiques', 'sous': 'Assemblages, roulements, glissières et vis : reconnais les composants et calcule avec le pas.',
      'intro': note('info', 'les vues sont en coupe : les hachures montrent la matière coupée.'),
      'missions': MISSIONS, 'anims': {'mD11': D_HEL}}

JEU_JS = r'''
ARC.flappy('jeu',{cle:'arc-d',titre:'Flappy Vis',sous:'Jeu de la partie 4',
 regle:'Fais voler la vis : traverse l’ouverture qui porte la bonne solution technologique. Les murs coûtent une vie. 3 erreurs et c’est fini.',
 Q:[{q:'Assemblage démontable ?',bon:'vis + écrou',faux:'soudure'},
  {q:'Assemblage non démontable ?',bon:'rivet',faux:'goupille'},
  {q:'Assemblage non démontable ?',bon:'collage',faux:'vis + écrou'},
  {q:'Assemblage démontable ?',bon:'circlip',faux:'clou'},
  {q:'Guide une rotation :',bon:'roulement',faux:'queue d’aronde'},
  {q:'Guide une rotation :',bon:'coussinet',faux:'rail + patin'},
  {q:'Guide une translation :',bon:'queue d’aronde',faux:'roulement'},
  {q:'Guide une translation :',bon:'rail + patin',faux:'coussinet'},
  {q:'Bloque la translation :',bon:'circlip',faux:'clavette'},
  {q:'Bloque la translation :',bon:'épaulement',faux:'roulement'},
  {q:'Empêche la rotation :',bon:'clavette',faux:'circlip'},
  {q:'Réalise un encastrement :',bon:'soudure',faux:'roulement'},
  {q:'Réalise une hélicoïdale :',bon:'vis + écrou',faux:'goupille'},
  {q:'Le roulement réduit :',bon:'le frottement',faux:'la vitesse'},
  {q:'Pas 2 mm, 5 tours :',bon:'10 mm',faux:'7 mm'},
  {q:'Pas 1,5 mm, 4 tours :',bon:'6 mm',faux:'5,5 mm'},
  {q:'Pas 3 mm, 10 tours :',bon:'30 mm',faux:'13 mm'},
  {q:'Formule de la vis :',bon:'d = n × pas',faux:'d = n + pas'}]});
ARC.stack('jeu2',{cle:'arc-d2',titre:'La tour du pas',sous:'Bonus calcul',
 regle:'Calcule vite avec d = n × pas. Une bonne réponse garde le bloc entier, puis lâche-le pile sur la tour.',
 Q:[{q:'Pas 2 mm, 6 tours. Distance ?',c:['12 mm','8 mm','3 mm'],r:0,ex:'6 × 2 = 12 mm.'},
  {q:'Pas 1,5 mm, 10 tours. Distance ?',c:['15 mm','11,5 mm','150 mm'],r:0,ex:'10 × 1,5 = 15 mm.'},
  {q:'Pas 2,5 mm, 4 tours. Distance ?',c:['10 mm','6,5 mm','8 mm'],r:0,ex:'4 × 2,5 = 10 mm.'},
  {q:'Pas 3 mm, distance 24 mm. Tours ?',c:['8','21','72'],r:0,ex:'24 ÷ 3 = 8 tours.'},
  {q:'Pas 2 mm, distance 30 mm. Tours ?',c:['15','60','28'],r:0,ex:'30 ÷ 2 = 15 tours.'},
  {q:'7 tours, distance 14 mm. Pas ?',c:['2 mm','7 mm','98 mm'],r:0,ex:'14 ÷ 7 = 2 mm.'},
  {q:'5 tours, distance 20 mm. Pas ?',c:['4 mm','15 mm','100 mm'],r:0,ex:'20 ÷ 5 = 4 mm.'},
  {q:'Pas 1 mm, 25 tours. Distance ?',c:['25 mm','26 mm','1 mm'],r:0,ex:'25 × 1 = 25 mm.'},
  {q:'Pas 4 mm, 9 tours. Distance ?',c:['36 mm','13 mm','49 mm'],r:0,ex:'9 × 4 = 36 mm.'},
  {q:'Pas 1,5 mm, distance 9 mm. Tours ?',c:['6','7,5','13,5'],r:0,ex:'9 ÷ 1,5 = 6 tours.'},
  {q:'Un demi-tour, pas 2 mm. Distance ?',c:['1 mm','2 mm','4 mm'],r:0,ex:'0,5 × 2 = 1 mm.'},
  {q:'Pas 2 mm, 12 tours. Distance ?',c:['24 mm','14 mm','6 mm'],r:0,ex:'12 × 2 = 24 mm.'}]});
'''
JEU = {'titre': 'Flappy Vis', 'sous': 'Fais voler la vis à travers la bonne solution technologique, puis bâtis la tour du pas en calcul rapide.', 'chips': ['Flappy Vis', 'Tour du pas', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : la tour du pas</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Les solutions technologiques', 'sous': '12 questions, note sur 20.', 'texte': 'Assemblages, guidages, arrêts axiaux, pas de vis.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Un assemblage par vis et écrou est :',c:['démontable','non démontable'],r:0},
 {q:'Un assemblage par soudure est :',c:['non démontable','démontable'],r:0},
 {q:'Lequel est non démontable ?',c:['le rivet','la goupille','la vis','le circlip'],r:0},
 {q:'Un roulement à billes sert à :',c:['guider une rotation avec peu de frottement','bloquer une rotation','assembler définitivement','mesurer une vitesse'],r:0},
 {q:'Un coussinet est souvent en :',c:['bronze','verre','caoutchouc','carton'],r:0},
 {q:'L’épaulement et le circlip servent à bloquer :',c:['la translation de l’arbre','la rotation de l’arbre','la vis','le roulement'],r:0},
 {q:'Une queue d’aronde réalise une liaison :',c:['glissière','pivot','rotule','hélicoïdale'],r:0},
 {q:'Une clavette empêche le moyeu de :',c:['tourner sur l’arbre','coulisser','se dilater','rouiller'],r:0},
 {type:'num',q:'Pas = 2 mm, 6 tours. Distance parcourue (mm) ?',r:12,rs:'12',u:'mm',tol:.01},
 {type:'num',q:'Pas = 1,5 mm, 8 tours. Distance (mm) ?',r:12,rs:'12',u:'mm',tol:.01},
 {type:'num',q:'Pas = 2,5 mm, distance 10 mm. Nombre de tours ?',r:4,rs:'4',u:'tours',tol:.01},
 {type:'num',q:'5 tours pour 7,5 mm. Pas (mm) ?',r:1.5,rs:'1,5',u:'mm',tol:.01}]'''}

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#3f1d0b'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.94)'; D.boite(c,40,40,560,320,22); c.fill(); const ks=['roulface','boulon','aronde','arrets','clavette','rivet'], k=ks[Math.floor(T/3.5)%ks.length]; LIA.techno(c,k,T,320,205,.7,{noms:false}); }'''

S = {'court': 'Partie 4 · Solutions technologiques', 'titre': 'Partie 4 — Les solutions technologiques', 'couleurs': ('#b45309', '#7c2d12', '#ffedd5'),
 'sous': 'Vis, rivets, roulements, circlips, queues d’aronde : comment les ingénieurs fabriquent réellement chaque liaison.',
 'chips': ['5 parties de cours', '14 vues en coupe animées', '21 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
