/* ---------- éléments propres au cours Design & ergonomie ---------- */
const CD={c:'#be185d',ok:'#16a34a',ko:'#dc2626',peau:'#f2c7a5',peauF:'#d9a07a'};
function panneau(c,x,y,w,h,titre,col){ X.carte(c,x,y,w,h,'#e2e8f0',false,20,'rgba(255,255,255,.92)'); G.pastille(c,titre,x+w/2,y,col,13); }

/* ====== ANIM 1 : LA POIGNÉE & LA MAIN ====== */
function tournevis(c,cx,galbe){
 // lame
 const gl=c.createLinearGradient(cx-6,0,cx+6,0); gl.addColorStop(0,'#64748b'); gl.addColorStop(.5,'#e2e8f0'); gl.addColorStop(1,'#64748b'); c.fillStyle=gl; c.fillRect(cx-5,62,10,92);
 c.beginPath(); c.moveTo(cx-5,62); c.lineTo(cx-8,52); c.lineTo(cx+8,52); c.lineTo(cx+5,62); c.fill(); c.fillStyle='#334155'; c.fillRect(cx-8,50,16,3);
 // manche
 c.save(); c.beginPath();
 if(galbe){ c.moveTo(cx-16,150); c.bezierCurveTo(cx-40,176,cx-22,214,cx-36,252); c.quadraticCurveTo(cx,280,cx+36,252); c.bezierCurveTo(cx+22,214,cx+40,176,cx+16,150); c.closePath();
  const g=c.createLinearGradient(cx-40,0,cx+40,0); g.addColorStop(0,'#9d174d'); g.addColorStop(.45,'#f472b6'); g.addColorStop(1,'#9d174d'); c.fillStyle=g; c.fill(); c.clip();
  c.fillStyle='rgba(15,23,42,.35)'; for(let k=0;k<5;k++) G.boite(c,cx-40,176+k*16,80,5,2.5), c.fill(); }
 else { G.boite(c,cx-18,150,36,112,4); const g=c.createLinearGradient(cx-18,0,cx+18,0); g.addColorStop(0,'#a16207'); g.addColorStop(.2,'#facc15'); g.addColorStop(.5,'#fde68a'); g.addColorStop(.8,'#facc15'); g.addColorStop(1,'#a16207'); c.fillStyle=g; c.fill();
  c.strokeStyle='rgba(120,53,15,.5)'; c.lineWidth=1.5; [-9,0,9].forEach(d=>{ c.beginPath(); c.moveTo(cx+d,152); c.lineTo(cx+d,260); c.stroke(); }); }
 c.restore(); }
function mainSerre(c,cx,galbe,a){ if(a<=0) return; c.save(); c.globalAlpha=a*.92;
 for(let k=0;k<4;k++){ const y=166+k*24, w=galbe?(k===1||k===2?84:76):70; const g=c.createLinearGradient(cx-w/2,0,cx+w/2,0); g.addColorStop(0,CD.peauF); g.addColorStop(.5,CD.peau); g.addColorStop(1,CD.peauF); c.fillStyle=g; G.boite(c,cx-w/2,y,w,21,10.5); c.fill(); c.strokeStyle='rgba(154,52,18,.35)'; c.lineWidth=1.2; c.stroke(); }
 c.fillStyle=CD.peau; c.beginPath(); c.ellipse(cx+(galbe?40:36),206,13,44,.08,0,7); c.fill(); c.strokeStyle='rgba(154,52,18,.35)'; c.stroke(); c.restore(); }
function pression(c,cx,galbe,a,t){ if(a<=0) return;
 if(!galbe){ [[-35,178],[35,202],[-35,226],[35,250]].forEach(([dx,y],k)=>{ const r=8+2.5*Math.sin(t*6+k); G.halo(c,cx+dx,y,r*2.6,'rgba(220,38,38,.45)'); c.fillStyle=CD.ko; c.beginPath(); c.arc(cx+dx,y,r*a,0,7); c.fill(); }); }
 else { for(let k=0;k<4;k++) for(let j=-2;j<=2;j++){ c.fillStyle=X.rgba(CD.ok,.85*a); c.beginPath(); c.arc(cx+j*15,176+k*24,4.5,0,7); c.fill(); } } }
function scenePoignee(c,W,H,t,qs,qp,prop){ X.fond(c,W,H,'#fdf2f8','#ffffff');
 panneau(c,40,26,350,326,'MANCHE DROIT','#a16207'); panneau(c,430,26,350,326,'MANCHE GALBÉ',CD.c);
 tournevis(c,215,false); tournevis(c,605,true); mainSerre(c,215,false,qs); mainSerre(c,605,true,qs); pression(c,215,false,qp,t); pression(c,605,true,qp,t);
 if(qp>0){ c.globalAlpha=qp; X.jauge(c,110,318,210,12,.92,CD.ko,'pression concentrée','aïe'); X.jauge(c,500,318,210,12,.35,CD.ok,'pression répartie','confort'); c.globalAlpha=1; }
 if(prop>0){ c.globalAlpha=prop; c.strokeStyle=CD.c; c.lineWidth=2.5; c.setLineDash([6,5]); c.beginPath(); c.moveTo(577,150); c.bezierCurveTo(553,176,571,214,557,254); c.stroke(); c.setLineDash([]);
  G.pastille(c,'la forme suit la main',700,120,CD.c,13); X.fl(c,650,134,572,172,CD.c,2.4); G.pastille(c,'ERGONOMIE',410,190,CD.c,15); c.globalAlpha=1; } }
creerAnim('main','cvMain','capMain','ptsMain',[
 {dur:3200,caption:'STRUCTURE — Deux tournevis, même lame, même fonction. À gauche : manche cylindrique tout droit. À droite : manche GALBÉ, dessiné à partir de la forme d’une main fermée.',
  draw(c,p,W,H,t){ scenePoignee(c,W,H,t,0,0,0); }},
 {dur:5200,caption:'ACTION — Les mains serrent fort pour visser. À gauche : la pression se CONCENTRE sur les arêtes (points rouges = ça fait mal). À droite : la pression se RÉPARTIT sur toute la paume (points verts).',
  draw(c,p,W,H,t){ scenePoignee(c,W,H,t,lisse(sous(p,0,.35)),lisse(sous(p,.4,.8)),0); }},
 {dur:4800,caption:'PROPRIÉTÉ — L’ERGONOMIE : partir du CORPS humain (la main, ses dimensions, ses points sensibles) pour dessiner l’objet. Même fonction, même prix… mais l’un abîme la main et l’autre non !',
  draw(c,p,W,H,t){ scenePoignee(c,W,H,t,1,1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LA CHAISE & LE DOS ====== */
// élève assis, vu de profil. sol : y du sol ; hs : hauteur d'assise ; v : voûte du dos (0 droit → 1 voûté)
function eleveAssis(c,x,sol,hs,v,col){ const ys=sol-hs, genou=[x+70,ys-6], hanche=[x,ys-8];
 // chaise
 c.strokeStyle='#475569'; c.lineWidth=6; c.lineCap='round'; c.beginPath(); c.moveTo(x-30,ys); c.lineTo(x+60,ys); c.moveTo(x-26,ys); c.lineTo(x-26,sol); c.moveTo(x+56,ys); c.lineTo(x+56,sol); c.moveTo(x-30,ys); c.lineTo(x-34,ys-96); c.stroke();
 c.fillStyle='#94a3b8'; G.boite(c,x-34,ys-8,96,9,4); c.fill();
 // jambes
 const libre=sol-(genou[1]+6)>125; const pied=libre?[genou[0]+16,genou[1]+92]:[genou[0]+4,sol-4];
 c.strokeStyle='#1e3a8a'; c.lineWidth=17; c.beginPath(); c.moveTo(hanche[0],hanche[1]); c.lineTo(genou[0],genou[1]); c.lineTo(pied[0],pied[1]); c.stroke();
 c.fillStyle='#111827'; G.boite(c,pied[0]-6,pied[1]-5,30,11,5); c.fill();
 // dos (droit ou voûté)
 const ep=[hanche[0]-6+v*34,hanche[1]-108+v*16], ctrl=[hanche[0]-26-v*30,hanche[1]-50];
 c.strokeStyle=col; c.lineWidth=24; c.beginPath(); c.moveTo(hanche[0],hanche[1]); c.quadraticCurveTo(ctrl[0],ctrl[1],ep[0],ep[1]); c.stroke();
 // bras posé vers l'avant
 c.strokeStyle=col; c.lineWidth=11; c.beginPath(); c.moveTo(ep[0]+4,ep[1]+10); c.lineTo(ep[0]+34,ep[1]+52); c.lineTo(ep[0]+76,ep[1]+50); c.stroke();
 // tête
 const tx=ep[0]+10+v*14, ty=ep[1]-26+v*8; c.fillStyle=CD.peau; c.beginPath(); c.arc(tx,ty,19,0,7); c.fill(); c.fillStyle='#3f2a1d'; c.beginPath(); c.arc(tx-3,ty-4,19,Math.PI*.9,Math.PI*1.9); c.fill();
 return {hanche,genou,pied,ep,ctrl,libre,ys}; }
function sceneChaise(c,W,H,t,v,hor,prop){ X.fond(c,W,H,'#f8fafc','#ffffff'); const sol=350; c.fillStyle='#e7e5e4'; c.fillRect(0,sol,W,H-sol); c.fillStyle='#d6d3d1'; c.fillRect(0,sol,W,3);
 panneau(c,30,24,360,316,'TROP HAUTE',CD.ko); panneau(c,430,24,360,316,'BONNE HAUTEUR',CD.ok);
 const A=eleveAssis(c,170,sol,150,v,'#f97316'), B=eleveAssis(c,570,sol,112,0,'#22c55e');
 if(A.libre){ c.strokeStyle=CD.ko; c.lineWidth=2; c.setLineDash([4,4]); c.beginPath(); c.moveTo(A.pied[0]+8,A.pied[1]+8); c.lineTo(A.pied[0]+8,sol); c.stroke(); c.setLineDash([]); G.texte(c,'pieds dans le vide',A.pied[0]+12,sol-6,CD.ko,12,'left'); }
 if(v>.2){ c.strokeStyle=X.rgba(CD.ko,.9); c.lineWidth=3; c.setLineDash([6,4]); c.beginPath(); c.moveTo(A.hanche[0]-22,A.hanche[1]); c.quadraticCurveTo(A.ctrl[0]-22,A.ctrl[1],A.ep[0]-20,A.ep[1]); c.stroke(); c.setLineDash([]); G.texte(c,'dos voûté',80,120,CD.ko,13); }
 c.strokeStyle=X.rgba(CD.ok,.9); c.lineWidth=3; c.setLineDash([6,4]); c.beginPath(); c.moveTo(B.hanche[0]-22,B.hanche[1]); c.quadraticCurveTo(B.ctrl[0]-22,B.ctrl[1],B.ep[0]-20,B.ep[1]); c.stroke(); c.setLineDash([]);
 if(hor>=0) X.horloge(c,410,70,24,hor);
 if(prop>0){ c.globalAlpha=prop; const x=680, y1=B.ys, y2=sol; X.fl(c,x,(y1+y2)/2,x,y1,CD.c,2.4,10); X.fl(c,x,(y1+y2)/2,x,y2,CD.c,2.4,10); c.strokeStyle=CD.c; c.lineWidth=1.4; c.setLineDash([3,3]); c.beginPath(); c.moveTo(B.genou[0],y1); c.lineTo(x+8,y1); c.stroke(); c.setLineDash([]);
  G.texte(c,'assise ≈ creux',x+8,y1+36,CD.c,12.5,'left'); G.texte(c,'du genou',x+8,y1+52,CD.c,12.5,'left'); G.pastille(c,'≈ 27 % de ta taille',700,110,CD.c,13); c.globalAlpha=1; } }
creerAnim('chaise','cvChaise','capChaise','ptsChaise',[
 {dur:3200,caption:'STRUCTURE — Même élève, deux chaises. À gauche : chaise TROP HAUTE (les pieds pendent). À droite : chaise à la BONNE hauteur — celle du creux du genou.',
  draw(c,p,W,H,t){ sceneChaise(c,W,H,t,0,-1,0); }},
 {dur:5200,caption:'ACTION — Une heure de cours passe… À gauche, les pieds pendent, le dos se VOÛTE pour compenser (courbe rouge). À droite : pieds au sol, dos DROIT, aucun effort.',
  draw(c,p,W,H,t){ sceneChaise(c,W,H,t,lisse(p),p,0); }},
 {dur:5200,caption:'PROPRIÉTÉ — L’ergonomie se CHIFFRE : hauteur d’assise ≈ hauteur du creux du genou (environ 27 % de ta taille). C’est pour ça que les chaises de maternelle et celles du collège n’ont pas la même taille !',
  draw(c,p,W,H,t){ sceneChaise(c,W,H,t,1,-1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 3 : LA PORTE DE NORMAN ====== */
// porte de face ; ouv : 0 fermée → 1 ouverte (vue en perspective) ; sec : secousse
function porte(c,x,y,w,h,type,ouv,sec){ const dx=sec?Math.sin(sec*40)*3:0;
 c.fillStyle='#334155'; G.boite(c,x-10,y-10,w+20,h+10,6); c.fill(); c.fillStyle='#0f172a'; c.fillRect(x,y,w,h);
 const g=c.createLinearGradient(0,y,0,y+h); g.addColorStop(0,'#fef3c7'); g.addColorStop(1,'#fde68a'); c.fillStyle=g; c.fillRect(x+4,y+4,w-8,h-4);
 const pw=w*(1-.72*ouv), skew=26*ouv; c.save(); c.translate(dx,0);
 const gp=c.createLinearGradient(x,0,x+pw,0); gp.addColorStop(0,'#38bdf8'); gp.addColorStop(1,'#0284c7'); c.fillStyle=gp; c.beginPath(); c.moveTo(x,y); c.lineTo(x+pw,y+skew); c.lineTo(x+pw,y+h-skew*.4); c.lineTo(x,y+h); c.closePath(); c.fill();
 c.fillStyle='rgba(255,255,255,.35)'; c.beginPath(); c.moveTo(x+pw*.18,y+28+skew*.2); c.lineTo(x+pw*.82,y+28+skew*.8); c.lineTo(x+pw*.82,y+h*.45); c.lineTo(x+pw*.18,y+h*.45); c.closePath(); c.fill();
 if(ouv<.5){ const hx=x+pw-30, hy=y+h*.55;
  if(type==='poignee'){ c.strokeStyle='#cbd5e1'; c.lineWidth=9; c.lineCap='round'; c.beginPath(); c.moveTo(hx,hy-34); c.lineTo(hx,hy+34); c.stroke(); c.strokeStyle='#64748b'; c.lineWidth=4; c.beginPath(); c.moveTo(hx-10,hy-30); c.lineTo(hx,hy-30); c.moveTo(hx-10,hy+30); c.lineTo(hx,hy+30); c.stroke(); }
  else { const gm=c.createLinearGradient(hx-22,0,hx+10,0); gm.addColorStop(0,'#e2e8f0'); gm.addColorStop(1,'#94a3b8'); c.fillStyle=gm; G.boite(c,hx-22,hy-40,32,80,5); c.fill(); c.strokeStyle='#64748b'; c.lineWidth=1.5; c.stroke(); } }
 c.restore(); return [x+w-30,y+h*.55]; }
function eleveDos(c,x,y,a){ c.save(); c.globalAlpha=a; c.fillStyle='#7c3aed'; c.beginPath(); c.moveTo(x-26,y); c.quadraticCurveTo(x-28,y-56,x,y-58); c.quadraticCurveTo(x+28,y-56,x+26,y); c.fill(); c.fillStyle='#3f2a1d'; c.beginPath(); c.arc(x,y-76,18,0,7); c.fill(); c.restore(); }
function scenePorte(c,W,H,t,qa,prop){ X.fond(c,W,H,'#f1f5f9','#ffffff'); c.fillStyle='#e2e8f0'; c.fillRect(0,330,W,50);
 const bloq=qa>0?sous(qa,.2,.6):0, ouv=qa>0?lisse(sous(qa,.25,.7)):0;
 const P1=porte(c,130,70,170,260,'poignee',0,bloq>0&&bloq<1?bloq:0), P2=porte(c,520,70,170,260,'plaque',ouv,0);
 if(qa>0){ const av=lisse(sous(qa,0,.25)); eleveDos(c,215,380-av*16,1); eleveDos(c,605,380-av*16,1);
  X.fl(c,170,P1[1]-60,P1[0]-14,P1[1]-60,CD.c,4,15); G.texte(c,'POUSSE',150,P1[1]-70,CD.c,13,'left');
  X.fl(c,560,P2[1]-60,640,P2[1]-60,CD.c,4,15); G.texte(c,'POUSSE',540,P2[1]-70,CD.c,13,'left');
  if(qa>.6){ X.verdict(c,300,90,false,20); G.pastille(c,'bloqué : elle se tirait !',215,48,CD.ko,13); X.verdict(c,690,90,true,20); G.pastille(c,'ouvert du premier coup',605,48,CD.ok,13); } }
 if(prop>0){ c.globalAlpha=prop; X.bulle(c,P1[0]+80,150,120,34,'tire-moi',CD.c,15); X.bulle(c,750,150,130,34,'pousse-moi',CD.c,15); G.pastille(c,'LE SIGNAL',410,200,CD.c,15); c.globalAlpha=1; } }
creerAnim('porte','cvPorte','capPorte','ptsPorte',[
 {dur:3200,caption:'STRUCTURE — Deux portes du collège. À gauche : une POIGNÉE à saisir. À droite : une PLAQUE métallique lisse. Aucun mode d’emploi affiché… et pourtant, tout est déjà dit.',
  draw(c,p,W,H,t){ scenePorte(c,W,H,t,0,0); }},
 {dur:5400,caption:'ACTION — Un élève pressé POUSSE la porte à poignée : bloqué (elle se tirait !). Sur la plaque, impossible de se tromper : on ne peut QUE pousser… et ça s’ouvre du premier coup.',
  draw(c,p,W,H,t){ scenePorte(c,W,H,t,p,0); }},
 {dur:5200,caption:'PROPRIÉTÉ — Le SIGNAL : une poignée dit « tire-moi », une plaque dit « pousse-moi ». Quand tout le monde se trompe sur un objet, c’est le DESIGN qui est mauvais — pas les gens. Un bon objet se comprend sans notice.',
  draw(c,p,W,H,t){ scenePorte(c,W,H,t,0,lisse(sous(p,0,.4))); }},
]);
