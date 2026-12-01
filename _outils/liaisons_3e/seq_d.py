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
 ('direct', 'Contact direct : l’arbre frotte dans l’alésage. Usure et chaleur.', 'à éviter', ROUGE, 'pour des petites vitesses'),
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
]

TP = {'titre': 'TP — Les solutions technologiques', 'sous': 'Assemblages, roulements, glissières et vis : reconnais les composants et calcule avec le pas.',
      'intro': note('info', 'les vues sont en coupe : les hachures montrent la matière coupée.'),
      'missions': MISSIONS, 'anims': {'mD11': D_HEL}}

JEU_JS = r'''
K.jeu.tri('jeu',{cle:'jeu-d',titre:'L’atelier de montage',sous:'Jeu de la partie 4',regle:'Trois manches : range chaque solution dans le bon bac. +10 s par erreur.',manches:[
 {titre:'Démontable ou non ?',bacs:['démontable','non démontable'],items:[{t:'vis + écrou',b:0},{t:'goupille',b:0},{t:'soudure',b:1},{t:'collage',b:1},{t:'rivet',b:1},{t:'vis dans un taraudage',b:0},{t:'clou',b:1},{t:'circlip',b:0}]},
 {titre:'Quelle liaison réalise-t-il ?',bacs:['pivot','glissière','hélicoïdale','encastrement'],items:[{t:'roulement à billes',b:0},{t:'coussinet',b:0},{t:'queue d’aronde',b:1},{t:'rail + patin',b:1},{t:'clavette (moyeu libre)',b:1},{t:'vis + écrou qui tourne',b:2},{t:'soudure',b:3},{t:'goupille',b:3}]},
 {titre:'Rôle du composant',bacs:['guider la rotation','bloquer la translation','empêcher la rotation'],items:[{t:'roulement',b:0},{t:'coussinet',b:0},{t:'épaulement',b:1},{t:'circlip',b:1},{t:'clavette',b:2},{t:'queue d’aronde',b:2}]}]});
(function(){ const el=document.getElementById('jeu2'); const cle='jeu-d2';
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Calcul mental</span><h2>Le défi du pas</h2><p>10 calculs avec d = n × pas. Réponds vite : plus tu es rapide, plus tu marques.</p><p><b>Record : ${K.get(cle,0)} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>q(0,0); }
 function q(i,sc){ if(i>=10) return fin(sc); const pas=[1,1.5,2,2.5,3,4][Math.floor(Math.random()*6)], n=1+Math.floor(Math.random()*9), t=Math.floor(Math.random()*3); const d=n*pas;
  const txt=t===0?`pas = ${String(pas).replace('.',',')} mm, ${n} tours. Distance ?`:t===1?`pas = ${String(pas).replace('.',',')} mm, distance = ${String(d).replace('.',',')} mm. Nombre de tours ?`:`${n} tours, distance = ${String(d).replace('.',',')} mm. Pas ?`, rep=t===0?d:t===1?n:pas, u=t===0||t===2?'mm':'tours';
  const t0=Date.now(); el.innerHTML=`<div class="hud"><div class="k"><small>Calcul</small>${i+1} / 10</div><div class="k"><small>Score</small>${sc}</div></div><div class="qcard"><div class="qtitre">${txt}</div><div class="rep"><div class="champ"><div class="in"><input inputmode="decimal" autocomplete="off" placeholder="?" id="r"><span class="u">${u}</span></div></div><button class="btn p" id="ok">Valider</button></div><div class="retour"></div></div>`;
  const inp=el.querySelector('#r'); inp.focus(); const val=()=>{ const v=parseFloat(inp.value.replace(',','.')); const ok=Math.abs(v-rep)<.01; const g=ok?Math.max(20,100-Math.round((Date.now()-t0)/150)):0; const r=el.querySelector('.retour'); r.className='retour '+(ok?'ok':'ko'); r.innerHTML=(ok?'Juste, +'+g:'Non')+` : ${String(rep).replace('.',',')} ${u}.`; el.querySelector('#ok').disabled=true; setTimeout(()=>q(i+1,sc+g),ok?900:2000); };
  el.querySelector('#ok').onclick=val; inp.onkeydown=e=>{ if(e.key==='Enter') val(); }; }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} pts</div><p>Record : ${b} pts (maximum 1000)</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>q(0,0); }
 accueil(); })();
'''
JEU = {'titre': 'L’atelier de montage', 'sous': 'Range les solutions technologiques, puis relève le défi du pas en calcul rapide.', 'chips': ['3 manches de tri', 'Défi du pas'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Le défi du pas</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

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
 'chips': ['5 parties de cours', '14 vues en coupe animées', '14 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
