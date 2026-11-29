/* ---------- éléments propres au cours Le vélo, objet technique ---------- */
const CL={c:'#0e7490',f:'#155e75',fu:'#db2777',ft:'#1d4ed8',st:'#16a34a'};

/* ====== ANIM 1 : FONCTION → SOLUTION ====== */
const FTS=[['se propulser','la chaîne'],['freiner','les patins'],['se diriger','le guidon'],['porter le cycliste','le cadre']];
function picVelo(c,i,x,y,col){ c.save(); c.translate(x,y); c.strokeStyle=col; c.fillStyle=col; c.lineWidth=2.4; c.lineCap='round'; c.lineJoin='round';
 if(i===0){ c.beginPath(); c.arc(-8,0,8,0,7); c.arc(10,0,5,0,7); c.stroke(); c.setLineDash([3,2]); c.beginPath(); c.moveTo(-8,-8); c.lineTo(10,-5); c.moveTo(-8,8); c.lineTo(10,5); c.stroke(); c.setLineDash([]); }
 else if(i===1){ c.beginPath(); c.arc(0,0,11,-.9,.9); c.stroke(); c.fillRect(-14,-6,6,12); c.fillRect(8,-6,6,12); }
 else if(i===2){ c.beginPath(); c.moveTo(-14,-2); c.quadraticCurveTo(0,-10,14,-2); c.moveTo(0,-6); c.lineTo(0,10); c.stroke(); }
 else { c.beginPath(); c.moveTo(-12,8); c.lineTo(-2,8); c.lineTo(8,-6); c.lineTo(-6,-6); c.closePath(); c.moveTo(8,-6); c.lineTo(12,8); c.stroke(); }
 c.restore(); }
function scenePyr(c,W,H,t,nft,nst,prop){ X.fond(c,W,H,'#ecfeff','#ffffff');
 X.carte(c,210,24,400,54,CL.fu,true,16); G.texte(c,'FONCTION D’USAGE',410,44,CL.fu,12); G.texte(c,'se déplacer grâce à l’énergie musculaire',410,66,'#0f172a',15);
 const xs=[110,310,510,710];
 xs.forEach((x,i)=>{ const on=i<nft; c.strokeStyle=on?X.rgba(CL.ft,.6):'#e2e8f0'; c.lineWidth=2; c.beginPath(); c.moveTo(410,80); c.lineTo(x,138); c.stroke();
  X.carte(c,x-88,138,176,52,on?CL.ft:'#e2e8f0',false,14,on?'#fff':'#f8fafc'); if(on){ G.texte(c,FTS[i][0],x,170,CL.ft,14.5); }
  const on2=i<nst; c.strokeStyle=on2?X.rgba(CL.st,.6):'#e2e8f0'; c.beginPath(); c.moveTo(x,190); c.lineTo(x,232); c.stroke();
  const hl=prop>0&&i===1; X.carte(c,x-88,232,176,52,on2?(hl?'#ea580c':CL.st):'#e2e8f0',hl,14,on2?'#fff':'#f8fafc'); if(on2){ c.fillStyle=X.rgba(hl?'#ea580c':CL.st,.12); G.boite(c,x-80,240,36,36,10); c.fill(); picVelo(c,i,x-62,258,hl?'#ea580c':CL.st); G.texte(c,FTS[i][1],x+18,263,hl?'#ea580c':CL.st,14.5); } });
 G.texte(c,'FONCTIONS TECHNIQUES',30,128,CL.ft,11.5,'left'); G.texte(c,'SOLUTIONS TECHNIQUES',30,222,CL.st,11.5,'left');
 if(prop>0){ c.globalAlpha=prop; G.texte(c,'freiner =',200,330,'#ea580c',15,'right'); ['patins','disque','rétropédalage'].forEach((n,k)=>G.pastille(c,n,280+k*150,325,'#ea580c',13)); G.texte(c,'ou',355,330,'#64748b',13); G.texte(c,'ou',505,330,'#64748b',13); c.globalAlpha=1; } }
creerAnim('fonctions','cvFonctions','capFonctions','ptsFonctions',[
 {dur:3600,caption:'STRUCTURE — Tout part d’UNE phrase, la fonction d’usage : « se déplacer grâce à l’énergie musculaire ». Pour y arriver, l’objet doit savoir faire plusieurs choses : les FONCTIONS TECHNIQUES arrivent…',
  draw(c,p,W,H,t){ scenePyr(c,W,H,t,0,0,0); }},
 {dur:6400,caption:'ACTION — La fonction d’usage se DÉCOMPOSE : se propulser, freiner, se diriger, porter le cycliste. Puis chaque fonction reçoit sa SOLUTION technique : la chaîne, les patins, le guidon, le cadre.',
  draw(c,p,W,H,t){ scenePyr(c,W,H,t,Math.min(4,Math.floor(sous(p,0,.45)*4.99)),Math.min(4,Math.floor(sous(p,.5,.95)*4.99)),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Fonction d’usage → fonctions techniques → solutions techniques : cette pyramide décode N’IMPORTE QUEL objet. Et une même fonction accepte plusieurs solutions : freiner = patins OU disque OU rétropédalage !',
  draw(c,p,W,H,t){ scenePyr(c,W,H,t,4,4,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LA TRANSMISSION ====== */
function engrenage(c,x,y,r,n,a,col){ c.save(); c.translate(x,y); c.rotate(a); c.fillStyle=col; c.beginPath(); for(let k=0;k<n*2;k++){ const b=k*Math.PI/n, rr=k%2?r:r+5; c.lineTo(rr*Math.cos(b-.06),rr*Math.sin(b-.06)); c.lineTo(rr*Math.cos(b+.06),rr*Math.sin(b+.06)); } c.closePath(); c.fill();
 c.fillStyle='#f8fafc'; c.beginPath(); c.arc(0,0,r*.62,0,7); c.fill(); c.fillStyle=col; for(let k=0;k<5;k++){ c.save(); c.rotate(k*1.2566); G.boite(c,-3,-r*.62,6,r*.5,3); c.fill(); c.restore(); } c.beginPath(); c.arc(0,0,r*.2,0,7); c.fill();
 c.fillStyle='#dc2626'; c.beginPath(); c.arc(0,-r+5,5.5,0,7); c.fill(); c.restore(); }
function chaineVelo(c,x1,r1,x2,r2,y,dec){ const top=[[x1,y-r1-2],[x2,y-r2-2]], bot=[[x2,y+r2+2],[x1,y+r1+2]]; c.strokeStyle='#334155'; c.lineWidth=5; c.setLineDash([6,4]); c.lineDashOffset=-dec;
 c.beginPath(); c.moveTo(top[0][0],top[0][1]); c.lineTo(top[1][0],top[1][1]); c.arc(x2,y,r2+2,-Math.PI/2,Math.PI/2,true); c.lineTo(bot[1][0],bot[1][1]); c.arc(x1,y,r1+2,Math.PI/2,-Math.PI/2,true); c.stroke(); c.setLineDash([]); }
function sceneTransm(c,W,H,t,run,prop,p=0){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 if(prop>0){ // deux braquets
  [[0,'GRAND plateau + petit pignon','vite mais DUR (descente)',60,26,'#dc2626',-1],[1,'petit plateau + GRAND pignon','facile mais lent (côte)',38,48,CL.st,1]].forEach(([i,t1,t2,r1,r2,col,pente])=>{ const ox=i*410;
   X.carte(c,ox+16,20,378,320,col,false,18); const a=t*1.2; chaineVelo(c,ox+270,r1,ox+120,r2,150,a*r1); engrenage(c,ox+270,150,r1,Math.round(r1/1.5),a,'#475569'); engrenage(c,ox+120,150,r2,Math.round(r2/1.5),-0+a*r1/r2,'#64748b');
   G.texte(c,t1,ox+205,262,'#0f172a',14); G.texte(c,t2,ox+205,290,col,15);
   c.strokeStyle='#a8a29e'; c.lineWidth=5; c.beginPath(); c.moveTo(ox+120,322+pente*12); c.lineTo(ox+290,322-pente*12); c.stroke(); });
  c.globalAlpha=1; return; }
 const r1=72, r2=36, x1=560, x2=230, y=176, a=run?p*4*Math.PI:0;
 chaineVelo(c,x1,r1,x2,r2,y,a*r1); engrenage(c,x1,y,r1,40,a,'#475569'); engrenage(c,x2,y,r2,20,a*2,'#64748b');
 // manivelle + pédale
 c.strokeStyle='#1f2937'; c.lineWidth=8; c.lineCap='round'; const pa=a+Math.PI/2; c.beginPath(); c.moveTo(x1,y); c.lineTo(x1+64*Math.cos(pa),y+64*Math.sin(pa)); c.stroke(); c.fillStyle='#111827'; G.boite(c,x1+64*Math.cos(pa)-14,y+64*Math.sin(pa)-5,28,10,3); c.fill();
 G.pastille(c,'PÉDALIER · plateau 40 dents',x1,y-r1-36,'#475569',13); G.pastille(c,'PIGNON · 20 dents',x2,y-r2-62,'#64748b',13); G.texte(c,'CHAÎNE',395,y-r1+8,'#334155',13);
 const tours=run?a/(2*Math.PI):0; X.carte(c,250,300,320,58,CL.c,false,14); G.texte(c,'plateau : '+tours.toFixed(1)+' tour'+(tours>=2?'s':''),410,322,'#475569',14); G.texte(c,'pignon et roue : '+(tours*2).toFixed(1)+' tours',410,346,'#dc2626',15);
 if(run&&tours>1) G.pastille(c,'40 ÷ 20 = 2',730,320,'#dc2626',15); }
creerAnim('transmission','cvTransmission','capTransmission','ptsTransmission',[
 {dur:3600,caption:'STRUCTURE — La chaîne cinématique de la propulsion : le PÉDALIER (grand plateau, 40 dents), la CHAÎNE, et le PIGNON de la roue arrière (20 dents). Compte les dents : 40 contre 20…',
  draw(c,p,W,H,t){ sceneTransm(c,W,H,t,false,0); }},
 {dur:8000,caption:'ACTION — Pédale ! La chaîne TRANSMET le mouvement… et le TRANSFORME : suis les points rouges — quand le plateau fait UN tour, le petit pignon (et la roue !) en fait DEUX. 40 ÷ 20 = 2.',
  draw(c,p,W,H,t){ sceneTransm(c,W,H,t,true,0,p); }},
 {dur:6800,caption:'PROPRIÉTÉ — Le rapport plateau ÷ pignon règle tout : 40 ÷ 20 = la roue fait 2 tours par tour de pédale. Grand plateau + petit pignon = on va VITE mais c’est DUR (le braquet de descente). Petit plateau + grand pignon = facile mais lent (le braquet de côte). Changer de vitesse = changer ce rapport !',
  draw(c,p,W,H,t){ sceneTransm(c,W,H,t,true,1); }},
]);

/* ====== ANIM 3 : LE FREINAGE ====== */
function sceneFrein(c,W,H,t,q,prop){ X.fond(c,W,H,'#f8fafc','#ffffff'); const serre=q, us=prop;
 // vue d'ensemble : guidon, levier, câble, étrier sur la roue
 X.carte(c,16,20,430,340,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'LA CHAÎNE DU FREINAGE',231,20,CL.c,12);
 c.strokeStyle='#334155'; c.lineWidth=9; c.lineCap='round'; c.beginPath(); c.moveTo(50,90); c.lineTo(190,90); c.stroke(); c.fillStyle='#111827'; G.boite(c,40,82,50,16,8); c.fill();
 const la=.5-.38*serre; c.save(); c.translate(150,96); c.rotate(la); c.strokeStyle='#64748b'; c.lineWidth=6; c.beginPath(); c.moveTo(0,0); c.lineTo(-70,12); c.stroke(); c.restore(); G.texte(c,'LEVIER',130,140,'#334155',12.5);
 // roue
 const wy=262, wx=300, R=78, vit=1-serre*.85; c.strokeStyle='#1f2937'; c.lineWidth=9; c.beginPath(); c.arc(wx,wy,R,0,7); c.stroke(); c.strokeStyle='#94a3b8'; c.lineWidth=4; c.beginPath(); c.arc(wx,wy,R-8,0,7); c.stroke();
 c.strokeStyle='#cbd5e1'; c.lineWidth=1.2; const ra=t*4*vit; for(let k=0;k<16;k++){ const b=ra+k*Math.PI/8; c.beginPath(); c.moveTo(wx,wy); c.lineTo(wx+(R-10)*Math.cos(b),wy+(R-10)*Math.sin(b)); c.stroke(); }
 // câble
 c.strokeStyle=serre>0?'#ea580c':'#64748b'; c.lineWidth=3; c.beginPath(); c.moveTo(160,100); c.bezierCurveTo(230,110,300,120,wx,wy-R-26); c.stroke(); G.texte(c,'CÂBLE',250,108,'#334155',12.5);
 // étrier
 c.strokeStyle='#334155'; c.lineWidth=5; c.beginPath(); c.moveTo(wx-24,wy-R+14); c.lineTo(wx-14,wy-R-22); c.lineTo(wx+14,wy-R-22); c.lineTo(wx+24,wy-R+14); c.stroke(); G.texte(c,'ÉTRIER',wx+60,wy-R-14,'#334155',12.5);
 if(serre>.3) { G.halo(c,wx,wy-R,40,`rgba(239,68,68,${.4*serre})`); }
 // vue en coupe : jante + patins
 X.carte(c,466,20,338,340,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'VUE EN COUPE',635,20,CL.c,12);
 const cx=635, cy=190; c.fillStyle='#94a3b8'; c.beginPath(); c.moveTo(cx-18,cy-70); c.lineTo(cx+18,cy-70); c.lineTo(cx+12,cy+40); c.lineTo(cx-12,cy+40); c.closePath(); c.fill(); c.fillStyle='#1f2937'; c.beginPath(); c.ellipse(cx,cy-82,26,18,0,0,7); c.fill(); G.texte(c,'JANTE',cx,cy+66,'#475569',13); G.texte(c,'pneu',cx,cy-108,'#475569',12);
 const ecart=34-20*serre, ep=24*(1-.5*us);
 [-1,1].forEach(sd=>{ const px=cx+sd*(ecart+ep/2-4); if(serre>.3) G.halo(c,cx+sd*16,cy-30,34,`rgba(239,68,68,${.5*serre})`); c.fillStyle='#111827'; G.boite(c,px-ep/2,cy-62,ep,54,5); c.fill(); c.fillStyle='#64748b'; G.boite(c,px+sd*(ep/2)-4+(sd<0?-4:0),cy-44,8,18,2); c.fill(); if(serre>0) X.fl(c,cx+sd*(ecart+ep+34),cy-35,cx+sd*(ecart+ep+8),cy-35,'#ea580c',3,10); });
 G.texte(c,'PATIN',cx-90,cy+4,'#111827',12); G.texte(c,'PATIN',cx+90,cy+4,'#111827',12);
 if(serre>.4&&!us){ G.pastille(c,'friction → CHALEUR',cx,cy+110,'#dc2626',13); }
 X.jauge(c,40,334,160,10,vit,serre>.5?'#dc2626':'#16a34a','vitesse de la roue','');
 if(us>0){ c.globalAlpha=us; G.pastille(c,'les patins S’USENT : un frein s’entretient',cx,cy+108,'#b45309',12.5); c.strokeStyle='rgba(37,99,235,.7)'; c.lineWidth=1.6; for(let k=0;k<14;k++){ const x=480+(k*37)%300, y=40+((k*53+t*240)%300); c.beginPath(); c.moveTo(x,y); c.lineTo(x-3,y+10); c.stroke(); }
  G.pastille(c,'pluie : la jante glisse → frein à DISQUE',cx,cy+146,'#2563eb',12.5); c.globalAlpha=1; } }
creerAnim('freinage','cvFreinage','capFreinage','ptsFreinage',[
 {dur:5200,caption:'STRUCTURE — La chaîne du freinage : le LEVIER au guidon, le CÂBLE le long du cadre, l’ÉTRIER et ses deux PATINS. Regarde bien la vue en coupe à droite : les patins encadrent la JANTE (la partie métallique de la roue), un de chaque côté. Au repos, ils ne la touchent pas : la roue tourne librement.',
  draw(c,p,W,H,t){ sceneFrein(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — On serre le levier : le câble TIRE l’étrier, les deux patins viennent PINCER la jante par ses deux faces. La FRICTION freine la roue et transforme l’énergie du mouvement en CHALEUR : la jante et les patins chauffent vraiment !',
  draw(c,p,W,H,t){ sceneFrein(c,W,H,t,lisse(sous(p,.1,.6)),0); }},
 {dur:6800,caption:'PROPRIÉTÉ — Freiner par friction, ça marche… mais ça USE : les patins s’amincissent à chaque freinage et le câble se détend. Un frein s’ENTRETIENT ! Et sous la pluie, la jante mouillée glisse : d’où le frein à DISQUE, même fonction avec une nouvelle solution.',
  draw(c,p,W,H,t){ sceneFrein(c,W,H,t,0,lisse(sous(p,0,.4))); }},
]);
