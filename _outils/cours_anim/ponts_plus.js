/* PONTS-PLUS : haubans, portées, simulateur de chantier (dessins réutilisant decorRiviere, berges, tablier) */
function dessinPontHaubans(c,W,H,t,cx){ const yE=H-80, yR=H-140, xg=60, xd=W-60, m=[W*.3,W*.7], ht=62; decorRiviere(c,W,H,t,yE); berges(c,W,H,yE,yR,70);
 m.forEach((px,s)=>{ const g=c.createLinearGradient(px-10,0,px+10,0); g.addColorStop(0,'#cbd5e1'); g.addColorStop(1,'#475569');
  c.strokeStyle='#1d4ed8'; c.lineWidth=2.2; for(let k=1;k<=6;k++) [-1,1].forEach(d=>{ const x=px+d*k*(W*.2/6); c.beginPath(); c.moveTo(px,ht+6+(6-k)*11); c.lineTo(x,yR-6); c.stroke(); });
  c.fillStyle=g; c.fillRect(px-7,ht-6,14,H-20-ht); });
 tablier(c,xg,xd,yR,12); if(cx!=null) G.camion(c,cx,yR-11); return {yR,m,ht}; }
const FAM=[['PONT POUTRE','flexion','#ea580c',300,1,(...a)=>dessinPontPoutre(...a)],['PONT EN ARC','compression','#dc2626',600,2,(...a)=>dessinPontArc(...a)],['À HAUBANS','traction','#7c3aed',1200,3,(...a)=>dessinPontHaubans(...a)],['SUSPENDU','traction','#1d4ed8',2000,4,(...a)=>dessinPontSuspendu(...a)]];
function vignette(c,k,x,y,w,h,t){ c.save(); G.boite(c,x,y,w,h,12); c.clip(); c.translate(x,y); c.scale(w/820,h/380); FAM[k][5](c,820,380,t,null); c.restore(); }
function scenePortees(c,W,H,t,n,p,cible){ X.fond(c,W,H,'#eefcf3','#ffffff'); const x0=250, ech=520/2000;
 G.texte(c,'terrain de foot = 100 m',x0+26,34,'#64748b',12,'center'); c.fillStyle='#86efac'; G.boite(c,x0,42,26*1,12,3); c.fill(); c.strokeStyle='#16a34a'; c.lineWidth=1.5; G.boite(c,x0,42,26,12,3); c.stroke();
 for(let v=0;v<=2000;v+=500){ const x=x0+v*ech; c.strokeStyle='#dbe4ee'; c.lineWidth=1.5; c.beginPath(); c.moveTo(x,62); c.lineTo(x,350); c.stroke(); G.texte(c,v?v.toLocaleString('fr-FR')+' m':'0',x,368,'#64748b',12); }
 FAM.forEach((f,k)=>{ if(k>n) return; const y=72+k*70, a=k<n?1:lisse(clamp(p*1.4)); vignette(c,k,24,y,120,56,t); G.texte(c,f[0],198,y+33,f[2],12.5);
  const w=f[3]*ech*a; const g=c.createLinearGradient(x0,0,x0+w,0); g.addColorStop(0,X.rgba(f[2],.55)); g.addColorStop(1,f[2]); c.fillStyle=g; G.boite(c,x0,y+12,Math.max(4,w),32,8); c.fill();
  const v=Math.round(f[3]*a/10)*10, lab='≈ '+v.toLocaleString('fr-FR')+' m'; if(w>130) G.texte(c,lab,x0+w-12,y+33,'#fff',14,'right'); else G.texte(c,lab,x0+w+10,y+33,f[2],14,'left'); }); }
creerAnim('portees','cvPortees','capPortees','ptsPortees',[
 {dur:2600,caption:'La portée : la distance entre deux appuis. Pont poutre : environ 300 m au maximum.',draw(c,p,W,H,t){ scenePortees(c,W,H,t,0,p); }},
 {dur:2600,caption:'L’arc va deux fois plus loin : environ 600 m.',draw(c,p,W,H,t){ scenePortees(c,W,H,t,1,p); }},
 {dur:2600,caption:'Les haubans retiennent le tablier depuis les pylônes : environ 1 200 m.',draw(c,p,W,H,t){ scenePortees(c,W,H,t,2,p); }},
 {dur:3000,caption:'Le pont suspendu détient le record : plus de 2 000 m d’un pylône à l’autre.',draw(c,p,W,H,t){ scenePortees(c,W,H,t,3,p); }},
]);
/* ---------- Simulateur : quel pont pour quel chantier ? ---------- */
(function(){ const cv=document.getElementById('cvSim'); if(!cv) return; const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const CH=[['Rivière',120],['Vallée',500],['Fleuve',900],['Détroit',1800]], msg=document.getElementById('simMsg'); let ch=0, ty=0, etat=0, t0=0, vis=false; const gagne=new Set();
 function chute(ts,k){ const d=clamp((ts-t0-1500)/1300), yR=H-140; decorRiviere(c,W,H,ts/1000,H-80); berges(c,W,H,H-80,yR,70);
  [[60,W/2,-1],[W/2,W-60,1]].forEach(([a,b,s])=>{ c.save(); const px=s<0?a:b; c.translate(px,yR); c.rotate(-s*.62*d*d); c.translate(-px,-yR); tablier(c,a,b,yR,12); c.restore(); });
  c.save(); const y=yR-11+190*d*d; c.translate(W/2,y); c.rotate(.5*d); if(d<.85) G.camion(c,0,0); c.restore(); X.tampon(c,W/2,120,'TROP LONG !','#dc2626',clamp((d-.4)*3)); }
 function draw(ts){ c.setTransform(dpr,0,0,dpr,0,0); c.clearRect(0,0,W,H); const t=ts/1000, f=FAM[ty], L=CH[ch][1], ok=f[3]>=L; let cx=null;
  if(etat){ const p=clamp((ts-t0)/3000); if(!ok&&ts-t0>1500){ chute(ts); } else { cx=90+(W-180)*(ok?lisse(p):p*.98); f[5](c,W,H,t,cx); }
   if(ok&&p>=1) X.tampon(c,W/2,120,'IL TIENT','#16a34a',1); } else f[5](c,W,H,t,null);
  G.pastille(c,CH[ch][0]+' : portée '+L.toLocaleString('fr-FR')+' m',150,30,'#15803d',14); G.pastille(c,f[0]+' · coût '+f[4]+' sur 4',W-140,30,f[2],14);
  if(etat&&!ok) { if(vis) requestAnimationFrame(draw); return; } const y=H-18; X.fl(c,W/2-70,y,66,y,'#fff',2.4,11); X.fl(c,W/2+70,y,W-66,y,'#fff',2.4,11); G.texte(c,L.toLocaleString('fr-FR')+' m',W/2,y+5,'#fff',15);
  if(vis) requestAnimationFrame(draw); }
 const maj=()=>{ document.querySelectorAll('[data-ch]').forEach(b=>b.classList.toggle('on',+b.dataset.ch===ch)); document.querySelectorAll('[data-ty]').forEach(b=>b.classList.toggle('on',+b.dataset.ty===ty)); etat=0; msg.textContent=''; };
 document.querySelectorAll('[data-ch]').forEach(b=>b.addEventListener('click',()=>{ ch=+b.dataset.ch; maj(); })); document.querySelectorAll('[data-ty]').forEach(b=>b.addEventListener('click',()=>{ ty=+b.dataset.ty; maj(); }));
 document.getElementById('simGo').addEventListener('click',()=>{ etat=1; t0=performance.now(); const L=CH[ch][1], ok=FAM[ty][3]>=L, mieux=FAM.findIndex(f=>f[3]>=L);
  setTimeout(()=>{ if(!etat) return; if(!ok){ msg.style.color='#b91c1c'; msg.textContent='Effondré : ce type de pont ne franchit pas '+L.toLocaleString('fr-FR')+' m.'; }
   else if(ty!==mieux){ msg.style.color='#b45309'; msg.textContent='Il tient, mais il coûte trop cher : un type plus simple suffit.'; }
   else { gagne.add(ch); msg.style.color='#15803d'; msg.textContent='Bon choix : il tient, au plus juste prix. Chantiers réussis : '+gagne.size+' / 4'+(gagne.size===4?'. Bravo, ingénieur !':''); } },ok?3000:2700); });
 new IntersectionObserver(es=>es.forEach(e=>{ const v=vis; vis=e.isIntersecting; if(vis&&!v) requestAnimationFrame(draw); })).observe(cv); maj(); draw(performance.now()); })();
