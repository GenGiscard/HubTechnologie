# Méthode 2 — Progresser selon les conseils du jury 2025
from gen import fr, vec, cadre, note, fbloc, etapes, svg

J_STATS = r'''{W:960,H:540,phases:[
 {t:"Part des candidats ayant traité chaque partie, session 2025.",d:4},
 {t:"Parties 1, 4 et 5 : plus de 85 %. Les débuts de partie sont pris par presque tous.",d:4.5},
 {t:"Partie 6 (statique, RDM) : 40 %. Synthèse : 10 %. C’est là que se fait l’écart.",d:5},
 {t:"Priorité de travail : la partie 6 et la synthèse, puis la rigueur sur 3 et 5.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const B=[['1',99,'#0284c7'],['2',60,'#0369a1'],['3',70,'#7c3aed'],['4',85,'#ea580c'],['5',85,'#2563eb'],['6',40,'#db2777'],['7',10,'#16a34a']];
  const x0=110, base=450, sc=3.4; D.fl(c,x0-20,base,900,base,'#334155',2,10);
  for(let v=0;v<=100;v+=25){ const y=base-v*sc; c.strokeStyle='#e2e8f0'; c.beginPath(); c.moveTo(x0-10,y); c.lineTo(880,y); c.stroke(); D.t(c,v+' %',x0-38,y,{s:13,c:'#64748b'}); }
  B.forEach(([n,v,col],i)=>{ const x=x0+10+i*110, k=K.ease(ph===0?p*1.4-i*.08:1); const h=v*sc*k; let al=1; if(ph===1&&!(n==='1'||n==='4'||n==='5')) al=.3; if(ph===2&&!(n==='6'||n==='7')) al=.3;
   c.globalAlpha=al; c.fillStyle=col; D.boite(c,x,base-h,80,h,10); c.fill(); D.t(c,Math.round(v*k)+' %',x+40,base-h-16,{s:16,c:col,w:900}); D.t(c,'Partie '+n,x+40,base+22,{s:14,c:'#0f172a',w:800}); c.globalAlpha=1; });
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,230,30,500,60,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'Priorité : partie 6 et synthèse',480,60,{s:22,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

J_NOTES = r'''{W:960,H:540,phases:[
 {t:"26 copies corrigées. Moyenne 8,12 / 20, écart type 4,06, maximum 17,7.",d:5},
 {t:"Dernier admissible : 5,1 de moyenne à l’écrit. Une note ≤ 5 est éliminatoire.",d:5},
 {t:"Oral : leçon (coef. 5) moyenne 7,34 ; entretien (coef. 3) moyenne 10,66. L’écrit compte coef. 4.",d:5.5},
 {t:"Dernier admis : 10,87 de moyenne générale. 7 admis pour 14 postes.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const x0=100,x1=880,y=230; const X=v=>x0+(x1-x0)*v/20;
  c.fillStyle='rgba(220,38,38,.12)'; c.fillRect(X(0),y-90,X(5)-X(0),180); D.t(c,'éliminatoire',(X(0)+X(5))/2,y-104,{s:13,c:'#dc2626',w:800});
  D.fl(c,x0,y,x1+20,y,'#334155',2.4,11); for(let v=0;v<=20;v+=2){ c.strokeStyle='#334155'; c.beginPath(); c.moveTo(X(v),y-6); c.lineTo(X(v),y+6); c.stroke(); D.t(c,String(v),X(v),y+22,{s:13,c:'#475569'}); }
  const pt=(v,lab,col,dy)=>{ c.fillStyle=col; c.beginPath(); c.arc(X(v),y,8,0,7); c.fill(); D.pastille(c,lab,X(v),y+dy,col,{s:13}); };
  if(ph>=0){ const k=K.ease(ph===0?p:1); c.fillStyle='rgba(37,99,235,.18)'; c.fillRect(X(8.12-4.06),y-50,(X(8.12+4.06)-X(8.12-4.06))*k,26); pt(8.12,'moyenne 8,12','#2563eb',-70); pt(17.7,'max 17,7','#16a34a',-70); }
  if(ph>=1) pt(5.1,'dernier admissible 5,1','#dc2626',60);
  if(ph>=2){ D.carte(c,90,330,380,150,'#7c3aed',{f:'#f5f3ff',actif:ph===2}); D.t(c,'Coefficients',280,356,{s:15,c:'#5b21b6',w:900}); D.t(c,'écrit 4  ·  leçon 5  ·  entretien 3',280,392,{s:16,c:'#4c1d95',w:800}); D.t(c,'moyennes : leçon 7,34 ; entretien 10,66',280,430,{s:14,c:'#4c1d95',w:700}); D.t(c,'l’oral pèse le double de l’écrit',280,460,{s:14,c:'#4c1d95',w:700}); }
  if(ph>=3){ D.carte(c,500,330,380,150,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'Admission',690,356,{s:15,c:'#166534',w:900}); D.t(c,'dernier admis : 10,87',690,392,{s:18,c:'#14532d',w:800}); D.t(c,'premier admis : 13,53',690,426,{s:16,c:'#14532d',w:700}); D.t(c,'7 admis, 14 postes',690,458,{s:16,c:'#14532d',w:700}); }
 }}'''

J_NIVEAUX = r'''{W:960,H:540,phases:[
 {t:"Niveau des copies selon le jury : 7 % correct à satisfaisant.",d:4},
 {t:"34 % moyen à fragile.",d:3.5},
 {t:"59 % insuffisant : notions de base, recul sur les calculs et les hypothèses, rédaction.",d:5},
 {t:"Atteindre « correct » suffit à être dans le premier décile.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const cx=300,cy=280,R=170; const S=[[7,'#16a34a','correct à satisfaisant'],[34,'#f59e0b','moyen à fragile'],[59,'#dc2626','insuffisant']]; let a0=-Math.PI/2;
  S.forEach(([v,col,n],i)=>{ if(ph<i) return; const k=ph===i?K.ease(p):1; const a1=a0+2*Math.PI*v/100*k; c.fillStyle=col; c.beginPath(); c.moveTo(cx,cy); c.arc(cx,cy,R,a0,a1); c.closePath(); c.fill(); const am=(a0+a1)/2; if(k>.6) D.t(c,v+' %',cx+R*.68*Math.cos(am),cy+R*.68*Math.sin(am),{s:19,c:'#fff',w:900}); a0=a0+2*Math.PI*v/100; D.carte(c,560,110+i*90,360,64,col,{f:'#fff',actif:ph===i}); D.t(c,v+' % : '+n,740,142+i*90,{s:17,c:col,w:900}); });
  c.fillStyle='#fff'; c.beginPath(); c.arc(cx,cy,70,0,7); c.fill(); D.t(c,'26 copies',cx,cy,{s:16,c:'#334155',w:900});
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,560,400,360,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'objectif : le premier groupe',740,435,{s:18,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

J_PLAN = r'''{W:960,H:540,phases:[
 {t:"Semaines 1-2 : statique (2 et 3 forces, graphique) et RDM, la partie la moins traitée.",d:4.5},
 {t:"Semaines 3-4 : cinétique, puissances avec leurs signes, TEC.",d:4},
 {t:"Semaine 5 : fermetures géométriques, bases, liaisons et hyperstatisme.",d:4},
 {t:"Semaine 6 : technologie (ajustements, MIP/MAP) et SysML (états, chronogrammes).",d:4.5},
 {t:"Semaines 7-8 : sujets complets en 5 h, épreuves blanches 2025 et 2026, rapports.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const B=[['S1-2','Statique, RDM','#db2777'],['S3-4','Cinétique, TEC','#2563eb'],['S5','Cinématique, liaisons','#7c3aed'],['S6','Techno, SysML','#ea580c'],['S7-8','Sujets en 5 h','#16a34a']];
  B.forEach(([s,n,col],i)=>{ const x=60+i*176, y=200; const on=ph===i, vu=ph>=i; c.globalAlpha=vu?1:.25; D.carte(c,x,y,160,150,col,{f:on?'#fff':'#f8fafc',actif:on}); D.t(c,s,x+80,y+40,{s:22,c:col,w:900}); D.t(c,n,x+80,y+92,{s:14,c:'#334155',w:800}); c.globalAlpha=1; if(i<4) D.fl(c,x+164,y+75,x+174,y+75,'#94a3b8',2,8); });
  const k=Math.min(1,(ph+(ph<4?p:1))/5); c.fillStyle='#e2e8f0'; D.boite(c,60,400,860,14,7); c.fill(); c.fillStyle='#16a34a'; D.boite(c,60,400,860*k,14,7); c.fill(); D.t(c,'8 semaines',490,440,{s:14,c:'#166534',w:800});
 }}'''

COURS = {
 'sections': [
  {'id': 'chiffres', 'court': 'Les chiffres 2025', 'titre': 'Ce que disent les chiffres de la session 2025',
   'chapo': 'Savoir où les autres s’arrêtent, c’est savoir où gagner des points.',
   'html': '<div id="anJ1"></div><div id="anJ2"></div>' + '<table class="t"><tr><th>3ᵉ concours 2025</th><th>Inscrits</th><th>Postes</th><th>Admissibles</th><th>Admis</th><th>Écrit</th></tr><tr class="hl"><td>CAPET SII ingénierie mécanique</td><td>63</td><td>14</td><td>19</td><td>7</td><td>moyenne 8,12 ; de 5,1 (dernier admissible) à 17,7</td></tr></table>' + note('info', 'chiffres tels que publiés dans le rapport. Le tableau annonce 14 présents à l’écrit, mais 26 copies corrigées : retiens surtout les ordres de grandeur. Seuls 7 postes sur 14 ont été pourvus.')},
  {'id': 'constats', 'court': 'Les constats du jury', 'titre': 'Les constats du jury sur les copies',
   'chapo': 'Une partie, un reproche : autant de leviers.',
   'html': '<div id="anJ3"></div>' + '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Partie 3', 'Manque de rigueur dans les projections et la trigonométrie ; « scalaire = vecteur ».'),
     ('Partie 4', 'Désignation des liaisons normalisées, calcul et interprétation de l’hyperstatisme.'),
     ('Partie 5', 'Bilans incomplets, torseurs incohérents, TEC méconnu, unités et signes des puissances.'),
     ('Partie 6', '« Grosses lacunes » en RDM, sur les hypothèses et la statique graphique.'),
     ('Forme', 'Présentation, orthographe, résultats encadrés, homogénéité, gestion du temps.')]) + '</div>'},
  {'id': 'strategie', 'court': 'Stratégie de points', 'titre': 'La stratégie de points qui en découle',
   'chapo': 'Ni tout dans l’ordre, ni seulement les débuts de partie.',
   'html': etapes(['<b>Récolter</b> la partie 1 (99 % la traitent) et les premières questions de chaque partie.', '<b>Sécuriser</b> la partie 2 : sans calcul, mais traitée par 60 % seulement.', '<b>Creuser l’écart</b> sur la partie 6 (40 %) : Q44, Q47, Q48, Q52, Q56, Q57 sont courtes.', '<b>Finir par la synthèse</b> : 10 % l’ont traitée, alors qu’elle reprend tes conclusions.', '<b>Soigner</b> projections, signes et unités en 3 et 5 : c’est là que le jury retire des points.']) + note('astuce', 'au brouillon, tiens un tableau « exigence | valeur | conclusion » dès la partie 2. La synthèse sera prête.')},
  {'id': 'plan', 'court': 'Plan de progression', 'titre': 'Un plan de progression en huit semaines',
   'chapo': 'Calé sur les faiblesses relevées par le jury, avec ce parcours et celui de 2026.',
   'html': '<div id="anJ4"></div>' + '<table class="t"><tr><th>Semaines</th><th>Contenu</th><th>Dans le hub</th></tr><tr><td>1-2</td><td>Statique 2 et 3 forces, graphique, RDM</td><td>Parties 6 et 7, séquences CAPET RDM et statique</td></tr><tr><td>3-4</td><td>Cinétique, puissances, TEC</td><td>Partie 5, partie B du parcours 2026</td></tr><tr><td>5</td><td>Fermetures géométriques, liaisons, hyperstatisme</td><td>Parties 3 et 4</td></tr><tr><td>6</td><td>Technologie, SysML</td><td>Parties 1, 2 et 4</td></tr><tr class="hl"><td>7-8</td><td>Sujets complets chronométrés</td><td>Épreuves blanches 2025 et 2026</td></tr></table>'},
  {'id': 'oral', 'court': 'Et après l’écrit', 'titre': 'Préparer dès maintenant la leçon et l’entretien',
   'chapo': 'Coefficient 5 pour la leçon, 3 pour l’entretien, 4 pour l’écrit : l’oral décide.',
   'html': '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Leçon : déroulé', 'TP 5 h : appropriation 40 min, activités 3 h, réinvestissement 30 min, préparation 50 min ; puis 30 min d’exposé et 30 min d’entretien.'),
     ('Programmes', 'Technologie au collège, STI2D, SI, STS : connaître programmes, socle, CRCN et évaluation par compétences.'),
     ('Transposition', 'Réinvestir explicitement les activités du TP, sur le système étudié, au niveau imposé.'),
     ('Synthèse d’abord', 'Commencer par le document de synthèse de la séance : ce que les élèves retiennent.'),
     ('Esprit critique', 'Analyser les écarts entre simulation, mesures et cahier des charges.'),
     ('Entretien', '35 min, coef. 3 : 5 min de présentation du parcours, puis deux mises en situation (enseignement et vie scolaire).')]) + '</div>' + note('astuce', 'ta pratique de classe est un atout : « certains candidats, déjà contractuels, mettent à profit leurs expériences pour proposer des séances pertinentes ».')},
 ],
 'objectifs': '<ul><li>Connaître les résultats et les constats du jury 2025.</li><li>Construire une stratégie de points.</li><li>Planifier sa progression jusqu’au concours.</li></ul>',
 'competences': '<ul><li>Analyser une épreuve et ses attendus.</li><li>S’autoévaluer et planifier.</li></ul>',
 'questions': '<p>Toute l’épreuve, et la préparation des oraux.</p>',
 'trace': '''<ul><li>Parties traitées en 2025 : 1 : 99 % ; 2 : 60 % ; 3 : 70 % ; 4 : 85 % ; 5 : 85 % ; 6 : 40 % ; 7 : 10 %.</li>
<li>Écrit : moyenne 8,12 ; maximum 17,7 ; dernier admissible 5,1. Niveaux : 7 % correct, 34 % fragile, 59 % insuffisant.</li>
<li>Stratégie : récolter les débuts de partie, sécuriser la partie 2, creuser l’écart sur la 6, finir par la synthèse.</li>
<li>Oral : leçon coef. 5 (moyenne 7,34), entretien coef. 3 (moyenne 10,66).</li></ul>''',
 'anims': {'anJ1': J_STATS, 'anJ2': J_NOTES, 'anJ3': J_NIVEAUX, 'anJ4': J_PLAN},
}

MISSIONS = [
 {'id': 'J1', 'q': 'Diag.', 'titre': 'Quelle partie a été la moins traitée (hors synthèse) ?', 'enonce': 'Le rapport donne la part de candidats ayant traité chaque partie.',
  'qcm': {'c': [('Partie 6 : 40 %', True), ('Partie 2 : 60 %', False), ('Partie 3 : 70 %', False), ('Partie 5 : 85 %', False)]},
  'reso': '<p>La partie 6 (statique, vérin, RDM), avec 40 %. La synthèse (partie 7) n’a été traitée que par 10 %.</p>'},
 {'id': 'J2', 'q': 'Diag.', 'titre': 'Moyenne de l’écrit 2025', 'enonce': 'Donne la moyenne des 26 copies de l’épreuve disciplinaire.',
  'champs': [('moyenne', 8.12, '/ 20', .005)], 'reso': '<p>8,12 / 20, écart type 4,06, maximum 17,7.</p>'},
 {'id': 'J3', 'q': 'Stratégie', 'titre': 'La partie 5 s’éternise', 'enonce': 'Tu es à 3 h 30 de composition, encore dans la partie 5 (Q36). Que fais-tu ?',
  'qcm': {'c': [('Je passe à la partie 6 (Q44, Q47, Q48 courtes), je garde 15 min pour la synthèse, je reviendrai', True), ('Je finis la partie 5 coûte que coûte', False), ('Je relis tout depuis le début', False), ('Je saute directement à Q58 sans rien d’autre', False)]},
  'reso': '<p>Les parties sont indépendantes. La partie 6 contient des questions courtes peu traitées par les autres : chaque point y vaut cher.</p>'},
 {'id': 'J4', 'q': 'Forme', 'titre': 'Les défauts cités par le jury', 'enonce': 'Lesquels le rapport 2025 cite-t-il explicitement ? (plusieurs réponses)',
  'qcm': {'multi': True, 'c': [('« scalaire = vecteur »', True), ('« énergie cinétique = vecteur »', True), ('Signes des puissances motrices / résistantes', True), ('Écriture trop petite', False), ('Trop de schémas', False)]},
  'reso': '<p>Les trois premiers sont dans les commentaires des parties 3 et 5.</p>'},
 {'id': 'J5', 'q': 'Oral', 'titre': 'Coefficients des épreuves', 'enonce': 'Donne le coefficient de la leçon, puis celui de l’entretien.',
  'champs': [('coefficient de la leçon', 5, '', .001), ('coefficient de l’entretien', 3, '', .001)],
  'reso': '<p>Leçon : coefficient 5 ; entretien : coefficient 3 ; écrit : coefficient 4. L’admission pèse le double de l’admissibilité.</p>'},
 {'id': 'J6', 'q': 'Oral', 'titre': 'Leçon : par quoi commencer la préparation ?', 'enonce': 'Le jury donne un conseil précis pour la préparation de la séance.',
  'qcm': {'c': [('Construire d’abord le document de synthèse de la séance', True), ('Rédiger toute la séquence', False), ('Raconter en détail les 3 h de TP', False), ('Choisir un autre système, plus simple', False)]},
  'reso': '<p>« Le jury conseille aux candidats de commencer par la construction du document de synthèse de la séance demandée. » Il déplore aussi les séances sur des systèmes non étudiés en TP.</p>'},
]

TP = {'titre': 'TP — Diagnostic et stratégie', 'sous': 'Six situations tirées du rapport 2025 : chiffres, stratégie de composition, forme et oral.',
      'intro': note('info', 'ces questions n’ont rien de mécanique : elles t’obligent à lire le rapport comme un correcteur. Fais-les avant ton premier sujet blanc.'),
      'missions': MISSIONS}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-jury';
 const C=[['Q1 : phases du cycle',8,1,'1'],['Q2 à Q4 : chronogrammes, cadence',20,2.5,'2'],['Q5 à Q8 : fermetures',25,2.5,'3'],['Q9-Q10 : courses',8,1.5,'3'],['Q11-Q12 : graphe, h',20,2.5,'4'],['Q13 à Q18 : technologie',20,3,'4'],['Q19 à Q21 : lame',20,2.5,'4'],['Q22 à Q25 : ressorts',18,2.5,'5'],['Q26 à Q35 : énergies, inerties',35,4.5,'5'],['Q36 à Q41 : TEC, couple',30,4,'5'],['Q42-Q43 : cadence',15,2,'5'],['Q44 à Q48 : statique, vérin',30,4.5,'6'],['Q49 à Q51 : graphique',20,2,'6'],['Q52 à Q57 : poutre',30,4,'6'],['Q58 : synthèse',15,1.5,'7']];
 const COL={'1':'#0284c7','2':'#0369a1','3':'#7c3aed','4':'#ea580c','5':'#2563eb','6':'#db2777','7':'#16a34a'};
 function optimum(budget){ const dp=new Array(budget+1).fill(0); C.forEach(([,w,v])=>{ for(let b=budget;b>=w;b--) dp[b]=Math.max(dp[b],dp[b-w]+v); }); return dp[budget]; }
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de stratégie</span><h2>Stratège 5 heures</h2><p>Il te reste un budget de temps. Choisis les blocs de questions à traiter : chacun a une durée et une valeur estimée. Fais le meilleur total, puis compare avec la répartition optimale.</p><p><b>Record : ${best} %</b> de l’optimum</p><div class="suite" style="justify-content:center"><button class="btn p" data-b="270">4 h 30</button><button class="btn s" data-b="180">3 h</button><button class="btn s" data-b="120">2 h</button></div></div>`; el.querySelectorAll('[data-b]').forEach(b=>b.onclick=()=>jouer(+b.dataset.b)); }
 function jouer(budget){ const pris=new Set(); const opt=optimum(budget);
  el.innerHTML=`<div class="hud"><div class="k"><small>Budget</small><span id="tt"></span></div><div class="k"><small>Valeur</small><span id="pv"></span></div><div class="k" style="flex:1;min-width:200px"><div style="flex:1;height:10px;border-radius:10px;background:#e2e8f0;overflow:hidden"><i id="bt" style="display:block;height:100%;width:0;background:var(--c)"></i></div></div><button class="btn p" id="ok" disabled>Valider mon plan</button></div>
  <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px">${C.map((x,i)=>`<button class="carte bk" data-i="${i}" style="text-align:left;cursor:pointer;border-left:5px solid ${COL[x[3]]}"><h4 style="color:${COL[x[3]]}">Partie ${x[3]}</h4><p style="font-weight:700;color:var(--ink)">${x[0]}</p><p>${x[1]} min · ${String(x[2]).replace('.',',')} pt</p></button>`).join('')}</div>`;
  const maj=()=>{ let t=0,v=0; pris.forEach(i=>{ t+=C[i][1]; v+=C[i][2]; }); el.querySelector('#tt').textContent=t+' / '+budget+' min'; el.querySelector('#pv').textContent=v.toFixed(1).replace('.',',')+' pts'; const b=el.querySelector('#bt'); b.style.width=Math.min(100,100*t/budget)+'%'; b.style.background=t>budget?'#dc2626':'var(--c)'; el.querySelector('#ok').disabled=t>budget||t===0; return {t,v}; };
  el.querySelectorAll('.bk').forEach(b=>b.onclick=()=>{ const i=+b.dataset.i; if(pris.has(i)){ pris.delete(i); b.style.background='#fff'; } else { pris.add(i); b.style.background='color-mix(in srgb,'+COL[C[i][3]]+' 12%,#fff)'; } maj(); });
  maj();
  el.querySelector('#ok').onclick=()=>{ const {t,v}=maj(); const pc=Math.round(100*v/opt); const best=Math.max(pc,K.get(cle,0)); K.set(cle,best);
   el.innerHTML=`<div class="ecran"><span class="pill">Plan validé</span><div class="big" style="margin:12px 0">${pc} %</div><p>Ton plan : ${v.toFixed(1).replace('.',',')} pts en ${t} min. L’optimum pour ${budget} min : ${opt.toFixed(1).replace('.',',')} pts. Record : ${best} %.</p><p>Les blocs courts et denses (Q1, Q9-Q10, Q13 à Q18, Q44 à Q48) rapportent beaucoup par minute : ce sont les premiers à prendre.</p><button class="btn p" id="go">Nouveau budget</button></div>`; el.querySelector('#go').onclick=accueil; };
 }
 accueil();
})();
'''
JEU = {'titre': 'Stratège 5 heures', 'sous': 'Choisis les questions à traiter dans un temps donné et approche la répartition optimale.', 'chips': ['15 blocs de questions', '3 budgets', 'Comparaison à l’optimum'],
       'apres': note('info', 'les valeurs en points sont une estimation proportionnelle au nombre et à la difficulté des questions : le barème officiel n’est pas publié.'), 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Conseils du jury', 'sous': '10 questions sur le rapport 2025.', 'texte': 'Chiffres, constats et conseils.', 'duree': 600, 'chips': ['10 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Partie la plus traitée en 2025 :',c:['partie 1 (99 %)','partie 4','partie 6','partie 7'],r:0},
 {q:'Part des candidats ayant traité la synthèse :',c:['10 %','40 %','60 %','85 %'],r:0},
 {type:'num',q:'Moyenne de l’écrit 2025 (/20) ?',r:8.12,rs:'8,12',u:'/20',tol:.005},
 {type:'num',q:'Note maximale à l’écrit (/20) ?',r:17.7,rs:'17,7',u:'/20',tol:.005},
 {q:'Part des copies jugées de niveau insuffisant :',c:['59 %','34 %','7 %','90 %'],r:0},
 {q:'La partie 3 est critiquée pour :',c:['le manque de rigueur dans les projections','l’absence de schémas','les DR non rendus','le hors-sujet'],r:0},
 {q:'La partie 6 révèle des lacunes sur :',c:['la RDM et la statique graphique','le SysML','les ajustements','la cinématique'],r:0},
 {q:'Coefficient de la leçon :',c:['5','3','4','2'],r:0},
 {q:'Pour la leçon, le jury conseille de commencer par :',c:['le document de synthèse','le diaporama','la séquence complète','l’évaluation'],r:0},
 {q:'Durée de l’entretien :',c:['35 min','1 h','20 min','5 min'],r:0}]'''}

S = {'court': 'Conseils du jury', 'titre': 'Méthode — Progresser avec les conseils du jury', 'couleurs': ('#16a34a', '#166534', '#dcfce7'),
 'sous': 'Les chiffres de la session 2025, les constats sur les copies, une stratégie de points et un plan de progression en huit semaines, jusqu’à l’oral.',
 'chips': ['Rapport de jury 2025', 'Plan en 8 semaines', 'Jeu de stratégie'],
 'hero_anim': r'''(c,T)=>{ const D=K.D; D.fond(c,'#052e16','#14532d'); const B=[['1',99,'#7dd3fc'],['2',60,'#93c5fd'],['3',70,'#c4b5fd'],['4',85,'#fdba74'],['5',85,'#a5b4fc'],['6',40,'#f9a8d4'],['7',10,'#86efac']]; B.forEach(([n,v,col],i)=>{ const x=60+i*78, h=v*2.6*(0.92+0.08*Math.sin(T*1.5+i)); c.fillStyle=col; D.boite(c,x,330-h,52,h,9); c.fill(); D.t(c,n,x+26,352,{s:16,c:'#dcfce7',w:900}); D.t(c,v+' %',x+26,316-h,{s:13,c:col,w:900}); }); D.t(c,'parties traitées, 2025',320,36,{s:15,c:'#bbf7d0',w:800}); }''',
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
