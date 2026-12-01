# Enlèvement de matière : si le sens choisi part hors de la matière (il ne creuserait rien),
# on l'inverse automatiquement et on prévient l'élève.
import glob, sys
METH = r"""  fixCutDir(msg) {
    const f = this.pending; if (!f || f.op !== 'cut' || f.thru || !f.dir || f.rev || !f.sketch.ents.length) return;
    const C = G.compile({ features: this.model.features.filter((g, j) => this.editIdx < 0 || j < this.editIdx) }); if (!C.length) return;
    const pl = f.sketch.plane, fr = G.frame(pl.n), b = G.entBounds(f.sketch.ents[0]);
    const s = (b[0] + b[2]) / 2, t = (b[1] + b[3]) / 2, P = w => [0, 1, 2].map(i => fr.u[i] * s + fr.v[i] * t + pl.n[i] * w);
    const dessous = G.inside(C, ...P(pl.off - 0.05)), dessus = G.inside(C, ...P(pl.off + 0.05));
    if ((f.dir === -1 && dessus && !dessous) || (f.dir === 1 && dessous && !dessus)) {
      f.dir = -f.dir; if (msg) toast('Sens corrigé : l’enlèvement doit partir dans la matière, sinon il ne creuse rien.', 'warn');
    }
  },
"""
A = "case 'fd-dir': this.pending.dir = +b.dataset.v; this.syncDlg(); this.rebuild(); break;"
A2 = "case 'fd-dir': this.pending.dir = +b.dataset.v; this.fixCutDir(true); this.syncDlg(); this.rebuild(); break;"
B = "    this.pending.thru = $('#fdThru').checked; this.syncDlg(); this.rebuild();\n  },"
B2 = "    this.pending.thru = $('#fdThru').checked; this.fixCutDir(true); this.syncDlg(); this.rebuild();\n  },"
Cc = "  featDone() {\n    const p = this.pending; if (!p) return;"
C2 = "  featDone() {\n    this.fixCutDir(true);\n    const p = this.pending; if (!p) return;"
M = "  materialBelow(f) {"
n = 0
for f in sorted(glob.glob('/home/claude/hubtechnologie/*.html')):
    s = open(f, encoding='utf-8').read()
    if A not in s or 'fixCutDir' in s: continue
    assert B in s and Cc in s and M in s, f
    s = s.replace(A, A2).replace(B, B2).replace(Cc, C2).replace(M, METH + M, 1)
    open(f, 'w', encoding='utf-8').write(s); n += 1; print('ok', f.split('/')[-1])
print(n, 'fichiers')
