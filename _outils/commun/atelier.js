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
.atl .atl-msg.ok{color:#15803d}.atl .atl-msg.ko{color:#b91c1c}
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
window.ATELIER={ monter(hote,cfg,siReussi){
  const H0=document.getElementById(hote); if(!H0) return;
  if(!cssMis){ const st=document.createElement('style'); st.textContent=CSS; document.head.appendChild(st); cssMis=true; }
  const CLE='atelier:'+(cfg.cle||hote), N={}; cfg.noeuds.forEach(n=>N[n.id]=n);
  const T={}; cfg.types.forEach(t=>T[t.k]=t);
  let E={pos:{},liens:[],reussi:false}; try{ const s=JSON.parse(localStorage.getItem(CLE)); if(s&&s.pos) E=s; }catch(e){}
  const sauver=()=>{ try{ localStorage.setItem(CLE,JSON.stringify(E)); }catch(e){} };
  let sel=null, selLien=-1, marques=null;
  H0.innerHTML=`<div class="atl"><div class="atl-haut"><b style="font-size:13px;color:#334155">Éléments :</b><div class="atl-pal"></div></div><svg viewBox="0 0 ${W} ${H}"></svg>
   <div class="atl-bas"><button class="atl-ok">Vérifier mon diagramme</button><button class="atl-sup" hidden>Supprimer la sélection</button><button class="atl-raz">Tout effacer</button><span class="atl-msg">${cfg.aide||'Clique un élément pour le poser. Glisse pour le déplacer. Clique un élément puis un autre pour les relier.'}</span></div></div>`;
  const R=H0.querySelector('.atl'), pal=R.querySelector('.atl-pal'), sv=R.querySelector('svg'), msg=R.querySelector('.atl-msg'), bSup=R.querySelector('.atl-sup');
  const defs=el('defs',{},sv);
  [['fl','M0 0 L10 5 L0 10 z','#0f172a',1],['ouv','M0 0 L10 5 L0 10','none',0],['flk','M0 0 L10 5 L0 10 z','#dc2626',1],['flv','M0 0 L10 5 L0 10 z','#16a34a',1]].forEach(([id,d,f,pl])=>{ const m=el('marker',{id:hote+id,viewBox:'0 0 10 10',refX:10,refY:5,markerWidth:9,markerHeight:9,orient:'auto-start-reverse'},defs); el('path',{d,fill:f,stroke:id==='ouv'?'#0f172a':f,'stroke-width':pl?0:1.6},m); });
  const gl=el('g',{},sv), gn=el('g',{},sv);
  function message(t,k){ msg.textContent=t; msg.className='atl-msg'+(k?' '+k:''); }
  function palette(){ pal.innerHTML=''; cfg.noeuds.forEach(n=>{ const b=document.createElement('button'); b.type='button'; b.textContent=(n.titre?n.titre+' : ':'')+(n.forme==='init'?'état initial':n.txt); b.disabled=!!E.pos[n.id];
    b.onclick=()=>{ const k=Object.keys(E.pos).length; E.pos[n.id]={x:130+(k%4)*230,y:90+Math.floor(k/4)*150%(H-120)}; marques=null; sauver(); palette(); rendu(); }; pal.appendChild(b); }); }
  function pt(ev){ const r=sv.getBoundingClientRect(); return {x:(ev.clientX-r.left)*W/r.width,y:(ev.clientY-r.top)*H/r.height}; }
  function choixType(a,b,ev){ const box=document.createElement('div'); box.className='atl-types'; box.innerHTML='<b>Type de lien</b>';
    cfg.types.forEach(t=>{ const bt=document.createElement('button'); bt.type='button'; bt.textContent=t.lab; bt.onclick=()=>{ E.liens=E.liens.filter(l=>!((l[0]===a&&l[1]===b)||(l[0]===b&&l[1]===a))); E.liens.push([a,b,t.k]); box.remove(); marques=null; sauver(); rendu(); }; box.appendChild(bt); });
    const an=document.createElement('button'); an.type='button'; an.textContent='Annuler'; an.style.background='#f1f5f9'; an.onclick=()=>box.remove(); box.appendChild(an);
    document.body.appendChild(box); const r=box.getBoundingClientRect(); box.style.left=Math.min(window.innerWidth-r.width-8,ev.clientX+window.scrollX+8)+'px'; box.style.top=(ev.clientY+window.scrollY+8)+'px';
    setTimeout(()=>document.addEventListener('pointerdown',function f(e){ if(!box.contains(e.target)){ box.remove(); document.removeEventListener('pointerdown',f,true);} },true),0); }
  function rendu(){ dessinerLiens(); dessinerNoeuds(); }
  function dessinerLiens(){ gl.innerHTML='';
    E.liens.forEach((l,i)=>{ const A=N[l[0]],B=N[l[1]],pa=E.pos[l[0]],pb=E.pos[l[1]]; if(!A||!B||!pa||!pb) return; const t=T[l[2]]||{lab:l[2]};
      const p1=bord(A,pa,pb.x,pb.y), p2=bord(B,pb,pa.x,pa.y), mk=marques?marques.liens[i]:null, col=mk==='ko'?'#dc2626':mk==='ok'?'#16a34a':i===selLien?'#4f46e5':'#0f172a';
      const g=el('g',{style:'cursor:pointer'},gl);
      el('line',{x1:p1.x,y1:p1.y,x2:p2.x,y2:p2.y,stroke:'transparent','stroke-width':16},g);
      const ln=el('line',{x1:p1.x,y1:p1.y,x2:p2.x,y2:p2.y,stroke:col,'stroke-width':i===selLien?3.5:2.4,'stroke-dasharray':t.trait==='tirets'?'8 6':'none'},g);
      const id=mk==='ko'?'flk':mk==='ok'?'flv':'fl';
      if(t.bout==='fleche') ln.setAttribute('marker-end',`url(#${hote}${id})`); else if(t.bout==='ouverte') ln.setAttribute('marker-end',`url(#${hote}ouv)`);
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
