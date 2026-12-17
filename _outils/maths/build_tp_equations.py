#!/usr/bin/env python3
"""TP « Équations du premier et du second degré » (3e), sur le moteur du TP de calcul littéral.
Bibliothèque de dessin et analyseur d'expressions repris de 02_tp_calcul_litteral.html ;
animations, données et moteur : tp_eq_data.js et tp_eq_moteur.js. Usage : python3 _outils/maths/build_tp_equations.py"""
import os, re
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
T = open(os.path.join(REPO, '02_tp_calcul_litteral.html'), encoding='utf-8').read()
CSS = re.findall(r'<style[^>]*>(.*?)</style>', T, re.S)[0]
J = re.findall(r'<script[^>]*>(.*?)</script>', T, re.S)[0]
CALC = re.search(r'<!-- CALC_SCI debut -->.*?<!-- CALC_SCI fin -->', T, re.S).group(0)
i_anims = J.index('/* =====================================================================\n   ANIMATIONS')
i_lect = J.index('/* Lecteur : dessine une animation')
i_mini = J.index('/* =====================================================================\n   MINI-COURS')
LIB = J[:i_anims].replace('calcul littéral (cours + TP)', 'calcul littéral et équations')
LECT_ANALYSE = J[i_lect:i_mini]
JS = LIB + open(os.path.join(D, 'tp_eq_data.js'), encoding='utf-8').read() + LECT_ANALYSE.replace('/* Lecteur : dessine une animation sur un canvas, à l\'échelle de l\'écran. */', '', 1) + open(os.path.join(D, 'tp_eq_moteur.js'), encoding='utf-8').read()
CSS += '\n.chp-in{display:flex;align-items:center;gap:8px}.chp-in .math{flex:1}.chp-in .unite{font-weight:800;color:#475569}\nselect.math{font:inherit;font-size:18px;padding:8px 10px;border-radius:10px;border:2px solid #cbd5e1;background:#fff}\nselect.math.bon{border-color:#16a34a}select.math.faux{border-color:#dc2626}\n'

def mission(n, titre, consigne, diff=False, fig=None, note=None, minis=(), corps=None):
    mc = ''.join(f'\n  <button type="button" class="btn-mc" data-mini="{k}">Mini-cours : {t}</button>' for k, t in minis)
    return f'''
<!-- ===================== MISSION {n} ===================== -->
<div class="acti" id="a{n}"><div class="boite">
 <h2><span class="badge">{n}</span>{titre}{' <span class="diff">difficile</span>' if diff else ''}</h2>
 <p class="consigne">{consigne}</p>
{f' <canvas class="fig" id="{fig}"></canvas>' if fig else ''}
{f' <div class="cahiernote"><b>SUR TA COPIE</b> — {note}</div>' if note else ''}
 {corps or f'<div id="champs{n}"></div>'}
 <div class="btnrow">{'' if corps else f'<button type="button" class="btn" data-valider="{n}">Valider</button>'}{mc}</div>
 <div class="verdict" id="verd{n}"></div><div class="fait" id="fait{n}"></div>
</div></div>'''

M = [
 mission(1, 'Tester une solution', 'Équation : <b>4x − 7 = 2x + 1</b>. Remplace x et compare les deux membres.', fig='fig1', note='calcule chaque membre séparément.'),
 mission(2, 'La balance', 'Résous chaque équation en une seule étape.', fig='fig2', note='écris l’opération faite des deux côtés.', minis=[('balance', 'la balance')]),
 mission(3, 'Deux étapes', 'D’abord le nombre seul, puis le facteur devant x.', note='une ligne par étape, le signe « = » bien aligné.', minis=[('balance', 'la balance')]),
 mission(4, 'L’inconnue des deux côtés', 'Rassemble les x d’un côté et les nombres de l’autre.', diff=True, note='développe d’abord les parenthèses en c) et d).', minis=[('deuxcotes', 'inconnue des deux côtés')]),
 mission(5, 'Solutions non entières', 'La solution peut être décimale ou une fraction. Écris 2/3 pour deux tiers.', minis=[('balance', 'la balance')]),
 mission(6, 'Mettre en équation', 'a) Le triple d’un nombre, augmenté de 5, vaut 26.<br>b) Léa a 3 ans de plus que Tom. À eux deux, ils ont 41 ans.<br>c) Un rectangle a un périmètre de 36 cm. Sa longueur dépasse sa largeur de 4 cm.', diff=True, fig='fig6', note='écris d’abord ce que représente x.', minis=[('mettre', 'mettre en équation')]),
 mission(7, 'L’équation produit nul', 'Second degré : un produit est nul si l’un de ses facteurs est nul. Sépare les solutions par « ; ».', note='écris « … = 0 ou … = 0 », puis résous chacune.', minis=[('produit', 'produit nul')]),
 mission(8, 'L’équation x² = a', 'Combien de solutions ? Écris-les toutes, ou « aucune ».', fig='fig8', minis=[('carre', 'x² = a')]),
 mission(9, 'Factoriser pour résoudre', 'Ramène à « … = 0 », factorise, puis applique le produit nul.', diff=True, note='en d), passe 9x à gauche : 4x² − 9x = 0.', minis=[('produit', 'produit nul'), ('carre', 'x² = a')]),
 mission(10, 'Trouve l’erreur', 'Clique la première ligne fausse, ou « Aucune erreur ». Vérifie en remplaçant x.', diff=True, corps='<div id="cas10"></div>', minis=[('balance', 'la balance'), ('carre', 'x² = a')]),
]
HTML = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>TP — Équations du premier et du second degré · ESTIC</title>
<style>{CSS}</style>
</head>
<body>
<!-- Logo ESTIC Don Bosco -->
<div class="estic-bar">
 <img alt="Logo ESTIC" src="logo_estic.png">
 <div><b>Professeur AGOSTINI</b><span>Mathématiques · ESTIC</span></div>
 <div class="copy">© ESTIC — Tous droits réservés</div>
</div>

<header class="tp">
 <h1>TP — Équations du premier et du second degré</h1>
 <p>Dix missions, de la balance au produit nul. Un mini-cours animé t’aide sur chaque type d’équation.
 <a href="01_cours_calcul_litteral.html">Revoir le calcul littéral</a></p>
</header>

<div class="barre"><div class="in">
 <div class="progression" id="progression"></div>
 <div class="score">Étoiles : <b id="scoreTot">0</b> / 30</div>
</div></div>
{''.join(M)}

<!-- ===================== BILAN ===================== -->
<div class="acti" id="a11"><div class="boite">
 <h2><span class="badge">11</span>Bilan</h2>
 <div id="bilan"></div>
 <div class="btnrow"><button type="button" class="btn sec" id="recommencer">Recommencer le TP</button></div>
</div></div>

<div class="clavier" id="clavier" aria-label="Clavier mathématique">
 <span>Clavier</span>
 <button type="button" data-car="x">x</button><button type="button" data-car="²" title="au carré">²</button>
 <button type="button" data-car="(">(</button><button type="button" data-car=")">)</button>
 <button type="button" data-car="−">−</button><button type="button" data-car="=">=</button>
 <button type="button" data-car=" ; ">;</button><button type="button" data-car="/">/</button>
</div>

<script>{JS}</script>
{CALC}
</body>
</html>
'''
out = os.path.join(REPO, '02_tp_equations.html')
old = open(out, encoding='utf-8').read() if os.path.exists(out) else ''
m = re.search(r'<!--DEFI-FINAL-->.*?<!--/DEFI-FINAL-->', old, re.S)
if m: HTML = HTML.replace('</body>', m.group(0) + '</body>', 1)
open(out, 'w', encoding='utf-8').write(HTML); print('ok', out, len(HTML))
