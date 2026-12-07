# Hub de la séquence 3e « Mécanique normalisée »
import sys, os, html

LETTRE = {'a': '1', 'b': '2', 'c': '3', 'd': '4', 'e': '5', 'f': '6'}
NOMP = {'a': 'Partie 1', 'b': 'Partie 2', 'c': 'Partie 3', 'd': 'Partie 4', 'e': 'Partie 5', 'f': 'Partie 6'}
THEME = {
 'a': 'Cote tolérancée, jeu et serrage, ajustements H7/g6, système de l’alésage normal',
 'b': 'Les symboles de forme, d’orientation, de position et de battement, le cadre de tolérance',
 'c': 'Aciers, fontes, aluminiums, cuivreux et plastiques : lire et écrire une désignation',
 'd': 'Vis, écrous, rondelles, goupilles, clavettes, anneaux élastiques et roulements',
}

HUB_CSS = r'''
.stats{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;margin:-34px auto 26px;position:relative;z-index:2}
.stats .s{background:#fff;border:1px solid var(--ligne);border-radius:18px;padding:16px 18px;box-shadow:0 14px 34px -22px rgba(15,23,42,.35)}
.stats .s b{display:block;font-size:28px;font-weight:900;letter-spacing:-.02em;color:var(--ink)}
.stats .s small{font-size:12.5px;font-weight:700;color:#64748b;text-transform:uppercase;letter-spacing:.06em}
.titre-z{display:flex;align-items:baseline;justify-content:space-between;gap:16px;margin:34px 0 14px;flex-wrap:wrap}
.titre-z h2{font-size:26px;font-weight:900;letter-spacing:-.02em}
.titre-z p{color:#64748b;font-weight:600}
.seqs{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:16px}
.sq{--sc:#2563eb;position:relative;background:#fff;border:1px solid var(--ligne);border-radius:22px;overflow:hidden;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.sq:hover{transform:translateY(-3px);box-shadow:0 22px 44px -26px color-mix(in srgb,var(--sc) 60%,#0f172a)}
.sq .hd{display:flex;gap:14px;align-items:center;padding:18px 18px 12px;background:linear-gradient(135deg,color-mix(in srgb,var(--sc) 12%,#fff),#fff 70%)}
.sq .lt{flex:none;width:54px;height:54px;border-radius:16px;display:grid;place-items:center;font-size:22px;font-weight:900;color:#fff;background:linear-gradient(135deg,var(--sc),color-mix(in srgb,var(--sc) 60%,#0f172a));box-shadow:0 10px 20px -10px var(--sc)}
.sq h3{font-size:17px;font-weight:850;line-height:1.25;color:var(--ink)}
.sq .th{font-size:13.5px;color:#64748b;padding:0 18px 12px;line-height:1.45}
.sq .tx{display:flex;gap:8px;flex-wrap:wrap;padding:0 18px 12px}
.sq .tx span{font-size:12px;font-weight:800;border-radius:999px;padding:4px 10px;background:#f1f5f9;color:#334155}
.sq .tx span.r{background:color-mix(in srgb,var(--sc) 14%,#fff);color:color-mix(in srgb,var(--sc) 80%,#0f172a)}
.sq .lk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid var(--ligne);margin-top:auto}
.sq .lk a{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px 11px;font-size:12.5px;font-weight:800;color:#334155;text-decoration:none;border-right:1px solid var(--ligne);position:relative}
.sq .lk a:last-child{border-right:0}
.sq .lk a:hover{background:color-mix(in srgb,var(--sc) 9%,#fff);color:var(--sc)}
.sq .lk a.off{opacity:.35;pointer-events:none}
.sq .lk a .pr{font-size:11px;font-weight:800;color:#94a3b8}
.sq .lk a .pr.ok{color:#16a34a}
.sq .bar{height:5px;background:#f1f5f9}.sq .bar i{display:block;height:100%;width:0;background:var(--sc);transition:width .6s}
.blanche{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:0;border-radius:24px;overflow:hidden;background:linear-gradient(135deg,#0b1220,#134e4a);color:#fff;margin-top:16px}
.blanche .g{padding:28px 30px}
.blanche h3{font-size:26px;font-weight:900;letter-spacing:-.02em;margin:8px 0 10px}
.blanche p{color:#cbd5e1;max-width:560px}
.blanche .d{background:rgba(255,255,255,.05);padding:28px 30px;display:flex;flex-direction:column;justify-content:center;gap:10px;border-left:1px solid rgba(255,255,255,.1)}
.blanche .d div{display:flex;justify-content:space-between;font-weight:700;color:#e2e8f0;border-bottom:1px dashed rgba(255,255,255,.15);padding-bottom:8px}
.blanche .d b{color:#fff}
.objectif{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.objectif .o{border:1px solid var(--ligne);border-radius:16px;padding:14px;background:#fff;text-align:center}
.objectif .o .rg{width:74px;height:74px;margin:0 auto 8px;border-radius:50%;display:grid;place-items:center;font-weight:900;font-size:17px;background:conic-gradient(var(--sc) calc(var(--v)*1%),#eef2f7 0);position:relative}
.objectif .o .rg::before{content:'';position:absolute;inset:8px;border-radius:50%;background:#fff}
.objectif .o .rg span{position:relative}
.objectif .o h4{font-size:14px;font-weight:850}
.objectif .o p{font-size:12.5px;color:#64748b}
.parc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.parc .p{border-radius:18px;padding:16px;background:#fff;border:1px solid var(--ligne);position:relative}
.parc .p .nn{width:30px;height:30px;border-radius:10px;display:grid;place-items:center;background:var(--c);color:#fff;font-weight:900;margin-bottom:8px}
.parc .p h4{font-size:15px;font-weight:850;margin-bottom:4px}
.parc .p p{font-size:13.5px;color:#64748b}
@media (max-width:900px){.stats{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:16px}.blanche{grid-template-columns:1fr}.blanche .d{border-left:0;border-top:1px solid rgba(255,255,255,.1)}.objectif{grid-template-columns:repeat(2,minmax(0,1fr))}.parc{grid-template-columns:1fr 1fr}.seqs{grid-template-columns:1fr}}
@media (max-width:520px){.parc{grid-template-columns:1fr}.sq .lk a{font-size:11px}}
.chrono-bar{position:sticky;top:58px;z-index:20;display:flex;gap:12px;align-items:center;flex-wrap:wrap;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border:1px solid var(--ligne);border-radius:18px;padding:10px 14px;margin-bottom:18px;box-shadow:0 12px 30px -24px rgba(15,23,42,.4)}
.chrono-bar .t{font-variant-numeric:tabular-nums;font-size:24px;font-weight:900;letter-spacing:-.01em;min-width:118px}
.chrono-bar .n{margin-left:auto;text-align:right}.chrono-bar .n b{font-size:22px;font-weight:900;color:var(--c)}
.chrono-bar .barre{height:8px;border-radius:8px;background:#e2e8f0;overflow:hidden}.chrono-bar .barre i{display:block;height:100%;width:0;background:var(--c);transition:width .5s}
.partie-h{display:flex;align-items:center;gap:12px;margin:30px 0 12px;padding:14px 18px;border-radius:18px;color:#fff}
.partie-h b{font-size:20px;font-weight:900}.partie-h span{opacity:.85;font-weight:700;font-size:14px}
'''

PROG_JS = r'''
(function(){ document.querySelectorAll('.sq[data-k]').forEach(sq=>{ const k=sq.dataset.k, n=+sq.dataset.n, ns=+sq.dataset.ns;
  const tp=Object.keys(K.get('tp-'+k,{})).length, ev=K.get('eval-'+k,null), co=K.get('cours-'+k,[]).length;
  const set=(cls,txt,ok)=>{ const e=sq.querySelector('.pr.'+cls); if(e){ e.textContent=txt; if(ok) e.classList.add('ok'); } };
  set('pc',co?Math.min(100,Math.round(100*co/ns))+' %':'—',co>=ns);
  set('pt',tp+' / '+n,tp>=n);
  const jj=['jeu-'+k,'jeu-'+k+'2'].some(x=>K.get(x,null)!==null); set('pj',jj?'joué':'jouer',jj);
  set('pe',ev!==null?String(ev).replace('.',',')+' / 20':'—',ev!==null&&ev>=16);
  const g=Math.round(100*(Math.min(1,co/ns)*.2+(tp/n)*.5+((ev||0)/20)*.3)); sq.querySelector('.bar i').style.width=g+'%';
  const o=document.querySelector('.o[data-k="'+k+'"]'); if(o){ o.style.setProperty('--v',g); o.querySelector('.rg span').textContent=g+' %'; }
 });
})();
'''



def construire(mods, OUT, g):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'commun'))
    import minihub
    svg, CSS, JS, HUB, fichiers, HERO_LOOP = g['svg'], g['CSS'], g['JS'], g['HUB'], g['fichiers'], g['HERO_LOOP']
    CODEPROF = ('<span class="codeprof" id="cp"><button type="button" id="cpBtn" title="Codes des évaluations">codes professeur</button><span class="valeur">'
        + ''.join(f'<span class="ligne"><span>Évaluation partie {"abcdef".index(k)+1}</span><b>{v}</b></span>' for k, v in g['CODES_EVAL'].items() if k in mods)
        + '</span></span><style>.codeprof{display:block;text-align:right;margin-top:10px;font-size:11px}.codeprof button{background:none;border:none;color:#cbd5e1;font-size:11px;font-family:inherit;cursor:pointer;padding:2px 4px;text-decoration:underline dotted}'
        '.codeprof .valeur{display:none;text-align:left;background:#fffbeb;border:1px solid #fde68a;border-radius:8px;padding:6px 10px;line-height:1.5}.codeprof .valeur .ligne{display:block;white-space:nowrap}'
        ".codeprof .valeur b{font-family:'Courier New',monospace;letter-spacing:2px;color:#b45309}.codeprof .valeur span{color:#92400e;font-size:10.5px;margin-right:6px}.codeprof.ouvert button{display:none}.codeprof.ouvert .valeur{display:inline-block}@media print{.codeprof{display:none}}</style>"
        '<script>(function(){var b=document.getElementById("cpBtn");if(b)b.onclick=function(){document.getElementById("cp").classList.add("ouvert");};})();</script>')
    def page(titre, couleurs, navh, hero, corps, scripts):
        c, cf, cs = couleurs
        return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titre)}</title>
<style>{CSS}
{HUB_CSS}
{minihub.MINI_CSS}
:root{{--c:{c};--cf:{cf};--cs:{cs}}}</style>
</head>
<body>
<header class="top"><a class="logo" href="{HUB}"><i>3e</i><span>Technologie 3e · Mécanique normalisée</span></a><nav>{navh}</nav></header>
{hero}
<main class="page">
{corps}
</main>
<footer class="pied">Technologie 3e — séquence « Mécanique normalisée » · ESTIC Don Bosco · <button class="lien-prof" id="lienProf" type="button">Espace professeur</button>{CODEPROF}</footer>
<div class="porte-prof" id="porteProf" hidden><div><b>Espace professeur</b><p>Le mode professeur affiche les encarts d’approfondissement dans les cours.</p><input id="mdpProf" type="password" placeholder="Mot de passe" autocomplete="off"><div class="pp-b"><button class="btn s" id="ppAnnul" type="button">Annuler</button><button class="btn p" id="ppOk" type="button">Entrer</button></div><p class="pp-err" id="ppErr"></p></div></div>
<script>{JS}</script>
<script>{scripts}</script>
</body>
</html>
"""
    def lien(k, h, t, on=False):
        return f'<a href="{h}" class="{"on" if on else ""}">{svg(k, 16)}<span>{t}</span></a>'
    cartes = []
    for k in 'abcd':
        if k not in mods: continue
        S = mods[k]; f = fichiers(k); col = S['couleurs'][0]
        n = len(S['tp']['missions']); ns = len(S['cours']['sections']) + 2
        tags = f'<span class="r">{len(S["cours"]["sections"])} parties de cours</span><span>{n} missions</span><span>{len(S["cours"]["anims"])} animations</span>'
        cartes.append(f"""<article class="sq" style="--sc:{col}" data-k="{k}" data-n="{n}" data-ns="{ns}"><div class="hd"><div class="lt">{LETTRE[k]}</div><h3>{S["titre"].split(" — ", 1)[-1]}</h3></div>
<p class="th">{THEME[k]}</p><div class="tx">{tags}</div><div class="bar"><i></i></div>
<div class="lk"><a href="{f["cours"]}">{svg("cours", 18)}<span>Cours</span><span class="pr pc">—</span></a><a href="{f["tp"]}">{svg("tp", 18)}<span>TP</span><span class="pr pt">—</span></a><a href="{f["jeu"]}">{svg("jeu", 18)}<span>Jeu</span><span class="pr pj">jouer</span></a><a href="{f["eval"]}">{svg("eval", 18)}<span>Éval.</span><span class="pr pe">—</span></a></div></article>""")
    objectif = ''.join(f'<div class="o" data-k="{k}" style="--sc:{mods[k]["couleurs"][0]};--v:0"><div class="rg"><span>0 %</span></div><h4>{NOMP[k]}</h4><p>TP fini, éval. ≥ 16</p></div>' for k in 'abcd' if k in mods)
    parcours = ''.join(f'<div class="p"><div class="nn">{i+1}</div><h4>{t}</h4><p>{d}</p></div>' for i, (t, d) in enumerate([
        ('Cours', 'Regarde les animations, lis les blocs courts, recopie la trace écrite.'),
        ('TP', 'Résous les missions. Chaque réponse se vérifie tout de suite.'),
        ('Jeu', 'Entraîne-toi en t’amusant : vise ton record.'),
        ('Évaluation', 'Teste-toi. Vise au moins 16 / 20 avant de passer à la suite.')]))
    groupes = []
    for k in 'abcdef':
        if k not in mods: continue
        S = mods[k]; f = fichiers(k); col = S['couleurs'][0]; t = S['titre'].split(' — ', 1)[-1]; n = 'abcdef'.index(k) + 1
        cs = [minihub.carte(f['cours'], 'Cours', f'Cours {n} — {t}', S['sous'], col),
              minihub.carte(f['tp'], 'TP', f'TP {n} — {S["tp"]["titre"].replace("TP — ", "")}', S['tp']['sous'], col),
              minihub.carte(f['jeu'], 'Jeu', f'Jeu {n} — {S["jeu"]["titre"]}', S['jeu']['sous'], col),
              minihub.carte(f['eval'], 'Évaluation', f'Évaluation {n} — {t}', S['eval']['sous'] + ' ' + S['eval']['texte'], col)]
        groupes.append((f'Partie {n} — {t}', col, cs))
    mini = minihub.section(groupes)
    nbm = sum(len(mods[k]['tp']['missions']) for k in mods)
    navh = lien('hub', HUB, 'Séquence', True) + lien('cours', fichiers('a')['cours'], 'Commencer') + '<a href="index.html">' + svg('hub', 16) + '<span>Portail</span></a>'
    hero = f"""<section class="hero"><div class="in"><div><div class="fil">Technologie 3e · Séquence longue</div><h1>Mécanique normalisée</h1><p class="sous">Le langage commun de tous les techniciens : tolérances, symboles géométriques, désignation des matériaux et composants du commerce. Quatre parties à connaître par cœur.</p><div class="chips"><span class="chip">4 parties</span><span class="chip">{nbm} missions de TP</span><span class="chip">4 jeux</span><span class="chip">4 évaluations</span></div></div><div class="vis"><canvas id="heroCv"></canvas></div></div></section>"""
    corps = f"""<div class="stats"><div class="s"><small>Parties</small><b>4</b></div><div class="s"><small>Normes étudiées</small><b>4</b></div><div class="s"><small>Missions de TP</small><b>{nbm}</b></div><div class="s"><small>Durée conseillée</small><b>8 séances</b></div><div class="s"><small>Niveau</small><b>3e</b></div></div>
<div class="titre-z"><h2>Comment avancer</h2><p>Une partie à la fois, dans l’ordre.</p></div><div class="parc">{parcours}</div>
<div class="titre-z"><h2>Les quatre parties</h2><p>Chaque partie a son cours, son TP, son jeu et son évaluation.</p></div><div class="seqs">{''.join(cartes)}</div>
<div class="titre-z"><h2>Ta progression</h2><p>Enregistrée sur cet ordinateur.</p></div><div class="objectif" style="grid-template-columns:repeat(4,minmax(0,1fr))">{objectif}</div>
{mini}"""
    import seq_a
    scripts = (HERO_LOOP % seq_a.HERO) + PROG_JS
    open(os.path.join(OUT, HUB), 'w', encoding='utf-8').write(page('Mécanique normalisée — Technologie 3e', ('#334155', '#0f172a', '#e2e8f0'), navh, hero, corps, scripts))
    print('hub ok')
