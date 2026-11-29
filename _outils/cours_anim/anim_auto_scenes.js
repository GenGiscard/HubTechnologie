/* ---------- éléments propres au cours Automobile & sécurité routière ---------- */
const CO={c:'#dc2626',f:'#991b1b',rea:'#dc2626',fre:'#ea580c',act:'#16a34a',pas:'#2563eb'};
function auto(c,x,y,s,col='#2563eb',dedans){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='rgba(0,0,0,.2)'; c.beginPath(); c.ellipse(0,2,64,6,0,0,7); c.fill();
 const g=c.createLinearGradient(0,-50,0,0); g.addColorStop(0,col); g.addColorStop(1,X.rgba(col,.8)); c.fillStyle=g; c.beginPath(); c.moveTo(-66,-8); c.lineTo(-62,-26); c.lineTo(-30,-30); c.lineTo(-12,-52); c.lineTo(28,-52); c.lineTo(46,-30); c.lineTo(66,-24); c.lineTo(68,-8); c.closePath(); c.fill();
 c.fillStyle='#dbeafe'; c.beginPath(); c.moveTo(-24,-32); c.lineTo(-9,-48); c.lineTo(8,-48); c.lineTo(8,-32); c.closePath(); c.moveTo(12,-32); c.lineTo(12,-48); c.lineTo(26,-48); c.lineTo(40,-32); c.closePath(); c.fill();
 if(dedans) dedans(c); c.fillStyle='#fde047'; c.fillRect(62,-22,6,6); c.fillStyle='#ef4444'; c.fillRect(-66,-22,5,6);
 [-40,40].forEach(wx=>{ c.fillStyle='#111827'; c.beginPath(); c.arc(wx,-6,12,0,7); c.fill(); c.fillStyle='#cbd5e1'; c.beginPath(); c.arc(wx,-6,5,0,7); c.fill(); }); c.restore(); }
function enfant(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#f59e0b'; G.boite(c,-8,-34,16,22,6); c.fill(); c.fillStyle='#1e3a8a'; c.fillRect(-7,-12,5,12); c.fillRect(2,-12,5,12); c.fillStyle='#f2c7a5'; c.beginPath(); c.arc(0,-42,8,0,7); c.fill(); c.fillStyle='#3f2a1d'; c.beginPath(); c.arc(0,-45,8,Math.PI,0); c.fill(); c.restore(); }
function ballon(c,x,y,r){ c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#111827'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#111827'; c.beginPath(); c.arc(x,y,r*.35,0,7); c.fill(); }
function route(c,W,y,h,dec=0){ c.fillStyle='#57534e'; c.fillRect(0,y,W,h); c.fillStyle='#fff'; for(let x=(-dec%60+60)%60-60;x<W;x+=60) c.fillRect(x,y+h/2-2,30,4); }

/* ====== ANIM 1 : LA DISTANCE D'ARRÊT ====== */
const PX_M=12; // 12 px par mètre
function sceneDist(c,W,H,t,q,prop){ G.ciel(c,W,H,'#e0f2fe','#f8fafc'); c.fillStyle='#86efac'; c.fillRect(0,250,W,130); route(c,W,190,70);
 const x0=90, xr=x0+14*PX_M, xf=xr+14*PX_M; // début réaction, début freinage, arrêt
 // règle
 c.fillStyle='#fff'; G.boite(c,40,280,740,40,8); c.fill(); for(let m=0;m<=56;m+=2){ const x=x0+m*PX_M*.5*2/2; }
 for(let m=0;m<=50;m+=5){ const x=x0+m*PX_M; if(x>770) break; c.fillStyle='#334155'; c.fillRect(x,282,1.5,m%10?8:14); if(m%10===0) G.texte(c,m+' m',x,312,'#334155',11); }
 const qa=q; const lr=Math.min(1,qa/.45), lf=lisse(sous(qa,.45,1));
 // position de la voiture
 let xc=x0; if(qa>0){ xc=x0+(xr-x0)*lr; if(qa>.45) xc=xr+(xf-xr)*(1-Math.pow(1-sous(qa,.45,1),2)); }
 if(qa>0){ c.fillStyle=X.rgba(CO.rea,.85); c.fillRect(x0,250,Math.min(xc,xr)-x0,10); if(xc>xr){ c.fillStyle=X.rgba(CO.fre,.9); c.fillRect(xr,250,xc-xr,10); } }
 auto(c,xc,236,.9,'#1d4ed8'); enfant(c,xf+120,238,1.2); ballon(c,xf+86,226,9);
 if(qa>.05) G.pastille(c,'RÉACTION ≈ 1 s : 14 m',(x0+xr)/2,160,CO.rea,13); if(qa>.5) G.pastille(c,'FREINAGE : 14 m',(xr+xf)/2,124,CO.fre,13);
 if(qa>=1) G.pastille(c,'ARRÊT : 28 m à 50 km/h',(x0+xf)/2,40,'#0f172a',15);
 if(qa===0) { G.pastille(c,'50 km/h',x0,150,'#1d4ed8',14); }
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='rgba(255,255,255,.95)'; G.boite(c,20,20,780,340,18); c.fill();
  const rows=[['50 km/h',14,14,0],['100 km/h',28,55,0],['50 km/h + 1 s au téléphone',14,14,14]];
  rows.forEach(([n,r,f,tel],i)=>{ const y=80+i*86, sc=6.2; G.texte(c,n,40,y-12,'#0f172a',14,'left'); c.fillStyle=CO.rea; G.boite(c,40,y,r*sc,26,6); c.fill(); c.fillStyle='#7c3aed'; if(tel){ G.boite(c,40+r*sc,y,tel*sc,26,0); c.fill(); } c.fillStyle=CO.fre; G.boite(c,40+(r+tel)*sc,y,f*sc,26,6); c.fill();
   G.texte(c,(r+f+tel)+(i===1?' m':' m'),40+(r+f+tel)*sc+10,y+19,'#0f172a',15,'left'); });
  G.texte(c,'vitesse × 2  →  freinage × 4',600,90,CO.fre,15); G.texte(c,'téléphone : + 14 m sans freiner',600,266,'#7c3aed',13.5);
  c.globalAlpha=1; } }
creerAnim('distance','cvDistance','capDistance','ptsDistance',[
 {dur:4200,caption:'STRUCTURE — Un enfant surgit derrière le ballon. La voiture roule à 50 km/h. Deux étapes AVANT l’arrêt : le cerveau doit RÉAGIR (≈ 1 seconde), puis les freins doivent FREINER. Chaque étape mange des mètres.',
  draw(c,p,W,H,t){ sceneDist(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Pendant la RÉACTION (segment rouge), la voiture NE RALENTIT PAS : 14 m avalés à pleine vitesse. Puis le FREINAGE (segment orange) : encore 14 m. Total à 50 km/h : 28 mètres pour s’arrêter.',
  draw(c,p,W,H,t){ sceneDist(c,W,H,t,Math.max(.001,p),0); }},
 {dur:7000,caption:'PROPRIÉTÉ — Distance d’arrêt = réaction + freinage. Et attention : le freinage QUADRUPLE quand la vitesse double ! À 50 km/h : 28 m. À 100 km/h : 83 m. Une seconde d’inattention au téléphone ajoute encore 14 m à 50 km/h. Les limitations de vitesse, c’est de la géométrie, pas de la décoration.',
  draw(c,p,W,H,t){ sceneDist(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : SÉCURITÉ ACTIVE / PASSIVE ====== */
function obstacle(c,x,y){ c.fillStyle='#f97316'; c.beginPath(); c.moveTo(x-16,y); c.lineTo(x,y-40); c.lineTo(x+16,y); c.fill(); c.fillStyle='#fff'; c.fillRect(x-9,y-22,18,5); c.fillRect(x-12,y-11,24,4); }
function sceneAP(c,W,H,t,q,prop){ X.fond(c,W,H,'#f8fafc','#ffffff');
 const voies=[[30,'ABS + pneus neufs',CO.act],[200,'freins fatigués, pneus lisses',CO.c]];
 voies.forEach(([y,n,col],i)=>{ X.carte(c,16,y,788,150,'#e2e8f0',false,16,'rgba(255,255,255,.9)'); route(c,W-40,y+80,52); G.pastille(c,n,160,y,col,12.5); obstacle(c,640,y+122);
  const fin=i===0?560:650, x=100+(fin-100)*(1-Math.pow(1-clamp(q),2)); auto(c,i===1&&q>.92?Math.min(x,592):x,y+120,.8,i?'#64748b':'#2563eb');
  if(q>.25){ c.strokeStyle='rgba(17,24,39,.5)'; c.lineWidth=3; c.beginPath(); c.moveTo(Math.max(100,x-260*sous(q,.25,1)),y+122); c.lineTo(x-30,y+122); c.stroke(); }
  if(q>=.95){ if(i===0){ X.verdict(c,700,y+70,true,16); G.pastille(c,'sécurité ACTIVE : accident ÉVITÉ',420,y+38,CO.act,13); }
   else { G.halo(c,622,y+96,50,'rgba(239,68,68,.45)'); G.pastille(c,'sécurité PASSIVE : ceinture, airbag, carrosserie',420,y+38,CO.pas,13); } } });
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='rgba(255,255,255,.95)'; G.boite(c,16,20,788,340,18); c.fill();
  [[40,'SÉCURITÉ ACTIVE','ÉVITE l’accident',['freins, ABS, pneus','éclairage, aides'],CO.act],[420,'SÉCURITÉ PASSIVE','PROTÈGE quand il arrive',['ceinture, airbags','zones déformables'],CO.pas]].forEach(([x,t1,t2,l,col])=>{ X.carte(c,x,46,360,200,col,false,18); G.texte(c,t1,x+180,84,col,17); G.texte(c,t2,x+180,112,'#0f172a',15); X.lignes(c,l,x+180,154,'#475569',14,26); });
  G.pastille(c,'1re défense : le COMPORTEMENT du conducteur',410,300,'#0f172a',14); c.globalAlpha=1; } }
creerAnim('actifpassif','cvActifPassif','capActifPassif','ptsActifPassif',[
 {dur:4000,caption:'STRUCTURE — Même scénario, deux destins. En haut : une voiture avec ABS et pneus neufs. En bas : freins fatigués, pneus lisses. Devant chacune : le même obstacle.',
  draw(c,p,W,H,t){ sceneAP(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Freinage d’urgence ! La sécurité ACTIVE fait son travail : la voiture du haut s’arrête avant l’obstacle — accident ÉVITÉ. Celle du bas glisse trop loin… c’est alors la sécurité PASSIVE qui prend le relais : ceinture, airbag, zone déformable absorbent le choc.',
  draw(c,p,W,H,t){ sceneAP(c,W,H,t,lisse(sous(p,0,.85)),0); }},
 {dur:7000,caption:'PROPRIÉTÉ — Deux lignes de défense complémentaires : la sécurité ACTIVE évite l’accident (freins, pneus, éclairage, aides), la sécurité PASSIVE protège quand il arrive quand même (ceinture, airbags, zones déformables). Et la première défense de toutes reste… le comportement du conducteur.',
  draw(c,p,W,H,t){ sceneAP(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : LA CEINTURE ET L'INERTIE ====== */
function passager(c,dx,ceint,rot){ c.save(); c.translate(-4+dx,-34); c.rotate(rot); c.fillStyle='#f97316'; G.boite(c,-7,-6,14,24,6); c.fill(); c.fillStyle='#f2c7a5'; c.beginPath(); c.arc(2,-14,8,0,7); c.fill();
 if(ceint){ c.strokeStyle='#111827'; c.lineWidth=3; c.beginPath(); c.moveTo(-6,-4); c.lineTo(7,16); c.stroke(); } c.restore(); }
function sceneCeint(c,W,H,t,q,prop){ X.fond(c,W,H,'#f8fafc','#ffffff'); const choc=sous(q,.35,.42);
 [[30,true,'ceinture bouclée',CO.act],[200,false,'NON attaché',CO.c]].forEach(([y,ceint,n,col],i)=>{ X.carte(c,16,y,788,150,'#e2e8f0',false,16,'rgba(255,255,255,.9)'); route(c,W-40,y+100,40); G.pastille(c,n,120,y,col,12.5);
  c.fillStyle='#78716c'; c.fillRect(640,y+18,30,122); c.fillStyle='#a8a29e'; for(let k=0;k<5;k++) c.fillRect(640,y+22+k*24,30,2);
  const xc=q<.38?140+460*(q/.38):600-6*Math.sin(sous(q,.38,.5)*Math.PI);
  const ap=sous(q,.38,.6), dx=ceint?10*Math.sin(ap*Math.PI):30*lisse(ap), rot=ceint?.25*Math.sin(ap*Math.PI):.6*lisse(ap);
  auto(c,xc,y+118,.95,i?'#64748b':'#2563eb',cc=>passager(cc,dx,ceint,rot));
  if(q>.38&&q<.55) G.halo(c,634,y+80,60,'rgba(239,68,68,.35)');
  if(q>.6){ if(ceint) G.pastille(c,'retenu : effort réparti',360,y+38,CO.act,13); else G.pastille(c,'projeté vers le pare-brise',360,y+38,CO.c,13); } });
 if(q>.36&&q<.7) G.pastille(c,'CHOC à 50 km/h',730,186,'#0f172a',13);
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='rgba(255,255,255,.95)'; G.boite(c,16,20,788,340,18); c.fill(); G.texte(c,'L’INERTIE',410,76,CO.f,24); G.texte(c,'un corps en mouvement CONTINUE en mouvement',410,110,'#0f172a',16);
  ['ceinture','airbag','zone déformable'].forEach((n,k)=>G.pastille(c,n,230+k*180,170,CO.pas,14)); G.texte(c,'étalent le choc dans le temps',410,218,'#475569',15);
  G.pastille(c,'risque d’être tué ÷ 3',410,270,CO.act,17); G.texte(c,'à l’avant COMME à l’arrière',410,316,'#475569',14); c.globalAlpha=1; } }
creerAnim('ceinture','cvCeinture','capCeinture','ptsCeinture',[
 {dur:4000,caption:'STRUCTURE — Deux voitures à 50 km/h, deux passagers. En haut : ceinture bouclée. En bas : passager NON attaché. Tout va bien… jusqu’au choc contre le mur.',
  draw(c,p,W,H,t){ sceneCeint(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — CHOC ! La voiture s’arrête net… mais les CORPS, eux, continuent à 50 km/h : c’est l’INERTIE. En haut, la ceinture retient le passager et répartit l’effort. En bas, le passager est projeté vers le pare-brise.',
  draw(c,p,W,H,t){ sceneCeint(c,W,H,t,p,0); }},
 {dur:6800,caption:'PROPRIÉTÉ — Un corps en mouvement CONTINUE en mouvement : l’inertie ne se négocie pas. La ceinture (+ l’airbag + la zone déformable qui s’écrase exprès) étale le choc dans le temps et divise par 3 le risque d’être tué — à l’avant COMME à l’arrière.',
  draw(c,p,W,H,t){ sceneCeint(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
