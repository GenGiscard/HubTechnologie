# Parties 1 et 2 — Phases du cycle, diagramme d'états, chronogrammes, cadence
from gen import fr, vec, cadre, note, fbloc, etapes, svg

A_CYCLE = r'''{W:960,H:540,phases:[
 {t:"Étape 1 : la bande avance et se positionne entre les lames.",d:4},
 {t:"Étape 2 : le servomoteur fait tourner l’arbre à cames, les porte-lames se ferment.",d:5},
 {t:"Étape 3 : arbre à cames immobile, la tige du vérin rentre : c’est la coupe.",d:4.5},
 {t:"Étape 4 : l’arbre à cames tourne en sens inverse, les porte-lames s’ouvrent, la pièce est évacuée.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0f9ff'); D.grille(c,30);
  let k=0,v=0; if(ph===1) k=K.ease(p); if(ph===2){ k=1; v=K.ease(p); } if(ph===3){ k=1-K.ease(p); v=1-K.ease(Math.min(1,p*3)); }
  SUP.cisaille(c,60,70,1,k,v,T);
  if(ph===0){ const x=330+K.ease(p)*60; c.fillStyle='rgba(236,72,153,.55)'; D.fl(c,330,262,330+90*K.ease(p),262,'#be185d',3,12); D.pastille(c,'avancement',380,290,'#be185d',{s:13}); }
  const et=['positionnement','fermeture','coupe','ouverture + évacuation'];
  et.forEach((s,i)=>{ const y=80+i*86; D.carte(c,640,y,280,66,i===ph?'#0284c7':'#cbd5e1',{f:i===ph?'#e0f2fe':'#fff',actif:i===ph}); D.t(c,'Étape '+(i+1),780,y+22,{s:13,c:'#64748b',w:800}); D.t(c,s,780,y+45,{s:17,c:i===ph?'#075985':'#334155',w:800}); });
  D.pastille(c,'4 cycles par bande → 5 pièces',780,450,'#0f766e',{s:14});
 }}'''

A_PHASES = r'''{W:960,H:540,phases:[
 {t:"A : porte-lames complètement ouverts (α = 35°, tige sortie).",d:3.5},
 {t:"B : fermeture. Le servomoteur tourne, la tige du vérin reste sortie.",d:3.5},
 {t:"C : porte-lames fermés, début de coupe. La tige est encore sortie.",d:3.5},
 {t:"D : phase de coupe. Arbre à cames immobile, la tige rentre.",d:3.5},
 {t:"E : fin de coupe. Tige rentrée, lame en position basse.",d:3.5},
 {t:"F : ouverture. La tige est ressortie, l’arbre à cames tourne en sens inverse.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0f9ff');
  const K0=[0,null,1,1,1,null], V0=[0,0,0,null,1,0]; let k=K0[ph], v=V0[ph];
  if(ph===1) k=K.ease(p); if(ph===5) k=1-K.ease(p); if(ph===3) v=K.ease(p);
  SUP.cisaille(c,40,70,1,k,v,T,{labels:false});
  const L=['A','B','C','D','E','F'];
  L.forEach((s,i)=>{ const x=560+(i%3)*126, y=90+Math.floor(i/3)*120; D.carte(c,x,y,108,96,i===ph?'#0284c7':'#cbd5e1',{f:i===ph?'#e0f2fe':'#fff',actif:i===ph}); D.t(c,s,x+54,y+36,{s:34,c:i===ph?'#0369a1':'#94a3b8',w:900}); D.t(c,['ouverts','fermeture','fermés','coupe','fin coupe','ouverture'][i],x+54,y+74,{s:13,c:'#475569',w:800}); });
  const rows=[['servomoteur',ph===1||ph===5?'tourne':'à l’arrêt'],['arbre à cames',ph===1||ph===5?'tourne':'immobile'],['tige du vérin',ph===3?'rentre':(ph===4?'rentrée':'sortie')]];
  rows.forEach(([a,b],i)=>{ D.t(c,a,580,360+i*44,{s:16,c:'#334155',a:'left',w:700}); D.pastille(c,b,840,360+i*44,b==='tourne'||b==='rentre'?'#16a34a':'#64748b',{s:14}); });
 }}'''

A_ETATS = r'''{W:960,H:540,phases:[
 {t:"Pseudo-état initial : Demande [Capteur haut] / Coupes := 0.",d:4},
 {t:"Fermeture porte-lames (do / M+) jusqu’à Cap = Cap_1.",d:3.5},
 {t:"Rentrée de la tige (do / V−). En sortant de l’état : Coupes := Coupes + 1.",d:4.5},
 {t:"Sortie de la tige (do / V+) jusqu’à « Capteur vérin s ».",d:3.5},
 {t:"État composite à deux régions parallèles : ouverture ET évacuation, en même temps.",d:5},
 {t:"On sort quand les deux régions sont finies. Coupes < Nb coupe : avancement de la bande, puis on recommence.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0f9ff');
  const box=(x,y,w,h,t,s,on)=>{ D.carte(c,x,y,w,h,on?'#0284c7':'#94a3b8',{f:on?'#e0f2fe':'#fff',actif:on,r:12}); D.t(c,t,x+w/2,y+20,{s:15,c:on?'#075985':'#0f172a',w:800}); c.strokeStyle=on?'#7dd3fc':'#e2e8f0'; c.lineWidth=1.5; c.beginPath(); c.moveTo(x+8,y+34); c.lineTo(x+w-8,y+34); c.stroke(); D.t(c,s,x+12,y+50,{s:13,c:'#475569',a:'left',w:600}); };
  c.fillStyle='#0f172a'; c.beginPath(); c.arc(420,34,11,0,7); c.fill();
  D.fl(c,420,46,420,78,'#334155',2,10); D.t(c,'Demande [Capteur haut] / Coupes := 0',440,60,{s:12,c:'#334155',a:'left'});
  box(330,80,180,64,'Fermeture porte-lames','do / M+',ph===1);
  D.fl(c,420,144,420,170,'#334155',2,10); D.t(c,'when (Cap = Cap_1)',432,157,{s:12,c:'#334155',a:'left'});
  box(310,172,220,74,'Rentrée de la tige (coupe)','do / V−   exit / Coupes++',ph===2);
  D.fl(c,420,246,420,272,'#334155',2,10); D.t(c,'Capteur vérin r',432,259,{s:12,c:'#334155',a:'left'});
  box(330,274,180,60,'Sortie de la tige','do / V+',ph===3);
  D.fl(c,420,334,420,358,'#334155',2,10); D.t(c,'Capteur vérin s',432,346,{s:12,c:'#334155',a:'left'});
  c.fillStyle=ph===4?'rgba(2,132,199,.10)':'rgba(148,163,184,.10)'; c.strokeStyle=ph===4?'#0284c7':'#94a3b8'; c.lineWidth=2; D.boite(c,250,360,380,110,14); c.fill(); c.stroke();
  c.setLineDash([6,5]); c.beginPath(); c.moveTo(262,415); c.lineTo(618,415); c.stroke(); c.setLineDash([]);
  box(300,366,200,44,'Ouverture (do / M−)','',ph===4); box(300,420,200,44,'Évacuation pièce','',ph===4);
  D.t(c,'Cap = Cap_0',560,388,{s:12,c:'#334155'}); D.t(c,'Pièce évacuée',560,442,{s:12,c:'#334155'});
  // losange de choix
  c.fillStyle='#fff'; c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(440,478); c.lineTo(470,500); c.lineTo(440,522); c.lineTo(410,500); c.closePath(); c.fill(); c.stroke(); D.fl(c,440,470,440,478,'#334155',2,8);
  D.t(c,'[Coupes = Nb coupe] → fin',560,500,{s:12,c:'#334155',a:'left'}); D.fl(c,470,500,552,500,'#334155',2,9);
  box(60,250,190,64,'Avancement bande','do / Avancement',ph===5);
  c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(410,500); c.lineTo(155,500); c.lineTo(155,322); c.stroke(); D.fl(c,155,330,155,316,'#334155',2,9);
  D.t(c,'[Coupes < Nb coupe]',230,488,{s:12,c:'#334155'});
  c.beginPath(); c.moveTo(155,250); c.lineTo(155,112); c.lineTo(318,112); c.stroke(); D.fl(c,300,112,329,112,'#334155',2,9); D.t(c,'Bande en position',236,100,{s:12,c:'#334155'});
  const co=ph<2?0:(ph===2?(p>.7?1:0):1); D.carte(c,700,60,220,92,'#0f766e',{f:'#f0fdfa'}); D.t(c,'variable Coupes',810,86,{s:14,c:'#0f766e',w:800}); D.t(c,String(co)+' / 4',810,124,{s:30,c:'#134e4a',w:900});
 }}'''

# chronogramme animé (données de DR2 complétées)
A_CHRONO = r'''{W:960,H:560,phases:[
 {t:"Les entrées sont données : Demande à 0,2 s, Cap monte de 0,2 à 0,8 s…",d:4},
 {t:"Fermeture active de 0,2 s (Demande) à 0,8 s (Cap = Cap_1).",d:4},
 {t:"Rentrée de 0,8 à 1,1 s (capteur r), sortie de 1,1 à 1,4 s (capteur s). Coupes passe à 1 à 1,1 s.",d:5},
 {t:"Ouverture 1,4 → 2,0 s et évacuation 1,4 → 1,7 s : régions parallèles.",d:4.5},
 {t:"Avancement 2,0 → 2,4 s (bande en position), puis deuxième fermeture.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0f9ff');
  const x0=210,x1=920, tm=3.8, X=t=>x0+(x1-x0)*t/tm; const lanes=[['Demande','e'],['Cap','cap'],['Fermeture','s'],['Rentrée tige','s'],['Sortie tige','s'],['Ouverture','s'],['Évacuation','s'],['Avancement','s'],['Coupes','n']];
  const S={Fermeture:[[.2,.8],[2.4,3.0]],'Rentrée tige':[[.8,1.1],[3.0,3.3]],'Sortie tige':[[1.1,1.4],[3.3,3.6]],Ouverture:[[1.4,2.0],[3.6,3.8]],'Évacuation':[[1.4,1.7],[3.6,3.8]],Avancement:[[2.0,2.4]]};
  const e=K.ease(p), tc=[0,.2+.6*e,.8+.6*e,1.4+.6*e,2.0+1.8*e][ph];
  for(let t=0;t<=3.8;t+=.2){ const x=X(t); c.strokeStyle=Math.abs(t-Math.round(t))<.01?'#cbd5e1':'#eef2f7'; c.lineWidth=1; c.beginPath(); c.moveTo(x,24); c.lineTo(x,520); c.stroke(); if(Math.abs(t-Math.round(t))<.01) D.t(c,Math.round(t)+' s',x,536,{s:12,c:'#64748b'}); }
  lanes.forEach(([n,ty],i)=>{ const y=50+i*54, h=30; D.t(c,n,x0-14,y,{s:14,c:ty==='e'||ty==='cap'?'#64748b':'#0f172a',a:'right',w:800});
   c.strokeStyle='#94a3b8'; c.lineWidth=1; c.beginPath(); c.moveTo(x0,y+h/2); c.lineTo(x1,y+h/2); c.stroke();
   c.strokeStyle=ty==='s'?'#0284c7':(ty==='n'?'#0f766e':'#475569'); c.lineWidth=3; c.beginPath();
   const stop=ty==='e'||ty==='cap'?3.8:tc;
   if(ty==='e'){ c.moveTo(x0,y+h/2); c.lineTo(X(.2),y+h/2); c.lineTo(X(.2),y-h/2); c.lineTo(X(.22),y-h/2); c.lineTo(X(.22),y+h/2); c.lineTo(x1,y+h/2); }
   else if(ty==='cap'){ const pts=[[0,0],[.2,0],[.8,1],[1.4,1],[2.0,0],[2.4,0],[3.0,1],[3.3,1],[3.6,1],[3.8,.7]]; pts.forEach(([t,v],j)=>{ const yy=y+h/2-v*h; j?c.lineTo(X(t),yy):c.moveTo(X(t),yy); }); }
   else if(ty==='s'){ let lv=0; c.moveTo(x0,y+h/2); const iv=S[n]; for(let t=0;t<=stop+1e-6;t+=.01){ const on=iv.some(([a,b])=>t>=a-1e-6&&t<b-1e-6)?1:0; const yy=y+h/2-on*h; if(on!==lv){ c.lineTo(X(t),y+h/2-lv*h); c.lineTo(X(t),yy); lv=on; } } c.lineTo(X(stop),y+h/2-lv*h); }
   else { const ev=[[0,4],[.2,0],[1.1,1],[3.3,2]]; let lv=4; c.moveTo(x0,y+h/2-lv*h/4); ev.forEach(([t,v])=>{ if(t<=stop){ c.lineTo(X(t),y+h/2-lv*h/4); c.lineTo(X(t),y+h/2-v*h/4); lv=v; } }); c.lineTo(X(stop),y+h/2-lv*h/4); }
   c.stroke(); });
  if(ph>0){ c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(X(tc),28); c.lineTo(X(tc),516); c.stroke(); D.pastille(c,(Math.round(tc*10)/10).toFixed(1).replace('.',',')+' s',X(tc),18,'#dc2626',{s:12}); }
 }}'''

A_CADENCE = r'''{W:960,H:540,phases:[
 {t:"t1 : fermeture 0,6 s. t2 : ouverture 0,6 s.",d:4},
 {t:"t3 : rentrée de tige 0,3 s. t4 : sortie de tige 0,3 s.",d:4},
 {t:"t5 : du début de la 1re coupe (0,8 s) au début de la 2e (3,0 s) : 2,2 s.",d:4.5},
 {t:"t6 : entre deux activations de « Fermeture » (0,2 s et 2,4 s) : 2,2 s.",d:4.5},
 {t:"Exigence Id 1.5.1 : une coupe toutes les 2,2 s. Elle est satisfaite.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0f9ff');
  const x0=80,x1=900, X=t=>x0+(x1-x0)*t/3.4, y=230;
  const seg=[[.2,.8,'fermeture','#0284c7'],[.8,1.1,'rentrée','#ea580c'],[1.1,1.4,'sortie','#f59e0b'],[1.4,2.0,'ouverture','#7c3aed'],[2.0,2.4,'avance','#0f766e'],[2.4,3.0,'fermeture','#0284c7'],[3.0,3.3,'rentrée','#ea580c']];
  seg.forEach(([a,b,n,col])=>{ c.fillStyle=col; D.boite(c,X(a)+1,y,X(b)-X(a)-2,46,8); c.fill(); if(X(b)-X(a)>60) D.t(c,n,(X(a)+X(b))/2,y+23,{s:13,c:'#fff',w:800}); });
  c.fillStyle='rgba(124,58,237,.25)'; c.fillRect(X(1.4),y+52,X(1.7)-X(1.4),14); D.t(c,'évacuation',(X(1.4)+X(1.7))/2,y+80,{s:12,c:'#6d28d9',w:700});
  D.fl(c,x0,y+110,x1+20,y+110,'#334155',2,10); for(let t=0;t<=3.4;t+=.2){ c.strokeStyle='#334155'; c.lineWidth=1.5; c.beginPath(); c.moveTo(X(t),y+105); c.lineTo(X(t),y+115); c.stroke(); if(Math.round(t*10)%4===0) D.t(c,t.toFixed(1).replace('.',','),X(t),y+132,{s:12,c:'#475569'}); }
  const acc=(a,b,yy,lab,col)=>{ D.cote(c,X(a),yy,X(b),yy,'',col); D.pastille(c,lab,(X(a)+X(b))/2,yy-18,col,{s:13}); };
  if(ph>=0){ acc(.2,.8,y-30,'t1 = 0,6 s','#0284c7'); acc(1.4,2.0,y-30,'t2 = 0,6 s','#7c3aed'); }
  if(ph>=1){ acc(.8,1.1,y-74,'t3 = 0,3 s','#ea580c'); acc(1.1,1.4,y-118,'t4 = 0,3 s','#b45309'); }
  if(ph>=2){ c.globalAlpha=ph===2?K.ease(p):1; acc(.8,3.0,y+170,'t5 = 2,2 s','#dc2626'); c.globalAlpha=1; }
  if(ph>=3){ c.globalAlpha=ph===3?K.ease(p):1; acc(.2,2.4,y+214,'t6 = 2,2 s','#0f766e'); c.globalAlpha=1; }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,560,24,360,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'1 coupe / 2,2 s : Id 1.5.1 OK',740,59,{s:19,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#0b1220','#0c4a6e'); const k=(Math.sin(T*.8)*.5+.5); const v=Math.max(0,Math.sin(T*.8-1.2)); SUP.cisaille(c,90,28,.92,k,v>.6?(v-.6)/.4:0,T,{labels:false,sombre:true}); }'''

COURS = {
 'sections': [
  {'id': 'support', 'court': 'La cisaille CNT4', 'titre': 'Le support : la cisaille CNT4',
   'chapo': 'Poste 2 de l’unité : chaque bande est coupée en 5 pièces, donc 4 coupes par bande.',
   'html': '<div id="anA1"></div>' + etapes(['Sous-système de déplacement vertical : servomoteur, réducteur, arbre à cames, leviers, porte-lames.', 'Sous-système de coupe : vérin, levier excentrique, excentriques, plaque progressive, lame.', 'Les deux ne bougent jamais en même temps : arbre à cames immobile pendant la coupe.']) + note('astuce', 'le sujet conseille de commencer par la partie 1 : 10 minutes pour s’approprier le support, et des points quasi assurés (99 % des candidats l’ont traitée).')},
  {'id': 'phases', 'court': 'Les phases A à F', 'titre': 'Identifier les six phases du cycle (Q1)',
   'chapo': 'Pour chaque vue du DR1, deux indices suffisent : la position des porte-lames et celle de la tige du vérin.',
   'html': '<div id="anA2"></div>' + fbloc('A ouverts → B fermeture → C fermés, tige sortie → D coupe → E tige rentrée → F ouverture', 'Ordre du cycle') + note('piege', 'C et E se ressemblent : porte-lames fermés dans les deux cas. Seule la tige du vérin les distingue (sortie en C, rentrée en E).')},
  {'id': 'etats', 'court': 'Diagramme d’états', 'titre': 'Lire le diagramme d’états (Annexe D)',
   'chapo': 'Un état dure tant que son événement de sortie n’arrive pas. Les actions « do » durent tout l’état.',
   'html': '<div id="anA3"></div>' + etapes(['Transition = événement [garde] / effet. Ex. : Demande [Capteur haut] / Coupes := 0.', '« when (Cap = Cap_1) » : événement de changement, déclenché quand la condition devient vraie.', '« exit / Coupes := Coupes + 1 » : exécuté en quittant l’état, donc à la fin de la rentrée de tige.', 'État composite à deux régions : les deux s’exécutent en parallèle, on sort quand les deux sont terminées.']) + note('jury', 'la partie 2 n’a été traitée que par 60 % des candidats. Elle ne demande pourtant aucun calcul : juste de la rigueur de lecture.')},
  {'id': 'chrono', 'court': 'Chronogrammes', 'titre': 'Compléter les chronogrammes (Q2)',
   'chapo': 'Méthode : suivre le temps de gauche à droite, et ne changer d’état qu’à un événement des entrées.',
   'html': '<div id="anA4"></div>' + fbloc('Fermeture [0,2 ; 0,8] · Rentrée [0,8 ; 1,1] · Sortie [1,1 ; 1,4] · Ouverture [1,4 ; 2,0] · Évacuation [1,4 ; 1,7] · Avancement [2,0 ; 2,4]', 'Premier cycle (s)') + note('piege', 'la variable Coupes vaut 4 avant la demande (valeur de la bande précédente) puis 0 à 0,2 s. Elle passe à 1 à 1,1 s, pas à 0,8 s : l’incrément est en <b>exit</b>.')},
  {'id': 'cadence', 'court': 'Temps et cadence', 'titre': 'Mesurer t1 à t6 et conclure sur la cadence (Q3, Q4)',
   'chapo': 'Tout se lit sur tes chronogrammes : une durée = date de fin − date de début.',
   'html': '<div id="anA5"></div>' + fbloc(f't<sub>1</sub> = t<sub>2</sub> = 0,6 s   t<sub>3</sub> = t<sub>4</sub> = 0,3 s   {cadre("t<sub>5</sub> = t<sub>6</sub> = 2,2 s")}', 'Q3') + note('info', 'Id 1.5.1 impose une coupe toutes les 2,2 s. t<sub>5</sub> = 2,2 s : exigence satisfaite, mais sans aucune marge. C’est ce qui motive l’étude « cadence +5 % » de la partie 5.')},
 ],
 'objectifs': '<ul><li>Décrire le cycle d’un système à partir de sa description.</li><li>Lire un diagramme d’états SysML.</li><li>Construire des chronogrammes.</li><li>Conclure sur une exigence de cadence.</li></ul>',
 'competences': '<ul><li>Analyser le fonctionnement d’un système.</li><li>Comportement séquentiel (SysML stm).</li><li>Confronter une performance au cahier des charges.</li></ul>',
 'questions': '<p>Q1 à Q4. Partie 1 traitée par <b>99 %</b> des candidats, partie 2 par <b>60 %</b> seulement.</p>',
 'trace': '''<ul><li>Cycle : A ouverts, B fermeture (arbre à cames), C fermés tige sortie, D coupe (vérin), E fin de coupe, F ouverture.</li>
<li>Diagramme d’états : transition = événement [garde] / effet ; do = action continue ; exit = action en sortie d’état.</li>
<li>Région parallèle : on quitte l’état composite quand toutes les régions sont terminées.</li>
<li>Chronogramme : un état change uniquement sur un événement d’entrée.</li></ul>
<p><b>Valeurs du sujet :</b> t<sub>1</sub> = t<sub>2</sub> = 0,6 s ; t<sub>3</sub> = t<sub>4</sub> = 0,3 s ; t<sub>5</sub> = t<sub>6</sub> = 2,2 s ; Id 1.5.1 (2,2 s) satisfaite.</p>''',
 'anims': {'anA1': A_CYCLE, 'anA2': A_PHASES, 'anA3': A_ETATS, 'anA4': A_CHRONO, 'anA5': A_CADENCE},
}

MISSIONS = [
 {'id': 'A1', 'fig': (A_CYCLE, 2, 'Cisaille CNT4 pendant la coupe'), 'q': 'Q1', 'titre': 'Phases du cycle : qui bouge, quand ?', 'pts': 1,
  'enonce': 'Compléter le DR1 en identifiant les phases A à F. Pour t’y préparer, indique dans quelles phases l’arbre à cames est <b>immobile</b>.',
  'qcm': {'q': 'Arbre à cames immobile (plusieurs réponses) :', 'multi': True, 'cols': 6, 'c': [('A', True), ('B', False), ('C', True), ('D', True), ('E', True), ('F', False)]},
  'qcms': [{'q': 'La tige du vérin est rentrée en :', 'cols': 6, 'c': [('A', False), ('B', False), ('C', False), ('D', False), ('E', True), ('F', False)]}],
  'mini_titre': 'les six phases', 'mini': '<div id="mA1"></div>',
  'reso': etapes(['B et F : seules phases où le servomoteur tourne (fermeture, puis ouverture en sens inverse).', 'D : le vérin rentre sa tige, l’arbre à cames est immobile.', 'E : tige rentrée, porte-lames fermés ; C : mêmes porte-lames fermés mais tige encore sortie.', 'A : position initiale, α = 35°, tige sortie.']),
  'copie': 'Sur le DR1 : repérer d’abord les deux vues « porte-lames ouverts » (A et F en cours), puis distinguer C/E par la tige du vérin. Écrire la lettre dans chaque case, sans rature.'},
 {'id': 'A2', 'fig': (A_ETATS, 1, 'Diagramme d’états simplifié (Annexe D)'), 'q': 'Q2', 'titre': 'Chronogrammes : dates des changements d’état', 'pts': 2,
  'enonce': 'À t = 0, porte-lames ouverts, tige sortie, Nb coupe = 4. Complète les chronogrammes du DR2. Donne les dates de <b>fin</b> des états suivants (premier passage).',
  'donnees': ['Demande à 0,2 s', 'Cap : 0,2 → 0,8 s', 'capteur r à 1,1 s', 'capteur s à 1,4 s', 'pièce évacuée 1,7 s', 'Cap_0 atteint 2,0 s', 'bande en position 2,4 s'],
  'champs': [('fin Fermeture', 0.8, 's', .001), ('fin Rentrée de tige', 1.1, 's', .001), ('fin Évacuation', 1.7, 's', .001), ('fin Avancement', 2.4, 's', .001)],
  'mini_titre': 'construire un chronogramme', 'mini': '<div id="mA2"></div>',
  'reso': etapes(['Fermeture active dès la Demande (0,2 s, capteur haut vrai) jusqu’à Cap = Cap_1 (0,8 s).', 'Rentrée : 0,8 → 1,1 s (capteur vérin r). Sortie : 1,1 → 1,4 s (capteur vérin s).', 'État composite : ouverture 1,4 → 2,0 s (Cap_0) et évacuation 1,4 → 1,7 s, en parallèle.', 'Sortie du composite à 2,0 s (les deux régions finies). Coupes = 1 < 4 : avancement 2,0 → 2,4 s, puis nouvelle fermeture.']),
  'copie': 'Sur le DR2 : tracer les créneaux à la règle, aligner chaque front sur l’événement d’entrée qui le provoque (trait vertical en pointillés). Indiquer 0/1 sur chaque axe.'},
 {'id': 'A3', 'fig': (A_ETATS, 4, 'État composite à deux régions parallèles'), 'q': 'Q2', 'titre': 'La variable Coupes et les régions parallèles', 'pts': 1,
  'enonce': 'Donne la valeur de la variable Coupes aux instants demandés, et la durée pendant laquelle ouverture et évacuation sont actives simultanément.',
  'champs': [('Coupes à t = 0,1 s', 4, '', .001), ('Coupes à t = 1,0 s', 0, '', .001), ('Coupes à t = 2,0 s', 1, '', .001), ('Coupes à t = 3,5 s', 2, '', .001), ('durée commune ouverture + évacuation', 0.3, 's', .001)],
  'mini_titre': 'exit et régions parallèles', 'mini': '<div id="mA3"></div>',
  'reso': etapes(['Avant la Demande, Coupes garde la valeur de la bande précédente : 4.', 'À 0,2 s, effet de la transition initiale : Coupes := 0.', 'L’incrément est une action exit de « Rentrée » : Coupes = 1 à 1,1 s, puis 2 à 3,3 s.', 'Ouverture et évacuation démarrent ensemble à 1,4 s ; l’évacuation finit à 1,7 s : 0,3 s en commun.']),
  'copie': 'Chronogramme de Coupes en escalier : 4 → 0 (0,2 s) → 1 (1,1 s) → 2 (3,3 s). Préciser « incrément en sortie de l’état Rentrée (exit) ».'},
 {'id': 'A4', 'fig': (A_CHRONO, 0, 'Entrées du DR2'), 'q': 'Q3', 'titre': 'Temps t1 à t6', 'pts': 1.5,
  'enonce': 'Compléter le tableau du DR2 : t<sub>1</sub> fermeture, t<sub>2</sub> ouverture, t<sub>3</sub> rentrée de tige, t<sub>4</sub> sortie de tige, t<sub>5</sub> entre le début de la 1re et de la 2e coupe, t<sub>6</sub> entre deux activations de « Fermeture ».',
  'champs': [('t_1', 0.6, 's', .001), ('t_2', 0.6, 's', .001), ('t_3', 0.3, 's', .001), ('t_4', 0.3, 's', .001), ('t_5', 2.2, 's', .001), ('t_6', 2.2, 's', .001)],
  'mini_titre': 'lire une durée', 'mini': '<div id="mA4"></div>',
  'reso': etapes(['t<sub>1</sub> = 0,8 − 0,2 = 0,6 s ; t<sub>2</sub> = 2,0 − 1,4 = 0,6 s.', 't<sub>3</sub> = 1,1 − 0,8 = 0,3 s ; t<sub>4</sub> = 1,4 − 1,1 = 0,3 s.', 't<sub>5</sub> = 3,0 − 0,8 = 2,2 s ; t<sub>6</sub> = 2,4 − 0,2 = 2,2 s.']),
  'copie': 't<sub>1</sub> = 0,6 s ; t<sub>2</sub> = 0,6 s ; t<sub>3</sub> = 0,3 s ; t<sub>4</sub> = 0,3 s ; <span class="encadre">t<sub>5</sub> = t<sub>6</sub> = 2,2 s</span>'},
 {'id': 'A5', 'fig': (A_CYCLE, 0, 'Une coupe = un cycle de la cisaille'), 'q': 'Q4', 'titre': 'Conclure sur l’exigence Id 1.5.1', 'pts': .5,
  'enonce': 'Exigence Id 1.5.1 : « 1 coupe toutes les 2,2 secondes ». Conclure sur l’aptitude de la partie commande.',
  'qcm': {'q': 'Conclusion rédigée attendue :', 'c': [('t<sub>5</sub> = 2,2 s : exigence satisfaite (sans marge)', True), ('t<sub>1</sub> + t<sub>3</sub> = 0,9 s &lt; 2,2 s : exigence satisfaite', False), ('t<sub>6</sub> = 2,2 s &gt; 2,2 s : exigence non satisfaite', False), ('On ne peut pas conclure sans la vitesse du moteur', False)]},
  'reso': etapes(['La cadence se mesure entre deux coupes successives : t<sub>5</sub>.', 't<sub>5</sub> = 2,2 s = valeur exigée : Id 1.5.1 satisfaite, sans marge.']),
  'copie': 'Le temps entre deux coupes vaut t<sub>5</sub> = 2,2 s, égal à la valeur exigée : <span class="encadre">Id 1.5.1 satisfaite</span> (aucune marge).'},
]

TP = {'titre': 'TP — Parties 1 et 2, question par question', 'sous': 'Phases du cycle, chronogrammes et cadence : les quatre questions du sujet, avec les vraies données du DR2.',
      'intro': note('info', 'ces questions ne demandent aucun calcul de mécanique : ce sont des points à prendre en 25 minutes au maximum.'),
      'missions': MISSIONS, 'anims': {'mA1': A_PHASES, 'mA2': A_CHRONO, 'mA3': A_ETATS, 'mA4': A_CADENCE}}

JEU_JS = r'''
K.jeu.tri('jeu',{cle:'jeu-a',titre:'Le cycle de la cisaille',sous:'Tri rapide',regle:'Range chaque indice dans la bonne phase, le plus vite possible. +10 s par erreur.',manches:[
 {titre:'Que fait chaque actionneur ?',bacs:['Phases B et F','Phase D','Phases A, C, E'],items:[
  {t:'le servomoteur tourne',b:0},{t:'l’arbre à cames tourne',b:0},{t:'la tige du vérin rentre',b:1},{t:'la lame descend en biais',b:1},{t:'tout est à l’arrêt',b:2},{t:'arbre à cames immobile, vérin immobile',b:2}]},
 {titre:'Diagramme d’états : quel élément ?',bacs:['Événement','Garde','Effet ou action'],items:[
  {t:'Demande',b:0},{t:'[Capteur haut]',b:1},{t:'Coupes := 0',b:2},{t:'when (Cap = Cap_1)',b:0},{t:'[Coupes < Nb coupe]',b:1},{t:'do / V−',b:2},{t:'Capteur vérin r',b:0},{t:'exit / Coupes := Coupes + 1',b:2}]},
 {titre:'Durées lues sur le DR2',bacs:['0,3 s','0,6 s','2,2 s'],items:[
  {t:'t1 fermeture',b:1},{t:'t2 ouverture',b:1},{t:'t3 rentrée de tige',b:0},{t:'t4 sortie de tige',b:0},{t:'t5 entre deux coupes',b:2},{t:'t6 entre deux fermetures',b:2},{t:'évacuation de la pièce',b:0}]}]});
K.jeu.duel('jeu2',{cle:'jeu-a2',titre:'Chronogrammes en duel',sous:'Duel express',temps:9,n:12,regle:'Lis le diagramme d’états dans ta tête et réponds vite.',Q:[
 {q:'Coupes juste avant la Demande :',c:['4','0','1','indéterminée'],r:0,ex:'Valeur héritée de la bande précédente.'},
 {q:'Coupes passe à 1 à :',c:['1,1 s','0,8 s','0,2 s','1,4 s'],r:0,ex:'Action exit de « Rentrée ».'},
 {q:'L’état composite se termine quand :',c:['les deux régions sont finies','la première région finit','Cap = Cap_0 seulement','la pièce est évacuée seulement'],r:0},
 {q:'Durée de l’évacuation :',c:['0,3 s','0,6 s','0,4 s','0,2 s'],r:0},
 {q:'L’avancement de la bande commence à :',c:['2,0 s','1,7 s','1,4 s','2,4 s'],r:0},
 {q:'« do / M+ » signifie :',c:['M+ actif pendant tout l’état','M+ à l’entrée seulement','M+ à la sortie','M+ si garde vraie'],r:0},
 {q:'Nombre de coupes par bande :',c:['4','5','8','2'],r:0,ex:'5 pièces → 4 coupes.'},
 {q:'Id 1.5.1 impose :',c:['1 coupe toutes les 2,2 s','42 mm d’ouverture','10 000 N de coupe','6 bar'],r:0},
 {q:'En phase D, l’arbre à cames est :',c:['immobile','en rotation lente','en rotation rapide','débrayé'],r:0},
 {q:'C et E se distinguent par :',c:['la tige du vérin','les porte-lames','l’arbre à cames','la bande'],r:0},
 {q:'t5 mesure :',c:['le temps entre deux débuts de coupe','la durée d’une coupe','la fermeture','l’ouverture'],r:0},
 {q:'Partie 2 traitée par :',c:['60 % des candidats','99 %','40 %','85 %'],r:0}]});
'''
JEU = {'titre': 'Le cycle de la cisaille', 'sous': 'Tri des phases, du diagramme d’états et des durées, puis duel sur les chronogrammes.', 'chips': ['3 manches de tri', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : chronogrammes en duel</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Parties 1 et 2', 'sous': '12 questions, note sur 20.', 'texte': 'Phases, diagramme d’états, chronogrammes et cadence.', 'duree': 900, 'chips': ['15 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'Q1',q:'Phase où les porte-lames sont fermés et la tige du vérin encore sortie :',c:['C','E','A','F'],r:0},
 {tag:'Q1',q:'Pendant la coupe (D), le mouvement vient :',c:['du vérin','du servomoteur','des ressorts','de la bande'],r:0},
 {tag:'Q1',q:'Le mouvement d’ouverture commence par la phase :',c:['de déplacement lent','de déplacement rapide','de coupe','d’avancement'],r:0,ex:'Inversion du sens : on parcourt d’abord la spirale.'},
 {tag:'Q2',q:'La transition initiale a pour effet :',c:['Coupes := 0','Coupes := 4','M+','V−'],r:0},
 {tag:'Q2',type:'num',q:'Date (s) de fin de la première fermeture ?',r:0.8,rs:'0,8',u:'s',tol:.001},
 {tag:'Q2',type:'num',q:'Valeur de Coupes à t = 2,2 s ?',r:1,rs:'1',u:'',tol:.001},
 {tag:'Q2',q:'Une action « exit » s’exécute :',c:['en quittant l’état','en entrant dans l’état','pendant tout l’état','sur une garde'],r:0},
 {tag:'Q3',type:'num',q:'t3, rentrée de la tige (s) ?',r:0.3,rs:'0,3',u:'s',tol:.001},
 {tag:'Q3',type:'num',q:'t5 (s) ?',r:2.2,rs:'2,2',u:'s',tol:.001},
 {tag:'Q3',q:'t6 se mesure entre :',c:['0,2 s et 2,4 s','0,8 s et 3,0 s','0,2 s et 0,8 s','1,4 s et 2,0 s'],r:0},
 {tag:'Q4',q:'Conclusion sur Id 1.5.1 :',c:['satisfaite, sans marge','satisfaite, marge de 0,5 s','non satisfaite','non vérifiable'],r:0},
 {tag:'Q4',q:'Si on réduit fermeture et ouverture de 0,05 s chacune, le temps entre coupes devient :',c:['2,1 s','2,15 s','2,2 s','2,0 s'],r:0,ex:'Prépare la question 42.'}]'''}

S = {'court': 'Parties 1 et 2', 'titre': 'Parties 1 et 2 — Cycle, diagramme d’états et cadence', 'couleurs': ('#0284c7', '#075985', '#e0f2fe'),
 'sous': 'Identifier les phases du cycle, lire le diagramme d’états, construire les chronogrammes et conclure sur la cadence de coupe : questions 1 à 4.',
 'chips': ['<b>4</b> questions', 'Parties traitées par <b>99 %</b> et <b>60 %</b>', '5 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
