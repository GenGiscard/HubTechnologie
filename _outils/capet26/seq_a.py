# Partie A — Choisir le moto-réducteur de l'axe n°1 (dynamique, rendement, TEC, catalogue)
from gen import fr, vec, cadre, note, fbloc, etapes, svg

# ---------------- animations ----------------
A_SUPPORT = r'''{W:960,H:540,phases:[
 {t:"La pultrusion tire le profilé en continu : il ne s’arrête jamais.",d:4},
 {t:"Axe n°1 : le chariot (1) suit le profilé selon x, à la même vitesse.",d:4},
 {t:"Axe n°4 : la scie (4) se met à tourner autour de x.",d:3.5},
 {t:"Axe n°3 : l’ensemble porte-scie (3) descend selon z et coupe à la volée.",d:4.5},
 {t:"Axe n°2 : la traverse (2) positionne la scie selon y.",d:3.5},
 {t:"Coupe finie : la scie remonte, le chariot revient en arrière.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#f8fafc','#e8eef8'); const P=SUP.iso(400,262,.58);
  const v=40; let x=150, z=0, th=0, y=0, hl={}, coupe=null;
  if(ph===0){ hl={p:1}; }
  if(ph===1){ x=150+p*90; hl={1:1}; }
  if(ph>=2){ x=240+(ph-2)*40+p*40; th=T*(ph===2?p*9:9); }
  if(ph===2) hl={4:1};
  if(ph===3){ z=K.ease(p)*92; hl={3:1}; if(p>.5) coupe=x+50; }
  if(ph===4){ z=92; y=Math.sin(p*Math.PI)*28; hl={2:1}; coupe=x+50; }
  if(ph===5){ z=92*(1-K.ease(Math.min(1,p*2))); x=400-K.ease(Math.max(0,p*2-1))*250; th=T*9*(1-p); }
  const st=SUP.module(c,P,{x,y,z,th,prof:T*v,hl,coupe});
  SUP.triedre(c,P,700,-70,0,55);
  const lab=[["profilé tiré",'#0f766e'],["axe 1 : chariot (1) selon x",'#2563eb'],["axe 4 : scie (4) autour de x",'#475569'],["axe 3 : porte-scie (3) selon z",'#db2777'],["axe 2 : traverse (2) selon y",'#7c3aed'],["retour en position",'#2563eb']][ph];
  D.pastille(c,lab[0],170,48,lab[1],{s:16});
  if(ph===1||ph===5){ const a=P(st.x1+75,-60,110), b=P(st.x1+(ph===1?165:-15),-60,110); D.force(c,a[0],a[1],b[0],b[1],'#2563eb',5); }
  if(ph===0){ const a=P(-60,95,190), b=P(60,95,190); D.force(c,a[0],a[1],b[0],b[1],'#0f766e',5,'V_x',{oy:-20}); }
 }}'''

A_ISOLE = r'''{W:960,H:540,phases:[
 {t:"On isole Σ = {1+2+3+4} : tout ce qui bouge avec le chariot.",d:3.5},
 {t:"Action à distance : la pesanteur, au centre de gravité de Σ.",d:3},
 {t:"Liaison glissière 0→1 : pas de composante selon x (liaison parfaite).",d:3.5},
 {t:"Actionneur de l’axe 1 : F_m1 selon +x.",d:3},
 {t:"Charge à vaincre : −F_x selon x.",d:3},
 {t:"Théorème de la résultante dynamique, projeté sur x : seules F_m1 et F_x restent.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f1f5f9'); D.grille(c,30);
  // bâti
  c.fillStyle='#cbd5e1'; c.fillRect(80,402,800,18); D.bati(c,80,420,800); D.t(c,'bâti (0)',150,450,{s:14,c:'#475569'});
  // chariot 1, traverse 2, porte-scie 3, scie 4
  const x0=300+Math.sin(T*1.2)*6;
  D.carte(c,x0,340,300,56,'#2563eb',{f:'#dbeafe'}); D.t(c,'chariot (1)',x0+150,368,{s:15,c:'#1d4ed8',w:800});
  [[x0+30,396],[x0+270,396]].forEach(([x,y])=>{ c.fillStyle='#1e293b'; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); });
  D.carte(c,x0+40,250,220,50,'#7c3aed',{f:'#ede9fe'}); D.t(c,'traverse (2)',x0+150,275,{s:15,c:'#6d28d9',w:800});
  c.fillStyle='#94a3b8'; c.fillRect(x0+62,300,10,40); c.fillRect(x0+228,300,10,40);
  D.carte(c,x0+170,140,60,110,'#db2777',{f:'#fce7f3'}); D.t(c,'(3)',x0+200,165,{s:15,c:'#be185d',w:800});
  c.save(); c.translate(x0+130,205); c.rotate(T*3); c.fillStyle='#e2e8f0'; c.strokeStyle='#475569'; c.lineWidth=2; c.beginPath(); c.arc(0,0,44,0,7); c.fill(); c.stroke(); for(let k=0;k<3;k++){ c.rotate(2*Math.PI/3); c.beginPath(); c.moveTo(0,0); c.lineTo(38,0); c.stroke(); } c.restore(); D.t(c,'(4)',x0+130,205,{s:15,c:'#334155',w:800});
  if(ph>=0) D.frontiere(c,[[x0-26,118],[x0+326,118],[x0+326,410],[x0-26,410]],'#dc2626',T,K.ease(ph===0?p*1.5:1));
  if(ph===0) D.pastille(c,'Σ = {1+2+3+4}',x0+150,96,'#dc2626',{s:16});
  const G=[x0+150,290];
  if(ph>=1){ c.fillStyle='#0f172a'; c.beginPath(); c.arc(G[0],G[1],5,0,7); c.fill(); D.tm(c,'G',G[0]+14,G[1]-12,{s:16}); D.force(c,G[0],G[1],G[0],G[1]+K.ease(ph===1?p:1)*95,'#16a34a',6,'',{}); D.tm(c,'(m_1+m_2+m_3+m_4) g',G[0]+232,G[1]+20,{s:17,c:'#16a34a'}); }
  if(ph>=2){ const k=K.ease(ph===2?p:1); [[x0+30,404],[x0+270,404]].forEach(([x,y])=>{ D.force(c,x,y+52*k,x,y,'#0891b2',5); }); D.tm(c,'R_{0→1}·x = 0',x0+150,470,{s:17,c:'#0891b2'}); }
  if(ph>=3){ const k=K.ease(ph===3?p:1); D.force(c,x0+300,368,x0+300+110*k,368,'#2563eb',7,'F_{m1}',{oy:-24}); }
  if(ph>=4){ const k=K.ease(ph===4?p:1); D.force(c,x0,368,x0-110*k,368,'#ea580c',7,'F_x',{oy:-24}); }
  D.repere(c,820,140,{ax:[['x',1,0],['z',0,-1]]});
  if(ph===5){ const a=K.ease(p); c.globalAlpha=a; D.carte(c,140,40,680,64,'#2563eb',{f:'#eff6ff'}); D.tm(c,'F_{m1} − F_x = (m_1+m_2+m_3+m_4) ẍ',480,72,{s:24,c:'#1e3a8a'}); c.globalAlpha=1;
   D.pastille(c,'projection sur x : la pesanteur et R_{0→1} disparaissent',480,500,'#475569',{s:14}); }
 }}'''

A_ISOLE3 = r'''{W:960,H:540,phases:[
 {t:"Pour F_m3, on isole Σ’ = {3+4} : le vérin agit entre (2) et (3).",d:3.5},
 {t:"Poids de (3) et de (4), verticaux.",d:3},
 {t:"Glissière 2→3 de direction z : R_{2→3}·z = 0.",d:3.5},
 {t:"Actionneur F_m3 et charge −F_z, selon z.",d:3},
 {t:"TRD projeté sur z : on obtient (E3).",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f1f5f9'); D.grille(c,30);
  const zz=Math.sin(T*1.4)*8;
  D.carte(c,250,60,460,52,'#7c3aed',{f:'#ede9fe'}); D.t(c,'traverse (2)',480,86,{s:15,c:'#6d28d9',w:800});
  c.fillStyle='#e2e8f0'; c.fillRect(420,112,24,280); c.fillRect(516,112,24,280); c.strokeStyle='#94a3b8'; c.strokeRect(420,112,24,280); c.strokeRect(516,112,24,280);
  D.carte(c,440,160+zz,80,150,'#db2777',{f:'#fce7f3'}); D.t(c,'(3)',480,190+zz,{s:16,c:'#be185d',w:800});
  c.save(); c.translate(480,300+zz); c.rotate(T*4); c.fillStyle='#e2e8f0'; c.strokeStyle='#475569'; c.lineWidth=2; c.beginPath(); c.arc(0,0,58,0,7); c.fill(); c.stroke(); for(let k=0;k<3;k++){ c.rotate(2*Math.PI/3); c.beginPath(); c.moveTo(0,0); c.lineTo(50,0); c.stroke(); } c.restore(); D.t(c,'(4)',480,300+zz,{s:16,w:800});
  D.frontiere(c,[[400,140+zz],[560,140+zz],[560,372+zz],[400,372+zz]],'#dc2626',T,K.ease(ph===0?p*1.4:1));
  if(ph===0) D.pastille(c,"Σ’ = {3+4}",480,410,'#dc2626',{s:16});
  if(ph>=1){ const k=K.ease(ph===1?p:1); D.force(c,500,200+zz,500,200+zz+70*k,'#16a34a',5,'',{}); D.tm(c,'m_3 g',610,215+zz,{s:17,c:'#16a34a'}); D.force(c,480,300+zz,480,300+zz+100*k,'#16a34a',5,'',{}); D.tm(c,'m_4 g',610,330+zz,{s:17,c:'#16a34a'}); }
  if(ph>=2){ const k=K.ease(ph===2?p:1); D.force(c,400-60*k,230+zz,400,230+zz,'#0891b2',5); D.force(c,560+60*k,250+zz,560,250+zz,'#0891b2',5); D.tm(c,'R_{2→3}·z = 0',260,230,{s:17,c:'#0891b2'}); }
  if(ph>=3){ const k=K.ease(ph===3?p:1); D.force(c,440,170+zz,440,170+zz-80*k,'#2563eb',6,'',{}); D.tm(c,'F_{m3}',392,130+zz,{s:18,c:'#2563eb'}); D.force(c,520,372+zz,520,372+zz+70*k,'#ea580c',6,'F_z',{ox:30}); }
  D.repere(c,820,420,{ax:[['y',1,0],['z',0,-1]]});
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,120,450,720,62,'#2563eb',{f:'#eff6ff'}); D.tm(c,'−(m_3+m_4)g + F_{m3} − F_z = (m_3+m_4) z̈',480,481,{s:23,c:'#1e3a8a'}); c.globalAlpha=1; }
 }}'''

A_SCIE = r'''{W:960,H:540,phases:[
 {t:"On isole la scie (4) seule.",d:3},
 {t:"Pivot 3→4 d’axe (G_4, x) : moment nul selon x.",d:3.5},
 {t:"Couple moteur C_m4 et couple résistant de coupe −C_r.",d:3.5},
 {t:"Théorème du moment dynamique en G_4, projeté sur x.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f1f5f9'); D.grille(c,30);
  const x=480,y=270,R=150; c.save(); c.translate(x,y); c.rotate(T*2.2); const g=c.createRadialGradient(-40,-40,10,0,0,R); g.addColorStop(0,'#f8fafc'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; c.beginPath(); c.arc(0,0,R,0,7); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2.5; c.stroke();
  for(let k=0;k<48;k++){ c.rotate(2*Math.PI/48); c.beginPath(); c.moveTo(R,0); c.lineTo(R+9,4); c.lineTo(R,8); c.fillStyle='#64748b'; c.fill(); } for(let k=0;k<4;k++){ c.rotate(Math.PI/2); c.beginPath(); c.moveTo(20,0); c.lineTo(R-20,0); c.stroke(); } c.fillStyle='#ef4444'; c.beginPath(); c.arc(R*.75,0,6,0,7); c.fill(); c.restore();
  c.fillStyle='#1e293b'; c.beginPath(); c.arc(x,y,16,0,7); c.fill(); D.tm(c,'G_4',x+26,y+26,{s:17});
  D.frontiere(c,Array.from({length:40},(_,k)=>[x+(R+30)*Math.cos(k/40*6.283),y+(R+30)*Math.sin(k/40*6.283)]),'#dc2626',T,K.ease(ph===0?p*1.4:1));
  D.t(c,'x sort de l’écran',x,y+R+56,{s:14,c:'#475569'}); c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.arc(820,90,12,0,7); c.stroke(); c.fillStyle='#334155'; c.beginPath(); c.arc(820,90,4,0,7); c.fill(); D.tm(c,'x',842,90,{s:17});
  if(ph>=1){ D.carte(c,40,40,280,60,'#0891b2',{f:'#ecfeff'}); D.tm(c,'M_{G4,3→4}·x = 0',180,70,{s:20,c:'#0e7490'}); }
  if(ph>=2){ const k=K.ease(ph===2?p:1); D.moment(c,x,y,R+50,-2.4,-2.4+1.6*k,'#2563eb',5,'C_{m4}'); D.moment(c,x,y,R+50,0.6,0.6-1.3*k,'#ea580c',5,'C_r'); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,250,456,460,62,'#2563eb',{f:'#eff6ff'}); D.tm(c,'C_{m4} − C_r = J_4 θ̈',480,487,{s:26,c:'#1e3a8a'}); c.globalAlpha=1; }
 }}'''

A_CHAINE = r'''{W:960,H:540,phases:[
 {t:"Le moteur tourne vite (ω_m1) avec un petit couple C_m1.",d:3},
 {t:"La roue et vis sans fin divise la vitesse par 50 : ω_r = k_r · ω_m1.",d:4},
 {t:"L’arbre et les accouplements transmettent ω_r jusqu’à la poulie.",d:3},
 {t:"Poulie de rayon R_p, courroie sans glissement : V_x = R_p · ω_r.",d:4},
 {t:"Au total : V_x = R_p · k_r · ω_m1.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f1f5f9'); D.grille(c,30);
  const wm=6, wr=wm/50*8; // vitesses d'affichage (accélérées pour la lisibilité)
  // moteur
  const on=n=>ph>=n?1:.35;
  c.globalAlpha=on(0); D.carte(c,40,190,140,110,'#16a34a',{f:'#dcfce7',actif:ph===0}); for(let k=0;k<5;k++){ c.strokeStyle='#15803d'; c.lineWidth=2; c.beginPath(); c.moveTo(60+k*22,200); c.lineTo(60+k*22,290); c.stroke(); } D.t(c,'moteur',110,320,{s:15,c:'#15803d',w:800});
  c.save(); c.translate(180,245); c.rotate(T*wm); c.fillStyle='#334155'; c.fillRect(0,-5,40,10); c.restore(); c.globalAlpha=1;
  // vis sans fin et roue
  c.globalAlpha=on(1); c.save(); c.translate(260,245); c.fillStyle='#cbd5e1'; c.fillRect(-40,-14,80,28); c.strokeStyle='#475569'; c.lineWidth=2; const ph0=(T*wm*8)%16; for(let k=-40+ph0;k<40;k+=16){ c.beginPath(); c.moveTo(k,-14); c.lineTo(k+8,14); c.stroke(); } c.restore();
  D.engrenage(c,260,170,62,30,T*wm/50*3,'#2563eb'); D.t(c,'roue et vis sans fin',260,330,{s:14,c:'#1d4ed8',w:800}); c.globalAlpha=1;
  // arbre de transmission
  c.globalAlpha=on(2); c.fillStyle='#94a3b8'; c.fillRect(322,164,330,12); c.strokeStyle='#64748b'; c.strokeRect(322,164,330,12); [[400,170],[600,170]].forEach(([x,y])=>{ c.fillStyle='#f97316'; D.boite(c,x-12,y-16,24,32,5); c.fill(); }); D.t(c,'arbre + accouplements élastiques',490,140,{s:14,c:'#475569',w:800});
  for(let k=0;k<4;k++){ const xx=330+((T*40+k*80)%320); c.fillStyle='#ef4444'; c.fillRect(xx,165,4,10); } c.globalAlpha=1;
  // poulie motrice + courroie + chariot lié au brin supérieur
  c.globalAlpha=on(3); D.poulie(c,700,250,40,T*wm/50*3); D.poulie(c,910,250,40,T*wm/50*3); D.courroie(c,700,250,40,910,250,40,T*24);
  c.strokeStyle='#94a3b8'; c.lineWidth=10; c.beginPath(); c.moveTo(652,170); c.lineTo(700,170); c.lineTo(700,250); c.stroke();
  const xc=716+((T*22)%110); D.chariot(c,xc,166,76,34,'#2563eb','chariot'); D.t(c,'R_p = 35 mm',805,320,{s:14,c:'#475569',w:800}); c.globalAlpha=1;
  // valeurs
  const L=[['ω_m1 ≈ 31 rad/s',110,380,0],['ω_r = k_r ω_m1 ≈ 0,62 rad/s',210,430,1],['V_x = 1,3 m/min',805,350,3]];
  L.forEach(([s,x,y,n])=>{ if(ph>=n) D.pastille(c,s,x,y+20,'#0f172a',{s:14}); });
  if(ph>=3){ D.force(c,xc+20,140,xc+70,140,'#2563eb',5,'V_x',{oy:-18}); }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,400,428,520,64,'#2563eb',{f:'#eff6ff'}); D.tm(c,'V_x = R_p · k_r · ω_{m1}',660,460,{s:28,c:'#1e3a8a'}); c.globalAlpha=1; }
 }}'''

A_RENDEMENT = r'''{W:960,H:540,phases:[
 {t:"Puissance d’entrée : celle du moteur, P_e = C_m1 · ω_m1.",d:3.5},
 {t:"Une partie se perd en frottements (roue et vis, poulies) : 10 %.",d:3.5},
 {t:"Puissance de sortie : P_s = F_m1 · V_x, reçue par le chariot.",d:3.5},
 {t:"η = P_s / P_e, donc C_m1 = F_m1 R_p k_r / η ≈ 0,78 N·m.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  const k0=K.ease(ph===0?p:1), k1=ph>=1?K.ease(ph===1?p:1):0, k2=ph>=2?K.ease(ph===2?p:1):0;
  // flux de puissance (Sankey)
  const y=200, h=140;
  const g=c.createLinearGradient(80,0,880,0); g.addColorStop(0,'#16a34a'); g.addColorStop(1,'#2563eb');
  c.fillStyle='#16a34a'; c.fillRect(80,y,220*k0,h);
  if(ph>=1){ c.fillStyle=g; c.beginPath(); c.moveTo(300,y+h*0.1); c.lineTo(300+360*k2,y+h*0.1); c.lineTo(300+360*k2,y+h); c.lineTo(300,y+h); c.closePath(); c.fill();
   c.fillStyle='#ef4444'; c.beginPath(); c.moveTo(300,y); c.lineTo(300,y+h*.1); c.bezierCurveTo(360,y+h*.1,380,y-20,380,y-20-140*k1); c.lineTo(366,y-20-140*k1); c.bezierCurveTo(366,y,340,y,300,y); c.fill();
   for(let i=0;i<3;i++){ const f=((T*.6+i/3)%1); c.fillStyle=`rgba(239,68,68,${(1-f)*.7})`; c.beginPath(); c.arc(373+Math.sin(f*9)*6,y-40-f*120*k1,4+f*4,0,7); c.fill(); }
   D.pastille(c,'pertes : (1−η) P_e',470,y-110,'#dc2626',{s:15}); }
  if(ph>=2){ c.fillStyle='#2563eb'; c.beginPath(); c.moveTo(660,y+h*.1); c.lineTo(820,y+h*.1); c.lineTo(870,y+h*.55); c.lineTo(820,y+h); c.lineTo(660,y+h); c.closePath(); c.globalAlpha=k2; c.fill(); c.globalAlpha=1; }
  D.t(c,'P_e = C_m1·ω_m1',190,y+h+34,{s:16,c:'#15803d',w:800}); if(ph>=2) D.t(c,'P_s = F_m1·V_x',760,y+h+34,{s:16,c:'#1d4ed8',w:800});
  D.t(c,'moteur',190,y+h/2,{s:18,c:'#fff',w:800}); if(ph>=2) D.t(c,'chariot',760,y+h*.55,{s:18,c:'#fff',w:800});
  if(ph>=1) D.t(c,'90 %',500,y+h*.55,{s:22,c:'#fff',w:900});
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,120,430,720,80,'#2563eb',{f:'#eff6ff'}); D.tm(c,'η = F_{m1}V_x / (C_{m1}ω_{m1})  ⇒  C_{m1} = F_{m1} R_p k_r / η',480,470,{s:22,c:'#1e3a8a'}); c.globalAlpha=1; }
 }}'''

A_LOI = r'''{W:960,H:540,phases:[
 {t:"Le cahier des charges : V_x passe de 0 à 1,3 m/min en 0,1 s.",d:4},
 {t:"L’accélération est la pente : ẍ = ΔV/Δt = (1,3/60)/0,1 ≈ 0,22 m/s².",d:4.5},
 {t:"Il faut vaincre la charge F_x = 1000 N…",d:3},
 {t:"…et accélérer 4000 kg : M·ẍ ≈ 867 N en plus.",d:3.5},
 {t:"F_m1 = F_x + M ẍ ≈ 1867 N.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  const ox=90, oy=430, W=420, H=300;
  c.strokeStyle='#e2e8f0'; c.lineWidth=1; for(let k=1;k<=5;k++){ c.beginPath(); c.moveTo(ox,oy-k*H/5); c.lineTo(ox+W,oy-k*H/5); c.stroke(); }
  D.fl(c,ox,oy,ox+W+30,oy,'#334155',2.2,11); D.fl(c,ox,oy,ox,oy-H-30,'#334155',2.2,11); D.tm(c,'t (s)',ox+W+30,oy+24,{s:16}); D.tm(c,'V_x (m/min)',ox+60,oy-H-34,{s:16});
  const tx=t=>ox+t/0.3*W, vy=v=>oy-v/1.5*H; const k=K.ease(ph===0?p:1);
  c.strokeStyle='#2563eb'; c.lineWidth=4; c.lineJoin='round'; c.beginPath(); c.moveTo(tx(0),vy(0)); const tf=0.3*k; if(tf<=0.1) c.lineTo(tx(tf),vy(1.3*tf/0.1)); else { c.lineTo(tx(.1),vy(1.3)); c.lineTo(tx(tf),vy(1.3)); } c.stroke();
  c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(tx(.1),oy); c.lineTo(tx(.1),vy(1.3)); c.lineTo(ox,vy(1.3)); c.stroke(); c.setLineDash([]);
  D.t(c,'0,1',tx(.1),oy+20,{s:14,c:'#475569'}); D.t(c,'1,3',ox-22,vy(1.3),{s:14,c:'#475569'});
  if(ph>=1){ const a=K.ease(ph===1?p:1); c.globalAlpha=a; c.strokeStyle='#ea580c'; c.lineWidth=2.5; c.beginPath(); c.moveTo(tx(0),vy(0)); c.lineTo(tx(.1),vy(0)); c.lineTo(tx(.1),vy(1.3)); c.stroke(); D.pastille(c,'pente = ẍ ≈ 0,22 m/s²',tx(.2),vy(.55),'#ea580c',{s:15}); c.globalAlpha=1; }
  // barres d'effort
  const bx=620, base=430, sc=0.13;
  if(ph>=2){ const a=K.ease(ph===2?p:1); c.fillStyle='#ea580c'; c.fillRect(bx,base-1000*sc*a,90,1000*sc*a); D.t(c,'F_x',bx+45,base-1000*sc*a/2,{s:18,c:'#fff',w:800}); D.t(c,'1000 N',bx+45,base+20,{s:14,c:'#9a3412',w:800}); }
  if(ph>=3){ const a=K.ease(ph===3?p:1); c.fillStyle='#7c3aed'; c.fillRect(bx,base-1000*sc-867*sc*a,90,867*sc*a); D.t(c,'Mẍ',bx+45,base-1000*sc-867*sc*a/2,{s:18,c:'#fff',w:800}); D.t(c,'+ 867 N',bx+150,base-1000*sc-867*sc/2,{s:15,c:'#6d28d9',w:800}); }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,560,40,360,70,'#2563eb',{f:'#eff6ff'}); D.tm(c,'F_{m1} = F_x + Mẍ ≈ 1867 N',740,75,{s:22,c:'#1e3a8a'}); c.globalAlpha=1; }
 }}'''

A_TEC = r'''{W:960,H:540,phases:[
 {t:"Système Σ : tout ce qui tourne, de l’arbre moteur à la poulie.",d:3.5},
 {t:"Son énergie cinétique, ramenée à l’arbre moteur : E_c = ½ J_1éq ω_m1².",d:4},
 {t:"Puissances : moteur, sortie vers le chariot, pertes.",d:4},
 {t:"TEC : dE_c/dt = somme des puissances.",d:4},
 {t:"On isole C_m1 : (J_1éq ω̇ + F_m1 R_p k_r)/η ≈ 1,47 N·m.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  const w=Math.min(1,(T%5)/1.2)*8;
  D.carte(c,60,70,380,190,'#16a34a',{f:'#f0fdf4'}); D.t(c,'Σ : rotor + roue et vis + arbre + poulies',250,96,{s:14,c:'#15803d',w:800});
  D.engrenage(c,150,180,46,16,T*w,'#16a34a'); D.engrenage(c,250,180,30,10,-T*w*1.6,'#2563eb'); D.poulie(c,360,180,40,T*w*.7);
  if(ph>=1){ const a=K.ease(ph===1?p:1); c.globalAlpha=a; D.carte(c,500,70,400,90,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'E_c(Σ/0) = ½ J_{1éq} ω_{m1}²',700,115,{s:24,c:'#5b21b6'}); c.globalAlpha=1;
   const e=(Math.min(1,(T%5)/1.2))**2; D.t(c,'énergie cinétique',700,190,{s:13,c:'#64748b',w:800}); D.jauge(c,560,205,280,16,e,'#7c3aed'); }
  if(ph>=2){ const a=K.ease(ph===2?p:1); c.globalAlpha=a;
   D.force(c,60,330,230,330,'#16a34a',8,'C_{m1}ω_{m1}',{oy:-24}); D.force(c,330,330,500,330,'#2563eb',8,'−F_{m1}V_x',{oy:-24}); D.force(c,600,330,770,330,'#dc2626',8,'(η−1)C_{m1}ω_{m1}',{oy:-24});
   D.t(c,'motrice',145,360,{s:13,c:'#64748b',w:800}); D.t(c,'vers le chariot',415,360,{s:13,c:'#64748b',w:800}); D.t(c,'pertes',685,360,{s:13,c:'#64748b',w:800}); c.globalAlpha=1; }
  if(ph>=3){ const a=K.ease(ph===3?p:1); c.globalAlpha=a; D.carte(c,90,392,780,58,'#2563eb',{f:'#eff6ff'}); D.tm(c,'η C_{m1} ω_{m1} − F_{m1} R_p k_r ω_{m1} = J_{1éq} ω_{m1} ω̇_{m1}',480,421,{s:21,c:'#1e3a8a'}); c.globalAlpha=1; }
  if(ph===4){ const a=K.ease(p); c.globalAlpha=a; D.carte(c,170,462,620,58,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'C_{m1} = (J_{1éq} ω̇_{m1} + F_{m1} R_p k_r) / η ≈ 1,47 N·m',480,491,{s:21,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

A_CATALOGUE = r'''{W:960,H:540,phases:[
 {t:"Besoin en sortie de réducteur : C_r ≈ 1,47 × 50 ≈ 73,5 N·m.",d:4},
 {t:"On cherche dans DT1 les motoréducteurs qui donnent au moins 73,5 N·m.",d:4.5},
 {t:"30A et 40A sont trop faibles ; 50A à 1400 tr/min aussi (69 N·m).",d:4.5},
 {t:"Le jury retient le MRT 60A : 122 N·m, large marge.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  const rows=[['30A',17,19,22],['40A',39,44,52],['50A',69,77,90],['60A',122,136,160]];
  const x0=110,y0=110,cw=170,rh=64; const cols=['MRT','1400 tr/min','900 tr/min','500 tr/min'];
  cols.forEach((t,j)=>{ c.fillStyle='#f1f5f9'; c.fillRect(x0+j*cw,y0,cw,48); D.t(c,t,x0+j*cw+cw/2,y0+24,{s:15,c:'#334155',w:800}); });
  rows.forEach((r,i)=>{ r.forEach((v,j)=>{ const x=x0+j*cw, y=y0+48+i*rh; let f='#fff';
    if(j>0&&ph>=2){ f=v>=73.5?'#dcfce7':'#fee2e2'; }
    if(ph>=3&&i===3) f=j===0?'#bbf7d0':(v>=73.5?'#86efac':f);
    c.fillStyle=f; c.fillRect(x,y,cw,rh); c.strokeStyle='#e2e8f0'; c.strokeRect(x,y,cw,rh); D.t(c,j?v+' N·m':v,x+cw/2,y+rh/2,{s:17,c:'#0f172a',w:j?650:850}); }); });
  if(ph>=0){ D.pastille(c,'besoin : C_r ≥ 73,5 N·m',480,60,'#2563eb',{s:16}); }
  if(ph>=1){ const k=K.ease(ph===1?p:1); const yl=y0+48+4*rh+30; c.strokeStyle='#2563eb'; c.lineWidth=3; c.setLineDash([8,6]); c.beginPath(); c.moveTo(x0+cw,yl); c.lineTo(x0+cw+3*cw*k,yl); c.stroke(); c.setLineDash([]); D.t(c,'seuil 73,5 N·m',x0+cw+3*cw*k/2,yl+20,{s:14,c:'#1d4ed8',w:800}); }
  if(ph===3){ c.globalAlpha=K.ease(p); c.strokeStyle='#16a34a'; c.lineWidth=4; D.boite(c,x0-6,y0+48+3*rh-4,4*cw+12,rh+8,10); c.stroke(); D.pastille(c,'MRT 60A',x0-6+4*cw+70,y0+48+3*rh+rh/2,'#16a34a',{s:16}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#0f172a','#172554'); const P=SUP.iso(270,198,.4); const cy=(T%10)/10; let x=150+cy*160, z=0, coupe=null; if(cy>.3&&cy<.7){ z=K.ease((cy-.3)/.2)*92; if(cy>.4) coupe=x+50; } if(cy>=.5&&cy<.7) z=92; if(cy>=.7) { z=92*(1-K.ease((cy-.7)/.1)); x=310-K.ease((cy-.8)/.2)*160; }
  SUP.module(c,P,{x,z,th:T*8,prof:T*30,coupe}); D.t(c,'module de coupe à la volée',320,372,{s:14,c:'#93c5fd',w:800}); }'''

# ---------------- cours ----------------
COURS = {
 'sections': [
  {'id': 'support', 'court': 'Le support', 'titre': 'Le module de coupe à la volée',
   'chapo': 'Avant toute équation : comprendre ce qui bouge, dans quelle direction, et pourquoi.',
   'html': '''<div id="anA1"></div>
<div class="cols"><div class="carte"><h4>La pultrusion</h4><p>Des fibres imprégnées de résine sont tirées à travers une filière chauffée. Le profilé avance sans jamais s’arrêter.</p></div>
<div class="carte"><h4>La coupe à la volée</h4><p>Pour couper sans arrêter la ligne, le chariot suit le profilé à la même vitesse pendant la coupe.</p></div>
<div class="carte"><h4>Quatre axes</h4><p>1 : chariot selon x. 2 : traverse selon y. 3 : porte-scie selon z. 4 : rotation de la scie autour de x.</p></div></div>
''' + note('jury', 'il est conseillé de commencer par la partie A « afin de s’approprier le support ». Les parties sont pourtant indépendantes : on peut traiter E ou B avant si on s’y sent plus solide.')},
  {'id': 'isolement', 'court': 'Isoler, faire le bilan', 'titre': 'Isoler un système et faire le bilan des actions extérieures',
   'chapo': 'Trois questions (A.1, A.2, A.3), une seule méthode : isoler, lister, choisir le théorème, projeter.',
   'html': '''<div id="anA2"></div>
''' + etapes(['<b>Isoler</b> : écrire « On isole Σ = {…} » et dessiner la frontière.', '<b>Bilan des actions extérieures</b> : actions à distance (pesanteur), puis une action par liaison coupée par la frontière, puis les actionneurs et les charges.', '<b>Écrire chaque action sous forme de torseur</b>, au point où il est le plus simple.', '<b>Choisir le théorème</b> : résultante dynamique pour une translation, moment dynamique pour une rotation.', '<b>Projeter</b> sur la direction où les inconnues de liaison disparaissent.']) + fbloc(f'{{𝒯<sub>pes→Σ</sub>}} = {{ −(m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) g {vec("z")} ; {vec("0")} }}<sub>G</sub>', 'Torseur de la pesanteur') + fbloc(f'F<sub>m1</sub> − F<sub>x</sub> = (m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) · ẍ', '(E1) : TRD projeté sur x') + note('piege', f'une liaison glissière parfaite de direction {vec("x")} ne transmet <b>aucun effort selon {vec("x")}</b> : R<sub>0→1</sub>·{vec("x")} = 0. C’est elle qui fait disparaître les inconnues quand on projette sur x.') + '''
<h3>Isolement pour l’axe n°3 (question A.2)</h3><p>Le vérin agit entre la traverse (2) et le porte-scie (3). On isole donc Σ’ = {3+4} : le vérin est coupé par la frontière, son action devient extérieure.</p><div id="anA3"></div>''' + fbloc(f'−(m<sub>3</sub>+m<sub>4</sub>) g + F<sub>m3</sub> − F<sub>z</sub> = (m<sub>3</sub>+m<sub>4</sub>) · z̈', '(E3) : TRD projeté sur z') + '''
<h3>Isolement de la scie (question A.3)</h3><p>La scie tourne : on écrit le théorème du moment dynamique, en son centre G<sub>4</sub>, projeté sur l’axe de rotation x.</p><div id="anA4"></div>''' + fbloc('C<sub>m4</sub> − C<sub>r</sub> = J<sub>4</sub> · θ̈', '(E4) : TMD en G₄ projeté sur x') + note('jury', '« Appliquer le théorème (en précisant la direction de projection, éventuellement le point de calcul) ». Ces précisions rapportent des points : écris-les toujours.')},
  {'id': 'chaine', 'court': 'Chaîne de transmission', 'titre': 'Remonter la chaîne : du moteur au chariot',
   'chapo': 'Question A.4 : relier la vitesse du chariot à la vitesse du moteur.',
   'html': '''<div id="anA5"></div>''' + fbloc(f'k<sub>r</sub> = {fr("ω<sub>r</sub>", "ω<sub>m1</sub>")} = {fr(1, 50)}', 'Rapport de réduction') + fbloc(f'V<sub>x</sub> = R<sub>p</sub> · ω<sub>r</sub>   ⇒   {cadre("V<sub>x</sub> = R<sub>p</sub> · k<sub>r</sub> · ω<sub>m1</sub>")}', 'Courroie sans glissement') + note('astuce', 'vérifie l’homogénéité : R<sub>p</sub> en m, ω en rad·s⁻¹, k<sub>r</sub> sans unité, donc V<sub>x</sub> en m·s⁻¹. Le jury demande que cette vérification soit « systématique ».') + note('piege', 'V<sub>x</sub> est donnée en m·min⁻¹ : 1,3 m·min⁻¹ = 1,3/60 ≈ 0,0217 m·s⁻¹. Oublier la conversion multiplie le résultat par 60.')},
  {'id': 'rendement', 'court': 'Rendement et couple', 'titre': 'Régime permanent : rendement et couple moteur',
   'chapo': 'Questions A.5, A.6, A.7 : à vitesse constante, l’accélération est nulle.',
   'html': '''<div id="anA6"></div>''' + fbloc(f'Régime permanent : ẍ = 0   ⇒   F<sub>m1</sub> = F<sub>x</sub> = 1000 N', '(E1) en régime permanent') + fbloc(f'η = {fr("P<sub>s</sub>", "P<sub>e</sub>")} = {fr("F<sub>m1</sub> · V<sub>x</sub>", "C<sub>m1</sub> · ω<sub>m1</sub>")}   ⇒   {cadre("C<sub>m1</sub> = " + fr("F<sub>m1</sub> · R<sub>p</sub> · k<sub>r</sub>", "η"))}', 'Rendement global') + fbloc(f'C<sub>m1</sub> = {fr("1000 × 0,035 × 1/50", "0,9")} ≈ {cadre("0,78 N·m")}', 'Application numérique (A.7)') + note('info', 'le rendement est toujours <b>sortie sur entrée</b>, donc inférieur à 1. Le couple moteur est plus grand que s’il n’y avait pas de pertes : on <b>divise</b> par η.')},
  {'id': 'dynamique', 'court': 'Régime dynamique', 'titre': 'Régime dynamique : accélérer 4 tonnes en 0,1 s',
   'chapo': 'Question A.8 : la loi de vitesse donne l’accélération, (E1) donne l’effort.',
   'html': '''<div id="anA7"></div>''' + fbloc(f'ẍ = {fr("ΔV", "Δt")} = {fr("1,3 / 60", "0,1")} ≈ 0,217 m·s⁻²', 'Accélération (rampe)') + fbloc(f'F<sub>m1</sub> = F<sub>x</sub> + M · ẍ = 1000 + 4000 × 0,217 ≈ {cadre("1867 N")}', '(E1) en régime dynamique') + note('jury', '« manque de recul sur les calculs » : ici l’effort double presque par rapport au régime permanent. C’est logique (4 tonnes à mettre en mouvement très vite) : dis-le en une phrase.')},
  {'id': 'tec', 'court': 'Théorème de l’énergie cinétique', 'titre': 'Le théorème de l’énergie cinétique et l’inertie équivalente',
   'chapo': 'Questions A.9 et A.10 : une seule équation scalaire pour toute la chaîne en rotation.',
   'html': '''<div id="anA8"></div>''' + fbloc(f'{fr("d", "dt")} E<sub>c</sub>(Σ/R<sub>0</sub>) = P<sub>ext→Σ</sub> + P<sub>int</sub>', 'Théorème de l’énergie cinétique') + fbloc(f'E<sub>c</sub>(Σ/0) = {fr(1, 2)} J<sub>1éq</sub> ω<sub>m1</sub>²', 'Inertie ramenée sur l’arbre moteur') + fbloc(f'{cadre("C<sub>m1</sub> = " + fr("J<sub>1éq</sub> · ω̇<sub>m1</sub> + F<sub>m1</sub> · R<sub>p</sub> · k<sub>r</sub>", "η"))}', 'Couple moteur en régime dynamique') + '''
<table class="t"><tr><th>Grandeur</th><th>Calcul</th><th>Valeur</th></tr>
<tr><td>ω<sub>max</sub></td><td>V<sub>max</sub> / (R<sub>p</sub> k<sub>r</sub>) = (1,3/60) / (0,035/50)</td><td>≈ 31 rad·s⁻¹ (≈ 296 tr/min)</td></tr>
<tr><td>ω̇<sub>m1</sub></td><td>31 / 0,1</td><td>≈ 310 rad·s⁻²</td></tr>
<tr class="hl"><td>C<sub>m1</sub></td><td>(4·10⁻⁵ × 310 + 1867 × 0,035/50) / 0,9</td><td>≈ 1,47 N·m</td></tr></table>''' + note('astuce', 'le terme d’inertie du moteur (4·10⁻⁵ × 310 ≈ 0,012 N·m) est minuscule devant celui de la charge (≈ 1,31 N·m). Le savoir permet de vérifier l’ordre de grandeur du résultat.') + note('piege', 'la puissance perdue s’écrit (η − 1) C<sub>m1</sub> ω<sub>m1</sub> : elle est négative. Avec ce signe, η se retrouve devant C<sub>m1</sub> ω<sub>m1</sub> dans le bilan.')},
  {'id': 'catalogue', 'court': 'Choisir sur catalogue', 'titre': 'Choisir le motoréducteur sur catalogue',
   'chapo': 'Question A.11 : une démarche de choix, pas un nom jeté au hasard.',
   'html': '''<div id="anA9"></div>''' + etapes(['Couple maximal en sortie de réducteur : C<sub>r</sub> ≈ C<sub>m1</sub>/k<sub>r</sub> = 1,47 × 50 ≈ 73,5 N·m.', 'Vitesse de sortie nécessaire : ω<sub>r</sub> = 31/50 ≈ 0,62 rad·s⁻¹ (≈ 5,9 tr/min), atteinte grâce au variateur.', 'Puissance utile en sortie : P = C<sub>r</sub> · ω<sub>r</sub> ≈ 73,5 × 0,62 ≈ 46 W.', 'Dans DT1, garder les modèles dont le couple dépasse 73,5 N·m, puis prendre une marge.']) + note('jury', 'le corrigé retient le <b>MRT 60A</b> (122 N·m à 1400 tr/min). Le 50A à 900 ou 500 tr/min dépasse aussi 73,5 N·m, mais avec une marge faible : le dire montre que tu as lu tout le tableau.') + note('piege', 'le corrigé publié écrit « P ≈ 73,5 × 300/50 ≈ 440 W » : ce calcul multiplie un couple par des tr/min, ce n’est pas homogène. En rad·s⁻¹ on trouve environ 46 W. Le sujet le dit : si tu repères une erreur, signale-la proprement et poursuis.')},
 ],
 'objectifs': '<ul><li>Isoler un système et écrire le bilan des actions extérieures en torseurs.</li><li>Choisir et projeter le bon théorème (TRD, TMD, TEC).</li><li>Relier vitesses, couples et puissances le long d’une chaîne de transmission.</li><li>Choisir un motoréducteur sur catalogue en justifiant.</li></ul>',
 'competences': '<ul><li>Modéliser un mécanisme (isolement, liaisons parfaites).</li><li>Appliquer le principe fondamental de la dynamique.</li><li>Exploiter une documentation technique.</li><li>Conclure vis-à-vis d’une exigence du cahier des charges.</li></ul>',
 'questions': '<p>A.1 à A.11 — partie la moins réussie avec C : <b>14,9 %</b> de réussite en 2026.</p>',
 'trace': f'''<h3>Ce qu’il faut savoir refaire sans hésiter</h3>
<ul><li><b>Isoler</b> → <b>bilan</b> (pesanteur, liaisons coupées, actionneurs, charges) → <b>théorème</b> → <b>projection</b>.</li>
<li>Glissière parfaite de direction {vec("u")} : R·{vec("u")} = 0. Pivot parfait d’axe (A, {vec("u")}) : M<sub>A</sub>·{vec("u")} = 0.</li>
<li>Chaîne : V<sub>x</sub> = R<sub>p</sub> · k<sub>r</sub> · ω<sub>m1</sub> (vérifier les unités, convertir les m·min⁻¹).</li>
<li>Rendement : η = P<sub>sortie</sub>/P<sub>entrée</sub> ; régime permanent : C<sub>m1</sub> = F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub> / η.</li>
<li>Régime dynamique : ẍ = ΔV/Δt, F<sub>m1</sub> = F<sub>x</sub> + M ẍ ; TEC : C<sub>m1</sub> = (J<sub>éq</sub> ω̇ + F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub>)/η.</li>
<li>Catalogue : comparer le couple <b>en sortie de réducteur</b>, prendre une marge, conclure sur l’exigence.</li></ul>
<p><b>Valeurs du sujet :</b> C<sub>m1</sub> ≈ 0,78 N·m (permanent) ; F<sub>m1</sub> ≈ 1867 N ; ω<sub>max</sub> ≈ 31 rad·s⁻¹ ; C<sub>m1</sub> ≈ 1,47 N·m (dynamique) ; MRT 60A.</p>''',
 'anims': {'anA1': A_SUPPORT, 'anA2': A_ISOLE, 'anA3': A_ISOLE3, 'anA4': A_SCIE, 'anA5': A_CHAINE, 'anA6': A_RENDEMENT, 'anA7': A_LOI, 'anA8': A_TEC, 'anA9': A_CATALOGUE},
}

# ---------------- TP : une mission par question du sujet ----------------
def tor(*lignes):
    return '<br>'.join(lignes)

MISSIONS = [
 {'id': 'A1', 'q': 'A.1', 'titre': 'Isoler Σ = {1+2+3+4} et obtenir (E1)', 'pts': 1,
  'enonce': 'En isolant Σ = {(1)+(2)+(3)+(4)}, établir le bilan des actions mécaniques extérieures sous forme de torseurs. Appliquer le théorème issu du PFD (direction de projection, point éventuel) permettant d’obtenir <b>(E1) : F<sub>m1</sub> − F<sub>x</sub> = (m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) ẍ</b>.',
  'donnees': ['R₀ galiléen', 'liaisons parfaites', 'g = −g z', 'masse totale 4000 kg', 'F_x = 1000 N'],
  'qcm': {'q': 'Quelles actions font partie du bilan extérieur à Σ ? (plusieurs réponses)', 'multi': True, 'c': [
     ('La pesanteur sur Σ', True), ('L’action du bâti (0) sur le chariot (1), via la glissière', True), ('L’action de l’actionneur de l’axe 1 sur (1)', True), ('La charge −F<sub>x</sub> sur le chariot', True), ('L’action de la traverse (2) sur le porte-scie (3)', False), ('Le couple moteur C<sub>m4</sub> de la scie', False)]},
  'mini_titre': 'actions intérieures ou extérieures ?', 'mini': '<p>Une action est <b>extérieure</b> si elle vient d’un solide qui n’est pas dans Σ. Les liaisons entre solides de Σ (2/1, 3/2, 4/3) et l’actionneur de la scie (entre 3 et 4) sont <b>intérieures</b> : elles ne figurent pas dans le bilan.</p><div id="mA1"></div>',
  'reso': etapes(['On isole Σ = {(1)+(2)+(3)+(4)}.', f'Pesanteur : {{𝒯<sub>pes→Σ</sub>}} = {{ −(m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) g {vec("z")} ; {vec("0")} }}<sub>G</sub>.', f'Glissière 0→1 de direction {vec("x")} : {{𝒯<sub>0→1</sub>}} avec R<sub>0→1</sub>·{vec("x")} = 0 (liaison parfaite).', f'Actionneur : {{𝒯<sub>mot→1</sub>}} = {{ F<sub>m1</sub> {vec("x")} ; {vec("0")} }}<sub>O</sub>. Charge : {{𝒯<sub>charge→1</sub>}} = {{ −F<sub>x</sub> {vec("x")} ; {vec("0")} }}<sub>O</sub>.', f'Théorème de la résultante dynamique, en projection sur {vec("x")} : la pesanteur (selon z) et R<sub>0→1</sub> (sans composante x) disparaissent : F<sub>m1</sub> − F<sub>x</sub> = (m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) ẍ.']),
  'copie': 'On isole Σ = {(1)+(2)+(3)+(4)}.<br><span class="souligne">BAME :</span> pesanteur {−M g z ; 0}<sub>G</sub> ; glissière 0→1 : R<sub>0→1</sub>·x = 0 ; actionneur {F<sub>m1</sub> x ; 0}<sub>O</sub> ; charge {−F<sub>x</sub> x ; 0}<sub>O</sub>.<br>TRD appliqué à Σ dans R<sub>0</sub> galiléen, <span class="souligne">projeté sur x</span> :<br><span class="encadre">F<sub>m1</sub> − F<sub>x</sub> = (m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) ẍ   (E1)</span>'},
 {'id': 'A2', 'q': 'A.2', 'titre': 'Choisir l’isolement pour F_m3 et établir (E3)', 'pts': 1,
  'enonce': 'Préciser l’isolement permettant de déterminer l’expression littérale de F<sub>m3</sub>. Établir le bilan des actions extérieures en torseurs, appliquer le théorème (projection, point) et obtenir l’équation (E3), <b>non donnée</b> dans le sujet.',
  'qcm': {'q': 'Quel isolement et quelle projection ?', 'c': [('Σ’ = {3+4}, TRD projeté sur z', True), ('Σ = {1+2+3+4}, TRD projeté sur z', False), ('{4} seul, TMD en G₄ sur x', False), ('{2+3}, TRD projeté sur y', False)]},
  'mini_titre': 'isoler au bon endroit', 'mini': '<p>Pour faire apparaître une action dans un bilan, la frontière doit la <b>couper</b>. Le vérin de l’axe 3 agit entre (2) et (3) : on isole donc ce qui est porté par le vérin, soit {3+4}.</p><div id="mA2"></div>',
  'reso': etapes(['On isole Σ’ = {(3)+(4)}.', f'Pesanteur : {{ −m<sub>3</sub> g {vec("z")} ; {vec("0")} }}<sub>G3</sub> et {{ −m<sub>4</sub> g {vec("z")} ; {vec("0")} }}<sub>G4</sub>.', f'Glissière 2→3 de direction {vec("z")} : R<sub>2→3</sub>·{vec("z")} = 0.', f'Actionneur : {{ F<sub>m3</sub> {vec("z")} ; {vec("0")} }}<sub>P</sub> ; charge : {{ −F<sub>z</sub> {vec("z")} ; {vec("0")} }}<sub>P</sub>.', f'TRD projeté sur {vec("z")} : −(m<sub>3</sub>+m<sub>4</sub>) g + F<sub>m3</sub> − F<sub>z</sub> = (m<sub>3</sub>+m<sub>4</sub>) z̈.']),
  'copie': 'On isole Σ’ = {(3)+(4)} (le vérin de l’axe 3 agit entre (2) et (3)).<br>BAME : poids de 3 et 4 ; glissière 2→3 : R<sub>2→3</sub>·z = 0 ; vérin {F<sub>m3</sub> z ; 0} ; charge {−F<sub>z</sub> z ; 0}.<br>TRD projeté sur z :<br><span class="encadre">−(m<sub>3</sub>+m<sub>4</sub>) g + F<sub>m3</sub> − F<sub>z</sub> = (m<sub>3</sub>+m<sub>4</sub>) z̈   (E3)</span>'},
 {'id': 'A3', 'q': 'A.3', 'titre': 'Isoler la scie (4) et obtenir (E4)', 'pts': 1,
  'enonce': 'En isolant la scie (4), établir le bilan des actions extérieures en torseurs. Appliquer le théorème (projection, point) permettant d’obtenir <b>(E4) : C<sub>m4</sub> − C<sub>r</sub> = J<sub>4</sub> θ̈</b>.',
  'qcm': {'q': 'Quel théorème, en quel point, projeté sur quoi ?', 'c': [('Moment dynamique en G₄, projeté sur x', True), ('Résultante dynamique, projetée sur x', False), ('Moment dynamique en O, projeté sur z', False), ('Énergie cinétique appliquée à {3+4}', False)]},
  'mini_titre': 'pivot parfait', 'mini': f'<p>Une liaison pivot parfaite d’axe (G<sub>4</sub>, {vec("x")}) transmet n’importe quelle résultante et n’importe quel moment, <b>sauf</b> un moment selon son axe : M<sub>G4,3→4</sub>·{vec("x")} = 0. Le poids passe par G<sub>4</sub> : son moment en G<sub>4</sub> est nul.</p><div id="mA3"></div>',
  'reso': etapes(['On isole la scie (4).', f'Pesanteur {{ −m<sub>4</sub> g {vec("z")} ; {vec("0")} }}<sub>G4</sub> : moment nul en G<sub>4</sub>.', f'Pivot 3→4 : M<sub>G4,3→4</sub>·{vec("x")} = 0.', f'Couple moteur {{ {vec("0")} ; C<sub>m4</sub> {vec("x")} }}<sub>G4</sub> et couple résistant {{ {vec("0")} ; −C<sub>r</sub> {vec("x")} }}<sub>G4</sub>.', f'TMD en G<sub>4</sub> projeté sur {vec("x")} : C<sub>m4</sub> − C<sub>r</sub> = J<sub>4</sub> θ̈.']),
  'copie': 'On isole (4). BAME : poids (moment nul en G<sub>4</sub>) ; pivot 3→4 : M<sub>G4</sub>·x = 0 ; moteur {0 ; C<sub>m4</sub> x}<sub>G4</sub> ; coupe {0 ; −C<sub>r</sub> x}<sub>G4</sub>.<br>TMD en G<sub>4</sub>, projeté sur x :<br><span class="encadre">C<sub>m4</sub> − C<sub>r</sub> = J<sub>4</sub> θ̈   (E4)</span>'},
 {'id': 'A4', 'q': 'A.4', 'titre': 'Vitesse du chariot en fonction de ω_m1', 'pts': 1,
  'enonce': 'Déterminer l’expression littérale de la vitesse d’avance V<sub>x</sub> en fonction de ω<sub>m1</sub> et des données utiles. Puis, pour vérifier : calculer ω<sub>m1</sub> quand V<sub>x</sub> = 1,3 m·min⁻¹.',
  'donnees': ['R_p = 0,035 m', 'k_r = 1/50', 'V_x = 1,3 m·min⁻¹'],
  'champs': [('ω_m1 pour 1,3 m/min', 30.95, 'rad·s⁻¹', .03)],
  'mini_titre': 'relation roulement sans glissement', 'mini': '<p>Courroie qui ne glisse pas : la vitesse de la courroie est celle d’un point de la périphérie de la poulie, V = R·ω. Le chariot est lié à la courroie.</p><div id="mA4"></div>',
  'reso': etapes(['Réducteur : ω<sub>r</sub> = k<sub>r</sub> ω<sub>m1</sub>.', 'Non-glissement courroie/poulie : V<sub>x</sub> = R<sub>p</sub> ω<sub>r</sub>.', f'D’où {cadre("V<sub>x</sub> = R<sub>p</sub> k<sub>r</sub> ω<sub>m1</sub>")}.', 'A.N. : ω<sub>m1</sub> = V<sub>x</sub>/(R<sub>p</sub> k<sub>r</sub>) = (1,3/60)/(0,035/50) = 0,02167/0,0007 ≈ 31 rad·s⁻¹.']),
  'copie': 'Réducteur : ω<sub>r</sub> = k<sub>r</sub>·ω<sub>m1</sub>. Courroie sans glissement : V<sub>x</sub> = R<sub>p</sub>·ω<sub>r</sub>.<br><span class="encadre">V<sub>x</sub> = R<sub>p</sub>·k<sub>r</sub>·ω<sub>m1</sub></span>  (homogène : m × rad·s⁻¹ → m·s⁻¹)'},
 {'id': 'A5', 'q': 'A.5', 'titre': '(E1) en régime permanent', 'pts': .5,
  'enonce': 'Écrire l’équation scalaire (E1) en régime permanent, puis donner la valeur de F<sub>m1</sub>.',
  'champs': [('F_m1 en régime permanent', 1000, 'N', .01)],
  'mini_titre': 'régime permanent', 'mini': '<p>Régime permanent = vitesse constante, donc accélération nulle : ẍ = 0. Le terme de droite de (E1) disparaît.</p>',
  'reso': etapes(['Régime permanent : ẍ = 0.', f'(E1) devient {cadre("F<sub>m1</sub> = F<sub>x</sub> = 1000 N")}.']),
  'copie': 'En régime permanent, ẍ = 0, donc (E1) s’écrit : <span class="encadre">F<sub>m1</sub> = F<sub>x</sub> = 1000 N</span>'},
 {'id': 'A6', 'q': 'A.6', 'titre': 'Rendement global et couple moteur', 'pts': 1,
  'enonce': 'Exprimer le rendement global η en fonction des puissances d’entrée et de sortie. En déduire l’expression de C<sub>m1</sub> en régime permanent, en fonction de F<sub>m1</sub>, R<sub>p</sub>, k<sub>r</sub> et η.',
  'qcm': {'q': 'Quelle expression est juste ?', 'c': [('C<sub>m1</sub> = F<sub>m1</sub>·R<sub>p</sub>·k<sub>r</sub> / η', True), ('C<sub>m1</sub> = η·F<sub>m1</sub>·R<sub>p</sub>·k<sub>r</sub>', False), ('C<sub>m1</sub> = F<sub>m1</sub>·R<sub>p</sub> / (k<sub>r</sub>·η)', False), ('C<sub>m1</sub> = F<sub>m1</sub>·η / (R<sub>p</sub>·k<sub>r</sub>)', False)]},
  'mini_titre': 'le rendement', 'mini': '<div id="mA6"></div><p>η = P<sub>sortie</sub>/P<sub>entrée</sub> ≤ 1. Ici P<sub>e</sub> = C<sub>m1</sub> ω<sub>m1</sub> (moteur) et P<sub>s</sub> = F<sub>m1</sub> V<sub>x</sub> (chariot).</p>',
  'reso': etapes([f'η = {fr("F<sub>m1</sub> V<sub>x</sub>", "C<sub>m1</sub> ω<sub>m1</sub>")}.', 'On remplace V<sub>x</sub> = R<sub>p</sub> k<sub>r</sub> ω<sub>m1</sub> : ω<sub>m1</sub> se simplifie.', f'{cadre("C<sub>m1</sub> = " + fr("F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub>", "η"))}']),
  'copie': 'η = P<sub>s</sub>/P<sub>e</sub> = F<sub>m1</sub>V<sub>x</sub>/(C<sub>m1</sub>ω<sub>m1</sub>), avec V<sub>x</sub> = R<sub>p</sub>k<sub>r</sub>ω<sub>m1</sub> :<br><span class="encadre">C<sub>m1</sub> = F<sub>m1</sub>·R<sub>p</sub>·k<sub>r</sub> / η</span>'},
 {'id': 'A7', 'q': 'A.7', 'titre': 'Valeur du couple moteur en régime permanent', 'pts': .5,
  'enonce': 'Calculer la valeur numérique du couple moteur en régime permanent.',
  'donnees': ['F_m1 = 1000 N', 'R_p = 0,035 m', 'k_r = 1/50', 'η = 0,9'],
  'champs': [('C_m1', 0.778, 'N·m', .03)],
  'reso': etapes(['C<sub>m1</sub> = 1000 × 0,035 × (1/50) / 0,9', '= 0,7 / 0,9 ≈ <b>0,78 N·m</b>.']),
  'copie': 'C<sub>m1</sub> = 1000 × 0,035 × (1/50) / 0,9 ≈ <span class="encadre">0,78 N·m</span>'},
 {'id': 'A8', 'q': 'A.8', 'titre': 'Effort F_m1 en régime dynamique', 'pts': 1,
  'enonce': 'Le chariot doit atteindre V<sub>max</sub> = 1,3 m·min⁻¹ en 0,1 s (figure 7). Reprendre (E1) en régime dynamique et calculer F<sub>m1</sub>.',
  'donnees': ['M = 4000 kg', 'F_x = 1000 N', 'rampe 0 → 1,3 m/min en 0,1 s'],
  'champs': [('accélération ẍ', 0.2167, 'm·s⁻²', .03), ('F_m1', 1867, 'N', .02)],
  'mini_titre': 'lire une loi de vitesse', 'mini': '<div id="mA8"></div><p>Sur une rampe de vitesse, l’accélération est constante et vaut la pente : ΔV/Δt (attention aux unités).</p>',
  'reso': etapes(['ẍ = (1,3/60)/0,1 ≈ 0,217 m·s⁻².', 'F<sub>m1</sub> = F<sub>x</sub> + (m<sub>1</sub>+m<sub>2</sub>+m<sub>3</sub>+m<sub>4</sub>) ẍ = 1000 + 4000 × 0,217', '≈ <b>1867 N</b> (presque le double du régime permanent).']),
  'copie': 'ẍ = V<sub>max</sub>/Δt = (1,3/60)/0,1 ≈ 0,22 m·s⁻²<br>(E1) : F<sub>m1</sub> = F<sub>x</sub> + M ẍ = 1000 + 4000 × 0,217 ≈ <span class="encadre">1867 N</span>'},
 {'id': 'A9', 'q': 'A.9', 'titre': 'TEC sur la chaîne en rotation', 'pts': 1.5,
  'enonce': 'On isole Σ = {rotor + réducteur + arbre + accouplements + poulies/courroie}, d’inertie équivalente J<sub>1éq</sub> ramenée sur l’arbre moteur. Appliquer le TEC et en déduire C<sub>m1</sub> en régime dynamique.',
  'qcm': {'q': 'Quelle expression obtient-on ?', 'c': [('C<sub>m1</sub> = (J<sub>1éq</sub> dω<sub>m1</sub>/dt + F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub>) / η', True), ('C<sub>m1</sub> = J<sub>1éq</sub> dω<sub>m1</sub>/dt + η F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub>', False), ('C<sub>m1</sub> = (J<sub>1éq</sub> ω<sub>m1</sub> + F<sub>m1</sub> R<sub>p</sub>) / η', False), ('C<sub>m1</sub> = J<sub>1éq</sub> dω<sub>m1</sub>/dt / (F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub> η)', False)]},
  'mini_titre': 'le TEC en quatre lignes', 'mini': '<div id="mA9"></div>' + etapes(['Énergie cinétique : E<sub>c</sub> = ½ J<sub>éq</sub> ω².', 'Dérivée : dE<sub>c</sub>/dt = J<sub>éq</sub> ω ω̇.', 'Puissances : motrice C ω, sortie −F V, pertes (η−1) C ω.', 'Égaler, puis simplifier par ω.']),
  'reso': etapes(['E<sub>c</sub>(Σ/0) = ½ J<sub>1éq</sub> ω<sub>m1</sub>².', 'P<sub>ext</sub> = C<sub>m1</sub> ω<sub>m1</sub> − F<sub>m1</sub> V<sub>x</sub> ; P<sub>int</sub> (pertes) = (η − 1) C<sub>m1</sub> ω<sub>m1</sub>.', 'TEC : C<sub>m1</sub>ω<sub>m1</sub> − F<sub>m1</sub>V<sub>x</sub> + (η−1)C<sub>m1</sub>ω<sub>m1</sub> = J<sub>1éq</sub> ω<sub>m1</sub> ω̇<sub>m1</sub>.', 'Avec V<sub>x</sub> = R<sub>p</sub>k<sub>r</sub>ω<sub>m1</sub>, on simplifie par ω<sub>m1</sub> : η C<sub>m1</sub> − F<sub>m1</sub>R<sub>p</sub>k<sub>r</sub> = J<sub>1éq</sub> ω̇<sub>m1</sub>.', f'{cadre("C<sub>m1</sub> = " + fr("J<sub>1éq</sub> ω̇<sub>m1</sub> + F<sub>m1</sub> R<sub>p</sub> k<sub>r</sub>", "η"))}']) + note('info', 'le sujet écrit « en fonction de F<sub>x</sub> » : comme le corrigé, on garde F<sub>m1</sub> = F<sub>x</sub> + M ẍ, l’effort réellement transmis au chariot. Le préciser sur la copie évite toute ambiguïté.'),
  'copie': 'On isole Σ (pièces en rotation). E<sub>c</sub>(Σ/0) = ½ J<sub>1éq</sub> ω<sub>m1</sub>².<br>TEC : d/dt E<sub>c</sub> = C<sub>m1</sub>ω<sub>m1</sub> − F<sub>m1</sub>V<sub>x</sub> + (η − 1)C<sub>m1</sub>ω<sub>m1</sub><br>⇒ J<sub>1éq</sub>ω<sub>m1</sub>ω̇<sub>m1</sub> = ηC<sub>m1</sub>ω<sub>m1</sub> − F<sub>m1</sub>R<sub>p</sub>k<sub>r</sub>ω<sub>m1</sub><br><span class="encadre">C<sub>m1</sub> = (J<sub>1éq</sub>·dω<sub>m1</sub>/dt + F<sub>m1</sub>·R<sub>p</sub>·k<sub>r</sub>) / η</span>'},
 {'id': 'A10', 'q': 'A.10', 'titre': 'ω_max puis couple moteur en dynamique', 'pts': 1,
  'enonce': 'L’arbre moteur doit atteindre ω<sub>max</sub> en 0,1 s (figure 8). Calculer ω<sub>max</sub> (question A.4), puis le couple moteur.',
  'donnees': ['J_1éq = 4·10⁻⁵ kg·m²', 'F_m1 = 1867 N', 'R_p = 0,035 m', 'k_r = 1/50', 'η = 0,9'],
  'champs': [('ω_max', 30.95, 'rad·s⁻¹', .03), ('C_m1 dynamique', 1.466, 'N·m', .03)],
  'reso': etapes(['ω<sub>max</sub> = V<sub>max</sub>/(R<sub>p</sub>k<sub>r</sub>) = (1,3/60)/(0,035/50) ≈ 31 rad·s⁻¹.', 'ω̇<sub>m1</sub> = 31/0,1 ≈ 310 rad·s⁻².', 'C<sub>m1</sub> = (4·10⁻⁵ × 310 + 1867 × 0,035/50) / 0,9 = (0,0124 + 1,307)/0,9 ≈ <b>1,47 N·m</b>.']),
  'copie': 'ω<sub>max</sub> = V<sub>max</sub>/(R<sub>p</sub>k<sub>r</sub>) ≈ <span class="encadre">31 rad·s⁻¹</span> ; dω<sub>m1</sub>/dt = 31/0,1 = 310 rad·s⁻²<br>C<sub>m1</sub> = (4·10⁻⁵ × 310 + 1867 × 0,035/50)/0,9 ≈ <span class="encadre">1,47 N·m</span>'},
 {'id': 'A11', 'q': 'A.11', 'titre': 'Choisir le motoréducteur MRT (DT1)', 'pts': 1.5,
  'enonce': 'À partir de DT1, choisir un motoréducteur MRT qui satisfait l’exigence Id 1.2.1.2 : « la vitesse d’avance doit atteindre 1,3 m·min⁻¹ en 0,1 s ». Détailler la démarche.',
  'schema': '''<div class="tabwrap"><table class="t"><tr><th>MRT (i = 50)</th><th>1400 tr/min : C<sub>r</sub></th><th>900 tr/min : C<sub>r</sub></th><th>500 tr/min : C<sub>r</sub></th></tr><tr><td>30A</td><td>17 N·m</td><td>19 N·m</td><td>22 N·m</td></tr><tr><td>40A</td><td>39 N·m</td><td>44 N·m</td><td>52 N·m</td></tr><tr><td>50A</td><td>69 N·m</td><td>77 N·m</td><td>90 N·m</td></tr><tr><td>60A</td><td>122 N·m</td><td>136 N·m</td><td>160 N·m</td></tr></table></div>''',
  'champs': [('couple nécessaire en sortie C_r', 73.3, 'N·m', .03)],
  'qcm': {'q': 'Quel modèle le jury retient-il ?', 'c': [('MRT 60A', True), ('MRT 50A à 1400 tr/min', False), ('MRT 40A', False), ('MRT 30A', False)]},
  'mini_titre': 'démarche de choix', 'mini': '<div id="mA11"></div>',
  'reso': etapes(['Couple en sortie de réducteur : C<sub>r</sub> ≈ C<sub>m1</sub>/k<sub>r</sub> = 1,47 × 50 ≈ 73,5 N·m.', 'Vitesse moteur maximale : N ≈ 31 × 60/(2π) ≈ 296 tr/min ; en sortie ≈ 5,9 tr/min (le variateur règle la vitesse).', 'Puissance en sortie : P = C<sub>r</sub> ω<sub>r</sub> ≈ 73,5 × 0,62 ≈ 46 W.', '50A à 1400 tr/min : 69 N·m &lt; 73,5 → refusé. 60A : 122 N·m → validé avec une marge confortable.', 'Conclusion : le <b>MRT 60A</b> satisfait l’exigence Id 1.2.1.2.']) + note('piege', 'le corrigé publié annonce « P ≈ 440 W » en multipliant 73,5 N·m par 300/50 tr/min : unités incohérentes. Écris la valeur juste (≈ 46 W) et signale l’écart si besoin.'),
  'copie': 'C<sub>r</sub> = C<sub>m1</sub>/k<sub>r</sub> = 1,47 × 50 ≈ 73,5 N·m ; N<sub>m</sub> ≈ 296 tr/min ; P ≈ C<sub>r</sub>·ω<sub>r</sub> ≈ 46 W.<br>DT1 : 30A, 40A et 50A (1400 tr/min) &lt; 73,5 N·m. Le 60A donne 122 N·m.<br><span class="encadre">Choix : MRT 60A</span> — l’exigence Id 1.2.1.2 est satisfaite.'},
]

# schéma affiché en tête de chaque question du TP : (animation, étape, légende)
FIGURES = [(A_ISOLE, 0, 'Isoler Σ = {1+2+3+4}'), (A_ISOLE3, 0, 'Isoler Σ’ = {3+4}'), (A_SCIE, 0, 'La scie (4) isolée'), (A_CHAINE, 2, 'Chaîne de transmission de l’axe 1'), (A_ISOLE, 4, 'Bilan des actions sur Σ'), (A_RENDEMENT, 2, 'Flux de puissance du moteur au chariot'), (A_CHAINE, 3, 'Chaîne de transmission de l’axe 1'), (A_LOI, 0, 'Loi de vitesse du chariot'), (A_TEC, 2, 'Énergie cinétique et puissances'), (A_LOI, 0, 'Loi de vitesse du chariot'), (A_CATALOGUE, 0, 'Extrait du catalogue DT1')]
for _m, _f in zip(MISSIONS, FIGURES): _m["fig"] = _f
TP = {
 'titre': 'TP — Partie A, question par question', 'sous': 'Les onze questions de la partie A avec les vraies données. Mini-cours au besoin, résolution détaillée et rédaction modèle toujours accessibles.',
 'intro': note('info', 'travaille au brouillon comme le jour J : rédige ta réponse, puis compare avec la <b>rédaction modèle</b>. Les valeurs numériques se vérifient avec une tolérance de 3 %.'),
 'missions': MISSIONS,
 'anims': {'mA1': A_ISOLE, 'mA2': A_ISOLE3, 'mA3': A_SCIE, 'mA4': A_CHAINE, 'mA6': A_RENDEMENT, 'mA8': A_LOI, 'mA9': A_TEC, 'mA11': A_CATALOGUE},
}

# ---------------- jeu : « Course au moteur » ----------------
JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-a';
 // chaque manche : un profilé différent ; le joueur règle V et le temps de montée, puis choisit le moteur. Le simulateur montre si le chariot suit.
 const CAS=[{nom:'Profilé fin',v:1.3,t:.1,fx:1000},{nom:'Profilé épais',v:.6,t:.1,fx:1400},{nom:'Démarrage brutal',v:1.3,t:.05,fx:1000},{nom:'Démarrage doux',v:1.3,t:.3,fx:800},{nom:'Profilé lent',v:.1,t:.1,fx:1200}];
 const MRT=[['30A',17],['40A',39],['50A',69],['60A',122]];
 const M=4000,Rp=.035,kr=1/50,eta=.9,J=4e-5;
 function besoin(k){ const a=(k.v/60)/k.t, F=k.fx+M*a, w=(k.v/60)/(Rp*kr), C=(J*w/k.t+F*Rp*kr)/eta; return {a,F,w,C,Cr:C/kr}; }
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie A</span><h2>Course au moteur</h2><p>Cinq profilés, cinq lois de vitesse. Pour chacun, calcule de tête le couple nécessaire en sortie de réducteur et choisis le plus petit MRT (à 1400 tr/min) qui suffit. Le chariot doit suivre le profilé sans décrocher.</p><p><b>Record : ${best} / 500</b></p><button class="btn p" id="go">Démarrer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 function manche(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i], b=besoin(k);
  el.innerHTML=`<div class="hud"><div class="k"><small>Manche</small>${i+1} / ${CAS.length}</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto"><small>Profilé</small>${k.nom}</div></div>
  <canvas id="cvj" style="width:100%;border-radius:16px;border:1px solid var(--ligne)"></canvas>
  <div class="cols" style="margin-top:12px"><div class="carte"><h4>Loi de vitesse</h4><p>0 → <b>${k.v} m/min</b> en <b>${k.t} s</b></p></div><div class="carte"><h4>Charge</h4><p>F<sub>x</sub> = <b>${k.fx} N</b>, M = 4000 kg</p></div><div class="carte"><h4>Chaîne</h4><p>R<sub>p</sub> = 35 mm, k<sub>r</sub> = 1/50, η = 0,9</p></div></div>
  <p style="font-weight:800;margin:10px 0 6px">Quel MRT choisis-tu ?</p><div class="qcm" style="grid-template-columns:repeat(4,1fr)">${MRT.map((m,j)=>`<button data-j="${j}">${m[0]}<br><small>${m[1]} N·m</small></button>`).join('')}</div><div class="retour"></div>`;
  const cv=el.querySelector('#cvj'), c=K.canvas(cv,900,220); let choix=-1, T=0, t0=null, raf=0;
  function dessine(){ const D=K.D; D.fond(c,'#f8fafc','#eef2f8'); c.fillStyle='#cbd5e1'; c.fillRect(0,170,900,10); D.bati(c,0,180,900);
   const vp=60, xp=(T*vp)%120; c.fillStyle='#0f766e'; c.fillRect(0,120,900,22); c.strokeStyle='rgba(255,255,255,.4)'; for(let x=-xp;x<900;x+=120){ c.beginPath(); c.moveTo(x,120); c.lineTo(x,142); c.stroke(); }
   let xc=260; if(choix>=0){ const ok=MRT[choix][1]>=b.Cr; const tt=Math.min(T,3); xc=260+(ok?tt*vp:tt*vp*(MRT[choix][1]/b.Cr)); if(!ok){ D.pastille(c,'le chariot décroche : couple insuffisant',450,40,'#dc2626',{s:15}); } else D.pastille(c,'le chariot suit le profilé',450,40,'#16a34a',{s:15}); }
   D.chariot(c,xc%900,138,150,28,'#2563eb','chariot');
   if(choix<0) D.t(c,'Choisis un moteur pour lancer la ligne',450,40,{s:15,c:'#475569'}); }
  function boucle(ts){ raf=requestAnimationFrame(boucle); if(t0===null) t0=ts; T=(ts-t0)/1000; dessine(); if(!document.body.contains(cv)) cancelAnimationFrame(raf); }
  raf=requestAnimationFrame(boucle);
  el.querySelectorAll('.qcm button').forEach(bt=>bt.onclick=()=>{ if(choix>=0) return; choix=+bt.dataset.j; t0=null; const bonIdx=MRT.findIndex(m=>m[1]>=b.Cr); const r=el.querySelector('.retour'); let g=0;
   el.querySelectorAll('.qcm button').forEach(z=>{ const j=+z.dataset.j; if(j===bonIdx) z.classList.add('bon'); else if(j===choix) z.classList.add('faux'); });
   if(choix===bonIdx){ g=100; r.className='retour ok'; } else if(choix>bonIdx){ g=40; r.className='retour ko'; } else { g=0; r.className='retour ko'; }
   r.innerHTML=`${choix===bonIdx?'Parfait':(choix>bonIdx?'Ça marche, mais surdimensionné':'Raté')} — ẍ = ${b.a.toFixed(3)} m/s², F<sub>m1</sub> = ${Math.round(b.F)} N, C<sub>m1</sub> = ${b.C.toFixed(2)} N·m, donc C<sub>r</sub> ≈ ${b.Cr.toFixed(1)} N·m. +${g}`;
   setTimeout(()=>{ cancelAnimationFrame(raf); manche(i+1,sc+g); },4200); });
 }
 function fin(sc){ const best=Math.max(sc,K.get(cle,0)); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Fin de la course</span><div class="big" style="margin:12px 0">${sc} / 500</div><p>100 points pour le bon moteur, 40 s’il est surdimensionné. Record : ${best}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 accueil();
})();
// second jeu : duel express sur les réflexes de la partie A
'''
DUEL_A = r'''K.jeu.duel('jeu2',{cle:'jeu-a2',titre:'Réflexes de dynamique',sous:'Duel express',temps:9,n:12,regle:'Douze questions éclair sur les réflexes de la partie A. Plus tu réponds vite, plus tu marques ; trois erreurs et c’est fini.',Q:[
 {q:'Glissière parfaite de direction x : que vaut R·x ?',c:['0','R','M·x','On ne peut pas savoir'],r:0,ex:'Une glissière parfaite ne transmet aucun effort dans sa direction.'},
 {q:'Pivot parfait d’axe (A, x) : que vaut le moment en A selon x ?',c:['0','La résultante','Le couple moteur','J θ̈'],r:0,ex:'Le pivot laisse libre la rotation autour de son axe.'},
 {q:'1,3 m/min en m/s ?',c:['0,0217','0,078','1,3','78'],r:0,ex:'On divise par 60.'},
 {q:'Le rendement est…',c:['P_sortie / P_entrée','P_entrée / P_sortie','C_sortie / C_entrée','toujours égal à 1'],r:0,ex:'η ≤ 1, sortie sur entrée.'},
 {q:'En régime permanent, ẍ vaut…',c:['0','g','F/M','V/t'],r:0,ex:'Vitesse constante, accélération nulle.'},
 {q:'Pour un solide en rotation, quel théorème projeter ?',c:['Moment dynamique sur l’axe','Résultante sur l’axe','Résultante sur z','Aucun'],r:0,ex:'TMD au centre, projeté sur l’axe de rotation.'},
 {q:'V_x = R_p k_r ω_m1 : quelle unité pour ω ?',c:['rad/s','tr/min','m/s','N·m'],r:0,ex:'Toujours des rad/s dans les formules.'},
 {q:'Effort pour accélérer 4000 kg à 0,22 m/s² ?',c:['≈ 870 N','≈ 87 N','≈ 8700 N','≈ 18 000 N'],r:0,ex:'F = M a = 4000 × 0,217 ≈ 867 N.'},
 {q:'Pour faire apparaître le vérin de l’axe 3 dans le bilan, on isole…',c:['{3+4}','{1+2+3+4}','{2}','{0}'],r:0,ex:'La frontière doit couper le vérin.'},
 {q:'Dans le TEC, la puissance des pertes s’écrit…',c:['(η−1) C ω','(1−η) C ω','η C ω','C ω / η'],r:0,ex:'Elle est négative : (η−1) C ω.'},
 {q:'En sortie d’un réducteur 1/50, le couple est environ…',c:['50 fois plus grand','50 fois plus petit','identique','divisé par η'],r:0,ex:'La vitesse est divisée, le couple multiplié (aux pertes près).'},
 {q:'C_m1 = 1,47 N·m et k_r = 1/50 : couple de sortie ?',c:['≈ 73,5 N·m','≈ 0,03 N·m','≈ 1,47 N·m','≈ 7,3 N·m'],r:0,ex:'1,47 × 50 ≈ 73,5 N·m.'},
 {q:'Le terme J_1éq·ω̇ vaut ici environ…',c:['0,012 N·m','12 N·m','1,2 N·m','120 N·m'],r:0,ex:'4·10⁻⁵ × 310 ≈ 0,012 N·m : négligeable devant la charge.'},
 {q:'Énergie cinétique d’un ensemble en rotation ramené à l’arbre moteur :',c:['½ J_éq ω²','J_éq ω','½ M V','J_éq ω̇'],r:0,ex:'E_c = ½ J_éq ω².'}]});'''
JEU = {'titre': 'Course au moteur', 'sous': 'Calcule le couple de tête et choisis le bon MRT : le chariot doit suivre le profilé.', 'chips': ['Simulateur', '5 profilés', 'Duel express en bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : réflexes de dynamique</h2><div class="scene" id="jeu2"></div>',
       'js': JEU_JS + DUEL_A}

# ---------------- évaluation ----------------
EVAL = {'titre': 'Évaluation — Partie A', 'sous': '12 questions chiffrées ou à choix, note sur 20, correction détaillée.', 'texte': 'Calculatrice autorisée. Réponds comme le jour du concours : les valeurs sont vérifiées à 3 % près.', 'duree': 1500,
 'chips': ['25 minutes', 'Note sur 20', 'Correction détaillée'],
 'Q': '''[
 {tag:'A.1',q:'Pour obtenir (E1), on applique à Σ = {1+2+3+4}…',c:['le TRD projeté sur x','le TMD en G4 projeté sur x','le TRD projeté sur z','le TEC'],r:0,ex:'Translation selon x : résultante dynamique projetée sur x.'},
 {tag:'A.1',q:'Pourquoi la liaison 0→1 disparaît-elle de (E1) ?',c:['Glissière parfaite : R·x = 0','Elle est intérieure à Σ','Son moment est nul','Le bâti est fixe'],r:0},
 {tag:'A.2',q:'Quel isolement donne F_m3 ?',c:['{3+4}','{4}','{1+2+3+4}','{2+3}'],r:0},
 {tag:'A.3',q:'(E4) s’obtient par…',c:['le TMD en G4 projeté sur x','le TRD projeté sur x','le TMD en O projeté sur z','le TRD projeté sur z'],r:0},
 {tag:'A.4',type:'num',q:'ω_m1 (rad/s) pour V_x = 1,3 m/min, R_p = 0,035 m, k_r = 1/50 ?',r:30.95,rs:'31',u:'rad/s',ex:'ω = (1,3/60)/(0,035/50).'},
 {tag:'A.6',q:'Expression de C_m1 en régime permanent :',c:['F_m1 R_p k_r / η','η F_m1 R_p k_r','F_m1 R_p / (k_r η)','F_m1 / (R_p k_r η)'],r:0},
 {tag:'A.7',type:'num',q:'C_m1 en régime permanent (N·m) ?',r:0.778,rs:'0,78',u:'N·m',ex:'1000 × 0,035/50/0,9.'},
 {tag:'A.8',type:'num',q:'F_m1 en régime dynamique (N) ?',r:1867,rs:'1867',u:'N',ex:'1000 + 4000 × (1,3/60)/0,1.'},
 {tag:'A.9',q:'Dans le TEC, l’énergie cinétique de Σ s’écrit…',c:['½ J_1éq ω_m1²','J_1éq ω_m1','½ M V_x²','J_1éq dω/dt'],r:0},
 {tag:'A.10',type:'num',q:'C_m1 en régime dynamique (N·m) ?',r:1.466,rs:'1,47',u:'N·m',ex:'(4·10⁻⁵ × 310 + 1867 × 0,035/50)/0,9.'},
 {tag:'A.11',type:'num',q:'Couple nécessaire en sortie de réducteur (N·m) ?',r:73.3,rs:'73,5',u:'N·m',ex:'1,47 × 50.'},
 {tag:'A.11',q:'Modèle retenu par le jury :',c:['MRT 60A','MRT 50A (1400 tr/min)','MRT 40A','MRT 30A'],r:0,ex:'122 N·m > 73,5 N·m, avec marge.'}]'''}

VIDEO = [
 {'titre': 'C’est pas sorcier — Le plastique, ça nous emballe', 'desc': 'Polymères, résines, mise en forme : le bon point de départ pour comprendre la matrice d’un profilé pultrudé.', 'url': 'https://www.youtube.com/results?search_query=c%27est+pas+sorcier+le+plastique+%C3%A7a+nous+emballe', 'tag': 'C’est pas sorcier'},
 {'titre': 'La pultrusion en usine', 'desc': 'Une ligne réelle : bobines, bain de résine, filière chauffée, tirage et scie à la volée — exactement le support du sujet.', 'url': 'https://www.youtube.com/results?search_query=pultrusion+process+ligne+de+production', 'tag': 'Procédé industriel'},
]

S = {
 'court': 'Partie A', 'titre': 'Partie A — Dynamique et choix du moto-réducteur', 'couleurs': ('#2563eb', '#1e40af', '#dbeafe'),
 'sous': 'Isoler, faire le bilan, choisir le bon théorème, remonter la chaîne de transmission et choisir un moteur sur catalogue : les onze questions de l’axe n°1.',
 'chips': ['<b>11</b> questions', '<b>14,9 %</b> de réussite en 2026', '9 animations'],
 'hero_anim': HERO, 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL, 'video': VIDEO,
 'video_chapo': 'Pas d’épisode de C’est pas sorcier sur les motoréducteurs : voici le plus proche pour la matière, puis le procédé réel. Les liens ouvrent une recherche YouTube.',
}
