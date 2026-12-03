# Partie 5 — Transmettre et transformer un mouvement
from gen import note, fbloc, etapes, fr

E_FAM = r'''{W:960,H:540,phases:[
 {t:"Transmettre : une rotation donne une autre rotation. Exemple : deux engrenages.",d:5},
 {t:"Transformer : une rotation devient une translation. Exemple : pignon et crémaillère.",d:5},
 {t:"Chaque mécanisme est fait de pièces reliées par des liaisons.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  if(ph===0){ LIA.meca(c,'engr',T,330,280,1.1,{noms:false}); D.carte(c,640,200,280,110,'#0f4c81',{f:'#fff',actif:true}); D.t(c,'TRANSMETTRE',780,240,{s:22,c:'#0f4c81',w:900}); D.t(c,'rotation → rotation',780,276,{s:16,c:'#475569',w:800}); }
  if(ph===1){ LIA.meca(c,'crem',T,330,250,1.1,{noms:false}); D.carte(c,640,200,280,110,'#16a34a',{f:'#fff',actif:true}); D.t(c,'TRANSFORMER',780,240,{s:22,c:'#166534',w:900}); D.t(c,'rotation → translation',780,276,{s:16,c:'#475569',w:800}); }
  if(ph===2){ LIA.meca(c,'engr',T,240,250,.75,{noms:false}); LIA.meca(c,'crem',T,720,230,.75,{noms:false}); D.pastille(c,'transmettre',240,440,'#0f4c81',{s:16}); D.pastille(c,'transformer',720,440,'#16a34a',{s:16}); }
 }}'''

E_ENGR = r'''{W:960,H:540,phases:[
 {t:"Deux roues dentées qui s’engrènent. La petite (menante) entraîne la grande (menée).",d:5},
 {t:"Compte les tours : quand la petite fait 2 tours, la grande en fait 1.",d:7},
 {t:"Les deux roues tournent en sens inverse.",d:4.5},
 {t:"La vitesse se calcule avec le nombre de dents Z.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.meca(c,'engr',T,330,300,1.1,{compte:ph===1,fleches:ph>=2});
  if(ph===2) D.pastille(c,'sens inverse',330,500,'#dc2626',{s:15});
  if(ph===3){ D.carte(c,620,140,320,170,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'n2 = n1 × Z1 ÷ Z2',780,190,{s:24,c:'#166534',w:900}); D.t(c,'n : vitesse (tr/min)',780,236,{s:14,c:'#475569',w:700}); D.t(c,'Z : nombre de dents',780,262,{s:14,c:'#475569',w:700}); D.carte(c,620,330,320,90,'#0f4c81',{f:'#fff'}); D.t(c,'1000 × 12 ÷ 24 = 500 tr/min',780,375,{s:17,c:'#0f4c81',w:900}); }
 }}'''

E_POUL = r'''{W:960,H:540,phases:[
 {t:"Deux poulies reliées par une courroie. Elles tournent dans le même sens.",d:5},
 {t:"Compte les tours : la petite poulie tourne deux fois plus vite.",d:7},
 {t:"Même principe que les engrenages, avec les diamètres D.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.meca(c,'poulies',T,310,300,1.1,{compte:ph===1});
  if(ph===0) D.pastille(c,'même sens',310,470,'#16a34a',{s:15});
  if(ph===2){ D.carte(c,620,150,320,150,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'n2 = n1 × D1 ÷ D2',780,200,{s:24,c:'#166534',w:900}); D.t(c,'D : diamètre de la poulie',780,250,{s:14,c:'#475569',w:700}); D.carte(c,620,320,320,90,'#0f4c81',{f:'#fff'}); D.t(c,'Vélo, moteur, machine à laver',780,365,{s:15,c:'#0f4c81',w:800}); }
 }}'''

E_CREM = r'''{W:960,H:540,phases:[
 {t:"Le pignon tourne, la crémaillère avance : rotation → translation.",d:5},
 {t:"En un tour, la crémaillère avance du périmètre du pignon : π × D.",d:6},
 {t:"Pour n tours : d = n × π × D. Exemple : portail coulissant, direction de voiture.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.meca(c,'crem',T,320,250,1.1);
  if(ph>=1){ D.carte(c,640,140,290,120,'#0f4c81',{f:'#fff',actif:ph===1}); D.t(c,'1 tour',785,180,{s:18,c:'#0f4c81',w:900}); D.t(c,'avance = π × D',785,220,{s:20,c:'#0f4c81',w:900}); }
  if(ph===2){ D.carte(c,640,290,290,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'d = n × π × D',785,336,{s:24,c:'#166534',w:900}); D.t(c,'π ≈ 3,14',785,372,{s:14,c:'#475569',w:700}); }
 }}'''

E_BM = r'''{W:960,H:540,phases:[
 {t:"Le système bielle-manivelle transforme la rotation de la manivelle en va-et-vient du piston.",d:5.5},
 {t:"Le piston va d’une extrémité à l’autre : c’est la course.",d:5},
 {t:"La course vaut deux fois la longueur de la manivelle : course = 2 × R.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  if(ph===0) LIA.bm(c,T,240,280,1.1,'reel',{noms:true}); else LIA.meca(c,'bmc',T,400,290,1.05);
  if(ph===2){ D.carte(c,620,400,320,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'course = 2 × R',780,445,{s:24,c:'#166534',w:900}); }
 }}'''

E_CAME = r'''{W:960,H:540,phases:[
 {t:"Une came est une roue décentrée. En tournant, elle soulève le poussoir.",d:5},
 {t:"Le poussoir monte et descend : rotation → translation alternative.",d:5},
 {t:"On trouve des cames dans les moteurs, les jouets, les boîtes à musique.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.meca(c,'came',T,300,340,1.15,{graphe:ph>=1}); }}'''

TAB = '''<table class="t"><tr><th>Mécanisme</th><th>Entrée → sortie</th><th>Formule</th></tr>
<tr><td><b>Engrenages</b></td><td>rotation → rotation (sens inverse)</td><td>n2 = n1 × Z1 ÷ Z2</td></tr>
<tr><td><b>Poulies-courroie</b></td><td>rotation → rotation (même sens)</td><td>n2 = n1 × D1 ÷ D2</td></tr>
<tr><td><b>Pignon-crémaillère</b></td><td>rotation → translation</td><td>d = n × π × D</td></tr>
<tr><td><b>Vis-écrou</b></td><td>rotation → translation</td><td>d = n × pas</td></tr>
<tr><td><b>Bielle-manivelle</b></td><td>rotation ↔ translation alternative</td><td>course = 2 × R</td></tr>
<tr><td><b>Came et poussoir</b></td><td>rotation → translation alternative</td><td>—</td></tr></table>'''

COURS = {
 'sections': [
  {'id': 'familles', 'court': 'Transmettre / transformer', 'titre': 'Transmettre ou transformer ?',
   'chapo': 'Un mécanisme reçoit un mouvement d’entrée et donne un mouvement de sortie.',
   'html': '<div id="anE1"></div>' + fbloc('Transmettre : même nature · Transformer : nature différente', 'À retenir')},
  {'id': 'engr', 'court': 'Engrenages', 'titre': 'Les engrenages',
   'chapo': 'Moins de dents = tourne plus vite. Les roues tournent en sens inverse.',
   'html': '<div id="anE2"></div>' + etapes(['Roue menante : celle qui entraîne (Z1, n1).', 'Roue menée : celle qui est entraînée (Z2, n2).', 'n2 = n1 × Z1 ÷ Z2']) + note('piege', 'la vitesse en tours par minute s’écrit tr/min.')},
  {'id': 'poulies', 'court': 'Poulies-courroie', 'titre': 'Poulies et courroie',
   'chapo': 'Une courroie relie deux poulies éloignées. Elles tournent dans le même sens.',
   'html': '<div id="anE3"></div>' + note('astuce', 'sur un vélo, la chaîne et les pignons fonctionnent pareil, avec des dents.')},
  {'id': 'crem', 'court': 'Pignon-crémaillère', 'titre': 'Le pignon et la crémaillère',
   'chapo': 'Un pignon qui tourne fait avancer une barre dentée.',
   'html': '<div id="anE4"></div>' + etapes(['D : diamètre du pignon, en mm.', 'n : nombre de tours.', 'd = n × π × D, en mm.'])},
  {'id': 'bm', 'court': 'Bielle-manivelle', 'titre': 'Le système bielle-manivelle',
   'chapo': 'Rotation continue d’un côté, va-et-vient de l’autre.',
   'html': '<div id="anE5"></div>' + note('info', 'dans un moteur, c’est le piston qui fait tourner la manivelle : le mécanisme marche dans les deux sens.')},
  {'id': 'came', 'court': 'Came', 'titre': 'La came et le poussoir',
   'chapo': 'La forme de la came décide du mouvement du poussoir.',
   'html': '<div id="anE6"></div>'},
  {'id': 'recap', 'court': 'Récapitulatif', 'titre': 'Les mécanismes à connaître',
   'chapo': 'Entrée, sortie et formule de chaque mécanisme.', 'html': TAB},
 ],
 'objectifs': '<ul><li>Distinguer transmission et transformation de mouvement.</li><li>Calculer une vitesse de sortie (engrenages, poulies).</li><li>Calculer un déplacement (crémaillère, vis-écrou, bielle-manivelle).</li></ul>',
 'competences': '<ul><li>Décrire le fonctionnement d’un objet technique.</li><li>Effectuer des calculs simples avec des grandeurs et leurs unités.</li><li>Associer un mécanisme à un besoin.</li></ul>',
 'questions': '<p>Partie 5 sur 6. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Transmettre : le mouvement garde sa nature (rotation → rotation). Transformer : il change (rotation → translation).</li>
<li>Engrenages : n2 = n1 × Z1 ÷ Z2, sens inverse. Poulies : n2 = n1 × D1 ÷ D2, même sens.</li>
<li>Pignon-crémaillère : d = n × π × D. Vis-écrou : d = n × pas.</li>
<li>Bielle-manivelle : course = 2 × R. Came : translation alternative du poussoir.</li></ul>''',
 'anims': {'anE1': E_FAM, 'anE2': E_ENGR, 'anE3': E_POUL, 'anE4': E_CREM, 'anE5': E_BM, 'anE6': E_CAME},
}

E_FIG = r'''{W:960,H:470,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  if(ph===0) LIA.meca(c,'engr',T,480,250,1.1,{Z1:12,Z2:24});
  if(ph===1) LIA.meca(c,'engr',T,480,250,1.0,{Z1:10,Z2:30,m:7});
  if(ph===2) LIA.meca(c,'engr',T,480,250,1.1,{Z1:20,Z2:15,m:8});
  if(ph===3) LIA.meca(c,'poulies',T,480,260,1.15);
  if(ph===4) LIA.meca(c,'crem',T,480,230,1.15);
  if(ph===5) LIA.techno(c,'vispas',T,480,240,1.15);
  if(ph===6) LIA.meca(c,'bmc',T,560,240,1.05);
  if(ph===7) LIA.meca(c,'came',T,380,330,1.1,{graphe:true});
 }}''' % ','.join('{t:"%d"}' % i for i in range(8))
def F(n, leg): return (E_FIG, n, leg)

E_FIG2 = r'''{W:960,H:470,phases:[{t:"0"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const m=7, Z=[12,18,24], r=Z.map(z=>m*z/2), x1=230, x2=x1+r[0]+r[1], x3=x2+r[1]+r[2], y=235;
  const a1=T*1.2, a2=Math.PI+Math.PI/Z[1]-a1*Z[0]/Z[1], a3=Math.PI+Math.PI/Z[2]-a2*Z[1]/Z[2];
  LIA.roue(c,x1,y,Z[0],a1,'#ea580c',m); LIA.roue(c,x2,y,Z[1],a2,'#a855f7',m); LIA.roue(c,x3,y,Z[2],a3,'#2563eb',m);
  [['roue 1 (menante)',x1,r[0],'Z1 = 12'],['roue 2',x2,r[1],'Z2 = 18'],['roue 3 (menée)',x3,r[2],'Z3 = 24']].forEach(([t,x,rr,z])=>{ D.t(c,t,x,y-rr-30,{s:15,c:'#334155',w:800}); D.t(c,z,x,y+rr+24,{s:15,c:'#0f172a',w:900}); });
  D.t(c,'roue 1 : 600 tr/min',x1,y+r[0]+48,{s:14,c:'#ea580c',w:800}); }}'''
def F2(n, leg): return (E_FIG2, n, leg)
MISSIONS = [
 {'id': 'E1', 'fig': F(4, 'Pignon et crémaillère'), 'q': 'Type', 'titre': 'Transmettre ou transformer ?', 'enonce': 'Le pignon tourne et la crémaillère avance.',
  'qcm': {'q': 'Ce mécanisme :', 'cols': 2, 'c': [('transforme le mouvement', True), ('transmet le mouvement', False)]},
  'reso': etapes(['Entrée : rotation. Sortie : translation.', 'La nature change : il transforme.'])},
 {'id': 'E2', 'fig': F(3, 'Poulies et courroie'), 'q': 'Type', 'titre': 'Les poulies', 'enonce': 'Quel est le sens de rotation de la grande poulie ?',
  'qcm': {'q': 'Réponse :', 'cols': 2, 'c': [('même sens que la petite', True), ('sens inverse', False)]},
  'qcms': [{'q': 'Ce mécanisme :', 'cols': 2, 'c': [('transmet', True), ('transforme', False)]}],
  'reso': etapes(['La courroie entraîne les deux poulies dans le même sens.', 'Rotation → rotation : il transmet.'])},
 {'id': 'E3', 'fig': F(0, 'Engrenage Z1 = 12, Z2 = 24'), 'q': 'Calcul', 'titre': 'Vitesse de la roue menée', 'enonce': 'La petite roue (12 dents) tourne à 1200 tr/min.',
  'donnees': ['n1 = 1200 tr/min', 'Z1 = 12', 'Z2 = 24'], 'champs': [('n2', 600, 'tr/min', .5)],
  'mini_titre': 'les engrenages', 'mini': '<div id="mE3"></div>',
  'reso': etapes(['n2 = n1 × Z1 ÷ Z2', 'n2 = 1200 × 12 ÷ 24 = 600 tr/min'])},
 {'id': 'E4', 'fig': F(1, 'Engrenage Z1 = 10, Z2 = 30'), 'q': 'Calcul', 'titre': 'Un grand rapport', 'enonce': 'La roue menante a 10 dents et tourne à 900 tr/min. La menée a 30 dents.',
  'donnees': ['n1 = 900 tr/min', 'Z1 = 10', 'Z2 = 30'], 'champs': [('n2', 300, 'tr/min', .5)],
  'reso': etapes(['n2 = 900 × 10 ÷ 30', 'n2 = 300 tr/min : trois fois plus lent.'])},
 {'id': 'E5', 'fig': F(2, 'Engrenage Z1 = 20, Z2 = 15'), 'q': 'Calcul', 'titre': 'Accélérer', 'enonce': 'Cette fois, la menante est la plus grande : 20 dents, 300 tr/min. La menée a 15 dents.',
  'donnees': ['n1 = 300 tr/min', 'Z1 = 20', 'Z2 = 15'], 'champs': [('n2', 400, 'tr/min', .5)],
  'qcm': {'q': 'La roue menée tourne :', 'cols': 2, 'c': [('plus vite', True), ('moins vite', False)]},
  'reso': etapes(['n2 = 300 × 20 ÷ 15 = 400 tr/min', 'Grande roue menante : la sortie accélère.'])},
 {'id': 'E6', 'fig': F(3, 'Poulies et courroie'), 'q': 'Calcul', 'titre': 'Poulies de perceuse', 'enonce': 'Moteur : poulie de 40 mm à 1500 tr/min. Poulie menée : 120 mm.',
  'donnees': ['n1 = 1500 tr/min', 'D1 = 40 mm', 'D2 = 120 mm'], 'champs': [('n2', 500, 'tr/min', .5)],
  'reso': etapes(['n2 = n1 × D1 ÷ D2', 'n2 = 1500 × 40 ÷ 120 = 500 tr/min'])},
 {'id': 'E7', 'fig': F(4, 'Pignon et crémaillère'), 'q': 'Calcul', 'titre': 'Avance de la crémaillère', 'enonce': 'Le pignon a un diamètre de 20 mm. Il fait 1 tour. Prends π = 3,14.',
  'donnees': ['D = 20 mm', 'n = 1 tour', 'π = 3,14'], 'champs': [('d', 62.8, 'mm', .2)],
  'reso': etapes(['d = n × π × D', 'd = 1 × 3,14 × 20 = 62,8 mm'])},
 {'id': 'E8', 'fig': F(4, 'Pignon et crémaillère du portail'), 'q': 'Calcul', 'titre': 'Le portail coulissant', 'enonce': 'Le moteur du portail fait tourner un pignon de 50 mm de diamètre, pendant 20 tours. π = 3,14.',
  'donnees': ['D = 50 mm', 'n = 20 tours'], 'champs': [('d', 3140, 'mm', 2)],
  'reso': etapes(['d = 20 × 3,14 × 50 = 3140 mm', 'Soit 3,14 m : le portail est ouvert.'])},
 {'id': 'E9', 'fig': F(5, 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Le cric de voiture', 'enonce': 'La vis du cric a un pas de 3 mm. On fait 40 tours de manivelle.',
  'donnees': ['pas = 3 mm', 'n = 40 tours'], 'champs': [('d', 120, 'mm', .5)],
  'reso': etapes(['d = n × pas', 'd = 40 × 3 = 120 mm'])},
 {'id': 'E10', 'fig': F(6, 'Bielle-manivelle'), 'q': 'Calcul', 'titre': 'La course du piston', 'enonce': 'La manivelle mesure R = 35 mm. Quelle est la course du piston ?',
  'donnees': ['R = 35 mm'], 'champs': [('course', 70, 'mm', .2)],
  'reso': etapes(['course = 2 × R', 'course = 2 × 35 = 70 mm'])},
 {'id': 'E11', 'fig': F(6, 'Bielle-manivelle'), 'q': 'Calcul', 'titre': 'Trouver la manivelle', 'enonce': 'On veut une course de 90 mm. Quelle longueur de manivelle ?',
  'donnees': ['course = 90 mm'], 'champs': [('R', 45, 'mm', .2)],
  'reso': etapes(['R = course ÷ 2', 'R = 90 ÷ 2 = 45 mm'])},
 {'id': 'E12', 'fig': F(7, 'Came et poussoir'), 'q': 'Type', 'titre': 'La came', 'enonce': 'Observe le mouvement du poussoir.',
  'qcm': {'q': 'Le poussoir fait :', 'c': [('une translation alternative (monte et descend)', True), ('une rotation continue', False), ('une translation dans un seul sens', False)]},
  'reso': etapes(['La came décentrée soulève puis relâche le poussoir.', 'Il monte et descend : translation alternative.'])},
 {'id': 'E13', 'q': 'Choix', 'titre': 'Choisir un mécanisme', 'enonce': 'Pour ouvrir un portail coulissant avec un moteur qui tourne, on choisit :',
  'qcm': {'q': 'Réponse :', 'cols': 2, 'c': [('un pignon et une crémaillère', True), ('deux engrenages', False), ('deux poulies', False), ('une came', False)]},
  'reso': etapes(['Il faut transformer une rotation en translation sur une grande distance.', 'Pignon-crémaillère.'])},
 {'id': 'E14', 'q': 'Calcul', 'titre': 'Trouver le nombre de dents', 'enonce': 'n1 = 1000 tr/min, Z1 = 15. On veut n2 = 250 tr/min.',
  'donnees': ['n1 = 1000 tr/min', 'Z1 = 15', 'n2 = 250 tr/min'], 'champs': [('Z2', 60, 'dents', .5)],
  'reso': etapes(['Z2 = Z1 × n1 ÷ n2', 'Z2 = 15 × 1000 ÷ 250 = 60 dents'])},
 {'id': 'E13', 'fig': F(0, 'Engrenage Z1 = 12, Z2 = 24'), 'q': 'Sens', 'titre': 'Le sens de rotation',
  'enonce': 'La roue menante fait 10 tours. Observe la roue menée.',
  'qcm': {'q': 'La roue menée tourne :', 'cols': 2, 'c': [('en sens inverse', True), ('dans le même sens', False)]},
  'champs': [('tours de la roue menée', 5, 'tours', .01)],
  'reso': etapes(['Deux roues qui s’engrènent tournent en sens inverse.', 'Tours = 10 × 12 ÷ 24 = 5 tours.'])},
 {'id': 'E14', 'fig': F(3, 'Poulies et courroie'), 'q': 'Calcul', 'titre': 'Le tapis roulant',
  'enonce': 'Le moteur entraîne la petite poulie. Calcule la vitesse de la grande poulie.',
  'donnees': ['n1 = 1200 tr/min', 'D1 = 50 mm', 'D2 = 150 mm'], 'champs': [('n2', 400, 'tr/min', .5)],
  'qcms': [{'q': 'Les deux poulies tournent :', 'cols': 2, 'c': [('dans le même sens', True), ('en sens inverse', False)]}],
  'reso': etapes(['n2 = n1 × D1 ÷ D2.', 'n2 = 1200 × 50 ÷ 150 = 400 tr/min.', 'La courroie ne croise pas : même sens.'])},
 {'id': 'E15', 'fig': F(4, 'Pignon et crémaillère'), 'q': 'Calcul', 'titre': 'Deux tours de pignon',
  'enonce': 'Le pignon a un diamètre de 40 mm. Il fait 2 tours. De combien avance la crémaillère ?',
  'donnees': ['D = 40 mm', 'n = 2 tours', 'π ≈ 3,14'], 'champs': [('d', 251.2, 'mm', 1.5)],
  'reso': etapes(['d = n × π × D.', 'd = 2 × 3,14 × 40 ≈ 251 mm.'])},
 {'id': 'E16', 'fig': F(6, 'Bielle-manivelle'), 'q': 'Calcul', 'titre': 'Une autre manivelle',
  'enonce': 'La manivelle mesure 28 mm. Calcule la course du piston.',
  'donnees': ['R = 28 mm'], 'champs': [('course', 56, 'mm', .1)],
  'reso': etapes(['course = 2 × R.', 'course = 2 × 28 = 56 mm.'])},
 {'id': 'E17', 'fig': F(5, 'Vis et écrou'), 'q': 'Calcul', 'titre': 'Combien de tours ?',
  'enonce': 'Le pas vaut 1,5 mm. L’écrou doit avancer de 12 mm. Combien de tours ?',
  'donnees': ['pas = 1,5 mm', 'd = 12 mm'], 'champs': [('n', 8, 'tours', .01)],
  'reso': etapes(['d = n × pas, donc n = d ÷ pas.', 'n = 12 ÷ 1,5 = 8 tours.'])},
 {'id': 'E18', 'fig': F2(0, 'Train de trois roues'), 'q': 'Calcul', 'titre': 'Trois roues',
  'enonce': 'La roue 2 est entre la roue 1 et la roue 3. Calcule la vitesse de la roue 3.',
  'donnees': ['n1 = 600 tr/min', 'Z1 = 12', 'Z2 = 18', 'Z3 = 24'], 'champs': [('n3', 300, 'tr/min', .5)],
  'qcm': {'q': 'La roue 3 tourne, par rapport à la roue 1 :', 'cols': 2, 'c': [('dans le même sens', True), ('en sens inverse', False)]},
  'reso': etapes(['n2 = 600 × 12 ÷ 18 = 400 tr/min.', 'n3 = 400 × 18 ÷ 24 = 300 tr/min. On retrouve 600 × 12 ÷ 24.', 'Deux engrènements : le sens s’inverse deux fois, donc même sens.'])},
 {'id': 'E19', 'fig': F2(0, 'Train de trois roues'), 'q': 'Sens', 'titre': 'La roue du milieu',
  'enonce': 'À quoi sert la roue 2, appelée roue intermédiaire ?',
  'qcm': {'q': 'Elle sert à :', 'c': [('changer le sens de rotation de la sortie', True), ('changer la vitesse de la sortie', False), ('arrêter le mécanisme', False), ('transformer en translation', False)]},
  'reso': etapes(['La vitesse finale ne dépend que de Z1 et Z3 : 600 × 12 ÷ 24.', 'La roue 2 ajoute un engrènement : elle change seulement le sens.'])},
]

TP = {'titre': 'TP — Transmettre et transformer', 'sous': 'Engrenages, poulies, crémaillère, vis, bielle et came : identifie le mouvement et calcule vitesses et déplacements.',
      'intro': note('info', 'écris toujours la formule, puis le calcul, puis le résultat avec son unité.'),
      'missions': MISSIONS, 'anims': {'mE3': E_ENGR}}

JEU_JS = r'''
ARC.engrenages('jeu',{cle:'arc-e',titre:'Le labo des engrenages',sous:'Jeu de la partie 5',
 regle:'Huit défis : choisis les roues pour obtenir la vitesse de sortie demandée, parfois dans un sens imposé. Moins tu fais d’essais, plus tu gagnes d’étoiles.',
 niveaux:[
  {Z1:12,n1:600,slots:1,cible:300,palette:[12,18,24,36,48],but:'Moteur à 600 tr/min. Obtiens 300 tr/min en sortie.'},
  {Z1:20,n1:300,slots:1,cible:600,palette:[10,15,30,40,60],but:'Moteur à 300 tr/min. Accélère : 600 tr/min en sortie.'},
  {Z1:15,n1:800,slots:1,cible:200,palette:[12,20,30,45,60],but:'Moteur à 800 tr/min. Ralentis : 200 tr/min en sortie.'},
  {Z1:12,n1:900,slots:2,cible:600,sens:1,palette:[10,12,18,24,36],but:'600 tr/min, dans le même sens que le moteur.'},
  {Z1:24,n1:500,slots:2,cible:1200,sens:-1,palette:[10,15,20,30,40],but:'1200 tr/min, en sens inverse du moteur.'},
  {Z1:60,n1:1500,slots:1,cible:750,poulie:true,palette:[40,60,80,100,120,150],but:'Poulies : moteur à 1500 tr/min. Obtiens 750 tr/min.'},
  {Z1:80,n1:600,slots:1,cible:1200,poulie:true,palette:[40,60,80,100,120,150],but:'Poulies : moteur à 600 tr/min. Obtiens 1200 tr/min.'},
  {Z1:10,n1:1200,slots:3,cible:300,sens:1,palette:[10,20,30,40,50],but:'300 tr/min, dans le même sens que le moteur.'}]});
ARC.runner('jeu2',{cle:'arc-e2',titre:'Méca Runner',sous:'Bonus',
 regle:'Change de couloir pour passer sous le bon panneau. Ramasse les pièces. 3 erreurs et c’est fini.',
 Q:[{q:'Engrenages : n2 =',c:['n1 × Z1 ÷ Z2','n1 × Z2 ÷ Z1','n1 + Z1 − Z2'],r:0},
  {q:'Poulies : n2 =',c:['n1 × D1 ÷ D2','n1 × D2 ÷ D1','n1 × D1 × D2'],r:0},
  {q:'Vis-écrou : d =',c:['n × pas','n ÷ pas','pas ÷ n'],r:0},
  {q:'Crémaillère : d =',c:['n × π × D','n × D','2 × R'],r:0},
  {q:'Bielle-manivelle : course =',c:['2 × R','R','π × R'],r:0},
  {q:'Deux engrenages tournent :',c:['en sens inverse','dans le même sens','au hasard'],r:0},
  {q:'Deux poulies et une courroie tournent :',c:['dans le même sens','en sens inverse','au hasard'],r:0},
  {q:'La chaîne de vélo :',c:['transmet une rotation','transforme en translation','bloque la roue'],r:0},
  {q:'Pignon-crémaillère :',c:['rotation → translation','rotation → rotation','translation → rotation'],r:0},
  {q:'Engrenages :',c:['rotation → rotation','rotation → translation','translation → translation'],r:0},
  {q:'n1 = 1000, Z1 = 10, Z2 = 20 :',c:['500 tr/min','2000 tr/min','200 tr/min'],r:0},
  {q:'n1 = 600, Z1 = 30, Z2 = 10 :',c:['1800 tr/min','200 tr/min','600 tr/min'],r:0},
  {q:'Petite roue menant une grande :',c:['ça ralentit','ça accélère','même vitesse'],r:0},
  {q:'Grande roue menant une petite :',c:['ça accélère','ça ralentit','même vitesse'],r:0},
  {q:'R = 40 mm, course =',c:['80 mm','40 mm','20 mm'],r:0},
  {q:'Pas 2 mm, 8 tours :',c:['16 mm','10 mm','4 mm'],r:0},
  {q:'Une roue intermédiaire change :',c:['le sens','la vitesse de sortie','le moteur'],r:0},
  {q:'La came et le poussoir :',c:['transforment le mouvement','transmettent une rotation','bloquent le mouvement'],r:0}]});
'''
JEU = {'titre': 'Le labo des engrenages', 'sous': 'Construis des trains d’engrenages et de poulies pour atteindre la bonne vitesse, puis cours dans le Méca Runner.', 'chips': ['8 défis à étoiles', 'Runner bonus', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : Méca Runner</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Transmettre et transformer', 'sous': '14 questions, note sur 20.', 'texte': 'Types de mouvement, engrenages, poulies, crémaillère, vis, bielle-manivelle.', 'duree': 1500, 'chips': ['25 minutes', 'Calculatrice autorisée', 'Note sur 20'],
 'Q': '''[
 {q:'Un mécanisme qui change une rotation en translation :',c:['transforme le mouvement','transmet le mouvement','supprime le mouvement','inverse le mouvement'],r:0},
 {q:'Deux engrenages tournent :',c:['en sens inverse','dans le même sens','à la même vitesse toujours','sans contact'],r:0},
 {q:'Deux poulies reliées par une courroie tournent :',c:['dans le même sens','en sens inverse','sans tourner','toujours à la même vitesse'],r:0},
 {q:'Quel mécanisme transforme une rotation en va-et-vient ?',c:['bielle-manivelle','engrenages','poulies','chaîne'],r:0},
 {q:'Dans n2 = n1 × Z1 ÷ Z2, Z représente :',c:['le nombre de dents','le diamètre','la vitesse','le pas'],r:0},
 {type:'num',q:'n1 = 1500 tr/min, Z1 = 10, Z2 = 30. n2 (tr/min) ?',r:500,rs:'500',u:'tr/min',tol:.5},
 {type:'num',q:'n1 = 800 tr/min, Z1 = 20, Z2 = 40. n2 (tr/min) ?',r:400,rs:'400',u:'tr/min',tol:.5},
 {type:'num',q:'n1 = 300 tr/min, Z1 = 30, Z2 = 10. n2 (tr/min) ?',r:900,rs:'900',u:'tr/min',tol:.5},
 {type:'num',q:'Poulies : n1 = 2000 tr/min, D1 = 50 mm, D2 = 200 mm. n2 (tr/min) ?',r:500,rs:'500',u:'tr/min',tol:.5},
 {type:'num',q:'Pignon D = 30 mm, 1 tour, π = 3,14. Avance de la crémaillère (mm) ?',r:94.2,rs:'94,2',u:'mm',tol:.2},
 {type:'num',q:'Vis de pas 2 mm, 25 tours. Avance (mm) ?',r:50,rs:'50',u:'mm',tol:.2},
 {type:'num',q:'Manivelle R = 40 mm. Course du piston (mm) ?',r:80,rs:'80',u:'mm',tol:.2},
 {q:'Pour une grande démultiplication (sortie lente), la roue menée doit avoir :',c:['beaucoup plus de dents','moins de dents','autant de dents','aucune dent'],r:0},
 {q:'Un portail coulissant motorisé utilise souvent :',c:['un pignon et une crémaillère','une came','une rotule','un appui plan'],r:0}]'''}

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#14532d'); g.addColorStop(1,'#15803d'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.94)'; D.boite(c,40,40,560,320,22); c.fill(); const ks=['engr','poulies','crem','came'], k=ks[Math.floor(T/4)%4]; LIA.meca(c,k,T,k==='came'?250:320,k==='came'?250:210,.7,{noms:false,fleches:false}); }'''

S = {'court': 'Partie 5 · Transmettre et transformer', 'titre': 'Partie 5 — Transmettre et transformer un mouvement', 'couleurs': ('#15803d', '#14532d', '#dcfce7'),
 'sous': 'Engrenages, poulies, crémaillère, vis, bielle-manivelle et came : comment les liaisons s’assemblent en mécanismes, et comment calculer vitesses et déplacements.',
 'chips': ['7 parties de cours', '6 mécanismes animés', '21 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
