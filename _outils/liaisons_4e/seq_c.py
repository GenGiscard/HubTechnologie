# Partie 3 — Classes d'équivalence, graphe des liaisons, schéma cinématique
from gen import note, fbloc, etapes

C_CLASSES = r'''{W:960,H:540,phases:[
 {t:"Un étau : il sert à serrer une pièce. Il est fait de nombreuses pièces.",d:4.5},
 {t:"Quand on tourne la manivelle, certaines pièces bougent ensemble, d’autres restent fixes.",d:5},
 {t:"On colorie de la même couleur les pièces qui ne bougent pas entre elles.",d:5},
 {t:"Chaque groupe de couleur s’appelle une classe d’équivalence. Ici : 3 classes.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const fixe=ph===0;
  LIA.etau(c,T,150,170,1.0,ph<2?'gris':'couleur',{fixe,noms:ph===3});
  if(ph===1) D.pastille(c,'regarde ce qui bouge',480,470,'#334155',{s:15});
  if(ph===3){ [['corps + mors fixe',LIA.COL.A],['mors mobile',LIA.COL.B],['vis de manœuvre',LIA.CC]].forEach(([n,col],i)=>{ D.carte(c,90+i*270,440,240,56,col,{f:'#fff',actif:true}); D.t(c,'classe '+(i+1)+' : '+n,210+i*270,468,{s:14,c:col,w:900}); }); }
 }}'''

C_GRAPHE = r'''{W:960,H:540,phases:[
 {t:"Chaque classe devient un cercle : c’est le graphe des liaisons.",d:4.5},
 {t:"Mors mobile / corps : il glisse. Liaison glissière.",d:4.5},
 {t:"Vis / corps : elle tourne et avance dans l’écrou du corps. Liaison hélicoïdale.",d:5},
 {t:"Vis / mors mobile : elle tourne dans le mors sans le faire tourner. Liaison pivot.",d:5},
 {t:"Le graphe montre toutes les liaisons du mécanisme d’un seul coup d’œil.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.etau(c,T,40,150,.55,'couleur');
  const N=[{x:620,y:130,t:'corps',col:LIA.COL.A},{x:470,y:400,t:'mors',col:LIA.COL.B},{x:790,y:400,t:'vis',col:LIA.CC}];
  LIA.graphe(c,N,[[0,1,'glissière'],[0,2,'hélicoïdale'],[1,2,'pivot']],{n:Math.max(0,ph<=3?ph:3),r:46});
 }}'''

C_SCHEMA = r'''{W:960,H:540,phases:[
 {t:"Le schéma cinématique : on remplace chaque liaison par son symbole.",d:4.5},
 {t:"On garde les couleurs des classes : bleu le corps, orange le mors, vert la vis.",d:5},
 {t:"Les traits relient les symboles d’une même classe.",d:4.5},
 {t:"On voit comment le mécanisme bouge, sans les détails de forme.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const e=K.ease(Math.min(1,p*1.5));
  if(ph===0){ c.globalAlpha=1-.7*e; LIA.etau(c,T,170,120,.95,'couleur'); c.globalAlpha=e; LIA.schemaEtau(c,T,170,170,1.4); c.globalAlpha=1; }
  else { LIA.etau(c,T,20,60,.5,'couleur'); LIA.schemaEtau(c,T,330,160,1.3,{noms:ph>=2}); }
  if(ph===3){ D.carte(c,600,440,330,60,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'schéma = squelette du mécanisme',765,470,{s:15,c:'#166534',w:900}); }
 }}'''

C_CISEAUX = r'''{W:960,H:540,phases:[
 {t:"Les ciseaux : deux lames, et une vis qui les relie.",d:4.5},
 {t:"La vis est serrée sur une lame : elle fait partie de sa classe. 2 classes.",d:5},
 {t:"Une seule liaison : pivot, d’axe perpendiculaire à la feuille.",d:5},
 {t:"Vu suivant son axe, le pivot se dessine par un petit cercle.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  if(ph<2) LIA.ciseaux(c,T,330,270,1.1,'reel'); else LIA.ciseaux(c,T,280,270,.9,'reel');
  if(ph>=1){ D.pastille(c,'lame 1',330+170,200,LIA.COL.A,{s:14}); D.pastille(c,'lame 2 + vis',330+170,340,LIA.COL.B,{s:14}); }
  if(ph>=2){ LIA.graphe(c,[{x:620,y:120,t:'lame 1',col:LIA.COL.A,s:13},{x:860,y:120,t:'lame 2',col:LIA.COL.B,s:13}],[[0,1,'pivot']],{r:44}); }
  if(ph===3){ LIA.ciseaux(c,T,720,370,.5,'schema'); D.t(c,'schéma',720,480,{s:14,c:'#475569',w:800}); }
 }}'''

C_BM = r'''{W:960,H:540,phases:[
 {t:"Le système bielle-manivelle, dans un moteur de voiture ou une pompe.",d:4.5},
 {t:"4 classes : bâti, manivelle, bielle, piston.",d:4.5},
 {t:"Trois pivots et une glissière : le piston coulisse dans le cylindre.",d:5},
 {t:"Le schéma bouge exactement comme le vrai mécanisme.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  if(ph<2) LIA.bm(c,T,230,270,1.1,'reel',{noms:ph===1});
  else { LIA.bm(c,T,150,170,.75,'reel'); LIA.bm(c,T,150,410,.75,'schema',{noms:ph===2});
   LIA.graphe(c,[{x:640,y:110,t:'bâti',col:LIA.COL.A},{x:860,y:110,t:'manivelle',col:LIA.COL.B,s:12},{x:860,y:380,t:'bielle',col:LIA.CC},{x:640,y:380,t:'piston',col:LIA.CD}],[[0,1,'pivot'],[1,2,'pivot'],[2,3,'pivot'],[3,0,'glissière']],{r:44,dy:0}); }
 }}'''

C_METH = r'''{W:960,H:540,phases:[
 {t:"Méthode : 1. colorier les classes d’équivalence.",d:4},
 {t:"2. tracer le graphe : un cercle par classe.",d:4},
 {t:"3. relier les classes en contact et nommer chaque liaison.",d:4.5},
 {t:"4. dessiner le schéma avec les symboles, aux bonnes couleurs.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const x=[30,265,500,735];
  ['Colorier','Graphe','Liaisons','Schéma'].forEach((n,i)=>{ const on=i<=ph; D.carte(c,x[i],60,200,380,on?'#0f4c81':'#cbd5e1',{f:on?'#fff':'#f8fafc',actif:i===ph}); D.t(c,(i+1)+'. '+n,x[i]+100,92,{s:17,c:on?'#0f4c81':'#94a3b8',w:900}); });
  if(ph>=0) LIA.lampe(c,T,85,400,.48);
  if(ph>=1) LIA.graphe(c,[{x:365,y:170,t:'pied',col:LIA.COL.A,s:12},{x:365,y:245,t:'bras 1',col:LIA.COL.B,s:12},{x:365,y:320,t:'bras 2',col:LIA.CC,s:12},{x:365,y:395,t:'tête',col:LIA.CD,s:12}],[],{r:28});
  if(ph>=2){ LIA.graphe(c,[{x:600,y:150,t:'pied',col:LIA.COL.A,s:12},{x:600,y:232,t:'bras 1',col:LIA.COL.B,s:12},{x:600,y:314,t:'bras 2',col:LIA.CC,s:12},{x:600,y:396,t:'tête',col:LIA.CD,s:12}],[[0,1,'pivot'],[1,2,'pivot'],[2,3,'pivot']],{r:28,dx:52}); }
  if(ph>=3) LIA.lampe(c,T,790,400,.48);
 }}'''

COURS = {
 'sections': [
  {'id': 'classes', 'court': 'Classes d’équivalence', 'titre': 'Les classes d’équivalence',
   'chapo': 'Avant d’étudier les liaisons, on regroupe les pièces qui bougent ensemble.',
   'html': '<div id="anC1"></div>' + fbloc('Classe d’équivalence = pièces sans mouvement entre elles', 'Définition') + note('astuce', 'une vis serrée fait partie de la classe des pièces qu’elle serre.')},
  {'id': 'graphe', 'court': 'Graphe des liaisons', 'titre': 'Le graphe des liaisons',
   'chapo': 'Un cercle par classe, un trait par liaison, le nom de la liaison sur le trait.',
   'html': '<div id="anC2"></div>' + etapes(['Un cercle par classe d’équivalence.', 'Un trait entre deux classes en contact.', 'Sur le trait : le nom de la liaison.'])},
  {'id': 'schema', 'court': 'Schéma cinématique', 'titre': 'Le schéma cinématique',
   'chapo': 'Le schéma montre le mouvement du mécanisme avec les symboles des liaisons.',
   'html': '<div id="anC3"></div>' + note('info', 'cinématique vient du grec « kinêma » : le mouvement.')},
  {'id': 'ciseaux', 'court': 'Exemple : ciseaux', 'titre': 'Exemple simple : les ciseaux',
   'chapo': 'Deux classes, une liaison : le mécanisme le plus simple.',
   'html': '<div id="anC4"></div>' + note('piege', 'le pivot vu suivant son axe ne ressemble pas au pivot vu de côté : c’est un petit cercle.')},
  {'id': 'bm', 'court': 'Exemple : bielle-manivelle', 'titre': 'Exemple complet : le système bielle-manivelle',
   'chapo': 'Quatre classes et quatre liaisons transforment une rotation en translation.',
   'html': '<div id="anC5"></div>'},
  {'id': 'methode', 'court': 'Méthode', 'titre': 'La méthode en quatre étapes',
   'chapo': 'Elle marche pour tous les mécanismes, du plus simple au plus complexe.',
   'html': '<div id="anC6"></div>' + etapes(['Colorier les classes d’équivalence.', 'Tracer le graphe : un cercle par classe.', 'Relier les classes et nommer les liaisons.', 'Dessiner le schéma cinématique.'])},
 ],
 'objectifs': '<ul><li>Identifier les classes d’équivalence d’un mécanisme.</li><li>Construire un graphe des liaisons.</li><li>Lire et compléter un schéma cinématique.</li></ul>',
 'competences': '<ul><li>Décrire le fonctionnement d’un objet technique par un schéma.</li><li>Lire une représentation normalisée.</li><li>Associer un modèle à un objet réel.</li></ul>',
 'questions': '<p>Partie 3 sur 6. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Une classe d’équivalence regroupe les pièces qui n’ont aucun mouvement entre elles.</li>
<li>Le graphe des liaisons : un cercle par classe, un trait par liaison, avec son nom.</li>
<li>Le schéma cinématique remplace chaque liaison par son symbole, avec une couleur par classe.</li>
<li>Le schéma montre le mouvement du mécanisme, sans les détails de forme.</li></ul>''',
 'anims': {'anC1': C_CLASSES, 'anC2': C_GRAPHE, 'anC3': C_SCHEMA, 'anC4': C_CISEAUX, 'anC5': C_BM, 'anC6': C_METH},
}

C_FIG = r'''{W:960,H:470,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  if(ph===0) LIA.etau(c,T,190,150,1,'gris');
  if(ph===1) LIA.etau(c,T,190,150,1,'couleur',{noms:true});
  if(ph===2){ LIA.etau(c,T,20,140,.5,'couleur'); LIA.graphe(c,[{x:640,y:110,t:'corps',col:LIA.COL.A},{x:500,y:360,t:'mors',col:LIA.COL.B},{x:800,y:360,t:'vis',col:LIA.CC}],[[0,1,'?'],[0,2,'?'],[1,2,'?']],{r:46}); }
  if(ph===3) LIA.ciseaux(c,T,420,235,1.1,'reel');
  if(ph===4) LIA.bm(c,T,280,235,1.1,'reel',{noms:true});
  if(ph===5) LIA.bm(c,T,330,260,1.2,'schema');
  if(ph===6) LIA.lampe(c,T,420,400,1);
  if(ph===7) LIA.schemaEtau(c,T,250,130,1.5);
 }}''' % ','.join('{t:"%d"}' % i for i in range(8))
def F(n, leg): return (C_FIG, n, leg)
LI = ['pivot', 'glissière', 'hélicoïdale', 'pivot glissant', 'appui plan', 'rotule']
def nom(bon): return {'q': 'Liaison :', 'cols': 3, 'c': [(x, x == bon) for x in LI]}

C_FIG2 = r'''{W:960,H:470,phases:[{t:"0"},{t:"1"},{t:"2"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); c.fillStyle='#e2e8f0'; c.fillRect(478,30,3,410);
  if(ph===0){ LIA.ciseaux(c,T,240,235,.8,'reel'); LIA.graphe(c,[{x:610,y:235,t:'lame 1',col:LIA.COL.A},{x:830,y:235,t:'lame 2',col:LIA.COL.B}],[[0,1,'?']],{r:46}); }
  if(ph===1){ LIA.bm(c,T,110,235,.72,'reel'); LIA.graphe(c,[{x:600,y:110,t:'bâti',col:LIA.COL.A},{x:850,y:110,t:'manivelle',col:LIA.COL.B},{x:850,y:360,t:'bielle',col:LIA.CC},{x:600,y:360,t:'piston',col:LIA.CD}],[[0,1,'?'],[1,2,'?'],[2,3,'?'],[3,0,'?']],{r:44}); }
  if(ph===2){ LIA.lampe(c,T,210,440,.92); LIA.graphe(c,[{x:600,y:110,t:'pied',col:LIA.COL.A},{x:850,y:110,t:'bras 1',col:LIA.COL.B},{x:850,y:360,t:'bras 2',col:LIA.CC},{x:600,y:360,t:'tête',col:LIA.CD}],[[0,1,'?'],[1,2,'?'],[2,3,'?']],{r:44}); }
 }}'''
def F2(n, leg): return (C_FIG2, n, leg)
def li(bon, autres): return {'q': 'Nom de la liaison :', 'cols': 2, 'c': [(x, x == bon) for x in [bon] + autres]}
MISSIONS = [
 {'id': 'C1', 'fig': F(0, 'Étau en fonctionnement'), 'q': 'Classes', 'titre': 'Combien de groupes ?',
  'enonce': 'Observe l’étau. Combien de groupes de pièces bougent différemment ?', 'champs': [('classes d’équivalence', 3, '', .001)],
  'mini_titre': 'les classes d’équivalence', 'mini': '<div id="mC1"></div>',
  'reso': etapes(['Le corps et le mors fixe ne bougent jamais : classe 1.', 'Le mors mobile glisse : classe 2.', 'La vis tourne et avance : classe 3.'])},
 {'id': 'C2', 'fig': F(1, 'Étau colorié'), 'q': 'Classes', 'titre': 'Qui est avec le corps ?',
  'enonce': 'Quelles pièces font partie de la même classe que le corps ?',
  'qcm': {'q': 'Plusieurs réponses :', 'multi': True, 'cols': 2, 'c': [('le mors fixe', True), ('les petites vis du mors fixe', True), ('le mors mobile', False), ('la vis de manœuvre', False)]},
  'reso': etapes(['Le mors fixe est vissé au corps : même classe.', 'Les petites vis sont serrées : même classe.', 'Le mors mobile et la vis bougent : autres classes.'])},
 {'id': 'C3', 'fig': F(1, 'Étau colorié'), 'q': 'Liaison', 'titre': 'Mors mobile / corps',
  'enonce': 'Le mors mobile ne peut que glisser sur le corps.', 'qcm': nom('glissière'),
  'reso': etapes(['Une seule translation, aucune rotation.', 'Liaison glissière.'])},
 {'id': 'C4', 'fig': F(1, 'Étau colorié'), 'q': 'Liaison', 'titre': 'Vis / corps',
  'enonce': 'La vis tourne dans le taraudage du corps et avance en même temps.', 'qcm': nom('hélicoïdale'),
  'reso': etapes(['Rotation et translation liées par le filetage.', 'Liaison hélicoïdale.'])},
 {'id': 'C5', 'fig': F(1, 'Étau colorié'), 'q': 'Liaison', 'titre': 'Vis / mors mobile',
  'enonce': 'La vis pousse le mors mobile. Elle tourne dans le mors sans le faire tourner.', 'qcm': nom('pivot'),
  'reso': etapes(['Par rapport au mors, la vis ne fait que tourner.', 'Elle ne peut pas coulisser dans le mors : liaison pivot.'])},
 {'id': 'C6', 'fig': F(2, 'Graphe à compléter'), 'q': 'Graphe', 'titre': 'Le graphe de l’étau',
  'enonce': 'Combien de liaisons dans le graphe de l’étau ? Combien de classes ?',
  'champs': [('liaisons', 3, '', .001), ('classes', 3, '', .001)],
  'reso': etapes(['Trois cercles : corps, mors, vis.', 'Trois traits : glissière, hélicoïdale, pivot.'])},
 {'id': 'C7', 'fig': F(7, 'Schéma de l’étau'), 'q': 'Schéma', 'titre': 'Lire le schéma',
  'enonce': 'Dans le schéma, quel symbole relie le vert et le bleu ?', 'qcm': nom('hélicoïdale'),
  'reso': etapes(['Le rectangle bleu à traits en biais entoure l’axe vert.', 'C’est le symbole de l’hélicoïdale : vis / corps.'])},
 {'id': 'C8', 'fig': F(3, 'Ciseaux'), 'q': 'Classes', 'titre': 'Les ciseaux',
  'enonce': 'Combien de classes d’équivalence ? Quelle liaison entre les lames ?',
  'champs': [('classes', 2, '', .001)], 'qcm': nom('pivot'),
  'reso': etapes(['La vis est serrée sur une lame : 2 classes.', 'Les lames tournent l’une par rapport à l’autre : pivot.'])},
 {'id': 'C9', 'fig': F(4, 'Système bielle-manivelle'), 'q': 'Classes', 'titre': 'Le moteur',
  'enonce': 'Combien de classes d’équivalence dans ce système bielle-manivelle ?', 'champs': [('classes', 4, '', .001)],
  'reso': etapes(['Bâti, manivelle, bielle, piston.', '4 classes d’équivalence.'])},
 {'id': 'C10', 'fig': F(4, 'Système bielle-manivelle'), 'q': 'Liaison', 'titre': 'Piston / bâti',
  'enonce': 'Le piston coulisse dans le cylindre sans tourner. Quelle liaison ?', 'qcm': nom('glissière'),
  'reso': etapes(['Une seule translation dans le cylindre.', 'Liaison glissière.'])},
 {'id': 'C11', 'fig': F(5, 'Schéma bielle-manivelle'), 'q': 'Schéma', 'titre': 'Les petits cercles',
  'enonce': 'Dans ce schéma, que représentent les petits cercles ?',
  'qcm': {'q': 'Réponse :', 'c': [('des liaisons pivot vues suivant leur axe', True), ('des billes', False), ('des rotules', False), ('des trous', False)]},
  'champs': [('nombre de pivots', 3, '', .001)],
  'reso': etapes(['Un pivot vu suivant son axe se dessine par un cercle.', 'Il y en a trois : bâti/manivelle, manivelle/bielle, bielle/piston.'])},
 {'id': 'C12', 'fig': F(6, 'Lampe de bureau'), 'q': 'Classes', 'titre': 'La lampe articulée',
  'enonce': 'Compte les classes d’équivalence et les liaisons de la lampe.',
  'champs': [('classes', 4, '', .001), ('liaisons', 3, '', .001)], 'qcm': {'q': 'Ces liaisons sont des :', 'cols': 3, 'c': [('pivots', True), ('glissières', False), ('rotules', False)]},
  'reso': etapes(['Pied, bras 1, bras 2, tête : 4 classes.', 'Trois articulations qui tournent : 3 pivots.'])},
 {'id': 'C13', 'fig': F(5, 'Schéma bielle-manivelle'), 'q': 'Schéma', 'titre': 'Les couleurs',
  'enonce': 'Dans un schéma cinématique, une couleur représente :',
  'qcm': {'q': 'Réponse :', 'c': [('une classe d’équivalence', True), ('une liaison', False), ('une matière', False), ('un mouvement', False)]},
  'reso': etapes(['Chaque couleur = un groupe de pièces qui bougent ensemble.', 'C’est une classe d’équivalence.'])},
 {'id': 'C14', 'fig': F2(0, 'Ciseaux et leur graphe'), 'q': 'Graphe', 'titre': 'Le graphe des ciseaux',
  'enonce': 'Le graphe des ciseaux a deux classes. Combien de liaisons ? Laquelle ?',
  'champs': [('nombre de liaisons', 1, '', .001)], 'qcm': li('pivot', ['glissière', 'rotule', 'encastrement']),
  'reso': etapes(['Deux classes reliées par un seul trait : 1 liaison.', 'Les lames tournent autour de la vis : pivot.'])},
 {'id': 'C15', 'fig': F2(1, 'Bielle-manivelle et son graphe'), 'q': 'Graphe', 'titre': 'Compter les liaisons',
  'enonce': 'Observe le graphe du système bielle-manivelle. Compte les liaisons, puis les pivots.',
  'champs': [('nombre de liaisons', 4, '', .001), ('nombre de pivots', 3, '', .001)],
  'reso': etapes(['4 traits dans le graphe : 4 liaisons.', 'Bâti/manivelle, manivelle/bielle, bielle/piston : 3 pivots.', 'Piston/bâti : la 4e est une glissière.'])},
 {'id': 'C16', 'fig': F2(1, 'Bielle-manivelle et son graphe'), 'q': 'Liaison', 'titre': 'Bielle / piston',
  'enonce': 'La bielle est reliée au piston par un axe. Quelle liaison ?',
  'qcm': li('pivot', ['glissière', 'pivot glissant', 'encastrement']),
  'reso': etapes(['L’axe permet à la bielle de basculer par rapport au piston.', 'Une seule rotation : pivot.'])},
 {'id': 'C17', 'fig': F2(2, 'Lampe articulée et son graphe'), 'q': 'Graphe', 'titre': 'Le graphe de la lampe',
  'enonce': 'Compte les classes et les liaisons de la lampe articulée.',
  'champs': [('nombre de classes', 4, '', .001), ('nombre de liaisons', 3, '', .001)],
  'qcm': li('pivot', ['glissière', 'rotule', 'appui plan']) | {'q': 'Toutes ces liaisons sont des :'},
  'reso': etapes(['4 cercles : pied, bras 1, bras 2, tête.', '3 traits : 3 liaisons.', 'Chaque articulation tourne autour d’un axe : 3 pivots.'])},
 {'id': 'C18', 'fig': F(4, 'Système bielle-manivelle'), 'q': 'Classes', 'titre': 'Le cylindre',
  'enonce': 'Le cylindre est fixé au bâti par des vis. Dans quelle classe le ranger ?',
  'qcm': {'q': 'Le cylindre est dans la classe :', 'c': [('du bâti', True), ('du piston', False), ('de la bielle', False), ('une classe à lui seul', False)]},
  'reso': etapes(['Les vis empêchent tout mouvement entre cylindre et bâti.', 'Pas de mouvement entre eux : même classe que le bâti.'])},
 {'id': 'C19', 'fig': F(5, 'Schéma bielle-manivelle'), 'q': 'Schéma', 'titre': 'Lire les symboles',
  'enonce': 'Compte les couleurs du schéma, puis les symboles de glissière.',
  'champs': [('nombre de classes', 4, '', .001), ('symboles de glissière', 1, '', .001)],
  'reso': etapes(['Une couleur par classe : bâti, manivelle, bielle, piston, soit 4 classes.', 'Un seul symbole de glissière : entre le piston et le bâti.'])},
]

TP = {'titre': 'TP — Classes, graphes et schémas', 'sous': 'Étau, ciseaux, moteur, lampe : colorie les classes, trace les graphes et lis les schémas.',
      'intro': note('info', 'garde ton cahier ouvert : recopie le graphe et le schéma de l’étau.'),
      'missions': MISSIONS, 'anims': {'mC1': C_CLASSES}}

JEU_JS = r'''
ARC.stack('jeu',{cle:'arc-c',titre:'La tour cinématique',sous:'Jeu de la partie 3',
 regle:'Réponds juste pour garder un bloc entier, puis lâche-le pile sur la tour. Une erreur rétrécit le bloc. Monte le plus haut possible.',
 Q:[{q:'Dans un graphe, un cercle représente :',c:['une classe','une liaison','un mouvement'],r:0,ex:'Cercle = classe.'},
  {q:'Dans un graphe, un trait représente :',c:['une liaison','une classe','une pièce'],r:0,ex:'Trait = liaison.'},
  {q:'Une classe d’équivalence regroupe :',c:['des pièces sans mouvement entre elles','des pièces de même matière','toutes les vis'],r:0,ex:'Elles bougent ensemble.'},
  {q:'Une vis serrée appartient à :',c:['la classe des pièces serrées','une classe à part','aucune classe'],r:0,ex:'Elle ne bouge pas par rapport à elles.'},
  {q:'Combien de classes dans l’étau ?',c:['3','2','4'],r:0,ex:'Corps, mors mobile, vis.'},
  {q:'Combien de classes dans les ciseaux ?',c:['2','3','4'],r:0,ex:'La vis est serrée sur une lame.'},
  {q:'Combien de classes dans la bielle-manivelle ?',c:['4','3','2'],r:0,ex:'Bâti, manivelle, bielle, piston.'},
  {q:'Liaison mors mobile / corps de l’étau :',c:['glissière','pivot','hélicoïdale'],r:0,ex:'Le mors coulisse.'},
  {q:'Liaison vis / corps de l’étau :',c:['hélicoïdale','glissière','pivot'],r:0,ex:'Elle tourne et avance.'},
  {q:'Liaison piston / bâti :',c:['glissière','pivot','rotule'],r:0,ex:'Il coulisse dans le cylindre.'},
  {q:'Liaison manivelle / bâti :',c:['pivot','glissière','encastrement'],r:0,ex:'Elle tourne autour de son axe.'},
  {q:'Dans un schéma, une couleur =',c:['une classe','une liaison','un mouvement'],r:0,ex:'Une couleur par classe.'},
  {q:'Le schéma cinématique montre :',c:['les mouvements possibles','la forme exacte','la matière'],r:0,ex:'Pas la forme réelle.'},
  {q:'Un pivot vu de bout se dessine :',c:['par un petit cercle','par un carré','par une croix'],r:0,ex:'Cercle = pivot vu suivant son axe.'},
  {q:'La lampe articulée a :',c:['3 pivots','2 pivots','4 pivots'],r:0,ex:'Pied/bras 1, bras 1/bras 2, bras 2/tête.'},
  {q:'Deux pièces soudées sont :',c:['dans la même classe','dans deux classes','en liaison pivot'],r:0,ex:'Aucun mouvement entre elles.'},
  {q:'Sur le graphe, on écrit sur chaque trait :',c:['le nom de la liaison','le nom de la pièce','la couleur'],r:0,ex:'Le nom de la liaison.'},
  {q:'On fait d’abord :',c:['les classes','le schéma','les calculs'],r:0,ex:'Classes, puis graphe, puis schéma.'}]});
ARC.flappy('jeu2',{cle:'arc-c2',titre:'Flappy Vis : vrai ou faux',sous:'Bonus',
 regle:'Fais voler la vis et traverse l’ouverture qui porte la bonne réponse. 3 erreurs et c’est fini.',
 Q:[{q:'Le cercle d’un graphe est une liaison.',bon:'faux',faux:'vrai'},
  {q:'Une couleur = une classe d’équivalence.',bon:'vrai',faux:'faux'},
  {q:'L’étau a 3 classes.',bon:'vrai',faux:'faux'},
  {q:'Les ciseaux ont 3 classes.',bon:'faux',faux:'vrai'},
  {q:'Vis / corps de l’étau : glissière.',bon:'faux',faux:'vrai'},
  {q:'Le piston est en glissière avec le bâti.',bon:'vrai',faux:'faux'},
  {q:'Le schéma montre la forme exacte.',bon:'faux',faux:'vrai'},
  {q:'Deux pièces soudées : même classe.',bon:'vrai',faux:'faux'},
  {q:'La lampe articulée a 3 pivots.',bon:'vrai',faux:'faux'},
  {q:'La bielle-manivelle a 4 classes.',bon:'vrai',faux:'faux'}]});
'''
JEU = {'titre': 'La tour cinématique', 'sous': 'Réponds juste pour empiler les blocs le plus haut possible, puis fais voler la vis dans le vrai ou faux.', 'chips': ['Tour à empiler', 'Flappy bonus', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : Flappy Vis</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Classes, graphes et schémas', 'sous': '12 questions, note sur 20.', 'texte': 'Classes d’équivalence, graphe des liaisons, schéma cinématique.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Une classe d’équivalence regroupe :',c:['des pièces sans mouvement entre elles','des pièces de même matière','des pièces de même couleur réelle','toutes les vis'],r:0},
 {q:'Dans un graphe des liaisons, un trait représente :',c:['une liaison','une classe','une pièce','un mouvement'],r:0},
 {q:'Dans un schéma cinématique, chaque couleur représente :',c:['une classe d’équivalence','une liaison','une matière','une force'],r:0},
 {type:'num',q:'Combien de classes d’équivalence dans l’étau ?',r:3,rs:'3',u:'',tol:.001},
 {type:'num',q:'Combien de classes d’équivalence dans une paire de ciseaux ?',r:2,rs:'2',u:'',tol:.001},
 {type:'num',q:'Combien de classes dans le système bielle-manivelle ?',r:4,rs:'4',u:'',tol:.001},
 {q:'Étau : liaison mors mobile / corps ?',c:['glissière','pivot','hélicoïdale','rotule'],r:0},
 {q:'Étau : liaison vis / corps ?',c:['hélicoïdale','pivot','glissière','encastrement'],r:0},
 {q:'Étau : liaison vis / mors mobile ?',c:['pivot','glissière','hélicoïdale','appui plan'],r:0},
 {q:'Un pivot vu suivant son axe se dessine par :',c:['un petit cercle','un rectangle','deux traits parallèles','une boule'],r:0},
 {q:'Une vis qui serre deux pièces ensemble :',c:['fait partie de leur classe','forme une classe à elle seule','est une liaison pivot','n’apparaît pas dans le graphe'],r:0},
 {q:'L’ordre de la méthode est :',c:['classes, graphe, schéma','schéma, graphe, classes','graphe, classes, schéma','schéma, classes, graphe'],r:0}]'''}

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#1e3a8a'); g.addColorStop(1,'#0e7490'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.94)'; D.boite(c,30,40,580,320,22); c.fill(); LIA.bm(c,T,120,150,.55,'reel'); LIA.bm(c,T,120,290,.55,'schema'); LIA.graphe(c,[{x:460,y:110,t:'bâti',col:LIA.COL.A,s:11},{x:560,y:200,t:'manivelle',col:LIA.COL.B,s:10},{x:460,y:290,t:'bielle',col:LIA.CC,s:11},{x:370,y:200,t:'piston',col:LIA.CD,s:11}],[[0,1,''],[1,2,''],[2,3,''],[3,0,'']],{r:34}); }'''

S = {'court': 'Partie 3 · Schéma cinématique', 'titre': 'Partie 3 — Classes, graphe et schéma cinématique', 'couleurs': ('#0e7490', '#155e75', '#cffafe'),
 'sous': 'Regrouper les pièces qui bougent ensemble, tracer le graphe des liaisons et dessiner le schéma cinématique d’un mécanisme réel.',
 'chips': ['6 parties de cours', '4 mécanismes animés', '19 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
