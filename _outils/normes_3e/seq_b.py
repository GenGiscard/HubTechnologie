# Partie 2 — Tolérances géométriques
from gen import note, fbloc, etapes, prof, corrige
import json

NOMS = {'rect': 'rectitude', 'plan': 'planéité', 'circ': 'circularité', 'cyl': 'cylindricité', 'profL': 'forme d’une ligne', 'profS': 'forme d’une surface',
        'para': 'parallélisme', 'perp': 'perpendicularité', 'incl': 'inclinaison', 'loc': 'localisation', 'coax': 'coaxialité', 'sym': 'symétrie',
        'batt': 'battement simple', 'battT': 'battement total'}
FAM = {'forme': ['rect', 'plan', 'circ', 'cyl', 'profL', 'profS'], 'orientation': ['para', 'perp', 'incl'], 'position': ['loc', 'coax', 'sym'], 'battement': ['batt', 'battT']}

B_BANANE = r'''{W:960,H:540,phases:[
 {t:"Un axe parfait de Ø20 entre sans problème dans son alésage.",d:4.5},
 {t:"Cet axe mesure bien Ø20 partout… mais il est légèrement courbé.",d:5.5},
 {t:"Il bloque à l’entrée : la cote seule ne suffit pas, il faut aussi limiter la FORME.",d:5.5},
 {t:"On ajoute une tolérance géométrique : rectitude de 0,02 mm.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const y=250;
  N.alesage(c,560,y,320,44,46,'#2563eb');
  const courbe=ph>=1, k=courbe?26:0, prog=ph===0?K.ease(Math.min(1,p*1.4)):ph===2?Math.min(.42,p*.8):0, x0=110+prog*360;
  c.save(); const Lg=380, R=38; c.beginPath(); for(let i=0;i<=40;i++){ const u=i/40, xx=x0+u*Lg, yy=y-R-k*Math.sin(u*Math.PI); i?c.lineTo(xx,yy):c.moveTo(xx,yy); } for(let i=40;i>=0;i--){ const u=i/40, xx=x0+u*Lg, yy=y+R-k*Math.sin(u*Math.PI); c.lineTo(xx,yy); } c.closePath();
  c.fillStyle=LIA.lin(c,0,y-R-k,0,y+R,[[0,'#fde68a'],[.5,'#f59e0b'],[1,'#92400e']]); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.8; c.stroke(); c.restore();
  if(ph===1){ [.2,.5,.8].forEach((u,i)=>{ const xx=x0+u*Lg, yy=y-k*Math.sin(u*Math.PI); N.coteV(c,yy-R,yy+R,xx,null,'',ph===1?'#16a34a':'#0f172a'); D.pastille(c,'Ø20,00',xx,yy-R-26,'#16a34a',{s:12}); }); }
  if(ph===2&&p>.5){ D.pastille(c,'ça bloque !',560,120,'#dc2626',{s:16}); }
  if(ph===3){ N.cadre(c,180,110,['rect','0,02'],46); N.repere(c,[[226,156],[226,190],[300,y-R-k*.95]]); D.pastille(c,'la ligne doit rester dans une zone de 0,02 mm',300,430,'#0f172a',{s:14}); }
 }}'''

B_FAM = r'''{W:960,H:540,phases:[
 {t:"Il existe 14 symboles, rangés en 4 familles. Première famille : la FORME (6 symboles).",d:6},
 {t:"ORIENTATION : parallélisme, perpendicularité, inclinaison. Ils ont besoin d’une référence.",d:6},
 {t:"POSITION : localisation, coaxialité, symétrie. Elles placent un élément par rapport à une référence.",d:6},
 {t:"BATTEMENT : on fait tourner la pièce et on mesure son défaut avec un comparateur.",d:6},
 {t:"Les 14 symboles à connaître par cœur.",d:7}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const F=[['forme',['rect','plan','circ','cyl','profL','profS'],'#2563eb'],['orientation',['para','perp','incl'],'#16a34a'],['position',['loc','coax','sym'],'#ea580c'],['battement',['batt','battT'],'#7c3aed']];
  let row=0; F.forEach(([nom,ks,col],f)=>{ const on=ph===4||ph===f, y=36+f*124; c.globalAlpha=on?1:.22; D.carte(c,20,y,140,104,col,{f:'#fff',actif:on&&ph<4}); N.t(c,nom.toUpperCase(),90,y+52,{s:15,c:col,w:900});
   ks.forEach((k,i)=>{ const x=176+i*128; D.carte(c,x,y,118,104,'#cbd5e1',{f:'#fff'}); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(x+38,y+12,42,42); N.sym(c,k,x+59,y+33,34); N.t(c,N.GPS[k][0],x+59,y+80,{s:k==='profL'||k==='profS'?11:12,c:'#0f172a',w:800}); }); c.globalAlpha=1; });
 }}'''

B_CADRE = r'''{W:960,H:540,phases:[
 {t:"On veut que la face du dessus soit bien plane.",d:4.5},
 {t:"Case 1 : le symbole de la caractéristique, ici la planéité.",d:5},
 {t:"Case 2 : la valeur de la tolérance en mm : 0,05.",d:5},
 {t:"Une flèche relie le cadre à la surface concernée, perpendiculairement à elle.",d:5.5},
 {t:"Pour le parallélisme, il faut une référence : la face du dessous, nommée A.",d:6},
 {t:"Case 3 : la lettre de la référence. On lit : parallélisme 0,05 par rapport à A.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  N.hach(c,240,260,440,140,'#475569'); if(ph===0){ c.strokeStyle='#dc2626'; c.lineWidth=5; c.beginPath(); c.moveTo(240,260); c.lineTo(680,260); c.stroke(); }
  const para=ph>=4, cases=[ph>=1?(para?'para':'plan'):'', ph>=2?'0,05':''].concat(ph>=5?['A']:[]);
  if(ph>=1){ const fr=N.cadre(c,300,90,ph>=2?cases:[cases[0]],52); if(ph===1) D.pastille(c,'symbole',326,72,'#2563eb',{s:13}); if(ph===2) D.pastille(c,'valeur (mm)',fr.x+52+40,72,'#2563eb',{s:13}); if(ph===5) D.pastille(c,'référence',fr.x+fr.w-26,72,'#2563eb',{s:13}); }
  if(ph>=3) N.repere(c,[[326,142],[326,200],[460,200],[460,260]]);
  if(ph>=4) N.ref(c,560,400,'A',0,1,40);
 }}'''

B_ZONE = r'''{W:960,H:540,phases:[
 {t:"La tolérance définit une ZONE : ici, deux plans parallèles distants de 0,05 mm.",d:5},
 {t:"La surface réelle n’est pas parfaite (défauts très agrandis sur le dessin).",d:5},
 {t:"Si toute la surface tient dans la zone, la pièce est conforme.",d:5},
 {t:"Si un point sort de la zone, la pièce est refusée.",d:5},
 {t:"Parallélisme : la zone est en plus parallèle à la référence A.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const y=230, t=60, x1=180, x2=720;
  const bad=ph===3, tilt=ph===4?0:0; N.hach(c,x1,y+t/2+6,x2-x1,170,'#475569');
  c.fillStyle='rgba(22,163,74,.12)'; c.fillRect(x1-30,y-t/2,x2-x1+60,t); c.strokeStyle='#16a34a'; c.lineWidth=2; c.setLineDash([8,5]); [y-t/2,y+t/2].forEach(yy=>{ c.beginPath(); c.moveTo(x1-30,yy); c.lineTo(x2+30,yy); c.stroke(); }); c.setLineDash([]);
  N.dbl(c,x2+70,y-t/2,y+t/2,'#16a34a','0,05',{dx:40});
  if(ph>=1){ c.strokeStyle=bad?'#dc2626':'#0f172a'; c.lineWidth=3.5; c.beginPath(); for(let i=0;i<=80;i++){ const u=i/80, x=x1+u*(x2-x1); let d=Math.sin(u*9+1)*14+Math.sin(u*23)*7; if(bad) d+= u>.62&&u<.72?-(Math.sin((u-.62)/.1*Math.PI))*34:0; i?c.lineTo(x,y+d):c.moveTo(x,y+d); } c.stroke(); }
  if(ph===2){ D.carte(c,380,430,200,52,'#16a34a',{f:'#f0fdf4',actif:true}); N.t(c,'conforme',480,456,{s:19,c:'#166534',w:900}); }
  if(ph===3){ D.carte(c,380,430,200,52,'#dc2626',{f:'#fef2f2',actif:true}); N.t(c,'refusée',480,456,{s:19,c:'#991b1b',w:900}); D.fl(c,600,110,x1+.67*(x2-x1)+6,y-t/2-12,'#dc2626',2.5,12); D.pastille(c,'hors zone',620,96,'#dc2626',{s:13}); }
  if(ph===4){ N.ref(c,450,y+t/2+176,'A',0,1,30); D.pastille(c,'zone parallèle à A',220,120,'#16a34a',{s:14}); }
 }}'''

B_REF = r'''{W:960,H:540,phases:[
 {t:"La forme concerne un seul élément : pas de référence.",d:5},
 {t:"Orientation, position et battement comparent l’élément à une référence.",d:5.5},
 {t:"Exemple : la face droite doit être perpendiculaire à la face du dessous A.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  if(ph===0){ N.cadre(c,120,90,['plan','0,05'],50); N.cadre(c,120,170,['circ','0,01'],50); N.cadre(c,120,250,['cyl','0,02'],50); N.cadre(c,120,330,['rect','0,02'],50); D.carte(c,520,190,340,100,'#2563eb',{f:'#fff',actif:true}); N.t(c,'2 cases : pas de référence',690,240,{s:19,c:'#1d4ed8',w:900}); }
  if(ph===1){ N.cadre(c,120,90,['para','0,05','A'],50); N.cadre(c,120,170,['perp','0,02','A'],50); N.cadre(c,120,250,['coax','Ø0,02','A'],50); N.cadre(c,120,330,['batt','0,03','A'],50); D.carte(c,520,190,340,100,'#ea580c',{f:'#fff',actif:true}); N.t(c,'3 cases : avec référence',690,240,{s:19,c:'#c2410c',w:900}); }
  if(ph===2){ N.hach(c,260,200,360,180,'#475569'); N.ref(c,440,380,'A',0,1,36); N.cadre(c,660,100,['perp','0,02','A'],48); N.repere(c,[[690,148],[690,290],[620,290]]); const z=26; c.fillStyle='rgba(22,163,74,.14)'; c.fillRect(620-z/2,170,z,240); c.strokeStyle='#16a34a'; c.setLineDash([6,4]); c.lineWidth=1.8; [620-z/2,620+z/2].forEach(x=>{ c.beginPath(); c.moveTo(x,160); c.lineTo(x,420); c.stroke(); }); c.setLineDash([]); D.pastille(c,'zone perpendiculaire à A',800,440,'#16a34a',{s:13}); }
 }}'''

B_BATT = r'''{W:960,H:540,phases:[
 {t:"Battement : la pièce tourne entre deux pointes, autour de son axe de référence A.",d:5},
 {t:"Un comparateur touche la surface. Son aiguille bouge si la surface n’est pas bien centrée.",d:6},
 {t:"L’écart entre la plus grande et la plus petite valeur lue doit rester sous la tolérance.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const y=330, a=T*2, e=6*Math.sin(a);
  c.fillStyle='#334155'; c.fillRect(60,y+120,840,22); [[90,1],[870,-1]].forEach(([x,sg])=>{ c.fillStyle='#64748b'; c.fillRect(x-30,y+10,60,110); c.beginPath(); c.moveTo(x+sg*30,y-12); c.lineTo(x+sg*64,y); c.lineTo(x+sg*30,y+12); c.closePath(); c.fill(); });
  N.arbre(c,154,y,250,40,'#cbd5e1'); c.save(); c.fillStyle=LIA.lin(c,0,y-80+e,0,y+80+e,[[0,'#fde68a'],[.5,'#f59e0b'],[1,'#92400e']]); c.fillRect(404,y-80+e,200,160); c.strokeStyle='#1e293b'; c.lineWidth=1.8; c.strokeRect(404,y-80+e,200,160); c.restore(); N.arbre(c,604,y,202,40,'#cbd5e1');
  N.t(c,'axe A',150,y+64,{s:13,c:'#475569',w:800});
  if(ph>=1){ const cx=504, top=y-80+e; c.fillStyle='#94a3b8'; c.fillRect(cx-4,top-70,8,70); c.fillStyle='#fff'; c.beginPath(); c.arc(cx,top-120,50,0,7); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=3; c.stroke(); for(let i=0;i<20;i++){ const b=i*PI/10; c.lineWidth=1.5; c.beginPath(); c.moveTo(cx+40*Math.cos(b),top-120+40*Math.sin(b)); c.lineTo(cx+46*Math.cos(b),top-120+46*Math.sin(b)); c.stroke(); }
   const ang=-PI/2+e*.12; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(cx,top-120); c.lineTo(cx+38*Math.cos(ang),top-120+38*Math.sin(ang)); c.stroke(); N.t(c,'comparateur',cx+110,top-130,{s:14,c:'#334155',w:800}); }
  if(ph===2){ D.carte(c,650,60,270,96,'#16a34a',{f:'#f0fdf4',actif:true}); N.t(c,'lecture : 0,03 mm',785,92,{s:17,c:'#166534',w:900}); N.cadre(c,700,108,['batt','0,04','A'],36); }
  const PI=Math.PI;
 }}'''.replace("const ang=-PI/2", "const ang=-Math.PI/2").replace("const b=i*PI/10", "const b=i*Math.PI/10")

B_DERIVE = r'''{W:960,H:540,phases:[
 {t:"Flèche décalée de la cote : la tolérance porte sur la SURFACE (élément intégral).",d:6},
 {t:"Flèche dans le prolongement de la ligne de cote : elle porte sur l’AXE (élément dérivé).",d:6},
 {t:"Localisation : l’axe du trou doit être dans un cylindre Ø0,1 placé par des cotes encadrées.",d:7}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  if(ph<2){ N.arbre(c,260,290,420,80,'#cbd5e1'); N.coteV(c,210,370,200,260,'Ø40');
   if(ph===0){ N.cadre(c,520,80,['cyl','0,02'],46); N.repere(c,[[546,126],[546,160],[560,160],[560,210]]); D.pastille(c,'la surface cylindrique',700,250,'#0f172a',{s:13}); }
   else { N.cadre(c,60,80,['rect','Ø0,02'],46); N.repere(c,[[86,126],[86,150],[200,150],[200,210]]); c.strokeStyle='#dc2626'; c.lineWidth=3; c.setLineDash([16,4,3,4]); c.beginPath(); c.moveTo(250,290); c.lineTo(690,290); c.stroke(); c.setLineDash([]); D.pastille(c,'l’axe de l’arbre',480,250,'#dc2626',{s:13}); } }
  else { N.hach(c,200,120,520,320,'#475569'); c.fillStyle='#fff'; c.beginPath(); c.arc(520,230,40,0,7); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=2; c.stroke(); N.axe(c,470,230,570,230); N.axe(c,520,180,520,280);
   N.ref(c,460,440,'A',0,1,26); N.ref(c,200,300,'B',-1,0,30);
   c.save(); c.font='700 17px Cambria,serif'; c.strokeStyle='#0f172a'; c.lineWidth=1.6; c.restore();
   N.coteH(c,200,520,95,120,''); c.strokeStyle='#0f172a'; c.lineWidth=1.6; c.strokeRect(336,66,48,26); N.t(c,'80',360,79,{s:16,serif:true});
   N.coteV(c,230,440,760,720,''); c.strokeRect(764,320,40,26); N.t(c,'50',784,333,{s:16,serif:true}); c.strokeStyle='#0f172a'; c.lineWidth=1; c.beginPath(); c.moveTo(560,230); c.lineTo(766,230); c.stroke();
   N.cadre(c,600,470,['loc','Ø0,1','A','B'],40); N.repere(c,[[630,470],[630,300],[548,258]]);
   c.strokeStyle='#16a34a'; c.lineWidth=2; c.beginPath(); c.arc(520,230,9,0,7); c.stroke(); D.pastille(c,'zone Ø0,1 (agrandie)',380,170,'#16a34a',{s:12}); }
 }}'''

TAB = '<table class="t"><tr><th>Famille</th><th>Caractéristiques</th><th>Référence ?</th></tr>' + \
    '<tr><td><b>Forme</b></td><td>rectitude, planéité, circularité, cylindricité, forme d’une ligne, forme d’une surface</td><td>non</td></tr>' + \
    '<tr><td><b>Orientation</b></td><td>parallélisme, perpendicularité, inclinaison</td><td>oui</td></tr>' + \
    '<tr><td><b>Position</b></td><td>localisation, coaxialité, symétrie</td><td>oui</td></tr>' + \
    '<tr><td><b>Battement</b></td><td>battement simple, battement total</td><td>oui</td></tr></table>'

P_ZONES = prof('''<table class="t"><tr><th>Caractéristique</th><th>Zone de tolérance (largeur t)</th></tr>
<tr><td>rectitude d’une ligne</td><td>2 droites parallèles distantes de t (Ø t si on tolère un axe : cylindre)</td></tr>
<tr><td>planéité</td><td>2 plans parallèles distants de t</td></tr>
<tr><td>circularité</td><td>2 cercles concentriques coplanaires, écart radial t</td></tr>
<tr><td>cylindricité</td><td>2 cylindres coaxiaux, écart radial t</td></tr>
<tr><td>parallélisme, perpendicularité, inclinaison</td><td>2 plans (ou cylindre Ø t pour un axe) orientés par rapport à la référence</td></tr>
<tr><td>localisation</td><td>cylindre Ø t (axe) ou 2 plans, centré sur la position théorique exacte</td></tr>
<tr><td>coaxialité</td><td>cylindre Ø t coaxial à l’axe de référence</td></tr>
<tr><td>battement simple / total</td><td>écart lu au comparateur sur un cercle / sur toute la surface, pièce tournant autour de la référence</td></tr></table>
<p>Hiérarchie : une tolérance de position contient l’orientation, qui contient la forme. On écrit donc t<sub>forme</sub> &lt; t<sub>orientation</sub> &lt; t<sub>position</sub> sur un même élément.</p>''', 'Zones de tolérance (ISO 1101)')

P_GPS = prof('''<ul><li><b>Principe d’indépendance (ISO 8015)</b> : chaque exigence, dimensionnelle ou géométrique, est vérifiée séparément. Une cote Ø20 ±0,1 ne limite pas la forme de l’arbre.</li>
<li><b>Exigence de l’enveloppe Ⓔ</b> (ISO 14405) : l’élément ne doit pas dépasser l’enveloppe de forme parfaite au maximum de matière. Utilisée pour les ajustements.</li>
<li><b>Maximum de matière Ⓜ</b> (ISO 2692) : la tolérance géométrique peut augmenter quand la dimension s’éloigne du maximum de matière. Utilisée pour garantir un montage (trous de fixation).</li>
<li><b>Système de références A | B | C</b> : primaire (3 points de contact, plan), secondaire (2 points), tertiaire (1 point). L’ordre des lettres compte.</li>
<li><b>Cotes encadrées (TED)</b> : dimensions théoriquement exactes, sans tolérance, qui placent la zone d’une localisation.</li></ul>''', 'Notions GPS à maîtriser')

FINAL = prof(
 corrige('Écrire en toutes lettres la spécification « ⌖ Ø0,1 | A | B » portée par l’axe d’un trou.',
  '<p>L’axe réel du trou doit être compris dans un <b>cylindre de diamètre 0,1 mm</b>, dont l’axe est à la position théorique exacte définie par les cotes encadrées, par rapport au système de références : <b>A primaire</b> (plan), <b>B secondaire</b>.</p>', 'Exercice 1')
 + corrige('Une portée de roulement Ø30 k6 doit être bien coaxiale aux deux autres portées A et B. Quelle spécification proposer ?',
  '<p>Coaxialité <b>◎ Ø0,01 | A-B</b> (référence commune aux deux portées) ou battement total <b>⌰ 0,01 | A-B</b>, plus facile à contrôler au comparateur entre pointes. On ajoute souvent une cylindricité de 0,005 sur la portée pour respecter la géométrie de la bague.</p>', 'Exercice 2')
 + corrige('Planéité 0,05 et parallélisme 0,03 par rapport à A sur la même face : la spécification est-elle cohérente ?',
  '<p>Non. Le parallélisme limite déjà la forme : la planéité réelle sera au plus 0,03. Une planéité de 0,05 n’a pas de sens. Il faut <b>t<sub>planéité</sub> &lt; t<sub>parallélisme</sub></b>, par exemple planéité 0,01 et parallélisme 0,03.</p>', 'Exercice 3')
 + corrige('Contrôle : battement simple 0,04 | A. Lectures au comparateur sur un tour : mini −0,012 mm, maxi +0,021 mm. Conforme ?',
  '<p>Battement lu = 0,021 − (−0,012) = <b>0,033 mm</b> &lt; 0,04 : <b>conforme</b>. Le contrôle se fait dans plusieurs sections ; la plus mauvaise est retenue.</p>', 'Exercice 4'),
 'Entraînement type concours')

COURS = {
 'sections': [
  {'id': 'pourquoi', 'court': 'Pourquoi ?', 'titre': 'La cote ne suffit pas',
   'chapo': 'Une pièce peut avoir la bonne dimension et une mauvaise forme.',
   'html': '<div id="anB1"></div>' + fbloc('Tolérance géométrique = limite de forme, d’orientation ou de position', 'Définition')},
  {'id': 'familles', 'court': 'Les 14 symboles', 'titre': 'Quatorze symboles, quatre familles',
   'chapo': 'Forme, orientation, position et battement.',
   'html': '<div id="anB2"></div>' + TAB + note('astuce', 'forme = la surface seule ; les trois autres familles = par rapport à une référence.')},
  {'id': 'cadre', 'court': 'Le cadre', 'titre': 'Lire un cadre de tolérance',
   'chapo': 'Un rectangle découpé en cases, relié à la surface par une flèche.',
   'html': '<div id="anB3"></div>' + etapes(['Case 1 : le symbole.', 'Case 2 : la valeur en mm (avec Ø si la zone est un cylindre).', 'Case 3 : la ou les lettres de référence.'])},
  {'id': 'zone', 'court': 'La zone', 'titre': 'La zone de tolérance',
   'chapo': 'La surface réelle doit rester dans une zone de largeur égale à la tolérance.',
   'html': '<div id="anB4"></div>', 'prof': P_ZONES},
  {'id': 'reference', 'court': 'La référence', 'titre': 'Avec ou sans référence',
   'chapo': 'Un triangle noirci désigne la surface qui sert de référence.',
   'html': '<div id="anB5"></div>' + note('piege', 'la référence est une surface de la pièce, désignée par une lettre majuscule dans un carré.'), 'prof': P_GPS},
  {'id': 'battement', 'court': 'Le battement', 'titre': 'Contrôler un battement',
   'chapo': 'On fait tourner la pièce et on lit l’écart sur un comparateur.',
   'html': '<div id="anB6"></div>'},
 ],
 'objectifs': '<ul><li>Reconnaître les 14 symboles des tolérances géométriques.</li><li>Lire un cadre de tolérance : symbole, valeur, référence.</li><li>Dire si une surface est conforme à sa zone de tolérance.</li></ul>',
 'competences': '<ul><li>Lire et interpréter un dessin technique.</li><li>Utiliser un langage normalisé.</li><li>Associer une exigence à une représentation.</li></ul>',
 'questions': '<p>Partie 2 sur 4. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Une tolérance géométrique limite la forme, l’orientation ou la position d’un élément, en plus de sa dimension.</li>
<li>Il y a 14 symboles en 4 familles : forme (6), orientation (3), position (3), battement (2).</li>
<li>Le cadre se lit de gauche à droite : symbole, valeur en mm, lettre de la référence.</li>
<li>La forme n’a pas de référence ; orientation, position et battement en ont une.</li>
<li>La surface réelle doit rester dans la zone de tolérance pour que la pièce soit conforme.</li></ul>''',
 'prof_final': '<div id="anB7"></div>' + FINAL,
 'anims': {'anB1': B_BANANE, 'anB2': B_FAM, 'anB3': B_CADRE, 'anB4': B_ZONE, 'anB5': B_REF, 'anB6': B_BATT, 'anB7': B_DERIVE},
}

KS = list(NOMS)
B_FIG = r'''{W:960,H:440,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f8fafc'); const ks=%s;
  if(ph<14){ c.strokeStyle='#0f172a'; c.lineWidth=3; c.strokeRect(400,140,160,160); N.sym(c,ks[ph],480,220,130); }
  if(ph===14){ N.hach(c,260,220,440,150,'#475569'); N.cadre(c,300,60,['para','0,03','A'],52); N.repere(c,[[326,112],[326,170],[480,170],[480,220]]); N.ref(c,560,370,'A',0,1,26); }
  if(ph===15){ N.hach(c,260,200,440,170,'#475569'); N.cadre(c,300,60,['plan','0,05'],52); N.repere(c,[[326,112],[326,160],[480,160],[480,200]]); }
  if(ph===16){ const y=230; N.arbre(c,200,y,270,44,'#cbd5e1'); N.arbre(c,470,y,270,70,'#cbd5e1'); N.coteV(c,y-44,y+44,320,null,'Ø30'); N.ref(c,320,y+44+4,'B',0,1,30); N.coteV(c,y-70,y+70,640,null,'Ø50'); N.cadre(c,560,50,['coax','Ø0,02','B'],46); N.repere(c,[[586,96],[586,120],[640,120],[640,y-74]]); N.t(c,'flèches dans le prolongement des lignes de cote : on tolère les AXES',480,415,{s:14,c:'#334155',w:800}); }
  if(ph===17){ const y=210, t=56, x1=240, x2=720; c.fillStyle='rgba(22,163,74,.12)'; c.fillRect(x1,y-t/2,x2-x1,t); c.strokeStyle='#16a34a'; c.lineWidth=2; c.setLineDash([8,5]); [y-t/2,y+t/2].forEach(yy=>{ c.beginPath(); c.moveTo(x1,yy); c.lineTo(x2,yy); c.stroke(); }); c.setLineDash([]); N.hach(c,x1,y+t/2+6,x2-x1,120,'#475569'); c.strokeStyle='#0f172a'; c.lineWidth=3.5; c.beginPath(); for(let i=0;i<=80;i++){ const u=i/80; const d=Math.sin(u*8)*12+Math.sin(u*21)*6; i?c.lineTo(x1+u*(x2-x1),y+d):c.moveTo(x1+u*(x2-x1),y+d); } c.stroke(); N.dbl(c,x2+50,y-t/2,y+t/2,'#16a34a','t = 0,05',{dx:52}); N.t(c,'défaut mesuré : 0,04 mm (agrandi)',480,60,{s:15,c:'#334155',w:800}); }
  if(ph===18){ N.hach(c,300,150,360,220,'#475569'); c.fillStyle='#fff'; c.beginPath(); c.arc(480,240,40,0,7); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=2; c.stroke(); N.axe(c,420,240,540,240); N.axe(c,480,180,480,300); N.t(c,'le trou doit être bien placé',480,410,{s:15,c:'#334155',w:800}); }
  if(ph===19){ N.hach(c,300,200,300,170,'#475569'); c.strokeStyle='#dc2626'; c.lineWidth=5; c.beginPath(); c.moveTo(600,200); c.lineTo(600,370); c.stroke(); N.ref(c,450,370,'A',0,1,26); N.t(c,'la face rouge doit être bien d’équerre avec A',480,80,{s:15,c:'#334155',w:800}); }
 }}''' % (','.join('{t:"%d"}' % i for i in range(20)), json.dumps(KS))
def F(n, leg): return (B_FIG, n, leg)
def symq(k, autres):
    l = [k] + autres
    return {'q': 'Nom du symbole :', 'cols': 2, 'c': [(NOMS[x], x == k) for x in l]}
def famq(k):
    f = [n for n, ks in FAM.items() if k in ks][0]
    return {'q': 'Famille :', 'cols': 4, 'fixe': True, 'c': [(n, n == f) for n in FAM]}

MISSIONS = [
 {'id': 'B1', 'fig': F(KS.index('plan'), 'Symbole 1'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (1)', 'enonce': 'Un parallélogramme.', 'qcm': symq('plan', ['para', 'rect', 'profS']), 'qcms': [famq('plan')],
  'mini_titre': 'les 14 symboles', 'mini': '<div id="mB1"></div>', 'reso': etapes(['Le parallélogramme représente un plan vu en perspective : planéité.', 'Famille forme, sans référence.'])},
 {'id': 'B2', 'fig': F(KS.index('perp'), 'Symbole 2'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (2)', 'enonce': 'Un trait vertical posé sur un trait horizontal.', 'qcm': symq('perp', ['para', 'incl', 'sym']), 'qcms': [famq('perp')],
  'reso': etapes(['Deux traits à 90° : perpendicularité.', 'Famille orientation : il faut une référence.'])},
 {'id': 'B3', 'fig': F(KS.index('coax'), 'Symbole 3'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (3)', 'enonce': 'Deux cercles de même centre.', 'qcm': symq('coax', ['circ', 'loc', 'cyl']), 'qcms': [famq('coax')],
  'reso': etapes(['Deux cercles concentriques : coaxialité.', 'Famille position.'])},
 {'id': 'B4', 'fig': F(KS.index('loc'), 'Symbole 4'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (4)', 'enonce': 'Un cercle traversé par une croix.', 'qcm': symq('loc', ['coax', 'circ', 'sym']), 'qcms': [famq('loc')],
  'reso': etapes(['La croix marque une position : localisation.', 'Elle place un trou ou un axe par rapport aux références.'])},
 {'id': 'B5', 'fig': F(KS.index('cyl'), 'Symbole 5'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (5)', 'enonce': 'Un cercle entre deux traits penchés.', 'qcm': symq('cyl', ['circ', 'coax', 'batt']), 'qcms': [famq('cyl')],
  'reso': etapes(['Le cercle et les deux génératrices : cylindricité.', 'Famille forme.'])},
 {'id': 'B6', 'fig': F(KS.index('battT'), 'Symbole 6'), 'q': 'Symbole', 'titre': 'Reconnaître un symbole (6)', 'enonce': 'Deux flèches penchées reliées par un trait.', 'qcm': symq('battT', ['batt', 'para', 'incl']), 'qcms': [famq('battT')],
  'reso': etapes(['Deux flèches : battement total (une seule flèche : battement simple).'])},
 {'id': 'B7', 'fig': F(14, 'Cadre de tolérance'), 'q': 'Cadre', 'titre': 'Lire un cadre', 'enonce': 'Lis le cadre de gauche à droite.',
  'qcm': {'q': 'Caractéristique :', 'cols': 3, 'c': [('parallélisme', True), ('planéité', False), ('symétrie', False)]},
  'qcms': [{'q': 'Référence :', 'cols': 3, 'fixe': True, 'c': [('A', True), ('aucune', False), ('0,03', False)]}], 'champs': [('tolérance', 0.03, 'mm', .0001)],
  'reso': etapes(['Case 1 : parallélisme. Case 2 : 0,03 mm. Case 3 : référence A.', 'La face du dessus doit rester dans une zone de 0,03 mm parallèle à A.'])},
 {'id': 'B8', 'fig': F(15, 'Cadre de tolérance'), 'q': 'Cadre', 'titre': 'Un cadre à deux cases', 'enonce': 'Pourquoi n’y a-t-il pas de troisième case ?',
  'qcm': {'q': 'Réponse :', 'c': [('la planéité est une tolérance de forme : pas de référence', True), ('on a oublié la référence', False), ('la valeur est trop petite', False)]}, 'champs': [('tolérance', 0.05, 'mm', .0001)],
  'reso': etapes(['Planéité = forme.', 'Une tolérance de forme ne concerne que la surface elle-même : pas de référence.'])},
 {'id': 'B9', 'fig': F(16, 'Arbre et coaxialité'), 'q': 'Cadre', 'titre': 'Une zone cylindrique', 'enonce': 'Le cadre contient « Ø0,02 ».',
  'qcm': {'q': 'La zone de tolérance est :', 'c': [('un cylindre de diamètre 0,02 mm', True), ('deux plans distants de 0,02 mm', False), ('un cercle de rayon 2 mm', False)]},
  'reso': etapes(['Le signe Ø devant la valeur : zone cylindrique.', 'L’axe tolérancé doit rester dans un cylindre Ø0,02 coaxial à la référence B.'])},
 {'id': 'B10', 'fig': F(17, 'Zone de planéité 0,05'), 'q': 'Zone', 'titre': 'Conforme ou non ? (1)', 'enonce': 'Planéité 0,05 mm demandée. Défaut mesuré : 0,04 mm.',
  'qcm': {'q': 'La pièce est :', 'cols': 2, 'fixe': True, 'c': [('conforme', True), ('refusée', False)]},
  'mini_titre': 'la zone de tolérance', 'mini': '<div id="mB10"></div>', 'reso': etapes(['0,04 ≤ 0,05 : la surface tient dans la zone.', 'Pièce conforme.'])},
 {'id': 'B11', 'q': 'Zone', 'titre': 'Conforme ou non ? (2)', 'enonce': 'Battement 0,03 | A demandé. Au comparateur on lit de −0,01 à +0,025 mm.',
  'champs': [('battement lu', 0.035, 'mm', .0001)], 'qcm': {'q': 'La pièce est :', 'cols': 2, 'fixe': True, 'c': [('conforme', False), ('refusée', True)]},
  'reso': etapes(['Battement lu = 0,025 − (−0,01) = 0,035 mm.', '0,035 > 0,03 : refusée.'])},
 {'id': 'B12', 'fig': F(18, 'Plaque percée'), 'q': 'Choix', 'titre': 'Choisir un symbole (1)', 'enonce': 'Le trou doit être à la bonne place pour qu’une vis entre.',
  'qcm': {'q': 'Symbole adapté :', 'cols': 2, 'c': [('localisation', True), ('circularité', False), ('planéité', False), ('battement simple', False)]},
  'reso': etapes(['Il s’agit de placer un élément : famille position.', 'Pour un trou : localisation.'])},
 {'id': 'B13', 'fig': F(19, 'Face d’équerre'), 'q': 'Choix', 'titre': 'Choisir un symbole (2)', 'enonce': 'La face rouge doit être bien d’équerre avec la face A.',
  'qcm': {'q': 'Symbole adapté :', 'cols': 2, 'c': [('perpendicularité', True), ('parallélisme', False), ('rectitude', False), ('symétrie', False)]},
  'reso': etapes(['D’équerre = à 90°.', 'Perpendicularité par rapport à A.'])},
 {'id': 'B14', 'q': 'Famille', 'titre': 'Besoin d’une référence ?', 'enonce': 'Coche les caractéristiques qui n’ont jamais de référence.',
  'qcm': {'q': 'Plusieurs réponses :', 'multi': True, 'cols': 3, 'c': [('rectitude', True), ('circularité', True), ('planéité', True), ('parallélisme', False), ('coaxialité', False), ('battement simple', False)]},
  'reso': etapes(['Sans référence : la famille forme.', 'Rectitude, circularité, planéité en font partie.'])},
]

TP = {'titre': 'TP — Tolérances géométriques', 'sous': 'Reconnaître les symboles, lire les cadres, interpréter les zones et choisir la bonne spécification.',
      'intro': note('info', 'garde le tableau des 14 symboles sous les yeux au début, puis essaie sans.'), 'missions': MISSIONS, 'anims': {'mB1': B_FAM, 'mB10': B_ZONE}}

JEU_JS = r'''
const I=k=>NRM.img(k,120,90,58);
K.jeu.paires('jeu',{cle:'jeu-b',titre:'Memory des symboles',sous:'Jeu de la partie 2',regle:'Associe chaque symbole à son nom. Le moins de coups possible.',
 paires:[[I('rect'),'rectitude'],[I('plan'),'planéité'],[I('circ'),'circularité'],[I('cyl'),'cylindricité'],[I('para'),'parallélisme'],[I('perp'),'perpendicularité'],[I('loc'),'localisation'],[I('coax'),'coaxialité']]});
K.jeu.tri('jeu2',{cle:'jeu-b2',titre:'Les quatre familles',sous:'Tri',regle:'Range chaque caractéristique dans sa famille. +10 s par erreur.',manches:[
 {titre:'Quelle famille ?',bacs:['forme','orientation','position','battement'],items:[{t:'rectitude',b:0},{t:'planéité',b:0},{t:'circularité',b:0},{t:'cylindricité',b:0},{t:'parallélisme',b:1},{t:'perpendicularité',b:1},{t:'inclinaison',b:1},{t:'localisation',b:2},{t:'coaxialité',b:2},{t:'symétrie',b:2},{t:'battement simple',b:3},{t:'battement total',b:3}]}]});
K.jeu.duel('jeu3',{cle:'jeu-b3',titre:'Duel des symboles',sous:'Quiz chronométré',regle:'Reconnais le symbole avant la fin du temps. 3 vies.',temps:8,n:14,Q:[
 {q:'Quel symbole ?',fig:I('rect'),c:['rectitude','planéité','symétrie','parallélisme'],r:0},
 {q:'Quel symbole ?',fig:I('plan'),c:['planéité','parallélisme','rectitude','inclinaison'],r:0},
 {q:'Quel symbole ?',fig:I('circ'),c:['circularité','coaxialité','cylindricité','localisation'],r:0},
 {q:'Quel symbole ?',fig:I('cyl'),c:['cylindricité','circularité','coaxialité','battement simple'],r:0},
 {q:'Quel symbole ?',fig:I('profL'),c:['forme d’une ligne','forme d’une surface','circularité','inclinaison'],r:0},
 {q:'Quel symbole ?',fig:I('profS'),c:['forme d’une surface','forme d’une ligne','planéité','symétrie'],r:0},
 {q:'Quel symbole ?',fig:I('para'),c:['parallélisme','planéité','battement total','inclinaison'],r:0},
 {q:'Quel symbole ?',fig:I('perp'),c:['perpendicularité','inclinaison','parallélisme','symétrie'],r:0},
 {q:'Quel symbole ?',fig:I('incl'),c:['inclinaison','perpendicularité','battement simple','parallélisme'],r:0},
 {q:'Quel symbole ?',fig:I('loc'),c:['localisation','coaxialité','circularité','symétrie'],r:0},
 {q:'Quel symbole ?',fig:I('coax'),c:['coaxialité','circularité','localisation','cylindricité'],r:0},
 {q:'Quel symbole ?',fig:I('sym'),c:['symétrie','rectitude','parallélisme','planéité'],r:0},
 {q:'Quel symbole ?',fig:I('batt'),c:['battement simple','battement total','inclinaison','parallélisme'],r:0},
 {q:'Quel symbole ?',fig:I('battT'),c:['battement total','battement simple','parallélisme','cylindricité'],r:0}]});
'''
JEU = {'titre': 'Memory des symboles', 'sous': 'Associe les 14 symboles à leur nom, range-les par famille, puis relève le duel chronométré.', 'chips': ['Memory', 'Tri par famille', 'Duel'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Les quatre familles</h2><div class="scene" id="jeu2"></div><h2 style="margin:26px 0 12px;font-size:22px">Duel des symboles</h2><div class="scene" id="jeu3"></div>', 'js': JEU_JS}

def im(k): return "'+NRM.img('%s',110,80,52)" % k
EVAL = {'titre': 'Évaluation — Tolérances géométriques', 'sous': '14 questions, note sur 20.', 'texte': 'Symboles, familles, cadre de tolérance, zone, conformité.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Quel symbole ?''' + im('plan') + ''',c:['planéité','parallélisme','rectitude','inclinaison'],r:0},
 {q:'Quel symbole ?''' + im('perp') + ''',c:['perpendicularité','inclinaison','parallélisme','symétrie'],r:0},
 {q:'Quel symbole ?''' + im('coax') + ''',c:['coaxialité','circularité','localisation','cylindricité'],r:0},
 {q:'Quel symbole ?''' + im('loc') + ''',c:['localisation','coaxialité','symétrie','circularité'],r:0},
 {q:'Quel symbole ?''' + im('battT') + ''',c:['battement total','battement simple','parallélisme','inclinaison'],r:0},
 {q:'Combien y a-t-il de symboles de tolérances géométriques ?',c:['14','4','10','20'],r:0},
 {q:'La circularité appartient à la famille :',c:['forme','orientation','position','battement'],r:0},
 {q:'Le parallélisme appartient à la famille :',c:['orientation','forme','position','battement'],r:0},
 {q:'Quelle famille n’a jamais de référence ?',c:['forme','orientation','position','battement'],r:0},
 {q:'Dans un cadre, la deuxième case contient :',c:['la valeur de la tolérance en mm','le symbole','la référence','le nom de la pièce'],r:0},
 {q:'Le triangle noirci relié à une lettre désigne :',c:['une surface de référence','la zone de tolérance','une soudure','un défaut'],r:0},
 {q:'« Ø0,02 » dans un cadre indique une zone :',c:['cylindrique de diamètre 0,02 mm','plane de 2 mm','circulaire de rayon 0,02 mm','de 0,02 degré'],r:0},
 {q:'Planéité 0,05 mm, défaut mesuré 0,07 mm : la pièce est',c:['refusée','conforme'],r:0},
 {type:'num',q:'Au comparateur on lit de −0,02 à +0,01 mm. Battement lu (mm) ?',r:0.03,rs:'0,03',u:'mm',tol:.0001}]'''}

HERO = r'''(c,T)=>{ const D=K.D, N=NRM; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#052e16'); g.addColorStop(1,'#15803d'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.95)'; D.boite(c,40,40,560,320,22); c.fill(); const ks=N.GPSK, k=ks[Math.floor(T/1.6)%ks.length]; c.strokeStyle='#0f172a'; c.lineWidth=3; c.strokeRect(250,90,140,140); N.sym(c,k,320,160,112); N.t(c,N.GPS[k][0],320,272,{s:24,w:900}); N.t(c,'famille : '+N.GPS[k][1],320,306,{s:16,c:'#15803d',w:800}); }'''

S = {'court': 'Partie 2 · Tolérances géométriques', 'titre': 'Partie 2 — Tolérances géométriques', 'couleurs': ('#15803d', '#14532d', '#dcfce7'),
 'sous': 'Rectitude, planéité, perpendicularité, localisation… Quatorze symboles pour dire au fabricant quelle forme et quelle position respecter.',
 'chips': ['6 parties de cours', '14 symboles', '14 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
