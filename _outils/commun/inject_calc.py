#!/usr/bin/env python3
"""Ajoute (ou met à jour) la calculatrice scientifique flottante dans les pages de TP du dépôt.
Les pages produites par un générateur l'incluent déjà (elles contiennent window.__calcSci sans marqueur)."""
import os, sys, glob, re
ICI = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', '..')
JS = open(os.path.join(ICI, 'calc_sci.js'), encoding='utf-8').read()
BLOC = '<!-- CALC_SCI debut -->\n<script>\n' + JS + '\n</script>\n<!-- CALC_SCI fin -->\n'
n = 0
for f in sorted(glob.glob(os.path.join(REPO, '02_tp_*.html')) + glob.glob(os.path.join(REPO, '02b_tp_*.html'))):
    s = open(f, encoding='utf-8').read()
    if 'data-s="1"' in s: continue  # page déjà sécurisée (calculatrice déjà dedans)
    if 'http-equiv="refresh"' in s:
        s2 = re.sub(r'<!-- CALC_SCI debut -->[\s\S]*?<!-- CALC_SCI fin -->\n?', '', s)
        if s2 != s: open(f, 'w', encoding='utf-8').write(s2)
        continue
    if '<!-- CALC_SCI debut -->' in s:
        s2 = re.sub(r'<!-- CALC_SCI debut -->[\s\S]*?<!-- CALC_SCI fin -->\n?', lambda m: BLOC, s)
    elif '__calcSci' in s:
        continue
    else:
        i = s.lower().rfind('</body>')
        if i < 0: continue
        s2 = s[:i] + BLOC + s[i:]
    if s2 != s:
        open(f, 'w', encoding='utf-8').write(s2); n += 1
print(n, 'pages de TP mises à jour')
# Défi final des TP (exercice de construction de A à Z)
import inject_defis
inject_defis.main(REPO)
