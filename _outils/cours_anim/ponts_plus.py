#!/usr/bin/env python3
"""Enrichit le cours des ponts 5e : énigme, haubans, portées, simulateur de chantier, exercices vérifiés. Idempotent (marqueur PONTS-PLUS)."""
import os, re, sys, json
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(D,'..','..')); sys.path.insert(0,os.path.join(R,'_outils/cm'))
import build_cm as B
P=os.path.join(R,'01_cours_habitat_ouvrages.html'); s=open(P,encoding='utf-8').read()
if 'PONTS-PLUS' in s: sys.exit('déjà enrichi')
def R1(a,b,n=1):
    global s
    assert a in s, a[:80]; s=s.replace(a,b,n)
css=re.sub(r':root\{[^}]*\}\n','',B.EXTRA_CSS).replace('id="cm-css"','id="ponts-plus-css"').replace('</style>','.mats{grid-template-columns:repeat(5,minmax(0,1fr))!important}\n@media (max-width:1150px){.mats{grid-template-columns:repeat(auto-fit,minmax(170px,1fr))!important}}\nsection.slide,#sObj,#sTrace{scroll-margin-top:64px}\n.grp{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:center;width:100%}.grp span{min-width:74px;color:#5b6b80}\n</style>')
R1('</head>',css+'\n</head>')
cahier=B.CAHIER.replace('#b45309','#15803d')
enig=f'''<section class="slide" id="sEnigme">
 <h2>L’énigme</h2>
 <div class="enigme">Pose une feuille de papier entre deux livres : elle plie sous une gomme. Plie-la en accordéon : elle porte une trousse. Pourquoi ?<small>Même papier, même masse. On n’a changé que la forme.</small></div>
 <div class="cahier">{cahier}<span>Sur ton cahier : écris ton hypothèse. Puis fais l’essai avec une feuille.</span></div>
</section>

<section class="slide" id="s2">'''
R1('<section class="slide" id="s2">',enig)
def slide(i,t,body): return f'<section class="slide" id="{i}">\n <h2>{t}</h2>\n{body}\n</section>\n\n'
btn=lambda a,l:''.join(f'<button class="cbtn" data-{a}="{k}">{x}</button>' for k,x in enumerate(l))
sim='''<p class="sous" style="margin-bottom:16px">Choisis un chantier, puis un type de pont. Il doit tenir <b>et</b> coûter le moins possible.</p>
 <div class="simbox"><canvas id="cvSim" width="820" height="380"></canvas><div class="ctrl"><div class="grp"><span>Chantier</span>'''+btn('ch',['Rivière 120 m','Vallée 500 m','Fleuve 900 m','Détroit 1 800 m'])+'</div><div class="grp"><span>Pont</span>'+btn('ty',['Poutre','Arc','Haubans','Suspendu'])+'</div><button class="cbtn on" id="simGo">Faire passer le camion</button></div><div class="simmsg" id="simMsg"></div></div>'
R1('<section class="slide" id="s7">',slide('sPortees','Jusqu’où chaque pont peut-il aller ?',' '+B.anim_html('portees','portees'))+slide('sSim','À toi : choisis le bon pont',' '+sim)+'<section class="slide" id="s7">')
R1('<section class="slide" id="s10">',slide('sExos','Exercices',' <p class="sous" style="margin-bottom:14px">Réfléchis sur ton cahier, puis valide.</p>\n <div class="qz" id="qz"></div>')+'<section class="slide" id="s10">')
R1('<a href="#s2">','<a href="#sEnigme"><span class="dot"></span>L’énigme</a>\n <a href="#s2">')
R1('<a href="#s7">','<a href="#sPortees"><span class="dot"></span>Les portées (animation)</a>\n <a href="#sSim"><span class="dot"></span>Simulateur</a>\n <a href="#s7">')
R1('<a href="#s10">','<a href="#sExos"><span class="dot"></span>Exercices</a>\n <a href="#s10">')
R1('<h2>Trois familles de ponts, trois idées</h2>','<h2>Quatre familles de ponts</h2>')
R1('(<b>poutre, arc, suspendu</b>) dirige','(<b>poutre, arc, à haubans, suspendu</b>) dirige')
R1('poutre, arc, puis haubans.','poutre, arc, haubans, puis pont suspendu.')
# phase haubans + bilan à quatre familles
i=s.index(" { dur:3800, caption:'Poutre : flexion. Arc : compression. Suspendu : traction.'"); j=s.index("\n]);",i)
s=s[:i]+''' { dur:5200, caption:'Pont à haubans — Des câbles droits relient le tablier aux pylônes. Le viaduc de Millau est de ce type.',
  draw(c,p,W,H,t){ const cx=90+(W-180)*lisse(p); const s=dessinPontHaubans(c,W,H,t,cx);
   s.m.forEach(px=>G.fleche(c,px,s.yR+24,px,s.yR+88,'#dc2626',6)); G.pastille(c,'haubans : traction',W/2,90,'#7c3aed',14); G.pastille(c,'pylônes : compression',W/2,s.yR+58,'#dc2626',14); G.titre(c,'PONT À HAUBANS',W/2,34,'#1e3a8a',20); } },
 { dur:4200, caption:'Poutre : flexion. Arc : compression. Haubans et suspendu : traction des câbles.',
  draw(c,p,W,H,t){ G.ciel(c,W,H,'#eef6fd','#f8fbff'); FAM.forEach((f,k)=>{ const a=lisse(sous(p,k*.18,k*.18+.4)); if(a<=0) return; c.globalAlpha=a; const w=186,x=16+k*201,y=70+(1-a)*20;
    X.carte(c,x,y,w,230,f[2],false,18); c.globalAlpha=1; if(a>.9) vignette(c,k,x+9,y+9,w-18,118,t); G.titre(c,f[0],x+w/2,y+162,'#1b2f4b',15.5); G.pastille(c,f[1],x+w/2,y+196,f[2],13); }); } },'''+s[j:]
# trace écrite : quatre familles
R1("'LES TROIS FAMILLES DE PONTS'","'LES QUATRE FAMILLES DE PONTS'")
i=s.index("(function(){ const xg=50,xd=260,y=254;"); j=s.index("})();\n };\n dessin()",i)+5
blocs=s[i:j].split("\n  (function(){"); assert len(blocs)==3
blocs=[blocs[0]]+["(function(){"+b for b in blocs[1:]]
hb='''(function(){ const xg=610,xd=830,y=262,ph=200,m=[668,772]; sol(xg-10,xd+10); c.strokeStyle='#7c3aed'; c.lineWidth=1.8; m.forEach(px=>{ for(let k=1;k<=3;k++) [-1,1].forEach(d=>{ c.beginPath(); c.moveTo(px,ph+4+(3-k)*8); c.lineTo(px+d*k*16,y-4); c.stroke(); }); });
   c.fillStyle='#475569'; c.fillRect(xg,y-4,xd-xg,8); c.fillStyle='#64748b'; m.forEach(px=>c.fillRect(px-4,ph,8,solY-ph)); T('traction',720,283,12,'#7c3aed'); T('PONT À HAUBANS',720,318,13,'#15803d'); })();'''
cx=[(155,128),(430,336),(720,744)]
mk=lambda b,old,new:f"c.save(); c.translate({new},300); c.scale(.8,.8); c.translate({-old},-306); {b} c.restore();"
new=[mk(blocs[0],155,118),mk(blocs[1],430,322),mk(hb,720,528),mk(blocs[2],720,736)]
s=s[:i]+'\n  '.join(new)+s[j:]
Q=[dict(q='Le tablier d’un <b>pont poutre</b> plie sous un camion. Quel effort subit-il ?',opts=['Compression seule','Flexion','Traction seule'],a=1,ex='Haut comprimé, bas étiré : c’est la flexion.'),
 dict(q='Les <b>câbles</b> d’un pont suspendu travaillent en :',opts=['traction','compression','flexion'],a=0,ex='Un câble ne peut que tirer.'),
 dict(q='Un cadre <b>carré</b> se déforme. Combien de barres en diagonale faut-il ajouter, au minimum ?',a=1,u='barre',ex='Une diagonale crée deux triangles.'),
 dict(q='Il faut franchir <b>900 m</b> d’un seul coup. Quel est le type le moins cher qui convient ?',opts=['Pont poutre','Pont en arc','Pont à haubans','Pont suspendu'],a=2,ex='Haubans : jusqu’à 1 200 m environ.'),
 dict(q='Un pont poutre de <b>240 m</b> repose sur ses deux rives et sur <b>3 piles</b> régulières. Quelle est la portée entre deux appuis ?',a=60,u='m',ex='3 piles créent 4 travées : 240 ÷ 4 = 60 m.',aide='Compte les travées : une de plus que le nombre de piles.'),
 dict(q='Dans une poutre en <b>béton armé</b>, où place-t-on surtout les barres d’acier ?',opts=['En haut','En bas, là où la poutre s’étire','Au hasard'],a=1,ex='Le bas est en traction : l’acier y résiste.')]
plus=open(os.path.join(D,'ponts_plus.js'),encoding='utf-8').read()
x4=open(os.path.join(D,'anim_c4.js'),encoding='utf-8').read()
i=s.index("creerAnim('ponts'"); s=s[:i]+x4+'\n'+plus.split("creerAnim('portees'")[0]+s[i:]
i=s.index('/* ============ SCHÉMA DE LA TRACE'); s=s[:i]+"creerAnim('portees'"+plus.split("creerAnim('portees'")[1]+'\nwindow.CM_QZ='+json.dumps(Q,ensure_ascii=False)+';\n'+B.QZ_JS+s[i:]
s=s.replace('G.collines(c,W,268); G.sol(c,0,W,300,H)','G.collines(c,W,300); G.sol(c,0,W,300,H)')
open(P,'w',encoding='utf-8').write(s); print('ok',len(s))
