"""Aides de mise en forme partagées (reprises du générateur CAPET 2025)."""
import os, importlib.util, json
ICI = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location('c25gen', os.path.join(ICI, '..', 'capet25', 'gen.py'))
g25 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(g25)
svg, note, fbloc, etapes, fr, sub, mission_html, figs_js = g25.svg, g25.note, g25.fbloc, g25.etapes, g25.fr, g25.sub, g25.mission_html, g25.figs_js

def fig_cfg(fn, n, W=960, H=500, q=False):
    """q=True : figure d'énoncé, les résultats chiffrés sont masqués (sauf sur la vue d'ensemble)."""
    d = ('(c,ph,p,T)=>{ T2.masque(ph>0); try{ T2.%s(c,ph,p,T); } finally { T2.masque(false); } }' % fn) if q else ('(c,ph,p,T)=>T2.%s(c,ph,p,T)' % fn)
    return '{W:%d,H:%d,phases:[%s],draw:%s}' % (W, H, ','.join('{t:"%d"}' % i for i in range(n)), d)

def anim_cfg(fn, phases, W=960, H=500):
    """Mini-cours animé : liste de (phase de la figure, légende, durée)."""
    ph = ','.join('{t:%s,d:%s}' % (json.dumps(t), d) for _, t, d in phases)
    carte = '[' + ','.join(str(k) for k, _, _ in phases) + ']'
    return '{W:%d,H:%d,phases:[%s],draw:(c,ph,p,T)=>T2.%s(c,%s[ph],p,T)}' % (W, H, ph, fn, carte)

def figc(id_, leg=''):
    """Emplacement d'une figure de correction (enregistrée dans S['figc'])."""
    return f'<div id="{id_}"></div>'

def copie(*lignes):
    return '<br>'.join(lignes)
