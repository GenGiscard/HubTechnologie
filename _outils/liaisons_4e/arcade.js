/* ===================== ARC : moteur de mini-jeux d'arcade (style jeux de téléphone) ===================== */
const ARC=(()=>{ const A={}, PI=Math.PI;
 const melange=a=>{ const b=a.slice(); for(let i=b.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [b[i],b[j]]=[b[j],b[i]]; } return b; };
 A.melange=melange;
 const coeur=(c,x,y,s,col)=>{ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=col; c.beginPath(); c.moveTo(0,6); c.bezierCurveTo(-14,-4,-8,-16,0,-8); c.bezierCurveTo(8,-16,14,-4,0,6); c.fill(); c.restore(); };
 const txt=(c,t,x,y,o={})=>{ c.save(); c.font=`${o.w||800} ${o.s||16}px Inter,'Segoe UI',sans-serif`; c.textAlign=o.a||'center'; c.textBaseline=o.b||'middle'; if(o.ombre){ c.fillStyle='rgba(0,0,0,.35)'; c.fillText(t,x+2,y+2); } c.fillStyle=o.c||'#fff'; c.fillText(t,x,y); c.restore(); };
 A.txt=txt;
 // texte sur plusieurs lignes dans une largeur donnée
 const lignes=(c,t,maxw,s,w=800)=>{ c.save(); c.font=`${w} ${s}px Inter,'Segoe UI',sans-serif`; const mots=String(t).split(' '), L=[]; let l=''; for(const m of mots){ const e=l?l+' '+m:m; if(c.measureText(e).width>maxw&&l){ L.push(l); l=m; } else l=e; } if(l) L.push(l); c.restore(); return L; };
 A.lignes=lignes;
 A.texteBloc=(c,t,x,y,maxw,o={})=>{ const s=o.s||16, L=lignes(c,t,maxw,s,o.w||800), lh=s*1.22; L.forEach((l,i)=>txt(c,l,x,y+(i-(L.length-1)/2)*lh,o)); return L.length; };
 A.bouton=(c,x,y,w,h,t,o={})=>{ c.save(); c.fillStyle=o.ombre||'rgba(0,0,0,.25)'; K.D.boite(c,x,y+5,w,h,o.r||16); c.fill(); c.fillStyle=o.f||'#fff'; K.D.boite(c,x,y,w,h,o.r||16); c.fill(); if(o.bord){ c.strokeStyle=o.bord; c.lineWidth=3; c.stroke(); } c.restore(); A.texteBloc(c,t,x+w/2,y+h/2,w-20,{s:o.s||17,c:o.c||'#0f172a',w:900}); };

 A.jeu=(id,cfg)=>{ const el=document.getElementById(id); if(!el) return; const W=cfg.W||900, H=cfg.H||560, cle=cfg.cle;
  let G=null, raf=0;
  const accueil=()=>{ cancelAnimationFrame(raf); el.innerHTML=`<div class="ecran arc-ecran"><span class="pill">${cfg.sous||'Jeu'}</span><h2>${cfg.titre}</h2><p>${cfg.regle}</p>${cfg.commandes?`<p class="arc-cmd">${cfg.commandes}</p>`:''}<p><b>Record : ${K.get(cle,0)} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=jouer; };
  const fin=()=>{ if(!G||G.fini) return; G.fini=true; setTimeout(()=>{ cancelAnimationFrame(raf); const sc=Math.round(G.score), b=Math.max(sc,K.get(cle,0)); K.set(cle,b); const rec=sc>=b&&sc>0;
    el.innerHTML=`<div class="ecran arc-ecran"><span class="pill">Partie terminée</span><div class="big" style="margin:10px 0">${sc} pts</div>${rec?'<p><b>Nouveau record !</b></p>':`<p>Record : ${b} pts</p>`}${G.bilan?`<p>${G.bilan}</p>`:''}<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><button class="btn p" id="go">Rejouer</button><button class="btn s" id="menu">Règles</button></div></div>`;
    el.querySelector('#go').onclick=jouer; el.querySelector('#menu').onclick=accueil; },900); };
  const jouer=()=>{ cancelAnimationFrame(raf); el.innerHTML='<div class="arc"><canvas></canvas></div>'; const cv=el.querySelector('canvas'); cv.style.width='100%'; cv.style.display='block'; cv.style.borderRadius='18px'; cv.style.touchAction='none'; const c=K.canvas(cv,W,H);
   G={W,H,c,t:0,score:0,vies:cfg.vies??3,combo:0,fini:false,fx:[],flots:[],sh:0,inv:0,cfg,
    gain(n,x,y,col='#fde047'){ this.score+=n; this.flot(x,y,'+'+Math.round(n),col); },
    perte(x,y,msg){ if(this.inv>0) return false; this.vies--; this.combo=0; this.inv=cfg.invincible??.6; this.secoue(12); if(msg) this.flot(x,y,msg,'#fca5a5',1.8); if(this.vies<=0) fin(); return true; },
    flot(x,y,t,col='#fff',d=1.1){ this.flots.push({x,y,t,col,v:0,d}); },
    burst(x,y,col,n=16){ for(let i=0;i<n;i++){ const a=Math.random()*2*PI, v=80+Math.random()*260; this.fx.push({x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v-80,v:0,col,r:2+Math.random()*4}); } },
    secoue(a){ this.sh=Math.max(this.sh,a); }, fin };
   A.G=G; cfg.init&&cfg.init(G);
   // entrées
   const pos=e=>{ const r=cv.getBoundingClientRect(); return [(e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height]; };
   let down=null;
   cv.addEventListener('pointerdown',e=>{ e.preventDefault(); cv.setPointerCapture&&cv.setPointerCapture(e.pointerId); const [x,y]=pos(e); down={x,y,t:performance.now()}; G.appui=true; cfg.onDown&&cfg.onDown(G,x,y); });
   cv.addEventListener('pointermove',e=>{ const [x,y]=pos(e); cfg.onMove&&cfg.onMove(G,x,y,!!down); });
   const up=e=>{ if(!down) return; const [x,y]=pos(e), dx=x-down.x, dy=y-down.y, dt=performance.now()-down.t; G.appui=false; cfg.onUp&&cfg.onUp(G,x,y);
    if(Math.hypot(dx,dy)>45&&dt<600&&cfg.onSwipe) cfg.onSwipe(G,Math.abs(dx)>Math.abs(dy)?(dx>0?'droite':'gauche'):(dy>0?'bas':'haut')); else cfg.onTap&&cfg.onTap(G,down.x,down.y); down=null; };
   cv.addEventListener('pointerup',up); cv.addEventListener('pointercancel',()=>{ down=null; G.appui=false; });
   const key=e=>{ if(!document.body.contains(cv)||G.fini){ document.removeEventListener('keydown',key); return; } const k={ArrowLeft:'gauche',ArrowRight:'droite',ArrowUp:'haut',ArrowDown:'bas',' ':'espace',Enter:'espace',a:'gauche',q:'gauche',d:'droite',z:'haut',w:'haut',s:'bas'}[e.key]||e.key; if(['gauche','droite','haut','bas','espace'].includes(k)) e.preventDefault(); cfg.onKey&&cfg.onKey(G,k); };
   document.addEventListener('keydown',key);
   let last=performance.now();
   const boucle=now=>{ if(!document.body.contains(cv)) return; const dt=Math.min(.05,(now-last)/1000); last=now; if(!G.fini||G.t<999){ G.t+=dt; G.inv=Math.max(0,G.inv-dt); cfg.update&&!G.fini&&cfg.update(G,dt); }
    c.save(); if(G.sh>.3){ c.translate((Math.random()-.5)*G.sh,(Math.random()-.5)*G.sh); G.sh*=.86; }
    cfg.draw(G,c);
    G.fx=G.fx.filter(p=>{ p.v+=dt; p.x+=p.vx*dt; p.y+=p.vy*dt; p.vy+=600*dt; c.globalAlpha=Math.max(0,1-p.v/.8); c.fillStyle=p.col; c.beginPath(); c.arc(p.x,p.y,p.r,0,7); c.fill(); c.globalAlpha=1; return p.v<.8; });
    G.flots=G.flots.filter(f=>{ f.v+=dt; c.globalAlpha=Math.max(0,1-f.v/f.d); txt(c,f.t,f.x,f.y-f.v*50,{s:22,c:f.col,w:900,ombre:true}); c.globalAlpha=1; return f.v<f.d; });
    c.restore();
    if(cfg.hud!==false){ c.save(); c.fillStyle='rgba(15,23,42,.55)'; K.D.boite(c,12,10,170,40,14); c.fill(); txt(c,Math.round(G.score)+' pts',97,30,{s:19,w:900}); if(G.combo>=3){ c.fillStyle='rgba(234,88,12,.9)'; K.D.boite(c,190,10,112,40,14); c.fill(); txt(c,'combo ×'+G.combo,246,30,{s:15,w:900}); }
     if(cfg.vies!==0){ c.fillStyle='rgba(15,23,42,.55)'; K.D.boite(c,W-20-36*(cfg.vies??3),10,8+36*(cfg.vies??3),40,14); c.fill(); for(let i=0;i<(cfg.vies??3);i++) coeur(c,W-30-i*36,32,1.25,i<G.vies?'#f43f5e':'rgba(255,255,255,.25)'); } c.restore(); }
    raf=requestAnimationFrame(boucle); };
   raf=requestAnimationFrame(boucle); };
  accueil(); };

 /* ---------- 1. NINJA : trancher les bonnes cartes au vol ---------- */
 const decoNinja=G=>{ const W=G.W, H=G.H, r=(a,b)=>a+Math.random()*(b-a);
  G.etoiles=[...Array(70)].map(()=>({x:r(0,W),y:r(0,H*.6),s:r(.6,1.8),p:r(0,6)}));
  const mont=(base,amp,n)=>{ const p=[]; for(let i=0;i<=n;i++) p.push([i*W/n, base-amp*(.4+.6*Math.abs(Math.sin(i*1.7+amp)))-r(0,amp*.25)]); return p; };
  G.mont1=mont(H-150,120,9); G.mont2=mont(H-80,80,13);
  G.bambous=[[34,0],[78,1.3],[118,2.1],[W-36,.7],[W-82,1.9],[W-124,2.8]].map(([x,p])=>({x,p,w:r(13,19)}));
  G.petales=[...Array(22)].map(()=>({x:r(0,W),y:r(-H,H),v:r(25,60),a:r(0,6),s:r(4,7)})); };
 const fondNinja=(G,c)=>{ const W=G.W, H=G.H; let g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,'#0b0a24'); g.addColorStop(.55,'#2b1f5c'); g.addColorStop(1,'#5b2160'); c.fillStyle=g; c.fillRect(0,0,W,H);
  G.etoiles.forEach(e=>{ c.globalAlpha=.35+.45*Math.abs(Math.sin(G.t*1.5+e.p)); c.fillStyle='#fff'; c.beginPath(); c.arc(e.x,e.y,e.s,0,7); c.fill(); }); c.globalAlpha=1;
  const mx=W-190, my=175; g=c.createRadialGradient(mx,my,40,mx,my,170); g.addColorStop(0,'rgba(254,243,199,.45)'); g.addColorStop(1,'rgba(254,243,199,0)'); c.fillStyle=g; c.fillRect(mx-170,my-170,340,340);
  c.fillStyle='#fef3c7'; c.beginPath(); c.arc(mx,my,58,0,7); c.fill(); c.fillStyle='rgba(217,119,6,.13)'; [[-18,-12,13],[16,10,9],[8,-24,6],[-10,22,7]].forEach(([a,b,rr])=>{ c.beginPath(); c.arc(mx+a,my+b,rr,0,7); c.fill(); });
  [[G.mont1,'#24184f'],[G.mont2,'#170f37']].forEach(([m,col])=>{ c.fillStyle=col; c.beginPath(); c.moveTo(0,H); m.forEach(([x,y],i)=>{ if(i===0) c.lineTo(x,y); else { const [px,py]=m[i-1]; c.quadraticCurveTo(px+(x-px)*.5,Math.min(py,y)-18,x,y); } }); c.lineTo(W,H); c.closePath(); c.fill(); });
  // pagode au loin
  c.save(); c.translate(W*.3,H-150); c.fillStyle='#120c2c'; for(let k=0;k<3;k++){ const w=70-k*16, y=-k*34; c.fillRect(-w*.32,y-28,w*.64,28); c.beginPath(); c.moveTo(-w*.75,y-24); c.quadraticCurveTo(0,y-46,w*.75,y-24); c.lineTo(w*.5,y-34); c.lineTo(-w*.5,y-34); c.closePath(); c.fill(); } c.fillStyle='rgba(253,224,71,.55)'; c.fillRect(-6,-20,5,8); c.fillRect(3,-54,5,8); c.restore();
  // bambous au premier plan
  G.bambous.forEach(b=>{ const sw=Math.sin(G.t*.9+b.p)*6; c.save(); c.translate(b.x,H); c.rotate(sw*.004); const g2=c.createLinearGradient(-b.w/2,0,b.w/2,0); g2.addColorStop(0,'#0c3b25'); g2.addColorStop(.45,'#1f7a46'); g2.addColorStop(1,'#0a2e1d'); c.fillStyle=g2; c.fillRect(-b.w/2,-H-20,b.w,H+20);
   c.fillStyle='#062014'; for(let y=-60-b.p*30;y>-H;y-=92){ c.fillRect(-b.w/2-2,y,b.w+4,5); } c.fillStyle='#166534'; for(let y=-130-b.p*20;y>-H;y-=150){ c.save(); c.translate(b.w/2,y); c.rotate(-.5+Math.sin(G.t+b.p)*.08); c.beginPath(); c.ellipse(22,0,26,6,0,0,7); c.fill(); c.restore(); } c.restore(); });
  // pétales
  c.fillStyle='rgba(251,207,232,.85)'; G.petales.forEach(p=>{ p.y+=p.v*.016; p.x+=Math.sin(G.t+p.a)*.6+.4; if(p.y>H+10){ p.y=-10; p.x=Math.random()*W; } c.save(); c.translate(p.x,p.y); c.rotate(G.t*2+p.a); c.beginPath(); c.ellipse(0,0,p.s,p.s*.55,0,0,7); c.fill(); c.restore(); });
  g=c.createRadialGradient(W/2,H/2,H*.35,W/2,H/2,H*.95); g.addColorStop(0,'rgba(0,0,0,0)'); g.addColorStop(1,'rgba(0,0,0,.45)'); c.fillStyle=g; c.fillRect(0,0,W,H); };
 const shuriken=(c,x,y,r,a,col)=>{ c.save(); c.translate(x,y); c.rotate(a); c.fillStyle=col; c.beginPath(); for(let i=0;i<8;i++){ const rr=i%2?r*.32:r, an=i*PI/4; c.lineTo(Math.cos(an)*rr,Math.sin(an)*rr); } c.closePath(); c.fill(); c.fillStyle='rgba(15,23,42,.9)'; c.beginPath(); c.arc(0,0,r*.18,0,7); c.fill(); c.restore(); };
 A.ninja=(id,o)=>A.jeu(id,{o,cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Souris ou doigt : glisse à travers les cartes pour les trancher (un clic marche aussi).',vies:3,
  init(G){ G.objs=[]; G.morceaux=[]; G.trail=[]; G.coupes=[]; G.spawn=.6; G.cible=o.cibles[0]; G.tc=0; G.ok=0; G.flash=1.5; G.rouge=0; G.lv=G.vies; decoNinja(G); },
  update(G,dt){ G.tc+=dt; G.flash=Math.max(0,G.flash-dt); G.rouge=Math.max(0,G.rouge-dt); if(G.vies<G.lv){ G.rouge=.45; G.lv=G.vies; }
   if(G.tc>(o.duree||16)){ G.tc=0; const autres=o.cibles.filter(x=>x!==G.cible); G.cible=autres[Math.floor(Math.random()*autres.length)]; G.flash=1.8; G.objs.forEach(b=>b.fuite=true); }
   const lv=Math.min(1,G.t/90); G.spawn-=dt; if(G.spawn<=0){ G.spawn=1.25-.55*lv; const n=Math.random()<.25+lv*.35?2:1; for(let i=0;i<n;i++){ const bons=o.items.filter(it=>it[1]===G.cible), mauvais=o.items.filter(it=>it[1]!==G.cible), L=(Math.random()<.45&&bons.length)?bons:mauvais, it=L[Math.floor(Math.random()*L.length)];
     const x=170+Math.random()*(G.W-340); G.objs.push({x,y:G.H+60,vx:(G.W/2-x)*(.25+Math.random()*.4),vy:-(650+Math.random()*130+lv*60),r:60,it,rot:(Math.random()-.5)*.6,vr:(Math.random()-.5)*1.4,teinte:Math.floor(Math.random()*4)}); } }
   const g=720+lv*160; G.objs.forEach(b=>{ b.vy+=g*dt; b.x+=b.vx*dt; b.y+=b.vy*dt; b.rot+=b.vr*dt; });
   G.objs=G.objs.filter(b=>{ if(b.y>G.H+80&&b.vy>0){ if(b.it[1]===G.cible&&!b.fuite){ G.combo=0; G.flot(b.x,G.H-40,'raté','#fcd34d'); } return false; } return true; });
   G.morceaux.forEach(m=>{ m.vy+=g*dt; m.x+=m.vx*dt; m.y+=m.vy*dt; m.rot+=m.vr*dt; }); G.morceaux=G.morceaux.filter(m=>m.y<G.H+140);
   G.coupes=G.coupes.filter(s=>G.t-s.t<.25); G.trail=G.trail.filter(p=>G.t-p.t<.14); },
  draw(G,c){ fondNinja(G,c);
   const TEINTES=[['#fff7ed','#fed7aa'],['#eff6ff','#bfdbfe'],['#f0fdf4','#bbf7d0'],['#fdf4ff','#f5d0fe']];
   const carte=(b,clip)=>{ const w=2*b.r+16, h=b.r*(o.dessin?1.8:1.5); c.save(); c.translate(b.x,b.y); c.rotate(b.rot); if(clip) clip();
    c.shadowColor=o.couleur||'#6366f1'; c.shadowBlur=24; c.fillStyle='rgba(0,0,0,.4)'; K.D.boite(c,-w/2+6,-h/2+9,w,h,18); c.fill(); c.shadowBlur=0;
    const [t1,t2]=TEINTES[b.teinte||0], gr=c.createLinearGradient(0,-h/2,0,h/2); gr.addColorStop(0,'#ffffff'); gr.addColorStop(.6,t1); gr.addColorStop(1,t2); c.fillStyle=gr; K.D.boite(c,-w/2,-h/2,w,h,18); c.fill();
    c.save(); K.D.boite(c,-w/2,-h/2,w,h,18); c.clip(); c.fillStyle=o.couleur||'#6366f1'; c.fillRect(-w/2,-h/2,w,13); c.fillStyle='rgba(255,255,255,.55)'; c.beginPath(); c.ellipse(-w*.18,-h*.22,w*.32,7,-.12,0,7); c.fill(); c.restore();
    c.strokeStyle='#0f172a'; c.lineWidth=3.5; K.D.boite(c,-w/2,-h/2,w,h,18); c.stroke();
    if(o.dessin) o.dessin(c,b.it,0,-10); A.texteBloc(c,b.it[0],0,o.dessin?b.r*.6:6,w-22,{s:o.dessin?14:17,c:'#0f172a',w:900}); c.restore(); };
   G.objs.forEach(b=>carte(b));
   G.morceaux.forEach(m=>carte(m,()=>{ c.beginPath(); c.rect(m.cote<0?-110:0,-110,110,220); c.clip(); }));
   // éclairs de coupe
   G.coupes.forEach(s=>{ const k=1-(G.t-s.t)/.25; c.save(); c.translate(s.x,s.y); c.rotate(s.a); c.globalAlpha=k; c.shadowColor=s.col; c.shadowBlur=20; c.fillStyle='#fff'; c.beginPath(); c.moveTo(-110*k-30,0); c.lineTo(0,-5*k); c.lineTo(110*k+30,0); c.lineTo(0,5*k); c.closePath(); c.fill(); c.restore(); });
   // lame : traînée effilée lumineuse
   const T=G.trail; if(T.length>1){ const L=[], R=[]; for(let i=0;i<T.length;i++){ const a=T[Math.max(0,i-1)], b=T[Math.min(T.length-1,i+1)], dx=b.x-a.x, dy=b.y-a.y, n=Math.hypot(dx,dy)||1, w=1+9*(i/(T.length-1)); L.push([T[i].x-dy/n*w,T[i].y+dx/n*w]); R.push([T[i].x+dy/n*w,T[i].y-dx/n*w]); }
    const poly=(col,blur)=>{ c.save(); c.shadowColor='#67e8f9'; c.shadowBlur=blur; c.fillStyle=col; c.beginPath(); L.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y)); R.reverse().forEach(([x,y])=>c.lineTo(x,y)); R.reverse(); c.closePath(); c.fill(); c.restore(); };
    poly('rgba(103,232,249,.55)',26); poly('#fff',8); }
   // bandeau de consigne
   const s=1+G.flash*.18*Math.abs(Math.sin(G.t*9)); c.save(); c.translate(G.W/2,96); c.scale(s,s); c.shadowColor='rgba(0,0,0,.5)'; c.shadowBlur=18; c.fillStyle='#1c1030'; K.D.boite(c,-290,-31,580,62,16); c.fill(); c.shadowBlur=0;
   c.strokeStyle=G.flash>0?'#fde047':'#d4a017'; c.lineWidth=3; K.D.boite(c,-290,-31,580,62,16); c.stroke(); c.strokeStyle='rgba(212,160,23,.4)'; c.lineWidth=1.5; K.D.boite(c,-282,-23,564,46,11); c.stroke();
   shuriken(c,-252,0,15,G.t*4,'#cbd5e1'); shuriken(c,252,0,15,-G.t*4,'#cbd5e1'); A.texteBloc(c,o.formatCible(G.cible),0,1,460,{s:21,w:900,c:G.flash>0?'#fde047':'#fff'}); c.restore();
   if(G.flash>.2){ c.save(); c.globalAlpha=Math.min(1,G.flash); A.txt(c,'Nouvelle consigne !',G.W/2,150,{s:18,w:900,c:'#fde047',ombre:true}); c.restore(); }
   if(G.rouge>0){ const g=c.createRadialGradient(G.W/2,G.H/2,G.H*.3,G.W/2,G.H/2,G.H*.9); g.addColorStop(0,'rgba(239,68,68,0)'); g.addColorStop(1,`rgba(239,68,68,${G.rouge*1.3})`); c.fillStyle=g; c.fillRect(0,0,G.W,G.H); } },
  onDown(G,x,y){ G.trail=[{x,y,t:G.t}]; G.objs.slice().forEach(b=>{ if(Math.hypot(x-b.x,y-b.y)<b.r) couper(G,b,0); }); },
  onMove(G,x,y,app){ if(!app) return; const p=G.trail[G.trail.length-1]; G.trail.push({x,y,t:G.t}); if(!p) return; G.objs.slice().forEach(b=>{ const dx=x-p.x, dy=y-p.y, l2=dx*dx+dy*dy||1, u=Math.max(0,Math.min(1,((b.x-p.x)*dx+(b.y-p.y)*dy)/l2)); if(Math.hypot(p.x+u*dx-b.x,p.y+u*dy-b.y)<b.r) couper(G,b,Math.atan2(dy,dx)); }); } });
 function couper(G,b,a){ G.objs=G.objs.filter(x=>x!==b); const bon=b.it[1]===G.cible; G.coupes.push({x:b.x,y:b.y,a,t:G.t,col:bon?'#86efac':'#f87171'});
  [-1,1].forEach(cote=>G.morceaux.push({...b,cote,vx:b.vx+cote*150,vy:b.vy-140,vr:b.vr+cote*3.2}));
  if(bon){ G.combo++; G.ok++; G.gain(10+5*Math.min(10,G.combo),b.x,b.y-40); G.burst(b.x,b.y,'#86efac',22); G.burst(b.x,b.y,'#fde047',10); }
  else { G.burst(b.x,b.y,'#f87171',22); G.perte(b.x,b.y-40,b.it[0]+' : '+(G.cfg.o.formatValeur?G.cfg.o.formatValeur(b.it[1]):b.it[1])); } }

 /* ---------- 2. SNAKE : manger les bons symboles ---------- */
 A.snake=(id,o)=>{ const C=48, NX=18, NY=10, OX=18, OY=74;
  const vider=G=>{ const occ=new Set(G.serp.map(p=>p.x+','+p.y)); G.jetons.forEach(j=>occ.add(j.x+','+j.y)); let x,y,k=0; do{ x=Math.floor(Math.random()*NX); y=Math.floor(Math.random()*NY); k++; } while(occ.has(x+','+y)&&k<500); return [x,y]; };
  const nouveaux=G=>{ G.jetons=[]; const autres=melange(o.cles.filter(k=>k!==G.cible)).slice(0,3+Math.min(3,Math.floor(G.score/150))); [G.cible,...autres].forEach(k=>{ const [x,y]=vider(G); G.jetons.push({x,y,k}); }); };
  const depart=G=>{ G.serp=[{x:5,y:5},{x:4,y:5},{x:3,y:5},{x:2,y:5}]; G.dir=[1,0]; G.nd=[1,0]; G.pause=.8; };
  A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Flèches du clavier, ou glisse le doigt / clique dans la direction voulue.',vies:3,invincible:0,
   init(G){ depart(G); G.cible=o.cles[Math.floor(Math.random()*o.cles.length)]; G.pas=0; G.grandir=0; nouveaux(G); G.nb=0; },
   update(G,dt){ if(G.pause>0){ G.pause-=dt; return; } G.pas+=dt; const v=Math.max(.085,.17-G.nb*.006); if(G.pas<v) return; G.pas=0; G.dir=G.nd; const h=G.serp[0], n={x:h.x+G.dir[0],y:h.y+G.dir[1]};
    if(n.x<0||n.y<0||n.x>=NX||n.y>=NY||G.serp.some(p=>p.x===n.x&&p.y===n.y)){ G.perte(OX+h.x*C+C/2,OY+h.y*C,'bam !'); if(G.vies>0) depart(G); return; }
    G.serp.unshift(n); const j=G.jetons.find(t=>t.x===n.x&&t.y===n.y);
    if(j){ const px=OX+n.x*C+C/2, py=OY+n.y*C+C/2; if(j.k===G.cible){ G.combo++; G.nb++; G.grandir+=2; G.gain(10+4*Math.min(10,G.combo),px,py-20); G.burst(px,py,'#86efac'); const autres=o.cles.filter(k=>k!==G.cible); G.cible=autres[Math.floor(Math.random()*autres.length)]; nouveaux(G); }
     else { G.burst(px,py,'#f87171'); G.perte(px,py-20,'c’était : '+o.nom(j.k)); G.jetons=G.jetons.filter(t=>t!==j); G.serp.splice(Math.max(3,G.serp.length-2)); const autres=o.cles.filter(k=>k!==G.cible), [x,y]=vider(G); G.jetons.push({x,y,k:autres[Math.floor(Math.random()*autres.length)]}); } }
    if(G.grandir>0) G.grandir--; else G.serp.pop(); },
   draw(G,c){ c.fillStyle='#14532d'; c.fillRect(0,0,G.W,G.H); for(let y=0;y<NY;y++) for(let x=0;x<NX;x++){ c.fillStyle=(x+y)%2?'#a3e635':'#bef264'; c.fillRect(OX+x*C,OY+y*C,C,C); }
    G.jetons.forEach(j=>{ const x=OX+j.x*C, y=OY+j.y*C, b=1+.06*Math.sin(G.t*6+j.x); c.save(); c.translate(x+C/2,y+C/2); c.scale(b,b); c.fillStyle='#fff'; K.D.boite(c,-C/2+2,-C/2+2,C-4,C-4,9); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=1.5; c.stroke(); o.dessin(c,j.k,0,0,(C-8)/128); c.restore(); });
    G.serp.forEach((p,i)=>{ const x=OX+p.x*C, y=OY+p.y*C; c.fillStyle=i===0?'#1d4ed8':(i%2?'#2563eb':'#3b82f6'); K.D.boite(c,x+3,y+3,C-6,C-6,i===0?14:10); c.fill(); if(i===0){ c.fillStyle='#fff'; const ex=G.dir[0]*8, ey=G.dir[1]*8; [[-8,-8],[8,-8]].forEach(([a,b])=>{ const rx=G.dir[0]?ex:a, ry=G.dir[0]?a:ey; c.beginPath(); c.arc(x+C/2+rx,y+C/2+ry,5,0,7); c.fill(); }); } });
    c.fillStyle='rgba(15,23,42,.92)'; K.D.boite(c,320,12,420,52,16); c.fill(); A.texteBloc(c,'Mange : '+o.nom(G.cible).toUpperCase(),530,38,400,{s:19,w:900,c:'#fde047'});
    if(G.pause>0) A.txt(c,'Prêt ?',G.W/2,G.H/2,{s:42,w:900,ombre:true}); },
   onKey(G,k){ const d={gauche:[-1,0],droite:[1,0],haut:[0,-1],bas:[0,1]}[k]; if(d&&!(d[0]===-G.dir[0]&&d[1]===-G.dir[1])) G.nd=d; },
   onSwipe(G,k){ this.onKey(G,k); },
   onTap(G,x,y){ const h=G.serp[0], hx=OX+h.x*C+C/2, hy=OY+h.y*C+C/2, dx=x-hx, dy=y-hy; this.onKey(G,Math.abs(dx)>Math.abs(dy)?(dx>0?'droite':'gauche'):(dy>0?'bas':'haut')); } }); };

 /* ---------- 3. STACK : empiler des blocs, chaque bonne réponse garde le bloc entier ---------- */
 A.stack=(id,o)=>A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Clique sur la bonne réponse, puis clique (ou Espace) pour lâcher le bloc au bon moment.',vies:0,
  init(G){ G.tour=[{x:G.W/2-130,w:260}]; G.etat='q'; G.Q=melange(o.Q); G.qi=0; G.cam=0; G.chute=[]; G.bloc=null; G.msg=''; G.msgT=0; G.hue=200; },
  update(G,dt){ G.msgT=Math.max(0,G.msgT-dt); const cible=Math.max(0,G.tour.length-5)*44; G.cam+=(cible-G.cam)*Math.min(1,dt*5);
   if(G.etat==='bloc'){ const b=G.bloc; b.x+=b.v*dt; if(b.x<40||b.x+b.w>G.W-40){ b.v*=-1; b.x=Math.max(40,Math.min(G.W-40-b.w,b.x)); } }
   G.chute.forEach(m=>{ m.vy+=900*dt; m.y+=m.vy*dt; }); G.chute=G.chute.filter(m=>m.y<G.H+200); },
  draw(G,c){ const g=c.createLinearGradient(0,0,0,G.H); g.addColorStop(0,`hsl(${(G.hue+G.tour.length*6)%360},55%,22%)`); g.addColorStop(1,'#0f172a'); c.fillStyle=g; c.fillRect(0,0,G.W,G.H);
   const Y=i=>G.H-60-i*44+G.cam, blk=(x,y,w,i,al=1)=>{ c.globalAlpha=al; c.fillStyle=`hsl(${(G.hue+i*12)%360},70%,58%)`; c.fillRect(x,y,w,40); c.fillStyle=`hsl(${(G.hue+i*12)%360},70%,42%)`; c.fillRect(x,y+30,w,10); c.globalAlpha=1; };
   G.tour.forEach((b,i)=>blk(b.x,Y(i),b.w,i)); G.chute.forEach(m=>blk(m.x,m.y,m.w,m.i,.8));
   if(G.etat==='bloc') blk(G.bloc.x,Y(G.tour.length),G.bloc.w,G.tour.length);
   A.txt(c,(G.tour.length-1)+(G.tour.length-1>1?' étages':' étage'),G.W-90,30,{s:18,w:900});
   if(G.etat==='q'){ const q=G.Q[G.qi%G.Q.length]; c.fillStyle='rgba(15,23,42,.9)'; K.D.boite(c,90,70,G.W-180,120,20); c.fill(); A.texteBloc(c,q.q,G.W/2,130,G.W-230,{s:20,w:900});
    G.zones=q.c.map((t,i)=>({x:110+i*(G.W-220)/q.c.length+6,y:205,w:(G.W-220)/q.c.length-12,h:70,i})); G.zones.forEach(z=>A.bouton(c,z.x,z.y,z.w,z.h,q.c[z.i],{s:16})); }
   if(G.msgT>0){ c.globalAlpha=Math.min(1,G.msgT*2); c.fillStyle=G.msgOk?'rgba(22,163,74,.95)':'rgba(220,38,38,.95)'; K.D.boite(c,120,70,G.W-240,96,20); c.fill(); A.texteBloc(c,G.msg,G.W/2,118,G.W-280,{s:17,w:800}); c.globalAlpha=1; }
   if(G.etat==='bloc'&&G.msgT<=0) A.txt(c,'Clique pour lâcher le bloc',G.W/2,96,{s:18,w:800,c:'rgba(255,255,255,.8)'}); },
  onTap(G,x,y){ if(G.etat==='q'){ const z=(G.zones||[]).find(z=>x>=z.x&&x<=z.x+z.w&&y>=z.y&&y<=z.y+z.h); if(!z) return; const q=G.Q[G.qi%G.Q.length], ok=z.i===q.r; G.qi++; const top=G.tour[G.tour.length-1]; let w=top.w;
     if(ok){ G.combo++; G.msg='Juste ! '+(q.ex||''); G.msgOk=true; G.gain(5,G.W/2,250,'#86efac'); } else { G.combo=0; w=Math.max(18,w*.6); G.msg='Non : '+q.c[q.r]+'. Ton bloc rétrécit !'; G.msgOk=false; G.secoue(8); }
     G.msgT=ok?1.4:2.6; G.bloc={x:Math.random()<.5?40:G.W-40-w,w,v:(Math.random()<.5?1:-1)*(220+G.tour.length*14)}; G.etat='bloc'; return; }
   if(G.etat==='bloc') lacher(G); },
  onKey(G,k){ if(k==='espace'&&G.etat==='bloc') lacher(G); } });
 function lacher(G){ const b=G.bloc, top=G.tour[G.tour.length-1], a=Math.max(b.x,top.x), z=Math.min(b.x+b.w,top.x+top.w), w=z-a, Y=G.H-60-G.tour.length*44+G.cam;
  if(w<=2){ G.chute.push({x:b.x,y:Y,w:b.w,vy:0,i:G.tour.length}); G.etat='fin'; G.bilan=(G.tour.length-1)+(G.tour.length-1>1?' étages empilés.':' étage empilé.'); G.secoue(14); G.fin(); return; }
  const parfait=Math.abs(b.x-top.x)<6; let nb={x:a,w}; if(parfait){ nb={x:top.x,w:Math.min(top.w+8,300)}; G.flot(G.W/2,Y-20,'Parfait !','#fde047'); G.burst(G.W/2,Y,'#fde047',24); }
  else { const cx=b.x<top.x?b.x:z, cw=b.w-w; G.chute.push({x:cx,y:Y,w:cw,vy:0,i:G.tour.length}); }
  G.tour.push(nb); G.gain(10+(parfait?15:0)+2*Math.min(10,G.combo),nb.x+nb.w/2,Y-10); G.etat='q'; }

 /* ---------- 4. FLAPPY : traverser la bonne porte ---------- */
 A.flappy=(id,o)=>A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Clic, doigt ou Espace : la vis remonte. Passe dans l’ouverture qui porte la bonne réponse.',vies:3,invincible:1.2,
  init(G){ G.y=G.H/2; G.vy=0; G.cols=[]; G.Q=melange(o.Q); G.qi=0; G.tc=1.2; G.vx=170; G.debut=true; },
  update(G,dt){ if(G.debut){ G.y=G.H/2+Math.sin(G.t*3)*10; return; } G.vx=170+Math.min(110,G.t*1.6); G.vy+=1300*dt; G.y+=G.vy*dt; const X=220;
   if(G.y>G.H-30||G.y<20){ if(G.perte(X,G.y,'aïe !')){} G.y=G.H/2; G.vy=-200; }
   G.tc-=dt; if(G.tc<=0){ G.tc=2.9-Math.min(.8,G.t*.01); const q=G.Q[G.qi++%G.Q.length], haut=Math.random()<.5; G.cols.push({x:G.W+60,q,haut,fait:false}); }
   G.cols.forEach(cl=>{ cl.x-=G.vx*dt; const g1=[130,250], g2=[330,450]; if(!cl.fait&&cl.x<X+20&&cl.x+100>X-20){ const dans1=G.y>g1[0]+12&&G.y<g1[1]-12, dans2=G.y>g2[0]+12&&G.y<g2[1]-12; if(!dans1&&!dans2){ if(G.perte(X,G.y,'mur !')) { G.vy=-300; } } }
    if(!cl.fait&&cl.x+100<X-20){ cl.fait=true; const enHaut=G.y<290, bon=enHaut===cl.haut; if(bon){ G.combo++; G.gain(10+5*Math.min(10,G.combo),X,G.y-30); G.burst(X,G.y,'#86efac'); } else { G.perte(X,G.y-30,'c’était : '+cl.q.bon); G.burst(X,G.y,'#f87171'); } } });
   G.cols=G.cols.filter(cl=>cl.x>-140); },
  draw(G,c){ const g=c.createLinearGradient(0,0,0,G.H); g.addColorStop(0,'#38bdf8'); g.addColorStop(1,'#bae6fd'); c.fillStyle=g; c.fillRect(0,0,G.W,G.H);
   for(let i=0;i<6;i++){ const x=((i*190-G.t*30)%1140+1140)%1140-120; c.fillStyle='rgba(255,255,255,.7)'; c.beginPath(); c.ellipse(x,70+i%3*40,60,20,0,0,7); c.fill(); }
   c.fillStyle='#65a30d'; c.fillRect(0,G.H-24,G.W,24);
   const prochaine=G.cols.find(cl=>!cl.fait);
   G.cols.forEach(cl=>{ const x=cl.x, w=100; const murs=[[0,130],[250,330],[450,G.H-24]]; murs.forEach(([a,b])=>{ c.fillStyle='#475569'; c.fillRect(x,a,w,b-a); c.fillStyle='#64748b'; c.fillRect(x,a,12,b-a); c.strokeStyle='#1e293b'; c.lineWidth=2; c.strokeRect(x,a,w,b-a); });
    const lab=(t,yc)=>{ c.fillStyle='rgba(255,255,255,.95)'; K.D.boite(c,x-50,yc-26,w+100,52,12); c.fill(); c.strokeStyle=cl===prochaine?'#f59e0b':'#94a3b8'; c.lineWidth=3; c.stroke(); A.texteBloc(c,t,x+w/2,yc,w+90,{s:14,c:'#0f172a',w:900}); };
    lab(cl.haut?cl.q.bon:cl.q.faux,190); lab(cl.haut?cl.q.faux:cl.q.bon,390); });
   const X=220, a=Math.max(-.6,Math.min(1.1,G.vy/600)); c.save(); c.translate(X,G.y); c.rotate(a+PI/2); if(G.inv>0&&Math.floor(G.t*12)%2) c.globalAlpha=.4;
   c.fillStyle='#64748b'; c.fillRect(-22,-12,14,24); c.fillStyle='#94a3b8'; c.fillRect(-8,-6,34,12); c.strokeStyle='#1e293b'; c.lineWidth=1.5; c.strokeRect(-22,-12,14,24); c.strokeRect(-8,-6,34,12); for(let i=-4;i<24;i+=6){ c.beginPath(); c.moveTo(i,-6); c.lineTo(i+3,6); c.stroke(); } c.restore();
   if(prochaine){ c.fillStyle='rgba(15,23,42,.9)'; K.D.boite(c,200,64,500,52,16); c.fill(); A.texteBloc(c,prochaine.q.q,450,90,480,{s:18,w:900,c:'#fde047'}); }
   if(G.debut) A.txt(c,'Clique pour décoller',G.W/2,G.H/2+80,{s:26,w:900,ombre:true}); },
  onTap(G){ G.debut=false; G.vy=-430; }, onKey(G,k){ if(k==='espace'||k==='haut'){ G.debut=false; G.vy=-430; } } });

 /* ---------- 5. LABO DES ENGRENAGES : puzzle par niveaux ---------- */
 A.engrenages=(id,o)=>{ let m=3.8;
  const rayon=(N,Z)=>N.poulie?Z*.55:Z*m/2;
  A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Clique une roue de la palette pour l’ajouter, clique sur le mécanisme pour enlever la dernière, puis Tester.',vies:0,
   init(G){ G.niv=0; G.essais=0; G.places=[]; G.etat='jeu'; G.ang=0; G.res=null; G.etoiles=0; },
   update(G,dt){ if(G.etat!=='jeu') G.ang+=dt; if(G.etat==='test'){ G.tt+=dt; if(G.tt>2){ const N=o.niveaux[G.niv], r=calc(N,G.places); if(r.ok){ G.etat='ok'; const e=G.essais<=1?3:G.essais===2?2:1; G.etoiles+=e; G.gain(e*100,G.W/2,200); G.burst(G.W/2,220,'#fde047',30); G.res={ok:true,msg:'Bravo ! '+r.n+' tr/min. '+e+' étoile'+(e>1?'s':'')+' sur 3.'}; } else { G.etat='jeu'; G.res={msg:r.msg}; G.secoue(6); } } } },
   draw(G,c){ const N=o.niveaux[G.niv]; c.fillStyle='#0f172a'; c.fillRect(0,0,G.W,G.H); c.strokeStyle='rgba(148,163,184,.08)'; c.lineWidth=1; for(let x=0;x<G.W;x+=30){ c.beginPath(); c.moveTo(x,0); c.lineTo(x,G.H); c.stroke(); }
    c.fillStyle='rgba(30,41,59,.95)'; K.D.boite(c,250,10,520,92,16); c.fill(); A.txt(c,'Niveau '+(G.niv+1)+' / '+o.niveaux.length+'   ·   '+G.etoiles+' étoile'+(G.etoiles>1?'s':''),510,30,{s:14,c:'#94a3b8'}); A.texteBloc(c,N.but,510,66,500,{s:17,w:900,c:'#fde047'});
    const np=G.places.length, nb=Math.min(N.slots,np+1), Zs=[N.Z1,...G.places], rs=[]; m=Math.min(7,560/(Zs.reduce((a,b)=>a+b,0)+(nb>np?18:0)),230/Math.max(...Zs)); for(let i=0;i<=nb;i++) rs.push(i<=np?rayon(N,Zs[i]):34);
    const xs=[0]; for(let i=1;i<=nb;i++) xs.push(xs[i-1]+rs[i-1]+rs[i]+(N.poulie?70:0)); const y=258, dx=(G.W-(xs[nb]+rs[0]+rs[nb]))/2+rs[0];
    if(N.poulie) for(let i=0;i<np;i++){ const x1=xs[i]+dx, x2=xs[i+1]+dx, r1=rs[i], r2=rs[i+1]; c.strokeStyle='#e2e8f0'; c.lineWidth=5; c.beginPath(); c.moveTo(x1,y-r1); c.lineTo(x2,y-r2); c.moveTo(x1,y+r1); c.lineTo(x2,y+r2); c.stroke(); }
    let vit=N.n1, sens=1;
    for(let i=0;i<=nb;i++){ const X=xs[i]+dx;
     if(i>np){ c.setLineDash([8,6]); c.strokeStyle='#64748b'; c.lineWidth=2.5; c.beginPath(); c.arc(X,y,34,0,7); c.stroke(); c.setLineDash([]); A.txt(c,'+',X,y,{s:30,c:'#64748b'}); continue; }
     if(i>0){ vit=vit*Zs[i-1]/Zs[i]; if(!N.poulie) sens=-sens; }
     const Z=Zs[i], col=i===0?'#f59e0b':(i===np?'#38bdf8':'#a78bfa'), a=sens*G.ang*1.6*(vit/N.n1)+(N.poulie?0:(i%2?PI/Z:0));
     if(N.poulie){ c.save(); c.translate(X,y); c.rotate(a); c.fillStyle=col; c.beginPath(); c.arc(0,0,rs[i],0,7); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=3; c.stroke(); c.fillStyle='rgba(15,23,42,.8)'; c.fillRect(-3,-rs[i]+6,6,rs[i]-12); c.beginPath(); c.arc(0,0,7,0,7); c.fill(); c.restore(); }
     else LIA.roue(c,X,y,Z,a,col,m);
     A.txt(c,(N.poulie?'D = '+Z+' mm':'Z = '+Z),X,y+rs[i]+20+(i%2&&!N.poulie&&rs[i]<50?20:0),{s:14,w:900,c:'#e2e8f0'});
     if(i===0){ A.txt(c,'moteur',X-rs[i]-14,y-9,{s:13,c:'#fbbf24',a:'right'}); A.txt(c,N.n1+' tr/min',X-rs[i]-14,y+9,{s:13,c:'#fbbf24',a:'right'}); } else if(i===np) A.txt(c,'sortie',X,y-rs[i]-18,{s:13,c:'#7dd3fc'}); }
    G.zones=[]; const pal=N.palette, pw=Math.min(96,(G.W-230)/pal.length); pal.forEach((Z,i)=>{ const X=40+i*pw; G.zones.push({x:X,y:462,w:pw-8,h:70,Z}); c.fillStyle='#1e293b'; K.D.boite(c,X,462,pw-8,70,12); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke(); A.txt(c,String(Z),X+(pw-8)/2,490,{s:20,w:900}); A.txt(c,N.poulie?'mm':'dents',X+(pw-8)/2,514,{s:11,c:'#94a3b8'}); });
    G.btnT={x:G.W-170,y:462,w:140,h:70}; A.bouton(c,G.btnT.x,G.btnT.y,140,70,G.etat==='ok'?'Suivant':'Tester',{f:G.etat==='ok'?'#22c55e':'#f59e0b',s:19});
    if(G.res){ c.fillStyle=G.res.ok?'rgba(22,163,74,.95)':'rgba(220,38,38,.92)'; K.D.boite(c,170,400,580,50,14); c.fill(); A.texteBloc(c,G.res.msg,460,425,560,{s:15,w:800}); }
    if(G.etat==='test') A.txt(c,'Essai en cours…',460,425,{s:18,w:900,c:'#fde047'}); },
   onTap(G,x,y){ const N=o.niveaux[G.niv], dans=z=>x>=z.x&&x<=z.x+z.w&&y>=z.y&&y<=z.y+z.h;
    if(G.btnT&&dans(G.btnT)){ if(G.etat==='ok'){ if(G.niv+1>=o.niveaux.length){ G.bilan=G.etoiles+' étoiles sur '+3*o.niveaux.length+'.'; G.etat='fini'; G.fin(); return; } G.niv++; G.places=[]; G.essais=0; G.res=null; G.etat='jeu'; return; }
     if(G.etat==='jeu'){ if(!G.places.length){ G.res={msg:'Ajoute au moins une roue.'}; return; } G.essais++; G.etat='test'; G.tt=0; G.ang=0; G.res=null; } return; }
    if(G.etat!=='jeu') return; const z=G.zones.find(dans); if(z){ if(G.places.length<N.slots){ G.places.push(z.Z); G.res=null; } else G.res={msg:'Maximum '+N.slots+' roue'+(N.slots>1?'s':'')+' ici. Clique le mécanisme pour enlever.'}; return; }
    if(y>110&&y<395&&G.places.length){ G.places.pop(); G.res=null; } } }); };
 function calc(N,P){ let n=N.n1, sens=1; const Zs=[N.Z1,...P]; for(let i=1;i<Zs.length;i++){ n=n*Zs[i-1]/Zs[i]; if(!N.poulie) sens=-sens; } n=Math.round(n*100)/100; const okN=Math.abs(n-N.cible)<.5, okS=N.sens===undefined||N.sens===sens;
  const s=sens===1?'même sens que le moteur':'sens inverse du moteur'; return {ok:okN&&okS,n,msg:okN?(okS?'':'Bonne vitesse ('+n+' tr/min) mais '+s+' : il faut l’autre sens.'):'Sortie : '+n+' tr/min. Il faut '+N.cible+' tr/min.'}; }

 /* ---------- 6. RUNNER : choisir le bon couloir ---------- */
 const COUL_VOIE=['#f97316','#0ea5e9','#a855f7'];
 A.runner=(id,o)=>A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Flèches gauche / droite, glisse le doigt, ou clique à gauche / à droite de l’écran.',vies:3,invincible:.3,
  init(G){ G.voie=1; G.vx=1; G.portes=[]; G.pieces=[]; G.Q=melange(o.Q); G.qi=0; G.dist=0; G.v=3.2; G.tp=1.2; G.res=null;
   G.nuages=[...Array(5)].map((_,i)=>({x:i*230+Math.random()*120,y:24+Math.random()*70,s:.6+Math.random()*.6})); },
  update(G,dt){ G.v=3.2+Math.min(3,G.t*.035); G.vx+=(G.voie-G.vx)*Math.min(1,dt*12); G.dist+=G.v*dt;
   G.tp-=dt; if(G.tp<=0&&!G.portes.some(p=>p.z>9)){ G.tp=3.6-Math.min(1.2,G.t*.012); const q=G.Q[G.qi++%G.Q.length], ord=melange([0,1,2]); G.portes.push({z:22,q,ord,fait:false}); for(let k=1;k<5;k++) G.pieces.push({z:22+k*1.4+2,voie:Math.floor(Math.random()*3)}); }
   [...G.portes,...G.pieces].forEach(p=>p.z-=G.v*dt);
   G.portes.forEach(p=>{ if(!p.fait&&p.z<1.4){ p.fait=true; p.choix=G.voie; const choix=p.ord[G.voie], bon=choix===p.q.r; p.bon=bon; G.res={bon,t:G.t}; if(bon){ G.combo++; G.gain(20+5*Math.min(10,G.combo),G.W/2,G.H-190); G.burst(G.W/2+(G.vx-1)*225,G.H-120,'#86efac',26); } else { G.perte(G.W/2,G.H-190,'c’était : '+p.q.c[p.q.r]); G.burst(G.W/2+(G.vx-1)*225,G.H-120,'#f87171',26); } } });
   G.pieces=G.pieces.filter(p=>{ if(p.z<1.3&&p.z>.8&&p.voie===G.voie){ G.gain(2,G.W/2+(p.voie-1)*180,G.H-150,'#fde047'); return false; } return p.z>.5; }); G.portes=G.portes.filter(p=>p.z>.4); },
  draw(G,c){ const W=G.W, H=G.H, hy=170, cx=W/2, LZ=60;
   const P=(voie,z)=>{ const s=1/z; return [cx+(voie-1)*312*s,hy+(H-hy)*s*1.05,s]; };
   // ciel, soleil, nuages
   let g=c.createLinearGradient(0,0,0,hy); g.addColorStop(0,'#38bdf8'); g.addColorStop(.75,'#bae6fd'); g.addColorStop(1,'#fef3c7'); c.fillStyle=g; c.fillRect(0,0,W,hy+2);
   g=c.createRadialGradient(W*.8,70,10,W*.8,70,120); g.addColorStop(0,'rgba(255,251,235,1)'); g.addColorStop(.25,'rgba(254,240,138,.9)'); g.addColorStop(1,'rgba(254,240,138,0)'); c.fillStyle=g; c.fillRect(W*.8-120,0,240,190);
   G.nuages.forEach(n=>{ const x=((n.x-G.t*12*n.s)%(W+260)+W+260)%(W+260)-130; c.fillStyle='rgba(255,255,255,.92)'; [[0,0,28],[26,-10,24],[52,0,26],[24,8,26]].forEach(([a,b,r])=>{ c.beginPath(); c.arc(x+a*n.s,n.y+b*n.s,r*n.s,0,7); c.fill(); }); });
   // collines
   const colline=(base,amp,f,ph,col)=>{ c.fillStyle=col; c.beginPath(); c.moveTo(0,hy+1); for(let x=0;x<=W;x+=20) c.lineTo(x,base-amp*(.5+.5*Math.sin(x*f+ph))); c.lineTo(W,hy+1); c.closePath(); c.fill(); };
   colline(hy-6,40,.008,1,'#7dd3a0'); colline(hy+1,22,.015,3,'#4ade80');
   // herbe en bandes (effet de vitesse)
   c.fillStyle='#4d7c0f'; c.fillRect(0,hy,W,H-hy);
   for(let k=0;k<40;k++){ const z1=.8+k*1.1-(G.dist%2.2), z2=z1+1.1; if(z1>LZ||k%2) continue; if(z2<.8) continue; const y1=P(1,Math.max(.8,z1))[1], y2=P(1,z2)[1]; c.fillStyle='#65a30d'; c.fillRect(0,y2,W,y1-y2); }
   g=c.createLinearGradient(0,hy,0,hy+40); g.addColorStop(0,'rgba(254,243,199,.7)'); g.addColorStop(1,'rgba(254,243,199,0)'); c.fillStyle=g; c.fillRect(0,hy,W,40);
   // route + bordures rouges et blanches
   const bord=(v,z)=>P(v,z); const [a1,b1]=bord(-.62,.8), [a2,b2]=bord(2.62,.8), [a3,b3]=bord(2.62,LZ), [a4,b4]=bord(-.62,LZ);
   g=c.createLinearGradient(0,hy,0,H); g.addColorStop(0,'#64748b'); g.addColorStop(1,'#334155'); c.fillStyle=g; c.beginPath(); c.moveTo(a1,b1); c.lineTo(a2,b2); c.lineTo(a3,b3); c.lineTo(a4,b4); c.closePath(); c.fill();
   for(let k=0;k<60;k++){ const z1=.8+k*.8-(G.dist%1.6), z2=z1+.8; if(z2<.8||z1>LZ) continue; const za=Math.max(.8,z1); c.fillStyle=k%2?'#ef4444':'#f8fafc';
    [[-.62,-.78],[2.62,2.78]].forEach(([u,v])=>{ const [x1,y1]=P(u,za),[x2,y2]=P(v,za),[x3,y3]=P(v,z2),[x4,y4]=P(u,z2); c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.lineTo(x3,y3); c.lineTo(x4,y4); c.closePath(); c.fill(); }); }
   // couloir du joueur légèrement éclairé
   { const v0=G.vx-.5, v1=G.vx+.5, [x1,y1]=P(v0,.8),[x2]=P(v1,.8),[x3,y3]=P(v1,LZ),[x4]=P(v0,LZ); g=c.createLinearGradient(0,y3,0,y1); g.addColorStop(0,'rgba(255,255,255,0)'); g.addColorStop(1,'rgba(255,255,255,.10)'); c.fillStyle=g; c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y1); c.lineTo(x3,y3); c.lineTo(x4,y3); c.closePath(); c.fill(); }
   // pointillés de couloirs
   for(let k=0;k<40;k++){ const z=.8+((k*1.2-G.dist)%48+48)%48; if(z>30) continue; [.5,1.5].forEach(v=>{ const [x1,y1,s]=P(v,z), [x2,y2]=P(v,z+.55); c.strokeStyle='rgba(255,255,255,.85)'; c.lineWidth=Math.max(1,7*s); c.lineCap='round'; c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); }); }
   // décor + objets triés par profondeur
   const deco=[]; for(let k=0;k<24;k++){ const z=.9+((k*1.5-G.dist)%36+36)%36; deco.push({t:'a',z,cote:k%2?-1:1,var:k%3}); }
   const objets=[...deco,...G.pieces.map(p=>({t:'p',p,z:p.z})),...G.portes.map(p=>({t:'g',p,z:p.z}))].sort((a,b)=>b.z-a.z);
   objets.forEach(o2=>{ const z=o2.z; if(z<.5||z>34) return; const brume=Math.max(0,Math.min(1,(z-12)/22));
    if(o2.t==='a'){ const v=o2.cote<0?-1.6-(o2.var%2)*.5:3.6+(o2.var%2)*.5, [x,y,s0]=P(v,z), s=s0*1.35; c.save(); c.globalAlpha=1-brume*.7;
     if(o2.var===2){ c.fillStyle='#78350f'; c.fillRect(x-4*s,y-60*s,8*s,60*s); c.fillStyle='#e2e8f0'; c.fillRect(x-30*s,y-74*s,60*s,22*s); c.fillStyle=COUL_VOIE[(Math.floor(z*7))%3]; c.fillRect(x-30*s,y-74*s,60*s,6*s); }
     else { c.fillStyle='#713f12'; c.fillRect(x-7*s,y-70*s,14*s,70*s); c.fillStyle=o2.var?'#15803d':'#166534'; [[0,-110,52],[-30,-82,38],[30,-82,38]].forEach(([a,b,r])=>{ c.beginPath(); c.arc(x+a*s,y+b*s,r*s,0,7); c.fill(); }); c.fillStyle='rgba(255,255,255,.12)'; c.beginPath(); c.arc(x-14*s,y-124*s,20*s,0,7); c.fill(); }
     c.restore(); return; }
    const p=o2.p;
    if(o2.t==='p'){ const [x,y,s]=P(p.voie,z), e=Math.abs(Math.cos(G.t*4+p.z)); c.fillStyle='rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(x,y,18*s,5*s,0,0,7); c.fill(); c.fillStyle='#f59e0b'; c.beginPath(); c.ellipse(x,y-44*s,24*s*e+2*s,24*s,0,0,7); c.fill(); c.fillStyle='#fde047'; c.beginPath(); c.ellipse(x,y-44*s,17*s*e+1*s,17*s,0,0,7); c.fill(); c.strokeStyle='#b45309'; c.lineWidth=Math.max(1,2.5*s); c.beginPath(); c.ellipse(x,y-44*s,24*s*e+2*s,24*s,0,0,7); c.stroke(); return; }
    // portique : 3 panneaux
    const [xl,yl,s]=P(-.55,z), [xr]=P(2.55,z), hp=210*s; c.save(); if(z<1.6) c.globalAlpha=Math.max(0,(z-.4)/1.2);
    c.fillStyle='#475569'; [xl,xr].forEach(x=>{ c.fillRect(x-7*s,yl-hp,14*s,hp); }); c.fillStyle='#1e293b'; c.fillRect(xl-7*s,yl-hp-12*s,xr-xl+14*s,14*s);
    for(let v=0;v<3;v++){ const [x,y]=P(v,z), w=270*s, h=128*s, top=y-hp+6*s, col=COUL_VOIE[v];
     let fond='#ffffff'; if(p.fait&&v===p.choix) fond=p.bon?'#dcfce7':'#fee2e2';
     c.fillStyle='rgba(0,0,0,.25)'; K.D.boite(c,x-w/2+4*s,top+6*s,w,h,14*s); c.fill(); c.fillStyle=fond; K.D.boite(c,x-w/2,top,w,h,14*s); c.fill(); c.strokeStyle=col; c.lineWidth=Math.max(1.5,6*s); c.stroke();
     c.fillStyle=col; c.beginPath(); c.roundRect(x-w/2,top,w,22*s,[14*s,14*s,0,0]); c.fill();
     if(s>.1) A.texteBloc(c,p.q.c[p.ord[v]],x,top+22*s+(h-22*s)/2,w-18*s,{s:Math.max(8,22*s),c:'#0f172a',w:900});
     c.fillStyle='rgba(255,255,255,.5)'; c.fillRect(x-2*s,top+h,4*s,hp-h-12*s); }
    c.globalAlpha=Math.max(0,brume*.6); c.fillStyle='#e0f2fe'; c.fillRect(xl-10,yl-hp-14*s,xr-xl+20,hp+14*s); c.restore(); });
   // lignes de vitesse
   c.save(); c.strokeStyle='rgba(255,255,255,.35)'; c.lineWidth=2; for(let i=0;i<10;i++){ const ph=((G.t*G.v*.5+i*.37)%1), side=i%2?-1:1, ang=.2+i*.08; const r1=300+ph*500, r2=r1+60+G.v*12; c.globalAlpha=ph*.6*(G.v/6); c.beginPath(); c.moveTo(cx+side*Math.cos(ang)*r1,H*.55+Math.sin(ang)*r1*.5); c.lineTo(cx+side*Math.cos(ang)*r2,H*.55+Math.sin(ang)*r2*.5); c.stroke(); } c.restore();
   // coureur vu de dos
   const px=cx+(G.vx-1)*279, py=H-24, ph=G.t*13, k=Math.sin(ph), lean=(G.voie-G.vx)*.35, bob=Math.abs(Math.cos(ph))*5;
   c.save(); c.translate(px,py); c.fillStyle='rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0,0,38,11,0,0,7); c.fill(); c.translate(0,-bob); c.rotate(lean); if(G.inv>0&&Math.floor(G.t*12)%2) c.globalAlpha=.45;
   const jambe=(dx,kk)=>{ const lev=Math.max(0,kk)*16; c.fillStyle='#fcd9b6'; c.fillRect(dx-6,-50,12,40-lev*.6); c.fillStyle='#f8fafc'; K.D.boite(c,dx-9,-14-lev*.6,18,11,4); c.fill(); c.fillStyle='#ef4444'; c.fillRect(dx-9,-8-lev*.6,18,3); };
   jambe(-11,k); jambe(11,-k);
   c.fillStyle='#1e3a8a'; K.D.boite(c,-21,-64,42,22,7); c.fill();
   const bras=(dx,kk)=>{ c.save(); c.translate(dx,-104); c.rotate(kk*.55*Math.sign(dx)*-1); c.fillStyle='#fcd9b6'; K.D.boite(c,-5,0,10,38,5); c.fill(); c.fillStyle='#ea580c'; K.D.boite(c,-7,-2,14,14,5); c.fill(); c.restore(); };
   bras(-24,k); bras(24,-k);
   g=c.createLinearGradient(-24,0,24,0); g.addColorStop(0,'#c2410c'); g.addColorStop(.5,'#f97316'); g.addColorStop(1,'#c2410c'); c.fillStyle=g; K.D.boite(c,-24,-112,48,52,13); c.fill();
   c.fillStyle='#fff'; K.D.boite(c,-14,-102,28,22,5); c.fill(); A.txt(c,'4',0,-91,{s:17,c:'#c2410c',w:900});
   c.fillStyle='#fcd9b6'; c.fillRect(-6,-120,12,10); c.fillStyle='#3f2a1d'; c.beginPath(); c.arc(0,-134,19,0,7); c.fill(); c.fillStyle='#fcd9b6'; c.beginPath(); c.ellipse(-19,-132,4,6,0,0,7); c.ellipse(19,-132,4,6,0,0,7); c.fill();
   c.fillStyle='#1d4ed8'; c.fillRect(-19,-142,38,7); c.restore();
   // flash de résultat
   if(G.res&&G.t-G.res.t<.5){ const a=(1-(G.t-G.res.t)/.5)*.35; c.fillStyle=G.res.bon?`rgba(34,197,94,${a})`:`rgba(239,68,68,${a})`; c.fillRect(0,0,W,H); }
   // question + rappel des 3 réponses aux couleurs des couloirs
   const q=G.portes.find(p=>!p.fait); if(q){ const bx=150, bw=W-300, by=54, bh=110; c.save(); c.shadowColor='rgba(0,0,0,.35)'; c.shadowBlur=16; c.fillStyle='rgba(255,255,255,.97)'; K.D.boite(c,bx,by,bw,bh,18); c.fill(); c.restore();
    A.texteBloc(c,q.q.q,W/2,by+24,bw-40,{s:19,w:900,c:'#1e1b4b'});
    const cw=(bw-40)/3; for(let v=0;v<3;v++){ const x=bx+14+v*(cw+6), y=by+46, on=v===G.voie; c.fillStyle=COUL_VOIE[v]; K.D.boite(c,x,y,cw,44,12); c.fill(); if(on){ c.strokeStyle='#0f172a'; c.lineWidth=3; c.stroke(); }
     A.texteBloc(c,q.q.c[q.ord[v]],x+cw/2,y+22,cw-14,{s:14,w:900,c:'#fff'}); }
    const pr=Math.max(0,Math.min(1,(22-q.z)/20.6)); c.fillStyle='rgba(15,23,42,.15)'; K.D.boite(c,bx+14,by+bh-12,bw-28,6,3); c.fill(); c.fillStyle='#4f46e5'; K.D.boite(c,bx+14,by+bh-12,(bw-28)*pr,6,3); c.fill(); } },
  onKey(G,k){ if(k==='gauche') G.voie=Math.max(0,G.voie-1); if(k==='droite') G.voie=Math.min(2,G.voie+1); },
  onSwipe(G,k){ this.onKey(G,k); }, onTap(G,x){ this.onKey(G,x<G.W/2?'gauche':'droite'); } });
 return A; })();
