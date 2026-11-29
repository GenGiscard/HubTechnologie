/* ---------- éléments propres au cours L'eau dans la ville ---------- */
const CE={eau:'#0284c7',claire:'#38bdf8',sale:'#92400e',c:'#0369a1'};
function melange(a,b,k){ const A=parseInt(a.slice(1),16),B=parseInt(b.slice(1),16); const r=(A>>16)+((B>>16)-(A>>16))*k, g=(A>>8&255)+((B>>8&255)-(A>>8&255))*k, bl=(A&255)+((B&255)-(A&255))*k; return `rgb(${r|0},${g|0},${bl|0})`; }
function ciel(c,W,H,t,nuit){ const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,melange('#bfe3ff','#0f172a',nuit)); g.addColorStop(1,melange('#f2f9ff','#334155',nuit)); c.fillStyle=g; c.fillRect(0,0,W,H);
 if(nuit<.5){ c.globalAlpha=1-nuit*2; G.soleil(c,740,56,22); G.nuages(c,W,t,44); c.globalAlpha=1; }
 if(nuit>0){ c.globalAlpha=nuit; c.fillStyle='#fef9c3'; c.beginPath(); c.arc(740,56,18,0,7); c.fill(); c.fillStyle=melange('#bfe3ff','#0f172a',nuit); c.beginPath(); c.arc(748,50,16,0,7); c.fill();
  c.fillStyle='#fff'; [[120,40],[300,70],[460,30],[620,90],[560,50]].forEach(([x,y],k)=>{ c.globalAlpha=nuit*(.5+.5*Math.sin(t*3+k)); c.fillRect(x,y,2,2); }); c.globalAlpha=1; } }

/* ====== ANIM 1 : LE CHÂTEAU D'EAU ====== */
const TUY=[[170,168],[170,186],[250,250],[330,322],[640,322],[640,180]];
function chateau(c,x0,y0,niv){ // y : pied de la tour
 c.save(); c.translate(x0,y0); c.scale(.78,.78); const x=0,y=0;
 c.fillStyle='rgba(0,0,0,.15)'; c.beginPath(); c.ellipse(x,y+2,40,6,0,0,7); c.fill();
 const gp=c.createLinearGradient(x-18,0,x+18,0); gp.addColorStop(0,'#94a3b8'); gp.addColorStop(.5,'#e2e8f0'); gp.addColorStop(1,'#94a3b8'); c.fillStyle=gp; c.beginPath(); c.moveTo(x-16,y); c.lineTo(x-10,y-80); c.lineTo(x+10,y-80); c.lineTo(x+16,y); c.fill();
 const gc=c.createLinearGradient(x-56,0,x+56,0); gc.addColorStop(0,'#cbd5e1'); gc.addColorStop(.5,'#f8fafc'); gc.addColorStop(1,'#94a3b8'); c.fillStyle=gc; c.beginPath(); c.moveTo(x-12,y-80); c.lineTo(x-56,y-120); c.lineTo(x-56,y-150); c.quadraticCurveTo(x,y-176,x+56,y-150); c.lineTo(x+56,y-120); c.lineTo(x+12,y-80); c.fill();
 // eau visible par une fenêtre
 c.fillStyle='#0f172a'; G.boite(c,x-40,y-146,80,26,6); c.fill(); const h=24*niv; const ge=c.createLinearGradient(0,y-122-h,0,y-122); ge.addColorStop(0,CE.claire); ge.addColorStop(1,CE.eau); c.fillStyle=ge; G.boite(c,x-38,y-122-h,76,h,4); c.fill(); c.restore(); }
function immeuble(c,x,y,w,h){ const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,'#fca5a5'); g.addColorStop(1,'#f87171'); c.fillStyle=g; c.fillRect(x,y,w,h); c.fillStyle='#7f1d1d'; c.fillRect(x-6,y-8,w+12,10);
 for(let r=0;r<3;r++) for(let k=0;k<3;k++){ c.fillStyle='#e0f2fe'; c.fillRect(x+14+k*38,y+16+r*48,22,26); } }
function robinet(c,x,y,debit,t){ c.fillStyle='#64748b'; G.boite(c,x,y-5,26,10,3); c.fill(); c.fillRect(x+20,y-5,6,16); c.fillStyle='#334155'; c.fillRect(x+6,y-12,10,7);
 if(debit>0){ c.strokeStyle=X.rgba(CE.claire,.9); c.lineWidth=4*debit; c.lineCap='round'; c.beginPath(); c.moveTo(x+23,y+12); c.lineTo(x+23+4*Math.sin(t*20),y+30); c.stroke(); } }
function sceneChateau(c,W,H,t,coule,nuit,prop){ ciel(c,W,H,t,nuit);
 // colline + sol + rivière
 c.fillStyle='#86efac'; c.beginPath(); c.moveTo(0,330); c.lineTo(0,200); c.quadraticCurveTo(170,120,340,330); c.closePath(); c.fill(); c.fillStyle='#bbf7d0'; c.fillRect(0,322,W,58); c.fillStyle='#a8a29e'; c.fillRect(0,330,W,50);
 // canalisation (enterrée)
 X.trace(c,TUY,'#475569',9); X.trace(c,TUY,'#94a3b8',5);
 [[640,290],[640,242],[640,194]].forEach(([x,y])=>X.trace(c,[[x,y],[700,y]],'#475569',6));
 immeuble(c,560,170,140,160); chateau(c,170,168,coule>0?.6+.4*(nuit>0?sous(nuit,0,1):1)*(nuit>0?1:.75):.75);
 [[700,290],[700,242],[700,194]].forEach(([x,y])=>robinet(c,x,y,coule,t));
 // cote 30 m
 c.strokeStyle='#334155'; c.lineWidth=1.4; c.setLineDash([3,3]); c.beginPath(); c.moveTo(222,36); c.lineTo(250,36); c.moveTo(250,168); c.lineTo(232,168); c.stroke(); c.setLineDash([]); X.fl(c,262,102,262,38,'#334155',2,9); X.fl(c,262,102,262,166,'#334155',2,9); G.texte(c,'30 m',272,104,'#334155',13,'left');
 if(coule>0){ X.flux(c,TUY,t*.35,9,CE.claire,4); [[[640,290],[700,290]],[[640,242],[700,242]],[[640,194],[700,194]]].forEach(pp=>X.flux(c,pp,t*.8,2,CE.claire,3.5));
  for(let k=0;k<3;k++){ const yy=74+((t*40+k*30)%50); X.fl(c,170,yy,170,yy+22,X.rgba('#1d4ed8',.8),3,9); } G.pastille(c,'GRAVITÉ',90,70,'#1d4ed8',13); }
 if(nuit>0){ c.globalAlpha=nuit; c.fillStyle='#38bdf8'; c.fillRect(0,352,330,28); c.fillStyle='#334155'; G.boite(c,280,300,44,30,6); c.fill(); G.texte(c,'pompe',302,320,'#fff',11);
  X.flux(c,[[300,352],[300,330],[250,250],[170,186]],t*.6,5,'#a5f3fc',3.5); G.pastille(c,'la nuit : on remplit',440,110,'#0f172a',13,'#fef9c3'); c.globalAlpha=1; }
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'1  PRESSION gratuite',420,190,'#1d4ed8',13); G.pastille(c,'2  RÉSERVE (pannes, pompiers)',420,236,'#0369a1',13); G.pastille(c,'3  REMPLISSAGE de nuit',420,282,'#0f172a',13); c.globalAlpha=1; } }
creerAnim('chateau','cvChateau','capChateau','ptsChateau',[
 {dur:3600,caption:'STRUCTURE — Sur la colline, le château d’eau et sa cuve perchée à 30 mètres. En bas, la ville et ses robinets. Entre les deux : des canalisations… et AUCUNE pompe permanente. Alors, qu’est-ce qui pousse l’eau ?',
  draw(c,p,W,H,t){ sceneChateau(c,W,H,t,0,0,0); }},
 {dur:7000,caption:'ACTION — La GRAVITÉ fait tout : l’eau de la cuve « appuie » sur toute la colonne, et cette pression pousse l’eau jusqu’aux robinets — même au 3ème étage. La nuit, des pompes remplissent la cuve quand l’électricité est moins chère.',
  draw(c,p,W,H,t){ sceneChateau(c,W,H,t,1,lisse(sous(p,.55,.8)),0); }},
 {dur:5600,caption:'PROPRIÉTÉ — Un château d’eau, c’est trois services en un : la PRESSION gratuite par gravité (plus la cuve est haute, plus elle est forte), une RÉSERVE pour les pannes et les pompiers, et le remplissage NOCTURNE malin. Voilà pourquoi presque chaque ville a sa tour !',
  draw(c,p,W,H,t){ sceneChateau(c,W,H,t,1,0,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LE GRAND CIRCUIT ====== */
const POSTES=[['rivière','riv'],['captage','pompe'],['potabilisation','flacon'],['château d’eau','tour'],['usages','robinet'],['égouts','egout'],['épuration','bulles']];
const ANG=POSTES.map((_,i)=>Math.PI*.5+i*2*Math.PI/7);
const posP=i=>[410+320*Math.cos(ANG[i]+Math.PI), 196+128*Math.sin(ANG[i]+Math.PI)];
function picEau(c,type,x,y,col){ c.save(); c.translate(x,y); c.strokeStyle=col; c.fillStyle=col; c.lineWidth=2.4; c.lineCap='round'; c.lineJoin='round';
 if(type==='riv'){ for(let k=0;k<3;k++){ c.beginPath(); c.moveTo(-12,-6+k*6); c.quadraticCurveTo(-6,-10+k*6,0,-6+k*6); c.quadraticCurveTo(6,-2+k*6,12,-6+k*6); c.stroke(); } }
 else if(type==='pompe'){ c.beginPath(); c.arc(-2,2,8,0,7); c.stroke(); c.beginPath(); c.moveTo(6,-2); c.lineTo(13,-2); c.moveTo(-2,-6); c.lineTo(-2,-13); c.stroke(); }
 else if(type==='flacon'){ c.beginPath(); c.moveTo(-4,-12); c.lineTo(-4,-3); c.lineTo(-11,10); c.lineTo(11,10); c.lineTo(4,-3); c.lineTo(4,-12); c.stroke(); c.beginPath(); c.moveTo(-8,5); c.lineTo(8,5); c.stroke(); }
 else if(type==='tour'){ c.beginPath(); c.moveTo(-3,12); c.lineTo(-2,-2); c.lineTo(-11,-6); c.lineTo(-11,-12); c.lineTo(11,-12); c.lineTo(11,-6); c.lineTo(2,-2); c.lineTo(3,12); c.stroke(); }
 else if(type==='robinet'){ c.beginPath(); c.moveTo(-12,-4); c.lineTo(6,-4); c.lineTo(6,4); c.moveTo(-3,-4); c.lineTo(-3,-10); c.moveTo(-8,-10); c.lineTo(2,-10); c.stroke(); c.beginPath(); c.arc(6,10,2.5,0,7); c.fill(); }
 else if(type==='egout'){ c.beginPath(); c.arc(0,0,11,0,7); c.stroke(); for(let k=-1;k<=1;k++){ c.beginPath(); c.moveTo(k*5,-8); c.lineTo(k*5,8); c.stroke(); } }
 else { [[-5,4,5],[5,-3,4],[2,8,3],[-4,-7,3]].forEach(([a,b,r])=>{ c.beginPath(); c.arc(a,b,r,0,7); c.stroke(); }); }
 c.restore(); }
function couleurGoutte(f){ const k=f*7; return k<4?CE.claire:(k<6?'#a16207':CE.claire); }
function sceneCircuit(c,W,H,t,f,hl){ X.fond(c,W,H,'#ecfeff','#ffffff');
 c.strokeStyle='#bae6fd'; c.lineWidth=14; c.beginPath(); c.ellipse(410,196,320,128,0,0,7); c.stroke();
 // sens de parcours
 for(let k=0;k<7;k++){ const a=ANG[k]+Math.PI+Math.PI/7; const x=410+320*Math.cos(a), y=196+128*Math.sin(a), tx=-320*Math.sin(a), ty=128*Math.cos(a), n=Math.hypot(tx,ty); X.fl(c,x-tx/n*9,y-ty/n*9,x+tx/n*9,y+ty/n*9,'#7dd3fc',3,9); }
 POSTES.forEach((P,i)=>{ const [x,y]=posP(i), act=f>=0&&Math.floor(f*7+.001)%7===i, trait=hl&&(i===2||i===6), col=trait?'#ea580c':(i>=4&&i<=5?'#a16207':CE.c);
  X.carte(c,x-70,y-24,140,48,col,act||trait,14); c.fillStyle=X.rgba(col,.12); G.boite(c,x-64,y-17,34,34,10); c.fill(); picEau(c,P[1],x-47,y,col); G.texte(c,P[0],x+17,y+5,col,12.5); });
 if(f>=0){ const a=ANG[0]+Math.PI+f*2*Math.PI; const x=410+320*Math.cos(a), y=196+128*Math.sin(a); const col=couleurGoutte(f); G.halo(c,x,y,26,X.rgba(col==='#a16207'?'#a16207':'#38bdf8',.5)); goutteE(c,x,y,10,col); }
 if(hl){ G.pastille(c,'traitement 1 : rendre POTABLE',410,166,'#ea580c',13); G.pastille(c,'traitement 2 : ÉPURER',410,210,'#ea580c',13); G.texte(c,'une BOUCLE',410,252,CE.c,18); }
 else G.texte(c,f>=0&&f*7>=4&&f*7<6?'eau USÉE':'eau propre',410,204,f>=0&&f*7>=4&&f*7<6?'#a16207':CE.c,18); }
function goutteE(c,x,y,r,col){ c.fillStyle=col; c.beginPath(); c.moveTo(x,y-r*1.7); c.bezierCurveTo(x+r,y-r*.5,x+r,y,x+r,y); c.arc(x,y,r,0,Math.PI); c.bezierCurveTo(x-r,y,x-r,y-r*.5,x,y-r*1.7); c.fill(); c.fillStyle='rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(x-r*.35,y-r*.1,r*.18,r*.32,.3,0,7); c.fill(); }
creerAnim('circuit','cvCircuit','capCircuit','ptsCircuit',[
 {dur:3600,caption:'STRUCTURE — Le circuit complet en sept postes : la rivière, le captage, l’usine de potabilisation, le château d’eau, tes usages (douche, cuisine…), les égouts, la station d’épuration… et retour à la rivière.',
  draw(c,p,W,H,t){ sceneCircuit(c,W,H,t,-1,false); }},
 {dur:9000,caption:'ACTION — Suis la goutte : captée, rendue POTABLE, stockée en hauteur, distribuée sous pression… utilisée (elle devient EAU USÉE), collectée par les égouts, NETTOYÉE par l’épuration, et rendue à la rivière. La boucle est bouclée.',
  draw(c,p,W,H,t){ sceneCircuit(c,W,H,t,p*.999,false); }},
 {dur:5600,caption:'PROPRIÉTÉ — L’eau de la ville tourne en BOUCLE : on l’emprunte à la nature, on la traite deux fois (potabilisation à l’aller, épuration au retour) et on la rend. Chaque geste d’économie soulage TOUTE la chaîne — pompes, usines, énergie comprises.',
  draw(c,p,W,H,t){ sceneCircuit(c,W,H,t,-1,true); }},
]);

/* ====== ANIM 3 : LA STATION D'ÉPURATION ====== */
const BAS=[[60,'DÉGRILLAGE'],[310,'DÉCANTATION'],[560,'BIOLOGIQUE']];
function bassin(c,x,y,w,h,col){ c.fillStyle='#64748b'; G.boite(c,x-8,y,w+16,h+10,8); c.fill(); c.fillStyle=col; c.fillRect(x,y+16,w,h-6);
 c.strokeStyle='rgba(255,255,255,.35)'; c.lineWidth=2; for(let k=0;k<3;k++){ c.beginPath(); c.moveTo(x+20+k*60,y+26); c.lineTo(x+46+k*60,y+26); c.stroke(); } }
function sceneEpuration(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff'); const y=130, w=200, h=170;
 const cols=[melange('#78350f','#a16207',q),melange('#a16207','#ca8a04',q*.8),melange('#ca8a04','#38bdf8',q)];
 // tuyaux
 X.trace(c,[[0,y+50],[60,y+50]],'#475569',12); X.trace(c,[[260,y+60],[310,y+60]],'#475569',12); X.trace(c,[[510,y+60],[560,y+60]],'#475569',12); X.trace(c,[[760,y+60],[820,y+60]],'#475569',12);
 BAS.forEach(([x,n],i)=>{ bassin(c,x,y,w,h,cols[i]); G.pastille(c,n,x+w/2,y-26,CE.c,13); X.puce(c,x+14,y-26,String(i+1),CE.c,11); });
 // 1 : grille + déchets retenus
 c.strokeStyle='#1f2937'; c.lineWidth=4; for(let k=0;k<6;k++){ c.beginPath(); c.moveTo(150+k*12,y+12); c.lineTo(150+k*12,y+h); c.stroke(); }
 const nd=Math.floor(q*6); for(let k=0;k<nd;k++){ c.fillStyle=['#f8fafc','#e5e7eb','#60a5fa'][k%3]; c.save(); c.translate(140,y+40+k*22); c.rotate(.3*Math.sin(k)); G.boite(c,-14,-7,26,14,3); c.fill(); c.restore(); }
 if(q>0) X.flux(c,[[0,y+50],[150,y+70]],t*.6,4,'#78350f',4);
 // 2 : boues qui se déposent
 const hb=10+40*q; c.fillStyle='#57300d'; c.beginPath(); c.moveTo(310,y+h+4); c.lineTo(310,y+h+4-hb); for(let x=310;x<=510;x+=20) c.lineTo(x,y+h+4-hb-4*Math.sin(x/15+t)); c.lineTo(510,y+h+4); c.fill();
 if(q>0){ for(let k=0;k<8;k++){ const yy=y+30+((t*30+k*19)%(h-hb-30)); c.fillStyle='#57300d'; c.beginPath(); c.arc(330+k*23,yy,3,0,7); c.fill(); } }
 G.texte(c,'boues',410,y+h-6,'#fde68a',12);
 // 3 : bactéries + bulles d'air
 for(let k=0;k<14;k++){ const bx=580+(k*37)%170, by=y+40+(k*53)%110; c.fillStyle='#16a34a'; c.save(); c.translate(bx+3*Math.sin(t*3+k),by+3*Math.cos(t*2+k)); c.rotate(k); G.boite(c,-7,-3.5,14,7,3.5); c.fill(); c.restore(); }
 for(let k=0;k<9;k++){ const yy=y+h-((t*60+k*23)%(h-20)); c.strokeStyle='rgba(255,255,255,.8)'; c.lineWidth=1.5; c.beginPath(); c.arc(590+k*20,yy,3.5,0,7); c.stroke(); }
 G.texte(c,'bactéries',660,y+h-6,'#dcfce7',12);
 if(q>0) X.flux(c,[[760,y+60],[820,y+60]],t*.6,2,cols[2],4);
 G.texte(c,'eau sale',6,y+34,'#78350f',13,'left'); G.texte(c,'rivière',814,y+44,CE.c,13,'right');
 if(prop>0){ c.globalAlpha=prop; X.verdict(c,600,340,true,13); G.texte(c,'assez propre pour la rivière',620,345,'#16a34a',14,'left'); X.verdict(c,600,366,false,13); G.texte(c,'mais PAS potable',620,371,'#dc2626',14,'left');
  c.save(); c.translate(140,348); c.fillStyle='#f1f5f9'; G.boite(c,-26,-14,52,28,5); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.stroke(); c.strokeStyle='#dc2626'; c.lineWidth=4; c.beginPath(); c.moveTo(-30,-18); c.lineTo(30,18); c.stroke(); c.restore();
  G.texte(c,'lingettes : la poubelle, pas les toilettes',182,353,'#dc2626',14,'left'); c.globalAlpha=1; } }
creerAnim('epuration','cvEpuration','capEpuration','ptsEpuration',[
 {dur:3600,caption:'STRUCTURE — Trois bassins en enfilade : le DÉGRILLAGE (des grilles qui arrêtent lingettes et déchets), la DÉCANTATION (l’eau se repose, les boues coulent au fond) et le bassin BIOLOGIQUE, plein de milliards de bactéries affamées.',
  draw(c,p,W,H,t){ sceneEpuration(c,W,H,t,0,0); }},
 {dur:7000,caption:'ACTION — L’eau sale traverse : les grilles retiennent les gros déchets, la décantation dépose les boues au fond, puis les BACTÉRIES « mangent » la pollution dissoute. Regarde la couleur s’éclaircir bassin après bassin !',
  draw(c,p,W,H,t){ sceneEpuration(c,W,H,t,lisse(p),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — En sortie, l’eau est assez propre pour la RIVIÈRE… mais PAS potable ! Et retiens le détail qui fâche : les LINGETTES ne se dissolvent jamais — elles bouchent pompes et grilles et coûtent des fortunes aux communes. La poubelle, pas les toilettes !',
  draw(c,p,W,H,t){ sceneEpuration(c,W,H,t,1,lisse(sous(p,0,.4))); }},
]);
