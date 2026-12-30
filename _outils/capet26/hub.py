# Hub du parcours CAPET SII 2026 et épreuve blanche
import os, html, json

TAUX = {'a': 14.9, 'b': 27.3, 'c': 5.6, 'd': 24.4, 'e': 28.3}
LETTRE = {'a': 'A', 'b': 'B', 'c': 'C', 'd': 'D', 'e': 'E', 'copie': 'M1', 'jury': 'M2'}
THEME = {
 'a': 'Isolements, PFD, chaîne de transmission, rendement, choix du moto-réducteur',
 'b': 'Inerties, énergie cinétique, TEC, choix de vérins pneumatiques',
 'c': 'Cohésion, torsion, moment quadratique, accouplement élastique',
 'd': 'Codeur incrémental, roulement sans glissement, schéma-bloc',
 'e': 'Procédés d’obtention, spécifications GPS, documents réponses',
 'copie': 'Structure d’une réponse, homogénéité, recul, gestion des 5 heures',
 'jury': 'Chiffres 2026, constats du jury, stratégie de points, plan de travail',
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
.sq .lk{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-top:1px solid var(--ligne);margin-top:auto}
.sq .lk a{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 4px 11px;font-size:12.5px;font-weight:800;color:#334155;text-decoration:none;border-right:1px solid var(--ligne);position:relative}
.sq .lk a:last-child{border-right:0}
.sq .lk a:hover{background:color-mix(in srgb,var(--sc) 9%,#fff);color:var(--sc)}
.sq .lk a.off{opacity:.35;pointer-events:none}
.sq .lk a .pr{font-size:11px;font-weight:800;color:#94a3b8}
.sq .lk a .pr.ok{color:#16a34a}
.sq .bar{height:5px;background:#f1f5f9}.sq .bar i{display:block;height:100%;width:0;background:var(--sc);transition:width .6s}
.blanche{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:0;border-radius:24px;overflow:hidden;background:linear-gradient(135deg,#0b1220,#1e1b4b);color:#fff;margin-top:16px}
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
 const bl=K.get('blanche-note',null); const e=document.getElementById('blNote'); if(e&&bl!==null) e.textContent=String(bl).replace('.',',')+' / 20';
})();
'''


def construire(mods, OUT, g):
    svg, CSS, JS, HUB, BLANCHE, fichiers, HERO_LOOP, mission_html, note = g['svg'], g['CSS'], g['JS'], g['HUB'], g['BLANCHE'], g['fichiers'], g['HERO_LOOP'], g['mission_html'], g['note']
    import seq_a

    def page(titre, couleurs, navh, hero, corps, scripts, extra_css=''):
        c, cf, cs = couleurs
        return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(titre)}</title>
<style>{CSS}
{HUB_CSS}{extra_css}
:root{{--c:{c};--cf:{cf};--cs:{cs}}}</style>
</head>
<body>
<header class="top"><a class="logo" href="{HUB}"><i>26</i><span>CAPET SII 2026 · Module de coupe</span></a><nav>{navh}</nav></header>
{hero}
<main class="page">
{corps}
</main>
<footer class="pied">CAPET SII option ingénierie mécanique, session 2026 — module de coupe d’une ligne de pultrusion. Préparation conçue d’après le sujet et le rapport du jury.</footer>
<script>{JS}</script>
<script>{scripts}</script>
</body>
</html>
'''

    def lien(k, h, t, on=False):
        return f'<a href="{h}" class="{"on" if on else ""}">{svg(k, 16)}<span>{t}</span></a>'

    nb_q = sum(len(mods[k]['tp']['missions']) for k in 'abcde' if k in mods)

    # ---------------- HUB ----------------
    cartes = []
    for k in ['a', 'b', 'c', 'd', 'e', 'copie', 'jury']:
        if k not in mods: continue
        S = mods[k]; f = fichiers(k); col = S['couleurs'][0]
        n = len(S['tp']['missions']); ns = len(S['cours']['sections']) + 2
        vid = S.get('video')
        tags = (f'<span class="r">Réussite 2026 : {str(TAUX[k]).replace(".", ",")} %</span>' if k in TAUX else '<span class="r">Méthode</span>') + f'<span>{n} questions guidées</span>' + (f'<span>{len(S["cours"]["anims"])} animations</span>')
        lv = lien('video', vid[0]['url'] if vid else '#', 'Vidéo')
        if vid: lv = f'<a href="{vid[0]["url"]}" target="_blank" rel="noopener">{svg("video", 18)}<span>Vidéo</span><span class="pr">{html.escape(vid[0].get("tag", ""))[:16]}</span></a>'
        else: lv = f'<a class="off">{svg("video", 18)}<span>Vidéo</span><span class="pr">aucune</span></a>'
        cartes.append(f'''<article class="sq" style="--sc:{col}" data-k="{k}" data-n="{n}" data-ns="{ns}"><div class="hd"><div class="lt">{LETTRE[k]}</div><h3>{S["titre"].replace("Partie " + LETTRE[k] + " — ", "").replace("Méthode — ", "")}</h3></div>
<p class="th">{THEME[k]}</p><div class="tx">{tags}</div><div class="bar"><i></i></div>
<div class="lk">{lv}<a href="{f["cours"]}">{svg("cours", 18)}<span>Cours</span><span class="pr pc">—</span></a><a href="{f["tp"]}">{svg("tp", 18)}<span>TP</span><span class="pr pt">—</span></a><a href="{f["jeu"]}">{svg("jeu", 18)}<span>Jeu</span><span class="pr pj">jouer</span></a><a href="{f["eval"]}">{svg("eval", 18)}<span>Éval.</span><span class="pr pe">—</span></a></div></article>''')

    objectif = ''.join(f'<div class="o" data-k="{k}" style="--sc:{mods[k]["couleurs"][0]};--v:0"><div class="rg"><span>0 %</span></div><h4>Partie {LETTRE[k]}</h4><p>TP complet et éval. ≥ 16</p></div>' for k in 'abcde' if k in mods)

    parcours = ''.join(f'<div class="p"><div class="nn">{i+1}</div><h4>{t}</h4><p>{d}</p></div>' for i, (t, d) in enumerate([
        ('Méthode de la copie', 'Avant tout calcul : ce que le correcteur attend sur chaque ligne.'),
        ('Parties A à E', 'Dans l’ordre : vidéo, cours animé, TP sur les vraies questions, jeu, évaluation.'),
        ('Conseils du jury', 'Les chiffres 2026, la stratégie de points et le plan de travail.'),
        ('Épreuve blanche', f'Les {nb_q} questions en 5 heures, chronométrées, avec estimation de la note.')]))

    navh = lien('hub', HUB, 'Parcours', True) + lien('cours', fichiers('copie')['cours'], 'Méthode') + lien('jury', fichiers('jury')['cours'], 'Jury') + lien('horloge', BLANCHE, 'Épreuve blanche')
    hero = f'''<section class="hero"><div class="in"><div><div class="fil">CAPET SII · option ingénierie mécanique · session 2026</div><h1>Module de coupe d’une ligne de pultrusion</h1><p class="sous">Le sujet 2026, question par question : une séquence complète par partie, deux séquences de méthode et une épreuve blanche. Objectif : savoir tout traiter, et le rédiger comme le jury l’attend.</p><div class="chips"><span class="chip">5 parties, {nb_q} questions</span><span class="chip">7 séquences</span><span class="chip">Corrigés détaillés et rédactions modèles</span></div></div><div class="vis"><canvas id="heroCv"></canvas></div></div></section>'''
    corps = f'''<div class="stats"><div class="s"><small>Durée</small><b>5 h</b></div><div class="s"><small>Coefficient</small><b>4</b></div><div class="s"><small>Questions</small><b>{nb_q}</b></div><div class="s"><small>Partie la moins réussie</small><b>C · 5,6 %</b></div><div class="s"><small>Épreuve blanche</small><b id="blNote">—</b></div></div>
<div class="suite" style="margin:0 0 20px"><a class="btn p" href="00_prepa_capet3.html">Nouveau : le parcours pas à pas pour le 3e concours</a></div>
<div class="titre-z"><h2>Comment avancer</h2><p>Quatre étapes, environ 8 semaines.</p></div><div class="parc">{parcours}</div>
<div class="titre-z"><h2>Les cinq parties du sujet</h2><p>Une séquence complète par partie, dans l’ordre du sujet.</p></div><div class="seqs">{''.join(cartes[:5])}</div>
<div class="titre-z"><h2>Méthode</h2><p>Ce qui rapporte des points sur toutes les questions à la fois.</p></div><div class="seqs">{''.join(cartes[5:])}</div>
<div class="titre-z"><h2>Objectif 20 / 20</h2><p>Une partie est acquise quand son TP est complet et que l’évaluation dépasse 16.</p></div><div class="objectif">{objectif}</div>
<div class="blanche"><div class="g"><span class="pill" style="background:rgba(255,255,255,.12);color:#e0e7ff">Mise en condition</span><h3>Épreuve blanche 2026</h3><p>Toutes les questions du sujet, partie par partie, avec un chronomètre de 5 heures et l’estimation de ta note. Les corrigés restent consultables : ouvre-les seulement après avoir répondu.</p><a class="btn p" style="margin-top:16px;background:#fff;color:#1e1b4b" href="{BLANCHE}">Commencer l’épreuve {svg("horloge", 16)}</a></div><div class="d"><div><span>Durée</span><b>5 h</b></div><div><span>Questions vérifiables</span><b>{nb_q}</b></div><div><span>Barème</span><b>estimé, sur 20</b></div><div style="border:0"><span>Meilleure note</span><b id="blNote2">—</b></div></div></div>
{note('info', 'deux erreurs du corrigé officiel sont signalées dans les séquences : la puissance de A.11 (environ 46 W et non 440 W) et l’unité de K<sub>cod</sub> en D.2 (inc/rad et non inc/s).')}
<p style="font-size:13px;color:#64748b;margin-top:10px">Les vidéos ouvrent une recherche YouTube : les épisodes de C’est pas sorcier ne sont pas tous en ligne de façon stable.</p>'''
    scripts = (HERO_LOOP % seq_a.HERO) + PROG_JS + "(function(){const b=K.get('blanche-note',null);const e=document.getElementById('blNote2');if(e&&b!==null)e.textContent=String(b).replace('.',',')+' / 20';})();"
    open(os.path.join(OUT, HUB), 'w', encoding='utf-8').write(page('CAPET SII 2026 — Module de coupe (pultrusion)', ('#4f46e5', '#312e81', '#e0e7ff'), navh, hero, corps, scripts))
    print('hub ok')

    # ---------------- ÉPREUVE BLANCHE ----------------
    sections, anims, total = '', '', 0
    for k in 'abcde':
        if k not in mods: continue
        S = mods[k]; col = S['couleurs'][0]; ms = S['tp']['missions']
        pts = sum(m.get('pts', 1) for m in ms); total += pts
        sections += f'<div class="partie-h" style="background:linear-gradient(135deg,{col},{S["couleurs"][1]})"><b>Partie {LETTRE[k]}</b><span>{THEME[k]} · {len(ms)} questions</span></div>'
        for m in ms:
            h = mission_html(m, 'bl')
            sections += h.replace('<article class="mission"', f'<article class="mission" data-pts="{m.get("pts", 1)}"', 1)
        for aid, code in S['tp'].get('anims', {}).items():
            anims += f'K.anim("{aid}",{code});\n'
        anims += g['figs_js'](ms, 'bl')
    navb = lien('hub', HUB, 'Parcours') + lien('horloge', BLANCHE, 'Épreuve blanche', True)
    heroB = f'<section class="hero"><div class="in"><div><div class="fil">CAPET SII 2026 · Épreuve blanche</div><h1>Le sujet complet en 5 heures</h1><p class="sous">Lance le chronomètre, traite les questions dans l’ordre de ton choix et vérifie chaque réponse. La note estimée se met à jour en direct.</p><div class="chips"><span class="chip">{nb_q} questions</span><span class="chip">Barème estimé sur 20</span><span class="chip">Chronomètre 5 h</span></div></div></div></section>'
    corpsB = f'''<div class="chrono-bar"><span class="t" id="ch">5:00:00</span><button class="btn p" id="chGo">Démarrer</button><button class="btn s" id="chRaz">Réinitialiser</button><div class="barre" style="flex:1;min-width:120px"><i id="chB"></i></div><div class="n"><small style="display:block;font-size:11px;font-weight:800;color:#64748b;text-transform:uppercase">Note estimée</small><b id="nt">0 / 20</b></div></div>
{note('astuce', 'compose d’abord sur papier, comme le jour J, puis saisis tes résultats. Les corrigés sont sous chaque question : ne les ouvre qu’après avoir répondu.')}
{note('info', 'le barème officiel n’est pas publié : chaque question vaut un nombre de points estimé d’après sa longueur et sa difficulté. Note sur un total de ' + str(total).replace('.', ',') + ' points ramené à 20.')}
<div class="prog"><b>0 / {nb_q}</b><div class="barre"><i></i></div><button class="btn g" id="razTP">Effacer mes réponses</button></div>
{sections}
<div class="suite"><a class="btn s" href="{HUB}">Retour au parcours</a></div>'''
    jsB = anims + 'K.tp("tp-blanche");' + r'''
(function(){ const D=5*3600; let st=K.get('blanche-chrono',{e:0,run:false,t0:0});
 const el=document.getElementById('ch'), b=document.getElementById('chGo'), bar=document.getElementById('chB');
 const ecoule=()=>st.e+(st.run?(Date.now()-st.t0)/1000:0);
 const fmt=s=>{ s=Math.max(0,Math.round(s)); return Math.floor(s/3600)+':'+String(Math.floor(s%3600/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0'); };
 function aff(){ const r=D-ecoule(); el.textContent=fmt(r); el.style.color=r<1800?'#dc2626':''; bar.style.width=Math.min(100,100*ecoule()/D)+'%'; b.textContent=st.run?'Pause':(st.e>0?'Reprendre':'Démarrer'); if(r<=0&&st.run){ st.e=D; st.run=false; K.set('blanche-chrono',st); } }
 b.onclick=()=>{ if(st.run){ st.e=ecoule(); st.run=false; } else { st.t0=Date.now(); st.run=true; } K.set('blanche-chrono',st); aff(); };
 document.getElementById('chRaz').onclick=()=>{ st={e:0,run:false,t0:0}; K.set('blanche-chrono',st); aff(); };
 setInterval(aff,500); aff();
 const ms=[...document.querySelectorAll('.mission')]; const tot=ms.reduce((a,m)=>a+(+m.dataset.pts||1),0);
 function note(){ const et=K.get('tp-blanche',{}); const p=ms.reduce((a,m)=>a+(et[m.id]?(+m.dataset.pts||1):0),0); const n=Math.round(200*p/tot)/10; document.getElementById('nt').textContent=String(n).replace('.',',')+' / 20'; const best=Math.max(n,K.get('blanche-note',0)||0); if(p>0) K.set('blanche-note',best); }
 document.addEventListener('click',e=>{ if(e.target.closest('.verif')||e.target.id==='razTP') setTimeout(note,30); }); note();
})();'''
    open(os.path.join(OUT, BLANCHE), 'w', encoding='utf-8').write(page('Épreuve blanche — CAPET SII 2026', ('#4f46e5', '#312e81', '#e0e7ff'), navb, heroB, corpsB, jsB))
    print('épreuve blanche ok', nb_q, 'questions,', total, 'pts')
