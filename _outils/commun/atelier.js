/* ===================== ATELIER : construire un diagramme de A à Z =====================
   Exercice final des TP : l'élève choisit les éléments utiles (attention aux intrus), les place,
   les relie avec le bon type de lien, puis fait vérifier. Réponse vérifiable : comparaison au graphe attendu.
   ATELIER.monter(idHote, cfg, siReussi)
   cfg = { cle, noeuds:[{id, txt, forme, intrus?}], types:[{k, lab, oriente?, trait?, bout?}],
           attendu:{ liens:[[a,b,k]] }, aide?, legende? }
   formes : cercle, bloc, exig, acteur, cu, etat, init, debut, action, test, es, part
   bouts  : fleche (pleine), ouverte, losange (côté source), contient (⊕ côté source), aucun
   traits : plein, tirets                                                                        */
(function(){
const NS='http://www.w3.org/2000/svg';
const CSS=`.atl{border:2px solid #c7d2fe;border-radius:16px;background:#f8faff;padding:12px;margin-top:10px}
.atl .atl-haut{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:8px}
.atl .atl-pal{display:flex;flex-wrap:wrap;gap:6px}
.atl .atl-pal button{font:inherit;font-size:13px;font-weight:700;border:1.5px solid #94a3b8;background:#fff;border-radius:10px;padding:6px 10px;cursor:pointer;color:#0f172a}
.atl .atl-pal button[disabled]{opacity:.35;cursor:default}
.atl .atl-pal button:hover:not([disabled]){border-color:#4f46e5;background:#eef2ff}
.atl svg{width:100%;height:auto;background:#fff;border:1.5px dashed #cbd5e1;border-radius:12px;touch-action:none;user-select:none;display:block}
.atl .atl-bas{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:8px}
.atl .atl-bas button{font:inherit;font-weight:800;border-radius:10px;padding:8px 14px;cursor:pointer;border:0}
.atl .atl-ok{background:#4f46e5;color:#fff}.atl .atl-raz{background:#e2e8f0;color:#0f172a}.atl .atl-sup{background:#fee2e2;color:#991b1b}
.atl .atl-msg{font-weight:700;font-size:14px;color:#334155;flex:1 1 220px}
.atl .atl-msg.atl-bien{color:#15803d}.atl .atl-msg.atl-mal{color:#b91c1c}
.atl-types{position:absolute;z-index:50;background:#fff;border:2px solid #4f46e5;border-radius:12px;padding:8px;box-shadow:0 10px 30px #0003;display:flex;flex-direction:column;gap:5px;min-width:170px}
.atl-types b{font-size:12px;color:#475569}
.atl-types button{font:inherit;font-size:13px;font-weight:700;border:1.5px solid #c7d2fe;background:#f8faff;border-radius:8px;padding:5px 8px;cursor:pointer;text-align:left}
.atl-types button:hover{background:#eef2ff;border-color:#4f46e5}`;
let cssMis=false;
const el=(n,a={},p)=>{ const e=document.createElementNS(NS,n); for(const k in a) e.setAttribute(k,a[k]); if(p) p.appendChild(e); return e; };
const W=960,H=560;
function lignes(t,max){ const m=String(t).split(' '),L=[];let c='';for(const w of m){ if((c+' '+w).trim().length>max&&c){L.push(c);c=w;} else c=(c+' '+w).trim(); } if(c)L.push(c); return L; }
function taille(n){ const f=n.forme; if(f==='cercle')return{w:96,h:96}; if(f==='acteur')return{w:90,h:110}; if(f==='init')return{w:24,h:24};
  const L=lignes(n.txt,f==='exig'?24:18); const w=Math.max(130,Math.min(240,Math.max(...L.map(l=>l.length))*8.2+28));
  if(f==='exig')return{w:Math.max(200,w),h:44+L.length*17}; if(f==='test')return{w:w+50,h:70+L.length*8}; if(f==='cu')return{w:w+30,h:56+(L.length-1)*16};
  return{w,h:Math.max(46,24+L.length*17)}; }
function bord(n,p,tx,ty){ /* point du contour vers (tx,ty) */ const s=taille(n),dx=tx-p.x,dy=ty-p.y,d=Math.hypot(dx,dy)||1;
  if(n.forme==='cercle'||n.forme==='init')return{x:p.x+dx/d*s.w/2,y:p.y+dy/d*s.h/2};
  if(n.forme==='cu'){ const a=s.w/2,b=s.h/2,k=1/Math.sqrt((dx*dx)/(a*a)+(dy*dy)/(b*b)); return{x:p.x+dx*k,y:p.y+dy*k}; }
  const k=Math.min(Math.abs((s.w/2)/(dx||1e-9)),Math.abs((s.h/2)/(dy||1e-9))); return{x:p.x+dx*k,y:p.y+dy*k}; }
function dessinerNoeud(g,n,sel,etat){ const s=taille(n),x=-s.w/2,y=-s.h/2,f=n.forme;
  const col=etat==='ko'?'#dc2626':etat==='ok'?'#16a34a':sel?'#4f46e5':(n.coul||'#1e3a8a'), fond=etat==='ko'?'#fef2f2':etat==='ok'?'#f0fdf4':'#fff', lw=sel?3.5:2.2;
  const txt=(L,y0,sz=14,w=700)=>L.forEach((l,i)=>{ const t=el('text',{x:0,y:y0+i*17,'text-anchor':'middle','font-size':sz,'font-weight':w,fill:'#0f172a','font-family':'system-ui,sans-serif'},g); t.textContent=l; });
  if(f==='cercle'){ el('circle',{r:s.w/2,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,11); txt(L,5-(L.length-1)*8.5,13); }
  else if(f==='init'){ el('circle',{r:12,fill:'#0f172a'},g); }
  else if(f==='acteur'){ el('rect',{x,y,width:s.w,height:s.h,fill:'transparent'},g); const c=sel?'#4f46e5':'#0f172a'; el('circle',{cx:0,cy:-38,r:11,fill:'#fff',stroke:c,'stroke-width':2.4},g); el('path',{d:'M0 -27 V6 M-20 -14 H20 M0 6 L-16 30 M0 6 L16 30',stroke:c,'stroke-width':2.4,fill:'none'},g); txt(lignes(n.txt,14),48,13); }
  else if(f==='cu'){ el('ellipse',{rx:s.w/2,ry:s.h/2,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,18); txt(L,5-(L.length-1)*8.5,13); }
  else if(f==='test'){ el('path',{d:`M0 ${y} L${s.w/2} 0 L0 ${-y} L${-s.w/2} 0 Z`,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,16); txt(L,5-(L.length-1)*8.5,13); }
  else if(f==='debut'){ el('rect',{x,y,width:s.w,height:s.h,rx:s.h/2,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,18); txt(L,5-(L.length-1)*8.5); }
  else if(f==='es'){ el('path',{d:`M${x+16} ${y} H${-x} L${-x-16} ${-y} H${x} Z`,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,18); txt(L,5-(L.length-1)*8.5); }
  else if(f==='etat'){ el('rect',{x,y,width:s.w,height:s.h,rx:14,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,18); txt(L,5-(L.length-1)*8.5); }
  else if(f==='exig'){ el('rect',{x,y,width:s.w,height:s.h,fill:fond,stroke:col,'stroke-width':lw},g); const t=el('text',{x:0,y:y+15,'text-anchor':'middle','font-size':11,fill:'#475569','font-style':'italic','font-family':'system-ui,sans-serif'},g); t.textContent='«requirement» '+(n.num||''); txt([n.titre||''],y+31,13,800); txt(lignes(n.txt,24),y+50,12,500); }
  else if(f==='bloc'||f==='part'){ el('rect',{x,y,width:s.w,height:s.h,fill:fond,stroke:col,'stroke-width':lw},g); if(f==='bloc'){ const t=el('text',{x:0,y:y+14,'text-anchor':'middle','font-size':10,fill:'#475569','font-style':'italic','font-family':'system-ui,sans-serif'},g); t.textContent='«block»'; } const L=lignes(n.txt,18); txt(L,(f==='bloc'?9:5)-(L.length-1)*8.5,13); }
  else { el('rect',{x,y,width:s.w,height:s.h,rx:4,fill:fond,stroke:col,'stroke-width':lw},g); const L=lignes(n.txt,18); txt(L,5-(L.length-1)*8.5); }
}

/* ---------- mode « séquence » : lignes de vie + messages dans l'ordre ---------- */
function popup(ev,titre,groupes,fini){ const box=document.createElement('div'); box.className='atl-types'; let choix={};
  groupes.forEach((g,gi)=>{ const b=document.createElement('b'); b.textContent=g.titre; box.appendChild(b);
    g.items.forEach(it=>{ const bt=document.createElement('button'); bt.type='button'; bt.textContent=it.lab; bt.onclick=()=>{ choix[gi]=it.k; [...bt.parentNode.querySelectorAll('button')].filter(x=>x.dataset.g==gi).forEach(x=>x.style.background=''); bt.style.background='#c7d2fe';
      if(Object.keys(choix).length===groupes.length){ box.remove(); fini(groupes.map((g,i)=>choix[i])); } }; bt.dataset.g=gi; box.appendChild(bt); }); });
  const an=document.createElement('button'); an.type='button'; an.textContent='Annuler'; an.style.background='#f1f5f9'; an.onclick=()=>box.remove(); box.appendChild(an);
  document.body.appendChild(box); const r=box.getBoundingClientRect(); box.style.left=Math.max(8,Math.min(window.innerWidth-r.width-8,ev.clientX-r.width/2))+window.scrollX+'px'; box.style.top=Math.max(8,Math.min(window.innerHeight-r.height-8,ev.clientY+10))+window.scrollY+'px';
  setTimeout(()=>document.addEventListener('pointerdown',function f(e){ if(!box.contains(e.target)){ box.remove(); document.removeEventListener('pointerdown',f,true);} },true),0); }
function monterSeq(H0,hote,cfg,siReussi){
  const CLE='atelier:'+(cfg.cle||hote), N={}; cfg.vies.forEach(n=>N[n.id]=n); const T={}; cfg.types.forEach(t=>T[t.k]=t); const LB={}; cfg.messages.forEach(m=>LB[m.k]=m.lab);
  let E={vies:[],msgs:[],reussi:false}; try{ const s=JSON.parse(localStorage.getItem(CLE)); if(s&&s.vies) E=s; }catch(e){}
  const sauver=()=>{ try{ localStorage.setItem(CLE,JSON.stringify(E)); }catch(e){} };
  let sel=null, selM=-1, marques=null; const HS=Math.max(H, 150+ (cfg.attendu.msgs.length+2)*50);
  H0.innerHTML=`<div class="atl"><div class="atl-haut"><b style="font-size:13px;color:#334155">Lignes de vie :</b><div class="atl-pal"></div></div><svg viewBox="0 0 ${W} ${HS}"></svg>
   <div class="atl-bas"><button class="atl-ok">Vérifier mon diagramme</button><button class="atl-sup" hidden>Supprimer la sélection</button><button class="atl-raz">Tout effacer</button><span class="atl-msg"></span></div></div>`;
  const R=H0.querySelector('.atl'), pal=R.querySelector('.atl-pal'), sv=R.querySelector('svg'), msg=R.querySelector('.atl-msg'), bSup=R.querySelector('.atl-sup');
  const aide='Pose les lignes de vie utiles. Puis clique l’émetteur, puis le récepteur : le message s’ajoute en bas.';
  const message=(t,k)=>{ msg.textContent=t; msg.className='atl-msg'+(k?' atl-'+(k==='ok'?'bien':'mal'):''); }; message(aide);
  const defs=el('defs',{},sv);
  [['p','#0f172a'],['pr','#dc2626'],['pv','#16a34a'],['ps','#4f46e5']].forEach(([id,c])=>{ const m=el('marker',{id:hote+'s'+id,viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:9,markerHeight:9,orient:'auto'},defs); el('path',{d:'M0 0 L10 5 L0 10 z',fill:c},m);
    const o=el('marker',{id:hote+'o'+id,viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:10,markerHeight:10,orient:'auto'},defs); el('path',{d:'M0 0 L10 5 L0 10',fill:'none',stroke:c,'stroke-width':1.6},o); });
  const X=i=>{ const n=E.vies.length; return W*(i+0.5)/n; };
  function palette(){ pal.innerHTML=''; cfg.vies.forEach(n=>{ const b=document.createElement('button'); b.type='button'; b.textContent=n.txt; b.disabled=E.vies.includes(n.id); b.onclick=()=>{ if(E.vies.length>=5){ message('Cinq lignes de vie au maximum.','ko'); return; } E.vies.push(n.id); marques=null; sauver(); palette(); rendu(); }; pal.appendChild(b); }); }
  function rendu(){ [...sv.childNodes].forEach(c=>{ if(c!==defs) c.remove(); });
    E.vies.forEach((id,i)=>{ const x=X(i), n=N[id], mk=marques?marques.vies[id]:null, col=mk==='ko'?'#dc2626':mk==='ok'?'#16a34a':sel===id?'#4f46e5':'#1e3a8a';
      const g=el('g',{style:'cursor:pointer'},sv); const w=Math.min(170,W/E.vies.length-16);
      el('rect',{x:x-w/2,y:18,width:w,height:50,rx:6,fill:mk==='ko'?'#fef2f2':'#fff',stroke:col,'stroke-width':sel===id?3.5:2.2},g);
      const L=lignes(n.txt,16); L.forEach((l,k)=>{ const t=el('text',{x,y:47-(L.length-1)*8+k*16,'text-anchor':'middle','font-size':13,'font-weight':800,fill:'#0f172a','font-family':'system-ui,sans-serif'},g); t.textContent=l; });
      el('line',{x1:x,y1:68,x2:x,y2:HS-14,stroke:col,'stroke-width':1.8,'stroke-dasharray':'7 6'},g);
      el('rect',{x:x-26,y:68,width:52,height:HS-82,fill:'transparent'},g);
      g.addEventListener('click',ev=>{ ev.stopPropagation(); selM=-1;
        if(sel&&sel!==id){ const a=sel; sel=null; rendu(); popup(ev,'',[{titre:'Message',items:cfg.messages},{titre:'Type de message',items:cfg.types}],([lab,ty])=>{ E.msgs.push([a,id,lab,ty]); marques=null; sauver(); rendu(); }); }
        else { sel=sel===id?null:id; bSup.hidden=!sel; rendu(); if(sel) message('Émetteur choisi : clique maintenant le récepteur.'); } }); });
    E.msgs.forEach((m,i)=>{ const ia=E.vies.indexOf(m[0]), ib=E.vies.indexOf(m[1]); if(ia<0||ib<0) return; const y=112+i*50, x1=X(ia), x2=X(ib), d=x2>x1?1:-1;
      const mk=marques?marques.msgs[i]:null, col=mk==='ko'?'#dc2626':mk==='ok'?'#16a34a':i===selM?'#4f46e5':'#0f172a', suf=mk==='ko'?'pr':mk==='ok'?'pv':i===selM?'ps':'p', t=T[m[3]]||{};
      const g=el('g',{style:'cursor:pointer'},sv);
      el('line',{x1,y1:y,x2,y2:y,stroke:'transparent','stroke-width':18},g);
      el('line',{x1:x1+d*4,y1:y,x2:x2-d*4,y2:y,stroke:col,'stroke-width':2.4,'stroke-dasharray':t.trait==='tirets'?'8 6':'none','marker-end':`url(#${hote}${t.bout==='ouverte'?'o':'s'}${suf})`},g);
      const tx=el('text',{x:(x1+x2)/2,y:y-8,'text-anchor':'middle','font-size':13,'font-weight':700,fill:col,'font-family':'system-ui,sans-serif'},g); tx.textContent=(i+1)+'. '+(LB[m[2]]||m[2]);
      g.addEventListener('click',ev=>{ ev.stopPropagation(); selM=i; sel=null; bSup.hidden=false; rendu(); }); });
  }
  sv.addEventListener('click',()=>{ sel=null; selM=-1; bSup.hidden=true; rendu(); });
  bSup.onclick=()=>{ if(selM>=0){ E.msgs.splice(selM,1); selM=-1; } else if(sel){ E.vies=E.vies.filter(v=>v!==sel); E.msgs=E.msgs.filter(m=>m[0]!==sel&&m[1]!==sel); sel=null; } bSup.hidden=true; marques=null; sauver(); palette(); rendu(); };
  R.querySelector('.atl-raz').onclick=()=>{ E={vies:[],msgs:[],reussi:false}; sel=null; selM=-1; marques=null; sauver(); palette(); rendu(); message(aide); };
  R.querySelector('.atl-ok').onclick=()=>{ const A=cfg.attendu, utiles=new Set(A.vies); const mq={vies:{},msgs:[]};
    let intrus=0; E.vies.forEach(v=>{ mq.vies[v]=utiles.has(v)?'ok':'ko'; if(!utiles.has(v)) intrus++; }); const manq=A.vies.filter(v=>!E.vies.includes(v)).length;
    let bons=0, premierFaux=-1; E.msgs.forEach((m,i)=>{ const a=A.msgs[i], ok=a&&a.every((v,k)=>v===m[k]); mq.msgs[i]=ok?'ok':'ko'; if(ok&&premierFaux<0) bons++; else if(premierFaux<0) premierFaux=i; });
    marques=mq; rendu();
    if(!intrus&&!manq&&bons===A.msgs.length&&E.msgs.length===A.msgs.length){ E.reussi=true; sauver(); message(cfg.bravo||'Bravo : ton diagramme de séquence est complet et juste !','ok'); if(siReussi) siReussi(); return; }
    const d=[]; if(manq) d.push(manq+' ligne'+(manq>1?'s':'')+' de vie manquante'+(manq>1?'s':'')); if(intrus) d.push(intrus+' intrus à retirer');
    if(premierFaux>=0){ const a=A.msgs[premierFaux], m=E.msgs[premierFaux]; let p='le message '+(premierFaux+1)+' est faux';
      if(a){ if(a[2]!==m[2]) p+=' (ce n’est pas le bon message à cet endroit)'; else if(a[0]!==m[0]||a[1]!==m[1]) p+=' (émetteur ou récepteur)'; else p+=' (type de flèche)'; } else p='message '+(premierFaux+1)+' en trop'; d.push(p); }
    else if(E.msgs.length<A.msgs.length) d.push((A.msgs.length-E.msgs.length)+' message'+(A.msgs.length-E.msgs.length>1?'s':'')+' à ajouter à la suite');
    message('Pas encore : '+d.join(', ')+'.','ko'); };
  palette(); rendu(); if(E.reussi){ message(cfg.bravo||'Diagramme déjà réussi.','ok'); if(siReussi) siReussi(); }
}
/* ---------- mode « programme » : instructions dans l'ordre, blocs imbriqués ---------- */
const CSS_PROG=`.atl .atl-prog{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:12px}
@media(max-width:760px){.atl .atl-prog{grid-template-columns:1fr}}
.atl .atl-code{background:#fff;border:1.5px dashed #cbd5e1;border-radius:12px;padding:10px;min-height:260px}
.atl .atl-code .ln{display:flex;align-items:center;gap:6px;margin:3px 0;cursor:pointer}
.atl .atl-code .num{width:22px;text-align:right;font-size:11px;color:#94a3b8;font-weight:700;flex:none}
.atl .atl-code .bk{padding:6px 11px;border-radius:8px;color:#fff;font-weight:800;font-size:13.5px;border:2.5px solid transparent;box-shadow:0 2px 0 #0002}
.atl .atl-code .ln.sel .bk{border-color:#0f172a}
.atl .atl-code .ln.ok .bk{outline:3px solid #16a34a;outline-offset:1px}.atl .atl-code .ln.ko .bk{outline:3px solid #dc2626;outline-offset:1px}
.atl .atl-code .vide{color:#94a3b8;font-weight:700;padding:30px 6px;text-align:center}
.atl .atl-blocs{display:flex;flex-direction:column;gap:6px}
.atl .atl-blocs button{font:inherit;font-weight:800;font-size:13.5px;color:#fff;border:0;border-radius:8px;padding:7px 11px;text-align:left;cursor:pointer;box-shadow:0 2px 0 #0002}
.atl .atl-blocs button:hover{filter:brightness(1.1)}
.atl .atl-outils{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.atl .atl-outils button{font:inherit;font-weight:800;font-size:13px;border-radius:9px;padding:6px 11px;cursor:pointer;border:1.5px solid #94a3b8;background:#fff;color:#0f172a}`;
let cssProg=false;
const COUL={ins:'#4f46e5',ouvre:'#d97706',milieu:'#d97706',ferme:'#d97706',evt:'#0e7490',var:'#db2777',fin:'#475569'};
function monterProg(H0,hote,cfg,siReussi){
  if(!cssProg){ const st=document.createElement('style'); st.textContent=CSS_PROG; document.head.appendChild(st); cssProg=true; }
  const CLE='atelier:'+(cfg.cle||hote), B={}; cfg.blocs.forEach(b=>B[b.k]=b);
  let E={lignes:[],reussi:false}; try{ const s=JSON.parse(localStorage.getItem(CLE)); if(s&&s.lignes) E=s; }catch(e){}
  const sauver=()=>{ try{ localStorage.setItem(CLE,JSON.stringify(E)); }catch(e){} };
  let sel=-1, marques=null;
  const aide=cfg.aide||'Clique les blocs à droite pour écrire le programme. Un bloc s’ajoute sous la ligne sélectionnée.';
  H0.innerHTML=`<div class="atl"><div class="atl-prog"><div><div class="atl-code"></div><div class="atl-outils"><button data-a="haut">Monter</button><button data-a="bas">Descendre</button><button data-a="sup">Supprimer la ligne</button></div></div>
   <div><b style="font-size:13px;color:#334155">${cfg.titreBlocs||'Blocs disponibles'}</b><div class="atl-blocs" style="margin-top:6px"></div></div></div>
   <div class="atl-bas"><button class="atl-ok">Vérifier mon programme</button><button class="atl-raz">Tout effacer</button><span class="atl-msg"></span></div></div>`;
  const R=H0.querySelector('.atl'), code=R.querySelector('.atl-code'), pal=R.querySelector('.atl-blocs'), msg=R.querySelector('.atl-msg');
  const message=(t,k)=>{ msg.textContent=t; msg.className='atl-msg'+(k?' atl-'+(k==='ok'?'bien':'mal'):''); }; message(aide);
  cfg.blocs.forEach(b=>{ const bt=document.createElement('button'); bt.type='button'; bt.textContent=b.txt; bt.style.background=b.coul||COUL[b.type||'ins']; bt.onclick=()=>{ E.lignes.splice(sel+1,0,b.k); sel=sel+1; marques=null; sauver(); rendu(); }; pal.appendChild(bt); });
  function rendu(){ code.innerHTML=''; if(!E.lignes.length){ code.innerHTML='<div class="vide">Ton programme est vide : clique un bloc.</div>'; return; }
    let d=0; E.lignes.forEach((k,i)=>{ const b=B[k]||{txt:k}; const t=b.type||'ins'; if(t==='ferme'||t==='milieu') d=Math.max(0,d-1);
      const ln=document.createElement('div'); ln.className='ln'+(i===sel?' sel':'')+(marques&&marques[i]?' '+marques[i]:'');
      ln.innerHTML='<span class="num">'+(i+1)+'</span>'; ln.style.paddingLeft=(d*26)+'px'; const bk=document.createElement('span'); bk.className='bk'; bk.textContent=b.txt; bk.style.background=b.coul||COUL[t]; ln.appendChild(bk);
      ln.onclick=()=>{ sel=sel===i?-1:i; rendu(); }; code.appendChild(ln); if(t==='ouvre'||t==='milieu') d++; }); }
  R.querySelector('.atl-outils').onclick=e=>{ const a=e.target.dataset&&e.target.dataset.a; if(!a||sel<0) return; const L=E.lignes;
    if(a==='haut'&&sel>0){ [L[sel-1],L[sel]]=[L[sel],L[sel-1]]; sel--; } else if(a==='bas'&&sel<L.length-1){ [L[sel+1],L[sel]]=[L[sel],L[sel+1]]; sel++; } else if(a==='sup'){ L.splice(sel,1); sel=Math.min(sel,L.length-1); }
    marques=null; sauver(); rendu(); };
  R.querySelector('.atl-raz').onclick=()=>{ E={lignes:[],reussi:false}; sel=-1; marques=null; sauver(); rendu(); message(aide); };
  R.querySelector('.atl-ok').onclick=()=>{ const alts=[cfg.attendu.prog].concat(cfg.attendu.alts||[]); let meil=null, best=-1;
    alts.forEach(a=>{ let k=0; while(k<a.length&&k<E.lignes.length&&a[k]===E.lignes[k]) k++; if(k>best){ best=k; meil=a; } });
    const ok=meil.length===E.lignes.length&&best===meil.length; marques=E.lignes.map((x,i)=>i<best?'ok':i===best?'ko':''); rendu();
    if(ok){ E.reussi=true; sauver(); message(cfg.bravo||'Bravo : ton programme est complet et juste !','ok'); if(siReussi) siReussi(); return; }
    const intrus=E.lignes.filter(k=>B[k]&&B[k].intrus).length;
    let t=best+' ligne'+(best>1?'s':'')+' juste'+(best>1?'s':'')+' depuis le début.';
    if(best<E.lignes.length) t+=' La ligne '+(best+1)+' ne va pas.'; else t+=' Il manque la suite du programme.';
    if(intrus) t+=' Attention : un bloc utilisé ne sert pas ici.'; message(t,'ko'); };
  rendu(); if(E.reussi){ message(cfg.bravo||'Programme déjà réussi.','ok'); if(siReussi) siReussi(); }
}
window.ATELIER={ monter(hote,cfg,siReussi){
  const H0=document.getElementById(hote); if(!H0) return;
  if(!cssMis){ const st=document.createElement('style'); st.textContent=CSS; document.head.appendChild(st); cssMis=true; }
  if(cfg.mode==='seq') return monterSeq(H0,hote,cfg,siReussi);
  if(cfg.mode==='prog') return monterProg(H0,hote,cfg,siReussi);
  const CLE='atelier:'+(cfg.cle||hote), N={}; cfg.noeuds.forEach(n=>N[n.id]=n);
  const T={}; cfg.types.forEach(t=>T[t.k]=t);
  let E={pos:{},liens:[],reussi:false}; try{ const s=JSON.parse(localStorage.getItem(CLE)); if(s&&s.pos) E=s; }catch(e){}
  const sauver=()=>{ try{ localStorage.setItem(CLE,JSON.stringify(E)); }catch(e){} };
  let sel=null, selLien=-1, marques=null;
  H0.innerHTML=`<div class="atl"><div class="atl-haut"><b style="font-size:13px;color:#334155">Éléments :</b><div class="atl-pal"></div></div><svg viewBox="0 0 ${W} ${H}"></svg>
   <div class="atl-bas"><button class="atl-ok">Vérifier mon diagramme</button><button class="atl-sup" hidden>Supprimer la sélection</button><button class="atl-raz">Tout effacer</button><span class="atl-msg">${cfg.aide||'Clique un élément pour le poser. Glisse pour le déplacer. Clique un élément puis un autre pour les relier.'}</span></div></div>`;
  const R=H0.querySelector('.atl'), pal=R.querySelector('.atl-pal'), sv=R.querySelector('svg'), msg=R.querySelector('.atl-msg'), bSup=R.querySelector('.atl-sup');
  const defs=el('defs',{},sv);
  [['','#0f172a'],['k','#dc2626'],['v','#16a34a'],['s','#4f46e5']].forEach(([suf,c])=>{ const m=el('marker',{id:hote+'fl'+suf,viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:9,markerHeight:9,orient:'auto'},defs); el('path',{d:'M0 0 L10 5 L0 10 z',fill:c},m);
    const o=el('marker',{id:hote+'ouv'+suf,viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:10,markerHeight:10,orient:'auto'},defs); el('path',{d:'M0 0 L10 5 L0 10',fill:'none',stroke:c,'stroke-width':1.6},o); });
  const gl=el('g',{},sv), gn=el('g',{},sv);
  function message(t,k){ msg.textContent=t; msg.className='atl-msg'+(k?' atl-'+(k==='ok'?'bien':'mal'):''); }
  function palette(){ pal.innerHTML=''; cfg.noeuds.forEach(n=>{ const b=document.createElement('button'); b.type='button'; b.textContent=(n.titre?n.titre+' : ':'')+(n.forme==='init'?'état initial':n.txt); b.disabled=!!E.pos[n.id];
    b.onclick=()=>{ const k=Object.keys(E.pos).length; E.pos[n.id]={x:130+(k%4)*230,y:90+Math.floor(k/4)*150%(H-120)}; marques=null; sauver(); palette(); rendu(); }; pal.appendChild(b); }); }
  function pt(ev){ const r=sv.getBoundingClientRect(); return {x:(ev.clientX-r.left)*W/r.width,y:(ev.clientY-r.top)*H/r.height}; }
  function choixType(a,b,ev){ const box=document.createElement('div'); box.className='atl-types'; box.innerHTML='<b>Type de lien</b>';
    cfg.types.forEach(t=>{ const bt=document.createElement('button'); bt.type='button'; bt.textContent=t.lab; bt.onclick=()=>{ E.liens=E.liens.filter(l=>!(l[2]===t.k&&((l[0]===a&&l[1]===b)||(l[0]===b&&l[1]===a)))); if(!cfg.multi) E.liens=E.liens.filter(l=>!((l[0]===a&&l[1]===b)||(l[0]===b&&l[1]===a))); E.liens.push([a,b,t.k]); box.remove(); marques=null; sauver(); rendu(); }; box.appendChild(bt); });
    const an=document.createElement('button'); an.type='button'; an.textContent='Annuler'; an.style.background='#f1f5f9'; an.onclick=()=>box.remove(); box.appendChild(an);
    document.body.appendChild(box); const r=box.getBoundingClientRect(); box.style.left=Math.min(window.innerWidth-r.width-8,ev.clientX+window.scrollX+8)+'px'; box.style.top=(ev.clientY+window.scrollY+8)+'px';
    setTimeout(()=>document.addEventListener('pointerdown',function f(e){ if(!box.contains(e.target)){ box.remove(); document.removeEventListener('pointerdown',f,true);} },true),0); }
  function rendu(){ dessinerLiens(); dessinerNoeuds(); }
  function dessinerLiens(){ gl.innerHTML='';
    E.liens.forEach((l,i)=>{ const A=N[l[0]],B=N[l[1]],pa=E.pos[l[0]],pb=E.pos[l[1]]; if(!A||!B||!pa||!pb) return; const t=T[l[2]]||{lab:l[2]};
      const grp=E.liens.filter(m=>(m[0]===l[0]&&m[1]===l[1])||(m[0]===l[1]&&m[1]===l[0])), gi=grp.indexOf(l), dec=(gi-(grp.length-1)/2)*30;
      const ux=pb.x-pa.x, uy=pb.y-pa.y, un=Math.hypot(ux,uy)||1, sg=(l[0]<l[1])?1:-1, ox=-uy/un*dec*sg, oy=ux/un*dec*sg;
      const q1=bord(A,pa,pb.x+ox,pb.y+oy), q2=bord(B,pb,pa.x+ox,pa.y+oy), p1={x:q1.x+ox*(dec?0.6:0),y:q1.y+oy*(dec?0.6:0)}, p2={x:q2.x+ox*(dec?0.6:0),y:q2.y+oy*(dec?0.6:0)}, mk=marques?marques.liens[i]:null, col=mk==='ko'?'#dc2626':mk==='ok'?'#16a34a':i===selLien?'#4f46e5':'#0f172a';
      const g=el('g',{style:'cursor:pointer'},gl);
      el('line',{x1:p1.x,y1:p1.y,x2:p2.x,y2:p2.y,stroke:'transparent','stroke-width':16},g);
      const ln=el('line',{x1:p1.x,y1:p1.y,x2:p2.x,y2:p2.y,stroke:col,'stroke-width':i===selLien?3.5:2.4,'stroke-dasharray':t.trait==='tirets'?'8 6':'none'},g);
      const suf=mk==='ko'?'k':mk==='ok'?'v':i===selLien?'s':'';
      if(t.bout==='fleche') ln.setAttribute('marker-end',`url(#${hote}fl${suf})`); else if(t.bout==='ouverte') ln.setAttribute('marker-end',`url(#${hote}ouv${suf})`);
      const ang=Math.atan2(p2.y-p1.y,p2.x-p1.x);
      if(t.bout==='losange'){ const q=(d)=>[p1.x+Math.cos(ang)*d,p1.y+Math.sin(ang)*d], n=[-Math.sin(ang)*7,Math.cos(ang)*7], a1=q(0),m=q(11),z=q(22); el('path',{d:`M${a1[0]} ${a1[1]} L${m[0]+n[0]} ${m[1]+n[1]} L${z[0]} ${z[1]} L${m[0]-n[0]} ${m[1]-n[1]} Z`,fill:col},g); }
      if(t.bout==='contient'){ const cx=p1.x+Math.cos(ang)*9, cy=p1.y+Math.sin(ang)*9; el('circle',{cx,cy,r:9,fill:'#fff',stroke:col,'stroke-width':2},g); el('path',{d:`M${cx-6} ${cy} H${cx+6} M${cx} ${cy-6} V${cy+6}`,stroke:col,'stroke-width':2},g); }
      if(t.etiquette!==false){ const mx=(p1.x+p2.x)/2, my=(p1.y+p2.y)/2, s=t.lab; const w=s.length*7.2+14; el('rect',{x:mx-w/2,y:my-11,width:w,height:22,rx:11,fill:'#fff',stroke:col,'stroke-width':1.5},g); const tx=el('text',{x:mx,y:my+4.5,'text-anchor':'middle','font-size':12,'font-weight':800,fill:col,'font-family':'system-ui,sans-serif'},g); tx.textContent=s; }
      g.addEventListener('pointerdown',e=>{ e.stopPropagation(); selLien=i; sel=null; bSup.hidden=false; rendu(); }); });
  }
  function dessinerNoeuds(){ gn.innerHTML='';
    Object.keys(E.pos).forEach(id=>{ const n=N[id]; if(!n) return; const p=E.pos[id], g=el('g',{transform:`translate(${p.x},${p.y})`,style:'cursor:grab'},gn); dessinerNoeud(g,n,sel===id,marques?marques.noeuds[id]:null);
      let drag=null;
      g.addEventListener('pointerdown',e=>{ e.stopPropagation(); const q=pt(e); drag={dx:q.x-p.x,dy:q.y-p.y,bouge:false}; g.setPointerCapture(e.pointerId); });
      g.addEventListener('pointermove',e=>{ if(!drag) return; const q=pt(e); const nx=Math.max(40,Math.min(W-40,q.x-drag.dx)), ny=Math.max(30,Math.min(H-30,q.y-drag.dy)); if(Math.hypot(nx-p.x,ny-p.y)>3) drag.bouge=true; if(drag.bouge){ p.x=nx; p.y=ny; g.setAttribute('transform',`translate(${p.x},${p.y})`); dessinerLiens(); } });
      g.addEventListener('pointerup',e=>{ if(!drag) return; const b=drag.bouge; drag=null; if(b){ sauver(); rendu(); return; }
        if(sel&&sel!==id){ const a=sel; sel=null; choixType(a,id,e); rendu(); } else { sel=sel===id?null:id; selLien=-1; bSup.hidden=!sel; rendu(); } }); });
  }
  sv.addEventListener('pointerdown',()=>{ sel=null; selLien=-1; bSup.hidden=true; rendu(); });
  bSup.onclick=()=>{ if(selLien>=0){ E.liens.splice(selLien,1); selLien=-1; } else if(sel){ delete E.pos[sel]; E.liens=E.liens.filter(l=>l[0]!==sel&&l[1]!==sel); sel=null; } bSup.hidden=true; marques=null; sauver(); palette(); rendu(); };
  R.querySelector('.atl-raz').onclick=()=>{ E={pos:{},liens:[],reussi:false}; sel=null; selLien=-1; marques=null; sauver(); palette(); rendu(); message(cfg.aide||'Tout est effacé : recommence.'); };
  R.querySelector('.atl-ok').onclick=()=>{
    const att=cfg.attendu.liens, utiles=new Set(); att.forEach(l=>{ utiles.add(l[0]); utiles.add(l[1]); }); (cfg.attendu.noeuds||[]).forEach(n=>utiles.add(n));
    const meme=(l,a)=>l[2]===a[2]&&((l[0]===a[0]&&l[1]===a[1])||(!(T[a[2]]||{}).oriente&&l[0]===a[1]&&l[1]===a[0]));
    const mq={noeuds:{},liens:[]}; let intrus=0, manquants=0, faux=0, inverse=0, typeFaux=0;
    Object.keys(E.pos).forEach(id=>{ const u=utiles.has(id); mq.noeuds[id]=u?'ok':'ko'; if(!u) intrus++; });
    utiles.forEach(id=>{ if(!E.pos[id]) manquants++; });
    E.liens.forEach((l,i)=>{ const ok=att.some(a=>meme(l,a)); mq.liens[i]=ok?'ok':'ko'; if(!ok){ faux++; if(att.some(a=>a[2]===l[2]&&a[0]===l[1]&&a[1]===l[0])) inverse++; else if(att.some(a=>(a[0]===l[0]&&a[1]===l[1])||(a[0]===l[1]&&a[1]===l[0]))) typeFaux++; } });
    const trouves=att.filter(a=>E.liens.some(l=>meme(l,a))).length;
    marques=mq; rendu();
    if(!intrus&&!manquants&&!faux&&trouves===att.length){ E.reussi=true; sauver(); message(cfg.bravo||'Bravo : ton diagramme est complet et juste !','ok'); if(siReussi) siReussi(); return; }
    const d=[]; if(manquants) d.push(manquants+' élément'+(manquants>1?'s':'')+' manquant'+(manquants>1?'s':'')); if(intrus) d.push(intrus+' intrus (en rouge) à retirer');
    if(trouves<att.length) d.push((att.length-trouves)+' lien'+(att.length-trouves>1?'s':'')+' à trouver'); if(typeFaux) d.push(typeFaux+' lien'+(typeFaux>1?'s':'')+' du mauvais type'); if(inverse) d.push(inverse+' flèche'+(inverse>1?'s':'')+' dans le mauvais sens'); if(faux-typeFaux-inverse>0) d.push((faux-typeFaux-inverse)+' lien'+(faux-typeFaux-inverse>1?'s':'')+' en trop');
    message('Pas encore : '+d.join(', ')+'.','ko'); };
  palette(); rendu(); if(E.reussi){ message(cfg.bravo||'Diagramme déjà réussi.','ok'); if(siReussi) siReussi(); }
}};
})();
