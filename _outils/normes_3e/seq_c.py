# Partie 3 — Désignation normalisée des matériaux
from gen import note, fbloc, etapes, prof, corrige
import json

B, O, V, R, P, G = '#2563eb', '#ea580c', '#16a34a', '#dc2626', '#7c3aed', '#0e7490'

def dec(phases, extra=''):
    """phases : (texte, désignation, segments, n). segments : [(debut, fin, 'ligne1\\nligne2', couleur)]"""
    ph = ','.join('{t:%s,d:%s}' % (json.dumps(t), 6 if n else 4.5) for t, _, _, n in phases)
    data = json.dumps([[d, s, n] for _, d, s, n in phases], ensure_ascii=False)
    return r'''{W:960,H:540,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const P=%s[ph];
  N.decode(c,P[0],P[1],P[2],K.ease(Math.min(1,p*2.2)),{y:180,s:P[0].length>12?60:78,ly:360,lh:96}); %s }}''' % (ph, data, extra)

C_POURQUOI = r'''{W:960,H:540,phases:[
 {t:"Ces quatre barres se ressemblent. Pourtant ce sont quatre matériaux très différents.",d:5},
 {t:"Sur un dessin, on ne peut pas écrire « métal gris » : chaque matériau a un nom normalisé.",d:6},
 {t:"La désignation dit la famille, la composition ou la résistance du matériau.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const M=[['acier','S235','#94a3b8','7,85 kg/dm³'],['aluminium','EN AW-2017','#cbd5e1','2,7 kg/dm³'],['laiton','CuZn39Pb3','#d4a017','8,5 kg/dm³'],['plastique','PA6','#e2e8f0','1,1 kg/dm³']];
  M.forEach(([n,d,col,rho],i)=>{ const y=80+i*104; N.arbre(c,120,y+30,380,26,ph===0?'#a3aab5':col); if(ph>=1){ N.t(c,n,600,y+18,{s:18,w:900,a:'left'}); N.t(c,rho,600,y+44,{s:13,c:'#64748b',a:'left'}); } if(ph>=2){ D.carte(c,760,y+4,170,52,'#0f172a',{f:'#fff'}); N.t(c,d,845,y+30,{s:18,serif:true,w:900}); } }); }}'''

C_S = dec([
 ('Aciers d’usage général : la lettre S signifie acier de construction (charpente, bâtis).', 'S235', [(0, 1, 'S\nacier de construction', B), (1, 4, '235\nRe mini = 235 MPa', O)], 0),
 ('S : acier de construction métallique.', 'S235', [(0, 1, 'S\nacier de construction', B), (1, 4, '235\nRe mini = 235 MPa', O)], 1),
 ('235 : sa limite d’élasticité Re vaut au moins 235 MPa. Plus le nombre est grand, plus il est résistant.', 'S235', [(0, 1, 'S\nacier de construction', B), (1, 4, '235\nRe mini = 235 MPa', O)], 2),
 ('E : acier de construction mécanique (axes, pièces usinées). E295 : Re mini = 295 MPa.', 'E295', [(0, 1, 'E\nconstruction mécanique', B), (1, 4, '295\nRe mini = 295 MPa', O)], 2)])

C_C = dec([
 ('Aciers non alliés pour traitement thermique : la lettre C, puis la teneur en carbone.', 'C45', [(0, 1, 'C\nacier non allié', B), (1, 3, '45\n0,45 % de carbone', O)], 0),
 ('C : acier non allié (presque que du fer et du carbone).', 'C45', [(0, 1, 'C\nacier non allié', B), (1, 3, '45\n0,45 % de carbone', O)], 1),
 ('45 : on divise par 100. C45 contient 0,45 % de carbone. Il peut être trempé.', 'C45', [(0, 1, 'C\nacier non allié', B), (1, 3, '45\n0,45 % de carbone', O)], 2),
 ('C35 : 0,35 % de carbone. C60 : 0,60 %. Plus de carbone = plus dur, moins souple.', 'C60', [(0, 1, 'C\nacier non allié', B), (1, 3, '60\n0,60 % de carbone', O)], 2)])

C_ALLIE = dec([
 ('Aciers faiblement alliés : le carbone, puis les éléments d’alliage.', '42CrMo4', [(0, 2, '42\n0,42 % de carbone', O), (2, 6, 'CrMo\nchrome, molybdène', V), (6, 7, '4\nteneur codée du Cr', P)], 0),
 ('42 : 0,42 % de carbone (divisé par 100). Pas de lettre devant.', '42CrMo4', [(0, 2, '42\n0,42 % de carbone', O), (2, 6, 'CrMo\nchrome, molybdène', V), (6, 7, '4\nteneur codée du Cr', P)], 1),
 ('CrMo : symboles chimiques des éléments ajoutés, ici chrome et molybdène.', '42CrMo4', [(0, 2, '42\n0,42 % de carbone', O), (2, 6, 'CrMo\nchrome, molybdène', V), (6, 7, '4\nteneur codée du Cr', P)], 2),
 ('4 : la teneur en chrome, codée (ici 1 %). Acier pour axes et engrenages très sollicités.', '42CrMo4', [(0, 2, '42\n0,42 % de carbone', O), (2, 6, 'CrMo\nchrome, molybdène', V), (6, 7, '4\nteneur codée du Cr', P)], 3)])

C_X = dec([
 ('Aciers fortement alliés : la lettre X. Ce sont souvent les aciers inoxydables.', 'X5CrNi18-10', [(0, 1, 'X\nfortement allié', B), (1, 2, '5\n0,05 % de carbone', O), (2, 6, 'CrNi\nchrome, nickel', V), (6, 11, '18-10\n18 % Cr, 10 % Ni', P)], 0),
 ('X : acier fortement allié (au moins un élément à plus de 5 %).', 'X5CrNi18-10', [(0, 1, 'X\nfortement allié', B), (1, 2, '5\n0,05 % de carbone', O), (2, 6, 'CrNi\nchrome, nickel', V), (6, 11, '18-10\n18 % Cr, 10 % Ni', P)], 1),
 ('5 : 0,05 % de carbone.', 'X5CrNi18-10', [(0, 1, 'X\nfortement allié', B), (1, 2, '5\n0,05 % de carbone', O), (2, 6, 'CrNi\nchrome, nickel', V), (6, 11, '18-10\n18 % Cr, 10 % Ni', P)], 2),
 ('CrNi puis 18-10 : 18 % de chrome et 10 % de nickel, en pourcentages réels. C’est l’inox des éviers.', 'X5CrNi18-10', [(0, 1, 'X\nfortement allié', B), (1, 2, '5\n0,05 % de carbone', O), (2, 6, 'CrNi\nchrome, nickel', V), (6, 11, '18-10\n18 % Cr, 10 % Ni', P)], 4)])

C_FONTE = dec([
 ('Les fontes : du fer avec beaucoup de carbone (plus de 2 %). On les coule dans des moules.', 'EN-GJL-250', [(0, 2, 'EN\nnorme européenne', G), (3, 5, 'GJ\nfonte', B), (5, 6, 'L\ngraphite lamellaire', V), (7, 10, '250\nRm mini = 250 MPa', O)], 0),
 ('EN : norme européenne. GJ : fonte.', 'EN-GJL-250', [(0, 2, 'EN\nnorme européenne', G), (3, 5, 'GJ\nfonte', B), (5, 6, 'L\ngraphite lamellaire', V), (7, 10, '250\nRm mini = 250 MPa', O)], 2),
 ('L : graphite en lamelles. Fonte grise, cassante, idéale pour les bâtis de machines.', 'EN-GJL-250', [(0, 2, 'EN\nnorme européenne', G), (3, 5, 'GJ\nfonte', B), (5, 6, 'L\ngraphite lamellaire', V), (7, 10, '250\nRm mini = 250 MPa', O)], 3),
 ('250 : résistance à la rupture Rm d’au moins 250 MPa.', 'EN-GJL-250', [(0, 2, 'EN\nnorme européenne', G), (3, 5, 'GJ\nfonte', B), (5, 6, 'L\ngraphite lamellaire', V), (7, 10, '250\nRm mini = 250 MPa', O)], 4),
 ('S : graphite en sphères. Fonte ductile : 400 MPa et 15 % d’allongement avant rupture.', 'EN-GJS-400-15', [(0, 2, 'EN\nnorme européenne', G), (3, 5, 'GJ\nfonte', B), (5, 6, 'S\ngraphite sphéroïdal', V), (7, 10, '400\nRm mini 400 MPa', O), (11, 13, '15\nallongement 15 %', P)], 5)])

C_ALU = dec([
 ('Les alliages d’aluminium : légers (2,7 kg/dm³) et faciles à usiner.', 'EN AW-2017', [(0, 2, 'EN\nnorme européenne', G), (3, 4, 'A\naluminium', B), (4, 5, 'W\nproduit corroyé', V), (6, 10, '2017\nsérie 2000 : cuivre', O)], 0),
 ('A : aluminium. W : produit corroyé (barre, tôle, profilé).', 'EN AW-2017', [(0, 2, 'EN\nnorme européenne', G), (3, 4, 'A\naluminium', B), (4, 5, 'W\nproduit corroyé', V), (6, 10, '2017\nsérie 2000 : cuivre', O)], 3),
 ('Le premier chiffre donne l’élément principal. 2 : cuivre. Le 2017 est le « duralumin ».', 'EN AW-2017', [(0, 2, 'EN\nnorme européenne', G), (3, 4, 'A\naluminium', B), (4, 5, 'W\nproduit corroyé', V), (6, 10, '2017\nsérie 2000 : cuivre', O)], 4),
 ('6 : magnésium et silicium (profilés de fenêtres). 7 : zinc (très résistant, aviation).', 'EN AW-7075', [(0, 2, 'EN\nnorme européenne', G), (3, 4, 'A\naluminium', B), (4, 5, 'W\nproduit corroyé', V), (6, 10, '7075\nsérie 7000 : zinc', O)], 4)])

C_CU = dec([
 ('Les alliages de cuivre : on écrit Cu, puis chaque élément avec son pourcentage réel.', 'CuZn39Pb3', [(0, 2, 'Cu\nbase cuivre', O), (2, 6, 'Zn39\n39 % de zinc', B), (6, 9, 'Pb3\n3 % de plomb', P)], 0),
 ('CuZn : cuivre + zinc = LAITON. Ici 39 % de zinc et 3 % de plomb (facile à usiner).', 'CuZn39Pb3', [(0, 2, 'Cu\nbase cuivre', O), (2, 6, 'Zn39\n39 % de zinc', B), (6, 9, 'Pb3\n3 % de plomb', P)], 3),
 ('CuSn : cuivre + étain = BRONZE. Utilisé pour les coussinets qui frottent.', 'CuSn8', [(0, 2, 'Cu\nbase cuivre', O), (2, 5, 'Sn8\n8 % d’étain', V)], 2)])

C_PLAST = r'''{W:960,H:540,phases:[
 {t:"Les plastiques ont des sigles : PE, PP, PVC, PA, POM, ABS, PC, PMMA…",d:5.5},
 {t:"Thermoplastiques : ils ramollissent à la chaleur. On peut les remouler et les recycler.",d:6},
 {t:"Thermodurcissables : une fois durcis, ils ne fondent plus. Ils brûlent.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  const TP=[['PE','polyéthylène','sacs, bouteilles'],['PP','polypropylène','boîtes, pare-chocs'],['PVC','polychlorure de vinyle','tuyaux'],['PA','polyamide (nylon)','engrenages'],['POM','polyoxyméthylène','pièces de frottement'],['ABS','acrylonitrile butadiène styrène','coques, jouets'],['PC','polycarbonate','vitres solides'],['PMMA','plexiglas','vitrines']];
  const TD=[['EP','époxyde','colles, composites'],['PF','phénolique','manches, prises'],['UP','polyester insaturé','coques de bateau']];
  const showTP=ph!==2, showTD=ph===2;
  if(showTP) TP.forEach(([s,n,u],i)=>{ const x=40+(i%4)*228, y=70+Math.floor(i/4)*170; D.carte(c,x,y,212,150,ph===1?'#16a34a':'#0f172a',{f:'#fff'}); N.t(c,s,x+106,y+46,{s:32,w:900,serif:true}); N.t(c,n,x+106,y+92,{s:12,c:'#334155',w:800}); N.t(c,u,x+106,y+118,{s:12,c:'#64748b'}); });
  if(ph===1){ D.carte(c,290,420,380,70,'#16a34a',{f:'#f0fdf4',actif:true}); N.t(c,'THERMOPLASTIQUES',480,445,{s:18,c:'#166534',w:900}); N.t(c,'chaleur : ils ramollissent',480,470,{s:14,c:'#166534'}); const f=(T*2)%3; }
  if(showTD){ TD.forEach(([s,n,u],i)=>{ const x=100+i*270, y=130; D.carte(c,x,y,240,170,'#dc2626',{f:'#fff'}); N.t(c,s,x+120,y+54,{s:36,w:900,serif:true}); N.t(c,n,x+120,y+104,{s:13,c:'#334155',w:800}); N.t(c,u,x+120,y+132,{s:12,c:'#64748b'}); }); D.carte(c,290,380,380,70,'#dc2626',{f:'#fef2f2',actif:true}); N.t(c,'THERMODURCISSABLES',480,405,{s:18,c:'#991b1b',w:900}); N.t(c,'chaleur : ils ne ramollissent pas',480,430,{s:14,c:'#991b1b'}); }
 }}'''

TAB = '''<table class="t"><tr><th>Famille</th><th>Exemple</th><th>Comment lire</th></tr>
<tr><td><b>Acier de construction</b></td><td>S235, E295</td><td>S ou E + Re mini en MPa</td></tr>
<tr><td><b>Acier non allié</b></td><td>C45</td><td>C + carbone × 100</td></tr>
<tr><td><b>Acier faiblement allié</b></td><td>42CrMo4</td><td>carbone × 100 + éléments + teneurs codées</td></tr>
<tr><td><b>Acier fortement allié</b></td><td>X5CrNi18-10</td><td>X + carbone × 100 + éléments + % réels</td></tr>
<tr><td><b>Fonte</b></td><td>EN-GJL-250, EN-GJS-400-15</td><td>GJ + forme du graphite + Rm (+ allongement)</td></tr>
<tr><td><b>Aluminium</b></td><td>EN AW-2017</td><td>4 chiffres, le premier = élément principal</td></tr>
<tr><td><b>Cuivreux</b></td><td>CuZn39Pb3, CuSn8</td><td>Cu + éléments avec % réels</td></tr>
<tr><td><b>Plastiques</b></td><td>PA, POM, ABS, PE</td><td>sigle chimique</td></tr></table>'''

SERIES = '<table class="t"><tr><th>Série</th><th>1000</th><th>2000</th><th>3000</th><th>4000</th><th>5000</th><th>6000</th><th>7000</th></tr><tr><td>élément principal</td><td>aluminium pur</td><td>cuivre</td><td>manganèse</td><td>silicium</td><td>magnésium</td><td>magnésium + silicium</td><td>zinc</td></tr></table>'

P_COEF = prof('''<p>Dans un acier faiblement allié, les teneurs qui suivent les symboles sont <b>multipliées par un coefficient</b> :</p>
<table class="t"><tr><th>Coefficient</th><th>Éléments</th></tr><tr><td>4</td><td>Cr, Co, Mn, Ni, Si, W</td></tr><tr><td>10</td><td>Al, Be, Cu, Mo, Nb, Pb, Ta, Ti, V, Zr</td></tr><tr><td>100</td><td>Ce, N, P, S</td></tr><tr><td>1000</td><td>B</td></tr></table>
<p>42CrMo4 : C = 0,42 %, Cr = 4 / 4 = <b>1 %</b>, Mo présent sans teneur indiquée (faible). 35NiCrMo16 : Ni = 16 / 4 = <b>4 %</b>. Les éléments sont rangés par teneur décroissante.</p>
<p>Aciers à outils et rapides : HS6-5-2-5 = 6 % W, 5 % Mo, 2 % V, 5 % Co (ordre W-Mo-V-Co).</p>''', 'Coefficients des éléments d’alliage')

P_PROP = prof('''<table class="t"><tr><th>Matériau</th><th>ρ (kg/dm³)</th><th>E (GPa)</th><th>Re ou Rp0,2 typique (MPa)</th></tr>
<tr><td>acier S235</td><td>7,85</td><td>210</td><td>235</td></tr><tr><td>acier C45 trempé revenu</td><td>7,85</td><td>210</td><td>≈ 500</td></tr><tr><td>42CrMo4 trempé revenu</td><td>7,85</td><td>210</td><td>≈ 750 à 900</td></tr>
<tr><td>fonte EN-GJL-250</td><td>7,2</td><td>≈ 110</td><td>— (Rm 250, fragile)</td></tr><tr><td>EN AW-2017 T4</td><td>2,8</td><td>72</td><td>≈ 250</td></tr><tr><td>EN AW-7075 T6</td><td>2,8</td><td>72</td><td>≈ 450</td></tr>
<tr><td>CuZn39Pb3</td><td>8,5</td><td>≈ 100</td><td>≈ 250</td></tr><tr><td>PA6</td><td>1,13</td><td>≈ 2,5</td><td>≈ 60</td></tr></table>
<p><b>Traitements thermiques</b> : trempe (chauffage puis refroidissement rapide : dureté, fragilité), revenu (après trempe : ténacité), recuit (adoucissement), cémentation (enrichissement en carbone de la surface d’un acier bas carbone, puis trempe : surface dure, cœur tenace), nitruration. Un acier n’est trempable de façon utile qu’à partir d’environ 0,3 % de carbone.</p>
<p><b>États de l’aluminium</b> : O recuit, H écroui, T4 trempé et mûri, T6 trempé et revenu.</p>''', 'Propriétés et traitements à connaître')

FINAL = prof(
 corrige('Décoder 35NiCrMo16.', '<p>Acier faiblement allié (pas de lettre devant). C = 0,35 %. Éléments par teneur décroissante : Ni, Cr, Mo. Ni = 16 / 4 = <b>4 %</b> ; Cr et Mo présents en plus faible quantité. Acier de traitement thermique pour pièces très chargées.</p>', 'Exercice 1')
 + corrige('Choisir un matériau pour : (a) un bâti de machine-outil moulé, (b) un pignon très chargé, (c) une pièce d’avion usinée dans la masse, (d) un coussinet.',
  '<p>(a) <b>EN-GJL-250</b> : moulable, amortit les vibrations, bon marché. (b) <b>42CrMo4</b> trempé revenu, ou 16NiCr6 cémenté. (c) <b>EN AW-7075 T6</b> : rapport résistance / masse élevé. (d) <b>CuSn8</b> (bronze) ou PA / POM chargé : bon frottement contre l’acier.</p>', 'Exercice 2')
 + corrige('Pourquoi ne peut-on pas tremper efficacement un S235 ?', '<p>Sa teneur en carbone est faible (≈ 0,17 % au maximum) et non garantie : la martensite formée à la trempe serait peu dure. Pour une pièce dure en surface, on choisit un acier de cémentation (C10, 16NiCr6) ou un acier à plus de 0,3 % de carbone (C45, 42CrMo4).</p>', 'Exercice 3')
 + corrige('Une poutre en S235 et la même en EN AW-6060, même section, même charge. Comparer les flèches et les masses.',
  '<p>La flèche est inversement proportionnelle à E : f<sub>alu</sub> / f<sub>acier</sub> = 210 / 70 = <b>3</b>. La masse est proportionnelle à ρ : m<sub>alu</sub> / m<sub>acier</sub> = 2,7 / 7,85 ≈ <b>0,34</b>. L’alu est 3 fois plus léger mais 3 fois plus souple : à rigidité égale, il faut augmenter le moment quadratique de la section.</p>', 'Exercice 4'),
 'Entraînement type concours')

COURS = {
 'sections': [
  {'id': 'pourquoi', 'court': 'Pourquoi ?', 'titre': 'Pourquoi une désignation normalisée ?',
   'chapo': 'Sur un dessin, le matériau doit être écrit de façon précise et comprise partout.',
   'html': '<div id="anC1"></div>' + TAB},
  {'id': 'construction', 'court': 'S235, E295', 'titre': 'Les aciers de construction',
   'chapo': 'Une lettre et la limite d’élasticité en mégapascals.',
   'html': '<div id="anC2"></div>' + note('info', 'Re : contrainte au-delà de laquelle la pièce se déforme pour toujours. 1 MPa = 1 N/mm².')},
  {'id': 'carbone', 'court': 'C45', 'titre': 'Les aciers non alliés',
   'chapo': 'La lettre C et la teneur en carbone multipliée par 100.',
   'html': '<div id="anC3"></div>' + fbloc('C45 → 45 ÷ 100 = 0,45 % de carbone', 'À retenir')},
  {'id': 'allies', 'court': '42CrMo4', 'titre': 'Les aciers faiblement alliés',
   'chapo': 'Pas de lettre devant : on commence directement par le carbone.',
   'html': '<div id="anC4"></div>', 'prof': P_COEF},
  {'id': 'inox', 'court': 'X5CrNi18-10', 'titre': 'Les aciers fortement alliés',
   'chapo': 'La lettre X, le carbone, puis les éléments avec leur pourcentage réel.',
   'html': '<div id="anC5"></div>' + note('astuce', 'X + Cr + Ni : pense « inox ».')},
  {'id': 'fontes', 'court': 'Fontes', 'titre': 'Les fontes',
   'chapo': 'GJ pour fonte, puis la forme du graphite et la résistance.',
   'html': '<div id="anC6"></div>'},
  {'id': 'alu', 'court': 'Aluminium', 'titre': 'Les alliages d’aluminium',
   'chapo': 'Quatre chiffres : le premier indique l’élément principal.',
   'html': '<div id="anC7"></div>' + SERIES},
  {'id': 'cuivre', 'court': 'Cuivreux', 'titre': 'Laitons et bronzes',
   'chapo': 'Cu, puis chaque élément suivi de son pourcentage.',
   'html': '<div id="anC8"></div>' + note('astuce', 'laiton = cuivre + Zinc ; bronze = cuivre + étain (Sn).')},
  {'id': 'plastiques', 'court': 'Plastiques', 'titre': 'Les matières plastiques',
   'chapo': 'Des sigles, et deux grandes familles selon leur comportement à la chaleur.',
   'html': '<div id="anC9"></div>', 'prof': P_PROP},
 ],
 'objectifs': '<ul><li>Reconnaître la famille d’un matériau à partir de sa désignation.</li><li>Décoder les désignations des aciers, fontes, aluminiums et cuivreux.</li><li>Distinguer thermoplastiques et thermodurcissables.</li></ul>',
 'competences': '<ul><li>Lire un dessin technique et sa nomenclature.</li><li>Utiliser un vocabulaire normalisé.</li><li>Associer un matériau à un usage.</li></ul>',
 'questions': '<p>Partie 3 sur 4. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>S235, E295 : aciers de construction ; le nombre est la limite d’élasticité Re en MPa.</li>
<li>C45 : acier non allié à 0,45 % de carbone.</li>
<li>42CrMo4 : acier faiblement allié, 0,42 % de carbone, avec chrome et molybdène.</li>
<li>X5CrNi18-10 : acier fortement allié (inox), 0,05 % de carbone, 18 % de chrome, 10 % de nickel.</li>
<li>EN-GJL-250 : fonte à graphite lamellaire, Rm 250 MPa. EN-GJS-400-15 : fonte à graphite sphéroïdal.</li>
<li>EN AW-2017 : aluminium ; le premier chiffre donne l’élément principal (2 = cuivre).</li>
<li>CuZn = laiton, CuSn = bronze. Plastiques : thermoplastiques (PE, PP, PA…) et thermodurcissables (EP, PF, UP).</li></ul>''',
 'prof_final': FINAL,
 'anims': {'anC1': C_POURQUOI, 'anC2': C_S, 'anC3': C_C, 'anC4': C_ALLIE, 'anC5': C_X, 'anC6': C_FONTE, 'anC7': C_ALU, 'anC8': C_CU, 'anC9': C_PLAST},
}

DES = ['S235', 'C45', '42CrMo4', 'X5CrNi18-10', 'EN-GJS-400-15', 'EN AW-6060', 'CuZn39Pb3', 'E295', 'CuSn12', 'EN-GJL-200', 'PA6']
C_FIG = r'''{W:960,H:320,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f8fafc'); const d=%s[ph]; D.carte(c,140,60,680,200,'#0f172a',{f:'#fff'}); N.t(c,d,480,160,{s:d.length>11?64:84,serif:true,w:900}); N.t(c,'désignation lue dans la nomenclature',480,236,{s:13,c:'#64748b'}); }}''' % (','.join('{t:"%d"}' % i for i in range(len(DES))), json.dumps(DES, ensure_ascii=False))
def F(d, leg='Désignation'): return (C_FIG, DES.index(d), leg)
FAMS = ['acier de construction', 'acier non allié', 'acier faiblement allié', 'acier fortement allié', 'fonte', 'aluminium', 'cuivreux', 'plastique']
def famq(bon, autres):
    l = [bon] + autres
    return {'q': 'Famille :', 'cols': 2, 'c': [(x, x == bon) for x in l]}

MISSIONS = [
 {'id': 'C1', 'fig': F('S235'), 'q': 'Acier', 'titre': 'Un acier de charpente', 'enonce': 'Décode cette désignation.', 'champs': [('Re mini', 235, 'MPa', .01)], 'qcm': famq('acier de construction', ['acier non allié', 'fonte', 'aluminium']),
  'mini_titre': 'les aciers de construction', 'mini': '<div id="mC1"></div>', 'reso': etapes(['S : acier de construction.', '235 : Re mini = 235 MPa.'])},
 {'id': 'C2', 'fig': F('C45'), 'q': 'Acier', 'titre': 'Un acier au carbone', 'enonce': 'Quelle est sa teneur en carbone ?', 'champs': [('carbone', 0.45, '%', .001)], 'qcm': famq('acier non allié', ['acier fortement allié', 'acier de construction', 'cuivreux']),
  'reso': etapes(['C : acier non allié.', '45 ÷ 100 = 0,45 % de carbone.'])},
 {'id': 'C3', 'fig': F('42CrMo4'), 'q': 'Acier', 'titre': 'Un acier allié', 'enonce': 'Teneur en carbone et éléments d’alliage ?', 'champs': [('carbone', 0.42, '%', .001)],
  'qcm': {'q': 'Éléments d’alliage (plusieurs réponses) :', 'multi': True, 'cols': 4, 'c': [('chrome', True), ('molybdène', True), ('cuivre', False), ('nickel', False)]}, 'qcms': [famq('acier faiblement allié', ['acier fortement allié', 'acier non allié', 'fonte'])],
  'reso': etapes(['Pas de lettre devant : faiblement allié.', '42 ÷ 100 = 0,42 % C.', 'Cr : chrome, Mo : molybdène.'])},
 {'id': 'C4', 'fig': F('X5CrNi18-10'), 'q': 'Acier', 'titre': 'Un inox', 'enonce': 'Lis les pourcentages de chrome et de nickel.', 'champs': [('chrome', 18, '%', .01), ('nickel', 10, '%', .01), ('carbone', 0.05, '%', .001)],
  'qcm': famq('acier fortement allié', ['acier faiblement allié', 'acier non allié', 'cuivreux']),
  'reso': etapes(['X : fortement allié.', '5 → 0,05 % C.', '18-10 : 18 % Cr et 10 % Ni (valeurs réelles).'])},
 {'id': 'C5', 'fig': F('EN-GJS-400-15'), 'q': 'Fonte', 'titre': 'Une fonte ductile', 'enonce': 'Décode la résistance et l’allongement.', 'champs': [('Rm mini', 400, 'MPa', .01), ('allongement', 15, '%', .01)],
  'qcm': {'q': 'Forme du graphite :', 'cols': 2, 'fixe': True, 'c': [('sphéroïdal', True), ('lamellaire', False)]},
  'reso': etapes(['GJ : fonte. S : graphite sphéroïdal.', '400 : Rm mini 400 MPa. 15 : allongement 15 %.'])},
 {'id': 'C6', 'fig': F('EN-GJL-200'), 'q': 'Fonte', 'titre': 'Une fonte grise', 'enonce': 'Que signifie la lettre L ?', 'champs': [('Rm mini', 200, 'MPa', .01)],
  'qcm': {'q': 'L signifie :', 'c': [('graphite lamellaire', True), ('léger', False), ('laminé', False), ('limite d’élasticité', False)]},
  'reso': etapes(['L : graphite en lamelles (fonte grise).', '200 : Rm mini 200 MPa.'])},
 {'id': 'C7', 'fig': F('EN AW-6060'), 'q': 'Aluminium', 'titre': 'Un aluminium de profilé', 'enonce': 'Quel est l’élément principal d’alliage ?',
  'qcm': {'q': 'Série 6000 :', 'cols': 2, 'c': [('magnésium et silicium', True), ('cuivre', False), ('zinc', False), ('aluminium pur', False)]}, 'qcms': [famq('aluminium', ['acier de construction', 'cuivreux', 'plastique'])],
  'reso': etapes(['AW : aluminium corroyé.', 'Premier chiffre 6 : magnésium + silicium.'])},
 {'id': 'C8', 'fig': F('CuZn39Pb3'), 'q': 'Cuivreux', 'titre': 'Un laiton', 'enonce': 'Lis les pourcentages.', 'champs': [('zinc', 39, '%', .01), ('plomb', 3, '%', .01)],
  'qcm': {'q': 'Cet alliage est :', 'cols': 2, 'fixe': True, 'c': [('un laiton', True), ('un bronze', False)]},
  'reso': etapes(['Cu + Zn : laiton.', '39 % de zinc, 3 % de plomb ; le reste est du cuivre (58 %).'])},
 {'id': 'C9', 'fig': F('CuSn12'), 'q': 'Cuivreux', 'titre': 'Un bronze', 'enonce': 'Quel est le pourcentage d’étain ?', 'champs': [('étain', 12, '%', .01), ('cuivre', 88, '%', .01)],
  'qcm': {'q': 'Cet alliage est :', 'cols': 2, 'fixe': True, 'c': [('un laiton', False), ('un bronze', True)]},
  'reso': etapes(['Cu + Sn : bronze.', '12 % d’étain, donc 100 − 12 = 88 % de cuivre.'])},
 {'id': 'C10', 'fig': F('E295'), 'q': 'Acier', 'titre': 'Comparer deux aciers', 'enonce': 'Le E295 est-il plus ou moins résistant que le S235 ?', 'champs': [('Re mini', 295, 'MPa', .01)],
  'qcm': {'q': 'Le E295 est :', 'cols': 2, 'fixe': True, 'c': [('plus résistant', True), ('moins résistant', False)]},
  'reso': etapes(['Re mini : 295 MPa contre 235 MPa.', 'Le E295 résiste mieux avant de se déformer.'])},
 {'id': 'C11', 'fig': F('PA6'), 'q': 'Plastique', 'titre': 'Un plastique technique', 'enonce': 'PA est le polyamide (nylon). À quelle famille appartient-il ?',
  'qcm': {'q': 'Famille :', 'cols': 2, 'fixe': True, 'c': [('thermoplastique', True), ('thermodurcissable', False)]},
  'reso': etapes(['Le polyamide ramollit à la chaleur.', 'C’est un thermoplastique, utilisé pour les engrenages et les coussinets.'])},
 {'id': 'C12', 'q': 'Choix', 'titre': 'Choisir un matériau (1)', 'enonce': 'Un évier de cuisine doit résister à la rouille.',
  'qcm': {'q': 'Matériau adapté :', 'cols': 2, 'c': [('X5CrNi18-10', True), ('S235', False), ('C45', False), ('EN-GJL-250', False)]},
  'reso': etapes(['Il faut un acier inoxydable.', 'X5CrNi18-10 : 18 % de chrome, 10 % de nickel.'])},
 {'id': 'C13', 'q': 'Choix', 'titre': 'Choisir un matériau (2)', 'enonce': 'Un drone doit être léger, avec un bras usiné dans une barre.',
  'qcm': {'q': 'Matériau adapté :', 'cols': 2, 'c': [('EN AW-2017', True), ('EN-GJL-250', False), ('CuZn39Pb3', False), ('42CrMo4', False)]},
  'reso': etapes(['Il faut un métal léger et usinable.', 'Alliage d’aluminium EN AW-2017 (2,7 kg/dm³ environ).'])},
 {'id': 'C14', 'q': 'Choix', 'titre': 'Choisir un matériau (3)', 'enonce': 'Le bâti d’une perceuse d’atelier est obtenu par moulage.',
  'qcm': {'q': 'Matériau adapté :', 'cols': 2, 'c': [('EN-GJL-250', True), ('X5CrNi18-10', False), ('PA6', False), ('EN AW-7075', False)]},
  'reso': etapes(['Les pièces moulées massives sont souvent en fonte.', 'La fonte grise amortit aussi les vibrations.'])},
]

TP = {'titre': 'TP — Décoder les matériaux', 'sous': 'Lis les désignations des aciers, fontes, aluminiums, cuivreux et plastiques, puis choisis le bon matériau.',
      'intro': note('info', 'commence toujours par repérer la famille : une lettre (S, E, C, X), « GJ », « AW », « Cu » ou un sigle.'), 'missions': MISSIONS, 'anims': {'mC1': C_S}}

JEU_JS = r'''
K.jeu.duel('jeu',{cle:'jeu-c',titre:'Le décodeur',sous:'Jeu de la partie 3',regle:'Une désignation apparaît : trouve sa famille avant la fin du temps. Les séries multiplient les points. 3 vies.',temps:8,n:16,Q:[
 {q:'S355',c:['acier de construction','fonte','aluminium','acier fortement allié'],r:0,ex:'S : construction, Re 355 MPa.'},
 {q:'E335',c:['acier de construction','acier non allié','cuivreux','plastique'],r:0,ex:'E : construction mécanique.'},
 {q:'C35',c:['acier non allié','acier de construction','cuivreux','fonte'],r:0,ex:'C : non allié, 0,35 % C.'},
 {q:'C60',c:['acier non allié','acier fortement allié','aluminium','fonte'],r:0,ex:'0,60 % de carbone.'},
 {q:'42CrMo4',c:['acier faiblement allié','acier fortement allié','acier non allié','cuivreux'],r:0,ex:'Pas de lettre devant.'},
 {q:'16NiCr6',c:['acier faiblement allié','acier non allié','fonte','aluminium'],r:0,ex:'0,16 % C, nickel et chrome.'},
 {q:'X5CrNi18-10',c:['acier fortement allié','acier faiblement allié','cuivreux','aluminium'],r:0,ex:'X : fortement allié (inox).'},
 {q:'X30Cr13',c:['acier fortement allié','acier de construction','fonte','plastique'],r:0,ex:'13 % de chrome.'},
 {q:'EN-GJL-300',c:['fonte','acier non allié','aluminium','cuivreux'],r:0,ex:'GJ : fonte, L : lamellaire.'},
 {q:'EN-GJS-500-7',c:['fonte','acier de construction','aluminium','plastique'],r:0,ex:'S : graphite sphéroïdal.'},
 {q:'EN AW-5083',c:['aluminium','fonte','acier fortement allié','cuivreux'],r:0,ex:'Série 5000 : magnésium.'},
 {q:'EN AW-7075',c:['aluminium','acier faiblement allié','cuivreux','fonte'],r:0,ex:'Série 7000 : zinc.'},
 {q:'CuZn37',c:['cuivreux','aluminium','acier fortement allié','plastique'],r:0,ex:'Laiton : cuivre + zinc.'},
 {q:'CuSn8',c:['cuivreux','acier faiblement allié','fonte','aluminium'],r:0,ex:'Bronze : cuivre + étain.'},
 {q:'POM',c:['plastique','aluminium','cuivreux','fonte'],r:0,ex:'Polyoxyméthylène.'},
 {q:'ABS',c:['plastique','acier de construction','cuivreux','aluminium'],r:0,ex:'Thermoplastique des coques.'},
 {q:'EP',c:['plastique','acier fortement allié','aluminium','fonte'],r:0,ex:'Époxyde, thermodurcissable.'}]});
K.jeu.tri('jeu2',{cle:'jeu-c2',titre:'Le grand rangement',sous:'Tri',regle:'Trois manches de tri. +10 s par erreur.',manches:[
 {titre:'Acier, fonte, alu ou cuivreux ?',bacs:['acier','fonte','aluminium','cuivreux'],items:[{t:'S235',b:0},{t:'C45',b:0},{t:'42CrMo4',b:0},{t:'X5CrNi18-10',b:0},{t:'EN-GJL-250',b:1},{t:'EN-GJS-400-15',b:1},{t:'EN AW-2017',b:2},{t:'EN AW-6060',b:2},{t:'CuZn39Pb3',b:3},{t:'CuSn8',b:3}]},
 {titre:'Laiton ou bronze ?',bacs:['laiton (CuZn)','bronze (CuSn)'],items:[{t:'CuZn39Pb3',b:0},{t:'CuZn37',b:0},{t:'CuSn8',b:1},{t:'CuSn12',b:1},{t:'CuZn30',b:0},{t:'CuSn5Zn5Pb5',b:1}]},
 {titre:'Thermoplastique ou thermodurcissable ?',bacs:['thermoplastique','thermodurcissable'],items:[{t:'PE',b:0},{t:'PP',b:0},{t:'PA',b:0},{t:'POM',b:0},{t:'ABS',b:0},{t:'EP (époxyde)',b:1},{t:'PF (phénolique)',b:1},{t:'UP (polyester)',b:1}]}]});
'''
JEU = {'titre': 'Le décodeur', 'sous': 'Trouve la famille de chaque désignation en un éclair, puis range les matériaux.', 'chips': ['16 désignations chronométrées', '3 manches de tri'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Le grand rangement</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Désignation des matériaux', 'sous': '14 questions, note sur 20.', 'texte': 'Aciers, fontes, aluminiums, cuivreux et plastiques.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'S235 est :',c:['un acier de construction','un aluminium','une fonte','un laiton'],r:0},
 {type:'num',q:'S275 : Re mini (MPa) ?',r:275,rs:'275',u:'MPa',tol:.01},
 {type:'num',q:'C35 : teneur en carbone (%) ?',r:0.35,rs:'0,35',u:'%',tol:.001},
 {q:'42CrMo4 contient :',c:['du chrome et du molybdène','du cuivre et du manganèse','du zinc et du plomb','seulement du fer'],r:0},
 {type:'num',q:'42CrMo4 : teneur en carbone (%) ?',r:0.42,rs:'0,42',u:'%',tol:.001},
 {q:'La lettre X au début d’une désignation d’acier signifie :',c:['acier fortement allié','acier inconnu','acier de construction','acier non allié'],r:0},
 {type:'num',q:'X5CrNi18-10 : teneur en nickel (%) ?',r:10,rs:'10',u:'%',tol:.01},
 {q:'EN-GJL-250 est :',c:['une fonte à graphite lamellaire','un acier allié','un aluminium','un plastique'],r:0},
 {type:'num',q:'EN-GJS-400-15 : Rm mini (MPa) ?',r:400,rs:'400',u:'MPa',tol:.01},
 {q:'Dans EN AW-2017, la série 2000 a pour élément principal :',c:['le cuivre','le zinc','le magnésium','le silicium'],r:0},
 {q:'CuZn39Pb3 est :',c:['un laiton','un bronze','un acier','une fonte'],r:0},
 {q:'Le bronze est un alliage de :',c:['cuivre et étain','cuivre et zinc','fer et carbone','aluminium et cuivre'],r:0},
 {q:'Un thermoplastique :',c:['ramollit à la chaleur et se recycle','ne fond jamais','est un métal','est toujours transparent'],r:0},
 {q:'Pour une pièce légère usinée, on choisit :',c:['EN AW-2017','EN-GJL-250','CuSn8','X5CrNi18-10'],r:0}]'''}

HERO = r'''(c,T)=>{ const D=K.D, N=NRM; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#3b0764'); g.addColorStop(1,'#7c3aed'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.95)'; D.boite(c,40,40,560,320,22); c.fill(); const L=['S235','C45','42CrMo4','X5CrNi18-10','EN-GJL-250','EN AW-2017','CuZn39Pb3','PA6'], k=Math.floor(T/2)%L.length; N.t(c,L[k],320,190,{s:L[k].length>9?52:70,serif:true,w:900}); N.t(c,['acier de construction','acier non allié','acier faiblement allié','acier inoxydable','fonte grise','aluminium','laiton','plastique'][k],320,262,{s:20,c:'#6d28d9',w:800}); }'''

S = {'court': 'Partie 3 · Matériaux', 'titre': 'Partie 3 — Désignation des matériaux', 'couleurs': ('#7c3aed', '#4c1d95', '#ede9fe'),
 'sous': 'S235, C45, 42CrMo4, EN-GJL-250, EN AW-2017, CuZn39Pb3 : apprends à lire le nom normalisé d’un matériau et à choisir le bon.',
 'chips': ['9 parties de cours', '9 animations', '14 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
