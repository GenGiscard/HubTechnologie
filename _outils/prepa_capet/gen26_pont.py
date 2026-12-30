"""Accès au générateur du parcours 2026 (styles, moteur, animations et questions), sans rien écrire."""
import sys, importlib
_a = sys.argv[:]; sys.argv = [sys.argv[0], '/tmp']
import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'capet26', 'gen.py')
_s = importlib.util.spec_from_file_location('gen', _p); _g = importlib.util.module_from_spec(_s)
_prep = sys.modules.get('gen'); sys.modules['gen'] = _g; _s.loader.exec_module(_g); sys.argv = _a
CSS, JS, svg, note, figs_js, sub = _g.CSS, _g.JS, _g.svg, _g.note, _g.figs_js, _g.sub
_m = {k: importlib.import_module('seq_' + k) for k in 'abcde'}
def anim(nom): return getattr(_m[nom[0].lower()], nom)
def missions(k): return _m[k].S['tp']['missions']
def anims_tp(k): return ''.join(f'if(document.getElementById("{i}"))K.anim("{i}",{c});\n' for i, c in _m[k].S['tp'].get('anims', {}).items())
