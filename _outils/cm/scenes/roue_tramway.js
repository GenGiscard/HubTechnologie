/* ====== LA ROUE DE TRAMWAY ====== */
const TR={c:'#b45309',f:'#92400e',rail:'#64748b',roue:'#94a3b8',big:'#dc2626',small:'#2563eb',ok:'#16a34a'};
/* vue de face d'un essieu : dx = décalage latéral (px), k = conicité (0 cylindrique → 1 conique exagérée) */
function essieu(c,W,H,t,o){ const k=o.k??1, dx=o.dx||0, Y=300, xr=[262,558], r0=62, kk=26*k;
 X.fond(c,W,H,'#f0f9ff','#ffffff'); c.fillStyle='#e7e5e4'; c.fillRect(0,Y+22,W,H-Y-22); c.fillStyle='#a8a29e'; for(let x=20;x<W;x+=60) G.boite(c,x,Y+22,40,10,3),c.fill();
 xr.forEach(x=>{ const g=c.createLinearGradient(0,Y,0,Y+22); g.addColorStop(0,'#cbd5e1'); g.addColorStop(1,'#64748b'); c.fillStyle=g; G.boite(c,x-16,Y,32,22,4); c.fill(); });
 // contact : position u (0 bord extérieur → 1 bord intérieur, côté boudin)
 const rr=[]; const ws=[[218,285,1],[535,602,-1]]; // gauche : intérieur à droite ; droite : intérieur à gauche
 ws.forEach(([a,b,s],i)=>{ const xc=xr[i]-dx; const u=s>0?(xc-a)/(b-a):(b-xc)/(b-a); rr.push(r0+kk*(u-.5)); });
 const yc=rr.map(r=>Y-r);
 // essieu
 c.strokeStyle='#475569'; c.lineWidth=12; c.lineCap='round'; c.beginPath(); c.moveTo(252+dx,yc[0]); c.lineTo(568+dx,yc[1]); c.stroke();
 ws.forEach(([a,b,s],i)=>{ const A=a+dx,B=b+dx, yC=yc[i], ro=r0-kk/2, ri=r0+kk/2; const xo=s>0?A:B, xi=s>0?B:A;
  const g=c.createLinearGradient(A,0,B,0); g.addColorStop(0,'#cbd5e1'); g.addColorStop(.5,'#e2e8f0'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g;
  c.beginPath(); c.moveTo(xo,yC-ro); c.lineTo(xi,yC-ri); c.lineTo(xi,yC+ri); c.lineTo(xo,yC+ro); c.closePath(); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke();
  // boudin
  c.fillStyle='#64748b'; const fw=12; G.boite(c,s>0?xi:xi-fw,yC-ri-14,fw,2*ri+28,4); c.fill();
  if(o.rayons){ const xcn=xr[i]; const col=rr[i]>=rr[1-i]+.5?TR.big:rr[i]<=rr[1-i]-.5?TR.small:TR.ok; c.strokeStyle=col; c.lineWidth=4; c.beginPath(); c.moveTo(xcn,yC); c.lineTo(xcn,Y); c.stroke(); c.fillStyle=col; c.beginPath(); c.arc(xcn,Y,6,0,7); c.fill();
   G.pastille(c,rr[i]>=rr[1-i]+.5?'grand rayon':rr[i]<=rr[1-i]-.5?'petit rayon':'rayon égal',i?710:110,yC,col,13); }
  if(o.tour){ const ang=t*2.2; c.save(); c.translate((A+B)/2,yC); c.fillStyle='#dc2626'; c.beginPath(); c.arc(0,-Math.cos(ang)*(r0-10),6,0,7); c.fill(); c.restore(); }
 });
 if(o.labels){ G.pastille(c,'côté boudin : grand diamètre',410,110,TR.big,13); G.pastille(c,'côté extérieur : petit diamètre',410,150,TR.small,13); }
 return rr; }
creerAnim('conique','cvConique','capConique','ptsConique',[
 {dur:3600,caption:'Ce que tout le monde imagine : une roue cylindrique, même diamètre partout.',
  draw(c,p,W,H,t){ essieu(c,W,H,t,{k:0}); }},
 {dur:4600,caption:'La vraie roue est conique : plus large côté boudin. Ici, la pente est exagérée.',
  draw(c,p,W,H,t){ essieu(c,W,H,t,{k:lisse(sous(p,.1,.7)),labels:p>.7}); }},
 {dur:5200,caption:'Les deux roues sont soudées au même essieu : elles tournent toujours ensemble.',
  draw(c,p,W,H,t){ essieu(c,W,H,t,{k:1,tour:true}); G.pastille(c,'même vitesse de rotation',410,120,TR.f,15); }},
 {dur:6400,caption:'Si l’essieu se décale, une roue roule sur un grand rayon, l’autre sur un petit.',
  draw(c,p,W,H,t){ const d=Math.sin(lisse(sous(p,.05,.5))*Math.PI/2)*22; essieu(c,W,H,t,{k:1,dx:d,rayons:true}); X.fl(c,410,110,410+Math.sign(d||1)*60,110,TR.f,3,12); G.texte(c,'décalage',410,96,TR.f,13); }},
]);
/* vue de dessus du virage */
function dessEssieu(c,cx,cy,Ri,Re,o){ const a=Math.PI*(1.22+.56*o.essieu), d=o.dec||0; const ca=Math.cos(a), sa=Math.sin(a);
  const p1=[cx+(Ri+d)*ca,cy+(Ri+d)*sa], p2=[cx+(Re+d)*ca,cy+(Re+d)*sa]; c.strokeStyle='#334155'; c.lineWidth=7; c.beginPath(); c.moveTo(...p1); c.lineTo(...p2); c.stroke();
  [p1,p2].forEach((q,i)=>{ c.save(); c.translate(q[0],q[1]); c.rotate(a+Math.PI/2); c.fillStyle=i?(o.dec?TR.big:'#64748b'):(o.dec?TR.small:'#64748b'); G.boite(c,-22,-8,44,16,5); c.fill(); c.restore(); });
  if(o.dec&&!o.fantome){ X.fl(c,(p1[0]+p2[0])/2-ca*-6,(p1[1]+p2[1])/2,(p1[0]+p2[0])/2+ca*46,(p1[1]+p2[1])/2+sa*46,TR.f,3,12); } }

function virage(c,W,H,t,o){ const cx=410, cy=760, Ri=520, Re=600; if(o.fantome){ dessEssieu(c,cx,cy,Ri,Re,o); return; } X.fond(c,W,H,'#f0fdf4','#ffffff');
 c.lineWidth=40; c.strokeStyle='#e7e5e4'; c.beginPath(); c.arc(cx,cy,(Ri+Re)/2,Math.PI*1.18,Math.PI*1.82); c.stroke();
 for(let a=1.19;a<1.82;a+=.025){ const ca=Math.cos(a*Math.PI), sa=Math.sin(a*Math.PI); c.strokeStyle='#a8a29e'; c.lineWidth=6; c.beginPath(); c.moveTo(cx+(Ri-14)*ca,cy+(Ri-14)*sa); c.lineTo(cx+(Re+14)*ca,cy+(Re+14)*sa); c.stroke(); }
 [[Ri,o.hl?TR.small:'#64748b'],[Re,o.hl?TR.big:'#64748b']].forEach(([R,col])=>{ c.strokeStyle=col; c.lineWidth=o.hl?6:4; c.beginPath(); c.arc(cx,cy,R,Math.PI*1.18,Math.PI*1.82); c.stroke(); });
 if(o.hl){ G.pastille(c,'rail extérieur : plus long',650,110,TR.big,13.5); G.pastille(c,'rail intérieur : plus court',410,330,TR.small,13.5); }
 if(o.essieu!=null) dessEssieu(c,cx,cy,Ri,Re,o);
}
creerAnim('virage','cvVirage','capVirage','ptsVirage',[
 {dur:4200,caption:'En virage, le rail extérieur est plus long que le rail intérieur.',
  draw(c,p,W,H,t){ virage(c,W,H,t,{hl:p>.25}); }},
 {dur:5600,caption:'L’essieu glisse un peu vers l’extérieur : roue extérieure sur un grand diamètre.',
  draw(c,p,W,H,t){ const d=lisse(sous(p,.2,.6)); virage(c,W,H,t,{hl:true,essieu:.5,dec:d*12}); }},
 {dur:6400,caption:'À vitesse de rotation égale, la grande roue va plus loin : l’essieu suit la courbe.',
  draw(c,p,W,H,t){ const e=.12+.62*lisse(p); for(let g=.12;g<e-.05;g+=.12) { c.globalAlpha=.25; virage(c,W,H,t,{hl:true,essieu:g,dec:12,fantome:true}); } c.globalAlpha=1; virage(c,W,H,t,{hl:true,essieu:e,dec:12,traces:e}); }},
]);
/* boudin : coupe d'une roue sur son rail (dx < 0 : la roue va vers l'extérieur) */
function boudin(c,W,H,t,dx,sans){ X.fond(c,W,H,'#f8fafc','#ffffff');
 c.fillStyle='#e7e5e4'; c.fillRect(0,342,W,H);
 const gr=c.createLinearGradient(0,250,0,282); gr.addColorStop(0,'#e2e8f0'); gr.addColorStop(1,'#64748b'); c.fillStyle=gr; G.boite(c,380,250,60,32,8); c.fill(); c.fillStyle='#94a3b8'; c.fillRect(401,280,18,52); G.boite(c,356,328,108,14,4); c.fill();
 const sort=sans&&dx<-150; const dy=sort?Math.min(80,(-150-dx)*1.4):0, rot=sort?Math.min(.35,(-150-dx)*.006):0;
 c.save(); c.translate(dx,dy); c.translate(370,250); c.rotate(-rot); c.translate(-370,-250);
 c.fillStyle='#94a3b8'; c.fillRect(508,112,340,20);  // essieu
 const pts=[[250,80],[250,242],[466,250]]; if(!sans) pts.push([470,282],[480,304],[500,304],[508,276],[508,80]); else pts.push([508,250],[508,80]);
 const g=c.createLinearGradient(250,0,510,0); g.addColorStop(0,'#cbd5e1'); g.addColorStop(1,'#f1f5f9'); c.fillStyle=g; c.beginPath(); pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.closePath(); c.fill();
 c.save(); c.clip(); c.strokeStyle='rgba(71,85,105,.25)'; c.lineWidth=1.2; for(let k=-300;k<400;k+=14){ c.beginPath(); c.moveTo(250+k,80); c.lineTo(250+k+220,300); c.stroke(); } c.restore();
 c.strokeStyle='#334155'; c.lineWidth=2.4; c.beginPath(); pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.closePath(); c.stroke();
 G.texte(c,'roue (coupe)',330,140,'#334155',14); if(!sans) G.texte(c,'boudin',580,300,'#475569',13.5,'left');
 if(!sans){ c.strokeStyle='#475569'; c.lineWidth=1.5; c.beginPath(); c.moveTo(576,296); c.lineTo(504,296); c.stroke(); }
 c.restore();
 G.texte(c,'rail',410,370,'#334155',14);
 if(!sans){ const jeu=466+dx-440; if(jeu>3){ const m=(440+466+dx)/2; X.fl(c,m,262,440,262,TR.ok,2.2,8); X.fl(c,m,262,466+dx,262,TR.ok,2.2,8); G.texte(c,'jeu',m,252,TR.ok,12); G.pastille(c,'jeu : le boudin ne touche pas le rail',410,40,TR.ok,14); }
  else { G.halo(c,446,272,34,'rgba(251,146,60,.85)'); G.pastille(c,'le boudin touche : il retient la roue',410,40,TR.big,14); } }
 if(sans) G.pastille(c,'roue sans boudin',410,40,'#475569',14);
 X.fl(c,150,200,90,200,'#64748b',2.4,10); G.texte(c,'extérieur',120,186,'#64748b',12); X.fl(c,690,330,760,330,'#64748b',2.4,10); G.texte(c,'centre de la voie',725,316,'#64748b',12); }
creerAnim('boudin','cvBoudin','capBoudin','ptsBoudin',[
 {dur:3800,caption:'En temps normal, le boudin ne touche pas le rail : c’est la forme conique qui guide.',
  draw(c,p,W,H,t){ boudin(c,W,H,t,0); }},
 {dur:4600,caption:'Choc, aiguillage, coup de vent : l’écart devient trop grand. Le boudin retient la roue.',
  draw(c,p,W,H,t){ boudin(c,W,H,t,-lisse(sous(p,.1,.5))*26); }},
 {dur:4800,caption:'Sans boudin, la roue glisserait hors du rail : le boudin est une sécurité.',
  draw(c,p,W,H,t){ const d=lisse(sous(p,.1,.8)); boudin(c,W,H,t,-d*230,true); X.tampon(c,640,190,'DÉRAILLEMENT',TR.big,sous(p,.6,.85),-.1,22); }},
]);
/* ====== SIMULATEUR : l'auto-centrage ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const msg=document.getElementById('simMsg'); let conique=true, y=0, v=0, hist=[], last=performance.now(), off=0;
 const bC=document.getElementById('bCon'), bY=document.getElementById('bCyl');
 function mode(m){ conique=m; bC.classList.toggle('on',m); bY.classList.toggle('on',!m); hist=[]; y=0; v=0; msg.textContent=m?'Roues coniques : décale l’essieu et observe.':'Roues cylindriques : décale l’essieu et observe.'; }
 bC.addEventListener('click',()=>mode(true)); bY.addEventListener('click',()=>mode(false));
 document.getElementById('bDec').addEventListener('click',()=>{ y=38; v=0; msg.textContent=conique?'Il oscille puis revient au centre : c’est le mouvement de lacet.':'Rien ne le ramène : il reste décalé jusqu’au boudin.'; });
 function frame(ts){ const dt=Math.min(.05,(ts-last)/1000); last=ts; off=(off+dt*160)%60;
  if(conique){ v+=(-3.2*y-.55*v)*dt; } else { v+=(y>0?1:-1)*.6*dt*(Math.abs(y)>.5?1:0); } y+=v*dt*6; if(Math.abs(y)>44){ y=44*Math.sign(y); v=0; }
  hist.push(y); if(hist.length>220) hist.shift();
  c.setTransform(dpr,0,0,dpr,0,0); X.fond(c,W,H,'#f8fafc','#ffffff');
  const yc=190; c.fillStyle='#e7e5e4'; c.fillRect(0,yc-90,W,180); for(let x=-off;x<W;x+=60){ c.fillStyle='#a8a29e'; G.boite(c,x,yc-80,22,160,4); c.fill(); }
  c.fillStyle='#64748b'; c.fillRect(0,yc-62,W,10); c.fillRect(0,yc+52,W,10);
  c.strokeStyle='rgba(22,163,74,.6)'; c.lineWidth=1.5; c.setLineDash([8,6]); c.beginPath(); c.moveTo(0,yc); c.lineTo(W,yc); c.stroke(); c.setLineDash([]);
  c.strokeStyle=TR.c; c.lineWidth=3.5; c.beginPath(); hist.forEach((h,i)=>{ const x=560-(hist.length-1-i)*2.4; i?c.lineTo(x,yc+h):c.moveTo(x,yc+h); }); c.stroke();
  const ay=yc+y; c.strokeStyle='#334155'; c.lineWidth=8; c.beginPath(); c.moveTo(560,ay-70); c.lineTo(560,ay+70); c.stroke();
  [-1,1].forEach(s=>{ c.fillStyle=conique?'#94a3b8':'#cbd5e1'; G.boite(c,540,ay+s*57-8,40,16,5); c.fill(); c.strokeStyle='#475569'; c.lineWidth=1.5; c.stroke(); });
  G.texte(c,'vue de dessus',90,40,'#64748b',13); G.texte(c,'trajet du centre de l’essieu',330,350,TR.f,13); G.texte(c,'centre de la voie',700,yc-8,TR.ok,12);
  requestAnimationFrame(frame); }
 mode(true); requestAnimationFrame(frame); })();
