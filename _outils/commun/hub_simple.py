#!/usr/bin/env python3
"""Mini-hubs de séquence au gabarit commun (cartes a.card), pour les séquences qui n'en avaient pas.
Gabarit visuel repris de 00_hub_lecture_plan.html. Usage : python3 hub_simple.py [dossier_du_depot]"""
import re, sys, os, html, json
REPO = sys.argv[1] if (len(sys.argv) > 1 and __name__ == '__main__') else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
TPL = open(os.path.join(REPO, '00_hub_lecture_plan.html'), encoding='utf-8').read()
svgs = re.findall(r'<span class="ic">(<svg[\s\S]*?</svg>)</span><span class="type">(\w+)', TPL)
ICO = {}
for sv, t in svgs: ICO.setdefault(t, sv)
GO = re.search(r'<span class="go">Ouvrir (<svg[\s\S]*?</svg>)</span>', TPL).group(1)
HEAD = TPL[:TPL.index('<body')]
EXTRA_CSS = '<style>.card h2{font-size:18.5px;line-height:1.25;font-weight:850;margin-bottom:6px;letter-spacing:-.01em}</style>\n'
SCRIPTS = ''.join(re.findall(r'<script[\s\S]*?</script>', TPL[TPL.index('<body'):]))

HUBS = [
 dict(fichier='00_hub_si_cotation.html', eyebrow='Séquence · Sciences de l’ingénieur · Première, Terminale',
      titre='Cotation géométrique — lire et contrôler une spécification',
      intro='Lire un <b>cadre de tolérance</b>, distinguer surface et axe, interpréter les tolérances de <b>forme</b>, d’<b>orientation</b> et de <b>position</b>, puis contrôler une pièce à partir de relevés au comparateur.',
      img='img/portail/cotation-geometrique-si.webp',
      cartes=[('01_cours_si_cotation.html', 'Cours', '#0e7490', 'Cours — Cotation géométrique', 'Les 12 vidéos « Cotation géométrique » intégrées, avec animations : cadre de tolérance, références, zones de tolérance.', 'Projeté en classe'),
              ('02_tp_si_cotation.html', 'TP', '#7c3aed', 'TP — Lire et contrôler une spécification', 'Décoder des cadres de tolérance et conclure sur la conformité de pièces à partir de relevés au comparateur.', 'Individuel · cahier requis'),
              ('03_jeu_si_cotation.html', 'Jeu', '#b45309', 'Jeu — Symboles express', 'Reconnaître au plus vite les symboles de forme, d’orientation, de position et de battement.', 'Entraînement'),
              ('04_evaluation_si_cotation.html', 'Évaluation', '#16a34a', 'Évaluation — Cotation géométrique', 'Évaluation notée : lecture de spécifications et contrôle de conformité.', 'Individuel · noté')]),
 dict(fichier='00_hub_cao_si.html', eyebrow='Séquence · Sciences de l’ingénieur · Première, Terminale',
      titre='CAO et dimensionnement — CAO Studio',
      intro='Une <b>potence murale</b> à dimensionner : calcul de RdM, simulation par éléments finis (Von Mises), choix de la section et du matériau, concentration de contraintes, dessin de définition avec coupe.',
      img='img/portail/cao-et-dimensionnement-si.webp',
      cartes=[('02_tp_cao_si_1.html', 'TP', '#7c3aed', 'TP — Dimensionner une potence', 'RdM, simulation éléments finis, choix de la section et du matériau, dessin de définition avec coupe A-A.', 'Individuel · logiciel CAO Studio'),
              ('02b_logiciel_cao.html', 'Logiciel', '#0e7490', 'Logiciel CAO Studio', 'Le logiciel de CAO en ligne utilisé pendant le TP : esquisses, extrusions, perçages, congés.', 'Outil')]),
]

def carte(href, typ, col, titre, desc, tag):
    ic = ICO.get(typ) or ICO.get('TP') or next(iter(ICO.values()))
    return f'''<a class="card" href="{href}" style="--accent:{col}">
 <div class="haut"><span class="ic">{ic}</span><span class="type">{typ}</span></div>
 <h2>{titre}</h2>
 <p>{desc}</p>
 <div class="bas"><span class="tag">{tag}</span><span class="go">Ouvrir {GO}</span></div>
</a>'''

def ecrire(H):
    head = re.sub(r'<title>.*?</title>', f'<title>{html.escape(H["titre"])} — Séquence</title>', HEAD, flags=re.S) .replace('</head>', EXTRA_CSS + '</head>')
    img = H['img'] if H.get('img') and os.path.exists(os.path.join(REPO, H['img'])) else None
    n = {}
    for c in H['cartes']: n[c[1]] = n.get(c[1], 0) + 1
    chips = ''.join(f'<span class="chip"><b>{v}</b> {k.lower() if k != "TP" else "TP"}</span>' for k, v in n.items())
    corps = f'''<body>
<div class="estic-bar">
 <img alt="Logo ESTIC" src="logo_estic.png">
 <div class="id"><b>Professeur AGOSTINI</b><span>Sciences de l’ingénieur · ESTIC — Saint-Dizier</span></div>
 <a class="retour" href="index.html">Toutes les séquences</a><div class="copy">© ESTIC — Tous droits réservés</div>
</div>

<header class="hero">
 <div>
  <div class="eyebrow">{H["eyebrow"]}</div>
  <h1>{H["titre"]}</h1>
  <p class="intro">{H["intro"]}</p>
  <div class="chips">{chips}</div>
  <div class="cta"><a class="btn plein" href="{H["cartes"][0][0]}">Commencer {GO}</a></div>
 </div>
 {f'<div class="visuel"><img src="{img}" alt="" onerror="this.parentNode.remove()"></div>' if img else ''}
</header>

<section class="groupe">
 <div class="groupe-tete"><h2>Les activités</h2><p>Dans l’ordre de la séquence. Le bouton « Cahier de textes » remplit la séance en cours dans École Directe.</p></div>
 <div class="grid">
{chr(10).join(carte(*c) for c in H["cartes"])}
 </div>
</section>

<section class="parcours"><div class="boite">
 <h2>Parcours de la séquence</h2>
 <ol class="frise" style="--n:{len(H["cartes"])}">{"".join(f"<li><span>{c[1]}</span></li>" for c in H["cartes"])}</ol>
</div></section>

<footer>Séquence « {H["titre"]} » · Sciences de l’ingénieur · ESTIC Don Bosco</footer>
{SCRIPTS}
</body>
</html>
'''
    open(os.path.join(REPO, H['fichier']), 'w', encoding='utf-8').write(head + corps)
    print('ok', H['fichier'], 'image' if img else 'sans image')

if __name__ == '__main__':
    for H in HUBS: ecrire(H)
