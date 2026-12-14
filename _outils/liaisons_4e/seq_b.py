# Partie 2 — Les dix liaisons usuelles
from gen import note, fbloc, etapes

KEYS = ['enc', 'piv', 'glis', 'hel', 'pg', 'rot', 'ap', 'sc', 'cp', 'sp']
NOM = {'enc': 'Encastrement', 'piv': 'Pivot', 'glis': 'Glissière', 'hel': 'Hélicoïdale', 'pg': 'Pivot glissant', 'rot': 'Rotule', 'ap': 'Appui plan', 'sc': 'Sphère-cylindre', 'cp': 'Cylindre-plan', 'sp': 'Sphère-plan'}
DDL = {'enc': 0, 'piv': 1, 'glis': 1, 'hel': 1, 'pg': 2, 'rot': 3, 'ap': 3, 'sc': 4, 'cp': 4, 'sp': 5}

def demo_anim(phases):
    """phases : liste de (clé, texte). Démonstrateur à gauche, fiche d'identité à droite."""
    import json
    ks = json.dumps([k for k, _ in phases]); ph = ','.join('{t:%s,d:6}' % json.dumps(t) for _, t in phases)
    return r'''{W:960,H:540,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const k=%s[ph], L=LIA.LIAISONS[k]; const nb=k==='hel'?1:LIA.NB(k);
  LIA.demo(c,k,T,290,290,.95);
  D.carte(c,600,34,330,62,'#0f4c81',{f:'#0f4c81'}); D.t(c,L.nom.replace(' (sphérique)',''),765,66,{s:23,c:'#ffffff',w:900});
  D.carte(c,600,110,330,150,'#cbd5e1',{f:'#fff'}); D.t(c,'symbole',628,128,{s:11,c:'#94a3b8',w:800}); LIA.sym(c,k,k==='glis'?735:765,190,1.05,k==='glis'?{bout:110}:{});
  LIA.tableau(c,606,280,L.m,{w:53});
  D.carte(c,600,378,330,62,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,nb+' degré'+(nb>1?'s':'')+' de liberté'+(k==='hel'?' (Tx et Rx liés)':''),765,410,{s:k==='hel'?16:20,c:'#166534',w:900});
  D.t(c,'Exemple : '+L.ex,765,470,{s:14,c:'#475569',w:700});
 }}''' % (ph, ks)

B1 = demo_anim([
 ('enc', 'Encastrement : les deux pièces sont fixées entre elles. Aucun mouvement.'),
 ('piv', 'Pivot : une seule rotation autour de l’axe. Les épaulements bloquent la translation.'),
 ('glis', 'Glissière : une seule translation. La forme en queue d’aronde empêche de tourner.'),
 ('hel', 'Hélicoïdale : la pièce tourne ET avance. Les deux sont liés : 1 seul degré de liberté.')])
B2 = demo_anim([
 ('pg', 'Pivot glissant : l’axe tourne et coulisse, indépendamment. 2 degrés de liberté.'),
 ('rot', 'Rotule : une boule dans une cavité. Les trois rotations, aucune translation.'),
 ('ap', 'Appui plan : deux faces planes en contact. Deux translations et une rotation.')])
B3 = demo_anim([
 ('cp', 'Cylindre-plan : un cylindre couché sur un plan. Contact sur une ligne.'),
 ('sc', 'Sphère-cylindre : une boule dans un tube. Elle coulisse et tourne dans tous les sens.'),
 ('sp', 'Sphère-plan : une boule sur un plan. Contact en un point : 5 degrés de liberté.')])

B_SYM = r'''{W:960,H:540,phases:[
 {t:"Voici une liaison pivot réelle : un arbre orange tourne dans un palier bleu.",d:4.5},
 {t:"On la remplace par son symbole : un dessin simple, le même pour tous.",d:4.5},
 {t:"Chaque couleur = une pièce. Le bleu reste fixe, l’orange bouge.",d:4.5},
 {t:"Le symbole suit l’axe : si l’axe est vertical, on tourne le symbole.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); const e=K.ease(Math.min(1,p*1.6));
  if(ph===0) LIA.demo(c,'piv',T,480,270,1.05);
  if(ph===1){ c.globalAlpha=1-e*.85; LIA.demo(c,'piv',T,480,270,1.05,{fleches:false}); c.globalAlpha=e; LIA.sym(c,'piv',480,262,2.6); c.globalAlpha=1; }
  if(ph===2){ LIA.sym(c,'piv',480,262,2.6); D.pastille(c,'pièce fixe (bâti)',480,420,'#2563eb',{s:15}); D.fl(c,480,400,480,335,'#2563eb',3,13); D.pastille(c,'pièce mobile (arbre)',740,170,'#ea580c',{s:15}); D.fl(c,700,185,628,250,'#ea580c',3,13); }
  if(ph===3){ LIA.sym(c,'piv',270,270,2); D.t(c,'axe horizontal',270,420,{s:17,c:'#334155',w:800}); LIA.sym(c,'piv',700,270,2,{a:Math.PI/2}); D.t(c,'axe vertical',700,420,{s:17,c:'#334155',w:800}); D.fl(c,700,130,700,95,'#2563eb',3,12); D.t(c,'z',718,98,{s:16,c:'#2563eb',w:900}); }
 }}'''

B_METH = r'''{W:960,H:540,phases:[
 {t:"Un objet mystère : la tige d’un vérin dans son corps. Quelle liaison ?",d:4.5},
 {t:"1. On repère les deux pièces : la tige (orange) et le corps (bleu).",d:4.5},
 {t:"2. On teste les six mouvements et on remplit le tableau.",d:5},
 {t:"3. On compte : 2 mouvements indépendants, Tx et Rx.",d:4.5},
 {t:"4. On cherche dans le tableau des liaisons : c’est un pivot glissant.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff'); LIA.demo(c,'pg',T,290,270,.9,{fleches:ph>=3});
  if(ph===1){ D.pastille(c,'tige',300,170,'#ea580c',{s:15}); D.pastille(c,'corps',290,380,'#2563eb',{s:15}); }
  const n=ph<2?0:(ph===2?Math.min(6,Math.floor(p*7.5)):6); const m=[1,0,0,1,0,0].map((v,i)=>i<n?v:null); LIA.tableau(c,606,140,m,{w:53}); D.t(c,'tige / corps',765,120,{s:15,c:'#475569',w:800});
  if(ph>=3){ D.carte(c,600,250,330,62,'#0f4c81',{f:'#eff6ff'}); D.t(c,'2 degrés de liberté',765,282,{s:20,c:'#0f4c81',w:900}); }
  if(ph===4){ D.carte(c,600,330,330,150,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,'pivot glissant',765,360,{s:22,c:'#166534',w:900}); LIA.sym(c,'pg',765,425,.9); }
 }}'''

B_TOUS = r'''{W:960,H:540,phases:[{t:"Les dix symboles à connaître. Bleu : une pièce, orange : l’autre.",d:8}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const ks=['enc','piv','glis','hel','pg','rot','ap','sc','cp','sp'], nom={enc:'encastrement',piv:'pivot',glis:'glissière',hel:'hélicoïdale',pg:'pivot glissant',rot:'rotule',ap:'appui plan',sc:'sphère-cylindre',cp:'cylindre-plan',sp:'sphère-plan'};
  ks.forEach((k,i)=>{ const x=20+(i%5)*186, y=30+Math.floor(i/5)*250; D.carte(c,x,y,172,226,'#cbd5e1',{f:'#fff'}); LIA.sym(c,k,x+86,y+96,1.05); D.t(c,nom[k],x+86,y+180,{s:15,c:'#0f4c81',w:900}); const n=k==='hel'?1:LIA.NB(k); D.t(c,n+' ddl',x+86,y+204,{s:13,c:'#475569',w:800}); });
 }}'''

TAB = '<table class="t"><tr><th>Liaison</th><th>Mouvements possibles</th><th>Degrés de liberté</th><th>Exemple</th></tr>' + ''.join(
    f'<tr><td><b>{NOM[k]}</b></td><td>{m}</td><td>{DDL[k]}</td><td>{ex}</td></tr>' for k, m, ex in [
        ('enc', 'aucun', 'écran vissé au mur'), ('piv', 'Rx', 'roue sur son axe'), ('glis', 'Tx', 'tiroir'), ('hel', 'Tx et Rx liés', 'vis et écrou'),
        ('pg', 'Tx, Rx', 'tige de vérin'), ('rot', 'Rx, Ry, Rz', 'joystick'), ('ap', 'Tx, Ty, Rz', 'fer sur la planche'),
        ('sc', 'Tx, Rx, Ry, Rz', 'bille dans un tube'), ('cp', 'Tx, Ty, Rx, Rz', 'rouleau à pâtisserie'), ('sp', 'Tx, Ty, Rx, Ry, Rz', 'bille sur la table')]) + '</table>'

COURS = {
 'sections': [
  {'id': 'un', 'court': '0 ou 1 mouvement', 'titre': 'Les liaisons à 0 ou 1 mouvement',
   'chapo': 'Encastrement, pivot, glissière, hélicoïdale : les plus courantes dans les objets.',
   'html': '<div id="anB1"></div>' + note('astuce', 'pivot = tourner, glissière = glisser, hélicoïdale = visser.')},
  {'id': 'deux', 'court': '2 ou 3 mouvements', 'titre': 'Les liaisons à 2 ou 3 mouvements',
   'chapo': 'Pivot glissant, rotule et appui plan laissent plus de liberté.',
   'html': '<div id="anB2"></div>' + note('piege', 'pivot glissant : 2 mouvements indépendants. Hélicoïdale : 2 mouvements liés, donc 1 seul.')},
  {'id': 'trois', 'court': '4 ou 5 mouvements', 'titre': 'Les liaisons à 4 ou 5 mouvements',
   'chapo': 'Contact sur une ligne ou en un point : presque tout est permis.',
   'html': '<div id="anB3"></div>' + etapes(['Contact sur une surface : peu de mouvements.', 'Contact sur une ligne : plus de mouvements.', 'Contact en un point : 5 mouvements.'])},
  {'id': 'symbole', 'court': 'Lire un symbole', 'titre': 'Le symbole d’une liaison',
   'chapo': 'Chaque liaison a un dessin normalisé, compris par tous les techniciens.',
   'html': '<div id="anB4"></div>' + fbloc('Une couleur par pièce · le symbole suit l’axe', 'Règle')},
  {'id': 'methode', 'court': 'Reconnaître', 'titre': 'Méthode pour reconnaître une liaison',
   'chapo': 'Quatre étapes, toujours dans le même ordre.',
   'html': '<div id="anB5"></div>' + etapes(['Repérer les deux pièces.', 'Tester les six mouvements.', 'Compter les mouvements possibles.', 'Trouver le nom dans le tableau.'])},
  {'id': 'recap', 'court': 'Récapitulatif', 'titre': 'Les dix liaisons en un coup d’œil',
   'chapo': 'Le tableau à connaître, avec les dix symboles.',
   'html': '<div id="anB6"></div>' + TAB},
 ],
 'objectifs': '<ul><li>Nommer les dix liaisons usuelles.</li><li>Associer chaque liaison à ses mouvements et à son symbole.</li><li>Reconnaître une liaison sur un objet réel.</li></ul>',
 'competences': '<ul><li>Décrire le fonctionnement d’un objet technique.</li><li>Lire et utiliser une représentation normalisée.</li><li>Utiliser un vocabulaire précis.</li></ul>',
 'questions': '<p>Partie 2 sur 6. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Il existe dix liaisons usuelles, chacune avec un nom, des mouvements et un symbole.</li>
<li>Encastrement : 0 mouvement. Pivot : 1 rotation. Glissière : 1 translation. Hélicoïdale : rotation et translation liées.</li>
<li>Pivot glissant : 2. Rotule : 3 rotations. Appui plan : 2 translations et 1 rotation.</li>
<li>Cylindre-plan et sphère-cylindre : 4. Sphère-plan : 5.</li>
<li>Dans un symbole, chaque couleur représente une pièce ; le symbole suit la direction de l’axe.</li></ul>''',
 'anims': {'anB1': B1, 'anB2': B2, 'anB3': B3, 'anB4': B_SYM, 'anB5': B_METH, 'anB6': B_TOUS},
}

B_FIG = r'''{W:960,H:460,phases:[%s],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const ks=['enc','piv','glis','hel','pg','rot','ap','sc','cp','sp'];
  if(ph<10) LIA.demo(c,ks[ph],T,480,235,1,{fleches:false});
  else if(ph<20) LIA.sym(c,ks[ph-10],480,225,2.4);
  else { LIA.tableau(c,320,150,[1,0,0,1,0,0],{w:54}); D.t(c,'Tx et Rx sont indépendants',480,290,{s:17,c:'#334155',w:800}); }
 }}''' % ','.join('{t:"%d"}' % i for i in range(21))

def F(n, leg): return (B_FIG, n, leg)
def noms(bon, autres):
    l = [bon] + autres
    return {'q': 'Nom de la liaison :', 'cols': 2, 'c': [(NOM[k], k == bon) for k in l]}
MV6 = ['Tx', 'Ty', 'Tz', 'Rx', 'Ry', 'Rz']
def multi(bons): return {'q': 'Mouvements possibles (plusieurs réponses) :', 'multi': True, 'fixe': True, 'cols': 6, 'c': [(m, m in bons) for m in MV6]}
def nb(n): return [('degrés de liberté', n, '', .001)]

B_FIG2 = r'''{W:960,H:460,phases:[{t:"0"},{t:"1"},{t:"2"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); const m=[[1,1,0,1,1,1],[0,0,0,1,1,1],[1,1,0,0,0,1]][ph];
  D.t(c,'Tableau des mouvements d’une liaison',480,100,{s:18,c:'#334155',w:800}); LIA.tableau(c,320,150,m,{w:54}); D.t(c,'vert : possible   ·   rouge : impossible',480,290,{s:14,c:'#64748b',w:700}); }}'''
def T2(n, leg): return (B_FIG2, n, leg)
MISSIONS = [
 {'id': 'B1', 'fig': F(1, 'Roue de brouette sur son axe'), 'q': 'Objet réel', 'titre': 'La roue de brouette',
  'enonce': 'La roue (orange) tourne sur son axe fixé à la brouette (bleu). Elle ne peut pas glisser le long de l’axe.',
  'qcm': noms('piv', ['pg', 'glis', 'rot']), 'champs': nb(1),
  'reso': etapes(['Un seul mouvement : la rotation autour de l’axe.', 'Les épaulements bloquent la translation : c’est un pivot, 1 degré de liberté.'])},
 {'id': 'B2', 'fig': F(2, 'Coulisse de tiroir'), 'q': 'Objet réel', 'titre': 'La coulisse de tiroir',
  'enonce': 'Le coulisseau orange se déplace sur le rail bleu. Regarde aussi la vue en bout.',
  'qcm': noms('glis', ['piv', 'ap', 'pg']), 'qcms': [multi(['Tx'])],
  'reso': etapes(['Le coulisseau avance et recule : Tx.', 'La queue d’aronde l’empêche de tourner ou de sortir : glissière, 1 degré de liberté.'])},
 {'id': 'B3', 'fig': F(3, 'Vis de serre-joint et écrou'), 'q': 'Objet réel', 'titre': 'Le serre-joint',
  'enonce': 'Quand on tourne la vis orange, elle avance dans l’écrou bleu, fixé au bâti.',
  'qcm': noms('hel', ['pg', 'piv', 'glis']), 'champs': nb(1),
  'reso': etapes(['La vis tourne et avance en même temps.', 'Les deux mouvements sont liés par le filetage : hélicoïdale, 1 degré de liberté.'])},
 {'id': 'B4', 'fig': F(4, 'Tige de vérin'), 'q': 'Objet réel', 'titre': 'La tige de vérin',
  'enonce': 'La tige orange coulisse dans le corps bleu. Elle peut aussi tourner, sans être obligée d’avancer.',
  'qcm': noms('pg', ['hel', 'piv', 'glis']), 'champs': nb(2),
  'reso': etapes(['Tx et Rx sont possibles, et indépendants.', 'C’est un pivot glissant : 2 degrés de liberté.'])},
 {'id': 'B5', 'fig': F(5, 'Attelage de remorque'), 'q': 'Objet réel', 'titre': 'L’attelage de remorque',
  'enonce': 'Comme dans un attelage de remorque, une boule (orange) est enfermée dans une cavité (bleu).',
  'qcm': noms('rot', ['sp', 'sc', 'piv']), 'qcms': [multi(['Rx', 'Ry', 'Rz'])],
  'reso': etapes(['La boule ne peut pas sortir : aucune translation.', 'Elle tourne dans tous les sens : rotule, 3 degrés de liberté.'])},
 {'id': 'B6', 'fig': F(6, 'Fer à repasser sur la planche'), 'q': 'Objet réel', 'titre': 'Le fer à repasser',
  'enonce': 'La semelle plate du fer glisse sur la planche sans jamais décoller.',
  'qcm': noms('ap', ['sp', 'cp', 'glis']), 'champs': nb(3),
  'reso': etapes(['Deux faces planes en contact.', 'Le fer glisse (Tx, Ty) et pivote à plat (Rz) : appui plan, 3 degrés de liberté.'])},
 {'id': 'B7', 'fig': F(7, 'Bille dans un tube'), 'q': 'Objet réel', 'titre': 'La bille dans le tube',
  'enonce': 'Une bille orange roule dans un tube bleu de même diamètre.',
  'qcm': noms('sc', ['sp', 'rot', 'pg']), 'champs': nb(4),
  'reso': etapes(['Elle avance dans le tube : Tx.', 'Elle tourne dans tous les sens : Rx, Ry, Rz.', 'Sphère-cylindre : 4 degrés de liberté.'])},
 {'id': 'B8', 'fig': F(8, 'Rouleau à pâtisserie'), 'q': 'Objet réel', 'titre': 'Le rouleau à pâtisserie',
  'enonce': 'Le rouleau orange est couché sur la table bleue. Il roule et glisse sans décoller.',
  'qcm': noms('cp', ['ap', 'sp', 'piv']), 'qcms': [multi(['Tx', 'Ty', 'Rx', 'Rz'])],
  'reso': etapes(['Contact sur une ligne.', 'Il glisse (Tx, Ty), roule (Rx) et pivote à plat (Rz) : cylindre-plan, 4 degrés de liberté.'])},
 {'id': 'B9', 'fig': F(9, 'Bille sur la table'), 'q': 'Objet réel', 'titre': 'La bille sur la table',
  'enonce': 'La bille orange reste posée sur la table bleue.',
  'qcm': noms('sp', ['rot', 'sc', 'ap']), 'champs': nb(5),
  'reso': etapes(['Contact en un seul point.', 'Seul Tz est bloqué : sphère-plan, 5 degrés de liberté.'])},
 {'id': 'B10', 'fig': F(0, 'Écran fixé au mur'), 'q': 'Objet réel', 'titre': 'L’écran fixé au mur',
  'enonce': 'Le support d’écran (orange) est vissé au mur (bleu) par deux vis serrées.',
  'qcm': noms('enc', ['ap', 'piv', 'glis']), 'champs': nb(0),
  'reso': etapes(['Les vis serrées bloquent tout : 0 mouvement.', 'C’est un encastrement.'])},
 {'id': 'B11', 'fig': F(14, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Quel est ce symbole ?',
  'enonce': 'Un rectangle autour d’un axe, sans petits traits d’arrêt.',
  'qcm': noms('pg', ['piv', 'hel', 'glis']),
  'mini_titre': 'les dix symboles', 'mini': '<div id="mB11"></div>',
  'reso': etapes(['Rectangle + axe : la famille du pivot.', 'Pas de traits d’arrêt : l’axe peut coulisser. Pivot glissant.'])},
 {'id': 'B12', 'fig': F(11, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Et celui-ci ?',
  'enonce': 'Même rectangle, mais avec deux petits traits sur l’axe.',
  'qcm': noms('piv', ['pg', 'enc', 'hel']),
  'reso': etapes(['Les deux petits traits empêchent l’axe de coulisser.', 'Il ne reste que la rotation : pivot.'])},
 {'id': 'B13', 'fig': F(13, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Le rectangle hachuré',
  'enonce': 'Le rectangle contient deux traits en biais, comme un filetage.',
  'qcm': noms('hel', ['pg', 'piv', 'glis']),
  'reso': etapes(['Les traits en biais rappellent le filet d’une vis.', 'C’est le symbole de la liaison hélicoïdale.'])},
 {'id': 'B14', 'fig': F(12, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Deux rectangles',
  'enonce': 'Un rectangle coulisse sur un rectangle plus long.',
  'qcm': noms('glis', ['pg', 'ap', 'enc']),
  'reso': etapes(['Deux formes rectangulaires : impossible de tourner.', 'L’une coulisse sur l’autre : glissière.'])},
 {'id': 'B15', 'fig': F(16, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Deux traits parallèles',
  'enonce': 'Deux traits épais, l’un contre l’autre.',
  'qcm': noms('ap', ['enc', 'glis', 'cp']), 'champs': nb(3),
  'reso': etapes(['Deux plans en contact : appui plan.', 'Tx, Ty et Rz : 3 degrés de liberté.'])},
 {'id': 'B16', 'fig': F(20, 'Tableau des mouvements'), 'q': 'Tableau', 'titre': 'Retrouver la liaison',
  'enonce': 'Voici le tableau des mouvements d’une liaison. Tx et Rx sont indépendants.',
  'qcm': noms('pg', ['hel', 'piv', 'sc']),
  'reso': etapes(['Deux mouvements indépendants : Tx et Rx.', 'Si ils étaient liés, ce serait une hélicoïdale. Ici : pivot glissant.'])},
 {'id': 'B17', 'fig': T2(0, 'Tableau des mouvements'), 'q': 'Tableau', 'titre': 'Cinq cases vertes',
  'enonce': 'Seul Tz est impossible. Quelle liaison ?', 'champs': [('degrés de liberté', 5, '', .001)],
  'qcm': noms('sp', ['rot', 'ap', 'sc']),
  'reso': etapes(['5 mouvements possibles, seul Tz bloqué.', 'Une sphère posée sur un plan : sphère-plan.'])},
 {'id': 'B18', 'fig': T2(1, 'Tableau des mouvements'), 'q': 'Tableau', 'titre': 'Trois rotations',
  'enonce': 'Aucune translation, trois rotations. Quelle liaison ?', 'champs': [('degrés de liberté', 3, '', .001)],
  'qcm': noms('rot', ['ap', 'sp', 'piv']),
  'reso': etapes(['Rx, Ry, Rz possibles, aucune translation.', 'Une boule dans une cavité : rotule.'])},
 {'id': 'B19', 'fig': T2(2, 'Tableau des mouvements'), 'q': 'Tableau', 'titre': 'Glisser et pivoter à plat',
  'enonce': 'Deux translations et une rotation. Quelle liaison ?', 'champs': [('degrés de liberté', 3, '', .001)],
  'qcm': noms('ap', ['cp', 'rot', 'glis']),
  'reso': etapes(['Tx, Ty et Rz : on glisse sur le plan et on pivote à plat.', 'C’est l’appui plan. Le cylindre-plan aurait en plus Rx.'])},
 {'id': 'B20', 'fig': F(17, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Une boule dans un tube',
  'enonce': 'Nomme ce symbole, puis donne ses degrés de liberté.', 'champs': [('degrés de liberté', 4, '', .001)],
  'qcm': noms('sc', ['sp', 'rot', 'cp']),
  'reso': etapes(['Une boule entre deux traits parallèles : sphère-cylindre.', 'Elle glisse dans le tube et tourne dans tous les sens : 4 degrés de liberté.'])},
 {'id': 'B21', 'fig': F(19, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Une boule sur un trait',
  'enonce': 'Nomme ce symbole, puis coche ses mouvements.', 'qcm': noms('sp', ['sc', 'rot', 'ap']),
  'qcms': [multi(['Tx', 'Ty', 'Rx', 'Ry', 'Rz'])],
  'reso': etapes(['Une boule posée sur un plan : sphère-plan.', 'Seul Tz est bloqué : Tx, Ty, Rx, Ry, Rz.'])},
 {'id': 'B22', 'fig': F(15, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'La boule dans sa cavité',
  'enonce': 'Nomme ce symbole, puis donne ses degrés de liberté.', 'champs': [('degrés de liberté', 3, '', .001)],
  'qcm': noms('rot', ['sp', 'sc', 'piv']),
  'reso': etapes(['La boule est enfermée dans une cavité : rotule.', 'Trois rotations, aucune translation : 3 degrés de liberté.'])},
 {'id': 'B23', 'fig': F(10, 'Symbole à identifier'), 'q': 'Symbole', 'titre': 'Le symbole sans mouvement',
  'enonce': 'Ce symbole relie deux pièces fixées l’une à l’autre. Nomme-le.', 'champs': [('degrés de liberté', 0, '', .001)],
  'qcm': noms('enc', ['piv', 'ap', 'glis']),
  'reso': etapes(['Les pièces sont fixées : aucun mouvement.', 'C’est l’encastrement : 0 degré de liberté.'])},
]

TP = {'titre': 'TP — Reconnaître les liaisons', 'sous': 'Dix objets animés, dix symboles et quatre tableaux : nomme chaque liaison et compte ses degrés de liberté.',
      'intro': note('info', 'la pièce bleue est fixe, la pièce orange bouge. Observe bien l’animation avant de répondre.'),
      'missions': MISSIONS, 'anims': {'mB11': B_TOUS}}

JEU_JS = r'''
const KS=['enc','piv','glis','hel','pg','rot','ap','sc','cp','sp'];
ARC.snake('jeu',{cle:'arc-b',titre:'Snake des symboles',sous:'Jeu de la partie 2',
 regle:'Dirige le serpent et mange le symbole de la liaison demandée. Un mauvais symbole coûte une vie. Le serpent accélère.',
 cles:KS, nom:k=>LIA.LIAISONS[k].nom.replace(' (sphérique)',''), dessin:(c,k,x,y,s)=>LIA.sym(c,k,x,y,s*1.35)});
ARC.ninja('jeu2',{cle:'arc-b2',titre:'Symbole Ninja',sous:'Bonus',couleur:'#1d4ed8',
 regle:'Tranche seulement les liaisons qui ont le nombre de degrés de liberté demandé. 3 erreurs et c’est fini.',
 cibles:[0,1,2,3,4,5], formatCible:n=>'Tranche : liaisons à '+n+' degré'+(n>1?'s':'')+' de liberté', formatValeur:n=>n+' ddl',
 dessin:(c,it,x,y)=>LIA.sym(c,it[2],x,y-6,.42),
 items:KS.map(k=>[LIA.LIAISONS[k].nom.replace(' (sphérique)',''),(k==='hel'?1:LIA.NB(k)),k])});
'''
JEU = {'titre': 'Snake des symboles', 'sous': 'Mange le bon symbole avec le serpent, puis tranche les liaisons selon leurs degrés de liberté.', 'chips': ['Snake', 'Ninja bonus', 'Record enregistré'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : Symbole Ninja</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Les dix liaisons', 'sous': '14 questions, note sur 20.', 'texte': 'Noms, symboles, mouvements et degrés de liberté.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Quelle liaison a 1 rotation et aucune translation ?',c:['pivot','glissière','pivot glissant','rotule'],r:0},
 {q:'Quelle liaison a 1 translation et aucune rotation ?',c:['glissière','pivot','hélicoïdale','appui plan'],r:0},
 {q:'Dans une liaison hélicoïdale, la rotation et la translation sont :',c:['liées','indépendantes','impossibles','toutes les deux bloquées'],r:0},
 {q:'Quel symbole ?'+LIA.img('piv',180,100),c:['pivot','pivot glissant','encastrement','glissière'],r:0},
 {q:'Quel symbole ?'+LIA.img('rot',180,100),c:['rotule','sphère-plan','pivot','sphère-cylindre'],r:0},
 {q:'Quel symbole ?'+LIA.img('glis',180,100),c:['glissière','pivot glissant','appui plan','hélicoïdale'],r:0},
 {q:'Quel symbole ?'+LIA.img('sp',180,100),c:['sphère-plan','rotule','appui plan','cylindre-plan'],r:0},
 {type:'num',q:'Degrés de liberté d’une liaison pivot glissant ?',r:2,rs:'2',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une liaison rotule ?',r:3,rs:'3',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une liaison encastrement ?',r:0,rs:'0',u:'',tol:.001},
 {type:'num',q:'Degrés de liberté d’une liaison sphère-plan ?',r:5,rs:'5',u:'',tol:.001},
 {q:'Un rouleau à pâtisserie sur la table forme une liaison :',c:['cylindre-plan','appui plan','pivot','sphère-plan'],r:0},
 {q:'Un fer à repasser sur sa planche forme une liaison :',c:['appui plan','glissière','sphère-plan','encastrement'],r:0},
 {q:'Dans un symbole, deux couleurs différentes représentent :',c:['deux pièces différentes','deux liaisons','deux mouvements','le haut et le bas'],r:0}]'''}

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#0b3558'); g.addColorStop(1,'#0f4c81'); c.fillStyle=g; c.fillRect(0,0,640,400);
 const ks=['piv','glis','hel','pg','rot','ap','sc','cp','sp'], k=ks[Math.floor(T/3)%ks.length]; c.fillStyle='rgba(255,255,255,.94)'; D.boite(c,40,40,560,320,22); c.fill(); LIA.demo(c,k,T,320,210,.62,{fleches:false}); D.pastille(c,LIA.LIAISONS[k].nom.replace(' (sphérique)',''),320,340,'#0f4c81',{s:15}); }'''

S = {'court': 'Partie 2 · Les dix liaisons', 'titre': 'Partie 2 — Les dix liaisons usuelles', 'couleurs': ('#1d4ed8', '#1e3a8a', '#dbeafe'),
 'sous': 'Dix liaisons, dix symboles : apprends à les reconnaître sur un objet réel, à les dessiner et à compter leurs degrés de liberté.',
 'chips': ['6 parties de cours', '10 liaisons animées', '23 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
