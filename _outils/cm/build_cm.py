#!/usr/bin/env python3
"""Cours « Comment ça marche ? » au gabarit moderne (menu latéral, animations en phases, simulateur, exercices vérifiés).
Usage : python3 _outils/cm/build_cm.py [id ...]   (sans argument : les 7 objets)
Contenus : cm_data.py ; dessins : scenes/<id>.js ; moteur et thème repris de 01_cours_cao.html."""
import re, os, sys, json, html
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(D, '..', '..'))
sys.path.insert(0, D)
from cm_data import OBJETS
T = open(os.path.join(REPO, '01_cours_cao.html'), encoding='utf-8').read()
STYLES = re.findall(r'(<style[^>]*>.*?</style>)', T, re.S)
FONTS = re.search(r'<link rel="preconnect"[^\n]*', T).group(0)
JS = re.findall(r'<script[^>]*>(.*?)</script>', T, re.S)[-1]
ENGINE = JS[:JS.index('/* ====== Outils CAO')]
X4 = open(os.path.join(REPO, '_outils/cours_anim/anim_c4.js'), encoding='utf-8').read()
C, CF = '#b45309', '#92400e'
EXTRA_CSS = '''<style id="cm-css">
:root{--c:%s;--cf:%s}
.enigme{background:#fff;border-radius:24px;padding:26px 30px;box-shadow:var(--ombre-c);border-left:8px solid var(--c);font-size:21px;font-weight:800;line-height:1.4}
.enigme small{display:block;margin-top:10px;font-size:15.5px;font-weight:700;color:var(--gris)}
.cahier{margin-top:18px;display:flex;gap:12px;align-items:center;background:#fffbeb;border:2px dashed #f59e0b;border-radius:16px;padding:12px 16px;font-weight:800;color:#92400e}
.cahier svg{flex:none}
.simbox{background:#fff;border-radius:24px;box-shadow:var(--ombre-c);padding:18px}
.simbox canvas{width:100%%;height:auto;display:block;border-radius:16px}
.ctrl{display:flex;flex-wrap:wrap;gap:12px 22px;align-items:center;justify-content:center;margin-top:14px;font-weight:800}
.ctrl input[type=range]{width:130px;accent-color:var(--c)}
.ctrl .val{min-width:64px;display:inline-block;color:var(--cf)}
.cbtn{border:0;border-radius:999px;padding:10px 18px;font:800 15px Nunito,sans-serif;background:var(--ct);color:var(--cf);cursor:pointer}
.cbtn.on,.cbtn:hover{background:linear-gradient(135deg,var(--c),var(--cf));color:#fff}
.simmsg{margin-top:12px;text-align:center;font-weight:800;font-size:16.5px;color:#334155;min-height:24px}
.ail{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.ail .carte h3{margin:6px 0 6px;font-size:18px}.ail .carte p{margin:0;color:#475569;font-size:15.5px;line-height:1.45}
.ail .tag{display:inline-block;font-size:12.5px;font-weight:900;color:var(--cf);background:var(--ct);border-radius:999px;padding:3px 10px}
.qz{display:flex;flex-direction:column;gap:14px}
.q{background:#fff;border-radius:18px;padding:16px 20px;box-shadow:0 8px 22px -16px rgba(15,23,42,.35);border:2px solid transparent}
.q.ok{border-color:#16a34a}.q.ko{border-color:#dc2626}
.q .qt{font-weight:800;font-size:16.5px;margin-bottom:10px}.q .qt b{color:var(--cf)}
.q .opts{display:flex;flex-wrap:wrap;gap:8px}
.q .opts label{border:2px solid #e2e8f0;border-radius:12px;padding:7px 14px;font-weight:700;cursor:pointer;background:#f8fafc}
.q .opts input{display:none}.q .opts label:has(input:checked){border-color:var(--c);background:var(--ct);color:var(--cf)}
.q input.num{font:800 16px Nunito,sans-serif;width:120px;padding:7px 10px;border:2px solid #e2e8f0;border-radius:12px}
.q .u{font-weight:800;margin-left:6px;color:var(--gris)}
.q .fb{margin-top:8px;font-weight:800;font-size:14.5px}.q.ok .fb{color:#15803d}.q.ko .fb{color:#b91c1c}
.qbar{display:flex;gap:14px;align-items:center;margin-top:6px}
.qscore{font-weight:900;font-size:18px;color:var(--cf)}
@media (max-width:900px){.intro{grid-template-columns:1fr}}
</style>''' % (C, CF)
CAHIER = '<svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 4h12a3 3 0 0 1 3 3v13H7a3 3 0 0 1-3-3z"/><path d="M8 8h7M8 12h7"/></svg>'
COMP = {
 'T2C4': ('T2 · C4', 'Décrire et caractériser l’organisation interne d’un objet ou d’un système technique et ses échanges avec son environnement'),
 'T2C5': ('T2 · C5', 'Identifier un dysfonctionnement d’un objet technique et y remédier'),
 'T1C3': ('T1 · C3', 'Caractériser et choisir un objet ou un système technique selon différents critères'),
 'T1C1': ('T1 · C1', 'Décrire les liens entre usages et évolutions technologiques des objets et des systèmes techniques'),
 'T3C8': ('T3 · C8', 'Valider les solutions techniques par des simulations ou par des protocoles de tests'),
}
def anim_html(nom, cv):
    N = nom[0].upper() + nom[1:]
    return f'''<div class="animbox">
 <canvas id="cv{N}" width="820" height="380"></canvas>
 <div class="legende"><div class="caption" id="cap{N}"></div></div>
 <div class="anavig">
 <button class="navbtn" data-prev="{nom}">◀ Précédent</button>
 <div class="phasepts" id="pts{N}"></div>
 <button class="navbtn" data-next="{nom}">Suivant ▶</button>
 <button class="rejbtn" data-anim="{nom}">⟳ Rejouer l’étape</button>
 </div>
 </div>'''
QZ_JS = r'''
/* ====== EXERCICES : réponses vérifiables ====== */
(function(){ const Z=document.getElementById('qz'); if(!Z) return; const Q=window.CM_QZ;
 const norm=v=>parseFloat(String(v).replace(/\s/g,'').replace(',','.'));
 Z.innerHTML=Q.map((q,i)=>`<div class="q" id="q${i}"><div class="qt">${i+1}. ${q.q}</div>`+(q.opts?`<div class="opts">${q.opts.map((o,k)=>`<label><input type="radio" name="r${i}" value="${k}">${o}</label>`).join('')}</div>`:`<input class="num" inputmode="decimal" id="n${i}" autocomplete="off"><span class="u">${q.u||''}</span>`)+`<div class="fb"></div></div>`).join('')+
  `<div class="qbar"><button class="cbtn on" id="qv">Valider mes réponses</button><span class="qscore" id="qs"></span></div>`;
 document.getElementById('qv').addEventListener('click',()=>{ let ok=0;
  Q.forEach((q,i)=>{ const el=document.getElementById('q'+i); let bon;
   if(q.opts){ const r=el.querySelector('input:checked'); bon=r&&+r.value===q.a; }
   else { const v=norm(document.getElementById('n'+i).value); bon=!isNaN(v)&&Math.abs(v-q.a)<=(q.tol||0)+1e-9; }
   el.classList.toggle('ok',!!bon); el.classList.toggle('ko',!bon); el.querySelector('.fb').textContent=bon?'Juste. '+(q.ex||''):'Pas encore. '+(q.aide||'Relis l’animation correspondante.');
   if(bon) ok++; });
  document.getElementById('qs').textContent=ok+' / '+Q.length; });
})();
'''
TRACE_JS = r'''
/* ====== TRACE ÉCRITE ====== */
(function(){ const cv=document.getElementById('cvTrace'); if(!cv) return; const W=860,H=200,dpr=2.5; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d'); c.setTransform(dpr,0,0,dpr,0,0);
 const B=window.CM_TR.b, A='%s', F='%s';
 const dessin=()=>{ c.clearRect(0,0,W,H); c.fillStyle='#fff'; c.fillRect(0,0,W,H); G.texte(c,window.CM_TR.t,430,28,F,14.5);
  const n=B.length, m=24, e=30, w=Math.floor((W-2*m-(n-1)*e)/n);
  B.forEach((b,i)=>{ const x=m+i*(w+e); c.save(); c.shadowColor='rgba(180,83,9,.18)'; c.shadowBlur=10; c.shadowOffsetY=3; const g=c.createLinearGradient(0,58,0,126); g.addColorStop(0,'#fffbeb'); g.addColorStop(1,'#fde9c8'); c.fillStyle=g; G.boite(c,x,58,w,68,14); c.fill(); c.restore();
   c.strokeStyle=A; c.lineWidth=2; G.boite(c,x,58,w,68,14); c.stroke(); G.texte(c,b[0],x+w/2,88,F,13); G.texte(c,b[1],x+w/2,108,'#6b5a45',11.5);
   if(i<n-1) X.fl(c,x+w+4,92,x+w+e-4,92,A,2.6,10); });
  G.texte(c,window.CM_TR.bas,430,168,'#475569',13.5); };
 dessin(); document.fonts&&document.fonts.ready&&document.fonts.ready.then(dessin); })();
''' % (C, CF)
NAV_JS = r'''
/* ---------- Boutons + menu + clavier ---------- */
document.querySelectorAll('button[data-prev]').forEach(b => b.addEventListener('click', () => ANIMS[b.dataset.prev].precedent()));
document.querySelectorAll('button[data-next]').forEach(b => b.addEventListener('click', () => ANIMS[b.dataset.next].suivant()));
document.querySelectorAll('button[data-anim]').forEach(b => b.addEventListener('click', () => ANIMS[b.dataset.anim].rejouer()));
const slideAnim = %s;
const obsAnim = new IntersectionObserver(es => { es.forEach(en => { if (en.isIntersecting && slideAnim[en.target.id]) ANIMS[slideAnim[en.target.id]].demarrer(); }); }, { threshold: 0.5 });
Object.keys(slideAnim).forEach(id => obsAnim.observe(document.getElementById(id)));
const liens = [...document.querySelectorAll('#menu a')];
const obsMenu = new IntersectionObserver(es => { es.forEach(en => { if (en.isIntersecting) liens.forEach(a => a.classList.toggle('actif', a.getAttribute('href') === '#' + en.target.id)); }); }, { threshold: 0.5 });
document.querySelectorAll('section.slide').forEach(s => obsMenu.observe(s));
const slides = [...document.querySelectorAll('section.slide')];
function slideCourante() { const y = window.scrollY + window.innerHeight / 2; let best = 0; slides.forEach((s, i) => { if (s.offsetTop < y) best = i; }); return best; }
document.addEventListener('keydown', e => { if (e.target.closest('input')) return;
  if (e.key === 'ArrowDown' || e.key === 'PageDown') { e.preventDefault(); slides[Math.min(slides.length - 1, slideCourante() + 1)].scrollIntoView({ behavior: 'smooth' }); }
  if (e.key === 'ArrowUp' || e.key === 'PageUp') { e.preventDefault(); slides[Math.max(0, slideCourante() - 1)].scrollIntoView({ behavior: 'smooth' }); }
});
'''
def build(oid):
    o = OBJETS[oid]
    secs = []; nav = []; slide_anim = {}
    def add(titre, menu, body):
        sid = f's{len(secs) + 1}'; nav.append(f' <a href="#{sid}"><span class="dot"></span>{menu}</a>'); secs.append(f'<section class="slide" id="{sid}">\n{body}\n</section>'); return sid
    comp = ''.join(f'<tr><td class="obj-code">{COMP[k][0]}</td><td>{COMP[k][1]}</td></tr>' for k in o['comp'])
    add('', o['menu0'], f''' <div class="intro"><div class="intro-txt"><div class="eyebrow">Comment ça marche ? · Cycle 4</div>
 <h1>{o['h1']}</h1>
 <p class="sous" style="margin-top:16px">{o['lead']}</p></div><img class="intro-img" src="img/portail/{o['img']}.webp" alt=""></div>
 <div id="sObj" class="obj-bloc">
  <div class="obj-t">OBJECTIFS DE LA SÉQUENCE</div>
  <ul>{''.join(f'<li>{x}</li>' for x in o['obj'])}</ul>
  <div class="obj-t">COMPÉTENCES TRAVAILLÉES — BO n° 9 du 29 février 2024</div>
  <table>{comp}</table>
 </div>''')
    add('', 'L’énigme', f''' <h2>L’énigme</h2>
 <div class="enigme">{o['enigme']}<small>{o['enigme2']}</small></div>
 <div class="cahier">{CAHIER}<span>Sur ton cahier : écris ton hypothèse avant de continuer.</span></div>''')
    for part in o['parts']:
        if part[0] == 'anim':
            _, nom, titre, menu = part[:4]; intro = part[4] if len(part) > 4 else ''
            sid = add(titre, menu, f' <h2>{titre}</h2>\n' + (f' <p class="sous" style="margin-bottom:16px">{intro}</p>\n' if intro else '') + ' ' + anim_html(nom, nom)); slide_anim[sid] = nom
        elif part[0] == 'sim':
            _, titre, menu, intro, ctrl = part
            add(titre, menu, f''' <h2>{titre}</h2>
 <p class="sous" style="margin-bottom:16px">{intro}</p>
 <div class="simbox"><canvas id="cvSim" width="820" height="380"></canvas><div class="ctrl">{ctrl}</div><div class="simmsg" id="simMsg"></div></div>''')
        elif part[0] == 'ailleurs':
            _, titre, cartes, chute = part
            add(titre, 'Ailleurs', f''' <h2>{titre}</h2>
 <div class="ail">{''.join(f'<div class="carte"><span class="tag">{t}</span><h3>{h}</h3><p>{p}</p></div>' for t, h, p in cartes)}</div>
 <p class="sous" style="margin-top:20px">{chute}</p>''')
    add('Exercices', 'Exercices', ' <h2>Exercices</h2>\n <p class="sous" style="margin-bottom:14px">Calculs sur le cahier, puis valide.</p>\n <div class="qz" id="qz"></div>')
    tr = o['trace']
    add('À retenir', 'À retenir', f''' <h2>À retenir</h2>
 <div id="sTrace" class="trace-bloc">
  <h2>Trace écrite</h2><p class="tr-consigne">À recopier sur le cahier, schéma compris.</p>
  <canvas id="cvTrace" width="860" height="200" class="tr-schema"></canvas>
  <ul class="tr-liste">{''.join(f'<li>{x}</li>' for x in tr['l'])}</ul>
 </div>''')
    scenes = open(os.path.join(D, 'scenes', oid + '.js'), encoding='utf-8').read()
    data = f"window.CM_QZ={json.dumps(o['qz'], ensure_ascii=False)};\nwindow.CM_TR={json.dumps(dict(t=tr['t'], b=tr['b'], bas=tr['bas']), ensure_ascii=False)};\n"
    js = ENGINE + '\n' + X4 + '\n' + data + scenes + QZ_JS + TRACE_JS + NAV_JS % json.dumps(slide_anim)
    page = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Cours — {html.escape(o['titre'])} · Comment ça marche ? · ESTIC</title>
{STYLES[0]}
{FONTS}
{STYLES[1]}
{EXTRA_CSS}
</head>
<body>
<div class="estic-bar">
 <img alt="Logo ESTIC" src="logo_estic.png">
 <div class="id"><b>Professeur AGOSTINI</b><span>Technologie · ESTIC</span></div>
 <div class="copy">© ESTIC — Tous droits réservés</div>
</div>
<div class="layout">
<nav class="side" id="menu">
{chr(10).join(nav)}
 <div class="aide">Navigation : molette ou touches <span class="kbd">↑</span> <span class="kbd">↓</span></div>
</nav>
<main>
{chr(10).join(secs)}
</main>
</div>
<script>{js}</script>
</body>
</html>
'''
    out = os.path.join(REPO, f'01_cours_{oid}.html')
    open(out, 'w', encoding='utf-8').write(page); print('ok', out, len(page))
if __name__ == '__main__':
    for oid in (sys.argv[1:] or list(OBJETS)):
        build(oid)
