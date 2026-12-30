# Partie B — Cinétique de la scie (axe 4) et vérins pneumatiques (axe 3)
from gen import fr, vec, cadre, note, fbloc, etapes, svg

B_CHAINE = r'''{W:960,H:540,phases:[
 {t:"Un moteur asynchrone entraîne la poulie (1’).",d:3},
 {t:"La courroie (2’) transmet le mouvement sans glisser.",d:3.5},
 {t:"Poulies de même rayon : r = ω_{3’/3} / ω_{1’/3} = 1.",d:4},
 {t:"La scie (4), liée à la poulie (3’), tourne donc à la vitesse du moteur.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff'); D.grille(c,30); const w=T*3;
  D.carte(c,40,330,880,150,'#db2777',{f:'#fdf2f8'}); D.t(c,'ensemble porte-scie (3), repère supposé galiléen',480,460,{s:14,c:'#be185d',w:800});
  D.carte(c,80,250,170,120,'#16a34a',{f:'#dcfce7'}); for(let k=0;k<6;k++){ c.strokeStyle='#15803d'; c.lineWidth=2; c.beginPath(); c.moveTo(100+k*24,262); c.lineTo(100+k*24,358); c.stroke(); } D.t(c,'moteur',165,390,{s:15,c:'#15803d',w:800});
  D.poulie(c,330,200,54,w); D.poulie(c,640,200,54,w); if(ph>=1) D.courroie(c,330,200,54,640,200,54,T*160);
  c.save(); c.translate(780,200); c.rotate(w); const g=c.createRadialGradient(-30,-30,5,0,0,130); g.addColorStop(0,'#f8fafc'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; c.globalAlpha=ph>=3?1:.35; c.beginPath(); c.arc(0,0,130,0,7); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke(); for(let k=0;k<40;k++){ c.rotate(2*Math.PI/40); c.beginPath(); c.moveTo(130,0); c.lineTo(138,4); c.lineTo(130,8); c.fillStyle='#64748b'; c.fill(); } c.globalAlpha=1; c.restore();
  D.poulie(c,640,200,54,w);
  D.pastille(c,'poulie (1’)',330,110,'#475569',{s:14}); D.pastille(c,'poulie (3’) + scie (4)',640,110,'#475569',{s:14});
  if(ph>=2){ D.cote(c,330,200,330,146,'R',  '#7c3aed',-70); D.cote(c,640,200,640,146,'R','#7c3aed',-70); D.carte(c,300,24,360,52,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'r = ω_{3’/3} / ω_{1’/3} = 1',480,50,{s:21,c:'#5b21b6'}); }
  if(ph===3){ D.moment(c,780,200,160,-2.2,-1.2,'#2563eb',4,'ω_{4/3} = ω_m'); }
 }}'''

B_SYM = r'''{W:960,H:540,phases:[
 {t:"La scie : un disque mince, d’axe (G_4, x).",d:3},
 {t:"Plan de symétrie (G_4, x, y) : à chaque point P répond un point P’ symétrique.",d:4.5},
 {t:"Les produits d’inertie s’annulent deux à deux : ∫xz dm = ∫yz dm = 0.",d:4.5},
 {t:"Deuxième plan (G_4, x, z) : ∫xy dm = 0. La matrice est diagonale.",d:4},
 {t:"Symétrie de révolution autour de x : B = C, et A = B + C pour un disque mince.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  const cx=300,cy=270,R=170; // disque vu de face (plan y,z) — x sort de l'écran
  c.save(); const g=c.createRadialGradient(cx-60,cy-60,10,cx,cy,R); g.addColorStop(0,'#f8fafc'); g.addColorStop(1,'#a5b4fc'); c.fillStyle=g; c.beginPath(); c.arc(cx,cy,R,0,7); c.fill(); c.strokeStyle='#4338ca'; c.lineWidth=2.5; c.stroke(); c.restore();
  c.fillStyle='#1e293b'; c.beginPath(); c.arc(cx,cy,6,0,7); c.fill(); D.tm(c,'G_4',cx-24,cy+22,{s:16});
  D.fl(c,cx,cy,cx+R+50,cy,'#334155',2.2,11); D.tm(c,'y',cx+R+64,cy,{s:17}); D.fl(c,cx,cy,cx,cy-R-50,'#334155',2.2,11); D.tm(c,'z',cx,cy-R-64,{s:17});
  c.strokeStyle='#334155'; c.lineWidth=1.8; c.beginPath(); c.arc(cx-R-30,cy-R-10,10,0,7); c.stroke(); c.fillStyle='#334155'; c.beginPath(); c.arc(cx-R-30,cy-R-10,3.5,0,7); c.fill(); D.tm(c,'x',cx-R-30,cy-R-32,{s:16});
  const a=.8+Math.sin(T*.7)*.3, r=110; const Pp=[cx+r*Math.cos(a),cy-r*Math.sin(a)];
  if(ph>=1){ c.fillStyle='rgba(99,102,241,.14)'; c.fillRect(cx-R-20,cy-3,2*R+40,6); D.pastille(c,'plan (G_4, x, y)',cx+R+20,cy+34,'#4338ca',{s:13});
   const Q=[Pp[0],2*cy-Pp[1]]; [Pp,Q].forEach((pt,k)=>{ c.fillStyle=k?'#db2777':'#2563eb'; c.beginPath(); c.arc(pt[0],pt[1],8,0,7); c.fill(); D.tm(c,k?'P’':'P',pt[0]+18,pt[1]-(k?-14:14),{s:17,c:k?'#db2777':'#2563eb'}); });
   c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.beginPath(); c.moveTo(Pp[0],Pp[1]); c.lineTo(Q[0],Q[1]); c.stroke(); c.setLineDash([]);
   if(ph>=2){ D.t(c,'z(P’) = −z(P)',Pp[0]+30,2*cy-Pp[1]+26,{s:14,c:'#475569',a:'left'}); } }
  if(ph>=3){ c.fillStyle='rgba(219,39,119,.12)'; c.fillRect(cx-3,cy-R-20,6,2*R+40); D.pastille(c,'plan (G_4, x, z)',cx+60,cy-R-26,'#be185d',{s:13}); }
  // matrice
  const mx=600,my=150,cw=96;
  D.tm(c,'Ī_{G4}(scie)',mx+cw*1.5,my-40,{s:18,c:'#334155'});
  c.strokeStyle='#0f172a'; c.lineWidth=2; [[mx-10,1],[mx+3*cw+10,-1]].forEach(([x,s])=>{ c.beginPath(); c.moveTo(x+s*10,my-14); c.lineTo(x,my-14); c.lineTo(x,my+3*70-6); c.lineTo(x+s*10,my+3*70-6); c.stroke(); });
  const diag=ph>=4?['J_scie','J_scie/2','J_scie/2']:['A','B','C'];
  for(let i=0;i<3;i++) for(let j=0;j<3;j++){ const x=mx+j*cw+cw/2, y=my+i*70+20; let s, col='#0f172a';
   if(i===j){ s=diag[i]; col=ph>=4?'#16a34a':'#0f172a'; } else { const zero=(ph>=2&&((i===2||j===2)))||(ph>=3); s=zero?'0':(i<j?['−F','−E','−D'][i+j-1]:['−F','−E','−D'][i+j-1]); col=zero?'#16a34a':'#94a3b8'; }
   D.tm(c,s,x,y,{s:20,c:col}); }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,560,400,370,90,'#16a34a',{f:'#f0fdf4'}); D.tm(c,'B = C = ∫y² dm = ∫z² dm',745,430,{s:19,c:'#14532d'}); D.tm(c,'A = ∫(y²+z²) dm = 2B',745,464,{s:19,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

B_DISQUE = r'''{W:960,H:540,phases:[
 {t:"On découpe le disque en couronnes de rayon r et d’épaisseur dr.",d:4},
 {t:"Masse d’une couronne : dm = μ_4 · 2πr · dr.",d:4},
 {t:"Chaque couronne est à la distance r de l’axe : dJ = r² dm.",d:4},
 {t:"On somme de 0 à R_4 : J = 2πμ_4 R_4⁴ / 4.",d:4},
 {t:"Avec m_4 = μ_4 π R_4² : J_scie = m_4 R_4² / 2.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  const cx=280,cy=275,R=190; const n=ph===0?Math.floor(K.ease(p)*12)+1:12;
  for(let k=n;k>=1;k--){ const r=R*k/12; c.fillStyle=k%2?'#c7d2fe':'#e0e7ff'; c.beginPath(); c.arc(cx,cy,r,0,7); c.fill(); }
  c.strokeStyle='#4338ca'; c.lineWidth=2.5; c.beginPath(); c.arc(cx,cy,R,0,7); c.stroke();
  const kk=ph>=1?7:0; if(ph>=1){ const r1=R*(kk-1)/12, r2=R*kk/12; c.fillStyle='rgba(219,39,119,.75)'; c.beginPath(); c.arc(cx,cy,r2,0,7); c.arc(cx,cy,r1,2*Math.PI,0,true); c.fill(); D.cote(c,cx,cy,cx+r2*Math.cos(-.6),cy+r2*Math.sin(-.6),'r','#be185d'); D.pastille(c,'dr',cx+r2+18,cy+30,'#be185d',{s:13}); }
  c.fillStyle='#1e293b'; c.beginPath(); c.arc(cx,cy,5,0,7); c.fill();
  D.cote(c,cx,cy+R+26,cx+R,cy+R+26,'R_4','#475569');
  const fx=520; const L=[['dm = μ_4 · 2πr · dr',1],['dJ = r² dm = 2πμ_4 r³ dr',2],['J = 2πμ_4 ∫₀^{R4} r³ dr = πμ_4 R_4⁴/2',3],['m_4 = μ_4 π R_4²  ⇒  J_scie = m_4R_4²/2',4]];
  L.forEach(([s,k],i)=>{ if(ph>=k){ const a=ph===k?K.ease(p):1; c.globalAlpha=a; D.carte(c,fx,80+i*96,410,70,k===4?'#16a34a':'#4338ca',{f:k===4?'#f0fdf4':'#eef2ff',actif:k===4}); D.tm(c,s,fx+205,115+i*96,{s:19,c:k===4?'#14532d':'#312e81'}); c.globalAlpha=1; } });
  if(ph===4) D.pastille(c,'A.N. : J_scie = 3,86·10⁻¹ kg·m²',fx+205,470,'#16a34a',{s:15});
 }}'''

B_JEQ = r'''{W:960,H:540,phases:[
 {t:"Rotor : E_c(mot/3) = ½ J_m ω_m².",d:3.5},
 {t:"Scie + arbre (+ poulie négligée) : E_c(4/3) = ½ (J_scie + J_arbre) ω_{4/3}².",d:4.5},
 {t:"Rapport 1 : ω_{4/3} = ω_m. Les inerties s’ajoutent telles quelles.",d:4},
 {t:"J_éq = J_m + J_scie + J_arbre ≈ 0,486 kg·m².",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  const base=440, sc=700; // px par kg·m²
  const vals=[['J_m',0.1,'#16a34a',0],['J_scie',0.386,'#4338ca',1],['J_arbre',0.000126,'#db2777',1]];
  let y=base; const bx=520, bw=150;
  vals.forEach(([n,v,col,k],i)=>{ if(ph<k) return; const h=Math.max(3,v*sc)*(ph===k&&ph<2?K.ease(p):1); y-=h; c.fillStyle=col; c.fillRect(bx,y,bw,h); D.t(c,n.replace('_',' '),bx-20,y+h/2,{s:15,c:col,a:'right',w:800}); D.t(c,(v<.001?'1,26·10⁻⁴':String(v).replace('.',','))+' kg·m²',bx+bw+20,y+h/2,{s:15,c:col,a:'left',w:800}); });
  D.bati(c,bx-30,base,bw+60);
  // deux petites roues tournantes
  D.engrenage(c,150,190,60,14,T*3,'#16a34a'); D.t(c,'rotor (J_m)',150,290,{s:14,c:'#15803d',w:800});
  if(ph>=1){ c.save(); c.translate(330,190); c.rotate(T*3); c.fillStyle='#c7d2fe'; c.beginPath(); c.arc(0,0,88,0,7); c.fill(); c.strokeStyle='#4338ca'; c.lineWidth=2; c.stroke(); c.fillStyle='#ef4444'; c.beginPath(); c.arc(64,0,6,0,7); c.fill(); c.restore(); D.t(c,'scie + arbre',330,300,{s:14,c:'#4338ca',w:800}); }
  if(ph>=2){ D.carte(c,60,350,380,60,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'ω_{4/3} = r · ω_m = ω_m',250,380,{s:20,c:'#5b21b6'}); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,40,440,420,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'E_c(Σ/3) = ½ J_éq ω_m²,  J_éq ≈ 0,486 kg·m²',250,475,{s:18,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

B_TEC = r'''{W:960,H:540,phases:[
 {t:"Puissance extérieure : seule celle du couple moteur, P = C_m4 · ω_m.",d:4},
 {t:"Puissance intérieure nulle : liaisons parfaites, courroie sans glissement.",d:4.5},
 {t:"Exigence : la scie atteint 115 rad/s en 1 s (rampe).",d:4},
 {t:"TEC : J_éq ω_m ω̇_m = C_m4 ω_m ⇒ C_m4 = J_éq · ω̇_m ≈ 56 N·m.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff');
  if(ph<=1){ D.carte(c,80,90,360,140,'#2563eb',{f:'#eff6ff',actif:ph===0}); D.t(c,'actions extérieures',260,120,{s:15,c:'#1d4ed8',w:800}); D.tm(c,'P_{ext→Σ/3} = C_{m4} · ω_m',260,175,{s:22,c:'#1e3a8a'});
   D.carte(c,520,90,360,140,'#16a34a',{f:'#f0fdf4',actif:ph===1,al:ph>=1?1:.3}); D.t(c,'actions intérieures',700,120,{s:15,c:'#15803d',w:800}); D.tm(c,'P_{int} = 0',700,175,{s:24,c:'#14532d'});
   if(ph===1){ ['pivots parfaits : pas de frottement','courroie inextensible, sans glissement','rendement pris égal à 1'].forEach((s,i)=>D.t(c,'• '+s,540,280+i*34,{s:16,c:'#334155',a:'left'})); }
   if(ph===0){ D.poulie(c,260,350,60,T*4); D.moment(c,260,350,90,-2.5,-1.2,'#2563eb',4,'C_{m4}'); } }
  if(ph>=2){ const ox=90, oy=430, W=380, H=300; D.fl(c,ox,oy,ox+W+30,oy,'#334155',2.2,11); D.fl(c,ox,oy,ox,oy-H-30,'#334155',2.2,11); D.tm(c,'t (s)',ox+W+30,oy+24,{s:16}); D.tm(c,'ω_m (rad/s)',ox+70,oy-H-34,{s:16});
   const k=ph===2?K.ease(p):1; c.strokeStyle='#4338ca'; c.lineWidth=4; c.beginPath(); c.moveTo(ox,oy); const tt=1.5*k; if(tt<=1) c.lineTo(ox+tt/1.5*W,oy-tt*115/130*H); else { c.lineTo(ox+W/1.5,oy-115/130*H); c.lineTo(ox+tt/1.5*W,oy-115/130*H); } c.stroke();
   c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(ox+W/1.5,oy); c.lineTo(ox+W/1.5,oy-115/130*H); c.lineTo(ox,oy-115/130*H); c.stroke(); c.setLineDash([]); D.t(c,'1',ox+W/1.5,oy+18,{s:14}); D.t(c,'115',ox-22,oy-115/130*H,{s:14});
   D.pastille(c,'ω̇_m = 115 rad/s²',ox+W*.35,oy-H*.35,'#4338ca',{s:15}); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,520,140,400,90,'#2563eb',{f:'#eff6ff'}); D.tm(c,'J_éq ω_m ω̇_m = C_{m4} ω_m',720,185,{s:22,c:'#1e3a8a'}); D.carte(c,520,260,400,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'C_{m4} = J_éq · ω̇_m',720,295,{s:22,c:'#14532d'}); D.tm(c,'= 0,486 × 115 ≈ 56 N·m',720,335,{s:22,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

B_VERIN = r'''{W:960,H:540,phases:[
 {t:"Vérin double effet : l’air sous pression pousse sur toute la surface du piston.",d:4},
 {t:"Effort développé : F = p · S, avec S = πD²/4.",d:4},
 {t:"Deux vérins en parallèle : les efforts s’ajoutent, 2 p S.",d:4},
 {t:"Statique de {3+4} selon z : 2 p S = 400 + 100 = 500 N au minimum.",d:4.5},
 {t:"Ø32 : 2 × 0,4 × 804 ≈ 643 N ≥ 500 N. Course standard : 320 mm.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff'); D.grille(c,30);
  const ext=ph>=3?K.ease(Math.sin(T*.8)*.5+.5):0.35;
  function verin(x,y,k){ const L=300, h=70; c.fillStyle='#e2e8f0'; c.strokeStyle='#475569'; c.lineWidth=2.5; D.boite(c,x,y,L,h,10); c.fill(); c.stroke();
   const xp=x+40+ext*180; c.fillStyle='rgba(56,189,248,'+(.25+.35*(ph>=0?1:0))+')'; c.fillRect(x+4,y+4,xp-x-4,h-8);
   for(let i=0;i<8;i++){ const f=((T*1.5+i/8)%1); c.fillStyle='rgba(14,165,233,.6)'; c.beginPath(); c.arc(x+10+f*(xp-x-20),y+12+((i*37)%46),3,0,7); c.fill(); }
   c.fillStyle='#64748b'; c.fillRect(xp,y+6,18,h-12); c.fillStyle='#94a3b8'; c.fillRect(xp+18,y+h/2-8,L+60-(xp-x),16);
   if(ph>=0){ for(let i=0;i<4;i++) D.fl(c,xp-46,y+14+i*14,xp-4,y+14+i*14,'#0284c7',2,8); }
   if(ph>=1) D.force(c,x+L+70+ext*0,y+h/2,x+L+150,y+h/2,'#2563eb',6,k?'p·S':'p·S',{oy:-22});
   D.t(c,'p = 4 bar',x+70,y+h+18,{s:13,c:'#0284c7',w:800}); }
  verin(80,110,0); if(ph>=2) verin(80,250,1);
  if(ph>=1){ D.carte(c,600,60,320,70,'#4338ca',{f:'#eef2ff'}); D.tm(c,'F = p · S,  S = πD²/4',760,95,{s:20,c:'#312e81'}); }
  if(ph>=2){ D.pastille(c,'en parallèle : 2 p S',760,170,'#7c3aed',{s:15}); }
  if(ph>=3){ D.carte(c,600,210,320,120,'#ea580c',{f:'#fff7ed'}); D.t(c,'charges selon z',760,236,{s:14,c:'#9a3412',w:800}); D.tm(c,'poids (3)+(4)+moteur : 400 N',760,270,{s:17,c:'#9a3412'}); D.tm(c,'effort de coupe : 100 N',760,302,{s:17,c:'#9a3412'}); }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,80,400,840,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'2 × 0,4 MPa × π·32²/4 mm² ≈ 643 N ≥ 500 N',500,435,{s:21,c:'#14532d'}); D.tm(c,'deux vérins CP96 Ø32, course 320 mm (≥ 300 mm)',500,475,{s:19,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#1e1b4b','#312e81'); const cx=320,cy=200,R=140; c.save(); c.translate(cx,cy); c.rotate(T*2.5); const g=c.createRadialGradient(-40,-40,10,0,0,R); g.addColorStop(0,'#e0e7ff'); g.addColorStop(1,'#6366f1'); c.fillStyle=g; c.beginPath(); c.arc(0,0,R,0,7); c.fill();
 for(let k=0;k<12;k++){ c.strokeStyle='rgba(30,27,75,.35)'; c.lineWidth=1.5; c.beginPath(); c.arc(0,0,R*k/12,0,7); c.stroke(); } for(let k=0;k<48;k++){ c.rotate(2*Math.PI/48); c.fillStyle='#c7d2fe'; c.beginPath(); c.moveTo(R,0); c.lineTo(R+10,4); c.lineTo(R,8); c.fill(); } c.fillStyle='#f43f5e'; c.beginPath(); c.arc(R*.75,0,7,0,7); c.fill(); c.restore();
 c.fillStyle='#0f172a'; c.beginPath(); c.arc(cx,cy,12,0,7); c.fill(); D.tm(c,'J = m R² / 2',cx,cy+R+34,{s:22,c:'#e0e7ff'}); }'''

COURS = {
 'sections': [
  {'id': 'chaine4', 'court': 'La chaîne de l’axe 4', 'titre': 'La chaîne de puissance de la scie',
   'chapo': 'Un moteur asynchrone, deux poulies identiques, une courroie : la scie tourne à la vitesse du moteur.',
   'html': '<div id="anB1"></div>' + fbloc(f'r = {fr("ω<sub>3’/3</sub>", "ω<sub>1’/3</sub>")} = 1   ⇒   ω<sub>4/3</sub> = ω<sub>m</sub>', 'Rapport de transmission') + note('info', 'le repère R<sub>3</sub> lié au porte-scie est supposé galiléen : toutes les vitesses sont prises par rapport à (3).')},
  {'id': 'matrice', 'court': 'Matrice d’inertie', 'titre': 'Justifier la forme de la matrice d’inertie (B.1)',
   'chapo': 'Les symétries de la pièce suffisent : pas besoin du moindre calcul d’intégrale.',
   'html': '<div id="anB2"></div>' + fbloc(f'Ī<sub>G4</sub>(scie) = ( J<sub>scie</sub>  0  0 ; 0  J<sub>scie</sub>/2  0 ; 0  0  J<sub>scie</sub>/2 )<sub>b4</sub>', 'Forme donnée par le sujet') + etapes(['Deux plans de symétrie matérielle, (G<sub>4</sub>, x, y) et (G<sub>4</sub>, x, z) : les trois produits d’inertie sont nuls → matrice diagonale.', 'Symétrie de révolution autour de x : ∫y² dm = ∫z² dm, donc B = C.', 'Disque mince (épaisseur négligée, x ≈ 0) : B = ∫(z² + x²) dm ≈ ∫z² dm et A = ∫(y² + z²) dm = 2B.']) + note('jury', 'B.1 demande une justification « rigoureuse ». Nomme les plans de symétrie et écris les intégrales : c’est ce qui rapporte les points, pas la phrase « par symétrie ».')},
  {'id': 'disque', 'court': 'Inertie d’un disque', 'titre': 'Calculer J_scie = m R²/2 (B.2)',
   'chapo': 'Le calcul classique par couronnes, avec la masse surfacique μ₄ proposée par le sujet.',
   'html': '<div id="anB3"></div>' + fbloc(f'J<sub>scie</sub> = ∫ r² dm = ∫<sub>0</sub><sup>R4</sup> r² · μ<sub>4</sub> 2πr dr = {fr("πμ<sub>4</sub>R<sub>4</sub><sup>4</sup>", "2")}   et   m<sub>4</sub> = μ<sub>4</sub>πR<sub>4</sub>²   ⇒   {cadre("J<sub>scie</sub> = " + fr("m<sub>4</sub>R<sub>4</sub>²", "2"))}', 'Calcul par couronnes') + note('astuce', 'retiens trois inerties : disque plein m R²/2, couronne mince m R², cylindre creux m(R² + r²)/2. Elles reviennent tous les ans.')},
  {'id': 'energie', 'court': 'Énergie cinétique', 'titre': 'Énergie cinétique et inertie équivalente (B.3 à B.6)',
   'chapo': 'Ramener tout ce qui tourne sur un seul arbre : celui du moteur.',
   'html': '<div id="anB4"></div>' + fbloc(f'E<sub>c</sub>(mot/3) = {fr(1,2)} J<sub>m</sub> ω<sub>m</sub>²     E<sub>c</sub>(4/3) = {fr(1,2)} (J<sub>scie</sub> + J<sub>arbre</sub>) ω<sub>4/3</sub>²', 'B.3 et B.4') + fbloc(f'ω<sub>4/3</sub> = ω<sub>m</sub>  ⇒  J<sub>4éq</sub> = J<sub>scie</sub> + J<sub>arbre</sub>     {cadre("J<sub>éq</sub> = J<sub>m</sub> + J<sub>scie</sub> + J<sub>arbre</sub> ≈ 0,486 kg·m²")}', 'B.5 et B.6') + note('info', 'avec un rapport r ≠ 1, chaque inertie serait multipliée par le carré du rapport : J<sub>éq</sub> = J<sub>m</sub> + r²(J<sub>scie</sub> + J<sub>arbre</sub>).')},
  {'id': 'puissances', 'court': 'Puissances et TEC', 'titre': 'Puissances et théorème de l’énergie cinétique (B.7 à B.9)',
   'chapo': 'Une seule puissance extérieure, aucune puissance intérieure : le TEC donne le couple en une ligne.',
   'html': '<div id="anB5"></div>' + fbloc(f'P<sub>ext→Σ/3</sub> = C<sub>m4</sub> · ω<sub>m</sub>     P<sub>int</sub> = 0', 'B.7 et B.8') + fbloc(f'{fr("d", "dt")}({fr(1,2)} J<sub>éq</sub> ω<sub>m</sub>²) = C<sub>m4</sub> ω<sub>m</sub>   ⇒   {cadre("C<sub>m4</sub> = J<sub>éq</sub> · ω̇<sub>m</sub> = 0,486 × 115 ≈ 56 N·m")}', 'B.9') + note('piege', 'P<sub>int</sub> = 0 se justifie par <b>deux</b> hypothèses : liaisons parfaites ET courroie sans glissement (et inextensible). Citer les deux.')},
  {'id': 'verins', 'court': 'Vérins pneumatiques', 'titre': 'Dimensionner les vérins de l’axe 3 (B.10)',
   'chapo': 'Isoler, faire le bilan, appliquer le PFS en régime permanent, puis choisir dans DT2.',
   'html': '<div id="anB6"></div>' + etapes(['On isole {(3)+(4)} (porte-scie, moteur, scie).', 'Bilan : pesanteur (≈ 400 N), glissière 2→3 (R·z = 0), deux vérins (2 p S selon +z), effort de coupe (100 N selon −z).', 'Régime permanent : théorème de la résultante statique projeté sur z : 2 p S − 400 − 100 = 0.', 'S<sub>min</sub> = 500/(2 × 0,4) = 625 mm² → D<sub>min</sub> ≈ 28,2 mm → Ø32 (premier diamètre DT2).', 'Vérification : 2 × 0,4 × π × 32²/4 ≈ 643 N ≥ 500 N. Course : 300 mm demandés → standard 320 mm.']) + note('piege', '4 bar = 0,4 MPa = 0,4 N/mm². Avec S en mm², on obtient directement des newtons. Un seul vérin Ø32 ne donne que 321 N : c’est bien la paire qui convient.') + note('jury', 'le corrigé s’arrête au diamètre. Donner aussi la <b>course</b> (320 mm, première course standard ≥ 300 mm) répond complètement à la question.')},
 ],
 'objectifs': '<ul><li>Justifier la forme d’une matrice d’inertie par les symétries.</li><li>Calculer un moment d’inertie par intégration.</li><li>Écrire une énergie cinétique et une inertie équivalente.</li><li>Appliquer le TEC ; dimensionner un vérin.</li></ul>',
 'competences': '<ul><li>Cinétique du solide.</li><li>Approche énergétique (puissances, TEC).</li><li>Statique et choix de composants (DT2).</li></ul>',
 'questions': '<p>B.1 à B.10 — <b>27,3 %</b> de réussite en 2026 : la partie la plus « rentable » après E.</p>',
 'trace': f'''<ul><li>Plan de symétrie matérielle ⇒ produits d’inertie correspondants nuls. Révolution autour de x ⇒ B = C.</li>
<li>Disque plein : J = m R²/2 (par couronnes dm = μ 2πr dr).</li>
<li>E<sub>c</sub> d’un solide en rotation autour d’un axe fixe : ½ J ω². Inertie ramenée : J<sub>éq</sub> = Σ J<sub>i</sub> (ω<sub>i</sub>/ω<sub>m</sub>)².</li>
<li>TEC : dE<sub>c</sub>/dt = P<sub>ext</sub> + P<sub>int</sub> ; P<sub>int</sub> = 0 si liaisons parfaites et pas de glissement.</li>
<li>Vérin : F = p·S ; n vérins en parallèle : n·p·S. Choisir le diamètre puis la course standard immédiatement supérieure.</li></ul>
<p><b>Valeurs du sujet :</b> J<sub>éq</sub> ≈ 0,486 kg·m² ; C<sub>m4</sub> ≈ 56 N·m ; 2 vérins Ø32, 643 N ≥ 500 N, course 320 mm.</p>''',
 'anims': {'anB1': B_CHAINE, 'anB2': B_SYM, 'anB3': B_DISQUE, 'anB4': B_JEQ, 'anB5': B_TEC, 'anB6': B_VERIN},
}

MISSIONS = [
 {'id': 'B1', 'q': 'B.1', 'titre': 'Forme diagonale de la matrice d’inertie', 'pts': 1.5,
  'enonce': 'Justifier de manière rigoureuse la forme diagonale et les relations entre les moments d’inertie de la matrice de la scie (4).',
  'qcm': {'q': 'Quels arguments sont nécessaires ? (plusieurs réponses)', 'multi': True, 'c': [('Deux plans de symétrie matérielle (G₄, x, y) et (G₄, x, z) annulent les produits d’inertie', True), ('La symétrie de révolution autour de x donne ∫y² dm = ∫z² dm', True), ('Le disque est mince : A = ∫(y²+z²) dm = 2B', True), ('La scie tourne vite, donc la matrice est diagonale', False), ('Le centre G₄ est sur l’axe, donc tous les termes sont égaux', False)]},
  'mini_titre': 'symétries et matrice', 'mini': '<div id="mB1"></div>',
  'reso': etapes(['Plans (G<sub>4</sub>, x, y) et (G<sub>4</sub>, x, z) de symétrie : à tout point (x, y, z) correspond (x, y, −z) et (x, −y, z) de même masse ⇒ ∫xz dm = ∫yz dm = ∫xy dm = 0.', 'Révolution autour de x : ∫y² dm = ∫z² dm ⇒ B = C.', 'Disque mince : x ≈ 0 ⇒ B = ∫(x² + z²) dm = ∫z² dm et A = ∫(y² + z²) dm = 2B. D’où A = J<sub>scie</sub>, B = C = J<sub>scie</sub>/2.']),
  'copie': 'Plans (G<sub>4</sub>,x,y) et (G<sub>4</sub>,x,z) de symétrie matérielle ⇒ produits d’inertie nuls ⇒ <span class="souligne">matrice diagonale</span>.<br>Révolution d’axe x : ∫y²dm = ∫z²dm ⇒ B = C. Disque mince (x ≈ 0) : A = ∫(y²+z²)dm = 2∫z²dm = 2B.<br><span class="encadre">A = J<sub>scie</sub> ; B = C = J<sub>scie</sub>/2</span>'},
 {'id': 'B2', 'q': 'B.2', 'titre': 'Montrer que J_scie = m₄ R₄² / 2', 'pts': 1.5,
  'enonce': 'Montrer que le moment d’inertie de la scie autour de (G<sub>4</sub>, x) est J<sub>scie</sub> = m<sub>4</sub>R<sub>4</sub>²/2 (on pourra noter μ<sub>4</sub> la masse surfacique). Vérification : avec J<sub>scie</sub> = 0,386 kg·m² et un diamètre de 700 mm, quelle masse a la scie ?',
  'donnees': ['Ø scie 700 mm (bdd)', 'J_scie = 3,86·10⁻¹ kg·m²'],
  'champs': [('masse m₄', 6.3, 'kg', .03)],
  'mini_titre': 'intégrer par couronnes', 'mini': '<div id="mB2"></div>',
  'reso': etapes(['Couronne de rayon r, d’épaisseur dr : dm = μ<sub>4</sub> 2πr dr.', 'J = ∫ r² dm = 2πμ<sub>4</sub> ∫<sub>0</sub><sup>R4</sup> r³ dr = πμ<sub>4</sub>R<sub>4</sub><sup>4</sup>/2.', 'm<sub>4</sub> = μ<sub>4</sub>πR<sub>4</sub>² ⇒ J<sub>scie</sub> = m<sub>4</sub>R<sub>4</sub>²/2.', 'Vérification : m<sub>4</sub> = 2J/R² = 2 × 0,386/0,35² ≈ 6,3 kg (plausible pour une lame de 700 mm).']),
  'copie': 'dm = μ<sub>4</sub>·dS = μ<sub>4</sub>·2πr·dr (couronne). J = ∫r²dm = 2πμ<sub>4</sub>∫<sub>0</sub><sup>R4</sup>r³dr = πμ<sub>4</sub>R<sub>4</sub><sup>4</sup>/2<br>Or m<sub>4</sub> = μ<sub>4</sub>·πR<sub>4</sub>² ⇒ <span class="encadre">J<sub>scie</sub> = m<sub>4</sub>R<sub>4</sub>²/2</span>'},
 {'id': 'B3', 'q': 'B.3', 'titre': 'Énergie cinétique du rotor', 'pts': .5,
  'enonce': 'Déterminer l’expression de l’énergie cinétique galiléenne du rotor moteur par rapport à (3), E<sub>c</sub>(mot/3), en fonction de J<sub>m</sub> et ω<sub>m</sub>. Puis la calculer pour ω<sub>m</sub> = 115 rad/s.',
  'donnees': ['J_m = 0,1 kg·m²', 'ω_m = 115 rad/s'],
  'champs': [('E_c(mot/3)', 661.25, 'J', .03)],
  'reso': etapes(['Rotation autour d’un axe fixe dans R<sub>3</sub> : E<sub>c</sub>(mot/3) = ½ J<sub>m</sub> ω<sub>m</sub>².', 'A.N. : ½ × 0,1 × 115² ≈ 661 J.']),
  'copie': '<span class="encadre">E<sub>c</sub>(mot/3) = ½·J<sub>m</sub>·ω<sub>m</sub>²</span>'},
 {'id': 'B4', 'q': 'B.4', 'titre': 'Énergie cinétique de {scie + arbre + poulie}', 'pts': .5,
  'enonce': 'Déterminer E<sub>c</sub>(4/3) de l’ensemble {scie (4) + arbre porte-scie + poulie (3’)} en fonction de J<sub>scie</sub>, J<sub>arbre scie</sub> et ω<sub>4/3</sub>.',
  'qcm': {'q': 'Quelle expression ?', 'c': [('½ (J<sub>scie</sub> + J<sub>arbre scie</sub>) ω<sub>4/3</sub>²', True), ('½ J<sub>scie</sub> ω<sub>4/3</sub>² (l’arbre est négligé)', False), ('(J<sub>scie</sub> + J<sub>arbre scie</sub>) ω<sub>4/3</sub>', False), ('½ m<sub>4</sub> R<sub>4</sub>² ω<sub>4/3</sub>', False)]},
  'reso': etapes(['Les solides tournent ensemble autour de (G<sub>4</sub>, x) ; l’inertie de la poulie (3’) est négligée (énoncé).', 'E<sub>c</sub>(4/3) = ½ (J<sub>scie</sub> + J<sub>arbre scie</sub>) ω<sub>4/3</sub>².']),
  'copie': '<span class="encadre">E<sub>c</sub>(4/3) = ½·(J<sub>scie</sub> + J<sub>arbre scie</sub>)·ω<sub>4/3</sub>²</span> (inertie de 3’ négligée)'},
 {'id': 'B5', 'q': 'B.5', 'titre': 'Inertie J_4éq ramenée sur l’arbre moteur', 'pts': .5,
  'enonce': 'Exprimer E<sub>c</sub>(4/3) sous la forme ½ J<sub>4éq</sub> ω<sub>m</sub>², puis calculer J<sub>4éq</sub>.',
  'donnees': ['r = 1', 'J_scie = 0,386 kg·m²', 'J_arbre = 1,26·10⁻⁴ kg·m²'],
  'champs': [('J_4éq', 0.386126, 'kg·m²', .01)],
  'reso': etapes(['r = 1 ⇒ ω<sub>4/3</sub> = ω<sub>m</sub>.', 'J<sub>4éq</sub> = J<sub>scie</sub> + J<sub>arbre scie</sub> = 0,386 + 0,000126 ≈ 0,386 kg·m².']),
  'copie': 'r = 1 ⇒ ω<sub>4/3</sub> = ω<sub>m</sub> : E<sub>c</sub>(4/3) = ½(J<sub>scie</sub>+J<sub>arbre</sub>)ω<sub>m</sub>² ⇒ <span class="encadre">J<sub>4éq</sub> = J<sub>scie</sub> + J<sub>arbre scie</sub></span>'},
 {'id': 'B6', 'q': 'B.6', 'titre': 'Inertie équivalente de tout le système Σ', 'pts': .5,
  'enonce': 'En déduire E<sub>c</sub>(Σ/3) = ½ J<sub>éq</sub> ω<sub>m</sub>², avec J<sub>éq</sub> en fonction de J<sub>m</sub>, J<sub>scie</sub>, J<sub>arbre scie</sub>. Calculer J<sub>éq</sub>.',
  'champs': [('J_éq', 0.486, 'kg·m²', .01)],
  'mini_titre': 'additionner des énergies', 'mini': '<div id="mB6"></div><p>L’énergie cinétique est additive : on additionne celle de chaque solide, puis on factorise ½ ω<sub>m</sub>².</p>',
  'reso': etapes(['E<sub>c</sub>(Σ/3) = E<sub>c</sub>(mot/3) + E<sub>c</sub>(4/3) (courroie de masse négligeable).', 'J<sub>éq</sub> = J<sub>m</sub> + J<sub>scie</sub> + J<sub>arbre scie</sub> = 0,1 + 0,386 + 0,000126 ≈ 0,486 kg·m².']),
  'copie': 'E<sub>c</sub>(Σ/3) = E<sub>c</sub>(mot/3) + E<sub>c</sub>(4/3) = ½(J<sub>m</sub>+J<sub>scie</sub>+J<sub>arbre</sub>)ω<sub>m</sub>²<br><span class="encadre">J<sub>éq</sub> = J<sub>m</sub> + J<sub>scie</sub> + J<sub>arbre scie</sub> ≈ 0,486 kg·m²</span>'},
 {'id': 'B7', 'q': 'B.7', 'titre': 'Puissance des actions extérieures', 'pts': .5,
  'enonce': 'Donner l’expression de la puissance galiléenne développée par les actions extérieures au système isolé Σ (phase de mise en rotation, C<sub>r</sub> = 0).',
  'qcm': {'q': 'P<sub>ext→Σ/3</sub> = ?', 'c': [('C<sub>m4</sub> · ω<sub>m</sub>', True), ('C<sub>m4</sub> · ω<sub>m</sub> − C<sub>r</sub> · ω<sub>m</sub>', False), ('½ J<sub>éq</sub> ω<sub>m</sub>²', False), ('m<sub>4</sub> g · V<sub>G4</sub>', False)]},
  'reso': etapes(['Seule action extérieure qui travaille : le couple moteur (stator lié à 3, galiléen).', 'Pesanteur : G<sub>4</sub> fixe dans R<sub>3</sub>, puissance nulle. C<sub>r</sub> = 0 pendant la mise en rotation.', 'P<sub>ext→Σ/3</sub> = C<sub>m4</sub> ω<sub>m</sub>.']),
  'copie': '<span class="encadre">P<sub>ext→Σ/3</sub> = C<sub>m4</sub>·ω<sub>m</sub></span> (pesanteur : centres fixes ; C<sub>r</sub> = 0)'},
 {'id': 'B8', 'q': 'B.8', 'titre': 'Pourquoi la puissance intérieure est nulle', 'pts': .5,
  'enonce': 'Justifier que la puissance développée par les actions mécaniques intérieures à Σ est nulle.',
  'qcm': {'q': 'Quelles justifications ? (plusieurs réponses)', 'multi': True, 'c': [('Les liaisons sont supposées parfaites', True), ('La courroie est inextensible et ne glisse pas sur les poulies', True), ('Le rendement de la chaîne est pris égal à 1', True), ('La scie tourne à vitesse constante', False), ('Le moteur est asynchrone', False)]},
  'reso': etapes(['Liaisons parfaites : pas de dissipation dans les pivots.', 'Courroie inextensible sans glissement : pas de dissipation au contact poulie/courroie.', 'D’où P<sub>int</sub> = 0 (cohérent avec η = 1).']),
  'copie': 'Liaisons parfaites + courroie inextensible sans glissement (η = 1) ⇒ <span class="encadre">P<sub>int</sub> = 0</span>'},
 {'id': 'B9', 'q': 'B.9', 'titre': 'Couple moteur pour 115 rad/s en 1 s', 'pts': 1.5,
  'enonce': 'Appliquer le TEC à Σ et calculer C<sub>m4</sub> permettant d’atteindre 115 rad·s⁻¹ en 1 s. Conclure sur l’exigence Id 1.2.4.1.',
  'donnees': ['J_éq = 0,486 kg·m²', '0 → 115 rad/s en 1 s'],
  'champs': [('C_m4', 55.9, 'N·m', .02)],
  'mini_titre': 'TEC en régime transitoire', 'mini': '<div id="mB9"></div>',
  'reso': etapes(['TEC : d/dt(½ J<sub>éq</sub> ω<sub>m</sub>²) = C<sub>m4</sub> ω<sub>m</sub> ⇒ J<sub>éq</sub> ω̇<sub>m</sub> = C<sub>m4</sub>.', 'ω̇<sub>m</sub> = 115/1 = 115 rad·s⁻².', 'C<sub>m4</sub> = 0,486 × 115 ≈ <b>56 N·m</b> : le moteur doit fournir au moins ce couple au démarrage ; c’est le cas, l’exigence est vérifiée (corrigé).']),
  'copie': 'TEC à Σ dans R<sub>3</sub> : J<sub>éq</sub>·ω<sub>m</sub>·ω̇<sub>m</sub> = C<sub>m4</sub>·ω<sub>m</sub> + 0 ⇒ C<sub>m4</sub> = J<sub>éq</sub>·ω̇<sub>m</sub><br>C<sub>m4</sub> = 0,486 × 115/1 ≈ <span class="encadre">56 N·m</span> ⇒ exigence Id 1.2.4.1 vérifiée.'},
 {'id': 'B10', 'q': 'B.10', 'titre': 'Diamètre et course des vérins (DT2)', 'pts': 2,
  'enonce': 'Déterminer les caractéristiques des vérins (diamètre et course) en régime permanent (solides isolés, hypothèses, théorème) pour satisfaire Id 1.2.4.2 (effort de coupe 100 N) et Id 1.2.3.1 (charge 400 N).',
  'donnees': ['p = 4 bar', '2 vérins en parallèle', 'course c = 300 mm', 'F = 500 N à vaincre', 'DT2 : Ø32, 40, 50…'],
  'champs': [('effort des 2 vérins Ø32', 643, 'N', .02), ('course standard choisie', 320, 'mm', .001)],
  'mini_titre': 'pression, surface, effort', 'mini': '<div id="mB10"></div>',
  'reso': etapes(['On isole {(3)+(4)}. Hypothèses : régime permanent (statique), liaisons parfaites.', 'Bilan selon z : vérins 2 p S (+z), poids −400 N, coupe −100 N, glissière 2→3 sans composante z.', 'PFS, résultante projetée sur z : 2 p S − 500 = 0 ⇒ S ≥ 625 mm² ⇒ D ≥ 28,2 mm.', 'DT2 : Ø32 → 2 × 0,4 × 804,2 ≈ 643 N ≥ 500 N.', 'Course : c = 300 mm ⇒ course standard 320 mm.']),
  'copie': 'On isole {3+4} ; statique ; liaisons parfaites. PFS projeté sur z : 2·p·S − 400 − 100 = 0 ⇒ S<sub>min</sub> = 625 mm², D<sub>min</sub> ≈ 28,2 mm.<br>Ø32 : 2 × 0,4 × π·32²/4 ≈ 643 N ≥ 500 N.<br><span class="encadre">2 vérins CP96 Ø32, course 320 mm</span>'},
]

# schéma affiché en tête de chaque question du TP : (animation, étape, légende)
FIGURES = [(B_SYM, 0, 'La scie dans le repère (G4 ; x, y, z)'), (B_DISQUE, 1, 'Une couronne de rayon r et d’épaisseur dr'), (B_CHAINE, 1, 'Entraînement de la scie'), (B_CHAINE, 3, 'Entraînement de la scie'), (B_CHAINE, 2, 'Rapport de transmission'), (B_JEQ, 1, 'Les inerties en présence'), (B_CHAINE, 3, 'Actions extérieures à Σ'), (B_CHAINE, 1, 'Liaisons et courroie supposées parfaites'), (B_TEC, 2, 'Loi de vitesse exigée'), (B_VERIN, 2, 'Deux vérins en parallèle')]
for _m, _f in zip(MISSIONS, FIGURES): _m["fig"] = _f
TP = {'titre': 'TP — Partie B, question par question', 'sous': 'Matrice d’inertie, intégrale, énergie cinétique, TEC et vérins : les dix questions avec les vraies données.',
      'intro': note('info', 'les questions B.3 à B.8 sont courtes et très guidées : le jury les classe parmi les mieux traitées. Ne les saute jamais.'),
      'missions': MISSIONS, 'anims': {'mB1': B_SYM, 'mB2': B_DISQUE, 'mB6': B_JEQ, 'mB9': B_TEC, 'mB10': B_VERIN}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-b';
 const D2=[32,40,50,63,80,100,125], C2=[25,50,80,100,125,160,200,250,320,400,500,600,700,800];
 const CAS=[{n:'Axe du sujet',p:4,nb:2,F:500,c:300},{n:'Porte-outil léger',p:6,nb:1,F:380,c:90},{n:'Presse d’atelier',p:6,nb:2,F:2600,c:140},{n:'Bras de tri',p:5,nb:1,F:900,c:210},{n:'Table élévatrice',p:7,nb:4,F:9000,c:450}];
 function bon(k){ const Smin=k.F/(k.nb*k.p/10); const D=D2.find(d=>Math.PI*d*d/4>=Smin); const c=C2.find(x=>x>=k.c); return {D,c,Smin}; }
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie B</span><h2>Atelier pneumatique</h2><p>Cinq machines, cinq cahiers des charges. Choisis le plus petit diamètre du catalogue CP96 et la course standard qui conviennent. Le vérin doit soulever la charge, sans gaspiller d’air.</p><p><b>Record : ${best} / 500</b></p><button class="btn p" id="go">Ouvrir l’atelier</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 function manche(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i], b=bon(k); let d=null, c=null;
  el.innerHTML=`<div class="hud"><div class="k"><small>Machine</small>${i+1} / ${CAS.length}</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto"><small>Cas</small>${k.n}</div></div>
  <canvas id="cvb" style="width:100%;border-radius:16px;border:1px solid var(--ligne)"></canvas>
  <div class="cols"><div class="carte"><h4>Pression</h4><p><b>${k.p} bar</b> = ${(k.p/10).toFixed(1).replace('.',',')} MPa</p></div><div class="carte"><h4>Vérins en parallèle</h4><p><b>${k.nb}</b></p></div><div class="carte"><h4>Effort à vaincre</h4><p><b>${k.F} N</b></p></div><div class="carte"><h4>Course utile</h4><p><b>${k.c} mm</b></p></div></div>
  <p style="font-weight:800;margin:8px 0">Diamètre</p><div class="qcm" id="qd" style="grid-template-columns:repeat(7,1fr)">${D2.map(x=>`<button data-v="${x}">Ø${x}</button>`).join('')}</div>
  <p style="font-weight:800;margin:8px 0">Course standard</p><div class="qcm" id="qc" style="grid-template-columns:repeat(7,1fr)">${C2.map(x=>`<button data-v="${x}">${x}</button>`).join('')}</div>
  <div class="suite"><span class="retour"></span><button class="btn p" id="ok" disabled>Tester</button></div>`;
  const cv=el.querySelector('#cvb'), cx=K.canvas(cv,900,200); let T=0, t0=null, raf=0, test=null;
  function dessine(){ const Dd=K.D; Dd.fond(cx,'#f8fafc','#eef2ff'); const dd=d||32; const h=Math.min(60,dd*.5); const nb=Math.min(k.nb,4);
   const levee=test===null?0:(test.ok?K.ease(Math.min(1,T/1.4))*90:Math.sin(Math.min(1,T)*Math.PI)*12);
   cx.fillStyle='#ea580c'; Dd.boite(cx,250,30-levee+50,400,40,8); cx.fill(); Dd.t(cx,k.F+' N',450,100-levee,{s:16,c:'#fff',w:800});
   for(let j=0;j<nb;j++){ const x=290+j*(320/Math.max(1,nb-1||1)); const xx=nb===1?450:x; cx.fillStyle='#cbd5e1'; cx.fillRect(xx-h/2,150,h,40); cx.strokeStyle='#475569'; cx.strokeRect(xx-h/2,150,h,40); cx.fillStyle='#94a3b8'; cx.fillRect(xx-5,120-levee,10,32+levee); }
   Dd.bati(cx,200,192,500);
   if(test) Dd.pastille(cx,test.ok?(test.trop?'ça soulève, mais surdimensionné':'ça soulève juste ce qu’il faut'):'effort insuffisant : la charge ne monte pas',450,22,test.ok?(test.trop?'#d97706':'#16a34a'):'#dc2626',{s:14}); }
  function boucle(ts){ raf=requestAnimationFrame(boucle); if(t0===null) t0=ts; T=(ts-t0)/1000; dessine(); if(!document.body.contains(cv)) cancelAnimationFrame(raf); } raf=requestAnimationFrame(boucle);
  const maj=()=>{ el.querySelector('#ok').disabled=!(d&&c); };
  el.querySelectorAll('#qd button').forEach(bt=>bt.onclick=()=>{ if(test) return; el.querySelectorAll('#qd button').forEach(z=>z.classList.remove('choisi')); bt.classList.add('choisi'); d=+bt.dataset.v; maj(); });
  el.querySelectorAll('#qc button').forEach(bt=>bt.onclick=()=>{ if(test) return; el.querySelectorAll('#qc button').forEach(z=>z.classList.remove('choisi')); bt.classList.add('choisi'); c=+bt.dataset.v; maj(); });
  el.querySelector('#ok').onclick=()=>{ const F=k.nb*k.p/10*Math.PI*d*d/4; const ok=F>=k.F, trop=d>b.D; test={ok,trop}; t0=null; let g=0;
   if(ok&&!trop) g+=60; else if(ok) g+=25; if(c===b.c) g+=40; else if(c>b.c) g+=10;
   const r=el.querySelector('.retour'); r.className='retour '+(g>=100?'ok':'ko'); r.innerHTML=`Effort obtenu ${Math.round(F)} N pour ${k.F} N demandés. Attendu : Ø${b.D} (S ≥ ${Math.round(b.Smin)} mm²) et course ${b.c} mm. +${g}`;
   el.querySelector('#ok').disabled=true; setTimeout(()=>{ cancelAnimationFrame(raf); manche(i+1,sc+g); },4500); };
 }
 function fin(sc){ const best=Math.max(sc,K.get(cle,0)); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Atelier fermé</span><div class="big" style="margin:12px 0">${sc} / 500</div><p>60 points pour le bon diamètre, 40 pour la bonne course. Record : ${best}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 accueil();
})();
K.jeu.duel('jeu2',{cle:'jeu-b2',titre:'Inerties en duel',sous:'Duel express',temps:9,n:12,regle:'Inertie, énergie cinétique, puissances : réponds vite et juste.',Q:[
 {q:'Inertie d’un disque plein autour de son axe :',c:['m R²/2','m R²','m R²/4','2 m R²/5'],r:0},
 {q:'Inertie d’une couronne mince de rayon R :',c:['m R²','m R²/2','m R²/3','0'],r:0},
 {q:'Un plan de symétrie (G, x, y) annule…',c:['∫xz dm et ∫yz dm','∫xy dm','A, B et C','rien'],r:0,ex:'z change de signe, x et y non.'},
 {q:'Révolution autour de x : on en déduit…',c:['B = C','A = B','A = 0','B = 2C'],r:0},
 {q:'E_c d’un solide en rotation autour d’un axe fixe :',c:['½ J ω²','J ω','½ J ω','J ω²'],r:0},
 {q:'Rapport r = 2 entre la scie et le moteur : J_scie ramenée vaut…',c:['4 J_scie','2 J_scie','J_scie/2','J_scie'],r:0,ex:'On multiplie par r².'},
 {q:'P_int = 0 si…',c:['liaisons parfaites et pas de glissement','vitesse constante','le moteur est puissant','toujours'],r:0},
 {q:'4 bar en MPa :',c:['0,4','4','40','0,04'],r:0},
 {q:'Surface d’un piston Ø32 :',c:['≈ 804 mm²','≈ 100 mm²','≈ 3217 mm²','≈ 32 mm²'],r:0},
 {q:'Effort d’un vérin Ø32 à 4 bar :',c:['≈ 321 N','≈ 3217 N','≈ 32 N','≈ 128 N'],r:0},
 {q:'Course demandée 300 mm, catalogue 250/320/400 :',c:['320','250','400','300'],r:0},
 {q:'C_m4 pour J_éq = 0,486 kg·m² et ω̇ = 115 rad/s² :',c:['≈ 56 N·m','≈ 237 N·m','≈ 0,0042 N·m','≈ 5,6 N·m'],r:0},
 {q:'Le TEC s’écrit :',c:['dE_c/dt = P_ext + P_int','E_c = P_ext','dE_c/dt = 0','P_ext = P_int'],r:0}]});
'''
JEU = {'titre': 'Atelier pneumatique', 'sous': 'Choisis diamètre et course comme dans DT2 : la charge doit monter, sans surdimensionner.', 'chips': ['5 machines', 'Catalogue CP96', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : inerties en duel</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie B', 'sous': '12 questions, note sur 20.', 'texte': 'Inertie, énergie cinétique, TEC et vérins. Tolérance de 3 % sur les valeurs.', 'duree': 1500, 'chips': ['25 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'B.1',q:'Pourquoi la matrice d’inertie de la scie est-elle diagonale ?',c:['Deux plans de symétrie matérielle passant par l’axe','La scie tourne vite','G₄ est le centre de gravité','Le disque est en acier'],r:0},
 {tag:'B.1',q:'La symétrie de révolution autour de x impose…',c:['B = C','A = B','A = C','A = B = C'],r:0},
 {tag:'B.2',q:'Masse d’une couronne de rayon r et d’épaisseur dr :',c:['μ 2πr dr','μ πr² dr','μ 2πr','μ dr'],r:0},
 {tag:'B.2',q:'Résultat de ∫₀^R r³ dr :',c:['R⁴/4','R³/3','R⁴','4R³'],r:0},
 {tag:'B.3',type:'num',q:'E_c du rotor (J) pour J_m = 0,1 kg·m² et ω = 115 rad/s ?',r:661.25,rs:'661',u:'J'},
 {tag:'B.5',q:'Avec r = 1, J_4éq vaut…',c:['J_scie + J_arbre','(J_scie + J_arbre)/2','J_scie × J_arbre','J_m + J_scie'],r:0},
 {tag:'B.6',type:'num',q:'J_éq (kg·m²) ?',r:0.486,rs:'0,486',u:'kg·m²'},
 {tag:'B.7',q:'P_ext→Σ/3 pendant la mise en rotation :',c:['C_m4 ω_m','C_m4 ω_m − C_r ω_m','0','½ J_éq ω_m²'],r:0},
 {tag:'B.8',q:'P_int = 0 car…',c:['liaisons parfaites, courroie sans glissement','la vitesse est constante','le repère est galiléen','la scie est symétrique'],r:0},
 {tag:'B.9',type:'num',q:'C_m4 (N·m) pour 115 rad/s en 1 s ?',r:55.9,rs:'56',u:'N·m'},
 {tag:'B.10',type:'num',q:'Effort total des deux vérins Ø32 à 4 bar (N) ?',r:643,rs:'643',u:'N'},
 {tag:'B.10',q:'Vérins retenus :',c:['2 × Ø32, course 320 mm','2 × Ø25, course 300 mm','1 × Ø32, course 320 mm','2 × Ø40, course 250 mm'],r:0,ex:'Un seul Ø32 ne donne que 321 N ; 250 mm est trop court.'}]'''}

VIDEO = [
 {'titre': 'C’est pas sorcier — Les forces et l’équilibre', 'desc': 'Pour revoir de façon intuitive ce qu’est une action mécanique et comment des efforts s’équilibrent, avant la statique des vérins.', 'url': 'https://www.youtube.com/results?search_query=c%27est+pas+sorcier+forces+%C3%A9quilibre', 'tag': 'C’est pas sorcier'},
 {'titre': 'Le vérin pneumatique double effet en animation', 'desc': 'Chambres, piston, distributeur : visualiser F = p·S avant de choisir un diamètre.', 'url': 'https://www.youtube.com/results?search_query=v%C3%A9rin+pneumatique+double+effet+fonctionnement', 'tag': 'Technologie'},
]

S = {'court': 'Partie B', 'titre': 'Partie B — Cinétique de la scie et vérins pneumatiques', 'couleurs': ('#4f46e5', '#3730a3', '#e0e7ff'),
 'sous': 'Matrice d’inertie, intégrale d’un disque, énergie cinétique, théorème de l’énergie cinétique, puis dimensionnement des vérins : les dix questions de la partie B.',
 'chips': ['<b>10</b> questions', '<b>27,3 %</b> de réussite en 2026', '6 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL, 'video': VIDEO,
 'video_chapo': 'Les liens ouvrent une recherche YouTube sur l’épisode ou la notion.'}
