/* ---------- éléments propres au cours Modélisation & impression 3D ---------- */
const CI={c:'#c2410c',f:'#9a3412',sous:'#64748b',add:'#16a34a',pla:'#f97316'};

/* ====== ANIM 1 : SOUSTRACTIF CONTRE ADDITIF ====== */
let copeaux=[];
function sceneMatch(c,W,H,t,q,prop){ X.fond(c,W,H,'#fff7ed','#ffffff');
 X.carte(c,20,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'SOUSTRACTIF : la fraiseuse',210,30,CI.sous,12.5);
 X.carte(c,420,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'ADDITIF : l’imprimante 3D',610,30,CI.add,12.5);
 // fraiseuse : bloc qui se creuse
 c.fillStyle='#334155'; c.fillRect(60,290,300,16); const bx=110, by=180, bw=200, bh=110, creux=lisse(q);
 const g=c.createLinearGradient(bx,by,bx,by+bh); g.addColorStop(0,'#cbd5e1'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; c.fillRect(bx,by,bw,bh);
 // pièce obtenue : on retire une poche en U
 c.fillStyle='#fff'; const pw=120*creux, ph=70*creux; c.fillRect(bx+100-pw/2,by,pw,ph);
 const fxx=bx+100+(creux>0&&creux<1?50*Math.sin(t*3)*creux:0), fy=by-6+ph; c.fillStyle='#64748b'; c.fillRect(fxx-30,60,60,40); c.fillStyle='#94a3b8'; c.fillRect(fxx-8,100,16,fy-100);
 c.save(); c.translate(fxx,fy-8); c.rotate(t*20); c.strokeStyle='#e2e8f0'; c.lineWidth=2; c.beginPath(); c.moveTo(-8,0); c.lineTo(8,0); c.stroke(); c.restore();
 if(q>0&&q<1){ for(let k=0;k<10;k++){ const a=(k*1.7+t*3)%3, x=fxx+(k%2?1:-1)*(10+a*40), y=fy-a*30+a*a*18; c.fillStyle='#94a3b8'; c.save(); c.translate(x,y); c.rotate(k+t*5); c.fillRect(-4,-1.5,8,3); c.restore(); } }
 if(q>0){ c.fillStyle='#94a3b8'; for(let k=0;k<Math.floor(30*q);k++){ c.save(); c.translate(70+(k*37)%60+(k%2)*230,284-(k%3)*3); c.rotate(k); c.fillRect(-4,-1.5,8,3); c.restore(); } G.texte(c,'copeaux : matière perdue',210,330,'#dc2626',12.5); }
 // imprimante : couches empilées
 c.fillStyle='#334155'; c.fillRect(460,290,300,16); c.fillStyle='#1e293b'; c.fillRect(470,60,10,230); c.fillRect(740,60,10,230); c.fillRect(470,60,280,10);
 const nc=Math.floor(22*lisse(q)); for(let k=0;k<nc;k++){ c.fillStyle=k%2?'#fb923c':'#f97316'; const w=k<16?200:200; const y=284-k*5; c.fillRect(510,y,200,5); if(k>=8) { c.fillStyle='#fff'; c.fillRect(550,y,120,5); } }
 const ny=284-nc*5-14, nxx=510+((t*300)%200); c.fillStyle='#475569'; c.fillRect(nxx-18,ny-24,36,20); c.fillStyle='#c2410c'; c.beginPath(); c.moveTo(nxx-6,ny-4); c.lineTo(nxx+6,ny-4); c.lineTo(nxx,ny+8); c.fill(); c.fillStyle='#1e293b'; c.fillRect(470,ny-20,280,6);
 if(q>0) G.texte(c,'couche par couche, à partir de rien',610,330,CI.add,12.5);
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'précis, mais outillage lourd',210,140,CI.sous,12.5); G.pastille(c,'idéal pour le PROTOTYPAGE',610,140,CI.add,12.5); c.globalAlpha=1; } }
creerAnim('match','cvMatch','capMatch','ptsMatch',[
 {dur:3400,caption:'STRUCTURE — À gauche, un bloc plein face à la fraiseuse. À droite, un plateau vide sous la buse de l’imprimante 3D.',
  draw(c,p,W,H,t){ sceneMatch(c,W,H,t,0,0); }},
 {dur:7000,caption:'ACTION — La fraise CREUSE le bloc : les copeaux volent (matière perdue !). Pendant ce temps, la buse EMPILE ses couches : la pièce grandit à partir de rien.',
  draw(c,p,W,H,t){ sceneMatch(c,W,H,t,p,0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Deux chemins vers la pièce : le soustractif retire (précis, mais outillage lourd et copeaux), l’additif dépose couche par couche (idéal pour une pièce unique : le PROTOTYPAGE).',
  draw(c,p,W,H,t){ sceneMatch(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : DES VOLUMES SIMPLES ====== */
function isoP(x,y,z,ox=300,oy=250,s=26){ return [ox+(x-y)*s*.866, oy+(x+y)*s*.5-z*s]; }
function pave(c,x,y,z,a,b,h,col,alpha=1){ c.globalAlpha=alpha; const P=(px,py,pz)=>isoP(px,py,pz); const F=(pts,cl)=>{ c.fillStyle=cl; c.beginPath(); pts.forEach((q,i)=>{ const r=P(...q); i?c.lineTo(r[0],r[1]):c.moveTo(r[0],r[1]); }); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.3; c.stroke(); };
 F([[x,y,z+h],[x+a,y,z+h],[x+a,y+b,z+h],[x,y+b,z+h]],X.rgba(col,.55)); F([[x+a,y,z],[x+a,y+b,z],[x+a,y+b,z+h],[x+a,y,z+h]],X.rgba(col,.85)); F([[x,y+b,z],[x+a,y+b,z],[x+a,y+b,z+h],[x,y+b,z+h]],col); c.globalAlpha=1; }
function trou(c,cx,cy,cz,r,a){ // cylindre percé selon x, sur la face x=cx
 const P=(py,pz)=>isoP(cx,py,pz); c.globalAlpha=a; c.fillStyle='#1e293b'; c.beginPath(); for(let k=0;k<=32;k++){ const b=k/32*2*Math.PI, r2=P(cy+r*Math.cos(b),cz+r*Math.sin(b)); k?c.lineTo(r2[0],r2[1]):c.moveTo(r2[0],r2[1]); } c.closePath(); c.fill(); c.globalAlpha=1; }
function cylindreFantome(c,cx,cy,cz,r,L,a){ c.globalAlpha=a; c.strokeStyle='#dc2626'; c.lineWidth=2; c.setLineDash([5,4]); [0,L].forEach(dx=>{ c.beginPath(); for(let k=0;k<=32;k++){ const b=k/32*2*Math.PI, q=isoP(cx+dx,cy+r*Math.cos(b),cz+r*Math.sin(b)); k?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.stroke(); }); c.setLineDash([]); c.globalAlpha=1; }
function sceneVol(c,W,H,t,etape,q,prop){ X.fond(c,W,H,'#fff7ed','#ffffff');
 // grille du logiciel
 c.strokeStyle='#fde4d0'; c.lineWidth=1; for(let k=-6;k<=10;k++){ let a=isoP(k,-4,0), b=isoP(k,10,0); c.beginPath(); c.moveTo(a[0],a[1]); c.lineTo(b[0],b[1]); c.stroke(); a=isoP(-4,k,0); b=isoP(10,k,0); c.beginPath(); c.moveTo(a[0],a[1]); c.lineTo(b[0],b[1]); c.stroke(); }
 pave(c,0,0,0,6,4,1,'#f97316');
 const e2=etape>=1?(etape===1?lisse(sous(q,0,.4)):1):0; if(e2>0) pave(c,0,0,1+(1-e2)*3,1.4,4,4,'#fb923c',e2);
 const e3=etape>=1?(etape===1?sous(q,.5,1):1):0; if(e3>0){ if(e3<.6||etape===1&&e3<1) cylindreFantome(c,-1+3.4*(1-e3),2,3.2,.8,1.8,1); if(e3>.5) trou(c,1.4,2,3.2,.8,Math.min(1,(e3-.5)*2)); }
 const L=[['1 pavé : le socle',0],['+ 1 pavé : le dossier',1],['− 1 cylindre : le passage du câble',2]];
 L.forEach(([n,k],i)=>{ const on=i===0||(i===1&&e2>0)||(i===2&&e3>.3); if(on) G.pastille(c,n,640,90+i*48,i===2?'#dc2626':CI.c,13); });
 if(prop>0){ c.globalAlpha=prop; X.carte(c,500,240,300,96,CI.c,false,16); G.texte(c,'pavé + pavé − cylindre',650,276,'#0f172a',16); G.texte(c,'= un support de téléphone',650,306,CI.f,15); c.globalAlpha=1; } }
creerAnim('vol','cvVol','capVol','ptsVol',[
 {dur:3400,caption:'STRUCTURE — En CAO, on ne « sculpte » pas : on assemble des VOLUMES SIMPLES. Ici, le socle du support = un simple pavé.',
  draw(c,p,W,H,t){ sceneVol(c,W,H,t,0,0,0); }},
 {dur:7000,caption:'ACTION — On AJOUTE un deuxième pavé pour le dossier… puis on SOUSTRAIT un cylindre pour percer le passage du câble : ajouter et enlever des volumes, c’est tout l’art de la CAO.',
  draw(c,p,W,H,t){ sceneVol(c,W,H,t,1,p,0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Pavé + pavé − cylindre = un support de téléphone ! Toute pièce, même complexe, se décompose en volumes élémentaires combinés par AJOUT ou SOUSTRACTION.',
  draw(c,p,W,H,t){ sceneVol(c,W,H,t,2,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : LE SLICER ====== */
const ARX=230, ARW=360, ARY=320, ARH=200, ARE=60; // arche : piliers d'épaisseur ARE, toit d'épaisseur ARE
function dansArche(x,y){ const dx=x-ARX, hy=ARY-y; if(dx<0||dx>ARW||hy<0||hy>ARH) return false; if(dx<ARE||dx>ARW-ARE) return true; return hy>ARH-ARE; }
function sceneSlice(c,W,H,t,etape,q){ X.fond(c,W,H,'#fff7ed','#ffffff'); c.fillStyle='#334155'; c.fillRect(180,ARY,460,12);
 const couche=8, nTot=ARH/couche;
 if(etape===0){ c.save(); c.shadowColor='rgba(194,65,12,.3)'; c.shadowBlur=16; c.fillStyle='#fb923c'; c.beginPath(); c.moveTo(ARX,ARY); c.lineTo(ARX,ARY-ARH); c.lineTo(ARX+ARW,ARY-ARH); c.lineTo(ARX+ARW,ARY); c.lineTo(ARX+ARW-ARE,ARY); c.lineTo(ARX+ARW-ARE,ARY-ARH+ARE); c.lineTo(ARX+ARE,ARY-ARH+ARE); c.lineTo(ARX+ARE,ARY); c.closePath(); c.fill(); c.restore();
  G.pastille(c,'modèle 3D (CAO)',410,70,CI.c,13); G.texte(c,'l’imprimante ne sait faire que des COUCHES',410,356,'#475569',14); return; }
 const n=etape===1?nTot:(etape===2?Math.floor(nTot*lisse(q)):nTot);
 for(let k=0;k<(etape===1?nTot:n);k++){ const y=ARY-(k+1)*couche;
  for(const [x0,x1] of [[ARX,ARX+ARE],[ARX+ARW-ARE,ARX+ARW]]){ c.fillStyle=etape===1?(k%2?'#fdba74':'#fb923c'):(k%2?'#fb923c':'#f97316'); c.fillRect(x0,y,x1-x0,couche-1); }
  if(k*couche>=ARH-ARE){ c.fillStyle=etape===1?(k%2?'#fdba74':'#fb923c'):(k%2?'#fb923c':'#f97316'); c.fillRect(ARX+ARE,y,ARW-2*ARE,couche-1); } }
 if(etape===1){ c.strokeStyle='rgba(15,23,42,.35)'; c.lineWidth=1; for(let k=0;k<=nTot;k++){ c.beginPath(); c.moveTo(ARX-20,ARY-k*couche); c.lineTo(ARX+ARW+20,ARY-k*couche); c.stroke(); }
  c.fillStyle='#0f172a'; G.boite(c,640,90,170,150,10); c.fill(); ['G1 X12 Y40','G1 X60 Y40','G1 X60 Y48','G1 Z0.2 …','; couche 18/25'].forEach((l,i)=>G.texte(c,l,656,118+i*24,'#86efac',12,'left')); G.pastille(c,'le SLICER découpe en tranches',410,48,CI.c,13); }
 if(etape>=2){ // supports sous le toit
  const hs=ARH-ARE, montee=n*couche; if(etape>=2){ c.strokeStyle='#94a3b8'; c.lineWidth=2; for(let x=ARX+ARE+10;x<ARX+ARW-ARE;x+=16){ c.beginPath(); c.moveTo(x,ARY); c.lineTo(x,ARY-Math.min(montee,hs)); c.stroke(); } }
  const ny=ARY-montee-12, nx=ARX+((t*400)%ARW); c.fillStyle='#475569'; c.fillRect(nx-18,ny-26,36,20); c.fillStyle='#c2410c'; c.beginPath(); c.moveTo(nx-6,ny-6); c.lineTo(nx+6,ny-6); c.lineTo(nx,ny+6); c.fill();
  G.pastille(c,'SUPPORTS (piliers sacrificiels)',410,ARY-30,'#64748b',12.5); }
 if(etape===3){ G.pastille(c,'orienter la pièce · supports au-delà de 45° · hauteur de couche',410,40,CI.c,13);
  c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(700,320); c.lineTo(790,320); c.moveTo(700,320); c.lineTo(764,256); c.stroke(); c.beginPath(); c.arc(700,320,40,-Math.PI/4,0); c.stroke(); G.texte(c,'45°',752,306,'#dc2626',13); } }
creerAnim('slice','cvSlice','capSlice','ptsSlice',[
 {dur:3400,caption:'STRUCTURE — Le modèle 3D d’une arche arrive du logiciel de CAO. Problème : l’imprimante, elle, ne sait faire QU’UNE chose… des couches !',
  draw(c,p,W,H,t){ sceneSlice(c,W,H,t,0,p); }},
 {dur:5000,caption:'ACTION 1/2 — Le SLICER découpe le modèle en tranches horizontales et calcule le trajet de la buse pour chacune : c’est le fichier G-code.',
  draw(c,p,W,H,t){ sceneSlice(c,W,H,t,1,p); }},
 {dur:7000,caption:'ACTION 2/2 — L’impression monte couche par couche… mais le toit de l’arche surplombe le vide : sans SUPPORTS (piliers sacrificiels), il s’effondrerait !',
  draw(c,p,W,H,t){ sceneSlice(c,W,H,t,2,p); }},
 {dur:6000,caption:'PROPRIÉTÉ — Penser « en couches », c’est le secret du technicien 3D : orienter la pièce, ajouter des supports au-delà de 45°, choisir la hauteur de couche. Le slicer transforme la géométrie en STRATÉGIE d’impression.',
  draw(c,p,W,H,t){ sceneSlice(c,W,H,t,3,p); }},
]);
