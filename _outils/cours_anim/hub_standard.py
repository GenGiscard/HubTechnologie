#!/usr/bin/env python3
"""Ramène les pages de séquence au gabarit commun (header.seq, grille de cartes, parcours)
pour qu'elles puissent ensuite être modernisées par theme_hub.py.
Usage : hub_standard.py source.html sortie.html"""
import re, sys, html

EMO = re.compile(r'[\U0001F300-\U0001FAFF☀-➿⭐]️?\s*')
CONF = {
 '00_hub_lecture_plan.html': dict(eyebrow='Séquence · Sciences de l’ingénieur', sous_dans_intro=False, parcours=True),
 '00_hub_roue_tramway.html': dict(eyebrow='Séquence · Étude de cas · Cycle 4', sous_dans_intro=True, parcours=True),
 '00_hub_materiaux.html': dict(eyebrow='Séquence 5ème · Cycle 4', titre='Les matériaux et leurs propriétés',
     intro='Pourquoi une fourchette en inox, une poêle en fonte, un casque en polycarbonate ? Familles, propriétés, sollicitations : apprends à choisir le bon matériau.',
     parcours=False),
}

def nettoie(t):
    return re.sub(r'\s+', ' ', EMO.sub('', t.replace('★', ''))).strip()

def convertit(src, out):
    nom = src.split('/')[-1]; cf = CONF[nom]
    s = open(src, encoding='utf-8').read()
    titre_page = re.search(r'<title>(.*?)</title>', s, re.S).group(1)
    titre = cf.get('titre') or re.search(r'<h1>(.*?)</h1>', s, re.S).group(1)
    sous = re.search(r'<div class="sous">(.*?)</div>', s, re.S)
    intro = cf.get('intro') or re.search(r'<div class="intro">(.*?)</div>', s, re.S).group(1)
    if cf.get('sous_dans_intro') and sous: intro = '<b>' + sous.group(1) + '</b> ' + intro
    cartes, etapes, n = [], [], 0
    for m in re.finditer(r'<a class="card[^"]*" href="([^"]*)"([^>]*)>(.*?)</a>', s, re.S):
        href, attrs, corps = m.groups()
        acc = re.search(r'--accent:\s*(#[0-9a-fA-F]{6})', attrs)
        attrs = re.sub(r'\s*style="[^"]*"', '', attrs)
        h2 = nettoie(re.search(r'<h2>(.*?)</h2>', corps, re.S).group(1))
        p = nettoie(re.search(r'<p>(.*?)</p>', corps, re.S).group(1))
        tag = re.search(r'<span class="tag">(.*?)</span>', corps, re.S)
        tag = nettoie(tag.group(1)) if tag else ' · '.join(nettoie(x) for x in re.findall(r'<span class="card-meta-item">(.*?)</span>', corps, re.S)[:2])
        num = re.search(r'<div class="num">ACTIVITÉ (\d+)</div>', corps)
        num = num.group(1) if num else ''
        if num: etapes.append(h2.split(' — ')[0] if ' — ' in h2 else h2)
        ext = ' target="_blank" rel="noopener"' if 'target=' in attrs or href.startswith('http') else ''
        cartes.append(' <a class="card" href="%s"%s style="--accent:%s">\n <div class="num">%s</div><div class="icone"></div>\n <h2>%s</h2>\n <p>%s</p>\n <span class="tag">%s</span>\n </a>'
                      % (href, ext, acc.group(1) if acc else '#0e7490', num, h2, p, tag))
    parcours = ''
    if cf.get('parcours') and etapes:
        parcours = '<div class="parcours">\n <h3>Parcours de la séquence</h3>\n <div class="etapes">\n %s\n </div>\n</div>\n' % \
                   '<span class="fl">→</span>\n '.join('<span class="e">%s</span>' % e for e in etapes)
    else:
        parcours = '<div class="parcours"></div>\n'
    doc = '''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>%s</title>
<style></style>
</head>
<body>
<div class="estic-bar">
 <img alt="Logo ESTIC" src="logo_estic.png">
 <div class="id"><b>Professeur AGOSTINI</b><span>Technologie · ESTIC — Saint-Dizier</span></div>
 <div class="copy">© ESTIC — Tous droits réservés</div>
</div>

<header class="seq">
 <div class="eyebrow">%s</div>
 <h1>%s</h1>
 <p>%s</p>
</header>

<div class="grid">
%s
</div>

%s
<footer>Séquence « %s » · Technologie · ESTIC Don Bosco</footer>
<script src="portail_suivi.js"></script>
</body>
</html>
''' % (titre_page, cf['eyebrow'], titre, re.sub(r'\s+', ' ', intro).strip(), '\n'.join(cartes), parcours, html.unescape(re.sub('<[^>]+>', '', titre)))
    open(out, 'w', encoding='utf-8').write(doc)
    return len(cartes)

if __name__ == '__main__':
    print(convertit(sys.argv[1], sys.argv[2]))
