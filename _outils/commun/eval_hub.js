/* ===== ÉVALUATION OFFICIELLE (code d'accès, identité, copie d'abandon, envoi au tableau de bord) =====
   Même fonctionnement que les évaluations du Hub (04_evaluation_robotique.html) :
   - code d'accès demandé à chaque ouverture ;
   - une seule tentative par navigateur, sauf mot de passe du professeur ;
   - copie partielle gardée dans le navigateur et envoyée à la fermeture (statut « abandon »),
     sous un identifiant fixe : elle est vérifiée et renvoyée à la réouverture si besoin ;
   - copie finale envoyée en POST sur evaluations/<fb> (statut « terminee »). */
(()=>{ const st=document.createElement('style'); st.textContent='.evo .evo-in{font:inherit;font-size:17px;padding:11px 14px;border:2px solid #cbd5e1;border-radius:12px;background:#fff;color:#0f172a;min-width:0}\n.evo .evo-code{display:block;margin:0 auto 10px;width:220px;text-align:center;font-weight:900;letter-spacing:4px;text-transform:uppercase;font-size:22px}\n.evo-form{display:grid;grid-template-columns:1fr 1fr 160px;gap:10px;max-width:640px;margin:8px auto}\n@media(max-width:640px){.evo-form{grid-template-columns:1fr}}\n.evo-err{color:#b91c1c;font-weight:800;min-height:22px;margin:4px 0}\n.evo-note{font-size:14px}\n.evo-deja{background:#fef2f2;border:2px solid #fca5a5;border-radius:14px;padding:14px 16px;margin:0 auto 14px;max-width:640px;color:#7f1d1d;text-align:left;line-height:1.55}\n.evo-reprise{margin-top:10px;display:flex;gap:8px;flex-wrap:wrap}\n.evo-envoi{margin:8px auto 14px;padding:10px 14px;border-radius:12px;background:#f1f5f9;color:#334155;font-weight:800;max-width:520px}\n.evo-envoi.ok{background:#dcfce7;color:#166534}.evo-envoi.ko{background:#fee2e2;color:#991b1b}'; document.head.appendChild(st); })();
K.evalOff=(hote,Q,opt)=>{
 const el=document.getElementById(hote); if(!el) return;
 const FB='https://evaluation-bloc-default-rtdb.europe-west1.firebasedatabase.app/evaluations/'+opt.fb;
 const CT='tentative_'+opt.fb, MDP='Agostini2025';
 const lireT=()=>{ try{ return JSON.parse(localStorage.getItem(CT)); }catch(e){ return null; } };
 const ecrireT=o=>{ try{ localStorage.setItem(CT,JSON.stringify(o)); }catch(e){} };
 const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
 const fmt=s=>`${Math.floor(s/60)}:${String(Math.floor(s%60)).padStart(2,'0')}`;
 const duree=opt.duree||0, SUR=Q.reduce((s,x)=>s+(x.pts||1),0);
 let i=0, rep=[], pts=[], t0=0, chrono=null, eleve=null;
 const juste=(x,v)=>x.type==='num'?K.ok(v,x.r,x.tol??.03):(+v===x.r);
 const r1=x=>Math.round(x*10)/10;
 function copie(statut){ const total=pts.reduce((s,p)=>s+(p||0),0);
  return {nom:eleve.nom,prenom:eleve.prenom,classe:eleve.classe,score:r1(total),sur:SUR,note20:r1(total/SUR*20),
   duree_s:Math.round((Date.now()-t0)/1000),date:new Date().toISOString(),reponses:Q.map((x,k)=>pts[k]||0),statut}; }
 function sauverPartiel(){ const t=lireT(); if(!t||t.fini||!eleve) return; t.copie=copie('abandon'); ecrireT(t); }
 setInterval(()=>{ const t=lireT(); if(t&&!t.fini) sauverPartiel(); },8000);
 window.addEventListener('pagehide',()=>{ const t=lireT(); if(!t||t.fini||t.confirme) return; sauverPartiel(); const t2=lireT(); if(!t2||!t2.copie) return;
  try{ fetch(FB+'/'+t2.id+'.json',{method:'PUT',keepalive:true,body:JSON.stringify(t2.copie)}); }catch(e){} });
 window.addEventListener('pageshow',e=>{ if(!e.persisted) return; const t=lireT(); if(t&&!t.fini) location.reload(); });

 /* 1. Code d'accès */
 function verrou(){ el.innerHTML=`<div class="ecran evo"><span class="pill">Évaluation</span><h2>Évaluation verrouillée</h2><p>Entre le code donné par ton professeur pour commencer.</p>
  <input id="evCode" class="evo-in evo-code" maxlength="12" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="CODE"><div class="evo-err" id="evErr"></div><button class="btn p" id="evOk">Valider le code</button></div>`;
  const c=el.querySelector('#evCode'), go=()=>{ if(c.value.trim().toUpperCase()===opt.code) identite(); else { el.querySelector('#evErr').textContent='Code incorrect. Redemande-le à ton professeur.'; c.value=''; c.focus(); } };
  el.querySelector('#evOk').onclick=go; c.onkeydown=e=>{ if(e.key==='Enter') go(); }; c.focus(); }

 /* 2. Identité (+ verrou si une tentative existe déjà) */
 function identite(){ const cl=opt.classes.map(c=>`<option>${c}</option>`).join('');
  el.innerHTML=`<div class="ecran evo"><span class="pill">${Q.length} questions · ${duree?Math.round(duree/60)+' min':'sans limite de temps'}</span><h2>${esc(opt.titre||'Évaluation')}</h2><p>${opt.texte||''}</p>
  <div id="evDeja"></div>
  <div class="evo-form"><input id="evNom" class="evo-in" placeholder="Nom" autocomplete="off"><input id="evPre" class="evo-in" placeholder="Prénom" autocomplete="off"><select id="evCl" class="evo-in"><option value="">Ta classe</option>${cl}</select></div>
  <div class="evo-err" id="evErr"></div><p class="evo-note">Une seule tentative. Ta note est envoyée à ton professeur à la fin.</p><button class="btn p" id="evGo">Commencer l’évaluation</button></div>`;
  const go=el.querySelector('#evGo');
  go.onclick=()=>{ const nom=el.querySelector('#evNom').value.trim(), prenom=el.querySelector('#evPre').value.trim(), classe=el.querySelector('#evCl').value;
   if(!nom||!prenom||!classe){ el.querySelector('#evErr').textContent='Complète ton nom, ton prénom et ta classe.'; return; }
   eleve={nom,prenom,classe}; i=0; rep=[]; pts=[]; t0=Date.now();
   ecrireT({nom,prenom,classe,debut:new Date().toISOString(),fini:false,confirme:false,id:'ab'+Date.now().toString(36)+Math.random().toString(36).slice(2,8),copie:null});
   if(duree) chrono=setInterval(tic,500); q(); };
  const t=lireT(); if(!t) return;
  go.disabled=true; go.style.opacity='.45';
  const d=new Date(t.debut), quand=d.toLocaleDateString('fr-FR')+' à '+d.toLocaleTimeString('fr-FR',{hour:'2-digit',minute:'2-digit'});
  const b=el.querySelector('#evDeja'); b.className='evo-deja';
  b.innerHTML=`<b>Évaluation déjà commencée</b><br>${esc((t.prenom||'')+' '+(t.nom||''))} (${esc(t.classe||'')}) l’a commencée le ${quand}.<div id="evEtat" style="margin:8px 0;font-weight:800">${t.fini?'La copie a été rendue.':'Vérification de la transmission de la copie…'}</div>Pour la repasser, appelle ton professeur.
   <div class="evo-reprise"><input id="evMdp" type="password" class="evo-in" placeholder="mot de passe professeur"><button class="btn s" id="evRep">Autoriser une nouvelle tentative</button></div>`;
  el.querySelector('#evRep').onclick=()=>{ const m=el.querySelector('#evMdp'); if(m.value!==MDP){ m.style.borderColor='#dc2626'; return; } try{ localStorage.removeItem(CT); }catch(e){} identite(); };
  if(t.fini) return;
  const etat=el.querySelector('#evEtat'), dire=(ok,s)=>{ etat.style.color=ok?'#15803d':'#b91c1c'; etat.textContent=s; };
  if(t.confirme){ dire(true,'La copie a bien été reçue par le professeur.'); return; }
  if(!t.copie){ dire(false,'Aucune réponse enregistrée : la copie n’a pas pu être constituée.'); return; }
  const lire=()=>fetch(FB+'/'+t.id+'.json').then(r=>r.json()).then(j=>!!(j&&typeof j==='object'&&j.nom!==undefined));
  const conf=s=>{ t.confirme=true; ecrireT(t); dire(true,s); };
  setTimeout(()=>{ lire().then(ex=>{ if(ex){ conf('La copie a bien été reçue par le professeur.'); return; }
   return fetch(FB+'/'+t.id+'.json',{method:'PUT',body:JSON.stringify(t.copie)}).then(r=>{ if(r.ok){ conf('La copie vient d’être transmise au professeur.'); return; }
    return lire().then(ex2=>{ if(ex2) conf('La copie a bien été reçue par le professeur.'); else dire(false,'Copie non transmise : préviens ton professeur.'); }); }); })
   .catch(()=>dire(false,'Copie non transmise (pas de connexion). Elle sera renvoyée à la prochaine ouverture.')); },1500); }

 function tic(){ const r=duree-(Date.now()-t0)/1000; const h=el.querySelector('.chrono'); if(h) h.textContent=fmt(Math.max(0,r)); if(r<=0){ clearInterval(chrono); fin(); } }

 /* 3. Questions (une par écran, sans retour) */
 function q(){ const x=Q[i]; let corps='';
  if(x.type==='num') corps=`<div class="rep"><div class="champ"><label>Ta réponse</label><div class="in"><input inputmode="decimal" autocomplete="off" id="ri"><span class="u">${x.u||''}</span></div></div></div>`;
  else { const ord=x.c.map((s,k)=>k).sort(()=>Math.random()-.5); corps=`<div class="qcm">${ord.map(k=>`<button data-k="${k}">${x.c[k]}</button>`).join('')}</div>`; }
  el.innerHTML=`<div class="hud"><div class="k"><small>Élève</small>${esc(eleve.prenom)} · ${esc(eleve.classe)}</div><div class="k"><small>Question</small>${i+1} / ${Q.length}</div>${duree?`<div class="k"><small>Temps</small><span class="chrono">${fmt(duree-(Date.now()-t0)/1000)}</span></div>`:''}<div class="k" style="margin-left:auto"><small>Partie</small>${x.tag||''}</div></div>
  <div class="qcard"><div class="qtitre">${x.q}</div>${x.fig?`<div class="fig">${x.fig}</div>`:''}${corps}<div class="suite"><span></span><button class="btn p" id="val">${i<Q.length-1?'Valider et continuer':'Valider et terminer'}</button></div></div>`;
  let choix=null; el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>{ el.querySelectorAll('.qcm button').forEach(z=>z.classList.remove('choisi')); b.classList.add('choisi'); choix=+b.dataset.k; });
  const ri=el.querySelector('#ri'); if(ri){ ri.focus(); ri.onkeydown=e=>{ if(e.key==='Enter') el.querySelector('#val').click(); }; }
  el.querySelector('#val').onclick=()=>{ const v=x.type==='num'?ri.value:choix; if(v===null||v===''){ const c=el.querySelector('.qcard'); c.classList.remove('shake'); void el.offsetWidth; c.classList.add('shake'); return; }
   rep[i]=v; pts[i]=juste(x,v)?(x.pts||1):0; sauverPartiel(); i++; if(i<Q.length) q(); else fin(); };
 }

 /* 4. Fin : note, envoi, correction */
 async function fin(){ if(chrono) clearInterval(chrono); for(let k=0;k<Q.length;k++) if(pts[k]===undefined) pts[k]=0;
  const t=lireT()||{}; t.fini=true; ecrireT(t); const d=copie('terminee');
  const mention=d.note20>=18?'Excellent travail':d.note20>=14?'Très bien, encore quelques détails':d.note20>=10?'Bases en place, à consolider':'Reprends le cours et le TP';
  el.innerHTML=`<div class="ecran"><span class="pill">Résultat de ${esc(eleve.prenom)} ${esc(eleve.nom)} · ${esc(eleve.classe)}</span><div class="big" style="margin:12px 0">${String(d.note20).replace('.',',')} / 20</div><h2 style="font-size:22px">${mention}</h2>
  <div class="evo-envoi" id="evEnvoi">Envoi de ta note au professeur…</div><div class="suite" style="justify-content:center"><a class="btn s" href="${opt.tp||'#'}">Revoir le TP</a></div>
  <div class="revue">${Q.map((x,k)=>{ const ok=pts[k]>0; const bonne=x.type==='num'?`${x.rs||x.r} ${x.u||''}`:x.c[x.r]; return `<div class="it ${ok?'ok':'ko'}"><b>${k+1}. ${x.q}</b><br>${ok?'Juste':'Ta réponse : '+(rep[k]===undefined?'—':(x.type==='num'?rep[k]+' '+(x.u||''):x.c[rep[k]]))+' · Attendu : <b>'+bonne+'</b>'}${x.ex?`<div style="margin-top:6px;color:#475569">${x.ex}</div>`:''}</div>`; }).join('')}</div></div>`;
  const e=el.querySelector('#evEnvoi');
  try{ const r=await fetch(FB+'.json',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}); if(!r.ok) throw new Error(r.status);
   t.confirme=true; ecrireT(t); e.className='evo-envoi ok'; e.textContent='Note transmise au professeur.'; }
  catch(err){ e.className='evo-envoi ko'; e.textContent='Note non transmise (pas de connexion ?). Montre cet écran à ton professeur.'; } }

 verrou();
};
