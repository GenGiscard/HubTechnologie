# Congé : le rendu 3D (lancer de rayons GLSL) devenait très lent.
# Chaque sommet arrondi était remplacé par 7 points, et chaque polygone était codé dans le shader
# comme un tableau constant parcouru par une boucle (indexation dynamique) : compilation de
# plusieurs dizaines de secondes et images très lentes sur les PC du collège.
# Correctif (rendu seulement, l'analyse et la vérification gardent la géométrie exacte) :
#  - rectangle arrondi : distance exacte « boîte arrondie » (une seule ligne) ;
#  - polygone convexe arrondi : polygone décalé vers l'intérieur puis distance - r ;
#  - tous les polygones : code GLSL déroulé, sans tableau ni boucle.
#  - la prévisualisation attend 150 ms de pause dans la saisie avant de recompiler le shader.
import glob, sys, os
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..')

R_OLD = """  function roundEnt(e, r) {
    if (e.k === 'r') return { k: 'p', pts: filletPoly([[e.cx - e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy + e.hy], [e.cx - e.hx, e.cy + e.hy]], r) };
    if (e.k === 'p') return { k: 'p', pts: filletPoly(e.pts, r) };
    return e;
  }"""
R_NEW = """  /* rendu rapide d'un polygone convexe arrondi : polygone décalé de r vers l'intérieur (null si impossible) */
  function insetConvex(pts, r) {
    const n = pts.length; if (n < 3 || !(r > 0)) return null;
    let sgn = 0;
    for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], c = pts[(i + 2) % n];
      const cr = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]); if (Math.abs(cr) < 1e-9) return null;
      const s = Math.sign(cr); if (sgn && s !== sgn) return null; sgn = s; }
    for (let i = 0; i < n; i++) { const v = pts[i], p = pts[(i - 1 + n) % n], q = pts[(i + 1) % n];
      const L1 = Math.hypot(p[0] - v[0], p[1] - v[1]), L2 = Math.hypot(q[0] - v[0], q[1] - v[1]); if (L1 < 1e-9 || L2 < 1e-9) return null;
      const co = ((p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])) / (L1 * L2), th = Math.acos(Math.max(-1, Math.min(1, co)));
      if (r / Math.tan(th / 2) > 0.49 * Math.min(L1, L2)) return null; }
    const Ls = [];
    for (let i = 0; i < n; i++) { const a = pts[i], b = pts[(i + 1) % n], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy);
      Ls.push([a[0] - dy / l * sgn * r, a[1] + dx / l * sgn * r, dx, dy]); }
    const out = [];
    for (let i = 0; i < n; i++) { const l1 = Ls[(i - 1 + n) % n], l2 = Ls[i], den = l1[2] * l2[3] - l1[3] * l2[2]; if (Math.abs(den) < 1e-12) return null;
      const t = ((l2[0] - l1[0]) * l2[3] - (l2[1] - l1[1]) * l2[2]) / den; out.push([l1[0] + l1[2] * t, l1[1] + l1[3] * t]); }
    return { k: 'po', pts: out, o: r };
  }
  function roundEnt(e, r) {
    if (e.k === 'r') { const out = { k: 'p', pts: filletPoly([[e.cx - e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy - e.hy], [e.cx + e.hx, e.cy + e.hy], [e.cx - e.hx, e.cy + e.hy]], r) };
      const rr = Math.min(r, 0.98 * Math.min(e.hx, e.hy)); if (rr > 0) out.gl = { k: 'rr', cx: e.cx, cy: e.cy, hx: e.hx, hy: e.hy, r: rr }; return out; }
    if (e.k === 'p') { const out = { k: 'p', pts: filletPoly(e.pts, r) }; const g = insetConvex(e.pts, r); if (g) out.gl = g; return out; }
    return e;
  }"""

G_OLD_START = "        else {\n          const pn = 'poly' + (PC++), N = e.pts.length;"
G_OLD_END = "          ex = `${pn}(vec2(s,t))`;\n        }"
G_NEW = r"""        else if (e.gl && e.gl.k === 'rr') { const g = e.gl; ex = `(sdBox2(vec2(s,t)-vec2(${F(g.cx)},${F(g.cy)}),vec2(${F(g.hx - g.r)},${F(g.hy - g.r)}))-${F(g.r)})`; }
        else {
          const po = e.gl && e.gl.k === 'po', pts = po ? e.gl.pts : e.pts, pn = 'poly' + (PC++), N = pts.length; let pb = '';
          for (let i = 0, j = N - 1; i < N; j = i++) {
            const vi = pts[i], vj = pts[j], dx = vj[0] - vi[0], dy = vj[1] - vi[1], ll = dx * dx + dy * dy; if (ll < 1e-12) continue;
            pb += ` E=vec2(${F(dx)},${F(dy)}); W=p-vec2(${F(vi[0])},${F(vi[1])}); B=W-E*clamp(dot(W,E)*${(1 / ll).toExponential(7)},0.,1.); d=min(d,dot(B,B)); cc=bvec3(p.y>=${F(vi[1])},p.y<${F(vj[1])},E.x*W.y>E.y*W.x); if(all(cc)||all(not(cc))) sg=-sg;\n`;
          }
          fns += `float ${pn}(vec2 p){ float d=1e20, sg=1.; vec2 E,W,B; bvec3 cc;\n${pb} return sg*sqrt(d)${po ? '-' + F(e.gl.o) : ''}; }\n`;
          ex = `${pn}(vec2(s,t))`;
        }"""

B_OLD = "clearTimeout(this.rt); this.rt = setTimeout(() => { if (this.ws === 'part') this.vw.setModel(C); }, 10);"
B_NEW = "clearTimeout(this.rt); this.rt = setTimeout(() => { if (this.ws === 'part') this.vw.setModel(C); }, this.pending ? 150 : 10);"

n = 0
for f in sorted(glob.glob(os.path.join(D, '*.html'))):
    s = open(f, encoding='utf-8').read()
    if 'function filletPoly' not in s or 'function insetConvex' in s: continue
    assert s.count(R_OLD) == 1, f
    s = s.replace(R_OLD, R_NEW)
    a = s.index(G_OLD_START); b = s.index(G_OLD_END, a) + len(G_OLD_END)
    s = s[:a] + G_NEW + s[b:]
    if B_OLD in s: s = s.replace(B_OLD, B_NEW)
    open(f, 'w', encoding='utf-8').write(s); n += 1
    print('corrigé :', os.path.basename(f))
print(n, 'fichiers')
