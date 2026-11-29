/* ---------- éléments propres au cours Espace & satellites ---------- */
const CE3={c:'#4338ca',f:'#3730a3',act:'#ea580c',rea:'#16a34a'};
function espace(c,W,H,t){ const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,'#020617'); g.addColorStop(1,'#1e1b4b'); c.fillStyle=g; c.fillRect(0,0,W,H); for(let k=0;k<60;k++){ c.globalAlpha=.4+.6*Math.abs(Math.sin(t*.8+k)); c.fillStyle='#fff'; c.fillRect((k*137)%W,(k*71)%H,1.6,1.6); } c.globalAlpha=1; }
function fusee(c,x,y,s,etages=2,feu=0,t=0){ c.save(); c.translate(x,y); c.scale(s,s);
 if(feu>0){ for(let k=0;k<3;k++){ const l=(40+20*Math.sin(t*30+k))*feu; const g=c.createLinearGradient(0,0,0,l+20); g.addColorStop(0,'#fef08a'); g.addColorStop(.5,'#f97316'); g.addColorStop(1,'rgba(239,68,68,0)'); c.fillStyle=g; c.beginPath(); c.moveTo(-12+k*12-6,0); c.quadraticCurveTo(-12+k*12,l*1.2,-12+k*12+6,0); c.fill(); } }
 if(etages>=2){ c.fillStyle='#e2e8f0'; G.boite(c,-18,-70,36,70,3); c.fill(); c.fillStyle='#334155'; c.beginPath(); c.moveTo(-18,-14); c.lineTo(-30,4); c.lineTo(-18,0); c.moveTo(18,-14); c.lineTo(30,4); c.lineTo(18,0); c.fill(); c.fillStyle='#4338ca'; c.fillRect(-18,-40,36,6); }
 const y2=etages>=2?-70:0; c.fillStyle='#f8fafc'; G.boite(c,-14,y2-60,28,60,3); c.fill(); c.fillStyle='#dc2626'; c.beginPath(); c.moveTo(-14,y2-60); c.quadraticCurveTo(0,y2-96,14,y2-60); c.fill(); c.fillStyle='#38bdf8'; c.beginPath(); c.arc(0,y2-40,6,0,7); c.fill(); c.restore(); }

/* ====== ANIM 1 : ACTION-RÉACTION ====== */
function sceneFusee(c,W,H,t,etape,q){
 if(etape<2){ G.ciel(c,W,H,'#bfdbfe','#eff6ff'); c.fillStyle='#a8a29e'; c.fillRect(0,330,W,50); c.fillStyle='#57534e'; c.fillRect(330,316,160,16); c.strokeStyle='#64748b'; c.lineWidth=4; c.beginPath(); c.moveTo(470,316); c.lineTo(470,120); c.moveTo(470,160); c.lineTo(440,160); c.stroke();
  const mont=etape===1?Math.pow(sous(q,.2,1),2)*150:0, y=316-mont; fusee(c,410,y,1,2,etape===1?Math.min(1,q*3):0,t);
  if(etape===1&&q>.1){ for(let k=0;k<14;k++){ const a=(t*1.5+k/14)%1; c.fillStyle=`rgba(203,213,225,${.7*(1-a)})`; c.beginPath(); c.arc(410+(k%2?1:-1)*a*160,330-8*a,10+a*24,0,7); c.fill(); }
   G.fleche(c,370,y+30,370,y+110,CE3.act,7); G.texte(c,'ACTION : les gaz vers le bas',360,y+70,CE3.act,14,'right'); G.fleche(c,450,y-60,450,y-140,CE3.rea,7); G.texte(c,'RÉACTION : la fusée vers le haut',462,y-100,CE3.rea,14,'left');
   // ballon
   X.carte(c,600,30,200,120,'#e2e8f0',false,14,'rgba(255,255,255,.92)'); const bx=700+((t*60)%60); c.fillStyle='#f43f5e'; c.beginPath(); c.ellipse(bx,86,26,20,0,0,7); c.fill(); c.fillStyle='rgba(203,213,225,.9)'; for(let k=0;k<3;k++){ c.beginPath(); c.arc(bx-34-k*10,86,4+k,0,7); c.fill(); } G.texte(c,'comme un ballon qu’on lâche',700,138,'#475569',11.5); }
  if(etape===0){ G.pastille(c,'dans l’espace : ni air, ni sol…',190,120,CE3.c,14); G.texte(c,'sur quoi pousser ?',190,160,'#334155',15); }
  return; }
 espace(c,W,H,t); const sep=lisse(sous(q,.15,.6));
 fusee(c,460,200-40*sep,1.1,1,1,t); c.save(); c.translate(460-30*sep,200+77+60*sep); c.rotate(.5*sep); c.globalAlpha=1-.4*sep; fusee(c,0,0,1.1,2,0,t); c.restore();
 c.fillStyle='#e2e8f0'; c.globalAlpha=1;
 G.pastille(c,'ACTION-RÉACTION : marche même dans le vide',260,50,CE3.rea,13.5); if(sep>.3) G.pastille(c,'étage vide LARGUÉ',300,310,CE3.act,13); }
creerAnim('fusee','cvFusee','capFusee','ptsFusee',[
 {dur:4400,caption:'STRUCTURE — La fusée sur son pas de tir. Question piège : dans l’espace, il n’y a NI air NI sol… sur quoi va-t-elle « pousser » pour avancer ? Réponse : sur RIEN. Elle va éjecter de la matière.',draw(c,p,W,H,t){ sceneFusee(c,W,H,t,0,p); }},
 {dur:7000,caption:'ACTION — Allumage ! Les moteurs éjectent des GAZ vers le bas à très grande vitesse (l’ACTION)… et les gaz poussent la fusée vers le haut (la RÉACTION). Comme un ballon qu’on lâche : l’air sort d’un côté, le ballon file de l’autre.',draw(c,p,W,H,t){ sceneFusee(c,W,H,t,1,p); }},
 {dur:6400,caption:'PROPRIÉTÉ — Le principe d’ACTION-RÉACTION fonctionne PARTOUT, même dans le vide : éjecter de la matière d’un côté = être poussé de l’autre. Détail malin : les ÉTAGES vides sont largués en route — pourquoi soulever des réservoirs vides jusqu’en orbite ?',draw(c,p,W,H,t){ sceneFusee(c,W,H,t,2,p); }},
]);

/* ====== ANIM 2 : LE CANON DE NEWTON ====== */
const TX=410, TY=250, TR=120;
function terre(c,x,y,r){ const g=c.createRadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r); g.addColorStop(0,'#60a5fa'); g.addColorStop(1,'#1e3a8a'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.fillStyle='#22c55e'; c.beginPath(); c.ellipse(x-30,y-20,40,24,.4,0,7); c.ellipse(x+40,y+30,30,40,-.3,0,7); c.fill(); }
function trajTir(v,n){ const r0=TR+26, vc=1.6, GM=r0*vc*vc; let px=0, py=-r0, ux=v*vc, uy=0, ang=0, prev=Math.atan2(py,px); const pts=[[TX+px,TY+py]];
 for(let i=0;i<n;i++){ const r=Math.hypot(px,py); if(r<TR) break; const a=GM/(r*r); ux-=a*px/r; uy-=a*py/r; px+=ux; py+=uy; const an=Math.atan2(py,px); let d=an-prev; if(d>Math.PI) d-=2*Math.PI; if(d<-Math.PI) d+=2*Math.PI; ang+=d; prev=an; pts.push([TX+px,TY+py]); if(Math.abs(ang)>=2*Math.PI) break; } return pts; }
let TRAJS=null; function trajs(){ if(!TRAJS) TRAJS=[trajTir(.72,4000),trajTir(.88,4000),trajTir(1,6000)]; return TRAJS; }
function sceneOrbite(c,W,H,t,n,f,prop){ espace(c,W,H,t); terre(c,TX,TY,TR);
 c.fillStyle='#78716c'; c.beginPath(); c.moveTo(TX-30,TY-TR+8); c.lineTo(TX,TY-TR-26); c.lineTo(TX+30,TY-TR+8); c.fill(); c.fillStyle='#1f2937'; G.boite(c,TX-4,TY-TR-34,22,10,3); c.fill();
 const T=trajs(), cols=['#f87171','#fbbf24','#4ade80'], noms=['tir 1 : lent','tir 2 : plus rapide','tir 3 : 28 000 km/h'];
 for(let i=0;i<Math.min(n,3);i++){ const pts=T[i], m=i<n-1||prop?pts.length:Math.max(2,Math.floor(pts.length*f)); X.trace(c,pts.slice(0,m),cols[i],3,i===2?null:[6,4]); const q=pts[m-1]; c.fillStyle=cols[i]; c.beginPath(); c.arc(q[0],q[1],6,0,7); c.fill(); G.pastille(c,noms[i],120+i*0,60+i*36,cols[i],12.5,'#0f172a'); }
 if(n===0) G.pastille(c,'tout objet lancé finit par TOMBER…',410,40,'#a5b4fc',13,'#0f172a');
 if(prop){ const a=t*.8; const R2=TR+40; const sx=TX+R2*Math.cos(a), sy=TY+R2*Math.sin(a); c.fillStyle='#e2e8f0'; c.fillRect(sx-14,sy-3,28,6); c.fillStyle='#60a5fa'; c.fillRect(sx-24,sy-8,8,16); c.fillRect(sx+16,sy-8,8,16);
  G.pastille(c,'en orbite = en CHUTE PERMANENTE',640,60,'#4ade80',13.5,'#0f172a'); G.texte(c,'ISS : 400 km, 28 000 km/h',660,100,'#c7d2fe',13); G.texte(c,'les astronautes TOMBENT avec la station',640,330,'#c7d2fe',13); } }
creerAnim('orbite','cvOrbite','capOrbite','ptsOrbite',[
 {dur:4400,caption:'STRUCTURE — L’expérience de Newton : un canon au sommet d’une montagne géante. Si on lance un objet horizontalement… il finit toujours par TOMBER. Mais tout dépend de la VITESSE de lancement.',draw(c,p,W,H,t){ sceneOrbite(c,W,H,t,0,0,false); }},
 {dur:9000,caption:'ACTION — Tir n°1, LENT : l’objet tombe vite au sol. Tir n°2, plus rapide : il va plus loin… mais retombe. Tir n°3, à 28 000 km/h : il tombe TOUJOURS… mais la Terre, ronde, se dérobe sous lui exactement au même rythme. Il ne touche jamais le sol !',draw(c,p,W,H,t){ const n=1+Math.min(2,Math.floor(p*3)); sceneOrbite(c,W,H,t,n,lisse(p*3-(n-1)),false); }},
 {dur:7000,caption:'PROPRIÉTÉ — Être en orbite = être en CHUTE PERMANENTE autour de la Terre. C’est pour ça que les astronautes de l’ISS flottent : ils ne sont pas « sans gravité », ils TOMBENT en continu avec leur station, à 28 000 km/h, 400 km au-dessus de nos têtes.',draw(c,p,W,H,t){ sceneOrbite(c,W,H,t,3,1,true); }},
]);

/* ====== ANIM 3 : LE GPS ====== */
function satellite(c,x,y,col){ c.fillStyle='#e2e8f0'; G.boite(c,x-8,y-8,16,16,3); c.fill(); c.fillStyle=col; c.fillRect(x-30,y-5,20,10); c.fillRect(x+10,y-5,20,10); c.strokeStyle='#94a3b8'; c.lineWidth=1; c.strokeRect(x-30,y-5,20,10); c.strokeRect(x+10,y-5,20,10); }
const SATS=[[150,70,'#2563eb'],[420,40,'#7c3aed'],[680,80,'#0d9488']], MOI=[440,280];
function sceneGps(c,W,H,t,n,prop){ espace(c,W,H,t); c.fillStyle='#14532d'; c.beginPath(); c.ellipse(410,640,700,340,0,0,7); c.fill();
 SATS.forEach(([x,y,col],i)=>{ satellite(c,x,y,col); if(n===0||prop){ G.texte(c,'« je suis ICI, il est TELLE heure »',x,y+30,'#c7d2fe',11); } });
 c.fillStyle='#0f172a'; G.boite(c,MOI[0]-9,MOI[1]-16,18,32,4); c.fill(); c.fillStyle='#86efac'; G.boite(c,MOI[0]-6,MOI[1]-12,12,22,2); c.fill();
 const nb=prop?2:n; for(let i=0;i<nb;i++){ const [x,y,col]=SATS[i], r=Math.hypot(MOI[0]-x,MOI[1]-y); c.strokeStyle=col; c.lineWidth=2.5; c.setLineDash(i===nb-1&&!prop?[]:[6,5]); c.beginPath(); c.arc(x,y,r,0,7); c.stroke(); c.setLineDash([]);
  if(!prop){ const a=Math.atan2(MOI[1]-y,MOI[0]-x); X.fl(c,x,y,x+(r-16)*Math.cos(a),y+(r-16)*Math.sin(a),X.rgba(col,.8),2,10); G.texte(c,'distance = vitesse × retard',i===2?x-40:x+40,y+(i===1?110:60),col,11.5,i===2?'right':'left'); } }
 if(n>=3&&!prop){ G.halo(c,MOI[0],MOI[1],40,'rgba(250,204,21,.6)'); G.pastille(c,'3 cercles : UN seul point, TOI',600,330,'#ca8a04',13,'#0f172a'); }
 if(n===2&&!prop) G.pastille(c,'2 cercles : 2 points possibles',600,330,'#e2e8f0',13,'#0f172a');
 if(prop){ G.pastille(c,'tunnel : moins de 3 satellites → le GPS divague',300,330,'#f87171',13,'#0f172a'); G.pastille(c,'horloges corrigées de la relativité d’Einstein',560,200,'#a5b4fc',12.5,'#0f172a'); } }
creerAnim('gps','cvGps','capGps','ptsGps',[
 {dur:4400,caption:'STRUCTURE — Ton téléphone n’ÉMET rien vers les satellites : il ÉCOUTE. Là-haut, une constellation de ~30 satellites diffuse en continu un message ultra simple : « je suis ICI, et il est exactement TELLE heure ».',draw(c,p,W,H,t){ sceneGps(c,W,H,t,0,false); }},
 {dur:8400,caption:'ACTION — Le signal radio file à 300 000 km/s. Ton téléphone mesure le RETARD de chaque signal → il en déduit sa DISTANCE à chaque satellite. Une distance = un cercle de positions possibles. Deux cercles = deux points. TROIS cercles… un seul point : TOI.',draw(c,p,W,H,t){ sceneGps(c,W,H,t,1+Math.min(2,Math.floor(p*3)),false); }},
 {dur:7600,caption:'PROPRIÉTÉ — Avec au moins 3-4 satellites captés, la position tombe au mètre près (le 4ème corrige l’horloge du téléphone). Moins de 3 satellites — dans un tunnel, un canyon urbain — et le GPS DIVAGUE. Détail vertigineux : les horloges des satellites sont si précises qu’on doit corriger… les effets de la relativité d’Einstein !',draw(c,p,W,H,t){ sceneGps(c,W,H,t,2,true); }},
]);
