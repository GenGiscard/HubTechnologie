# Parties 6 et 7 — Effort de coupe 12 000 N : statique, vérin, RDM de l'axe, synthèse
from gen import fr, vec, cadre, note, fbloc, etapes, svg

E_2F = r'''{W:960,H:540,phases:[
 {t:"On isole l’excentrique mené. Pesanteur et frottements négligés.",d:4},
 {t:"Deux actions seulement : pivot en P (bâti) et pivot en N (lame). Modèle plan : deux forces.",d:5},
 {t:"Solide en équilibre sous deux forces : même droite d’action, (PN), sens opposés, même norme.",d:5},
 {t:"PN = −j·z5 : la droite d’action est (N, z5), inclinée de γ = −38°.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8'); D.grille(c,30);
  const P=[420,330], g=-38*Math.PI/180; const z5=[Math.sin(g),-Math.cos(g)]; const N=[P[0]+150*z5[0]*-1*-1,P[1]+150*z5[1]];
  { const cx=(P[0]+N[0])/2, cy=(P[1]+N[1])/2, gr=c.createRadialGradient(cx-40,cy-40,5,cx,cy,130); gr.addColorStop(0,'#fef3c7'); gr.addColorStop(1,'#f59e0b'); c.save(); SUP.ombre(c,16,6,.22); c.fillStyle=gr; c.beginPath(); c.arc(cx,cy,110,0,7); c.fill(); c.restore(); c.strokeStyle='#b45309'; c.lineWidth=2.5; c.stroke(); } D.t(c,'excentrique mené (agrandi)',(P[0]+N[0])/2,(P[1]+N[1])/2+140,{s:14,c:'#92400e',w:800});
  [[P,'P'],[N,'N']].forEach(([X,n])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.arc(X[0],X[1],8,0,7); c.fill(); c.stroke(); D.tm(c,n,X[0]-22,X[1]+4,{s:20}); });
  if(ph>=2){ c.setLineDash([8,6]); c.strokeStyle='#db2777'; c.lineWidth=2; c.beginPath(); c.moveTo(P[0]-z5[0]*220,P[1]-z5[1]*220); c.lineTo(N[0]+z5[0]*220,N[1]+z5[1]*220); c.stroke(); c.setLineDash([]); }
  if(ph>=1){ const L=ph>=2?110:70, d=ph>=2?z5:[.8,.3]; D.force(c,N[0],N[1],N[0]+d[0]*L,N[1]+d[1]*L,'#db2777',6,'lame → mené',{ox:70}); D.force(c,P[0],P[1],P[0]-d[0]*L,P[1]-(ph>=2?d[1]:-.6)*L,'#2563eb',6,'bâti → mené',{ox:-70}); }
  if(ph>=3){ D.repere&&0; const O=[760,150]; D.fl(c,O[0],O[1],O[0]+90,O[1],'#334155',2,10); D.tm(c,'x_1',O[0]+108,O[1],{s:17}); D.fl(c,O[0],O[1],O[0],O[1]-90,'#334155',2,10); D.tm(c,'z_1',O[0],O[1]-106,{s:17});
   D.fl(c,O[0],O[1],O[0]+90*z5[0],O[1]+90*z5[1],'#db2777',2.6,11); D.tm(c,'z_5',O[0]+108*z5[0],O[1]+108*z5[1]-6,{s:17,c:'#db2777'}); D.pastille(c,'γ = −38°',O[0]+20,O[1]+40,'#db2777',{s:13}); }
 }}'''

E_LAME = r'''{W:960,H:540,phases:[
 {t:"On isole la lame et le porte-lame supérieurs. Trois actions mécaniques.",d:4},
 {t:"Coupe en F : Fcoupe·z1 = 12 000 N. Mené en N : force portée par z5.",d:4.5},
 {t:"Menant en M : Fx·x1 + Fz·z1. TRS sur x1 : Fx + Fmené·sin γ = 0.",d:5},
 {t:"TMS en M sur y1 : élimine l’action en M et donne Fx = Fcoupe(q − s)tan γ / (k + m tan γ).",d:6},
 {t:"A.N. : Fx ≈ −7 420 N. Couple au pivot L : CL = j·|Fx| ≈ 7,4 N·m (j = 1 mm).",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const M=[260,180], N=[260+92*3.2,180+45*3.2], Q=[260-5*3.2,180+90*3.2], F=[Q[0]+50*3.2,Q[1]];
  c.save(); SUP.ombre(c,14,6,.2); c.fillStyle=SUP.lin(c,0,M[1]-30,0,F[1]+14,[[0,'#ccfbf1'],[1,'#5eead4']]); c.strokeStyle='#0d9488'; c.lineWidth=2.5; c.beginPath(); c.moveTo(M[0]-40,M[1]-30); c.lineTo(N[0]+50,M[1]-30); c.lineTo(N[0]+50,F[1]+14); c.lineTo(Q[0]-30,F[1]+14); c.closePath(); c.fill(); c.restore(); c.stroke();
  c.strokeStyle=SUP.lin(c,0,Q[1]-4,0,Q[1]+4,[[0,'#f1f5f9'],[1,'#334155']]); c.lineWidth=9; c.lineCap='round'; c.beginPath(); c.moveTo(Q[0],Q[1]); c.lineTo(F[0],F[1]); c.stroke(); c.lineCap='butt'; D.t(c,'lame',(Q[0]+F[0])/2,Q[1]+30,{s:13,c:'#334155',w:800});
  [[M,'M'],[N,'N'],[Q,'Q'],[F,'F']].forEach(([X,n])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.2; c.beginPath(); c.arc(X[0],X[1],7,0,7); c.fill(); c.stroke(); D.tm(c,n,X[0]-20,X[1]-16,{s:19}); });
  if(ph>=1){ D.force(c,F[0],F[1]+90,F[0],F[1]+8,'#dc2626',6,'F_coupe',{ox:56}); const g=-38*Math.PI/180, z5=[Math.sin(g),-Math.cos(g)]; D.force(c,N[0]-z5[0]*110,N[1]-z5[1]*110,N[0],N[1],'#db2777',6,'F_mené',{ox:60}); }
  if(ph>=2){ D.force(c,M[0],M[1],M[0]-110,M[1],'#2563eb',6,'F_x',{oy:-22}); D.force(c,M[0],M[1],M[0],M[1]-70,'#2563eb',5,'F_z',{ox:-34}); }
  if(ph>=3){ D.carte(c,600,40,340,140,'#7c3aed',{f:'#f5f3ff',actif:ph===3}); D.t(c,'TMS en M · y1',770,66,{s:14,c:'#5b21b6',w:900}); D.tm(c,'(s − q)F_c + (k/tan γ + m)F_x = 0',770,104,{s:16,c:'#4c1d95'}); D.tm(c,'F_x = F_c (q − s) tan γ / (k + m tan γ)',770,146,{s:16,c:'#4c1d95'}); }
  if(ph>=4){ c.globalAlpha=K.ease(p); D.carte(c,600,210,340,150,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'tan(−38°) = −0,781',770,244,{s:17,c:'#14532d'}); D.tm(c,'F_x = 12 000 × (−35,2)/56,8',770,280,{s:17,c:'#14532d'}); D.tm(c,'≈ −7 420 N',770,314,{s:19,c:'#14532d'}); D.tm(c,'C_L = j·|F_x| ≈ 7,4 N·m',770,346,{s:17,c:'#166534'}); c.globalAlpha=1; }
  D.t(c,'q = 50  s = 5  k = 92  m = 45  u = 90  (mm)',300,512,{s:13,c:'#64748b',w:700});
 }}'''

E_VERIN = r'''{W:960,H:540,phases:[
 {t:"Bras de levier mesuré sur le DR6 : 36 mm. Effort nécessaire : CL / 0,036 ≈ 205 N.",d:5},
 {t:"La coupe se fait en RENTRÉE de tige : l’air pousse sur la section annulaire.",d:4.5},
 {t:"S = π(25² − 10²)/4 ≈ 412 mm². À 6 bar et taux de charge 0,8 : 0,8 × 0,6 × 412 ≈ 198 N.",d:5.5},
 {t:"Simulation (fig. 14) : besoin maximal ≈ 200 N. Le vérin est juste à la limite.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const x=90,y=170,L=360,h=120, pos=ph>=1?.3+.15*Math.sin(T*1.5):.6; const xp=x+30+pos*(L-60);
  c.fillStyle=SUP.metal(c,0,y,0,y+h,'#cbd5e1'); c.strokeStyle='#475569'; c.lineWidth=2.5; D.boite(c,x,y,L,h,12); c.fill(); c.stroke();
  if(ph>=1){ c.fillStyle='rgba(56,189,248,.35)'; c.fillRect(xp+20,y+6,x+L-xp-26,h-12); for(let i=0;i<4;i++) D.fl(c,xp+90,y+22+i*26,xp+26,y+22+i*26,'#0284c7',2.2,9); }
  c.fillStyle='#64748b'; c.fillRect(xp,y+6,20,h-12); c.fillStyle='#94a3b8'; c.fillRect(xp+20,y+h/2-14,L+80-(xp-x),28); D.t(c,'tige Ø10',x+L+40,y+h/2-30,{s:13,c:'#475569',w:800}); D.t(c,'piston Ø25',xp+10,y-16,{s:13,c:'#475569',w:800});
  if(ph>=1) D.force(c,xp-10,y+h/2,xp-90,y+h/2,'#2563eb',6,'rentrée',{oy:-24});
  if(ph>=2){ const cx=230,cy=420; c.fillStyle='rgba(56,189,248,.4)'; c.beginPath(); c.arc(cx,cy,62,0,7); c.arc(cx,cy,25,2*Math.PI,0,true); c.fill(); c.strokeStyle='#0284c7'; c.lineWidth=2; c.beginPath(); c.arc(cx,cy,62,0,7); c.stroke(); c.beginPath(); c.arc(cx,cy,25,0,7); c.stroke(); D.t(c,'section annulaire',cx+150,cy,{s:14,c:'#0369a1',w:800}); }
  const box=(yy,s,col,on)=>{ D.carte(c,560,yy,370,64,col,{f:'#fff',actif:on}); D.tm(c,s,745,yy+32,{s:18,c:col}); };
  box(60,'E_nécessaire = 7,4 / 0,036 ≈ 205 N','#db2777',ph===0);
  if(ph>=2) box(150,'E_possible = 0,8·p·π(D² − d²)/4 ≈ 198 N','#0284c7',ph===2);
  if(ph>=3){ const gx=580,gy=420,gw=340,gh=150; c.strokeStyle='#94a3b8'; c.lineWidth=1; c.strokeRect(gx,gy-gh,gw,gh); const X=a=>gx+gw*(a+25)/55, Y=f=>gy-gh*f/250; c.strokeStyle='#db2777'; c.lineWidth=3; c.beginPath(); for(let a=-25;a<=30;a++){ const f=60+140*Math.pow((a+25)/55,1.6); a>-25?c.lineTo(X(a),Y(f)):c.moveTo(X(a),Y(f)); } c.stroke();
   c.setLineDash([6,5]); c.strokeStyle='#0284c7'; c.lineWidth=2; c.beginPath(); c.moveTo(gx,Y(198)); c.lineTo(gx+gw,Y(198)); c.stroke(); c.setLineDash([]); D.t(c,'198 N disponibles',gx+gw-70,Y(198)-12,{s:12,c:'#0284c7',w:800}); D.t(c,'fig. 14 (allure)',gx+60,gy-gh+14,{s:12,c:'#64748b',w:700});
   D.pastille(c,'198 N ≈ 200 N : limite',745,256,'#dc2626',{s:15}); }
 }}'''

E_3F = r'''{W:960,H:540,phases:[
 {t:"On isole le levier inférieur : trois forces, en O (axe), en S (arbre à cames) et en T (porte-lame, connue).",d:5},
 {t:"En S, contact galet / came sans frottement : la force passe par le centre de la came.",d:4.5},
 {t:"Trois forces non parallèles : concourantes. On prolonge T et S jusqu’au point I.",d:5},
 {t:"La force en O est portée par (OI). Le dynamique se ferme : ‖F_axe→levier‖ ≈ 18 000 N.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8'); D.grille(c,30);
  const Tp=[170,250], S=[520,110], Cc=[420,108], O=[430,360];
  c.save(); SUP.ombre(c,16,6,.22); c.fillStyle=SUP.lin(c,120,100,580,400,[[0,'#fef9c3'],[1,'#facc15']]); c.strokeStyle='#a16207'; c.lineWidth=2.5; c.beginPath(); c.moveTo(120,230); c.lineTo(250,230); c.lineTo(250,300); c.lineTo(390,300); c.lineTo(500,120); c.lineTo(560,100); c.lineTo(580,140); c.lineTo(560,300); c.lineTo(480,400); c.lineTo(120,400); c.closePath(); c.fill(); c.restore(); c.stroke(); SUP.vis(c,200,370,6); SUP.vis(c,520,250,6); D.t(c,'levier inférieur',330,380,{s:14,c:'#854d0e',w:800});
  { const gr=c.createRadialGradient(Cc[0]-25,Cc[1]-25,4,Cc[0],Cc[1],90); gr.addColorStop(0,'#eff6ff'); gr.addColorStop(1,'#93c5fd'); c.fillStyle=gr; c.beginPath(); c.arc(Cc[0],Cc[1],80,0,7); c.fill(); c.strokeStyle='#2563eb'; c.lineWidth=2; c.stroke(); SUP.axe(c,Cc[0],Cc[1],8); } D.t(c,'came',Cc[0],Cc[1]-96,{s:13,c:'#475569',w:800});
  [[Tp,'T'],[S,'S'],[O,'O']].forEach(([X,n])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.arc(X[0],X[1],7,0,7); c.fill(); c.stroke(); D.tm(c,n,X[0]+18,X[1]+18,{s:19}); });
  D.force(c,Tp[0],Tp[1],Tp[0],Tp[1]+120,'#dc2626',6,'T (connue)',{ox:60});
  const I=[Tp[0],S[1]+(Tp[0]-S[0])*(Cc[1]-S[1])/(Cc[0]-S[0])];
  if(ph>=1){ c.setLineDash([8,6]); c.strokeStyle='#2563eb'; c.lineWidth=2; c.beginPath(); c.moveTo(S[0]+40,S[1]+(40)*(Cc[1]-S[1])/(Cc[0]-S[0])); c.lineTo(ph>=2?I[0]-30:Cc[0],ph>=2?I[1]:Cc[1]); c.stroke(); c.setLineDash([]); D.pastille(c,'direction en S',S[0]+40,S[1]-30,'#2563eb',{s:13}); }
  if(ph>=2){ c.setLineDash([8,6]); c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(Tp[0],Tp[1]); c.lineTo(I[0],I[1]-30); c.stroke(); c.setLineDash([]); c.fillStyle='#7c3aed'; c.beginPath(); c.arc(I[0],I[1],8,0,7); c.fill(); D.tm(c,'I',I[0]-20,I[1]-14,{s:19,c:'#7c3aed'}); }
  if(ph>=3){ c.setLineDash([8,6]); c.strokeStyle='#16a34a'; c.lineWidth=2.4; c.beginPath(); c.moveTo(O[0],O[1]); c.lineTo(I[0],I[1]); c.stroke(); c.setLineDash([]);
   // dynamique : T vers le bas, F_S horizontale, F_O selon IO
   const u=[I[0]-O[0],I[1]-O[1]], n=Math.hypot(u[0],u[1]); const Tv=110, k=Tv/(-u[1]/n); const FO=[u[0]/n*k,u[1]/n*k];
   const A=[720,200], B=[A[0],A[1]+Tv], C=[B[0]+FO[0],B[1]+FO[1]];
   D.force(c,A[0],A[1],B[0],B[1],'#dc2626',5,'T',{ox:-24}); D.force(c,B[0],B[1],C[0],C[1],'#16a34a',5,'F_O',{ox:-34}); D.force(c,C[0],C[1],A[0],A[1],'#2563eb',5,'F_S',{oy:-20});
   D.carte(c,600,370,340,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'‖F_axe→levier‖ ≈ 18 000 N',770,402,{s:18,c:'#166534',w:900}); D.t(c,'échelle : 1 cm pour 2 000 N',770,434,{s:13,c:'#166534',w:700}); }
 }}'''

E_POUTRE = r'''{W:960,H:560,phases:[
 {t:"Axe du levier : appuis en V (sphère-cylindre) et W (sphérique), charge en O : Flev = 18 000 N et Llev = 300 N·m.",d:5.5},
 {t:"PFS : ZV = (−Flev(v − w) − Llev)/w ≈ 1 890 N ; ZW = (Flev·v + Llev)/w ≈ 16 110 N.",d:5.5},
 {t:"Moment de flexion : linéaire par tronçon, avec un saut de Llev = 300 N·m en O.",d:5},
 {t:"Maximum en O, côté W : ZW·(w − v) ≈ 451 N·m.",d:4.5},
 {t:"σ = Mf / (πd³/32), d = 24 mm : ≈ 332 MPa (fig. 18 : 335 MPa) < Re = 850 MPa. s ≈ 2,5.",d:6}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const x0=140,x1=820, Xy=y=>x0+(x1-x0)*y/108, yb=170; const V=Xy(0), O=Xy(80), W=Xy(108);
  c.fillStyle=SUP.metal(c,0,yb-14,0,yb+14,'#94a3b8'); c.strokeStyle='#475569'; c.lineWidth=2; D.boite(c,V-10,yb-14,W-V+20,28,8); c.fill(); c.stroke();
  [[V,'V'],[O,'O'],[W,'W']].forEach(([x,n])=>{ D.tm(c,n,x,yb-40,{s:19}); });
  c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.moveTo(V,yb+14); c.lineTo(V-18,yb+44); c.lineTo(V+18,yb+44); c.closePath(); c.fill(); c.stroke(); c.beginPath(); c.moveTo(W,yb+14); c.lineTo(W-18,yb+44); c.lineTo(W+18,yb+44); c.closePath(); c.fill(); c.stroke();
  D.force(c,O,yb-110,O,yb-16,'#dc2626',6,'F_lev',{ox:44}); D.moment(c,O,yb,46,-2.6,-.5,'#7c3aed',3,'L_lev');
  if(ph>=1){ D.force(c,V,yb+110,V,yb+46,'#2563eb',4,'Z_V ≈ 1 890 N',{ox:84}); D.force(c,W,yb+150,W,yb+46,'#2563eb',6,'Z_W ≈ 16 110 N',{ox:-96}); }
  D.cote(c,V,yb+190,O,yb+190,'v = 80','#475569'); D.cote(c,O,yb+190,W,yb+190,'','#475569'); D.t(c,'28',(O+W)/2,yb+172,{s:14,c:'#475569',w:800});
  if(ph>=2){ const y0=500, sc=.28, M=y=>y<=80?1888.9*y/1000:16111*(108-y)/1000; c.strokeStyle='#334155'; c.lineWidth=1.5; c.beginPath(); c.moveTo(V,y0); c.lineTo(W+30,y0); c.stroke(); D.t(c,'Mf (N·m)',V-50,y0-60,{s:13,c:'#64748b',w:800});
   c.fillStyle='rgba(219,39,119,.2)'; c.strokeStyle='#db2777'; c.lineWidth=3; c.beginPath(); c.moveTo(V,y0); for(let y=0;y<=80;y+=1) c.lineTo(Xy(y),y0-M(y)*sc); c.lineTo(O,y0-451*sc); for(let y=80;y<=108;y+=1) c.lineTo(Xy(y),y0-M(y)*sc); c.lineTo(W,y0); c.closePath(); c.fill(); c.stroke();
   D.t(c,'151',O-30,y0-151*sc-12,{s:13,c:'#be185d',w:800}); if(ph>=3){ D.pastille(c,'451 N·m',O+60,y0-451*sc-6,'#be185d',{s:14}); } }
  if(ph>=4){ c.globalAlpha=K.ease(p); D.carte(c,560,60,370,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'σ = 451·10³ / 1 357 ≈ 332 MPa',745,92,{s:18,c:'#14532d'}); D.t(c,'< 850 MPa : s ≈ 2,5',745,126,{s:16,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

E_SYNTH = r'''{W:960,H:540,phases:[
 {t:"Q58 : un tableau, une ligne par exigence, deux colonnes : existant et évolution.",d:4.5},
 {t:"Existant : tout est validé (1.1.1, 1.1.2, 1.5.1, 1.6.1, couple moteur).",d:4.5},
 {t:"Évolution : couple moteur OK à +5 % ; axe du levier OK ; vérin à la limite.",d:4.5},
 {t:"Propositions : vérin de plus grand diamètre (ou pression plus élevée), vérification en fatigue de l’axe.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const R=[['1.1.1 inclinaison','0,94° ∈ [0,9 ; 1,1]','—',1,0],['1.1.2 déplacement latéral','0,45 < 0,5 mm','—',1,0],['1.5.1 cadence','2,2 s','2,1 s (+5 %)',1,1],['Couple moteur','1,1 < 2,9 N·m','2,2 < 2,9 N·m',1,1],['1.6.1 amplitude','43 > 42 mm','—',1,0],['1.4.1 effort (vérin)','—','198 ≈ 200 N',0,2],['Résistance axe levier','—','335 < 850 MPa',0,1]];
  const x=[40,330,610], w=[290,280,310], y0=22, h=52;
  ['Exigence','Existant','Évolution du CdC'].forEach((s,i)=>{ c.fillStyle='#831843'; D.boite(c,x[i],y0,w[i]-6,44,10); c.fill(); D.t(c,s,x[i]+w[i]/2-3,y0+22,{s:15,c:'#fff',w:900}); });
  R.forEach(([e,a,b,ka,kb],i)=>{ const y=y0+54+i*h; c.fillStyle=i%2?'#fff':'#fdf2f8'; c.fillRect(x[0],y,x[2]+w[2]-6-x[0],h-6); D.t(c,e,x[0]+12,y+h/2-3,{s:14,c:'#0f172a',a:'left',w:800});
   if(ph>=1&&a!=='—'){ D.t(c,a,x[1]+w[1]/2,y+h/2-3,{s:14,c:'#166534',w:800}); } else if(ph>=1) D.t(c,'—',x[1]+w[1]/2,y+h/2-3,{s:14,c:'#94a3b8'});
   if(ph>=2){ const col=kb===2?'#dc2626':(kb===1?'#166534':'#94a3b8'); D.t(c,b,x[2]+w[2]/2-3,y+h/2-3,{s:14,c:col,w:800}); if(kb===2) D.pastille(c,'limite',x[2]+w[2]-50,y+h/2-3,'#dc2626',{s:12}); } });
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,120,466,720,58,'#db2777',{f:'#fff',actif:true}); D.t(c,'→ vérin plus puissant · → vérifier la tenue en fatigue de l’axe',480,495,{s:17,c:'#9d174d',w:900}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#500724','#831843'); const x0=80,x1=560,yb=200, X=y=>x0+(x1-x0)*y/108;
 c.fillStyle='#fbcfe8'; c.fillRect(x0,yb-10,x1-x0,20); D.force(c,X(80),yb-110,X(80),yb-12,'#fde047',6,'');
 c.fillStyle='rgba(251,207,232,.3)'; c.strokeStyle='#f9a8d4'; c.lineWidth=3; c.beginPath(); c.moveTo(x0,330); for(let y=0;y<=108;y++){ const M=y<=80?1.889*y:16.111*(108-y); c.lineTo(X(y),330-M*.33*(.6+.4*Math.sin(T*1.2)**2)); } c.lineTo(x1,330); c.closePath(); c.fill(); c.stroke();
 D.tm(c,'σ_max ≈ 335 MPa',320,60,{s:26,c:'#fce7f3'}); }'''

COURS = {
 'sections': [
  {'id': 'deuxforces', 'court': 'Solide à 2 forces', 'titre': 'Action de l’excentrique mené (Q44)',
   'chapo': 'Le réflexe le plus rentable de la statique plane : deux forces, même droite d’action.',
   'html': '<div id="anE1"></div>' + etapes(['On isole l’excentrique mené (pesanteur et frottements négligés).', 'Deux pivots modélisés en plan par deux forces, en P et en N.', 'Équilibre : forces opposées, portées par (PN) = (N, z<sub>5</sub>).']) + note('jury', 'la partie 6 n’a été traitée que par 40 % des candidats. Q44 se fait en trois lignes et ne demande aucun calcul.')},
  {'id': 'lame', 'court': 'Effort Fx et couple CL', 'titre': 'Statique de la lame : Fx et couple au pivot L (Q45, Q46)',
   'chapo': 'Choisir le point de calcul du moment qui élimine le plus d’inconnues : ici M.',
   'html': '<div id="anE2"></div>' + fbloc(f'F<sub>x</sub> = F<sub>coupe</sub>·{fr("(q − s)·tan γ", "k + m·tan γ")}   ;   C<sub>L</sub> = j·|F<sub>x</sub>| = 1·10⁻³ × 7 420 ≈ {cadre("7,4 N·m")}', 'Q45 et Q46') + note('info', 'le rapport annonce C<sub>L</sub> = 7,36 N·m. Avec les données de l’Annexe H (j = 1 mm, tan 38° = 0,781), on trouve 7,42 N·m : l’écart vient d’arrondis. Les deux valeurs sont acceptées dans le TP.')},
  {'id': 'verin', 'court': 'Validation du vérin', 'titre': 'Effort du vérin et taux de charge (Q47, Q48)',
   'chapo': 'Couple / bras de levier, puis F = p·S avec la bonne surface.',
   'html': '<div id="anE3"></div>' + fbloc(f'E<sub>nécessaire</sub> = {fr("7,4", "0,036")} ≈ 205 N   ;   E<sub>possible</sub> = 0,8 × 0,6 × {fr("π(25² − 10²)", "4")} ≈ {cadre("198 N ≈ 200 N : limite")}', 'Q47 et Q48') + note('piege', 'la coupe se fait tige qui RENTRE : surface annulaire π(D² − d²)/4, pas πD²/4. Et la pression d’alimentation est 6 bar (Id 1.3.1), pas 10 bar (maximum du vérin).')},
  {'id': 'graphique', 'court': 'Statique graphique', 'titre': 'Résolution graphique à trois forces (Q49 à Q51)',
   'chapo': 'Trois forces non parallèles : concourantes, et leur dynamique est un triangle fermé.',
   'html': '<div id="anE4"></div>' + etapes(['Q49 : en S, contact galet / came sans frottement : la force est normale au contact et passe par le centre de la came.', 'Q50 : intersection I des supports en T et S ; la force en O est portée par (OI) ; dynamique à l’échelle 1 cm pour 2 000 N : ≈ 18 000 N.', 'Q51 : l’effort de coupe n’est pas dans le plan (O, x<sub>1</sub>, z<sub>1</sub>) : il crée un moment selon x<sub>1</sub>, incompatible avec un problème plan.']) + note('jury', 'le rapport pointe « de grosses lacunes » sur les méthodes graphiques. Trace fin, prolonge les droites d’action, nomme I, donne l’échelle.')},
  {'id': 'poutre', 'court': 'Poutre et cohésion', 'titre': 'Théorie des poutres, cohésion et contrainte (Q52 à Q57)',
   'chapo': 'Vérifier les hypothèses avant d’utiliser les formules : c’est une question à part entière.',
   'html': '<div id="anE5"></div>' + etapes(['Q52 : matériau homogène isotrope OK ; ligne moyenne rectiligne OK ; élancement limite (L/d ≈ 4) ; section non constante : NON.', 'Q53 : V sphère-cylindre (X<sub>V</sub>, Z<sub>V</sub>) ; W sphérique (X<sub>W</sub>, Y<sub>W</sub>, Z<sub>W</sub>), moments nuls.', 'Q54 : Z<sub>V</sub> = (−F<sub>lev</sub>(v − w) − L<sub>lev</sub>)/w ; Z<sub>W</sub> = (F<sub>lev</sub>·v + L<sub>lev</sub>)/w.', 'Q55, Q56 : sur chaque tronçon, effort tranchant + moment de flexion : flexion plane simple.']) + fbloc(f'σ<sub>max</sub> = {fr("M<sub>f max</sub>", "πd³/32")} ≈ {fr("451·10³", "1 357")} ≈ 332 MPa (fig. 18 : 335 MPa)   {cadre("335 MPa &lt; 850 MPa, s ≈ 2,5")}', 'Q57')},
  {'id': 'synthese', 'court': 'Synthèse (partie 7)', 'titre': 'La synthèse en tableau (Q58)',
   'chapo': 'Traitée par 10 % des candidats seulement : des points faciles si tu gardes 15 minutes.',
   'html': '<div id="anE6"></div>' + note('astuce', 'construis le tableau au fil du sujet : à chaque conclusion d’exigence, note la valeur sur ton brouillon. À la fin, il ne reste qu’à recopier et à proposer deux solutions.')},
 ],
 'objectifs': '<ul><li>Résoudre un problème de statique plane analytiquement et graphiquement.</li><li>Valider un actionneur pneumatique.</li><li>Vérifier les hypothèses de la théorie des poutres.</li><li>Dimensionner en flexion et faire une synthèse.</li></ul>',
 'competences': '<ul><li>Statique (2 et 3 forces, TMS).</li><li>Résistance des matériaux.</li><li>Analyse des écarts et propositions de solutions.</li></ul>',
 'questions': '<p>Q44 à Q58. Partie 6 traitée par <b>40 %</b> des candidats, partie 7 par <b>10 %</b> : c’est là que se fait la différence.</p>',
 'trace': '''<ul><li>Solide soumis à 2 forces : même droite d’action (celle qui joint les deux points).</li>
<li>Solide soumis à 3 forces non parallèles : concourantes, dynamique fermé.</li>
<li>Vérin : F = p·S ; S = πD²/4 en sortie de tige, π(D² − d²)/4 en rentrée ; appliquer le taux de charge.</li>
<li>Poutre : solide élancé, ligne moyenne peu courbée, section constante ou lentement variable, matériau homogène isotrope.</li>
<li>Flexion : σ<sub>max</sub> = M<sub>f max</sub>/(I/v) ; cylindre plein : I/v = πd³/32.</li></ul>
<p><b>Valeurs du sujet :</b> C<sub>L</sub> ≈ 7,4 N·m ; 205 N nécessaires ; 198 N disponibles (limite) ; ‖F<sub>axe→levier</sub>‖ ≈ 18 000 N ; σ<sub>max</sub> ≈ 335 MPa &lt; 850 MPa.</p>''',
 'anims': {'anE1': E_2F, 'anE2': E_LAME, 'anE3': E_VERIN, 'anE4': E_3F, 'anE5': E_POUTRE, 'anE6': E_SYNTH},
}

MISSIONS = [
 {'id': 'E1', 'fig': (E_2F, 0, 'Excentrique mené isolé'), 'q': 'Q44', 'titre': 'Action de l’excentrique mené sur la lame', 'pts': .5,
  'enonce': 'Montrer que l’action de l’excentrique mené sur l’ensemble lame supérieure est une force de droite d’action (N, z<sub>5</sub>).',
  'qcm': {'q': 'Justification :', 'c': [('L’excentrique mené est soumis à deux forces (P et N) : elles ont la même droite d’action (PN) = (N, z<sub>5</sub>)', True), ('La lame est soumise à deux forces', False), ('La force est verticale car l’effort de coupe est vertical', False), ('Par symétrie de la lame', False)]},
  'mini_titre': 'solide à deux forces', 'mini': '<div id="mE1"></div>',
  'reso': etapes(['On isole l’excentrique mené ; pesanteur et frottements négligés.', 'Actions : pivot plan en P (force passant par P), pivot plan en N (force passant par N).', 'Deux forces à l’équilibre : directement opposées, portées par (PN) ; or PN = −j·z<sub>5</sub>.']),
  'copie': 'On isole l’excentrique mené : 2 forces (en P et en N) ⇒ même support (PN). PN⃗ = −j·z⃗<sub>5</sub> ⇒ <span class="encadre">droite d’action (N, z⃗<sub>5</sub>)</span>'},
 {'id': 'E2', 'fig': (E_LAME, 1, 'Lame et porte-lame supérieurs isolés'), 'q': 'Q45', 'titre': 'Expression et valeur de Fx', 'pts': 2,
  'enonce': 'Déterminer F<sub>x</sub> en fonction de F<sub>coupe</sub> et des dimensions (Annexe H), puis calculer sa valeur.',
  'donnees': ['F_coupe = 12 000 N', 'q = 50 mm', 's = 5 mm', 'k = 92 mm', 'm = 45 mm', 'γ = −38°'],
  'qcm': {'q': 'F<sub>x</sub> = ?', 'c': [('F<sub>coupe</sub>·(q − s)·tan γ / (k + m·tan γ)', True), ('F<sub>coupe</sub>·(q + s)·tan γ / (k − m·tan γ)', False), ('F<sub>coupe</sub>·k / (q − s)', False), ('F<sub>coupe</sub>·sin γ', False)]},
  'champs': [('F_x', -7422, 'N', .02)],
  'mini_titre': 'choisir le point de moment', 'mini': '<div id="mE2"></div>',
  'reso': etapes(['On isole {lame + porte-lame}. TRS sur x<sub>1</sub> : F<sub>x</sub> + F<sub>mené</sub>·sin γ = 0 ⇒ F<sub>mené</sub> = −F<sub>x</sub>/sin γ.', 'TMS en M sur y<sub>1</sub> avec MF = (q − s)x<sub>1</sub> − u z<sub>1</sub> et MN = k x<sub>1</sub> − m z<sub>1</sub> : (s − q)F<sub>coupe</sub> + (−k cos γ − m sin γ)F<sub>mené</sub> = 0.', 'D’où (s − q)F<sub>coupe</sub> + (k/tan γ + m)F<sub>x</sub> = 0 ⇒ F<sub>x</sub> = F<sub>coupe</sub>(q − s)tan γ/(k + m tan γ).', 'A.N. : 12 000 × 45 × (−0,781)/(92 − 35,2) ≈ −7 420 N.']),
  'copie': 'TRS·x⃗<sub>1</sub> : F<sub>x</sub> + F<sub>mené</sub> sin γ = 0 ; TMS en M ·y⃗<sub>1</sub> : (s−q)F<sub>coupe</sub> + (k/tan γ + m)F<sub>x</sub> = 0<br><span class="encadre">F<sub>x</sub> = F<sub>coupe</sub>(q − s)tan γ/(k + m tan γ) ≈ −7,4·10³ N</span>'},
 {'id': 'E3', 'fig': (E_LAME, 2, 'Action de l’excentrique menant en M'), 'q': 'Q46', 'titre': 'Couple au pivot L', 'pts': 1,
  'enonce': 'Exprimer puis calculer le couple C<sub>L</sub> au niveau de la liaison pivot bâti / excentrique menant (LM = j·z<sub>1</sub>, j = 1 mm).',
  'champs': [('C_L', 7.39, 'N·m', .015)],
  'reso': etapes(['F<sub>x</sub> s’applique en M, à la distance j de L selon z<sub>1</sub>.', 'C<sub>L</sub> = j·|F<sub>x</sub>| = 1·10⁻³ × 7 420 ≈ 7,4 N·m (le rapport donne 7,36 N·m).']),
  'copie': 'C<sub>L</sub> = j·F<sub>coupe</sub>·|(q − s)tan γ/(k + m tan γ)| = 10⁻³ × 12 000 × 0,618 ≈ <span class="encadre">7,4 N·m</span>'},
 {'id': 'E4', 'fig': (E_LAME, 2, 'Le couple au pivot L vient de Fx'), 'q': 'Q47', 'titre': 'Effort à fournir par le vérin', 'pts': .5,
  'enonce': 'Bras de levier du vérin mesuré sur le DR6 : environ 36 mm. Calculer l’effort que le vérin doit fournir.',
  'champs': [('E_vérin nécessaire', 205, 'N', .03)],
  'reso': etapes(['Équilibre du levier excentrique autour de L : E × 0,036 = C<sub>L</sub>.', 'E = 7,4/0,036 ≈ 205 N.']),
  'copie': 'E<sub>vérin</sub> = C<sub>L</sub>/bras = 7,36/36·10⁻³ ≈ <span class="encadre">205 N</span>'},
 {'id': 'E5', 'fig': (E_VERIN, 1, 'Vérin ADN-25-40 en rentrée de tige'), 'q': 'Q48', 'titre': 'Capacité du vérin ADN-25-40', 'pts': 1,
  'enonce': 'Avec l’Annexe I (piston Ø25, tige Ø10), une alimentation à 6 bar et un taux de charge de 0,8, conclure sur le vérin (besoin maximal simulé ≈ 200 N).',
  'champs': [('effort possible en rentrée', 198, 'N', .02)],
  'qcm': {'q': 'Conclusion :', 'c': [('198 N ≈ 200 N : le vérin est à la limite', True), ('236 N &gt; 200 N : le vérin convient largement', False), ('393 N : on peut doubler l’effort de coupe', False)]},
  'mini_titre': 'surface annulaire', 'mini': '<div id="mE5"></div>',
  'reso': etapes(['Rentrée de tige : S = π(25² − 10²)/4 ≈ 412 mm².', 'E = 0,8 × 0,6 MPa × 412 mm² ≈ 198 N.', 'Besoin maximal ≈ 200 N : capacité à la limite pour l’évolution du cahier des charges.']),
  'copie': 'E<sub>possible</sub> = 0,8·p·π(D² − d²)/4 = 0,8 × 0,6 × π(25² − 10²)/4 ≈ <span class="encadre">198 N ≈ 200 N : limite</span>'},
 {'id': 'E6', 'fig': (E_3F, 0, 'DR7 : levier inférieur'), 'q': 'Q49, Q50', 'titre': 'Résolution graphique sur le DR7', 'pts': 2,
  'enonce': 'Représenter la direction de l’action de l’arbre à cames en S, puis déterminer graphiquement ‖F<sub>axe→levier</sub>‖ (échelle 1 cm pour 2 000 N).',
  'qcm': {'q': 'Étapes justes (plusieurs) :', 'multi': True, 'c': [('En S : direction normale au contact, passant par le centre de la came', True), ('Trois forces non parallèles : concourantes en un point I', True), ('La force en O est portée par (OI)', True), ('Le dynamique (triangle des forces) se ferme', True), ('La force en O est verticale car l’axe est horizontal', False)]},
  'champs': [('‖F_axe→levier‖', 18000, 'N', .05)],
  'mini_titre': 'trois forces concourantes', 'mini': '<div id="mE6"></div>',
  'reso': etapes(['Contact galet / came sans frottement : force selon la normale commune, par le centre de la came.', 'Intersection I des droites d’action en T (verticale) et en S.', 'Force en O selon (OI) ; on trace le dynamique à partir de T connue.', 'Lecture : environ 9 cm, soit 18 000 N.']),
  'copie': 'Levier isolé, 3 forces non parallèles ⇒ concourantes en I ; F⃗<sub>O</sub> portée par (OI) ; dynamique fermé ⇒ <span class="encadre">‖F⃗<sub>axe→levier</sub>‖ ≈ 18 000 N</span>'},
 {'id': 'E7', 'fig': (E_3F, 1, 'Levier inférieur et effort de coupe'), 'q': 'Q51', 'titre': 'Pourquoi le modèle plan est discutable', 'pts': .5,
  'enonce': 'Expliquer pourquoi l’hypothèse d’un problème mécaniquement plan est discutable.',
  'qcm': {'q': 'Raison :', 'c': [('L’effort de coupe n’est pas dans le plan (O, x<sub>1</sub>, z<sub>1</sub>) : il crée un moment selon x<sub>1</sub>', True), ('La pesanteur est négligée', False), ('Le levier est en acier', False), ('Les forces sont trop grandes', False)]},
  'reso': etapes(['Le contact lame / bande est décalé selon y<sub>1</sub> par rapport au plan de symétrie du levier.', 'Moment selon x<sub>1</sub> ⇒ problème spatial (on le retrouve dans L<sub>lev</sub>).']),
  'copie': 'L’effort de coupe n’est pas contenu dans le plan (O, x⃗<sub>1</sub>, z⃗<sub>1</sub>) : il génère un moment porté par x⃗<sub>1</sub>, incompatible avec un problème plan.'},
 {'id': 'E8', 'fig': (E_POUTRE, 0, 'Axe du levier inférieur'), 'q': 'Q52', 'titre': 'Hypothèses de la théorie des poutres', 'pts': 1,
  'enonce': 'Les hypothèses de la théorie des poutres sur la forme et le matériau de l’axe du levier inférieur sont-elles vérifiées ?',
  'qcm': {'q': 'Énoncés justes (plusieurs) :', 'multi': True, 'c': [('Matériau homogène et isotrope : vérifié', True), ('Ligne moyenne rectiligne : vérifiée', True), ('Une dimension prépondérante : limite (L/d ≈ 4)', True), ('Section constante ou lentement variable : non vérifiée', True), ('Toutes les hypothèses sont parfaitement vérifiées', False)]},
  'reso': etapes(['40NiCrMo7 : homogène, isotrope.', 'Axe rectiligne.', 'Longueur environ 4 fois le diamètre : élancement limite.', 'Épaulements : section non constante.']),
  'copie': 'Homogène isotrope : OK ; ligne moyenne rectiligne : OK ; élancement : limite (≈ 4) ; section constante : NON (épaulements).'},
 {'id': 'E9', 'fig': (E_POUTRE, 0, 'Liaisons en V et W'), 'q': 'Q53', 'titre': 'Torseurs des liaisons en V et W', 'pts': 1,
  'enonce': 'Exprimer la forme des torseurs transmissibles par les liaisons en V (sphère-cylindre de direction y<sub>1</sub>) et en W (sphérique), dans la base (x<sub>1</sub>*, y<sub>1</sub>, z<sub>1</sub>*).',
  'qcm': {'q': 'Formes correctes (plusieurs) :', 'multi': True, 'c': [('En V : {X<sub>V</sub> 0 ; 0 0 ; Z<sub>V</sub> 0}', True), ('En W : {X<sub>W</sub> 0 ; Y<sub>W</sub> 0 ; Z<sub>W</sub> 0}', True), ('En V : Y<sub>V</sub> ≠ 0', False), ('En W : un moment L<sub>W</sub> transmissible', False)]},
  'reso': etapes(['Sphère-cylindre de direction y<sub>1</sub> : pas d’effort selon y<sub>1</sub>, aucun moment au centre.', 'Sphérique : trois composantes de résultante, aucun moment.']),
  'copie': '{T<sub>bâti→axe</sub>}<sub>V</sub> = {X<sub>V</sub> 0 ; 0 0 ; Z<sub>V</sub> 0} ; {T’<sub>bâti→axe</sub>}<sub>W</sub> = {X<sub>W</sub> 0 ; Y<sub>W</sub> 0 ; Z<sub>W</sub> 0}'},
 {'id': 'E10', 'fig': (E_POUTRE, 0, 'Charges sur l’axe'), 'q': 'Q54', 'titre': 'Actions en V et W', 'pts': 1.5,
  'enonce': 'Déterminer Z<sub>V</sub> et Z<sub>W</sub> en fonction de F<sub>lev</sub>, L<sub>lev</sub>, v et w, puis les calculer.',
  'donnees': ['F_lev = 18 000 N', 'L_lev = 300 N·m', 'v = 80 mm', 'w = 108 mm'],
  'champs': [('Z_V', 1889, 'N', .02), ('Z_W', 16111, 'N', .02)],
  'mini_titre': 'PFS sur l’axe', 'mini': '<div id="mE10"></div>',
  'reso': etapes(['TMS en W sur x<sub>1</sub>* : −w·Z<sub>V</sub> − L<sub>lev</sub> − F<sub>lev</sub>(v − w) = 0 ⇒ Z<sub>V</sub> = (−F<sub>lev</sub>(v − w) − L<sub>lev</sub>)/w.', 'TRS sur z<sub>1</sub>* : Z<sub>V</sub> + Z<sub>W</sub> = F<sub>lev</sub> ⇒ Z<sub>W</sub> = (F<sub>lev</sub>·v + L<sub>lev</sub>)/w.', 'A.N. : Z<sub>V</sub> = (504 000 − 300 000)/108 ≈ 1 890 N ; Z<sub>W</sub> = 1 740 000/108 ≈ 16 110 N.', 'X<sub>V</sub> = X<sub>W</sub> = Y<sub>W</sub> = 0.']),
  'copie': '<span class="encadre">Z<sub>V</sub> = (−F<sub>lev</sub>(v − w) − L<sub>lev</sub>)/w ≈ 1 890 N</span> ; <span class="encadre">Z<sub>W</sub> = (F<sub>lev</sub>v + L<sub>lev</sub>)/w ≈ 16 110 N</span>'},
 {'id': 'E11', 'fig': (E_POUTRE, 1, 'Actions aux appuis'), 'q': 'Q55', 'titre': 'Moment de flexion maximal', 'pts': 1,
  'enonce': 'Exprimer le torseur de cohésion sur (VO) et (OW). Calculer le moment de flexion juste à gauche et juste à droite de O.',
  'champs': [('Mf en O côté V', 151, 'N·m', .03), ('Mf en O côté W', 451, 'N·m', .03)],
  'mini_titre': 'diagramme du moment', 'mini': '<div id="mE11"></div>',
  'reso': etapes(['Tronçon VO (VG = y·y<sub>1</sub>) : effort tranchant Z<sub>V</sub>, moment Z<sub>V</sub>·y.', 'Tronçon OW : effort tranchant Z<sub>W</sub>, moment Z<sub>W</sub>·(w − y).', 'En O : 1 889 × 0,080 ≈ 151 N·m côté V ; 16 111 × 0,028 ≈ 451 N·m côté W. Le saut vaut L<sub>lev</sub> = 300 N·m.']),
  'copie': 'VO : T = Z<sub>V</sub>, M<sub>f</sub> = Z<sub>V</sub>·y ; OW : T = Z<sub>W</sub>, M<sub>f</sub> = Z<sub>W</sub>(w − y). <span class="encadre">M<sub>f max</sub> = Z<sub>W</sub>(w − v) ≈ 451 N·m</span>'},
 {'id': 'E12', 'fig': (E_POUTRE, 1, 'Chargement de l’axe'), 'q': 'Q56', 'titre': 'Nature de la sollicitation', 'pts': .5,
  'enonce': 'Pour chaque tronçon, donner la nature de la ou des sollicitations.',
  'qcm': {'q': 'Sollicitation :', 'c': [('Flexion plane simple sur les deux tronçons', True), ('Torsion pure', False), ('Traction et flexion', False), ('Flexion pure sur (VO), torsion sur (OW)', False)]},
  'reso': etapes(['Effort tranchant + moment de flexion d’axe constant : flexion plane simple.']),
  'copie': 'Sur (VO) et (OW) : <span class="encadre">flexion plane simple</span> (effort tranchant + moment fléchissant).'},
 {'id': 'E13', 'fig': (E_POUTRE, 3, 'Moment de flexion le long de l’axe'), 'q': 'Q57', 'titre': 'Conclure sur la résistance de l’axe', 'pts': 1,
  'enonce': 'Contrainte normale maximale (fig. 18) : 335 MPa. Limite élastique du 40NiCrMo7 : 850 MPa. Conclure et donner le coefficient de sécurité.',
  'champs': [('coefficient de sécurité', 2.54, '', .03)],
  'qcm': {'q': 'Conclusion :', 'c': [('335 MPa &lt; 850 MPa : l’axe résiste (s ≈ 2,5)', True), ('335 MPa &gt; 250 MPa : l’axe casse', False), ('Il faut un acier plus résistant', False)]},
  'reso': etapes(['Contrôle : σ = 451·10³ / (π × 24³/32) ≈ 332 MPa, cohérent avec 335 MPa.', 's = 850/335 ≈ 2,5 (entre 2 et 3).', 'L’axe résiste en statique à l’évolution du cahier des charges.']),
  'copie': 'σ<sub>max</sub> = 335 MPa &lt; R<sub>e</sub> = 850 MPa ⇒ <span class="encadre">l’axe résiste, s = 850/335 ≈ 2,5</span>'},
 {'id': 'E14', 'fig': (E_SYNTH, 0, 'Tableau de synthèse'), 'q': 'Q58', 'titre': 'Synthèse et propositions', 'pts': 1.5,
  'enonce': 'Faire la synthèse, sous forme de tableau, de la validation de chaque exigence (existant et évolution), puis proposer des dispositions.',
  'qcm': {'q': 'Exigences validées sur l’existant (plusieurs) :', 'multi': True, 'c': [('1.1.1 inclinaison', True), ('1.1.2 déplacement latéral', True), ('1.5.1 cadence', True), ('1.6.1 amplitude', True), ('1.4.1 effort de coupe à 12 000 N', False)]},
  'qcms': [{'q': 'Propositions (plusieurs) :', 'multi': True, 'c': [('Choisir un vérin de plus grande capacité', True), ('Vérifier la tenue en fatigue de l’axe du levier', True), ('Changer le servomoteur', False), ('Supprimer les ressorts de rappel', False)]}],
  'mini_titre': 'le tableau de synthèse', 'mini': '<div id="mE14"></div>',
  'reso': etapes(['Existant : 1.1.1 (0,94°), 1.1.2 (0,45 mm), 1.5.1 (2,2 s), 1.6.1 (43 mm), couple (1,1 N·m) : OK.', 'Évolution : couple à +5 % (2,2 N·m) OK ; axe (335 MPa) OK ; vérin (198 N ≈ 200 N) limite.', 'Dispositions : vérin plus puissant ; vérification en fatigue de l’axe (24 h/24, Id 1.7).']),
  'copie': 'Tableau : exigence | existant | évolution. Conclusion : tout est validé sauf le vérin, à la limite ⇒ <span class="encadre">choisir un vérin plus puissant et vérifier l’axe en fatigue</span>.'},
]

TP = {'titre': 'TP — Parties 6 et 7, question par question', 'sous': 'Statique analytique et graphique, validation du vérin, théorie des poutres, flexion et synthèse : les quinze dernières questions.',
      'intro': note('info', 'seuls 40 % des candidats ont abordé la partie 6, et 10 % la synthèse. Chaque point pris ici te distingue.'),
      'missions': MISSIONS, 'anims': {'mE1': E_2F, 'mE2': E_LAME, 'mE5': E_VERIN, 'mE6': E_3F, 'mE10': E_POUTRE, 'mE11': E_POUTRE, 'mE14': E_SYNTH}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-e';
 const CAS=[{n:'Axe du sujet',d:24,M:451,Re:850},{n:'Axe allégé',d:20,M:451,Re:850},{n:'Acier courant',d:24,M:451,Re:355},{n:'Effort de coupe +20 %',d:24,M:541,Re:850},{n:'Axe Ø30',d:30,M:451,Re:850},{n:'Alu 7075',d:30,M:451,Re:500}];
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie 6</span><h2>L’axe tient-il ?</h2><p>Six variantes de l’axe du levier. Calcule σ = M<sub>f</sub>/(πd³/32), puis décide : il résiste avec s ≥ 2, il résiste avec s &lt; 2, ou il plastifie.</p><p><b>Record : ${K.get(cle,0)} / 600</b></p><button class="btn p" id="go">Contrôler</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 function tour(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i]; const sig=k.M*1e3/(Math.PI*k.d**3/32); const s=k.Re/sig; const bon=s>=2?0:(s>=1?1:2);
  el.innerHTML=`<div class="hud"><div class="k"><small>Variante</small>${i+1} / ${CAS.length}</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto"><small>Cas</small>${k.n}</div></div>
  <div class="cols"><div class="carte"><h4>Diamètre</h4><p><b>${k.d} mm</b></p></div><div class="carte"><h4>M<sub>f max</sub></h4><p><b>${k.M} N·m</b></p></div><div class="carte"><h4>R<sub>e</sub></h4><p><b>${k.Re} MPa</b></p></div></div>
  <div class="qcm" style="grid-template-columns:repeat(3,minmax(0,1fr))"><button data-k="0">Résiste, s ≥ 2</button><button data-k="1">Résiste, s &lt; 2</button><button data-k="2">Plastifie</button></div><div class="retour"></div>`;
  el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>{ const ok=+b.dataset.k===bon; el.querySelectorAll('.qcm button').forEach(z=>{ z.disabled=true; if(+z.dataset.k===bon) z.classList.add('bon'); }); if(!ok) b.classList.add('faux');
   const r=el.querySelector('.retour'); r.className='retour '+(ok?'ok':'ko'); r.innerHTML=`σ = ${Math.round(sig)} MPa ; s = ${s.toFixed(2).replace('.',',')}. ${ok?'+100':''}`; setTimeout(()=>tour(i+1,sc+(ok?100:0)),3000); }); }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} / 600</div><p>Record : ${b}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 accueil(); })();
K.jeu.duel('jeu2',{cle:'jeu-e2',titre:'Statique et RDM express',sous:'Duel express',temps:9,n:12,regle:'Deux forces, trois forces, vérin, poutre : réponds vite et juste.',Q:[
 {q:'Solide à 2 forces : elles sont…',c:['directement opposées','perpendiculaires','concourantes en G','nulles'],r:0},
 {q:'Solide à 3 forces non parallèles : elles sont…',c:['concourantes','parallèles','colinéaires','nulles'],r:0},
 {q:'Surface utile d’un vérin en rentrée de tige :',c:['π(D² − d²)/4','πD²/4','πd²/4','πD²'],r:0},
 {q:'6 bar = ',c:['0,6 MPa','6 MPa','60 MPa','0,06 MPa'],r:0},
 {q:'Taux de charge 0,8 : l’effort utile est…',c:['80 % de p·S','p·S / 0,8','p·S','0,2 p·S'],r:0},
 {q:'I/v d’un cylindre plein de diamètre d :',c:['πd³/32','πd⁴/64','πd²/4','πd³/16'],r:0},
 {q:'I/v pour d = 24 mm (mm³) :',c:['≈ 1 357','≈ 16 286','≈ 452','≈ 2 714'],r:0},
 {q:'Couple concentré sur une poutre : le diagramme de Mf…',c:['fait un saut','fait un angle','reste continu et lisse','s’annule'],r:0},
 {q:'Hypothèse poutre non vérifiée pour l’axe :',c:['section constante','matériau homogène','ligne moyenne droite','isotropie'],r:0},
 {q:'s pour 335 MPa et Re = 850 MPa :',c:['≈ 2,5','≈ 0,4','≈ 5,1','≈ 1,2'],r:0},
 {q:'Effort et moment : la sollicitation de l’axe est…',c:['flexion plane simple','torsion','traction','cisaillement pur'],r:0},
 {q:'Partie 7 traitée par :',c:['10 % des candidats','40 %','85 %','99 %'],r:0}]});
'''
JEU = {'titre': 'L’axe tient-il ?', 'sous': 'Six variantes de l’axe du levier : calcule la contrainte et tranche. Puis un duel de statique et de RDM.', 'chips': ['6 variantes', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : statique et RDM express</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Parties 6 et 7', 'sous': '12 questions, note sur 20.', 'texte': 'Statique, vérin, théorie des poutres, flexion et synthèse. Tolérance de 2 à 5 %.', 'duree': 1500, 'chips': ['25 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'Q44',q:'L’action du mené sur la lame est portée par :',c:['(N, z5)','(N, x1)','(M, z1)','(P, x5)'],r:0},
 {tag:'Q45',q:'Point de calcul du moment le plus efficace pour Fx :',c:['M','F','N','Q'],r:0},
 {tag:'Q46',type:'num',q:'C_L (N·m) ?',r:7.39,rs:'7,4',u:'N·m',tol:.02},
 {tag:'Q47',type:'num',q:'Effort nécessaire du vérin (N), bras 36 mm ?',r:205,rs:'205',u:'N',tol:.03},
 {tag:'Q48',type:'num',q:'Effort possible en rentrée de tige (N) ?',r:198,rs:'198',u:'N',tol:.02},
 {tag:'Q48',q:'Conclusion sur le vérin :',c:['à la limite','largement suffisant','sous-dimensionné de moitié','non vérifiable'],r:0},
 {tag:'Q50',type:'num',q:'‖F axe→levier‖ (N) ?',r:18000,rs:'18 000',u:'N',tol:.05},
 {tag:'Q51',q:'Le modèle plan est discutable car :',c:['l’effort de coupe crée un moment selon x1','la pesanteur est négligée','le levier est épais','le contact en S est ponctuel'],r:0},
 {tag:'Q54',type:'num',q:'Z_W (N) ?',r:16111,rs:'16 110',u:'N',tol:.02},
 {tag:'Q55',type:'num',q:'Moment de flexion maximal (N·m) ?',r:451,rs:'451',u:'N·m',tol:.03},
 {tag:'Q57',q:'Conclusion sur l’axe :',c:['résiste, s ≈ 2,5','plastifie','résiste, s ≈ 0,4','non vérifiable'],r:0},
 {tag:'Q58',q:'Exigence à la limite dans l’évolution :',c:['effort de coupe (vérin)','cadence','couple moteur','amplitude'],r:0}]'''}

S = {'court': 'Parties 6 et 7', 'titre': 'Parties 6 et 7 — Effort de coupe, résistance de l’axe et synthèse', 'couleurs': ('#db2777', '#9d174d', '#fce7f3'),
 'sous': 'Statique à deux et trois forces, validation du vérin, théorie des poutres, torseur de cohésion, contrainte de flexion et synthèse : questions 44 à 58.',
 'chips': ['<b>15</b> questions', 'Traitée par <b>40 %</b> puis <b>10 %</b> des candidats', '6 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
