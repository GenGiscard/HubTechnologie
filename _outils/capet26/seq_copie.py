# Méthode 1 — Tenir sa copie (d'après les conseils du jury 2026)
from gen import fr, vec, cadre, note, fbloc, etapes, svg

M_ANATOMIE = r'''{W:960,H:540,phases:[
 {t:"1. Le numéro de la question, exactement comme dans le sujet.",d:3},
 {t:"2. L’isolement et les hypothèses, écrits en toutes lettres.",d:3.5},
 {t:"3. Le bilan des actions, puis le théorème choisi et la projection.",d:4},
 {t:"4. Le résultat littéral, encadré.",d:3.5},
 {t:"5. L’application numérique avec les unités, encadrée.",d:3.5},
 {t:"6. Une phrase de conclusion par rapport au cahier des charges.",d:4}],
 draw(c,ph,p,T){ const D=K.D; c.fillStyle='#fff'; c.fillRect(0,0,960,540); for(let y=40;y<540;y+=34){ c.strokeStyle='#dbeafe'; c.lineWidth=1; c.beginPath(); c.moveTo(0,y); c.lineTo(960,y); c.stroke(); } c.strokeStyle='#fca5a5'; c.lineWidth=2; c.beginPath(); c.moveTo(90,0); c.lineTo(90,540); c.stroke();
  const L=[['Question A.8',0,'#dc2626',true],['On isole Σ = {1+2+3+4} ; R₀ galiléen ; liaisons parfaites.',1,'#1e3a8a'],['BAME : pesanteur, glissière 0→1 (R·x = 0), F_m1·x, −F_x·x.',2,'#1e3a8a'],['TRD projeté sur x : F_m1 − F_x = M·ẍ',2,'#1e3a8a'],['F_m1 = F_x + M·ẍ',3,'#991b1b','cadre'],['ẍ = (1,3/60)/0,1 ≈ 0,22 m·s⁻²  →  F_m1 ≈ 1867 N',4,'#991b1b','cadre'],['L’effort presque doublé reste compatible : on vérifie le moteur ensuite.',5,'#166534']];
  L.forEach(([s,k,col,st],i)=>{ if(ph<k) return; const a=ph===k?K.ease(p*1.5):1; const y=74+i*68; c.globalAlpha=a; c.font=`${st===true?'800':'600'} 21px 'Segoe Print','Bradley Hand','Comic Sans MS',cursive`; c.fillStyle=col; c.textAlign='left'; c.textBaseline='middle'; c.fillText(s.replace(/_/g,''),110,y); const w=c.measureText(s.replace(/_/g,'')).width;
   if(st===true){ c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(110,y+16); c.lineTo(110+w*a,y+16); c.stroke(); }
   if(st==='cadre'){ c.strokeStyle='#dc2626'; c.lineWidth=2.4; c.strokeRect(100,y-20,(w+20)*a,40); }
   c.globalAlpha=1; });
  const tags=['numéro','hypothèses','méthode','littéral','numérique','conclusion']; D.pastille(c,tags[ph],870,40,'#2563eb',{s:14});
 }}'''

M_HOMOG = r'''{W:960,H:540,phases:[
 {t:"On écrit le résultat littéral : C_m1 = F_m1 · R_p · k_r / η.",d:3.5},
 {t:"On remplace chaque grandeur par son unité.",d:4},
 {t:"N × m × (sans unité) / (sans unité) = N·m : c’est bien un couple.",d:4},
 {t:"Contre-exemple : C = F / (R_p k_r η) donnerait des N/m. Erreur détectée en 10 secondes.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  D.carte(c,140,60,680,90,'#d97706',{f:'#fffbeb'}); D.tm(c,'C_{m1} = F_{m1} · R_p · k_r / η',480,105,{s:30,c:'#78350f'});
  if(ph>=1){ const items=[['N·m',260],['N',420],['m',540],['—',640],['—',740]]; items.forEach(([u,x],i)=>{ const a=K.ease(ph===1?p*5-i:1); c.globalAlpha=a; D.pastille(c,u,x,210,'#b45309',{s:18}); D.fl(c,x,170,x,192,'#b45309',2,8); c.globalAlpha=1; }); }
  if(ph>=2){ c.globalAlpha=K.ease(ph===2?p:1); D.carte(c,200,270,560,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'N × m = N·m  : homogène',480,305,{s:24,c:'#166534',w:900}); c.globalAlpha=1; }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,200,380,560,100,'#dc2626',{f:'#fef2f2'}); D.tm(c,'C = F / (R_p k_r η)  →  N / m',480,415,{s:24,c:'#991b1b'}); D.t(c,'ce n’est pas un couple : formule fausse',480,455,{s:17,c:'#991b1b',w:800}); c.globalAlpha=1; }
 }}'''

M_TEMPS = r'''{W:960,H:540,phases:[
 {t:"5 heures, cinq parties indépendantes : on planifie avant d’écrire.",d:3.5},
 {t:"15 min de lecture complète : sujet, annexes, documents réponses.",d:3.5},
 {t:"Un créneau par partie, proportionnel au nombre de questions… et à ta force.",d:4.5},
 {t:"Remplir les DR dès que la partie E est traitée, et garder 15 min de relecture.",d:4.5},
 {t:"Règle d’or : un créneau dépassé de 10 min, on passe à la suite.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  const x0=60, W=840, y=230, h=70; const seg=[['lecture',15,'#64748b',1],['A (11 q.)',75,'#2563eb',2],['B (10 q.)',65,'#4f46e5',2],['C (5 q.)',35,'#ea580c',2],['D (6 q.)',40,'#0d9488',2],['E (6 q. + DR)',55,'#db2777',2],['relecture',15,'#16a34a',3]];
  let x=x0; seg.forEach(([n,m,col,k])=>{ const w=m/300*W; const a=ph>=k?K.ease(ph===k?p*2:1):(ph>=1&&k===1?1:.12); c.globalAlpha=a; c.fillStyle=col; D.boite(c,x+2,y,w-4,h,10); c.fill(); c.globalAlpha=1; if(ph>=k) { if(w>70){ D.t(c,n,x+w/2,y+h/2-9,{s:14,c:'#fff',w:800}); D.t(c,m+' min',x+w/2,y+h/2+12,{s:13,c:'#fff',w:700}); } else { const yy=y+h+70; D.t(c,n,x+w/2,yy,{s:13,c:col,w:800}); D.t(c,m+' min',x+w/2,yy+16,{s:12,c:col,w:700}); } } x+=w; });
  for(let hh=0;hh<=5;hh++){ const xx=x0+hh*60/300*W; c.strokeStyle='#cbd5e1'; c.beginPath(); c.moveTo(xx,y+h+8); c.lineTo(xx,y+h+18); c.stroke(); D.t(c,hh+' h',xx,y+h+32,{s:13,c:'#64748b'}); }
  const tt=((T*20)%300); const xc=x0+tt/300*W; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(xc,y-20); c.lineTo(xc,y+h+10); c.stroke(); D.pastille(c,Math.floor(tt/60)+' h '+String(Math.floor(tt%60)).padStart(2,'0'),xc,y-36,'#dc2626',{s:13});
  if(ph>=4){ D.carte(c,180,410,600,70,'#d97706',{f:'#fffbeb',actif:true}); D.t(c,'+10 min sur un créneau : on passe, on reviendra',480,445,{s:18,c:'#92400e',w:900}); }
  D.t(c,'exemple de répartition (à adapter à ton profil)',480,120,{s:15,c:'#92400e',w:800});
 }}'''

M_RECUL = r'''{W:960,H:540,phases:[
 {t:"Un résultat se discute : est-il plausible ?",d:3},
 {t:"1867 N contre 1000 N en régime permanent : logique, il faut accélérer 4 tonnes.",d:4.5},
 {t:"Masse de la lame : 6,3 kg pour Ø700 mm. Plausible.",d:4},
 {t:"P ≈ 440 W en sortie de réducteur à 6 tr/min ? Suspect : on refait les unités → 46 W.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  const cas=[['F_m1 ≈ 1867 N','permanent : 1000 N, + inertie',1,'#16a34a','plausible'],['m_scie ≈ 6,3 kg','lame Ø700 en acier',2,'#16a34a','plausible'],['P ≈ 440 W ?','73,5 N·m × 0,62 rad/s = 46 W',3,'#dc2626','à corriger']];
  cas.forEach(([a,b,k,col,v],i)=>{ if(ph<k) return; const y=90+i*130; const al=K.ease(ph===k?p*1.5:1); c.globalAlpha=al; D.carte(c,90,y,780,100,col,{f:col==='#16a34a'?'#f0fdf4':'#fef2f2'}); D.tm(c,a,260,y+50,{s:26,c:'#0f172a'}); D.t(c,b,560,y+50,{s:17,c:'#334155',w:700}); D.pastille(c,v,800,y+50,col,{s:14}); c.globalAlpha=1; });
  if(ph===0){ D.t(c,'?',480,270,{s:120,c:'#fcd34d',w:900}); }
 }}'''

COURS = {
 'sections': [
  {'id': 'attentes', 'court': 'Ce que le jury attend', 'titre': 'Ce que le jury attend d’une copie',
   'chapo': 'Repris mot pour mot du rapport 2026 : c’est la grille implicite de correction.',
   'html': '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Présentation', 'Soigner la présentation, l’orthographe, la précision des réponses et la qualité de la rédaction.'),
     ('Justification', 'Justifier et expliquer les démarches. Un résultat sans explication n’est pas valorisé.'),
     ('Lisibilité', 'Mener les raisonnements de façon lisible et explicite pour faire ressortir la méthode.'),
     ('Mise en valeur', 'Souligner ou encadrer les résultats.'),
     ('Homogénéité', 'Vérifier systématiquement l’homogénéité des relations et des résultats.'),
     ('Temps', 'Gérer le temps pour répartir ses efforts sur l’intégralité du sujet.')]) + '</div>' + note('jury', '« Les réponses qui se limitent à l’écriture du résultat sans explication ne sont pas valorisées. » Un 1867 N seul rapporte presque rien ; la ligne « TRD projeté sur x » rapporte déjà.') + note('info', 'règles du sujet : si tu repères une erreur d’énoncé, signale-la lisiblement, propose une correction et poursuis. Mentionne explicitement toute hypothèse. Aucun signe distinctif (nom, signature). Les documents réponses se rendent même vides. Une copie blanche est éliminatoire.')},
  {'id': 'anatomie', 'court': 'Anatomie d’une réponse', 'titre': 'L’anatomie d’une réponse à 100 %',
   'chapo': 'Six éléments, toujours dans le même ordre : le correcteur trouve tout du premier coup d’œil.',
   'html': '<div id="anM1"></div>' + etapes(['<b>Numéro</b> de question identique au sujet (A.8, pas « question 8 »).', '<b>Isolement et hypothèses</b> : « On isole… ; R<sub>0</sub> galiléen ; liaisons parfaites ».', '<b>Méthode</b> : bilan, théorème, point, direction de projection.', '<b>Littéral encadré</b> avant tout calcul.', '<b>Numérique encadré</b> avec unité et un nombre raisonnable de chiffres significatifs.', '<b>Conclusion</b> vis-à-vis de l’exigence (Id 1.2.x.x) quand la question le demande.'])},
  {'id': 'homogeneite', 'court': 'Homogénéité', 'titre': 'La vérification d’homogénéité, en 10 secondes',
   'chapo': 'Le jury la veut « systématique ». Elle attrape aussi tes propres erreurs.',
   'html': '<div id="anM2"></div>' + note('astuce', 'écris l’unité de chaque grandeur au-dessus de la formule au brouillon. Rad et tr sont sans dimension, mais une vitesse angulaire se met en rad·s⁻¹ dans les formules de puissance.')},
  {'id': 'recul', 'court': 'Avoir du recul', 'titre': 'Avoir du recul sur ses résultats',
   'chapo': '« Manque de recul sur les calculs et les hypothèses des modèles » : un reproche du rapport, facile à éviter.',
   'html': '<div id="anM3"></div>' + note('jury', 'une phrase de commentaire (« l’effort double à cause de l’inertie des 4 tonnes ») montre la maîtrise du modèle. C’est aussi ce qu’on attend d’un futur enseignant.')},
  {'id': 'temps', 'court': 'Gérer 5 heures', 'titre': 'Gérer les 5 heures',
   'chapo': 'Cinq parties indépendantes : la pire stratégie est de s’enliser dans la première.',
   'html': '<div id="anM4"></div>' + note('jury', '« La plupart des candidats traitent les premières questions de chaque partie, ne demandant que très peu de connaissances. » Utilise-le : ces premières questions sont ta base de points. Puis vise les questions plus techniques de ta partie forte.') + note('info', 'les parties sont indépendantes et « il est parfois possible de conclure sans disposer des éléments intermédiaires ». Une valeur manquante ? Pose-la littéralement ou prends celle du sujet, et continue.')},
  {'id': 'forme', 'court': 'La forme', 'titre': 'Présentation : les réflexes qui rassurent le correcteur',
   'chapo': 'Rien de décoratif : tout ce qui suit fait gagner du temps au correcteur, donc des points.',
   'html': '<ul><li>Commencer chaque partie (A, B, C…) sur une nouvelle page, dans l’ordre où tu la traites, avec un titre.</li><li>Numéroter chaque question comme dans le sujet, même si tu changes l’ordre.</li><li>Schémas à la règle, flèches nettes, couleur pour les efforts, légendes.</li><li>Une ligne de calcul par étape ; aller à la ligne plutôt que d’enchaîner les égalités.</li><li>Encadrer en rouge les résultats littéraux et numériques ; souligner les conclusions.</li><li>Rendre les DR1 à DR3 remplis au stylo, toutes cases cochées.</li><li>Relire l’orthographe des mots techniques : isolement, glissière, pivot, couple, accélération, cohésion.</li></ul>'},
 ],
 'objectifs': '<ul><li>Rédiger une réponse complète et lisible.</li><li>Vérifier homogénéité et ordre de grandeur.</li><li>Planifier les 5 heures.</li></ul>',
 'competences': '<ul><li>Communiquer une démarche scientifique.</li><li>Faire preuve d’esprit critique sur un résultat.</li></ul>',
 'questions': '<p>Toutes : la forme compte sur chacune des 38 questions et des 3 DR.</p>',
 'trace': '''<ol><li>Numéro identique au sujet.</li><li>Isolement + hypothèses.</li><li>Bilan, théorème, point, projection.</li><li>Littéral encadré.</li><li>Numérique + unité encadré, homogénéité vérifiée.</li><li>Conclusion par rapport à l’exigence.</li></ol>
<p>Lire tout le sujet (15 min), planifier, ne jamais dépasser un créneau de plus de 10 min, rendre les DR, signaler proprement une erreur d’énoncé.</p>''',
 'anims': {'anM1': M_ANATOMIE, 'anM2': M_HOMOG, 'anM3': M_RECUL, 'anM4': M_TEMPS},
}

def cas(id_, q, titre, copie_candidat, question, choix, reso, modele):
    return {'id': id_, 'q': q, 'titre': titre, 'enonce': f'Voici la réponse d’un candidat :<div class="copie-modele" style="margin-top:8px">{copie_candidat}</div>', 'qcm': {'q': question, 'multi': any(ok for _, ok in choix[1:]) and sum(ok for _, ok in choix) > 1, 'c': choix}, 'reso': reso, 'copie': modele}

MISSIONS = [
 cas('M1', 'A.7', 'Le résultat nu', 'C<sub>m1</sub> = 0,78', 'Qu’est-ce qui manque pour avoir tous les points ? (plusieurs réponses)',
     [('L’expression littérale avant le calcul', True), ('L’unité', True), ('Le résultat encadré', True), ('Rien, c’est juste', False)],
     '<p>Le nombre est juste, mais sans expression littérale ni unité, le jury ne le valorise presque pas.</p>',
     'C<sub>m1</sub> = F<sub>m1</sub>·R<sub>p</sub>·k<sub>r</sub>/η = 1000 × 0,035 × (1/50)/0,9 ≈ <span class="encadre">0,78 N·m</span>'),
 cas('M2', 'A.8', 'La conversion oubliée', 'ẍ = 1,3/0,1 = 13 m/s² donc F<sub>m1</sub> = 1000 + 4000 × 13 = 53 000 N', 'Quelle erreur ?',
     [('Les m/min n’ont pas été convertis en m/s', True), ('La masse est fausse', False), ('Il fallait soustraire F<sub>x</sub>', False), ('Le temps est en minutes', False)],
     '<p>1,3 m/min = 0,0217 m/s. Le résultat de 53 000 N aurait dû alerter : 53 fois la charge, pour un chariot d’atelier.</p>' + note('astuce', 'un ordre de grandeur absurde est un signal d’erreur d’unité dans 9 cas sur 10.'),
     'ẍ = (1,3/60)/0,1 ≈ 0,22 m·s⁻² ⇒ F<sub>m1</sub> = 1000 + 4000 × 0,217 ≈ <span class="encadre">1867 N</span>'),
 cas('M3', 'A.1', 'Le bilan sans méthode', 'F<sub>m1</sub> − F<sub>x</sub> = M ẍ car c’est le PFD.', 'Que réclame la question en plus ? (plusieurs réponses)',
     [('L’isolement écrit', True), ('Le bilan des actions extérieures sous forme de torseurs', True), ('Le théorème précis et la direction de projection', True), ('Le calcul numérique de F<sub>m1</sub>', False)],
     '<p>La question est une question de méthode : elle donne le résultat ! Les points sont dans le chemin.</p>',
     'On isole Σ ; BAME en torseurs ; TRD dans R<sub>0</sub> galiléen projeté sur x ⇒ <span class="encadre">F<sub>m1</sub> − F<sub>x</sub> = M ẍ</span>'),
 cas('M4', 'D.3', 'Scalaire au lieu de vectoriel', 'Roulement sans glissement : V = R ω', 'Pourquoi cette réponse est-elle insuffisante ?',
     [('La question demande une expression vectorielle : V(I, roue/matière) = 0', True), ('Il manque le signe moins', False), ('R doit être en mm', False), ('Il faut écrire ω = V/R', False)],
     '<p>« Exprimer vectoriellement » : un vecteur nul, au point I, en précisant les deux solides.</p>',
     '<span class="encadre">V(I, roue/matière) = 0</span>'),
 cas('M5', 'C.2', 'Rayons et diamètres mélangés', 'I<sub>0</sub> = π(30⁴ − 20⁴)/32 ≈ 63 800 mm⁴', 'Quelle erreur ?',
     [('Formule en diamètres utilisée avec des rayons : résultat 16 fois trop petit', True), ('Il fallait diviser par 64', False), ('Il fallait additionner les puissances', False), ('Aucune', False)],
     '<p>π/32 va avec les diamètres (60 et 40 mm) ; π/2 avec les rayons. On trouve 1,02·10⁶ mm⁴.</p>',
     'I<sub>0</sub> = π(D⁴ − d⁴)/32 = π(60⁴ − 40⁴)/32 ≈ <span class="encadre">1,02·10⁶ mm⁴</span>'),
 cas('M6', 'A.11', 'Une erreur dans le corrigé ?', 'P = 73,5 × 300/50 = 441 W', 'Que faire si tu repères une incohérence de ce type ?',
     [('Refaire le calcul en unités SI (46 W), le signaler en une ligne et poursuivre', True), ('Recopier 441 W puisque c’est la méthode attendue', False), ('Laisser la question blanche', False), ('Écrire les deux résultats sans commentaire', False)],
     '<p>Le sujet le prévoit : signaler lisiblement, proposer la correction, poursuivre. Ici : 73,5 N·m × 0,62 rad/s ≈ 46 W.</p>',
     'P = C<sub>r</sub>·ω<sub>r</sub> = 73,5 × 0,62 ≈ <span class="encadre">46 W</span> (calcul en rad·s⁻¹).'),
 cas('M7', 'E.6', 'Le DR à moitié rempli', 'Désignation : localisation. Zone : 4 cylindres Ø0,1.', 'Qu’est-ce qui manque ? (plusieurs réponses)',
     [('Les cases cochées (position, groupe, multiples, système, composée)', True), ('Les références spécifiées A puis B et leurs critères', True), ('Les contraintes : ⊥ PLAN-A, R65, 45°', True), ('Le nom du candidat sur le DR', False)],
     '<p>Le DR est une grille : chaque case et chaque cadre est un point potentiel. Le nom, lui, est interdit (anonymat).</p>',
     'Position ; groupe ; références multiples en système (PLAN-A puis DROITE-B ⊥ A) ; zone composée de 4 cylindres Ø0,1 à 90° sur R65, ⊥ PLAN-A, calés à 45°.'),
 cas('M8', 'B.10', 'La conclusion oubliée', 'S = π × 32²/4 = 804 mm², F = 2 × 0,4 × 804 = 643 N', 'Que manque-t-il pour conclure ?',
     [('Comparer à 500 N et conclure sur les exigences, donner la course choisie', True), ('Convertir en kN', False), ('Refaire le calcul avec Ø40', False), ('Rien', False)],
     '<p>La question demande « diamètre et course » pour satisfaire deux exigences : il faut comparer (643 ≥ 500 N), choisir (Ø32) et donner la course (320 mm).</p>',
     '643 N ≥ 500 N ⇒ <span class="encadre">2 vérins Ø32, course 320 mm</span> : exigences Id 1.2.4.2 et 1.2.3.1 satisfaites.'),
]

TP = {'titre': 'TP — Corriger des copies', 'sous': 'Huit réponses réelles de candidats sur le sujet 2026 : trouve ce qui coûte des points, puis compare avec la rédaction modèle.',
      'intro': note('info', 'chaque cas reprend une question du sujet. L’objectif n’est pas le calcul, mais la forme : ce que le correcteur doit voir pour mettre tous les points.'),
      'missions': MISSIONS}

JEU_JS = r'''K.jeu.spot('jeu',{cle:'jeu-copie',titre:'Le correcteur',sous:'Jeu de méthode',regle:'Tu es correcteur. Clique les lignes qui coûtent des points (erreur, oubli d’unité, raisonnement absent…). Attention : cliquer une ligne correcte te pénalise.',copies:[
 {titre:'Copie 1 — Partie A',lignes:[
  {t:'A.4 — Réducteur : ω_r = k_r ω_m1 ; courroie sans glissement : V_x = R_p ω_r'},
  {t:'donc V_x = R_p k_r ω_m1',e:'Résultat littéral non encadré : le jury demande de mettre les résultats en valeur.'},
  {t:'A.7 — C_m1 = 1000 × 0,035 / 50 / 0,9 = 0,78',e:'Unité absente (N·m).'},
  {t:'A.8 — ẍ = 1,3 / 0,1 = 13 m/s²',e:'m/min non converti en m/s : ẍ ≈ 0,22 m/s².'},
  {t:'A.10 — ω_max = V_max/(R_p k_r) ≈ 31 rad/s'}]},
 {titre:'Copie 2 — Partie C',lignes:[
  {t:'C.1 — On coupe l’arbre en G et on isole la partie gauche.'},
  {t:'{T_coh} = {0 ; C_r y}_G : flexion simple',e:'Moment porté par l’axe de la poutre : c’est de la torsion.'},
  {t:'C.2 — I_0 = π(60⁴ − 40⁴)/32 ≈ 1,02·10⁶ mm⁴'},
  {t:'C.3 — θ = M_t/(G I_0) = 1,28·10⁻³',e:'Unité manquante : rad·m⁻¹.'},
  {t:'α = θ × 1400 = 1,79 rad',e:'Mélange m et mm : α = 1,28·10⁻³ × 1,4 ≈ 1,8·10⁻³ rad.'}]},
 {titre:'Copie 3 — Partie D et E',lignes:[
  {t:'D.2 — 100 fentes × 4 = 400 inc/tr ; K_cod = 400/2π ≈ 63,7'},
  {t:'unité : inc/s',e:'K_cod = Imω/ω s’exprime en inc/rad.'},
  {t:'D.4 — V_x = R ω',e:'Signe oublié et démarche vectorielle absente : V_x = −R ω_roue/bâti.'},
  {t:'E.1 — L/D = 3,5/110 ≈ 0,032 < 0,8 : centrage court.'},
  {t:'E.5 — Perpendicularité : zone = deux plans parallèles distants de 0,1',e:'Le Ø devant 0,1 impose une zone cylindrique.'}]},
 {titre:'Copie 4 — Partie B',lignes:[
  {t:'B.1 — La scie est symétrique donc la matrice est diagonale.',e:'Justification non rigoureuse : nommer les deux plans de symétrie et la révolution.'},
  {t:'B.6 — J_éq = J_m + J_scie + J_arbre ≈ 0,486 kg·m²'},
  {t:'B.8 — P_int = 0 car le moteur est asynchrone.',e:'Justification fausse : liaisons parfaites et courroie sans glissement.'},
  {t:'B.9 — C_m4 = J_éq × 115 ≈ 56 N·m : exigence vérifiée.'},
  {t:'B.10 — Ø32 suffit : 0,4 × 804 = 321 N',e:'Un seul vérin : 321 N < 500 N. Les deux vérins donnent 643 N.'}]}]});'''
JEU = {'titre': 'Le correcteur', 'sous': 'Mets-toi à la place du jury : repère ce qui coûte des points dans quatre copies.', 'chips': ['4 copies', '18 lignes', 'Pénalité si clic à tort'], 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Tenir sa copie', 'sous': '10 questions sur les attentes du jury.', 'texte': 'Tout est tiré du sujet et du rapport 2026.', 'duree': 600, 'chips': ['10 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Une réponse limitée au résultat, sans explication…',c:['n’est pas valorisée','rapporte la moitié des points','rapporte tous les points si elle est juste','est éliminatoire'],r:0},
 {q:'La vérification d’homogénéité doit être…',c:['systématique','faite seulement en fin d’épreuve','réservée aux résultats douteux','facultative'],r:0},
 {q:'Si tu repères une erreur d’énoncé :',c:['la signaler, proposer une correction et poursuivre','t’arrêter à cette question','l’ignorer','écrire au surveillant'],r:0},
 {q:'Les documents réponses DR1 à DR3 se rendent…',c:['même non complétés','seulement s’ils sont remplis','sur papier libre','avec ton nom'],r:0},
 {q:'Une copie blanche est…',c:['éliminatoire','notée 0','acceptée si les DR sont rendus','notée 5'],r:0},
 {q:'Pour mettre un résultat en valeur, le jury suggère de…',c:['le souligner ou l’encadrer','l’écrire en majuscules','le répéter deux fois','le mettre en annexe'],r:0},
 {q:'Ce que la plupart des candidats traitent bien :',c:['les premières questions de chaque partie','les questions d’initiative','toute la partie C','les schémas-blocs'],r:0},
 {q:'Les parties du sujet 2026 sont…',c:['indépendantes, à traiter dans n’importe quel ordre','à traiter dans l’ordre','liées : B dépend de A','au choix : on n’en traite que deux'],r:0},
 {q:'Signer sa copie :',c:['est interdit (anonymat)','est obligatoire','est conseillé','est toléré en bas de page'],r:0},
 {q:'Une note de 5/20 ou moins à l’écrit est…',c:['éliminatoire','suffisante pour l’oral','convertie en coefficient','sans conséquence'],r:0}]'''}

S = {'court': 'Tenir sa copie', 'titre': 'Méthode — Tenir sa copie comme le jury l’attend', 'couleurs': ('#d97706', '#92400e', '#fef3c7'),
 'sous': 'Présentation, justification, homogénéité, recul, gestion du temps : tout ce que le rapport 2026 reproche aux copies, transformé en réflexes.',
 'chips': ['Conseils du rapport 2026', '8 copies à corriger', '4 animations'],
 'hero_anim': r'''(c,T)=>{ const D=K.D; c.fillStyle='#fffbeb'; c.fillRect(0,0,640,400); for(let y=30;y<400;y+=28){ c.strokeStyle='#fde68a'; c.beginPath(); c.moveTo(0,y); c.lineTo(640,y); c.stroke(); } c.strokeStyle='#fca5a5'; c.lineWidth=2; c.beginPath(); c.moveTo(60,0); c.lineTo(60,400); c.stroke();
  const L=['Question A.8','On isole Σ = {1+2+3+4}','TRD projeté sur x :','F_m1 = F_x + M·ẍ','F_m1 ≈ 1867 N']; const n=Math.floor((T*.8)%7); L.forEach((s,i)=>{ if(i>n) return; c.font="600 22px 'Segoe Print','Comic Sans MS',cursive"; c.fillStyle=i===0?'#b91c1c':'#1e3a8a'; c.textAlign='left'; c.textBaseline='middle'; c.fillText(s.replace(/_/g,''),80,58+i*56); if(i>=3){ const w=c.measureText(s.replace(/_/g,'')).width; c.strokeStyle='#dc2626'; c.lineWidth=2.4; c.strokeRect(70,58+i*56-20,w+20,40); } }); }''',
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
