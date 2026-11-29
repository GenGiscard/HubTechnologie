#!/usr/bin/env python3
"""Remplace l'« animation mystère » d'une évaluation par sa version redessinée (mz_scenes.py + mz_lib.js)."""
import re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mz_scenes import S
LIB = open(os.path.join(os.path.dirname(__file__), 'mz_lib.js'), encoding='utf-8').read()
CSS = '<style id="mz-css">.mz-cv{display:block;max-width:100%;height:auto;margin:6px auto 4px;border-radius:14px;box-shadow:0 10px 26px -18px rgba(15,23,42,.45)}</style>'

def patch(f):
    k = os.path.basename(f).replace('04_evaluation_', '').replace('.html', '')
    if k not in S: return 'sans scène'
    s = open(f, encoding='utf-8').read()
    i = s.find('animation myst')
    a = s.find('render(zone,done){', i); b = s.find("const rang=el('div',{class:'choix-cartes'}", a)
    W, H, dt, corps = S[k]
    seg = ('render(zone,done){\n const cv=el(\'canvas\',{width:%d,height:%d},zone); cv.className=\'mz-cv\';\n'
           ' const ctx=cv.getContext(\'2d\'); let t=0,fini=false,raf; const W=%d,H=%d;\n'
           ' function scene(c,t){%s }\n'
           ' function boucleAnim(){ if(fini)return; t+=%s; ctx.clearRect(0,0,W,H); scene(ctx,t); raf=requestAnimationFrame(boucleAnim); }\n'
           ' boucleAnim();\n ') % (W, H, W, H, corps.rstrip(), dt)
    s = s[:a] + seg + s[b:]
    s = re.sub(r'<script id="mz-lib">.*?</script>\s*<style id="mz-css">.*?</style>\n?', '', s, flags=re.S)
    s = s.replace('</head>', '<script id="mz-lib">\n' + LIB + '</script>\n' + CSS + '\n</head>', 1)
    open(f, 'w', encoding='utf-8').write(s)
    return 'ok'

if __name__ == '__main__':
    for f in sys.argv[1:]: print(os.path.basename(f), patch(f))
