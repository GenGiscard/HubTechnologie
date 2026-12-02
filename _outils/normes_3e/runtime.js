/* Technologie 3e — moteur commun : stockage, canvas net, dessin, animations, TP, évaluations, jeux */
(function(){
'use strict';
const K = window.K = {};

/* ---------- stockage (localStorage protégé) ---------- */
K.get=(k,d)=>{ try{ const v=localStorage.getItem('norm3:'+k); return v===null?d:JSON.parse(v); }catch(e){ return d; } };
K.set=(k,v)=>{ try{ localStorage.setItem('norm3:'+k,JSON.stringify(v)); }catch(e){} };

/* ---------- canvas net (HiDPI) : on dessine toujours dans un repère logique W×H ---------- */
K.canvas=(cv,W,H)=>{ const r=Math.min(3,Math.max(2,(window.devicePixelRatio||1)*1.5)); cv.width=Math.round(W*r); cv.height=Math.round(H*r);
 const c=cv.getContext('2d'); c.setTransform(r,0,0,r,0,0); c.W=W; c.H=H; c.R=r; return c; };

/* ---------- outils ---------- */
const cl=K.cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
const ease=K.ease=v=>{ v=cl(v); return v<.5?2*v*v:1-Math.pow(-2*v+2,2)/2; };
const lisse=K.lisse=v=>{ v=cl(v); return v*v*(3-2*v); };
const seg=K.seg=(p,a,b)=>cl((p-a)/(b-a));
const rgba=K.rgba=(h,a)=>{ const n=parseInt(h.slice(1),16); return `rgba(${n>>16},${n>>8&255},${n&255},${a})`; };
const PI=Math.PI;

/* ---------- bibliothèque de dessin ---------- */
const P="Inter,'Segoe UI',system-ui,sans-serif", M="'Cambria Math','Times New Roman',serif";
const D=K.D={
 P,M,
 fond(c,a='#f8fafc',b='#eef2f8'){ const g=c.createLinearGradient(0,0,0,c.H); g.addColorStop(0,a); g.addColorStop(1,b); c.fillStyle=g; c.fillRect(0,0,c.W,c.H); },
 grille(c,pas=30,col='rgba(148,163,184,.14)'){ c.strokeStyle=col; c.lineWidth=1; c.beginPath(); for(let x=0;x<=c.W;x+=pas){ c.moveTo(x+.5,0); c.lineTo(x+.5,c.H); } for(let y=0;y<=c.H;y+=pas){ c.moveTo(0,y+.5); c.lineTo(c.W,y+.5); } c.stroke(); },
 t(c,s,x,y,o={}){ s=String(s).replace(/_\{([^}]*)\}/g,'$1').replace(/_/g,''); const sz=o.s||16; c.font=`${o.it?'italic ':''}${o.w||700} ${sz}px ${o.m?M:P}`; c.fillStyle=o.c||'#0f172a'; c.textAlign=o.a||'center'; c.textBaseline=o.b||'middle'; c.globalAlpha=o.al??1; c.fillText(s,x,y); c.globalAlpha=1; return c.measureText(s).width; },
 // texte mathématique simple : "F_m1" → F indice m1, "J^2" exposant
 tm(c,s,x,y,o={}){ const sz=o.s||18, col=o.c||'#0f172a'; const parts=[]; let i=0; while(i<s.length){ const ch=s[i]; if((ch==='_'||ch==='^')&&i+1<s.length){ let j=i+1, txt=''; if(s[j]==='{'){ j++; while(j<s.length&&s[j]!=='}'){ txt+=s[j]; j++; } j++; } else if(ch==='_'){ while(j<s.length&&/[a-z0-9éèàç’'²]/.test(s[j])){ txt+=s[j]; j++; } if(!txt){ txt=s[j]; j++; } } else { txt=s[j]; j++; } parts.push({t:txt,k:ch}); i=j; } else { let txt=''; while(i<s.length&&s[i]!=='_'&&s[i]!=='^'){ txt+=s[i]; i++; } parts.push({t:txt,k:''}); } }
  const mes=p=>{ c.font=`${p.k?'':'italic '}${o.w||600} ${p.k?sz*.66:sz}px ${M}`; return c.measureText(p.t).width; };
  const tot=parts.reduce((a,p)=>a+mes(p),0); let xx=o.a==='left'?x:o.a==='right'?x-tot:x-tot/2;
  c.textBaseline='middle'; c.textAlign='left'; c.fillStyle=col; c.globalAlpha=o.al??1;
  parts.forEach(p=>{ const w=mes(p); c.fillText(p.t,xx,y+(p.k==='_'?sz*.3:p.k==='^'?-sz*.35:0)); xx+=w; }); c.globalAlpha=1; return tot; },
 boite(c,x,y,w,h,r=10){ c.beginPath(); c.roundRect(x,y,w,h,r); },
 carte(c,x,y,w,h,col='#2563eb',o={}){ c.save(); c.globalAlpha=o.al??1; c.shadowColor=o.actif?rgba(col,.45):'rgba(15,23,42,.14)'; c.shadowBlur=o.actif?22:14; c.shadowOffsetY=5; c.fillStyle=o.f||'#fff'; D.boite(c,x,y,w,h,o.r??14); c.fill(); c.shadowColor='transparent'; c.strokeStyle=col; c.lineWidth=o.actif?3:2; D.boite(c,x,y,w,h,o.r??14); c.stroke(); c.restore(); },
 pastille(c,s,x,y,col='#2563eb',o={}){ s=String(s).replace(/_\{([^}]*)\}/g,'$1').replace(/_/g,''); const sz=o.s||14; c.font=`800 ${sz}px ${P}`; const w=c.measureText(s).width+sz*1.4, h=sz*1.95; c.save(); c.globalAlpha=o.al??1; c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=8; c.shadowOffsetY=2; c.fillStyle=o.f||'#fff'; D.boite(c,x-w/2,y-h/2,w,h,h/2); c.fill(); c.shadowColor='transparent'; c.strokeStyle=col; c.lineWidth=2; c.stroke(); c.fillStyle=o.tc||col; c.textAlign='center'; c.textBaseline='middle'; c.fillText(s,x,y+1); c.restore(); return w; },
 // flèche fine : le trait s'arrête à la base de la pointe, la pointe va jusqu'au point visé
 fl(c,x1,y1,x2,y2,col='#0f172a',ep=2.5,L=13){ const a=Math.atan2(y2-y1,x2-x1), bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a), l=L*.48; c.strokeStyle=col; c.lineWidth=ep; c.lineCap='butt';
  c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx,by); c.stroke(); c.fillStyle=col; c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); c.fill(); },
 // flèche d'effort épaisse avec liseré blanc
 force(c,x1,y1,x2,y2,col,ep=6,lab,o={}){ const len=Math.hypot(x2-x1,y2-y1); if(len<3) return; const a=Math.atan2(y2-y1,x2-x1), L=Math.min(len*.6,ep*2.6+8), l=ep*1.7+4, bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a);
  const tete=()=>{ c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); };
  c.lineCap='butt'; c.lineJoin='round'; c.strokeStyle='#fff'; c.lineWidth=ep+5; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx,by); c.stroke(); tete(); c.lineWidth=5; c.stroke();
  c.strokeStyle=col; c.lineWidth=ep; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx+Math.cos(a),by+Math.sin(a)); c.stroke(); c.fillStyle=col; tete(); c.fill();
  if(lab){ const ox=o.ox??(-Math.sin(a)*22), oy=o.oy??(Math.cos(a)*22); D.tm(c,lab,(x1+x2)/2+ox,(y1+y2)/2+oy,{s:o.s||19,c:col,w:700}); } },
 // moment : arc fléché autour d'un point
 moment(c,x,y,r,a0,a1,col,ep=4,lab){ const sens=a1>a0?1:-1; const aL=a1-sens*0.32; c.strokeStyle=col; c.lineWidth=ep; c.lineCap='butt'; c.beginPath(); c.arc(x,y,r,a0,aL,sens<0); c.stroke();
  const tx=x+r*Math.cos(a1), ty=y+r*Math.sin(a1), bx=x+r*Math.cos(aL), by=y+r*Math.sin(aL); D.fl(c,bx,by,tx,ty,col,ep,ep*3+6); if(lab) D.tm(c,lab,x+(r+22)*Math.cos((a0+a1)/2),y+(r+22)*Math.sin((a0+a1)/2),{s:18,c:col}); },
 repere(c,x,y,o={}){ const L=o.L||46, col=o.c||'#334155'; const ax=o.ax||[['x',1,0],['y',0,-1]]; ax.forEach(([n,dx,dy])=>{ D.fl(c,x,y,x+dx*L,y+dy*L,col,2.2,10); D.tm(c,n,x+dx*(L+13),y+dy*(L+13),{s:16,c:col}); }); if(o.z){ c.fillStyle=col; c.beginPath(); c.arc(x,y,4,0,7); c.fill(); c.strokeStyle=col; c.lineWidth=1.8; c.beginPath(); c.arc(x,y,9,0,7); c.stroke(); D.tm(c,o.z,x-16,y+14,{s:16,c:col}); } },
 bati(c,x,y,w,col='#475569'){ c.strokeStyle=col; c.lineWidth=2.4; c.beginPath(); c.moveTo(x,y); c.lineTo(x+w,y); c.stroke(); c.lineWidth=1.6; for(let k=6;k<=w;k+=9){ c.beginPath(); c.moveTo(x+k,y); c.lineTo(x+k-8,y+9); c.stroke(); } },
 halo(c,x,y,r,col){ const g=c.createRadialGradient(x,y,0,x,y,r); g.addColorStop(0,col); g.addColorStop(1,'rgba(255,255,255,0)'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); },
 // frontière d'isolement : contour tireté animé
 frontiere(c,pts,col='#dc2626',T=0,al=1){ c.save(); c.globalAlpha=al; c.setLineDash([10,7]); c.lineDashOffset=-T*30; c.strokeStyle=col; c.lineWidth=2.6; c.fillStyle=rgba(col,.05); c.beginPath(); pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y)); c.closePath(); c.fill(); c.stroke(); c.restore(); },
 // roue dentée
 engrenage(c,x,y,r,n,ang,col='#2563eb'){ const h=Math.max(5,r*.15); c.save(); c.translate(x,y); c.rotate(ang); c.beginPath();
  for(let k=0;k<n;k++){ const a0=k*2*PI/n, d=PI/n; [[a0-d*.5,r],[a0-d*.28,r+h],[a0+d*.28,r+h],[a0+d*.5,r],[a0+d*1.5,r]].forEach(([a,rr],i)=>{ const px=rr*Math.cos(a), py=rr*Math.sin(a); (k||i)?c.lineTo(px,py):c.moveTo(px,py); }); } c.closePath();
  const g=c.createRadialGradient(-r*.3,-r*.3,r*.1,0,0,r+h); g.addColorStop(0,rgba(col,.7)); g.addColorStop(1,col); c.fillStyle=g; c.fill(); c.strokeStyle='rgba(15,23,42,.3)'; c.lineWidth=1.2; c.stroke();
  c.fillStyle='rgba(255,255,255,.3)'; c.beginPath(); c.arc(0,0,r*.6,0,7); c.fill(); c.fillStyle='#1e293b'; c.beginPath(); c.arc(0,0,r*.15,0,7); c.fill(); c.fillStyle='#ef4444'; c.beginPath(); c.arc(r*.72,0,Math.max(3,r*.09),0,7); c.fill(); c.restore(); },
 // poulie + rayons
 poulie(c,x,y,r,ang,col='#64748b'){ c.save(); c.translate(x,y); c.rotate(ang); const g=c.createRadialGradient(-r*.3,-r*.3,1,0,0,r); g.addColorStop(0,'#f1f5f9'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; c.beginPath(); c.arc(0,0,r,0,7); c.fill(); c.strokeStyle=col; c.lineWidth=2.4; c.stroke();
  c.lineWidth=2; for(let k=0;k<3;k++){ c.rotate(2*PI/3); c.beginPath(); c.moveTo(0,0); c.lineTo(r*.85,0); c.stroke(); } c.fillStyle='#1e293b'; c.beginPath(); c.arc(0,0,r*.16,0,7); c.fill(); c.fillStyle='#ef4444'; c.beginPath(); c.arc(r*.7,0,3.5,0,7); c.fill(); c.restore(); },
 // courroie ouverte entre deux poulies (horizontales)
 courroie(c,x1,y1,r1,x2,y2,r2,off=0,col='#1e293b'){ c.save(); c.strokeStyle=col; c.lineWidth=5; c.setLineDash([12,5]); c.lineDashOffset=-off; c.beginPath(); c.moveTo(x1,y1-r1); c.lineTo(x2,y2-r2); c.arc(x2,y2,r2,-PI/2,PI/2); c.lineTo(x1,y1+r1); c.arc(x1,y1,r1,PI/2,PI*1.5); c.stroke(); c.restore(); },
 ressort(c,x1,y1,x2,y2,n=8,lar=10,col='#334155'){ const L=Math.hypot(x2-x1,y2-y1), a=Math.atan2(y2-y1,x2-x1); c.save(); c.translate(x1,y1); c.rotate(a); c.strokeStyle=col; c.lineWidth=2.2; c.beginPath(); c.moveTo(0,0); c.lineTo(L*.12,0); for(let k=0;k<=n;k++){ c.lineTo(L*.12+k*(L*.76/n),(k%2?lar:-lar)*(k===0||k===n?0:1)); } c.lineTo(L,0); c.stroke(); c.restore(); },
 cote(c,x1,y1,x2,y2,lab,col='#475569',dec=0){ const a=Math.atan2(y2-y1,x2-x1), nx=-Math.sin(a)*dec, ny=Math.cos(a)*dec; D.fl(c,(x1+x2)/2+nx,(y1+y2)/2+ny,x1+nx,y1+ny,col,1.6,9); D.fl(c,(x1+x2)/2+nx,(y1+y2)/2+ny,x2+nx,y2+ny,col,1.6,9); if(lab){ c.save(); c.translate((x1+x2)/2+nx-Math.sin(a)*14,(y1+y2)/2+ny+Math.cos(a)*14-(Math.abs(a)<.1?28:0)); D.tm(c,lab,0,0,{s:16,c:col}); c.restore(); } },
 jauge(c,x,y,w,h,v,col,fond='#e2e8f0'){ c.fillStyle=fond; D.boite(c,x,y,w,h,h/2); c.fill(); if(v>0){ const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,rgba(col,.7)); g.addColorStop(1,col); c.fillStyle=g; D.boite(c,x,y,Math.max(h,w*cl(v)),h,h/2); c.fill(); } },
 // bloc « torseur » {R ; M}_P
 torseur(c,x,y,haut,bas,pt,col='#0f172a',al=1){ c.save(); c.globalAlpha=al; const w=Math.max(D.mes(c,haut),D.mes(c,bas))+30; c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(x+7,y-24); c.quadraticCurveTo(x,y-24,x,y-10); c.lineTo(x,y-4); c.lineTo(x-5,y); c.lineTo(x,y+4); c.lineTo(x,y+10); c.quadraticCurveTo(x,y+24,x+7,y+24); c.stroke();
  c.beginPath(); c.moveTo(x+w-7,y-24); c.quadraticCurveTo(x+w,y-24,x+w,y-10); c.lineTo(x+w,y-4); c.lineTo(x+w+5,y); c.lineTo(x+w,y+4); c.lineTo(x+w,y+10); c.quadraticCurveTo(x+w,y+24,x+w-7,y+24); c.stroke();
  D.tm(c,haut,x+w/2,y-11,{s:16,c:col}); D.tm(c,bas,x+w/2,y+12,{s:16,c:col}); if(pt) D.tm(c,pt,x+w+16,y+18,{s:14,c:col}); c.restore(); return w+28; },
 mes(c,s){ c.font=`600 16px ${M}`; return c.measureText(s.replace(/[_^{}]/g,'')).width; },
 // petit chariot sur rail
 chariot(c,x,y,w,h,col='#2563eb',lab){ c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=10; c.shadowOffsetY=4; const g=c.createLinearGradient(0,y,0,y+h); g.addColorStop(0,rgba(col,.85)); g.addColorStop(1,col); c.fillStyle=g; D.boite(c,x,y,w,h,8); c.fill(); c.restore();
  c.fillStyle='#1e293b'; [x+w*.22,x+w*.78].forEach(px=>{ c.beginPath(); c.arc(px,y+h+5,6,0,7); c.fill(); }); if(lab) D.t(c,lab,x+w/2,y+h/2,{s:14,c:'#fff',w:800}); },
 // valeur affichée dans un cartouche sombre
 lcd(c,s,x,y,col='#4ade80',sz=16){ c.font=`800 ${sz}px ${P}`; const w=c.measureText(s).width+20; c.fillStyle='#0f172a'; D.boite(c,x-w/2,y-sz*.9,w,sz*1.8,8); c.fill(); c.fillStyle=col; c.textAlign='center'; c.textBaseline='middle'; c.fillText(s,x,y+1); },
};

/* ---------- animation en phases ----------
   K.anim(id, {W,H, phases:[{t:'légende', d:secondes}], draw(c, ph, p, T)})
   ph : numéro de phase, p : avancement 0→1 dans la phase, T : temps absolu (s) */
const ICP={prev:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
 next:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>',
 play:'<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg>',
 pause:'<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4.5" width="4" height="15" rx="1"/><rect x="14" y="4.5" width="4" height="15" rx="1"/></svg>',
 replay:'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.3-5.7M4 4v4h4"/></svg>'};
K.ICP=ICP;
K.cap=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/_\{([^}]+)\}/g,'<sub>$1</sub>').replace(/_([A-Za-z0-9éè]+)/g,'<sub>$1</sub>').replace(/\^\{([^}]+)\}/g,'<sup>$1</sup>').replace(/\^([0-9])/g,'<sup>$1</sup>');
K.anim=(hote,cfg)=>{
 const el=typeof hote==='string'?document.getElementById(hote):hote; if(!el) return;
 const W=cfg.W||960, H=cfg.H||540; el.classList.add('anim');
 el.innerHTML=`<canvas></canvas><div class="barre-a"><button class="b-prev" aria-label="Étape précédente">${ICP.prev}</button><button class="b-play prim" aria-label="Lecture">${ICP.pause}</button><button class="b-next" aria-label="Étape suivante">${ICP.next}</button><div class="cap"><small></small><span></span></div><div class="pts"></div></div>`;
 const cv=el.querySelector('canvas'), c=K.canvas(cv,W,H), cap=el.querySelector('.cap span'), sm=el.querySelector('.cap small'), pts=el.querySelector('.pts'), bp=el.querySelector('.b-play');
 const ph=cfg.phases; let i=0, t0=0, T=0, lecture=true, vis=false, last=null, raf=0, vu=new Set([0]);
 ph.forEach((p,k)=>{ const d=document.createElement('i'); d.title=p.t; d.onclick=()=>aller(k); pts.appendChild(d); });
 function maj(){ cap.innerHTML=K.cap(ph[i].t); sm.textContent=`Étape ${i+1} / ${ph.length}`; [...pts.children].forEach((d,k)=>{ d.className=k===i?'on':(vu.has(k)?'vu':''); }); bp.innerHTML=lecture?ICP.pause:(i===ph.length-1&&t0>=(ph[i].d||4)?ICP.replay:ICP.play); }
 function aller(k){ i=(k+ph.length)%ph.length; t0=0; vu.add(i); maj(); dessine(); }
 function dessine(){ const d=ph[i].d||4; c.save(); c.clearRect(0,0,W,H); cfg.draw(c,i,cl(t0/d),T); c.restore(); }
 function boucle(ts){ raf=requestAnimationFrame(boucle); if(!vis){ last=null; return; } const dt=last===null?0:Math.min(.05,(ts-last)/1000); last=ts; T+=dt;
  if(lecture){ t0+=dt; const d=ph[i].d||4; if(t0>=d+(ph[i].pause??1.1)){ if(i<ph.length-1){ i++; t0=0; vu.add(i); maj(); } else { t0=d; lecture=false; maj(); } } }
  dessine(); }
 el.querySelector('.b-prev').onclick=()=>{ lecture=false; aller(i-1); };
 el.querySelector('.b-next').onclick=()=>{ lecture=false; aller(i+1); };
 bp.onclick=()=>{ if(!lecture&&i===ph.length-1&&t0>=(ph[i].d||4)){ aller(0); lecture=true; } else lecture=!lecture; maj(); };
 cv.onclick=()=>bp.onclick();
 if('IntersectionObserver' in window){ new IntersectionObserver(e=>{ vis=e[0].isIntersecting; },{threshold:.15}).observe(el); } else vis=true;
 maj(); dessine(); raf=requestAnimationFrame(boucle);
 return {aller,el};
};

/* ---------- figure de schéma (une étape d'animation, figée en fin de phase) ---------- */
K.fig=(hote,cfg,ph,o={})=>{ const el=typeof hote==='string'?document.getElementById(hote):hote; if(!el) return;
 const W=cfg.W||960, H=cfg.H||540; el.classList.add('fig'); el.innerHTML=`<canvas></canvas>${o.leg?`<div class="leg">${o.leg}</div>`:''}`;
 const cv=el.querySelector('canvas'), c=K.canvas(cv,W,H); let T=0, last=null, vis=false; const p=o.p??1;
 const dessine=()=>{ c.save(); c.clearRect(0,0,W,H); cfg.draw(c,ph,p,T); c.restore(); };
 function boucle(ts){ requestAnimationFrame(boucle); if(!vis){ last=null; return; } const dt=last===null?0:Math.min(.05,(ts-last)/1000); last=ts; T+=dt; dessine(); }
 if('IntersectionObserver' in window){ new IntersectionObserver(e=>{ vis=e[0].isIntersecting; },{threshold:.05}).observe(el); } else vis=true;
 dessine(); requestAnimationFrame(boucle); };

/* ---------- sommaire / progression de lecture du cours ---------- */
K.sommaire=(cle)=>{ const liens=[...document.querySelectorAll('.sommaire a[href^="#"]')]; const vus=new Set(K.get(cle,[])); const barre=document.querySelector('.sommaire .barre i');
 const maj=()=>{ liens.forEach(a=>a.classList.toggle('vu',vus.has(a.getAttribute('href')))); if(barre) barre.style.width=(100*vus.size/Math.max(1,liens.length))+'%'; K.set(cle,[...vus]); };
 if('IntersectionObserver' in window){ const io=new IntersectionObserver(es=>es.forEach(e=>{ if(e.isIntersecting){ vus.add('#'+e.target.id); maj(); } }),{rootMargin:'0px 0px -55% 0px'}); liens.forEach(a=>{ const s=document.querySelector(a.getAttribute('href')); if(s) io.observe(s); }); }
 maj(); };

/* ---------- TP : vérification des réponses ---------- */
const num=s=>{ if(s==null) return NaN; s=String(s).trim().replace(/\s/g,'').replace(',','.').replace(/·10\^?|x10\^?|×10\^?/i,'e'); return parseFloat(s); };
K.num=num;
K.ok=(v,rep,tol)=>{ const x=num(v); if(!isFinite(x)) return false; const r=+rep; if(r===0) return Math.abs(x)<=(tol||1e-9); return Math.abs(x-r)<=Math.abs(r)*(tol??.03); };
K.tp=(cle)=>{
 const etat=K.get(cle,{}); const missions=[...document.querySelectorAll('.mission')];
 const prog=()=>{ const n=missions.filter(m=>etat[m.id]).length; const b=document.querySelector('.prog .barre i'); if(b) b.style.width=(100*n/missions.length)+'%'; const t=document.querySelector('.prog b'); if(t) t.textContent=`${n} / ${missions.length} questions réussies`; K.set(cle,etat); };
 missions.forEach(m=>{
  if(etat[m.id]) m.classList.add('ok');
  const bt=m.querySelector('.verif'), ret=m.querySelector('.retour');
  // QCM (ordre des choix mélangé à chaque ouverture)
  m.querySelectorAll('.qcm').forEach(q=>{ if(!q.dataset.fixe){ [...q.children].sort(()=>Math.random()-.5).forEach(b=>q.appendChild(b)); } const multi=q.dataset.multi==='1'; q.querySelectorAll('button').forEach(b=>b.onclick=()=>{ if(!multi) q.querySelectorAll('button').forEach(x=>x.classList.remove('choisi')); b.classList.toggle('choisi'); q.querySelectorAll('button').forEach(x=>x.classList.remove('bon','faux')); }); });
  if(!bt) return;
  bt.onclick=()=>{ let tout=true;
   m.querySelectorAll('.champ[data-rep]').forEach(ch=>{ const inp=ch.querySelector('input'); const ok=K.ok(inp.value,ch.dataset.rep,ch.dataset.tol?+ch.dataset.tol:.03); ch.classList.toggle('bon',ok); ch.classList.toggle('faux',!ok); if(!ok) tout=false; });
   m.querySelectorAll('.qcm').forEach(q=>{ q.querySelectorAll('button').forEach(b=>{ const bon=b.dataset.ok==='1', ch=b.classList.contains('choisi'); b.classList.toggle('bon',bon&&ch); b.classList.toggle('faux',!bon&&ch); if(bon!==ch) tout=false; }); });
   if(tout){ etat[m.id]=1; m.classList.add('ok'); ret.className='retour ok'; ret.textContent=m.dataset.bravo||'Juste ! Relis la correction, puis passe à la mission suivante.'; }
   else { ret.className='retour ko'; ret.textContent=m.dataset.aide||'Pas encore : observe bien la figure, ouvre le mini-cours, puis réessaie.'; m.querySelector('.mc').classList.remove('shake'); void m.offsetWidth; m.querySelector('.mc').classList.add('shake'); }
   prog(); };
 });
 const raz=document.getElementById('razTP'); if(raz) raz.onclick=()=>{ Object.keys(etat).forEach(k=>delete etat[k]); missions.forEach(m=>m.classList.remove('ok')); prog(); };
 prog();
};

/* ---------- évaluation : QCM et réponses chiffrées, note sur 20 ---------- */
K.eval=(hote,Q,cle,opt={})=>{
 const el=document.getElementById(hote); let i=0, rep=[], t0=0, chrono=null; const duree=opt.duree||0;
 const fmt=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;
 const meilleur=K.get(cle,null);
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">${Q.length} questions · ${duree?Math.round(duree/60)+' min':'sans limite'}</span><h2>${opt.titre||'Évaluation'}</h2><p>${opt.texte||''}</p>${meilleur!==null?`<p><b>Ton meilleur score : ${meilleur} / 20</b></p>`:''}<button class="btn p" id="go">Commencer</button></div>`; el.querySelector('#go').onclick=()=>{ i=0; rep=[]; t0=Date.now(); if(duree){ chrono=setInterval(tic,500); } q(); }; }
 function tic(){ const r=duree-(Date.now()-t0)/1000; const h=el.querySelector('.chrono'); if(h) h.textContent=fmt(Math.max(0,r)); if(r<=0){ clearInterval(chrono); fin(); } }
 function q(){ const x=Q[i]; let corps='';
  if(x.type==='num') corps=`<div class="rep"><div class="champ"><label>Ta réponse</label><div class="in"><input inputmode="decimal" autocomplete="off" id="ri"><span class="u">${x.u||''}</span></div></div></div>`;
  else { const ord=x.c.map((s,k)=>k).sort(()=>Math.random()-.5); corps=`<div class="qcm">${ord.map(k=>`<button data-k="${k}">${x.c[k]}</button>`).join('')}</div>`; }
  el.innerHTML=`<div class="hud"><div class="k"><small>Question</small>${i+1} / ${Q.length}</div>${duree?`<div class="k"><small>Temps</small><span class="chrono">${fmt(duree-(Date.now()-t0)/1000)}</span></div>`:''}<div class="k" style="margin-left:auto"><small>Partie</small>${x.tag||''}</div></div>
  <div class="qcard"><div class="qtitre">${x.q}</div>${x.fig?`<div class="fig">${x.fig}</div>`:''}${corps}<div class="suite"><span></span><button class="btn p" id="val">${i<Q.length-1?'Valider et continuer':'Valider et terminer'}</button></div></div>`;
  let choix=null; el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>{ el.querySelectorAll('.qcm button').forEach(z=>z.classList.remove('choisi')); b.classList.add('choisi'); choix=+b.dataset.k; });
  const ri=el.querySelector('#ri'); if(ri){ ri.focus(); ri.onkeydown=e=>{ if(e.key==='Enter') el.querySelector('#val').click(); }; }
  el.querySelector('#val').onclick=()=>{ const v=x.type==='num'?(ri.value):choix; if(v===null||v===''){ el.querySelector('.qcard').classList.remove('shake'); void el.offsetWidth; el.querySelector('.qcard').classList.add('shake'); return; }
   rep[i]=v; i++; if(i<Q.length) q(); else fin(); }; }
 function juste(x,v){ return x.type==='num'?K.ok(v,x.r,x.tol??.03):(+v===x.r); }
 function fin(){ if(chrono) clearInterval(chrono); let pts=0, tot=0; Q.forEach((x,k)=>{ const w=x.pts||1; tot+=w; if(rep[k]!==undefined&&juste(x,rep[k])) pts+=w; });
  const note=Math.round(20*pts/tot*10)/10; const best=Math.max(note,K.get(cle,0)||0); K.set(cle,best);
  const mention=note>=18?'Excellent travail':note>=14?'Très bien, encore quelques détails':note>=10?'Bases en place, à consolider':'Reprends le cours et le TP';
  el.innerHTML=`<div class="ecran"><span class="pill">Résultat</span><div class="big" style="margin:12px 0">${note} / 20</div><h2 style="font-size:22px">${mention}</h2><p>Meilleur score enregistré : ${best} / 20</p><div class="suite" style="justify-content:center"><button class="btn p" id="re">Recommencer</button><a class="btn s" href="${opt.tp||'#'}">Revoir le TP</a></div>
  <div class="revue">${Q.map((x,k)=>{ const ok=rep[k]!==undefined&&juste(x,rep[k]); const bonne=x.type==='num'?`${x.rs||x.r} ${x.u||''}`:x.c[x.r]; return `<div class="it ${ok?'ok':'ko'}"><b>${k+1}. ${x.q}</b><br>${ok?'Juste':'Ta réponse : '+(rep[k]===undefined?'—':(x.type==='num'?rep[k]+' '+(x.u||''):x.c[rep[k]]))+' · Attendu : <b>'+bonne+'</b>'}${x.ex?`<div style="margin-top:6px;color:#475569">${x.ex}</div>`:''}</div>`; }).join('')}</div></div>`;
  el.querySelector('#re').onclick=accueil; }
 accueil();
};

/* ---------- jeux génériques ---------- */
K.jeu={};
// « duel » : questions rapides à 2-4 choix, chrono par question, combo et vies
K.jeu.duel=(hote,cfg)=>{
 const el=document.getElementById(hote); const cle=cfg.cle;
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">${cfg.sous||'Jeu'}</span><h2>${cfg.titre}</h2><p>${cfg.regle}</p><p><b>Record : ${best} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=jouer; }
 function jouer(){ const Q=[...cfg.Q].sort(()=>Math.random()-.5).slice(0,cfg.n||12); let i=0, sc=0, combo=0, vies=3, t=0, lim=cfg.temps||8, int=null;
  function q(){ if(i>=Q.length||vies<=0) return fin(); const x=Q[i]; const ord=x.c.map((s,k)=>k).sort(()=>Math.random()-.5); t=lim;
   el.innerHTML=`<div class="hud"><div class="k"><small>Score</small><span id="sc">${sc}</span></div><div class="k"><small>Combo</small>x${1+Math.min(4,combo)}</div><div class="k"><small>Vies</small>${'<svg width="16" height="16" viewBox="0 0 24 24" fill="#ef4444"><path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/></svg>'.repeat(vies)}</div><div class="k" style="margin-left:auto;min-width:120px"><small>Temps</small><div style="flex:1;height:8px;border-radius:8px;background:#e2e8f0;overflow:hidden"><i id="tb" style="display:block;height:100%;width:100%;background:var(--c)"></i></div></div></div>
   <div class="qcard"><div class="pill">${i+1} / ${Q.length}</div><div class="qtitre">${x.q}</div>${x.fig||''}<div class="qcm">${ord.map(k=>`<button data-k="${k}">${x.c[k]}</button>`).join('')}</div><div class="retour"></div></div>`;
   const fin1=(k)=>{ clearInterval(int); const ok=k===x.r; el.querySelectorAll('.qcm button').forEach(b=>{ b.disabled=true; if(+b.dataset.k===x.r) b.classList.add('bon'); else if(+b.dataset.k===k) b.classList.add('faux'); });
    const r=el.querySelector('.retour'); if(ok){ combo++; const g=Math.round((50+t*10)*(1+Math.min(4,combo-1)*.5)); sc+=g; r.className='retour ok'; r.innerHTML=`+${g} — ${x.ex||'Bien vu.'}`; } else { combo=0; vies--; r.className='retour ko'; r.innerHTML=x.ex||'Raté.'; el.querySelector('.qcard').classList.add('shake'); }
    setTimeout(()=>{ i++; q(); },ok?1300:2600); };
   el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>fin1(+b.dataset.k));
   int=setInterval(()=>{ t-=.1; const tb=el.querySelector('#tb'); if(tb) tb.style.width=(100*t/lim)+'%'; if(t<=0) fin1(-1); },100); }
  function fin(){ const best=Math.max(sc,K.get(cle,0)); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Fin de partie</span><div class="big" style="margin:12px 0">${sc} pts</div><p>Record : ${best} pts</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=jouer; }
  q(); }
 accueil();
};
// « tri » : ranger des étiquettes dans des bacs (clic sur l'étiquette puis sur le bac)
K.jeu.tri=(hote,cfg)=>{
 const el=document.getElementById(hote); const cle=cfg.cle;
 function accueil(){ const best=K.get(cle,null); el.innerHTML=`<div class="ecran"><span class="pill">${cfg.sous||'Jeu'}</span><h2>${cfg.titre}</h2><p>${cfg.regle}</p>${best!==null?`<p><b>Meilleur temps : ${best} s</b></p>`:''}<button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0,Date.now()); }
 function manche(m,err,t0){ if(m>=cfg.manches.length) return fin(err,t0); const M=cfg.manches[m]; const items=M.items.map((x,k)=>({...x,k})).sort(()=>Math.random()-.5); let sel=null, rest=items.length;
  el.innerHTML=`<div class="hud"><div class="k"><small>Manche</small>${m+1} / ${cfg.manches.length}</div><div class="k"><small>Erreurs</small><span id="er">${err}</span></div><div class="k" style="margin-left:auto"><small>Temps</small><span id="tm">0 s</span></div></div>
  <div class="qtitre" style="font-weight:800;font-size:18px;margin-bottom:6px">${M.titre}</div>${M.fig||''}
  <div id="pile" style="display:flex;flex-wrap:wrap;gap:8px;margin:14px 0;min-height:48px">${items.map(x=>`<button class="btn g eti" data-k="${x.k}" style="font-weight:700">${x.t}</button>`).join('')}</div>
  <div style="display:grid;grid-template-columns:repeat(${M.bacs.length},minmax(0,1fr));gap:12px">${M.bacs.map((b,j)=>`<div class="bac" data-j="${j}" style="min-height:150px;border:2px dashed var(--ligne);border-radius:16px;padding:10px;cursor:pointer;transition:border-color .15s,background .15s"><div style="font-weight:850;color:var(--cf);margin-bottom:8px">${b}</div><div class="dans" style="display:flex;flex-direction:column;gap:6px"></div></div>`).join('')}</div><div class="retour"></div>`;
  const tm=setInterval(()=>{ const z=el.querySelector('#tm'); if(z) z.textContent=Math.round((Date.now()-t0)/1000)+' s'; else clearInterval(tm); },500);
  el.querySelectorAll('.eti').forEach(b=>b.onclick=()=>{ el.querySelectorAll('.eti').forEach(z=>z.classList.remove('p')); sel=b; b.classList.add('p'); el.querySelectorAll('.bac').forEach(z=>z.style.borderColor='color-mix(in srgb,var(--c) 45%,#fff)'); });
  el.querySelectorAll('.bac').forEach(bac=>bac.onclick=()=>{ if(!sel) return; const x=items.find(z=>z.k===+sel.dataset.k); const r=el.querySelector('.retour');
   if(x.b===+bac.dataset.j){ const d=document.createElement('div'); d.className='pill'; d.style.cssText='text-transform:none;letter-spacing:0;font-size:13px'; d.textContent=x.t; bac.querySelector('.dans').appendChild(d); sel.remove(); rest--; r.className='retour ok'; r.textContent=x.ex||'Bien rangé.'; }
   else { err++; el.querySelector('#er').textContent=err; r.className='retour ko'; r.textContent=x.ex?('Non : '+x.ex):'Pas dans ce bac.'; bac.classList.remove('shake'); void bac.offsetWidth; bac.classList.add('shake'); }
   sel=null; el.querySelectorAll('.bac').forEach(z=>z.style.borderColor=''); if(rest===0){ clearInterval(tm); setTimeout(()=>manche(m+1,err,t0),900); } }); }
 function fin(err,t0){ const s=Math.round((Date.now()-t0)/1000)+err*10; const best=K.get(cle,null); const nb=best===null?s:Math.min(best,s); K.set(cle,nb);
  el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${s} s</div><p>Temps + 10 s par erreur. Meilleur : ${nb} s</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0,Date.now()); }
 accueil();
};
// « paires » : memory symbole ↔ définition
K.jeu.paires=(hote,cfg)=>{
 const el=document.getElementById(hote); const cle=cfg.cle;
 function accueil(){ const best=K.get(cle,null); el.innerHTML=`<div class="ecran"><span class="pill">${cfg.sous||'Jeu'}</span><h2>${cfg.titre}</h2><p>${cfg.regle}</p>${best!==null?`<p><b>Record : ${best} coups</b></p>`:''}<button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=jouer; }
 function jouer(){ const cartes=[]; cfg.paires.forEach((p,k)=>{ cartes.push({k,h:p[0]}); cartes.push({k,h:p[1]}); }); cartes.sort(()=>Math.random()-.5); let ouv=[], coups=0, trouve=0, bloque=false;
  el.innerHTML=`<div class="hud"><div class="k"><small>Coups</small><span id="cp">0</span></div><div class="k"><small>Paires</small><span id="pr">0</span> / ${cfg.paires.length}</div></div><div id="pl" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px"></div><div class="retour"></div>`;
  const pl=el.querySelector('#pl');
  cartes.forEach((x,i)=>{ const b=document.createElement('button'); b.style.cssText='aspect-ratio:1.25;border-radius:16px;border:2px solid var(--ligne);background:linear-gradient(135deg,var(--c),var(--cf));color:#fff;font-weight:800;font-size:14px;padding:8px;display:grid;place-items:center;transition:transform .2s'; b.innerHTML='<span style="font-size:26px;opacity:.6">?</span>'; b.dataset.i=i;
   b.onclick=()=>{ if(bloque||b.dataset.f||ouv.includes(b)) return; b.style.background='#fff'; b.style.color='var(--ink)'; b.innerHTML=x.h; ouv.push(b);
    if(ouv.length===2){ coups++; el.querySelector('#cp').textContent=coups; const [a,c2]=ouv; if(cartes[+a.dataset.i].k===cartes[+c2.dataset.i].k){ [a,c2].forEach(z=>{ z.dataset.f=1; z.style.borderColor='var(--ok)'; z.style.background='#f0fdf4'; }); trouve++; el.querySelector('#pr').textContent=trouve; const r=el.querySelector('.retour'); r.className='retour ok'; r.innerHTML=cfg.ex?cfg.ex[cartes[+a.dataset.i].k]:'Paire trouvée.'; ouv=[]; if(trouve===cfg.paires.length) setTimeout(fin,900); }
     else { bloque=true; setTimeout(()=>{ [a,c2].forEach(z=>{ z.style.background='linear-gradient(135deg,var(--c),var(--cf))'; z.style.color='#fff'; z.innerHTML='<span style="font-size:26px;opacity:.6">?</span>'; }); ouv=[]; bloque=false; },1100); } } };
   pl.appendChild(b); });
  function fin(){ const best=K.get(cle,null); const nb=best===null?coups:Math.min(best,coups); K.set(cle,nb); el.innerHTML=`<div class="ecran"><span class="pill">Bravo</span><div class="big" style="margin:12px 0">${coups} coups</div><p>Le minimum possible est ${cfg.paires.length}. Record : ${nb}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=jouer; } }
 accueil();
};
// « correcteur » : repérer les lignes fautives d'une copie
K.jeu.spot=(hote,cfg)=>{
 const el=document.getElementById(hote); const cle=cfg.cle;
 function accueil(){ const best=K.get(cle,null); el.innerHTML=`<div class="ecran"><span class="pill">${cfg.sous||'Jeu'}</span><h2>${cfg.titre}</h2><p>${cfg.regle}</p>${best!==null?`<p><b>Record : ${best} / ${cfg.copies.reduce((a,c)=>a+c.lignes.filter(l=>l.e).length,0)}</b></p>`:''}<button class="btn p" id="go">Corriger</button></div>`; el.querySelector('#go').onclick=()=>copie(0,0); }
 function copie(n,sc){ if(n>=cfg.copies.length) return fin(sc); const C=cfg.copies[n]; const nbE=C.lignes.filter(l=>l.e).length; let trouves=0, faux=0;
  el.innerHTML=`<div class="hud"><div class="k"><small>Copie</small>${n+1} / ${cfg.copies.length}</div><div class="k"><small>Erreurs à trouver</small><span id="re">${nbE}</span></div><div class="k"><small>Clics à tort</small><span id="fx">0</span></div><button class="btn s" id="fini" style="margin-left:auto">Copie corrigée</button></div>
  <div class="qtitre" style="font-weight:800;margin-bottom:8px">${C.titre}</div><div class="copie-modele" id="cp">${C.lignes.map((l,i)=>`<div class="ln" data-i="${i}" style="cursor:pointer;border-radius:6px;padding:0 6px"><span class="tx">${/</.test(l.t)?l.t:K.cap(l.t)}</span></div>`).join('')}</div><div class="retour"></div>`;
  el.querySelectorAll('.ln').forEach(d=>d.onclick=()=>{ if(d.dataset.v) return; d.dataset.v=1; const l=C.lignes[+d.dataset.i]; const r=el.querySelector('.retour');
   if(l.e){ trouves++; d.style.background='#fee2e2'; d.querySelector('.tx').style.textDecoration='line-through'; d.insertAdjacentHTML('beforeend',`<div style="font-family:Inter,sans-serif;font-size:13px;color:#991b1b;line-height:1.4;text-decoration:none;margin:2px 0 6px">${l.e}</div>`); el.querySelector('#re').textContent=nbE-trouves; r.className='retour ok'; r.textContent='Bien vu.'; if(trouves===nbE) setTimeout(()=>copie(n+1,sc+trouves-faux*.5),1200); }
   else { faux++; d.style.background='#dcfce7'; el.querySelector('#fx').textContent=faux; r.className='retour ko'; r.textContent='Cette ligne est correcte.'; } });
  el.querySelector('#fini').onclick=()=>copie(n+1,sc+trouves-faux*.5); }
 function fin(sc){ sc=Math.max(0,Math.round(sc*10)/10); const best=Math.max(sc,K.get(cle,0)||0); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Correction terminée</span><div class="big" style="margin:12px 0">${sc} pts</div><p>1 point par erreur repérée, −0,5 par clic à tort. Record : ${best}</p><button class="btn p" id="go">Recommencer</button></div>`; el.querySelector('#go').onclick=()=>copie(0,0); }
 accueil();
};

})();

/* ---------- mode professeur ---------- */
(function(){ const D=document.documentElement; const h=s=>{ let x=5381; for(const ch of s) x=((x*33)^ch.charCodeAt(0))>>>0; return x; };
 const OK=937647582; try{ if(localStorage.getItem('norm3:prof')==='1') D.classList.add('prof'); }catch(e){}
 const lien=document.getElementById('lienProf'), porte=document.getElementById('porteProf'); if(!lien||!porte) return;
 const maj=()=>{ lien.textContent=D.classList.contains('prof')?'Quitter le mode professeur':'Espace professeur'; }; maj();
 lien.onclick=()=>{ if(D.classList.contains('prof')){ D.classList.remove('prof'); try{ localStorage.removeItem('norm3:prof'); }catch(e){} maj(); return; } porte.hidden=false; const i=document.getElementById('mdpProf'); i.value=''; i.focus(); };
 const ok=()=>{ const v=document.getElementById('mdpProf').value.trim(); if(h(v)===OK){ D.classList.add('prof'); try{ localStorage.setItem('norm3:prof','1'); }catch(e){} porte.hidden=true; maj(); } else document.getElementById('ppErr').textContent='Mot de passe incorrect.'; };
 document.getElementById('ppOk').onclick=ok; document.getElementById('mdpProf').onkeydown=e=>{ if(e.key==='Enter') ok(); if(e.key==='Escape') porte.hidden=true; };
 document.getElementById('ppAnnul').onclick=()=>{ porte.hidden=true; };
})();
