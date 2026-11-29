#!/usr/bin/env python3
"""Modernise les pages de séquence (00_hub_*.html) : bandeau d'accueil illustré,
activités regroupées par usage avec pictogrammes, parcours en frise numérotée.
Usage : theme_hub.py fichier.html slug_image couleur couleur_foncee"""
import re, sys, html

ICO = {
 'cours': '<path d="M3 4h18v12H3zM12 16v4M8 20h8M7 8h6M7 11h10"/>',
 'tp': '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3M7.5 14h9"/>',
 'logiciel': '<path d="M3 4h18v12H3zM8 20h8M12 16v4M12 6.5l3.5 2v4L12 14.5l-3.5-2v-4zM12 10.5v4M12 10.5l3.5-2M12 10.5l-3.5-2"/>',
 'atelier': '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12L4 7.5M19 2v3M17.5 3.5h3"/>',
 'video': '<rect x="2.5" y="5" width="19" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>',
 'jeu': '<path d="M6 9h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L15 14H9l-1.6 1.8A3 3 0 0 1 2 14v-1a4 4 0 0 1 4-4zM7 11.5v3M5.5 13h3M16 12h.01M18 14h.01"/>',
 'eval': '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 13l2 2 4-4M9 18h6"/>',
 'doc': '<path d="M6 3h9l4 4v14H6zM15 3v4h4M9 11h6M9 15h6M9 19h4"/>',
 'prof': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11M12 15v2.5"/>',
 'quiz': '<circle cx="12" cy="12" r="9"/><path d="M9.3 9.2a2.8 2.8 0 1 1 3.9 2.6c-.8.4-1.2 1-1.2 1.8v.4M12 17h.01"/>',
 'projet': '<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>',
 'simu': '<path d="M4 15a8 8 0 1 1 16 0M12 15l4-5M3 19h18"/>',
 'cm': '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21M8 10.5h5M10.5 8v5"/>',
}
LIB = {'cours': 'Cours', 'tp': 'TP', 'logiciel': 'Logiciel', 'atelier': 'Atelier', 'video': 'Vidéo',
       'jeu': 'Jeu', 'eval': 'Évaluation', 'doc': 'Document', 'cm': 'Étude de cas', 'quiz': 'Quiz', 'projet': 'Projet', 'simu': 'Simulateur', 'prof': 'Professeur'}
GROUPES = [
 ('Apprendre', 'Le cours et les études de cas, à voir ensemble.', ('cours', 'cm', 'doc')),
 ('Pratiquer', 'Les TP et les logiciels, en binôme ou seul.', ('tp', 'projet', 'logiciel', 'atelier')),
 ('Réviser en jouant', 'Jeux, quiz et vidéos pour ancrer les notions.', ('jeu', 'simu', 'quiz', 'video')),
 ('S’évaluer', 'Les évaluations, avec le code donné par le professeur.', ('eval',)),
 ('Espace professeur', 'Outils de préparation et de suivi, réservés au professeur.', ('prof',)),
]

def type_de(href, titre):
    h, t = href.lower(), html.unescape(re.sub('<[^>]+>', '', titre)).lower()
    if 'youtube' in h or 'vimeo' in h or t.startswith('vidéo'): return 'video'
    if 'kahoot' in h or t.startswith('quiz') or 'kahoot' in t: return 'quiz'
    if h.startswith('04_') or t.startswith('évaluation') or 'brevet' in h: return 'eval'
    if 'catalogue' in h or 'tableau_bord' in h: return 'doc'
    if '_exo_' in h: return 'tp'
    if h.startswith('01_') or h.startswith('01b_'): return 'cours'
    if 'projet' in h or t.startswith('projet'): return 'projet'
    if h.startswith('05_'): return 'cm'
    if 'logiciel' in h: return 'logiciel'
    if h.startswith('08_'): return 'atelier'
    if h.startswith('02') or t.startswith('tp'): return 'tp'
    if 'simulateur' in h: return 'simu'
    if h.startswith('03') or 'arcade' in t or 'jeu' in t: return 'jeu'
    if t.startswith('cours'): return 'cours'
    return 'doc'

def svg(k, taille=26):
    return ('<svg viewBox="0 0 24 24" width="%d" height="%d" fill="none" stroke="currentColor" stroke-width="1.9" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (taille, taille, ICO[k]))

FLECHE = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h12M13 7l5 5-5 5"/></svg>'
EXT = '<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'

CSS = r'''
:root{--c:%(c)s;--cf:%(cf)s;--ink:#0f172a;--gris:#64748b;--ligne:#e2e8f0;--papier:#f6f8fb}
*{margin:0;padding:0;box-sizing:border-box}
html,body{overflow-x:hidden}
body{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;color:var(--ink);min-height:100vh;
 background:radial-gradient(1100px 520px at 85%% -10%%,color-mix(in srgb,var(--c) 16%%,transparent),transparent 70%%),
 radial-gradient(900px 600px at -10%% 110%%,color-mix(in srgb,var(--c) 9%%,transparent),transparent 70%%),var(--papier)}
.estic-bar{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:14px;padding:10px 26px;
 background:rgba(255,255,255,.82);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid rgba(15,23,42,.07)}
.estic-bar img{height:40px}
.estic-bar .id b{color:var(--ink);font-size:15px}
.estic-bar .id span{display:block;font-size:12px;color:var(--gris)}
.estic-bar .copy{margin-left:auto;font-size:11px;color:var(--gris)}
.estic-bar .retour{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:700;color:var(--cf);text-decoration:none;
 padding:7px 14px;border-radius:999px;background:color-mix(in srgb,var(--c) 10%%,#fff)}
.estic-bar .retour+.copy{margin-left:14px}
.estic-bar .retour:hover{background:color-mix(in srgb,var(--c) 18%%,#fff)}
.hero{max-width:1120px;margin:34px auto 6px;padding:0 26px;display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:44px;align-items:center}
.hero .eyebrow{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--cf);
 background:color-mix(in srgb,var(--c) 11%%,#fff);border:1px solid color-mix(in srgb,var(--c) 22%%,#fff);padding:6px 14px;border-radius:999px}
.hero .eyebrow::before{content:'';width:8px;height:8px;border-radius:50%%;background:var(--c)}
.hero h1{font-size:clamp(34px,4.4vw,54px);line-height:1.05;font-weight:900;letter-spacing:-.02em;margin:18px 0 14px;text-wrap:balance}
.hero h1 .hi{color:var(--c)}
.hero p.intro{font-size:17.5px;line-height:1.6;color:#475569;max-width:560px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0}
.chip{display:inline-flex;align-items:center;gap:7px;background:#fff;border:1px solid var(--ligne);border-radius:12px;padding:7px 12px;font-size:13.5px;font-weight:700;color:#334155;box-shadow:0 1px 2px rgba(15,23,42,.04)}
.chip svg{color:var(--c)}
.chip b{color:var(--ink);font-size:15px}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.btn{display:inline-flex;align-items:center;gap:9px;text-decoration:none;font-weight:800;font-size:15px;border-radius:14px;padding:13px 20px;transition:transform .15s,box-shadow .15s}
.btn.plein{color:#fff;background:linear-gradient(135deg,var(--c),var(--cf));box-shadow:0 12px 24px -12px var(--c)}
.btn.plein:hover{transform:translateY(-2px);box-shadow:0 16px 30px -12px var(--c)}
.btn.vide{color:var(--cf);background:#fff;border:1px solid color-mix(in srgb,var(--c) 30%%,#fff)}
.btn.vide:hover{transform:translateY(-2px)}
.visuel{position:relative}
.visuel::before{content:'';position:absolute;inset:18px -14px -14px 18px;border-radius:30px;background:linear-gradient(135deg,color-mix(in srgb,var(--c) 30%%,#fff),color-mix(in srgb,var(--c) 8%%,#fff));transform:rotate(2.5deg)}
.visuel img{position:relative;display:block;width:100%%;aspect-ratio:4/3;object-fit:cover;border-radius:28px;box-shadow:0 30px 60px -28px rgba(15,23,42,.45);border:6px solid #fff}
.groupe{max-width:1120px;margin:46px auto 0;padding:0 26px}
.groupe-tete{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:16px}
.groupe-tete h2{font-size:24px;font-weight:900;letter-spacing:-.01em}
.groupe-tete h2 span{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:10px;margin-right:10px;font-size:15px;color:#fff;background:var(--c);vertical-align:3px}
.groupe-tete p{color:var(--gris);font-size:14.5px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
.card{position:relative;display:flex;flex-direction:column;background:#fff;border:1px solid var(--ligne);border-radius:20px;padding:20px 20px 16px;text-decoration:none;color:var(--ink);
 box-shadow:0 1px 2px rgba(15,23,42,.04),0 10px 24px -18px rgba(15,23,42,.25);transition:transform .18s,box-shadow .18s,border-color .18s;overflow:hidden}
.card::after{content:'';position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--accent,var(--c))}
.card:hover{transform:translateY(-4px);border-color:color-mix(in srgb,var(--accent,var(--c)) 45%%,#fff);box-shadow:0 22px 40px -22px color-mix(in srgb,var(--accent,var(--c)) 70%%,transparent)}
.card .haut{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.card .ic{flex:none;display:grid;place-items:center;width:50px;height:50px;border-radius:15px;color:var(--accent,var(--c));background:color-mix(in srgb,var(--accent,var(--c)) 12%%,#fff)}
.card .type{font-size:11.5px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--accent,var(--c))}
.card .etape{margin-left:auto;font-size:12px;font-weight:800;color:var(--gris);background:#f1f5f9;border-radius:999px;padding:4px 10px;white-space:nowrap}
.card h3{font-size:18.5px;line-height:1.25;font-weight:850;margin-bottom:6px}
.card p{font-size:14.2px;color:var(--gris);line-height:1.55;flex:1}
.card .bas{display:flex;align-items:center;gap:10px;margin-top:14px;padding-top:12px;border-top:1px dashed var(--ligne)}
.card .tag{font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:color-mix(in srgb,var(--accent,var(--c)) 85%%,#000);
 background:color-mix(in srgb,var(--accent,var(--c)) 10%%,#fff);padding:5px 10px;border-radius:999px}
.card .go{margin-left:auto;display:inline-flex;align-items:center;gap:4px;font-size:13.5px;font-weight:800;color:var(--accent,var(--c));transition:gap .15s}
.card:hover .go{gap:9px}
.parcours{max-width:1120px;margin:54px auto 0;padding:0 26px}
.parcours .boite{background:#fff;border:1px solid var(--ligne);border-radius:24px;padding:26px 28px;box-shadow:0 10px 30px -24px rgba(15,23,42,.3)}
.parcours h2{font-size:20px;font-weight:900;margin-bottom:22px}
.frise{list-style:none;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:0;counter-reset:e}
.frise li{position:relative;text-align:center;padding:0 8px;counter-increment:e}
.frise li::before{content:counter(e);position:relative;z-index:1;display:grid;place-items:center;width:40px;height:40px;margin:0 auto 10px;border-radius:50%%;font-weight:900;color:#fff;
 background:linear-gradient(135deg,var(--c),var(--cf));box-shadow:0 0 0 6px color-mix(in srgb,var(--c) 14%%,#fff)}
.frise li::after{content:'';position:absolute;top:19px;left:calc(50%% + 28px);right:calc(-50%% + 28px);height:3px;border-radius:3px;background:color-mix(in srgb,var(--c) 30%%,#fff)}
.frise li:last-child::after{display:none}
.frise li span{font-size:14.5px;font-weight:700;color:#334155;line-height:1.35}

.objectifs{max-width:1120px;margin:30px auto 0;padding:0 26px}
.objectifs details{background:#fff;border:1px solid var(--ligne);border-radius:18px;box-shadow:0 10px 26px -22px rgba(15,23,42,.3)}
.objectifs summary{cursor:pointer;list-style:none;display:flex;align-items:center;gap:10px;padding:16px 20px;font-weight:800;font-size:15.5px;color:var(--cf)}
.objectifs summary::-webkit-details-marker{display:none}
.objectifs summary::before{content:'';width:9px;height:9px;border-right:2.5px solid currentColor;border-bottom:2.5px solid currentColor;transform:rotate(-45deg);transition:transform .2s;margin-right:4px}
.objectifs details[open] summary::before{transform:rotate(45deg)}
.objectifs details>div{margin:0 18px 18px !important;border-left-width:4px !important;box-shadow:none}
.objectifs table td{vertical-align:top}
footer{max-width:1120px;margin:40px auto 0;padding:22px 26px 30px;text-align:center;font-size:12.5px;color:var(--gris)}
@media (max-width:860px){
 .hero{grid-template-columns:1fr;gap:26px;margin-top:22px}
 .visuel{order:-1;max-width:560px}
 .visuel::before{inset:12px -6px -8px 12px}
 .estic-bar .id span{display:none}
 .estic-bar .retour{white-space:nowrap;font-size:12.5px;padding:6px 12px}
 .estic-bar{padding:8px 16px}.estic-bar .copy{display:none}
 .hero,.groupe,.parcours,footer{padding-left:16px;padding-right:16px}
 .frise{grid-template-columns:1fr;gap:14px}
 .frise li{display:flex;align-items:center;gap:14px;text-align:left;padding:0}
 .frise li::before{margin:0;flex:none}
 .frise li::after{top:44px;bottom:-14px;left:19px;right:auto;width:3px;height:auto}
}
'''

CODEPROF = r'''
.codeprof{display:block;text-align:right;margin-top:10px;font-size:11px}
.codeprof button{background:none;border:none;color:#cbd5e1;font-size:11px;font-family:inherit;cursor:pointer;padding:2px 4px;text-decoration:underline dotted}
.codeprof button:hover{color:var(--gris)}
.codeprof .valeur{display:none;text-align:left;background:#fffbeb;border:1px solid #fde68a;border-radius:8px;padding:6px 10px;line-height:1.5}
.codeprof .valeur .ligne{display:block;white-space:nowrap}
.codeprof .valeur b{font-family:'Courier New',monospace;letter-spacing:2px;color:#b45309}
.codeprof .valeur span{color:#92400e;font-size:10.5px;margin-right:6px}
.codeprof.ouvert button{display:none}
.codeprof.ouvert .valeur{display:inline-block}
@media print{.codeprof{display:none}}
'''

RX_CARTE = re.compile(r'<a class="card" href="([^"]*)"([^>]*?)style="--accent:([^"]*)">\s*<div class="num">([^<]*)</div><div class="icone">[^<]*</div>\s*<h2>(.*?)</h2>\s*<p>(.*?)</p>\s*<span class="tag">(.*?)</span>\s*</a>', re.S)

def carte(href, attrs, acc, num, h2, p, tag):
    k = type_de(href, h2)
    if re.search(r'professeur|enseignant', tag, re.I): k = 'prof'
    ext = 'target=' in attrs
    etape = ''
    go = ('Regarder ' + EXT) if k == 'video' and ext else ('Ouvrir ' + FLECHE)
    return ('<a class="card" href="%s"%sstyle="--accent:%s">\n <div class="haut"><span class="ic">%s</span><span class="type">%s</span>%s</div>\n'
            ' <h3>%s</h3>\n <p>%s</p>\n <div class="bas"><span class="tag">%s</span><span class="go">%s</span></div>\n</a>'
            % (href, attrs, acc, svg(k), LIB[k], etape, h2, p, tag, go)), k

def theme(f, slug, c, cf):
    s = open(f, encoding='utf-8').read()
    if 'HUB_MODERNE' in s:
        return 'deja'
    s = re.sub(r'<style>.*?</style>', lambda m: '<style>/* HUB_MODERNE */' + CSS % {'c': c, 'cf': cf} + CODEPROF + '</style>', s, count=1, flags=re.S)
    # cartes
    g = re.search(r'<div class="grid">(.*?)</div>\s*(?=<div class="parcours">)', s, re.S)
    cartes = [carte(*m) for m in RX_CARTE.findall(g.group(1))]
    # ordre du hub conservé, la vidéo d'introduction passe en tête
    ordre_cartes = [c for c in cartes if c[1] == 'video'] + [c for c in cartes if c[1] not in ('video', 'prof')]
    blocs = ['<section class="groupe">\n <div class="groupe-tete"><h2>Les activités</h2><p>Dans l’ordre de la séquence.</p></div>\n <div class="grid">\n%s\n </div>\n</section>'
             % '\n'.join(h for h, k in ordre_cartes)]
    profs = [h for h, k in cartes if k == 'prof']
    if profs:
        blocs.append('<section class="groupe">\n <div class="groupe-tete"><h2>Espace professeur</h2><p>Outils de préparation et de suivi, réservés au professeur.</p></div>\n <div class="grid">\n%s\n </div>\n</section>' % '\n'.join(profs))
    s = s[:g.start()] + '\n'.join(blocs) + '\n\n' + s[g.end():]
    # bandeau d'accueil
    h = re.search(r'<header class="seq">\s*<div class="eyebrow">(.*?)</div>\s*<h1>(.*?)</h1>(.*?)<p>((?:(?!<p>).)*?)</p>\s*</header>', s, re.S)
    eyebrow, titre, milieu, intro = h.groups()
    compte = {}
    for _, k in cartes:
        if k != 'prof': compte[k] = compte.get(k, 0) + 1
    PLU = {'cours': ('cours', 'cours'), 'tp': ('TP', 'TP'), 'logiciel': ('logiciel', 'logiciels'), 'atelier': ('atelier', 'ateliers'),
           'video': ('vidéo', 'vidéos'), 'jeu': ('jeu', 'jeux'), 'eval': ('évaluation', 'évaluations'), 'doc': ('document', 'documents'),
           'cm': ('étude de cas', 'études de cas'), 'quiz': ('quiz', 'quiz'), 'projet': ('projet', 'projets'), 'simu': ('simulateur', 'simulateurs'), 'prof': ('outil prof', 'outils prof')}
    ordre = [x for g in GROUPES for x in g[2]]
    chips = ''.join('<span class="chip">%s<b>%d</b> %s</span>' % (svg(k, 17), n, PLU[k][n > 1])
                    for k, n in sorted(compte.items(), key=lambda kv: ordre.index(kv[0])))
    premier = next((m for m in RX_CARTE.finditer(g.group(1)) if type_de(m.group(1), m.group(5)) == 'cours'), None) or next(RX_CARTE.finditer(g.group(1)))
    prem_tp = next((m for m in RX_CARTE.finditer(g.group(1)) if type_de(m.group(1), m.group(5)) == 'tp'), None)
    tous = list(RX_CARTE.finditer(g.group(1)))
    video = next((m for m in tous if type_de(m.group(1), m.group(5)) == 'video'), None)
    if video:
        cta = '<a class="btn plein" href="%s" target="_blank" rel="noopener">Commencer par la vidéo %s</a>' % (video.group(1), FLECHE)
        if type_de(premier.group(1), premier.group(5)) == 'cours': cta += '<a class="btn vide" href="%s">Ouvrir le cours</a>' % premier.group(1)
    elif type_de(premier.group(1), premier.group(5)) == 'cours':
        cta = '<a class="btn plein" href="%s">Commencer par le cours %s</a>' % (premier.group(1), FLECHE)
        if prem_tp: cta += '<a class="btn vide" href="%s">Aller aux TP</a>' % prem_tp.group(1)
    else:
        cta = '<a class="btn plein" href="%s">Commencer %s</a>' % (premier.group(1), FLECHE)
    hero = ('<header class="hero">\n <div>\n  <div class="eyebrow">%s</div>\n  <h1>%s</h1>\n  <p class="intro">%s</p>\n  <div class="chips">%s</div>\n  <div class="cta">%s</div>\n </div>\n'
            ' <div class="visuel"><img src="img/portail/%s.webp" alt="" onerror="this.parentNode.remove()"></div>\n</header>'
            % (eyebrow, titre.strip(), intro.strip(), chips, cta, slug))
    if milieu.strip():
        hero += ('\n<section class="objectifs"><details><summary>Objectifs et compétences de la séquence</summary>\n%s\n</details></section>' % milieu.strip())
    s = s[:h.start()] + hero + s[h.end():]
    # parcours
    p = re.search(r'<div class="parcours">\s*<h3>(.*?)</h3>\s*<div class="etapes">(.*?)</div>\s*</div>', s, re.S)
    if p:
        et = re.findall(r'<span class="e">(.*?)</span>', p.group(2), re.S)
        vid = [e for e in et if re.match(r'(Vidéo|Épisode)', e) and not re.search('évaluation', e, re.I)]
        et = vid + [e for e in et if e not in vid]
        s = s[:p.start()] + ('<section class="parcours"><div class="boite">\n <h2>%s</h2>\n <ol class="frise" style="--n:%d">%s</ol>\n</div></section>'
                             % (p.group(1), len(et), ''.join('<li><span>%s</span></li>' % e for e in et))) + s[p.end():]
    # lien retour au portail dans la barre
    s = s.replace('<div class="copy">', '<a class="retour" href="index.html">Toutes les séquences</a><div class="copy">', 1)
    open(f, 'w', encoding='utf-8').write(s)
    return len(cartes)

if __name__ == '__main__':
    print(sys.argv[1], theme(*sys.argv[1:5]))
