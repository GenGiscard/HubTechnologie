#!/usr/bin/env python3
"""Prépa 3e concours : parcours (hub), 6 cours, 6 TP, sujet 2026 par parties, sujet blanc de 4 h.
   Usage : python3 _outils/prepa_capet/gen.py [dossier]   (par défaut : racine du dépôt)"""
import os, sys, json, re, html, subprocess
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RAC = os.path.dirname(os.path.dirname(ICI)); OUT = sys.argv[1] if len(sys.argv) > 1 else RAC
sys.path[:0] = [ICI, os.path.join(RAC, '_outils', 'capet26')]
import gen26_pont as P, blanc
from accueil import page_hub
lis = lambda f: open(os.path.join(ICI, f), encoding='utf-8').read()
CSS = P.CSS + lis('style.css'); JS = P.JS.replace('e[0].isIntersecting', 'e[e.length-1].isIntersecting'); MOT = lis('moteur.js') + lis('figs.js'); svg = P.svg
FOR = '03_formules_capet3.html'
HUB, S26, SBL = '00_prepa_capet3.html', '05_capet3_sujet_2026.html', '05_capet3_sujet_blanc.html'
KS = ['0', 'a', 'b', 'c', 'd', 'e']; COUL = {'0': ('#0d9488', '#115e59', '#ccfbf1'), 'a': ('#2563eb', '#1e40af', '#dbeafe'), 'b': ('#7c3aed', '#5b21b6', '#ede9fe'), 'c': ('#db2777', '#9d174d', '#fce7f3'), 'd': ('#d97706', '#92400e', '#fef3c7'), 'e': ('#16a34a', '#166534', '#dcfce7'), 's': ('#4f46e5', '#312e81', '#e0e7ff')}
cours = lambda k: f'01_cours_capet3_{k}.html'; tp = lambda k: f'02_tp_capet3_{k}.html'; base = lambda k: f'01_bases_capet3_{k}.html'
META = json.loads(subprocess.run(['node', '-e', "const fs=require('fs');global.R={};const o={};for(const k of ['0','a','b','c','d','e']){const C=new Function(fs.readFileSync(process.argv[1]+'/ch_'+k+'.js','utf8')+';return CH')();o[k]={titre:C.titre,sous:C.sous,mm:C.mm,lecons:C.lecons.map(l=>[l.id,l.t]),anims:C.lecons.map(l=>l.anim).filter(x=>typeof x==='string'),n:C.exos.length}}console.log(JSON.stringify(o))", ICI], capture_output=True, text=True, check=True).stdout)
nom = lambda k: 'Départ' if k == '0' else 'Partie ' + k.upper()
esc = html.escape

def page(titre, coul, fil, h1, sous, corps, scripts, on, chips=()):
    c, cf, cs = coul
    li = lambda h, t, i, k: f'<a href="{h}" class="{"on" if k == on else ""}">{svg(i, 16)}<span>{t}</span></a>'
    nav = li(HUB, 'Parcours', 'hub', 'hub') + (li(base(on[1:]), 'Bases', 'cours', on if on[0] == 'b' else '') + li(cours(on[1:]), 'Cours', 'cours', on if on[0] == 'c' else '') + li(tp(on[1:]), 'TP', 'tp', on if on[0] == 't' else '') if on[0] in 'bct' else '') + li(FOR, 'Formules', 'jeu', 'for') + li(S26, 'Sujet 2026', 'eval', 's26') + li(SBL, 'Sujet blanc', 'horloge', 'sbl')
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{esc(titre)}</title>
<style>{CSS}
:root{{--c:{c};--cf:{cf};--cs:{cs}}}</style></head><body>
<header class="top"><a class="logo" href="{HUB}"><i>3e</i><span>Prépa CAPET 3e concours</span></a><nav>{nav}</nav></header>
<section class="hero"><div class="in" style="grid-template-columns:1fr"><div><div class="fil">{fil}</div><h1>{h1}</h1><p class="sous">{sous}</p><div class="chips">{"".join(f'<span class="chip">{x}</span>' for x in chips)}</div></div></div></section>
<main class="page">{corps}</main>
<footer class="pied">Préparation au CAPET 3e concours et au 3e CAFEP, SII option ingénierie mécanique.</footer>
<script>{JS}</script><script>{MOT}</script><script>{scripts}</script></body></html>
'''
ecrit = lambda f, t: open(os.path.join(OUT, f), 'w', encoding='utf-8').write(t)

BASES = json.loads(subprocess.run(['node', '-e', "const fs=require('fs');global.R={};const o={};for(const k of ['0','a','b','c','d','e']){const B=new Function(fs.readFileSync(process.argv[1]+'/base_'+k+'.js','utf8')+';return B')();o[k]={titre:B.titre,n:B.notions.map(x=>[x.id,x.t]),lien:B.lien}}console.log(JSON.stringify(o))", ICI], capture_output=True, text=True, check=True).stdout)
OU = {i: (k, t) for k in KS for i, t in BASES[k]['n']}
for k in KS:
    nb = BASES[k]
    corps = f'''{P.note('astuce', 'aucune connaissance n’est demandée ici. Bouge les curseurs, lis l’exemple, puis réponds. Si tu bloques, le bouton « montre-moi » donne la réponse expliquée.')}
<div class="bilan"><b>0</b><div class="barre"><i></i></div></div><div id="notions"></div>
<div class="suite"><a class="btn s" href="{HUB}">Retour au parcours</a><a class="btn p" href="{cours(k)}">Passer au cours</a></div>'''
    ecrit(base(k), page(f'Bases — {nb["titre"]}', COUL[k], f'{nom(k)} · Avant le cours', nb['titre'], 'On part de zéro, avec des exemples de tous les jours et des nombres simples.', corps, lis(f'base_{k}.js') + f';PREPA.bases(B,"c3:bases-{k}");', 'b'+k, [f'{len(nb["n"])} notions', 'Des curseurs à bouger', 'De toutes petites questions']))
for i, k in enumerate(KS):
    M = META[k]; ch = lis(f'ch_{k}.js'); suiv = KS[i+1] if i+1 < len(KS) else None
    som = ''.join(f'<a href="#{a}"><span>{n+1}</span>{t}</a>' for n, (a, t) in enumerate(M['lecons']))
    bl = ''.join(f'<section class="bloc" id="{a}"><h2><span class="n">{n+1}</span>{t}</h2><div class="lz"></div></section>' for n, (a, t) in enumerate(M['lecons']))
    mm = '<div class="mm">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in M['mm']) + '</div>'
    an = '{' + ','.join(f'{a}:{P.anim(a)}' for a in dict.fromkeys(M['anims'])) + '}'
    corps = f'''{P.note('astuce', f'des mots te sont inconnus ? Commence par <a href="{base(k)}">les bases de cette partie</a>, sans aucun prérequis.')}{mm}<div class="grille2"><aside class="sommaire"><h4>Leçons</h4>{som}<div class="barre"><i></i></div></aside><div>{bl}<div class="suite"><a class="btn s" href="{HUB}">Retour au parcours</a><a class="btn p" href="{tp(k)}">Passer au TP {svg("tp", 16)}</a></div></div></div>'''
    ecrit(cours(k), page(f'Cours — {M["titre"]}', COUL[k], f'{nom(k)} · Cours', M['titre'], M['sous'], corps, ch + f';PREPA.cours(CH,{an});K.sommaire("c3:cours-{k}");', 'c'+k, [f'{len(M["lecons"])} leçons', 'Exemples déroulés ligne par ligne', 'Vérification immédiate']))
    corps = f'''{P.note('info', 'chaque exercice se fait trois fois, avec de nouveaux nombres : <b>guidé</b>, puis <b>avec indices</b>, puis <b>comme au concours</b>. Une étoile par niveau d’aide.')}
<div class="bilan"><b>0</b><div class="barre"><i></i></div></div><div id="exos"></div>
<div class="suite"><a class="btn s" href="{cours(k)}">Revoir le cours</a>{f'<a class="btn p" href="{S26}#partie-{k}">Faire la vraie partie {k.upper()} de 2026 {svg("eval", 16)}</a>' if k != '0' else f'<a class="btn p" href="{cours("a")}">Commencer la partie A</a>'}{f'<a class="btn s" href="{cours(suiv)}">Partie suivante</a>' if suiv and k != '0' else ''}</div>'''
    ecrit(tp(k), page(f'TP — {M["titre"]}', COUL[k], f'{nom(k)} · TP', M['titre'], 'Des problèmes simples d’abord, puis de plus en plus proches du sujet.', corps, ch + ';CH.avant=' + json.dumps({e: [[f'{base(OU[x][0])}#{x}', OU[x][1]] for x in L] for e, L in BASES[k]['lien'].items()}, ensure_ascii=False) + f';PREPA.tp(CH,"c3:tp-{k}");', 't'+k, [f'{M["n"]} exercices', '3 niveaux d’aide', 'Nombres renouvelables']))

corps = f'''<div class="fst"><div><b id="fSues"></b>sues par cœur</div><div><b id="fVues"></b>commencées</div><div><b id="fDues"></b>à revoir</div><div><b id="fSerie"></b>d’affilée</div></div><div class="fbarre"><i id="fBar"></i></div>
<div class="suite" style="margin:0 0 16px"><a class="btn s" href="03_chansons_capet3.html">Les huit chansons : glitch hop, jazz, nu metal</a></div><div class="fong"><button>Séance du jour</button><button>Chanson</button><button>Jeu</button><button>Quelle formule ?</button><button>Toutes</button></div>
<section class="fpan"><div id="seance"></div></section>
<section class="fpan"><div class="rapz"><div id="paroles"></div><div><div id="grande"></div><div class="rco"><button class="btn p" id="play">Lancer la chanson</button><label><input type="checkbox" id="voix" checked>Voix</label><label><input type="checkbox" id="vite">Plus rapide</label><label><input type="checkbox" id="cache">Cacher la formule (dis-la, puis touche pour vérifier)</label></div></div></div>{P.note('astuce', 'touche le titre d’un couplet pour le répéter en boucle. Chante avec, puis cache la formule, puis coupe la voix.')}</section>
<section class="fpan"><div class="jh"><span>Points <b id="pts">0</b></span><span>Vies <b id="vies">3</b></span><span>Record <b id="rec">0</b></span><label><input type="checkbox" id="tout"> Toutes les formules</label></div><div id="ciel"><div class="goutte" style="top:30%">Une situation tombe. Touche la bonne formule avant le sol.</div></div><button class="btn p" id="go">Jouer</button><div id="tirs"></div><p id="expl"></p></section>
<section class="fpan"><h2 class="h2f" style="font-size:22px;font-weight:900;margin:0 0 4px">Qu’est-ce que je cherche ?</h2><p style="margin:0 0 14px">Lis la question, repère l’unité attendue, choisis la famille.</p><div id="groupes"></div><div id="cands"></div><h2 style="font-size:22px;font-weight:900;margin:28px 0 0">À toi de choisir</h2><div id="defi"></div></section>
<section class="fpan" id="pTout"><button class="btn s" id="imp">Imprimer la fiche</button><div id="toutes"></div></section>'''
NF = int(subprocess.run(['node', '-e', "console.log(new Function(require('fs').readFileSync(process.argv[1],'utf8')+';return FO.length')())", os.path.join(ICI, 'formules_data.js')], capture_output=True, text=True, check=True).stdout)
ecrit(FOR, page('Les formules par cœur — 3e concours', COUL['c'], 'À faire tous les jours', 'Les formules par cœur', 'Les retenir, et surtout savoir laquelle choisir.', corps, lis('formules_data.js') + lis('formules.js'), 'for', [f'{NF} formules', 'Une astuce pour chacune', 'Dix minutes par jour']))

import chansons
SON = '03_chansons_capet3.html'
assert sorted(i for c in chansons.CH for i in c[4]) == sorted(json.loads(subprocess.run(['node', '-e', "console.log(JSON.stringify(new Function(require('fs').readFileSync(process.argv[1],'utf8')+';return FO.map(f=>f.id)')()))", os.path.join(ICI, 'formules_data.js')], capture_output=True, text=True, check=True).stdout))
GEN = {'Glitch hop': '#7c3aed', 'Jazz': '#b45309', 'Nu metal': '#b91c1c'}
corps = """<div class="mm"><div><b>1. Ouvre Suno</b>Bouton « Create », puis le mode « Custom » ou « Advanced ».</div><div><b>2. Colle les trois textes</b>Paroles, style, puis titre, avec les boutons Copier.</div><div><b>3. Crée</b>Suno propose plusieurs versions : garde celle où les formules s’entendent le mieux.</div><div><b>4. Colle le lien ici</b>La chanson sera rangée à côté de ses formules.</div></div>"""
for n, (i, t, ge, st, L, pa) in enumerate(chansons.CH):
    corps += f'<article class="chs" id="{i}" data-f="{",".join(L)}" style="--g:{GEN[ge]}"><header><b>{n+1}</b><h2>{t}<small>{ge} · {len(L)} formules</small></h2></header><div class="cp"><div class="fx"></div><div class="outils"><button class="btn p" data-c="p">Copier les paroles</button><button class="btn s" data-c="s">Copier le style</button><button class="btn s" data-c="t">Copier le titre</button><a class="btn s" href="https://suno.com/create" target="_blank" rel="noopener">Ouvrir Suno</a></div><div class="lien"><input type="url" placeholder="Colle ici le lien de ta chanson" aria-label="Lien de la chanson"><button class="btn s ok">Ranger</button><a class="btn p ec" target="_blank" rel="noopener" hidden>Écouter</a></div><p class="dit"></p><details><summary>Lire les paroles</summary><pre class="pa">{esc(pa)}</pre></details><p class="st"><b>Style</b> <span>{esc(st)}</span></p></div></article>'
js = lis('formules_data.js') + r"""(()=>{const S=K.get('c3:chansons',{});document.querySelectorAll('.chs').forEach(a=>{const d=a.querySelector('.dit'),dire=(t,k)=>{d.className='dit on '+k;d.textContent=t;};a.querySelector('.fx').innerHTML=a.dataset.f.split(',').map(i=>{const f=FO.find(x=>x.id===i);return '<div><span class="gf">'+mx(f.f)+'</span><small>'+mx(f.si)+'</small></div>';}).join('');
const T={p:a.querySelector('.pa').textContent,s:a.querySelector('.st span').textContent,t:a.querySelector('h2').firstChild.textContent},N={p:'Paroles copiées.',s:'Style copié.',t:'Titre copié.'};a.querySelectorAll('[data-c]').forEach(b=>b.onclick=async()=>{const k=b.dataset.c;let ok=true;try{await navigator.clipboard.writeText(T[k]);}catch(e){const x=document.createElement('textarea');x.value=T[k];x.style.cssText='position:fixed;top:0;opacity:0';document.body.append(x);x.select();ok=document.execCommand('copy');x.remove();}dire(ok?N[k]+' Colle dans Suno.':'Copie impossible : ouvre les paroles et sélectionne le texte.',ok?'ok':'ko');});
const i=a.querySelector('input'),e=a.querySelector('.ec'),maj=()=>{const u=S[a.id];e.hidden=!u;if(u){e.href=u;i.value=u;}};a.querySelector('.ok').onclick=()=>{const m=i.value.match(/https:\/\/(?:www\.|app\.)?suno\.com\/[\w\-\/]+/);if(!i.value.trim()){delete S[a.id];}else if(!m)return dire('Ce lien ne vient pas de suno.com.','ko');else{S[a.id]=m[0];dire('Chanson rangée sur cet appareil.','ok');}K.set('c3:chansons',S);maj();};maj();});})();"""
ecrit(SON, page('Chansons des formules — 3e concours', COUL['b'], 'À écouter en voiture, en marchant', 'Huit chansons pour les formules', 'Chaque couplet dit quand utiliser la formule, ce que veut dire chaque lettre, et l’unité.', corps, js, 'for', ['Glitch hop', 'Jazz', 'Nu metal', '36 formules']))

# ---------- sujets ----------
def quest(idq, no, titre, pts, enonce, don, fig, corr, bar, ctl, cl='mx'):
    d = ''.join(f'<span class="mx">{x}</span>' for x in don)
    vals = esc(json.dumps([dict(l=l, r=r, u=u, tol=t) for l, r, u, t in ctl], ensure_ascii=False))
    return f'''<article class="sq" id="{idq}" data-pts="{pts}"><h3><span class="no">{no}</span><span class="mx">{titre}</span><span class="pt">{str(pts).replace('.', ',')} pt{'s' if pts >= 2 else ''}</span></h3><div class="eno {cl}">{enonce}</div>{f'<div class="donn">{d}</div>' if d else ''}{fig}
<button class="btn s voir" style="margin-top:12px">Voir le corrigé et le barème</button><div class="rc">{f'<div class="ctl" data-v="{vals}"></div>' if ctl else ''}{corr}<div class="bar">{''.join(f'<label><input type="checkbox">{b}</label>' for b in bar)}</div></div></article>'''
def barre(h): return f'<div class="barh"><span class="t">{h}</span><button class="btn p go">Démarrer</button><button class="btn g rz">Tout effacer</button><span class="n">0 / 20</span></div>'
MXJS = "document.querySelectorAll('.mx').forEach(e=>{e.innerHTML=mx(e.innerHTML)});"
AIDE = P.note('astuce', 'compose sur papier. Ensuite seulement, ouvre le corrigé et coche ce que tu as vraiment écrit : la note se calcule toute seule.')

corps, js, n26 = AIDE + P.note('info', 'le barème par question n’est pas publié : les points sont une estimation. Pour t’entraîner, fais une partie à la fois. Pour te tester, fais tout en 5 h.') + barre('5:00:00'), MXJS, 0
corps += '<div class="outils" style="border:0;padding:0;margin:0 0 10px">' + ''.join(f'<a class="btn s" href="#partie-{k}">Partie {k.upper()}</a>' for k in 'abcde') + '</div>'
for k in 'abcde':
    ms = P.missions(k); n26 += len(ms)
    corps += f'<div data-partie="{k}" id="partie-{k}" style="scroll-margin-top:130px;--c:{COUL[k][0]};--cf:{COUL[k][1]}"><div class="ptt"><b>Partie {k.upper()}</b><span>{META[k]["titre"]}</span><em>{len(ms)} questions</em></div>'
    for m in ms:
        en = m['enonce']
        for q in ([m['qcm']] if m.get('qcm') else []) + m.get('qcms', []):
            if q.get('q'): en += f'<p style="font-weight:700;margin-top:8px">{q["q"]}</p>'
        bar = ['J’ai annoncé le solide étudié, le principe ou la formule', 'Mon expression littérale est juste', 'Mon résultat est juste, avec son unité', 'J’ai conclu par une phrase'] if m.get('champs') else ['J’ai cité la définition ou le principe utilisé', 'Ma réponse est juste', 'Ma justification est complète', 'Ma phrase de conclusion répond à la question']
        fig = m.get('schema') or (f'<div id="fig_s{m["id"]}"></div>' if m.get('fig') else '')
        co = f'<h4 style="margin:6px 0">La démarche</h4>{m["reso"]}' + (f'<h4 style="margin:14px 0 6px">Ce qu’on écrit sur la copie</h4><div class="copie-modele">{m["copie"]}</div>' if m.get('copie') else '')
        corps += quest('s' + m['id'], m['q'], P.sub(m['titre']), m.get('pts', 1), en, [P.sub(x) for x in m.get('donnees', [])], fig, co, bar, [(P.sub(l), r, u, t) for l, r, u, t in m.get('champs', [])], '')
    corps += f'<div class="suite"><a class="btn s" href="{tp(k)}">Refaire le TP de la partie {k.upper()}</a></div></div>'
    js += P.anims_tp(k) + P.figs_js(ms, 's')
# les énoncés 2026 sont déjà en HTML : pas de conversion
corps = corps.replace('<span class="mx">', '<span>')
ecrit(S26, page('Sujet 2026 corrigé — 3e concours', COUL['s'], 'Session 2026 · 5 h · coefficient 4', 'Le sujet du 3e concours 2026', 'Une ligne de pultrusion et sa scie qui coupe en avançant. Le vrai sujet, à rédiger, puis à corriger avec le barème.', corps, js + 'PREPA.sujet("c3:sujet26",18000);', 's26', [f'{n26} questions', 'Schéma à chaque question', 'Corrigé et copie modèle']))

figs, nb = {}, 0
corps = AIDE + P.note('info', 'sujet original, construit sur le format annoncé pour 2027 : 4 h, parties obligatoires, puis une partie au choix. Ce n’est pas un sujet officiel.') + barre('4:00:00')
corps += '<section class="bloc"><h2>Le support</h2><p>Un robot portique range des cartons sur une palette. On étudie son axe vertical : un moteur et un réducteur entraînent un pignon, qui déplace un coulisseau à crémaillère. Le coulisseau porte un bras et une pince.</p><div class="fg" id="fSup" style="border:1px solid var(--ligne);border-radius:16px;overflow:hidden;max-width:820px;margin:14px 0"></div><div class="donn"><span class="mx">masse levée M = 60 kg</span><span class="mx">V_max = 0,8 m/s en 0,2 s</span><span class="mx">R = 30 mm</span><span class="mx">k = 1/10</span><span class="mx">η = 0,85</span><span class="mx">g = 9,81 m/s^2</span></div><p>Temps conseillé : lecture 15 min, partie 1 : 1 h 20, partie 2 : 50 min, partie 3 : 50 min, partie 4 : 35 min, relecture 10 min.</p></section>'
figs['fSup'] = (blanc.AXE, 380); opt = False
B_ = blanc
RAPPEL = {'1.2': (B_.ISO, 370), '1.5': (B_.CH, 270), '1.6': (B_.CH, 270), '1.7': (B_.LOI, 320), '1.8': (B_.CH, 270), '2.2': (B_.BRAS, 330), '2.3': (B_.BRAS, 330), '2.4': (B_.BRAS, 330), '2.5': (B_.BRAS, 330), '3.2': (B_.BRIDE, 330), '3.4': (B_.BRIDE, 330), '3.5': (B_.BRIDE, 330), '4A.2': (B_.AXE, 380), '4A.3': (B_.BOUCLE, 300), '4A.4': (B_.BOUCLE, 300), '4B.3': (B_.VERIN, 290), '4B.4': (B_.PINCE, 360)}
for no, t, typ, qs in blanc.PARTIES:
    if typ == 'option' and not opt:
        opt = True; corps += '<section class="bloc"><h2>Partie 4 : choisis une seule des deux</h2><p>Lis les deux avant de décider. Seule la partie choisie compte dans la note.</p><div class="outils" style="border:0;padding:0"><button class="btn s" data-choix="4A">4A : asservir l’axe</button><button class="btn s" data-choix="4B">4B : serrer le carton</button></div></section>'
    pts = sum(q[2] for q in qs); corps += f'<div data-partie="{no}"{" data-option=1" if typ == "option" else ""}><div class="ptt"><b>Partie {no}</b><span>{t}</span><em>{str(pts).replace(".", ",").replace(",0", "")} points</em></div>'
    for q, ti, pt, en, don, fg, H, co, ba, ctl in qs:
        i = 'b' + q.replace('.', '_'); nb += 1
        if not fg and q in RAPPEL: fg, H = RAPPEL[q]
        if fg: figs['f' + i] = (fg, H)
        corps += quest(i, q, ti, pt, en, don, f'<div class="fg" id="f{i}"></div>' if fg else '', '<h4 style="margin:6px 0">Corrigé rédigé</h4>' + ''.join(f'<div class="etape"><span class="num">{n+1}</span><div class="mx f">{x}</div></div>' for n, x in enumerate(co)), ba, ctl)
    corps += '</div>'
js = MXJS + ''.join(f'PREPA.figure(document.getElementById("{i}"),{{W:960,H:{h},draw(c,v,T){{{code}}}}},{{}});' for i, (code, h) in figs.items()) + 'PREPA.sujet("c3:blanc",14400);'
obl = sum(q[2] for p in blanc.PARTIES if p[2] == 'obligatoire' for q in p[3])
ecrit(SBL, page('Sujet blanc 4 h — 3e concours', COUL['s'], 'Sujet blanc original · 4 h', 'Axe vertical d’un robot de palettisation', 'Un nouveau support, jamais vu, pour vérifier que tu sais refaire tout seul.', corps, js, 'sbl', ['4 heures', f'{nb} questions, dont 4 au choix', 'Note calculée sur 20']))
page_hub(ecrit, page, META, BASES, base, KS, COUL, cours, tp, S26, SBL, FOR, NF, HUB, nom, svg, P.note, n26)
print('ok', n26, 'questions 2026,', nb, 'questions blanc, obligatoire', obl, 'pts')
