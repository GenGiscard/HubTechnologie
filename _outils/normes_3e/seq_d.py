# Partie 4 — Composants normalisés : visserie, goupilles, clavettes, anneaux élastiques, roulements
from gen import note, fbloc, etapes, prof, corrige
import json

B, O, V, R, P, G = '#2563eb', '#ea580c', '#16a34a', '#dc2626', '#7c3aed', '#0e7490'

def galerie(phases):
    """phases : (texte, [clés], clé mise en avant ou None)"""
    ph = ','.join('{t:%s,d:5.5}' % json.dumps(t) for t, _, _ in phases)
    data = json.dumps([[ks, h] for _, ks, h in phases])
    return r'''{W:960,H:540,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const [ks,h]=%s[ph]; const n=ks.length, w=Math.min(300,900/n);
  ks.forEach((k,i)=>{ const x=480+(i-(n-1)/2)*w, on=!h||h===k; c.globalAlpha=on?1:.3; D.carte(c,x-w/2+8,40,w-16,440,on&&h?'#2563eb':'#cbd5e1',{f:'#fff',actif:on&&!!h}); const roul=k.startsWith('roul')||k==='butee'; N.comp(c,k,x,roul?330:250,Math.min(1.25,w/230)); const nm=N.COMP[k]; const cut=nm.indexOf(' (')>0?nm.indexOf(' ('):-1; N.t(c,cut>0?nm.slice(0,cut):nm,x,420,{s:15,w:900}); if(cut>0) N.t(c,nm.slice(cut+1),x,444,{s:13,c:'#475569'}); c.globalAlpha=1; }); }}''' % (ph, data)

D_VIS = galerie([
 ('Une vis assemble des pièces en se vissant dans un trou taraudé ou dans un écrou.', ['visH', 'visCHC', 'visFHC'], None),
 ('Vis H : tête hexagonale, serrée avec une clé plate ou une clé à pipe.', ['visH', 'visCHC', 'visFHC'], 'visH'),
 ('Vis CHC : tête cylindrique, six pans creux. Serrée avec une clé mâle, la tête peut être noyée.', ['visH', 'visCHC', 'visFHC'], 'visCHC'),
 ('Vis FHC : tête fraisée, elle affleure la surface de la pièce.', ['visH', 'visCHC', 'visFHC'], 'visFHC')])

D_ECROU = galerie([
 ('Un boulon = une vis + un écrou. Une rondelle plate protège la pièce et répartit l’effort.', ['ecrouH', 'rondPlate'], None),
 ('Avec les vibrations, un écrou peut se desserrer. Il faut un FREINAGE.', ['grower', 'eventail', 'ecrouFrein'], None),
 ('Rondelle Grower : fendue et vrillée, elle fait ressort.', ['grower', 'eventail', 'ecrouFrein'], 'grower'),
 ('Rondelle éventail : ses dents mordent dans les surfaces.', ['grower', 'eventail', 'ecrouFrein'], 'eventail'),
 ('Écrou autofreiné : une bague en nylon serre le filetage.', ['grower', 'eventail', 'ecrouFrein'], 'ecrouFrein')])

D_GOUP = r'''{W:960,H:540,phases:[
 {t:"Une goupille positionne deux pièces très précisément, ou les rend solidaires.",d:5},
 {t:"Goupille cylindrique : pleine et rectifiée, montée serrée. Goupille élastique : un tube fendu qui fait ressort.",d:6.5},
 {t:"Une clavette se loge dans une rainure de l’arbre et du moyeu : la poulie tourne avec l’arbre.",d:6},
 {t:"Forme A : bouts ronds. Forme B : bouts droits.",d:5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  if(ph===0){ N.hach(c,280,170,400,70,'#2563eb'); N.hach(c,280,240,400,70,'#ea580c'); const y=Math.max(0,1-p*1.6)*150; c.save(); c.beginPath(); c.rect(0,0,960,175+y*0+150); c.restore(); c.save(); c.translate(480,240-y); c.rotate(Math.PI/2); N.comp(c,'goupCyl',0,0,.78); c.restore(); N.t(c,p>.65?'les deux pièces sont positionnées l’une par rapport à l’autre':'la goupille traverse les deux pièces',480,400,{s:15,c:'#334155',w:800}); }
  if(ph===1){ D.carte(c,60,60,400,400,'#cbd5e1',{f:'#fff'}); N.comp(c,'goupCyl',260,260,1.4); N.t(c,'goupille cylindrique',260,400,{s:17,w:900}); D.carte(c,500,60,400,400,'#cbd5e1',{f:'#fff'}); N.comp(c,'goupElast',700,280,1.4); N.t(c,'goupille élastique',700,420,{s:17,w:900}); }
  if(ph===2){ const a=T*1.5; c.save(); c.translate(330,280); c.rotate(a); c.fillStyle='#fde68a'; c.beginPath(); c.arc(0,0,150,0,7); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=2; c.stroke(); c.fillStyle='#cbd5e1'; c.beginPath(); c.arc(0,0,60,0,7); c.fill(); c.strokeStyle='#1e293b'; c.stroke(); c.fillStyle='#64748b'; c.fillRect(-14,-74,28,30); c.strokeRect(-14,-74,28,30); c.restore(); D.moment(c,330,280,180,-2.2,-1,'#dc2626',4,''); D.pastille(c,'moyeu (poulie)',330,90,'#b45309',{s:14}); D.pastille(c,'arbre',330,370,'#475569',{s:14}); D.carte(c,600,220,300,90,'#2563eb',{f:'#fff',actif:true}); N.t(c,'clavette = obstacle',750,252,{s:18,c:'#1d4ed8',w:900}); N.t(c,'arbre et moyeu tournent ensemble',750,282,{s:13,c:'#334155'}); }
  if(ph===3){ D.carte(c,60,100,400,320,'#cbd5e1',{f:'#fff'}); N.comp(c,'clavA',260,240,1.5); N.t(c,'forme A',260,370,{s:18,w:900}); D.carte(c,500,100,400,320,'#cbd5e1',{f:'#fff'}); N.comp(c,'clavB',700,240,1.5); N.t(c,'forme B',700,370,{s:18,w:900}); }
 }}'''

D_CIRC = r'''{W:960,H:540,phases:[
 {t:"Un anneau élastique (circlip) se clipse dans une gorge. Il arrête une pièce en translation.",d:5.5},
 {t:"Pour arbre : il se monte autour de l’arbre, ses oreilles sont à l’extérieur.",d:5},
 {t:"Pour alésage : il se monte dans un trou, ses oreilles sont à l’intérieur.",d:5},
 {t:"Exemple : le roulement est bloqué entre un épaulement et l’anneau élastique.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  if(ph===0||ph===1){ N.comp(c,'circArbre',480,250,ph===1?2:1.6); if(ph===1){ D.pastille(c,'oreilles à l’extérieur : se pose sur un arbre',480,490,'#2563eb',{s:15}); } }
  if(ph===2){ N.comp(c,'circAlesage',480,250,2); D.pastille(c,'oreilles à l’intérieur : se pose dans un alésage',480,490,'#2563eb',{s:15}); }
  if(ph===3){ const y=270; N.arbre(c,140,y,640,40,'#cbd5e1'); N.arbre(c,140,y,200,58,'#cbd5e1'); N.hach(c,340,y-100,90,52,'#475569',6); N.hach(c,340,y+48,90,52,'#475569',6); c.fillStyle='#64748b'; [y-70,y+70].forEach(yy=>{ c.beginPath(); c.arc(385,yy,18,0,7); c.fill(); c.strokeStyle='#1e293b'; c.stroke(); }); c.fillStyle='#111827'; c.fillRect(432,y-50,10,100);
   D.fl(c,520,150,446,y-40,'#dc2626',2.5,12); D.pastille(c,'anneau élastique',560,136,'#dc2626',{s:14}); D.fl(c,250,150,336,y-56,'#2563eb',2.5,12); D.pastille(c,'épaulement',230,136,'#2563eb',{s:14}); N.t(c,'roulement',385,y+130,{s:14,c:'#334155',w:800}); }
 }}'''

D_ROUL = galerie([
 ('Les roulements guident une rotation avec très peu de frottement : billes ou rouleaux entre deux bagues.', ['roulBilles', 'roulCyl', 'roulConique'], None),
 ('Roulement à billes : le plus courant. Charges surtout radiales, un peu axiales.', ['roulBilles', 'roulCyl', 'roulConique'], 'roulBilles'),
 ('Rouleaux cylindriques : grosses charges radiales, pas de charge axiale.', ['roulBilles', 'roulCyl', 'roulConique'], 'roulCyl'),
 ('Rouleaux coniques : grosses charges radiales ET axiales. Toujours montés par deux.', ['roulBilles', 'roulCyl', 'roulConique'], 'roulConique'),
 ('Aiguilles : très peu encombrants. Butée à billes : uniquement les charges axiales.', ['roulAiguilles', 'butee'], None)])

D_DESIG = r'''{W:960,H:540,phases:[
 {t:"Une désignation de vis : le type, le diamètre, la longueur, la classe de qualité.",d:5},
 {t:"M10 : filetage métrique de diamètre 10 mm. 40 : longueur sous tête 40 mm.",d:6},
 {t:"8.8 : classe de qualité. Le 8 donne Rm = 8 × 100 = 800 MPa.",d:6},
 {t:"Roulement 6204 : 62 est la série, 04 donne l’alésage : 04 × 5 = 20 mm.",d:6.5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const e=K.ease(Math.min(1,p*2.2));
  if(ph<3){ const segs=[[0,5,'Vis H\ntête hexagonale','#2563eb'],[6,9,'M10\nØ 10 mm','#ea580c'],[10,12,'40\nlongueur 40 mm','#16a34a'],[15,18,'8.8\nRm = 800 MPa','#7c3aed']]; N.decode(c,'Vis H M10-40 – 8.8',segs,[1,3,4][ph],e,{y:150,s:64,ly:330,lh:96}); }
  else { N.decode(c,'Roulement 6204',[[0,9,'roulement\nà billes','#2563eb'],[10,12,'62\nsérie','#ea580c'],[12,14,'04\nd = 04 × 5 = 20 mm','#16a34a']],3,e,{y:150,s:64,ly:330,lh:96}); }
 }}'''

TAB = '''<table class="t"><tr><th>Fonction</th><th>Composants</th></tr>
<tr><td><b>Assembler</b></td><td>vis H, vis CHC, vis FHC, écrou, rondelle plate</td></tr>
<tr><td><b>Freiner (empêcher le desserrage)</b></td><td>rondelle Grower, rondelle éventail, écrou autofreiné</td></tr>
<tr><td><b>Positionner</b></td><td>goupille cylindrique, goupille élastique</td></tr>
<tr><td><b>Transmettre un couple</b></td><td>clavette parallèle forme A ou B</td></tr>
<tr><td><b>Arrêter en translation</b></td><td>anneau élastique pour arbre ou pour alésage, épaulement</td></tr>
<tr><td><b>Guider en rotation</b></td><td>roulements à billes, à rouleaux, à aiguilles, butées</td></tr></table>'''

P_VIS = prof('''<p><b>Classe de qualité x.y</b> d’une vis acier : Rm = x × 100 MPa, Re = Rm × y / 10. 8.8 : Rm 800, Re 640 MPa. 10.9 : Rm 1000, Re 900. 12.9 : Rm 1200, Re 1080.</p>
<p><b>Longueur en prise</b> dans un taraudage : environ 1 d dans l’acier, 1,5 d dans la fonte, 2 d dans l’aluminium.</p>
<p><b>Freinage</b> : par adhérence (rondelle Grower, contre-écrou, écrou autofreiné, frein filet) ou par obstacle (écrou à créneaux et goupille, rondelle frein à ailerons). Le freinage par obstacle est le seul sûr en cas de vibrations sévères.</p>
<p><b>Désignations</b> : Vis ISO 4762 M8-25 – 12.9 (CHC) ; Écrou ISO 4032 M10 – 8 ; Goupille cylindrique ISO 2338 6 m6 × 30 ; Clavette parallèle forme A 8 × 7 × 25 (b × h × L).</p>''', 'Visserie : ce qu’il faut savoir')

P_ROUL = prof('''<p><b>Désignation</b> : 6204 = roulement rigide à billes (6), série de dimensions 2, alésage d = 04 × 5 = 20 mm. Codes 00, 01, 02, 03 : d = 10, 12, 15, 17 mm. Suffixes : 2RS (deux joints), ZZ (deux flasques), C3 (jeu interne augmenté).</p>
<p><b>Règle de montage</b> : la bague tournante par rapport à la direction de la charge est montée serrée ; l’autre est montée glissante. Elle seule reçoit les arrêts axiaux nécessaires.</p>
<p><b>Rouleaux coniques</b> : montage par paire, en O (rigidité au basculement, arbres courts en porte-à-faux) ou en X (montage plus simple, entraxe court). Réglage du jeu par écrou ou cales.</p>
<p><b>Durée de vie</b> : L<sub>10</sub> = (C / P)<sup>n</sup> millions de tours, n = 3 pour les billes, 10/3 pour les rouleaux. C : charge dynamique de base, P : charge équivalente.</p>''', 'Roulements : désignation, montage, durée de vie')

FINAL = prof(
 corrige('Vis ISO 4762 M12-50 – 10.9. Donner le type, le diamètre, la longueur, Rm et Re.',
  '<p>ISO 4762 : vis CHC. M12 : diamètre nominal 12 mm, pas gros (1,75 mm). L = 50 mm sous tête. 10.9 : <b>Rm = 1000 MPa</b>, <b>Re = 0,9 × 1000 = 900 MPa</b>.</p>', 'Exercice 1')
 + corrige('Un roulement 6305 porte une charge radiale P = 3 kN. C = 22,5 kN. Durée de vie L10 en millions de tours ? Alésage ?',
  '<p>d = 05 × 5 = <b>25 mm</b>. L<sub>10</sub> = (22,5 / 3)<sup>3</sup> = 7,5<sup>3</sup> ≈ <b>422 millions de tours</b>. À 1500 tr/min : 422·10<sup>6</sup> / (1500 × 60) ≈ 4 690 heures.</p>', 'Exercice 2')
 + corrige('Arbre tournant, charge radiale fixe, deux roulements à billes. Où placer les arrêts axiaux ?',
  '<p>Bagues intérieures tournantes par rapport à la charge : montées <b>serrées</b> sur l’arbre (k6). Bagues extérieures glissantes dans le logement (H7). Un roulement est arrêté dans les deux sens (épaulement + anneau élastique sur l’arbre, épaulement + couvercle dans le logement) ; l’autre est libre axialement côté logement pour absorber les dilatations.</p>', 'Exercice 3')
 + corrige('Clavette parallèle forme A 8 × 7 × 25 sur un arbre Ø 28. Que représentent les trois nombres ? Pourquoi la forme A ?',
  '<p>b = 8 mm (largeur), h = 7 mm (hauteur), L = 25 mm (longueur). La largeur est imposée par le diamètre de l’arbre (Ø 22 à 30 → 8 × 7). La forme A (bouts ronds) se loge dans une rainure réalisée à la fraise deux tailles en bout, au milieu de l’arbre.</p>', 'Exercice 4'),
 'Entraînement type concours')

COURS = {
 'sections': [
  {'id': 'vis', 'court': 'Les vis', 'titre': 'Les vis',
   'chapo': 'La forme de la tête dit comment on serre la vis.',
   'html': '<div id="anD1"></div>' + note('astuce', 'H = hexagonale ; CHC = cylindrique hexagonale creuse ; FHC = fraisée hexagonale creuse.'), 'prof': P_VIS},
  {'id': 'ecrous', 'court': 'Écrous et rondelles', 'titre': 'Écrous, rondelles et freinage',
   'chapo': 'Assembler, puis empêcher l’écrou de se desserrer.',
   'html': '<div id="anD2"></div>'},
  {'id': 'goupilles', 'court': 'Goupilles et clavettes', 'titre': 'Goupilles et clavettes',
   'chapo': 'Positionner deux pièces, ou transmettre un couple entre un arbre et un moyeu.',
   'html': '<div id="anD3"></div>'},
  {'id': 'circlips', 'court': 'Anneaux élastiques', 'titre': 'Les anneaux élastiques',
   'chapo': 'Ils arrêtent une pièce en translation sur un arbre ou dans un alésage.',
   'html': '<div id="anD4"></div>'},
  {'id': 'roulements', 'court': 'Roulements', 'titre': 'Les roulements',
   'chapo': 'Billes ou rouleaux : le choix dépend des charges.',
   'html': '<div id="anD5"></div>' + note('info', 'charge radiale = perpendiculaire à l’arbre ; charge axiale = le long de l’arbre.'), 'prof': P_ROUL},
  {'id': 'designation', 'court': 'Désignations', 'titre': 'Lire une désignation',
   'chapo': 'Dans une nomenclature, chaque composant est désigné de façon normalisée.',
   'html': '<div id="anD6"></div>' + TAB},
 ],
 'objectifs': '<ul><li>Reconnaître les composants normalisés courants.</li><li>Associer chaque composant à sa fonction.</li><li>Lire la désignation d’une vis et d’un roulement.</li></ul>',
 'competences': '<ul><li>Identifier les éléments d’un objet technique.</li><li>Lire une nomenclature.</li><li>Associer des solutions techniques à des fonctions.</li></ul>',
 'questions': '<p>Partie 4 sur 4. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Vis H (tête hexagonale), vis CHC (six pans creux), vis FHC (tête fraisée) : elles assemblent les pièces.</li>
<li>Rondelle Grower, rondelle éventail, écrou autofreiné : ils freinent l’écrou contre le desserrage.</li>
<li>Goupille : positionner deux pièces. Clavette : transmettre un couple entre arbre et moyeu.</li>
<li>Anneau élastique pour arbre ou pour alésage : arrêter une pièce en translation.</li>
<li>Roulements à billes, à rouleaux, à aiguilles, butées : guider une rotation.</li>
<li>Vis H M10-40 – 8.8 : diamètre 10 mm, longueur 40 mm, Rm 800 MPa. Roulement 6204 : alésage 20 mm.</li></ul>''',
 'prof_final': FINAL,
 'anims': {'anD1': D_VIS, 'anD2': D_ECROU, 'anD3': D_GOUP, 'anD4': D_CIRC, 'anD5': D_ROUL, 'anD6': D_DESIG},
}

KC = ['visH', 'visCHC', 'visFHC', 'grower', 'ecrouFrein', 'goupElast', 'clavA', 'circArbre', 'circAlesage', 'roulConique', 'butee', 'eventail']
D_FIG = r'''{W:960,H:400,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f8fafc'); const ks=%s; if(ph<ks.length){ const k=ks[ph], roul=k.startsWith('roul')||k==='butee'; N.comp(c,k,480,roul?300:210,1.4); }
  if(ph===ks.length){ N.t(c,'Vis CHC M8-25 – 12.9',480,200,{s:54,serif:true,w:900}); }
  if(ph===ks.length+1){ N.t(c,'Roulement 6305',480,200,{s:58,serif:true,w:900}); }
  if(ph===ks.length+2){ N.t(c,'Clavette parallèle forme A 8 × 7 × 25',480,200,{s:40,serif:true,w:900}); } }}''' % (','.join('{t:"%d"}' % i for i in range(len(KC) + 3)), json.dumps(KC))
def F(k, leg='Composant à identifier'): return (D_FIG, KC.index(k) if k in KC else len(KC) + ['visD', 'roulD', 'clavD'].index(k), leg)
NOMS = {'visH': 'vis H', 'visCHC': 'vis CHC', 'visFHC': 'vis FHC', 'visSTHC': 'vis sans tête', 'grower': 'rondelle Grower', 'eventail': 'rondelle éventail', 'rondPlate': 'rondelle plate', 'ecrouFrein': 'écrou autofreiné', 'ecrouH': 'écrou H',
        'goupElast': 'goupille élastique', 'goupCyl': 'goupille cylindrique', 'clavA': 'clavette forme A', 'clavB': 'clavette forme B', 'circArbre': 'anneau élastique pour arbre', 'circAlesage': 'anneau élastique pour alésage',
        'roulConique': 'roulement à rouleaux coniques', 'roulBilles': 'roulement à billes', 'roulCyl': 'roulement à rouleaux cylindriques', 'butee': 'butée à billes'}
def nq(bon, autres): return {'q': 'Nom :', 'cols': 2, 'c': [(NOMS[x], x == bon) for x in [bon] + autres]}
FONC = ['assembler', 'freiner', 'positionner', 'transmettre un couple', 'arrêter en translation', 'guider en rotation']
def fq(bon): return {'q': 'Fonction :', 'cols': 3, 'fixe': True, 'c': [(x, x == bon) for x in FONC]}

MISSIONS = [
 {'id': 'D1', 'fig': F('visH'), 'q': 'Vis', 'titre': 'Quelle vis ? (1)', 'enonce': 'Observe la forme de la tête.', 'qcm': nq('visH', ['visCHC', 'visFHC', 'visSTHC']), 'qcms': [fq('assembler')],
  'mini_titre': 'les vis', 'mini': '<div id="mD1"></div>', 'reso': etapes(['Tête à six pans extérieurs : vis H.', 'Elle sert à assembler.'])},
 {'id': 'D2', 'fig': F('visCHC'), 'q': 'Vis', 'titre': 'Quelle vis ? (2)', 'enonce': 'La tête est cylindrique, les traits pointillés montrent un creux.', 'qcm': nq('visCHC', ['visH', 'visFHC', 'visSTHC']),
  'reso': etapes(['Tête cylindrique avec six pans creux (traits cachés) : vis CHC.'])},
 {'id': 'D3', 'fig': F('visFHC'), 'q': 'Vis', 'titre': 'Quelle vis ? (3)', 'enonce': 'La tête a une forme de cône.', 'qcm': nq('visFHC', ['visCHC', 'visH', 'visSTHC']),
  'reso': etapes(['Tête conique : tête fraisée. Six pans creux : vis FHC.', 'Elle affleure la surface de la pièce.'])},
 {'id': 'D4', 'fig': F('grower'), 'q': 'Rondelle', 'titre': 'Une rondelle fendue', 'enonce': 'Cette rondelle est coupée et légèrement vrillée.', 'qcm': nq('grower', ['eventail', 'rondPlate', 'circArbre']), 'qcms': [fq('freiner')],
  'reso': etapes(['Rondelle fendue et vrillée : Grower.', 'Elle fait ressort et freine l’écrou.'])},
 {'id': 'D5', 'fig': F('ecrouFrein'), 'q': 'Écrou', 'titre': 'Un écrou spécial', 'enonce': 'Une bague bleue en nylon est placée sur le dessus.', 'qcm': nq('ecrouFrein', ['ecrouH', 'grower', 'goupElast']), 'qcms': [fq('freiner')],
  'reso': etapes(['La bague nylon serre le filetage : écrou autofreiné.', 'Il ne se desserre pas avec les vibrations.'])},
 {'id': 'D6', 'fig': F('goupElast'), 'q': 'Goupille', 'titre': 'Un tube fendu', 'enonce': 'Vue de face et vue de bout de ce composant.', 'qcm': nq('goupElast', ['goupCyl', 'clavB', 'circArbre']), 'qcms': [fq('positionner')],
  'reso': etapes(['Tube fendu qui fait ressort : goupille élastique.', 'Elle positionne ou immobilise deux pièces.'])},
 {'id': 'D7', 'fig': F('clavA'), 'q': 'Clavette', 'titre': 'Bouts ronds', 'enonce': 'Ce composant se loge dans une rainure de l’arbre.', 'qcm': nq('clavA', ['clavB', 'goupCyl', 'goupElast']), 'qcms': [fq('transmettre un couple')],
  'reso': etapes(['Bouts arrondis : clavette parallèle forme A.', 'Elle transmet la rotation entre l’arbre et le moyeu.'])},
 {'id': 'D8', 'fig': F('circArbre'), 'q': 'Anneau', 'titre': 'Les oreilles', 'enonce': 'Regarde où se trouvent les oreilles percées.', 'qcm': nq('circArbre', ['circAlesage', 'grower', 'eventail']), 'qcms': [fq('arrêter en translation')],
  'reso': etapes(['Oreilles à l’extérieur : anneau pour arbre.', 'Il arrête une pièce en translation sur l’arbre.'])},
 {'id': 'D9', 'fig': F('circAlesage'), 'q': 'Anneau', 'titre': 'Les oreilles (2)', 'enonce': 'Et celui-ci ?', 'qcm': nq('circAlesage', ['circArbre', 'grower', 'rondPlate']),
  'reso': etapes(['Oreilles à l’intérieur : anneau pour alésage.', 'Il se clipse dans une gorge à l’intérieur d’un trou.'])},
 {'id': 'D10', 'fig': F('roulConique'), 'q': 'Roulement', 'titre': 'Quel roulement ?', 'enonce': 'Demi-coupe : les rouleaux ont une forme de cône.', 'qcm': nq('roulConique', ['roulBilles', 'roulCyl', 'butee']),
  'qcms': [{'q': 'Il supporte :', 'cols': 1, 'c': [('de grosses charges radiales et axiales', True), ('seulement des charges axiales', False), ('seulement de faibles charges radiales', False)]}],
  'reso': etapes(['Rouleaux coniques.', 'Fortes charges radiales et axiales ; montés par paire.'])},
 {'id': 'D11', 'fig': F('butee'), 'q': 'Roulement', 'titre': 'Une charge le long de l’axe', 'enonce': 'Les deux rondelles sont perpendiculaires à l’axe vertical.', 'qcm': nq('butee', ['roulBilles', 'roulConique', 'roulCyl']),
  'reso': etapes(['Billes entre deux rondelles perpendiculaires à l’axe : butée à billes.', 'Elle ne supporte que des charges axiales.'])},
 {'id': 'D12', 'fig': F('visD', 'Désignation'), 'q': 'Désignation', 'titre': 'Lire une désignation de vis', 'enonce': 'Décode la désignation.', 'champs': [('diamètre', 8, 'mm', .01), ('longueur', 25, 'mm', .01), ('Rm', 1200, 'MPa', .5)],
  'mini_titre': 'les désignations', 'mini': '<div id="mD12"></div>', 'reso': etapes(['M8 : diamètre 8 mm. 25 : longueur 25 mm.', '12.9 : Rm = 12 × 100 = 1200 MPa.'])},
 {'id': 'D13', 'fig': F('roulD', 'Désignation'), 'q': 'Désignation', 'titre': 'Lire une désignation de roulement', 'enonce': 'Les deux derniers chiffres donnent l’alésage.', 'champs': [('alésage d', 25, 'mm', .01)],
  'reso': etapes(['05 × 5 = 25 mm.', 'Le roulement se monte sur un arbre de Ø25.'])},
 {'id': 'D14', 'fig': F('clavD', 'Désignation'), 'q': 'Désignation', 'titre': 'Lire une désignation de clavette', 'enonce': 'Les trois nombres sont : largeur × hauteur × longueur.', 'champs': [('largeur', 8, 'mm', .01), ('hauteur', 7, 'mm', .01), ('longueur', 25, 'mm', .01)],
  'qcm': {'q': 'Forme A signifie :', 'cols': 2, 'fixe': True, 'c': [('bouts ronds', True), ('bouts droits', False)]},
  'reso': etapes(['8 × 7 × 25 : largeur 8, hauteur 7, longueur 25 mm.', 'Forme A : bouts ronds.'])},
]

TP = {'titre': 'TP — Les composants normalisés', 'sous': 'Reconnais vis, écrous, rondelles, goupilles, clavettes, anneaux et roulements, puis lis leurs désignations.',
      'intro': note('info', 'pour chaque composant, demande-toi aussi : à quoi sert-il ?'), 'missions': MISSIONS, 'anims': {'mD1': D_VIS, 'mD12': D_DESIG}}

JEU_JS = r'''
const I=k=>NRM.compImg(k,140,120,.55);
K.jeu.paires('jeu',{cle:'jeu-d',titre:'Memory des composants',sous:'Jeu de la partie 4',regle:'Associe chaque dessin à son nom. Le moins de coups possible.',
 paires:[[I('visH'),'vis H'],[I('visCHC'),'vis CHC'],[I('visFHC'),'vis FHC'],[I('grower'),'rondelle Grower'],[I('goupElast'),'goupille élastique'],[I('clavA'),'clavette forme A'],[I('circArbre'),'anneau pour arbre'],[I('roulBilles'),'roulement à billes']]});
K.jeu.tri('jeu2',{cle:'jeu-d2',titre:'À quoi ça sert ?',sous:'Tri',regle:'Range chaque composant selon sa fonction. +10 s par erreur.',manches:[
 {titre:'Fonction principale',bacs:['assembler','freiner','positionner','transmettre un couple','arrêter en translation','guider en rotation'],items:[{t:'vis H',b:0},{t:'vis CHC',b:0},{t:'écrou H',b:0},{t:'rondelle Grower',b:1},{t:'écrou autofreiné',b:1},{t:'rondelle éventail',b:1},{t:'goupille cylindrique',b:2},{t:'goupille élastique',b:2},{t:'clavette forme A',b:3},{t:'clavette forme B',b:3},{t:'anneau pour arbre',b:4},{t:'anneau pour alésage',b:4},{t:'roulement à billes',b:5},{t:'butée à billes',b:5}]}]});
K.jeu.duel('jeu3',{cle:'jeu-d3',titre:'Désignations éclair',sous:'Quiz chronométré',regle:'Décode vite. 3 vies.',temps:9,n:12,Q:[
 {q:'Vis H M10-40 : diamètre ?',c:['10 mm','40 mm','4 mm','100 mm'],r:0},
 {q:'Vis H M10-40 : longueur ?',c:['40 mm','10 mm','50 mm','400 mm'],r:0},
 {q:'Classe 8.8 : Rm ?',c:['800 MPa','88 MPa','8 MPa','640 MPa'],r:0},
 {q:'Classe 12.9 : Rm ?',c:['1200 MPa','129 MPa','900 MPa','12 MPa'],r:0},
 {q:'Roulement 6204 : alésage ?',c:['20 mm','4 mm','62 mm','204 mm'],r:0},
 {q:'Roulement 6206 : alésage ?',c:['30 mm','6 mm','26 mm','12 mm'],r:0},
 {q:'Roulement 6008 : alésage ?',c:['40 mm','8 mm','80 mm','60 mm'],r:0},
 {q:'Clavette 10 × 8 × 32 : largeur ?',c:['10 mm','8 mm','32 mm','80 mm'],r:0},
 {q:'Vis FHC : la tête est',c:['fraisée (conique)','hexagonale','cylindrique','absente'],r:0},
 {q:'CHC signifie',c:['cylindrique hexagonale creuse','carrée à haute charge','conique hexagonale creuse','cylindrique à huit côtés'],r:0},
 {q:'Anneau pour alésage : oreilles',c:['à l’intérieur','à l’extérieur','absentes','en haut'],r:0},
 {q:'Charge le long de l’axe seulement :',c:['butée à billes','rouleaux cylindriques','aiguilles','goupille'],r:0}]});
'''
JEU = {'titre': 'Memory des composants', 'sous': 'Reconnais les composants, range-les par fonction, puis décode leurs désignations à toute vitesse.', 'chips': ['Memory', 'Tri par fonction', 'Désignations éclair'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">À quoi ça sert ?</h2><div class="scene" id="jeu2"></div><h2 style="margin:26px 0 12px;font-size:22px">Désignations éclair</h2><div class="scene" id="jeu3"></div>', 'js': JEU_JS}

def im(k): return "'+NRM.compImg('%s',150,120,.55)" % k
EVAL = {'titre': 'Évaluation — Composants normalisés', 'sous': '14 questions, note sur 20.', 'texte': 'Visserie, freinage, goupilles, clavettes, anneaux élastiques, roulements, désignations.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {q:'Quel composant ?''' + im('visCHC') + ''',c:['vis CHC','vis H','vis FHC','goupille'],r:0},
 {q:'Quel composant ?''' + im('grower') + ''',c:['rondelle Grower','rondelle plate','anneau élastique','écrou'],r:0},
 {q:'Quel composant ?''' + im('clavA') + ''',c:['clavette forme A','clavette forme B','goupille cylindrique','vis sans tête'],r:0},
 {q:'Quel composant ?''' + im('roulBilles') + ''',c:['roulement à billes','butée à billes','roulement à rouleaux coniques','roulement à aiguilles'],r:0},
 {q:'Une vis FHC a une tête :',c:['fraisée (conique)','hexagonale','cylindrique','carrée'],r:0},
 {q:'Pour empêcher un écrou de se desserrer, on utilise :',c:['un écrou autofreiné','une goupille élastique','une clavette','une butée'],r:0},
 {q:'Une clavette sert à :',c:['transmettre un couple entre arbre et moyeu','freiner un écrou','guider en rotation','mesurer un diamètre'],r:0},
 {q:'Un anneau élastique sert à :',c:['arrêter une pièce en translation','transmettre un couple','freiner une vis','guider une translation'],r:0},
 {q:'Quel roulement supporte uniquement des charges axiales ?',c:['la butée à billes','le roulement à billes','les rouleaux cylindriques','les aiguilles'],r:0},
 {q:'Les rouleaux coniques sont montés :',c:['par paire','seuls','sans bague','dans une clavette'],r:0},
 {type:'num',q:'Vis H M12-60 – 8.8 : longueur (mm) ?',r:60,rs:'60',u:'mm',tol:.01},
 {type:'num',q:'Classe de qualité 10.9 : Rm (MPa) ?',r:1000,rs:'1000',u:'MPa',tol:.5},
 {type:'num',q:'Roulement 6207 : alésage (mm) ?',r:35,rs:'35',u:'mm',tol:.01},
 {type:'num',q:'Clavette forme B 6 × 6 × 20 : longueur (mm) ?',r:20,rs:'20',u:'mm',tol:.01}]'''}

HERO = r'''(c,T)=>{ const D=K.D, N=NRM; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#7c2d12'); g.addColorStop(1,'#ea580c'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.95)'; D.boite(c,40,40,560,320,22); c.fill(); const ks=['visH','visCHC','ecrouH','grower','goupElast','clavA','circArbre','roulBilles','roulConique'], k=ks[Math.floor(T/2)%ks.length], roul=k.startsWith('roul'); N.comp(c,k,320,roul?260:190,1.05); N.t(c,N.COMP[k].split(' (')[0],320,330,{s:20,w:900,c:'#9a3412'}); }'''

S = {'court': 'Partie 4 · Composants', 'titre': 'Partie 4 — Composants normalisés', 'couleurs': ('#ea580c', '#9a3412', '#ffedd5'),
 'sous': 'Vis H, CHC, FHC, rondelles, goupilles, clavettes, anneaux élastiques, roulements : les pièces du commerce que l’on retrouve dans tous les mécanismes.',
 'chips': ['6 parties de cours', '20 composants dessinés', '14 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
