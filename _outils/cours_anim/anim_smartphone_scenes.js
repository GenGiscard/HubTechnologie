/* ---------- éléments propres au cours Le smartphone décortiqué ---------- */
const CP={c:'#7c3aed',f:'#5b21b6',nrj:'#ea580c',info:'#2563eb'};
function telFerme(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=18; c.shadowOffsetY=6; c.fillStyle='#0f172a'; G.boite(c,-50,-100,100,200,16); c.fill(); c.restore();
 const g=c.createLinearGradient(-46,-96,46,96); g.addColorStop(0,'#1e1b4b'); g.addColorStop(.5,'#4c1d95'); g.addColorStop(1,'#1e3a8a'); c.fillStyle=g; G.boite(c,-45,-95,90,190,12); c.fill(); c.fillStyle='#0f172a'; G.boite(c,-14,-90,28,8,4); c.fill();
 c.fillStyle='rgba(255,255,255,.08)'; c.beginPath(); c.moveTo(-45,-95); c.lineTo(10,-95); c.lineTo(-45,40); c.closePath(); c.fill(); c.restore(); }
function couche(c,x,y,w,h,col,a){ c.globalAlpha=a; c.save(); c.translate(x,y); c.transform(1,0,-.35,1,0,0); c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=10; c.fillStyle=col; G.boite(c,-w/2,-h/2,w,h,12); c.fill(); c.restore(); c.restore(); c.globalAlpha=1; }
function sceneAnat(c,W,H,t,q,prop){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 if(q<=0&&!prop){ telFerme(c,410,190,1.35); G.pastille(c,'8 mm d’épaisseur',600,120,CP.c,13); G.texte(c,'on dévisse, on décolle l’écran…',410,350,'#475569',14); return; }
 const e=prop?1:lisse(q);
 // vue éclatée : écran (haut), châssis avec organes (bas)
 const yE=190-120*e, yC=190+40*e;
 // châssis
 c.save(); c.translate(410,yC); c.transform(1,0,-.35,1,0,0); c.fillStyle='#cbd5e1'; G.boite(c,-130,-70,260,140,14); c.fill();
 c.fillStyle='#16a34a'; G.boite(c,-118,-58,96,116,8); c.fill(); for(let k=0;k<6;k++){ c.fillStyle='#22c55e'; c.fillRect(-110+k*14,-50,6,100); }
 c.fillStyle='#111827'; G.boite(c,-84,-20,30,30,4); c.fill(); c.fillStyle='#a78bfa'; G.boite(c,-78,-14,18,18,2); c.fill();
 const gb=c.createLinearGradient(0,-58,0,58); gb.addColorStop(0,'#fdba74'); gb.addColorStop(1,'#c2410c'); c.fillStyle=gb; G.boite(c,-12,-58,128,116,10); c.fill(); c.fillStyle='rgba(255,255,255,.85)'; c.font=`900 14px ${POLICE}`; c.textAlign='center'; c.fillText('Li-ion',52,6);
 c.strokeStyle='#eab308'; c.lineWidth=4; c.beginPath(); c.moveTo(-126,-66); c.lineTo(126,-66); c.moveTo(-126,66); c.lineTo(126,66); c.stroke(); c.restore();
 // écran
 c.save(); c.translate(410,yE); c.transform(1,0,-.35,1,0,0); c.globalAlpha=.94; const ge=c.createLinearGradient(-130,-70,130,70); ge.addColorStop(0,'#1e1b4b'); ge.addColorStop(1,'#312e81'); c.fillStyle=ge; G.boite(c,-130,-70,260,140,14); c.fill(); c.strokeStyle='rgba(165,180,252,.5)'; c.lineWidth=1; for(let k=-5;k<=5;k++){ c.beginPath(); c.moveTo(k*24,-64); c.lineTo(k*24,64); c.stroke(); } for(let k=-2;k<=2;k++){ c.beginPath(); c.moveTo(-124,k*26); c.lineTo(124,k*26); c.stroke(); } c.restore();
 if(e>.7){ const a=sous(e,.7,1); c.globalAlpha=a;
  const L=prop?[['ÉCRAN','RESTITUE (et capte le doigt)',CP.info,620,yE],['SoC','TRAITE',CP.info,170,yC-30],['BATTERIE','STOCKE l’énergie',CP.nrj,660,yC+20],['ANTENNES','TRANSMETTENT',CP.info,170,yC+70]]:[['ÉCRAN','affiche et capte',CP.c,620,yE],['SoC','tous les calculs',CP.c,170,yC-30],['BATTERIE','la moitié de la place',CP.c,660,yC+20],['ANTENNES','dans les tranches',CP.c,170,yC+70]];
  L.forEach(([n,s,col,x,y])=>{ G.pastille(c,n,x,y-10,col,12.5); G.texte(c,s,x,y+18,col===CP.nrj?CP.nrj:'#334155',12); });
  X.fl(c,236,yC-34,340,yC-6,'#94a3b8',2); X.fl(c,596,yC+16,470,yC+10,'#94a3b8',2); X.fl(c,236,yC+64,320,yC+64,'#94a3b8',2); X.fl(c,560,yE,486,yE,'#94a3b8',2); c.globalAlpha=1; }
 if(prop){ G.pastille(c,'les DEUX chaînes dans la poche',410,360,CP.c,13); } }
creerAnim('anatomie','cvAnatomie','capAnatomie','ptsAnatomie',[
 {dur:4000,caption:'STRUCTURE — Le téléphone fermé : 8 millimètres d’épaisseur, un rectangle de verre et de métal. On dévisse, on décolle l’écran avec une ventouse… et l’intérieur se révèle, couche par couche.',draw(c,p,W,H,t){ sceneAnat(c,W,H,t,0,false); }},
 {dur:6400,caption:'ACTION — Les organes se révèlent : l’ÉCRAN qui affiche et capte, le SoC minuscule qui fait TOUS les calculs, la BATTERIE qui occupe la moitié de la place, et les ANTENNES cachées dans les tranches.',draw(c,p,W,H,t){ sceneAnat(c,W,H,t,Math.max(.01,p),false); }},
 {dur:7000,caption:'PROPRIÉTÉ — Chaque organe sert UNE fonction des chaînes que tu connais : la batterie STOCKE (chaîne d’énergie), les capteurs ACQUIÈRENT, le SoC TRAITE, l’écran et les antennes RESTITUENT et TRANSMETTENT (chaîne d’information). Un concentré des deux chaînes dans la poche.',draw(c,p,W,H,t){ sceneAnat(c,W,H,t,1,true); }},
]);

/* ====== ANIM 2 : L'ÉCRAN TACTILE ====== */
const GX=230, GY=50, NC=8, NL=9, PAS=34;
function doigt(c,x,y,a=1){ c.save(); c.globalAlpha=a; c.fillStyle='#f2c7a5'; c.beginPath(); c.ellipse(x,y,16,22,-.2,0,7); c.fill(); c.fillRect(x-14,y,28,90); c.fillStyle='#fbe1cf'; c.beginPath(); c.ellipse(x-2,y-8,9,11,-.2,0,7); c.fill(); c.restore(); }
function sceneTact(c,W,H,t,etape,q){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 c.fillStyle='#1e1b4b'; G.boite(c,GX-30,GY-30,NC*PAS+28,NL*PAS+28,18); c.fill();
 const touches=[]; if(etape===1){ const f=lisse(q); if(f>.4){ const sw=sous(q,.55,1); touches.push([3+sw*3,5-sw*2]); } }
 if(etape===2){ const pz=Math.sin(t*1.5)*.5+.5; touches.push([2+pz*1,3+pz*1],[5-pz*1,6-pz*1]); }
 for(let i=0;i<NC;i++){ const on=touches.some(([a])=>Math.round(a)===i); c.strokeStyle=on?'#facc15':'rgba(165,180,252,.35)'; c.lineWidth=on?3:1.5; c.beginPath(); c.moveTo(GX+i*PAS,GY-16); c.lineTo(GX+i*PAS,GY+(NL-1)*PAS+16); c.stroke(); }
 for(let j=0;j<NL;j++){ const on=touches.some(([,b])=>Math.round(b)===j); c.strokeStyle=on?'#facc15':'rgba(165,180,252,.35)'; c.lineWidth=on?3:1.5; c.beginPath(); c.moveTo(GX-16,GY+j*PAS); c.lineTo(GX+(NC-1)*PAS+16,GY+j*PAS); c.stroke(); }
 for(let i=0;i<NC;i++) for(let j=0;j<NL;j++){ c.fillStyle='rgba(165,180,252,.5)'; c.beginPath(); c.arc(GX+i*PAS,GY+j*PAS,2,0,7); c.fill(); }
 touches.forEach(([a,b])=>{ const x=GX+a*PAS, y=GY+b*PAS; G.halo(c,x,y,40,'rgba(250,204,21,.45)'); });
 if(etape===1){ const f=lisse(q); const sw=sous(q,.55,1), a=3+sw*3, b=5-sw*2; const x=GX+a*PAS, y=GY+b*PAS; doigt(c,x+(1-Math.min(1,f/.4))*120,y+(1-Math.min(1,f/.4))*80,1);
  if(f>.4){ G.pastille(c,'colonne '+(Math.round(a)+1)+' · ligne '+(Math.round(b)+1),650,90,'#ca8a04',13); } if(sw>0){ c.strokeStyle='rgba(250,204,21,.6)'; c.lineWidth=4; c.beginPath(); c.moveTo(GX+3*PAS,GY+5*PAS); c.lineTo(x,y); c.stroke(); G.texte(c,'glissement = suite de positions',650,130,'#475569',13); } }
 if(etape===0) G.pastille(c,'grille d’électrodes transparentes',650,90,CP.c,13);
 if(etape===2){ touches.forEach(([a,b])=>doigt(c,GX+a*PAS,GY+b*PAS,.95)); G.pastille(c,'MULTI-TOUCH : zoom à deux doigts',650,90,CP.c,13); G.pastille(c,'écran CAPACITIF',650,150,CP.c,13);
  c.save(); c.translate(680,260); c.rotate(-.5); c.fillStyle='#94a3b8'; G.boite(c,-6,-60,12,110,6); c.fill(); c.restore(); X.verdict(c,720,240,false,13); G.texte(c,'stylo plastique : rien',680,330,'#dc2626',13); } }
creerAnim('tactile','cvTactile','capTactile','ptsTactile',[
 {dur:4000,caption:'STRUCTURE — Sous la vitre, une GRILLE invisible d’électrodes transparentes : des lignes et des colonnes, comme une bataille navale. Chaque intersection surveille en permanence son petit champ électrique.',draw(c,p,W,H,t){ sceneTact(c,W,H,t,0,p); }},
 {dur:7000,caption:'ACTION — Le doigt approche : conducteur, il PERTURBE le champ électrique juste sous lui. La colonne 4 et la ligne 6 le signalent → le téléphone calcule la position exacte, des centaines de fois par seconde. Un glissement = une pluie de positions successives.',draw(c,p,W,H,t){ sceneTact(c,W,H,t,1,p); }},
 {dur:7000,caption:'PROPRIÉTÉ — C’est l’écran CAPACITIF : il réagit à ton doigt (conducteur) mais pas à un stylo en plastique — et mal aux gants. Comme la grille surveille toutes les intersections À LA FOIS, elle détecte plusieurs doigts : le MULTI-TOUCH qui permet le zoom à deux doigts.',draw(c,p,W,H,t){ sceneTact(c,W,H,t,2,p); }},
]);

/* ====== ANIM 3 : LE POIDS CACHÉ ====== */
const MAT=[['minerai de cuivre','#b45309'],['minerai d’or','#ca8a04'],['lithium','#94a3b8'],['cobalt','#1d4ed8'],['terres rares','#7c3aed'],['sable (silicium)','#fcd34d'],['eau et énergie','#38bdf8']];
function plateau(c,x,y){ c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.moveTo(x-70,y); c.lineTo(x+70,y); c.stroke(); c.beginPath(); c.moveTo(x-70,y); c.lineTo(x,y-60); c.lineTo(x+70,y); c.stroke(); }
function scenePoids(c,W,H,t,q,prop){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 const n=Math.floor(MAT.length*clamp(q*1.05)), inc=.12*Math.min(1,n/3);
 c.fillStyle='#334155'; c.fillRect(404,120,12,220); c.fillRect(350,330,120,12); c.save(); c.translate(410,120); c.rotate(inc); c.fillStyle='#475569'; G.boite(c,-260,-6,520,12,6); c.fill(); c.restore();

 const xl=150, xr=670, ylp=120-260*Math.sin(inc)+80, yrp=120+260*Math.sin(inc)+80;
 c.strokeStyle='#64748b'; c.lineWidth=2; c.beginPath(); c.moveTo(xl,ylp-80); c.lineTo(xl-60,ylp); c.moveTo(xl,ylp-80); c.lineTo(xl+60,ylp); c.moveTo(xr,yrp-80); c.lineTo(xr-70,yrp); c.moveTo(xr,yrp-80); c.lineTo(xr+70,yrp); c.stroke();
 c.fillStyle='#94a3b8'; G.boite(c,xl-70,ylp,140,8,4); c.fill(); G.boite(c,xr-80,yrp,160,8,4); c.fill();
 telFerme(c,xl,ylp-32,.3); G.texte(c,'200 g',xl,ylp+30,CP.f,15);
 for(let k=0;k<n;k++){ const [nom,col]=MAT[k]; c.fillStyle=col; G.boite(c,xr-74+(k%2)*6,yrp-22-k*22,148-(k%2)*12,20,5); c.fill(); G.texte(c,nom,xr,yrp-7-k*22,k===5?'#78350f':'#fff',11.5); }
 if(n>=MAT.length){ G.texte(c,'≈ 200 kg',xr,yrp+30,'#dc2626',16); G.pastille(c,'1 000 pour 1',410,40,'#dc2626',16); }
 else if(q<=0) G.pastille(c,'devine le rapport…',410,40,CP.c,15);
 if(prop>0){ c.globalAlpha=prop; X.carte(c,250,190,320,130,CP.c,false,18); G.texte(c,'plus de 60 matériaux',410,222,'#0f172a',15); G.texte(c,'certains rares, durs à recycler',410,246,'#475569',13);
  G.pastille(c,'réparer · changer la batterie',410,282,'#16a34a',13); G.texte(c,'faire DURER l’objet',410,312,'#16a34a',14); c.globalAlpha=1; } }
creerAnim('poids','cvPoids','capPoids','ptsPoids',[
 {dur:4000,caption:'STRUCTURE — Sur la balance de gauche : ton téléphone, 200 grammes. Sur celle de droite : tout ce qu’il a fallu EXTRAIRE de la Terre pour le fabriquer — roches métallifères, eau, énergie. Devine le rapport…',draw(c,p,W,H,t){ scenePoids(c,W,H,t,0,0); }},
 {dur:7000,caption:'ACTION — La pile monte : minerais de cuivre, d’or, de lithium, de cobalt, terres rares, sable pour le silicium, eau et énergie de fabrication… Environ 200 KILOS de matières mobilisées. Un rapport de 1 000 pour 1 !',draw(c,p,W,H,t){ scenePoids(c,W,H,t,p,0); }},
 {dur:7000,caption:'PROPRIÉTÉ — Chaque téléphone « pèse » en réalité 200 kg de planète — et plus de 60 matériaux, dont certains (terres rares, cobalt) sont rares et difficiles à recycler. Conclusion d’ingénieur : faire DURER l’objet (réparer, changer la batterie) vaut mille fois mieux que le remplacer.',draw(c,p,W,H,t){ scenePoids(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
