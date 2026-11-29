/* ---------- éléments propres au cours L'évolution des objets techniques ---------- */
const CV={c:'#b45309',f:'#92400e',bleu:'#1d4ed8'};

/* ====== ANIM 1 : LA LIGNÉE DU TÉLÉPHONE ====== */
const TELS=[[1876,110,'téléphone de Bell'],[1930,300,'téléphone à cadran'],[1983,500,'premier portable'],[2007,690,'smartphone']];
function telDessin(c,i,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='rgba(15,23,42,.15)'; c.beginPath(); c.ellipse(0,2,34,5,0,0,7); c.fill();
 if(i===0){ const g=c.createLinearGradient(-26,0,26,0); g.addColorStop(0,'#78350f'); g.addColorStop(.5,'#b45309'); g.addColorStop(1,'#78350f'); c.fillStyle=g; G.boite(c,-26,-50,52,50,6); c.fill(); c.fillStyle='#1f2937'; c.beginPath(); c.moveTo(-10,-50); c.lineTo(-22,-92); c.lineTo(22,-92); c.lineTo(10,-50); c.fill(); c.fillStyle='#e5e7eb'; c.beginPath(); c.ellipse(0,-92,22,6,0,0,7); c.fill(); c.strokeStyle='#1f2937'; c.lineWidth=3; c.beginPath(); c.moveTo(26,-20); c.bezierCurveTo(50,-20,40,6,60,6); c.stroke(); }
 else if(i===1){ c.fillStyle='#111827'; c.beginPath(); c.moveTo(-34,0); c.lineTo(-26,-40); c.lineTo(26,-40); c.lineTo(34,0); c.closePath(); c.fill(); c.fillStyle='#e5e7eb'; c.beginPath(); c.arc(0,-20,14,0,7); c.fill(); c.fillStyle='#111827'; for(let k=0;k<10;k++){ const a=k*.55-1.4; c.beginPath(); c.arc(9*Math.cos(a),-20+9*Math.sin(a),2,0,7); c.fill(); }
  c.fillStyle='#1f2937'; G.boite(c,-38,-58,76,12,6); c.fill(); c.beginPath(); c.arc(-34,-52,9,0,7); c.arc(34,-52,9,0,7); c.fill(); }
 else if(i===2){ c.fillStyle='#374151'; G.boite(c,-14,-92,28,92,6); c.fill(); c.fillStyle='#4b5563'; c.fillRect(-4,-118,8,28); c.fillStyle='#86efac'; G.boite(c,-9,-80,18,10,2); c.fill(); c.fillStyle='#9ca3af'; for(let r=0;r<4;r++) for(let k=0;k<3;k++){ G.boite(c,-9+k*7,-62+r*11,5,7,1.5); c.fill(); } }
 else { c.fillStyle='#0f172a'; G.boite(c,-17,-66,34,66,7); c.fill(); const g=c.createLinearGradient(0,-62,0,-6); g.addColorStop(0,'#60a5fa'); g.addColorStop(1,'#a78bfa'); c.fillStyle=g; G.boite(c,-14,-62,28,56,4); c.fill(); c.fillStyle='rgba(255,255,255,.85)'; for(let r=0;r<3;r++) for(let k=0;k<3;k++){ G.boite(c,-11+k*8,-56+r*10,6,6,1.5); c.fill(); } }
 c.restore(); }
function sceneTel(c,W,H,t,n,cmp,prop){ X.fond(c,W,H,'#fffbeb','#ffffff');
 // bandeau du besoin
 c.fillStyle=X.rgba(CV.bleu,.1); G.boite(c,60,22,700,38,19); c.fill(); G.texte(c,'BESOIN : PARLER À DISTANCE',410,47,CV.bleu,16);
 // frise
 const yf=270; c.strokeStyle='#d6d3d1'; c.lineWidth=8; c.lineCap='round'; c.beginPath(); c.moveTo(50,yf); c.lineTo(760,yf); c.stroke(); X.fl(c,740,yf,790,yf,'#a8a29e',6,16);
 TELS.forEach(([an,x,nom],i)=>{ c.fillStyle=i<n?CV.c:'#d6d3d1'; c.beginPath(); c.arc(x,yf,9,0,7); c.fill(); G.texte(c,String(an),x,yf+30,i<n?CV.f:'#a8a29e',15);
  if(i<n){ const a=i===n-1&&cmp<0?sous(t%100,0,1):1; telDessin(c,i,x,yf-28,i===2?1.05:1.15); G.texte(c,nom,x,yf+50,'#475569',12.5); } });
 if(cmp>0){ c.globalAlpha=cmp; G.pastille(c,'plus PETIT',390,112,CV.c,13); G.pastille(c,'SANS FIL',520,112,CV.c,13); G.pastille(c,'+ mille fonctions',690,118,CV.c,13);
  c.strokeStyle=CV.c; c.lineWidth=2; c.setLineDash([5,4]); G.boite(c,62,96,100,160,14); c.stroke(); G.boite(c,640,140,100,116,14); c.stroke(); c.setLineDash([]); c.globalAlpha=1; }
 if(prop>0){ c.globalAlpha=prop; c.strokeStyle=CV.c; c.lineWidth=3; c.beginPath(); c.moveTo(80,80); c.lineTo(80,72); c.lineTo(720,72); c.lineTo(720,80); c.stroke(); G.pastille(c,'UNE LIGNÉE : même besoin, solutions qui évoluent',400,72,CV.c,13);
  c.fillStyle='rgba(180,83,9,.15)'; G.boite(c,764,170,40,70,8); c.fill(); G.texte(c,'?',784,215,CV.c,26); c.globalAlpha=1; } }
creerAnim('tel','cvTel','capTel','ptsTel',[
 {dur:3000,caption:'STRUCTURE — Une frise du temps, de 1876 à aujourd’hui. Le besoin est déjà là : PARLER À DISTANCE.',
  draw(c,p,W,H,t){ sceneTel(c,W,H,t,0,0,0); }},
 {dur:5600,caption:'ACTION — Les objets de la lignée apparaissent l’un après l’autre : chacun répond au MÊME besoin… avec la technique de son époque.',
  draw(c,p,W,H,t){ sceneTel(c,W,H,t,Math.min(4,1+Math.floor(p*4)),0,0); }},
 {dur:4800,caption:'ACTION — Compare le premier et le dernier : plus PETIT, SANS FIL, et il fait mille choses en plus. Chaque étape améliore la précédente.',
  draw(c,p,W,H,t){ sceneTel(c,W,H,t,4,lisse(sous(p,0,.4)),0); }},
 {dur:4800,caption:'PROPRIÉTÉ — Le BESOIN ne change pas, les SOLUTIONS évoluent : c’est ça, une lignée. Et ton smartphone aura lui aussi des descendants !',
  draw(c,p,W,H,t){ sceneTel(c,W,H,t,4,0,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LE PROGRÈS SE MESURE (éclairage) ====== */
const LAMPES=[['bougie',.2,'0,2 lm/W','#f59e0b'],['ampoule 1879',13,'13 lm/W','#ea580c'],['LED',100,'100 lm/W','#16a34a']];
function lampe(c,i,x,y,t,on){ if(on) G.halo(c,x,y-60,70+(i===2?30:i*10),i===2?'rgba(255,255,220,.9)':'rgba(255,214,120,.7)');
 if(i===0){ c.fillStyle='#fef3c7'; G.boite(c,x-14,y-60,28,60,4); c.fill(); c.strokeStyle='#d6d3d1'; c.lineWidth=1.5; c.stroke(); c.strokeStyle='#1f2937'; c.lineWidth=2; c.beginPath(); c.moveTo(x,y-60); c.lineTo(x,y-68); c.stroke();
  if(on){ const fl=1+.12*Math.sin(t*14); c.fillStyle='#fb923c'; c.beginPath(); c.ellipse(x,y-80,6*fl,13*fl,0,0,7); c.fill(); c.fillStyle='#fde68a'; c.beginPath(); c.ellipse(x,y-77,3,7,0,0,7); c.fill(); } }
 else if(i===1){ c.fillStyle='#94a3b8'; G.boite(c,x-12,y-26,24,26,3); c.fill(); c.fillStyle=on?'rgba(254,243,199,.95)':'rgba(226,232,240,.8)'; c.beginPath(); c.arc(x,y-58,30,0,7); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; c.stroke();
  c.strokeStyle=on?'#f97316':'#64748b'; c.lineWidth=2; c.beginPath(); c.moveTo(x-8,y-30); c.lineTo(x-8,y-56); for(let k=0;k<5;k++) c.lineTo(x-8+k*4,y-60+(k%2?-6:0)); c.lineTo(x+8,y-56); c.lineTo(x+8,y-30); c.stroke(); }
 else { c.fillStyle='#e2e8f0'; G.boite(c,x-14,y-30,28,30,4); c.fill(); c.fillStyle=on?'#ffffff':'#f1f5f9'; c.beginPath(); c.moveTo(x-26,y-30); c.lineTo(x+26,y-30); c.quadraticCurveTo(x+30,y-86,x,y-90); c.quadraticCurveTo(x-30,y-86,x-26,y-30); c.fill(); c.strokeStyle='#cbd5e1'; c.stroke(); c.fillStyle='#fde047'; for(let k=-1;k<=1;k++){ G.boite(c,x+k*10-3,y-52,6,6,1); c.fill(); } } }
function chaleur(c,x,y,t,a){ c.save(); c.globalAlpha=a; c.strokeStyle='#ef4444'; c.lineWidth=2.5; c.lineCap='round'; for(let k=-1;k<=1;k++){ c.beginPath(); for(let s=0;s<=30;s+=3){ const yy=y-s-((t*25)%10); c.lineTo(x+k*30+5*Math.sin(s/5+t*5),yy); } c.stroke(); } c.restore(); }
function sceneLum(c,W,H,t,q,prop){ c.fillStyle='#0f172a'; c.fillRect(0,0,W,H); const xs=[150,410,670];
 LAMPES.forEach(([nom,v,txt,col],i)=>{ const x=xs[i]; lampe(c,i,x,170,t,q>0||prop>0); G.texte(c,nom,x,198,'#e2e8f0',14);
  c.fillStyle='#1e293b'; G.boite(c,x-90,220,180,24,12); c.fill(); const f=clamp(q)*v/100; if(f>0){ const g=c.createLinearGradient(x-90,0,x+90,0); g.addColorStop(0,X.rgba(col,.7)); g.addColorStop(1,col); c.fillStyle=g; G.boite(c,x-90,220,Math.max(24,180*f),24,12); c.fill(); }
  G.texte(c,q>0?txt:'lumière / watt',x,272,q>0?col:'#94a3b8',15); });
 if(q>.4){ chaleur(c,410,96,t,sous(q,.4,.7)); G.pastille(c,'95 % en CHALEUR',410,40,'#ef4444',13,'#1e293b'); }
 if(prop>0){ c.globalAlpha=prop; G.texte(c,'à lumière égale, énergie consommée :',410,298,'#cbd5e1',13.5); c.fillStyle='#ea580c'; G.boite(c,250,308,7*40,16,8); c.fill(); G.texte(c,'incandescence',240,321,'#fdba74',12.5,'right');
  c.fillStyle='#16a34a'; G.boite(c,250,330,40,16,8); c.fill(); G.texte(c,'LED',240,343,'#86efac',12.5,'right'); G.pastille(c,'7 FOIS MOINS',640,327,'#16a34a',14,'#1e293b'); c.globalAlpha=1; } }
creerAnim('lum','cvLum','capLum','ptsLum',[
 {dur:3000,caption:'STRUCTURE — Trois générations d’éclairage. Pour les comparer, une jauge : la lumière produite par watt consommé (lumens/W).',
  draw(c,p,W,H,t){ sceneLum(c,W,H,t,0,0); }},
 {dur:5600,caption:'ACTION — Les jauges se remplissent… La bougie éclaire à peine. L’ampoule de 1879 : mieux, mais 95 % de l’énergie part en CHALEUR. La LED : record !',
  draw(c,p,W,H,t){ sceneLum(c,W,H,t,lisse(p),0); }},
 {dur:5200,caption:'PROPRIÉTÉ — De 13 à 100 lm/W : à lumière égale, la LED consomme environ 7 FOIS MOINS que l’incandescence. Le progrès n’est pas une impression : il se CALCULE.',
  draw(c,p,W,H,t){ sceneLum(c,W,H,t,1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 3 : L'INVENTION CLÉ DU VÉLO ====== */
function roue(c,x,y,r,a,col='#1f2937'){ c.strokeStyle=col; c.lineWidth=Math.max(4,r*.07); c.beginPath(); c.arc(x,y,r,0,7); c.stroke(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.2; const n=r>60?20:12; for(let k=0;k<n;k++){ const b=a+k*2*Math.PI/n; c.beginPath(); c.moveTo(x,y); c.lineTo(x+(r-3)*Math.cos(b),y+(r-3)*Math.sin(b)); c.stroke(); }
 c.fillStyle='#dc2626'; c.beginPath(); c.arc(x+(r-6)*Math.cos(a),y+(r-6)*Math.sin(a),5,0,7); c.fill(); c.fillStyle='#475569'; c.beginPath(); c.arc(x,y,5,0,7); c.fill(); }
function pedale(c,x,y,L,a){ c.strokeStyle='#334155'; c.lineWidth=5; c.lineCap='round'; c.beginPath(); c.moveTo(x,y); c.lineTo(x+L*Math.cos(a),y+L*Math.sin(a)); c.stroke(); c.fillStyle='#111827'; G.boite(c,x+L*Math.cos(a)-9,y+L*Math.sin(a)-3,18,6,2); c.fill(); }
function grandBi(c,x,sol,a,s=1){ c.save(); c.translate(x,sol); c.scale(s,s); const R=118, xr=-150, r=24;
 roue(c,0,-R,R,a); roue(c,xr,-r,r,a*R/r); c.strokeStyle='#0f766e'; c.lineWidth=6; c.lineCap='round'; c.beginPath(); c.moveTo(xr,-r); c.quadraticCurveTo(-120,-R*2+10,-10,-R*2+4); c.lineTo(0,-R); c.stroke();
 c.strokeStyle='#334155'; c.lineWidth=4; c.beginPath(); c.moveTo(-10,-R*2+4); c.lineTo(20,-R*2-8); c.stroke(); c.fillStyle='#1f2937'; G.boite(c,-46,-R*2,34,9,4); c.fill(); pedale(c,0,-R,24,a); c.restore(); }
function securite(c,x,sol,a,s=1){ c.save(); c.translate(x,sol); c.scale(s,s); const r=56, xr=-110, xa=110, pd=[-8,-r];
 const k=44/18; roue(c,xr,-r,r,a*k); roue(c,xa,-r,r,a*k);
 // chaîne
 c.strokeStyle='#64748b'; c.lineWidth=3; c.setLineDash([4,3]); c.lineDashOffset=-a*30; c.beginPath(); c.moveTo(pd[0],pd[1]-22); c.lineTo(xr,-r-9); c.moveTo(pd[0],pd[1]+22); c.lineTo(xr,-r+9); c.stroke(); c.setLineDash([]);
 c.fillStyle='#94a3b8'; c.beginPath(); c.arc(pd[0],pd[1],22,0,7); c.fill(); c.fillStyle='#dc2626'; c.beginPath(); c.arc(pd[0]+17*Math.cos(a),pd[1]+17*Math.sin(a),4,0,7); c.fill(); c.fillStyle='#64748b'; c.beginPath(); c.arc(xr,-r,9,0,7); c.fill();
 c.strokeStyle='#1d4ed8'; c.lineWidth=7; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(xr,-r); c.lineTo(pd[0],pd[1]); c.lineTo(70,-r-74); c.lineTo(-34,-r-78); c.closePath(); c.moveTo(pd[0],pd[1]); c.lineTo(-40,-r-92); c.moveTo(70,-r-74); c.lineTo(xa,-r); c.moveTo(62,-r-96); c.lineTo(70,-r-74); c.stroke();
 c.strokeStyle='#334155'; c.lineWidth=5; c.beginPath(); c.moveTo(50,-r-100); c.lineTo(76,-r-100); c.stroke(); c.fillStyle='#1f2937'; G.boite(c,-58,-r-100,40,9,4); c.fill(); pedale(c,pd[0],pd[1],26,a); c.restore(); }
function sceneVelo(c,W,H,t,etape,prop){ X.fond(c,W,H,'#f0fdfa','#ffffff'); const sol=320; c.fillStyle='#d6d3d1'; c.fillRect(0,sol,W,H-sol); const a=t*1.6;
 if(etape===0){ grandBi(c,470,sol,a); G.pastille(c,'vers 1870 : le grand-bi',200,60,'#0f766e',14); G.texte(c,'pédales fixées sur la roue',200,108,'#334155',14); G.texte(c,'1 tour de pédale = 1 tour de roue',200,130,'#dc2626',14);
  c.strokeStyle='#64748b'; c.lineWidth=2; c.setLineDash([4,4]); c.beginPath(); c.moveTo(600,sol-236); c.lineTo(640,sol-236); c.moveTo(600,sol); c.lineTo(640,sol); c.stroke(); c.setLineDash([]); X.fl(c,630,sol-118,630,sol-234,'#64748b',2,9); X.fl(c,630,sol-118,630,sol-2,'#64748b',2,9); G.texte(c,'roue géante',642,sol-114,'#475569',13,'left'); }
 else if(etape===1){ securite(c,470,sol,a); G.pastille(c,'1885 : la transmission par CHAÎNE',220,60,'#1d4ed8',14); G.texte(c,'grand plateau → petit pignon',220,108,'#334155',14); G.texte(c,'la roue tourne PLUS VITE que les pédales',220,130,'#dc2626',14);
  G.texte(c,'plateau',455,sol-12,'#475569',12); G.texte(c,'pignon',360,sol-12,'#475569',12); }
 else { grandBi(c,200,sol,a,.62); securite(c,560,sol,a,.78); X.fl(c,300,240,380,240,'#0f766e',5,16); G.pastille(c,'roues normales, sûr, pour tous',410,60,'#1d4ed8',14);
  if(prop>0){ c.globalAlpha=prop; G.pastille(c,'→ VTT',660,110,'#0f766e',13); G.pastille(c,'→ vélo électrique',700,146,'#0f766e',13); c.globalAlpha=1; } } }
creerAnim('velo','cvVelo','capVelo','ptsVelo',[
 {dur:4200,caption:'STRUCTURE — Vers 1870, le « grand-bi » : les pédales sont FIXÉES à la roue avant. Un tour de pédale = un tour de roue. Pour aller vite… il faut une roue GÉANTE (et un escabeau pour monter !).',
  draw(c,p,W,H,t){ sceneVelo(c,W,H,t,0,0); }},
 {dur:5600,caption:'ACTION — 1885 : l’INVENTION clé — la transmission par CHAÎNE. Les pédales entraînent un grand plateau, la chaîne un petit pignon : la roue tourne PLUS VITE que les pédales.',
  draw(c,p,W,H,t){ sceneVelo(c,W,H,t,1,0); }},
 {dur:5600,caption:'PROPRIÉTÉ — Grâce à cette invention, plus besoin de roue géante : le vélo devient sûr, rapide et POUR TOUT LE MONDE. Une seule invention peut relancer toute une lignée — jusqu’au VTT et au vélo électrique d’aujourd’hui !',
  draw(c,p,W,H,t){ sceneVelo(c,W,H,t,2,lisse(sous(p,.2,.6))); }},
]);
