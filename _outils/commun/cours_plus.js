/* ===== Briques des cours en chapitres : onglets, énigme, exercices vérifiés, simulateurs, choix de jeu ===== */
(()=>{
document.querySelectorAll('.ong').forEach(o=>{ const b=[...o.querySelectorAll(':scope>.ong-b>button')], p=[...o.querySelectorAll(':scope>.ong-p')];
 const aller=i=>{ b.forEach((x,k)=>{ x.classList.toggle('on',k===i); x.setAttribute('aria-selected',k===i); }); p.forEach((x,k)=>x.classList.toggle('on',k===i)); b[i].classList.add('vu'); };
 b.forEach((x,i)=>x.onclick=()=>aller(i)); aller(0); });
/* énigme : l'hypothèse choisie au début est rappelée à la fin du cours */
const deb=document.querySelector('.enig:not(.fin)'), fin=document.querySelector('.enig.fin');
if(deb){ const cle='enigme-'+deb.dataset.cle, bt=[...deb.querySelectorAll('.ech button')], er=deb.querySelector('.er');
 const maj=()=>{ const v=K.get(cle,null); bt.forEach((b,i)=>b.classList.toggle('on',i===v)); er.textContent=v===null?'Choisis ton hypothèse avant de continuer.':'Hypothèse notée. La réponse est à la fin du cours.';
  if(fin){ const e=fin.querySelector('.ev'), bon=+fin.dataset.bon; if(v===null){ e.className='ev'; e.textContent='Tu n’avais pas donné d’hypothèse'; } else { e.className='ev '+(v===bon?'ok':'ko'); e.textContent='Ton hypothèse : '+bt[v].textContent; } } };
 bt.forEach((b,i)=>b.onclick=()=>{ K.set(cle,i); maj(); }); maj(); }
/* exercices du cours : réponse vérifiée tout de suite */
document.querySelectorAll('.vqs').forEach(z=>{ const L=[...z.querySelectorAll('.vq')], sc=document.createElement('p'); sc.className='vscore'; z.after(sc); let n=0, prem=0; const maj=()=>{ sc.textContent=n<L.length?n+' / '+L.length+' exercices réussis':'Tout est réussi : '+prem+' / '+L.length+' du premier coup.'; }; maj();
 L.forEach(q=>{ let essais=0; const x=q.querySelector('.vx'), ex=x.textContent; const bon=()=>{ q.classList.add('ok'); x.className='vx on ok'; x.textContent='Juste. '+ex; n++; if(!essais) prem++; maj(); };
  const non=t=>{ essais++; x.className='vx on ko'; x.textContent=t; };
  const c=q.querySelector('.vc'); if(c){ const bs=[...c.children]; if(!c.dataset.fixe) bs.sort(()=>Math.random()-.5).forEach(b=>c.appendChild(b)); bs.forEach(b=>b.onclick=()=>{ if(q.classList.contains('ok')||b.classList.contains('ko')) return; if(b.dataset.ok==='1'){ b.classList.add('ok'); bon(); } else { b.classList.add('ko'); non('Pas celle-là. '+(q.dataset.aide||'Relis la question et essaie encore.')); } }); }
  const i=q.querySelector('input'); if(i){ const v=()=>{ if(q.classList.contains('ok')||!i.value.trim()) return; if(K.ok(i.value,q.dataset.rep,+q.dataset.tol||.01)){ i.disabled=true; bon(); } else non('Pas encore. '+(q.dataset.aide||'Vérifie ton calcul.')); }; q.querySelector('.vb').onclick=v; i.onkeydown=e=>{ if(e.key==='Enter') v(); }; } }); });
/* simulateur : K.simu(id,{W,H,init(v),ctrl:[…],defis:[[texte,test(v)]],draw(c,v,T,dt,msg),clic(x,y,v)})
   ctrl : {k,lab,min,max,pas,val,f} curseur · {k,lab,opts:[…]} choix · {lab,btn:[[texte,fn(v)]]} boutons · {k,lab,bits:[…]} interrupteurs ; si(v) : visible ou non */
K.simu=(id,cfg)=>{ const el=document.getElementById(id); if(!el) return; const W=cfg.W||960,H=cfg.H||480; el.classList.add('simu'); el.innerHTML='<canvas></canvas><div class="sm"></div><div class="sc"></div>'+(cfg.defis?'<div class="sd"></div>':'');
 const cv=el.querySelector('canvas'), c=K.canvas(cv,W,H), sm=el.querySelector('.sm'), sc=el.querySelector('.sc'), v={}; let T=0,last=null,vis=false; const G=[];
 const msg=(t,e)=>{ if(sm.textContent!==t) sm.textContent=t; sm.className='sm'+(e===undefined?'':e?' ok':' ko'); };
 if(cfg.init) cfg.init(v);
 const maj=()=>G.forEach(g=>g());
 cfg.ctrl.forEach(q=>{ const g=document.createElement('div'); g.className='sg'; sc.appendChild(g); const t=document.createElement('span'); g.appendChild(t); t.textContent=q.lab||'';
  if(q.si) G.push(()=>g.style.display=q.si(v)?'':'none');
  if(q.min!==undefined){ v[q.k]=q.val; const i=document.createElement('input'); Object.assign(i,{type:'range',min:q.min,max:q.max,step:q.pas||1}); i.value=q.val; i.setAttribute('aria-label',q.lab); g.appendChild(i); i.oninput=()=>{ v[q.k]=+i.value; if(cfg.change) cfg.change(v,q.k); maj(); }; G.push(()=>{ if(+i.value!==v[q.k]) i.value=v[q.k]; t.innerHTML=q.lab+' : <b>'+(q.f?q.f(v[q.k]):v[q.k])+'</b>'; }); return; }
  const z=document.createElement('div'); z.className='bs'; g.appendChild(z);
  if(q.opts){ if(v[q.k]===undefined) v[q.k]=q.val||0; q.opts.forEach((o,j)=>{ const b=document.createElement('button'); b.textContent=o; z.appendChild(b); b.onclick=()=>{ v[q.k]=j; if(cfg.change) cfg.change(v,q.k); maj(); }; G.push(()=>b.classList.toggle('on',v[q.k]===j)); }); }
  if(q.bits){ if(!v[q.k]) v[q.k]=q.bits.map(()=>0); q.bits.forEach((o,j)=>{ const b=document.createElement('button'); b.textContent=o; z.appendChild(b); b.onclick=()=>{ v[q.k][j]=v[q.k][j]?0:1; if(cfg.change) cfg.change(v,q.k); maj(); }; G.push(()=>{ b.classList.toggle('on',!!v[q.k][j]); b.setAttribute('aria-pressed',!!v[q.k][j]); }); }); }
  if(q.btn) q.btn.forEach(([o,fn])=>{ const b=document.createElement('button'); b.className='act'; b.textContent=o; z.appendChild(b); b.onclick=()=>{ fn(v,msg); maj(); }; }); });
 const D=(cfg.defis||[]).map(([t,f])=>{ const s=document.createElement('span'); s.textContent='Défi : '+t; el.querySelector('.sd').appendChild(s); return {s,f,ok:false,t}; });
 const image=dt=>{ c.save(); c.clearRect(0,0,W,H); cfg.draw(c,v,T,dt,msg); c.restore(); D.forEach(d=>{ if(!d.ok&&d.f(v)){ d.ok=true; d.s.className='ok'; d.s.textContent='Réussi : '+d.t; } }); };
 function boucle(ts){ requestAnimationFrame(boucle); if(!vis){ last=null; return; } const dt=last===null?0:Math.min(.05,(ts-last)/1000); last=ts; T+=dt; image(dt); }
 if(cfg.clic) cv.onclick=e=>{ const r=cv.getBoundingClientRect(); cfg.clic((e.clientX-r.left)*W/r.width,(e.clientY-r.top)*H/r.height,v,msg); maj(); };
 maj(); image(0); if('IntersectionObserver' in window) new IntersectionObserver(e=>{ vis=e[e.length-1].isIntersecting; },{threshold:.05}).observe(el); else vis=true; requestAnimationFrame(boucle); (K.SIM=K.SIM||{})[id]={v,maj}; return v; };
/* page de jeux : un seul jeu lancé à la fois, au premier clic */
K.choixJeu=J=>{ const b=[...document.querySelectorAll('.jxb button')], p=[...document.querySelectorAll('.jx')], fait=new Set(); const aller=i=>{ b.forEach((x,k)=>x.classList.toggle('on',k===i)); p.forEach((x,k)=>x.classList.toggle('on',k===i)); if(!fait.has(i)){ fait.add(i); J[i](); } }; b.forEach((x,i)=>x.onclick=()=>aller(i)); aller(0); };
})();
