#!/usr/bin/env python3
"""Évaluations de mécanique SI (statique, dynamique, cinématique), construites sur le gabarit
des évaluations du Hub (04_evaluation_robotique.html) : verrou par code, copie d'abandon,
envoi Firebase evaluations/<fb>, espace professeur. Classes : 2nde SI et 1ère SI."""
import os, sys, re, json
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
REPO = os.path.join(ICI, '..', '..')
OUT = sys.argv[1] if len(sys.argv) > 1 else REPO
from evals import EVALS
TPL = open(os.path.join(REPO, '04_evaluation_robotique.html'), encoding='utf-8').read()
RT = open(os.path.join(ICI, '..', 'capet25', 'runtime.js'), encoding='utf-8').read().replace("'capet25:'", "'mecaeval:'").replace('CAPET SII 2025 — ', 'SI — ')
SUP = open(os.path.join(ICI, 'support.js'), encoding='utf-8').read()
LIB = open(os.path.join(ICI, 'eval_lib.js'), encoding='utf-8').read()
CALC = open(os.path.join(ICI, '..', 'commun', 'calc_sci.js'), encoding='utf-8').read()
CLASSES = '<option>2nde SI</option><option>1ère SI</option>'

def js_act(a):
    d = {k: v for k, v in a.items()}
    s = json.dumps(d, ensure_ascii=False)
    return 'EVM.act(' + re.sub(r'"(\(\)=>[^"]*)"', r'\1', s) + ')'

for E in EVALS:
    s = TPL
    acts = '/* ===ACTIVITES=== */\nconst ACTIVITES=[\n' + ',\n'.join(js_act(a) for a in E['acts']) + '\n];\n/* ===FIN ACTIVITES=== */'
    i = s.index('/* ===ACTIVITES=== */'); j = s.index('/* ===FIN ACTIVITES=== */') + len('/* ===FIN ACTIVITES=== */')
    s = s[:i] + acts + s[j:]
    assert sum(a['max'] for a in E['acts']) == 20, E['cle']
    for a in E['acts']:
        tot = sum(c['pts'] for c in a.get('champs', [])) + sum(q['pts'] for q in a.get('qcm', []))
        assert abs(tot - a['max']) < 1e-9, (E['cle'], a['titre'])
    s = s.replace("evaluations/robotique_3e_v2'", f"evaluations/{E['fb']}'").replace("resultats_robotique_3e.csv", f"resultats_{E['fb']}.csv")
    s = s.replace('var CODE = "BRAS517";', f'var CODE = "{E["code"]}";')
    s = re.sub(r'<title>.*?</title>', f'<title>Évaluation SI — {E["titre"]} · ESTIC</title>', s, count=1, flags=re.S)
    s = re.sub(r'<!-- ===CONFIG_TITRE=== -->.*?<!-- ===FIN CONFIG_TITRE=== -->',
               f'<!-- ===CONFIG_TITRE=== -->\n <h1>Évaluation — {E["titre"]}</h1>\n <div class="sous">{E["sous"]}</div>\n <!-- ===FIN CONFIG_TITRE=== -->', s, flags=re.S)
    s = re.sub(r'<div class="rassure">.*?</div>', '<div class="rassure"><b>Aucune limite de temps.</b> Prévois ta copie pour poser les calculs. · Calculatrice scientifique en bas à droite. · Virgule ou point acceptés. · La correction détaillée s’affiche à la fin, avec ta note. · Chaque activité est notée à part : une erreur ne fait pas tout perdre.</div>', s, count=1, flags=re.S)
    s = re.sub(r'(<select id="fClasse">\s*<option value="">[^<]*</option>).*?(</select>)', r'\1' + CLASSES + r'\2', s, count=1, flags=re.S)
    s = re.sub(r'(<select id="filtreClasse"[^>]*><option value="">Toutes les classes</option>).*?(</select>)', r'\1' + CLASSES + r'\2', s, count=1, flags=re.S)
    s = s.replace('<span>Technologie · ESTIC</span>', '<span>Sciences de l’ingénieur · ESTIC</span>')
    s = s.replace('--niv:#0f766e; --niv-fonce:#115e59;', '--niv:#1d4ed8; --niv-fonce:#1e3a8a;')
    s = s.replace('</style>', '#calcToggle,#calcPanel{display:none!important}\n.zone-act canvas{max-width:100%}\n</style>', 1)
    # moteur de dessin (isolé dans une fonction pour ne pas heurter les noms du gabarit), schémas, activités
    tete = '<script>(function(){\n' + RT + '\nwindow.K=K;\n})();\n' + SUP + '\n</script>\n'
    k = s.index('<script>', s.index('<body'))
    s = s[:k] + tete + s[k:]
    s = s.replace('/* ===ACTIVITES=== */', LIB + '\n/* ===ACTIVITES=== */', 1)
    s = s.replace('</body>', '<script>\n' + CALC + '\nwindow.ouvrirCalculatrice=function(){ var p=document.getElementById("csPan"); if(p) p.classList.add("on"); };\n</script>\n</body>', 1)
    out = os.path.join(OUT, f'04_evaluation_meca_{E["cle"]}.html')
    open(out, 'w', encoding='utf-8').write(s); print('ok', os.path.basename(out), E['code'])
