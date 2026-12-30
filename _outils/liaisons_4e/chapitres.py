"""Séquence « Les liaisons mécaniques » en 3 chapitres.
Les contenus d'origine (seq_a … seq_f) restent la source : ici on les regroupe, on les condense et on ajoute
énigmes, simulateurs, exercices vérifiés et étapes de TP."""
import copy, importlib, json
from gen import note, fbloc, etapes, onglets, enigme, enigme_fin, exos, fr
M = {k: importlib.import_module('seq_' + k) for k in 'abcdef'}
SRC = {k: M[k].S for k in 'abcdef'}
A, B, C, D, E, F = (SRC[k]['cours']['anims'] for k in 'abcdef')
SEC = {(k, s['id']): s for k in 'abcdef' for s in SRC[k]['cours']['sections']}

def tableau(tete, lignes):
    return '<div style="overflow-x:auto"><table class="t"><tr>' + ''.join(f'<th>{x}</th>' for x in tete) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in l) + '</tr>' for l in lignes) + '</table></div>'

FIGS = { # figures ajoutées aux deux missions qui n'en avaient pas
 ('e', 'E13', 0): (r'''{W:960,H:430,phases:[{t:""}],draw(c,ph,p,T){ K.D.fond(c,'#ffffff','#f8fafc'); LIA.portail(c,T,500,250,1.05,{}); }}''', 0, 'Le moteur tourne, le portail se déplace en ligne droite'),
 ('e', 'E14', 0): (r'''{W:960,H:430,phases:[{t:""}],draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); LIA.roue(c,250,205,15,T*1.6,'#ea580c',9); D.moment(c,250,205,92,-2.4,-.8,'#ea580c',3.5,''); D.pastille(c,'Z1 = 15 dents · 1000 tr/min',250,350,'#ea580c',{s:15}); c.setLineDash([9,8]); c.strokeStyle='#2563eb'; c.lineWidth=3; c.beginPath(); c.arc(480,205,160,0,7); c.stroke(); c.setLineDash([]); D.t(c,'Z2 = ?',480,195,{s:34,c:'#2563eb',w:900}); D.t(c,'250 tr/min',480,238,{s:18,c:'#2563eb',w:800}); }}''', 0, 'La roue menée doit tourner plus lentement'),
}

def missions(plan):
    """plan : [(titre étape, sous-titre, source, [ids ou (id, rang)])] ; numérote M1, M2… et règle les doublons d'identifiants."""
    out, anims, n = [], {}, 0
    for i, (titre, sous, k, ids) in enumerate(plan):
        src = SRC[k]['tp']; prem = True
        for ident in ids:
            rang = 0
            if isinstance(ident, tuple): ident, rang = ident
            if ident == 'DEFI':
                import ateliers; m = copy.deepcopy(ateliers.mission(k))
            else:
                m = copy.deepcopy([x for x in src['missions'] if x['id'] == ident][rang])
            n += 1; m['id'] = f'M{n}'
            m['q'] = f'{n} · {m["q"]}'
            if m.get('atelier'): m['schema'] = f'<div class="atelier" id="at_M{n}"></div>'
            if prem: m['etape'] = (i + 1, titre, sous); prem = False
            if not m.get('fig') and not m.get('schema'): m['fig'] = FIGS[(k, ident, rang)]
            for aid, code in src.get('anims', {}).items():
                if f'id="{aid}"' in (m.get('mini') or ''): anims[aid] = code
            out.append(m)
    return out, anims

def questions(plan):
    """plan : [(source, [indices])] → expression JavaScript qui prend les bonnes questions dans les listes d'origine."""
    return '[].concat(' + ','.join(f'(L=>{json.dumps(ix)}.map(i=>L[i]))({SRC[k]["eval"]["Q"]})' for k, ix in plan) + ')'

def jeux(liste):
    """liste : [(source, 'jeu'|'jeu2', titre, texte)] ; le script d'origine contient les deux appels, on les sépare."""
    import re
    bt = ''.join(f'<button type="button"><b>{t}</b>{d}</button>' for _, _, t, d in liste)
    zones = ''.join(f'<div class="jx"><div class="scene" id="jx{i}"></div></div>' for i in range(len(liste)))
    fn = []
    for i, (k, h, _, _) in enumerate(liste):
        js = SRC[k]['jeu']['js']; p = re.search(r"\nARC\.\w+\('jeu2'", js).start()
        q = js.index("\nARC."); tete = js[:q]
        part = js[q:p] if h == 'jeu' else js[p:]
        part = re.sub(r'Jeu de la partie \d', 'Jeu', part)
        fn.append('()=>{' + tete + part.replace(f"('{h}'", f"('jx{i}'", 1).replace("sous:'Bonus'", "sous:'Jeu'") + '\n}')
    return f'<div class="jxb">{bt}</div>{zones}', 'K.choixJeu([' + ',\n'.join(fn) + ']);'

# =====================================================================================================
# CHAPITRE 1 — Mouvements et liaisons
# =====================================================================================================
SIM_LABO = r'''(()=>{ const KS=['enc','piv','glis','hel','pg','rot','ap','cp','sc','sp'], N=k=>LIA.LIAISONS[k].nom.replace(' (sphérique)',''), D=K.D;
 const PER=[[0,1,2],[1,0,2],[2,1,0],[0,2,1],[1,2,0],[2,0,1]], AX=['x','y','z'];
 const chercher=v=>{ const m=v.m; const cand=KS.filter(k=>k!=='hel'&&k!=='pg').concat(v.lies[0]?['hel']:['pg']); for(const k of cand){ const M=LIA.LIAISONS[k].m; for(const p of PER){ if(p.every((a,i)=>!!m[a]===!!M[i]&&!!m[a+3]===!!M[i+3])) return {k,p}; } } return null; };
 const nb=v=>{ const s=v.m.reduce((a,b)=>a+(b?1:0),0); return v.lies[0]&&chercher(v)&&chercher(v).k==='hel'?1:s; };
 K.simu('simLabo',{W:960,H:430,
  init(v){ v.l=1; v.m=LIA.LIAISONS.piv.m.slice(); v.lies=[0]; v.vus=new Set(['piv']); },
  ctrl:[{k:'l',lab:'Choisis une liaison…',opts:KS.map(N)},{k:'m',lab:'… ou choisis les mouvements possibles',bits:['Tx','Ty','Tz','Rx','Ry','Rz']},{k:'lies',lab:'Rotation et translation',bits:['liées (comme une vis)']}],
  change(v,k){ if(k==='l'){ v.m=LIA.LIAISONS[KS[v.l]].m.slice(); v.lies=[KS[v.l]==='hel'?1:0]; } else { const r=chercher(v); v.l=r?KS.indexOf(r.k):-1; } if(v.l>=0) v.vus.add(KS[v.l]); },
  defis:[['une liaison qui ne laisse que 3 rotations',v=>v.l===5],['une liaison à 4 degrés de liberté',v=>v.l===7||v.l===8],['la liaison où tourner fait avancer',v=>v.l===3],['voir les dix liaisons',v=>v.vus.size===10]],
  draw(c,v,T,dt,msg){ D.fond(c,'#ffffff','#eff6ff'); const r=chercher(v), n=nb(v);
   if(r){ c.save(); LIA.demo(c,r.k,T,270,225,.86); c.restore(); } else { D.t(c,'Aucune liaison usuelle',270,200,{s:22,c:'#94a3b8',w:900}); D.t(c,'n’autorise exactement ces mouvements',270,232,{s:16,c:'#94a3b8',w:700}); }
   D.carte(c,560,24,370,56,'#0f4c81',{f:'#0f4c81'}); D.t(c,r?N(r.k):'?',745,53,{s:23,c:'#fff',w:900});
   D.carte(c,560,96,370,140,'#cbd5e1',{f:'#fff'}); if(r) LIA.sym(c,r.k,r.k==='glis'?710:745,170,1.05,r.k==='glis'?{bout:110}:{});
   LIA.tableau(c,582,254,v.m.map(x=>x?1:0),{w:55});
   D.carte(c,560,350,370,54,'#16a34a',{f:'#f0fdf4',actif:true}); D.t(c,n+' degré'+(n>1?'s':'')+' de liberté',745,378,{s:20,c:'#166534',w:900});
   if(!r) msg('Avec ces mouvements, ce n’est pas une des dix liaisons usuelles. Change un mouvement.',false);
   else { const axe=['piv','glis','hel','pg','sc'].includes(r.k)&&r.p[0]!==0?' Ici, son axe est '+AX[r.p[0]]+' ; le dessin le montre suivant x.':''; msg(N(r.k).charAt(0).toUpperCase()+N(r.k).slice(1)+' : '+LIA.LIAISONS[r.k].ex+'.'+axe,true); } }}); })();'''

m1, an1 = missions([
 ('Repérer un mouvement', 'Translation ou rotation, et autour de quel axe', 'a', ['A1', 'A2', 'A11', 'A13']),
 ('Compter les degrés de liberté', 'Un objet réel, un tableau, un nombre', 'a', ['A3', 'A4', 'A5', 'A6', 'A7', 'A8', 'A10', 'A14', 'A16', 'DEFI']),
 ('Reconnaître la liaison sur un objet', 'Dix mécanismes à nommer', 'b', ['B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9', 'B10']),
 ('Lire les symboles', 'Du dessin normalisé au nom de la liaison', 'b', ['B11', 'B12', 'B13', 'B14', 'B16', 'B19', 'B21', 'DEFI']),
])
jh1, jj1 = jeux([('b', 'jeu', 'Snake des symboles', 'Mange le bon symbole.'), ('a', 'jeu', 'Liaison Ninja', 'Tranche les bons objets.'), ('b', 'jeu2', 'Symbole Ninja', 'Tranche les bonnes liaisons.'), ('a', 'jeu2', 'Runner des mouvements', 'Cours sous le bon panneau.')])

CH1 = {
 'court': 'Chapitre 1', 'jx': 'arc-b,arc-a', 'titre': 'Chapitre 1 — Mouvements et liaisons', 'couleurs': ('#1d4ed8', '#1e3a8a', '#dbeafe'), 'hero_anim': SRC['b']['hero_anim'],
 'theme': 'Six mouvements, degrés de liberté, dix liaisons et leurs symboles',
 'sous': 'Une porte tourne, un tiroir glisse, une bille va partout. Tout dépend du contact entre les pièces.',
 'chips': ['3 séances', '10 liaisons animées', '1 laboratoire interactif'],
 'cours': {
  'sections': [
   {'id': 'enigme', 'court': 'L’énigme', 'titre': 'L’énigme', 'html': enigme('l1', 'Un écrou tourne sur une vis, et il avance en même temps. Combien de mouvements indépendants a-t-il ?', 'Tu peux essayer avec un bouchon de bouteille.', ['Aucun', '1 seul', '2', '6'])},
   {'id': 'six', 'court': 'Les 6 mouvements', 'titre': 'Les six mouvements d’un objet', 'chapo': 'Trois axes, deux façons de bouger : glisser ou tourner.',
    'html': '<div id="anA1"></div>' + etapes(['<b>Translation</b> : l’objet glisse le long d’un axe. Tx, Ty, Tz.', '<b>Rotation</b> : l’objet tourne autour d’un axe. Rx, Ry, Rz.'])},
   {'id': 'ddl', 'court': 'Contact et liberté', 'titre': 'Un contact supprime des mouvements', 'chapo': 'Une liaison, c’est un contact entre deux pièces qui supprime des mouvements.',
    'html': onglets([('Le cube posé', '<div id="anA2"></div>'), ('Le tableau du tiroir', '<div id="anA3"></div>' + note('info', '1 = mouvement possible, 0 = mouvement impossible.')), ('Comparer des objets', '<div id="anA4"></div>'), ('Par rapport à quoi ?', '<div id="anA5"></div>' + note('piege', 'on étudie toujours deux pièces : « pédale / manivelle », la pédale par rapport à la manivelle.'))]) + fbloc('Degrés de liberté = nombre de mouvements indépendants possibles, de 0 à 6', 'À retenir')},
   {'id': 'dix', 'court': 'Les dix liaisons', 'titre': 'Les dix liaisons usuelles', 'chapo': 'Plus le contact est petit, plus il reste de mouvements.',
    'html': onglets([('0 ou 1 mouvement', '<div id="anB1"></div>' + note('astuce', 'pivot = tourner, glissière = glisser, hélicoïdale = visser.')), ('2 ou 3 mouvements', '<div id="anB2"></div>'), ('4 ou 5 mouvements', '<div id="anB3"></div>'), ('Lire un symbole', SEC[('b', 'symbole')]['html']), ('Méthode', SEC[('b', 'methode')]['html'])])},
   {'id': 'labo', 'court': 'Le laboratoire', 'titre': 'Le laboratoire des liaisons', 'chapo': 'Change les mouvements et regarde quelle liaison apparaît.', 'html': '<div id="simLabo"></div>'},
   {'id': 'recap', 'court': 'Le tableau complet', 'titre': 'Les dix liaisons en un coup d’œil', 'html': SEC[('b', 'recap')]['html']},
   {'id': 'exos', 'court': 'Exercices', 'titre': 'À toi de jouer', 'chapo': 'Réponds, la correction arrive tout de suite.', 'html': exos([
     dict(q='La vitre d’une voiture monte et descend dans ses rails. Combien de degrés de liberté ?', n=1, x='Une seule translation : c’est une glissière.', aide='Teste les six mouvements un par un.'),
     dict(q='Le guidon d’une trottinette tourne dans le cadre, sans monter ni descendre. Quelle liaison ?', c=['pivot', 'pivot glissant', 'glissière', 'rotule'], x='Une seule rotation, aucune translation.'),
     dict(q='Un palet de hockey reste à plat sur la glace. Combien de degrés de liberté ?', n=3, x='Il glisse dans deux directions et pivote à plat : appui plan.', aide='Il ne décolle pas et ne bascule pas.'),
     dict(q='L’assise d’un tabouret à vis monte quand on la tourne. Quelle liaison ?', c=['hélicoïdale', 'pivot glissant', 'pivot', 'glissière'], x='Tourner fait monter : les deux mouvements sont liés.'),
     dict(q='Tx et Rx sont possibles et indépendants. Quelle liaison ?', c=['pivot glissant', 'hélicoïdale', 'appui plan', 'pivot'], x='Elle glisse et tourne librement : 2 degrés de liberté.'),
     dict(q='Une rotule laisse 3 mouvements. Combien en supprime-t-elle ?', n=3, x='6 − 3 = 3 : elle bloque les trois translations.', aide='Un objet libre a 6 mouvements.')])},
   {'id': 'reponse', 'court': 'Réponse à l’énigme', 'titre': 'Retour sur l’énigme', 'html': enigme_fin('Un seul mouvement indépendant. L’écrou tourne et avance, mais on ne peut pas faire l’un sans l’autre : c’est la liaison hélicoïdale, 1 degré de liberté.', 1)},
  ],
  'objectifs': '<ul><li>Nommer les six mouvements d’un objet.</li><li>Compter les degrés de liberté entre deux pièces.</li><li>Reconnaître les dix liaisons et leur symbole.</li></ul>',
  'competences': '<ul><li>Décrire le fonctionnement d’un objet technique.</li><li>Lire une représentation normalisée.</li><li>Associer un modèle à un objet réel.</li></ul>',
  'questions': '<p>Chapitre 1 sur 3. Cours, puis TP en quatre étapes.</p>',
  'trace': '''<ul><li>Un objet libre a 6 mouvements : 3 translations (Tx, Ty, Tz) et 3 rotations (Rx, Ry, Rz).</li>
<li>Une liaison est un contact entre deux pièces qui supprime des mouvements.</li>
<li>Degrés de liberté : nombre de mouvements indépendants qui restent possibles.</li>
<li>Encastrement : 0. Pivot, glissière, hélicoïdale : 1. Pivot glissant : 2. Rotule, appui plan : 3. Cylindre-plan, sphère-cylindre : 4. Sphère-plan : 5.</li>
<li>Dans un symbole, chaque couleur représente une pièce.</li></ul><div id="trF"></div>''',
  'anims': {'anA1': A['anA1'], 'anA2': A['anA2'], 'anA3': A['anA3'], 'anA4': A['anA4'], 'anA5': A['anA5'], **B},
  'js': SIM_LABO + f'\nK.fig("trF",{M["b"].B_TOUS},0,{{leg:"Les dix symboles à recopier"}});'},
 'tp': {'titre': 'TP — Mouvements et liaisons', 'sous': 'Quatre étapes : repérer un mouvement, compter les degrés de liberté, nommer la liaison, lire son symbole.', 'missions': m1, 'anims': an1},
 'jeu': {'titre': 'Quatre jeux de liaisons', 'sous': 'Choisis ton jeu. Chaque record est enregistré.', 'chips': ['4 jeux', 'Records enregistrés'], 'html': jh1, 'js': jj1},
 'eval': {'titre': 'Évaluation — Mouvements et liaisons', 'sous': '20 questions, note sur 20.', 'texte': 'Mouvements, degrés de liberté, liaisons et symboles.', 'duree': 1500, 'chips': ['25 minutes', 'Note sur 20'],
          'Q': questions([('a', [1, 2, 3, 4, 5, 6, 7, 10]), ('b', [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12])])},
}

# =====================================================================================================
# CHAPITRE 2 — Du mécanisme au schéma, du schéma à la pièce
# =====================================================================================================
SIM_SCHEMA = r'''(()=>{ const D=K.D, A='#2563eb', B='#ea580c', C='#16a34a', P='#9333ea';
 const ME=[{n:'Étau',cl:[['corps',A],['mors',B],['vis',C]],li:[[0,1,'glissière'],[1,2,'pivot'],[0,2,'hélicoïdale']],w:3},{n:'Ciseaux',cl:[['lame 1',A],['lame 2',B]],li:[[0,1,'pivot']]},{n:'Moteur',cl:[['bâti',A],['manivelle',B],['bielle',C],['piston',P]],li:[[0,1,'pivot'],[1,2,'pivot'],[2,3,'pivot'],[3,0,'glissière']]}];
 const reel=(c,m,T)=>{ if(m===0) LIA.etau(c,T,24,130,.86,'couleur'); if(m===1) LIA.ciseaux(c,T,270,215,1.05); if(m===2) LIA.bm(c,T,130,215,.98); };
 const schema=(c,m,T)=>{ if(m===0) LIA.schemaEtau(c,T,60,105,1.02); if(m===1) LIA.ciseaux(c,T,270,215,1.05,'schema'); if(m===2) LIA.bm(c,T,130,215,.98,'schema'); };
 const TX=['L’objet réel : beaucoup de détails, difficile à étudier.','Une couleur par classe : les pièces qui bougent ensemble.','Le graphe : un cercle par classe, un trait par liaison.','Le schéma : chaque liaison est remplacée par son symbole.'];
 K.simu('simSchema',{W:960,H:430,init(v){ v.a=0; v.vus=new Set(); },
  ctrl:[{k:'m',lab:'Mécanisme',opts:ME.map(x=>x.n)},{k:'e',lab:'Étape de la méthode',opts:['1. Observer','2. Colorier','3. Graphe','4. Schéma']}],
  defis:[['suivre les 4 étapes sur l’étau',v=>[0,1,2,3].every(e=>v.vus.has('0'+e))],['afficher les trois schémas',v=>[0,1,2].every(m=>v.vus.has(m+'3'))]],
  draw(c,v,T,dt,msg){ D.fond(c,'#ffffff','#ecfeff'); v.vus.add(''+v.m+v.e); const M=ME[v.m]; v.a+=((v.e>=3?1:0)-v.a)*Math.min(1,dt*5+(dt?0:1));
   c.save(); c.globalAlpha=1-.86*v.a; reel(c,v.m,T); c.restore(); if(v.e===0){ c.save(); c.globalCompositeOperation='saturation'; c.fillStyle='#808080'; c.fillRect(0,0,590,430); c.restore(); }
   if(v.a>.02){ c.save(); c.globalAlpha=v.a; schema(c,v.m,T); c.restore(); }
   D.carte(c,600,24,336,382,'#cbd5e1',{f:'#fff'});
   if(v.e===0){ D.t(c,'Que vois-tu bouger ?',768,205,{s:20,c:'#475569',w:850}); D.t(c,'Compte les groupes de pièces',768,236,{s:15,c:'#64748b',w:700}); }
   if(v.e===1){ D.t(c,M.cl.length+' classes d’équivalence',768,60,{s:19,c:'#155e75',w:900}); M.cl.forEach(([n,col],i)=>{ const y=92+i*70; D.carte(c,630,y,276,54,col,{f:LIA.shade(col,.85)}); c.fillStyle=col; c.beginPath(); c.arc(660,y+27,12,0,7); c.fill(); D.t(c,n,690,y+28,{s:17,c:LIA.shade(col,-.35),w:900,a:'left'}); }); }
   if(v.e>=2){ const n=M.cl.length, pos=n===2?[[768,110],[768,320]]:n===3?[[768,95],[670,310],[866,310]]:[[768,80],[872,215],[768,350],[664,215]]; LIA.graphe(c,M.cl.map(([t,col],i)=>({x:pos[i][0],y:pos[i][1],col,t,s:12})),M.li,{r:42}); }
   msg(M.n+' — '+TX[v.e]); }}); })();'''

m2, an2 = missions([
 ('L’étau, du réel au schéma', 'Classes, liaisons, graphe, schéma', 'c', ['C1', 'C2', 'C3', 'C4', 'C5', 'C6', 'C7']),
 ('D’autres mécanismes', 'Ciseaux, moteur, lampe', 'c', ['C8', 'C9', 'C10', 'C15', 'C12', 'C18', 'C19', 'DEFI']),
 ('Fabriquer la liaison', 'Vis, soudure, roulements, glissières', 'd', ['D1', 'D2', 'D4', 'D5', 'D7', 'D8', 'D9', 'D10', 'D21', 'D17']),
 ('Calculer avec le pas', 'Distance = nombre de tours × pas', 'd', ['D11', 'D12', 'D13', 'DEFI']),
])
jh2, jj2 = jeux([('c', 'jeu', 'La tour cinématique', 'Empile les bonnes réponses.'), ('d', 'jeu', 'Flappy Vis', 'Vole vers la bonne solution.'), ('d', 'jeu2', 'La tour du pas', 'Calcul rapide.'), ('c', 'jeu2', 'Flappy vrai ou faux', 'Vole vers le vrai.')])

CH2 = {
 'court': 'Chapitre 2', 'jx': 'arc-c,arc-d', 'titre': 'Chapitre 2 — Du mécanisme au schéma', 'couleurs': ('#0e7490', '#155e75', '#cffafe'), 'hero_anim': SRC['c']['hero_anim'],
 'theme': 'Classes d’équivalence, graphe, schéma cinématique, solutions technologiques',
 'sous': 'Simplifier un mécanisme pour le comprendre, puis choisir les pièces qui le réalisent.',
 'chips': ['3 séances', '3 mécanismes à schématiser', 'Vis, roulements, glissières'],
 'cours': {
  'sections': [
   {'id': 'enigme', 'court': 'L’énigme', 'titre': 'L’énigme', 'html': enigme('l2', 'Un étau compte une dizaine de pièces : corps, mors, vis, poignée, plaques, vis de fixation… Combien de groupes différents dans son schéma ?', 'Pense à ce qui bouge ensemble.', ['3', '6', '10'])},
   {'id': 'etau', 'court': 'La méthode sur l’étau', 'titre': 'La méthode, sur un étau', 'chapo': 'Colorier, relier, dessiner : trois étapes, toujours les mêmes.',
    'html': onglets([('1. Colorier les classes', '<div id="anC1"></div>' + fbloc('Classe d’équivalence = pièces sans mouvement entre elles', 'Définition') + note('astuce', 'une vis serrée fait partie de la classe des pièces qu’elle serre.')), ('2. Tracer le graphe', '<div id="anC2"></div>'), ('3. Dessiner le schéma', '<div id="anC3"></div>')])},
   {'id': 'simu', 'court': 'Simulateur', 'titre': 'Du réel au schéma, étape par étape', 'chapo': 'Choisis un mécanisme, puis avance dans la méthode.', 'html': '<div id="simSchema"></div>'},
   {'id': 'exemples', 'court': 'Deux exemples', 'titre': 'Deux exemples à connaître', 'html': onglets([('Les ciseaux', '<div id="anC4"></div>' + note('piege', 'vu suivant son axe, le pivot devient un petit cercle.')), ('Bielle-manivelle', '<div id="anC5"></div>')])},
   {'id': 'solutions', 'court': 'Fabriquer une liaison', 'titre': 'Du symbole à la vraie pièce', 'chapo': 'Un même symbole peut se fabriquer de plusieurs façons.',
    'html': onglets([('Encastrement', SEC[('d', 'enc')]['html']), ('Pivot', SEC[('d', 'piv')]['html']), ('Glissière', SEC[('d', 'glis')]['html']), ('Hélicoïdale', SEC[('d', 'hel')]['html'])])},
   {'id': 'choix', 'court': 'Le tableau des solutions', 'titre': 'Quelle solution pour quelle liaison ?', 'html': SEC[('d', 'choix')]['html']},
   {'id': 'exos', 'court': 'Exercices', 'titre': 'À toi de jouer', 'chapo': 'Réponds, la correction arrive tout de suite.', 'html': exos([
     dict(q='Une poignée est vissée sur un tiroir. Poignée, vis et tiroir forment combien de classes ?', n=1, x='Aucun mouvement entre elles : une seule classe.', aide='Bougent-elles ensemble ?'),
     dict(q='Un graphe compte 4 cercles et 4 traits. Combien de liaisons ?', n=4, x='Un trait = une liaison. Les cercles sont les classes.', aide='Que représente un trait ?'),
     dict(q='Dans un schéma cinématique, on voit 3 couleurs. Qu’est-ce que cela veut dire ?', c=['3 classes d’équivalence', '3 liaisons', '3 matériaux', '3 vis'], x='Une couleur par classe.'),
     dict(q='On doit démonter un capot chaque semaine. Quel assemblage choisir ?', c=['des vis', 'une soudure', 'de la colle', 'des rivets'], x='Les vis se démontent sans rien casser.'),
     dict(q='Le pas de la vis est 2 mm. On fait 15 tours. De combien avance l’écrou ?', n=30, u='mm', x='d = n × pas = 15 × 2 = 30 mm.', aide='Distance = nombre de tours × pas.'),
     dict(q='Le pas est 1,5 mm. Combien de tours pour avancer de 12 mm ?', n=8, u='tours', x='n = d ÷ pas = 12 ÷ 1,5 = 8 tours.', aide='Combien de fois 1,5 dans 12 ?')])},
   {'id': 'reponse', 'court': 'Réponse à l’énigme', 'titre': 'Retour sur l’énigme', 'html': enigme_fin('Trois groupes seulement : le corps, le mors mobile et la vis avec sa poignée. Toutes les autres pièces sont fixées à l’un des trois.', 0)},
  ],
  'objectifs': '<ul><li>Trouver les classes d’équivalence d’un mécanisme.</li><li>Construire un graphe et lire un schéma cinématique.</li><li>Associer une liaison à une solution technologique.</li></ul>',
  'competences': '<ul><li>Décrire l’organisation d’un objet technique par un schéma.</li><li>Choisir une solution technique et la justifier.</li></ul>',
  'questions': '<p>Chapitre 2 sur 3. Cours, puis TP en quatre étapes.</p>',
  'trace': '''<ul><li>Une classe d’équivalence regroupe les pièces sans mouvement entre elles.</li>
<li>Graphe des liaisons : un cercle par classe, un trait par liaison.</li>
<li>Schéma cinématique : chaque liaison est remplacée par son symbole, une couleur par classe.</li>
<li>Encastrement : vis, goupille (démontables) ; soudure, colle, rivet (non démontables).</li>
<li>Pivot : coussinet ou roulements, plus un épaulement et un circlip. Glissière : queue d’aronde, rail et patin.</li>
<li>Vis-écrou : d = n × pas.</li></ul><div id="trF"></div>''',
  'anims': {**{k: v for k, v in C.items() if k != 'anC6'}, **D},
  'js': SIM_SCHEMA + r'''
K.fig("trF",{W:960,H:330,phases:[{t:''}],draw(c){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); LIA.graphe(c,[{x:210,y:70,col:'#2563eb',t:'corps',s:13},{x:90,y:250,col:'#ea580c',t:'mors',s:13},{x:330,y:250,col:'#16a34a',t:'vis',s:13}],[[0,1,'glissière'],[1,2,'pivot'],[0,2,'hélicoïdale']],{r:40}); LIA.schemaEtau(c,0,450,60,1,{fixe:true}); }},0,{leg:"Le graphe et le schéma de l’étau, à recopier"});'''},
 'tp': {'titre': 'TP — Du mécanisme au schéma', 'sous': 'Quatre étapes : l’étau, trois autres mécanismes, les vraies pièces, puis les calculs de pas.', 'missions': m2, 'anims': an2},
 'jeu': {'titre': 'Quatre jeux de mécanicien', 'sous': 'Choisis ton jeu. Chaque record est enregistré.', 'chips': ['4 jeux', 'Records enregistrés'], 'html': jh2, 'js': jj2},
 'eval': {'titre': 'Évaluation — Du mécanisme au schéma', 'sous': '20 questions, note sur 20.', 'texte': 'Classes, graphe, schéma cinématique, solutions technologiques et pas de vis.', 'duree': 1500, 'chips': ['25 minutes', 'Calculatrice autorisée', 'Note sur 20'],
          'Q': questions([('c', [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]), ('d', [0, 1, 2, 3, 5, 6, 7, 8, 10, 11])])},
}

# =====================================================================================================
# CHAPITRE 3 — Transmettre, transformer, analyser
# =====================================================================================================
SIM_BANC = r'''(()=>{ const D=K.D, nf=(x,d=0)=>Number(x).toLocaleString('fr-FR',{maximumFractionDigits:d,minimumFractionDigits:d}), A='#2563eb', B='#ea580c', G='#16a34a', V='#9333ea';
 const est=(...l)=>v=>l.includes(v.m);
 const calc=v=>v.m===0?v.n*v.Z1/v.Z2:v.m===1?v.n*v.D1/v.D2:v.m===2?v.t*Math.PI*v.D:v.m===3?v.t*v.pas:2*v.R;
 K.simu('simBanc',{W:960,H:430,init(v){ v.a=0; v.q=0; },
  ctrl:[{k:'m',lab:'Mécanisme',opts:['Engrenages','Poulies','Pignon-crémaillère','Vis-écrou','Bielle-manivelle']},
   {k:'n',lab:'Vitesse d’entrée',min:100,max:1500,pas:100,val:900,f:x=>nf(x)+' tr/min',si:est(0,1)},
   {k:'Z1',lab:'Roue menante Z1',min:10,max:40,pas:2,val:12,f:x=>x+' dents',si:est(0)},{k:'Z2',lab:'Roue menée Z2',min:10,max:40,pas:2,val:24,f:x=>x+' dents',si:est(0)},
   {k:'D1',lab:'Poulie menante D1',min:40,max:120,pas:10,val:40,f:x=>x+' mm',si:est(1)},{k:'D2',lab:'Poulie menée D2',min:40,max:160,pas:10,val:120,f:x=>x+' mm',si:est(1)},
   {k:'D',lab:'Diamètre du pignon',min:20,max:60,pas:5,val:20,f:x=>x+' mm',si:est(2)},{k:'pas',lab:'Pas de la vis',min:1,max:5,pas:.5,val:2,f:x=>nf(x,1)+' mm',si:est(3)},
   {k:'t',lab:'Nombre de tours',min:1,max:20,pas:1,val:5,f:x=>x+(x>1?' tours':' tour'),si:est(2,3)},{k:'R',lab:'Manivelle R',min:20,max:60,pas:5,val:35,f:x=>x+' mm',si:est(4)}],
  change(v,k){ v.q=0; },
  defis:[['engrenages : sortie à 300 tr/min',v=>v.m===0&&Math.abs(calc(v)-300)<.6],['poulies : sortie plus rapide que l’entrée',v=>v.m===1&&v.D1>v.D2],['vis-écrou : avance de 45 mm',v=>v.m===3&&Math.abs(calc(v)-45)<.01],['bielle-manivelle : course de 90 mm',v=>v.m===4&&v.R===45]],
  draw(c,v,T,dt,msg){ D.fond(c,'#ffffff','#f0fdf4'); v.a+=dt; v.q=Math.min(1,v.q+dt/3); const s=calc(v);
   const res=(l1,l2,l3)=>{ D.carte(c,630,60,300,300,'#15803d',{f:'#fff'}); D.t(c,l1,780,104,{s:16,c:'#475569',w:800}); D.t(c,l2,780,196,{s:l2.length>10?30:40,c:'#15803d',w:900}); D.t(c,l3,780,290,{s:17,c:'#0f172a',w:800}); };
   if(v.m===0){ const m=Math.min(9,385/(v.Z1+v.Z2)), w=.4+v.n/900; const a1=v.a*w, r1=m*v.Z1/2, r2=m*v.Z2/2, x1=310-(r1+r2)/2, x2=x1+r1+r2; LIA.roue(c,x1,200,v.Z1,a1,B,m); LIA.roue(c,x2,200,v.Z2,-a1*v.Z1/v.Z2+Math.PI+Math.PI/v.Z2,A,m); D.moment(c,x1,200,r1+20,-2.4,-.8,B,3.5,''); D.moment(c,x2,200,r2+20,-.8,-2.4,A,3.5,''); D.pastille(c,'menante',x1,400,B,{s:14}); D.pastille(c,'menée',x2,400,A,{s:14}); res('n2 = n1 × Z1 ÷ Z2',nf(s)+' tr/min',nf(v.n)+' × '+v.Z1+' ÷ '+v.Z2); msg('Engrenages : sens inverse. La sortie est '+(s<v.n?'plus lente que':s>v.n?'plus rapide que':'à la même vitesse que')+' l’entrée.'); }
   if(v.m===1){ LIA.meca(c,'poulies',v.a,310,205,1,{r1:v.D1*.6,r2:v.D2*.6,w:.6+v.n/700,noms:false}); D.pastille(c,'menante',170,400,B,{s:14}); D.pastille(c,'menée',450,400,A,{s:14}); res('n2 = n1 × D1 ÷ D2',nf(s)+' tr/min',nf(v.n)+' × '+v.D1+' ÷ '+v.D2); msg('Poulies : même sens de rotation. La sortie est '+(s<v.n?'plus lente que':s>v.n?'plus rapide que':'à la même vitesse que')+' l’entrée.'); }
   if(v.m===2){ const k=K.ease(v.q); LIA.meca(c,'crem',0,310,190,1.05,{a:-k*v.t*2*Math.PI,noms:false,fleches:false}); D.t(c,'crémaillère',310,300,{s:15,c:'#166534',w:800}); D.t(c,'pignon Ø '+v.D+' mm · tour '+nf(k*v.t,1)+' / '+v.t,310,60,{s:16,c:'#9a3412',w:850}); c.fillStyle='#e2e8f0'; D.boite(c,90,350,440,18,9); c.fill(); c.fillStyle=G; D.boite(c,90,350,Math.max(18,440*k),18,9); c.fill(); D.t(c,nf(k*s)+' mm parcourus',310,392,{s:16,c:'#166534',w:850}); res('d = n × π × D',nf(s,s<100?1:0)+' mm',v.t+' × π × '+v.D); msg('Pignon-crémaillère : la rotation devient une translation. Un tour = '+nf(Math.PI*v.D,1)+' mm.'); }
   if(v.m===3){ const k=K.ease(v.q), x0=80, px=4.6, x=x0+k*s*px; c.fillStyle='#94a3b8'; c.fillRect(60,186,520,38); c.strokeStyle='#475569'; c.lineWidth=2; const st=v.pas*px; for(let q=60;q<580;q+=st){ c.beginPath(); c.moveTo(q,186); c.lineTo(Math.min(580,q+st*.5),224); c.stroke(); } c.fillStyle='#64748b'; D.boite(c,34,160,30,90,6); c.fill();
    c.fillStyle='#fbbf24'; c.strokeStyle='#92400e'; D.boite(c,x,158,44,94,6); c.fill(); c.stroke(); const rot=(k*v.t%1)*94; [0,31,62].forEach(o=>{ const y=158+((o+rot)%94); c.strokeStyle='rgba(146,64,14,.55)'; c.beginPath(); c.moveTo(x,y); c.lineTo(x+44,y); c.stroke(); }); D.fl(c,x0,300,Math.max(x0+16,x),300,'#dc2626',4,14); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; for(let g=0;g<=100;g+=10){ c.beginPath(); c.moveTo(x0+g*px,330); c.lineTo(x0+g*px,g%50?340:346); c.stroke(); if(g%50===0) D.t(c,g+' mm',x0+g*px,362,{s:13,c:'#64748b'}); } D.t(c,'écrou : tour '+nf(k*v.t,1)+' / '+v.t,310,110,{s:16,c:'#92400e',w:850}); res('d = n × pas',nf(s,1)+' mm',v.t+' × '+nf(v.pas,1)); msg('Vis-écrou : un tour fait avancer d’un pas, soit '+nf(v.pas,1)+' mm.'); }
   if(v.m===4){ const R=v.R*1.55, Lb=230, a=v.a*1.7, ox=150, oy=210, ax=ox+R*Math.cos(a), ay=oy-R*Math.sin(a), bx=ax+Math.sqrt(Lb*Lb-(ay-oy)**2); c.fillStyle='#dbeafe'; c.fillRect(ox+Lb-R-42,oy-46,2*R+84,92); c.fillStyle=A; [oy-56,oy+46].forEach(y=>c.fillRect(ox+Lb-R-42,y,2*R+84,10)); c.setLineDash([6,6]); c.strokeStyle=B; c.lineWidth=2; c.beginPath(); c.arc(ox,oy,R,0,7); c.stroke(); c.setLineDash([]); LIA.seg(c,[[ox,oy],[ax,ay]],B,16); c.fillStyle=V; D.boite(c,bx-26,oy-44,60,88,8); c.fill(); LIA.seg(c,[[ax,ay],[bx,oy]],G,12); [[ox,oy,9],[ax,ay,7],[bx,oy,7]].forEach(q=>LIA.axe(c,...q)); D.cote(c,ox+Lb-R,oy+84,ox+Lb+R,oy+84,'',V); D.t(c,'course',ox+Lb,oy+108,{s:15,c:V,w:850}); res('course = 2 × R',s+' mm','2 × '+v.R); msg('Bielle-manivelle : la rotation devient un va-et-vient. Un tour = un aller-retour.'); } }}); })();'''

m3, an3 = missions([
 ('Reconnaître le mécanisme', 'Transmettre ou transformer, dans quel sens', 'e', ['E1', 'E2', 'E12', ('E13', 0), ('E13', 1), 'E19']),
 ('Calculer une sortie', 'Vitesses, courses et déplacements', 'e', ['E3', 'E5', 'E6', 'E7', 'E8', 'E9', 'E10', 'E11', ('E14', 0), 'DEFI']),
 ('Le portail et le vélo', 'Deux études de cas complètes', 'f', ['F1', 'F2', 'F3', 'F4', 'F5', 'F8', 'F9', 'F10']),
 ('Le moteur et l’étau', 'Tout réunir : classes, liaisons, calculs', 'f', ['F11', 'F12', 'F18', 'F13', 'F14', 'F20', 'DEFI']),
])
jh3, jj3 = jeux([('e', 'jeu', 'Le labo des engrenages', 'Huit défis à étoiles.'), ('f', 'jeu', 'Liaison Runner', 'Toute la séquence en courant.'), ('f', 'jeu2', 'La tour du correcteur', 'Trouve les erreurs des copies.'), ('e', 'jeu2', 'Méca Runner', 'Cours vers le bon mécanisme.')])

CH3 = {
 'court': 'Chapitre 3', 'jx': 'arc-e,arc-f', 'titre': 'Chapitre 3 — Transmettre et transformer', 'couleurs': ('#15803d', '#14532d', '#dcfce7'), 'hero_anim': SRC['e']['hero_anim'],
 'theme': 'Engrenages, poulies, crémaillère, bielle-manivelle, études de cas et bilan',
 'sous': 'Un moteur tourne, un portail avance, un piston va et vient. Il suffit du bon mécanisme.',
 'chips': ['3 séances', '5 mécanismes à régler', 'Évaluation finale'],
 'cours': {
  'sections': [
   {'id': 'enigme', 'court': 'L’énigme', 'titre': 'L’énigme', 'html': enigme('l3', 'Vélo : 44 dents au plateau, 11 dents au pignon. Pour un tour de pédale, combien de tours fait la roue ?', 'La chaîne avance d’autant de dents des deux côtés.', ['Un quart de tour', '1 tour', '4 tours', '11 tours'])},
   {'id': 'familles', 'court': 'Deux familles', 'titre': 'Transmettre ou transformer ?', 'chapo': 'Regarde l’entrée et la sortie : même mouvement, ou non ?', 'html': SEC[('e', 'familles')]['html']},
   {'id': 'transmettre', 'court': 'Transmettre', 'titre': 'Transmettre une rotation', 'chapo': 'On change la vitesse, on garde la rotation.', 'html': onglets([('Engrenages', SEC[('e', 'engr')]['html']), ('Poulies et courroie', SEC[('e', 'poulies')]['html'])])},
   {'id': 'transformer', 'court': 'Transformer', 'titre': 'Transformer le mouvement', 'chapo': 'On entre en rotation, on sort en translation.', 'html': onglets([('Pignon-crémaillère', SEC[('e', 'crem')]['html']), ('Bielle-manivelle', SEC[('e', 'bm')]['html']), ('Came', SEC[('e', 'came')]['html'])])},
   {'id': 'banc', 'court': 'Le banc d’essai', 'titre': 'Le banc d’essai des mécanismes', 'chapo': 'Règle les roues et les tours, puis relève les quatre défis.', 'html': '<div id="simBanc"></div>'},
   {'id': 'recap', 'court': 'Les formules', 'titre': 'Les mécanismes et leurs formules', 'html': SEC[('e', 'recap')]['html']},
   {'id': 'cas', 'court': 'Études de cas', 'titre': 'Analyser un mécanisme complet', 'chapo': 'Observer, colorier, nommer, identifier, calculer.', 'html': onglets([('Le portail coulissant', SEC[('f', 'methode')]['html']), ('Le vélo', SEC[('f', 'velo')]['html']), ('Le moteur', SEC[('f', 'moteur')]['html'])])},
   {'id': 'exos', 'court': 'Exercices', 'titre': 'À toi de jouer', 'chapo': 'Calcule sur ton cahier, puis vérifie.', 'html': exos([
     dict(q='Deux engrenages : n1 = 1200 tr/min, Z1 = 20, Z2 = 60. Quelle vitesse en sortie ?', n=400, u='tr/min', x='n2 = 1200 × 20 ÷ 60 = 400 tr/min.', aide='n2 = n1 × Z1 ÷ Z2.'),
     dict(q='Deux roues dentées engrenées tournent :', c=['en sens inverse', 'dans le même sens', 'une seule tourne'], x='Il faut une roue intermédiaire pour garder le même sens.'),
     dict(q='Un pignon de 40 mm de diamètre fait 3 tours (π = 3,14). De combien avance la crémaillère ?', n=376.8, tol=.01, u='mm', x='d = 3 × 3,14 × 40 = 376,8 mm.', aide='d = n × π × D.'),
     dict(q='La manivelle mesure 30 mm. Quelle est la course du piston ?', n=60, u='mm', x='course = 2 × 30 = 60 mm.', aide='Course = 2 × R.'),
     dict(q='Vélo : plateau 36 dents, pignon 12 dents. Tours de roue pour un tour de pédale ?', n=3, u='tours', x='36 ÷ 12 = 3 tours.', aide='Tours de roue = Z1 ÷ Z2.'),
     dict(q='Pour ouvrir un portail coulissant avec un moteur, on choisit :', c=['un pignon et une crémaillère', 'deux poulies', 'une came', 'deux engrenages'], x='Le moteur tourne, le portail se déplace en ligne droite.')])},
   {'id': 'reponse', 'court': 'Réponse à l’énigme', 'titre': 'Retour sur l’énigme', 'html': enigme_fin('4 tours : 44 ÷ 11 = 4. La chaîne avance de 44 dents, et la roue fait un tour toutes les 11 dents.', 2)},
  ],
  'objectifs': '<ul><li>Distinguer transmettre et transformer un mouvement.</li><li>Calculer une vitesse, une course, un déplacement.</li><li>Analyser un mécanisme réel de bout en bout.</li></ul>',
  'competences': '<ul><li>Décrire le fonctionnement d’un objet technique.</li><li>Utiliser une formule avec les bonnes unités.</li><li>Justifier le choix d’un mécanisme.</li></ul>',
  'questions': '<p>Chapitre 3 sur 3. Son évaluation porte sur toute la séquence.</p>',
  'trace': '''<ul><li>Transmettre : le mouvement garde sa nature. Transformer : rotation → translation.</li>
<li>Engrenages : n2 = n1 × Z1 ÷ Z2, sens inverse. Poulies : n2 = n1 × D1 ÷ D2, même sens.</li>
<li>Pignon-crémaillère : d = n × π × D. Vis-écrou : d = n × pas.</li>
<li>Bielle-manivelle : course = 2 × R. Un tour = un aller-retour.</li>
<li>Vélo : tours de roue = tours de pédalier × Z1 ÷ Z2.</li>
<li>Méthode : observer, colorier les classes, nommer les liaisons, identifier le mécanisme, calculer.</li></ul><div id="trF"></div>''',
  'anims': {**E, **{k: v for k, v in F.items() if k != 'anF4'}},
  'js': SIM_BANC + r'''
K.fig("trF",{W:960,H:330,phases:[{t:''}],draw(c){ const D=K.D; D.fond(c,'#ffffff','#f8fafc'); LIA.meca(c,'engr',.6,230,130,.95,{}); LIA.bm(c,0,520,130,.85,'schema',{a:.9}); D.t(c,'n2 = n1 × Z1 ÷ Z2',230,300,{s:18,c:'#1d4ed8',w:900}); D.t(c,'course = 2 × R',700,300,{s:18,c:'#7e22ce',w:900}); }},0,{leg:"Engrenages et bielle-manivelle, à recopier"});'''},
 'tp': {'titre': 'TP — Transmettre et transformer', 'sous': 'Quatre étapes : reconnaître, calculer, puis analyser un portail, un vélo, un moteur et un étau.', 'missions': m3, 'anims': an3},
 'jeu': {'titre': 'Quatre jeux de mécanismes', 'sous': 'Choisis ton jeu. Chaque record est enregistré.', 'chips': ['4 jeux', 'Records enregistrés'], 'html': jh3, 'js': jj3},
 'eval': {'titre': 'Évaluation finale — Les liaisons mécaniques', 'sous': '24 questions sur toute la séquence, note sur 20.', 'texte': 'Mécanismes et calculs, puis bilan des trois chapitres.', 'duree': 2400, 'chips': ['40 minutes', 'Calculatrice autorisée', 'Note sur 20'],
          'Q': questions([('e', [0, 1, 2, 3, 5, 7, 8, 9, 11, 13]), ('f', [2, 3, 4, 5, 6, 7, 9, 10, 11, 14, 16, 17, 18, 19])])},
}
SEQ3 = {'1': CH1, '2': CH2, '3': CH3}
