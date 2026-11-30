# Partie 3 — Cinématique des lames : fermetures géométriques et courses
from gen import fr, vec, cadre, note, fbloc, etapes, svg

# schéma plan commun : A (axe de la came), C (centre de l'excentrique), B (contact), D (pivot du levier), E, F
B_FERM = r'''{W:960,H:540,phases:[
 {t:"Chaîne fermée (S1)-(S2)-(S3)-(S1) : bâti, arbre à cames, levier supérieur.",d:4},
 {t:"On part de A et on suit les solides : A → C (dans S2), C → B (contact), B → D (dans S3)…",d:5},
 {t:"… et D → A (dans S1) pour revenir au point de départ.",d:3.5},
 {t:"Le polygone se referme : AC + CB + BD + DA = 0 (relation VECTORIELLE).",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff'); D.grille(c,30);
  const al=.6+Math.sin(T*.6)*.25; const A=[230,360], e=60, R=95; const C=[A[0]+e*Math.cos(al),A[1]+e*Math.sin(al)];
  const Dp=[560,150]; // pivot du levier
  // point B : contact sur le cercle de centre C, direction vers D décalée
  const ang=Math.atan2(Dp[1]-C[1],Dp[0]-C[0])-.35; const B=[C[0]+R*Math.cos(ang),C[1]+R*Math.sin(ang)];
  { const gr=c.createRadialGradient(C[0]-30,C[1]-30,4,C[0],C[1],R*1.1); gr.addColorStop(0,'#eff6ff'); gr.addColorStop(1,'#bfdbfe'); c.fillStyle=gr; } c.strokeStyle='#2563eb'; c.lineWidth=2.5; c.beginPath(); c.arc(C[0],C[1],R,0,7); c.fill(); c.stroke();
  D.t(c,'S2 (came)',C[0]-20,C[1]+R+22,{s:14,c:'#1d4ed8',w:800});
  c.strokeStyle='#d97706'; c.lineWidth=14; c.lineCap='round'; c.beginPath(); c.moveTo(B[0],B[1]); c.lineTo(Dp[0],Dp[1]); c.lineTo(Dp[0]+110,Dp[1]+40); c.stroke(); c.lineCap='butt'; D.t(c,'S3 (levier)',Dp[0]+70,Dp[1]+70,{s:14,c:'#b45309',w:800});
  D.bati(c,A[0]-30,A[1]+22,60); D.bati(c,Dp[0]-30,Dp[1]+22,60);
  [[A,'A'],[C,'C'],[B,'B'],[Dp,'D']].forEach(([P,n])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.arc(P[0],P[1],7,0,7); c.fill(); c.stroke(); D.tm(c,n,P[0]-18,P[1]-18,{s:19}); });
  const V=[[A,C,'#7c3aed','AC = e·x_2'],[C,B,'#db2777','CB = −R·x_3'],[B,Dp,'#ea580c','BD = a·x_3 + b·z_3'],[Dp,A,'#0f766e','DA = −L_1·x_1 − L_2·z_1']];
  const n=ph===0?0:(ph===1?Math.min(3,1+Math.floor(p*3)):(4));
  V.forEach(([P,Q,col,lab],i)=>{ if(i>=n) return; D.fl(c,P[0],P[1],Q[0],Q[1],col,4,16); D.carte(c,700,60+i*64,240,50,col,{f:'#fff'}); c.strokeStyle=col; c.lineWidth=4; c.beginPath(); c.moveTo(716,85+i*64); c.lineTo(746,85+i*64); c.stroke(); D.tm(c,lab,840,85+i*64,{s:16,c:col}); });
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,600,400,340,80,'#7c3aed',{f:'#f5f3ff',actif:true}); D.tm(c,'AC + CB + BD + DA = 0⃗',770,440,{s:24,c:'#4c1d95'}); c.globalAlpha=1; }
 }}'''

B_BASE = r'''{W:960,H:540,phases:[
 {t:"Base b1 : x1 vers la droite, z1 vers le haut, y1 entre dans l’écran (trièdre direct).",d:4.5},
 {t:"Rotation α autour de y1 : vue depuis l’écran, elle tourne dans le sens horaire.",d:4.5},
 {t:"On projette x2 : cos α sur x1, et « vers le bas » donc −sin α sur z1.",d:5},
 {t:"De même z2 = sin α·x1 + cos α·z1. Même chose avec β pour x3 et z3.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  const O=[300,300], L=190; const a=ph>=1?.55*K.ease(ph===1?p:1):0;
  D.fl(c,O[0],O[1],O[0]+L,O[1],'#334155',2.4,13); D.tm(c,'x_1',O[0]+L+22,O[1],{s:20}); D.fl(c,O[0],O[1],O[0],O[1]-L,'#334155',2.4,13); D.tm(c,'z_1',O[0],O[1]-L-20,{s:20});
  c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.arc(O[0],O[1],12,0,7); c.stroke(); c.beginPath(); c.moveTo(O[0]-8,O[1]-8); c.lineTo(O[0]+8,O[1]+8); c.moveTo(O[0]+8,O[1]-8); c.lineTo(O[0]-8,O[1]+8); c.stroke(); D.tm(c,'y_1',O[0]-30,O[1]+28,{s:18});
  if(ph>=1){ const x2=[O[0]+L*Math.cos(a),O[1]+L*Math.sin(a)], z2=[O[0]+L*Math.sin(a),O[1]-L*Math.cos(a)];
   D.fl(c,O[0],O[1],x2[0],x2[1],'#7c3aed',3,14); D.tm(c,'x_2',x2[0]+22,x2[1]+8,{s:20,c:'#7c3aed'}); D.fl(c,O[0],O[1],z2[0],z2[1],'#7c3aed',3,14); D.tm(c,'z_2',z2[0]+18,z2[1]-12,{s:20,c:'#7c3aed'});
   c.strokeStyle='#db2777'; c.lineWidth=2; c.beginPath(); c.arc(O[0],O[1],90,0,a); c.stroke(); D.tm(c,'α',O[0]+104,O[1]+26,{s:20,c:'#db2777'}); c.beginPath(); c.arc(O[0],O[1],110,-Math.PI/2,-Math.PI/2+a); c.stroke(); D.tm(c,'α',O[0]+40,O[1]-124,{s:20,c:'#db2777'});
   if(ph>=2){ c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(x2[0],x2[1]); c.lineTo(x2[0],O[1]); c.moveTo(x2[0],x2[1]); c.lineTo(O[0],x2[1]); c.stroke(); c.setLineDash([]);
    D.pastille(c,'cos α',(O[0]+x2[0])/2,O[1]+28,'#2563eb',{s:14}); D.pastille(c,'−sin α',O[0]-46,x2[1],'#dc2626',{s:14}); } }
  if(ph>=2){ D.carte(c,560,90,370,84,'#7c3aed',{f:'#f5f3ff',actif:ph===2}); D.tm(c,'x_2 = cos α·x_1 − sin α·z_1',745,132,{s:21,c:'#4c1d95'}); }
  if(ph>=3){ D.carte(c,560,190,370,84,'#7c3aed',{f:'#f5f3ff',actif:true}); D.tm(c,'z_2 = sin α·x_1 + cos α·z_1',745,232,{s:21,c:'#4c1d95'});
   D.carte(c,560,300,370,130,'#ea580c',{f:'#fff7ed'}); D.tm(c,'x_3 = cos β·x_1 − sin β·z_1',745,340,{s:20,c:'#9a3412'}); D.tm(c,'z_3 = sin β·x_1 + cos β·z_1',745,390,{s:20,c:'#9a3412'}); }
 }}'''

B_PROJ = r'''{W:960,H:560,phases:[
 {t:"On remplace chaque vecteur par son expression : e·x2 − R·x3 + a·x3 + b·z3 − L1·x1 − L2·z1 = 0.",d:5},
 {t:"Projection sur x1 : on fait le produit scalaire de chaque terme par x1.",d:5},
 {t:"Projection sur z1 : idem avec z1. Deux équations SCALAIRES.",d:5},
 {t:"On regroupe : A = a − R et B = b.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  D.carte(c,40,30,880,70,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'e·x_2 − R·x_3 + a·x_3 + b·z_3 − L_1·x_1 − L_2·z_1 = 0⃗',480,65,{s:22,c:'#4c1d95'});
  const T1=[['x_2·x_1 = cos α','x_3·x_1 = cos β','z_3·x_1 = sin β'],['x_2·z_1 = −sin α','x_3·z_1 = −sin β','z_3·z_1 = cos β']];
  if(ph>=1){ D.carte(c,40,130,420,190,'#2563eb',{f:'#eff6ff',actif:ph===1}); D.t(c,'· x_1',250,156,{s:16,c:'#1d4ed8',w:900}); T1[0].forEach((s,i)=>D.tm(c,s,250,192+i*30,{s:17,c:'#1e3a8a'})); D.tm(c,'e cos α − R cos β + a cos β + b sin β − L_1 = 0',250,296,{s:15,c:'#1e3a8a'}); }
  if(ph>=2){ D.carte(c,500,130,420,190,'#db2777',{f:'#fdf2f8',actif:ph===2}); D.t(c,'· z_1',710,156,{s:16,c:'#be185d',w:900}); T1[1].forEach((s,i)=>D.tm(c,s,710,192+i*30,{s:17,c:'#831843'})); D.tm(c,'−e sin α + R sin β − a sin β + b cos β − L_2 = 0',710,296,{s:15,c:'#831843'}); }
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,120,350,720,170,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'(a − R)·cos β + b·sin β = L_1 − e·cos α',480,392,{s:21,c:'#14532d'}); D.tm(c,'−(a − R)·sin β + b·cos β = L_2 + e·sin α',480,436,{s:21,c:'#14532d'}); D.tm(c,'A = a − R      B = b',480,486,{s:24,c:'#166534'}); c.globalAlpha=1; }
 }}'''

B_LAMBDA = r'''{W:960,H:540,phases:[
 {t:"Deuxième chaîne fermée : (S1)-(S3)-(S4)-(S1), bâti, levier, porte-lame.",d:4},
 {t:"AD + DE + EF + FA = 0, avec FA = −L3·x1 − λ·z1.",d:4.5},
 {t:"On projette sur z1 : L2 − c sin β − d cos β − f − λ = 0.",d:4.5},
 {t:"λ = L2 − c sin β − d cos β − f : quand le levier tourne, le porte-lame descend.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff'); D.grille(c,30);
  const be=(ph===3?.15*Math.sin(T*1.4):0.05); const A=[160,430], Dp=[300,140];
  const rot=(v,t)=>[v[0]*Math.cos(t)-v[1]*Math.sin(t),v[0]*Math.sin(t)+v[1]*Math.cos(t)];
  const DE=rot([260,60],be); const E=[Dp[0]+DE[0],Dp[1]+DE[1]];
  c.strokeStyle='#d97706'; c.lineWidth=14; c.lineCap='round'; c.beginPath(); c.moveTo(Dp[0]-60,Dp[1]+70); c.lineTo(Dp[0],Dp[1]); c.lineTo(E[0],E[1]); c.stroke(); c.lineCap='butt';
  const F=[E[0]+30,E[1]+80]; c.fillStyle=SUP.lin(c,0,E[1]+8,0,E[1]+98,[[0,'#99f6e4'],[1,'#14b8a6']]); c.strokeStyle='#0d9488'; c.lineWidth=2; D.boite(c,F[0]-80,E[1]+8,170,90,10); c.fill(); c.stroke(); D.t(c,'S4 (porte-lame)',F[0],E[1]+110,{s:14,c:'#0f766e',w:800});
  c.fillStyle='#94a3b8'; c.fillRect(F[0]+100,120,10,380);
  D.bati(c,A[0]-30,A[1]+16,60); D.bati(c,Dp[0]-30,Dp[1]+22,60);
  [[A,'A'],[Dp,'D'],[E,'E'],[F,'F']].forEach(([P,n])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.arc(P[0],P[1],7,0,7); c.fill(); c.stroke(); D.tm(c,n,P[0]-18,P[1]-18,{s:19}); });
  if(ph>=1){ const V=[[A,Dp,'#0f766e','AD'],[Dp,E,'#ea580c','DE'],[E,F,'#db2777','EF'],[F,A,'#7c3aed','FA']]; V.forEach(([P,Q,col,l])=>{ D.fl(c,P[0],P[1],Q[0],Q[1],col,3.5,15); D.pastille(c,l,(P[0]+Q[0])/2+16,(P[1]+Q[1])/2+18,col,{s:13}); }); }
  if(ph>=2){ D.carte(c,620,60,310,110,'#db2777',{f:'#fdf2f8',actif:ph===2}); D.t(c,'projection sur z1',775,86,{s:14,c:'#be185d',w:800}); D.tm(c,'L_2 − c sin β − d cos β',775,118,{s:18,c:'#831843'}); D.tm(c,'− f − λ = 0',775,148,{s:18,c:'#831843'}); }
  if(ph>=3){ D.carte(c,620,200,310,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'λ = L_2 − c sin β − d cos β − f',775,236,{s:18,c:'#14532d'}); D.cote(c,F[0]+150,A[1],F[0]+150,F[1],'λ','#7c3aed'); }
 }}'''

B_COURSE = r'''{W:960,H:540,phases:[
 {t:"DR3 : écartement λ de la lame en fonction de α. Phase rapide : 35° → 180°.",d:4},
 {t:"On lit λ(35°) ≈ 24 mm et λ(180°) ≈ 6 mm.",d:4.5},
 {t:"Course rapide : CR = 24 − 6 ≈ 18 mm.",d:4},
 {t:"CT = CR + CL = 18 + 3,5 = 21,5 mm. Les deux lames bougent : 2CT = 43 mm ≥ 42 mm.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  const x0=90,y0=470,W=560,H=380, X=a=>x0+W*a/200, Y=l=>y0-H*l/30;
  c.fillStyle='rgba(100,116,139,.18)'; c.fillRect(X(0),Y(30),X(35)-X(0),H);
  for(let a=0;a<=200;a+=20){ c.strokeStyle='#e2e8f0'; c.lineWidth=1; c.beginPath(); c.moveTo(X(a),Y(0)); c.lineTo(X(a),Y(30)); c.stroke(); D.t(c,String(a),X(a),y0+18,{s:12,c:'#64748b'}); }
  for(let l=0;l<=30;l+=5){ c.beginPath(); c.moveTo(X(0),Y(l)); c.lineTo(X(200),Y(l)); c.stroke(); D.t(c,String(l),x0-18,Y(l),{s:12,c:'#64748b'}); }
  D.fl(c,x0,y0,x0+W+24,y0,'#334155',2,10); D.fl(c,x0,y0,x0,y0-H-24,'#334155',2,10); D.t(c,'α (°)',x0+W+20,y0+26,{s:14,w:800}); D.t(c,'λ (mm)',x0+36,y0-H-20,{s:14,w:800});
  const k=ph===0?K.ease(p):1; c.strokeStyle='#2563eb'; c.lineWidth=3.5; c.beginPath(); for(let a=0;a<=180*k;a+=2){ const y=Y(SUP.lambda(a)); a?c.lineTo(X(a),y):c.moveTo(X(a),y); } c.stroke();
  if(ph>=1){ [[35,'#16a34a'],[180,'#dc2626']].forEach(([a,col])=>{ const l=SUP.lambda(a); c.setLineDash([5,5]); c.strokeStyle=col; c.lineWidth=1.8; c.beginPath(); c.moveTo(X(a),y0); c.lineTo(X(a),Y(l)); c.lineTo(x0,Y(l)); c.stroke(); c.setLineDash([]); c.fillStyle=col; c.beginPath(); c.arc(X(a),Y(l),6,0,7); c.fill(); D.pastille(c,'λ ≈ '+Math.round(l)+' mm',X(a)+(a<100?70:-6),Y(l)-24,col,{s:13}); }); }
  if(ph>=2){ D.cote(c,X(196),Y(SUP.lambda(35)),X(196),Y(SUP.lambda(180)),'','#7c3aed'); D.pastille(c,'CR ≈ 18 mm',X(196)-10,(Y(24.3)+Y(5.8))/2,'#7c3aed',{s:15}); }
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,690,120,250,250,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'CT = CR + CL',815,160,{s:19,c:'#14532d'}); D.tm(c,'= 18 + 3,5',815,196,{s:19,c:'#14532d'}); D.tm(c,'= 21,5 mm',815,232,{s:21,c:'#14532d'}); D.tm(c,'2·CT = 43 mm',815,286,{s:21,c:'#166534'}); D.t(c,'≥ 42 mm : Id 1.6.1 OK',815,330,{s:16,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#1e1b4b','#4c1d95'); const A=[200,250],e=40,R=70, al=T*.9; const C=[A[0]+e*Math.cos(al),A[1]+e*Math.sin(al)];
 c.fillStyle='rgba(196,181,253,.25)'; c.strokeStyle='#c4b5fd'; c.lineWidth=2.5; c.beginPath(); c.arc(C[0],C[1],R,0,7); c.fill(); c.stroke();
 const Dp=[470,110]; const ang=Math.atan2(Dp[1]-C[1],Dp[0]-C[0])-.35; const B=[C[0]+R*Math.cos(ang),C[1]+R*Math.sin(ang)];
 const V=[[A,C,'#f0abfc'],[C,B,'#f9a8d4'],[B,Dp,'#fdba74'],[Dp,A,'#5eead4']]; V.forEach(([P,Q,col])=>D.fl(c,P[0],P[1],Q[0],Q[1],col,3.5,15));
 [[A,'A'],[C,'C'],[B,'B'],[Dp,'D']].forEach(([P,n])=>{ c.fillStyle='#fff'; c.beginPath(); c.arc(P[0],P[1],6,0,7); c.fill(); D.tm(c,n,P[0]-16,P[1]-16,{s:18,c:'#ede9fe'}); });
 D.tm(c,'Σ = 0⃗',520,330,{s:30,c:'#ede9fe'}); }'''

COURS = {
 'sections': [
  {'id': 'modele', 'court': 'Le modèle', 'titre': 'Le modèle cinématique (Annexes E et F)',
   'chapo': 'Quatre solides : bâti S1, arbre à cames S2, levier supérieur S3, porte-lame supérieur S4.',
   'html': '<div id="anB1"></div>' + etapes(['S2 : pivot d’axe (A, y<sub>1</sub>), angle α = (x<sub>1</sub>, x<sub>2</sub>).', 'S3 : pivot d’axe (D, y<sub>1</sub>), angle β = (x<sub>1</sub>, x<sub>3</sub>).', 'S4 : glissière de direction z<sub>1</sub>, position λ = AF·z<sub>1</sub>.', 'Contacts : sphère-plan en B (normale x<sub>3</sub>) et en E (normale z<sub>1</sub>).']) + note('info', 'phase rapide : 35° &lt; α ≤ 180°, contact sur le profil circulaire de centre C (AC = e·x<sub>2</sub>, BC = R·x<sub>3</sub>). Phase lente : 180° &lt; α ≤ 340°, profil en spirale.')},
  {'id': 'base', 'court': 'Changements de base', 'titre': 'Exprimer x₂, z₂, x₃, z₃ dans b₁ (Q6)',
   'chapo': 'Une figure plane, deux projections : cos de l’angle sur l’axe « proche », sin sur l’axe « éloigné », avec le bon signe.',
   'html': '<div id="anB2"></div>' + fbloc(f'x<sub>2</sub> = cos α·x<sub>1</sub> − sin α·z<sub>1</sub>     z<sub>2</sub> = sin α·x<sub>1</sub> + cos α·z<sub>1</sub>', 'Rotation α autour de y₁') + fbloc(f'x<sub>3</sub> = cos β·x<sub>1</sub> − sin β·z<sub>1</sub>     z<sub>3</sub> = sin β·x<sub>1</sub> + cos β·z<sub>1</sub>', 'Rotation β autour de y₁') + note('piege', 'autour de y, le signe « − » est sur la composante z de x<sub>2</sub> (et pas sur la composante x de z<sub>2</sub> comme autour de z). Vérifie sur la figure : pour α petit, x<sub>2</sub> doit pencher vers −z<sub>1</sub>.')},
  {'id': 'fermeture', 'court': 'Fermeture géométrique', 'titre': 'Écrire la fermeture géométrique (Q5, Q7)',
   'chapo': 'On fait le tour de la boucle en passant d’un solide à l’autre par les points de liaison.',
   'html': '<div id="anB3"></div>' + fbloc(f'{vec("AC")} + {vec("CB")} + {vec("BD")} + {vec("DA")} = {vec("0")}', 'Q5') + '<div id="anB4"></div>' + fbloc(f'A·cos β + B·sin β = L<sub>1</sub> − e·cos α   ;   −A·sin β + B·cos β = L<sub>2</sub> + e·sin α   avec   {cadre("A = a − R ; B = b")}', 'Q7') + note('jury', 'le rapport déplore des « scalaire = vecteur ». Une relation vectorielle se termine par le vecteur nul 0⃗ ; une projection donne un scalaire égal à 0.')},
  {'id': 'lambda', 'court': 'Écartement λ(β)', 'titre': 'Écartement de la lame λ(β) (Q8)',
   'chapo': 'Même méthode sur la seconde boucle : on ne garde que la projection utile, sur z₁.',
   'html': '<div id="anB5"></div>' + fbloc(f'{vec("AD")} + {vec("DE")} + {vec("EF")} + {vec("FA")} = {vec("0")}  ⇒  {cadre("λ = L<sub>2</sub> − c·sin β − d·cos β − f")}', 'Q8') + note('astuce', 'la projection sur x<sub>1</sub> donne μ (glissement du contact en E) : inutile ici. Dis-le en une ligne, cela montre que tu as compris.')},
  {'id': 'courses', 'court': 'Courses', 'titre': 'Course des lames et exigence Id 1.6.1 (Q9, Q10)',
   'chapo': 'Lecture graphique soignée, puis un calcul d’une ligne et une conclusion chiffrée.',
   'html': '<div id="anB6"></div>' + fbloc(f'C<sub>R</sub> = λ(35°) − λ(180°) ≈ 24,3 − 5,8 ≈ 18 mm   C<sub>T</sub> = C<sub>R</sub> + C<sub>L</sub> = 21,5 mm   {cadre("2·C<sub>T</sub> = 43 mm ≥ 42 mm")}', 'Q9 et Q10') + note('piege', 'l’amplitude d’ouverture concerne les DEUX lames : la lame inférieure a la même course par symétrie. Comparer C<sub>T</sub> = 21,5 mm à 42 mm conduit à une conclusion fausse.')},
 ],
 'objectifs': '<ul><li>Écrire une fermeture géométrique.</li><li>Projeter une relation vectorielle dans une base.</li><li>Établir une loi entrée-sortie.</li><li>Exploiter une courbe pour vérifier une exigence.</li></ul>',
 'competences': '<ul><li>Cinématique des mécanismes (lois entrée-sortie).</li><li>Outils mathématiques : bases, trigonométrie.</li><li>Lecture graphique et confrontation au cahier des charges.</li></ul>',
 'questions': '<p>Q5 à Q10. Partie 3 traitée par <b>70 %</b> des candidats ; le jury pointe un manque de rigueur sur les projections.</p>',
 'trace': '''<ul><li>Fermeture géométrique : somme des vecteurs d’une boucle = 0⃗ (on passe par les points de liaison).</li>
<li>Rotation d’angle θ autour de y : x’ = cos θ·x − sin θ·z ; z’ = sin θ·x + cos θ·z.</li>
<li>Projection : produit scalaire par chaque vecteur de base → autant d’équations scalaires que d’axes utiles.</li>
<li>Amplitude d’ouverture : additionner les courses des deux lames.</li></ul>
<p><b>Valeurs du sujet :</b> A = a − R ; B = b ; λ = L<sub>2</sub> − c sin β − d cos β − f ; C<sub>R</sub> = 18 mm ; C<sub>T</sub> = 21,5 mm ; 2C<sub>T</sub> = 43 mm ≥ 42 mm.</p>''',
 'anims': {'anB1': B_FERM, 'anB2': B_BASE, 'anB3': B_FERM, 'anB4': B_PROJ, 'anB5': B_LAMBDA, 'anB6': B_COURSE},
}

MISSIONS = [
 {'id': 'B1', 'fig': (B_FERM, 0, 'Annexes E et F : bâti, came, levier'), 'q': 'Q5', 'titre': 'Fermeture géométrique de (S1)-(S2)-(S3)-(S1)', 'pts': .5,
  'enonce': 'Exprimer la relation vectorielle entre les vecteurs AC, CB, BD et DA.',
  'qcm': {'q': 'Relation correcte :', 'c': [('AC + CB + BD + DA = 0⃗', True), ('AC + CB + BD + DA = 0', False), ('AC + BC + BD + DA = 0⃗', False), ('AC + CB = BD + DA', False)]},
  'mini_titre': 'faire le tour de la boucle', 'mini': '<div id="mB1"></div>',
  'reso': etapes(['On part de A (sur S1 et S2), on va à C (dans S2), puis B (contact S2/S3), puis D (pivot S3/S1), et on revient en A (dans S1).', 'Boucle fermée : la somme est le vecteur nul.']),
  'copie': '<span class="encadre">AC⃗ + CB⃗ + BD⃗ + DA⃗ = 0⃗</span>'},
 {'id': 'B2', 'fig': (B_BASE, 0, 'Base b1, y1 entrant dans la figure'), 'q': 'Q6', 'titre': 'x₂, z₂, x₃, z₃ dans la base b₁', 'pts': 1,
  'enonce': 'À partir des figures planes de l’Annexe E, exprimer x<sub>2</sub>, x<sub>3</sub>, z<sub>2</sub> et z<sub>3</sub> dans b<sub>1</sub>. Vérification numérique : pour α = 30°, donne les composantes de x<sub>2</sub>.',
  'qcm': {'q': 'Expressions correctes (plusieurs réponses) :', 'multi': True, 'c': [('x<sub>2</sub> = cos α·x<sub>1</sub> − sin α·z<sub>1</sub>', True), ('z<sub>2</sub> = sin α·x<sub>1</sub> + cos α·z<sub>1</sub>', True), ('x<sub>3</sub> = cos β·x<sub>1</sub> − sin β·z<sub>1</sub>', True), ('z<sub>3</sub> = −sin β·x<sub>1</sub> + cos β·z<sub>1</sub>', False), ('x<sub>2</sub> = cos α·x<sub>1</sub> + sin α·y<sub>1</sub>', False)]},
  'champs': [('composante de x₂ sur x₁', 0.866, '', .01), ('composante de x₂ sur z₁', -0.5, '', .01)],
  'mini_titre': 'figure plane de rotation autour de y', 'mini': '<div id="mB2"></div>',
  'reso': etapes(['Trièdre direct (x<sub>1</sub>, y<sub>1</sub>, z<sub>1</sub>) avec x<sub>1</sub> à droite et z<sub>1</sub> en haut : y<sub>1</sub> entre dans la figure.', 'Rotation α positive autour de y<sub>1</sub> : x<sub>2</sub> descend vers −z<sub>1</sub>.', 'x<sub>2</sub> = cos α·x<sub>1</sub> − sin α·z<sub>1</sub> ; z<sub>2</sub> = sin α·x<sub>1</sub> + cos α·z<sub>1</sub> ; idem avec β.', 'α = 30° : x<sub>2</sub> = 0,866·x<sub>1</sub> − 0,5·z<sub>1</sub>.']),
  'copie': 'x⃗<sub>2</sub> = cos α·x⃗<sub>1</sub> − sin α·z⃗<sub>1</sub> ; z⃗<sub>2</sub> = sin α·x⃗<sub>1</sub> + cos α·z⃗<sub>1</sub><br>x⃗<sub>3</sub> = cos β·x⃗<sub>1</sub> − sin β·z⃗<sub>1</sub> ; z⃗<sub>3</sub> = sin β·x⃗<sub>1</sub> + cos β·z⃗<sub>1</sub>'},
 {'id': 'B3', 'fig': (B_BASE, 1, 'Rotation d’angle α autour de y1'), 'q': 'Q7', 'titre': 'Système scalaire : identifier A et B', 'pts': 1.5,
  'enonce': 'Projeter la relation de Q5 sur x<sub>1</sub> et z<sub>1</sub> pour obtenir A·cos β + B·sin β = L<sub>1</sub> − e cos α et −A·sin β + B·cos β = L<sub>2</sub> + e sin α. Exprimer A et B.',
  'donnees': ['AC = e·x₂', 'BC = R·x₃', 'BD = a·x₃ + b·z₃', 'AD = L₁·x₁ + L₂·z₁'],
  'qcm': {'q': 'A et B valent :', 'c': [('A = a − R ; B = b', True), ('A = a + R ; B = b', False), ('A = a ; B = b − R', False), ('A = R − a ; B = −b', False)]},
  'mini_titre': 'projeter terme à terme', 'mini': '<div id="mB3"></div>',
  'reso': etapes(['CB = −BC = −R·x<sub>3</sub> (piège du sens).', 'Sur x<sub>1</sub> : e cos α − R cos β + a cos β + b sin β − L<sub>1</sub> = 0.', 'Sur z<sub>1</sub> : −e sin α + R sin β − a sin β + b cos β − L<sub>2</sub> = 0.', 'Par identification : A = a − R, B = b.']),
  'copie': 'e·x⃗<sub>2</sub> − R·x⃗<sub>3</sub> + a·x⃗<sub>3</sub> + b·z⃗<sub>3</sub> − L<sub>1</sub>·x⃗<sub>1</sub> − L<sub>2</sub>·z⃗<sub>1</sub> = 0⃗<br>·x⃗<sub>1</sub> : (a−R)cos β + b sin β = L<sub>1</sub> − e cos α<br>·z⃗<sub>1</sub> : −(a−R)sin β + b cos β = L<sub>2</sub> + e sin α<br><span class="encadre">A = a − R ; B = b</span>'},
 {'id': 'B4', 'fig': (B_LAMBDA, 0, 'Chaîne (S1)-(S3)-(S4)-(S1)'), 'q': 'Q8', 'titre': 'Écartement λ en fonction de β', 'pts': 1,
  'enonce': 'Par la fermeture géométrique (S1)-(S3)-(S4)-(S1), exprimer λ en fonction de β et de L<sub>2</sub>, c, d, f.',
  'donnees': ['DE = c·x₃ − d·z₃', 'EF = μ·x₁ − f·z₁', 'AF = L₃·x₁ + λ·z₁'],
  'qcm': {'q': 'λ = ?', 'c': [('L<sub>2</sub> − c·sin β − d·cos β − f', True), ('L<sub>2</sub> + c·sin β − d·cos β − f', False), ('L<sub>2</sub> − c·cos β − d·sin β − f', False), ('L<sub>1</sub> + c·cos β − d·sin β + μ', False)]},
  'mini_titre': 'deuxième boucle', 'mini': '<div id="mB4"></div>',
  'reso': etapes(['AD + DE + EF + FA = 0⃗.', 'Sur z<sub>1</sub> : L<sub>2</sub> + c(x<sub>3</sub>·z<sub>1</sub>) − d(z<sub>3</sub>·z<sub>1</sub>) − f − λ = 0.', 'x<sub>3</sub>·z<sub>1</sub> = −sin β ; z<sub>3</sub>·z<sub>1</sub> = cos β ⇒ λ = L<sub>2</sub> − c sin β − d cos β − f.']),
  'copie': 'AD⃗ + DE⃗ + EF⃗ + FA⃗ = 0⃗ ; projection sur z⃗<sub>1</sub> : L<sub>2</sub> − c sin β − d cos β − f − λ = 0<br><span class="encadre">λ = L<sub>2</sub> − c·sin β − d·cos β − f</span>'},
 {'id': 'B5', 'fig': (B_COURSE, 0, 'DR3 : écartement λ(α)'), 'q': 'Q9', 'titre': 'Course rapide C_R (DR3)', 'pts': .5,
  'enonce': 'À partir du DR3, déterminer la course C<sub>R</sub> de la lame supérieure pendant la phase de déplacement rapide (35° → 180°).',
  'donnees': ['λ(35°) lu ≈ 24,3 mm', 'λ(180°) lu ≈ 5,8 mm'],
  'champs': [('C_R', 18, 'mm', .05)],
  'mini_titre': 'lecture graphique', 'mini': '<div id="mB5"></div>',
  'reso': etapes(['Lire λ en α = 35° : environ 24,3 mm.', 'Lire λ en α = 180° : environ 5,8 mm.', 'C<sub>R</sub> = 24,3 − 5,8 ≈ 18 mm (corrigé : 18 mm).']),
  'copie': 'Sur le DR3, tracer les deux lectures en pointillés. C<sub>R</sub> = λ(35°) − λ(180°) ≈ 24,3 − 5,8 ⇒ <span class="encadre">C<sub>R</sub> ≈ 18 mm</span>'},
 {'id': 'B6', 'fig': (B_COURSE, 2, 'Course pendant la phase rapide'), 'q': 'Q10', 'titre': 'Course totale et exigence Id 1.6.1', 'pts': 1,
  'enonce': 'Avec C<sub>L</sub> = 3,5 mm (phase lente) et une lame inférieure de même course, calculer C<sub>T</sub> puis l’amplitude d’ouverture et conclure (Id 1.6.1 : 42 mm minimum).',
  'champs': [('C_T', 21.5, 'mm', .02), ('amplitude d’ouverture 2·C_T', 43, 'mm', .02)],
  'qcm': {'q': 'Conclusion :', 'c': [('43 mm ≥ 42 mm : exigence satisfaite', True), ('21,5 mm &lt; 42 mm : exigence non satisfaite', False), ('18 mm &lt; 42 mm : exigence non satisfaite', False)]},
  'reso': etapes(['C<sub>T</sub> = C<sub>R</sub> + C<sub>L</sub> = 18 + 3,5 = 21,5 mm.', 'Les deux lames s’écartent de C<sub>T</sub> chacune : amplitude = 2C<sub>T</sub> = 43 mm.', '43 mm ≥ 42 mm : Id 1.6.1 satisfaite (marge 1 mm).']),
  'copie': 'C<sub>T</sub> = 18 + 3,5 = 21,5 mm ; amplitude = 2·C<sub>T</sub> = 43 mm ≥ 42 mm ⇒ <span class="encadre">Id 1.6.1 satisfaite</span>'},
]

TP = {'titre': 'TP — Partie 3, question par question', 'sous': 'Deux fermetures géométriques, des projections propres et une lecture de courbe : les six questions du sujet.',
      'intro': note('info', 'la partie 3 rapporte beaucoup pour peu de calcul, à condition de projeter sans erreur de signe. Fais toujours la figure plane à côté.'),
      'missions': MISSIONS, 'anims': {'mB1': B_FERM, 'mB2': B_BASE, 'mB3': B_PROJ, 'mB4': B_LAMBDA, 'mB5': B_COURSE}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-b';
 const Q=[]; for(let i=0;i<10;i++){ const a=[20,30,40,45,50,60,70,120,150,210][i]; const cible=['x','z'][i%2]; Q.push({a,cible}); }
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie 3</span><h2>Projette !</h2><p>Un vecteur x<sub>2</sub> tourne d’un angle α autour de y<sub>1</sub>. Donne sa composante sur x<sub>1</sub> ou sur z<sub>1</sub>, au centième. Attention au signe.</p><p><b>Record : ${K.get(cle,0)} / 100</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 function tour(i,sc){ if(i>=Q.length) return fin(sc); const q=Q[i], r=q.cible==='x'?Math.cos(q.a*Math.PI/180):-Math.sin(q.a*Math.PI/180);
  el.innerHTML=`<div class="hud"><div class="k"><small>Vecteur</small>${i+1} / ${Q.length}</div><div class="k"><small>Score</small>${sc}</div></div><canvas id="cv" style="width:100%;max-width:520px;display:block;margin:0 auto;border-radius:16px;border:1px solid var(--ligne)"></canvas>
  <p style="font-weight:800;text-align:center;margin:10px 0">α = ${q.a}° : composante de x<sub>2</sub> sur ${q.cible==='x'?'x<sub>1</sub>':'z<sub>1</sub>'} ?</p><div class="rep" style="justify-content:center"><div class="champ"><div class="in"><input id="v" inputmode="decimal" autocomplete="off"></div></div><button class="btn p" id="ok">Valider</button></div><div class="retour"></div>`;
  const c=K.canvas(el.querySelector('#cv'),520,300), D=K.D; D.fond(c,'#fff','#f5f3ff'); const O=[260,160], L=120, a=q.a*Math.PI/180;
  D.fl(c,O[0],O[1],O[0]+L+20,O[1],'#334155',2,11); D.tm(c,'x_1',O[0]+L+38,O[1],{s:18}); D.fl(c,O[0],O[1],O[0],O[1]-L-20,'#334155',2,11); D.tm(c,'z_1',O[0],O[1]-L-34,{s:18});
  c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.arc(O[0],O[1],9,0,7); c.stroke(); c.beginPath(); c.moveTo(O[0]-6,O[1]-6); c.lineTo(O[0]+6,O[1]+6); c.moveTo(O[0]+6,O[1]-6); c.lineTo(O[0]-6,O[1]+6); c.stroke(); D.tm(c,'y_1',O[0]-24,O[1]+22,{s:15});
  D.fl(c,O[0],O[1],O[0]+L*Math.cos(a),O[1]+L*Math.sin(a),'#7c3aed',3.5,14); D.tm(c,'x_2',O[0]+(L+22)*Math.cos(a),O[1]+(L+22)*Math.sin(a),{s:18,c:'#7c3aed'});
  c.strokeStyle='#db2777'; c.lineWidth=2; c.beginPath(); c.arc(O[0],O[1],50,0,a); c.stroke(); D.tm(c,'α',O[0]+64*Math.cos(a/2),O[1]+64*Math.sin(a/2),{s:16,c:'#db2777'});
  const inp=el.querySelector('#v'); inp.focus(); inp.onkeydown=e=>{ if(e.key==='Enter') el.querySelector('#ok').click(); };
  el.querySelector('#ok').onclick=()=>{ const x=K.num(inp.value); const ok=Math.abs(x-r)<=.015; const rt=el.querySelector('.retour'); rt.className='retour '+(ok?'ok':'ko'); rt.innerHTML=(ok?'Juste. ':'Non. ')+`Composante = ${q.cible==='x'?'cos':'−sin'} ${q.a}° = ${r.toFixed(2).replace('.',',')}`; el.querySelector('#ok').disabled=true; setTimeout(()=>tour(i+1,sc+(ok?10:0)),ok?1200:2600); };
 }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} / 100</div><p>Record : ${b}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 accueil(); })();
K.jeu.paires('jeu2',{cle:'jeu-b2',titre:'Vecteurs et expressions',sous:'Memory',regle:'Associe chaque vecteur ou relation à son expression.',paires:[
 ['x₂','cos α·x₁ − sin α·z₁'],['z₂','sin α·x₁ + cos α·z₁'],['x₃·z₁','−sin β'],['z₃·z₁','cos β'],['A','a − R'],['B','b'],['λ','L₂ − c sin β − d cos β − f'],['2·C_T','43 mm']]});
'''
JEU = {'titre': 'Projette !', 'sous': 'Dix vecteurs à projeter au centième, puis un memory des expressions de la partie 3.', 'chips': ['10 projections', 'Memory bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : vecteurs et expressions</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie 3', 'sous': '12 questions, note sur 20.', 'texte': 'Fermetures géométriques, bases, loi entrée-sortie et courses.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'Q5',q:'Une fermeture géométrique s’écrit :',c:['Σ vecteurs de la boucle = 0⃗','Σ longueurs = 0','Σ angles = 0','Σ vecteurs = 1'],r:0},
 {tag:'Q5',q:'CB en fonction de BC = R·x3 :',c:['−R·x3','R·x3','R·z3','−R·z3'],r:0},
 {tag:'Q6',q:'x2 · z1 vaut :',c:['−sin α','sin α','cos α','0'],r:0},
 {tag:'Q6',q:'z3 · x1 vaut :',c:['sin β','−sin β','cos β','−cos β'],r:0},
 {tag:'Q6',type:'num',q:'Composante de x2 sur z1 pour α = 45° (au centième) ?',r:-0.707,rs:'−0,71',u:'',tol:.02},
 {tag:'Q7',q:'A vaut :',c:['a − R','a + R','b','R − a'],r:0},
 {tag:'Q7',q:'Le système obtenu comporte :',c:['2 équations scalaires','1 équation vectorielle à 2 inconnues','3 équations scalaires','4 équations'],r:0},
 {tag:'Q8',q:'λ = ?',c:['L2 − c sin β − d cos β − f','L2 + c sin β + d cos β − f','L1 − c cos β − f','L3 − λ'],r:0},
 {tag:'Q9',type:'num',q:'C_R lue sur le DR3 (mm) ?',r:18,rs:'18',u:'mm',tol:.05},
 {tag:'Q10',type:'num',q:'C_T (mm) ?',r:21.5,rs:'21,5',u:'mm',tol:.02},
 {tag:'Q10',type:'num',q:'Amplitude d’ouverture des lames (mm) ?',r:43,rs:'43',u:'mm',tol:.02},
 {tag:'Q10',q:'Conclusion sur Id 1.6.1 (42 mm minimum) :',c:['satisfaite, 43 ≥ 42','non satisfaite, 21,5 < 42','non satisfaite, 18 < 42','non vérifiable'],r:0}]'''}

S = {'court': 'Partie 3', 'titre': 'Partie 3 — Cinématique des lames : fermetures géométriques', 'couleurs': ('#7c3aed', '#5b21b6', '#ede9fe'),
 'sous': 'Fermetures géométriques, changements de base, loi entrée-sortie λ(β), lecture du DR3 et vérification de l’amplitude d’ouverture : questions 5 à 10.',
 'chips': ['<b>6</b> questions', 'Traitée par <b>70 %</b> des candidats', '6 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
