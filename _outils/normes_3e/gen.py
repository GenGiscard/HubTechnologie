#!/usr/bin/env python3
"""Générateur de la séquence de technologie 3e « Mécanique normalisée » (4 parties + hub), avec encarts niveau professeur.
Chaque page est un fichier HTML autonome (CSS + JS embarqués)."""
import os, sys, json, html, importlib, re
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/hubtechnologie'
CSS = open(os.path.join(ICI, 'runtime.css'), encoding='utf-8').read()
JS = open(os.path.join(ICI, 'runtime.js'), encoding='utf-8').read() + '\n' + open(os.path.join(ICI, 'support.js'), encoding='utf-8').read() + '\n' + open(os.path.join(ICI, '..', 'commun', 'eval_hub.js'), encoding='utf-8').read()

# ---------- aides de mise en forme mathématique ----------
def fr(n, d): return f'<span class="fr"><span>{n}</span><span>{d}</span></span>'
def vec(x): return f'<span class="vec">{x}</span>'
def cadre(x): return f'<span class="cadre">{x}</span>'
def sub(s):
    import re as _r
    s = _r.sub(r'_\{([^}]+)\}', r'<sub>\1</sub>', str(s))
    return _r.sub(r'_([A-Za-z0-9éè]+)', r'<sub>\1</sub>', s)

ICO = {
 'cours': '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
 'tp': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.4 2.4-2.6-.6-.6-2.6z"/>',
 'jeu': '<path d="M6 9h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L15 14H9l-1.6 1.8A3 3 0 0 1 2 14v-1a4 4 0 0 1 4-4zM7 11.5v3M5.5 13h3M16 12h.01M18 14h.01"/>',
 'eval': '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 13l2 2 4-4M9 18h6"/>',
 'video': '<rect x="2.5" y="5" width="19" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>',
 'hub': '<path d="M3 11l9-8 9 8M5 9.5V21h14V9.5"/>',
 'jury': '<path d="M12 3l9 4-9 4-9-4zM3 7v6M7 9v5c0 1.7 2.2 3 5 3s5-1.3 5-3V9"/>',
 'astuce': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 'piege': '<path d="M12 3l10 18H2zM12 10v5M12 18h.01"/>',
 'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5h.01"/>',
 'mini': '<path d="M4 19V5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2zM8 7h6M8 11h6"/>',
 'reso': '<path d="M9 11l3 3 8-8M20 12v7a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h9"/>',
 'copie': '<path d="M4 20l1-5L16 4l4 4L9 19zM14 6l4 4"/>',
 'check': '<path d="M5 12l5 5 9-10"/>',
 'horloge': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}
def svg(k, s=18, sw=2.1, fill='none'):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[k]}</svg>'

def note(kind, txt, titre=None):
    lab = {'jury': 'Le jury', 'astuce': 'Astuce', 'piege': 'Piège', 'info': 'À retenir'}[kind]
    return f'<div class="note {kind}">{svg(kind if kind != "jury" else "jury", 20)}<div><b>{titre or lab}.</b> {txt}</div></div>'

def fbloc(contenu, nom=''):
    return f'<div class="fbloc">{f"<div class=nom>{nom}</div>" if nom else ""}<div class="fx">{contenu}</div></div>'

def prof(contenu, titre='Approfondissement'):
    return f'<div class="encart-prof"><div class="ep-t">{svg("jury", 16)}<span>Niveau professeur · préparation CAPET SII</span></div><h4>{titre}</h4>{contenu}</div>'

def corrige(enonce, correction, titre='Exercice'):
    return f'<div class="ex-prof"><p><b>{titre}.</b> {enonce}</p><details><summary>Corrigé détaillé</summary><div>{correction}</div></details></div>'

def etapes(liste):
    return ''.join(f'<div class="etape"><span class="num">{i+1}</span><div>{x}</div></div>' for i, x in enumerate(liste))


# ---------- squelette commun ----------
SEQS = ['a', 'b', 'c', 'd']
def fichiers(k):
    return {'cours': f'01_cours_normes_3e_{k}.html', 'tp': f'02_tp_normes_3e_{k}.html', 'jeu': f'03_jeu_normes_3e_{k}.html', 'eval': f'04_evaluation_normes_3e_{k}.html'}
HUB = '00_hub_normes_3e.html'

def nav(S, page):
    f = fichiers(S['k'])
    it = [('hub', HUB, 'Séquence'), ('cours', f['cours'], 'Cours'), ('tp', f['tp'], 'TP'), ('jeu', f['jeu'], 'Jeu'), ('eval', f['eval'], 'Évaluation')]
    if S.get('video'): it.append(('video', f['cours'] + '#video', 'Vidéo'))
    return ''.join(f'<a href="{h}" class="{"on" if k == page else ""}">{svg(k, 16)}<span>{t}</span></a>' for k, h, t in it)

def shell(S, page, titre, hero, corps, scripts=''):
    c, cf, cs = S['couleurs']
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titre)}</title>
<style>{CSS}
:root{{--c:{c};--cf:{cf};--cs:{cs}}}</style>
</head>
<body>
<header class="top"><a class="logo" href="{HUB}"><i>3e</i><span>Mécanique normalisée · {html.escape(S["court"])}</span></a><nav>{nav(S, page)}</nav></header>
{hero}
<main class="page">
{corps}
</main>
<footer class="pied">Technologie 3e — séquence « Mécanique normalisée » · ESTIC Don Bosco · <button class="lien-prof" id="lienProf" type="button">Espace professeur</button></footer>
<div class="porte-prof" id="porteProf" hidden><div><b>Espace professeur</b><p>Le mode professeur affiche les encarts d’approfondissement dans les cours.</p><input id="mdpProf" type="password" placeholder="Mot de passe" autocomplete="off"><div class="pp-b"><button class="btn s" id="ppAnnul" type="button">Annuler</button><button class="btn p" id="ppOk" type="button">Entrer</button></div><p class="pp-err" id="ppErr"></p></div></div>
<script>{JS}</script>
<script>{scripts}</script>
</body>
</html>
'''

def hero(S, fil, titre, sous, chips, anim_js=None):
    vis = f'<div class="vis"><canvas id="heroCv"></canvas></div>' if anim_js else ''
    chips_h = ''.join(f'<span class="chip">{x}</span>' for x in chips)
    return f'<section class="hero"><div class="in"><div><div class="fil">{fil}</div><h1>{titre}</h1><p class="sous">{sous}</p><div class="chips">{chips_h}</div></div>{vis}</div></section>'

HERO_LOOP = '''(function(){ const cv=document.getElementById('heroCv'); if(!cv) return; const c=K.canvas(cv,640,400); let T=0, last=null, vis=true;
 if('IntersectionObserver' in window) new IntersectionObserver(e=>{vis=e[0].isIntersecting;}).observe(cv);
 const draw=%s; function f(ts){ requestAnimationFrame(f); if(!vis){ last=null; return; } const dt=last===null?0:Math.min(.05,(ts-last)/1000); last=ts; T+=dt; c.clearRect(0,0,640,400); draw(c,T); } requestAnimationFrame(f); })();'''

# ---------- page COURS ----------
def page_cours(S):
    C = S['cours']
    som = ''.join(f'<a href="#{s["id"]}"><span>{i+1}</span>{s["court"]}</a>' for i, s in enumerate(C['sections']))
    som += '<a href="#objectifs"><span>+</span>Objectifs et compétences</a><a href="#trace"><span>T</span>Trace écrite</a>'
    if S.get('video'): som += '<a href="#video"><span>V</span>Vidéo</a>'
    blocs = ''
    for i, s in enumerate(C['sections']):
        blocs += f'<section class="bloc" id="{s["id"]}"><h2><span class="n">{i+1}</span>{s["titre"]}</h2>{('<p class="chapo">'+s['chapo']+'</p>') if s.get('chapo') else ''}{s["html"]}{s.get("prof", "")}</section>'
    blocs += f'<section class="bloc" id="objectifs"><h2><span class="n">+</span>Objectifs et compétences</h2><div class="cols"><div class="carte"><h4>Objectifs</h4>{C["objectifs"]}</div><div class="carte"><h4>Compétences</h4>{C["competences"]}</div><div class="carte"><h4>Dans cette partie</h4>{C["questions"]}</div></div></section>'
    if C.get('prof_final'):
        som += '<a class="prof-only" href="#concours"><span>P</span>Préparation au concours</a>'
        blocs += f'<section class="bloc prof-only" id="concours"><h2><span class="n">P</span>Préparation au concours</h2>{C["prof_final"]}</section>'
    blocs += f'<section class="bloc" id="trace"><h2><span class="n">T</span>Trace écrite</h2><div class="trace">{C["trace"]}</div></section>'
    if S.get('video'):
        vids = ''.join(f'<a class="video" href="{v["url"]}" target="_blank" rel="noopener"><div class="vig">{svg("video", 46, 1.6)}</div><div><span class="pill">{v.get("tag", "Vidéo")}</span><h4 style="margin-top:6px">{v["titre"]}</h4><p>{v["desc"]}</p></div></a>' for v in S['video'])
        blocs += f'<section class="bloc" id="video"><h2><span class="n">V</span>Vidéo</h2><p class="chapo">{S.get("video_chapo", "")}</p><div style="display:grid;gap:12px">{vids}</div></section>'
    f = fichiers(S['k'])
    blocs += f'<div class="suite"><a class="btn s" href="{HUB}">Retour à la séquence</a><a class="btn p" href="{f["tp"]}">Passer au TP {svg("tp", 16)}</a></div>'
    corps = f'<div class="grille2"><aside class="sommaire"><h4>Au programme</h4>{som}<div class="barre"><i></i></div></aside><div>{blocs}</div></div>'
    anims = ''.join(f'K.anim("{aid}",{code});\n' for aid, code in C['anims'].items())
    scripts = anims + f'K.sommaire("cours-{S["k"]}");' + (HERO_LOOP % S['hero_anim'] if S.get('hero_anim') else '')
    h = hero(S, f'Technologie 3e · {S["court"]} · Cours', S['titre'], S['sous'], S.get('chips', []), S.get('hero_anim'))
    return shell(S, 'cours', f'Cours — {S["titre"]}', h, corps, scripts)

# ---------- page TP ----------
def mission_html(m, prefixe=''):
    champs = ''.join(f'<div class="champ" data-rep="{r}" data-tol="{tol}"><label>{lab}</label><div class="in"><input inputmode="decimal" autocomplete="off" placeholder="?"><span class="u">{u}</span></div></div>' for lab, r, u, tol in [(sub(a), b, c_, d) for a, b, c_, d in m.get('champs', [])])
    qcm = ''
    for q in ([m['qcm']] if m.get('qcm') else []) + m.get('qcms', []):
        style = f' style="grid-template-columns:repeat({q["cols"]},minmax(0,1fr))"' if q.get('cols') else ''
        qcm += (f'<p style="font-weight:700;margin-top:10px">{q.get("q", "")}</p>' if q.get('q') else '') + f'<div class="qcm" data-multi="{1 if q.get("multi") else 0}"{" data-fixe=1" if q.get("fixe") else ""}{style}>' + ''.join(f'<button data-ok="{1 if ok else 0}">{t}</button>' for t, ok in q['c']) + '</div>'
    don = ''.join(f'<span>{sub(d)}</span>' for d in m.get('donnees', []))
    schema = m.get('schema') or (f'<div id="fig_{prefixe}{m["id"]}"></div>' if m.get('fig') else '')
    verif = '<button class="btn p verif">Vérifier</button>' if (champs or qcm) else ''
    mini = f'<details class="dep mini"><summary><span class="ic">{svg("mini", 16)}</span>Mini-cours : {m["mini_titre"]}</summary><div>{m["mini"]}</div></details>' if m.get('mini') else ''
    reso = f'<details class="dep reso"><summary><span class="ic">{svg("reso", 16)}</span>Correction détaillée</summary><div>{m["reso"]}</div></details>'
    cop = f'<details class="dep copie"><summary><span class="ic">{svg("copie", 16)}</span>Sur ton cahier : la réponse attendue</summary><div><div class="copie-modele">{m["copie"]}</div></div></details>' if m.get('copie') else ''
    return f'''<article class="mission" id="{prefixe}{m["id"]}"{f' data-aide="{html.escape(m["aide"])}"' if m.get("aide") else ""}><div class="mt"><span class="q">{m["q"]}</span><h3>{sub(m["titre"])}</h3><span class="etat">{svg("check", 16, 3)}</span></div>
<div class="mc"><div class="enonce">{m["enonce"]}</div>{f'<div class="donnees">{don}</div>' if don else ''}{schema}{qcm}{f'<div class="rep">{champs}{verif}</div>' if champs else (f'<div class="rep">{verif}</div>' if verif else '')}<div class="retour"></div>{mini}{reso}{cop}</div></article>'''

def figs_js(missions, prefixe):
    import json as _j
    out = ''
    for m in missions:
        if m.get('fig'):
            code, ph = m['fig'][0], m['fig'][1]
            leg = m['fig'][2] if len(m['fig']) > 2 else ''
            out += f'K.fig("fig_{prefixe}{m["id"]}",{code},{ph},{{leg:{_j.dumps(leg)}}});\n'
    return out

def page_tp(S):
    T = S['tp']
    miss = ''.join(mission_html(m) for m in T['missions'])
    f = fichiers(S['k'])
    corps = f'''<div class="prog"><b>0 / {len(T["missions"])}</b><div class="barre"><i></i></div><button class="btn g" id="razTP">Remettre à zéro</button></div>
{T.get("intro", "")}
{miss}
<div class="suite"><a class="btn s" href="{f["cours"]}">Revoir le cours</a><a class="btn p" href="{f["jeu"]}">Passer au jeu {svg("jeu", 16)}</a></div>'''
    anims = ''.join(f'K.anim("{aid}",{code});\n' for aid, code in T.get('anims', {}).items())
    anims += figs_js(T['missions'], '')
    scripts = anims + f'K.tp("tp-{S["k"]}");' + '\n' + open(os.path.join(ICI, '..', 'commun', 'calc_sci.js'), encoding='utf-8').read()
    h = hero(S, f'Technologie 3e · {S["court"]} · TP', T['titre'], T['sous'], [f'<b>{len(T["missions"])}</b> missions', 'Mini-cours intégrés', 'Corrections détaillées'])
    return shell(S, 'tp', f'TP — {S["titre"]}', h, corps, scripts)

# ---------- page JEU ----------
def page_jeu(S):
    J = S['jeu']; f = fichiers(S['k'])
    corps = f'<div class="scene" id="jeu"></div>{J.get("apres", "")}<div class="suite"><a class="btn s" href="{f["tp"]}">Revoir le TP</a><a class="btn p" href="{f["eval"]}">Passer à l’évaluation {svg("eval", 16)}</a></div>'
    h = hero(S, f'Technologie 3e · {S["court"]} · Jeu', J['titre'], J['sous'], J.get('chips', []))
    return shell(S, 'jeu', f'Jeu — {J["titre"]}', h, corps, J['js'])

# ---------- page ÉVALUATION ----------
CODES_EVAL = {'a': 'TOLE31', 'b': 'GEOM32', 'c': 'MATE33', 'd': 'COMP34'}

def page_eval(S):
    E = S['eval']; f = fichiers(S['k'])
    corps = f'<div class="scene" id="ev"></div><div class="suite"><a class="btn s" href="{f["jeu"]}">Revoir le jeu</a><a class="btn p" href="{HUB}">Retour à la séquence {svg("hub", 16)}</a></div>'
    js = f'K.evalOff("ev",{E["Q"]},{{fb:"normes_3e_{S["k"]}",code:"{CODES_EVAL[S["k"]]}",classes:["3A","3B","3C","3D","3E","3PM"],titre:{json.dumps(E["titre"])},texte:{json.dumps(E["texte"])},duree:{E.get("duree", 0)},tp:"{f["tp"]}"}});'
    h = hero(S, f'Technologie 3e · {S["court"]} · Évaluation', E['titre'], E['sous'], E.get('chips', []))
    return shell(S, 'eval', f'Évaluation — {S["titre"]}', h, corps, js)

def construire():
    mods = {}
    for k in SEQS:
        try:
            mods[k] = importlib.import_module('seq_' + k).S
        except ModuleNotFoundError:
            continue
    for k, S in mods.items():
        S['k'] = k; f = fichiers(k)
        for page, fn in (('cours', page_cours), ('tp', page_tp), ('jeu', page_jeu), ('eval', page_eval)):
            if page not in S: continue
            open(os.path.join(OUT, f[page]), 'w', encoding='utf-8').write(fn(S))
        print('séquence', k, 'ok')
    import hub
    hub.construire(mods, OUT, globals())

if __name__ == '__main__':
    construire()

    # calculatrice des TP puis chiffrement des scripts sensibles (codes, mot de passe, réponses)
    import subprocess
    _c = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun')
    subprocess.run([sys.executable, os.path.join(_c, 'inject_calc.py'), OUT])
    subprocess.run([sys.executable, os.path.join(_c, 'securiser.py'), OUT])
