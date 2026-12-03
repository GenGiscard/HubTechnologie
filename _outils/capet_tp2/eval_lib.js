/* ===== Évaluations de mécanique SI : activités chiffrées et QCM, schémas tracés par T2 ===== */
const EVM=(function(){
 const fr=v=>String(v).replace('.',',');
 const num=s=>parseFloat(String(s).replace(/\s/g,'').replace(',','.'));
 const arr=(v,d=2)=>{ const r=Math.round(v*Math.pow(10,d))/Math.pow(10,d); return fr(r).replace(/\B(?=(\d{3})+(?!\d))/g,' '); };
 function figure(zone,f){ if(!f) return; const H=f.H||500; const cv=el('canvas',{style:'width:100%;height:auto;display:block;border:1px solid #e2e8f0;border-radius:14px;background:#fff;margin:4px 0 12px'},zone);
  const c=K.canvas(cv,960,H); try{ T2.modeEval(true); if(f.avant) f.avant(); T2[f.fn](c,f.ph,1,f.T??2); } finally { T2.modeEval(false); if(f.apres) f.apres(); } }
 function donnees(zone,L){ if(!L||!L.length) return; const d=el('div',{style:'display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px'},zone);
  L.forEach(t=>{ const s=el('span',{style:'background:#eef2ff;border:1px solid #c7d2fe;color:#312e81;border-radius:999px;padding:5px 11px;font-weight:700;font-size:14px'},d); s.innerHTML=t; }); }
 /* cfg : {titre,max,consigne,fig,donnees,champs:[{lab,rep,u,tol,pts}],qcm:[{q,c:[...],r,pts}],corr} */
 function act(cfg){ return { titre:cfg.titre, icone:'', max:cfg.max, consigne:cfg.consigne,
  render(zone,done){
   const cs=document.getElementById('consigneAct'); if(cs) cs.innerHTML=cfg.consigne;
   figure(zone,cfg.fig); donnees(zone,cfg.donnees);
   const items=[];
   (cfg.champs||[]).forEach(ch=>{ const r=el('div',{class:'num-rep',style:'display:flex;align-items:center;gap:10px;margin:8px 0;flex-wrap:wrap'},zone);
    const lb=el('span',{style:'font-weight:800;font-size:15.5px;min-width:230px'},r); lb.innerHTML=ch.lab+' =';
    const inp=el('input',{type:'text',inputmode:'decimal',placeholder:'…','aria-label':ch.lab.replace(/<[^>]+>/g,''),style:'width:150px;font-size:17px;padding:9px 10px;border:2px solid #cbd5e1;border-radius:10px;text-align:center;font-weight:800'},r);
    const u=el('span',{class:'unite',style:'font-weight:700;color:#475569'},r); u.innerHTML=ch.u||'';
    inp.addEventListener('input',maj); items.push({type:'num',ch,inp}); });
   (cfg.qcm||[]).forEach(q=>{ const b=el('div',{style:'margin:12px 0 6px'},zone); const t=el('div',{style:'font-weight:800;font-size:15.5px;margin-bottom:8px'},b); t.innerHTML=q.q;
    const g=el('div',{style:'display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px'},b); const it={type:'qcm',q,choix:-1,btns:[]};
    const ord=q.c.map((_,i)=>i); if(!q.fixe) for(let i=ord.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [ord[i],ord[j]]=[ord[j],ord[i]]; }
    ord.forEach(i=>{ const bt=el('button',{type:'button',class:'choix',style:'text-align:left;padding:11px 13px;border:2px solid #cbd5e1;border-radius:12px;background:#fff;font:inherit;font-weight:700;font-size:15px;cursor:pointer'},g); bt.innerHTML=q.c[i];
     bt.onclick=()=>{ if(it.fige) return; it.choix=i; it.btns.forEach(([x])=>{ x.style.borderColor='#cbd5e1'; x.style.background='#fff'; }); bt.style.borderColor='#1d4ed8'; bt.style.background='#eff6ff'; maj(); }; it.btns.push([bt,i]); });
    items.push(it); });
   const valider=boutonValider(zone,()=>{
    valider.disabled=true; let pts=0; const lignes=[];
    items.forEach(it=>{ if(it.type==='num'){ const v=num(it.inp.value), r=it.ch.rep, tol=it.ch.tol??0.01; const ok=isFinite(v)&&(r===0?Math.abs(v)<=(it.ch.abs??0.001):Math.abs(v-r)<=Math.abs(r)*tol+(it.ch.abs??0)); it.inp.disabled=true;
      if(ok) pts+=it.ch.pts; lignes.push((ok?'✓ ':'✗ ')+it.ch.lab+' = <b>'+arr(r,it.ch.dec??2)+' '+(it.ch.u||'')+'</b>'+(ok?'':' (ta réponse : '+(it.inp.value||'—')+')'));
     } else { it.fige=true; const ok=it.choix===it.q.r; if(ok) pts+=it.q.pts; lignes.push((ok?'✓ ':'✗ ')+it.q.q.replace(/<br>/g,' ')+' <b>'+it.q.c[it.q.r]+'</b>'); } });
    pts=Math.round(pts*100)/100;
    feedback(pts>=cfg.max?'ok':(pts>0?'moyen':'ko'),lignes.join('<br>')+(cfg.corr?'<div style="margin-top:8px;padding-top:8px;border-top:1px dashed #cbd5e1">'+cfg.corr+'</div>':''));
    done(pts); });
   function maj(){ valider.disabled=!items.every(it=>it.type==='num'?it.inp.value.trim()!=='':it.choix>=0); }
  } }; }
 return {act,arr};
})();
