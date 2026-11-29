/* ---------- éléments propres au cours Aéronautique ---------- */
const CA={c:'#0369a1',port:'#16a34a',poids:'#dc2626',trac:'#2563eb',trai:'#ea580c'};
function avionProfil(c,x,y,s,ang=0,prof=0){ c.save(); c.translate(x,y); c.rotate(ang); c.scale(s,s);
 // dérive
 c.fillStyle='#0369a1'; c.beginPath(); c.moveTo(-96,-6); c.lineTo(-118,-46); c.lineTo(-100,-46); c.lineTo(-74,-8); c.fill();
 // fuselage
 const g=c.createLinearGradient(0,-16,0,16); g.addColorStop(0,'#ffffff'); g.addColorStop(1,'#cbd5e1'); c.fillStyle=g; c.beginPath(); c.moveTo(-112,-6); c.lineTo(70,-14); c.quadraticCurveTo(108,-12,112,0); c.quadraticCurveTo(108,12,70,13); c.lineTo(-100,8); c.closePath(); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1; c.stroke();
 c.fillStyle='#0369a1'; c.fillRect(-100,0,190,3); c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(86,-10); c.quadraticCurveTo(100,-8,104,-3); c.lineTo(86,-3); c.fill();
 c.fillStyle='#38bdf8'; for(let k=0;k<11;k++){ c.beginPath(); c.arc(-60+k*12,-5,2.2,0,7); c.fill(); }
 // aile + stabilisateur
 c.fillStyle='#64748b'; c.beginPath(); c.moveTo(10,4); c.lineTo(-30,22); c.lineTo(-14,22); c.lineTo(34,5); c.fill();
 c.save(); c.translate(-96,0); c.fillStyle='#64748b'; c.beginPath(); c.moveTo(0,-2); c.lineTo(-20,-2); c.lineTo(-20,3); c.lineTo(8,3); c.fill(); c.translate(-20,0); c.rotate(prof); c.fillStyle='#f59e0b'; c.fillRect(-10,-2,10,5); c.restore();
 c.fillStyle='#475569'; G.boite(c,-6,10,26,10,5); c.fill(); c.restore(); }
function forceFl(c,x1,y1,x2,y2,col,txt,tx,ty,al='center'){ if(Math.hypot(x2-x1,y2-y1)<8) return; G.fleche(c,x1,y1,x2,y2,col,6); if(txt) G.texte(c,txt,tx,ty,col,14,al); }

/* ====== ANIM 1 : LES QUATRE FORCES ====== */
function sceneForces(c,W,H,t,mode,q){ G.ciel(c,W,H); G.nuages(c,W,t,50);
 if(mode==='piste'){ const v=q, xa=150+400*lisse(q), dec=sous(q,.65,1), ya=300-90*dec*dec, ang=-.16*sous(q,.6,.8)*(1-.2*sous(q,.9,1));
  c.fillStyle='#86efac'; c.fillRect(0,320,W,60); c.fillStyle='#57534e'; c.fillRect(0,316,W,20); c.fillStyle='#fff'; for(let x=(-q*600)%60;x<W;x+=60) c.fillRect(x,325,30,3);
  avionProfil(c,xa,ya,1,ang); const P=40+110*v, Pd=110;
  forceFl(c,xa,ya-16,xa,ya-16-P*.7,CA.port,'PORTANCE',xa+12,ya-30-P*.7,'left'); forceFl(c,xa,ya+16,xa,ya+16+Pd*.5,CA.poids,'POIDS',xa+12,ya+56,'left');
  forceFl(c,xa+112,ya,xa+112+90,ya,CA.trac,'TRACTION',xa+170,ya-14); forceFl(c,xa-112,ya,xa-112-40,ya,CA.trai,'TRAÎNÉE',xa-150,ya-14);
  if(dec>0) G.pastille(c,'portance > poids : décollage !',410,40,CA.port,15); return; }
 const xa=410, ya=190; avionProfil(c,xa,ya,1.25,mode==='montee'?-.08:0);
 const egal=mode==='palier';
 forceFl(c,xa,ya-22,xa,ya-22-(egal?100:120),CA.port,'PORTANCE',xa+14,ya-110,'left'); forceFl(c,xa,ya+22,xa,ya+22+100,CA.poids,'POIDS',xa+14,ya+110,'left');
 forceFl(c,xa+142,ya,xa+142+(egal?90:90),ya,CA.trac,'TRACTION',xa+200,ya-16); forceFl(c,xa-150,ya,xa-150-90,ya,CA.trai,'TRAÎNÉE',xa-196,ya-16);
 if(egal){ G.pastille(c,'portance = poids',150,330,CA.port,14); G.pastille(c,'traction = traînée',670,330,CA.trac,14); G.pastille(c,'PALIER : vitesse constante',410,30,CA.c,14); } }
creerAnim('forces','cvForces','capForces','ptsForces',[
 {dur:3600,caption:'STRUCTURE — Quatre forces s’appliquent sur l’avion : la PORTANCE tire vers le haut, le POIDS vers le bas, la TRACTION vers l’avant, la TRAÎNÉE vers l’arrière. Tout le vol est un duel entre elles.',
  draw(c,p,W,H,t){ sceneForces(c,W,H,t,'struct',0); }},
 {dur:7000,caption:'ACTION — Décollage : plein gaz, la TRACTION dépasse la traînée → l’avion accélère sur la piste. La vitesse monte, la PORTANCE grossit à vue d’œil… et quand elle DÉPASSE le poids : l’avion quitte le sol !',
  draw(c,p,W,H,t){ sceneForces(c,W,H,t,'piste',p); }},
 {dur:5600,caption:'PROPRIÉTÉ — En montée : portance > poids. En PALIER (croisière) : équilibre parfait, portance = poids et traction = traînée — l’avion file droit à vitesse constante. Tout le pilotage consiste à jouer sur ce duel.',
  draw(c,p,W,H,t){ sceneForces(c,W,H,t,'palier',p); }},
]);

/* ====== ANIM 2 : LE PROFIL D'AILE ====== */
const AX=230, AL=360, AY=200;
function profilHaut(x){ const u=(x-AX)/AL; return AY-58*Math.sqrt(Math.max(0,u))*(1-u)*1.9; }
function profilBas(x){ const u=(x-AX)/AL; return AY+10*Math.sqrt(Math.max(0,u))*(1-u)*1.9; }
function sceneAile(c,W,H,t,air,v,prop){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 if(air){ // filets d'air
  for(let k=-3;k<=3;k++){ const y0=AY+k*34; const pts=[]; for(let x=20;x<=800;x+=10){ let y=y0; if(x>AX-30&&x<AX+AL+40){ const f=Math.exp(-Math.abs(k)*.35); if(k<=0) y=y0-(AY-profilHaut(clamp(x,AX,AX+AL)))*f; else y=y0+(profilBas(clamp(x,AX,AX+AL))-AY)*f; } pts.push([x,y]); }
   X.trace(c,pts,k<=0?'rgba(37,99,235,.35)':'rgba(220,38,38,.3)',2); const vit=k<=0?1.6:1; X.flux(c,pts,t*.18*vit*v,3,k<=0?'#2563eb':'#dc2626',3); }
  c.globalAlpha=.9; G.pastille(c,'DÉPRESSION  −',AX+AL*.68,AY-122,'#2563eb',13); G.pastille(c,'SURPRESSION  +',AX+AL*.42,AY+92,'#dc2626',13); G.texte(c,'l’air accélère au-dessus',AX+AL+120,AY-84,'#2563eb',13); c.globalAlpha=1; }
 // l'aile
 c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=14; c.shadowOffsetY=5; const g=c.createLinearGradient(0,AY-60,0,AY+12); g.addColorStop(0,'#e2e8f0'); g.addColorStop(1,'#64748b'); c.fillStyle=g; c.beginPath(); c.moveTo(AX,AY); for(let x=AX;x<=AX+AL;x+=4) c.lineTo(x,profilHaut(x)); for(let x=AX+AL;x>=AX;x-=4) c.lineTo(x,profilBas(x)); c.fill(); c.restore();
 if(!air){ G.pastille(c,'dessus BOMBÉ',AX+AL*.35,AY-90,CA.c,14); X.fl(c,AX+AL*.35,AY-76,AX+AL*.35,AY-56,CA.c); G.pastille(c,'dessous presque plat',AX+AL*.5,AY+70,CA.c,14); X.fl(c,AX+AL*.5,AY+56,AX+AL*.5,AY+16,CA.c); G.texte(c,'le PROFIL de l’aile (vue en coupe)',410,340,'#334155',15); }
 if(air){ const L=30+120*v*v; G.fleche(c,AX+AL*.3,AY-30,AX+AL*.3,AY-30-L,CA.port,8); G.texte(c,'PORTANCE',AX+AL*.3-14,AY-40-L*.6,CA.port,15,'right'); }
 if(prop){ X.jauge(c,40,350,420,14,v,v<.3?'#dc2626':CA.c,'vitesse de l’air',v<.05?'à l’arrêt : 0 portance':(v<.3?'trop lent : DÉCROCHAGE':'')); } }
creerAnim('aile','cvAile','capAile','ptsAile',[
 {dur:3600,caption:'STRUCTURE — Une aile vue en coupe : son PROFIL. Regarde bien : le dessus est BOMBÉ, le dessous presque plat. Cette forme n’est pas un hasard — c’est elle qui fabrique la portance.',
  draw(c,p,W,H,t){ sceneAile(c,W,H,t,false,0,false); }},
 {dur:6400,caption:'ACTION — L’air arrive : au-dessus, il ACCÉLÈRE en épousant la bosse → une DÉPRESSION aspire l’aile vers le haut. En dessous, il appuie → SURPRESSION. Résultat : une force vers le haut, la PORTANCE.',
  draw(c,p,W,H,t){ sceneAile(c,W,H,t,true,.8,false); }},
 {dur:7000,caption:'PROPRIÉTÉ — La portance GRANDIT AVEC LA VITESSE de l’air sur l’aile. Avion à l’arrêt : zéro portance. C’est pour ça qu’on prend de la vitesse sur la piste avant de décoller — et qu’un avion trop lent DÉCROCHE et tombe.',
  draw(c,p,W,H,t){ const v=p<.5?lisse(p*2):1-.85*lisse(sous(p,.6,1)); sceneAile(c,W,H,t,true,v,true); }},
]);

/* ====== ANIM 3 : LES GOUVERNES ====== */
function avionDessus(c,x,y,s,yaw,ail,hl){ c.save(); c.translate(x,y); c.rotate(yaw); c.scale(s,s);
 c.fillStyle='#64748b'; c.beginPath(); c.moveTo(10,-10); c.lineTo(-20,-120); c.lineTo(-40,-120); c.lineTo(-26,-10); c.lineTo(-26,10); c.lineTo(-40,120); c.lineTo(-20,120); c.lineTo(10,10); c.fill();
 c.fillStyle=(hl==='ail'||hl==='all')?'#f59e0b':'#94a3b8'; c.fillRect(-42+ail*4,-118,10,40); c.fillRect(-42-ail*4,78,10,40);
 c.fillStyle='#64748b'; c.beginPath(); c.moveTo(-96,-6); c.lineTo(-112,-44); c.lineTo(-124,-44); c.lineTo(-118,-6); c.lineTo(-118,6); c.lineTo(-124,44); c.lineTo(-112,44); c.lineTo(-96,6); c.fill(); c.fillStyle=(hl==='prof'||hl==='all')?'#f59e0b':'#94a3b8'; c.fillRect(-130,-42,8,84);
 const g=c.createLinearGradient(0,-14,0,14); g.addColorStop(0,'#fff'); g.addColorStop(1,'#cbd5e1'); c.fillStyle=g; c.beginPath(); c.moveTo(-130,-5); c.lineTo(80,-12); c.quadraticCurveTo(112,-8,114,0); c.quadraticCurveTo(112,8,80,12); c.lineTo(-130,5); c.fill();
 c.fillStyle=(hl==='der'||hl==='all')?'#f59e0b':'#0369a1'; c.fillRect(-134,-3,30,6); c.restore(); }
function avionFace(c,x,y,s,roll){ c.save(); c.translate(x,y); c.rotate(roll); c.scale(s,s); c.fillStyle='#64748b'; G.boite(c,-120,-2,240,7,3); c.fill(); c.fillStyle='#f59e0b'; c.save(); c.translate(-108,2); c.rotate(.35); c.fillRect(-12,-2,24,5); c.restore(); c.save(); c.translate(108,2); c.rotate(-.35); c.fillRect(-12,-2,24,5); c.restore();
 c.fillStyle='#0369a1'; c.beginPath(); c.moveTo(-4,-12); c.lineTo(0,-52); c.lineTo(4,-12); c.fill(); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(0,0,16,0,7); c.fill(); c.fillStyle='#1e293b'; c.beginPath(); c.arc(0,-4,8,Math.PI,0); c.fill(); c.restore(); }
function axePanneau(c,x,titre,sous_,col,on){ X.carte(c,x,60,250,230,on?col:'#e2e8f0',on,18,'rgba(255,255,255,.92)'); G.pastille(c,titre,x+125,60,col,13); G.texte(c,sous_,x+125,276,on?col:'#94a3b8',13); }
function sceneGouv(c,W,H,t,etape,prop){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 if(etape<0){ avionDessus(c,430,190,1.15,0,0,'all'); G.pastille(c,'AILERONS',520,44,'#f59e0b',13); X.fl(c,476,58,404,64,'#f59e0b'); G.pastille(c,'PROFONDEUR',150,90,'#f59e0b',13); X.fl(c,170,104,282,150,'#f59e0b'); G.pastille(c,'DÉRIVE',170,300,'#f59e0b',13); X.fl(c,196,286,272,200,'#f59e0b'); return; }
 const os=Math.sin(t*2.2);
 axePanneau(c,20,'ROULIS','les ailerons',CA.c,etape===0||prop); axePanneau(c,285,'TANGAGE','la profondeur',CA.c,etape===1||prop); axePanneau(c,550,'LACET','la dérive',CA.c,etape===2||prop);
 avionFace(c,145,170,.85,(etape===0||prop?os*.35:0)); avionProfil(c,410,175,.9,(etape===1||prop?-os*.22:0),etape===1||prop?os*.5:0); avionDessus(c,675,175,.7,(etape===2||prop?os*.3:0),0,'der');
 if(prop) G.texte(c,'gouverne ↔ axe : la clé du pilotage',410,340,CA.c,16); }
creerAnim('gouvernes','cvGouvernes','capGouvernes','ptsGouvernes',[
 {dur:4200,caption:'STRUCTURE — Trois gouvernes, trois axes : les AILERONS au bout des ailes, la GOUVERNE DE PROFONDEUR sur la queue horizontale, la DÉRIVE sur la queue verticale. Chacune fait tourner l’avion autour d’UN axe.',
  draw(c,p,W,H,t){ sceneGouv(c,W,H,t,-1,false); }},
 {dur:7800,caption:'ACTION — Les AILERONS s’inclinent en sens opposés → l’avion penche : c’est le ROULIS. La PROFONDEUR lève ou baisse le nez : le TANGAGE. La DÉRIVE fait pivoter le nez à gauche/droite : le LACET.',
  draw(c,p,W,H,t){ sceneGouv(c,W,H,t,Math.min(2,Math.floor(p*3)),false); }},
 {dur:6000,caption:'PROPRIÉTÉ — ROULIS = ailerons, TANGAGE = profondeur, LACET = dérive. Un virage propre combine roulis + un peu de lacet. Retiens l’association gouverne ↔ axe : c’est la clé de tout le pilotage !',
  draw(c,p,W,H,t){ sceneGouv(c,W,H,t,3,true); }},
]);
