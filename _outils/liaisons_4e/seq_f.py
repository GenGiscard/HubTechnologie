# Partie 6 — Analyser un mécanisme complet (bilan de la séquence)
from gen import note, fbloc, etapes

F_METH = r'''{W:960,H:540,phases:[
 {t:"Étape 1 : observer. Le moteur tourne, le portail glisse. Entrée : rotation, sortie : translation.",d:5.5},
 {t:"Étape 2 : colorier les classes d’équivalence. Bâti, pignon, portail.",d:5},
 {t:"Étape 3 : nommer les liaisons avec le bâti. Portail : glissière. Pignon : pivot.",d:5.5},
 {t:"Étape 4 : identifier le mécanisme : pignon et crémaillère.",d:5},
 {t:"Étape 5 : calculer. Ici : combien de tours pour ouvrir le portail ?",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.portail(c,T,370,300,1,{noms:ph>=1});
  const st=['Observer','Classes','Liaisons','Mécanisme','Calcul']; st.forEach((n,i)=>{ const on=i<=ph; D.carte(c,30+i*184,26,170,48,on?'#0f4c81':'#cbd5e1',{f:i===ph?'#0f4c81':'#fff'}); D.t(c,(i+1)+'. '+n,115+i*184,50,{s:15,c:i===ph?'#fff':(on?'#0f4c81':'#94a3b8'),w:900}); });
  if(ph===0){ D.pastille(c,'entrée : rotation du moteur',370,430,'#b45309',{s:14}); D.pastille(c,'sortie : translation du portail',370,470,LIA.COL.B,{s:14}); }
  if(ph===2){ D.carte(c,700,110,240,96,'#0f172a',{f:'#fff'}); D.t(c,'portail / bâti : glissière',820,142,{s:14,c:LIA.COL.B,w:900}); D.t(c,'pignon / bâti : pivot',820,176,{s:14,c:'#b45309',w:900}); }
  if(ph===3){ D.carte(c,700,110,240,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'pignon-crémaillère',820,145,{s:17,c:'#166534',w:900}); }
  if(ph===4){ D.carte(c,690,100,260,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'n = d ÷ (π × D)',820,138,{s:20,c:'#166534',w:900}); D.t(c,'4000 ÷ (3,14 × 50) ≈ 25,5 tours',820,176,{s:14,c:'#166534',w:800}); }
 }}'''

F_VELO = r'''{W:960,H:540,phases:[
 {t:"La transmission d’un vélo : plateau, chaîne, pignon, roue.",d:5},
 {t:"Pédalier / cadre : pivot. Roue / cadre : pivot. La chaîne transmet la rotation.",d:5.5},
 {t:"Compte les tours : le plateau a 32 dents, le pignon 12. La roue tourne plus vite.",d:7},
 {t:"Tours de roue = tours de pédalier × Z1 ÷ Z2. Puis distance = tours × π × D.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.velo(c,T,360,300,1,{compte:ph===2,noms:ph>=1});
  if(ph===1){ D.pastille(c,'pivot',250,350,'#0f172a',{s:13}); D.pastille(c,'pivot',530,340,'#0f172a',{s:13}); }
  if(ph===3){ D.carte(c,640,80,300,150,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'32 ÷ 12 ≈ 2,67 tours',790,120,{s:18,c:'#166534',w:900}); D.t(c,'de roue par tour de pédale',790,150,{s:13,c:'#166534',w:700}); D.t(c,'roue de 0,7 m :',790,184,{s:13,c:'#475569',w:700}); D.t(c,'2,67 × 3,14 × 0,7 ≈ 5,9 m',790,210,{s:15,c:'#0f4c81',w:900}); }
 }}'''

F_MOTEUR = r'''{W:960,H:540,phases:[
 {t:"Dans un moteur, le piston pousse la bielle qui fait tourner la manivelle (le vilebrequin).",d:5.5},
 {t:"À chaque tour de manivelle, le piston fait un aller et un retour.",d:5},
 {t:"À 3000 tr/min, le piston fait donc 3000 allers-retours par minute !",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.meca(c,'bmc',T,430,280,1.15);
  if(ph>=1){ const t=T*1.6/(2*Math.PI); D.carte(c,640,400,290,90,'#0f4c81',{f:'#fff'}); D.t(c,'tours : '+Math.floor(t),785,430,{s:16,c:'#0f4c81',w:900}); D.t(c,'allers-retours : '+Math.floor(t),785,462,{s:16,c:'#7c3aed',w:900}); }
 }}'''

F_SYNTH = r'''{W:960,H:540,phases:[
 {t:"Partie 1 : 6 mouvements, tableau des mouvements, degrés de liberté.",d:3.5},
 {t:"Partie 2 : dix liaisons, leurs noms et leurs symboles.",d:3.5},
 {t:"Partie 3 : classes d’équivalence, graphe, schéma cinématique.",d:3.5},
 {t:"Partie 4 : solutions technologiques : vis, roulements, glissières.",d:3.5},
 {t:"Partie 5 : transmettre et transformer, avec les formules.",d:3.5},
 {t:"Partie 6 : tout réunir pour analyser un vrai mécanisme.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const cx=480, cy=275;
  const P=[['Mouvements','Tx … Rz · ddl'],['Liaisons','10 symboles'],['Schémas','classes · graphe'],['Solutions','roulements · vis'],['Mécanismes','formules'],['Analyse','cas réels']], col=['#0f4c81','#1d4ed8','#0e7490','#b45309','#15803d','#7c3aed'];
  P.forEach(([a,b],i)=>{ const ang=-Math.PI/2+i*Math.PI/3, x=cx+300*Math.cos(ang), y=cy+190*Math.sin(ang); c.strokeStyle=i<=ph?col[i]:'#cbd5e1'; c.lineWidth=3; c.beginPath(); c.moveTo(cx,cy); c.lineTo(x,y); c.stroke(); });
  D.carte(c,cx-110,cy-40,220,80,'#0f172a',{f:'#0f172a'}); D.t(c,'Liaisons',cx,cy-6,{s:22,c:'#fff',w:900}); D.t(c,'mécaniques',cx,cy+20,{s:16,c:'#cbd5e1',w:800});
  P.forEach(([a,b],i)=>{ const ang=-Math.PI/2+i*Math.PI/3, x=cx+300*Math.cos(ang), y=cy+190*Math.sin(ang), on=i<=ph; D.carte(c,x-95,y-34,190,68,on?col[i]:'#cbd5e1',{f:on?'#fff':'#f8fafc',actif:i===ph}); D.t(c,(i+1)+'. '+a,x,y-8,{s:16,c:on?col[i]:'#94a3b8',w:900}); D.t(c,b,x,y+16,{s:12,c:on?'#475569':'#cbd5e1',w:700}); });
 }}'''

COURS = {
 'sections': [
  {'id': 'methode', 'court': 'La démarche complète', 'titre': 'Analyser un mécanisme en cinq étapes',
   'chapo': 'On réunit tout ce qu’on a appris, sur un portail coulissant motorisé.',
   'html': '<div id="anF1"></div>' + etapes(['Observer le mouvement d’entrée et de sortie.', 'Colorier les classes d’équivalence.', 'Nommer les liaisons.', 'Identifier le mécanisme.', 'Faire le calcul demandé.'])},
  {'id': 'velo', 'court': 'Cas : le vélo', 'titre': 'Étude de cas : la transmission du vélo',
   'chapo': 'Plateau, chaîne et pignon : une transmission comme les engrenages.',
   'html': '<div id="anF2"></div>' + note('astuce', 'grand plateau et petit pignon : la roue tourne vite, mais il faut forcer plus.')},
  {'id': 'moteur', 'court': 'Cas : le moteur', 'titre': 'Étude de cas : le moteur à piston',
   'chapo': 'Le système bielle-manivelle fonctionne ici à l’envers : la translation donne la rotation.',
   'html': '<div id="anF3"></div>'},
  {'id': 'synthese', 'court': 'Synthèse', 'titre': 'La carte de la séquence',
   'chapo': 'Six parties, un seul objectif : comprendre comment bougent les mécanismes.',
   'html': '<div id="anF4"></div>' + fbloc('Mouvement → liaison → schéma → solution → mécanisme', 'Le fil de la séquence')},
 ],
 'objectifs': '<ul><li>Analyser un mécanisme réel de bout en bout.</li><li>Réinvestir les liaisons, les schémas et les formules.</li><li>Justifier une réponse par une démarche.</li></ul>',
 'competences': '<ul><li>Analyser le fonctionnement et la structure d’un objet.</li><li>Identifier les flux et les mouvements.</li><li>Effectuer des calculs et présenter une démarche.</li></ul>',
 'questions': '<p>Partie 6 sur 6. Durée conseillée : deux séances, dont l’évaluation finale.</p>',
 'trace': '''<ul><li>Pour analyser un mécanisme : observer, colorier les classes, nommer les liaisons, identifier le mécanisme, calculer.</li>
<li>Portail coulissant : glissière avec le sol, pignon en pivot, pignon-crémaillère : n = d ÷ (π × D).</li>
<li>Vélo : tours de roue = tours de pédalier × Z1 ÷ Z2.</li>
<li>Moteur : un tour de manivelle = un aller-retour du piston ; course = 2 × R.</li></ul>''',
 'anims': {'anF1': F_METH, 'anF2': F_VELO, 'anF3': F_MOTEUR, 'anF4': F_SYNTH},
}

F_FIG = r'''{W:960,H:470,phases:[{t:"0"},{t:"1"},{t:"2"},{t:"3"},{t:"4"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  if(ph===0) LIA.portail(c,T,480,270,1.05,{noms:true});
  if(ph===1) LIA.velo(c,T,450,250,1,{});
  if(ph===2) LIA.velo(c,T,450,250,1,{Z1:44,Z2:11});
  if(ph===3) LIA.meca(c,'bmc',T,560,240,1.05);
  if(ph===4) LIA.etau(c,T,190,150,1,'couleur',{noms:true});
 }}'''
def F(n, leg): return (F_FIG, n, leg)
LI = ['pivot', 'glissière', 'hélicoïdale', 'pivot glissant', 'encastrement', 'rotule']
def nom(bon): return {'q': 'Liaison :', 'cols': 3, 'c': [(x, x == bon) for x in LI]}

def li(bon, autres): return {'q': 'Nom de la liaison :', 'cols': 2, 'c': [(x, x == bon) for x in [bon] + autres]}
MISSIONS = [
 {'id': 'F1', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Portail', 'titre': 'Entrée et sortie', 'enonce': 'Le moteur fait tourner le pignon. Que fait le portail ?',
  'qcm': {'q': 'Le mécanisme :', 'cols': 2, 'c': [('transforme une rotation en translation', True), ('transmet une rotation', False)]},
  'reso': etapes(['Entrée : rotation du pignon.', 'Sortie : translation du portail : transformation.'])},
 {'id': 'F2', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Portail', 'titre': 'Les classes', 'enonce': 'Compte les classes d’équivalence : bâti (sol, rail, moteur), pignon, portail (avec sa crémaillère).',
  'champs': [('classes', 3, '', .001)], 'reso': etapes(['La crémaillère est vissée sur le portail : même classe.', 'Bâti, pignon, portail : 3 classes (on néglige les galets).'])},
 {'id': 'F3', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Portail', 'titre': 'Portail / sol', 'enonce': 'Le portail roule sur le rail sans pouvoir tourner ni se soulever. Liaison équivalente ?', 'qcm': nom('glissière'),
  'reso': etapes(['Une seule translation, le long du rail.', 'Liaison glissière.'])},
 {'id': 'F4', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Portail', 'titre': 'Pignon / bâti', 'enonce': 'Le pignon tourne sur l’axe du moteur fixé au sol.', 'qcm': nom('pivot'),
  'reso': etapes(['Une seule rotation.', 'Liaison pivot.'])},
 {'id': 'F5', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Calcul', 'titre': 'Une ouverture complète', 'enonce': 'Le pignon a un diamètre de 50 mm. Le portail doit avancer de 4 m (4000 mm). π = 3,14.',
  'donnees': ['D = 50 mm', 'd = 4000 mm', 'π = 3,14'], 'champs': [('tours', 25.48, 'tr', .1)],
  'reso': etapes(['Un tour fait avancer de π × D = 3,14 × 50 = 157 mm.', 'n = 4000 ÷ 157 ≈ 25,5 tours.'])},
 {'id': 'F6', 'fig': F(1, 'Transmission du vélo'), 'q': 'Vélo', 'titre': 'Le pédalier', 'enonce': 'Le pédalier tourne par rapport au cadre.', 'qcm': nom('pivot'),
  'reso': etapes(['Une seule rotation autour de l’axe du pédalier.', 'Liaison pivot, réalisée par des roulements.'])},
 {'id': 'F7', 'fig': F(1, 'Plateau 32 dents, pignon 12 dents'), 'q': 'Vélo', 'titre': 'Transmettre ou transformer ?', 'enonce': 'Le plateau entraîne le pignon de la roue par la chaîne.',
  'qcm': {'q': 'La chaîne :', 'cols': 2, 'c': [('transmet une rotation', True), ('transforme en translation', False)]},
  'qcms': [{'q': 'Le pignon tourne :', 'cols': 2, 'c': [('dans le même sens que le plateau', True), ('en sens inverse', False)]}],
  'reso': etapes(['Rotation → rotation : transmission.', 'Comme les poulies, la chaîne garde le sens de rotation.'])},
 {'id': 'F8', 'fig': F(1, 'Plateau 32 dents, pignon 12 dents'), 'q': 'Calcul', 'titre': 'Tours de roue', 'enonce': 'Pour un tour de pédalier, combien de tours fait la roue ? Plateau 32 dents, pignon 12 dents.',
  'donnees': ['Z1 = 32', 'Z2 = 12', 'n1 = 1 tour'], 'champs': [('tours de roue', 2.67, 'tr', .02)],
  'reso': etapes(['tours de roue = 1 × 32 ÷ 12', '≈ 2,67 tours'])},
 {'id': 'F9', 'fig': F(2, 'Plateau 44 dents, pignon 11 dents'), 'q': 'Calcul', 'titre': 'Le grand braquet', 'enonce': 'Le cycliste passe sur le plateau de 44 dents et le pignon de 11 dents.',
  'donnees': ['Z1 = 44', 'Z2 = 11'], 'champs': [('tours de roue par tour de pédale', 4, 'tr', .02)],
  'reso': etapes(['44 ÷ 11 = 4 tours de roue par tour de pédale.'])},
 {'id': 'F10', 'fig': F(2, 'Plateau 44 dents, pignon 11 dents'), 'q': 'Calcul', 'titre': 'La distance parcourue', 'enonce': 'Avec ce braquet (4 tours de roue par tour de pédale), la roue mesure 0,7 m de diamètre. π = 3,14.',
  'donnees': ['4 tours de roue', 'D = 0,7 m'], 'champs': [('distance par tour de pédale', 8.79, 'm', .03)],
  'reso': etapes(['Un tour de roue : 3,14 × 0,7 = 2,198 m.', '4 tours : 4 × 2,198 ≈ 8,79 m.'])},
 {'id': 'F11', 'fig': F(3, 'Moteur à piston'), 'q': 'Moteur', 'titre': 'La course', 'enonce': 'La manivelle (le vilebrequin) mesure R = 42 mm entre ses deux axes.',
  'donnees': ['R = 42 mm'], 'champs': [('course', 84, 'mm', .2)], 'reso': etapes(['course = 2 × R = 2 × 42 = 84 mm'])},
 {'id': 'F12', 'fig': F(3, 'Moteur à piston'), 'q': 'Moteur', 'titre': 'Allers-retours', 'enonce': 'Le moteur tourne à 2500 tr/min. Combien d’allers-retours du piston par minute ?',
  'champs': [('allers-retours', 2500, '/min', .5)], 'reso': etapes(['Un tour = un aller-retour.', '2500 allers-retours par minute.'])},
 {'id': 'F13', 'fig': F(4, 'Étau'), 'q': 'Étau', 'titre': 'Serrer une pièce', 'enonce': 'La vis de l’étau a un pas de 2 mm. Les mors sont écartés de 30 mm de trop.',
  'donnees': ['pas = 2 mm', 'd = 30 mm'], 'champs': [('tours', 15, 'tr', .01)], 'reso': etapes(['n = d ÷ pas', 'n = 30 ÷ 2 = 15 tours'])},
 {'id': 'F14', 'fig': F(4, 'Étau'), 'q': 'Étau', 'titre': 'Le bilan de l’étau', 'enonce': 'Quelles liaisons trouve-t-on dans l’étau ?',
  'qcm': {'q': 'Plusieurs réponses :', 'multi': True, 'cols': 3, 'c': [('glissière', True), ('hélicoïdale', True), ('pivot', True), ('rotule', False), ('sphère-plan', False), ('appui plan', False)]},
  'reso': etapes(['Mors mobile / corps : glissière.', 'Vis / corps : hélicoïdale.', 'Vis / mors mobile : pivot.'])},
 {'id': 'F15', 'fig': F(0, 'Portail coulissant motorisé'), 'q': 'Portail', 'titre': 'Pignon et crémaillère',
  'enonce': 'Le pignon du moteur entraîne la crémaillère fixée sous le portail. Que fait ce mécanisme ?',
  'qcm': {'q': 'Il :', 'c': [('transforme une rotation en translation', True), ('transmet une rotation', False), ('transforme une translation en rotation', False), ('bloque le portail', False)]},
  'reso': etapes(['Entrée : le pignon tourne.', 'Sortie : le portail avance en ligne droite. Rotation vers translation : transformation.'])},
 {'id': 'F16', 'fig': F(1, 'Transmission du vélo'), 'q': 'Vélo', 'titre': 'Le sens de la roue',
  'enonce': 'Observe le plateau et le pignon reliés par la chaîne.',
  'qcm': {'q': 'Plateau et pignon tournent :', 'cols': 2, 'c': [('dans le même sens', True), ('en sens inverse', False)]},
  'qcms': [li('pivot', ['glissière', 'encastrement', 'rotule']) | {'q': 'Liaison roue arrière / cadre :'}],
  'reso': etapes(['La chaîne entoure les deux roues sans se croiser : même sens.', 'La roue tourne autour de son axe : pivot.'])},
 {'id': 'F17', 'fig': F(2, 'Plateau 44 dents, pignon 11 dents'), 'q': 'Calcul', 'titre': 'Trente coups de pédale',
  'enonce': 'Le cycliste fait 30 tours de pédalier. Combien de tours fait la roue ?',
  'donnees': ['Z1 = 44 (plateau)', 'Z2 = 11 (pignon)', 'n1 = 30 tours'], 'champs': [('tours de roue', 120, 'tours', .01)],
  'reso': etapes(['tours de roue = n1 × Z1 ÷ Z2.', '30 × 44 ÷ 11 = 120 tours.'])},
 {'id': 'F18', 'fig': F(3, 'Moteur à piston'), 'q': 'Moteur', 'titre': 'Classes et liaisons du moteur',
  'enonce': 'Compte les classes du moteur, puis nomme la liaison bielle / piston.',
  'champs': [('nombre de classes', 4, '', .001)], 'qcm': li('pivot', ['glissière', 'hélicoïdale', 'encastrement']),
  'reso': etapes(['Bâti, manivelle, bielle, piston : 4 classes.', 'La bielle bascule autour de l’axe du piston : pivot.'])},
 {'id': 'F19', 'fig': F(4, 'Étau'), 'q': 'Étau', 'titre': 'Une vis plus fine',
  'enonce': 'On change la vis de l’étau. Le pas vaut 2,5 mm. On fait 12 tours de manivelle.',
  'donnees': ['pas = 2,5 mm', 'n = 12 tours'], 'champs': [('avance du mors', 30, 'mm', .05)],
  'reso': etapes(['d = n × pas.', 'd = 12 × 2,5 = 30 mm.'])},
 {'id': 'F20', 'fig': F(4, 'Étau'), 'q': 'Étau', 'titre': 'Le graphe de l’étau',
  'enonce': 'L’étau a 3 classes. Compte les liaisons de son graphe.',
  'champs': [('nombre de liaisons', 3, '', .001)],
  'qcm': {'q': 'Laquelle est une glissière ?', 'c': [('mors mobile / corps', True), ('vis / corps', False), ('vis / mors mobile', False)]},
  'reso': etapes(['Corps/mors, corps/vis, vis/mors : 3 liaisons.', 'Le mors mobile glisse sur le corps : glissière.', 'Vis/corps : hélicoïdale ; vis/mors : pivot.'])},
 {'id': 'F21', 'fig': F(3, 'Moteur à piston'), 'q': 'Moteur', 'titre': 'Entrée et sortie du moteur',
  'enonce': 'Dans un moteur, le piston pousse la bielle qui fait tourner la manivelle.',
  'qcm': {'q': 'Le moteur transforme :', 'c': [('une translation en rotation', True), ('une rotation en translation', False), ('une rotation en rotation', False)]},
  'reso': etapes(['Entrée : le piston va et vient (translation).', 'Sortie : la manivelle tourne (rotation).'])},
]

TP = {'titre': 'TP — Analyser des mécanismes réels', 'sous': 'Portail coulissant, vélo, moteur et étau : la démarche complète, des liaisons jusqu’aux calculs.',
      'intro': note('info', 'pour chaque objet, suis les cinq étapes : observer, classes, liaisons, mécanisme, calcul.'),
      'missions': MISSIONS, 'anims': {}}

JEU_JS = r'''
ARC.runner('jeu',{cle:'arc-f',titre:'Liaison Runner',sous:'Jeu de la partie 6',
 regle:'Toute la séquence en une course : change de couloir pour passer sous le bon panneau. La vitesse augmente. 3 erreurs et c’est fini.',
 Q:[{q:'Mouvements d’un objet libre ?',c:['6','3','4'],r:0},
  {q:'Rz signifie :',c:['rotation autour de z','translation suivant z','rotation autour de x'],r:0},
  {q:'Une seule rotation :',c:['pivot','glissière','rotule'],r:0},
  {q:'Une seule translation :',c:['glissière','pivot','hélicoïdale'],r:0},
  {q:'Rotation et translation liées :',c:['hélicoïdale','pivot glissant','appui plan'],r:0},
  {q:'Trois rotations :',c:['rotule','appui plan','pivot'],r:0},
  {q:'Degrés de liberté d’un appui plan :',c:['3','2','5'],r:0},
  {q:'Degrés de liberté d’une sphère-plan :',c:['5','3','4'],r:0},
  {q:'Degrés de liberté d’un pivot glissant :',c:['2','1','3'],r:0},
  {q:'Le joystick dans son socle :',c:['rotule','pivot','glissière'],r:0},
  {q:'Classe d’équivalence :',c:['pièces sans mouvement entre elles','pièces de même couleur','toutes les vis'],r:0},
  {q:'Dans un graphe, un cercle :',c:['une classe','une liaison','une force'],r:0},
  {q:'Un rivet est :',c:['non démontable','démontable','une liaison pivot'],r:0},
  {q:'Le circlip sert à :',c:['bloquer la translation','guider la rotation','lubrifier'],r:0},
  {q:'Le roulement réduit :',c:['le frottement','la vitesse','le poids'],r:0},
  {q:'Deux engrenages tournent :',c:['en sens inverse','dans le même sens','au hasard'],r:0},
  {q:'n1 = 1000, Z1 = 10, Z2 = 20 :',c:['500 tr/min','2000 tr/min','200 tr/min'],r:0},
  {q:'Pas 2 mm, 10 tours :',c:['20 mm','12 mm','5 mm'],r:0},
  {q:'R = 30 mm, course =',c:['60 mm','30 mm','90 mm'],r:0},
  {q:'Le portail coulissant utilise :',c:['pignon et crémaillère','une came','une rotule'],r:0},
  {q:'La chaîne de vélo :',c:['transmet une rotation','transforme en translation','bloque la roue'],r:0},
  {q:'Pédalier / cadre du vélo :',c:['pivot','glissière','encastrement'],r:0},
  {q:'Plateau et pignon du vélo tournent :',c:['dans le même sens','en sens inverse','au hasard'],r:0},
  {q:'Plateau 44, pignon 11 : la roue fait',c:['4 tours','11 tours','0,25 tour'],r:0}]});
ARC.stack('jeu2',{cle:'arc-f2',titre:'La tour du correcteur',sous:'Bonus',
 regle:'Des phrases de copies d’élèves : juste ou fausse ? Une bonne réponse garde le bloc entier. Empile le plus haut possible.',
 Q:[{q:'« L’étau a 3 classes : corps, mors mobile, vis. »',c:['juste','fausse'],r:0,ex:'Exact.'},
  {q:'« Mors mobile / corps : liaison pivot. »',c:['juste','fausse'],r:1,ex:'C’est une glissière.'},
  {q:'« Vis / corps de l’étau : hélicoïdale. »',c:['juste','fausse'],r:0,ex:'Exact.'},
  {q:'« Une hélicoïdale a 2 degrés de liberté. »',c:['juste','fausse'],r:1,ex:'Mouvements liés : 1 seul.'},
  {q:'« Pas 2 mm, 15 tours : la vis avance de 30 mm. »',c:['juste','fausse'],r:0,ex:'15 × 2 = 30 mm.'},
  {q:'« La chaîne transmet une rotation. »',c:['juste','fausse'],r:0,ex:'Exact.'},
  {q:'« Plateau et pignon tournent en sens inverse. »',c:['juste','fausse'],r:1,ex:'Avec une chaîne : même sens.'},
  {q:'« n2 = n1 × Z2 ÷ Z1 »',c:['juste','fausse'],r:1,ex:'n2 = n1 × Z1 ÷ Z2.'},
  {q:'« Le pédalier est en pivot avec le cadre. »',c:['juste','fausse'],r:0,ex:'Exact.'},
  {q:'« Une roue de 0,7 m parcourt 0,7 m par tour. »',c:['juste','fausse'],r:1,ex:'Elle parcourt π × D, environ 2,2 m.'},
  {q:'« Les ciseaux ont 2 classes d’équivalence. »',c:['juste','fausse'],r:0,ex:'Exact : la vis est serrée sur une lame.'},
  {q:'« Une rotule a 3 translations. »',c:['juste','fausse'],r:1,ex:'Elle a 3 rotations.'},
  {q:'« Le piston est en glissière avec le bâti. »',c:['juste','fausse'],r:0,ex:'Exact.'},
  {q:'« R = 25 mm, la course vaut 25 mm. »',c:['juste','fausse'],r:1,ex:'course = 2 × R = 50 mm.'}]});
'''
JEU = {'titre': 'Liaison Runner', 'sous': 'Toute la séquence en une course de couloirs, puis la tour du correcteur pour traquer les erreurs de copies.', 'chips': ['Runner', 'Tour du correcteur', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : la tour du correcteur</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation finale — Les liaisons mécaniques', 'sous': '20 questions sur toute la séquence, note sur 20.', 'texte': 'Mouvements, liaisons, symboles, schémas, solutions technologiques, mécanismes et calculs.', 'duree': 2400, 'chips': ['40 minutes', 'Calculatrice autorisée', 'Note sur 20'],
 'Q': '''[
 {q:'Tx signifie :',c:['translation suivant x','rotation autour de x','translation suivant y','rotation autour de z'],r:0},
 {q:'Une liaison :',c:['supprime des mouvements entre deux pièces','ajoute des mouvements','est toujours une vis','est un moteur'],r:0},
 {type:'num',q:'Degrés de liberté d’un tiroir dans son meuble ?',r:1,rs:'1',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une liaison sphère-plan ?',r:5,rs:'5',u:'',tol:.001},
 {q:'Quelle liaison ?'+LIA.img('pg',180,100),c:['pivot glissant','pivot','hélicoïdale','glissière'],r:0},
 {q:'Quelle liaison ?'+LIA.img('ap',180,100),c:['appui plan','encastrement','cylindre-plan','glissière'],r:0},
 {q:'Une porte sur ses gonds forme une liaison :',c:['pivot','glissière','rotule','appui plan'],r:0},
 {q:'Le bouchon vissé sur une bouteille forme une liaison :',c:['hélicoïdale','pivot glissant','encastrement','rotule'],r:0},
 {q:'Dans un schéma cinématique, une couleur =',c:['une classe d’équivalence','une liaison','un mouvement','une matière'],r:0},
 {type:'num',q:'Classes d’équivalence dans le système bielle-manivelle ?',r:4,rs:'4',u:'',tol:.001},
 {q:'Un assemblage soudé est :',c:['non démontable','démontable'],r:0},
 {q:'Pour guider une rotation rapide avec peu de frottement :',c:['des roulements','une soudure','une clavette','une goupille'],r:0},
 {q:'Une queue d’aronde réalise une :',c:['glissière','pivot','rotule','hélicoïdale'],r:0},
 {q:'Les engrenages :',c:['transmettent une rotation en inversant le sens','transforment une rotation en translation','gardent le sens de rotation','bloquent la rotation'],r:0},
 {type:'num',q:'n1 = 1200 tr/min, Z1 = 15, Z2 = 45. n2 (tr/min) ?',r:400,rs:'400',u:'tr/min',tol:.5},
 {type:'num',q:'Poulies : n1 = 1000 tr/min, D1 = 60 mm, D2 = 120 mm. n2 (tr/min) ?',r:500,rs:'500',u:'tr/min',tol:.5},
 {type:'num',q:'Vis de pas 1,5 mm, 20 tours. Avance (mm) ?',r:30,rs:'30',u:'mm',tol:.1},
 {type:'num',q:'Pignon D = 40 mm, 10 tours, π = 3,14. Avance de la crémaillère (mm) ?',r:1256,rs:'1256',u:'mm',tol:1},
 {type:'num',q:'Manivelle R = 25 mm. Course du piston (mm) ?',r:50,rs:'50',u:'mm',tol:.1},
 {type:'num',q:'Vélo : plateau 48 dents, pignon 16 dents. Tours de roue par tour de pédale ?',r:3,rs:'3',u:'tr',tol:.01}]'''}

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#2e1065'); g.addColorStop(1,'#7c3aed'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.94)'; D.boite(c,40,40,560,320,22); c.fill(); const k=Math.floor(T/5)%2; if(k===0) LIA.velo(c,T,330,220,.6,{noms:false}); else LIA.portail(c,T,320,230,.7,{}); }'''

S = {'court': 'Partie 6 · Analyser un mécanisme', 'titre': 'Partie 6 — Analyser un mécanisme complet', 'couleurs': ('#7c3aed', '#4c1d95', '#ede9fe'),
 'sous': 'Portail coulissant, vélo, moteur, étau : on réunit toute la séquence pour analyser de vrais mécanismes, du mouvement jusqu’au calcul.',
 'chips': ['4 parties de cours', '4 études de cas', '21 missions', 'Évaluation finale'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
