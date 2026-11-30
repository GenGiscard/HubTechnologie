# Méthode 1 — Tenir sa copie (d'après les conseils du jury 2025)
from gen import fr, vec, cadre, note, fbloc, etapes, svg

M_ANATOMIE = r'''{W:960,H:540,phases:[
 {t:"1. Le numéro de la question, exactement comme dans le sujet.",d:3},
 {t:"2. L’isolement et les hypothèses, écrits en toutes lettres.",d:3.5},
 {t:"3. Le théorème choisi, puis le bilan des puissances avec leurs signes.",d:4},
 {t:"4. Le résultat littéral, encadré.",d:3.5},
 {t:"5. L’application numérique avec les unités, encadrée.",d:3.5},
 {t:"6. Une phrase de conclusion par rapport au cahier des charges.",d:4}],
 draw(c,ph,p,T){ const D=K.D; c.fillStyle='#fff'; c.fillRect(0,0,960,540); for(let y=40;y<540;y+=34){ c.strokeStyle='#dbeafe'; c.lineWidth=1; c.beginPath(); c.moveTo(0,y); c.lineTo(960,y); c.stroke(); } c.strokeStyle='#fca5a5'; c.lineWidth=2; c.beginPath(); c.moveTo(90,0); c.lineTo(90,540); c.stroke();
  const L=[['Question 39 et 41',0,'#dc2626',true],['On isole Σ ; R1 galiléen ; liaisons parfaites.',1,'#1e3a8a'],['TEC : dEc/dt = P_res + P_pes + P_mot (P_res < 0, P_pes < 0)',2,'#1e3a8a'],['Cm = Jeq·ω̇m + (Fmax + m4i·g)·|Kλ|·Kred',3,'#991b1b','cadre'],['Cm = 2,6e-4 × 4,2e3 + 111,8 × 0,01/40 ≈ 1,1 N·m',4,'#991b1b','cadre'],['1,1 N·m < 2,9 N·m : servomoteur apte (Id 1.5.1).',5,'#166534']];
  L.forEach(([s,k,col,st],i)=>{ if(ph<k) return; const a=ph===k?K.ease(p*1.5):1; const y=74+i*68; c.globalAlpha=a; c.font=`${st===true?'800':'600'} 21px 'Segoe Print','Bradley Hand','Comic Sans MS',cursive`; c.fillStyle=col; c.textAlign='left'; c.textBaseline='middle'; c.fillText(s,110,y); const w=c.measureText(s).width;
   if(st===true){ c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(110,y+16); c.lineTo(110+w*a,y+16); c.stroke(); }
   if(st==='cadre'){ c.strokeStyle='#dc2626'; c.lineWidth=2.4; c.strokeRect(100,y-20,(w+20)*a,40); }
   c.globalAlpha=1; });
  const tags=['numéro','hypothèses','méthode','littéral','numérique','conclusion']; D.pastille(c,tags[ph],870,40,'#2563eb',{s:14});
 }}'''

M_HOMOG = r'''{W:960,H:540,phases:[
 {t:"On écrit le résultat littéral : Cm = Jeq·ω̇m + (Fmax + m4i·g)·Kλ·Kred.",d:4},
 {t:"On remplace chaque grandeur par son unité.",d:4},
 {t:"kg·m² × rad/s² = N·m ; N × m/rad × 1 = N·m : les deux termes sont des couples.",d:5},
 {t:"Contre-exemple : Fmax·Kλ/Kred donnerait le bon type… mais 1600 fois trop grand. L’ordre de grandeur complète l’homogénéité.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  D.carte(c,90,60,780,90,'#d97706',{f:'#fffbeb'}); D.tm(c,'C_m = J_{éq}·ω̇_m + (F_{max} + m_{4i}·g)·K_λ·K_{red}',480,105,{s:26,c:'#78350f'});
  if(ph>=1){ const items=[['N·m',190],['kg·m²',330],['s⁻²',440],['N',590],['m',720],['—',800]]; items.forEach(([u,x],i)=>{ const a=K.ease(ph===1?p*6-i:1); c.globalAlpha=a; D.pastille(c,u,x,210,'#b45309',{s:18}); D.fl(c,x,170,x,192,'#b45309',2,8); c.globalAlpha=1; }); }
  if(ph>=2){ c.globalAlpha=K.ease(ph===2?p:1); D.carte(c,140,270,680,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'kg·m²·s⁻² = N·m   et   N × m = N·m  : homogène',480,305,{s:22,c:'#166534',w:900}); c.globalAlpha=1; }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,140,380,680,110,'#dc2626',{f:'#fef2f2'}); D.tm(c,'F_{max}·K_λ / K_{red} ≈ 100 × 0,01 × 40 = 40 N·m',480,418,{s:22,c:'#991b1b'}); D.t(c,'homogène, mais absurde pour un moteur de 2,9 N·m',480,460,{s:17,c:'#991b1b',w:800}); c.globalAlpha=1; }
 }}'''

M_SIGNE = r'''{W:960,H:540,phases:[
 {t:"Une puissance a un signe : motrice si > 0, résistante si < 0.",d:4},
 {t:"Force et vitesse dans le même sens : puissance motrice (le moteur sur son arbre).",d:4.5},
 {t:"Force et vitesse opposées : puissance résistante (ressorts quand le porte-lame descend).",d:4.5},
 {t:"Contrôle final : les actions résistantes doivent AUGMENTER le couple moteur nécessaire.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  const cas=[[1,'P = F · V > 0','motrice','#16a34a',1],[2,'P = F · V < 0','résistante','#dc2626',-1]];
  cas.forEach(([k,s,n,col,sg],i)=>{ if(ph<k) return; const x=120+i*400, y=160; c.fillStyle='#e2e8f0'; c.strokeStyle='#64748b'; c.lineWidth=2; D.boite(c,x,y,160,90,12); c.fill(); c.stroke();
   D.force(c,x+80,y+45,x+80+sg*0+0,y-60,col,6,'F',{ox:-26}); D.fl(c,x+200,y+45,x+200,y+45+(sg>0?-100:100),'#334155',3.5,14); D.t(c,'V',x+226,y+(sg>0?-10:110),{s:18,c:'#334155',w:900});
   D.carte(c,x-10,y+150,300,90,col,{f:'#fff',actif:true}); D.tm(c,s,x+140,y+184,{s:22,c:col}); D.t(c,n,x+140,y+220,{s:16,c:col,w:900}); });
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,140,450,680,60,'#d97706',{f:'#fffbeb',actif:true}); D.t(c,'C_m = J_éq ω̇_m + (termes résistants > 0)',480,480,{s:19,c:'#92400e',w:900}); c.globalAlpha=1; }
 }}'''

M_TEMPS = r'''{W:960,H:540,phases:[
 {t:"5 heures, sept parties indépendantes : on planifie avant d’écrire.",d:3.5},
 {t:"15 min de lecture : sujet, annexes, documents réponses.",d:3.5},
 {t:"Un créneau par partie, proportionnel au nombre de questions… et à ta force.",d:4.5},
 {t:"Garder 15 min pour la synthèse (partie 7) : seuls 10 % des candidats l’ont traitée.",d:4.5},
 {t:"Règle d’or : un créneau dépassé de 10 min, on passe à la suite.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fffbeb');
  const x0=60, W=840, y=230, h=70; const seg=[['lecture',15,'#64748b',1],['P1-2 (4 q.)',25,'#0284c7',2],['P3 (6 q.)',30,'#7c3aed',2],['P4 (11 q.)',50,'#ea580c',2],['P5 (22 q.)',90,'#2563eb',2],['P6 (14 q.)',60,'#db2777',2],['P7',15,'#16a34a',3],['relecture',15,'#94a3b8',3]];
  let x=x0; seg.forEach(([n,m,col,k])=>{ const w=m/300*W; const a=ph>=k?K.ease(ph===k?p*2:1):(ph>=1&&k===1?1:.12); c.globalAlpha=a; c.fillStyle=col; D.boite(c,x+2,y,w-4,h,10); c.fill(); c.globalAlpha=1; if(ph>=k){ if(w>70){ D.t(c,n,x+w/2,y+h/2-9,{s:13,c:'#fff',w:800}); D.t(c,m+' min',x+w/2,y+h/2+12,{s:12,c:'#fff',w:700}); } else { D.t(c,n,x+w/2,y+h+64,{s:12,c:col,w:800}); D.t(c,m+' min',x+w/2,y+h+82,{s:12,c:col,w:700}); } } x+=w; });
  for(let hh=0;hh<=5;hh++){ const xx=x0+hh*60/300*W; c.strokeStyle='#cbd5e1'; c.beginPath(); c.moveTo(xx,y+h+8); c.lineTo(xx,y+h+18); c.stroke(); D.t(c,hh+' h',xx,y+h+32,{s:13,c:'#64748b'}); }
  const tt=((T*20)%300); const xc=x0+tt/300*W; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(xc,y-20); c.lineTo(xc,y+h+10); c.stroke(); D.pastille(c,Math.floor(tt/60)+' h '+String(Math.floor(tt%60)).padStart(2,'0'),xc,y-36,'#dc2626',{s:13});
  if(ph>=4){ D.carte(c,180,420,600,70,'#d97706',{f:'#fffbeb',actif:true}); D.t(c,'+10 min sur un créneau : on passe, on reviendra',480,455,{s:18,c:'#92400e',w:900}); }
  D.t(c,'exemple de répartition (à adapter à ton profil)',480,120,{s:15,c:'#92400e',w:800});
 }}'''

COURS = {
 'sections': [
  {'id': 'attentes', 'court': 'Ce que le jury attend', 'titre': 'Ce que le jury attend d’une copie',
   'chapo': 'Repris du rapport 2025 : c’est la grille implicite de correction.',
   'html': '<div class="cols">' + ''.join(f'<div class="carte"><h4>{t}</h4><p>{d}</p></div>' for t, d in [
     ('Présentation', 'Soigner la présentation, l’orthographe, la précision des réponses et la rédaction.'),
     ('Mise en valeur', 'Encadrer les résultats.'),
     ('Homogénéité', 'Vérifier systématiquement l’homogénéité des relations et des résultats.'),
     ('Lisibilité', 'Mener les raisonnements de façon lisible et explicite, pour faire ressortir la méthode.'),
     ('Justification', 'Un résultat sans explication n’est pas valorisé.'),
     ('Temps', 'Répartir ses efforts sur l’intégralité du sujet.')]) + '</div>' + note('jury', '« Les réponses qui se limitent à l’écriture du résultat sans explication ne sont pas valorisées. » Un « 1,1 N·m » seul ne rapporte presque rien ; la ligne « TEC appliqué à Σ » rapporte déjà.') + note('info', 'règle du sujet : si tu repères une erreur d’énoncé, signale-la lisiblement, propose une correction et poursuis. Copie blanche éliminatoire ; tous les DR se rendent, même vides.')},
  {'id': 'anatomie', 'court': 'Anatomie d’une réponse', 'titre': 'L’anatomie d’une réponse complète',
   'chapo': 'Six éléments, toujours dans le même ordre : le correcteur trouve tout du premier coup d’œil.',
   'html': '<div id="anM1"></div>' + etapes(['<b>Numéro</b> identique au sujet.', '<b>Isolement et hypothèses</b> : « On isole Σ ; R<sub>1</sub> galiléen ; liaisons parfaites ».', '<b>Méthode</b> : théorème, point, direction de projection, bilan.', '<b>Littéral encadré</b> avant tout calcul.', '<b>Numérique encadré</b>, avec unité et précision raisonnable.', '<b>Conclusion</b> par rapport à l’exigence (Id …).'])},
  {'id': 'rigueur', 'court': 'Scalaires et vecteurs', 'titre': 'Rigueur mathématique : scalaire, vecteur, torseur',
   'chapo': 'Le rapport cite textuellement « scalaire = vecteur » et « énergie cinétique = vecteur ».',
   'html': etapes(['Une relation vectorielle se termine par 0⃗ ; une projection donne un scalaire.', 'Un torseur s’écrit avec son point de réduction et sa base.', 'Une énergie et une puissance sont des scalaires ; une puissance a un signe.', 'Une base tournée : vérifie tes projections pour un petit angle (sin ≈ 0, cos ≈ 1).']) + note('astuce', 'mets une flèche sur chaque vecteur, à chaque ligne. C’est fastidieux, mais c’est ce qui évite les égalités incohérentes.')},
  {'id': 'homogeneite', 'court': 'Homogénéité et signes', 'titre': 'Homogénéité et signes, en 20 secondes',
   'chapo': 'Le jury les veut systématiques. Elles attrapent aussi tes propres erreurs.',
   'html': '<div id="anM2"></div><div id="anM3"></div>' + note('astuce', 'rad est sans dimension, mais un K<sub>λ</sub> en mm/° doit être converti en m/rad avant d’entrer dans une puissance.')},
  {'id': 'temps', 'court': 'Gérer 5 heures', 'titre': 'Gérer les 5 heures',
   'chapo': 'Sept parties indépendantes : la pire stratégie est de s’enliser dans la partie 5.',
   'html': '<div id="anM4"></div>' + note('jury', '« La plupart des candidats traitent les premières questions de chaque partie. » C’est ta base de points. Ensuite, vise la partie 6 et la synthèse, peu traitées.')},
 ],
 'objectifs': '<ul><li>Rédiger une réponse complète et lisible.</li><li>Vérifier homogénéité, signes et ordre de grandeur.</li><li>Planifier les 5 heures.</li></ul>',
 'competences': '<ul><li>Communiquer une démarche scientifique.</li><li>Faire preuve d’esprit critique sur un résultat.</li></ul>',
 'questions': '<p>Toutes : la forme compte sur chacune des 58 questions et des 7 DR.</p>',
 'trace': '''<ol><li>Numéro identique au sujet.</li><li>Isolement + hypothèses.</li><li>Théorème, point, projection, bilan.</li><li>Littéral encadré.</li><li>Numérique + unité encadré, homogénéité et signe vérifiés.</li><li>Conclusion par rapport à l’exigence.</li></ol>
<p>Lire tout le sujet (15 min), planifier, ne jamais dépasser un créneau de plus de 10 min, rendre tous les DR, garder 15 min pour la synthèse.</p>''',
 'anims': {'anM1': M_ANATOMIE, 'anM2': M_HOMOG, 'anM3': M_SIGNE, 'anM4': M_TEMPS},
}

def cas(id_, q, titre, copie_candidat, question, choix, reso, modele):
    return {'id': id_, 'q': q, 'titre': titre, 'enonce': f'Voici la réponse d’un candidat :<div class="copie-modele" style="margin-top:8px">{copie_candidat}</div>', 'qcm': {'q': question, 'multi': sum(ok for _, ok in choix) > 1, 'c': choix}, 'reso': reso, 'copie': modele}

MISSIONS = [
 cas('M1', 'Q41', 'Le résultat nu', 'C<sub>m</sub> = 1,1', 'Qu’est-ce qui manque pour avoir tous les points ? (plusieurs réponses)',
     [('L’expression littérale et le calcul posé', True), ('L’unité', True), ('La comparaison au couple nominal et la conclusion', True), ('Rien, c’est juste', False)],
     '<p>Le nombre est juste, mais sans démarche, sans unité et sans conclusion, il n’est pas valorisé.</p>',
     'C<sub>m</sub> = 2,6·10⁻⁴ × 4,2·10³ + (100 + 11,8) × 0,01/40 ≈ <span class="encadre">1,1 N·m &lt; 2,9 N·m</span> : servomoteur apte.'),
 cas('M2', 'Q7', 'Scalaire égal à un vecteur', 'e·cos α − R cos β + a cos β + b sin β − L<sub>1</sub> = 0⃗', 'Quelle faute de rigueur ?',
     [('Une projection est un scalaire : elle vaut 0, pas 0⃗', True), ('Il manque un terme en sin α', False), ('Il fallait projeter sur y<sub>1</sub>', False), ('Aucune', False)],
     '<p>Le rapport cite cette faute : « scalaire = vecteur ». La relation vectorielle vaut 0⃗ ; chacune de ses projections vaut 0.</p>',
     '(1)·x⃗<sub>1</sub> : e cos α − R cos β + a cos β + b sin β − L<sub>1</sub> = 0'),
 cas('M3', 'Q36', 'Le signe oublié', 'P<sub>res</sub> = F<sub>max</sub>·λ̇ = 100 × 0,01 × 419/40 = 1,05 W', 'Quelle erreur ?',
     [('La puissance des ressorts est résistante : elle est négative pendant la fermeture', True), ('Il fallait multiplier par 40', False), ('Il faut F<sub>max</sub> = 92 N', False), ('L’unité est le joule', False)],
     '<p>Le porte-lame descend alors que les ressorts tirent vers le haut : P &lt; 0. Le jury relève les erreurs de signe des puissances motrices / résistantes.</p>',
     'P<sub>res</sub> = F<sub>max</sub>·K<sub>λ</sub>·K<sub>red</sub>·ω<sub>m</sub> avec K<sub>λ</sub> &lt; 0 ⇒ <span class="encadre">P<sub>res</sub> ≈ −1,05 W (résistante)</span>'),
 cas('M4', 'Q12', 'L’hyperstatisme sans détail', 'h = 4', 'Que réclame la question en plus ? (plusieurs réponses)',
     [('La méthode choisie (cinématique ou statique)', True), ('Le nombre d’équations et d’inconnues', True), ('Les mobilités, avec les pièces et mouvements associés', True), ('Un calcul de contrainte', False)],
     '<p>La question détaille ce qu’elle attend : le résultat seul ne rapporte presque rien.</p>',
     'E<sub>c</sub> = 12 ; n<sub>c</sub> = 10 ; m = 1 (loi E/S) + 1 (rotation de la tige sur son axe) ⇒ <span class="encadre">h = 12 − 10 + 2 = 4</span>'),
 cas('M5', 'Q10', 'La comparaison bancale', 'C<sub>T</sub> = 18 + 3,5 = 21,5 mm &lt; 42 mm : exigence non satisfaite.', 'Quelle erreur ?',
     [('L’amplitude concerne les deux lames : 2C<sub>T</sub> = 43 mm ≥ 42 mm', True), ('C<sub>R</sub> vaut 24 mm', False), ('Il faut soustraire C<sub>L</sub>', False), ('Aucune', False)],
     '<p>Lire l’exigence jusqu’au bout : « amplitude d’ouverture / fermeture » des lames, donc les deux.</p>',
     '2·C<sub>T</sub> = 43 mm ≥ 42 mm ⇒ <span class="encadre">Id 1.6.1 satisfaite</span>'),
 cas('M6', 'Q48', 'La mauvaise surface', 'E = 0,8 × 0,6 × π × 25²/4 ≈ 236 N &gt; 200 N : le vérin convient.', 'Quelle erreur ?',
     [('La coupe se fait tige rentrante : surface annulaire π(D² − d²)/4, soit 198 N', True), ('La pression est de 10 bar', False), ('Il ne faut pas de taux de charge', False), ('Aucune', False)],
     '<p>Identifier le sens d’effort utile avant d’écrire F = p·S.</p>',
     'E = 0,8 × 0,6 × π(25² − 10²)/4 ≈ <span class="encadre">198 N ≈ 200 N : limite</span>'),
 cas('M7', 'Q52', 'Les hypothèses expédiées', 'L’axe est une poutre car il est long.', 'Que faut-il écrire ? (plusieurs réponses)',
     [('Matériau homogène isotrope : OK', True), ('Ligne moyenne rectiligne : OK', True), ('Élancement limite (≈ 4)', True), ('Section non constante : NON', True)],
     '<p>« On attend un rapide énoncé des différentes hypothèses et leur vérification » : un tableau de quatre lignes suffit.</p>',
     'Tableau : hypothèse | vérifiée ? Homogène isotrope OK ; ligne moyenne OK ; élancement limite ; section constante NON.'),
 cas('M8', 'Q58', 'La synthèse oubliée', '(pas de réponse)', 'Pourquoi c’est dommage ?',
     [('Il suffit de recopier les conclusions déjà obtenues dans un tableau et de proposer deux solutions', True), ('Elle demande un calcul long', False), ('Elle n’est pas notée', False), ('Elle demande une étude nouvelle', False)],
     '<p>Seuls 10 % des candidats l’ont traitée. Elle se prépare au fil du sujet.</p>',
     'Tableau exigence | existant | évolution, puis : vérin plus puissant, vérification en fatigue de l’axe.'),
]

TP = {'titre': 'TP — Corriger des copies', 'sous': 'Huit réponses typiques sur le sujet 2025 : trouve ce qui coûte des points, puis compare avec la rédaction modèle.',
      'intro': note('info', 'chaque cas reprend une question du sujet et un défaut cité par le rapport 2025. L’objectif est la forme : ce que le correcteur doit voir.'),
      'missions': MISSIONS}

JEU_JS = r'''K.jeu.spot('jeu',{cle:'jeu-copie',titre:'Le correcteur',sous:'Jeu de méthode',regle:'Tu es correcteur. Clique les lignes qui coûtent des points (erreur, oubli d’unité, raisonnement absent…). Cliquer une ligne correcte te pénalise.',copies:[
 {titre:'Copie 1 — Partie 3',lignes:[
  {t:'Q5 — AC + CB + BD + DA = 0⃗'},
  {t:'Q6 — x2 = cos α·x1 + sin α·z1',e:'Signe faux : rotation autour de y1, x2 = cos α·x1 − sin α·z1.'},
  {t:'Q8 — λ = L2 − c sin β − d cos β − f'},
  {t:'Q9 — C_R = 18',e:'Unité absente (mm).'},
  {t:'Q10 — C_T = 21,5 mm < 42 mm : non satisfaite',e:'Amplitude = 2·C_T = 43 mm ≥ 42 mm.'}]},
 {titre:'Copie 2 — Partie 4',lignes:[
  {t:'Q11 — 5 pivots, 1 pivot glissant, 1 sphérique'},
  {t:'Q12 — h = 12 − 10 + 1 = 3',e:'Mobilité interne oubliée (rotation de la tige) : h = 4.'},
  {t:'Q16 — ajustement H7/g6',e:'Ajustement glissant : un frettage demande un serré, H7/p6.'},
  {t:'Q18 — MAP : pincement des bras du U (adhérence)'},
  {t:'Q21 — θ = 0,82/50 = 0,0164 rad ≈ 0,94°'}]},
 {titre:'Copie 3 — Partie 5',lignes:[
  {t:'Q24 — k = 4,5 × 9,81 / (2 × 25) = 0,88 N/mm'},
  {t:'Q27 — E_c2/1 = ½ B2 α̇² · y1',e:'Une énergie cinétique est un scalaire, pas un vecteur.'},
  {t:'Q34 — J_MRA = 1,5 + 1·10⁻⁴ kg·cm²',e:'Unités mélangées : 1·10⁻⁴ kg·m² = 1 kg·cm², donc 2,5 kg·cm².'},
  {t:'Q40 — ω̇m = 4000/0,1 = 40 000 rad/s²',e:'tr/min non converti : 4000 × 2π/60/0,1 ≈ 4,2·10³ rad/s².'},
  {t:'Q42 — d_c = 0,45 s ; 2,1 s entre deux coupes'}]},
 {titre:'Copie 4 — Partie 6',lignes:[
  {t:'Q44 — 2 forces : support (PN)'},
  {t:'Q47 — E = 7,36 / 36 = 0,2 N',e:'Bras en mm et couple en N·m : E = 7,36/0,036 ≈ 205 N.'},
  {t:'Q48 — S = π × 25²/4',e:'Coupe en rentrée de tige : surface annulaire.'},
  {t:'Q56 — flexion plane simple'},
  {t:'Q57 — 335 MPa < 850 MPa : ça tient.',e:'Conclusion sans coefficient de sécurité ni recul (fatigue à vérifier).'}]}]});'''
JEU = {'titre': 'Le correcteur', 'sous': 'Mets-toi à la place du jury : repère ce qui coûte des points dans quatre copies.', 'chips': ['4 copies', '20 lignes', 'Pénalité si clic à tort'], 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Tenir sa copie', 'sous': '10 questions sur les attentes du jury.', 'texte': 'Tout est tiré du sujet et du rapport 2025.', 'duree': 600, 'chips': ['10 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Une réponse limitée au résultat, sans explication…',c:['n’est pas valorisée','rapporte la moitié des points','rapporte tous les points si elle est juste','est éliminatoire'],r:0},
 {q:'La vérification d’homogénéité doit être…',c:['systématique','faite seulement en fin d’épreuve','réservée aux résultats douteux','facultative'],r:0},
 {q:'Si tu repères une erreur d’énoncé :',c:['la signaler, proposer une correction et poursuivre','t’arrêter à cette question','l’ignorer','écrire au surveillant'],r:0},
 {q:'Les documents réponses se rendent…',c:['tous, même non complétés','seulement s’ils sont remplis','sur papier libre','avec ton nom'],r:0},
 {q:'La projection d’une relation vectorielle donne :',c:['un scalaire égal à 0','le vecteur nul','un torseur','une base'],r:0},
 {q:'Une énergie cinétique est :',c:['un scalaire positif','un vecteur','un torseur','parfois négative'],r:0},
 {q:'Une puissance résistante est :',c:['négative','positive','nulle','un vecteur'],r:0},
 {q:'Le jury suggère de mettre les résultats en valeur en les…',c:['encadrant','répétant','mettant en annexe','écrivant en rouge'],r:0},
 {q:'Partie la moins traitée en 2025 :',c:['la synthèse (10 %)','la partie 1','la partie 4','la partie 5'],r:0},
 {q:'Une note de 5/20 ou moins à l’écrit est…',c:['éliminatoire','suffisante pour l’oral','sans conséquence','convertie en coefficient'],r:0}]'''}

S = {'court': 'Tenir sa copie', 'titre': 'Méthode — Tenir sa copie comme le jury l’attend', 'couleurs': ('#d97706', '#92400e', '#fef3c7'),
 'sous': 'Présentation, rigueur, homogénéité, signes, gestion du temps : tout ce que le rapport 2025 reproche aux copies, transformé en réflexes.',
 'chips': ['Conseils du rapport 2025', '8 copies à corriger', '4 animations'],
 'hero_anim': r'''(c,T)=>{ const D=K.D; c.fillStyle='#fffbeb'; c.fillRect(0,0,640,400); for(let y=30;y<400;y+=28){ c.strokeStyle='#fde68a'; c.beginPath(); c.moveTo(0,y); c.lineTo(640,y); c.stroke(); } c.strokeStyle='#fca5a5'; c.lineWidth=2; c.beginPath(); c.moveTo(60,0); c.lineTo(60,400); c.stroke();
  const L=['Question 41','On isole Σ ; liaisons parfaites','TEC appliqué à Σ :','Cm = Jeq·ω̇m + …','Cm ≈ 1,1 N·m < 2,9 N·m']; const n=Math.floor((T*.8)%7); L.forEach((s,i)=>{ if(i>n) return; c.font="600 22px 'Segoe Print','Comic Sans MS',cursive"; c.fillStyle=i===0?'#b91c1c':'#1e3a8a'; c.textAlign='left'; c.textBaseline='middle'; c.fillText(s,80,58+i*56); if(i>=3){ const w=c.measureText(s).width; c.strokeStyle='#dc2626'; c.lineWidth=2; c.strokeRect(72,58+i*56-20,w+16,40); } }); }''',
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
