#!/usr/bin/env python3
"""TP 1 de mécanique SI (02_tp_meca_*.html) : thème moderne, boutons de tri réparés, vocabulaire adapté aux élèves,
statique sans trigonométrie ni projections. Idempotent."""
import os, re, subprocess, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(os.path.join(D,'..','..'))
IMG={'axe':'sujets-type-si-dimensionner-un-axe-si','cinematique':'cinematique-si','cotation':'cotation-fonctionnelle-si','dynamique':'dynamique-si','energetique':'energetique-si','frottement':'frottement-et-adherence-si','gps':'specification-geometrique-et-conception-si','hydraulique':'hydraulique-et-pneumatique-si','liaisons':'liaisons-et-hyperstatisme-si','materiaux':'materiaux-et-procedes-si','rdm':'resistance-des-materiaux-si','roulements':'guidage-par-roulements-si','statique':'statique-si','trains':'trains-dengrenages-si'}
CSS='''<style id="tp-si">
.tri .item,[id^=tri] .item{display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:12px 16px;margin:9px 0;border:2px solid #e2e8f0;border-radius:16px;background:#fff;transition:.2s}
[id^=tri] .item.bon{border-color:#16a34a;background:#f0fdf4}[id^=tri] .item.faux{border-color:#dc2626;background:#fef2f2}
[id^=tri] .enonce{flex:1;min-width:240px;font-weight:800;font-size:15.5px}
[id^=tri] .choix{display:flex;gap:8px;flex-wrap:wrap}
[id^=tri] .choix button{border:2px solid #cbd5e1;background:#fff;border-radius:999px;padding:8px 16px;font:800 14px Nunito,sans-serif;cursor:pointer;color:#334155}
[id^=tri] .choix button:hover{border-color:var(--c);color:var(--cf)}[id^=tri] .choix button.faux{border-color:#dc2626;background:#fee2e2}
[id^=tri] .item.bon .choix button:disabled{opacity:.5;cursor:default}
.cahiernote{border-radius:14px!important;font-weight:700}
.chp input{border-radius:12px!important;font-weight:800!important}
</style>'''
MOTS=[('Conséquence d’épreuve : ','Conséquence : '),('en épreuve','en évaluation'),('deux constructions graphiques classiques des sujets d’examen','deux constructions graphiques'),('SUR TA COPIE','SUR TON CAHIER'),
 ('dessine chaque liaison et écris son torseur d’actions transmissibles','dessine chaque liaison et note les mouvements qu’elle bloque'),('sans écrire le torseur','sans vérifier avec 6 − mobilités'),
 ('Sciences de l’ingénieur · ESTIC</span>','Sciences de l’ingénieur · ESTIC</span>'),('<span>Technologie · ESTIC</span>','<span>Sciences de l’ingénieur · ESTIC</span>')]
def statique(s):
    if 'SANS-TRIGO' in s: return s
    def r(a,b,n=1):
        nonlocal s
        assert a in s, 'statique : '+a[:80]
        s=s.replace(a,b,n)
    r('Tirant attaché à <b>0,75 m</b> du mur, incliné à <b>40°</b>. Isole le bras.','Mesurée à l’équerre sur un dessin à l’échelle, la distance de A au tirant vaut <b>0,48 m</b>. Isole le bras.<!-- SANS-TRIGO -->')
    r('écris les moments en A : deux inconnues y passent, elles s’annulent.','écris les moments en A : l’action du mur y passe, son moment est nul.')
    i=s.index("const S1=["); j=s.index("];",i)+2
    s=s[:i]+"""const S1=[{id:'s11',lbl:'a) Moment de la charge en A, en newtons-mètres',rep:2500,tol:10,u:'N·m'},
          {id:'s12',lbl:'b) Tension du tirant, en newtons (arrondie à la dizaine)',rep:5210,tol:40,u:'N'},
          {id:'s13',lbl:'c) Combien de fois la charge ? (arrondi au dixième)',rep:2.1,tol:0.06,u:'fois'}];"""+s[j:]
    r("'Moments en A : T·sin40°·0,75 = 2500 × 1,00, d’où T ≈ 5186 N. Projections : Ax = T·cos40° ≈ 3973 N ; Ay = F − T·sin40° ≈ −833 N. Le signe négatif signifie que le mur TIRE le bras vers le bas.'","'Moments en A : T × 0,48 = 2500 × 1,00, d’où T ≈ 5210 N, soit 2,1 fois la charge. Le tirant force plus que la charge parce que son bras de levier est deux fois plus court.'")
    r("ΣM<sub>/A</sub> = 0 → T × sin 40° × 0,75 = F × 1,00 ; puis ΣF = 0","moment de la charge = moment du tirant : F × 1,00 = T × 0,48")
    r("T = 2 500 / (0,643 × 0,75) = 5 186 N. A<sub>x</sub> = T cos 40° = 3 973 N. A<sub>y</sub> = 2 500 − T sin 40° = 2 500 − 3 333.","2 500 × 1,00 = 2 500 N·m. T = 2 500 ÷ 0,48 = 5 208 N. 5 208 ÷ 2 500 = 2,1.")
    r("<b>T = 5 186 N</b>, <b>A<sub>x</sub> = 3 973 N</b>, <b>A<sub>y</sub> = −833 N</b>.","<b>2 500 N·m</b>, <b>T ≈ 5 210 N</b>, soit <b>2,1 fois</b> la charge.")
    r("son bras de levier est court et son angle faible. Et A<sub>y</sub> est NÉGATIF — le mur retient le bras vers le bas.","son bras de levier est court. Plus le tirant est couché, plus il force.")
    r("SC.T(c,'40°',xD-60,y-12,13,'#ea580c');","")
    r("c.strokeStyle='#ea580c'; c.lineWidth=2; c.beginPath(); c.arc(xD,y,46,Math.PI,Math.PI+a); c.stroke(); ","{ var hx=xm+(xD-xm)*Math.sin(a)*Math.sin(a), hy=y-(xD-xm)*Math.sin(a)*Math.cos(a); SC.SEG(c,xm,y,hx,hy,'#ea580c',3); SC.PT(c,hx,hy,4,'#ea580c'); SC.T(c,'0,48 m',(xm+hx)/2+12,(y+hy)/2+16,13,'#ea580c','left'); } ")
    r("SC.T(c,'action en A = ?',600,114,13,'#dc2626');","SC.T(c,'trait orange : bras de levier du tirant',600,114,12,'#ea580c');")
    i=s.index("   '<b>Choisir le point de moment A</b>"); j=s.index("  anim:{h:330",i)
    s=s[:i]+"""   '<b>Choisir le point A</b> : l’action du mur y passe, son moment est nul.',
   '<b>Moment de la charge.</b> 2 500 N × 1,00 m = 2 500 N·m.',
   '<b>Moment du tirant.</b> T × 0,48 : le bras de levier est la distance la plus courte de A au tirant.',
   '<b>Équilibre.</b> Les deux moments sont égaux : T = 2 500 ÷ 0,48 = 5 208 N.',
   '<b>Comparer.</b> 5 208 ÷ 2 500 = 2,1 : le tirant porte plus du double de la charge.'],
"""+s[j:]
    r("[['ΣM/A = 0',3.6,'#155e75',15],['T sin 40° × 0,75 = 2 500 × 1,00',4.1],['T = 5 186 N',4.7,'#7c3aed',15],","[['moments en A',3.6,'#155e75',15],['T × 0,48 = 2 500 × 1,00',4.1],['T = 5 208 N',4.7,'#7c3aed',15],")
    s=re.sub(r"\n\s*\['A_x = T cos 40° = 3 973 N',5\.3,'#0e7490'\],\['A_y = 2 500 − 3 333 = −833 N',5\.9,'#0e7490'\]\]","\n             ['2,1 fois la charge',5.3,'#0e7490']]",s)
    r("0.75,40,'F = 2 500 N','T','A_x','A_y')","0.75,40,'F = 2 500 N','T',null,null)")
    r("verif:'résolution graphique : le bras est soumis à trois forces, leurs supports concourent. Le point de concours fixe la direction de A et confirme A<sub>y</sub> < 0.'","verif:'5 208 × 0,48 = 2 500 N·m : les deux moments sont bien égaux.'")
    r("le bras de levier de T vaut 0,75 × sin 40°, pas 0,75.","0,75 m est la distance A–D, pas la distance de A au tirant.")
    # poulie : la diagonale du carré
    for a,b in [("R = 2 T cos(θ / 2) = 2 × 1 800 × cos 45° = 2 546 N.","la diagonale vaut 1,414 fois le côté : 1 800 × 1,414 = 2 546 N."),("R = 2 T cos(θ / 2), θ étant l’angle entre les deux brins","diagonale d’un carré = côté × 1,414 (théorème de Pythagore)"),("Renvoi à 90° : les brins sont perpendiculaires. R = 2 × 1 800 × cos 45° = 3 600 × 0,707.","Renvoi à 90° : les deux forces forment un carré. R = 1 800 × 1,414."),("R = 2 × 1 800 × cos 45°","R = 1 800 × 1,414"),
      ("<b>Angle entre les brins</b> : θ = 0°, ils tirent dans le même sens.","<b>Sens</b> : les deux brins tirent dans le même sens."),("<b>Appliquer</b> R = 2 T cos(θ / 2) = 2 × 1 000 × cos 0°.","<b>Additionner</b> : R = 1 000 + 1 000."),("['R = 2 T cos(θ/2)',2.5,'#155e75'],['θ = 0°  →  R = 2 T',3.0,'#334155']","['même sens : on additionne',2.5,'#155e75'],['R = 1 000 + 1 000',3.0,'#334155']"),("R = 2 T cos(θ / 2), avec θ = 0°","deux forces de même sens s’ajoutent"),("R = 2 × 1 000 × cos 0°.","R = 1 000 + 1 000."),
      ("Le tirant est attaché à 1,50 m du mur et incliné à 30°. Calculer la tension du tirant.","Le bras de levier du tirant par rapport à l’articulation, mesuré à l’équerre, vaut 0,75 m. Calculer la tension du tirant."),("ΣM<sub>/A</sub> = 0 → T × sin 30° × 1,50 = 1 500 × 2,00","moments en A : T × 0,75 = 1 500 × 2,00"),("T = 3 000 / (0,5 × 1,50).","T = 3 000 ÷ 0,75."),("à 30°, le tirant porte plus de deux fois et demie la charge. Plus l’angle est faible, plus la tension explose.","le tirant porte plus de deux fois et demie la charge. Plus il est couché, plus son bras de levier est court, plus il force."),
      ("charge 1 500 N à 2,00 m, tension T à 1,50 m, action du mur en A.","charge 1 500 N à 2,00 m, tirant avec un bras de levier de 0,75 m, action du mur en A."),("<b>ΣM<sub>/A</sub> = 0.</b> T × sin 30° × 1,50 = 1 500 × 2,00.","<b>Moments en A.</b> T × 0,75 = 1 500 × 2,00."),("T = 3 000 / (0,5 × 1,50) = 3 000 / 0,75 = 4 000 N.","T = 3 000 ÷ 0,75 = 4 000 N."),("<b>Expliquer</b> : sin 30° = 0,5 réduit de moitié le bras de levier utile du tirant.","<b>Expliquer</b> : le bras de levier du tirant est bien plus court que celui de la charge."),("T × sin 30° × 1,50 = 1 500 × 2,00","T × 0,75 = 1 500 × 2,00"),("moments : 4 000 × 0,5 × 1,5 = 3 000 N·m = 1 500 × 2.","moments : 4 000 × 0,75 = 3 000 N·m = 1 500 × 2."),("utiliser cos 30° : c’est la composante PERPENDICULAIRE au bras qui crée le moment.","prendre 1,50 m comme bras de levier : c’est la distance A–D, pas la distance au tirant."),("Tirant à 30° : le bras de levier s’effondre","Tirant couché : le bras de levier s’effondre")]:
        r(a,b,9)
    return s
for k,img in IMG.items():
    f=os.path.join(R,f'02_tp_meca_{k}.html')
    s=open(f,encoding='utf-8').read()
    if k=='statique': s=statique(s)
    for a,b in MOTS: s=s.replace(a,b)
    nb=len(re.findall(r'class="acti"',s))-1; NB={5:'Cinq',6:'Six',7:'Sept',8:'Huit',9:'Neuf',10:'Dix'}
    s=re.sub(r'(<header class="tp">.*?<p>)Six ',lambda m:m.group(1)+NB[nb]+' ',s,count=1,flags=re.S)
    s=re.sub(r'<style id="tp-si">.*?</style>\n?','',s,flags=re.S)
    open(f,'w',encoding='utf-8').write(s)
    subprocess.run([sys.executable,os.path.join(R,'_outils/cours_anim/theme_tp.py'),f,'#1e40af','#1e3a8a',img],check=True,stdout=subprocess.DEVNULL)
    s=open(f,encoding='utf-8').read(); s=s.replace('</head>',CSS+'\n</head>',1); open(f,'w',encoding='utf-8').write(s); print('ok',k)
