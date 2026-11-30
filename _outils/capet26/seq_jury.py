# Méthode 2 — Progresser selon les conseils du jury 2026
from gen import fr, vec, cadre, note, fbloc, etapes, svg

J_STATS = r'''{W:960,H:540,phases:[
 {t:"Taux de réussite par partie, session 2026.",d:4},
 {t:"C (RDM) : 5,6 %. A (dynamique) : 14,9 %. Les fondamentaux manquent.",d:4.5},
 {t:"E (procédés, GPS) : 28,3 %, la meilleure. Certains ne traitent presque qu’elle.",d:4.5},
 {t:"Ta marge de progression est là où les autres échouent : C et A.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const B=[['A',14.9,'#2563eb','dynamique'],['B',27.3,'#4f46e5','cinétique, vérins'],['C',5.6,'#ea580c','RDM'],['D',24.4,'#0d9488','capteur, asservi'],['E',28.3,'#db2777','procédés, GPS']];
  const x0=120, base=440, sc=11; D.fl(c,x0-20,base,900,base,'#334155',2,10);
  for(let v=0;v<=30;v+=10){ const y=base-v*sc; c.strokeStyle='#e2e8f0'; c.beginPath(); c.moveTo(x0-10,y); c.lineTo(880,y); c.stroke(); D.t(c,v+' %',x0-36,y,{s:13,c:'#64748b'}); }
  B.forEach(([n,v,col,d],i)=>{ const x=x0+20+i*150, k=K.ease(ph===0?p*1.4-i*.1:1); const h=v*sc*k; let al=1; if(ph===1&&!(n==='C'||n==='A')) al=.3; if(ph===2&&n!=='E') al=.3;
   c.globalAlpha=al; c.fillStyle=col; D.boite(c,x,base-h,90,h,10); c.fill(); D.t(c,(v*k).toFixed(1).replace('.',',')+' %',x+45,base-h-18,{s:17,c:col,w:900}); D.t(c,'Partie '+n,x+45,base+22,{s:15,c:'#0f172a',w:800}); D.t(c,d,x+45,base+44,{s:12,c:'#64748b',w:700}); c.globalAlpha=1; });
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,250,40,460,64,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'Priorité de travail : C, puis A',480,72,{s:22,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

J_NOTES = r'''{W:960,H:540,phases:[
 {t:"Public : 22 présents, 9 admissibles. Notes d’écrit des admissibles de 5,01 à 8,92.",d:5},
 {t:"Privé (CAFEP) : 14 présents, 5 admissibles, de 7,13 à 13,45.",d:5},
 {t:"Une note ≤ 5 est éliminatoire. 10/20 à l’écrit te place en tête dans les deux concours.",d:5},
 {t:"L’oral pèse double (leçon 5 + entretien 3 = 8, contre 4 pour l’écrit) : l’écrit ouvre la porte, l’oral décide.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const x0=100,x1=880,y=250; const X=v=>x0+(x1-x0)*v/20;
  c.fillStyle='rgba(220,38,38,.12)'; c.fillRect(X(0),y-90,X(5)-X(0),180); D.t(c,'éliminatoire',(X(0)+X(5))/2,y-104,{s:13,c:'#dc2626',w:800});
  D.fl(c,x0,y,x1+20,y,'#334155',2.4,11); for(let v=0;v<=20;v+=2){ c.strokeStyle='#334155'; c.beginPath(); c.moveTo(X(v),y-6); c.lineTo(X(v),y+6); c.stroke(); D.t(c,String(v),X(v),y+22,{s:13,c:'#475569'}); }
  if(ph>=0){ const k=K.ease(ph===0?p:1); c.fillStyle='rgba(37,99,235,.25)'; c.fillRect(X(5.01),y-60,(X(8.92)-X(5.01))*k,40); c.strokeStyle='#2563eb'; c.lineWidth=2; c.strokeRect(X(5.01),y-60,(X(8.92)-X(5.01))*k,40); D.t(c,'public : 5,01 → 8,92',(X(5.01)+X(8.92))/2-10,y-76,{s:14,c:'#1d4ed8',w:800}); }
  if(ph>=1){ const k=K.ease(ph===1?p:1); c.fillStyle='rgba(219,39,119,.22)'; c.fillRect(X(7.13),y+20,(X(13.45)-X(7.13))*k,40); c.strokeStyle='#db2777'; c.lineWidth=2; c.strokeRect(X(7.13),y+20,(X(13.45)-X(7.13))*k,40); D.t(c,'privé : 7,13 → 13,45',X(12.6),y+76,{s:14,c:'#be185d',w:800}); }
  if(ph>=2){ c.strokeStyle='#16a34a'; c.lineWidth=3; c.setLineDash([6,5]); c.beginPath(); c.moveTo(X(10),y-120); c.lineTo(X(10),y+110); c.stroke(); c.setLineDash([]); D.pastille(c,'10/20',X(10),y-132,'#16a34a',{s:15}); }
  if(ph>=3){ const k=K.ease(p); D.carte(c,180,400,600,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'écrit coeff. 4  ·  leçon coeff. 5  ·  entretien coeff. 3',480,430,{s:18,c:'#166534',w:900}); D.t(c,'les épreuves d’admission pèsent le double de l’écrit',480,462,{s:15,c:'#166534',w:700}); }
 }}'''

J_PROFILS = r'''{W:960,H:540,phases:[
 {t:"Le jury distingue trois profils de candidats.",d:3.5},
 {t:"Trop peu ont un niveau correct à satisfaisant : maîtrise globale, quelques lacunes.",d:4.5},
 {t:"Beaucoup ont un niveau fragile.",d:3.5},
 {t:"D’autres sont insuffisants : bases absentes, aucun recul, rédaction et orthographe déficientes.",d:5},
 {t:"Objectif : passer dans la première colonne grâce aux fondamentaux et à la forme.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const P=[['correct à satisfaisant','#16a34a',1,['maîtrise du programme','démarches justifiées','recul sur les modèles']],['fragile','#d97706',2,['bases partielles','calculs sans vérification','rédaction inégale']],['insuffisant','#dc2626',3,['notions de base absentes','aucun recul','orthographe déficiente']]];
  P.forEach(([n,col,k,L],i)=>{ const x=60+i*300; const a=ph>=k||ph===0?1:.3; c.globalAlpha=ph===0?K.ease(p*2-i*.4):a; D.carte(c,x,90,260,340,col,{f:'#fff',actif:ph===k||(ph===4&&i===0)}); c.fillStyle=col; D.boite(c,x,90,260,64,14); c.fill(); D.t(c,n,x+130,122,{s:18,c:'#fff',w:900});
   L.forEach((s,j)=>D.t(c,'• '+s,x+20,200+j*48,{s:15,c:'#334155',a:'left',w:700})); c.globalAlpha=1; });
  if(ph===4){ const x=60+130+Math.sin(T*3)*4; D.fl(c,x+520,470,x+40,470,'#16a34a',4,16); D.t(c,'cap à gauche',480,500,{s:16,c:'#166534',w:900}); }
 }}'''

J_PLAN = r'''{W:960,H:540,phases:[
 {t:"Semaines 1-2 : RDM et statique, la base qui manque le plus (partie C).",d:4},
 {t:"Semaines 3-4 : dynamique et énergétique (parties A et B).",d:4},
 {t:"Semaine 5 : cinématique, capteurs, asservissement (partie D).",d:4},
 {t:"Semaine 6 : procédés et GPS, à rendre parfaits (partie E).",d:4},
 {t:"Semaines 7-8 : sujets complets chronométrés, puis lecture des rapports.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdf4');
  const S=[['S1-2','RDM, statique','C','#ea580c'],['S3-4','dynamique, TEC','A + B','#2563eb'],['S5','capteurs, asservi','D','#0d9488'],['S6','procédés, GPS','E','#db2777'],['S7-8','sujets blancs','tout','#16a34a']];
  const y=270; c.strokeStyle='#cbd5e1'; c.lineWidth=6; c.beginPath(); c.moveTo(90,y); c.lineTo(870,y); c.stroke();
  S.forEach(([w,t,pa,col],i)=>{ const x=110+i*185; const on=ph>=i; const a=on?K.ease(ph===i?p*1.6:1):.25; c.globalAlpha=a; c.fillStyle=col; c.beginPath(); c.arc(x,y,24,0,7); c.fill(); D.t(c,String(i+1),x,y,{s:16,c:'#fff',w:900});
   D.carte(c,x-80,y+(i%2?40:-170),160,120,col,{f:'#fff',actif:ph===i}); const yy=y+(i%2?40:-170); D.t(c,w,x,yy+26,{s:14,c:col,w:900}); D.t(c,t,x,yy+60,{s:14,c:'#334155',w:800}); D.pastille(c,'partie '+pa,x,yy+94,col,{s:12}); c.globalAlpha=1; });
  if(ph===4){ const x=110+4*185; D.halo(c,x,y,60,'rgba(22,163,74,.3)'); }
 }}'''

COURS = {
 'sections': [
  {'id': 'chiffres', 'court': 'Les chiffres 2026', 'titre': 'Ce que disent les chiffres de la session 2026',
   'chapo': 'Savoir où les autres échouent, c’est savoir où gagner des points.',
   'html': '<div id="anJ1"></div><div id="anJ2"></div>' + '<table class="t"><tr><th>3ᵉ concours</th><th>Postes</th><th>Présents</th><th>Admissibles</th><th>Admis</th><th>Écrit des admissibles</th></tr><tr><td>CAPET public</td><td>5</td><td>22</td><td>9</td><td>5</td><td>5,01 à 8,92 (moy. 5,70)</td></tr><tr class="hl"><td>CAFEP privé</td><td>2</td><td>14</td><td>5</td><td>2</td><td>7,13 à 13,45 (moy. 8,74)</td></tr></table>' + note('info', 'tu présentes le CAFEP (privé sous contrat) : en 2026, le dernier admissible avait 7,13 à l’écrit et le dernier admis 9,96 de moyenne générale. Viser 12 à l’écrit te met à l’abri.')},
  {'id': 'constats', 'court': 'Les constats du jury', 'titre': 'Les constats du jury sur les copies',
   'chapo': 'Cinq reproches, cinq leviers.',
   'html': '<div id="anJ3"></div>' + '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Fondamentaux', 'Lois de la mécanique, démarches de modélisation et de résolution peu maîtrisées.'),
     ('Technologie', 'Manque de maîtrise de la technologie des solutions constructives.'),
     ('Rigueur', '« Fragilité scientifique », manque de rigueur, rédactions parfois très négligées.'),
     ('Initiative', 'Questions d’initiative ou d’autonomie très peu abordées ; les démarches guidées (énergétique) sont mieux traitées.'),
     ('Stratégie', 'Les premières questions de chaque partie sont traitées ; certains ne font presque que la partie E.')]) + '</div>'},
  {'id': 'strategie', 'court': 'Stratégie de points', 'titre': 'La stratégie de points qui en découle',
   'chapo': 'Ni tout dans l’ordre, ni seulement la partie facile.',
   'html': etapes(['<b>Récolter</b> les premières questions de chaque partie (isolements, expressions littérales, décodage simple) : elles sont accessibles et beaucoup les traitent.', '<b>Sécuriser</b> la partie E en entier, DR compris : c’est la mieux réussie, il ne faut pas y perdre de points.', '<b>Creuser l’écart</b> sur C et A : peu de candidats y réussissent, chaque bonne réponse te distingue.', '<b>Rebondir</b> : une question bloque ? Les parties sont indépendantes et « il est parfois possible de conclure sans disposer des éléments intermédiaires ».', '<b>Soigner la forme</b> partout : c’est la seule chose qui rapporte sur toutes les questions à la fois.']) + note('jury', '« Le jury invite vivement les candidats à se préparer avec sérieux et rigueur, à lire attentivement les rapports de jury et à s’entraîner sur les épreuves des sessions passées. »')},
  {'id': 'plan', 'court': 'Plan de progression', 'titre': 'Un plan de progression en huit semaines',
   'chapo': 'Calé sur les faiblesses relevées par le jury, en utilisant ce parcours.',
   'html': '<div id="anJ4"></div>' + '<table class="t"><tr><th>Semaines</th><th>Contenu</th><th>Dans ce parcours</th></tr><tr><td>1-2</td><td>RDM (cohésion, torsion, flexion), statique</td><td>Partie C, puis séquences CAPET RDM et statique</td></tr><tr><td>3-4</td><td>Dynamique, cinétique, TEC, rendements</td><td>Parties A et B</td></tr><tr><td>5</td><td>Cinématique, capteurs, schémas-blocs</td><td>Partie D</td></tr><tr><td>6</td><td>Procédés, GPS, cotation</td><td>Partie E</td></tr><tr><td>7-8</td><td>Sujets complets en 5 h, auto-correction, rapports</td><td>Épreuve blanche 2026, sujets types</td></tr></table>'},
  {'id': 'oral', 'court': 'Et après l’écrit', 'titre': 'Préparer dès maintenant la leçon et l’entretien',
   'chapo': 'Les épreuves d’admission ont un coefficient total double de l’écrit : le rapport y consacre la moitié de ses pages.',
   'html': '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Programmes', 'Connaître précisément les programmes STI2D et SI, et les documents ressources. Être acculturé à l’évaluation par compétences.'),
     ('Démarche expérimentale', 'Proposer et justifier un protocole, connaître les instruments de mesure, leurs symboles et leurs unités.'),
     ('Esprit critique', 'Analyser les écarts entre modèle numérique, mesures réelles et cahier des charges.'),
     ('Transposition', 'Réinvestir explicitement les activités du TP dans la séance, sur le système étudié, au niveau imposé.'),
     ('Synthèse d’abord', 'Commencer par construire le document de synthèse de la séance : ce que les élèves doivent retenir.'),
     ('Situer la séance', 'Prérequis, objectifs, organisation, modalités, stratégies, évaluation : la séance dans sa séquence, sans hors-sujet.')]) + '</div>' + note('astuce', 'ta pratique quotidienne en collège et en lycée est un atout que le jury apprécie : « certains candidats, déjà enseignants contractuels, mettent à profit leurs expériences pour proposer des séances pertinentes ».')},
 ],
 'objectifs': '<ul><li>Connaître les résultats et les constats du jury 2026.</li><li>Construire une stratégie de points.</li><li>Planifier sa progression jusqu’au concours.</li></ul>',
 'competences': '<ul><li>Analyser une épreuve et ses attendus.</li><li>S’autoévaluer et planifier.</li></ul>',
 'questions': '<p>Toute l’épreuve, et la préparation des oraux.</p>',
 'trace': '''<ul><li>Réussite 2026 : A 14,9 % ; B 27,3 % ; C 5,6 % ; D 24,4 % ; E 28,3 %.</li>
<li>CAFEP 2026 : écrit des admissibles de 7,13 à 13,45 ; dernier admis à 9,96 de moyenne.</li>
<li>Stratégie : récolter les débuts de partie, sécuriser E, creuser l’écart sur C et A, rebondir grâce à l’indépendance des parties, soigner la forme.</li>
<li>Préparation : fondamentaux d’abord (RDM, statique, dynamique), puis sujets complets chronométrés et rapports de jury.</li></ul>''',
 'anims': {'anJ1': J_STATS, 'anJ2': J_NOTES, 'anJ3': J_PROFILS, 'anJ4': J_PLAN},
}

MISSIONS = [
 {'id': 'J1', 'q': 'Diag.', 'titre': 'Quelle partie a été la moins réussie en 2026 ?', 'enonce': 'Le rapport donne un taux de réussite par partie.',
  'qcm': {'c': [('Partie C (RDM) : 5,6 %', True), ('Partie A (dynamique) : 14,9 %', False), ('Partie D (asservissement) : 24,4 %', False), ('Partie E (GPS) : 28,3 %', False)]},
  'reso': '<p>La partie C, avec 5,6 % de réussite, malgré seulement cinq questions et trois formules. C’est la partie où chaque bonne réponse distingue le plus.</p>'},
 {'id': 'J2', 'q': 'Diag.', 'titre': 'Note d’écrit du dernier admissible au CAFEP 2026', 'enonce': 'Donne la note d’écrit du dernier candidat admissible au troisième concours CAFEP 2026.',
  'champs': [('note', 7.13, '/ 20', .005)], 'reso': '<p>7,13 / 20 (le premier admissible avait 13,45). Au public, le dernier admissible avait 5,01.</p>'},
 {'id': 'J3', 'q': 'Stratégie', 'titre': 'Une question de la partie A bloque après 15 minutes', 'enonce': 'Tu es à 1 h 10 de composition, la question A.9 résiste. Que fais-tu ?',
  'qcm': {'c': [('Je pose le résultat littéral donné ou attendu, je passe à A.10 avec les valeurs du sujet, je reviendrai', True), ('J’insiste : il faut finir A avant de commencer B', False), ('J’abandonne toute la partie A', False), ('Je recommence la partie A depuis le début', False)]},
  'reso': '<p>Les questions sont souvent indépendantes et le sujet donne des résultats intermédiaires (E1, E4, J<sub>1éq</sub>…). On avance, on revient en fin d’épreuve.</p>'},
 {'id': 'J4', 'q': 'Stratégie', 'titre': 'Où gagner le plus de points par rapport aux autres ?', 'enonce': 'Avec le même temps de travail, quelle partie te distingue le plus des autres candidats si tu la réussis ?',
  'qcm': {'c': [('C (5,6 %) puis A (14,9 %)', True), ('E (28,3 %) seulement', False), ('B (27,3 %) seulement', False), ('Toutes se valent', False)]},
  'reso': '<p>Une question réussie par 5 % des candidats te place devant 95 % d’entre eux. La partie E reste à sécuriser, mais elle ne te distingue pas.</p>'},
 {'id': 'J5', 'q': 'Forme', 'titre': 'Trois exigences de forme citées par le jury', 'enonce': 'Lesquelles le rapport 2026 cite-t-il explicitement ? (plusieurs réponses)',
  'qcm': {'multi': True, 'c': [('Mettre en valeur les résultats (souligner, encadrer)', True), ('Vérifier systématiquement l’homogénéité', True), ('Justifier et expliquer les démarches', True), ('Écrire au stylo plume', False), ('Recopier l’énoncé de chaque question', False)]},
  'reso': '<p>Les trois premières sont dans les « conclusions et conseils aux candidats ». Recopier l’énoncé fait perdre du temps sans rapporter de points.</p>'},
 {'id': 'J6', 'q': 'Oral', 'titre': 'Leçon : par quoi commencer la préparation de la séance ?', 'enonce': 'Le jury donne un conseil précis pour la phase de préparation de la leçon.',
  'qcm': {'c': [('Construire d’abord le document de synthèse de la séance (ce que les élèves retiennent)', True), ('Rédiger toute la séquence de l’année', False), ('Préparer un diaporama détaillé du TP réalisé', False), ('Chercher un autre système plus simple à présenter', False)]},
  'reso': '<p>« Le jury conseille aux candidats de commencer par la construction du document de synthèse de la séance. » Et il déplore les séances appuyées sur des systèmes non étudiés en TP.</p>'},
]

TP = {'titre': 'TP — Diagnostic et stratégie', 'sous': 'Six situations tirées du rapport 2026 : chiffres, stratégie de composition, forme et oral.',
      'intro': note('info', 'ces questions n’ont rien de mécanique : elles t’obligent à lire le rapport comme un correcteur. Fais-les avant ton premier sujet blanc.'),
      'missions': MISSIONS}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-jury';
 // cartes : [question(s), minutes nécessaires, points, partie]
 const C=[['A.1 à A.3 : isolements',25,1.5,'A'],['A.4 à A.7 : chaîne, rendement',20,1.5,'A'],['A.8 à A.10 : dynamique, TEC',35,2,'A'],['A.11 : catalogue',10,.75,'A'],['B.1-B.2 : inertie',25,1.5,'B'],['B.3 à B.8 : énergies',20,1.5,'B'],['B.9 : TEC',10,.75,'B'],['B.10 : vérins',15,1,'B'],['C.1-C.2 : cohésion, I₀',15,1.25,'C'],['C.3 : angle',10,.75,'C'],['C.4-C.5 : ROTEX',15,1,'C'],['D.1-D.2 : codeur',15,1,'D'],['D.3 à D.5 : RSG',20,1.25,'D'],['D.6 : schéma-bloc',15,1,'D'],['E.1 à E.3 : procédés',20,1.25,'E'],['E.4 à E.6 : DR GPS',30,1.75,'E']];
 const COL={A:'#2563eb',B:'#4f46e5',C:'#ea580c',D:'#0d9488',E:'#db2777'};
 function optimum(budget){ const n=C.length; let best=0; const dp=new Array(budget+1).fill(0); for(let i=0;i<n;i++){ const w=C[i][1], v=C[i][2]; for(let b=budget;b>=w;b--) dp[b]=Math.max(dp[b],dp[b-w]+v); } return dp[budget]; }
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de stratégie</span><h2>Stratège 5 heures</h2><p>Il te reste un budget de temps (après lecture et relecture). Choisis les blocs de questions à traiter : chacun a une durée et une valeur estimée. Fais le meilleur total… puis compare avec la répartition optimale.</p><p><b>Record : ${best} %</b> de l’optimum</p><button class="btn p" id="go">Planifier</button></div>`; el.querySelector('#go').onclick=()=>jouer([270,210,150][Math.floor(Math.random()*3)]); }
 function jouer(budget){ const pris=new Set(); const opt=optimum(budget);
  const maj=()=>{ let t=0,v=0; pris.forEach(i=>{ t+=C[i][1]; v+=C[i][2]; }); el.querySelector('#tt').textContent=t+' / '+budget+' min'; el.querySelector('#pv').textContent=v.toFixed(2).replace('.',',')+' pts'; el.querySelector('#bt').style.width=Math.min(100,100*t/budget)+'%'; el.querySelector('#bt').style.background=t>budget?'#dc2626':'var(--c)'; el.querySelector('#ok').disabled=t>budget||t===0; return {t,v}; };
  el.innerHTML=`<div class="hud"><div class="k"><small>Budget</small><span id="tt"></span></div><div class="k"><small>Valeur</small><span id="pv"></span></div><div class="k" style="flex:1;min-width:200px"><div style="flex:1;height:10px;border-radius:10px;background:#e2e8f0;overflow:hidden"><i id="bt" style="display:block;height:100%;width:0;background:var(--c)"></i></div></div><button class="btn p" id="ok" disabled>Valider mon plan</button></div>
  <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px">${C.map((x,i)=>`<button class="carte bk" data-i="${i}" style="text-align:left;cursor:pointer;border-left:5px solid ${COL[x[3]]}"><h4 style="color:${COL[x[3]]}">Partie ${x[3]}</h4><p style="font-weight:700;color:var(--ink)">${x[0]}</p><p>${x[1]} min · ${String(x[2]).replace('.',',')} pt</p></button>`).join('')}</div><div class="retour"></div>`;
  el.querySelectorAll('.bk').forEach(b=>b.onclick=()=>{ const i=+b.dataset.i; if(pris.has(i)){ pris.delete(i); b.style.background='#fff'; } else { pris.add(i); b.style.background='color-mix(in srgb,'+COL[C[i][3]]+' 12%,#fff)'; } maj(); });
  maj();
  el.querySelector('#ok').onclick=()=>{ const {t,v}=maj(); const pc=Math.round(100*v/opt); const best=Math.max(pc,K.get(cle,0)); K.set(cle,best);
   el.innerHTML=`<div class="ecran"><span class="pill">Plan validé</span><div class="big" style="margin:12px 0">${pc} %</div><p>Ton plan : ${v.toFixed(2).replace('.',',')} pts en ${t} min. L’optimum pour ${budget} min : ${opt.toFixed(2).replace('.',',')} pts. Record : ${best} %.</p><p>Les blocs courts et denses (C.1-C.2, B.3 à B.8, E.1 à E.3) rapportent beaucoup par minute : ce sont les premiers à prendre quand le temps manque.</p><button class="btn p" id="go">Nouveau budget</button></div>`; el.querySelector('#go').onclick=()=>jouer([270,210,150][Math.floor(Math.random()*3)]); };
 }
 accueil();
})();
'''
JEU = {'titre': 'Stratège 5 heures', 'sous': 'Choisis les questions à traiter dans un temps donné et approche la répartition optimale.', 'chips': ['16 blocs de questions', '3 budgets', 'Comparaison à l’optimum'],
       'apres': note('info', 'les valeurs en points sont une estimation proportionnelle au nombre et à la difficulté des questions : le barème officiel n’est pas publié.'), 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Conseils du jury', 'sous': '10 questions sur le rapport 2026.', 'texte': 'Chiffres, constats et conseils.', 'duree': 600, 'chips': ['10 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Partie la moins réussie en 2026 :',c:['C (RDM)','A (dynamique)','D (asservissement)','E (GPS)'],r:0},
 {q:'Partie la mieux réussie en 2026 :',c:['E (procédés, GPS)','B (cinétique)','A (dynamique)','C (RDM)'],r:0},
 {type:'num',q:'Taux de réussite de la partie A (%) ?',r:14.9,rs:'14,9',u:'%',tol:0.01},
 {q:'Les démarches les mieux traitées sont…',c:['les démarches très guidées (énergétique)','les questions d’initiative','les schémas-blocs','les choix sur catalogue'],r:0},
 {q:'Au CAFEP 2026, combien de postes ?',c:['2','5','9','14'],r:0},
 {type:'num',q:'Note d’écrit du premier admissible CAFEP 2026 ?',r:13.45,rs:'13,45',u:'/20',tol:0.002},
 {q:'Le jury conseille de s’entraîner…',c:['sur les épreuves des sessions passées et de lire les rapports','uniquement sur des QCM','sur la partie E seulement','sans calculatrice'],r:0},
 {q:'Les épreuves d’admission ont un coefficient total…',c:['double de celui de l’admissibilité','égal à celui de l’écrit','moitié moindre','nul si l’écrit est réussi'],r:0},
 {q:'Pour la leçon, le jury conseille de commencer par…',c:['le document de synthèse de la séance','le diaporama','la séquence complète','les évaluations'],r:0},
 {q:'Le jury constate un défaut sur les questions…',c:['d’initiative ou d’autonomie, peu abordées','de cours, trop développées','de calcul, trop précises','de DR, trop remplis'],r:0}]'''}

S = {'court': 'Conseils du jury', 'titre': 'Méthode — Progresser avec les conseils du jury', 'couleurs': ('#16a34a', '#166534', '#dcfce7'),
 'sous': 'Les chiffres de la session 2026, les constats sur les copies, une stratégie de points et un plan de progression en huit semaines, jusqu’à l’oral.',
 'chips': ['Rapport de jury 2026', 'Plan en 8 semaines', 'Jeu de stratégie'],
 'hero_anim': r'''(c,T)=>{ const D=K.D; D.fond(c,'#052e16','#14532d'); const B=[['A',14.9,'#60a5fa'],['B',27.3,'#a5b4fc'],['C',5.6,'#fdba74'],['D',24.4,'#5eead4'],['E',28.3,'#f9a8d4']]; B.forEach(([n,v,col],i)=>{ const x=90+i*100, h=v*9*(0.9+0.1*Math.sin(T*1.5+i)); c.fillStyle=col; D.boite(c,x,330-h,64,h,10); c.fill(); D.t(c,n,x+32,352,{s:16,c:'#dcfce7',w:900}); D.t(c,String(v).replace('.',',')+' %',x+32,316-h,{s:14,c:col,w:900}); }); D.t(c,'réussite par partie, 2026',320,40,{s:15,c:'#bbf7d0',w:800}); }''',
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
