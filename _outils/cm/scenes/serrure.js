/* ====== LA SERRURE À GOUPILLES ====== */
const SR={c:'#b45309',f:'#92400e',lai:'#d9a441',acier:'#94a3b8',bloc:'#dc2626',ok:'#16a34a',corps:'#cbd5e1',bar:'#e7edf5'};
const CODE=[3,5,1,4,2];
const SX=i=>262+i*84, YC=170, YF=284;          // axe des goupilles, ligne de césure, fond du canal
const LK=k=>26+k*12;                            // longueur goupille basse selon le code
function ressort(c,x,y1,y2){ c.strokeStyle='#64748b'; c.lineWidth=2; c.beginPath(); const n=7; for(let k=0;k<=n*2;k++){ const y=y1+(y2-y1)*k/(n*2); c.lineTo(x+(k%2?-9:9)*(k===0||k===n*2?0:1),y); } c.stroke(); }
function goupille(c,x,y1,y2,col){ const g=c.createLinearGradient(x-13,0,x+13,0); g.addColorStop(0,X.rgba(col,.75)); g.addColorStop(.45,col); g.addColorStop(1,X.rgba(col,.8)); c.fillStyle=g; G.boite(c,x-13,y1,26,y2-y1,7); c.fill(); c.strokeStyle='rgba(15,23,42,.35)'; c.lineWidth=1.2; G.boite(c,x-13,y1,26,y2-y1,7); c.stroke(); }
/* lev[i] : hauteur de la dent sous la goupille i (null = pas de clé) ; ins : clé insérée (0→1) ; lift : levée (0→1) */
function serrure(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff'); const lev=o.lev, lift=o.lift??1;
 // corps fixe et barillet
 c.save(); c.shadowColor='rgba(15,23,42,.15)'; c.shadowBlur=14; c.shadowOffsetY=4; c.fillStyle=SR.corps; G.boite(c,180,44,500,YC-44,18); c.fill(); c.restore();
 const gb=c.createLinearGradient(0,YC,0,300); gb.addColorStop(0,'#fde7c2'); gb.addColorStop(1,'#f6d29a'); c.fillStyle=gb; G.boite(c,180,YC,500,128,18); c.fill();
 c.strokeStyle='#475569'; c.lineWidth=2; G.boite(c,180,44,500,254,18); c.stroke();
 G.texte(c,'CORPS',100,104,'#475569',13); G.texte(c,'fixe',100,121,'#64748b',11.5); G.texte(c,'BARILLET',100,232,SR.f,13); G.texte(c,'doit tourner',100,249,SR.f,11.5);
 let bloque=false, nbOk=0;
 for(let i=0;i<5;i++){ const x=SX(i), L=LK(CODE[i]);
  c.fillStyle='#f8fafc'; c.fillRect(x-15,52,30,YF-52); c.strokeStyle='#cbd5e1'; c.lineWidth=1; c.strokeRect(x-15,52,30,YF-52);
  const yRepos=YF; const yDent=lev&&lev[i]!=null? YC+LK(lev[i]) : yRepos;
  const yb=yRepos+(Math.min(yDent,yRepos)-yRepos)*clamp(lift);          // bas de la goupille basse
  const yk=yb-L, yd=yk-78;                                                // haut goupille basse, haut goupille haute
  ressort(c,x,54,yd); goupille(c,x,yd,yk,'#64748b'); goupille(c,x,yk,yb,SR.lai);
  const ok=Math.abs(yk-YC)<1.5; if(ok) nbOk++; else bloque=true;
  if(o.marque){ X.verdict(c,x,30,ok,10); }
 }
 // ligne de césure
 c.strokeStyle=o.marque?(bloque?SR.bloc:SR.ok):'#dc2626'; c.lineWidth=2.5; c.setLineDash([10,6]); c.beginPath(); c.moveTo(150,YC); c.lineTo(700,YC); c.stroke(); c.setLineDash([]);
 if(o.cesure) G.pastille(c,'ligne de césure',100,YC+5,'#dc2626',12.5);
 // clé
 if(lev){ const dx=(1-clamp(o.ins??1))*-420; c.save(); c.translate(dx,0);
  const pts=[[60,300]]; for(let i=0;i<5;i++){ const x=SX(i), y=YC+LK(lev[i]); pts.push([x-26,Math.min(300,y+16)],[x-8,y],[x+8,y],[x+26,Math.min(300,y+16)]); } pts.push([600,280],[630,300]);
  const g=c.createLinearGradient(0,200,0,300); g.addColorStop(0,'#e5e7eb'); g.addColorStop(1,'#9ca3af'); c.fillStyle=g; c.beginPath(); c.moveTo(60,300); pts.forEach(q=>c.lineTo(q[0],q[1])); c.lineTo(630,300); c.lineTo(630,318); c.lineTo(60,318); c.closePath(); c.fill(); c.strokeStyle='#4b5563'; c.lineWidth=1.6; c.stroke();
  c.fillStyle='#9ca3af'; G.boite(c,-10,282,80,56,14); c.fill(); c.stroke(); c.fillStyle='#fff7ed'; c.beginPath(); c.arc(18,310,9,0,7); c.fill();
  c.restore(); }
 return {bloque,nbOk}; }
function vueFace(c,x,y,rot,ouvert){ c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=12; c.fillStyle='#fff'; G.boite(c,x-60,y-62,120,140,18); c.fill(); c.restore();
 c.fillStyle=SR.corps; c.beginPath(); c.arc(x-8,y,38,0,7); c.fill(); c.fillStyle='#fde7c2'; c.beginPath(); c.arc(x-8,y,27,0,7); c.fill();
 c.save(); c.translate(x-8,y); c.rotate(rot*Math.PI/2); c.fillStyle='#475569'; G.boite(c,-4,-19,8,38,3); c.fill(); c.restore();
 c.fillStyle=ouvert?SR.ok:SR.bloc; G.boite(c,x+28,y-7,12+rot*16,14,4); c.fill(); G.texte(c,'pêne',x+40,y+26,'#475569',11);
 G.texte(c,'vue de face',x,y+64,'#64748b',11); }
creerAnim('dedans','cvDedans','capDedans','ptsDedans',[
 {dur:3600,caption:'Un corps fixe, un barillet qui doit tourner. Cinq trous les traversent.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:null}); }},
 {dur:4200,caption:'Dans chaque trou : goupille haute, goupille basse, ressort qui pousse vers le bas.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:null}); const i=Math.min(4,Math.floor(p*6)); c.strokeStyle=SR.c; c.lineWidth=3; G.boite(c,SX(i)-20,50,40,236,10); c.stroke(); }},
 {dur:4600,caption:'Au repos, les goupilles traversent la ligne de césure : le barillet est bloqué.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:null,cesure:true,marque:p>.3}); X.tampon(c,740,330,'BLOQUÉ',SR.bloc,sous(p,.4,.7)); }},
]);
creerAnim('cle','cvCle','capCle','ptsCle',[
 {dur:5200,caption:'Une clé fausse : certaines goupilles dépassent encore la ligne. Toujours bloqué.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:[3,5,1,4,6],ins:lisse(sous(p,0,.45)),lift:lisse(sous(p,.45,.75)),cesure:true,marque:p>.78}); }},
 {dur:5200,caption:'La bonne clé : chaque dent pousse sa goupille pile sur la ligne de césure.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:CODE,ins:lisse(sous(p,0,.45)),lift:lisse(sous(p,.45,.75)),cesure:true,marque:p>.78}); }},
 {dur:4800,caption:'Plus rien ne traverse la ligne : le barillet tourne et entraîne le pêne.',
  draw(c,p,W,H,t){ serrure(c,W,H,t,{lev:CODE,cesure:true,marque:true}); vueFace(c,750,120,lisse(sous(p,.15,.8)),true); X.tampon(c,740,330,'OUVERT',SR.ok,sous(p,.6,.9)); }},
]);
/* combinaisons */
function sceneCode(c,W,H,t,n,p){ X.fond(c,W,H,'#fff7ed','#ffffff'); const tot=Math.pow(6,n);
 for(let i=0;i<5;i++){ const x=150+i*130, on=i<n; X.carte(c,x-50,50,100,190,on?SR.c:'#e2e8f0',false,16,on?'#fff':'#f8fafc');
  for(let k=1;k<=6;k++){ const y=226-k*26; c.fillStyle=on?X.rgba(SR.c,.15+.1*k):'#eef2f7'; G.boite(c,x-30,y,60,20,6); c.fill(); if(on) G.texte(c,String(k),x,y+15,SR.f,12); }
  G.texte(c,'goupille '+(i+1),x,262,on?SR.f:'#94a3b8',13); if(i<n-1&&i<4) G.texte(c,'×',x+65,150,SR.f,24); }
 const v=Math.round(tot*clamp(p*1.3)); X.carte(c,250,290,320,64,SR.c,true,18); G.texte(c,(n>1?'6'+'×6'.repeat(n-1)+' = ':'')+v.toLocaleString('fr-FR')+' clés',410,331,SR.f,22); }
creerAnim('code','cvCode','capCode','ptsCode',[
 {dur:3400,caption:'Une goupille, six hauteurs possibles : six clés différentes.',draw(c,p,W,H,t){ sceneCode(c,W,H,t,1,p); }},
 {dur:3800,caption:'Deux goupilles : 6 × 6 = 36 clés. On multiplie.',draw(c,p,W,H,t){ sceneCode(c,W,H,t,2,p); }},
 {dur:4600,caption:'Cinq goupilles : 6 × 6 × 6 × 6 × 6 = 7 776 clés différentes.',draw(c,p,W,H,t){ sceneCode(c,W,H,t,5,p); }},
]);
/* ====== SIMULATEUR : trouve le code ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const ins=[...document.querySelectorAll('.dent')], msg=document.getElementById('simMsg'); let rot=0, essai=0, r=null;
 function lev(){ return ins.map(i=>+i.value); }
 function draw(){ c.setTransform(dpr,0,0,dpr,0,0); c.clearRect(0,0,W,H); r=serrure(c,W,H,0,{lev:lev(),cesure:true,marque:true}); vueFace(c,750,120,rot,rot>0); ins.forEach((i,k)=>i.nextElementSibling.textContent=i.value); }
 ins.forEach(i=>i.addEventListener('input',()=>{ rot=0; msg.textContent=''; draw(); }));
 document.getElementById('tourner').addEventListener('click',()=>{ essai++; draw();
  if(r.bloque){ msg.textContent=`Essai ${essai} : ${r.nbOk} goupille${r.nbOk>1?'s':''} sur 5 alignée${r.nbOk>1?'s':''}. Le barillet ne tourne pas.`; msg.style.color='#b91c1c'; }
  else { const t0=performance.now(); (function a(ts){ rot=clamp((ts-t0)/700); draw(); if(rot<1) requestAnimationFrame(a); })(t0); msg.textContent=`Ouvert en ${essai} essai${essai>1?'s':''} ! Code : ${lev().join(' ')}`; msg.style.color='#15803d'; } });
 draw(); document.fonts&&document.fonts.ready.then(draw); })();
