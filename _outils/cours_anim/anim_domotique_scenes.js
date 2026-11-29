/* ---------- éléments propres au cours La domotique ---------- */
const CQ={c:'#0d9488',f:'#115e59',info:'#2563eb',nrj:'#ea580c',ok:'#16a34a',ko:'#dc2626'};
function blocChaine(c,x,y,w,h,titre,col,actif,sous_){ X.carte(c,x,y,w,h,col,actif,14); c.fillStyle=X.rgba(col,actif?.16:.07); G.boite(c,x+3,y+3,w-6,h-6,12); c.fill(); G.texte(c,titre,x+w/2,y+(sous_?24:h/2+5),col,13.5); if(sous_) G.texte(c,sous_,x+w/2,y+44,'#64748b',11.5); }
function ampoule(c,x,y,on){ if(on) G.halo(c,x,y,70,'rgba(253,224,71,.7)'); c.fillStyle=on?'#fde047':'#e5e7eb'; c.beginPath(); c.arc(x,y,16,0,7); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#64748b'; c.fillRect(x-7,y-28,14,12); c.strokeStyle='#334155'; c.beginPath(); c.moveTo(x,y-28); c.lineTo(x,y-50); c.stroke(); }
function carteMicro(c,x,y,actif,t){ c.fillStyle='#0f766e'; G.boite(c,x-46,y-30,92,60,6); c.fill(); c.fillStyle='#111827'; G.boite(c,x-16,y-14,32,28,3); c.fill(); c.fillStyle='#fbbf24'; for(let k=0;k<8;k++){ c.fillRect(x-40+k*10,y-30,4,6); c.fillRect(x-40+k*10,y+24,4,6); }
 c.fillStyle=actif&&Math.sin(t*14)>0?'#4ade80':'#14532d'; c.beginPath(); c.arc(x+34,y-16,4,0,7); c.fill(); }
function capteurPIR(c,x,y,on,t){ c.fillStyle='#f8fafc'; G.boite(c,x-18,y-14,36,28,8); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#e0e7ff'; c.beginPath(); c.arc(x,y+2,9,Math.PI,0); c.fill();
 if(on) for(let k=1;k<=3;k++){ c.strokeStyle=X.rgba(CQ.info,.8-.2*k+.1*Math.sin(t*8-k)); c.lineWidth=2.5; c.beginPath(); c.arc(x,y+6,k*12,.3,Math.PI-.3); c.stroke(); } }

/* ====== ANIM 1 : LA CHAÎNE D'INFORMATION ====== */
function sceneInfo(c,W,H,t,etape){ X.fond(c,W,H,'#f0fdfa','#ffffff');
 const B=[['ACQUÉRIR','le capteur',60],['TRAITER','le programme',320],['COMMUNIQUER','l’ordre',580]];
 B.forEach(([n,s,x],i)=>{ blocChaine(c,x,22,180,56,n,CQ.info,etape===i+1||etape===4,s); if(i<2) G.fleche(c,x+184,50,x+256,50,'#93c5fd',5); });
 // couloir
 c.fillStyle='#f1f5f9'; c.fillRect(30,110,760,230); c.fillStyle='#e2e8f0'; c.fillRect(30,300,760,40);
 const det=etape>=1; capteurPIR(c,150,130,det,t); G.texte(c,'capteur de présence',150,170,'#475569',12);
 carteMicro(c,410,200,etape>=2,t); G.texte(c,'carte programmable',410,250,'#475569',12); if(etape>=2){ c.fillStyle='#0f172a'; G.boite(c,330,120,160,30,8); c.fill(); G.texte(c,'SI présence ALORS allumer',410,140,'#a7f3d0',11.5); }
 ampoule(c,670,190,etape>=3); G.texte(c,'lampe (actionneur)',670,236,'#475569',12);
 // fils de signal
 X.trace(c,[[168,140],[250,140],[250,200],[364,200]],'#bfdbfe',3,[5,4]); X.trace(c,[[456,200],[670,200],[670,206]],'#bfdbfe',3,[5,4]);
 if(etape===1||etape===2) X.flux(c,[[168,140],[250,140],[250,200],[364,200]],t*.8,3,CQ.info,4);
 if(etape>=3&&etape<4) X.flux(c,[[456,200],[640,200]],t*.8,3,CQ.info,4);
 // personnage qui passe
 if(etape>=1){ const px=etape===1?100+((t*60)%120):200; X.perso(c,px,300,.9,'#7c3aed'); }
 if(etape===4){ G.pastille(c,'des SIGNAUX, pas de l’énergie : observer et décider',410,326,CQ.info,13); } }
creerAnim('info','cvInfo','capInfo','ptsInfo',[
 {dur:3000,caption:'STRUCTURE — Trois fonctions s’enchaînent : ACQUÉRIR, TRAITER, COMMUNIQUER.',draw(c,p,W,H,t){ sceneInfo(c,W,H,t,0); }},
 {dur:3600,caption:'ACTION — Quelqu’un passe : le CAPTEUR acquiert l’information « présence détectée ».',draw(c,p,W,H,t){ sceneInfo(c,W,H,t,1); }},
 {dur:3600,caption:'ACTION — Le signal file vers la carte : le PROGRAMME le traite et prend une décision.',draw(c,p,W,H,t){ sceneInfo(c,W,H,t,2); }},
 {dur:3600,caption:'ACTION — La carte COMMUNIQUE l’ordre à l’actionneur : « allume la lampe ! ».',draw(c,p,W,H,t){ sceneInfo(c,W,H,t,3); }},
 {dur:4400,caption:'PROPRIÉTÉ — La chaîne d’information transporte des SIGNAUX, pas de l’énergie : elle observe et décide.',draw(c,p,W,H,t){ sceneInfo(c,W,H,t,4); }},
]);

/* ====== ANIM 2 : LA CHAÎNE D'ÉNERGIE ====== */
let voletH=0, tPrecVol=0;
function sceneNrj(c,W,H,t,etape,p){ X.fond(c,W,H,'#fff7ed','#ffffff');
 const B=[['ALIMENTER','le secteur',20],['DISTRIBUER','le relais',220],['CONVERTIR','le moteur',420],['TRANSMETTRE','l’axe',620]];
 B.forEach(([n,s,x],i)=>{ blocChaine(c,x,22,180,56,n,CQ.nrj,etape===i+1||(etape===4&&i===3),s); if(i<3) G.fleche(c,x+184,50,x+216,50,'#fdba74',5); });
 // prise
 c.fillStyle='#f8fafc'; G.boite(c,70,170,60,60,10); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=2; c.stroke(); c.fillStyle='#334155'; c.beginPath(); c.arc(88,200,5,0,7); c.arc(112,200,5,0,7); c.fill(); G.texte(c,'230 V',100,250,'#475569',12);
 // relais
 const ferme=etape>=2; c.fillStyle='#1e293b'; G.boite(c,250,170,120,60,8); c.fill(); c.strokeStyle='#fbbf24'; c.lineWidth=4; c.lineCap='round'; c.beginPath(); c.moveTo(270,215); c.lineTo(300,215); c.lineTo(ferme?340:332,ferme?215:190); c.moveTo(340,215); c.lineTo(352,215); c.stroke(); G.texte(c,ferme?'relais FERMÉ':'relais OUVERT',310,250,ferme?CQ.ok:CQ.ko,12);
 if(etape>=2){ X.trace(c,[[300,150],[300,120]],'#93c5fd',2.5,[4,3]); G.texte(c,'ordre (chaîne d’info)',300,112,CQ.info,11); }
 // moteur
 const tourne=etape>=3, dt=clamp(t-tPrecVol,0,.1); tPrecVol=t; c.fillStyle='#9a3412'; G.boite(c,440,172,90,56,10); c.fill(); c.fillStyle='#fff'; G.texte(c,'M',485,207,'#fff',18); c.strokeStyle='#fdba74'; c.lineWidth=3; const a=tourne?t*6:0; c.beginPath(); c.arc(485,200,20,a,a+4.5); c.stroke();
 // volet roulant
 const fx=620, fy=110, fw=170, fh=200; c.fillStyle='#bae6fd'; c.fillRect(fx,fy,fw,fh); c.fillStyle='#e2e8f0'; c.fillRect(fx-10,fy-18,fw+20,22); c.fillStyle='#64748b'; c.beginPath(); c.arc(fx+fw/2,fy-7,9,0,7); c.fill();
 const vh=etape===4?lisse(p)*fh:(etape<4?0:fh);
 c.fillStyle='#94a3b8'; c.fillRect(fx,fy,fw,vh); c.strokeStyle='#64748b'; c.lineWidth=1.2; for(let y=fy+12;y<fy+vh;y+=12){ c.beginPath(); c.moveTo(fx,y); c.lineTo(fx+fw,y); c.stroke(); }
 // flux d'énergie
 const L1=[[130,200],[270,215]], L2=[[352,215],[440,205]], L3=[[530,200],[560,200],[560,103],[fx+fw/2,103]];
 X.trace(c,L1,'#fed7aa',4); X.trace(c,L2,'#fed7aa',4); X.trace(c,L3,'#fed7aa',4);
 if(etape>=1) X.flux(c,L1,t*.8,3,CQ.nrj,4.5); if(etape>=2) X.flux(c,L2,t*.8,3,CQ.nrj,4.5); if(etape>=3) X.flux(c,L3,t*.6,4,'#c2410c',4.5);
 if(etape===1) G.pastille(c,'l’énergie attend : rien ne passe',310,300,CQ.ko,13);
 if(etape===3) G.pastille(c,'électrique → mécanique (rotation)',485,300,CQ.nrj,13);
 if(etape===4) G.pastille(c,'la chaîne d’énergie transporte de la PUISSANCE',360,330,CQ.nrj,13); }
creerAnim('nrj','cvNrj','capNrj','ptsNrj',[
 {dur:3000,caption:'STRUCTURE — Quatre fonctions : ALIMENTER, DISTRIBUER, CONVERTIR, TRANSMETTRE.',draw(c,p,W,H,t){ sceneNrj(c,W,H,t,0,p); }},
 {dur:3600,caption:'ACTION — L’énergie électrique arrive (ALIMENTER)… mais le relais est ouvert : rien ne passe.',draw(c,p,W,H,t){ sceneNrj(c,W,H,t,1,p); }},
 {dur:3600,caption:'ACTION — La chaîne d’information donne l’ordre : le relais se ferme et DISTRIBUE l’énergie au moteur.',draw(c,p,W,H,t){ sceneNrj(c,W,H,t,2,p); }},
 {dur:3600,caption:'ACTION — Le moteur CONVERTIT l’énergie électrique en énergie mécanique (rotation)…',draw(c,p,W,H,t){ sceneNrj(c,W,H,t,3,p); }},
 {dur:5200,caption:'PROPRIÉTÉ — L’axe TRANSMET le mouvement : le volet descend. La chaîne d’énergie transporte de la PUISSANCE.',draw(c,p,W,H,t){ sceneNrj(c,W,H,t,4,p); }},
]);

/* ====== ANIM 3 : SI… ALORS… SINON ====== */
function losange(c,x,y,w,h,col,actif){ c.save(); c.shadowColor=actif?X.rgba(col,.5):'rgba(15,23,42,.12)'; c.shadowBlur=actif?18:10; c.fillStyle='#fff'; c.beginPath(); c.moveTo(x,y-h/2); c.lineTo(x+w/2,y); c.lineTo(x,y+h/2); c.lineTo(x-w/2,y); c.closePath(); c.fill(); c.restore(); c.strokeStyle=col; c.lineWidth=actif?3:2; c.stroke(); }
function radiateur(c,x,y,chaud,t){ if(chaud){ for(let k=-1;k<=1;k++){ c.strokeStyle='rgba(239,68,68,.7)'; c.lineWidth=2.5; c.beginPath(); for(let s=0;s<=30;s+=3) c.lineTo(x+k*22+4*Math.sin(s/5+t*5),y-40-s); c.stroke(); } }
 for(let k=0;k<6;k++){ c.fillStyle=chaud?'#f87171':'#cbd5e1'; G.boite(c,x-36+k*12,y-36,10,56,4); c.fill(); } c.fillStyle='#94a3b8'; c.fillRect(x-38,y+16,76,5); }
function thermo(c,x,y,T){ c.fillStyle='#fff'; G.boite(c,x-12,y-120,24,130,12); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=2; c.stroke(); const h=(T-10)/15*100; c.fillStyle=T<19?'#3b82f6':'#ef4444'; c.fillRect(x-5,y-h,10,h); c.beginPath(); c.arc(x,y+6,13,0,7); c.fill();
 c.strokeStyle='#64748b'; c.lineWidth=1.5; const y19=y-(19-10)/15*100; c.setLineDash([3,3]); c.beginPath(); c.moveTo(x-22,y19); c.lineTo(x+22,y19); c.stroke(); c.setLineDash([]); G.texte(c,'19 °C',x+26,y19+4,'#64748b',11,'left'); G.texte(c,Math.round(T)+' °C',x,y+40,T<19?'#2563eb':'#dc2626',18); }
function sceneAlgo(c,W,H,t,etape,p){ X.fond(c,W,H,'#f0fdfa','#ffffff');
 const T=etape===1?15:(etape===2?15+5*lisse(p):(etape===3?20:17)), vrai=T<19;
 const actA=etape===1||(etape===2&&vrai), actS=etape===2&&!vrai;
 thermo(c,80,220,T);
 losange(c,380,100,260,96,CQ.c,etape===1||etape===2); G.texte(c,'température',380,94,'#0f172a',14); G.texte(c,'< 19 °C ?',380,114,'#0f172a',15);
 blocChaine(c,180,220,180,56,'ALORS',CQ.ok,actA,'allumer le chauffage'); blocChaine(c,420,220,180,56,'SINON',CQ.ko,actS,'couper le chauffage');
 X.fl(c,290,100,270,216,actA?CQ.ok:'#cbd5e1',3,12); G.texte(c,'VRAI',250,150,actA?CQ.ok:'#94a3b8',13); X.fl(c,470,100,510,216,actS?CQ.ko:'#cbd5e1',3,12); G.texte(c,'FAUX',520,150,actS?CQ.ko:'#94a3b8',13);
 c.strokeStyle='#e2e8f0'; c.lineWidth=2.5; c.beginPath(); c.moveTo(270,276); c.lineTo(270,320); c.lineTo(660,320); c.lineTo(660,40); c.lineTo(380,40); c.stroke(); c.beginPath(); c.moveTo(510,276); c.lineTo(510,320); c.stroke(); X.fl(c,380,40,380,50,'#cbd5e1',2.5,9);
 if(etape===3){ c.strokeStyle=CQ.c; c.lineWidth=3; c.setLineDash([7,5]); c.lineDashOffset=-t*30; c.beginPath(); c.moveTo(270,276); c.lineTo(270,320); c.lineTo(660,320); c.lineTo(660,40); c.lineTo(380,50); c.stroke(); c.setLineDash([]); G.pastille(c,'en BOUCLE, jour et nuit',660,180,CQ.c,13); }
 radiateur(c,740,250,actA,t); G.texte(c,actA?'chauffage ON':'chauffage OFF',740,300,actA?CQ.ko:'#64748b',13); }
creerAnim('algo','cvAlgo','capAlgo','ptsAlgo',[
 {dur:3000,caption:'STRUCTURE — Le programme du thermostat pose une QUESTION : la température est-elle sous 19 °C ?',draw(c,p,W,H,t){ sceneAlgo(c,W,H,t,0,p); }},
 {dur:4000,caption:'ACTION — Il fait 15 °C : la condition est VRAIE → branche ALORS → le chauffage s’allume.',draw(c,p,W,H,t){ sceneAlgo(c,W,H,t,1,p); }},
 {dur:5000,caption:'ACTION — La pièce se réchauffe… 20 °C : la condition devient FAUSSE → branche SINON → chauffage coupé.',draw(c,p,W,H,t){ sceneAlgo(c,W,H,t,2,p); }},
 {dur:4400,caption:'PROPRIÉTÉ — SI…ALORS…SINON permet à la machine de DÉCIDER seule, en boucle, jour et nuit.',draw(c,p,W,H,t){ sceneAlgo(c,W,H,t,3,p); }},
]);

/* ====== ANIM 4 : COMMUNIQUER SANS FIL ====== */
function box(c,x,y,on,t){ c.fillStyle='#1e293b'; G.boite(c,x-40,y-16,80,32,8); c.fill(); for(let k=0;k<4;k++){ c.fillStyle=on&&((k+Math.floor(t*6))%2)?'#4ade80':'#334155'; c.beginPath(); c.arc(x-24+k*16,y,3,0,7); c.fill(); } c.strokeStyle='#475569'; c.lineWidth=3; c.beginPath(); c.moveTo(x-28,y-16); c.lineTo(x-34,y-36); c.moveTo(x+28,y-16); c.lineTo(x+34,y-36); c.stroke(); G.texte(c,'la box',x,y+34,'#475569',12); }
function globe(c,x,y,r){ const g=c.createRadialGradient(x-r*.3,y-r*.3,4,x,y,r); g.addColorStop(0,'#7dd3fc'); g.addColorStop(1,'#0369a1'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='rgba(255,255,255,.6)'; c.lineWidth=1.5; c.beginPath(); c.ellipse(x,y,r*.45,r,0,0,7); c.moveTo(x-r,y); c.lineTo(x+r,y); c.moveTo(x-r*.85,y-r*.5); c.lineTo(x+r*.85,y-r*.5); c.moveTo(x-r*.85,y+r*.5); c.lineTo(x+r*.85,y+r*.5); c.stroke(); }
function phone(c,x,y,on,val){ c.fillStyle='#0f172a'; G.boite(c,x-26,y-50,52,100,9); c.fill(); c.fillStyle=on?'#ccfbf1':'#334155'; G.boite(c,x-22,y-44,44,84,5); c.fill(); if(on){ G.texte(c,val,x,y-10,CQ.f,13); c.fillStyle=CQ.c; G.boite(c,x-16,y+8,32,14,5); c.fill(); G.texte(c,'OFF',x,y+19,'#fff',9); } }
function sceneCom(c,W,H,t,etape){ X.fond(c,W,H,'#f0fdfa','#ffffff');
 // maison
 c.fillStyle='#fef3c7'; c.fillRect(30,140,300,190); c.fillStyle='#b45309'; c.beginPath(); c.moveTo(16,144); c.lineTo(180,50); c.lineTo(344,144); c.fill(); G.texte(c,'la maison',180,320,'#92400e',13);
 capteurPIR(c,90,220,etape>=1,t); G.texte(c,'capteur',90,256,'#475569',12); box(c,250,250,etape>=2,t);
 if(etape>=1){ for(let k=1;k<=4;k++){ const r=((t*40+k*30)%120); c.strokeStyle=X.rgba(CQ.info,1-r/120); c.lineWidth=2; c.beginPath(); c.arc(90,220,r,-.6,.6); c.stroke(); } G.pastille(c,'ondes radio : Wi-Fi ≈ 30 m, Bluetooth ≈ 10 m',180,110,CQ.info,11.5); }
 globe(c,520,190,60); G.texte(c,'Internet',520,272,'#0369a1',13);
 X.trace(c,[[290,240],[460,200]],'#bae6fd',3,[5,4]); X.trace(c,[[580,190],[690,190]],'#bae6fd',3,[5,4]);
 if(etape>=2) X.flux(c,[[290,240],[460,200]],t*.7,3,CQ.info,4); if(etape>=2) X.flux(c,[[580,190],[690,190]],t*.7,3,CQ.info,4);
 phone(c,740,190,etape>=2,'21 °C'); G.texte(c,'à 800 km',740,262,'#475569',12);
 if(etape>=2) G.pastille(c,'accessible partout dans le monde',520,320,'#0369a1',12.5);
 if(etape>=3){ c.save(); c.translate(660,80); c.fillStyle='#fef2f2'; G.boite(c,-110,-24,220,48,14); c.fill(); c.strokeStyle=CQ.ko; c.lineWidth=2; c.stroke(); c.strokeStyle=CQ.ko; c.lineWidth=3; c.beginPath(); c.arc(-82,-4,7,Math.PI,0); c.stroke(); c.fillStyle=CQ.ko; G.boite(c,-92,-4,20,16,3); c.fill(); G.texte(c,'sécurité des données !',8,5,CQ.ko,13); c.restore(); } }
creerAnim('com','cvCom','capCom','ptsCom',[
 {dur:3000,caption:'STRUCTURE — Un capteur, la box de la maison, Internet, et un smartphone à 800 km.',draw(c,p,W,H,t){ sceneCom(c,W,H,t,0); }},
 {dur:4000,caption:'ACTION — Le capteur émet ses mesures par ONDES RADIO (Wi-Fi ≈ 30 m, Bluetooth ≈ 10 m) : aucun fil !',draw(c,p,W,H,t){ sceneCom(c,W,H,t,1); }},
 {dur:4000,caption:'ACTION — La box relaie l’information vers Internet : elle devient accessible partout dans le monde.',draw(c,p,W,H,t){ sceneCom(c,W,H,t,2); }},
 {dur:4400,caption:'PROPRIÉTÉ — L’objet est CONNECTÉ : on consulte et on commande la maison à distance… mais attention à la sécurité des données !',draw(c,p,W,H,t){ sceneCom(c,W,H,t,3); }},
]);
