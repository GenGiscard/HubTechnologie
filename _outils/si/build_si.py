#!/usr/bin/env python3
"""Cours de Sciences de l'ingénieur (mécanique) au gabarit moderne : énigme, animations en phases, simulateur, méthode, exercices vérifiés, trace écrite.
Usage : python3 _outils/si/build_si.py [theme ...]
Contenus : si_data.py ; dessins : scenes/<theme>.js ; outils : si_lib.js ; moteur commun repris de _outils/cm/build_cm.py."""
import os, sys, json, html, re
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, os.path.join(REPO, '_outils', 'cm')); sys.path.insert(0, D)
import build_cm as B
from si_data import COURS
C, CF = '#1e40af', '#1e3a8a'
LIB = open(os.path.join(D, 'si_lib.js'), encoding='utf-8').read()
CSS = B.EXTRA_CSS.replace(B.C, C).replace(B.CF, CF).replace('#fffbeb;border:2px dashed #f59e0b', '#eff6ff;border:2px dashed #60a5fa').replace('</style>', '''
.meth{list-style:none;counter-reset:m;display:grid;gap:12px;padding:0}
.meth li{counter-increment:m;background:#fff;border-radius:18px;padding:15px 20px 15px 70px;position:relative;font-size:18px;font-weight:700;color:#334155;box-shadow:0 8px 22px -16px rgba(15,23,42,.35);line-height:1.45}
.meth li b{color:var(--cf)}
.meth li::before{content:counter(m);position:absolute;left:18px;top:50%;transform:translateY(-50%);width:36px;height:36px;border-radius:12px;background:linear-gradient(135deg,var(--c),var(--cf));color:#fff;display:grid;place-items:center;font-weight:900}
.piege{margin-top:16px;background:#fff7ed;border-left:7px solid #ea580c;border-radius:16px;padding:14px 20px;font-weight:700;font-size:16.5px;color:#7c2d12}
.tabl{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border-radius:18px;overflow:hidden;box-shadow:var(--ombre-c);font-size:16px}
.tabl th{background:linear-gradient(135deg,var(--c),var(--cf));color:#fff;padding:12px 14px;text-align:left}
.tabl td{padding:11px 14px;border-top:1px solid #e8eef6;font-weight:700;color:#334155}
.suite{margin-top:24px;display:flex;gap:12px;flex-wrap:wrap}.suite a{background:linear-gradient(135deg,var(--c),var(--cf));color:#fff;text-decoration:none;font-weight:900;border-radius:999px;padding:12px 22px}
section.slide{scroll-margin-top:20px}
.grp{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
</style>''')
TRACE = B.TRACE_JS.replace("'%s'" % B.C, "'%s'" % C).replace("'%s'" % B.CF, "'%s'" % CF).replace(B.C, C).replace(B.CF, CF).replace('rgba(180,83,9,.18)', 'rgba(30,64,175,.18)').replace('#fffbeb', '#f5f9ff').replace('#fde9c8', '#dbeafe').replace('#6b5a45', '#475569')
def cur(k, lab, mi, ma, val, pas=1, f='v=>nf(v)'):
    return f'<label>{lab} <input type="range" data-k="{k}" data-f="{html.escape(f)}" min="{mi}" max="{ma}" step="{pas}" value="{val}"><span class="val"></span></label>'
def choix(k, labs):
    return '<div class="grp">' + ''.join(f'<button class="cbtn" data-c="{k}" data-v="{i}">{l}</button>' for i, l in enumerate(labs)) + '</div>'
def build(oid):
    o = COURS[oid]; secs = []; nav = []; slide_anim = {}
    def add(menu, body):
        sid = f's{len(secs) + 1}'; nav.append(f' <a href="#{sid}"><span class="dot"></span>{menu}</a>'); secs.append(f'<section class="slide" id="{sid}">\n{body}\n</section>'); return sid
    intro = lambda t: f' <p class="sous" style="margin-bottom:16px">{t}</p>\n' if t else ''
    add(o['menu0'], f''' <div class="intro"><div class="intro-txt"><div class="eyebrow">Sciences de l’ingénieur · Mécanique</div>
 <h1>{o['h1']}</h1>
 <p class="sous" style="margin-top:16px">{o['lead']}</p></div><img class="intro-img" src="img/portail/{o['img']}.webp" alt=""></div>
 <div id="sObj" class="obj-bloc">
  <div class="obj-t">OBJECTIFS DE LA SÉQUENCE</div>
  <ul>{''.join(f'<li>{x}</li>' for x in o['obj'])}</ul>
 </div>''')
    add('L’énigme', f''' <h2>L’énigme</h2>
 <div class="enigme">{o['enigme'][0]}<small>{o['enigme'][1]}</small></div>
 <div class="cahier">{B.CAHIER.replace(B.C, C)}<span>Sur ton cahier : écris ton hypothèse avant de continuer.</span></div>''')
    for p in o['parts']:
        k = p[0]
        if k == 'anim':
            _, nom, titre, menu, sousT = (list(p) + [''])[:5]
            sid = add(menu, f' <h2>{titre}</h2>\n' + intro(sousT) + ' ' + B.anim_html(nom, nom)); slide_anim[sid] = nom
        elif k == 'sim':
            _, titre, menu, sousT, ctrl = p
            c_ = ''.join(cur(*x[1:]) if x[0] == 'cur' else choix(*x[1:]) for x in ctrl)
            add(menu, f' <h2>{titre}</h2>\n' + intro(sousT) + f' <div class="simbox"><canvas id="cvSim" width="820" height="380"></canvas><div class="ctrl">{c_}</div><div class="simmsg" id="simMsg"></div></div>')
        elif k == 'table':
            _, titre, menu, sousT, tete, lignes, note = p
            add(menu, f' <h2>{titre}</h2>\n' + intro(sousT) + ' <table class="tabl"><tr>' + ''.join(f'<th>{x}</th>' for x in tete) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in l) + '</tr>' for l in lignes) + '</table>' + (f'\n <div class="piege">{note}</div>' if note else ''))
        elif k == 'meth':
            _, titre, etapes, piege = p
            add('La méthode', f' <h2>{titre}</h2>\n <ol class="meth">' + ''.join(f'<li>{x}</li>' for x in etapes) + '</ol>' + (f'\n <div class="piege">{piege}</div>' if piege else ''))
    add('Exercices', ' <h2>Exercices</h2>\n <p class="sous" style="margin-bottom:14px">Calculs sur le cahier, puis valide.</p>\n <div class="qz" id="qz"></div>')
    tr = o['trace']
    add('À retenir', f''' <h2>À retenir</h2>
 <div id="sTrace" class="trace-bloc">
  <h2>Trace écrite</h2><p class="tr-consigne">À recopier sur le cahier, schéma compris.</p>
  <canvas id="cvTrace" width="860" height="200" class="tr-schema"></canvas>
  <ul class="tr-liste">{''.join(f'<li>{x}</li>' for x in tr['l'])}</ul>
 </div>
 <div class="suite"><a href="02_tp_meca_{oid}.html">Passer au TP</a></div>''')
    scenes = open(os.path.join(D, 'scenes', oid + '.js'), encoding='utf-8').read()
    data = f"window.CM_QZ={json.dumps(o['qz'], ensure_ascii=False)};\nwindow.CM_TR={json.dumps(dict(t=tr['t'], b=tr['b'], bas=tr['bas']), ensure_ascii=False)};\n"
    js = B.ENGINE + '\n' + B.X4 + '\n' + LIB + data + scenes + '\n' + B.QZ_JS + TRACE + B.NAV_JS % json.dumps(slide_anim)
    page = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cours — {html.escape(o['titre'])} · Sciences de l’ingénieur · ESTIC</title>
{B.STYLES[0]}
{B.FONTS}
{B.STYLES[1]}
{CSS}
</head>
<body>
<div class="estic-bar">
 <img alt="Logo ESTIC" src="logo_estic.png">
 <div class="id"><b>Professeur AGOSTINI</b><span>Sciences de l’ingénieur · ESTIC</span></div>
 <div class="copy">© ESTIC — Tous droits réservés</div>
</div>
<div class="layout">
<nav class="side" id="menu">
{chr(10).join(nav)}
 <div class="aide">Navigation : molette ou touches <span class="kbd">↑</span> <span class="kbd">↓</span></div>
</nav>
<main>
{chr(10).join(secs)}
</main>
</div>
<script>{js}</script>
</body>
</html>
'''
    out = os.path.join(REPO, f'01_cours_meca_{oid}.html'); open(out, 'w', encoding='utf-8').write(page); print('ok', os.path.basename(out), len(page))
if __name__ == '__main__':
    for oid in (sys.argv[1:] or list(COURS)):
        build(oid)
