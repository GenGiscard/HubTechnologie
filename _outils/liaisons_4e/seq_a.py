# Partie 1 — Les mouvements possibles : repère, 6 mouvements, degrés de liberté
from gen import fr, vec, cadre, note, fbloc, etapes, svg

A_6MV = r'''{W:960,H:540,phases:[
 {t:"Un objet libre dans l’espace, comme une balle lancée, peut bouger dans tous les sens.",d:4},
 {t:"On place un repère : trois axes x, y, z perpendiculaires entre eux.",d:4},
 {t:"Translation suivant x : Tx. L’objet glisse le long de l’axe x.",d:3.5},
 {t:"Translation suivant y : Ty.",d:3},
 {t:"Translation suivant z : Tz.",d:3},
 {t:"Rotation autour de x : Rx. L’objet tourne sur lui-même autour de l’axe x.",d:3.5},
 {t:"Rotation autour de y : Ry.",d:3},
 {t:"Rotation autour de z : Rz.",d:3},
 {t:"Au total : 3 translations + 3 rotations = 6 mouvements possibles.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const P=LIA.iso(330,320,90); const s=Math.sin(T*2.2), e=K.ease(Math.min(1,p*2));
  const t=[0,0,0], r=[0,0,0];
  if(ph===0){ t[0]=.5*Math.sin(T*1.1); t[1]=.4*Math.cos(T*.9); t[2]=.4*Math.sin(T*1.3); r[0]=T*.7; r[1]=T*.5; r[2]=T*.3; }
  if(ph===2) t[0]=.7*s; if(ph===3) t[1]=.7*s; if(ph===4) t[2]=.6*s; if(ph===5) r[0]=T*1.5; if(ph===6) r[1]=T*1.5; if(ph===7) r[2]=T*1.5;
  if(ph>=1){ c.globalAlpha=ph===1?e:1; LIA.repere(c,P,1.9); c.globalAlpha=1; }
  LIA.cube(c,P,0,0,0,.9,{t,r,col:'#f59e0b'});
  const n=['x','y','z'], ax=[[1,0,0],[0,1,0],[0,0,1]];
  const TA=[[[.2,0,.95],[1.2,0,0]],[[0,.2,.95],[0,1.2,0]],[[.8,-.8,-.35],[0,0,1.2]]];
  if(ph>=2&&ph<=4){ const i=ph-2; LIA.trans(c,P,TA[i][0],TA[i][1],LIA.COL[n[i]],'T'+n[i],{double:true,lx:22,ly:-12}); }
  if(ph>=5&&ph<=7){ const i=ph-5; LIA.rotA(c,P,[0,0,0].map((v,j)=>ax[i][j]*(i<2?1.45:1.2)),n[i],.42,LIA.COL[n[i]],'R'+n[i]); }
  const vu=ph===8?[1,1,1,1,1,1]:[0,1,2,3,4,5].map(i=>ph-2>=i&&ph>=2?1:null); LIA.tableau(c,620,170,vu,{w:50});
  D.t(c,'mouvements possibles',770,150,{s:15,c:'#475569',w:800});
  if(ph===8){ D.carte(c,620,280,300,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'6 degrés de liberté',770,326,{s:22,c:'#166534',w:900}); }
 }}'''

A_POSE = r'''{W:960,H:540,phases:[
 {t:"On pose le cube sur une table : il y a maintenant un CONTACT entre deux pièces.",d:4},
 {t:"Il ne peut plus s’enfoncer dans la table : Tz est impossible (0).",d:4},
 {t:"Il ne peut pas basculer sans décoller : Rx et Ry sont impossibles (0).",d:4.5},
 {t:"Il peut encore glisser (Tx, Ty) et pivoter sur la table (Rz) : 3 mouvements possibles.",d:5},
 {t:"Une LIAISON, c’est un contact entre deux pièces qui supprime des mouvements.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const P=LIA.iso(300,300,90);
  // table
  const tb=[[-1.6,-1.6,-.45],[1.6,-1.6,-.45],[1.6,1.6,-.45],[-1.6,1.6,-.45]].map(q=>P(...q)); c.fillStyle=LIA.lin(c,0,tb[0][1],0,tb[2][1],[[0,'#e2e8f0'],[1,'#94a3b8']]); c.beginPath(); tb.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.closePath(); c.fill(); c.strokeStyle='#64748b'; c.lineWidth=2; c.stroke();
  LIA.repere(c,LIA.iso(110,470,40),1.3);
  const t=[0,0,0], r=[0,0,0]; const s=Math.sin(T*2);
  if(ph===1) t[2]=-.05*Math.max(0,s); if(ph===2) r[0]=.06*s; if(ph===3){ t[0]=.5*Math.sin(T*1.2); t[1]=.4*Math.cos(T*1.0); r[2]=T*.8; }
  LIA.cube(c,P,0,0,0,.9,{t,r,col:'#f59e0b'});
  if(ph===1){ LIA.trans(c,P,[.85,-.85,1.0],[0,0,-1.25],'#dc2626','',{}); const q=P(.85,-.85,-.25); c.strokeStyle='#dc2626'; c.lineWidth=4; c.beginPath(); c.moveTo(q[0]-12,q[1]-12); c.lineTo(q[0]+12,q[1]+12); c.moveTo(q[0]+12,q[1]-12); c.lineTo(q[0]-12,q[1]+12); c.stroke(); D.pastille(c,'Tz : impossible',q[0]+30,q[1]-90,'#dc2626',{s:13}); }
  if(ph===2){ c.save(); c.globalAlpha=.28; LIA.cube(c,P,0,0,.12,.9,{r:[.45,0,0],col:'#dc2626'}); c.restore(); LIA.rotA(c,P,[1.4,0,0],'x',.4,'#dc2626',''); const a=P(0,0,1.0); D.pastille(c,'basculer : Rx, Ry impossibles',a[0]+40,a[1]-50,'#dc2626',{s:13}); }
  if(ph>=3){ LIA.trans(c,P,[.4,-1.1,-.45],[1.2,0,0],LIA.COL.x,'Tx',{double:true}); LIA.trans(c,P,[-1.1,.4,-.45],[0,1.2,0],LIA.COL.y,'Ty',{double:true,lx:-26}); LIA.rotA(c,P,[0,0,.95],'z',.5,LIA.COL.z,'Rz'); }
  const m=[ph>=3?1:null,ph>=3?1:null,ph>=1?0:null,ph>=2?0:null,ph>=2?0:null,ph>=3?1:null]; LIA.tableau(c,620,150,m,{w:50}); D.t(c,'cube posé sur la table',770,130,{s:15,c:'#475569',w:800});
  if(ph>=3){ D.carte(c,620,260,300,70,'#0f4c81',{f:'#eff6ff'}); D.t(c,'3 degrés de liberté',770,295,{s:20,c:'#0f4c81',w:900}); }
  if(ph===4){ D.carte(c,600,360,340,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'liaison = contact',770,395,{s:19,c:'#166534',w:900}); D.t(c,'qui supprime des mouvements',770,430,{s:16,c:'#166534',w:800}); }
 }}'''

A_TIROIR = r'''{W:960,H:540,phases:[
 {t:"Le tiroir glisse dans le meuble. Quels mouvements peut-il faire PAR RAPPORT au meuble ?",d:4.5},
 {t:"Il avance et recule suivant x : Tx = 1.",d:4},
 {t:"Les côtés et le fond du meuble bloquent tout le reste : 0 partout ailleurs.",d:4.5},
 {t:"Un seul mouvement possible : on dit que le tiroir a 1 degré de liberté.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const P=LIA.iso(300,250,70);
  // meuble : caisson ouvert
  const box=(x0,y0,z0,x1,y1,z1,col,al=1)=>{ c.save(); c.globalAlpha=al; LIA.cube(c,P,(x0+x1)/2,(y0+y1)/2,(z0+z1)/2,1,{col}); c.restore(); };
  const fill=(pts,col)=>{ const q=pts.map(v=>P(...v)); c.fillStyle=col; c.beginPath(); q.forEach((a,i)=>i?c.lineTo(a[0],a[1]):c.moveTo(a[0],a[1])); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.5)'; c.lineWidth=1.5; c.stroke(); };
  fill([[-2,-1.5,-1.2],[-2,1.5,-1.2],[-2,1.5,1.2],[-2,-1.5,1.2]],'#a16207'); fill([[-2,-1.5,-1.2],[2,-1.5,-1.2],[2,-1.5,1.2],[-2,-1.5,1.2]],'#b45309'); fill([[-2,-1.5,-1.2],[2,-1.5,-1.2],[2,1.5,-1.2],[-2,1.5,-1.2]],'#92400e');
  const x=ph>=1?.9+.9*Math.sin(T*1.6):.4;
  fill([[-1.8+x,-1.3,-1.1],[1.9+x,-1.3,-1.1],[1.9+x,1.3,-1.1],[-1.8+x,1.3,-1.1]],'#fde68a'); fill([[-1.8+x,1.3,-1.1],[1.9+x,1.3,-1.1],[1.9+x,1.3,.6],[-1.8+x,1.3,.6]],'#fcd34d'); fill([[1.9+x,-1.3,-1.1],[1.9+x,1.3,-1.1],[1.9+x,1.3,.6],[1.9+x,-1.3,.6]],'#fbbf24');
  const k=P(1.9+x,0,0); c.fillStyle='#334155'; c.beginPath(); c.arc(k[0],k[1],7,0,7); c.fill();
  fill([[-2,1.5,-1.2],[2,1.5,-1.2],[2,1.5,1.2],[-2,1.5,1.2]],'rgba(180,83,9,.35)');
  LIA.repere(c,LIA.iso(110,470,40),1.3);
  if(ph>=1){ const a=P(2.05+x,0,-.25), b=P(3.05+x,0,-.25); D.fl(c,a[0],a[1],b[0],b[1],LIA.COL.x,4,14); D.pastille(c,'Tx',b[0]+20,b[1],LIA.COL.x,{s:13}); }
  const m=[ph>=1?1:null,ph>=2?0:null,ph>=2?0:null,ph>=2?0:null,ph>=2?0:null,ph>=2?0:null]; LIA.tableau(c,620,150,m,{w:50}); D.t(c,'tiroir / meuble',770,130,{s:15,c:'#475569',w:800});
  if(ph===3){ D.carte(c,620,270,300,80,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'1 degré de liberté',770,310,{s:21,c:'#166534',w:900}); }
 }}'''

A_EX = r'''{W:960,H:540,phases:[
 {t:"Deux pièces collées : aucun mouvement. 0 degré de liberté.",d:4},
 {t:"Une porte autour de ses gonds : une rotation. 1 degré de liberté.",d:4},
 {t:"Un joystick : trois rotations. 3 degrés de liberté.",d:4},
 {t:"Une bille posée sur la table : elle roule et glisse partout. 5 degrés de liberté.",d:4.5},
 {t:"Plus il y a de contacts, moins il reste de mouvements.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const cx=300, cy=290, s=Math.sin(T*1.8);
  if(ph===0){ LIA.piece(c,[[140,250],[300,250],[300,330],[140,330]],'#2563eb'); LIA.piece(c,[[300,220],[460,220],[460,330],[300,330]],'#ea580c'); c.strokeStyle='#0f172a'; c.lineWidth=5; c.setLineDash([4,4]); c.beginPath(); c.moveTo(300,222); c.lineTo(300,330); c.stroke(); c.setLineDash([]); D.pastille(c,'colle',300,200,'#334155',{s:13}); }
  if(ph===1){ c.fillStyle='#cbd5e1'; c.fillRect(150,140,22,300); const a=.6+.5*s, w=240; c.save(); c.translate(172,150); c.transform(Math.cos(a),Math.sin(a)*.45,0,1,0,0); c.fillStyle=LIA.lin(c,0,0,w,0,[[0,'#fde68a'],[1,'#d97706']]); c.fillRect(0,0,w,280); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(0,0,w,280); c.fillStyle='#334155'; c.beginPath(); c.arc(w-26,150,8,0,7); c.fill(); c.restore(); [170,410].forEach(y=>LIA.axe(c,166,y,8)); c.strokeStyle='#2563eb'; c.lineWidth=4; c.beginPath(); c.ellipse(161,112,60,18,0,Math.PI*.15,Math.PI*1.75); c.stroke(); { const e0=[161+60*Math.cos(Math.PI*1.6),112+18*Math.sin(Math.PI*1.6)], e1=[161+60*Math.cos(Math.PI*1.78),112+18*Math.sin(Math.PI*1.78)]; D.fl(c,e0[0],e0[1],e1[0],e1[1],'#2563eb',4,14); } c.setLineDash([6,5]); c.lineWidth=2; c.beginPath(); c.moveTo(161,80); c.lineTo(161,450); c.stroke(); c.setLineDash([]); D.pastille(c,'Rz',250,92,'#2563eb',{s:13}); }
  if(ph===2){ c.fillStyle=LIA.lin(c,0,330,0,400,[[0,'#475569'],[1,'#1e293b']]); D.boite(c,180,330,240,70,16); c.fill(); const ax=.35*Math.sin(T*1.6), ay=.35*Math.cos(T*1.3); c.save(); c.translate(300,320); c.rotate(ax); c.fillStyle='#94a3b8'; c.fillRect(-7,-150*Math.cos(ay),14,150*Math.cos(ay)); c.fillStyle='#dc2626'; c.beginPath(); c.arc(0,-150*Math.cos(ay),24,0,7); c.fill(); c.restore(); c.fillStyle='#334155'; c.beginPath(); c.arc(300,322,22,PI,0); c.fill(); }
  if(ph===3){ c.fillStyle=LIA.lin(c,0,360,0,390,[[0,'#d6d3d1'],[1,'#a8a29e']]); c.fillRect(100,360,420,30); const x=310+140*Math.sin(T*.9); const g=c.createRadialGradient(x-12,320-12,4,x,330,40); g.addColorStop(0,'#e0f2fe'); g.addColorStop(1,'#0284c7'); c.fillStyle=g; c.beginPath(); c.arc(x,330,30,0,7); c.fill(); c.strokeStyle='#fff'; c.lineWidth=3; c.beginPath(); c.arc(x,330,18,T*3,T*3+2); c.stroke(); }
  const ddl=[0,1,3,5,null][ph]; const noms=['pièces collées','porte / mur','joystick / socle','bille / table','résumé'][ph];
  if(ph<4){ D.carte(c,600,170,320,200,'#0f4c81',{f:'#fff',actif:true}); D.t(c,noms,760,206,{s:17,c:'#475569',w:800}); D.t(c,String(ddl),760,280,{s:72,c:'#0f4c81',w:900}); D.t(c,'degré'+(ddl>1?'s':'')+' de liberté',760,340,{s:16,c:'#0f4c81',w:800}); }
  else { [['collées',0],['porte',1],['joystick',3],['bille',5]].forEach(([n,v],i)=>{ const x=130+i*190; D.carte(c,x,180,160,150,'#0f4c81',{f:'#fff'}); D.t(c,n,x+80,210,{s:15,c:'#475569',w:800}); D.t(c,String(v),x+80,270,{s:50,c:'#0f4c81',w:900}); }); D.fl(c,140,400,830,400,'#16a34a',4,16); D.t(c,'de plus en plus de mouvements',485,428,{s:15,c:'#166534',w:800}); }
  const PI=Math.PI;
 }}'''.replace("c.arc(300,322,22,PI,0)", "c.arc(300,322,22,Math.PI,0)")

A_REL = r'''{W:960,H:540,phases:[
 {t:"Un mouvement se décrit toujours PAR RAPPORT à une autre pièce.",d:4},
 {t:"La manivelle tourne par rapport au cadre du vélo : une rotation.",d:4.5},
 {t:"La pédale tourne par rapport à la manivelle : une autre rotation.",d:4.5},
 {t:"On écrit « pédale / manivelle » : la pédale par rapport à la manivelle.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const O=[330,280], a=T*1.4, R=130;
  LIA.piece(c,[[150,120],[200,110],[350,270],[330,300]],'#64748b'); LIA.piece(c,[[330,300],[350,270],[560,180],[570,215]],'#64748b'); D.pastille(c,'cadre',150,96,'#334155',{s:13});
  c.fillStyle=LIA.lin(c,O[0]-70,O[1]-70,O[0]+70,O[1]+70,[[0,'#f1f5f9'],[1,'#64748b']]); c.beginPath(); c.arc(O[0],O[1],60,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.stroke();
  for(let i=0;i<32;i++){ const b=a+i*Math.PI/16; c.fillStyle='#475569'; c.beginPath(); c.arc(O[0]+64*Math.cos(b),O[1]+64*Math.sin(b),3,0,7); c.fill(); }
  const Pm=[O[0]+R*Math.cos(a),O[1]+R*Math.sin(a)];
  c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=8; c.strokeStyle=ph===1?'#2563eb':'#0f172a'; c.lineWidth=18; c.lineCap='round'; c.beginPath(); c.moveTo(O[0],O[1]); c.lineTo(Pm[0],Pm[1]); c.stroke(); c.restore();
  const pb=ph===2?Math.sin(T*2)*.5:0; c.save(); c.translate(Pm[0],Pm[1]); c.rotate(pb); c.fillStyle=ph===2?'#ea580c':'#1e293b'; D.boite(c,-46,-14,92,28,8); c.fill(); c.restore();
  LIA.axe(c,O[0],O[1],9); LIA.axe(c,Pm[0],Pm[1],7);
  if(ph===1) D.moment(c,O[0],O[1],95,-1.2,.8,'#2563eb',4,'');
  if(ph>=1){ D.carte(c,620,140,300,70,'#2563eb',{f:'#fff',actif:ph===1}); D.t(c,'manivelle / cadre : rotation',770,175,{s:16,c:'#1d4ed8',w:800}); }
  if(ph>=2){ D.carte(c,620,230,300,70,'#ea580c',{f:'#fff',actif:ph===2}); D.t(c,'pédale / manivelle : rotation',770,265,{s:16,c:'#c2410c',w:800}); }
  if(ph===3){ D.carte(c,600,330,340,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'« A / B »',770,370,{s:24,c:'#166534',w:900}); D.t(c,'mouvement de A par rapport à B',770,410,{s:15,c:'#166534',w:800}); }
 }}'''

# ---------- figures des missions ----------
A_FIG = r'''{W:960,H:480,phases:[{t:"1"},{t:"2"},{t:"3"},{t:"4"},{t:"5"},{t:"6"},{t:"7"},{t:"8"},{t:"9"},{t:"10"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const s=Math.sin(T*2);
  if(ph===0||ph===1){ const P=LIA.iso(400,260,95); LIA.repere(c,P,1.9); const t=[0,ph===0?.6*s:0,0], r=[0,0,ph===1?T*1.4:0]; LIA.cube(c,P,0,0,0,.9,{t,r}); if(ph===0) LIA.trans(c,P,[0,.2,.95],[0,1.2,0],LIA.COL.y,'?',{double:true,lx:22,ly:-12}); else LIA.rotA(c,P,[0,0,1.2],'z',.5,LIA.COL.z,'?'); }
  if(ph===2){ c.fillStyle=LIA.lin(c,0,330,0,370,[[0,'#334155'],[1,'#0f172a']]); D.boite(c,180,320,560,60,14); c.fill(); D.t(c,'tapis de souris',460,350,{s:14,c:'#cbd5e1',w:800}); const x=440+60*Math.sin(T*1.1), y=0; c.save(); c.translate(x,290); c.rotate(.25*Math.sin(T*.8)); c.fillStyle=LIA.lin(c,-60,-40,60,40,[[0,'#f8fafc'],[1,'#94a3b8']]); c.beginPath(); c.ellipse(0,0,64,34,0,0,7); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke(); c.beginPath(); c.moveTo(-10,-30); c.lineTo(-10,0); c.stroke(); c.restore(); LIA.repere(c,LIA.iso(110,440,36),1.3); }
  if(ph===3){ c.fillStyle='#cbd5e1'; c.fillRect(250,90,22,320); const a=.5+.45*s; c.save(); c.translate(272,100); c.transform(Math.cos(a),Math.sin(a)*.45,0,1,0,0); c.fillStyle=LIA.lin(c,0,0,260,0,[[0,'#fde68a'],[1,'#d97706']]); c.fillRect(0,0,260,300); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(0,0,260,300); c.restore(); [120,380].forEach(y=>LIA.axe(c,266,y,8)); D.t(c,'axe des gonds : z',150,250,{s:15,c:LIA.COL.z,w:800}); D.fl(c,200,420,200,70,LIA.COL.z,3,13); }
  if(ph===4){ c.fillStyle='#b45309'; c.fillRect(220,140,420,240); c.fillStyle='#fde68a'; const x=40+50*Math.sin(T*1.5); c.fillRect(250+x,180,380,160); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(250+x,180,380,160); c.fillStyle='#334155'; c.beginPath(); c.arc(630+x,260,8,0,7); c.fill(); D.t(c,'tiroir de bureau, vu de dessus',430,420,{s:14,c:'#475569',w:800}); D.fl(c,700,120,800,120,LIA.COL.x,3,13); D.tm(c,'x',820,120,{s:18,c:LIA.COL.x}); }
  if(ph===5){ c.fillStyle=LIA.lin(c,0,330,0,400,[[0,'#475569'],[1,'#1e293b']]); D.boite(c,330,330,300,70,16); c.fill(); const ax=.35*Math.sin(T*1.6), ay=.3*Math.cos(T*1.3); c.save(); c.translate(480,320); c.rotate(ax); c.fillStyle='#94a3b8'; c.fillRect(-7,-160*Math.cos(ay),14,160*Math.cos(ay)); c.fillStyle='#dc2626'; c.beginPath(); c.arc(0,-160*Math.cos(ay),26,0,7); c.fill(); c.restore(); c.fillStyle='#334155'; c.beginPath(); c.arc(480,322,24,Math.PI,0); c.fill(); D.t(c,'manette de jeu : la boule du manche tourne dans le socle',480,440,{s:14,c:'#475569',w:800}); }
  if(ph===6){ c.fillStyle=LIA.lin(c,0,350,0,380,[[0,'#d6d3d1'],[1,'#a8a29e']]); c.fillRect(160,350,640,30); const x=480+200*Math.sin(T*.8); const g=c.createRadialGradient(x-12,310-12,4,x,320,40); g.addColorStop(0,'#e0f2fe'); g.addColorStop(1,'#0284c7'); c.fillStyle=g; c.beginPath(); c.arc(x,320,30,0,7); c.fill(); D.t(c,'bille posée sur une table',480,420,{s:14,c:'#475569',w:800}); }
  if(ph===7){ const a=T*2; c.fillStyle=LIA.lin(c,0,200,0,300,[[0,'#cbd5e1'],[1,'#64748b']]); c.fillRect(150,215,560,50); for(let x=150;x<710;x+=18){ const xx=x+((a*8)%18); c.strokeStyle='#475569'; c.lineWidth=2; c.beginPath(); c.moveTo(xx,215); c.lineTo(xx+10,265); c.stroke(); } const ex=430+60*Math.sin(T*.6); c.fillStyle=LIA.lin(c,0,180,0,300,[[0,'#fde68a'],[1,'#b45309']]); c.beginPath(); for(let i=0;i<6;i++){ const b=i*Math.PI/3; c.lineTo(ex+60*Math.cos(b)*.5,240+60*Math.sin(b)); } c.closePath(); c.fill(); c.strokeStyle='#78350f'; c.stroke(); D.t(c,'écrou',ex,330,{s:14,c:'#92400e',w:800}); D.t(c,'vis',180,190,{s:14,c:'#334155',w:800}); }
  if(ph===8){ LIA.piece(c,[[220,250],[740,250],[740,320],[220,320]],'#2563eb'); LIA.piece(c,[[320,190],[640,190],[640,250],[320,250]],'#ea580c'); for(const x of [400,560]){ c.fillStyle=LIA.lin(c,x-8,0,x+8,0,[[0,'#f8fafc'],[1,'#64748b']]); c.fillRect(x-7,180,14,130); c.fillRect(x-20,168,40,14); c.strokeStyle='#334155'; c.lineWidth=1.4; c.strokeRect(x-7,180,14,130); c.strokeRect(x-20,168,40,14); } D.t(c,'deux plaques serrées l’une sur l’autre par deux vis',480,370,{s:14,c:'#475569',w:800}); }
  if(ph===9){ c.fillStyle=LIA.lin(c,0,250,0,320,[[0,'#e2e8f0'],[1,'#94a3b8']]); c.fillRect(150,250,500,60); c.fillStyle=LIA.lin(c,0,140,0,250,[[0,'#cbd5e1'],[1,'#64748b']]); c.fillRect(440,150,50,100); const a=Math.max(0,Math.sin(T*1.2))*Math.PI/2; c.strokeStyle='rgba(15,23,42,.25)'; c.setLineDash([5,5]); c.lineWidth=2; c.beginPath(); c.ellipse(465,150,150,60,0,0,Math.PI/2); c.stroke(); c.setLineDash([]); c.strokeStyle='#dc2626'; c.lineWidth=22; c.lineCap='round'; c.beginPath(); c.moveTo(465,150); c.lineTo(465+150*Math.cos(a),150+60*Math.sin(a)); c.stroke(); LIA.axe(c,465,150,9); D.fl(c,465,140,465,60,'#2563eb',3,12); D.tm(c,'z',480,62,{s:16,c:'#2563eb'}); D.t(c,'robinet quart de tour : la poignée tourne autour d’un axe vertical',450,380,{s:14,c:'#475569',w:800}); }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#0b3558'); g.addColorStop(1,'#0f4c81'); c.fillStyle=g; c.fillRect(0,0,640,400);
 const P=LIA.iso(300,230,75); LIA.repere(c,P,1.9); const k=Math.floor(T/2)%6, s=Math.sin(T*3.1); const t=[0,0,0], r=[0,0,0]; if(k<3) t[k]=.6*s; else r[k-3]=T*1.6; LIA.cube(c,P,0,0,0,.9,{t,r,col:'#fbbf24'});
 D.pastille(c,LIA.MV[k],520,60,'#0f4c81',{s:18}); }'''

def T(m): return '<b>' + m + '</b>'
COURS = {
 'sections': [
  {'id': 'six', 'court': 'Les 6 mouvements', 'titre': 'Les six mouvements d’un objet',
   'chapo': 'Pour décrire un mouvement, on utilise un repère à trois axes : x, y et z.',
   'html': '<div id="anA1"></div>' + etapes([f'{T("Translation")} : l’objet glisse le long d’un axe. Notée Tx, Ty, Tz.', f'{T("Rotation")} : l’objet tourne autour d’un axe. Notée Rx, Ry, Rz.', 'Un objet libre peut faire les 6 : 3 translations et 3 rotations.']) + note('astuce', 'T comme translation, R comme rotation, puis le nom de l’axe : Tx se lit « translation suivant x ».')},
  {'id': 'contact', 'court': 'Le contact', 'titre': 'Une liaison supprime des mouvements',
   'chapo': 'Dès que deux pièces se touchent, certains mouvements deviennent impossibles.',
   'html': '<div id="anA2"></div>' + fbloc('Liaison = contact entre deux pièces qui supprime des mouvements', 'Définition') + note('info', 'on note 1 un mouvement possible et 0 un mouvement impossible.')},
  {'id': 'tableau', 'court': 'Tableau des mouvements', 'titre': 'Le tableau des mouvements possibles',
   'chapo': 'Six cases, une par mouvement. On y écrit 1 ou 0.',
   'html': '<div id="anA3"></div>' + etapes(['On choisit les deux pièces : le tiroir et le meuble.', 'On teste chaque mouvement, un par un.', 'On écrit 1 si c’est possible, 0 sinon.', 'Le nombre de 1 donne le nombre de degrés de liberté.'])},
  {'id': 'ddl', 'court': 'Degrés de liberté', 'titre': 'Compter les degrés de liberté',
   'chapo': 'Un degré de liberté, c’est un mouvement possible. On en compte de 0 à 6.',
   'html': '<div id="anA4"></div><table class="t"><tr><th>Objet</th><th>Mouvements possibles</th><th>Degrés de liberté</th></tr><tr><td>Pièces collées</td><td>aucun</td><td>0</td></tr><tr><td>Porte et mur</td><td>une rotation</td><td>1</td></tr><tr><td>Tiroir et meuble</td><td>une translation</td><td>1</td></tr><tr><td>Souris et bureau</td><td>Tx, Ty, Rz</td><td>3</td></tr><tr><td>Joystick et socle</td><td>Rx, Ry, Rz</td><td>3</td></tr><tr><td>Bille et table</td><td>Tx, Ty, Rx, Ry, Rz</td><td>5</td></tr></table>'},
  {'id': 'relatif', 'court': 'Mouvement relatif', 'titre': 'Un mouvement se décrit par rapport à une pièce',
   'chapo': 'On étudie toujours deux pièces à la fois : l’une par rapport à l’autre.',
   'html': '<div id="anA5"></div>' + etapes(['On note « pièce A / pièce B » : A par rapport à B.', 'La pédale tourne par rapport à la manivelle.', 'La manivelle tourne par rapport au cadre.']) + note('piege', 'un même objet peut être immobile par rapport à une pièce et mobile par rapport à une autre.')},
 ],
 'objectifs': '<ul><li>Nommer les six mouvements possibles d’un objet.</li><li>Remplir un tableau des mouvements possibles.</li><li>Compter les degrés de liberté entre deux pièces.</li></ul>',
 'competences': '<ul><li>Décrire le fonctionnement d’un objet technique.</li><li>Utiliser un vocabulaire précis.</li><li>Associer un mouvement à un objet réel.</li></ul>',
 'questions': '<p>Partie 1 sur 6. Durée conseillée : une à deux séances.</p>',
 'trace': '''<ul><li>Un objet peut faire 6 mouvements : 3 translations (Tx, Ty, Tz) et 3 rotations (Rx, Ry, Rz).</li>
<li>Une liaison est un contact entre deux pièces qui supprime des mouvements.</li>
<li>Dans le tableau des mouvements : 1 = possible, 0 = impossible.</li>
<li>Le nombre de mouvements possibles s’appelle le nombre de degrés de liberté (de 0 à 6).</li>
<li>On décrit le mouvement d’une pièce par rapport à une autre : A / B.</li></ul>''',
 'anims': {'anA1': A_6MV, 'anA2': A_POSE, 'anA3': A_TIROIR, 'anA4': A_EX, 'anA5': A_REL},
}

def F(n, leg): return (A_FIG, n, leg)
MV6 = ['Tx', 'Ty', 'Tz', 'Rx', 'Ry', 'Rz']
def multi(q, bons): return {'q': q, 'multi': True, 'fixe': True, 'cols': 6, 'c': [(m, m in bons) for m in MV6]}

A_FIG2 = r'''{W:960,H:480,phases:[{t:"1"},{t:"2"},{t:"3"},{t:"4"},{t:"5"},{t:"6"},{t:"7"},{t:"8"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const s=Math.sin(T*2);
  if(ph<=2){ const P=LIA.iso(430,280,95); LIA.repere(c,P,1.9); const t=ph===0?[0,0,.45*s]:ph===2?[.5*s,0,0]:[0,0,0], r=ph===1?[T*1.4,0,0]:ph===2?[T*3,0,0]:[0,0,0]; LIA.cube(c,P,0,0,0,.9,{t,r}); }
  if(ph===3||ph===4||ph===7){ const m=ph===3?[1,1,0,0,0,1]:ph===4?[0,0,0,1,1,1]:[1,1,0,1,1,1]; D.t(c,'Tableau des mouvements d’un objet',480,110,{s:18,c:'#334155',w:800}); LIA.tableau(c,320,170,m,{w:54}); D.t(c,'vert : possible   ·   rouge : impossible',480,310,{s:14,c:'#64748b',w:700}); }
  if(ph===5){ c.fillStyle='#e2e8f0'; c.fillRect(380,40,200,410); c.fillStyle='#94a3b8'; c.fillRect(380,40,14,410); c.fillRect(566,40,14,410); const y=150+110*Math.sin(T*.7);
   c.fillStyle=LIA.lin(c,400,0,560,0,[[0,'#fde68a'],[1,'#d97706']]); c.fillRect(400,y,160,150); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(400,y,160,150); c.fillStyle='#fef3c7'; c.fillRect(420,y+20,52,110); c.fillRect(488,y+20,52,110); c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(480,40); c.lineTo(480,y); c.stroke();
   D.t(c,'cabine d’ascenseur dans sa cage',730,240,{s:15,c:'#475569',w:800}); LIA.repere(c,LIA.iso(130,420,40),1.4); }
  if(ph===6){ c.fillStyle='#475569'; c.fillRect(140,80,680,14); c.fillStyle='#cbd5e1'; c.fillRect(140,400,680,8); c.fillStyle='#e2e8f0'; c.fillRect(200,100,260,300); c.strokeStyle='#94a3b8'; c.lineWidth=2; c.strokeRect(200,100,260,300); const x=200+150*(1+Math.sin(T*.8))/2;
   c.fillStyle=LIA.lin(c,x,0,x+260,0,[[0,'#bae6fd'],[1,'#38bdf8']]); c.fillRect(x,100,260,300); c.strokeStyle='#0369a1'; c.lineWidth=3; c.strokeRect(x,100,260,300); [x+40,x+220].forEach(xx=>{ c.fillStyle='#334155'; c.beginPath(); c.arc(xx,92,10,0,7); c.fill(); }); c.fillStyle='#0f172a'; c.fillRect(x+20,230,8,50);
   D.t(c,'porte coulissante sur son rail',480,445,{s:15,c:'#475569',w:800}); }
 }}'''
def F2(n, leg): return (A_FIG2, n, leg)
MISSIONS = [
 {'id': 'A1', 'fig': F(0, 'Le cube suit la flèche'), 'q': 'Mouvement', 'titre': 'Quel est ce mouvement ?',
  'enonce': 'Le cube bouge dans le sens de la flèche. Nomme le mouvement.',
  'qcm': {'q': 'Mouvement :', 'fixe': True, 'cols': 6, 'c': [(m, m == 'Ty') for m in MV6]},
  'reso': etapes(['La flèche est droite : c’est une translation.', 'Elle suit l’axe vert, l’axe y : Ty.'])},
 {'id': 'A2', 'fig': F(1, 'Le cube tourne'), 'q': 'Mouvement', 'titre': 'Et celui-ci ?',
  'enonce': 'Le cube tourne sur lui-même. Nomme le mouvement.',
  'qcm': {'q': 'Mouvement :', 'fixe': True, 'cols': 6, 'c': [(m, m == 'Rz') for m in MV6]},
  'reso': etapes(['La flèche est courbe : c’est une rotation.', 'Elle tourne autour de l’axe bleu, l’axe z : Rz.'])},
 {'id': 'A3', 'fig': F(2, 'Souris sur le tapis'), 'q': 'Degrés de liberté', 'titre': 'La souris sur le tapis',
  'enonce': 'Quels mouvements la souris peut-elle faire par rapport au tapis, sans décoller ?',
  'qcm': multi('Mouvements possibles (plusieurs réponses) :', ['Tx', 'Ty', 'Rz']),
  'champs': [('degrés de liberté', 3, '', .001)],
  'mini_titre': 'le cube posé', 'mini': '<div id="mA3"></div>',
  'reso': etapes(['Elle glisse dans les deux directions du tapis : Tx et Ty.', 'Elle peut pivoter à plat : Rz.', 'Elle ne peut ni s’enfoncer ni basculer sans décoller : 3 degrés de liberté.'])},
 {'id': 'A4', 'fig': F(3, 'Porte et mur'), 'q': 'Degrés de liberté', 'titre': 'La porte',
  'enonce': 'Les gonds sont alignés sur l’axe z. Que peut faire la porte par rapport au mur ?',
  'qcm': multi('Mouvements possibles :', ['Rz']), 'champs': [('degrés de liberté', 1, '', .001)],
  'reso': etapes(['La porte tourne autour de l’axe des gonds, l’axe z : Rz.', 'Elle ne peut ni glisser ni se soulever : 1 degré de liberté.'])},
 {'id': 'A5', 'fig': F(4, 'Tiroir vu de dessus'), 'q': 'Degrés de liberté', 'titre': 'Le tiroir',
  'enonce': 'Complète le tableau des mouvements du tiroir par rapport au bureau.',
  'qcm': multi('Mouvements possibles :', ['Tx']), 'champs': [('degrés de liberté', 1, '', .001)],
  'mini_titre': 'le tableau des mouvements', 'mini': '<div id="mA5"></div>',
  'reso': etapes(['Le tiroir avance et recule : Tx.', 'Les glissières bloquent tout le reste : 1 degré de liberté.'])},
 {'id': 'A6', 'fig': F(5, 'Manette de jeu'), 'q': 'Degrés de liberté', 'titre': 'Le joystick',
  'enonce': 'La boule du manche tourne dans le socle, sans pouvoir en sortir.',
  'qcm': multi('Mouvements possibles :', ['Rx', 'Ry', 'Rz']), 'champs': [('degrés de liberté', 3, '', .001)],
  'reso': etapes(['La boule ne peut pas se déplacer : aucune translation.', 'Elle tourne dans tous les sens : Rx, Ry, Rz.', '3 degrés de liberté.'])},
 {'id': 'A7', 'fig': F(6, 'Bille sur une table'), 'q': 'Degrés de liberté', 'titre': 'La bille sur la table',
  'enonce': 'La bille reste posée sur la table. Combien de mouvements peut-elle faire ?',
  'qcm': multi('Mouvements possibles :', ['Tx', 'Ty', 'Rx', 'Ry', 'Rz']), 'champs': [('degrés de liberté', 5, '', .001)],
  'reso': etapes(['Seul Tz est bloqué : elle ne peut pas traverser la table.', 'Elle glisse (Tx, Ty) et roule ou tourne dans tous les sens (Rx, Ry, Rz).', '5 degrés de liberté.'])},
 {'id': 'A8', 'fig': F(7, 'Écrou sur une vis'), 'q': 'Mouvements liés', 'titre': 'L’écrou sur la vis',
  'enonce': 'Quand on tourne l’écrou, il avance le long de la vis. Que peut-on dire de ses mouvements ?',
  'qcm': {'q': 'Réponse juste :', 'c': [('Rotation et translation suivant l’axe de la vis, mais liées : 1 seul degré de liberté', True), ('Rotation et translation indépendantes : 2 degrés de liberté', False), ('Seulement une translation', False), ('Aucun mouvement', False)]},
  'reso': etapes(['L’écrou tourne (Rx) et avance (Tx) en même temps.', 'On ne peut pas faire l’un sans l’autre : un seul mouvement indépendant, donc 1 degré de liberté.'])},
 {'id': 'A9', 'fig': F(8, 'Plaques vissées'), 'q': 'Degrés de liberté', 'titre': 'Les plaques vissées',
  'enonce': 'Les deux vis sont serrées. Combien de degrés de liberté entre les deux plaques ?',
  'champs': [('degrés de liberté', 0, '', .001)],
  'qcm': {'q': 'On dit que les plaques sont :', 'c': [('encastrées (aucun mouvement)', True), ('en pivot', False), ('en glissière', False)]},
  'reso': etapes(['Les vis serrées empêchent tout mouvement : 0 partout.', 'Les deux plaques se comportent comme une seule pièce.'])},
 {'id': 'A10', 'fig': F(9, 'Robinet quart de tour'), 'q': 'Relatif', 'titre': 'Par rapport à quoi ?',
  'enonce': 'La poignée du robinet tourne autour d’un axe vertical. Choisis la bonne écriture.',
  'qcm': {'q': 'On écrit :', 'c': [('poignée / corps du robinet : rotation', True), ('corps du robinet / poignée : translation', False), ('poignée / poignée : rotation', False)]},
  'champs': [('degrés de liberté poignée / corps', 1, '', .001)],
  'reso': etapes(['On décrit la pièce qui bouge par rapport à la pièce fixe : poignée / corps.', 'Une seule rotation : 1 degré de liberté.'])},
 {'id': 'A11', 'fig': F2(0, 'Le cube monte et descend'), 'q': 'Mouvement', 'titre': 'Vers le haut',
  'enonce': 'Le cube monte et descend. Nomme le mouvement.',
  'qcm': {'q': 'Mouvement :', 'fixe': True, 'cols': 6, 'c': [(m, m == 'Tz') for m in MV6]},
  'reso': etapes(['Il se déplace en ligne droite : translation.', 'Il suit l’axe bleu, l’axe z : Tz.'])},
 {'id': 'A12', 'fig': F2(1, 'Le cube tourne'), 'q': 'Mouvement', 'titre': 'Une autre rotation',
  'enonce': 'Observe autour de quel axe le cube tourne.',
  'qcm': {'q': 'Mouvement :', 'fixe': True, 'cols': 6, 'c': [(m, m == 'Rx') for m in MV6]},
  'reso': etapes(['Le cube tourne sur lui-même : rotation.', 'L’axe qui ne bouge pas est l’axe rouge, x : Rx.'])},
 {'id': 'A13', 'fig': F2(2, 'Le cube avance en tournant'), 'q': 'Mouvement', 'titre': 'Deux mouvements à la fois',
  'enonce': 'Le cube avance et tourne en même temps. Coche tous les mouvements vus.',
  'qcm': multi('Mouvements vus (plusieurs réponses) :', ['Tx', 'Rx']),
  'reso': etapes(['Il avance suivant l’axe rouge : Tx.', 'Il tourne autour du même axe : Rx.', 'Comme une vis : les deux mouvements sont sur le même axe.'])},
 {'id': 'A14', 'fig': F2(3, 'Tableau à lire'), 'q': 'Tableau', 'titre': 'Lire un tableau',
  'enonce': 'Lis le tableau des mouvements. Compte les mouvements possibles, puis trouve l’objet.',
  'champs': [('degrés de liberté', 3, '', .001)],
  'qcm': {'q': 'Cela peut être :', 'c': [('une souris sur son tapis', True), ('une porte sur ses gonds', False), ('un tiroir', False), ('deux plaques soudées', False)]},
  'reso': etapes(['Cases vertes : Tx, Ty et Rz, donc 3 degrés de liberté.', 'Glisser dans deux directions et pivoter à plat : la souris.'])},
 {'id': 'A15', 'fig': F2(4, 'Tableau à lire'), 'q': 'Tableau', 'titre': 'Que des rotations',
  'enonce': 'Ce tableau n’a que des rotations possibles. Quel objet ?',
  'champs': [('degrés de liberté', 3, '', .001)],
  'qcm': {'q': 'Cela peut être :', 'c': [('le manche d’un joystick', True), ('une bille sur la table', False), ('un ascenseur', False), ('une vis serrée', False)]},
  'reso': etapes(['Rx, Ry et Rz : 3 rotations, aucune translation.', 'La boule du joystick tourne sans se déplacer.'])},
 {'id': 'A16', 'fig': F2(5, 'Ascenseur'), 'q': 'Degrés de liberté', 'titre': 'L’ascenseur',
  'enonce': 'Les rails guident la cabine dans la cage. Que peut faire la cabine par rapport à la cage ?',
  'qcm': multi('Mouvements possibles :', ['Tz']), 'champs': [('degrés de liberté', 1, '', .001)],
  'reso': etapes(['La cabine monte et descend : Tz.', 'Les rails empêchent tout le reste : 1 degré de liberté.'])},
 {'id': 'A17', 'fig': F2(6, 'Porte coulissante'), 'q': 'Degrés de liberté', 'titre': 'La porte coulissante',
  'enonce': 'La porte roule sur son rail du haut. Quel type de mouvement fait-elle ?',
  'qcm': {'q': 'La porte fait :', 'c': [('une seule translation', True), ('une seule rotation', False), ('une translation et une rotation', False), ('aucun mouvement', False)]},
  'champs': [('degrés de liberté', 1, '', .001)],
  'reso': etapes(['Elle glisse en ligne droite le long du rail : une translation.', 'Elle ne tourne pas : 1 degré de liberté. Comparer avec la porte à gonds : 1 rotation.'])},
 {'id': 'A18', 'fig': F2(7, 'Tableau à lire'), 'q': 'Tableau', 'titre': 'Presque tout est possible',
  'enonce': 'Un seul mouvement est impossible. Compte, puis trouve l’objet.',
  'champs': [('degrés de liberté', 5, '', .001)],
  'qcm': {'q': 'Cela peut être :', 'c': [('une bille posée sur une table', True), ('une souris sur son tapis', False), ('une porte coulissante', False), ('un objet libre dans l’espace', False)]},
  'reso': etapes(['5 cases vertes : 5 degrés de liberté.', 'Seul Tz est bloqué : la bille ne traverse pas la table.', 'Un objet libre aurait 6 degrés de liberté.'])},
]

TP = {'titre': 'TP — Mouvements et degrés de liberté', 'sous': 'Dix-huit situations : nomme les mouvements, lis et remplis les tableaux, compte les degrés de liberté.',
      'intro': note('info', 'pour chaque objet, imagine que tu tiens la pièce fixe dans une main et que tu essaies de bouger l’autre dans les six directions.'),
      'missions': MISSIONS, 'anims': {'mA3': A_POSE, 'mA5': A_TIROIR}}

JEU_JS = r'''
ARC.ninja('jeu',{cle:'arc-a',titre:'Liaison Ninja',sous:'Jeu de la partie 1',couleur:'#0f4c81',
 regle:'Des cartes volent. Tranche seulement les objets qui ont le nombre de degrés de liberté demandé. La consigne change souvent. 3 erreurs et c’est fini.',
 cibles:[0,1,3,5], formatCible:n=>'Tranche : '+n+' degré'+(n>1?'s':'')+' de liberté', formatValeur:n=>n+' ddl',
 items:[['porte / mur',1],['tiroir / meuble',1],['roue / axe',1],['aiguille / horloge',1],['ascenseur / cage',1],['bouchon vissé',1],['poignée de porte',1],['porte coulissante',1],
  ['étiquette collée',0],['pièces soudées',0],['vis serrée',0],['rivet posé',0],['clou planté',0],
  ['souris / bureau',3],['fer / planche',3],['joystick / socle',3],['palet / glace',3],['livre / table',3],
  ['bille / table',5],['ballon / sol',5],['balle / plan',5]]});
ARC.runner('jeu2',{cle:'arc-a2',titre:'Mouvement Runner',sous:'Bonus',
 regle:'Cours sur la piste et passe sous le panneau qui porte la bonne réponse. Ramasse les pièces. 3 erreurs et c’est fini.',
 Q:[{q:'Tx veut dire :',c:['translation suivant x','rotation autour de x','translation suivant z'],r:0},
  {q:'Rz veut dire :',c:['rotation autour de z','translation suivant z','rotation autour de x'],r:0},
  {q:'Ty veut dire :',c:['translation suivant y','rotation autour de y','translation suivant x'],r:0},
  {q:'Rx veut dire :',c:['rotation autour de x','translation suivant x','rotation autour de y'],r:0},
  {q:'Un tiroir qui s’ouvre fait :',c:['une translation','une rotation','aucun mouvement'],r:0},
  {q:'Une roue de vélo fait :',c:['une rotation','une translation','aucun mouvement'],r:0},
  {q:'Un objet libre a combien de mouvements ?',c:['6','3','4'],r:0},
  {q:'Combien de translations possibles ?',c:['3','6','2'],r:0},
  {q:'Combien de rotations possibles ?',c:['3','6','1'],r:0},
  {q:'Dans le tableau, 1 veut dire :',c:['mouvement possible','mouvement impossible','une rotation'],r:0},
  {q:'Dans le tableau, 0 veut dire :',c:['mouvement impossible','mouvement possible','une translation'],r:0},
  {q:'Degré de liberté = ',c:['mouvement possible','pièce fixe','vis serrée'],r:0},
  {q:'Une porte par rapport au mur :',c:['1 ddl','0 ddl','3 ddl'],r:0},
  {q:'Une étiquette collée :',c:['0 ddl','1 ddl','6 ddl'],r:0},
  {q:'Une bille sur une table :',c:['5 ddl','3 ddl','6 ddl'],r:0},
  {q:'Une souris sur le bureau :',c:['3 ddl','2 ddl','5 ddl'],r:0},
  {q:'Une liaison sert à :',c:['supprimer des mouvements','ajouter des mouvements','peindre les pièces'],r:0},
  {q:'L’ascenseur dans sa cage :',c:['translation','rotation','rotation et translation'],r:0}]});
'''
JEU = {'titre': 'Liaison Ninja', 'sous': 'Tranche au vol les objets qui ont le bon nombre de degrés de liberté, puis cours dans le Mouvement Runner.', 'chips': ['Liaison Ninja', 'Runner bonus', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : Mouvement Runner</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Les mouvements possibles', 'sous': '12 questions, note sur 20.', 'texte': 'Mouvements, tableau des mouvements, degrés de liberté.', 'duree': 900, 'chips': ['15 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Combien de mouvements un objet libre peut-il faire ?',c:['6','3','4','12'],r:0},
 {q:'Tz signifie :',c:['translation suivant z','rotation autour de z','translation suivant x','rotation autour de x'],r:0},
 {q:'Ry signifie :',c:['rotation autour de y','translation suivant y','rotation autour de z','réglage vertical'],r:0},
 {q:'Une liaison, c’est :',c:['un contact entre deux pièces qui supprime des mouvements','une pièce qui bouge seule','un moteur','une vis'],r:0},
 {q:'Dans le tableau des mouvements, 0 veut dire :',c:['mouvement impossible','mouvement possible','mouvement rapide','mouvement inconnu'],r:0},
 {type:'num',q:'Degrés de liberté d’une porte par rapport au mur ?',r:1,rs:'1',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une souris par rapport au bureau (sans décoller) ?',r:3,rs:'3',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une bille posée sur une table ?',r:5,rs:'5',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté de deux pièces soudées ?',r:0,rs:'0',u:'',tol:.001},
 {q:'L’écrou qui avance en tournant sur la vis a :',c:['1 degré de liberté (mouvements liés)','2 degrés de liberté','0 degré de liberté','6 degrés de liberté'],r:0},
 {q:'« Pédale / manivelle » veut dire :',c:['la pédale par rapport à la manivelle','la manivelle par rapport à la pédale','la pédale divisée par la manivelle','la pédale et la manivelle collées'],r:0},
 {q:'Plus il y a de contacts entre deux pièces…',c:['moins il reste de mouvements','plus il y a de mouvements','rien ne change','plus l’objet est lourd'],r:0}]'''}

S = {'court': 'Partie 1 · Mouvements', 'titre': 'Partie 1 — Les mouvements possibles', 'couleurs': ('#0f4c81', '#0b3558', '#dbeafe'),
 'sous': 'Translations, rotations, tableau des mouvements et degrés de liberté : le vocabulaire de base pour décrire comment deux pièces bougent l’une par rapport à l’autre.',
 'chips': ['5 parties de cours', '5 animations', '18 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
