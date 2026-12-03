#!/usr/bin/env python3
"""Générateur des TP 2 CAPET SII (statique, dynamique, cinématique) : un support complet par TP,
corrigés détaillés et rédactions modèles accessibles dès l'ouverture, calculatrice scientifique.
Moteur et styles repris du parcours CAPET 2025 (_outils/capet25), sans verrou."""
import os, sys, html, importlib.util
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', '..')
C25 = os.path.join(ICI, '..', 'capet25')
from aides import svg, note, fbloc, etapes, fr, sub, mission_html, figs_js, fig_cfg, anim_cfg
CSS = open(os.path.join(C25, 'runtime.css'), encoding='utf-8').read()
N3 = os.path.join(ICI, '..', 'normes_3e')
PROF_CSS = ''.join(l for l in open(os.path.join(N3, 'runtime.css'), encoding='utf-8') if 'prof' in l)
_r = open(os.path.join(N3, 'runtime.js'), encoding='utf-8').read()
PROF_JS = _r[_r.index('/* ---------- mode professeur ---------- */'):]
JS = (open(os.path.join(C25, 'runtime.js'), encoding='utf-8').read().replace("'capet25:'", "'capettp2:'").replace('CAPET SII 2025 — ', 'SI — ')
      )
import re as _re
_i = JS.index('const prog=()=>{'); _j = JS.index('\n', _i)
JS = JS[:_i] + JS[_i:_j].replace('const n=missions.filter(m=>etat[m.id]).length;', "const vis=missions.filter(m=>getComputedStyle(m).display!=='none'); const n=vis.filter(m=>etat[m.id]).length;").replace('missions.length', 'vis.length') + JS[_j:]
JS = (JS
      + '\n' + open(os.path.join(ICI, 'support.js'), encoding='utf-8').read())
CALC = open(os.path.join(ICI, '..', 'commun', 'calc_sci.js'), encoding='utf-8').read()

def shell(S, titre, hero, corps, scripts):
    c, cf, cs = S['couleurs']
    nav = ''.join(f'<a href="{h}" class="{"on" if on else ""}">{svg(k, 16)}<span>{t}</span></a>' for k, h, t, on in [
        ('cours', S['liens']['cours'], 'Cours', False), ('tp', S['liens']['tp1'], 'TP 1', False), ('tp', S['fichier'], 'TP 2', True),
        ('eval', S['fichier'].replace('02b_tp_meca_', '04_evaluation_meca_'), 'Évaluation', False),
        ('eval', S['liens']['sujet'], 'Sujet type', False), ('hub', 'index.html', 'Portail', False)])
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titre)}</title>
<style>{CSS}
:root{{--c:{c};--cf:{cf};--cs:{cs}}}
.dep.reso .fig{{margin:12px 0}}
{PROF_CSS}</style>
</head>
<body>
<header class="top"><a class="logo" href="index.html"><i>SI</i><span>Sciences de l’ingénieur · {html.escape(S["court"])}</span></a><nav>{nav}</nav></header>
{hero}
<main class="page">
{corps}
</main>
<footer class="pied">Sciences de l’ingénieur — TP 2 d’entraînement : {html.escape(S["court"].lower())} · ESTIC Don Bosco · <button class="lien-prof" id="lienProf" type="button">Espace professeur</button></footer>
<div class="porte-prof" id="porteProf" hidden><div><b>Espace professeur</b><p>Le mode professeur affiche les missions d’exploitation pédagogique.</p><input id="mdpProf" type="password" placeholder="Mot de passe" autocomplete="off"><div class="pp-b"><button class="btn s" id="ppAnnul" type="button">Annuler</button><button class="btn p" id="ppOk" type="button">Entrer</button></div><p class="pp-err" id="ppErr"></p></div></div>
<script>{JS}
{PROF_JS}</script>
<script>{scripts}
{CALC}</script>
</body>
</html>
'''

def page(S):
    fig = S['fig']; figq = S.get('figq', fig)
    miss = S['missions']
    for m in miss:
        if isinstance(m.get('fig'), int): m['fig'] = (figq, m['fig'], m.get('leg', ''))
    corps_m = ''.join(mission_html(m).replace('<article class="mission"', '<article class="mission prof-only"', 1) if m.get('prof') else mission_html(m) for m in miss)
    corps = f'''<div class="prog"><b>0 / {len(miss)}</b><div class="barre"><i></i></div><button class="btn g" id="razTP">Remettre à zéro</button></div>
{S["intro"]}
{corps_m}
<div class="suite"><a class="btn s" href="{S["liens"]["tp1"]}">Revoir le TP 1</a><a class="btn p" href="{S["fichier"].replace('02b_tp_meca_', '04_evaluation_meca_')}">Passer à l’évaluation {svg("eval", 16)}</a></div>'''
    scripts = ''.join(f'K.anim("{a}",{code});\n' for a, code in S.get('anims', {}).items())
    scripts += figs_js(miss, '')
    scripts += ''.join(f'K.fig("{i}",{fig},{ph},{{leg:{__import__("json").dumps(leg)}}});\n' for i, ph, leg in S.get('figc', []))
    scripts += f'K.tp("tp2-{S["k"]}");'
    chips = ''.join(f'<span class="chip">{x}</span>' for x in [f'<b>{len(miss)}</b> missions', 'Un support complet', 'Corrigés détaillés ouverts', 'Rédactions modèles', 'Calculatrice scientifique'])
    hero = f'<section class="hero"><div class="in"><div><div class="fil">Sciences de l’ingénieur · {S["court"]} · TP 2</div><h1>{S["titre"]}</h1><p class="sous">{S["sous"]}</p><div class="chips">{chips}</div></div></div></section>'
    return shell(S, f'TP 2 — {S["titre"]}', hero, corps, scripts)

def construire():
    for nom in ['tp_statique', 'tp_dynamique', 'tp_cinematique']:
        mod = importlib.import_module(nom)
        S = mod.S
        open(os.path.join(OUT, S['fichier']), 'w', encoding='utf-8').write(page(S))
        print('ok', S['fichier'], len(S['missions']), 'missions')

if __name__ == '__main__':
    construire()
