# Scènes redessinées des « animations mystère » des évaluations.
# clé -> (largeur, hauteur, pas de temps, corps de scene(c,t) en JS)
S = {}

S['aero'] = (620, 240, .008, r'''
 const A=MZ, cy=(t%3)/3; A.fond(c,W,H,'#bfe3ff','#eef8ff'); A.nuage(c,(120+t*30)%760-60,46,.9); A.nuage(c,(420+t*22)%760-60,70,.7);
 c.fillStyle='#86efac'; c.fillRect(0,198,W,42); c.fillStyle='#57534e'; c.fillRect(0,188,W,16); c.fillStyle='#fff'; for(let x=-(cy*900)%60;x<W;x+=60) c.fillRect(x,195,30,3);
 const x=90+cy*330, dec=cy>.72, y=dec?172-(cy-.72)*300:172;
 c.save(); c.translate(x,y); if(dec) c.rotate(-.15);
 c.fillStyle='#0369a1'; c.beginPath(); c.moveTo(-40,-3); c.lineTo(-52,-24); c.lineTo(-43,-24); c.lineTo(-30,-4); c.fill();
 const g=c.createLinearGradient(0,-9,0,9); g.addColorStop(0,'#fff'); g.addColorStop(1,'#cbd5e1'); c.fillStyle=g; c.beginPath(); c.moveTo(-48,-3); c.lineTo(30,-8); c.quadraticCurveTo(48,-6,50,0); c.quadraticCurveTo(48,6,30,7); c.lineTo(-44,4); c.closePath(); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1; c.stroke();
 c.fillStyle='#38bdf8'; for(let k=0;k<7;k++){ c.beginPath(); c.arc(-26+k*7,-2.5,1.5,0,7); c.fill(); } c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(36,-6); c.quadraticCurveTo(44,-5,46,-2); c.lineTo(36,-2); c.fill();
 c.fillStyle='#64748b'; c.beginPath(); c.moveTo(4,2); c.lineTo(-14,12); c.lineTo(-6,12); c.lineTo(16,3); c.fill(); if(!dec){ c.fillStyle='#334155'; c.beginPath(); c.arc(-4,12,3,0,7); c.arc(24,10,3,0,7); c.fill(); } c.restore();
 const port=20+cy*48; A.fleche(c,x,y-14,x,y-14-port,'#16a34a',6); A.texte(c,'portance',x+12,y-22-port*.6,'#16a34a',13,'left');
 A.fleche(c,x,y+12,x,y+12+44,'#dc2626',6); A.texte(c,'poids',x+12,y+46,'#dc2626',13,'left');
 A.pastille(c,'vitesse : '+Math.floor(cy*280)+' km/h',W/2,24,'#0369a1',13);
 if(dec) A.pastille(c,'décollage !',Math.min(x+90,560),y-40,'#16a34a',13);
''')

S['algo'] = (620, 240, .012, r'''
 const A=MZ; A.fond(c,W,H,'#f5f3ff','#fbfaff');
 const q=Math.min(1,(t%3)/2.4)*4, tours=Math.min(3,Math.floor(q)), frac=q-tours;
 A.carte(c,24,40,200,150,'#4f46e5',false,14,'#1e1b4b');
 const L=['répéter 4 fois :','avancer 100','tourner 90°']; L.forEach((l,i)=>{ const act=(i===0)||(i===1&&frac<.75&&q<4)||(i===2&&frac>=.75&&q<4); if(act&&i>0){ c.fillStyle='rgba(129,140,248,.28)'; c.fillRect(30,72+i*36,188,28); }
  A.texte(c,l,i?62:44,92+i*36,i?'#e0e7ff':'#fbbf24',15,'left',800); }); c.strokeStyle='#818cf8'; c.lineWidth=2; c.beginPath(); c.moveTo(48,104); c.lineTo(48,176); c.stroke();
 A.pastille(c,'tour n° '+Math.min(4,tours+1)+' / 4',124,214,'#4f46e5',13);
 A.carte(c,250,18,350,206,'#c7d2fe'); c.strokeStyle='#eef2ff'; c.lineWidth=1; for(let x=262;x<596;x+=22){ c.beginPath(); c.moveTo(x,22); c.lineTo(x,220); c.stroke(); } for(let y=30;y<220;y+=22){ c.beginPath(); c.moveTo(254,y); c.lineTo(596,y); c.stroke(); }
 const cx=425,cy=121,s=120, pts=[[cx-s/2,cy+s/2],[cx+s/2,cy+s/2],[cx+s/2,cy-s/2],[cx-s/2,cy-s/2],[cx-s/2,cy+s/2]];
 c.strokeStyle='#4f46e5'; c.lineWidth=5; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(pts[0][0],pts[0][1]); for(let k=0;k<tours;k++) c.lineTo(pts[k+1][0],pts[k+1][1]);
 let lx=pts[Math.min(4,tours)][0], ly=pts[Math.min(4,tours)][1], dir=Math.min(3,tours);
 if(q<4){ const f=Math.min(1,frac/.75); lx=pts[tours][0]+(pts[tours+1][0]-pts[tours][0])*f; ly=pts[tours][1]+(pts[tours+1][1]-pts[tours][1])*f; c.lineTo(lx,ly); } c.stroke();
 let a=-dir*Math.PI/2; if(q<4&&frac>=.75) a-=(frac-.75)/.25*Math.PI/2;
 c.save(); c.translate(lx,ly); c.rotate(a); c.fillStyle='#16a34a'; c.strokeStyle='#fff'; c.lineWidth=2.5; c.beginPath(); c.moveTo(14,0); c.lineTo(-9,-10); c.lineTo(-5,0); c.lineTo(-9,10); c.closePath(); c.fill(); c.stroke(); c.restore();
''')

S['ascenseur'] = (620, 240, .004, r'''
 const A=MZ, cy=t%1, q=cy<.5?cy*2:(1-cy)*2, monte=cy<.5; A.fond(c,W,H,'#ecfeff','#f8fafc');
 c.fillStyle='#e2e8f0'; c.fillRect(140,30,180,206); c.strokeStyle='#94a3b8'; c.lineWidth=3; c.strokeRect(140,30,180,206);
 const yCab=150-q*95, yCp=55+q*95, px=230, py=34, pr=36;
 c.strokeStyle='#334155'; c.lineWidth=2.5; c.beginPath(); c.moveTo(194,yCab); c.lineTo(194,py); c.moveTo(266,yCp); c.lineTo(266,py); c.stroke();
 c.save(); c.translate(px,py); c.rotate((monte?-1:1)*t*30); c.fillStyle='#cbd5e1'; c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.arc(0,0,pr,0,7); c.fill(); c.stroke(); for(let k=0;k<4;k++){ c.rotate(Math.PI/4); c.beginPath(); c.moveTo(-pr+4,0); c.lineTo(pr-4,0); c.stroke(); } c.fillStyle='#334155'; c.beginPath(); c.arc(0,0,6,0,7); c.fill(); c.restore();
 A.carte(c,286,6,64,26,'#7c3aed',false,7); A.texte(c,'MOTEUR',318,24,'#7c3aed',11.5);
 const g=c.createLinearGradient(166,0,222,0); g.addColorStop(0,'#bae6fd'); g.addColorStop(1,'#e0f2fe'); c.fillStyle=g; c.strokeStyle='#0f766e'; c.lineWidth=3; A.boite(c,166,yCab,56,62,6); c.fill(); c.stroke(); A.icone(c,'personne',194,yCab+34,26,'#0f766e',2.2);
 c.fillStyle='#475569'; A.boite(c,252,yCp,28,48,4); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; for(let k=1;k<4;k++){ c.beginPath(); c.moveTo(254,yCp+k*12); c.lineTo(278,yCp+k*12); c.stroke(); }
 A.fl(c,150,yCab+31+(monte?14:-14),150,yCab+31+(monte?-14:14),'#0f766e',3,10); A.fl(c,300,yCp+24+(monte?-14:14),300,yCp+24+(monte?14:-14),'#475569',3,10);
 A.pastille(c,'cabine',194,226,'#0f766e',12); A.pastille(c,'contrepoids',290,226,'#475569',12);
 A.carte(c,390,82,200,86,'#16a34a'); A.texte(c,'effort du moteur',490,108,'#334155',13); A.jauge(c,410,120,160,14,.16,'#16a34a'); A.texte(c,'FAIBLE',490,156,'#16a34a',14,'center',900);
''')

S['auto'] = (620, 240, .006, r'''
 const A=MZ, cy=t%1; A.fond(c,W,H,'#e0f2fe','#f8fafc'); c.fillStyle='#86efac'; c.fillRect(0,158,W,82);
 c.fillStyle='#475569'; c.fillRect(0,118,W,40); c.fillStyle='#fff'; for(let x=10;x<W;x+=50) c.fillRect(x,136,26,3);
 c.fillStyle='#fff'; c.beginPath(); c.arc(548,128,13,0,7); c.fill(); c.strokeStyle='#dc2626'; c.lineWidth=3; c.stroke(); c.beginPath(); c.arc(548,128,13,-.6,1.2); c.stroke();
 const u=cy<.5?0:(cy-.5)/.5, x=cy<.5?70+cy*400:270+200*(1-(1-u)*(1-u));
 c.save(); c.translate(x,132); A.ombre(c,0,8,34,4); const g=c.createLinearGradient(0,-24,0,2); g.addColorStop(0,'#60a5fa'); g.addColorStop(1,'#1d4ed8'); c.fillStyle=g; c.beginPath(); c.moveTo(-34,2); c.lineTo(-34,-10); c.lineTo(-20,-12); c.lineTo(-10,-24); c.lineTo(14,-24); c.lineTo(24,-12); c.lineTo(34,-9); c.lineTo(34,2); c.closePath(); c.fill();
 c.fillStyle='#e0f2fe'; c.beginPath(); c.moveTo(-8,-21); c.lineTo(1,-21); c.lineTo(1,-13); c.lineTo(-15,-13); c.closePath(); c.moveTo(4,-21); c.lineTo(12,-21); c.lineTo(19,-13); c.lineTo(4,-13); c.closePath(); c.fill();
 if(cy>=.5&&cy<.98){ c.fillStyle='#ef4444'; c.fillRect(-36,-8,4,5); } c.fillStyle='#1e293b'; [-20,20].forEach(wx=>{ c.beginPath(); c.arc(wx,3,7,0,7); c.fill(); c.fillStyle='#94a3b8'; c.beginPath(); c.arc(wx,3,3,0,7); c.fill(); c.fillStyle='#1e293b'; }); c.restore();
 if(cy<.12){ A.pastille(c,'!',x,82,'#dc2626',16); }
 c.lineCap='round'; c.lineWidth=10; c.strokeStyle='#dc2626'; c.beginPath(); c.moveTo(70,182); c.lineTo(Math.max(71,Math.min(x,270)),182); c.stroke();
 if(cy>.5){ c.strokeStyle='#ea580c'; c.beginPath(); c.moveTo(272,182); c.lineTo(x,182); c.stroke(); }
 c.lineCap='butt'; A.texte(c,'le conducteur réagit',170,212,'#dc2626',12.5); if(cy>.5) A.texte(c,'les freins travaillent',380,212,'#ea580c',12.5);
 if(cy>.97) A.pastille(c,'arrêt juste avant le ballon',W/2,40,'#16a34a',13);
''')

S['besoin'] = (620, 240, .012, r'''
 const A=MZ, q=Math.min(1,(t%3)/1.8), m=q*180, dep=m>150; A.fond(c,W,H,'#f0fdfa','#f8fafc');
 A.texte(c,'critère : MASSE — niveau exigé : 150 g maximum',W/2,30,'#334155',14);
 A.ombre(c,120,206,70,5); c.fillStyle='#cbd5e1'; A.boite(c,60,176,120,26,8); c.fill(); c.fillStyle='#1e293b'; A.boite(c,82,182,76,14,4); c.fill(); A.texte(c,Math.round(m)+' g',120,194,dep?'#f87171':'#4ade80',12,'center',900);
 c.fillStyle='#94a3b8'; c.fillRect(70,170,100,6); const g=c.createLinearGradient(104,0,136,0); g.addColorStop(0,'#cbd5e1'); g.addColorStop(.5,'#f1f5f9'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; A.boite(c,104,92,32,78,10); c.fill(); c.fillStyle='#334155'; A.boite(c,108,80,24,14,4); c.fill();
 A.texte(c,'prototype',120,228,'#64748b',12);
 const x0=230,w=340,y0=96; A.jauge(c,x0,y0,w,30,m/200,dep?'#dc2626':'#16a34a'); const xn=x0+w*150/200;
 c.strokeStyle='#16a34a'; c.lineWidth=4; c.beginPath(); c.moveTo(xn,y0-14); c.lineTo(xn,y0+44); c.stroke(); A.pastille(c,'150 g (niveau)',xn,y0+60,'#16a34a',12);
 A.texte(c,'mesure : '+Math.round(m)+' g',x0,y0-16,dep?'#dc2626':'#1e3a5f',15,'left',900);
 if(dep){ c.save(); c.translate(470,196); c.rotate(-.08); c.strokeStyle='#dc2626'; c.lineWidth=3.5; A.boite(c,-76,-18,152,36,8); c.stroke(); A.texte(c,'DÉPASSE !',0,7,'#dc2626',18,'center',900); c.restore(); }
''')

S['chaine_energie'] = (620, 240, .012, r'''
 const A=MZ, q=Math.min(1,(t%3)/2); A.fond(c,W,H,'#fff7ed','#fffbf5');
 c.fillStyle='#1d4ed8'; c.beginPath(); c.moveTo(40,96); c.lineTo(230,96); c.lineTo(230,144); c.lineTo(40,144); c.closePath(); c.fill(); A.pastille(c,'100 J entrent',130,74,'#1d4ed8',13);
 for(let k=0;k<5;k++){ const f=((t*.5+k/5)%1); c.fillStyle='rgba(255,255,255,.55)'; c.beginPath(); c.arc(40+f*190,120,4,0,7); c.fill(); }
 A.carte(c,230,70,140,100,'#ea580c'); c.fillStyle='#fdba74'; A.boite(c,262,96,62,46,8); c.fill(); c.strokeStyle='#c2410c'; c.lineWidth=2; for(let k=0;k<5;k++){ c.beginPath(); c.moveTo(270+k*11,98); c.lineTo(270+k*11,140); c.stroke(); } c.fillStyle='#475569'; c.fillRect(324,114,22,10);
 c.save(); c.translate(352,119); c.rotate(t*8); c.fillStyle='#334155'; c.fillRect(-2,-11,4,22); c.restore(); A.texte(c,'MOTEUR',300,162,'#ea580c',12.5,'center',900);
 const hU=40*q; if(hU>1){ c.fillStyle='#16a34a'; c.beginPath(); c.moveTo(370,120-hU/2); c.lineTo(370+170*q,120-hU/2); c.lineTo(370+170*q,120+hU/2); c.lineTo(370,120+hU/2); c.closePath(); c.fill(); if(q>.25){ c.beginPath(); c.moveTo(370+170*q,120-hU/2-8); c.lineTo(390+170*q,120); c.lineTo(370+170*q,120+hU/2+8); c.closePath(); c.fill(); A.pastille(c,Math.round(80*q)+' J utiles',460,82,'#16a34a',13); } }
 const hP=12*q; if(hP>.5){ c.strokeStyle='#dc2626'; c.lineWidth=hP; c.lineCap='round'; c.beginPath(); c.moveTo(300,170); for(let y=170;y<=170+50*q;y+=2) c.lineTo(300+6*Math.sin((y-t*60)/6),y); c.stroke(); c.lineCap='butt';
  if(q>.25){ A.halo(c,300,206,30,'rgba(248,113,113,.35)'); A.pastille(c,Math.round(20*q)+' J de chaleur',400,214,'#dc2626',13); } }
''')

S['cycle_vie'] = (620, 240, .014, r'''
 const A=MZ, cx=310, cy=120, r=78; A.fond(c,W,H,'#f0fdf4','#fbfefc');
 c.strokeStyle='rgba(22,163,74,.25)'; c.lineWidth=14; c.beginPath(); c.arc(cx,cy,r,0,7); c.stroke();
 const st=[['extraction','matière',-Math.PI/2],['fabrication','fabrication',0],['utilisation','utilisation',Math.PI/2],['recyclage','recyclage',Math.PI]];
 st.forEach(([k,n,a],i)=>{ const a2=a+Math.PI/2; const s0=a+.38, s1=a2-.38; c.strokeStyle='#16a34a'; c.lineWidth=3; c.beginPath(); c.arc(cx,cy,r,s0,s1-.12); c.stroke();
  const ex=cx+r*Math.cos(s1), ey=cy+r*Math.sin(s1), tx=-Math.sin(s1), ty=Math.cos(s1); A.fl(c,ex-tx*12,ey-ty*12,ex,ey,'#16a34a',3,11); });
 const ang=-Math.PI/2+t, act=Math.floor((((ang+Math.PI/2)%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(Math.PI/2)+.5)%4;
 st.forEach(([k,n,a],i)=>{ const x=cx+r*Math.cos(a), y=cy+r*Math.sin(a); A.rond(c,k,x,y,24,'#16a34a',i===act); const lx=x+(Math.cos(a)>.5?44:Math.cos(a)<-.5?-44:0), ly=y+(Math.sin(a)>.5?2:Math.sin(a)<-.5?2:5); if(i===0||i===2) A.texte(c,n,x+32,y+5,'#166534',12.5,'left'); else A.texte(c,n,lx,ly,'#166534',12.5,Math.cos(a)>.5?'left':'right'); });
 const dx=cx+r*Math.cos(ang), dy=cy+r*Math.sin(ang); A.halo(c,dx,dy,18,'rgba(234,88,12,.4)'); c.fillStyle='#ea580c'; c.beginPath(); c.arc(dx,dy,7,0,7); c.fill();
 A.texte(c,'la boucle',cx,cy-2,'#16a34a',14,'center',900); A.texte(c,'se referme',cx,cy+16,'#16a34a',14,'center',900);
''')

S['design'] = (620, 240, .011, r'''
 const A=MZ, cy=(t%3)/3, q=Math.min(1,cy*1.6); A.fond(c,W,H,'#f8fafc','#eef2f7'); c.fillStyle='#e2e8f0'; c.fillRect(0,214,W,26);
 function porte(cx,type,perso,bloque,ouverte){ c.fillStyle='#cbd5e1'; c.fillRect(cx-60,32,120,184); c.fillStyle='#1e293b'; c.fillRect(cx-52,40,104,176);
  const g=c.createLinearGradient(cx-48,0,cx+48,0); g.addColorStop(0,'#fde68a'); g.addColorStop(1,'#f59e0b');
  if(ouverte){ c.fillStyle=g; c.beginPath(); c.moveTo(cx-50,42); c.lineTo(cx+2,64); c.lineTo(cx+2,200); c.lineTo(cx-50,214); c.closePath(); c.fill(); c.strokeStyle='#b45309'; c.lineWidth=2; c.stroke(); c.fillStyle='rgba(253,224,71,.25)'; c.fillRect(cx+4,42,46,172); }
  else { c.fillStyle=g; c.fillRect(cx-50,42,100,172); c.strokeStyle='#b45309'; c.lineWidth=2; c.strokeRect(cx-50,42,100,172); c.strokeStyle='rgba(180,83,9,.35)'; c.strokeRect(cx-40,54,80,64); c.strokeRect(cx-40,130,80,72);
   c.fillStyle='#475569'; if(type==='poignee'){ A.boite(c,cx+18,122,26,9,4); c.fill(); c.fillRect(cx+34,118,6,16); } else { A.boite(c,cx-28,118,56,16,4); c.fill(); } }
  if(perso!==null){ const px=cx+perso; c.fillStyle='#1e3a5f'; c.beginPath(); c.arc(px,124,10,0,7); c.fill(); c.strokeStyle='#1e3a5f'; c.lineWidth=7; c.lineCap='round'; c.beginPath(); c.moveTo(px,138); c.lineTo(px,176); c.stroke(); c.lineWidth=5; c.beginPath(); c.moveTo(px,148); c.lineTo(px-22,152); c.moveTo(px,176); c.lineTo(px-8,210); c.moveTo(px,176); c.lineTo(px+8,210); c.stroke(); c.lineCap='butt'; }
  if(bloque) A.pastille(c,'BLOQUÉ !',cx,20,'#dc2626',14); }
 porte(160,'poignee',52-q*10,q>.5,false); porte(460,'plaque',q>.75?null:52-q*24,false,q>.75);
 A.texte(c,'porte à POIGNÉE (elle se tire)',160,233,'#475569',12.5); A.texte(c,'porte à PLAQUE (elle se pousse)',460,233,'#475569',12.5);
 if(q>.85) A.pastille(c,'ouvert du premier coup',460,20,'#16a34a',13);
''')

S['dessin'] = (620, 240, .008, r'''
 const A=MZ, cy=(t%3)/3; A.fond(c,W,H,'#f7fee7','#fcfff5');
 function L(ox,oy,s,d,alpha){ c.save(); c.globalAlpha=alpha; c.translate(ox,oy); const P=[[0,0],[2*s,0],[2*s,-s],[s,-s],[s,-2*s],[0,-2*s]];
  const tr=(pts,dx,dy)=>{ c.beginPath(); pts.forEach(([x,y],i)=>i?c.lineTo(x+dx,y+dy):c.moveTo(x+dx,y+dy)); c.closePath(); };
  if(d){ c.strokeStyle='#3f6212'; c.lineWidth=1.5; c.lineJoin='round'; c.fillStyle='#bef264'; [[[2*s,0],[2*s,-s],[2*s+d,-s-d],[2*s+d,-d]],[[s,-s],[s,-2*s],[s+d,-2*s-d],[s+d,-s-d]]].forEach(f=>{ tr(f,0,0); c.fill(); c.stroke(); });
   c.fillStyle='#ecfccb'; [[[0,-2*s],[s,-2*s],[s+d,-2*s-d],[d,-2*s-d]],[[s,-s],[2*s,-s],[2*s+d,-s-d],[s+d,-s-d]]].forEach(f=>{ tr(f,0,0); c.fill(); c.stroke(); }); }
  c.fillStyle=d?'#84cc16':'#f7fee7'; tr(P,0,0); c.fill(); c.strokeStyle='#3f6212'; c.lineWidth=2.2; c.stroke(); c.restore(); }
 L(50,176,34,16,1); A.pastille(c,'objet 3D',100,206,'#4d7c0f',12);
 const fa=Math.min(1,Math.max(0,(cy-.15)*5)), fd=Math.min(1,Math.max(0,(cy-.45)*5)), fc=Math.min(1,Math.max(0,(cy-.75)*5));
 if(fa>0){ c.globalAlpha=fa; A.fl(c,170,150,240,150,'#65a30d',2.4,10); c.globalAlpha=1; A.carte(c,252,70,96,102,'#65a30d'); L(270,160,30,0,fa); c.globalAlpha=fa; A.texte(c,'VUE DE FACE',300,62,'#3f6212',12.5); c.globalAlpha=1; }
 if(fd>0){ c.save(); c.globalAlpha=fd; A.carte(c,252,182,96,46,'#65a30d'); c.fillStyle='#f7fee7'; c.strokeStyle='#3f6212'; c.lineWidth=2.2; c.fillRect(270,192,60,26); c.strokeRect(270,192,60,26); c.setLineDash([5,4]); c.lineWidth=1.5; c.beginPath(); c.moveTo(300,192); c.lineTo(300,218); c.stroke(); c.setLineDash([]); A.texte(c,'VUE DE DESSUS',300,177,'#3f6212',11,'center'); c.restore(); }
 if(fc>0){ c.save(); c.globalAlpha=fc; A.carte(c,392,70,72,102,'#65a30d'); c.fillStyle='#f7fee7'; c.strokeStyle='#3f6212'; c.lineWidth=2.2; c.fillRect(414,100,28,60); c.strokeRect(414,100,28,60); A.texte(c,'VUE DE CÔTÉ',428,62,'#3f6212',12.5); c.restore(); }
 ['le même objet,','projeté depuis trois','directions à angle droit'].forEach((l,i)=>A.texte(c,l,540,186+i*16,'#64748b',11.5,'center',700));
''')

S['domotique'] = (640, 220, .02, r'''
 const A=MZ, cl=Math.sin(t*6)>0; A.fond(c,W,H,'#f5f3ff','#fbfaff');
 const B=[[30,'capteur','wifi'],[235,'? ? ?',null],[440,'ordre envoyé','eclair']];
 B.forEach(([x,l,k],i)=>{ const act=i===1&&cl; A.carte(c,x,62,170,84,'#7c3aed',act,14,act?'#7c3aed':'#fff'); if(k) A.icone(c,k,x+34,104,30,'#7c3aed',2.2); A.texte(c,l,k?x+105:x+85,110,act?'#fff':'#7c3aed',15,'center',900); });
 A.fl(c,204,104,231,104,'#7c3aed',3,10); A.fl(c,409,104,436,104,'#7c3aed',3,10);
 const f=(t*.7)%1; if(f<.4){ const x=115+(f/.4)*150; A.halo(c,x,104,16,'rgba(234,88,12,.45)'); c.fillStyle='#ea580c'; c.beginPath(); c.arc(x,104,6,0,7); c.fill(); }
 else if(f>.6){ const x=320+((f-.6)/.4)*150; A.halo(c,x,104,16,'rgba(22,163,74,.45)'); c.fillStyle='#16a34a'; c.beginPath(); c.arc(x,104,6,0,7); c.fill(); }
 A.texte(c,'« présence détectée » … le bloc du milieu compare, décide…',W/2,190,'#64748b',13,'center',700);
''')

S['eau'] = (620, 240, .005, r'''
 const A=MZ, cy=t%1, nuit=cy<.5; const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,nuit?'#0b1026':'#7dd3fc'); g.addColorStop(1,nuit?'#1e293b':'#e0f2fe'); c.fillStyle=g; c.fillRect(0,0,W,H);
 if(nuit){ c.fillStyle='#fef9c3'; c.beginPath(); c.arc(560,40,16,0,7); c.fill(); c.fillStyle='#0b1026'; c.beginPath(); c.arc(567,35,14,0,7); c.fill(); c.fillStyle='#e2e8f0'; for(let k=0;k<18;k++){ c.globalAlpha=.4+(k%3)*.2; c.fillRect((k*97)%600,(k*41)%110,2,2); } c.globalAlpha=1; } else A.soleil(c,560,42,16);
 c.fillStyle=nuit?'#14532d':'#22c55e'; c.beginPath(); c.ellipse(150,330,250,170,0,Math.PI,0); c.fill(); c.fillStyle=nuit?'#166534':'#4ade80'; c.fillRect(0,214,W,26);
 c.strokeStyle='#64748b'; c.lineWidth=5; c.beginPath(); c.moveTo(146,170); c.lineTo(152,104); c.moveTo(174,170); c.lineTo(168,104); c.stroke(); c.lineWidth=2; c.beginPath(); c.moveTo(148,150); c.lineTo(172,130); c.moveTo(172,150); c.lineTo(148,130); c.stroke();
 c.fillStyle='#e2e8f0'; c.strokeStyle='#155e75'; c.lineWidth=3; A.boite(c,118,58,84,48,12); c.fill(); c.stroke();
 const niv=nuit?cy*2:1-(cy-.5)*2; c.save(); A.boite(c,121,61,78,42,10); c.clip(); const ge=c.createLinearGradient(0,61,0,103); ge.addColorStop(0,'#38bdf8'); ge.addColorStop(1,'#0369a1'); c.fillStyle=ge; c.fillRect(121,103-42*niv,78,42*niv); c.restore();
 A.texte(c,Math.round(niv*100)+' %',160,50,nuit?'#e2e8f0':'#155e75',12,'center',900);
 c.strokeStyle='#0ea5e9'; c.lineWidth=6; c.beginPath(); c.moveTo(160,170); c.lineTo(160,222); c.lineTo(560,222); c.stroke();
 [430,520].forEach(x=>A.maison(c,x,214,.85,'#ea580c',nuit));
 if(!nuit){ for(let k=0;k<6;k++){ const f=((t*3+k/6)%1); A.goutte(c,180+f*330,222,.6,'#e0f2fe'); } A.pastille(c,'JOUR : distribution',300,30,'#0369a1',13); }
 else { A.fl(c,60,222,60,150,'#4ade80',3.5,12); A.texte(c,'pompes',60,140,'#4ade80',12.5); A.pastille(c,'NUIT : remplissage',300,30,'#334155',13,'#e2e8f0'); }
 c.setLineDash([4,4]); c.strokeStyle=nuit?'#94a3b8':'#475569'; c.lineWidth=1.5; c.beginPath(); c.moveTo(226,82); c.lineTo(226,214); c.stroke(); c.setLineDash([]); A.texte(c,'hauteur',234,150,nuit?'#cbd5e1':'#334155',12,'left');
''')

S['energie'] = (620, 240, .005, r'''
 const A=MZ, cy=t%1, sur=cy>.4&&cy<.7; let f; if(cy<.4) f=50; else if(cy<.55) f=50-(cy-.4)/.15*.15; else if(cy<.7) f=49.85; else f=49.85+(cy-.7)/.3*.15;
 A.fond(c,W,H,'#fffbeb','#fffdf7'); c.fillStyle='#e7e5e4'; c.fillRect(0,170,W,70);
 A.usine(c,90,170,.9,t*4); c.save(); c.translate(170,170); c.strokeStyle='#94a3b8'; c.lineWidth=3; c.beginPath(); c.moveTo(0,0); c.lineTo(0,-70); c.stroke(); c.translate(0,-70); c.rotate(t*12); c.fillStyle='#f8fafc'; c.strokeStyle='#94a3b8'; c.lineWidth=1.5; for(let k=0;k<3;k++){ c.rotate(2*Math.PI/3); c.beginPath(); c.ellipse(0,-17,3.5,17,0,0,7); c.fill(); c.stroke(); } c.restore();
 A.pastille(c,'PRODUCTION',125,206,'#b45309',12.5);
 [[450,40,70],[490,30,92],[526,36,60]].forEach(([x,w,h])=>A.immeuble(c,x,170,w,h,'#64748b',sur)); if(sur) A.maison(c,585,170,.8,'#ea580c',true);
 A.pastille(c,'CONSOMMATION',510,206,'#334155',12.5); if(sur) A.pastille(c,'pic de consommation',510,52,'#dc2626',12.5);
 const x=310,y=118,r=62; c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=12; c.shadowOffsetY=4; c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.restore(); c.strokeStyle='#d6d3d1'; c.lineWidth=3; c.beginPath(); c.arc(x,y,r,0,7); c.stroke();
 const a0=Math.PI*.8, a1=Math.PI*2.2, val=v=>a0+(a1-a0)*(v-49.8)/.4; c.lineWidth=7; [[49.8,49.9,'#fca5a5'],[49.9,50.1,'#86efac'],[50.1,50.2,'#fca5a5']].forEach(([u,v,col])=>{ c.strokeStyle=col; c.beginPath(); c.arc(x,y,r-10,val(u),val(v)); c.stroke(); });
 const a=val(f); c.strokeStyle=Math.abs(f-50)>.1?'#dc2626':'#16a34a'; c.lineWidth=4; c.lineCap='round'; c.beginPath(); c.moveTo(x,y); c.lineTo(x+(r-16)*Math.cos(a),y+(r-16)*Math.sin(a)); c.stroke(); c.lineCap='butt'; c.fillStyle='#334155'; c.beginPath(); c.arc(x,y,6,0,7); c.fill();
 A.texte(c,'50',x,y-r+26,'#64748b',11); A.texte(c,f.toFixed(2)+' Hz',x,y+r+26,Math.abs(f-50)>.1?'#dc2626':'#7c2d12',18,'center',900);
''')

S['energies'] = (620, 250, .008, r'''
 const A=MZ, j=t%1, prod=Math.max(0,Math.sin(j*Math.PI)), jour=prod>.15; const g=c.createLinearGradient(0,0,0,200); g.addColorStop(0,jour?'#60a5fa':'#0b1026'); g.addColorStop(1,jour?'#dbeafe':'#1e293b'); c.fillStyle=g; c.fillRect(0,0,W,200);
 if(jour){ A.soleil(c,60+j*500,200-160*Math.sin(j*Math.PI),18); } else { c.fillStyle='#e2e8f0'; for(let k=0;k<20;k++){ c.globalAlpha=.4+(k%3)*.2; c.fillRect((k*113)%600,(k*37)%150,2,2); } c.globalAlpha=1; c.fillStyle='#fef9c3'; c.beginPath(); c.arc(520,50,14,0,7); c.fill(); }
 c.fillStyle=jour?'#86efac':'#14532d'; c.fillRect(0,200,W,50);
 c.strokeStyle='#475569'; c.lineWidth=4; c.beginPath(); c.moveTo(300,205); c.lineTo(300,170); c.stroke(); c.save(); c.translate(300,168); c.transform(1,0,-.45,.7,0,0); const gp=c.createLinearGradient(-50,-40,50,0); gp.addColorStop(0,jour?'#3b82f6':'#1e3a8a'); gp.addColorStop(1,'#1e40af'); c.fillStyle=gp; c.fillRect(-56,-44,112,44); c.strokeStyle='#bfdbfe'; c.lineWidth=1; for(let k=1;k<4;k++){ c.beginPath(); c.moveTo(-56+k*28,-44); c.lineTo(-56+k*28,0); c.stroke(); } c.beginPath(); c.moveTo(-56,-22); c.lineTo(56,-22); c.stroke(); c.restore();
 if(jour&&prod>.3){ for(let k=0;k<3;k++){ const f=((t*4+k/3)%1); c.fillStyle='rgba(250,204,21,.9)'; c.beginPath(); c.arc(330+f*90,190,3,0,7); c.fill(); } }
 A.carte(c,430,30,170,74,'#16a34a'); A.texte(c,'production',515,54,'#334155',13); A.jauge(c,446,64,138,14,prod,jour?'#16a34a':'#dc2626'); A.texte(c,Math.round(prod*100)+' %',515,98,jour?'#14532d':'#dc2626',14,'center',900);
''')

S['environnement_num'] = (620, 240, .012, r'''
 const A=MZ, q=Math.min(1,(t%3)/2.6); A.fond(c,W,H,'#f0f9ff','#f8fbff');
 c.strokeStyle='#94a3b8'; c.lineWidth=3; c.beginPath(); c.moveTo(130,160); c.lineTo(310,80); c.lineTo(490,160); c.stroke();
 A.ecran(c,130,150,64,42); A.pastille(c,'poste 12',130,208,'#0284c7',12.5); A.ecran(c,490,150,64,42); A.pastille(c,'poste 3',490,208,'#0284c7',12.5);
 A.baie(c,310,66,40,54); A.pastille(c,'SERVEUR',310,116,'#0284c7',12.5);
 let fx,fy; if(q<.5){ const f=q*2; fx=130+180*f; fy=150-70*f; } else { const f=(q-.5)*2; fx=310+180*f; fy=80+70*f; }
 if(q>.45&&q<.55){ A.halo(c,310,66,48,'rgba(56,189,248,.5)'); A.pastille(c,'enregistré !',410,40,'#0284c7',12); }
 c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=8; c.fillStyle='#fff'; A.boite(c,fx-14,fy-18,28,34,4); c.fill(); c.restore(); A.icone(c,'document',fx,fy-1,26,'#0369a1',2);
''')

S['espace'] = (620, 240, .006, r'''
 const A=MZ, cy=t%1; c.fillStyle='#0b1026'; c.fillRect(0,0,W,H); for(let i=0;i<40;i++){ c.globalAlpha=.3+((i*37)%50)/100; c.fillStyle='#e2e8f0'; c.beginPath(); c.arc((i*211)%620,(i*97)%240,(i%5?1:1.6),0,7); c.fill(); } c.globalAlpha=1;
 const X0=310,Y0=470,R=300; A.halo(c,X0,Y0,R+30,'rgba(56,189,248,.35)');
 c.save(); c.beginPath(); c.arc(X0,Y0,R,0,7); c.clip(); const g=c.createRadialGradient(X0-120,Y0-260,40,X0,Y0,R); g.addColorStop(0,'#38bdf8'); g.addColorStop(1,'#1e3a8a'); c.fillStyle=g; c.fillRect(0,0,W,H);
 c.fillStyle='#22c55e'; c.beginPath(); c.ellipse(210,200,90,30,.3,0,7); c.ellipse(450,210,70,26,-.2,0,7); c.fill(); c.fillStyle='rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(330,186,60,8,0,0,7); c.fill(); c.restore();
 c.fillStyle='#57534e'; c.beginPath(); c.moveTo(286,176); c.lineTo(310,156); c.lineTo(334,176); c.fill(); c.save(); c.translate(310,158); c.rotate(-.06); c.fillStyle='#94a3b8'; A.boite(c,-4,-6,26,10,3); c.fill(); c.restore();
 c.lineWidth=2.5; c.strokeStyle='#f87171'; c.beginPath(); c.moveTo(334,156); c.quadraticCurveTo(370,158,384,180); c.stroke(); c.strokeStyle='#fdba74'; c.beginPath(); c.moveTo(334,156); c.quadraticCurveTo(430,160,474,204); c.stroke();
 c.strokeStyle='#4ade80'; c.setLineDash([6,6]); c.beginPath(); c.arc(X0,Y0,R+14,0,7); c.stroke(); c.setLineDash([]);
 const a=-Math.PI/2+cy*Math.PI*2, sx=X0+(R+14)*Math.cos(a), sy=Y0+(R+14)*Math.sin(a); c.save(); c.translate(sx,sy); c.rotate(a+Math.PI/2); c.fillStyle='#cbd5e1'; c.fillRect(-4,-4,8,8); c.fillStyle='#3b82f6'; c.fillRect(-16,-2.5,10,5); c.fillRect(6,-2.5,10,5); c.restore();
 A.pastille(c,'lent : retombe',420,182,'#f87171',11.5,'#0b1026'); A.pastille(c,'plus vite : retombe plus loin',520,226,'#fdba74',11.5,'#0b1026'); A.pastille(c,'très vite : ne retombe jamais…',150,50,'#4ade80',11.5,'#0b1026');
''')

S['evolution'] = (620, 230, .012, r'''
 const A=MZ, p=Math.min(1,(t%3)/2); A.fond(c,W,H,'#1e1b4b','#0f172a');
 A.pastille(c,'les deux produisent LA MÊME lumière',W/2,24,'#fbbf24',13,'#1e1b4b');
 [[150,'incandescence',60,'#ea580c',0],[470,'LED',8,'#16a34a',1]].forEach(([x,n,w,col,led])=>{ const y=104; A.halo(c,x,y,62,'rgba(253,224,71,.55)');
  c.fillStyle=led?'#f8fafc':'rgba(254,249,195,.95)'; c.beginPath(); c.arc(x,y,26,Math.PI*.8,Math.PI*2.2); c.lineTo(x+12,y+30); c.lineTo(x-12,y+30); c.closePath(); c.fill();
  if(led){ c.fillStyle='#fde047'; for(let k=-1;k<=1;k++){ c.beginPath(); c.arc(x+k*10,y-4,4,0,7); c.fill(); } } else { c.strokeStyle='#f59e0b'; c.lineWidth=2; c.beginPath(); c.moveTo(x-8,y+22); c.lineTo(x-6,y-2); for(let k=0;k<4;k++) c.lineTo(x-4+k*3,y-6+(k%2)*6); c.lineTo(x+6,y-2); c.lineTo(x+8,y+22); c.stroke(); }
  c.fillStyle='#94a3b8'; c.fillRect(x-12,y+30,24,16); c.strokeStyle='#64748b'; c.lineWidth=1.5; for(let k=0;k<3;k++){ c.beginPath(); c.moveTo(x-12,y+34+k*4); c.lineTo(x+12,y+34+k*4); c.stroke(); }
  A.texte(c,n,x,y+70,col,14,'center',900);
  A.jaugeV(c,x+70,52,26,120,(w/60)*p,col); A.texte(c,Math.round(w*p)+' W',x+83,194,col,14,'center',900); A.texte(c,'consommation',x+83,212,'#94a3b8',11,'center',700); });
''')

S['habitat'] = (620, 260, .012, r'''
 const A=MZ, p=(Math.sin(t)+1)/2, y=140, xg=110, xd=510; A.fond(c,W,H,'#f8fafc','#eef2f7');
 A.appui(c,xg,y+12); A.appui(c,xd,y+12);
 const dy=110*p; c.lineCap='round'; c.strokeStyle='#334155'; c.lineWidth=24; c.beginPath(); c.moveTo(xg,y); c.quadraticCurveTo(310,y+dy,xd,y); c.stroke();
 c.strokeStyle='#94a3b8'; c.lineWidth=18; c.beginPath(); c.moveTo(xg,y); c.quadraticCurveTo(310,y+dy,xd,y); c.stroke(); c.strokeStyle='rgba(255,255,255,.5)'; c.lineWidth=3; c.beginPath(); c.moveTo(xg,y-5); c.quadraticCurveTo(310,y+dy-5,xd,y-5); c.stroke(); c.lineCap='butt';
 const ym=y+dy/2-14; c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=10; c.shadowOffsetY=4; const g=c.createLinearGradient(0,ym-50,0,ym-14); g.addColorStop(0,'#f87171'); g.addColorStop(1,'#b91c1c'); c.fillStyle=g; A.boite(c,276,ym-52,68,38,6); c.fill(); c.restore(); A.texte(c,'charge',310,ym-28,'#fff',13,'center',900);
 A.fleche(c,310,ym-12,310,ym+4+18*p,'#dc2626',5);
''')

S['ia'] = (620, 240, .008, r'''
 const A=MZ, cy=(t%3)/3; A.fond(c,W,H,'#faf5ff','#fdfbff');
 const N=[[60,70],[60,120],[60,170],[120,95],[120,145],[180,120]]; c.lineWidth=1.5; [[0,3],[0,4],[1,3],[1,4],[2,3],[2,4],[3,5],[4,5]].forEach(([a,b],i)=>{ const on=Math.sin(t*20+i)>.3; c.strokeStyle=on?'#a855f7':'#e9d5ff'; c.beginPath(); c.moveTo(N[a][0],N[a][1]); c.lineTo(N[b][0],N[b][1]); c.stroke(); });
 N.forEach(([x,y],i)=>{ c.fillStyle=Math.sin(t*20+i*1.7)>.2?'#9333ea':'#fff'; c.strokeStyle='#9333ea'; c.lineWidth=2.5; c.beginPath(); c.arc(x,y,10,0,7); c.fill(); c.stroke(); });
 A.texte(c,Math.floor(cy*8000).toLocaleString('fr-FR')+' exemples vus',120,206,'#64748b',13);
 const k=Math.floor(cy*10)%2, ok=Math.floor(cy*20)%3!==0; A.carte(c,250,62,110,110,'#a855f7'); A.icone(c,k?'chien':'chat',305,110,52,'#7e22ce',2.2); A.texte(c,ok?'bonne réponse':'erreur → ajuste',305,160,ok?'#16a34a':'#ea580c',11.5,'center',800);
 A.texte(c,'deviner → comparer → s’ajuster',305,196,'#ea580c',12.5);
 const pc=60+cy*35; A.texte(c,'précision : '+pc.toFixed(0)+' %',500,82,'#1e3a5f',14,'center',900); A.jauge(c,410,100,180,22,pc/100,pc<75?'#ea580c':'#16a34a');
 c.setLineDash([4,3]); c.strokeStyle='#64748b'; c.lineWidth=1.5; c.beginPath(); c.moveTo(590,92); c.lineTo(590,130); c.stroke(); c.setLineDash([]); A.texte(c,'100 %',590,146,'#64748b',11);
 A.texte(c,'la jauge monte au fil des exemples… puis l’animation recommence',W/2,230,'#64748b',11.5,'center',700);
''')

S['impression3d'] = (620, 240, .012, r'''
 const A=MZ, q=(t%3)/2.6, n=Math.floor(Math.min(1,q)*9); A.fond(c,W,H,'#f5f3ff','#fbfaff');
 c.fillStyle='#334155'; c.fillRect(150,26,12,190); c.fillRect(458,26,12,190); c.fillRect(150,26,320,12);
 c.fillStyle='#475569'; A.boite(c,180,202,260,12,3); c.fill(); A.texte(c,'plateau',310,232,'#64748b',12);
 for(let k=0;k<n;k++){ const w=180-Math.max(0,k-4)*22; const g=c.createLinearGradient(0,202-16*(k+1),0,202-16*k); g.addColorStop(0,'#c4b5fd'); g.addColorStop(1,'#8b5cf6'); c.fillStyle=g; A.boite(c,310-w/2,202-16-k*16,w,15,4); c.fill(); }
 if(q<1){ const k=n, w=180-Math.max(0,k-4)*22, yb=202-16-k*16, ph=(t*3)%2, xb=310-w/2+(ph<1?ph:2-ph)*w;
  c.fillStyle='rgba(139,92,246,.85)'; const xs=310-w/2, xe=xb; A.boite(c,Math.min(xs,xe),yb+2,Math.abs(xe-xs),12,4); c.fill();
  c.fillStyle='#64748b'; c.fillRect(156,yb-46,308,8); c.fillStyle='#1e293b'; A.boite(c,xb-18,yb-58,36,26,5); c.fill(); c.fillStyle='#94a3b8'; c.beginPath(); c.moveTo(xb-8,yb-32); c.lineTo(xb+8,yb-32); c.lineTo(xb+3,yb-2); c.lineTo(xb-3,yb-2); c.closePath(); c.fill(); A.halo(c,xb,yb,14,'rgba(251,146,60,.7)');
  c.strokeStyle='#a78bfa'; c.lineWidth=2; c.beginPath(); c.moveTo(xb,yb-58); c.quadraticCurveTo(xb+40,yb-110,560,40); c.stroke(); }
 c.fillStyle='#e9d5ff'; c.strokeStyle='#7c3aed'; c.lineWidth=3; c.beginPath(); c.arc(560,40,22,0,7); c.fill(); c.stroke(); c.fillStyle='#7c3aed'; c.beginPath(); c.arc(560,40,6,0,7); c.fill();
''')

S['internet'] = (620, 200, .011, r'''
 const A=MZ, cy=(t%2)/2, ch=Math.floor(t/2)%2===1; A.fond(c,W,H,'#f8fafc','#eef2f7');
 c.strokeStyle='#cbd5e1'; c.lineWidth=4; c.beginPath(); c.moveTo(110,110); c.lineTo(510,110); c.stroke();
 A.ecran(c,90,98,64,44,'#1d4ed8'); A.texte(c,'Alice',90,160,'#1d4ed8',12.5); A.baie(c,530,104,40,54); A.texte(c,'le site',530,160,'#16a34a',12.5);
 c.setLineDash([4,4]); c.strokeStyle='#64748b'; c.lineWidth=1.5; c.beginPath(); c.moveTo(310,66); c.lineTo(310,108); c.stroke(); c.setLineDash([]);
 c.fillStyle='#1e293b'; c.beginPath(); c.arc(310,30,11,0,7); c.fill(); c.fillRect(296,42,28,20); c.fillStyle='#0f172a'; c.fillRect(300,26,20,5); A.icone(c,'loupe',340,40,22,'#334155',2.4);
 const x=110+cy*400; c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=6; c.fillStyle=ch?'#16a34a':'#dc2626'; A.boite(c,x-32,97,64,26,7); c.fill(); c.restore();
 A.texte(c,ch?'#k!7§':'salut',x+(ch?6:0),115,'#fff',13,'center',900); if(ch) A.icone(c,'cadenas',x-20,110,14,'#fff',2.4);
 A.pastille(c,ch?'« je ne comprends rien »':'« je lis tout ! »',420,34,ch?'#16a34a':'#dc2626',12.5);
''')

S['meteo'] = (620, 240, .004, r'''
 const A=MZ, cy=t%1, hp=1013-cy*21; A.fond(c,W,H,'#e0f2fe','#f8fbff');
 const x=160,y=124,r=84; c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=14; c.shadowOffsetY=4; c.fillStyle='#92400e'; c.beginPath(); c.arc(x,y,r+8,0,7); c.fill(); c.restore(); c.fillStyle='#fffbeb'; c.beginPath(); c.arc(x,y,r,0,7); c.fill();
 const a0=Math.PI*.8,a1=Math.PI*2.2, ang=v=>a0+(a1-a0)*(v-960)/80; for(let v=960;v<=1040;v+=5){ const a=ang(v), l=v%20?6:11; c.strokeStyle='#78350f'; c.lineWidth=v%20?1.2:2.2; c.beginPath(); c.moveTo(x+(r-4)*Math.cos(a),y+(r-4)*Math.sin(a)); c.lineTo(x+(r-4-l)*Math.cos(a),y+(r-4-l)*Math.sin(a)); c.stroke(); }
 [['TEMPÊTE',965],['PLUIE',985],['VARIABLE',1000],['BEAU',1020]].forEach(([n,v])=>{ const a=ang(v); A.texte(c,n,x+(r-28)*Math.cos(a),y+(r-28)*Math.sin(a)+4,'#78350f',9.5,'center',900); });
 c.strokeStyle='#cbd5e1'; c.lineWidth=2; const a13=ang(1013); c.beginPath(); c.moveTo(x,y); c.lineTo(x+(r-16)*Math.cos(a13),y+(r-16)*Math.sin(a13)); c.stroke();
 const a=ang(hp); c.strokeStyle='#1e293b'; c.lineWidth=3.5; c.lineCap='round'; c.beginPath(); c.moveTo(x-12*Math.cos(a),y-12*Math.sin(a)); c.lineTo(x+(r-14)*Math.cos(a),y+(r-14)*Math.sin(a)); c.stroke(); c.lineCap='butt'; c.fillStyle='#b45309'; c.beginPath(); c.arc(x,y,6,0,7); c.fill();
 c.fillStyle='#1e293b'; A.boite(c,x-38,y+26,76,22,6); c.fill(); A.texte(c,Math.round(hp)+' hPa',x,y+42,'#fde68a',13,'center',900);
 if(cy>.3) A.fl(c,x+40,30,x-30,30,'#dc2626',3,11); if(cy>.3) A.texte(c,'la pression baisse',x+50,34,'#dc2626',12,'left');
 A.carte(c,330,30,260,180,'#7dd3fc',false,16,'#f0f9ff'); if(cy<.4) A.soleil(c,500,80,18); if(cy>.3) A.nuage(c,380+cy*130,86,1.1,cy>.6?'#94a3b8':'#fff');
 if(cy>.6){ c.strokeStyle='#38bdf8'; c.lineWidth=2.5; for(let k=0;k<8;k++){ const xx=400+cy*130-36+k*10, yy=110+((t*400+k*13)%70); c.beginPath(); c.moveTo(xx,yy); c.lineTo(xx-4,yy+10); c.stroke(); } }
 c.fillStyle='#86efac'; A.boite(c,334,180,252,26,10); c.fill();
''')

S['objets_connectes'] = (620, 240, .010, r'''
 const A=MZ, cy=(t%4)/4, temp=cy<.6?17+cy/.6*2:19, ch=cy<.6; A.fond(c,W,H,'#fdf4ff','#fefbff');
 A.carte(c,30,22,230,70,'#c026d3'); A.icone(c,'thermo',62,57,30,'#c026d3',2.2); A.texte(c,'CAPTEUR : '+temp.toFixed(1)+' °C',90,52,'#1e3a5f',14,'left',900); A.texte(c,'consigne : 19,0 °C',90,74,'#64748b',12.5,'left',700);
 A.carte(c,30,140,230,70,ch?'#dc2626':'#16a34a',true); A.icone(c,'puce',62,175,30,ch?'#dc2626':'#16a34a',2.2); A.texte(c,'décision :',90,168,'#1e3a5f',13,'left',700); A.texte(c,ch?'trop froid → CHAUFFER':'consigne atteinte → STOP',90,190,ch?'#dc2626':'#16a34a',13,'left',900);
 A.fl(c,145,96,145,134,'#7c3aed',3,11);
 const rx=430,ry=60; A.carte(c,rx-10,ry-10,120,140,ch?'#dc2626':'#94a3b8',ch,14,ch?'#fff1f2':'#f8fafc'); c.fillStyle=ch?'#fca5a5':'#cbd5e1'; for(let k=0;k<5;k++){ A.boite(c,rx+4+k*20,ry+6,14,104,6); c.fill(); }
 if(ch){ c.strokeStyle='rgba(248,113,113,.8)'; c.lineWidth=2.5; for(let k=0;k<3;k++){ const xx=rx+20+k*34; c.beginPath(); for(let yy=0;yy<34;yy+=2) c.lineTo(xx+4*Math.sin((yy+t*90)/5),ry-14-yy); c.stroke(); } }
 A.texte(c,ch?'radiateur ALLUMÉ':'radiateur éteint',rx+50,ry+152,ch?'#dc2626':'#64748b',12.5,'center',900);
 A.fl(c,264,175,412,140,'#ea580c',3,11); A.texte(c,'ordre',330,176,'#ea580c',12,'center');
 c.strokeStyle='#7c3aed'; c.lineWidth=2.5; c.setLineDash([6,5]); c.beginPath(); c.moveTo(420,40); c.quadraticCurveTo(340,8,275,40); c.stroke(); c.setLineDash([]); A.fl(c,290,33,266,46,'#7c3aed',2.5,11); A.texte(c,'la pièce se réchauffe… on re-mesure',345,16,'#7c3aed',11.5,'center',700);
''')

S['reseaux'] = (620, 240, .012, r'''
 const A=MZ; A.fond(c,W,H,'#ecfdf5','#f8fdfb'); c.strokeStyle='#94a3b8'; c.lineWidth=3; c.beginPath(); c.moveTo(130,120); c.lineTo(310,120); c.moveTo(310,120); c.lineTo(490,58); c.moveTo(310,120); c.lineTo(490,182); c.stroke();
 A.ecran(c,130,104,58,40); A.texte(c,'poste A',130,154,'#1e3a5f',12.5); A.texte(c,'192.168.1.12',130,170,'#047857',11,'center',900);
 c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=8; c.fillStyle='#1e293b'; A.boite(c,270,108,80,24,5); c.fill(); c.restore(); for(let k=0;k<6;k++){ c.fillStyle=Math.sin(t*30+k)>0?'#4ade80':'#166534'; c.fillRect(278+k*12,116,6,6); } A.texte(c,'switch',310,150,'#1e3a5f',12.5);
 A.baie(c,490,40,32,40); A.texte(c,'serveur',514,36,'#1e3a5f',12.5,'left'); A.texte(c,'192.168.1.2',514,52,'#047857',11,'left',900);
 c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=8; c.fillStyle='#e2e8f0'; A.boite(c,466,172,48,26,5); c.fill(); c.restore(); c.fillStyle='#fff'; c.fillRect(474,160,32,14); c.fillStyle='#475569'; c.fillRect(476,190,28,4); A.texte(c,'imprimante',522,184,'#1e3a5f',12.5,'left'); A.texte(c,'192.168.1.35',522,200,'#047857',11,'left',900);
 const q=Math.min(1,((t%3)/2.6)); let mx,my; if(q<.5){ const f=q*2; mx=130+180*f; my=120; } else { const f=(q-.5)*2; mx=310+180*f; my=120+62*f; }
 if(q>.42&&q<.58) A.halo(c,310,120,44,'rgba(52,211,153,.5)');
 c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=6; c.fillStyle='#fff'; A.boite(c,mx-15,my-24,30,20,3); c.fill(); c.restore(); A.icone(c,'enveloppe',mx,my-14,24,'#ea580c',2);
 A.pastille(c,'pour : .35',mx,my+12,'#ea580c',11);
''')

S['sante'] = (620, 240, .004, r'''
 const A=MZ, cy=t%1, lent=cy<.45, imp=cy>=.45&&cy<.55; A.fond(c,W,H,'#fdf2f8','#fffafc');
 c.fillStyle='#fde2e4'; c.beginPath(); c.moveTo(100,240); c.quadraticCurveTo(110,40,310,30); c.quadraticCurveTo(510,40,520,240); c.fill();
 const g=c.createLinearGradient(130,80,200,140); g.addColorStop(0,'#e2e8f0'); g.addColorStop(1,'#64748b'); c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=10; c.shadowOffsetY=4; c.fillStyle=g; A.boite(c,140,72,64,48,16); c.fill(); c.restore(); A.texte(c,'boîtier',172,138,'#475569',11.5);
 c.strokeStyle=imp?'#fbbf24':'#64748b'; c.lineWidth=imp?5:3; c.beginPath(); c.moveTo(204,96); c.quadraticCurveTo(300,90,372,130); c.stroke(); if(imp){ const f=((cy-.45)/.1); const px=204+(372-204)*f, py=96+(130-96)*f*f; A.halo(c,px,py,20,'rgba(251,191,36,.8)'); A.pastille(c,'impulsion !',290,64,'#ea580c',12.5); }
 const v=lent?2.5:8, k=Math.abs(Math.sin(t*40*v/8))*(lent?.25:.55); A.coeur(c,400,140,2.4*(1+k*.18));
 A.pastille(c,lent?'40 battements/min…':(imp?'…':'70 battements/min'),400,40,lent?'#64748b':'#16a34a',12.5);
 c.fillStyle='#0f172a'; A.boite(c,40,186,540,44,8); c.fill(); c.strokeStyle='#4ade80'; c.lineWidth=2; c.beginPath(); for(let x=0;x<=530;x+=2){ const tt=(x/530)*1+cy, per=tt<.5?.25:.11, ph=(tt%per)/per, y=ph<.06?-14*Math.sin(ph/.06*Math.PI):0; x?c.lineTo(45+x,208+y):c.moveTo(45,208+y); } c.stroke();
''')

S['simulation'] = (620, 240, .008, r'''
 const A=MZ, cy=(t%3)/3, ch=cy*40, casse=ch>=38; c.fillStyle='#0f172a'; A.boite(c,0,0,W,H,14); c.fill(); c.strokeStyle='rgba(56,189,248,.12)'; c.lineWidth=1; for(let x=0;x<W;x+=24){ c.beginPath(); c.moveTo(x,0); c.lineTo(x,H); c.stroke(); } for(let y=0;y<H;y+=24){ c.beginPath(); c.moveTo(0,y); c.lineTo(W,y); c.stroke(); }
 A.texte(c,'SIMULATION',16,22,'#38bdf8',11,'left',900);
 [[150,170],[430,170]].forEach(([x,y])=>{ c.fillStyle='#64748b'; c.beginPath(); c.moveTo(x,y); c.lineTo(x-15,y+24); c.lineTo(x+15,y+24); c.closePath(); c.fill(); });
 const col=ch<20?'#22c55e':(ch<34?'#f97316':'#ef4444'); c.strokeStyle=col; c.lineWidth=10; c.lineCap='round';
 if(casse){ c.beginPath(); c.moveTo(150,166); c.lineTo(278,214); c.stroke(); c.beginPath(); c.moveTo(430,166); c.lineTo(302,214); c.stroke(); A.halo(c,290,212,40,'rgba(239,68,68,.45)'); A.pastille(c,'RUPTURE virtuelle à 40 t',290,56,'#ef4444',14,'#0f172a'); }
 else { c.beginPath(); c.moveTo(150,166); c.quadraticCurveTo(290,166+ch*1.1,430,166); c.stroke(); c.lineCap='butt'; A.fleche(c,290,86,290,150+ch*.55,'#f97316',5); }
 c.lineCap='butt'; A.texte(c,ch.toFixed(0)+' tonnes',535,88,'#e2e8f0',14,'center',900); A.jauge(c,480,100,110,18,Math.min(1,ch/40),col,'#1e293b');
 A.texte(c,'modèle du pont — la charge monte, la poutre fléchit et change de couleur',290,230,'#94a3b8',11.5,'center',700);
''')

S['smartphone'] = (620, 240, .006, r'''
 const A=MZ, cy=t%1; A.fond(c,W,H,'#f8fafc','#eef2f7');
 c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=16; c.shadowOffsetY=6; c.fillStyle='#1e293b'; A.boite(c,150,12,320,216,26); c.fill(); c.restore();
 const g=c.createLinearGradient(170,30,450,210); g.addColorStop(0,'#312e81'); g.addColorStop(1,'#1e1b4b'); c.fillStyle=g; A.boite(c,166,28,288,184,16); c.fill();
 c.strokeStyle='rgba(165,180,252,.28)'; c.lineWidth=1; for(let x=180;x<=440;x+=26){ c.beginPath(); c.moveTo(x,36); c.lineTo(x,204); c.stroke(); } for(let y=36;y<=204;y+=26){ c.beginPath(); c.moveTo(174,y); c.lineTo(446,y); c.stroke(); }
 const fx=200+cy*220, fy=70+Math.sin(cy*Math.PI)*100, gx=180+Math.round((fx-180)/26)*26, gy=36+Math.round((fy-36)/26)*26;
 c.strokeStyle='#fb923c'; c.lineWidth=3; c.beginPath(); c.moveTo(gx,36); c.lineTo(gx,204); c.moveTo(174,gy); c.lineTo(446,gy); c.stroke(); A.halo(c,fx,fy,30,'rgba(251,146,60,.5)');
 c.save(); c.translate(fx,fy); c.rotate(.35); c.fillStyle='#f2c7a5'; A.boite(c,-11,-2,22,70,11); c.fill(); c.fillStyle='rgba(255,255,255,.55)'; A.boite(c,-7,2,14,14,6); c.fill(); c.restore();
 c.fillStyle='rgba(255,255,255,.07)'; c.beginPath(); c.moveTo(166,28); c.lineTo(300,28); c.lineTo(200,212); c.lineTo(166,212); c.fill();
 A.carte(c,490,74,110,62,'#ea580c'); A.texte(c,'x = '+Math.round(fx-180),545,100,'#334155',13.5,'center',900); A.texte(c,'y = '+Math.round(fy-36),545,122,'#334155',13.5,'center',900);
''')

S['transmissions'] = (620, 230, .014, r'''
 const A=MZ, Z=12, r=Z*3.4, cx=290, cy=95, depl=t*30, pas=2*Math.PI*r/Z; A.fond(c,W,H,'#f0fdf4','#fafffb');
 const yr=cy+r+6; c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=8; c.shadowOffsetY=3; const g=c.createLinearGradient(0,yr,0,yr+22); g.addColorStop(0,'#cbd5e1'); g.addColorStop(1,'#64748b'); c.fillStyle=g; c.fillRect(30,yr,560,22); c.restore();
 c.fillStyle='#94a3b8'; for(let k=-2;k<32;k++){ const x=30+((k*pas-depl)%560+560)%560; c.beginPath(); c.moveTo(x-6,yr); c.lineTo(x-3,yr-9); c.lineTo(x+3,yr-9); c.lineTo(x+6,yr); c.closePath(); c.fill(); }
 c.fillStyle='#ef4444'; const xm=30+((-depl+300)%560+560)%560; c.beginPath(); c.arc(xm,yr+11,5,0,7); c.fill();
 A.engrenage(c,cx,cy,r-2,Z,depl/r,'#16a34a');
 c.strokeStyle='#16a34a'; c.lineWidth=3; c.beginPath(); c.arc(cx,cy,r+22,-2.6,-1.25); c.stroke(); A.fl(c,cx+(r+22)*Math.cos(-1.3),cy+(r+22)*Math.sin(-1.3),cx+(r+22)*Math.cos(-.95),cy+(r+22)*Math.sin(-.95),'#16a34a',3,11);
 A.fl(c,420,yr+44,340,yr+44,'#ef4444',3,12); A.fl(c,240,yr+44,160,yr+44,'#ef4444',3,12);
''')

S['transports'] = (620, 240, .008, r'''
 const A=MZ, cy=(t%3)/3; A.fond(c,W,H,'#f0f9ff','#f8fbff'); c.fillStyle='#e2e8f0'; c.fillRect(0,150,W,90);
 A.maison(c,38,150,1,'#ea580c'); A.immeuble(c,566,150,40,74,'#1e40af');
 const SG=[[64,190,'#b91c1c','vélo','velo'],[190,430,'#0e7490','train','train'],[430,556,'#ea580c','tram','tram']];
 SG.forEach(([d,f,col,l,k],i)=>{ const t0=i/3, fr=Math.max(0,Math.min(1,(cy-t0)*3)); c.strokeStyle='#cbd5e1'; c.lineWidth=8; c.lineCap='round'; c.beginPath(); c.moveTo(d,128); c.lineTo(f,128); c.stroke();
  if(fr>0){ c.strokeStyle=col; c.beginPath(); c.moveTo(d,128); c.lineTo(d+(f-d)*fr,128); c.stroke(); if(fr>.3){ A.rond(c,k,(d+f)/2,84,20,col,fr<1); A.texte(c,l,(d+f)/2,152+14,col,12.5,'center',900); } }
  if(i>0&&cy>t0){ c.fillStyle='#fff'; c.strokeStyle='#ea580c'; c.lineWidth=3; c.beginPath(); c.arc(d,128,8,0,7); c.fill(); c.stroke(); } });
 c.lineCap='butt'; const pos=Math.min(1,cy/.98), xx=64+(556-64)*pos; A.halo(c,xx,128,14,'rgba(15,23,42,.25)'); c.fillStyle='#1e293b'; c.beginPath(); c.arc(xx,128,6,0,7); c.fill();
 A.texte(c,'un seul trajet, trois moyens de transport qui s’enchaînent…',W/2,200,'#64748b',13,'center',700);
 if(cy>.92) A.pastille(c,'arrivée ! CO₂ divisé par 10 par rapport à la voiture solo',W/2,226,'#16a34a',12.5);
''')

S['velo'] = (620, 240, .02, r'''
 const A=MZ, R1=62, R2=31, x1=180, x2=440, y=118; A.fond(c,W,H,'#f0fdfa','#f8fdfc');
 const tg=(ra,rb,xa,xb)=>{ const d=xb-xa, b=Math.asin((ra-rb)/d); return b; }; const b=tg(R1+8,R2+8,x1,x2);
 c.strokeStyle='#334155'; c.lineWidth=7; c.setLineDash([7,4]); c.lineDashOffset=-t*(R1+8);
 c.beginPath(); c.moveTo(x1-(R1+8)*Math.sin(b)*0,y-(R1+8)); c.lineTo(x2,y-(R2+8)); c.arc(x2,y,R2+8,-Math.PI/2,Math.PI/2); c.lineTo(x1,y+R1+8); c.arc(x1,y,R1+8,Math.PI/2,Math.PI*1.5); c.stroke(); c.setLineDash([]);
 A.engrenage(c,x1,y,R1,18,t,'#15803d'); A.engrenage(c,x2,y,R2,9,t*2,'#0e7490');
 A.pastille(c,'plateau : '+(t/(2*Math.PI)%100).toFixed(1)+' tours',x1,222,'#15803d',12.5); A.pastille(c,'pignon + roue : '+(t*2/(2*Math.PI)%200).toFixed(1)+' tours',x2,222,'#0e7490',12.5);
 A.texte(c,'suis les points rouges…',W/2,24,'#64748b',13,'center',700);
''')
