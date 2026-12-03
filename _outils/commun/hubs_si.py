#!/usr/bin/env python3
"""Mini-hubs automatiques pour les cartes de la section Sciences de l'ingénieur du portail qui n'en
ont pas : une page de cartes a.card par séquence (bouton « Cahier de textes » du script ÉD), et un
lien « Hub de la séquence » ajouté à la carte du portail, pour que « Ouvrir » ouvre la séquence.
Usage : python3 hubs_si.py   (puis relancer index_gen.py)"""
import re, os, sys, html, unicodedata
ICI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(ICI, '..', '..')
sys.path.insert(0, ICI)
import hub_simple as HS
SRC = os.path.join(REPO, '_outils', 'index_source.html')
s = open(SRC, encoding='utf-8').read()
a = s.find('<h3>Mécanique : Statique'); deb = s.rfind('<section', 0, a); fin = s.find('</section>', a)
TYPES = [('04_', 'Évaluation', '#16a34a', 'Évaluation notée : les résultats sont envoyés au professeur.', 'Individuel · noté'),
         ('05_', 'Sujet', '#b45309', 'Sujet complet de type examen, à traiter sur copie, avec sa correction.', 'Individuel · sur copie'),
         ('02b_logiciel', 'Logiciel', '#0e7490', 'Le logiciel utilisé pendant les activités.', 'Outil'),
         ('02', 'TP', '#7c3aed', 'Missions chiffrées avec schémas, mini-cours et corrections détaillées.', 'Individuel · cahier requis'),
         ('01', 'Cours', '#0e7490', 'Cours de méthode illustré d’animations et d’exemples chiffrés.', 'Projeté en classe'),
         ('03', 'Jeu', '#b45309', 'Entraînement ludique sur les notions de la séquence.', 'Entraînement')]
def typ(href):
    for p, t, col, d, tag in TYPES:
        if href.startswith(p): return t, col, d, tag
    return 'Activité', '#334155', 'Activité de la séquence.', ''
def slug(t):
    t = unicodedata.normalize('NFD', t.lower()); t = ''.join(ch for ch in t if unicodedata.category(ch) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '_', t).strip('_')[:48].strip('_')
morceaux = []; pos = deb; nouveaux = 0
for m in re.finditer(r'<div class="seq"[^>]*>[\s\S]*?<div class="ressources">([\s\S]*?)</div>', s[deb:fin]):
    bloc = m.group(0); res = m.group(1)
    if '00_hub' in res: continue
    t = re.search(r'<h3>(.*?)</h3>', bloc); t = re.sub(r'<[^>]+>', '', t.group(1)) if t else ''
    if not t: continue
    niv = re.search(r'<span class="niv">(.*?)</span>', bloc); niv = niv.group(1) if niv else ''
    p = re.search(r'<p>([\s\S]*?)</p>', bloc); intro = p.group(1).strip() if p else ''
    liens = re.findall(r'<a href="([^"]+)">(.*?)</a>', res)
    fichier = '00_hub_si_' + slug(t.replace('Mécanique :', 'meca')) + '.html'
    cartes = []
    for h, lab in liens:
        ty, col, d, tag = typ(h); cartes.append((h, ty, col, lab, d, tag))
    img = None
    try:
        import json
        for sl in json.load(open('/tmp/portail_slugs.json', encoding='utf-8')):
            if sl[1] == t:
                for ext in ('webp', 'jpg', 'png'):
                    if os.path.exists(os.path.join(REPO, f'img/portail/{sl[0]}.{ext}')): img = f'img/portail/{sl[0]}.{ext}'
    except Exception: pass
    HS.ecrire(dict(fichier=fichier, eyebrow='Séquence · Sciences de l’ingénieur' + (' · ' + niv if niv else ''), titre=t, intro=intro, img=img, cartes=cartes))
    neuf = res.replace('<a href=', f'<a href="{fichier}">Hub de la séquence</a>\n <a href=', 1)
    morceaux.append((deb + m.start(1), deb + m.end(1), neuf)); nouveaux += 1
for a1, b1, neuf in reversed(morceaux): s = s[:a1] + neuf + s[b1:]
open(SRC, 'w', encoding='utf-8').write(s)
print(nouveaux, 'mini-hubs créés et reliés au portail')
