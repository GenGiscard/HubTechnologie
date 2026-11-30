# Ajoute les fonctions Congé et Révolution au moteur CAO Studio (02_tp_cao.html),
# puis recopie le moteur dans tous les fichiers qui le partagent.
import sys, re, glob, os
HUB = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hubtechnologie'
R = []
def rep(a, b, n=1):
    R.append((a, b))

# ---------------- GEOM ----------------
rep('''  function compileFeature(f) {
    const n = f.sketch.plane.n, fr = frame(n);
    const ents = f.sketch.ents.map(compileEnt).filter(Boolean);
    const [w0, w1] = wRange(f);
    return { op: f.op, U: fr.u, V: fr.v, N: n, w0, w1, ents };
  }''', '''  /* congé d'esquisse : chaque sommet d'un polygone est remplacé par un arc de rayon r */
  function filletPoly(pts, r) {
    const out = [], n = pts.length;
    for (let i = 0; i < n; i++) {
      const v = pts[i], p = pts[(i - 1 + n) % n], q = pts[(i + 1) % n];
      const L1 = Math.hypot(p[0] - v[0], p[1] - v[1]), L2 = Math.hypot(q[0] - v[0], q[1] - v[1]);
      if (L1 < 1e-9 || L2 < 1e-9) { out.push(v); continue; }
      const u1 = [(p[0] - v[0]) / L1, (p[1] - v[1]) / L1], u2 = [(q[0] - v[0]) / L2, (q[1] - v[1]) / L2];
      const th = Math.acos(Math.max(-1, Math.min(1, u1[0] * u2[0] + u1[1] * u2[1])));
      if (th < 1e-3 || th > Math.PI - 1e-3) { out.push(v); continue; }
      const half = th / 2; let t = r / Math.tan(half), rr = r; const tm = 0.49 * Math.min(L1, L2);
      if (t > tm) { t = tm; rr = t * Math.tan(half); }
      const A = [v[0] + u1[0] * t, v[1] + u1[1] * t], B = [v[0] + u2[0] * t, v[1] + u2[1] * t];
      let bx = u1[0] + u2[0], by = u1[1] + u2[1]; const bl = Math.hypot(bx, by); bx /= bl; by /= bl;
      const dc = rr / Math.sin(half), C = [v[0] + bx * dc, v[1] + by * dc];
      const a0 = Math.atan2(A[1] - C[1], A[0] - C[0]); let da = Math.atan2(B[1] - C[1], B[0] - C[0]) - a0;
      while (da > Math.PI) da -= 2 * Math.PI; while (da < -Math.PI) da += 2 * Math.PI;
      const K = 6; for (let k = 0; k <= K; k++) { const a = a0 + da * k / K; out.push([C[0] + rr * Math.cos(a), C[1] + rr * Math.sin(a)]); }
    }
    return out;
  }
  function roundEnt(e, r) {
    if (e.k === 'r') return { k: 'p', pts: filletPoly([[e.cx - e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy + e.hy], [e.cx - e.hx, e.cy + e.hy]], r) };
    if (e.k === 'p') return { k: 'p', pts: filletPoly(e.pts, r) };
    return e;
  }
  function compileFeature(f) {
    const n = f.sketch.plane.n, fr = frame(n), off = f.sketch.plane.off;
    let ents = f.sketch.ents.map(compileEnt).filter(Boolean);
    if (f.rev) {
      /* révolution autour d'un axe de l'esquisse passant par l'origine : 'v' = axe vertical (s = 0), 'u' = axe horizontal (t = 0) */
      const B = f.sketch.ents.map(entBounds).reduce((a, b) => [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])], [1e9, 1e9, -1e9, -1e9]);
      const v = f.rev === 'v', sg = (v ? B[0] + B[2] : B[1] + B[3]) < 0 ? -1 : 1;
      const R = v ? Math.max(Math.abs(B[0]), Math.abs(B[2])) : Math.max(Math.abs(B[1]), Math.abs(B[3]));
      const axv = []; f.sketch.ents.forEach(e => { const b = entBounds(e); axv.push(v ? b[1] : b[0], v ? b[3] : b[2]); const c = compileEnt(e); if (c.k === 'p') c.pts.forEach(q => axv.push(v ? q[1] : q[0])); });
      return { op: f.op, rev: f.rev, sg, R, a0: v ? B[1] : B[0], a1: v ? B[3] : B[2], axv, off, U: fr.u, V: fr.v, N: n, w0: off - R, w1: off + R, ents };
    }
    const fil = f.fil || {};
    if (fil.rc > 0) ents = ents.map(e => roundEnt(e, fil.rc));
    const [w0, w1] = wRange(f);
    const cf = { op: f.op, U: fr.u, V: fr.v, N: n, w0, w1, ents };
    if (fil.rt > 0 && !(f.op === 'cut' && f.thru)) {
      const m = f.dir === 0 ? 0 : f.dir === -1 ? -1 : 1, L = w1 - w0;
      cf.capR = Math.max(0, Math.min(fil.rt, m === 0 ? L / 2 - 1e-3 : L - 1e-3)); cf.capM = m;
      if (!cf.capR) delete cf.capR;
    }
    return cf;
  }''')

rep('''  function inFeat(cf, x, y, z) {
    const w = cf.N[0] * x + cf.N[1] * y + cf.N[2] * z;''', '''  function revST(cf, s, t, w) { const ww = w - cf.off; return cf.rev === 'v' ? [cf.sg * Math.hypot(s, ww), t] : [s, cf.sg * Math.hypot(t, ww)]; }
  function extR(d2, w, a, b, r, m) {
    let A = a, B = b; if (m > 0) A = a - r; else if (m < 0) B = b + r;
    const c = (A + B) / 2, h = (B - A) / 2, qx = d2 + r, qy = Math.abs(w - c) - (h - r);
    let d = Math.min(Math.max(qx, qy), 0) + Math.hypot(Math.max(qx, 0), Math.max(qy, 0)) - r;
    if (m > 0) d = Math.max(d, a - w); else if (m < 0) d = Math.max(d, w - b); return d;
  }
  function d2of(cf, s, t) { let m = 1e18, par = false; for (const e of cf.ents) { const d = sd2(e, s, t); m = Math.min(m, Math.abs(d)); if (d < 0) par = !par; } return par ? -m : m; }
  function inFeat(cf, x, y, z) {
    if (cf.rev) { const q = revST(cf, cf.U[0] * x + cf.U[1] * y + cf.U[2] * z, cf.V[0] * x + cf.V[1] * y + cf.V[2] * z, cf.N[0] * x + cf.N[1] * y + cf.N[2] * z);
      let par = false; for (const e of cf.ents) if (in2(e, q[0], q[1])) par = !par; return par; }
    if (cf.capR) return sdFeat(cf, [x, y, z]) <= 0;
    const w = cf.N[0] * x + cf.N[1] * y + cf.N[2] * z;''')

rep('''  function sdFeat(cf, p) {
    const s = dot(p, cf.U), t = dot(p, cf.V), w = dot(p, cf.N);''', '''  function sdFeat(cf, p) {
    const s = dot(p, cf.U), t = dot(p, cf.V), w = dot(p, cf.N);
    if (cf.rev) { const q = revST(cf, s, t, w); return d2of(cf, q[0], q[1]); }
    if (cf.capR) return extR(d2of(cf, s, t), w, cf.w0, cf.w1, cf.capR, cf.capM);''')

rep('''    for (const f of C) {
      for (const e of f.ents) {
        const bb = e.k === 'r' ?''', '''    for (const f of C) {
      if (f.rev) { revBox(f, b, cand); any = true; continue; }
      for (const e of f.ents) {
        const bb = e.k === 'r' ?''')

rep('''  function addCand(cand, f, s, t, w) {''', '''  function revBox(f, b, cand) {
    const v = f.rev === 'v', R = f.R;
    for (const x of [-R, R]) for (const w of [-R, R]) for (const a of [f.a0, f.a1]) {
      const s = v ? x : a, t = v ? a : x, P = [0, 1, 2].map(i => f.U[i] * s + f.V[i] * t + f.N[i] * (f.off + w));
      for (let i = 0; i < 3; i++) { b[i] = Math.min(b[i], P[i]); b[i + 3] = Math.max(b[i + 3], P[i]); }
    }
    f.axv.forEach(a => v ? addCand(cand, f, null, a, null) : addCand(cand, f, a, null, null));
    for (const x of [-R, R]) { v ? addCand(cand, f, x, null, null) : addCand(cand, f, null, x, null); addCand(cand, f, null, null, f.off + x); }
  }
  function addCand(cand, f, s, t, w) {''')

# GLSL
rep('''      let code = `float ${nm}_f${idx}(vec3 p){ float s=dot(p,${V3(f.U)}), t=dot(p,${V3(f.V)}), w=dot(p,${V3(f.N)}); float m=1e9, e; int c=0;\\n`;''',
    '''      let code = `float ${nm}_f${idx}(vec3 p){ float s=dot(p,${V3(f.U)}), t=dot(p,${V3(f.V)}), w=dot(p,${V3(f.N)}); float m=1e9, e; int c=0;\\n`;
      if (f.rev) code += f.rev === 'v' ? ` s=${F(f.sg)}*length(vec2(s,w-${F(f.off)}));\\n` : ` t=${F(f.sg)}*length(vec2(t,w-${F(f.off)}));\\n`;''')
rep('''      code += ` float d2=(c%2==1)?-m:m; return ext(d2,w,${F(f.w0)},${F(f.w1)}); }\\n`;''',
    '''      code += ` float d2=(c%2==1)?-m:m; ` + (f.rev ? 'return d2; }\\n' : f.capR ? `return extR(d2,w,${F(f.w0)},${F(f.w1)},${F(f.capR)},${F(f.capM)}); }\\n` : `return ext(d2,w,${F(f.w0)},${F(f.w1)}); }\\n`);''')
rep('''float ext(float d2, float w, float w0, float w1){ float c=(w0+w1)*.5, h=(w1-w0)*.5; vec2 q=vec2(d2, abs(w-c)-h); return min(max(q.x,q.y),0.)+length(max(q,0.)); }
''', '''float ext(float d2, float w, float w0, float w1){ float c=(w0+w1)*.5, h=(w1-w0)*.5; vec2 q=vec2(d2, abs(w-c)-h); return min(max(q.x,q.y),0.)+length(max(q,0.)); }
float extR(float d2, float w, float a, float b, float r, float m){ float A=a, B=b; if(m>.5) A=a-r; else if(m<-.5) B=b+r; float c=(A+B)*.5, h=(B-A)*.5; vec2 q=vec2(d2+r, abs(w-c)-(h-r)); float d=min(max(q.x,q.y),0.)+length(max(q,0.))-r; if(m>.5) d=max(d,a-w); else if(m<-.5) d=max(d,w-b); return d; }
''')
rep('''  return { glslAsm, frame, planeName, fmt, compile, compileFeature, compileEnt, entBounds, npolyPts, inside, sdf, analyze, compare, glsl, wRange, roughBox, P, E, boss, cut, dot, in2, sd2 };''',
    '''  return { glslAsm, frame, planeName, fmt, compile, compileFeature, compileEnt, entBounds, npolyPts, inside, sdf, analyze, compare, glsl, wRange, roughBox, P, E, boss, cut, dot, in2, sd2, inFeat, sdFeat, filletPoly };''')

# ---------------- MISE EN PLAN ----------------
rep('''  featIv(cf, fi, P, a) { /* intervalles [t0,t1,b0,b1] de la fonction le long de l'axe a passant par P */
    const na = this.axisOf(cf.N), res = [];''', '''  featIvNum(cf, fi, P, a) { /* révolution ou congé : intervalles trouvés numériquement le long du rayon */
    if (!cf._bb) { const rb = G.roughBox([cf.op === 'cut' ? Object.assign({}, cf, { op: 'boss' }) : cf]); cf._bb = rb ? rb.box : [0, 0, 0, 0, 0, 0]; }
    const bb = cf._bb, res = [];
    for (let i = 0; i < 3; i++) if (i !== a && (P[i] < bb[i] - 1e-6 || P[i] > bb[i + 3] + 1e-6)) return res;
    const lo = Math.max(bb[a], -5e3) - .01, hi = Math.min(bb[a + 3], 5e3) + .01, n = Math.min(1500, Math.max(60, Math.ceil((hi - lo) / .25)));
    const Q = x => { const p = P.slice(); p[a] = x; return p; }, ins = x => G.inFeat(cf, ...Q(x));
    const bnd = x => { const p = Q(x), e = .02, g = [0, 1, 2].map(i => { const p1 = p.slice(), p2 = p.slice(); p1[i] += e; p2[i] -= e; return G.sdFeat(cf, p1) - G.sdFeat(cf, p2); });
      const l = Math.hypot(...g) || 1, nn = g.map(v => v / l), k = nn.map(Math.abs), ax = k.indexOf(Math.max(...k)), sm = k[ax] < 0.999;
      return { id: fi * 100000 + 30000 + (sm ? 0 : 1 + ax * 2 + (nn[ax] > 0 ? 1 : 0)), n: nn, smooth: sm }; };
    let prev = ins(lo), x0 = lo, start = null;
    for (let i = 1; i <= n; i++) { const x1 = lo + (hi - lo) * i / n, cur = ins(x1);
      if (cur !== prev) { let A = x0, B = x1; for (let k = 0; k < 26; k++) { const m = (A + B) / 2; if (ins(m) === prev) A = m; else B = m; } const xb = (A + B) / 2;
        if (cur) start = xb; else if (start !== null && xb - start > 1e-7) { res.push([start, xb, bnd(start), bnd(xb)]); start = null; } prev = cur; }
      x0 = x1; }
    return res;
  },
  featIv(cf, fi, P, a) { /* intervalles [t0,t1,b0,b1] de la fonction le long de l'axe a passant par P */
    if (cf.rev || cf.capR) return this.featIvNum(cf, fi, P, a);
    const na = this.axisOf(cf.N), res = [];''')
rep('''    C.forEach(cf => {
      const na = this.axisOf(cf.N), lo = cf.N[na] > 0 ? box[na] : -box[na + 3]''', '''    C.forEach(cf => {
      if (cf.rev) return;
      const na = this.axisOf(cf.N), lo = cf.N[na] > 0 ? box[na] : -box[na + 3]''')
rep('''CAD.C.forEach(cf => { if (cf.op !== 'cut' && cf.op !== 'boss') return; cf.ents.forEach(e => { if (e.k !== 'c') return;''',
    '''CAD.C.forEach(cf => { if ((cf.op !== 'cut' && cf.op !== 'boss') || cf.rev) return; cf.ents.forEach(e => { if (e.k !== 'c') return;''')

# ---------------- INTERFACE ----------------
rep('''          <div class="seg wide"><button class="btn" data-act="fd-op" data-v="boss">Bossage</button><button class="btn" data-act="fd-op" data-v="cut">Enl&egrave;vement</button></div>''',
    '''          <div class="seg wide"><button class="btn" data-act="fd-op" data-v="boss">Bossage</button><button class="btn" data-act="fd-op" data-v="cut">Enl&egrave;vement</button></div>
          <div class="seg wide" id="fdKindRow" style="margin-top:6px"><button class="btn" data-act="fd-kind" data-v="ext">Extrusion</button><button class="btn" data-act="fd-kind" data-v="rev">R&eacute;volution</button></div>
          <div class="fld-l hidden" id="fdAxRow"><span>Axe</span><div class="seg"><button class="btn sm" data-act="fd-ax" data-v="v">Vertical</button><button class="btn sm" data-act="fd-ax" data-v="u">Horizontal</button></div></div>
          <div class="muted hidden" id="fdRevNote" style="margin:2px 0 6px;font-size:12.5px">Le profil fait un tour complet autour d&rsquo;un axe de l&rsquo;esquisse passant par l&rsquo;origine. Dessine-le d&rsquo;un seul c&ocirc;t&eacute; de l&rsquo;axe.</div>''')
rep('''          <div class="row2"><button class="btn" data-act="fd-cancel">Annuler</button><button class="btn primary" data-act="fd-ok">Valider</button></div>
        </div>''', '''          <div class="row2"><button class="btn" data-act="fd-cancel">Annuler</button><button class="btn primary" data-act="fd-ok">Valider</button></div>
        </div>
        <div id="filDlg" class="floating hidden">
          <div class="fl-title">Cong&eacute; : arrondir des ar&ecirc;tes</div>
          <label class="fld"><span>Fonction</span><select id="filTgt" style="width:170px"></select></label>
          <label class="fld"><span>Angles du contour</span><input id="filRc" inputmode="decimal"><em>mm</em></label>
          <label class="fld"><span>Ar&ecirc;tes de la face d&rsquo;arriv&eacute;e</span><input id="filRt" inputmode="decimal"><em>mm</em></label>
          <div class="muted" style="margin:2px 0 6px;font-size:12.5px">Rayon 0 = ar&ecirc;te vive. Angles du contour : les coins de l&rsquo;esquisse. Face d&rsquo;arriv&eacute;e : le bord du dessus d&rsquo;un bossage, le fond d&rsquo;un enl&egrave;vement.</div>
          <div class="row2"><button class="btn" data-act="fil-cancel">Annuler</button><button class="btn primary" data-act="fil-ok">Valider</button></div>
        </div>''')
rep('''      <button class="btn part-only hidden" data-act="sim-open">''', '''      <button class="btn part-only" data-act="fil-open" title="Arrondir des ar&ecirc;tes"><svg viewBox="0 0 24 24"><path d="M4 20V11a7 7 0 0 1 7-7h9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 4h4M4 4v4" stroke="currentColor" stroke-width="1.4" stroke-dasharray="1.5 1.5"/></svg>Cong&eacute;</button>
      <button class="btn part-only hidden" data-act="sim-open">''')
rep('''body.locked [data-act="new-sketch"],''', '''body.locked [data-act="new-sketch"],body.locked [data-act="fil-open"],''')

rep('''    $('#featDlg').addEventListener('input', () => this.readDlg());''', '''    $('#featDlg').addEventListener('input', () => this.readDlg());
    $('#filDlg').addEventListener('input', e => { if (e.target.id !== 'filTgt') this.readFil(); });
    $('#filTgt').addEventListener('change', e => this.openFil(+e.target.value));''')

rep('''  featName(f, i) {
    const n = this.model.features.slice(0, i + 1).filter(g => g.op === f.op).length;
    return (f.op === 'boss' ? 'Bossage ' : 'Enlèvement ') + n;
  },''', '''  featName(f, i) {
    const n = this.model.features.slice(0, i + 1).filter(g => g.op === f.op && !g.rev === !f.rev).length;
    return (f.rev ? (f.op === 'boss' ? 'Révolution ' : 'Enlèvement par révolution ') : (f.op === 'boss' ? 'Bossage ' : 'Enlèvement ')) + n;
  },''')
rep('''      const depth = f.op === 'cut' && f.thru ? 'à travers tout' : G.fmt(f.depth) + ' mm' + (f.dir === 0 ? ' sym.' : f.dir === -1 ? ' inv.' : '');''',
    '''      const fl = f.fil && !f.rev && (f.fil.rc > 0 || f.fil.rt > 0) ? ' · congé R' + G.fmt(Math.max(f.fil.rc || 0, f.fil.rt || 0)) : '';
      const depth = (f.rev ? 'tour complet, axe ' + (f.rev === 'v' ? 'vertical' : 'horizontal') : f.op === 'cut' && f.thru ? 'à travers tout' : G.fmt(f.depth) + ' mm' + (f.dir === 0 ? ' sym.' : f.dir === -1 ? ' inv.' : '')) + fl;''')
rep('''        <div class="fic">${f.op === 'boss' ? ICON_BOSS : ICON_CUT}</div>''', '''        <div class="fic">${f.rev ? (f.op === 'boss' ? ICON_REV : ICON_REVCUT) : f.op === 'boss' ? ICON_BOSS : ICON_CUT}</div>''')
rep('''<button class="btn sm" data-act="edit-feat" data-i="${i}">Profondeur</button>''', '''<button class="btn sm" data-act="edit-feat" data-i="${i}">Paramètres</button>${f.rev ? '' : `<button class="btn sm" data-act="fil-open" data-i="${i}">Congé</button>`}''')
rep('''    const editing = ['new-sketch', 'edit-sketch', 'edit-feat', 'del-feat', 'hide-feat', 'new-file', 'open-file', 'sim-run', 'sim-pick'];''',
    '''    const editing = ['new-sketch', 'edit-sketch', 'edit-feat', 'del-feat', 'hide-feat', 'new-file', 'open-file', 'sim-run', 'sim-pick', 'fil-open'];''')
rep('''      case 'fd-dir': this.pending.dir = +b.dataset.v; this.syncDlg(); this.rebuild(); break;''', '''      case 'fd-dir': this.pending.dir = +b.dataset.v; this.syncDlg(); this.rebuild(); break;
      case 'fd-kind': if (b.dataset.v === 'rev') this.pending.rev = this.pending.rev || 'v'; else delete this.pending.rev; this.syncDlg(); this.rebuild(); break;
      case 'fd-ax': this.pending.rev = b.dataset.v; this.syncDlg(); this.rebuild(); break;
      case 'fil-open': if (this.mode !== '3d' || this.pending) return; this.openFil(isFinite(i) ? i : this.sel); break;
      case 'fil-ok': this.filDone(); break;
      case 'fil-cancel': this.pending = null; this.editIdx = -1; $('#filDlg').classList.add('hidden'); this.rebuild(true); break;''')
rep('''    $('#fdTitle').textContent = p.op === 'boss' ? 'Bossage (ajout de matière)' : 'Enlèvement de matière';
  },''', '''    $('#fdTitle').textContent = p.rev ? (p.op === 'boss' ? 'Révolution (ajout de matière)' : 'Enlèvement par révolution') : p.op === 'boss' ? 'Bossage (ajout de matière)' : 'Enlèvement de matière';
    $$('[data-act="fd-kind"]').forEach(b => b.classList.toggle('on', (b.dataset.v === 'rev') === !!p.rev));
    $$('[data-act="fd-ax"]').forEach(b => b.classList.toggle('on', b.dataset.v === p.rev));
    ['fdAxRow', 'fdRevNote'].forEach(k => $('#' + k).classList.toggle('hidden', !p.rev));
    if (p.rev) ['fdDepthRow', 'fdDirRow', 'fdThruRow'].forEach(k => $('#' + k).classList.add('hidden'));
    else ['fdDepthRow', 'fdDirRow'].forEach(k => $('#' + k).classList.remove('hidden'));
  },
  /* ---------- congé ---------- */
  openFil(i) {
    const F = this.model.features, ok = j => F[j] && !F[j].rev && !F[j].hidden;
    if (!ok(i)) i = F.findIndex((f, j) => ok(j));
    if (i < 0) { toast('Crée d\\u2019abord un bossage ou un enlèvement.', 'warn'); return; }
    this.editIdx = i; this.pending = JSON.parse(JSON.stringify(F[i]));
    if (!this.pending.fil) this.pending.fil = { rc: 0, rt: 0 };
    $('#filTgt').innerHTML = F.map((f, j) => ok(j) ? `<option value="${j}" ${j === i ? 'selected' : ''}>${this.featName(f, j)}</option>` : '').join('');
    $('#filRc').value = String(this.pending.fil.rc || 0).replace('.', ','); $('#filRt').value = String(this.pending.fil.rt || 0).replace('.', ',');
    $('#filDlg').classList.remove('hidden'); this.rebuild();
  },
  readFil() {
    if (!this.pending) return; const v = id => { const x = parseFloat($(id).value.replace(',', '.')); return isFinite(x) && x > 0 ? x : 0; };
    this.pending.fil = { rc: v('#filRc'), rt: v('#filRt') }; this.rebuild();
  },
  filDone() {
    const p = this.pending; if (!p) return;
    if (!(p.fil.rc > 0) && !(p.fil.rt > 0)) delete p.fil;
    this.commit(); this.model.features[this.editIdx] = p;
    this.pending = null; this.editIdx = -1; $('#filDlg').classList.add('hidden'); this.sel = -1; this.rebuild();
  },''')
rep('''const ICON_CUT = ''', '''const ICON_REV = '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="6" rx="6" ry="2.4" fill="#cfe0f5" stroke="#1f4e8c" stroke-width="1.6"/><path d="M6 6v12c0 1.3 2.7 2.4 6 2.4s6-1.1 6-2.4V6" fill="#cfe0f5" stroke="#1f4e8c" stroke-width="1.6"/><path d="M12 2v20" stroke="#1f4e8c" stroke-width="1.2" stroke-dasharray="2 1.6"/></svg>';
const ICON_REVCUT = '<svg viewBox="0 0 24 24"><path d="M4 16l8 4 8-4V8l-8-4-8 4z" fill="#f7dccb" stroke="#a5461b" stroke-width="1.6"/><ellipse cx="12" cy="9" rx="3.6" ry="1.6" fill="#fff" stroke="#a5461b" stroke-width="1.4"/><path d="M12 3v16" stroke="#a5461b" stroke-width="1.2" stroke-dasharray="2 1.6"/></svg>';
const ICON_CUT = ''')
rep('''<li>Valider, puis Bossage ou Enlèvement</li></ol>''', '''<li>Valider, puis Bossage ou Enlèvement</li></ol>
    <div class="help-grid"><div><b>Révolution</b><span>le profil tourne autour d’un axe de l’esquisse</span></div><div><b>Congé</b><span>arrondit les angles ou les bords d’une fonction</span></div></div>''')

files = sorted(glob.glob(os.path.join(HUB, '02_tp_cao*.html')) + glob.glob(os.path.join(HUB, '02b_logiciel_cao.html')))
for f in files:
    t = open(f, encoding='utf-8').read()
    if 'filletPoly' in t or 'const G = (() => {' not in t: print('ignoré', os.path.basename(f)); continue
    for a, b in R:
        assert a in t, (os.path.basename(f), a[:70])
        t = t.replace(a, b, 1)
    open(f, 'w', encoding='utf-8').write(t); print('ok', os.path.basename(f))
