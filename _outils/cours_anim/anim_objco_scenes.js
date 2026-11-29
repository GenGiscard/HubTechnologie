/* ---------- éléments propres au cours Les objets connectés ---------- */
const CK={c:'#0891b2',f:'#155e75',mes:'#dc2626',tra:'#7c3aed',com:'#2563eb',agi:'#16a34a',bat:'#ea580c'};
function montre(c,x,y,s,bpm,t){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#334155'; G.boite(c,-22,-90,44,40,8); c.fill(); G.boite(c,-22,50,44,40,8); c.fill();
 c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=14; c.fillStyle='#0f172a'; G.boite(c,-46,-56,92,112,22); c.fill(); c.restore(); c.fillStyle='#082f49'; G.boite(c,-38,-48,76,96,16); c.fill();
 if(bpm){ const pulse=1+.15*Math.max(0,Math.sin(t*7.5)); c.save(); c.translate(0,-10); c.scale(pulse,pulse); c.fillStyle='#f43f5e'; c.beginPath(); c.moveTo(0,10); c.bezierCurveTo(-22,-6,-10,-22,0,-10); c.bezierCurveTo(10,-22,22,-6,0,10); c.fill(); c.restore(); G.texte(c,bpm+' bpm',0,28,'#e0f2fe',15); } c.restore(); }
function telSimple(c,x,y,s,contenu){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#0f172a'; G.boite(c,-26,-50,52,100,9); c.fill(); c.fillStyle='#e0f2fe'; G.boite(c,-22,-44,44,84,5); c.fill(); if(contenu) contenu(c); c.restore(); }

/* ====== ANIM 1 : L'ANATOMIE DE LA MONTRE ====== */
const ORG=[['CAPTEURS','mesurent',CK.mes,150,90],['BATTERIE','alimente',CK.bat,150,290],['MICRO-ORDINATEUR','réfléchit',CK.tra,670,90],['ANTENNE','communique',CK.com,670,290]];
function picOrg(c,i,x,y,col){ c.save(); c.translate(x,y); c.strokeStyle=col; c.fillStyle=col; c.lineWidth=2.4; c.lineCap='round';
 if(i===0){ c.beginPath(); c.moveTo(-14,0); c.lineTo(-6,0); c.lineTo(-2,-10); c.lineTo(3,10); c.lineTo(7,0); c.lineTo(14,0); c.stroke(); }
 else if(i===1){ c.strokeRect(-12,-7,22,14); c.fillRect(10,-3,3,6); c.fillRect(-9,-4,10,8); }
 else if(i===2){ c.strokeRect(-9,-9,18,18); for(let k=-1;k<=1;k++){ c.beginPath(); c.moveTo(k*5,-9); c.lineTo(k*5,-13); c.moveTo(k*5,9); c.lineTo(k*5,13); c.moveTo(-9,k*5); c.lineTo(-13,k*5); c.moveTo(9,k*5); c.lineTo(13,k*5); c.stroke(); } }
 else { c.beginPath(); c.moveTo(0,12); c.lineTo(0,-4); c.stroke(); c.beginPath(); c.arc(0,-6,7,-2.5,-.6); c.stroke(); c.beginPath(); c.arc(0,-6,12,-2.5,-.6); c.stroke(); }
 c.restore(); }
function sceneAnatO(c,W,H,t,q,prop){ X.fond(c,W,H,'#ecfeff','#ffffff'); montre(c,410,190,1.25,q>0||prop?72:0,t);
 ORG.forEach(([n,s,col,x,y],i)=>{ const act=q>0&&((i===0&&q<.4)||(i===2&&q>=.3&&q<.7)||(i===3&&q>=.6))||(prop&&i===1); X.carte(c,x-110,y-34,220,68,col,act,16); c.fillStyle=X.rgba(col,.12); G.boite(c,x-100,y-24,48,48,12); c.fill(); picOrg(c,i,x-76,y,col); G.texte(c,n,x+28,y-4,col,13); G.texte(c,s,x+28,y+16,'#475569',12.5);
  X.trace(c,[[x+(x<410?110:-110),y],[x<410?352:468,190+(y<190?-30:30)]],X.rgba(col,.35),2,[5,4]); });
 if(q>0){ const k=Math.min(2,Math.floor(q*3)); const legs=[[[260,90],[352,160]],[[468,160],[560,90]],[[560,290],[760,360]]];
  if(k===0) X.flux(c,[[352,160],[260,90]],t*.8,3,CK.mes,4); if(k===1) X.flux(c,legs[1],t*.8,3,CK.tra,4); if(k===2){ X.flux(c,[[580,290],[790,340]],t*.8,3,CK.com,4); telSimple(c,770,330,.5,cc=>{ G.texte(cc,'72',0,0,CK.f,22); }); }
  G.pastille(c,['le capteur mesure à travers la peau','comparé à ton historique','envoyé au smartphone'][k],410,26,[CK.mes,CK.tra,CK.com][k],12.5); }
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'mesurer + traiter + communiquer (+ agir), sur BATTERIE',410,26,CK.f,13); G.pastille(c,'pannes classiques : capteur qui délire, batterie à plat',410,360,CK.bat,12.5); c.globalAlpha=1; } }
creerAnim('anat','cvAnat','capAnat','ptsAnat',[
 {dur:4000,caption:'STRUCTURE — On ouvre la montre : quatre organes. Les CAPTEURS qui mesurent, la BATTERIE qui alimente, le MICRO-ORDINATEUR qui réfléchit, l’ANTENNE qui communique.',draw(c,p,W,H,t){ sceneAnatO(c,W,H,t,0,0); }},
 {dur:7000,caption:'ACTION — Un battement de cœur ! Le CAPTEUR le mesure à travers la peau (72 bpm), le MICRO-ORDINATEUR le compare à ton historique… et l’ANTENNE l’envoie au smartphone.',draw(c,p,W,H,t){ sceneAnatO(c,W,H,t,Math.max(.01,p*.999),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Objet connecté = mesurer + traiter + communiquer (+ agir), le tout au bout d’une BATTERIE. Retire un seul organe… et la magie s’arrête. D’où les deux pannes classiques : capteur qui délire, batterie à plat !',draw(c,p,W,H,t){ sceneAnatO(c,W,H,t,0,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LE VOYAGE DE LA MESURE ====== */
const REL=[['montre',90],['smartphone',250],['box',410],['internet',570],['CLOUD',730]], LIA=['Bluetooth','wifi','fibre','réseau'];
function picRel(c,i,x,y,t){ if(i===0) montre(c,x,y,.5,72,t); else if(i===1) telSimple(c,x,y,.7); else if(i===2){ c.fillStyle='#1e293b'; G.boite(c,x-32,y-12,64,24,6); c.fill(); for(let k=0;k<3;k++){ c.fillStyle='#4ade80'; c.beginPath(); c.arc(x-14+k*14,y,3,0,7); c.fill(); } }
 else if(i===3){ const g=c.createRadialGradient(x-10,y-10,4,x,y,34); g.addColorStop(0,'#7dd3fc'); g.addColorStop(1,'#0369a1'); c.fillStyle=g; c.beginPath(); c.arc(x,y,32,0,7); c.fill(); c.strokeStyle='rgba(255,255,255,.6)'; c.lineWidth=1.4; c.beginPath(); c.ellipse(x,y,14,32,0,0,7); c.moveTo(x-32,y); c.lineTo(x+32,y); c.stroke(); }
 else { for(let k=0;k<3;k++){ c.fillStyle='#1e293b'; G.boite(c,x-34+k*24,y-30,20,60,3); c.fill(); for(let j=0;j<4;j++){ c.fillStyle=(j+k+Math.floor(t*4))%3?'#334155':'#a78bfa'; c.fillRect(x-30+k*24,y-24+j*13,12,5); } } } }
function sceneVoyO(c,W,H,t,etape,q){ X.fond(c,W,H,'#ecfeff','#ffffff'); const y=190;
 REL.forEach(([n,x],i)=>{ picRel(c,i,x,y,t); G.texte(c,n,x,y+66,'#0f172a',13); if(i<4){ X.trace(c,[[x+40,y],[REL[i+1][1]-40,y]],'#cbd5e1',3,[5,4]); G.texte(c,LIA[i],(x+REL[i+1][1])/2,y-20,'#64748b',11.5); } });
 G.texte(c,'serveurs de l’entreprise',730,y+84,'#64748b',11);
 if(etape===0) G.pastille(c,'cinq relais entre ton poignet et le bout du monde',410,50,CK.c,13);
 if(etape===1){ const pos=X.le_long([[130,y],[690,y]],lisse(q)); G.pastille(c,'72 bpm · 23 h 04',pos[0],pos[1]-44,CK.mes,12.5); c.fillStyle=CK.mes; c.beginPath(); c.arc(pos[0],pos[1],6,0,7); c.fill(); if(q>.9) G.pastille(c,'stockée… peut-être en Californie',620,100,CK.tra,12); }
 if(etape===2){ const pos=X.le_long([[690,y+14],[290,y+14]],lisse(sous(q,0,.6))); c.fillStyle=CK.tra; c.beginPath(); c.arc(pos[0],pos[1],6,0,7); c.fill();
  if(q>.6){ telSimple(c,250,y,.7,cc=>{ cc.fillStyle=CK.tra; [12,22,30,18,26,10].forEach((h,k)=>cc.fillRect(-18+k*6,20-h,4,h)); G.texte(cc,'sommeil',0,32,CK.f,8); }); }
  c.save(); c.translate(560,80); c.fillStyle='#fef2f2'; G.boite(c,-170,-22,340,44,14); c.fill(); c.strokeStyle='#dc2626'; c.lineWidth=2; c.stroke(); c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.arc(-146,-4,6,Math.PI,0); c.stroke(); c.fillStyle='#dc2626'; G.boite(c,-155,-4,18,14,3); c.fill(); G.texte(c,'tes données intimes chez une entreprise',10,5,'#dc2626',12.5); c.restore();
  G.pastille(c,'réglages de CONFIDENTIALITÉ',410,330,CK.f,13); } }
creerAnim('voyage','cvVoyage','capVoyage','ptsVoyage',[
 {dur:4000,caption:'STRUCTURE — Cinq relais entre ton poignet et le bout du monde : la montre, le smartphone, la box, internet… et le CLOUD, les serveurs de l’entreprise.',draw(c,p,W,H,t){ sceneVoyO(c,W,H,t,0,p); }},
 {dur:7000,caption:'ACTION — 23h04 : ton cœur bat à 72. La mesure saute en Bluetooth vers le smartphone, en wifi vers la box, file sur internet… et atterrit sur un serveur, peut-être en Californie.',draw(c,p,W,H,t){ sceneVoyO(c,W,H,t,1,p); }},
 {dur:7000,caption:'PROPRIÉTÉ — Le lendemain, l’appli t’affiche ton sommeil : elle REDESCEND tes données du cloud. Pratique… mais tes mesures les plus intimes vivent chez une entreprise : d’où les réglages de confidentialité !',draw(c,p,W,H,t){ sceneVoyO(c,W,H,t,2,p); }},
]);

/* ====== ANIM 3 : LA BOUCLE DU THERMOSTAT ====== */
function radiat(c,x,y,on,t){ if(on) for(let k=-1;k<=1;k++){ c.strokeStyle='rgba(239,68,68,.7)'; c.lineWidth=2.5; c.beginPath(); for(let s=0;s<=30;s+=3) c.lineTo(x+k*24+4*Math.sin(s/5+t*5),y-46-s); c.stroke(); }
 for(let k=0;k<7;k++){ c.fillStyle=on?'#f87171':'#cbd5e1'; G.boite(c,x-42+k*12,y-40,10,60,4); c.fill(); } c.fillStyle='#94a3b8'; c.fillRect(x-44,y+18,88,5); }
function sceneBoucleO(c,W,H,t,etape,q){ X.fond(c,W,H,'#ecfeff','#ffffff');
 const T=etape===0?17:(etape===1?17+1.4*lisse(q):(etape===2?18.4+.6*lisse(sous(q,0,.4)):19)), chauffe=etape===1||(etape===2&&q<.4);
 // capteur
 X.carte(c,40,60,200,130,CK.mes,etape<3,16); G.texte(c,'CAPTEUR',140,88,CK.mes,13); G.texte(c,T.toFixed(1)+' °C',140,140,'#0f172a',30); G.texte(c,'température de la pièce',140,172,'#64748b',11.5);
 // micro-ordinateur
 X.carte(c,310,60,200,130,CK.tra,etape<3,16); G.texte(c,'MICRO-ORDINATEUR',410,88,CK.tra,13); G.texte(c,'consigne : 19,0 °C',410,124,'#0f172a',15);
 const cmp=T<19?T.toFixed(1)+' < 19,0 → trop froid':'19,0 atteints → stop'; G.texte(c,cmp,410,160,T<19?'#dc2626':CK.agi,13);
 // radiateur
 X.carte(c,580,60,200,130,CK.agi,etape<3,16); G.texte(c,'RADIATEUR',680,88,CK.agi,13); radiat(c,680,160,chauffe,t); G.texte(c,chauffe?'CHAUFFE':'à l’arrêt',680,210,chauffe?'#dc2626':'#64748b',13);
 G.fleche(c,244,125,306,125,'#94a3b8',4); G.fleche(c,514,125,576,125,'#94a3b8',4);
 c.strokeStyle='#cbd5e1'; c.lineWidth=3; c.beginPath(); c.moveTo(680,230); c.lineTo(680,260); c.lineTo(140,260); c.lineTo(140,196); c.stroke(); X.fl(c,140,206,140,194,'#cbd5e1',3,10); G.texte(c,'la pièce change… on re-mesure',410,284,'#64748b',12.5);
 if(etape<3&&(etape>0)) X.flux(c,[[680,230],[680,260],[140,260],[140,196]],t*.4,3,chauffe?'#f87171':'#94a3b8',4);
 if(etape===3){ const B=[['MESURER',CK.mes],['COMPARER à la consigne',CK.tra],['AGIR',CK.agi],['re-mesurer',CK.mes]]; const PX=[90,300,510,690]; B.forEach(([n,col],i)=>G.pastille(c,n,PX[i],330,col,13)); [[140,205],[395,472],[545,622]].forEach(([a,b])=>X.fl(c,a,330,b,330,'#94a3b8',2.4));
  G.texte(c,'thermostat, arrosage, montre qui te dit de bouger…',410,366,'#475569',12.5); } }
creerAnim('boucle','cvBoucle','capBoucle','ptsBoucle',[
 {dur:4000,caption:'STRUCTURE — Le thermostat connecté : un CAPTEUR mesure la pièce (17,0 °C), le micro-ordinateur garde la CONSIGNE (19,0 °C), le radiateur attend les ordres.',draw(c,p,W,H,t){ sceneBoucleO(c,W,H,t,0,p); }},
 {dur:6400,caption:'ACTION — 17,0 < 19,0 : « trop froid ». Ordre au radiateur : CHAUFFER. Le capteur continue de mesurer… 17,8… 18,4… la température grimpe vers la consigne.',draw(c,p,W,H,t){ sceneBoucleO(c,W,H,t,1,p); }},
 {dur:5600,caption:'ACTION (suite) — 19,0 °C atteints : le micro-ordinateur coupe le radiateur. Et si la pièce se refroidit cette nuit ? La boucle recommencera, toute seule.',draw(c,p,W,H,t){ sceneBoucleO(c,W,H,t,2,p); }},
 {dur:6000,caption:'PROPRIÉTÉ — MESURER → COMPARER à la consigne → AGIR → re-mesurer : cette boucle est le cœur de presque tous les objets connectés — thermostat, arrosage, montre qui te dit de bouger…',draw(c,p,W,H,t){ sceneBoucleO(c,W,H,t,3,p); }},
]);
