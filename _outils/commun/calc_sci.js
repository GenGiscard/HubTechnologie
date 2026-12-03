/* Calculatrice scientifique flottante (bouton en bas à droite des TP). Autonome, sans dépendance. */
(function(){
 if(window.__calcSci) return; window.__calcSci=1;
 // l'ancienne calculatrice simple de certains TP est remplacée
 ['calcBtn','calcPan'].forEach(id=>{ const e=document.getElementById(id); if(e) e.remove(); });
 const css=`#csBtn{position:fixed;right:18px;bottom:18px;z-index:2147483000;width:62px;height:62px;border-radius:50%;border:0;background:#0f172a;color:#fff;cursor:pointer;box-shadow:0 8px 22px rgba(15,23,42,.38);display:grid;place-items:center;font:800 9px 'Segoe UI',system-ui,sans-serif;line-height:1.05;padding:0}
#csBtn:hover{background:#1e293b}#csBtn svg{display:block;margin:0 auto 2px}
#csPan{position:fixed;right:18px;bottom:90px;z-index:2147483001;width:318px;background:#f8fafc;border:1px solid #cbd5e1;border-radius:18px;box-shadow:0 18px 40px rgba(15,23,42,.32);padding:10px;display:none;font-family:'Segoe UI',system-ui,sans-serif;user-select:none}
#csPan.on{display:block}
#csPan .tt{display:flex;align-items:center;gap:6px;margin-bottom:7px;cursor:move}
#csPan .tt b{flex:1;font-size:12.5px;color:#334155;letter-spacing:.04em}
#csPan .tt button{border:0;background:#e2e8f0;border-radius:8px;height:24px;padding:0 8px;font:800 11.5px 'Segoe UI',sans-serif;color:#334155;cursor:pointer}
#csPan .tt button.x{width:26px;padding:0;font-size:15px}
#csEcr{background:#0f172a;color:#f8fafc;border-radius:12px;padding:8px 11px;text-align:right;font-family:Consolas,'Courier New',monospace;margin-bottom:8px}
#csEcr .ex{font-size:14px;color:#cbd5e1;min-height:19px;word-break:break-all;white-space:pre-wrap}
#csEcr .va{font-size:25px;font-weight:700;min-height:31px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#csEcr .va.err{color:#fca5a5;font-size:16px}
#csEcr .md{font-size:10.5px;color:#64748b;text-align:left;display:flex;gap:8px}
#csEcr .md span.on{color:#fde047;font-weight:800}
#csGr{display:grid;grid-template-columns:repeat(5,1fr);gap:5px}
#csGr button{border:1px solid #e2e8f0;border-radius:9px;padding:9px 0;font:800 14.5px 'Segoe UI',sans-serif;background:#fff;color:#0f172a;cursor:pointer;min-width:0}
#csGr button:hover{background:#e2e8f0}
#csGr button.f{background:#eef2ff;color:#3730a3;font-size:13px}
#csGr button.o{background:#dbeafe;color:#1e40af}
#csGr button.c{background:#fee2e2;color:#b91c1c}
#csGr button.eq{background:#0f172a;color:#fff}
#csGr button.sh{background:#fef3c7;color:#92400e}
#csGr button.sh.on{background:#f59e0b;color:#fff}
#csPan .aide{font-size:10.5px;color:#64748b;margin-top:6px;text-align:center}
@media print{#csBtn,#csPan{display:none!important}}`;
 const st=document.createElement('style'); st.textContent=css; document.head.appendChild(st);
 const btn=document.createElement('button'); btn.id='csBtn'; btn.type='button'; btn.title='Calculatrice scientifique'; btn.setAttribute('aria-label','Ouvrir la calculatrice scientifique');
 btn.innerHTML='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="2.5" width="16" height="19" rx="2.5"/><path d="M8 6.5h8M8 11h.01M12 11h.01M16 11h.01M8 14.5h.01M12 14.5h.01M16 14.5h.01M8 18h.01M12 18h.01M16 18h.01"/></svg>Calcul';
 const pan=document.createElement('div'); pan.id='csPan';
 // [libellé, insertion, classe, libellé 2nde, insertion 2nde]
 const T=[
  ['2nde','#2nd','sh'],['DEG','#mode','f'],['(','(','f'],[')',')','f'],['⌫','#del','c'],
  ['sin','sin(','f','sin⁻¹','asin('],['cos','cos(','f','cos⁻¹','acos('],['tan','tan(','f','tan⁻¹','atan('],['π','π','f'],['C','#clr','c'],
  ['x²','²','f','x³','³'],['√','√(','f','∛','cbrt('],['xʸ','^','f'],['ln','ln(','f','eˣ','exp('],['log','log(','f','10ˣ','10^'],
  ['7','7'],['8','8'],['9','9'],['÷','÷','o'],['1/x','^(-1)','f'],
  ['4','4'],['5','5'],['6','6'],['×','×','o'],['×10ⁿ','×10^','f'],
  ['1','1'],['2','2'],['3','3'],['−','−','o'],['Rép','Rép','f'],
  ['0','0'],[',',','],['(−)','−','f'],['+','+','o'],['=','#eq','eq']];
 pan.innerHTML=`<div class="tt"><b>CALCULATRICE</b><button type="button" class="hist" title="Rappeler le calcul précédent">↑ calcul</button><button type="button" class="x" title="Fermer">×</button></div>
 <div id="csEcr"><div class="md"><span class="m-sh">2nde</span><span class="m-an on">DEG</span></div><div class="ex"></div><div class="va">0</div></div>
 <div id="csGr">${T.map((t,i)=>`<button type="button" data-i="${i}" class="${t[2]||''}">${t[0]}</button>`).join('')}</div>
 <div class="aide">Clavier possible · virgule ou point · Entrée = résultat</div>`;
 document.body.appendChild(btn); document.body.appendChild(pan);
 const ex=pan.querySelector('.ex'), va=pan.querySelector('.va'), mSh=pan.querySelector('.m-sh'), mAn=pan.querySelector('.m-an');
 let expr='', ans=0, deg=true, sec=false, fini=false, dernier='';
 const fmt=x=>{ if(!isFinite(x)) return 'Erreur'; if(x===0) return '0'; const a=Math.abs(x); let s;
  if(a>=1e10||a<1e-6) s=x.toExponential(6).replace(/\.?0+e/,'e').replace('e+',' ×10^').replace('e-',' ×10^-');
  else s=String(parseFloat(x.toPrecision(10)));
  return s.replace('.',','); };
 function maj(){ ex.textContent=expr; mSh.classList.toggle('on',sec); mAn.textContent=deg?'DEG':'RAD'; mAn.classList.add('on');
  pan.querySelectorAll('#csGr button').forEach(b=>{ const t=T[+b.dataset.i]; if(t[3]) b.textContent=sec?t[3]:t[0]; if(t[1]==='#2nd') b.classList.toggle('on',sec); if(t[1]==='#mode') b.textContent=deg?'DEG':'RAD'; }); }
 // ---------- analyse de l'expression (sans eval) ----------
 function calcule(s){
  s=s.replace(/,/g,'.').replace(/\s+/g,'');
  let i=0; const pk=()=>s[i];
  const fn={sin:x=>Math.sin(deg?x*Math.PI/180:x),cos:x=>Math.cos(deg?x*Math.PI/180:x),tan:x=>{ const r=deg?x*Math.PI/180:x; if(deg&&Math.abs(((x%180)+180)%180-90)<1e-9) return NaN; return Math.tan(r); },
   asin:x=>{ const r=Math.asin(x); return deg?r*180/Math.PI:r; },acos:x=>{ const r=Math.acos(x); return deg?r*180/Math.PI:r; },atan:x=>{ const r=Math.atan(x); return deg?r*180/Math.PI:r; },
   ln:Math.log,log:Math.log10,exp:Math.exp,cbrt:Math.cbrt,'√':Math.sqrt};
  function prim(){ const c=pk();
   if(c==='('){ i++; const v=add(); if(pk()===')') i++; return v; }
   if(c==='−'||c==='-'){ i++; return -puis(); }
   if(c==='+'){ i++; return puis(); }
   if(c==='π'){ i++; return Math.PI; }
   if(s.startsWith('Rép',i)){ i+=3; return ans; }
   if(c==='√'){ i++; if(pk()==='('){ i++; const v=add(); if(pk()===')') i++; return Math.sqrt(v); } return Math.sqrt(puis()); }
   for(const n of ['asin','acos','atan','sin','cos','tan','ln','log','exp','cbrt']) if(s.startsWith(n,i)){ i+=n.length; let v; if(pk()==='('){ i++; v=add(); if(pk()===')') i++; } else v=puis(); return fn[n](v); }
   if(c==='e'&&!/[a-z]/.test(s[i+1]||'')){ i++; return Math.E; }
   const m=/^\d*\.?\d+(?:e[+-]?\d+)?|^\d+\./.exec(s.slice(i)); if(m){ i+=m[0].length; return parseFloat(m[0]); }
   throw new Error('syntaxe'); }
  function post(){ let v=prim(); for(;;){ if(pk()==='²'){ i++; v=v*v; } else if(pk()==='³'){ i++; v=v*v*v; } else if(pk()==='!'){ i++; let r=1; for(let k=2;k<=v;k++) r*=k; v=r; } else break; } return v; }
  function puis(){ const b=post(); if(pk()==='^'){ i++; const e=puis(); return Math.pow(b,e); } return b; }
  function mul(){ let v=puis(); for(;;){ const c=pk(); if(c==='×'||c==='*'){ i++; v*=puis(); } else if(c==='÷'||c==='/'){ i++; v/=puis(); }
    else if(c&&(c==='('||c==='π'||c==='√'||/[a-zR]/.test(c))){ v*=puis(); } // multiplication implicite : 2π, 3(4), 2sin(30)
    else break; } return v; }
  function add(){ let v=mul(); for(;;){ const c=pk(); if(c==='+'){ i++; v+=mul(); } else if(c==='−'||c==='-'){ i++; v-=mul(); } else break; } return v; }
  // parenthèses non fermées : on les ferme
  const ouv=(s.match(/\(/g)||[]).length-(s.match(/\)/g)||[]).length; if(ouv>0) s+=')'.repeat(ouv);
  const v=add(); if(i<s.length) throw new Error('syntaxe'); return v; }
 function egal(){ if(!expr) return; try{ const v=calcule(expr); if(!isFinite(v)) throw new Error('math'); const ouv=(expr.match(/\(/g)||[]).length-(expr.match(/\)/g)||[]).length; if(ouv>0) expr+=')'.repeat(ouv); ans=v; dernier=expr; va.classList.remove('err'); va.textContent=fmt(v); ex.textContent=expr+' ='; fini=true; }
  catch(e){ va.classList.add('err'); va.textContent=e.message==='math'?'Erreur de calcul':'Erreur de saisie'; } }
 function tape(x){
  if(fini){ fini=false; if(/^[+−×÷^²³]/.test(x)||x==='^(-1)'||x==='×10^') expr='Rép'; else expr=''; }
  expr+=x; va.classList.remove('err'); maj();
  try{ const v=calcule(expr); va.textContent=isFinite(v)?fmt(v):''; }catch(e){ va.textContent=va.textContent; } }
 function action(t){
  const code=sec&&t[4]?t[4]:t[1];
  if(code==='#2nd'){ sec=!sec; maj(); return; }
  if(code==='#mode'){ deg=!deg; maj(); if(expr) try{ va.textContent=fmt(calcule(expr)); }catch(e){} return; }
  if(code==='#del'){ if(fini){ fini=false; } expr=expr.endsWith('Rép')?expr.slice(0,-3):expr.replace(/(asin\(|acos\(|atan\(|sin\(|cos\(|tan\(|ln\(|log\(|exp\(|cbrt\(|×10\^|.)$/,''); maj(); try{ va.textContent=expr?fmt(calcule(expr)):'0'; }catch(e){} return; }
  if(code==='#clr'){ expr=''; fini=false; va.classList.remove('err'); va.textContent='0'; maj(); return; }
  if(code==='#eq'){ egal(); return; }
  tape(code); if(sec&&t[4]){ sec=false; maj(); } }
 pan.querySelectorAll('#csGr button').forEach(b=>b.addEventListener('click',()=>action(T[+b.dataset.i])));
 pan.querySelector('.x').onclick=()=>pan.classList.remove('on');
 pan.querySelector('.hist').onclick=()=>{ if(dernier){ expr=dernier; fini=false; maj(); try{ va.textContent=fmt(calcule(expr)); }catch(e){} } };
 btn.onclick=()=>{ pan.classList.toggle('on'); };
 // clavier, seulement si la calculatrice est ouverte et qu'aucun champ de saisie n'a le focus
 document.addEventListener('keydown',e=>{ if(!pan.classList.contains('on')) return; const a=document.activeElement; if(a&&(a.tagName==='INPUT'||a.tagName==='TEXTAREA'||a.isContentEditable)) return;
  const k=e.key, map={'*':'×','/':'÷','-':'−','+':'+','^':'^','(':'(',')':')','.':',',',':',','p':'π'};
  if(/^[0-9]$/.test(k)) tape(k); else if(map[k]) tape(map[k]); else if(k==='Enter'||k==='='){ egal(); } else if(k==='Backspace') action(['','#del']); else if(k==='Escape') action(['','#clr']); else if(k==='s') tape('sin('); else if(k==='c') tape('cos('); else if(k==='t') tape('tan('); else if(k==='r') tape('√('); else return;
  e.preventDefault(); });
 // déplacement par la barre de titre
 const tt=pan.querySelector('.tt'); let dg=null;
 tt.addEventListener('pointerdown',e=>{ if(e.target.tagName==='BUTTON') return; const r=pan.getBoundingClientRect(); dg={dx:e.clientX-r.left,dy:e.clientY-r.top}; tt.setPointerCapture(e.pointerId); });
 tt.addEventListener('pointermove',e=>{ if(!dg) return; pan.style.left=Math.max(0,Math.min(innerWidth-pan.offsetWidth,e.clientX-dg.dx))+'px'; pan.style.top=Math.max(0,Math.min(innerHeight-60,e.clientY-dg.dy))+'px'; pan.style.right='auto'; pan.style.bottom='auto'; });
 tt.addEventListener('pointerup',()=>{ dg=null; });
 maj();
 window.__calcSciEval=calcule;
})();
