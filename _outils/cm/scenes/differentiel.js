/* ====== LE DIFFÉRENTIEL ====== */
const DF={c:'#b45309',f:'#92400e',int:'#2563eb',ext:'#dc2626',ok:'#16a34a'};
const VC=[180,420], VR=260, VE=30, PXM=.025;   // centre du virage, rayon, demi-voie (px), mètres par px
function voiture(c,x,y,a,glisse){ c.save(); c.translate(x,y); c.rotate(a); c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=8; c.fillStyle='#f59e0b'; G.boite(c,-46,-24,92,48,12); c.fill(); c.restore();
 c.fillStyle='#fde68a'; G.boite(c,-6,-18,30,36,6); c.fill(); c.fillStyle='#1f2937'; [[-30,-VE],[-30,VE],[28,-VE],[28,VE]].forEach(([u,v])=>{ G.boite(c,u-10,v-5,20,10,3); c.fill(); });
 if(glisse){ c.fillStyle='rgba(148,163,184,.6)'; for(let k=0;k<3;k++){ c.beginPath(); c.arc(-44-k*10,VE+(k%2?4:-2),5+k*2,0,7); c.fill(); } }
 c.restore(); }
function sceneVirage(c,W,H,t,o){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 c.strokeStyle='#d6d3d1'; c.lineWidth=110; c.beginPath(); c.moveTo(-20,VC[1]-VR); c.lineTo(VC[0],VC[1]-VR); c.arc(VC[0],VC[1],VR,-Math.PI/2,-Math.PI/6); c.stroke();
 const s=o.s; // abscisse : 0→1 ligne droite, 1→2 virage
 const L0=VC[0]+20, ang=Math.max(0,s-1)*Math.PI/3;
 const dI=(Math.min(s,1)*L0+(VR-VE)*ang), dE=(Math.min(s,1)*L0+(VR+VE)*ang);
 c.lineWidth=4; [[VR-VE,DF.int],[VR+VE,DF.ext]].forEach(([R,col])=>{ c.strokeStyle=col; c.beginPath(); c.moveTo(-20,VC[1]-R); c.lineTo(-20+Math.min(s,1)*L0,VC[1]-R); if(s>1) c.arc(VC[0],VC[1],R,-Math.PI/2,-Math.PI/2+ang); c.stroke(); });
 let x,y,a; if(s<=1){ x=-20+s*L0; y=VC[1]-VR; a=0; } else { const b=-Math.PI/2+ang; x=VC[0]+VR*Math.cos(b); y=VC[1]+VR*Math.sin(b); a=ang; }
 voiture(c,x,y,a,o.glisse);
 X.carte(c,560,40,240,120,DF.c,false,16); G.texte(c,'roue intérieure',600,76,DF.int,13,'left'); G.texte(c,(dI*PXM).toFixed(1).replace('.',',')+' m',790,76,DF.int,15,'right');
 G.texte(c,'roue extérieure',600,110,DF.ext,13,'left'); G.texte(c,(dE*PXM).toFixed(1).replace('.',',')+' m',790,110,DF.ext,15,'right');
 if(s>1.05) G.texte(c,'écart : '+((dE-dI)*PXM).toFixed(1).replace('.',',')+' m',680,145,DF.f,14); }
creerAnim('virage','cvVirage','capVirage','ptsVirage',[
 {dur:4200,caption:'En ligne droite, les deux roues parcourent la même distance.',
  draw(c,p,W,H,t){ sceneVirage(c,W,H,t,{s:lisse(p)}); }},
 {dur:6000,caption:'Dans le virage, la roue extérieure fait plus de chemin que la roue intérieure.',
  draw(c,p,W,H,t){ sceneVirage(c,W,H,t,{s:1+lisse(p)}); }},
 {dur:5000,caption:'Avec un essieu rigide, une roue devrait glisser : usure, bruit, voiture qui tourne mal.',
  draw(c,p,W,H,t){ sceneVirage(c,W,H,t,{s:1+lisse(p),glisse:true}); X.tampon(c,640,300,'ÇA FROTTE',DF.ext,sous(p,.5,.8),-.1,22); }},
]);
/* modèle déplié : pignon + deux crémaillères */
function rack(c,x,dep,col,nom,sens){ const y0=60-dep; c.fillStyle=X.rgba(col,.14); G.boite(c,x-14,y0,28,300,6); c.fill(); c.strokeStyle=col; c.lineWidth=2; G.boite(c,x-14,y0,28,300,6); c.stroke();
 c.fillStyle=col; for(let k=0;k<20;k++){ const yy=y0+8+k*15; c.beginPath(); if(sens>0){ c.moveTo(x+14,yy); c.lineTo(x+24,yy+5); c.lineTo(x+14,yy+10); } else { c.moveTo(x-14,yy); c.lineTo(x-24,yy+5); c.lineTo(x-14,yy+10); } c.fill(); }
 c.save(); c.translate(x,y0+150); c.rotate(-Math.PI/2); G.texte(c,nom,0,5,col,13); c.restore(); }
function pignon(c,x,y,r,a,col){ c.save(); c.translate(x,y); c.rotate(a); c.fillStyle=col; c.beginPath(); for(let k=0;k<32;k++){ const b=k*Math.PI/16, rr=k%2?r:r+9; c.lineTo(rr*Math.cos(b-.08),rr*Math.sin(b-.08)); c.lineTo(rr*Math.cos(b+.08),rr*Math.sin(b+.08)); } c.closePath(); c.fill();
 c.fillStyle='#fff'; c.beginPath(); c.arc(0,0,r*.55,0,7); c.fill(); c.fillStyle=col; c.fillRect(-3,-r*.55,6,r*.55); c.beginPath(); c.arc(0,0,7,0,7); c.fill(); c.restore(); }
function sceneModele(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff'); const cg=o.cg, l=o.l, r=o.r, rp=38;
 rack(c,410-rp-14,l,DF.int,'ROUE GAUCHE',1); rack(c,410+rp+14,r,DF.ext,'ROUE DROITE',-1);
 const py=250-cg; c.fillStyle='#64748b'; G.boite(c,396,py,28,140,6); c.fill(); X.fl(c,410,py+200,410,py+150,'#475569',3,12);
 pignon(c,410,py,rp,(r-l)/(2*rp),'#334155'); G.texte(c,'satellite',410,py+rp+30,'#334155',12.5);
 G.texte(c,'poussée du moteur',428,Math.min(372,py+192),'#475569',12.5,'left');
 X.carte(c,580,50,220,150,DF.c,false,16); const u=v=>Math.round(v/2);
 G.texte(c,'cage',600,84,'#475569',14,'left'); G.texte(c,u(cg)+' tours',785,84,'#475569',15,'right');
 G.texte(c,'roue gauche',600,116,DF.int,14,'left'); G.texte(c,u(l)+' tours',785,116,DF.int,15,'right');
 G.texte(c,'roue droite',600,148,DF.ext,14,'left'); G.texte(c,u(r)+' tours',785,148,DF.ext,15,'right');
 G.texte(c,'gauche + droite = 2 × cage',690,184,DF.f,13);
 if(o.txt) G.pastille(c,o.txt,150,60,o.col||DF.f,13.5); }
creerAnim('modele','cvModele','capModele','ptsModele',[
 {dur:5200,caption:'Tout droit : le satellite ne tourne pas, les deux roues suivent la cage.',
  draw(c,p,W,H,t){ const k=lisse(p)*80; sceneModele(c,W,H,t,{cg:k,l:k,r:k,txt:'ligne droite'}); }},
 {dur:5600,caption:'En virage, la roue intérieure freine : le satellite tourne, l’autre roue accélère.',
  draw(c,p,W,H,t){ const k=lisse(p)*80; sceneModele(c,W,H,t,{cg:k,l:k*.6,r:k*1.4,txt:'virage à gauche'}); }},
 {dur:5600,caption:'Le défaut : une roue sur la glace tourne deux fois plus vite, l’autre s’arrête.',
  draw(c,p,W,H,t){ const k=lisse(p)*60; sceneModele(c,W,H,t,{cg:k,l:2*k,r:0,txt:'roue gauche sur la glace',col:DF.int}); }},
]);
/* ====== SIMULATEUR ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const sR=document.getElementById('sRay'), bG=document.getElementById('bGlace'), msg=document.getElementById('simMsg'); let glace=false, ang=0, last=performance.now();
 sR.addEventListener('input',()=>{ sR.nextElementSibling.textContent=sR.value+' m'; }); bG.addEventListener('click',()=>{ glace=!glace; bG.classList.toggle('on',glace); });
 function frame(ts){ const dt=Math.min(.05,(ts-last)/1000); last=ts; const R=+sR.value, cage=300;
  const vi=glace?600:Math.round(cage*(R-.75)/R), ve=glace?0:600-vi;
  c.setTransform(dpr,0,0,dpr,0,0); X.fond(c,W,H,'#f0fdf4','#ffffff');
  const Rp=40+R*5.5, cx=300, cy=190+Rp-120; if(!glace) ang+=dt*.9*60/Rp;
  c.save(); c.beginPath(); c.rect(0,0,560,H); c.clip(); c.strokeStyle='#d6d3d1'; c.lineWidth=96; c.beginPath(); c.arc(cx,cy,Rp,0,7); c.stroke();
  [[Rp-VE,DF.int],[Rp+VE,DF.ext]].forEach(([r,col])=>{ c.strokeStyle=X.rgba(col,.7); c.lineWidth=3; c.setLineDash([10,8]); c.beginPath(); c.arc(cx,cy,r,0,7); c.stroke(); c.setLineDash([]); });
  const b=-Math.PI/2+ang; voiture(c,cx+Rp*Math.cos(b),cy+Rp*Math.sin(b),ang,false);
  c.fillStyle='rgba(15,23,42,.5)'; c.beginPath(); c.arc(cx,cy,4,0,7); c.fill(); c.restore();
  if(glace){ G.halo(c,cx+(Rp-VE)*Math.cos(b),cy+(Rp-VE)*Math.sin(b),40,'rgba(186,230,253,.9)'); }
  X.carte(c,580,30,220,80,'#475569',false,16); G.texte(c,'cage (moteur)',690,62,'#475569',13); G.texte(c,cage+' tr/min',690,92,'#0f172a',20);
  X.carte(c,580,130,220,80,DF.int,false,16); G.texte(c,'roue intérieure',690,162,DF.int,13); G.texte(c,vi+' tr/min',690,192,DF.int,20);
  X.carte(c,580,230,220,80,DF.ext,false,16); G.texte(c,'roue extérieure',690,262,DF.ext,13); G.texte(c,ve+' tr/min',690,292,DF.ext,20);
  G.texte(c,vi+' + '+ve+' = '+(vi+ve)+' = 2 × 300',690,346,DF.f,14); G.texte(c,'vue de dessus, pas à l’échelle',20,370,'#94a3b8',11.5,'left');
  msg.style.color=glace?'#b91c1c':'#334155';
  msg.textContent=glace?'Roue intérieure sur la glace : elle patine à 600 tr/min, l’autre s’arrête. La voiture n’avance plus.':R>=35?'Grand virage : les deux roues tournent presque à la même vitesse.':'Virage serré : l’écart de vitesse entre les roues augmente.';
  requestAnimationFrame(frame); }
 sR.dispatchEvent(new Event('input')); requestAnimationFrame(frame); })();
