/* ===== Prépa 3e concours — moteur : écriture mathématique, leçons déroulées, exercices, sujet ===== */
(()=>{
/* écriture : F_x indice, x^2 exposant, §F§ vecteur, {{a//b}} fraction, [[x]] encadré, **x** gras */
const mx=window.mx=s=>{ s=String(s); let p; do{ p=s; s=s.replace(/\{\{((?:(?!\{\{|\}\}(?!\})).)*?)\/\/((?:(?!\{\{|\}\}(?!\})).)*?)\}\}(?!\})/g,'<span class="fr"><span>$1</span><span>$2</span></span>'); }while(p!==s);
 return s.replace(/\*\*(.+?)\*\*/g,'<b>$1</b>').replace(/_\{([^}]+)\}/g,'<sub>$1</sub>').replace(/_([A-Za-z0-9éè]+)/g,'<sub>$1</sub>').replace(/\^\{([^}]+)\}/g,'<sup>$1</sup>').replace(/\^(-?[0-9]+)/g,'<sup>$1</sup>').replace(/§([^§]+)§/g,'<span class="vec">$1</span>').replace(/\[\[(.+?)\]\]/g,'<span class="cadre">$1</span>'); };
/* nombre lisible : k chiffres significatifs, virgule, puissances de 10 si besoin */
const n=window.n=(x,k=3)=>{ if(!isFinite(x)) return '?'; if(x===0) return '0'; const a=Math.abs(x); if(a>=1e6||a<1e-3){ let e=Math.floor(Math.log10(a)), m=x/10**e; let t=m.toPrecision(k); if(Math.abs(parseFloat(t))>=10){ e++; t=(x/10**e).toPrecision(k); } return t.replace('.',',').replace('-','−')+' × 10^{'+String(e).replace('-','−')+'}'; }
 const d=Math.max(0,k-1-Math.floor(Math.log10(a))); let t=x.toFixed(d); if(d) t=t.replace(/\.?0+$/,''); return Number(t).toLocaleString('fr-FR',{maximumFractionDigits:d}).replace('-','−'); };
const SUPS='⁰¹²³⁴⁵⁶⁷⁸⁹', lire=s=>{ s=String(s).trim().replace(/[⁻−–]/g,'-').replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]/g,c=>SUPS.indexOf(c)).replace(/[\s\u202f\u00a0]/g,'').replace(',','.').replace(/(?:[x*·×]10\^?|\.10\^|\.10(?=-))(-?\d+)$/i,'e$1'); return /^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(s)?parseFloat(s):NaN; };
const juste=window.juste=(txt,r,tol=.02)=>{ const x=lire(txt); return isFinite(x)&&(r===0?Math.abs(x)<1e-6:Math.abs(x-r)<=Math.abs(r)*tol+1e-12); };
const el=(t,cl,h,p)=>{ const e=document.createElement(t); if(cl) e.className=cl; if(h!==undefined) e.innerHTML=h; if(p) p.appendChild(e); return e; };
const maj1=t=>t.charAt(0).toUpperCase()+t.slice(1);
const melange=a=>a.map(x=>[Math.random(),x]).sort((u,v)=>u[0]-v[0]).map(x=>x[1]);
/* figure animée, redessinée seulement quand elle est visible */
const figure=(host,cfg,v)=>{ const W=cfg.W||960,H=cfg.H||400, c=K.canvas(el('canvas','',undefined,host),W,H); requestAnimationFrame(()=>{ host.scrollLeft=(host.scrollWidth-host.clientWidth)/2; }); let T=0,l=null,vis=false; const im=()=>{ c.save(); c.clearRect(0,0,W,H); cfg.draw(c,v,T); c.restore(); }; let vit=true;
 const io=new IntersectionObserver(e=>{ vis=e[e.length-1].isIntersecting; }); io.observe(host); const b=t=>{ if(!vit) return; requestAnimationFrame(b); if(!vis){ l=null; return; } const d=l===null?0:Math.min(.05,(t-l)/1000); l=t; T+=d; im(); }; im(); requestAnimationFrame(b); return ()=>{ vit=false; io.disconnect(); }; };
/* une question vérifiable (choix ou nombre). q:{q,c:[juste,…]|r,u,tol,aide,x} → ok() appelé une fois */
const poser=(host,q,ok,opt={})=>{ let fini=false, err=0; const zone=el('div','',undefined,host); zone.__q=q; const dit=el('p','dit',undefined,host);
 const dire=(t,k)=>{ dit.className='dit on '+k; dit.innerHTML=mx(t); };
 const bon=()=>{ if(fini) return; fini=true; dire('Juste. '+(q.x||''),'ok'); ok&&ok(err); };
 const non=()=>{ err++; dire('Pas encore. '+(opt.muet?'Reprends ton calcul, ou change de niveau d’aide.':(q.aide||'Relis la formule et les unités.'))+(err>=2&&!opt.muet?' Tu peux aussi ouvrir le corrigé.':''),'ko'); };
 if(q.c){ zone.className='choix'; melange(q.c.map((t,i)=>[t,i])).forEach(([t,i])=>{ const b=el('button','',mx(t),zone); b.type='button'; b.onclick=()=>{ if(fini) return; if(i===0){ b.classList.add('ok'); bon(); } else { b.classList.add('ko'); non(); } }; }); }
 else { zone.className='saisie'; const i=el('input','',undefined,zone); i.placeholder='?'; i.autocomplete='off'; i.setAttribute('aria-label','Ta réponse'); el('span','',mx(q.u||''),zone); const b=el('button','btn p','Vérifier',zone); b.type='button'; b.onclick=()=>{ if(fini||!i.value.trim()) return; if(juste(i.value,q.r,q.tol)){ i.className='ok'; i.disabled=true; bon(); } else { i.className='ko'; const x=lire(i.value); if(!isFinite(x)) dire('Écris un nombre, par exemple 12,5 ou 1,2e-3.','ko'); else { const k=Math.abs(x/q.r); if(x&&q.r&&juste(String(-x),q.r,q.tol)) { err++; dire('La valeur est bonne, mais le signe est faux.','ko'); } else if([10,100,1e3,1e4,1e6,60,1/60,.1,.01,1e-3,1e-4,1e-6].some(f=>Math.abs(k/f-1)<(q.tol||.02))){ err++; dire('Le calcul semble bon, mais il reste un problème d’unité ou de puissance de 10.','ko'); } else non(); } } }; i.onkeydown=e=>{ if(e.key==='Enter') b.click(); }; } 
 return {dire,zone,dit}; };
window.PREPA={mx,poser,figure,el};

/* ---------- cours : chaque leçon ---------- */
PREPA.cours=(CH,ANIMS)=>{ CH.lecons.forEach(L=>{ const s=document.getElementById(L.id); if(!s) return; const h=s.querySelector('.lz');
  el('p','idee',mx(L.idee),h);
  if(L.anim){ const d=el('div','',undefined,h); K.anim(d,typeof L.anim==='string'?ANIMS[L.anim]:L.anim); }
  if(L.html) el('div','',mx(L.html),h);
  if(L.formule){ const b=el('div','lire','<h4>Lire la formule</h4><div class="gf">'+mx(L.formule)+'</div>',h); el('dl','',L.lire.map(([a,t,u])=>`<dt>${mx(a)}</dt><dd>${mx(t)}</dd><dd class="un">${mx(u||'')}</dd>`).join(''),b); }
  (L.der?[].concat(L.der):[]).forEach(R=>{ const b=el('div','der','<h4>'+(R.t||'Exemple déroulé')+'</h4><div class="en">'+mx(R.q)+'</div>',h); if(R.fig){ const f=el('div','fg',undefined,b); f.style.cssText='margin:10px 18px;border:1px solid var(--ligne);border-radius:14px;overflow:hidden;max-width:680px'; figure(f,R.fig,R.v||{}); }
   const ol=el('ol','',undefined,b), li=R.pas.map(([l,p])=>el('li','',`<div class="li">${mx(l)}</div><div class="pq"><b>Pourquoi ?</b> ${mx(p)}</div>`,ol)); let k=1; const bt=el('div','bt',undefined,b), sv=el('button','btn p','Ligne suivante',bt), tt=el('button','btn g','Tout afficher',bt); const maj=()=>{ li.forEach((x,i)=>x.classList.toggle('vu',i<k)); sv.style.display=tt.style.display=k>=li.length?'none':''; if(k>=li.length) bt.style.paddingBottom='4px'; }; sv.onclick=()=>{ k++; maj(); }; tt.onclick=()=>{ k=li.length; maj(); }; maj(); });
  if(L.piege) el('div','note piege','<div><b>Piège.</b> '+mx(maj1(L.piege))+'</div>',h);
  if(L.retenir) el('div','note info','<div><b>À retenir.</b> '+mx(maj1(L.retenir))+'</div>',h);
  if(L.verif){ const b=el('div','verifs','<h4>Vérifie que tu as compris</h4>',h); L.verif.forEach(q=>{ const d=el('div','vf','<p class="vq">'+mx(q.q)+'</p>',b); poser(d,q); }); } }); };

/* ---------- TP : exercices à trois niveaux d'aide ---------- */
const R=window.R={c:a=>a[Math.floor(Math.random()*a.length)],i:(a,b,p=1)=>+(a+p*Math.floor(Math.random()*((b-a)/p+1.000001))).toFixed(6)};
const MODE=['Guidé','Avec indices','Comme au concours'], NIV=['Prendre en main','S’entraîner','Se rapprocher du sujet'], SN=['Une notion à la fois, avec des étapes courtes.','Plusieurs étapes à enchaîner.','Des problèmes complets, comme dans les sujets.'];
PREPA.tp=(CH,cle)=>{ const host=document.getElementById('exos'), et=K.get(cle,{}); const total=CH.exos.length*3; const bar=document.querySelector('.bilan .barre i'), bt=document.querySelector('.bilan b');
 const bilan=()=>{ const s=CH.exos.reduce((a,e)=>a+(et[e.id]||0),0); bar.style.width=100*s/total+'%'; bt.textContent=s+' / '+total+' étoiles'; K.set(cle,et); }; let nv=0;
 CH.exos.forEach((e,ie)=>{ if(e.niv!==nv){ nv=e.niv; el('div','niv','<b>Niveau '+nv+'</b><span>'+NIV[nv-1]+' : '+SN[nv-1].charAt(0).toLowerCase()+SN[nv-1].slice(1)+'</span>',host); }
  const a=el('article','ex'+(e.defi?' defi':''),undefined,host); a.id=e.id; el('header','',`<span class="no">${e.defi?'Défi final':ie+1}</span><h3>${mx(e.t)}<small>${mx(e.but)}</small></h3><div class="et" title="1 étoile en guidé, 2 avec indices, 3 comme au concours"><i></i><i></i><i></i></div>`,a);
  const cp=el('div','cp',undefined,a), md=el('div','modes',undefined,cp), z=el('div','',undefined,cp); let mode=0, v, stop=null;
  const bm=MODE.map((t,i)=>{ const b=el('button','',t,md); b.type='button'; b.onclick=()=>{ mode=i; rendre(); }; return b; });
  const et3=()=>a.querySelectorAll('.et i').forEach((x,i)=>x.classList.toggle('on',i<(et[e.id]||0)));
  const pasDe=v=>e.pas.map(p=>{ const o={}; for(const k in p) o[k]=typeof p[k]==='function'?p[k](v):p[k]; return o; });
  const gagne=()=>{ if((et[e.id]||0)<mode+1) et[e.id]=mode+1; et3(); bilan(); };
  function rendre(){ if(stop) stop(); z.innerHTML=''; bm.forEach((b,i)=>b.classList.toggle('on',i===mode)); const P=pasDe(v); el('div','eno',mx(typeof e.q==='function'?e.q(v):e.q),z); const dn=typeof e.don==='function'?e.don(v):e.don; if(dn&&dn.length) el('div','donn',dn.map(x=>'<span>'+mx(x)+'</span>').join(''),z);
   if(e.fig){ stop=figure(el('div','fg',undefined,z),e.fig,v); }
   const zp=el('div','',undefined,z); const fin=()=>{ gagne(); const d=el('p','dit on ok','',zp); d.innerHTML=mx('**Exercice réussi.** '+(e.fin?(typeof e.fin==='function'?e.fin(v):e.fin)+' ':'')+(mode<2?'Refais-le avec de nouveaux nombres, au niveau d’aide suivant.':'Trois étoiles : cette compétence est acquise.')); };
   if(mode===0){ const pose=i=>{ const q=P[i], d=el('div','pas','<p class="pq1"><i>'+(i+1)+' / '+P.length+'</i>'+mx(q.q)+'</p>',zp); poser(d,q,()=>{ if(i+1<P.length) pose(i+1); else fin(); }); if(q.aide){ const b=el('button','btn g','Un coup de pouce',d); b.type='button'; b.style.marginTop='10px'; b.onclick=()=>{ b.remove(); const x=el('p','dit on aide',mx(q.aide),d); }; } }; pose(0); }
   else { const i=P.length-1, q=P[i], d=el('div','pas','<p class="pq1">'+mx(q.q)+'</p>',zp); poser(d,q,fin,{muet:true}); if(mode===1){ let k=0; const zi=el('div','',undefined,d), b=el('button','btn g','Indice 1 / '+P.length,d); b.type='button'; b.style.marginTop='10px'; b.onclick=()=>{ el('p','dit on aide',mx('**'+P[k].q+'** '+(P[k].aide||'')),zi); k++; if(k>=P.length) b.remove(); else b.textContent='Indice '+(k+1)+' / '+P.length; }; } }
   const o=el('div','outils',undefined,z), nb=el('button','btn s','Nouveaux nombres',o), cb=el('button','btn g','Corrigé détaillé',o), co=el('div','corr',undefined,z); nb.type=cb.type='button'; if(!e.v) nb.style.display='none'; nb.onclick=()=>{ v=e.v(); rendre(); a.scrollIntoView({block:'start',behavior:'smooth'}); };
   co.innerHTML='<h4>Corrigé ligne par ligne</h4>'+P.map((q,i)=>`<div class="lc"><b>${i+1}. ${mx(q.q)}</b><div>${mx(q.c?q.c[0]+'. '+(q.x||''):(q.x||n(q.r)+' '+q.u))}</div></div>`).join(''); cb.onclick=()=>{ co.classList.toggle('on'); cb.textContent=co.classList.contains('on')?'Masquer le corrigé':'Corrigé détaillé'; }; }
  v=e.v?e.v():{}; et3(); rendre(); }); bilan(); (window.__CH=CH); };

/* ---------- sujet : on rédige sur copie, on se corrige avec le barème ---------- */
PREPA.sujet=(cle,duree)=>{ const S=K.get(cle,{c:{},vu:{},e:0,run:false,t0:0}); S.c=S.c||{}; S.vu=S.vu||{}; const Q=[...document.querySelectorAll('.sq')], choix=[...document.querySelectorAll('[data-choix]')]; const sauve=()=>K.set(cle,S);
 const actif=q=>{ const p=q.closest('[data-partie]'); return !p||!p.dataset.option||S.opt===p.dataset.partie; };
 const note=()=>{ let g=0,t=0; Q.forEach(q=>{ if(!actif(q)) return; const pt=+q.dataset.pts, b=[...q.querySelectorAll('.bar input')]; t+=pt; g+=pt*b.filter(x=>x.checked).length/Math.max(1,b.length); }); const r=Math.round(200*g/(t||1))/10; document.querySelector('.barh .n').textContent=String(r).replace('.',',')+' / 20'; S.note=r; S.max=Math.max(S.max||0,r); sauve(); };
 Q.forEach(q=>{ const id=q.id, b=q.querySelector('.voir'); if(S.vu[id]) q.classList.add('vu'); const lab=()=>b.textContent=q.classList.contains('vu')?'Masquer le corrigé':'Voir le corrigé et le barème'; b.onclick=()=>{ q.classList.toggle('vu'); S.vu[id]=q.classList.contains('vu')?1:0; lab(); sauve(); }; lab(); q.querySelectorAll('.bar input').forEach((x,i)=>{ x.checked=!!(S.c[id]||{})[i]; x.onchange=()=>{ (S.c[id]=S.c[id]||{})[i]=x.checked?1:0; note(); }; });
  const ct=q.querySelector('.ctl'); if(ct){ const d=JSON.parse(ct.dataset.v); d.forEach(o=>{ const l=el('div','','<p style="font-weight:750;margin:12px 0 8px">Contrôle ton résultat : '+mx(o.l)+'</p>',ct); poser(l,{r:o.r,u:o.u,tol:o.tol,aide:'Compare avec le corrigé.'},null); }); } });
 choix.forEach(b=>b.onclick=()=>{ S.opt=b.dataset.choix; maj(); note(); }); const maj=()=>{ choix.forEach(b=>b.classList.toggle('p',b.dataset.choix===S.opt)); document.querySelectorAll('[data-option]').forEach(p=>p.style.display=!S.opt||S.opt===p.dataset.partie?'':'none'); }; maj();
 const t=document.querySelector('.barh .t'), go=document.querySelector('.barh .go'), rz=document.querySelector('.barh .rz'), ec=()=>S.e+(S.run?(Date.now()-S.t0)/1000:0); const aff=()=>{ const r=Math.max(0,duree-ec()); t.textContent=Math.floor(r/3600)+':'+String(Math.floor(r%3600/60)).padStart(2,'0')+':'+String(Math.floor(r%60)).padStart(2,'0'); t.style.color=r<duree*.1?'#dc2626':''; go.textContent=S.run?'Pause':S.e>0?'Reprendre':'Démarrer'; };
 go.onclick=()=>{ if(S.run){ S.e=ec(); S.run=false; } else { S.t0=Date.now(); S.run=true; } sauve(); aff(); }; rz.onclick=()=>{ if(rz.dataset.s){ S.c={}; S.vu={}; S.e=0; S.run=false; delete rz.dataset.s; rz.textContent='Tout effacer'; Q.forEach(q=>{ q.classList.remove('vu'); q.querySelectorAll('input[type=checkbox]').forEach(x=>x.checked=false); q.querySelector('.voir').textContent='Voir le corrigé et le barème'; }); note(); aff(); } else { rz.dataset.s=1; rz.textContent='Confirmer l’effacement'; setTimeout(()=>{ delete rz.dataset.s; rz.textContent='Tout effacer'; },3000); } }; setInterval(aff,500); aff(); note(); };
})();
