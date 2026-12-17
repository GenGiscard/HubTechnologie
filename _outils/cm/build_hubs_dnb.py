#!/usr/bin/env python3
"""Séquences « Comment ça marche ? » : une page de séquence (hub) par objet, sur le modèle de 00_hub_roue_tramway.html,
et thème moderne des sujets type DNB (05_brevet_*.html). Relançable."""
import os, re, sys, html
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
from cm_data import OBJETS
HUB = {
 'roue_tramway': ('Comment un train tient-il sur ses rails sans volant ni capteur ?', 'La réponse tient dans la forme d’une pièce : la <b>régulation par la géométrie</b>.'),
 'serrure': ('Pourquoi une seule clé fait-elle tourner le barillet ?', 'Des goupilles, une ligne de césure et un <b>codage mécanique</b> : tout ou rien.'),
 'chasse_eau': ('Qui décide que le réservoir est plein ?', 'Un flotteur, une tige, un robinet : une <b>boucle de régulation</b> sans électronique.'),
 'thermostat': ('Comment le chauffage sait-il quand s’arrêter ?', 'Mesurer, comparer, agir : la régulation <b>tout ou rien</b> à deux seuils.'),
 'differentiel': ('Comment deux roues entraînées par un seul moteur tournent-elles à des vitesses différentes ?', 'Le différentiel <b>répartit</b> le mouvement en virage.'),
 'epingle_linge': ('Pourquoi appuyer au bout de l’épingle, et pas près du ressort ?', 'Deux bouts de bois et un ressort : la <b>règle du levier</b>.'),
 'fermeture_eclair': ('Comment des dizaines de dents tiennent-elles sans colle ?', 'Un curseur en Y et des dents à bosse et creux : un <b>assemblage démontable</b>.'),
}
T = open(os.path.join(REPO, '00_hub_roue_tramway.html'), encoding='utf-8').read()
if 'cm-hub' not in T:
    pass
def hub(oid):
    o = OBJETS[oid]; q, idee = HUB[oid]; t = o['titre']
    s = T
    s = re.sub(r'<title>.*?</title>', f'<title>Séquence — {html.escape(t)} · Comment ça marche ? · ESTIC</title>', s)
    s = re.sub(r'<div class="eyebrow">.*?</div>', '<div class="eyebrow">Comment ça marche ? · Cycle 4</div>', s, count=1)
    s = re.sub(r'<h1>.*?</h1>', f'<h1>{t}</h1>', s, count=1)
    s = re.sub(r'<p class="intro">.*?</p>', f'<p class="intro"><b>{q}</b> {idee} Une énigme, des animations, un simulateur, puis un sujet type brevet.</p>', s, count=1, flags=re.S)
    s = s.replace('01_cours_roue_tramway.html', f'01_cours_{oid}.html').replace('05_brevet_roue_tramway.html', f'05_brevet_{oid}.html')
    s = re.sub(r'img/portail/[^"]+\.webp', f'img/portail/{o["img"]}.webp', s)
    s = re.sub(r'<h3>Cours — .*?</h3>\s*<p>.*?</p>', f'<h3>Cours — {t}</h3>\n <p>L’énigme, des animations pas à pas, un simulateur à manipuler, des exercices vérifiés et la trace écrite.</p>', s, count=1, flags=re.S)
    s = re.sub(r'(<h3>Sujet type DNB</h3>\s*<p>).*?(</p>)', r'\1Épreuve de sciences, partie technologie : trois documents et six questions sur 25 points. Corrigé détaillé à la remise de copie.\2', s, count=1, flags=re.S)
    s = re.sub(r'<h3>Comment ça marche \?</h3>\s*<p>.*?</p>', '<h3>Catalogue des inventions</h3>\n <p>Les objets de la série et les notions du programme que chacun permet d’enseigner.</p>', s, count=1, flags=re.S)
    s = s.replace('<span class="tag">Projeté en classe · 45 min</span>', '<span class="tag">Projeté en classe · 55 min</span>')
    s = re.sub(r'<footer>.*?</footer>', f'<footer>Comment ça marche ? « {t} » · Technologie · ESTIC Don Bosco</footer>', s)
    open(os.path.join(REPO, f'00_hub_{oid}.html'), 'w', encoding='utf-8').write(s); print('hub', oid)

CSS = '''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<style id="theme-cm-dnb">
:root{--acc:#b45309;--accf:#92400e;--ombre:0 16px 36px -20px rgba(180,83,9,.45),0 2px 6px rgba(15,23,42,.05)}
body{font-family:Nunito,'Segoe UI',system-ui,sans-serif;color:#1b2f4b;background:radial-gradient(900px 600px at 100% 0%,rgba(180,83,9,.10),transparent 70%),radial-gradient(800px 700px at 0% 100%,rgba(180,83,9,.07),transparent 70%),#f4f7fb;background-attachment:fixed}
.estic-bar{background:rgba(255,255,255,.85);backdrop-filter:blur(14px);border-bottom:1px solid #e3e9f2;padding:10px 22px;position:sticky;top:0;z-index:5}
.estic-bar .id b{color:#1b2f4b;font-size:15px}.estic-bar .id span,.estic-bar .copy{color:#5b6b80}
main{width:min(960px,100%);padding:30px 18px 70px}
.entete{display:grid;grid-template-columns:1fr 220px;gap:22px;align-items:center;background:#fff;border:0;border-radius:26px;box-shadow:var(--ombre);padding:24px 28px;margin-bottom:18px}
.entete .eb{display:inline-block;font-size:13.5px;font-weight:900;color:var(--accf);background:#fdf0de;border-radius:999px;padding:5px 13px;margin-bottom:10px}
.entete h1{font-size:30px;line-height:1.1;font-weight:900;color:#1b2f4b;margin-bottom:8px}
.entete .info{font-size:15px;color:#475569;line-height:1.6}
.entete .ent-img{width:220px;aspect-ratio:16/10;object-fit:cover;border-radius:18px}
.consignes{background:#fffbeb;border:0;border-left:6px solid var(--acc);border-radius:16px;font-size:15px;padding:14px 18px;margin-bottom:20px}
.doc{background:#fff;border:0;border-radius:24px;box-shadow:var(--ombre);padding:22px 24px;margin-bottom:20px}
.doc h2,.doc h3{font-size:19px;font-weight:900;color:var(--accf);text-transform:none;letter-spacing:0;margin:22px 0 10px}
.doc h2:first-child,.doc h3:first-child{margin-top:0}
.doc canvas{border-radius:14px;border:1px solid #eef2f7}
.doc table{border-radius:12px;overflow:hidden}.doc th{background:#fdf2e3}.doc th,.doc td{border-color:#ecdcc6}
.leg{color:#475569;font-size:14px;margin-top:8px}
.q{background:#fff;border:0;border-radius:20px;box-shadow:0 10px 26px -18px rgba(15,23,42,.4);padding:18px 22px;margin-bottom:14px}
.q .num b{color:var(--accf);font-size:17px;font-weight:900}
.q input,.q textarea{border:2px solid #e2e8f0;border-radius:12px;font-family:inherit}
.q input:focus,.q textarea:focus{outline:none;border-color:var(--acc)}
.btn{background:linear-gradient(135deg,var(--acc),var(--accf));border-radius:999px;box-shadow:0 10px 22px -12px var(--acc)}
#resultat{border:0;border-radius:22px;box-shadow:var(--ombre)}
@media(max-width:760px){.entete{grid-template-columns:1fr}.entete .ent-img{width:100%}}
</style>'''
def dnb(oid):
    f = os.path.join(REPO, f'05_brevet_{oid}.html'); s = open(f, encoding='utf-8').read()
    s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n?<style id="theme-cm-dnb">.*?</style>\n*', '', s, flags=re.S)
    s = s.replace('</head>', CSS + '\n</head>', 1)
    img = OBJETS[oid]['img']
    if 'class="ent-img"' not in s:
        s = re.sub(r'<div class="entete">\s*<h1>(.*?)</h1>\s*<div class="info">(.*?)</div>\s*</div>',
                   lambda m: f'<div class="entete"><div><span class="eb">Comment ça marche ? · {OBJETS[oid]["titre"]}</span><h1>{m.group(1)}</h1><div class="info">{m.group(2)}</div></div><img class="ent-img" src="img/portail/{img}.webp" alt=""></div>', s, count=1, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s); print('dnb', oid, 'ent-img' in s)
for oid in OBJETS:
    hub(oid); dnb(oid)

# ---------- catalogue des inventions ----------
CAT = {'Roue de tramway': 'roue_tramway', 'Fermeture éclair': 'fermeture_eclair', 'Serrure à goupilles': 'serrure', 'Chasse d’eau': 'chasse_eau',
       'Différentiel de voiture': 'differentiel', 'Thermostat de radiateur': 'thermostat', 'Épingle à linge': 'epingle_linge'}
CSS_CAT = CSS.replace('theme-cm-dnb', 'theme-cm-cat') + '''
<style id="theme-cm-cat2">
main{width:min(1100px,100%);padding:30px 18px 70px}
h1{font-size:40px;font-weight:900;color:#1b2f4b;margin:10px 0 6px}
.sous{font-size:16px;color:#5b6b80}
.intro,.methode{background:#fff;border:0;border-radius:24px;box-shadow:var(--ombre);padding:20px 24px;font-size:15.5px}
.grille{gap:18px}
.inv{border:0;border-radius:22px;box-shadow:0 14px 30px -20px rgba(15,23,42,.45);padding:0;overflow:hidden;background:#fff}
.inv .vig{display:block;aspect-ratio:16/9;background:#fdf0de center/cover no-repeat}
.inv .corps{padding:16px 18px;display:flex;flex-direction:column;flex:1}
.inv h2{font-size:19px;font-weight:900;color:#1b2f4b}
.inv.dispo{transition:transform .2s}.inv.dispo:hover{transform:translateY(-4px)}
.concepts span{background:#fdf0de}
.etat.prete{color:#15803d}.etat.todo{color:#94a3b8}
</style>'''
def catalogue():
    f = os.path.join(REPO, '00_catalogue_inventions.html'); s = open(f, encoding='utf-8').read()
    s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n?<style id="theme-cm-cat">.*?</style>\n?<style id="theme-cm-cat2">.*?</style>\n*', '', s, flags=re.S)
    s = s.replace('</head>', CSS_CAT + '\n</head>', 1)
    def inv(m):
        t = m.group(0); nom = re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', t).group(1)).strip()
        t = re.sub(r'<a class="vig"[^>]*></a>|<div class="vig"></div>', '', t); t = t.replace('<div class="corps">', '', 1)
        oid = CAT.get(nom)
        h2 = f'<h2><a href="00_hub_{oid}.html">{nom}</a></h2>' if oid else f'<h2>{nom}</h2>'
        t = re.sub(r'<h2>.*?</h2>', h2, t, count=1)
        t = re.sub(r'<div class="etat[^"]*">.*?</div>', f'<div class="etat {"prete" if oid else "todo"}">{"Séquence disponible" if oid else "À venir"}</div>', t, count=1)
        vig = f'<a class="vig" href="00_hub_{oid}.html" style="background-image:url(img/portail/{OBJETS[oid]["img"]}.webp)"></a>' if oid else ''
        cls = 'inv dispo' if oid else 'inv'
        body = re.sub(r'^<div class="inv[^"]*">', '', t); body = body[:body.rfind('</div>')]
        if body.endswith('</div>') and body.count('<div') < body.count('</div>'): body = body[:body.rfind('</div>')]
        return f'<div class="{cls}">{vig}<div class="corps">{body}</div></div>'
    s = re.sub(r'<div class="inv[^"]*">.*?<div class="etat[^"]*">.*?</div>(?:</div>)?</div>', inv, s, flags=re.S)
    open(f, 'w', encoding='utf-8').write(s); print('catalogue', s.count('inv dispo'))
catalogue()
