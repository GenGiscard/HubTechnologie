# Partie 4 — Mécanisme d'orientation de la lame supérieure
from gen import fr, vec, cadre, note, fbloc, etapes, svg

C_COUPE = r'''{W:960,H:540,phases:[
 {t:"Sous-système de coupe : le vérin pousse le levier excentrique, solidaire de l’excentrique menant (pivot L).",d:5},
 {t:"L’excentrique menant entraîne la lame en M ; l’excentrique mené (pivot P) la guide en N.",d:5},
 {t:"La tige rentre : le levier tourne, la lame descend en s’inclinant légèrement. C’est la coupe « en biais ».",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed'); D.grille(c,30);
  const th=ph===2?.35*Math.sin(T*1.2)*.5+.17:0.0; // rotation du levier
  const L=[260,330], P=[640,330], j=26; // excentricité exagérée pour la lecture
  const M=[L[0]+j*Math.sin(th*3),L[1]-j*Math.cos(th*3)], N=[P[0]+j*Math.sin(th*3*.92),P[1]-j*Math.cos(th*3*.92)];
  // excentriques
  [[L,M,'#ea580c','excentrique menant'],[P,N,'#f59e0b','excentrique mené']].forEach(([O,X,col,n])=>{ const gr=c.createRadialGradient(X[0]-12,X[1]-12,2,X[0],X[1],40); gr.addColorStop(0,SUP.shade(col,.6)); gr.addColorStop(1,SUP.shade(col,-.25)); c.save(); SUP.ombre(c,10,4); c.fillStyle=gr; c.beginPath(); c.arc(X[0],X[1],34,0,7); c.fill(); c.restore(); c.strokeStyle='#7c2d12'; c.lineWidth=2; c.stroke(); D.bati(c,O[0]-24,O[1]+40,48); c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.moveTo(O[0],O[1]); c.lineTo(O[0],O[1]+40); c.stroke(); c.fillStyle='#fff'; c.beginPath(); c.arc(O[0],O[1],6,0,7); c.fill(); c.stroke(); D.t(c,n,O[0],O[1]+78,{s:13,c:'#9a3412',w:800}); });
  // lame (barre MN prolongée jusqu'à Q et F)
  const a=Math.atan2(N[1]-M[1],N[0]-M[0]); const Q=[M[0]+40*Math.cos(a)-0,M[1]+40*Math.sin(a)+70], F=[Q[0]+260*Math.cos(a),Q[1]+260*Math.sin(a)];
  c.fillStyle=SUP.lin(c,0,M[1]-20,0,F[1]+16,[[0,'rgba(153,246,228,.55)'],[1,'rgba(13,148,136,.45)']]); c.strokeStyle='#0d9488'; c.lineWidth=2.5; c.beginPath(); c.moveTo(M[0]-30,M[1]-20); c.lineTo(N[0]+30,N[1]-20); c.lineTo(F[0]+40,F[1]+16); c.lineTo(Q[0]-40,Q[1]+16); c.closePath(); c.fill(); c.stroke();
  c.strokeStyle=SUP.lin(c,0,Q[1]+12,0,Q[1]+20,[[0,'#e2e8f0'],[1,'#334155']]); c.lineWidth=8; c.lineCap='round'; c.beginPath(); c.moveTo(Q[0]-30,Q[1]+16); c.lineTo(F[0]+30,F[1]+16); c.stroke(); c.lineCap='butt'; D.t(c,'lame et porte-lame supérieurs',(Q[0]+F[0])/2,Q[1]+46,{s:14,c:'#0f766e',w:800});
  [[L,'L'],[M,'M'],[N,'N'],[P,'P'],[Q,'Q'],[F,'F']].forEach(([X,n])=>{ c.fillStyle='#0f172a'; c.beginPath(); c.arc(X[0],X[1],4,0,7); c.fill(); D.tm(c,n,X[0]-14,X[1]-14,{s:17}); });
  // levier excentrique + vérin
  const Kp=[L[0]-120*Math.cos(th*3),L[1]-120*Math.sin(th*3)-10];
  c.save(); SUP.ombre(c,8,3); c.strokeStyle='#c2410c'; c.lineWidth=14; c.lineCap='round'; c.beginPath(); c.moveTo(L[0],L[1]); c.lineTo(Kp[0],Kp[1]); c.stroke(); c.restore(); c.strokeStyle='rgba(255,255,255,.35)'; c.lineWidth=3; c.lineCap='round'; c.beginPath(); c.moveTo(L[0],L[1]-3); c.lineTo(Kp[0],Kp[1]-3); c.stroke(); c.lineCap='butt';
  c.fillStyle=SUP.metal(c,Kp[0]-22,0,Kp[0]+22,0,'#cbd5e1'); c.strokeStyle='#475569'; c.lineWidth=2; D.boite(c,Kp[0]-22,60,44,110,8); c.fill(); c.stroke(); c.fillStyle=SUP.metal(c,Kp[0]-5,0,Kp[0]+5,0,'#cbd5e1'); c.fillRect(Kp[0]-5,170,10,Kp[1]-170); D.t(c,'vérin',Kp[0],48,{s:13,c:'#475569',w:800});
  c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.beginPath(); c.arc(Kp[0],Kp[1],6,0,7); c.fill(); c.stroke(); D.tm(c,'K',Kp[0]-18,Kp[1]+4,{s:17});
  if(ph>=1){ D.pastille(c,'pivot L (bâti)',L[0]-100,L[1]+40,'#9a3412',{s:12}); D.pastille(c,'pivot P (bâti)',P[0]+100,P[1]+40,'#9a3412',{s:12}); }
  if(ph===2) D.force(c,Kp[0]+60,120,Kp[0]+60,190,'#2563eb',5,'rentrée',{ox:44});
 }}'''

C_GRAPHE = r'''{W:960,H:540,phases:[
 {t:"Six solides : bâti, levier excentrique + excentrique menant, lame, excentrique mené, corps et tige du vérin.",d:5},
 {t:"Cinq pivots d’axe y1 : L, M, N, P et J.",d:4},
 {t:"Tige / corps : pivot glissant d’axe (K, z1). Tige / levier : liaison sphérique de centre K.",d:5},
 {t:"7 liaisons, 6 solides : γ = 7 − 6 + 1 = 2 cycles indépendants.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const S={b:[540,440,'Bâti'],l:[310,250,'Levier exc. + exc. menant'],a:[540,90,'Lame + porte-lame'],m:[790,260,'Excentrique mené'],c:[210,470,'Corps du vérin'],t:[100,300,'Tige du vérin']};
  const E=[['b','l','LP (L, y1)',1],['l','a','LP (M, y1)',1],['a','m','LP (N, y1)',1],['m','b','LP (P, y1)',1],['b','c','LP (J, y1)',1],['c','t','LPG (K, z1)',2],['t','l','Sphérique (K)',2]];
  E.forEach(([u,v,n,k])=>{ if(ph<k) return; const A=S[u],B=S[v]; c.strokeStyle=k===1?'#ea580c':'#2563eb'; c.lineWidth=3; c.beginPath(); c.moveTo(A[0],A[1]); c.lineTo(B[0],B[1]); c.stroke(); D.pastille(c,n,(A[0]+B[0])/2,(A[1]+B[1])/2,k===1?'#c2410c':'#1d4ed8',{s:13}); });
  Object.values(S).forEach(([x,y,n])=>{ c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=10; c.fillStyle='#fff'; c.beginPath(); c.ellipse(x,y,86,30,0,0,7); c.fill(); c.restore(); c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.ellipse(x,y,86,30,0,0,7); c.stroke(); D.t(c,n,x,y,{s:12.5,w:800}); });
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,650,30,290,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'γ = L − S + 1 = 2',795,62,{s:21,c:'#14532d'}); D.t(c,'deux boucles indépendantes',795,96,{s:15,c:'#166534',w:800}); c.globalAlpha=1; }
 }}'''

C_HYPER = r'''{W:960,H:540,phases:[
 {t:"Approche cinématique : E_c = 6γ = 12 équations.",d:4},
 {t:"Inconnues cinématiques : 5 pivots × 1 + sphérique 3 + pivot glissant 2 = 10.",d:4.5},
 {t:"Mobilités : 1 utile (loi entrée-sortie) + 1 interne (rotation de la tige sur son axe) = 2.",d:5},
 {t:"h = E_c − n_c + m = 12 − 10 + 2 = 4.",d:4},
 {t:"Vérification statique : n_s = 25 + 3 + 4 = 32 ; E_s = 6 × 5 = 30 ; h = 32 − 30 + 2 = 4.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const box=(x,y,w,h,t,v,col,on)=>{ D.carte(c,x,y,w,h,col,{f:on?'#fff7ed':'#fff',actif:on}); D.t(c,t,x+w/2,y+26,{s:14,c:'#64748b',w:800}); D.tm(c,v,x+w/2,y+h/2+16,{s:30,c:col}); };
  box(60,70,250,130,'équations E_c','12',ph>=0?'#2563eb':'#cbd5e1',ph===0);
  if(ph>=1) box(355,70,250,130,'inconnues n_c','10','#ea580c',ph===1);
  if(ph>=2) box(650,70,250,130,'mobilités m','2','#7c3aed',ph===2);
  if(ph>=1){ const L=[['5 pivots',5,'#ea580c'],['sphérique',3,'#f59e0b'],['pivot glissant',2,'#d97706']]; let x=355; L.forEach(([n,v,col])=>{ const w=v*25; c.fillStyle=col; D.boite(c,x,214,w-4,30,8); c.fill(); D.t(c,String(v),x+w/2-2,229,{s:14,c:'#fff',w:900}); D.t(c,n,x+w/2,262,{s:11,c:'#9a3412',w:800}); x+=w; }); }
  if(ph>=2){ D.t(c,'1 utile : vérin → lame',775,226,{s:14,c:'#5b21b6',w:700}); D.t(c,'1 interne : tige sur son axe',775,252,{s:14,c:'#5b21b6',w:700}); }
  if(ph>=3){ c.globalAlpha=ph===3?K.ease(p):1; D.carte(c,240,300,480,80,'#16a34a',{f:'#f0fdf4',actif:ph===3}); D.tm(c,'h = E_c − n_c + m = 12 − 10 + 2 = 4',480,340,{s:24,c:'#14532d'}); c.globalAlpha=1; }
  if(ph>=4){ c.globalAlpha=K.ease(p); D.carte(c,160,400,640,90,'#0f766e',{f:'#f0fdfa',actif:true}); D.tm(c,'n_s = 5×5 + 3 + 4 = 32     E_s = 6(6 − 1) = 30',480,430,{s:20,c:'#134e4a'}); D.tm(c,'h = n_s − E_s + m = 4',480,466,{s:22,c:'#134e4a'}); c.globalAlpha=1; }
 }}'''

C_SOLU = r'''{W:960,H:540,phases:[
 {t:"Prototype (fig. 6) : contact quasi linéique entre l’excentrique et la plaque progressive.",d:4.5},
 {t:"Petite surface ⇒ pression de contact très élevée ⇒ usure et matage rapides.",d:4.5},
 {t:"Frettage (fig. 8) : ajustement serré type H7/p6. Mais impossible de régler la position angulaire au montage.",d:5.5},
 {t:"Solution retenue (fig. 9) : chape en U sur méplats. MIP : appui plan + cylindre/plan ; MAP : pincement (adhérence).",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  if(ph<=1){ const P=[300,260]; c.fillStyle=SUP.metal(c,P[0]-90,P[1]-90,P[0]+90,P[1]+90,'#fb923c'); c.strokeStyle='#9a3412'; c.lineWidth=2; c.beginPath(); c.arc(P[0],P[1],90,0,7); c.fill(); c.stroke(); c.fillStyle=SUP.metal(c,0,350,0,390,'#cbd5e1'); c.strokeStyle='#475569'; c.fillRect(140,350,320,40); c.strokeRect(140,350,320,40); D.t(c,'plaque progressive',300,410,{s:14,c:'#475569',w:800}); D.t(c,'excentrique',300,250,{s:15,c:'#7c2d12',w:800});
   for(let i=0;i<7;i++){ const x=300+(i-3)*6, h=ph===1?60+40*Math.sin(T*4+i):30; D.fl(c,x,350-h,x,350,'#dc2626',2.2,8); }
   D.pastille(c,'contact linéique',300,322,'#dc2626',{s:13});
   if(ph===1){ D.carte(c,560,150,360,130,'#dc2626',{f:'#fef2f2',actif:true}); D.tm(c,'p = F / S',740,195,{s:26,c:'#991b1b'}); D.t(c,'S → 0  ⇒  p très grande',740,240,{s:17,c:'#991b1b',w:800}); D.t(c,'usure, matage, dégradation',740,330,{s:16,c:'#991b1b',w:800}); } }
  if(ph===2){ c.fillStyle='#fdba74'; c.strokeStyle='#9a3412'; c.lineWidth=2; c.beginPath(); c.arc(260,270,120,0,7); c.fill(); c.stroke(); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(260,270,52,0,7); c.fill(); c.stroke(); c.fillStyle='#94a3b8'; c.beginPath(); c.arc(260,270,50,0,7); c.fill();
   D.t(c,'levier fretté',260,420,{s:14,c:'#7c2d12',w:800}); D.moment(c,260,270,80,-.4,.9,'#dc2626',3,'?'); D.carte(c,500,120,420,90,'#ea580c',{f:'#fff7ed'}); D.tm(c,'Ø H7 / p6 : serrage',710,165,{s:24,c:'#9a3412'}); D.carte(c,500,240,420,110,'#dc2626',{f:'#fef2f2'}); D.t(c,'position angulaire',710,280,{s:17,c:'#991b1b',w:800}); D.t(c,'non maîtrisée au montage',710,312,{s:17,c:'#991b1b',w:800}); }
  if(ph===3){ c.fillStyle='#fdba74'; c.strokeStyle='#9a3412'; c.lineWidth=2; D.boite(c,180,170,200,200,20); c.fill(); c.stroke(); c.fillStyle='#fff7ed'; c.fillRect(230,170,100,140); c.strokeRect(230,170,100,140); D.t(c,'chape en U',280,395,{s:14,c:'#7c2d12',w:800});
   c.fillStyle='#94a3b8'; c.strokeStyle='#334155'; D.boite(c,236,150,88,150,10); c.fill(); c.stroke(); D.t(c,'méplats',280,140,{s:13,c:'#334155',w:800});
   D.force(c,160,240,226,240,'#2563eb',5,''); D.force(c,400,240,334,240,'#2563eb',5,''); D.pastille(c,'pincement',280,450,'#1d4ed8',{s:13});
   D.carte(c,500,110,420,150,'#ea580c',{f:'#fff7ed',actif:true}); D.t(c,'Mise en position',710,140,{s:15,c:'#9a3412',w:900}); D.t(c,'appui plan (méplat)',710,176,{s:15,c:'#7c2d12'}); D.t(c,'+ cylindre / plan',710,206,{s:15,c:'#7c2d12'}); D.t(c,'(+ sphère / plan si fond du U en contact)',710,236,{s:13,c:'#7c2d12'});
   D.carte(c,500,290,420,110,'#2563eb',{f:'#eff6ff',actif:true}); D.t(c,'Maintien en position',710,320,{s:15,c:'#1d4ed8',w:900}); D.t(c,'pincement des bras du U (vis)',710,354,{s:15,c:'#1e3a8a'}); D.t(c,'→ adhérence',710,380,{s:15,c:'#1e3a8a'}); }
 }}'''

C_LAME = r'''{W:960,H:540,phases:[
 {t:"Q19 : tous les points de la lame restent dans le plan (x1, z1) : mouvement plan.",d:4.5},
 {t:"Q21 : en position initiale, Q est à −66,87 mm et F à −67,69 mm selon z1.",d:4.5},
 {t:"Sur QF = 50 mm : sin θ ≈ θ = 0,82 / 50 rad ≈ 0,94° ∈ [0,9° ; 1,1°].",d:5},
 {t:"Déplacement latéral maxi de Q et F (figures 10 et 11) : 0,45 mm < 0,5 mm.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed'); D.grille(c,30);
  const Q=[180,250], th=ph>=1?.94*Math.PI/180*12:0; const F=[Q[0]+560*Math.cos(th),Q[1]+560*Math.sin(th)];
  c.strokeStyle='#334155'; c.lineWidth=8; c.lineCap='round'; c.beginPath(); c.moveTo(Q[0],Q[1]); c.lineTo(F[0],F[1]); c.stroke(); c.lineCap='butt';
  [[Q,'Q'],[F,'F']].forEach(([X,n])=>{ c.fillStyle='#ea580c'; c.beginPath(); c.arc(X[0],X[1],7,0,7); c.fill(); D.tm(c,n,X[0],X[1]-24,{s:20,c:'#9a3412'}); });
  if(ph===0){ const dy=Math.sin(T*1.5)*30; c.globalAlpha=.35; c.strokeStyle='#ea580c'; c.lineWidth=8; c.beginPath(); c.moveTo(Q[0]+10,Q[1]+dy); c.lineTo(F[0]+10,F[1]+dy); c.stroke(); c.globalAlpha=1; D.pastille(c,'translation + rotation dans le plan (x1, z1)',480,420,'#9a3412',{s:15}); }
  if(ph>=1){ c.setLineDash([6,6]); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(Q[0],Q[1]); c.lineTo(F[0]+40,Q[1]); c.stroke(); c.setLineDash([]); D.cote(c,F[0]+30,Q[1],F[0]+30,F[1],'','#dc2626'); D.pastille(c,'0,82 mm (agrandi)',F[0]-60,(Q[1]+F[1])/2+6,'#dc2626',{s:13}); D.cote(c,Q[0],Q[1]-60,F[0],Q[1]-60,'QF = 50 mm','#475569'); }
  if(ph>=2){ c.globalAlpha=ph===2?K.ease(p):1; D.carte(c,180,350,600,80,'#16a34a',{f:'#f0fdf4',actif:ph===2}); D.tm(c,'θ ≈ (67,69 − 66,87) / 50 = 0,0164 rad ≈ 0,94°',480,390,{s:21,c:'#14532d'}); c.globalAlpha=1; }
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,180,446,600,70,'#0f766e',{f:'#f0fdfa',actif:true}); D.t(c,'Id 1.1.1 : 0,94° ∈ [0,9 ; 1,1] OK    Id 1.1.2 : 0,45 < 0,5 mm OK',480,481,{s:17,c:'#134e4a',w:800}); c.globalAlpha=1; }
 }}'''

C_FIG = r'''{W:960,H:460,phases:[
 {t:"Figure 8 : levier excentrique fretté sur l’excentrique menant.",d:3},
 {t:"Figure 9 : levier en chape (U) serré sur les méplats de l’excentrique.",d:3}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const acier=(x1,y1,x2,y2)=>SUP.lin(c,x1,y1,x2,y2,[[0,'#f1f5f9'],[.5,'#94a3b8'],[1,'#475569']]);
  if(ph===0){ c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=14; c.shadowOffsetY=6;
   c.fillStyle=SUP.lin(c,140,90,400,370,[[0,'#fed7aa'],[1,'#ea580c']]); c.beginPath(); c.arc(270,230,130,0,7); c.fill(); c.restore(); c.strokeStyle='#9a3412'; c.lineWidth=2; c.beginPath(); c.arc(270,230,130,0,7); c.stroke();
   c.fillStyle=SUP.lin(c,400,180,800,280,[[0,'#fdba74'],[1,'#c2410c']]); D.boite(c,330,200,430,60,30); c.fill(); c.stroke();
   c.fillStyle=acier(215,175,325,285); c.beginPath(); c.arc(270,230,55,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.stroke();
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([10,4,2,4]); c.beginPath(); c.moveTo(270,70); c.lineTo(270,390); c.moveTo(110,230); c.lineTo(430,230); c.stroke(); c.setLineDash([]);
   D.cote(c,215,410,325,410,'Ø ? / ?','#dc2626'); D.t(c,'levier excentrique',600,180,{s:15,c:'#9a3412',w:800}); D.t(c,'excentrique menant (arbre)',270,60,{s:15,c:'#334155',w:800}); D.pastille(c,'liaison encastrement par frettage',720,350,'#9a3412',{s:14}); }
  else { c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=14; c.shadowOffsetY=6;
   c.fillStyle=SUP.lin(c,150,110,420,380,[[0,'#fed7aa'],[1,'#ea580c']]); D.boite(c,150,110,240,270,26); c.fill(); c.restore(); c.strokeStyle='#9a3412'; c.lineWidth=2; D.boite(c,150,110,240,270,26); c.stroke();
   c.fillStyle='#fff7ed'; c.fillRect(215,110,110,190); c.strokeRect(215,110,110,190);
   c.fillStyle=acier(222,90,318,300); D.boite(c,222,90,96,200,12); c.fill(); c.strokeStyle='#334155'; c.stroke(); D.t(c,'méplats',270,76,{s:14,c:'#334155',w:800});
   c.fillStyle=SUP.lin(c,120,320,420,340,[[0,'#cbd5e1'],[1,'#64748b']]); c.fillRect(110,322,320,16); SUP.vis(c,118,330,9); D.t(c,'vis de serrage',270,362,{s:13,c:'#475569',w:800});
   D.t(c,'chape en U du levier',270,410,{s:15,c:'#9a3412',w:800}); D.pastille(c,'mise en position ? maintien en position ?',690,230,'#9a3412',{s:15}); }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#431407','#7c2d12'); const S=[[320,330],[120,210],[320,80],[520,210],[160,360],[480,360]];
 const E=[[0,1],[1,2],[2,3],[3,0],[0,4],[4,5],[5,1]]; E.forEach(([a,b],i)=>{ const k=(Math.sin(T*1.5-i*.6)*.5+.5); c.strokeStyle=`rgba(253,186,116,${.35+.65*k})`; c.lineWidth=3; c.beginPath(); c.moveTo(S[a][0],S[a][1]); c.lineTo(S[b][0],S[b][1]); c.stroke(); });
 S.forEach(([x,y])=>{ c.fillStyle='#fff7ed'; c.beginPath(); c.ellipse(x,y,40,18,0,0,7); c.fill(); }); D.tm(c,'h = 4',320,210,{s:40,c:'#fff7ed'}); }'''

COURS = {
 'sections': [
  {'id': 'coupe', 'court': 'Le mécanisme de coupe', 'titre': 'Le mécanisme d’orientation de la lame (Annexe G)',
   'chapo': 'Un vérin, deux excentriques en parallèle : la lame descend en restant presque horizontale, avec une légère inclinaison.',
   'html': '<div id="anC1"></div>' + etapes(['Le vérin (corps articulé en J) pousse le levier excentrique en K.', 'Levier excentrique et excentrique menant forment une seule classe d’équivalence (pivot L sur le bâti).', 'La lame est portée par deux pivots M et N ; l’excentrique mené tourne autour de P.']) + note('info', 'exigences visées : Id 1.1.1 inclinaison initiale 1° ± 0,1° ; Id 1.1.2 déplacement latéral inférieur à 0,5 mm.')},
  {'id': 'graphe', 'court': 'Graphe des liaisons', 'titre': 'Établir le graphe des liaisons (Q11)',
   'chapo': 'Une liaison se désigne par son nom normalisé ET ses caractéristiques géométriques : centre, axe ou direction.',
   'html': '<div id="anC2"></div>' + fbloc('5 pivots d’axe y<sub>1</sub> (L, M, N, P, J) + 1 pivot glissant d’axe (K, z<sub>1</sub>) + 1 sphérique de centre K', 'Q11') + note('jury', 'le rapport relève des lacunes sur la désignation des liaisons normalisées. « Pivot » seul ne suffit pas : « pivot d’axe (M, y<sub>1</sub>) ».')},
  {'id': 'hyper', 'court': 'Hyperstatisme', 'titre': 'Calculer le degré d’hyperstatisme (Q12)',
   'chapo': 'Deux approches, un seul résultat. Annonce la méthode, puis détaille chaque nombre.',
   'html': '<div id="anC3"></div>' + fbloc(f'h = E<sub>c</sub> − n<sub>c</sub> + m = 12 − 10 + 2 = 4     h = n<sub>s</sub> − E<sub>s</sub> + m = 32 − 30 + 2 = {cadre("4")}', 'Q12') + etapes(['γ = L − S + 1 = 7 − 6 + 1 = 2 ⇒ E<sub>c</sub> = 6γ = 12.', 'n<sub>c</sub> = 5 × 1 + 3 + 2 = 10 ; n<sub>s</sub> = 5 × 5 + 3 + 4 = 32 ; E<sub>s</sub> = 6 × (6 − 1) = 30.', 'm = m<sub>u</sub> + m<sub>i</sub> = 1 + 1 : la rotation de la tige autour de son axe est une mobilité interne.']) + note('piege', 'oublier la mobilité interne de la tige donne h = 3. Le jury attend que chaque mobilité soit associée à une pièce et à un mouvement.')},
  {'id': 'contraintes', 'court': 'Avantages, contraintes', 'titre': 'Interpréter h et les contraintes géométriques (Q13, Q14)',
   'chapo': 'Hyperstatique = plus rigide, mais plus exigeant à fabriquer et à monter.',
   'html': etapes(['Avantage : rigidité, meilleure répartition des efforts, positionnement précis des lames.', 'Inconvénient : contraintes géométriques à respecter, pièces plus précises donc plus chères, montage délicat.', 'Ici (h = 4) : parallélisme des axes des pivots, et position axiale (selon y<sub>1</sub>) des centres L, M, N et P.']) + note('astuce', 'justifie h &gt; 0 par la fonction : les efforts de coupe (12 000 N) imposent un guidage rigide de la lame.')},
  {'id': 'solutions', 'court': 'Solutions technologiques', 'titre': 'Justifier les solutions retenues (Q15 à Q18)',
   'chapo': 'Contact, ajustement, mise et maintien en position : trois réflexes de technologue.',
   'html': '<div id="anC4"></div>' + fbloc('Q15 : surface de contact faible → pression élevée → usure.   Q16 : H7/p6.   Q17 : réglage angulaire impossible au montage.   Q18 : MIP appui plan + cylindre/plan, MAP par pincement.', 'Réponses attendues') + note('info', 'H7/p6 : ajustement serré (frettage léger), transmission d’un couple sans clavette. H7/g6 serait glissant, H7/h6 incertain.')},
  {'id': 'lame', 'court': 'Mouvement de la lame', 'titre': 'Mouvement de la lame et exigences Id 1.1.1, 1.1.2 (Q19 à Q21)',
   'chapo': 'Construction graphique sur DR5 et DR6, puis un calcul d’angle en petits angles.',
   'html': '<div id="anC5"></div>' + etapes(['Q19 : on fait tourner l’excentrique menant ; M, N, Q et F se déplacent dans le plan (x<sub>1</sub>, z<sub>1</sub>) : mouvement plan.', 'Q20 : K décrit un arc de centre L ; on reporte la course de 40 mm du vérin (cercle de centre J) pour trouver la position « tige rentrée », puis on mesure l’angle entre les deux positions de LK.', 'Q21 : petits angles, θ ≈ Δz / QF.']) + fbloc(f'θ ≈ {fr("67,69 − 66,87", "50")} = 0,0164 rad ≈ {cadre("0,94°")}   ;   déplacement latéral 0,45 mm &lt; 0,5 mm', 'Q21')},
 ],
 'objectifs': '<ul><li>Établir un graphe des liaisons normalisé.</li><li>Calculer et interpréter un degré d’hyperstatisme.</li><li>Justifier une solution constructive (contact, ajustement, MIP/MAP).</li><li>Vérifier une exigence de mouvement.</li></ul>',
 'competences': '<ul><li>Modélisation des liaisons.</li><li>Analyse de solutions technologiques.</li><li>Résolution graphique et petits angles.</li></ul>',
 'questions': '<p>Q11 à Q21. Partie 4 traitée par <b>85 %</b> des candidats, avec des lacunes sur les liaisons et l’hyperstatisme.</p>',
 'trace': '''<ul><li>Liaison = nom normalisé + centre / axe / direction.</li>
<li>γ = L − S + 1 ; E<sub>c</sub> = 6γ ; E<sub>s</sub> = 6(S − 1) ; h = E<sub>c</sub> − n<sub>c</sub> + m = n<sub>s</sub> − E<sub>s</sub> + m.</li>
<li>Hyperstatique : rigide et précis, mais contraintes géométriques (parallélismes, positions).</li>
<li>Contact ponctuel ou linéique sous forte charge : pression élevée, usure.</li>
<li>Assemblage : distinguer mise en position (surfaces) et maintien en position (efforts).</li></ul>
<p><b>Valeurs du sujet :</b> h = 4 ; H7/p6 ; inclinaison 0,94° ∈ [0,9° ; 1,1°] ; déplacement latéral 0,45 mm &lt; 0,5 mm.</p>''',
 'anims': {'anC1': C_COUPE, 'anC2': C_GRAPHE, 'anC3': C_HYPER, 'anC4': C_SOLU, 'anC5': C_LAME},
}

MISSIONS = [
 {'id': 'C1', 'fig': (C_COUPE, 1, 'Annexe G : mécanisme d’orientation de la lame'), 'q': 'Q11', 'titre': 'Graphe des liaisons du mécanisme de coupe', 'pts': 1.5,
  'enonce': 'À partir de l’Annexe G, établir le graphe des liaisons en précisant le nom et les caractéristiques géométriques de chaque liaison.',
  'qcm': {'q': 'Liaisons présentes (plusieurs réponses) :', 'multi': True, 'c': [('Pivot d’axe (L, y<sub>1</sub>) bâti / levier excentrique', True), ('Pivot d’axe (M, y<sub>1</sub>) levier excentrique / lame', True), ('Pivot glissant d’axe (K, z<sub>1</sub>) corps / tige du vérin', True), ('Sphérique de centre K tige / levier excentrique', True), ('Glissière de direction z<sub>1</sub> lame / bâti', False)]},
  'champs': [('nombre de solides (bâti compris)', 6, '', .001), ('nombre de liaisons', 7, '', .001)],
  'mini_titre': 'construire le graphe', 'mini': '<div id="mC1"></div>',
  'reso': etapes(['Classes d’équivalence : bâti, {levier excentrique + excentrique menant}, {lame + porte-lame}, excentrique mené, corps du vérin, tige du vérin.', 'Pivots d’axe y<sub>1</sub> : L (bâti/levier), M (levier/lame), N (lame/mené), P (mené/bâti), J (bâti/corps).', 'Pivot glissant d’axe (K, z<sub>1</sub>) entre corps et tige ; sphérique de centre K entre tige et levier.']),
  'copie': 'Dessiner les 6 classes en bulles, relier par 7 arcs étiquetés : LP(L,y⃗<sub>1</sub>), LP(M,y⃗<sub>1</sub>), LP(N,y⃗<sub>1</sub>), LP(P,y⃗<sub>1</sub>), LP(J,y⃗<sub>1</sub>), LPG(K,z⃗<sub>1</sub>), S(K).'},
 {'id': 'C2', 'fig': (C_GRAPHE, 2, 'Graphe des liaisons'), 'q': 'Q12', 'titre': 'Degré d’hyperstatisme', 'pts': 2,
  'enonce': 'Déterminer h en précisant la méthode, le nombre d’équations, d’inconnues et de mobilités (utiles et internes, avec les pièces et mouvements associés).',
  'champs': [('E_c (équations cinématiques)', 12, '', .001), ('n_c (inconnues cinématiques)', 10, '', .001), ('m (mobilités)', 2, '', .001), ('h', 4, '', .001)],
  'mini_titre': 'deux approches de l’hyperstatisme', 'mini': '<div id="mC2"></div>',
  'reso': etapes(['γ = 7 − 6 + 1 = 2 ⇒ E<sub>c</sub> = 12.', 'n<sub>c</sub> = 5 × 1 + 3 + 2 = 10.', 'm<sub>u</sub> = 1 (sortie de tige → rotation du levier → mouvement de la lame) ; m<sub>i</sub> = 1 (rotation de la tige autour de (K, z<sub>1</sub>)).', 'h = 12 − 10 + 2 = 4. Statique : n<sub>s</sub> = 32, E<sub>s</sub> = 30, h = 32 − 30 + 2 = 4.']),
  'copie': 'Approche cinématique : γ = 2 ⇒ E<sub>c</sub> = 12 ; n<sub>c</sub> = 10 ; m = m<sub>u</sub> + m<sub>i</sub> = 1 (loi E/S) + 1 (rotation propre de la tige) = 2<br><span class="encadre">h = E<sub>c</sub> − n<sub>c</sub> + m = 4</span>'},
 {'id': 'C3', 'fig': (C_COUPE, 2, 'La lame doit rester bien positionnée sous l’effort'), 'q': 'Q13', 'titre': 'Avantages et inconvénients d’un modèle hyperstatique', 'pts': 1,
  'enonce': 'Énoncer les avantages et inconvénients d’un modèle hyperstatique et justifier le degré d’hyperstatisme pour ce mécanisme.',
  'qcm': {'q': 'Réponses justes (plusieurs) :', 'multi': True, 'c': [('Avantage : plus rigide', True), ('Inconvénient : impose des contraintes géométriques, donc une fabrication plus précise', True), ('Justification : positionner correctement les lames malgré les efforts de coupe', True), ('Avantage : montage plus facile', False), ('Inconvénient : le mécanisme ne peut pas bouger', False)]},
  'reso': etapes(['Rigidité accrue, meilleure tenue aux efforts.', 'Contraintes géométriques à respecter, pièces plus précises, coût et montage plus délicats.', 'Ici justifié : la lame doit rester bien positionnée sous 12 000 N.']),
  'copie': 'Avantage : rigidité. Inconvénient : contraintes géométriques ⇒ fabrication précise et montage délicat. Ici, h = 4 se justifie par le besoin d’un positionnement précis des lames sous les efforts de coupe.'},
 {'id': 'C4', 'fig': (C_GRAPHE, 1, 'Les pivots d’axe y1'), 'q': 'Q14', 'titre': 'Contraintes géométriques à imposer', 'pts': .5,
  'enonce': 'Donner rapidement les contraintes géométriques à imposer au mécanisme.',
  'qcm': {'q': 'Contraintes attendues (plusieurs) :', 'multi': True, 'c': [('Parallélisme entre les axes des liaisons pivots', True), ('Positionnement axial selon y<sub>1</sub> des centres L, M, N, P', True), ('Perpendicularité de z<sub>1</sub> et de l’axe de la tige', False), ('Coaxialité de L et P', False)]},
  'reso': etapes(['Les pivots ont tous l’axe y<sub>1</sub> : il faut les rendre parallèles.', 'Les centres doivent être alignés en position axiale (y<sub>1</sub>) pour le montage.']),
  'copie': 'Parallélisme des axes des pivots (L, M, N, P, J) ; position axiale selon y⃗<sub>1</sub> des centres L, M, N, P.'},
 {'id': 'C5', 'fig': (C_SOLU, 0, 'Figure 6 : contact excentrique / plaque'), 'q': 'Q15', 'titre': 'Pourquoi la solution du prototype (fig. 6) est abandonnée', 'pts': .5,
  'enonce': 'Indiquer pourquoi la liaison initiale entre l’excentrique menant et la plaque progressive n’a pas été retenue.',
  'qcm': {'q': 'Raison principale :', 'c': [('Surface de contact très faible ⇒ pression de contact élevée ⇒ usure rapide', True), ('Le contact est surfacique, donc trop de frottement', False), ('La pièce est trop lourde', False), ('Elle crée un hyperstatisme de degré 6', False)]},
  'reso': etapes(['Fig. 6 : contact quasi linéique.', 'p = F/S avec S très petite ⇒ pression très élevée ⇒ usure, dégradation des surfaces.']),
  'copie': 'Contact de faible surface ⇒ pressions de contact très importantes ⇒ usure et dégradation rapides des surfaces.'},
 {'id': 'C6', 'fig': (C_FIG, 0, 'Figure 8 : solution frettée'), 'q': 'Q16', 'titre': 'Ajustement pour le frettage (fig. 8)', 'pts': .5,
  'enonce': 'Proposer un ajustement entre le levier excentrique et l’excentrique menant permettant de réaliser la solution frettée.',
  'qcm': {'q': 'Ajustement :', 'c': [('H7/p6 (serré)', True), ('H7/g6 (glissant)', False), ('H8/f7 (jeu)', False), ('H7/h6 (incertain, glissant juste)', False)]},
  'reso': etapes(['Encastrement par frettage : il faut un serrage permanent.', 'Arbre en p6 dans un alésage H7 : ajustement serré.']),
  'copie': 'Ajustement serré, par exemple <span class="encadre">Ø H7/p6</span>.'},
 {'id': 'C7', 'fig': (C_FIG, 0, 'Figure 8 : solution frettée'), 'q': 'Q17', 'titre': 'Pourquoi le frettage n’est pas retenu', 'pts': .5,
  'enonce': 'Expliquer pourquoi la solution frettée de la figure 8 n’a pas été retenue.',
  'qcm': {'q': 'Raison :', 'c': [('On ne peut pas contrôler facilement au montage la position angulaire de l’excentrique par rapport au levier', True), ('Le frettage ne transmet pas de couple', False), ('Le frettage crée du jeu', False), ('Le frettage est trop léger', False)]},
  'reso': etapes(['L’orientation de l’excentrique conditionne l’inclinaison de la lame (Id 1.1.1).', 'Avec un frettage, la position angulaire est figée au montage et difficile à régler ou contrôler.']),
  'copie': 'La position angulaire relative excentrique / levier n’est pas maîtrisable au montage, alors qu’elle règle l’inclinaison de la lame.'},
 {'id': 'C8', 'fig': (C_FIG, 1, 'Figure 9 : solution retenue'), 'q': 'Q18', 'titre': 'Mise en position et maintien en position (fig. 9)', 'pts': 1,
  'enonce': 'Pour la solution de la figure 9, identifier les éléments de mise en position et de maintien en position.',
  'qcm': {'q': 'Mise en position (plusieurs) :', 'multi': True, 'c': [('Appui plan (méplat)', True), ('Contact cylindre / plan', True), ('Ajustement serré H7/p6', False), ('Clavette parallèle', False)]},
  'qcms': [{'q': 'Maintien en position :', 'c': [('Pincement des bras du U sur les méplats (adhérence)', True), ('Frettage', False), ('Goupille élastique', False), ('Gravité', False)]}],
  'mini_titre': 'MIP et MAP', 'mini': '<div id="mC8"></div>',
  'reso': etapes(['Encastrement démontable direct.', 'MIP : appui plan + cylindre/plan (+ sphère/plan si le fond du U touche) ; le dernier degré de liberté est supprimé par adhérence.', 'MAP : serrage de la chape, pincement des bras du U sur les méplats.']),
  'copie': 'MIP : appui plan + cylindre/plan (+ sphère/plan si contact en fond de U). MAP : pincement des bras du U sur les méplats (adhérence).'},
 {'id': 'C9', 'fig': (C_COUPE, 2, 'Mouvement de la lame pendant la coupe'), 'q': 'Q19', 'titre': 'Nature du mouvement de la lame (DR5)', 'pts': 1,
  'enonce': 'Pour la nouvelle position de l’excentrique menant, tracer sur le DR5 les nouvelles positions de M, N, Q et F, puis conclure sur la nature du mouvement de la lame.',
  'qcm': {'q': 'Mouvement de la lame / bâti :', 'c': [('Mouvement plan', True), ('Translation rectiligne', False), ('Rotation autour d’un axe fixe', False), ('Mouvement hélicoïdal', False)]},
  'reso': etapes(['M décrit un cercle de centre L, N un cercle de centre P (rayon j).', 'MN est constant (lame rigide) : on place N, puis Q et F.', 'La lame se translate et tourne légèrement dans le plan (x<sub>1</sub>, z<sub>1</sub>) : mouvement plan.']),
  'copie': 'Tracer les arcs de centres L et P, reporter MN au compas, placer Q et F. <span class="encadre">La lame a un mouvement plan</span>.'},
 {'id': 'C10', 'fig': (C_COUPE, 2, 'Vérin, levier excentrique et pivot L'), 'q': 'Q20', 'titre': 'Amplitude angulaire du levier (DR6) : la méthode', 'pts': 1,
  'enonce': 'Déterminer graphiquement l’amplitude angulaire du levier excentrique quand le vérin passe de « tige sortie » à « tige rentrée » (course 40 mm, Annexe I).',
  'qcm': {'q': 'Étapes de la construction (plusieurs) :', 'multi': True, 'c': [('Tracer l’arc de cercle de centre L et de rayon LK (trajectoire de K)', True), ('Tracer le cercle de centre J de rayon JK − 40 mm (longueur vérin tige rentrée, à l’échelle 1:2)', True), ('L’intersection donne K’ ; mesurer l’angle KLK’', True), ('Reporter 40 mm directement sur l’arc de centre L', False)]},
  'reso': etapes(['K appartient au levier : arc de centre L, rayon LK.', 'K appartient aussi au vérin : JK diminue de 40 mm (soit 20 mm sur le DR, échelle 1:2) ; cercle de centre J.', 'K’ à l’intersection ; l’angle KLK’ est l’amplitude cherchée, à noter dans le cadre du DR6.']),
  'copie': 'Sur le DR6 : arc (L, LK), cercle (J, JK − 20 mm à l’échelle 1:2), intersection K’, angle KLK’ mesuré au rapporteur et reporté dans le cadre.'},
 {'id': 'C11', 'fig': (C_LAME, 1, 'Lame QF en position initiale'), 'q': 'Q21', 'titre': 'Conclure sur Id 1.1.1 et Id 1.1.2', 'pts': 1.5,
  'enonce': 'Position initiale : Q à −66,87 mm et F à −67,69 mm selon z<sub>1</sub>, QF = 50 mm. Déplacement latéral maximal (fig. 10 et 11) : 0,45 mm. Conclure.',
  'donnees': ['Id 1.1.1 : 1° ± 0,1°', 'Id 1.1.2 : < 0,5 mm'],
  'champs': [('inclinaison initiale', 0.94, '°', .02)],
  'qcm': {'q': 'Conclusion :', 'c': [('Les deux exigences sont satisfaites', True), ('Id 1.1.1 non satisfaite (0,94° &lt; 1°)', False), ('Id 1.1.2 non satisfaite', False)]},
  'mini_titre': 'petits angles', 'mini': '<div id="mC11"></div>',
  'reso': etapes(['Δz = 67,69 − 66,87 = 0,82 mm.', 'sin θ ≈ θ = 0,82/50 = 0,0164 rad = 0,94°.', '0,94° ∈ [0,9° ; 1,1°] : Id 1.1.1 OK ; 0,45 mm &lt; 0,5 mm : Id 1.1.2 OK.']),
  'copie': 'sin θ ≈ θ = (67,69 − 66,87)/50 = 0,0164 rad ⇒ <span class="encadre">θ ≈ 0,94° ∈ [0,9° ; 1,1°]</span> : Id 1.1.1 OK. Déplacement latéral 0,45 mm &lt; 0,5 mm : Id 1.1.2 OK.'},
]

TP = {'titre': 'TP — Partie 4, question par question', 'sous': 'Graphe des liaisons, hyperstatisme, solutions constructives et mouvement de la lame : les onze questions du sujet.',
      'intro': note('info', 'onze questions courtes : c’est la partie qui rapporte le plus de points « de cours ». Les réponses tiennent souvent en deux lignes, mais avec le vocabulaire exact.'),
      'missions': MISSIONS, 'anims': {'mC1': C_GRAPHE, 'mC2': C_HYPER, 'mC8': C_SOLU, 'mC11': C_LAME}}

JEU_JS = r'''
K.jeu.tri('jeu',{cle:'jeu-c',titre:'Inconnues et équations',sous:'Tri rapide',regle:'Range chaque élément dans le bon bac. +10 s par erreur.',manches:[
 {titre:'Inconnues cinématiques de la liaison',bacs:['1','2','3'],items:[{t:'pivot',b:0},{t:'glissière',b:0},{t:'pivot glissant',b:1},{t:'sphérique',b:2},{t:'hélicoïdale',b:0},{t:'appui plan',b:2},{t:'sphère-cylindre (linéaire annulaire)',b:2}]},
 {titre:'Inconnues statiques de la liaison',bacs:['3','4','5'],items:[{t:'sphérique',b:0},{t:'pivot glissant',b:1},{t:'pivot',b:2},{t:'glissière',b:2},{t:'appui plan',b:0},{t:'sphère-cylindre',b:1}]},
 {titre:'Mise en position ou maintien en position ?',bacs:['Mise en position','Maintien en position'],items:[{t:'appui plan sur méplat',b:0},{t:'contact cylindre / plan',b:0},{t:'pincement par vis',b:1},{t:'adhérence',b:1},{t:'centrage court',b:0},{t:'écrou freiné',b:1}]}]});
K.jeu.duel('jeu2',{cle:'jeu-c2',titre:'Technologue express',sous:'Duel express',temps:9,n:12,regle:'Hyperstatisme, ajustements, contacts : réponds vite et juste.',Q:[
 {q:'γ pour 7 liaisons et 6 solides :',c:['2','1','3','13'],r:0},
 {q:'E_c pour γ = 2 :',c:['12','6','10','30'],r:0},
 {q:'E_s pour 6 solides (bâti compris) :',c:['30','36','12','24'],r:0},
 {q:'h = E_c − n_c + m avec 12, 10, 2 :',c:['4','0','2','24'],r:0},
 {q:'Mobilité interne du mécanisme de coupe :',c:['rotation de la tige sur son axe','rotation du levier','translation de la lame','rotation de l’excentrique mené'],r:0},
 {q:'Ajustement pour un frettage :',c:['H7/p6','H7/g6','H7/h6','H8/f7'],r:0},
 {q:'Un modèle hyperstatique est :',c:['plus rigide','plus facile à monter','moins cher','sans contrainte'],r:0},
 {q:'Contact linéique fortement chargé :',c:['pression élevée, usure','aucun problème','frottement nul','jeu'],r:0},
 {q:'θ pour Δz = 0,82 mm sur 50 mm :',c:['0,94°','0,0164°','1,64°','9,4°'],r:0},
 {q:'Id 1.1.2 impose un déplacement latéral :',c:['< 0,5 mm','< 1 mm','= 0','> 0,5 mm'],r:0},
 {q:'Mouvement de la lame :',c:['plan','translation','rotation','hélicoïdal'],r:0},
 {q:'Échelle du DR6 :',c:['1:2','1:1','2:1','1:5'],r:0}]});
'''
JEU = {'titre': 'Inconnues et équations', 'sous': 'Trie les liaisons et les solutions d’assemblage, puis un duel de technologue.', 'chips': ['3 manches de tri', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : technologue express</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie 4', 'sous': '12 questions, note sur 20.', 'texte': 'Liaisons, hyperstatisme, solutions technologiques et mouvement de la lame.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'Q11',q:'Liaison entre la tige et le corps du vérin :',c:['pivot glissant d’axe (K, z1)','glissière de direction z1','pivot d’axe (K, y1)','sphérique de centre K'],r:0},
 {tag:'Q11',q:'Nombre de pivots d’axe y1 :',c:['5','4','6','3'],r:0},
 {tag:'Q12',type:'num',q:'n_c, inconnues cinématiques ?',r:10,rs:'10',u:'',tol:.001},
 {tag:'Q12',type:'num',q:'n_s, inconnues statiques ?',r:32,rs:'32',u:'',tol:.001},
 {tag:'Q12',type:'num',q:'Degré d’hyperstatisme h ?',r:4,rs:'4',u:'',tol:.001},
 {tag:'Q13',q:'Inconvénient d’un modèle hyperstatique :',c:['fabrication plus précise nécessaire','moins rigide','mobilité supplémentaire','aucun'],r:0},
 {tag:'Q14',q:'Contrainte géométrique attendue :',c:['parallélisme des axes des pivots','perpendicularité des pivots','coaxialité de tous les pivots','planéité de la lame'],r:0},
 {tag:'Q15',q:'Défaut de la solution de la figure 6 :',c:['pression de contact élevée','jeu trop important','masse trop grande','hyperstatisme'],r:0},
 {tag:'Q16',q:'Ajustement d’un frettage :',c:['H7/p6','H7/g6','H11/c11','H7/h6'],r:0},
 {tag:'Q18',q:'Maintien en position de la figure 9 :',c:['pincement des bras du U','appui plan','cylindre / plan','frettage'],r:0},
 {tag:'Q21',type:'num',q:'Inclinaison initiale de la lame (°) ?',r:0.94,rs:'0,94',u:'°',tol:.03},
 {tag:'Q21',q:'Conclusion sur Id 1.1.1 (1° ± 0,1°) :',c:['satisfaite','non satisfaite','non vérifiable','satisfaite seulement en fin de coupe'],r:0}]'''}

S = {'court': 'Partie 4', 'titre': 'Partie 4 — Orientation de la lame : liaisons et solutions', 'couleurs': ('#ea580c', '#9a3412', '#ffedd5'),
 'sous': 'Graphe des liaisons, hyperstatisme, contraintes géométriques, solutions constructives et mouvement de la lame : questions 11 à 21.',
 'chips': ['<b>11</b> questions', 'Traitée par <b>85 %</b> des candidats', '5 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
