# Optimisation générale du rendu 3D de CAO Studio (lancer de rayons GLSL) :
#  1. boîte englobante : les rayons qui ne touchent pas la boîte de la pièce ne sont plus calculés,
#     et la marche commence à l'entrée de la boîte (le fond de l'écran ne coûte presque plus rien) ;
#  2. chaque fonction (bossage, enlèvement) a sa propre boîte : elle n'est calculée que si elle peut
#     changer la distance (résultat strictement identique, beaucoup moins de calcul avec plusieurs trous) ;
#  3. résolution adaptative pendant qu'on tourne la pièce (selon la vitesse réelle du PC), image nette au repos ;
#  4. le shader n'est plus recompilé si la pièce n'a pas changé ; animation des vues en basse résolution.
import glob, sys, os
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '..', '..')
R = []  # (ancien, nouveau, obligatoire)
R.append(("uniform float uCutOn,uCutC; uniform vec3 uCutN;\n",
          "uniform float uCutOn,uCutC; uniform vec3 uCutN; uniform float uBOn; uniform vec3 uB0,uB1;\nfloat sdBox3(vec3 p, vec3 b){ vec3 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.); }\n", True))
R.append(("  float t=0.; bool hit=false; float mr=1e9;\n  for(int i=0;i<220;i++){\n    vec3 p=ro+rd*t; float d=mapC(p);",
          "  float t=0., tE=uFar; bool hit=false, skip=false; float mr=1e9;\n"
          "  if(uBOn>.5){ vec3 rr=vec3(abs(rd.x)<1e-7?1e-7:rd.x,abs(rd.y)<1e-7?1e-7:rd.y,abs(rd.z)<1e-7?1e-7:rd.z), i0=(uB0-ro)/rr, i1=(uB1-ro)/rr, a0=min(i0,i1), a1=max(i0,i1);\n"
          "    float tn=max(max(a0.x,a0.y),a0.z), tf=min(min(a1.x,a1.y),a1.z); if(tf<max(tn,0.)) skip=true; t=max(tn,0.); tE=min(tf,uFar); }\n"
          "  for(int i=0;i<220;i++){\n    if(skip) break;\n    vec3 p=ro+rd*t; float d=mapC(p);", True))
R.append(("    t+=d*.92; if(t>uFar) break;", "    t+=d*.92; if(t>tE) break;", True))
# boîte de chaque fonction
R.append(("      fns += code;\n      body += f.op === 'boss' ? `d=min(d,${nm}_f${idx}(p));\\n` : `d=max(d,-${nm}_f${idx}(p));\\n`;",
          "      fns += code;\n      const fb = !f.rev && featBox(f);\n"
          "      if (!fb || idx === 0) body += f.op === 'boss' ? `d=min(d,${nm}_f${idx}(p));\\n` : `d=max(d,-${nm}_f${idx}(p));\\n`;\n"
          "      else { const bx = `sdBox3(vec3(dot(p,${V3(f.U)}),dot(p,${V3(f.V)}),dot(p,${V3(f.N)}))-${V3(fb[0])},${V3(fb[1])})`;\n"
          "        body += f.op === 'boss' ? `if(${bx}<d) d=min(d,${nm}_f${idx}(p));\\n` : `if(${bx}<-d) d=max(d,-${nm}_f${idx}(p));\\n`; }", True))
R.append(("  function glslPart(C, nm) {",
          "  /* boîte d'une fonction dans son repère (s, t, w) : centre et demi-tailles, ou null */\n"
          "  function featBox(f) {\n"
          "    let a = 1e9, b = 1e9, c = -1e9, d = -1e9;\n"
          "    for (const e of f.ents) {\n"
          "      const bb = e.k === 'r' ? [e.cx - e.hx, e.cy - e.hy, e.cx + e.hx, e.cy + e.hy] : e.k === 'c' ? [e.cx - e.r, e.cy - e.r, e.cx + e.r, e.cy + e.r] :\n"
          "        e.k === 's' ? [Math.min(e.ax, e.bx) - e.r, Math.min(e.ay, e.by) - e.r, Math.max(e.ax, e.bx) + e.r, Math.max(e.ay, e.by) + e.r] :\n"
          "          e.pts ? e.pts.reduce((q, p) => [Math.min(q[0], p[0]), Math.min(q[1], p[1]), Math.max(q[2], p[0]), Math.max(q[3], p[1])], [1e9, 1e9, -1e9, -1e9]) : null;\n"
          "      if (!bb) return null; a = Math.min(a, bb[0]); b = Math.min(b, bb[1]); c = Math.max(c, bb[2]); d = Math.max(d, bb[3]);\n"
          "    }\n"
          "    if (!(c > a) || !(d > b) || !isFinite(f.w0) || !isFinite(f.w1)) return null;\n"
          "    const m = 0.01; return [[(a + c) / 2, (b + d) / 2, (f.w0 + f.w1) / 2], [(c - a) / 2 + m, (d - b) / 2 + m, Math.abs(f.w1 - f.w0) / 2 + m]];\n"
          "  }\n"
          "  function glslPart(C, nm) {", True))
# Viewer
R.append(("  setModel(C) { this.C = C; this.asm = false; this.build(G.glsl(C)); }\n  setAssembly(list) { this.C = []; this.asm = true; this.build(G.glslAsm(list)); }",
          "  setModel(C) { this.C = C; this.asm = false;\n"
          "    let bx = null; try { const rb = C.length ? G.roughBox(C) : null; if (rb) { const b = rb.box, pad = 1 + 0.04 * Math.hypot(b[3] - b[0], b[4] - b[1], b[5] - b[2]); bx = [b[0] - pad, b[1] - pad, b[2] - pad, b[3] + pad, b[4] + pad, b[5] + pad]; } } catch (e) { bx = null; }\n"
          "    this.box = bx; this.build(G.glsl(C)); }\n"
          "  setAssembly(list) { this.C = []; this.asm = true; this.box = null; this.build(G.glslAsm(list)); }", True))
R.append(("    const gl = this.gl;\n    const src = FS_HEAD + code + FS_MAIN;",
          "    const gl = this.gl;\n    if (this.pr && code === this.code) { this.req(); return; }\n    const src = FS_HEAD + code + FS_MAIN;", True))
R.append(("    if (this.pr) gl.deleteProgram(this.pr);\n    this.pr = pr; this.U = {};",
          "    if (this.pr) gl.deleteProgram(this.pr);\n    this.pr = pr; this.code = code; this.U = {};", True))
R.append(("'uCutOn', 'uCutC', 'uCutN']", "'uCutOn', 'uCutC', 'uCutN', 'uBOn', 'uB0', 'uB1']", True))
R.append(("    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);", "    const dpr = Math.min(window.devicePixelRatio || 1, 1.25);", True))
R.append(("    const gl = this.gl, sc = this.lowres ? 0.5 : this.dpr;",
          "    const gl = this.gl, now = performance.now();\n"
          "    if (!this.iq) this.iq = Math.min(0.6, this.dpr);\n"
          "    if (this.lowres) { const dt = this.lastLow ? now - this.lastLow : 0; if (dt > 0 && dt < 300) { if (dt > 42) this.iq = Math.max(0.22, this.iq * 0.86); else if (dt < 22) this.iq = Math.min(this.dpr, this.iq * 1.05); } this.lastLow = now; } else this.lastLow = 0;\n"
          "    const sc = this.lowres ? this.iq : this.dpr;", True))
R.append(("    const ct = this.cut; gl.uniform1f(U.uCutOn, ct ? 1 : 0);",
          "    const bx = this.box; gl.uniform1f(U.uBOn, bx ? 1 : 0); if (bx) { gl.uniform3f(U.uB0, bx[0], bx[1], bx[2]); gl.uniform3f(U.uB1, bx[3], bx[4], bx[5]); }\n"
          "    const ct = this.cut; gl.uniform1f(U.uCutOn, ct ? 1 : 0);", True))
R.append(("      c.yaw = y0 + dy * e; c.pitch = p0 + (pitch - p0) * e; this.draw();\n      if (k < 1) requestAnimationFrame(step);",
          "      c.yaw = y0 + dy * e; c.pitch = p0 + (pitch - p0) * e; this.lowres = k < 1; this.draw();\n      if (k < 1) requestAnimationFrame(step);", True))

# variantes du moteur plus ancien (sans plan de coupe)
ALT = {
 0: ("uniform vec3 uFO,uFS,uFN;\n", "uniform vec3 uFO,uFS,uFN; uniform float uBOn; uniform vec3 uB0,uB1;\nfloat sdBox3(vec3 p, vec3 b){ vec3 q=abs(p)-b; return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.); }\n"),
 1: (R[1][0].replace('mapC(p)', 'map(p)'), R[1][1].replace('mapC(p)', 'map(p)')),
 8: ("'uFS', 'uFN']", "'uFS', 'uFN', 'uBOn', 'uB0', 'uB1']"),
 11: ("    gl.uniform1f(U.uFocal, b.focal);", "    const bx = this.box; gl.uniform1f(U.uBOn, bx ? 1 : 0); if (bx) { gl.uniform3f(U.uB0, bx[0], bx[1], bx[2]); gl.uniform3f(U.uB1, bx[3], bx[4], bx[5]); }\n    gl.uniform1f(U.uFocal, b.focal);"),
}
n = 0
for f in sorted(glob.glob(os.path.join(D, '*.html'))):
    s = open(f, encoding='utf-8').read()
    if 'const FS_MAIN' not in s or 'function featBox' in s: continue
    ok = True; rules = []
    for k, (a, b, req) in enumerate(R):
        if s.count(a) != 1 and k in ALT and s.count(ALT[k][0]) == 1: a, b = ALT[k]
        c = s.count(a)
        if c != 1:
            print('  ?', os.path.basename(f), 'motif introuvable ou multiple (', c, ') :', a[:60].replace('\n', ' ')); ok = False; break
        rules.append((a, b))
    if not ok: continue
    for a, b in rules: s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s); n += 1; print('optimisé :', os.path.basename(f))
print(n, 'fichiers')
