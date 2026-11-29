/* ---------- éléments propres au cours Transports & mobilité ---------- */
const CT={c:'#15803d',f:'#166534',route:'#ea580c',rail:'#7c3aed',eau:'#0284c7',ciel:'#0ea5e9'};
function voiture(c,x,y,s,col='#ef4444'){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='rgba(0,0,0,.18)'; c.beginPath(); c.ellipse(0,2,30,4,0,0,7); c.fill();
 c.fillStyle=col; G.boite(c,-30,-18,60,14,5); c.fill(); c.beginPath(); c.moveTo(-16,-18); c.lineTo(-10,-30); c.lineTo(12,-30); c.lineTo(20,-18); c.fill(); c.fillStyle='#bfdbfe'; c.beginPath(); c.moveTo(-12,-19); c.lineTo(-8,-27); c.lineTo(0,-27); c.lineTo(0,-19); c.moveTo(3,-19); c.lineTo(3,-27); c.lineTo(10,-27); c.lineTo(15,-19); c.fill();
 [-18,18].forEach(wx=>{ c.fillStyle='#111827'; c.beginPath(); c.arc(wx,-4,6.5,0,7); c.fill(); c.fillStyle='#cbd5e1'; c.beginPath(); c.arc(wx,-4,2.5,0,7); c.fill(); }); c.restore(); }
function tgv(c,x,y,s,n=3){ c.save(); c.translate(x,y); c.scale(s,s); for(let k=0;k<n;k++){ const x0=-k*74; c.fillStyle='#f8fafc'; if(k===0){ c.beginPath(); c.moveTo(x0-34,-6); c.lineTo(x0-34,-30); c.lineTo(x0+10,-30); c.quadraticCurveTo(x0+40,-24,x0+46,-6); c.closePath(); c.fill(); } else { G.boite(c,x0-34,-30,70,24,5); c.fill(); }
  c.fillStyle='#7c3aed'; c.fillRect(x0-34,-14,k===0?76:70,4); c.fillStyle='#1e293b'; for(let w=0;w<4;w++) G.boite(c,x0-28+w*15,-26,10,7,2), c.fill(); if(k===0){ c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(x0+16,-28); c.quadraticCurveTo(x0+34,-24,x0+38,-16); c.lineTo(x0+16,-16); c.fill(); } } c.restore(); }
function avion(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s);
 c.fillStyle='#0369a1'; c.beginPath(); c.moveTo(-34,-4); c.lineTo(-48,-26); c.lineTo(-38,-26); c.lineTo(-22,-6); c.fill();
 const g=c.createLinearGradient(0,-9,0,9); g.addColorStop(0,'#ffffff'); g.addColorStop(1,'#cbd5e1'); c.fillStyle=g; c.beginPath(); c.moveTo(-46,-4); c.lineTo(30,-8); c.quadraticCurveTo(50,-6,50,0); c.quadraticCurveTo(48,7,30,8); c.lineTo(-40,6); c.closePath(); c.fill();
 c.fillStyle='#0ea5e9'; c.beginPath(); c.moveTo(4,2); c.lineTo(-18,18); c.lineTo(-8,18); c.lineTo(18,3); c.fill(); c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(38,-5); c.quadraticCurveTo(46,-4,47,-1); c.lineTo(38,-1); c.fill();
 c.fillStyle='#0ea5e9'; for(let k=0;k<7;k++){ c.beginPath(); c.arc(-24+k*8,-1,1.6,0,7); c.fill(); } c.restore(); }
function peniche(c,x,y,s,n){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(-90,-14); c.lineTo(80,-14); c.lineTo(94,-2); c.lineTo(80,6); c.lineTo(-86,6); c.closePath(); c.fill(); c.fillStyle='#f8fafc'; G.boite(c,-88,-36,22,22,3); c.fill();
 const cols=['#ef4444','#f59e0b','#22c55e','#3b82f6']; for(let k=0;k<n;k++){ c.fillStyle=cols[k%4]; G.boite(c,-60+k*34,-32,30,18,2); c.fill(); c.fillStyle=cols[(k+2)%4]; G.boite(c,-60+k*34,-50,30,17,2); c.fill(); } c.restore(); }

/* ====== ANIM 1 : LES QUATRE FAMILLES ====== */
const VOIES=[['AÉRIEN',CT.ciel,22,'longues distances'],['FERROVIAIRE',CT.rail,108,'rapide et massif'],['ROUTIER',CT.route,194,'porte-à-porte'],['FLUVIAL',CT.eau,280,'charges énormes']];
function sceneFamilles(c,W,H,t,run,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 // ciel
 let g=c.createLinearGradient(0,22,0,100); g.addColorStop(0,'#bae6fd'); g.addColorStop(1,'#e0f2fe'); c.fillStyle=g; G.boite(c,10,22,800,80,14); c.fill(); c.fillStyle='#94a3b8'; c.fillRect(30,92,80,6); c.fillStyle='#cbd5e1'; c.fillRect(700,92,90,6); G.texte(c,'aéroports',750,88,'#64748b',11);
 // rail
 c.fillStyle='#f5f5f4'; G.boite(c,10,108,800,80,14); c.fill(); c.fillStyle='#a8a29e'; for(let x=20;x<800;x+=18) c.fillRect(x,160,8,14); c.fillStyle='#57534e'; c.fillRect(10,160,800,3); c.fillRect(10,170,800,3);
 // route
 c.fillStyle='#e7e5e4'; G.boite(c,10,194,800,80,14); c.fill(); c.fillStyle='#57534e'; c.fillRect(10,226,800,40); c.fillStyle='#fff'; for(let x=20;x<800;x+=50) c.fillRect(x,245,26,3);
 // canal
 g=c.createLinearGradient(0,300,0,360); g.addColorStop(0,'#7dd3fc'); g.addColorStop(1,'#0284c7'); c.fillStyle='#bbf7d0'; G.boite(c,10,280,800,84,14); c.fill(); c.fillStyle=g; c.fillRect(10,304,800,44); c.strokeStyle='rgba(255,255,255,.6)'; c.lineWidth=2; for(let k=0;k<10;k++){ const x=(k*83+t*12)%780+20; c.beginPath(); c.moveTo(x,322+(k%3)*8); c.lineTo(x+18,322+(k%3)*8); c.stroke(); }
 const d=run?t:0, X0=150; const pos=(v,L)=>X0+((d*v)%L);
 avion(c,run?pos(150,700):X0,58,1); tgv(c,run?pos(110,760):X0+60,166,.9); voiture(c,run?pos(55,720):X0,262,1); c.save(); voiture(c,run?pos(55,720)-90:X0-90,262,.9,'#f59e0b'); c.restore(); peniche(c,run?pos(14,700):X0+60,322,1,4);
 VOIES.forEach(([n,col,y,fort])=>{ G.pastille(c,n,70,y+16,col,12); if(prop>0){ c.globalAlpha=prop; G.pastille(c,fort,720,y+40,col,13); c.globalAlpha=1; } });
 if(run&&!prop) G.pastille(c,'= des dizaines de camions',560,292,CT.eau,12.5); }
creerAnim('familles','cvFamilles','capFamilles','ptsFamilles',[
 {dur:3600,caption:'STRUCTURE — Quatre familles, quatre infrastructures : la ROUTE, le RAIL, l’EAU (ports et canaux) et le CIEL (aéroports). Sans son infrastructure, aucun mode ne peut circuler.',
  draw(c,p,W,H,t){ sceneFamilles(c,W,H,t,false,0); }},
 {dur:6400,caption:'ACTION — Tout le monde part ! Regarde les allures : l’avion file, le TGV suit de près, la voiture avance… et la péniche prend son temps — mais observe sa CHARGE : elle porte à elle seule autant que des dizaines de camions.',
  draw(c,p,W,H,t){ sceneFamilles(c,W,H,t,true,0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Chaque famille a son point fort : le ROUTIER va partout (porte-à-porte), le FERROVIAIRE est rapide et massif, le FLUVIAL porte des charges énormes pour peu d’énergie, l’AÉRIEN écrase les longues distances. Le bon transport dépend… du besoin !',
  draw(c,p,W,H,t){ sceneFamilles(c,W,H,t,false,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LES CRITÈRES ====== */
const CANDS=[['avion',CT.ciel],['TGV',CT.rail],['voiture',CT.route]];
const CRIT=[['TEMPS TOTAL',[.42,.45,1],['≈ 3 h (2 h d’aéroport)','≈ 3 h 20','≈ 7 h 30']],['CO₂ PAR VOYAGEUR',[1,.035,.85],['énorme','30 fois moins','élevé']],['COÛT',[.7,.55,.9],['élevé','raisonnable','élevé']]];
function sceneCriteres(c,W,H,t,q,prop){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 G.texte(c,'Paris → Marseille  ·  environ 780 km',410,28,'#334155',15);
 if(q<=0&&!prop){ CANDS.forEach(([n,col],i)=>{ const x=190+i*220; X.carte(c,x-80,90,160,130,col,false,18); c.save(); if(i===0) avion(c,x,150,1.1); else if(i===1) tgv(c,x+6,166,.9,1); else voiture(c,x,170,1.4); c.restore(); G.texte(c,n,x,206,col,16); });
  G.pastille(c,'le mieux… SELON QUOI ?',410,290,CT.c,17); return; }
 const x0=210, wmax=300;
 CRIT.forEach(([nom,v,txt],j)=>{ const y0=58+j*104; G.texte(c,nom,20,y0+4,'#0f172a',13.5,'left');
  CANDS.forEach(([n,col],i)=>{ const y=y0+16+i*26, w=wmax*v[i]*clamp(q*1.25-j*.12), best=(j===0&&i===0)||(j>=1&&i===1);
   G.texte(c,n,x0-12,y+14,col,13,'right'); c.fillStyle='#ede9fe'; G.boite(c,x0,y,wmax,18,9); c.fill(); if(w>0){ c.fillStyle=col; G.boite(c,x0,y,Math.max(18,w),18,9); c.fill(); }
   if(q>=.95||prop) G.texte(c,txt[i],x0+Math.max(18,wmax*v[i])+8,y+14,'#475569',11.5,'left'); if(prop&&best) X.verdict(c,x0-80,y+9,true,9); }); });
 if(prop>0){ c.globalAlpha=prop; X.carte(c,600,70,206,250,CT.c,false,18); X.lignes(c,['PAS de transport','parfait'],703,106,CT.f,16,22); X.lignes(c,['1. lister ses critères','2. comparer','3. trancher'],703,166,'#334155',13.5,24);
  X.lignes(c,['Paris–Marseille : TGV','Atlantique : avion'],703,262,'#475569',12.5,20); c.globalAlpha=1; } }
creerAnim('criteres','cvCriteres','capCriteres','ptsCriteres',[
 {dur:4000,caption:'STRUCTURE — Le match Paris–Marseille (environ 780 km) : trois candidats — l’avion, le TGV, la voiture. Pour les départager, on ne demande pas « lequel est le mieux ? » mais « le mieux SELON QUOI ? » : les CRITÈRES.',
  draw(c,p,W,H,t){ sceneCriteres(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Les barres parlent : en TEMPS TOTAL (avec les 2 h d’aéroport !), le TGV fait quasi jeu égal avec l’avion. En CO₂, le TGV écrase tout le monde : environ 30 fois moins que l’avion. En coût, il reste raisonnable.',
  draw(c,p,W,H,t){ sceneCriteres(c,W,H,t,lisse(p),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Il n’existe PAS de transport parfait : chaque mode gagne sur certains critères et perd sur d’autres. Bien choisir = lister ses critères (temps ? prix ? planète ?), comparer… et trancher. Sur Paris–Marseille, le TGV rafle la mise — mais pour traverser l’Atlantique, l’avion reste seul en piste !',
  draw(c,p,W,H,t){ sceneCriteres(c,W,H,t,1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 3 : LA MULTIMODALITÉ ====== */
function velo2(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.strokeStyle='#111827'; c.lineWidth=3; [-16,16].forEach(wx=>{ c.beginPath(); c.arc(wx,-10,10,0,7); c.stroke(); }); c.strokeStyle=CT.c; c.lineWidth=3.5; c.beginPath(); c.moveTo(-16,-10); c.lineTo(-2,-10); c.lineTo(10,-24); c.lineTo(-6,-24); c.closePath(); c.moveTo(10,-24); c.lineTo(16,-10); c.stroke(); c.fillStyle='#16a34a'; c.beginPath(); c.arc(-4,-40,7,0,7); c.fill(); c.strokeStyle='#16a34a'; c.lineWidth=5; c.beginPath(); c.moveTo(-4,-34); c.lineTo(-2,-14); c.stroke(); c.restore(); }
function tram(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#0d9488'; G.boite(c,-40,-30,80,26,8); c.fill(); c.fillStyle='#ccfbf1'; for(let w=0;w<4;w++){ G.boite(c,-32+w*18,-25,12,10,2); c.fill(); } c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(0,-30); c.lineTo(10,-44); c.stroke(); c.fillStyle='#111827'; [-24,24].forEach(wx=>{ c.beginPath(); c.arc(wx,-3,4,0,7); c.fill(); }); c.restore(); }
function maison(c,x,y,col){ c.fillStyle='#fef3c7'; c.fillRect(x-20,y-26,40,26); c.fillStyle=col; c.beginPath(); c.moveTo(x-26,y-24); c.lineTo(x,y-44); c.lineTo(x+26,y-24); c.fill(); c.fillStyle='#92400e'; c.fillRect(x-5,y-14,10,14); }
function bureau(c,x,y){ c.fillStyle='#93c5fd'; c.fillRect(x-22,y-64,44,64); c.fillStyle='#1e3a8a'; for(let r=0;r<5;r++) for(let k=0;k<3;k++) c.fillRect(x-16+k*12,y-58+r*12,7,7); }
const SEGS=[[[60,300],[180,300]],[[180,300],[200,300],[260,190],[560,190],[620,300],[640,300]],[[640,300],[760,300]]];
function sceneMulti(c,W,H,t,etape,q,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 // centre-ville embouteillé
 c.fillStyle='#e2e8f0'; G.boite(c,280,250,260,90,16); c.fill(); for(let k=0;k<6;k++){ c.fillStyle='#cbd5e1'; c.fillRect(296+k*40,200+(k%3)*12,28,60-(k%3)*12); } G.texte(c,'centre-ville',410,336,'#64748b',12);
 c.fillStyle='#57534e'; c.fillRect(40,292,740,22); c.fillStyle='#fff'; for(let x=50;x<780;x+=40) c.fillRect(x,302,20,2);
 for(let k=0;k<7;k++) voiture(c,300+k*34,310,.55,['#ef4444','#f59e0b','#64748b','#3b82f6'][k%4]);
 maison(c,50,292,'#dc2626'); bureau(c,770,292); G.texte(c,'domicile',50,330,'#334155',12); G.texte(c,'travail',770,330,'#334155',12);
 if(etape===0){ const x=300+((t*6)%30); voiture(c,250+Math.min(40,t*4%60),310,.6,'#111827'); X.horloge(c,410,120,30,(t*.05)%1); G.pastille(c,'voiture solo : 55 min de bouchons',410,62,'#dc2626',14); return; }
 // voie ferrée par-dessus
 X.trace(c,SEGS[1],'#a78bfa',6); X.trace(c,SEGS[1],'#7c3aed',2,[8,6]); X.trace(c,SEGS[0],'#86efac',5,[6,5]); X.trace(c,SEGS[2],'#5eead4',5,[6,5]);
 [[180,'gare'],[640,'gare centre']].forEach(([x,n])=>{ c.fillStyle='#fff'; G.boite(c,x-30,264,60,22,6); c.fill(); c.strokeStyle='#7c3aed'; c.lineWidth=2; c.stroke(); G.texte(c,n,x,279,'#7c3aed',11); });
 const L=[['VÉLO · 2 km',CT.c,120],['TRAIN · 28 km','#7c3aed',410],['TRAM · 3 km','#0d9488',700]];
 L.forEach(([n,col,x],i)=>{ if(etape>1||q>i/3) G.pastille(c,n,x,i===1?160:236,col,12.5); });
 if(etape===1){ const k=Math.min(2,Math.floor(q*3)), f=q*3-k, pos=X.le_long(SEGS[k],f); if(k===0) velo2(c,pos[0],pos[1],1); else if(k===1) tgv(c,pos[0]+30,pos[1]+6,.5,2); else tram(c,pos[0],pos[1],.8);
  [180,640].forEach((x,i)=>{ if(q>(i+1)/3-.02) G.pastille(c,'< 5 min',x,250-4,'#334155',11); }); }
 if(prop>0){ c.globalAlpha=prop; X.carte(c,200,30,420,110,CT.c,false,18); G.texte(c,'MULTIMODALITÉ',410,60,CT.f,17); G.texte(c,'plus rapide ici  ·  environ 10 fois moins de CO₂',410,88,'#334155',14); G.texte(c,'+ 6 000 pas de sport gratuit',410,114,'#16a34a',14); c.globalAlpha=1; } }
creerAnim('multimodal','cvMultimodal','capMultimodal','ptsMultimodal',[
 {dur:4200,caption:'STRUCTURE — Le trajet de Mme Lila, domicile → travail : 33 km avec un centre-ville embouteillé au milieu. En voiture solo : 55 minutes de bouchons. Il existe une autre voie : DÉCOUPER le trajet.',
  draw(c,p,W,H,t){ sceneMulti(c,W,H,t,0,0,0); }},
 {dur:8000,caption:'ACTION — Le trajet multimodal se construit : VÉLO jusqu’à la gare (2 km), TRAIN régional qui saute par-dessus les bouchons (28 km), TRAMWAY jusqu’au bureau (3 km). Les CORRESPONDANCES sont synchronisées : moins de 5 minutes d’attente à chaque changement.',
  draw(c,p,W,H,t){ sceneMulti(c,W,H,t,1,p*.999,0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Combiner plusieurs modes sur UN MÊME trajet, c’est la MULTIMODALITÉ. Elle gagne quand les correspondances sont bien synchronisées — et son bilan est imbattable : plus rapide ici que la voiture solo, environ 10 fois moins de CO₂, et 6 000 pas de sport gratuit.',
  draw(c,p,W,H,t){ sceneMulti(c,W,H,t,2,1,lisse(sous(p,0,.4))); }},
]);
