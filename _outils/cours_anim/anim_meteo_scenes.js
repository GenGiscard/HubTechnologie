/* ---------- éléments propres au cours Météo & instruments de mesure ---------- */
const CM={c:'#0284c7',f:'#075985',temp:'#dc2626',vent:'#0d9488',pluie:'#2563eb',pres:'#7c3aed'};
function cielMeteo(c,W,H,t,gris){ const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,`rgb(${191-90*gris|0},${227-110*gris|0},${255-110*gris|0})`); g.addColorStop(1,`rgb(${242-60*gris|0},${249-60*gris|0},${255-50*gris|0})`); c.fillStyle=g; c.fillRect(0,0,W,H);
 if(gris<.6){ c.globalAlpha=1-gris/.6; G.soleil(c,90,56,22); c.globalAlpha=1; }
 [[.2,30,1.2],[.5,46,1],[.8,24,1.3]].forEach(([fx,y,s],k)=>{ const x=((fx*W+t*(10+k*6)*(1+gris*2))%(W+160))-80; c.save(); c.globalAlpha=.85; c.fillStyle=`rgb(${255-130*gris|0},${255-125*gris|0},${255-115*gris|0})`; c.beginPath(); [[0,0,22],[24,-10,26],[50,0,20],[26,8,22]].forEach(([dx,dy,r])=>{ c.moveTo(x+dx*s+r*s,y+dy*s); c.arc(x+dx*s,y+dy*s,r*s,0,7); }); c.fill(); c.restore(); }); }
function pluie(c,W,y0,y1,t,a){ if(a<=0) return; c.strokeStyle=`rgba(37,99,235,${.55*a})`; c.lineWidth=1.6; for(let k=0;k<70;k++){ const x=(k*53+t*60)%W, y=y0+((k*97+t*420)%(y1-y0)); c.beginPath(); c.moveTo(x,y); c.lineTo(x-4,y+12); c.stroke(); } }
function affich(c,x,y,nom,val,unite,col){ X.carte(c,x-62,y,124,50,col,false,12); G.texte(c,nom,x,y+17,'#64748b',11.5); G.texte(c,val+' '+unite,x,y+40,col,17); }

/* ====== ANIM 1 : LA STATION MÉTÉO ====== */
let rotAnemo=0, tPrecA=0;
function sceneStation(c,W,H,t,q,prop){ const gris=q; cielMeteo(c,W,H,t,gris); pluie(c,W,60,300,t,sous(q,.3,.6));
 c.fillStyle='#86efac'; c.fillRect(0,250,W,H-250); c.fillStyle='#4ade80'; c.fillRect(0,250,W,6);
 const T=18-6*q, V=12+46*q, P=Math.round(10*6*sous(q,.3,1))/10, B=Math.round(1013-18*q);
 // abri + thermomètre
 c.strokeStyle='#64748b'; c.lineWidth=4; c.beginPath(); c.moveTo(108,252); c.lineTo(108,200); c.moveTo(152,252); c.lineTo(152,200); c.stroke(); c.fillStyle='#fff'; G.boite(c,94,140,72,64,4); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.4; for(let k=0;k<7;k++){ c.beginPath(); c.moveTo(98,148+k*8); c.lineTo(162,152+k*8); c.stroke(); } c.fillStyle='#e2e8f0'; c.beginPath(); c.moveTo(88,142); c.lineTo(130,124); c.lineTo(172,142); c.fill();
 // anémomètre (mât de 10 m)
 const dt=clamp(t-tPrecA,0,.1); tPrecA=t; rotAnemo+=dt*(2+V/6); c.strokeStyle='#475569'; c.lineWidth=4; c.beginPath(); c.moveTo(330,252); c.lineTo(330,70); c.stroke();
 for(let k=0;k<3;k++){ const a=rotAnemo+k*2.094, x=330+28*Math.cos(a), y=70+8*Math.sin(a); c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(330,70); c.lineTo(x,y); c.stroke(); c.fillStyle='#0f172a'; c.beginPath(); c.arc(x,y,7,0,7); c.fill(); }
 G.texte(c,'10 m',346,170,'#334155',12,'left');
 // pluviomètre
 c.fillStyle='#e2e8f0'; G.boite(c,474,186,32,66,4); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#cbd5e1'; c.beginPath(); c.moveTo(466,178); c.lineTo(514,178); c.lineTo(500,194); c.lineTo(480,194); c.fill(); const h=40*P/6; c.fillStyle=X.rgba(CM.pluie,.75); c.fillRect(477,248-h,26,h);
 // maison + baromètre
 c.fillStyle='#fef3c7'; c.fillRect(620,180,120,72); c.fillStyle='#b45309'; c.beginPath(); c.moveTo(610,182); c.lineTo(680,140); c.lineTo(750,182); c.fill(); X.cadran(c,680,214,24,B,CM.pres,960,1060,'',4);
 affich(c,130,276,'température',T.toFixed(0),'°C',CM.temp); affich(c,330,276,'vent',Math.round(V),'km/h',CM.vent); affich(c,490,276,'pluie',P.toFixed(0),'mm',CM.pluie); affich(c,680,276,'pression',B,'hPa',CM.pres);
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='rgba(15,23,42,.82)'; G.boite(c,110,46,600,96,18); c.fill(); G.texte(c,'GRANDEUR  +  NOMBRE  +  UNITÉ',410,80,'#fff',18);
  G.texte(c,'pluie  ·  6  ·  mm   =  6 litres sur chaque mètre carré',410,106,'#bae6fd',14); G.texte(c,'« il fait 30 »… degrés ? km/h ? mm ?  sans unité, rien ne veut rien dire',410,128,'#fca5a5',13); c.globalAlpha=1; } }
creerAnim('station','cvStation','capStation','ptsStation',[
 {dur:4200,caption:'STRUCTURE — La station météo réunit ses quatre capteurs : le thermomètre dans son abri blanc ventilé, l’anémomètre perché à 10 m, le pluviomètre bien dégagé, le baromètre à l’intérieur. Chacun mesure UNE grandeur.',
  draw(c,p,W,H,t){ sceneStation(c,W,H,t,0,0); }},
 {dur:7000,caption:'ACTION — Le temps change : le vent forcit, l’anémomètre s’emballe (58 km/h) ; la pluie remplit le pluviomètre (6 mm) ; la température glisse à 12 °C ; la pression chute à 995 hPa. Quatre nombres — c’est TOUT ce que la station raconte.',
  draw(c,p,W,H,t){ sceneStation(c,W,H,t,lisse(p),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Une mesure = une GRANDEUR + un NOMBRE + une UNITÉ. « 6 mm de pluie » veut dire 6 litres tombés sur chaque mètre carré ! Et sans unité, un nombre ne dit rien : « il fait 30 »… degrés ? km/h ? millimètres ?',
  draw(c,p,W,H,t){ sceneStation(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LA CHAÎNE DE LA PRÉVISION ====== */
const MAILLONS=[['MESURE','ACQUÉRIR',CM.temp],['TRANSMISSION','TRANSMETTRE',CM.vent],['CALCUL','TRAITER',CM.pres],['DIFFUSION','RESTITUER',CM.pluie]];
function picPrev(c,i,x,y,t,act){ c.save(); c.translate(x,y);
 if(i===0){ c.fillStyle='#e2e8f0'; G.boite(c,-34,-28,68,52,8); c.fill(); for(let k=0;k<9;k++){ c.fillStyle=MAILLONS[0][2]; c.beginPath(); c.arc(-24+(k%3)*24,-16+Math.floor(k/3)*16,3.5,0,7); c.fill(); } }
 else if(i===1){ c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.moveTo(-14,24); c.lineTo(0,-18); c.lineTo(14,24); c.moveTo(-8,8); c.lineTo(8,8); c.stroke(); for(let k=1;k<=3;k++){ c.strokeStyle=X.rgba(MAILLONS[1][2],act?.9-.2*k+.15*Math.sin(t*6-k):.4); c.lineWidth=2.5; c.beginPath(); c.arc(0,-18,k*9,-2.4,-.7); c.stroke(); } }
 else if(i===2){ for(let k=0;k<3;k++){ c.fillStyle='#1e293b'; G.boite(c,-34+k*24,-30,20,56,3); c.fill(); for(let j=0;j<5;j++){ c.fillStyle=act&&((j+k+Math.floor(t*8))%3===0)?'#4ade80':'#334155'; c.fillRect(-30+k*24,-24+j*10,12,4); } } }
 else { c.fillStyle='#0f172a'; G.boite(c,-36,-28,72,50,6); c.fill(); c.fillStyle='#bfdbfe'; G.boite(c,-31,-23,62,40,3); c.fill(); c.fillStyle='#86efac'; c.beginPath(); c.ellipse(-6,-2,20,12,.3,0,7); c.fill();
  if(act){ c.fillStyle='#64748b'; c.beginPath(); c.arc(8,-10,8,0,7); c.arc(16,-8,7,0,7); c.fill(); c.strokeStyle='#2563eb'; c.lineWidth=2; for(let k=0;k<3;k++){ c.beginPath(); c.moveTo(6+k*5,0); c.lineTo(4+k*5,7); c.stroke(); } } }
 c.restore(); }
const XM=[110,310,510,710];
function scenePrev(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 const k=q>0?Math.min(3,Math.floor(q*4)):-1;
 MAILLONS.forEach(([n,fonc,col],i)=>{ const x=XM[i], act=k===i||(prop>0&&i===0);
  X.carte(c,x-80,90,160,150,col,act,18); X.puce(c,x-62,110,String(i+1),col,11); G.texte(c,n,x+10,115,col,13); picPrev(c,i,x,170,t,q>0&&k>=i);
  if(i<3) G.fleche(c,x+84,165,XM[i+1]-84,165,'#94a3b8',4);
  if(prop>0){ c.globalAlpha=prop; G.pastille(c,fonc,x,272,col,13); c.globalAlpha=1; } });
 if(q>0){ const pos=X.le_long([[110,214],[710,214]],q); G.pastille(c,k<2?'995 hPa':(k===2?'des millions de nombres':'pluie à 14 h'),pos[0],pos[1]+4,MAILLONS[Math.max(0,k)][2],12.5); }
 G.texte(c,q>0||prop>0?'des nombres  →  une carte':'',410,330,CM.f,15);
 if(prop>0){ c.globalAlpha=prop; c.strokeStyle='#dc2626'; c.lineWidth=2.5; c.setLineDash([6,4]); G.boite(c,26,80,168,170,20); c.stroke(); c.setLineDash([]); G.pastille(c,'capteur faux → prévision fausse',200,48,'#dc2626',13); c.globalAlpha=1; } }
creerAnim('prevision','cvPrevision','capPrevision','ptsPrevision',[
 {dur:4200,caption:'STRUCTURE — La prévision est une chaîne d’information à quatre maillons : des milliers de points de MESURE, la TRANSMISSION des relevés, le CALCUL sur supercalculateur, la DIFFUSION du bulletin.',
  draw(c,p,W,H,t){ scenePrev(c,W,H,t,0,0); }},
 {dur:7600,caption:'ACTION — Suis la donnée : ta station mesure 995 hPa, le relevé file par le réseau, le supercalculateur le digère avec des MILLIONS d’autres et simule l’atmosphère de demain… et le bulletin annonce la pluie à 14 h. Des nombres → une carte.',
  draw(c,p,W,H,t){ scenePrev(c,W,H,t,Math.max(.01,p*.999),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Tu reconnais la chaîne d’information : ACQUÉRIR → TRANSMETTRE → TRAITER → RESTITUER. Et la qualité de TOUTE la chaîne dépend du premier maillon : si un capteur ment (pluviomètre bouché, sonde au soleil), le supercalculateur calcule juste… à partir de données fausses !',
  draw(c,p,W,H,t){ scenePrev(c,W,H,t,0,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : LE BAROMÈTRE ====== */
function barometre(c,x,y,r,val){ c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=18; c.shadowOffsetY=6; const g=c.createRadialGradient(x-r*.3,y-r*.3,4,x,y,r+14); g.addColorStop(0,'#fde68a'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r+14,0,7); c.fill(); c.restore();
 c.fillStyle='#fffbeb'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); const a0=Math.PI*.8, a1=Math.PI*2.2, ang=v=>a0+(a1-a0)*clamp((v-960)/100);
 [['TEMPÊTE',965,'#7c3aed'],['PLUIE',990,'#2563eb'],['VARIABLE',1013,'#64748b'],['BEAU',1040,'#ea580c']].forEach(([n,v,col])=>{ const a=ang(v); G.texte(c,n,x+(r-42)*Math.cos(a),y+(r-42)*Math.sin(a)+4,col,12); });
 for(let v=960;v<=1060;v+=5){ const a=ang(v), l=v%20===0?12:6; c.strokeStyle='#78350f'; c.lineWidth=v%20===0?2.2:1.2; c.beginPath(); c.moveTo(x+(r-4)*Math.cos(a),y+(r-4)*Math.sin(a)); c.lineTo(x+(r-4-l)*Math.cos(a),y+(r-4-l)*Math.sin(a)); c.stroke(); }
 const a=ang(val); c.strokeStyle='#111827'; c.lineWidth=4; c.lineCap='round'; c.beginPath(); c.moveTo(x-14*Math.cos(a),y-14*Math.sin(a)); c.lineTo(x+(r-20)*Math.cos(a),y+(r-20)*Math.sin(a)); c.stroke(); c.fillStyle='#111827'; c.beginPath(); c.arc(x,y,7,0,7); c.fill();
 c.fillStyle='#0f172a'; G.boite(c,x-46,y+r*.38,92,30,8); c.fill(); G.texte(c,Math.round(val)+' hPa',x,y+r*.38+21,'#fde68a',16); }
function sceneBaro(c,W,H,t,val,gris,prop){ X.fond(c,W,H,'#f8fafc','#ffffff');
 // colonne d'air
 const poids=clamp((val-985)/30); c.fillStyle=X.rgba(CM.c,.08+.12*poids); G.boite(c,44,20,150,300,16); c.fill(); G.texte(c,'colonne d’air',119,46,CM.f,13);
 for(let k=0;k<3;k++){ const yy=70+((t*30+k*70)%200); X.fl(c,119,yy,119,yy+26+18*poids,X.rgba(CM.f,.4+.5*poids),3+3*poids,11); }
 c.fillStyle='#86efac'; c.fillRect(44,300,150,20); G.texte(c,poids>.7?'lourde':(poids>.3?'s’allège':'légère'),119,350,CM.f,14);
 barometre(c,380,190,130,val);
 // fenêtre sur le ciel
 c.save(); G.boite(c,560,40,230,200,16); c.clip(); cielMeteo(c,W,H,t,gris); c.translate(0,0); pluie(c,W,40,240,t,sous(gris,.6,1)); c.fillStyle='#86efac'; c.fillRect(560,206,230,40); c.restore(); c.strokeStyle='#cbd5e1'; c.lineWidth=3; G.boite(c,560,40,230,200,16); c.stroke(); G.texte(c,'le ciel',675,262,'#475569',13);
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'chute rapide → vent et pluie',675,300,'#2563eb',13); G.pastille(c,'haute et stable → beau temps',675,340,'#ea580c',13); c.globalAlpha=1; } }
creerAnim('barometre','cvBarometre','capBarometre','ptsBarometre',[
 {dur:4200,caption:'STRUCTURE — Le baromètre « pèse » la colonne d’air posée au-dessus de nous — des kilomètres d’atmosphère ! Par beau temps stable, l’aiguille indique environ 1013 hPa. Le ciel est dégagé, la colonne d’air bien lourde.',
  draw(c,p,W,H,t){ sceneBaro(c,W,H,t,1013,0,0); }},
 {dur:7000,caption:'ACTION — Regarde l’aiguille : la pression CHUTE — 1005… 998… 992 hPa. L’air s’allège : une dépression approche, et avec elle les nuages et la pluie. Le ciel est encore bleu… mais le baromètre, lui, sait déjà.',
  draw(c,p,W,H,t){ sceneBaro(c,W,H,t,1013-21*lisse(sous(p,0,.75)),lisse(sous(p,.6,1)),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Mesurer AUJOURD’HUI pour prévoir DEMAIN : une pression qui chute vite annonce vent et pluie ; une pression haute et stable promet le beau temps. C’est la plus vieille prévision météo du monde — celle des marins, bien avant les satellites.',
  draw(c,p,W,H,t){ sceneBaro(c,W,H,t,992,1,lisse(sous(p,0,.35))); }},
]);
