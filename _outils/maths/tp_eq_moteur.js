/* =====================================================================
   MINI-COURS
   ===================================================================== */
const MINI = {
  balance:   { anim: 'balance', formule: 'On peut ajouter, enlever, multiplier ou diviser les deux membres par le même nombre',
               pts: ['x + 3 = 7 : on enlève 3 des deux côtés', '5x = 35 : on divise les deux côtés par 5', 'On divise par le nombre AVEC son signe : −3x = 12 donne x = −4'] },
  deuxcotes: { anim: 'deuxcotes', formule: 'Les x d’un côté, les nombres de l’autre',
               pts: ['Retirer le terme en x du membre de droite', 'Puis passer les nombres à droite', 'Toujours vérifier en remplaçant x'] },
  mettre:    { anim: 'mettre', formule: 'Inconnue → équation → résolution → vérification',
               pts: ['Écrire ce que représente x', 'Traduire chaque morceau de phrase', 'Vérifier avec l’énoncé, pas avec l’équation'] },
  produit:   { anim: 'produit', formule: 'A × B = 0  si et seulement si  A = 0 ou B = 0',
               pts: ['Il faut un produit égal à 0', 'On résout chaque facteur séparément', 'Souvent deux solutions'] },
  carre:     { anim: 'carre', formule: 'x² = a : deux solutions si a > 0, une si a = 0, aucune si a < 0',
               pts: ['x² = 49 donne x = 7 ou x = −7', 'Un carré n’est jamais négatif', 'x² − 16 = 0 revient à x² = 16'] }
};
const miniEtat = { lecteur: null };
function ouvrirMini(cle){
  const M = MINI[cle]; if (!M) return;
  let f = document.getElementById('mcFond');
  if (!f){
    f = document.createElement('div'); f.id = 'mcFond'; f.className = 'mc-fond';
    f.innerHTML = '<div class="mc-boite" role="dialog" aria-modal="true" aria-labelledby="mcTitre">' +
      '<div class="mc-tete"><span class="mc-etiq">Mini-cours</span><h3 id="mcTitre"></h3></div>' +
      '<canvas id="mcCanvas" class="mc-canvas"></canvas>' +
      '<div class="mc-formule" id="mcFormule"></div><ul class="mc-pts" id="mcPts"></ul>' +
      '<div class="mc-btns"><button type="button" class="btn sec" id="mcRejouer">Rejouer</button>' +
      '<button type="button" class="btn" id="mcFermer">Fermer</button></div></div>';
    document.body.appendChild(f);
    f.addEventListener('click', function(e){ if (e.target === f) fermerMini(); });
    document.getElementById('mcFermer').addEventListener('click', fermerMini);
    document.getElementById('mcRejouer').addEventListener('click', function(){ if (miniEtat.lecteur) miniEtat.lecteur.jouer(); });
    document.addEventListener('keydown', function(e){ if (e.key === 'Escape') fermerMini(); });
  }
  document.getElementById('mcTitre').textContent = ANIMS[M.anim].titre;
  document.getElementById('mcFormule').textContent = M.formule;
  const ul = document.getElementById('mcPts'); ul.innerHTML = '';
  M.pts.forEach(function(p){ const li = document.createElement('li'); li.textContent = p; ul.appendChild(li); });
  if (miniEtat.lecteur) miniEtat.lecteur.arreter();
  miniEtat.lecteur = creerLecteur(document.getElementById('mcCanvas'), M.anim, { boucle: true });
  f.classList.add('ouvert'); miniEtat.lecteur.jouer(); document.getElementById('mcFermer').focus();
}
function fermerMini(){ const f = document.getElementById('mcFond'); if (!f) return; f.classList.remove('ouvert'); if (miniEtat.lecteur) miniEtat.lecteur.arreter(); }
document.addEventListener('click', function(e){ const b = e.target.closest && e.target.closest('[data-mini]'); if (b) ouvrirMini(b.getAttribute('data-mini')); });

/* =====================================================================
   DONNÉES DU TP — réponses recalculées
   num : nombre (fraction acceptée) ; choix : liste ; eq : équation équivalente ;
   sols : ensemble de solutions (ordre libre, « aucune ») ; fact : factorisé au maximum
   ===================================================================== */
const OUINON = ['oui', 'non'];
const CHAMPS = {
 1: [{ id: 'm1a', l: 'a) Membre de gauche pour x = 4', type: 'num', rep: 9 },
     { id: 'm1b', l: 'b) Membre de droite pour x = 4', type: 'num', rep: 9 },
     { id: 'm1c', l: 'c) 4 est-il solution ?', type: 'choix', opts: OUINON, rep: 'oui' },
     { id: 'm1d', l: 'd) 1 est-il solution ?', type: 'choix', opts: OUINON, rep: 'non' }],
 2: [{ id: 'm2a', l: 'a) x + 7 = 12', type: 'num', rep: 5, pre: 'x = ' },
     { id: 'm2b', l: 'b) x − 4 = 9', type: 'num', rep: 13, pre: 'x = ' },
     { id: 'm2c', l: 'c) 5x = 35', type: 'num', rep: 7, pre: 'x = ' },
     { id: 'm2d', l: 'd) −3x = 12', type: 'num', rep: -4, pre: 'x = ' }],
 3: [{ id: 'm3a', l: 'a) 3x + 4 = 19', type: 'num', rep: 5, pre: 'x = ' },
     { id: 'm3b', l: 'b) 2x − 7 = −1', type: 'num', rep: 3, pre: 'x = ' },
     { id: 'm3c', l: 'c) −4x + 9 = 1', type: 'num', rep: 2, pre: 'x = ' },
     { id: 'm3d', l: 'd) x ÷ 2 + 3 = 8', type: 'num', rep: 10, pre: 'x = ' }],
 4: [{ id: 'm4a', l: 'a) 5x − 3 = 2x + 9', type: 'num', rep: 4, pre: 'x = ' },
     { id: 'm4b', l: 'b) 7x + 2 = 3x − 10', type: 'num', rep: -3, pre: 'x = ' },
     { id: 'm4c', l: 'c) 4(x − 1) = 2x + 6', type: 'num', rep: 5, pre: 'x = ' },
     { id: 'm4d', l: 'd) 3(2x + 1) = 4x − 5', type: 'num', rep: -4, pre: 'x = ' }],
 5: [{ id: 'm5a', l: 'a) 4x + 1 = 7', type: 'num', rep: 1.5, pre: 'x = ' },
     { id: 'm5b', l: 'b) 6x − 5 = 2x + 4', type: 'num', rep: 2.25, pre: 'x = ' },
     { id: 'm5c', l: 'c) 3x = 2', type: 'num', rep: 2 / 3, tol: .005, pre: 'x = ' },
     { id: 'm5d', l: 'd) 5 − 2x = 8', type: 'num', rep: -1.5, pre: 'x = ' }],
 6: [{ id: 'm6a', l: 'a) Équation', type: 'eq', rep: '3x+5=26' },
     { id: 'm6b', l: 'a) Le nombre', type: 'num', rep: 7 },
     { id: 'm6c', l: 'b) Équation (x = âge de Tom)', type: 'eq', rep: 'x+x+3=41' },
     { id: 'm6d', l: 'b) Âge de Tom', type: 'num', rep: 19, post: 'ans' },
     { id: 'm6e', l: 'c) Équation (x = largeur)', type: 'eq', rep: '2(x+x+4)=36' },
     { id: 'm6f', l: 'c) Largeur', type: 'num', rep: 7, post: 'cm' }],
 7: [{ id: 'm7a', l: 'a) (x − 3)(x + 5) = 0', type: 'sols', rep: [3, -5] },
     { id: 'm7b', l: 'b) (2x − 8)(x + 1) = 0', type: 'sols', rep: [4, -1] },
     { id: 'm7c', l: 'c) x(3x + 6) = 0', type: 'sols', rep: [0, -2] },
     { id: 'm7d', l: 'd) (5 − x)(2x + 3) = 0', type: 'sols', rep: [5, -1.5] }],
 8: [{ id: 'm8a', l: 'a) x² = 49', type: 'sols', rep: [7, -7] },
     { id: 'm8b', l: 'b) x² = 0', type: 'sols', rep: [0] },
     { id: 'm8c', l: 'c) x² = −4', type: 'sols', rep: [] },
     { id: 'm8d', l: 'd) 2x² = 50', type: 'sols', rep: [5, -5] },
     { id: 'm8e', l: 'e) x² − 16 = 0', type: 'sols', rep: [4, -4] }],
 9: [{ id: 'm9a', l: 'a) Factorise x² − 5x', type: 'fact', rep: 'x²-5x' },
     { id: 'm9b', l: 'a) Solutions de x² − 5x = 0', type: 'sols', rep: [0, 5] },
     { id: 'm9c', l: 'b) Factorise x² − 25', type: 'fact', rep: 'x²-25' },
     { id: 'm9d', l: 'b) Solutions de x² − 25 = 0', type: 'sols', rep: [5, -5] },
     { id: 'm9e', l: 'c) Factorise (x + 1)² − 9', type: 'fact', rep: '(x+1)²-9' },
     { id: 'm9f', l: 'c) Solutions de (x + 1)² − 9 = 0', type: 'sols', rep: [2, -4] },
     { id: 'm9g', l: 'd) Solutions de 4x² = 9x', type: 'sols', rep: [0, 2.25] }]
};
const REUSSITE = {
 1: '4 × 4 − 7 = 9 et 2 × 4 + 1 = 9 : égalité vraie. Pour 1 : −3 ≠ 3.',
 2: 'On fait la même opération des deux côtés. En d), on divise par −3 : x = −4.',
 3: 'D’abord le nombre seul, puis la division. En d) : x ÷ 2 = 5, donc x = 10.',
 4: 'Les x à gauche, les nombres à droite. En c) : 4x − 4 = 2x + 6, puis 2x = 10.',
 5: 'Une solution peut être décimale ou une fraction : 3x = 2 donne x = 2/3.',
 6: 'Inconnue, équation, résolution, vérification. En c) : 2(2x + 4) = 36, donc 4x = 28.',
 7: 'Un produit est nul si l’un des facteurs est nul : deux petites équations à résoudre.',
 8: 'Un carré n’est jamais négatif : x² = −4 n’a aucune solution. 2x² = 50 donne x² = 25.',
 9: 'On ramène tout à « … = 0 », on factorise, puis produit nul. En d) : x(4x − 9) = 0.'
};
const CAS = [
 { titre: 'Résoudre 2x + 6 = 14', lignes: ['2x = 14 + 6', 'x = 10'], err: 0,
   expl: 'Ligne 1 fausse : on enlève 6 des deux côtés. 2x = 8, donc x = 4.' },
 { titre: 'Résoudre −3x = 12', lignes: ['x = 12 ÷ 3', 'x = 4'], err: 0,
   expl: 'Ligne 1 fausse : on divise par −3. x = −4, car −3 × (−4) = 12.' },
 { titre: 'Résoudre (x − 2)(x + 4) = 0', lignes: ['x − 2 = 0 ou x + 4 = 0', 'x = 2 ou x = −4'], err: -1,
   expl: 'Tout est juste : un produit est nul si l’un de ses facteurs est nul.' },
 { titre: 'Résoudre x² = 36', lignes: ['x = 6'], err: 0,
   expl: 'Incomplet : (−6)² = 36 aussi. Deux solutions : 6 et −6.' }
];

/* =====================================================================
   MOTEUR — progression, verrous, étoiles (3 au 1er essai, 2 au 2e, 1 ensuite)
   ===================================================================== */
const NB = 11, CLE = 'tp_equations';
const etat = { debloque: 1, etoiles: {} };
const ESSAIS = {};
function charger(){ try { const d = JSON.parse(localStorage.getItem(CLE)); if (d && d.debloque){ etat.debloque = d.debloque; etat.etoiles = d.etoiles || {}; } } catch (e){} }
function sauver(){ try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (e){} }
function totalEtoiles(){ return Object.keys(etat.etoiles).reduce(function(s, k){ return s + etat.etoiles[k]; }, 0); }
function etoiles(n){ return '★'.repeat(n) + '☆'.repeat(3 - n); }
function majProgression(){
 const pr = document.getElementById('progression'); pr.innerHTML = '';
 for (let n = 1; n <= NB; n++){
  const s = document.createElement('div'); s.className = 'seg' + (n < etat.debloque ? ' ok' : (n === etat.debloque ? ' encours' : ''));
  s.textContent = n === NB ? 'Bilan' : n; s.setAttribute('data-a', n); pr.appendChild(s);
 }
 document.getElementById('scoreTot').textContent = totalEtoiles();
 for (let n = 2; n <= NB; n++){
  const bo = document.querySelector('#a' + n + ' .boite'); let v = bo.querySelector('.verrou');
  if (n > etat.debloque){
   if (!v){ v = document.createElement('div'); v.className = 'verrou';
    v.innerHTML = '<div class="cadenas"></div><div>Termine la mission ' + (n - 1) + ' pour déverrouiller</div>'; bo.appendChild(v); }
  } else if (v) v.remove();
 }
 for (let n = 1; n < NB; n++){
  const f = document.getElementById('fait' + n);
  if (etat.etoiles[n]){ f.textContent = 'Mission réussie  ' + etoiles(etat.etoiles[n]); f.classList.add('vu'); }
 }
 bilan();
}
function reussir(n){
 if (!etat.etoiles[n]){ const e = ESSAIS[n] || 0; etat.etoiles[n] = e === 0 ? 3 : (e === 1 ? 2 : 1); }
 if (etat.debloque === n) etat.debloque = n + 1;
 sauver(); majProgression();
 setTimeout(function(){ const s = document.getElementById('a' + (n + 1)); if (s && s.scrollIntoView) s.scrollIntoView({ behavior: 'smooth', block: 'start' }); }, 1100);
}
function echec(n){ ESSAIS[n] = (ESSAIS[n] || 0) + 1; }

/* ===== contrôle d'une réponse ===== */
function lireNombre(v){
 const s = normaliser(v).replace(/^x=/, '');
 const m = s.match(/^([+-]?[0-9.]+)\/([0-9.]+)$/);
 if (m){ const d = Number(m[2]); return d ? Number(m[1]) / d : NaN; }
 return s === '' ? NaN : Number(s);
}
function lireSolutions(v){
 const s = normaliser(v).toLowerCase();
 if (/aucun|pasdesolution|impossible|∅/.test(s)) return [];
 return s.replace(/x=/g, '').split(/;|ou|et/).filter(function(p){ return p !== ''; }).map(lireNombre);
}
function membres(v){ const p = normaliser(v).split('='); if (p.length !== 2 || !p[0] || !p[1]) throw new Error('egal'); return padd(poly(analyser(p[0])), poly(analyser(p[1])), -1); }
function controle(f, brut){
 const v = String(brut == null ? '' : brut).trim();
 if (!v) return { ok: false, m: 'réponse vide.' };
 if (f.type === 'choix') return v === f.rep ? { ok: true } : { ok: false, m: 'non. Remplace x et compare les deux membres.' };
 if (f.type === 'num'){
  const x = lireNombre(v);
  if (isNaN(x)) return { ok: false, m: 'écris un nombre (décimal ou fraction comme 2/3).' };
  return Math.abs(x - f.rep) <= (f.tol || 1e-9) ? { ok: true } : { ok: false, m: 'faux. Vérifie en remplaçant x par ta réponse.' };
 }
 if (f.type === 'sols'){
  const L = lireSolutions(v);
  if (L.some(isNaN)) return { ok: false, m: 'sépare les solutions par « ; » ou écris « aucune ».' };
  const R = f.rep.slice(), tol = .005;
  const tous = L.every(function(a){ return R.some(function(b){ return Math.abs(a - b) < tol; }); });
  const complet = R.every(function(b){ return L.some(function(a){ return Math.abs(a - b) < tol; }); });
  if (!R.length && L.length) return { ok: false, m: 'faux. Un carré peut-il être négatif ?' };
  if (tous && !complet) return { ok: false, m: 'juste, mais il manque une solution.' };
  return tous && complet ? { ok: true } : { ok: false, m: 'faux. Teste chacune de tes solutions dans l’équation.' };
 }
 if (f.type === 'eq'){
  let d, e; try { d = membres(v); } catch (er){ return { ok: false, m: 'écris une équation avec un seul signe « = ».' }; }
  e = membres(f.rep); let k = null, ok = true;
  for (let i = 0; i < Math.max(d.length, e.length); i++){ const a = d[i] || 0, b = e[i] || 0;
   if (Math.abs(b) < 1e-12){ if (Math.abs(a) > 1e-9) ok = false; continue; }
   const r = a / b; if (k === null) k = r; else if (Math.abs(r - k) > 1e-9) ok = false; }
  return ok && k && Math.abs(k) > 1e-12 ? { ok: true } : { ok: false, m: 'cette équation ne traduit pas l’énoncé. Relis chaque morceau de phrase.' };
 }
 let n; try { n = analyser(v); } catch (e){ return { ok: false, m: 'expression non comprise : vérifie les signes et les parenthèses.' }; }
 const p = poly(n), q = poly(analyser(f.rep));
 if (!pegal(p, q)){
  const xt = [2, 3, -1, 5].find(function(x){ return Math.abs(pval(p, x) - pval(q, x)) > 1e-9; });
  return { ok: false, m: 'faux. Teste x = ' + nombreFr(xt) + ' : ta réponse vaut ' + nombreFr(pval(p, xt)) + ', il faut ' + nombreFr(pval(q, xt)) + '.' };
 }
 if (f.type === 'fact'){
  const r = estFactorisee(n);
  if (r === 'pasproduit') return { ok: false, m: 'égal, mais ce n’est pas un produit : écris-le sous la forme (…)(…).' };
  if (r !== 'ok') return { ok: false, m: 'juste, mais on peut encore factoriser par ' + r + '.' };
 }
 return { ok: true };
}
function construireChamps(){
 Object.keys(CHAMPS).forEach(function(n){
  const z = document.getElementById('champs' + n);
  CHAMPS[n].forEach(function(f){
   const d = document.createElement('div'); d.className = 'chp';
   const l = document.createElement('label'); l.setAttribute('for', f.id); l.innerHTML = '<span class="e">' + f.l + '</span>';
   let i;
   if (f.type === 'choix'){ i = document.createElement('select'); i.id = f.id; i.className = 'math';
    i.innerHTML = '<option value="">choisir…</option>' + f.opts.map(function(o){ return '<option>' + o + '</option>'; }).join(''); }
   else { i = document.createElement('input'); i.id = f.id; i.className = 'math'; i.autocomplete = 'off'; i.spellcheck = false;
    i.setAttribute('autocapitalize', 'off');
    i.placeholder = f.type === 'num' ? (f.pre ? 'x = …' : 'un nombre') : f.type === 'sols' ? 'ex : 3 ; −5   ou   aucune' : f.type === 'eq' ? 'ex : 2x + 1 = 9' : 'ta réponse';
    i.addEventListener('keydown', function(e){ if (e.key === 'Enter') valider(+n); }); }
   const w = document.createElement('div'); w.className = 'chp-in'; w.appendChild(i);
   if (f.post){ const u = document.createElement('span'); u.className = 'unite'; u.textContent = f.post; w.appendChild(u); }
   d.appendChild(l); d.appendChild(w); z.appendChild(d);
  });
 });
}
function valider(n){
 if (n > etat.debloque) return;
 const msgs = [];
 CHAMPS[n].forEach(function(f){
  const i = document.getElementById(f.id), r = controle(f, i.value);
  i.classList.toggle('bon', r.ok); i.classList.toggle('faux', !r.ok);
  if (!r.ok) msgs.push(f.l + ' : ' + r.m);
 });
 const v = document.getElementById('verd' + n);
 if (!msgs.length){ v.className = 'verdict ok'; v.textContent = 'Juste. ' + REUSSITE[n]; reussir(n); }
 else {
  echec(n); v.className = 'verdict ko';
  v.innerHTML = '<b>' + (CHAMPS[n].length - msgs.length) + ' réponse(s) juste(s) sur ' + CHAMPS[n].length + '.</b><ul>' +
   msgs.map(function(m){ return '<li>' + m.replace(/[<>&]/g, '') + '</li>'; }).join('') + '</ul>';
 }
}
document.addEventListener('click', function(e){ const b = e.target.closest && e.target.closest('[data-valider]'); if (b) valider(+b.getAttribute('data-valider')); });

/* ===== mission 10 : trouver l'erreur ===== */
(function(){
 const z = document.getElementById('cas10'); let finis = 0;
 CAS.forEach(function(k){
  const d = document.createElement('div'); d.className = 'cas';
  d.innerHTML = '<div class="titre">' + k.titre + '</div>';
  const choix = k.lignes.map(function(l, i){ return { t: l, v: i }; }).concat([{ t: 'Aucune erreur', v: -1 }]);
  let fini = false;
  choix.forEach(function(o){
   const b = document.createElement('button'); b.type = 'button'; b.className = 'ligne' + (o.v === -1 ? ' aucune' : ''); b.textContent = o.t;
   b.addEventListener('click', function(){
    if (fini || 10 > etat.debloque) return;
    if (o.v === k.err){
     fini = true; b.classList.add('bon');
     const e = document.createElement('div'); e.className = 'expl'; e.textContent = k.expl; d.appendChild(e);
     finis++;
     if (finis === CAS.length){ const v = document.getElementById('verd10'); v.className = 'verdict ok';
      v.textContent = 'Les quatre cas sont résolus. Remplacer x par la solution trahit toujours une erreur.'; reussir(10); }
    } else { echec(10); b.classList.add('faux'); setTimeout(function(){ b.classList.remove('faux'); }, 900); }
   });
   d.appendChild(b);
  });
  z.appendChild(d);
 });
})();

/* ===== bilan ===== */
const NOMS = ['Tester une solution', 'La balance', 'Deux étapes', 'Inconnue des deux côtés', 'Solutions non entières',
              'Mettre en équation', 'Produit nul', 'L’équation x² = a', 'Factoriser pour résoudre', 'Trouver l’erreur'];
function bilan(){
 const z = document.getElementById('bilan'), t = totalEtoiles();
 let h = '<table class="tab-bilan"><tr><th>Mission</th><th>Étoiles</th></tr>';
 NOMS.forEach(function(nm, i){ const e = etat.etoiles[i + 1]; h += '<tr><td>' + (i + 1) + '. ' + nm + '</td><td class="etoiles">' + (e ? etoiles(e) : '—') + '</td></tr>'; });
 h += '</table><p style="font-size:18px;font-weight:800;color:#155e75">Total : ' + t + ' étoiles sur 30</p>';
 h += '<div class="cahiernote"><b>Les 3 réflexes</b> — même opération des deux côtés ; ' +
      'au second degré, tout ramener à « … = 0 » puis factoriser ; toujours vérifier en remplaçant x.</div>';
 z.innerHTML = h;
}
(function(){
 const b = document.getElementById('recommencer'); let arme = false;
 b.addEventListener('click', function(){
  if (!arme){ arme = true; b.textContent = 'Clique encore pour tout effacer';
   setTimeout(function(){ arme = false; b.textContent = 'Recommencer le TP'; }, 3000); return; }
  try { localStorage.removeItem(CLE); } catch (e){}
  location.reload();
 });
})();

/* ===== clavier mathématique ===== */
(function(){
 let dernier = null;
 document.addEventListener('focusin', function(e){ if (e.target.classList && e.target.classList.contains('math') && e.target.tagName === 'INPUT') dernier = e.target; });
 document.getElementById('clavier').addEventListener('mousedown', function(e){ e.preventDefault(); });
 document.getElementById('clavier').addEventListener('click', function(e){
  const b = e.target.closest('[data-car]'); if (!b || !dernier) return;
  const c = b.getAttribute('data-car'), d = dernier.selectionStart == null ? dernier.value.length : dernier.selectionStart,
        f = dernier.selectionEnd == null ? d : dernier.selectionEnd;
  dernier.value = dernier.value.slice(0, d) + c + dernier.value.slice(f);
  dernier.focus(); try { dernier.setSelectionRange(d + c.length, d + c.length); } catch (er){}
 });
})();

/* ===== figures fixes ===== */
function preparer(id){
 const cv = document.getElementById(id), dpr = Math.min(2, window.devicePixelRatio || 1);
 cv.width = AW * dpr; cv.height = AH * dpr; const c = cv.getContext('2d'); c.setTransform(dpr, 0, 0, dpr, 0, 0); fond(c); return c;
}
(function(){
 const c = preparer('fig1');
 jetons(c, [{ s: '4x − 7', c: C_.x }, { s: '  =  ' }, { s: '2x + 1', c: C_.n }], 440, 70, { t: 34 });
 txt(c, 'membre de gauche', 300, 118, { t: 16, c: C_.x }); txt(c, 'membre de droite', 580, 118, { t: 16, c: C_.n });
 txt(c, 'Un nombre est solution s’il rend les deux membres égaux.', 440, 200, { t: 20, c: C_.gris, b: false });
 jetons(c, [{ s: 'x = 4 : ' }, { s: '4 × 4 − 7', c: C_.x }, { s: '  et  ' }, { s: '2 × 4 + 1', c: C_.n }], 440, 270, { t: 26 });
})();
(function(){
 const c = preparer('fig2');
 dessBalance(c, { x: 1, u: 7 }, { u: 12 }, 0, 0, 0);
 jetons(c, [{ s: 'x', c: C_.x }, { s: ' + 7', c: C_.n }, { s: ' = ' }, { s: '12', c: C_.n }], 440, 40, { t: 30 });
})();
(function(){
 const c = preparer('fig6'), x0 = 290, y0 = 90, W = 300, H = 150;
 c.save(); rr(c, x0, y0, W, H, 4); c.fillStyle = 'rgba(37,99,235,.08)'; c.fill(); c.strokeStyle = C_.x; c.lineWidth = 3; c.stroke(); c.restore();
 txt(c, 'x + 4', x0 + W / 2, y0 - 22, { t: 24, c: C_.n }); txt(c, 'x', x0 - 26, y0 + H / 2, { t: 24, c: C_.x });
 txt(c, 'x', x0 + W + 26, y0 + H / 2, { t: 24, c: C_.x }); txt(c, 'x + 4', x0 + W / 2, y0 + H + 24, { t: 24, c: C_.n });
 txt(c, 'Périmètre = 36 cm', x0 + W / 2, y0 + H / 2, { t: 22, c: C_.fac });
 txt(c, 'Problème c) : la longueur dépasse la largeur de 4 cm.', 440, 335, { t: 17, c: C_.gris, b: false });
})();
(function(){ const c = preparer('fig8'); parabole(c, 99, true); })();

/* ===== INITIALISATION — à garder en dernier ===== */
construireChamps(); charger(); majProgression();
