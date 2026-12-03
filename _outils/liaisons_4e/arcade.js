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
 A.ninja=(id,o)=>A.jeu(id,{o,cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Souris ou doigt : glisse à travers les cartes pour les trancher (un clic marche aussi).',vies:3,
  init(G){ G.objs=[]; G.morceaux=[]; G.trail=[]; G.spawn=.6; G.cible=o.cibles[0]; G.tc=0; G.ok=0; G.flash=1.5; },
  update(G,dt){ G.tc+=dt; G.flash=Math.max(0,G.flash-dt); if(G.tc>(o.duree||16)){ G.tc=0; const autres=o.cibles.filter(x=>x!==G.cible); G.cible=autres[Math.floor(Math.random()*autres.length)]; G.flash=1.8; G.objs.forEach(b=>b.fuite=true); }
   const lv=Math.min(1,G.t/90); G.spawn-=dt; if(G.spawn<=0){ G.spawn=1.25-.55*lv; const n=Math.random()<.25+lv*.35?2:1; for(let i=0;i<n;i++){ const bons=o.items.filter(it=>it[1]===G.cible), mauvais=o.items.filter(it=>it[1]!==G.cible), L=(Math.random()<.45&&bons.length)?bons:mauvais, it=L[Math.floor(Math.random()*L.length)];
     const x=160+Math.random()*(G.W-320); G.objs.push({x,y:G.H+50,vx:(G.W/2-x)*(.25+Math.random()*.4),vy:-(640+Math.random()*130+lv*60),r:54,it,rot:(Math.random()-.5)*.6,vr:(Math.random()-.5)*1.4}); } }
   const g=720+lv*160; G.objs.forEach(b=>{ b.vy+=g*dt; b.x+=b.vx*dt; b.y+=b.vy*dt; b.rot+=b.vr*dt; });
   G.objs=G.objs.filter(b=>{ if(b.y>G.H+70&&b.vy>0){ if(b.it[1]===G.cible&&!b.fuite){ G.combo=0; G.flot(b.x,G.H-40,'raté','#fcd34d'); } return false; } return true; });
   G.morceaux.forEach(m=>{ m.vy+=g*dt; m.x+=m.vx*dt; m.y+=m.vy*dt; m.rot+=m.vr*dt; }); G.morceaux=G.morceaux.filter(m=>m.y<G.H+120);
   G.trail=G.trail.filter(p=>G.t-p.t<.16); },
  draw(G,c){ const g=c.createLinearGradient(0,0,0,G.H); g.addColorStop(0,'#1e1b4b'); g.addColorStop(1,'#0f172a'); c.fillStyle=g; c.fillRect(0,0,G.W,G.H);
   c.strokeStyle='rgba(255,255,255,.04)'; c.lineWidth=1; for(let x=0;x<G.W;x+=45){ c.beginPath(); c.moveTo(x,0); c.lineTo(x,G.H); c.stroke(); }
   const carte=(b,clip)=>{ c.save(); c.translate(b.x,b.y); c.rotate(b.rot); if(clip) clip(); c.fillStyle='rgba(0,0,0,.35)'; K.D.boite(c,-b.r-4+5,-b.r*.72+7,2*b.r+8,b.r*1.44,16); c.fill(); c.fillStyle='#fff'; K.D.boite(c,-b.r-4,-b.r*.72,2*b.r+8,b.r*1.44,16); c.fill(); c.strokeStyle=o.couleur||'#6366f1'; c.lineWidth=4; c.stroke(); if(o.dessin) o.dessin(c,b.it,0,-8); A.texteBloc(c,b.it[0],0,o.dessin?b.r*.42:0,2*b.r-6,{s:o.dessin?13:16,c:'#0f172a',w:900}); c.restore(); };
   G.objs.forEach(b=>carte(b));
   G.morceaux.forEach(m=>carte(m,()=>{ c.beginPath(); c.rect(m.cote<0?-90:0,-90,90,180); c.clip(); }));
   if(G.trail.length>1){ c.save(); c.lineCap='round'; for(let i=1;i<G.trail.length;i++){ const a=G.trail[i-1], b=G.trail[i]; c.strokeStyle=`rgba(255,255,255,${i/G.trail.length})`; c.lineWidth=2+i*1.4; c.beginPath(); c.moveTo(a.x,a.y); c.lineTo(b.x,b.y); c.stroke(); } c.restore(); }
   const s=1+G.flash*.25*Math.abs(Math.sin(G.t*10)); c.save(); c.translate(G.W/2,92); c.scale(s,s); c.fillStyle='rgba(99,102,241,.95)'; K.D.boite(c,-260,-28,520,56,18); c.fill(); A.texteBloc(c,o.formatCible(G.cible),0,0,500,{s:20,w:900}); c.restore(); },
  onDown(G,x,y){ G.trail=[{x,y,t:G.t}]; G.objs.slice().forEach(b=>{ if(Math.hypot(x-b.x,y-b.y)<b.r) couper(G,b); }); },
  onMove(G,x,y,app){ if(!app) return; const p=G.trail[G.trail.length-1]; G.trail.push({x,y,t:G.t}); if(!p) return; G.objs.slice().forEach(b=>{ const dx=x-p.x, dy=y-p.y, l2=dx*dx+dy*dy||1, u=Math.max(0,Math.min(1,((b.x-p.x)*dx+(b.y-p.y)*dy)/l2)); if(Math.hypot(p.x+u*dx-b.x,p.y+u*dy-b.y)<b.r) couper(G,b); }); } });
 function couper(G,b){ G.objs=G.objs.filter(x=>x!==b); [-1,1].forEach(cote=>G.morceaux.push({...b,cote,vx:b.vx+cote*140,vy:b.vy-120,vr:b.vr+cote*3}));   if(b.it[1]===G.cible){ G.combo++; G.ok++; G.gain(10+5*Math.min(10,G.combo),b.x,b.y-40); G.burst(b.x,b.y,'#86efac',20); }
  else { G.burst(b.x,b.y,'#f87171',20); G.perte(b.x,b.y-40,b.it[0]+' : '+(G.cfg.o.formatValeur?G.cfg.o.formatValeur(b.it[1]):b.it[1])); } }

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
 A.runner=(id,o)=>A.jeu(id,{cle:o.cle,titre:o.titre,sous:o.sous,regle:o.regle,commandes:'Flèches gauche / droite, glisse le doigt, ou clique à gauche / à droite de l’écran.',vies:3,invincible:.3,
  init(G){ G.voie=1; G.vx=1; G.portes=[]; G.pieces=[]; G.Q=melange(o.Q); G.qi=0; G.dist=0; G.v=3.2; G.tp=1.2; },
  update(G,dt){ G.v=3.2+Math.min(3,G.t*.035); G.vx+=(G.voie-G.vx)*Math.min(1,dt*12); G.dist+=G.v*dt;
   G.tp-=dt; if(G.tp<=0&&!G.portes.some(p=>p.z>9)){ G.tp=3.6-Math.min(1.2,G.t*.012); const q=G.Q[G.qi++%G.Q.length], ord=melange([0,1,2]); G.portes.push({z:22,q,ord,fait:false}); for(let k=1;k<5;k++) G.pieces.push({z:22+k*1.4+2,voie:Math.floor(Math.random()*3)}); }
   [...G.portes,...G.pieces].forEach(p=>p.z-=G.v*dt);
   G.portes.forEach(p=>{ if(!p.fait&&p.z<1.4){ p.fait=true; const choix=p.ord[G.voie], bon=choix===p.q.r; if(bon){ G.combo++; G.gain(20+5*Math.min(10,G.combo),G.W/2,G.H-160); G.burst(G.W/2,G.H-120,'#86efac',24); } else { G.perte(G.W/2,G.H-160,'c’était : '+p.q.c[p.q.r]); G.burst(G.W/2,G.H-120,'#f87171',24); } } });
   G.pieces=G.pieces.filter(p=>{ if(p.z<1.3&&p.z>.8&&p.voie===G.voie){ G.gain(2,G.W/2+(p.voie-1)*180,G.H-140,'#fde047'); return false; } return p.z>.5; }); G.portes=G.portes.filter(p=>p.z>.4); },
  draw(G,c){ const W=G.W, H=G.H, hy=150, cx=W/2; const g=c.createLinearGradient(0,0,0,hy); g.addColorStop(0,'#7dd3fc'); g.addColorStop(1,'#e0f2fe'); c.fillStyle=g; c.fillRect(0,0,W,hy); c.fillStyle='#4d7c0f'; c.fillRect(0,hy,W,H-hy);
   const P=(voie,z)=>{ const s=1/z; return [cx+(voie-1)*260*s*1.2,hy+(H-hy)*s*1.05,s]; };
   c.fillStyle='#334155'; c.beginPath(); c.moveTo(cx-20,hy); c.lineTo(cx+20,hy); c.lineTo(cx+520,H); c.lineTo(cx-520,H); c.closePath(); c.fill();
   for(let k=0;k<30;k++){ const z=1+((k*1.2-G.dist)%36+36)%36; if(z>22) continue; [-.5,.5].forEach(v=>{ const [x1,y1,s]=P(1+v*1.0,z), [x2,y2]=P(1+v*1.0,z+.5); c.strokeStyle='rgba(255,255,255,.75)'; c.lineWidth=Math.max(1,6*s); c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); }); }
   const objets=[...G.pieces.map(p=>({t:'p',p})),...G.portes.map(p=>({t:'g',p}))].sort((a,b)=>b.p.z-a.p.z);
   objets.forEach(({t,p})=>{ if(p.z<.5||p.z>22) return; if(t==='p'){ const [x,y,s]=P(p.voie,p.z); c.fillStyle='#fbbf24'; c.beginPath(); c.ellipse(x,y-40*s,22*s*Math.abs(Math.cos(G.t*4)),22*s,0,0,7); c.fill(); c.strokeStyle='#b45309'; c.lineWidth=2*s; c.stroke(); }
    else { for(let v=0;v<3;v++){ const [x,y,s]=P(v,p.z), w=230*s, h=120*s; c.fillStyle='rgba(255,255,255,.96)'; K.D.boite(c,x-w/2,y-h-30*s,w,h,14*s); c.fill(); c.strokeStyle='#6366f1'; c.lineWidth=Math.max(1,4*s); c.stroke(); if(s>.12) A.texteBloc(c,p.q.c[p.ord[v]],x,y-h/2-30*s,w-14*s,{s:Math.max(8,19*s),c:'#0f172a',w:900}); c.fillStyle='#6366f1'; c.fillRect(x-w/2,y-30*s,6*s,30*s); c.fillRect(x+w/2-6*s,y-30*s,6*s,30*s); } } });
   // coureur
   const px=cx+(G.vx-1)*225, py=H-40, k=Math.sin(G.t*14); c.save(); c.translate(px,py); if(G.inv>0&&Math.floor(G.t*12)%2) c.globalAlpha=.4; c.fillStyle='rgba(0,0,0,.3)'; c.beginPath(); c.ellipse(0,0,34,10,0,0,7); c.fill(); c.fillStyle='#1e293b'; c.fillRect(-14+k*6,-36,10,34); c.fillRect(4-k*6,-36,10,34); c.fillStyle='#ea580c'; K.D.boite(c,-22,-86,44,54,12); c.fill(); c.fillStyle='#fde68a'; c.beginPath(); c.arc(0,-104,20,0,7); c.fill(); c.fillStyle='#1d4ed8'; c.fillRect(-22,-122,44,12); c.restore();
   const q=G.portes.find(p=>!p.fait); if(q){ c.fillStyle='rgba(15,23,42,.92)'; K.D.boite(c,150,62,W-300,64,16); c.fill(); A.texteBloc(c,q.q.q,W/2,94,W-330,{s:18,w:900,c:'#fde047'}); } },
  onKey(G,k){ if(k==='gauche') G.voie=Math.max(0,G.voie-1); if(k==='droite') G.voie=Math.min(2,G.voie+1); },
  onSwipe(G,k){ this.onKey(G,k); }, onTap(G,x){ this.onKey(G,x<G.W/2?'gauche':'droite'); } });
 return A; })();
