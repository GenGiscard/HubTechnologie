# Vérification : une pièce dont l'esquisse est tournée dans son plan (ex. hexagone dessiné à 15°)
# doit être reconnue. Si l'encombrement ne correspond pas, on essaie de réaligner les esquisses
# (toutes sur le même plan) sur les directions de leurs côtés, puis on recompare.
import glob
A = "    if (!cands.length) return res;\n    res.bboxOk = true;"
A2 = """    if (!cands.length) { const al = alignTry(studentModel, targetModel, T); return al || res; }
    res.bboxOk = true;"""
FN = r"""  /* réalignement d'une pièce dont les esquisses sont tournées dans leur plan */
  function alignTry(model, targetModel, T) {
    if (!model || !model.features || model._aligned) return null;
    const feats = model.features.filter(f => !f.hidden && f.sketch && f.sketch.ents.length);
    if (!feats.length || feats.some(f => f.rev)) return null;
    const n0 = feats[0].sketch.plane.n.join(); if (feats.some(f => f.sketch.plane.n.join() !== n0)) return null;
    const angs = [];
    const edges = pts => { for (let i = 0; i < pts.length; i++) { const p = pts[i], q = pts[(i + 1) % pts.length]; angs.push(Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI); } };
    feats.forEach(f => f.sketch.ents.forEach(e => { if (e.t === 'npoly') edges(npolyPts(e)); else if (e.t === 'poly') edges(e.pts); else if (e.t === 'oblong') angs.push(e.a || 0); }));
    const th = [];
    angs.forEach(a => { let t = -(((a % 90) + 90) % 90); if (t < -45) t += 90; if (Math.abs(t) < 0.05) return; if (!th.some(x => Math.abs(x - t) < 0.5)) th.push(t); });
    for (const t of th.slice(0, 6)) {
      const r = t * Math.PI / 180, c = Math.cos(r), s = Math.sin(r), R2 = p => [p[0] * c - p[1] * s, p[0] * s + p[1] * c];
      const rot = e => { switch (e.t) {
        case 'rect': return { t: 'poly', pts: [[e.x, e.y], [e.x + e.w, e.y], [e.x + e.w, e.y + e.h], [e.x, e.y + e.h]].map(R2) };
        case 'circle': { const q = R2([e.cx, e.cy]); return { ...e, cx: q[0], cy: q[1] }; }
        case 'npoly': case 'oblong': { const q = R2([e.cx, e.cy]); return { ...e, cx: q[0], cy: q[1], a: (e.a || 0) + t }; }
        case 'poly': return { t: 'poly', pts: e.pts.map(R2) };
      } return e; };
      const m2 = { _aligned: true, features: model.features.map(f => f.hidden || !f.sketch ? f : { ...f, sketch: { ...f.sketch, ents: f.sketch.ents.map(rot) } }) };
      const res = compare(m2, targetModel, T);
      if (res.bboxOk) {
        if (res.markers && res.markers.length) { const fr = frame(feats[0].sketch.plane.n), nn = feats[0].sketch.plane.n;
          res.markers = res.markers.map(P => { const a = dot(P, fr.u), b = dot(P, fr.v), w = dot(P, nn), ci = Math.cos(-r), si = Math.sin(-r), a2 = a * ci - b * si, b2 = a * si + b * ci;
            return [0, 1, 2].map(i => fr.u[i] * a2 + fr.v[i] * b2 + nn[i] * w); }); }
        return res;
      }
    }
    return null;
  }
  function compare(studentModel, targetModel, tA) {"""
B = "  function compare(studentModel, targetModel, tA) {"
n = 0
for f in sorted(glob.glob('/home/claude/hubtechnologie/*.html')):
    s = open(f, encoding='utf-8').read()
    if A not in s or 'alignTry' in s: continue
    assert s.count(B) == 1, f
    s = s.replace(A, A2).replace(B, FN, 1); open(f, 'w', encoding='utf-8').write(s); n += 1
print(n, 'fichiers')
