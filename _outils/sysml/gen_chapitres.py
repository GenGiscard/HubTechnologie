#!/usr/bin/env python3
"""SysML 3e : génère tout (3 cours, 3 TP, 6 jeux, 3 évaluations, 1 hub, redirections des anciennes pages).
Usage : python3 _outils/sysml/gen_chapitres.py [dossier]   (par défaut : la racine du dépôt)
Cours et hub : gabarit de _outils/liaisons_4e/gen.py. TP, jeux, évaluations : gen_tp.py, gen_jeux.py, gen_eval.py."""
import html, json, os, re, shutil, subprocess, sys, tempfile
ICI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(ICI, '..', '..'))
OUT = next((a for a in sys.argv[1:] if not a.startswith('-')), REPO); BRUT = '--brut' in sys.argv
sys.path.insert(0, os.path.join(ICI, '..', 'liaisons_4e')); sys.path.insert(0, ICI)
import gen as G
from gen import onglets, enigme, enigme_fin, exos, note, etapes
from plan_chapitres import CH, PAR
lire = lambda f: open(os.path.join(ICI, f), encoding='utf-8').read()
E = lambda t: html.escape(t, quote=False)
G.CFG.update(niv='3e', eyebrow='Technologie 3e', logo='SysML', nom='SysML : décrire un système')
G.JS = G.RUNTIME + '\nwindow.SYS_POLICE="Inter,\'Segoe UI\',system-ui,sans-serif";\n' + lire('sysml_lib.js') + lire('sysml_modeles.js') + lire('robot.js') + lire('simus.js')
G.HUB = '00_hub_sysml_3e.html'
def fichiers(k):
    k = k[1:]; return {'cours': f'01_cours_sysml_{k}.html', 'tp': f'02_tp_sysml_{k}.html', 'jeu': f'03_jeu_sysml_{k}.html', 'jeu2': f'03b_jeu_sysml_{k}.html', 'eval': f'04_evaluation_sysml_{k}.html'}
G.fichiers = fichiers
G.CODES_EVAL = {'s' + C['k']: C['code_eval'] for C in CH}

def carte(S, q, ex):
    return f'<div class="carte" style="border-top:5px solid {S["accent"]}"><h4>{E(S["titre"])} <small style="color:#64748b">({S["sigle"]})</small></h4><p style="font-size:18px;font-weight:800;margin:6px 0">{q}</p><p>{ex}</p></div>'
def familles(S):
    return '<div class="cols">' + ''.join(f'<div class="carte" style="border-top:4px solid {c[3]}"><h4>{E(c[0]).capitalize()}</h4><p>{E(c[1])}</p><p style="font-weight:800;color:{c[3]}">{E(c[2])}</p></div>' for c in S['cartes']) + '</div>'
def section_diag(S, titre, chapo, noms):
    k = S['cle']
    return {'id': k, 'court': S['court'], 'titre': titre, 'chapo': chapo, 'html': familles(S) + onglets([(noms[i], f'<div id="an{k}{i}"></div>') for i in range(3)])}
def vocab(A, B):
    lig = ''.join(f'<tr><td><b>{E(m)}</b></td><td>{E(d)}</td><td><span class="pill" style="background:{S["couleur2"]}22;color:{S["couleur2"]}">{S["sigle"]}</span></td></tr>' for S in (A, B) for m, d in S['vocab'])
    return f'<div style="overflow-x:auto"><table class="t"><tr><th>Mot</th><th>Ce que ça veut dire</th><th>Diagramme</th></tr>{lig}</table></div>'

SPEC = {
'1': dict(sous='Avant de construire, on écrit ce que l’objet doit faire, et pour qui.', theme='Exigences et cas d’utilisation', sim='besoin', simid='simBesoin',
  chips=['2 à 3 séances', 'Exigences', 'Cas d’utilisation'],
  enigme=('« Le robot doit être silencieux. » Un ingénieur refuse cette phrase. Pourquoi ?', 'Imagine que tu dois prouver que le robot la respecte.', ['Elle est trop courte', 'On ne peut pas la vérifier', 'Un robot fait toujours du bruit'], 1, '« Silencieux » ne se mesure pas. « Moins de 65 dB » se vérifie avec un sonomètre : c’est une bonne exigence.'),
  deux=[('Que doit faire l’objet ?', 'Exemple : nettoyer 90 min sans recharge.'), ('Qui l’utilise, et pour quoi ?', 'Exemple : l’utilisateur programme un nettoyage.')],
  a=('Le diagramme des exigences', 'Du besoin général aux critères mesurables.', ['Le construire', 'Lire : la trottinette', 'Vérifiable ou pas ?']),
  b=('Le diagramme des cas d’utilisation', 'Les acteurs dehors, les services dedans.', ['Le construire', 'Lire : le portail', 'Les erreurs classiques']),
  sim_t=('Règle le robot pour tenir le cahier des charges', 'Chaque réglage en améliore un et en gêne un autre. Trouve le bon compromis.'),
  exos=[dict(q='Quelle exigence est vérifiable ?', c=['Peser moins de 3,5 kg', 'Être léger', 'Être moderne', 'Plaire à tous'], x='Une balance suffit pour la vérifier.', aide='Laquelle peut-on mesurer ?'),
        dict(q='Le robot nettoie 78 min. L’exigence demande 90 min. Combien de minutes manque-t-il ?', n=12, u='min', x='90 − 78 = 12 min : l’exigence n’est pas satisfaite.'),
        dict(q='L’exigence 1 contient 1.1 et 1.2. Où se place le symbole ⊕ ?', c=['du côté de l’exigence 1', 'du côté de 1.1', 'au milieu du trait'], x='⊕ se place du côté de l’exigence qui contient les autres.'),
        dict(q='La batterie satisfait l’exigence d’autonomie. Dans quel sens va la flèche «satisfy» ?', c=['de la batterie vers l’exigence', 'de l’exigence vers la batterie', 'de l’utilisateur vers la batterie'], x='Elle part de la solution et pointe vers l’exigence.'),
        dict(q='Quel cas d’utilisation est bien écrit ?', c=['Programmer un nettoyage', 'Moteur de roue', 'Utilisateur', 'Batterie'], x='Un service rendu, avec un verbe à l’infinitif.'),
        dict(q='Pour le robot, la base de charge est :', c=['un acteur, hors de la frontière', 'un cas d’utilisation', 'une exigence'], x='C’est un objet extérieur qui agit avec le robot.')],
  objectifs=['Lire et écrire une exigence vérifiable.', 'Repérer les acteurs et les services rendus.', 'Relier un besoin à une solution.']),
'2': dict(sous='De quoi est fait le robot, et qu’est-ce qui circule à l’intérieur ?', theme='Définition de blocs et blocs internes', sim='radio', simid='simRadio',
  chips=['2 à 3 séances', 'Définition de blocs', 'Blocs internes'],
  enigme=('On met la batterie, la carte, les moteurs et la brosse en vrac dans la coque. Rien ne marche. Que manque-t-il ?', 'Toutes les pièces sont pourtant là.', ['Une pièce plus puissante', 'Les échanges entre les pièces', 'Un deuxième robot'], 1, 'Il manque les échanges : énergie, information et matière. La liste des pièces, c’est le bdd ; ce qui circule entre elles, c’est l’ibd.'),
  deux=[('De quoi est fait l’objet ?', 'Exemple : le robot a 2 moteurs de roue.'), ('Qu’est-ce qui circule à l’intérieur ?', 'Exemple : la batterie alimente la carte.')],
  a=('Le diagramme de définition de blocs', 'La liste organisée des éléments du système.', ['Le construire', 'Lire : la trottinette', 'Bloc ou pas bloc ?']),
  b=('Le diagramme de blocs internes', 'Trois flux : énergie, information, matière.', ['Le construire', 'Lire : la lampe connectée', 'Suivre un flux']),
  sim_t=('La radiographie du robot', 'Clique les blocs, filtre les flux, provoque des pannes.'),
  exos=[dict(q='Le bdd indique : 1 batterie, 2 moteurs, 1 brosse, 6 capteurs, 1 carte. Combien de pièces en tout ?', n=11, u='pièces', x='1 + 2 + 1 + 6 + 1 = 11.', aide='Additionne les multiplicités.'),
        dict(q='Dans une composition, où se place le losange noir ?', c=['du côté du robot, le tout', 'du côté de la pièce', 'au milieu du trait'], x='Le losange est collé au tout.'),
        dict(q='« capacité = 2600 mAh » est :', c=['une valeur du bloc Batterie', 'un flux d’énergie', 'une exigence'], x='Une valeur est une caractéristique chiffrée du bloc.'),
        dict(q='« Obstacle détecté » qui va du capteur à la carte est un flux :', c=['d’information', 'd’énergie', 'de matière'], x='C’est un signal, une donnée.'),
        dict(q='La poussière va de la brosse au bac. C’est un flux :', c=['de matière', 'd’énergie', 'd’information'], x='La poussière est transportée.'),
        dict(q='On veut savoir combien de capteurs possède le robot. Quel diagramme ouvrir ?', c=['la définition de blocs (bdd)', 'les blocs internes (ibd)', 'les cas d’utilisation (uc)'], x='La multiplicité se lit sur le bdd.')],
  objectifs=['Lire l’architecture d’un système et ses multiplicités.', 'Distinguer énergie, information et matière.', 'Prévoir l’effet d’une panne sur les flux.']),
'3': dict(sous='Qui envoie quoi, dans quel ordre, et dans quel état se trouve le robot ?', theme='Diagramme de séquence et diagramme d’états', sim='direct', simid='simDirect',
  chips=['2 à 3 séances', 'Séquence', 'États'],
  enigme=('Le robot est en charge. Tu appuies sur le bouton « Nettoyer » : rien ne se passe. Est-il en panne ?', 'Pense à ce que le concepteur a prévu.', ['Oui, le bouton est cassé', 'Oui, la batterie est morte', 'Non, c’est prévu'], 2, 'Non. Depuis l’état Charge, une seule transition est prévue : « batterie pleine ». Le bouton n’a d’effet qu’en Veille.'),
  deux=[('Qui parle à qui, et dans quel ordre ?', 'Exemple : l’application ordonne, le robot répond.'), ('Dans quel état est-il, et qu’est-ce qui le fait changer ?', 'Exemple : batterie &lt; 15 %, il rentre à la base.')],
  a=('Le diagramme de séquence', 'Un scénario, message après message, de haut en bas.', ['Le construire', 'Lire : le portail', 'L’ordre compte']),
  b=('Le diagramme d’états', 'Des situations stables, reliées par des événements.', ['Le construire', 'Lire : le portail', 'Suivre le robot']),
  sim_t=('Le robot en direct', 'La maison, les états et les messages avancent ensemble. Provoque les événements.'),
  exos=[dict(q='Dans un diagramme de séquence, le temps s’écoule :', c=['de haut en bas', 'de gauche à droite', 'de bas en haut'], x='Le premier message est tout en haut.'),
        dict(q='Une flèche en pointillés représente :', c=['une réponse', 'un premier message', 'une panne'], x='Elle revient vers celui qui a demandé.'),
        dict(q='Lequel est un état ?', c=['Charge', 'Bouton appuyé', 'Batterie', 'Batterie pleine'], x='Un état est une situation stable du système.', aide='Un état dure ; un événement arrive.'),
        dict(q='Lequel est un événement ?', c=['Arrivé sur la base', 'Veille', 'Nettoyage', 'Robot'], x='Un événement déclenche le passage d’un état à un autre.'),
        dict(q='Un portail s’ouvre en 12 s, reste ouvert 30 s et se ferme en 12 s. Combien de secondes dure le cycle ?', n=54, u='s', x='12 + 30 + 12 = 54 s.', aide='Additionne les durées des trois états.'),
        dict(q='On veut décrire « lancer un nettoyage », message par message. Quel diagramme ?', c=['le diagramme de séquence', 'le diagramme d’états', 'la définition de blocs'], x='La séquence raconte un scénario précis.')],
  objectifs=['Lire un scénario message après message.', 'Distinguer un état d’un événement.', 'Prévoir la réaction du système.']),
}
HEROS = {
'1': "HEROS((c,T)=>{ ROB.piece(c,60,50,520,300,{esc:true}); const x=150+150*(1+Math.sin(T*.7)); ROB.corps(c,x,200,46,Math.cos(T*.7)>0?0:Math.PI,{brosse:true,t:T}); K.D.pastille(c,'90 min',150,90,'#c2410c',{s:17}); K.D.pastille(c,'< 65 dB',330,90,'#c2410c',{s:17}); })",
'2': "HEROS((c,T)=>{ c.fillStyle='#f8fafc'; K.D.boite(c,30,40,580,320,18); c.fill(); c.save(); c.translate(38,52); c.scale(.69,.69); const M=MODELES.ibd; SYS.dessiner(c,M,{}); M.liens.forEach(l=>{ const P=SYS.chemin(M,l.id); for(let k=0;k<2;k++){ const q=ROB.sur(P,((T*.4+k/2)%1)*.9); c.fillStyle='#fff'; c.beginPath(); c.arc(q[0],q[1],8,0,7); c.fill(); c.fillStyle=SYS.COUL[l.nature]; c.beginPath(); c.arc(q[0],q[1],5.5,0,7); c.fill(); } }); c.restore(); })",
'3': "HEROS((c,T)=>{ c.fillStyle='#f8fafc'; K.D.boite(c,30,40,580,320,18); c.fill(); c.save(); c.translate(38,52); c.scale(.69,.69); const k=Math.floor(T/1.8)%4; SYS.dessiner(c,MODELES.stm,{hl:[['s1','t1'],['s2','t2'],['s3','t3'],['s4','t4']][k]}); c.restore(); })",
}
MODS = {}
for C in CH:
    A, B = (PAR[k] for k in C['duo']); P = SPEC[C['k']]
    A['couleur2'], B['couleur2'] = C['couleurs'][0], C['couleurs'][1]
    q, aide, ch, bon, rep = P['enigme']
    secs = [{'id': 'enigme', 'court': 'L’énigme', 'titre': 'L’énigme', 'html': enigme('s' + C['k'], q, aide, ch)},
            {'id': 'deux', 'court': 'Deux diagrammes', 'titre': 'Deux diagrammes, deux questions', 'chapo': 'Notre fil rouge : un robot aspirateur.', 'html': '<div class="cols">' + carte(A, *P['deux'][0]) + carte(B, *P['deux'][1]) + '</div>'},
            section_diag(A, *P['a']), section_diag(B, *P['b']),
            {'id': 'simu', 'court': 'Simulateur', 'titre': P['sim_t'][0], 'chapo': P['sim_t'][1], 'html': f'<div id="{P["simid"]}"></div>'},
            {'id': 'vocab', 'court': 'Le vocabulaire', 'titre': 'Les mots à connaître', 'html': vocab(A, B)},
            {'id': 'exos', 'court': 'Exercices', 'titre': 'À toi de jouer', 'chapo': 'Réponds, la correction arrive tout de suite.', 'html': exos(P['exos'])},
            {'id': 'reponse', 'court': 'Réponse à l’énigme', 'titre': 'Retour sur l’énigme', 'html': enigme_fin(rep, bon)}]
    if C['k'] == '1': secs[3], secs[4] = secs[4], secs[3]   # le simulateur illustre les exigences : il les suit
    js = ''.join(f'K.anim("an{S["cle"]}{i}",DIAG({json.dumps(S["anim" + str(i + 1)], ensure_ascii=False)}));\n' for S in (A, B) for i in range(3))
    js += f'SIMUS.{P["sim"]}();\n' + ''.join(f'K.fig("tr{i}",TRACE("{S["anim1"]["modele"]}"),0,{{leg:{json.dumps(S["titre"] + " du robot, à recopier", ensure_ascii=False)}}});\n' for i, S in enumerate((A, B)))
    comps = {'C3': 'Caractériser et choisir un système technique.', 'C4': 'Décrire l’organisation d’un système et ses échanges.', 'C8': 'Valider une solution par un essai.'}
    n = 27
    MODS['s' + C['k']] = {'k': 's' + C['k'], 'court': C['court'], 'titre': f'Chapitre {C["k"]} — {C["titre"]}', 'couleurs': C['couleurs'], 'theme': P['theme'], 'sous': P['sous'], 'chips': P['chips'], 'hero_anim': HEROS[C['k']], 'jx': f'sysml_rec_blaster_{C["k"]},sysml_rec_atelier_{C["k"]}',
        'cours': {'sections': secs, 'anims': {}, 'nb_anims': 6, 'js': js,
                  'objectifs': '<ul>' + ''.join(f'<li>{o}</li>' for o in P['objectifs']) + '</ul>', 'competences': '<ul>' + ''.join(f'<li>{comps[x]}</li>' for x in sorted(set(A['comps'] + B['comps']))) + '</ul>',
                  'questions': f'<p>Chapitre {C["k"]} sur 3. Cours, puis TP de {n} missions.</p>',
                  'trace': f'<h4>{E(A["titre"])}</h4><ul>' + ''.join(f'<li>{t}</li>' for t in A['trace']) + f'</ul><div id="tr0"></div><h4 style="margin-top:18px">{E(B["titre"])}</h4><ul>' + ''.join(f'<li>{t}</li>' for t in B['trace']) + '</ul><div id="tr1"></div>'},
        'tp': {'titre': f'TP — {C["titre"]}', 'sous': f'{n} missions sur deux diagrammes, avec deux défis à construire de A à Z.', 'missions': [None] * n},
        'jeu': {'titre': 'SysML Blaster', 'sous': 'Tire sur la bonne réponse. Se débloque avec le code donné à la fin du TP.'},
        'jeu2': ('Jeu — Atelier express', 'Complète cinq diagrammes contre la montre. Même code que SysML Blaster.'),
        'eval': {'sous': '12 activités, tout se fait en cliquant.', 'texte': P['theme'] + '.'}}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k, S in MODS.items():
        open(os.path.join(OUT, fichiers(k)['cours']), 'w', encoding='utf-8').write(G.page_cours(S))
    G.HUBTXT.update(sous='Trois chapitres pour décrire un robot aspirateur : le besoin, la structure, le comportement.', stat=('Diagrammes étudiés', '6'), duree='6 à 9 séances', couleurs=('#1d4ed8', '#1e3a8a', '#dbeafe'), hero=HEROS['3'])
    import hub
    hub.construire(MODS, OUT, vars(G))
    run = lambda *a: subprocess.run([sys.executable, *a], check=True)
    run(os.path.join(ICI, 'gen_tp.py'), OUT); run(os.path.join(ICI, 'gen_jeux.py'), OUT)
    # l'évaluation reprend le moteur de l'évaluation robotique : copie déchiffrée dans un dossier temporaire
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copy(os.path.join(REPO, '04_evaluation_robotique.html'), tmp)
        run(os.path.join(ICI, '..', 'commun', 'securiser.py'), '--clair', os.path.join(tmp, '04_evaluation_robotique.html'))
        run(os.path.join(ICI, 'gen_eval.py'), tmp, OUT)
    # anciennes adresses → nouveau chapitre
    txt = 'La séquence SysML tient maintenant en trois chapitres.'
    for C in CH:
        for d in C['duo']:
            for p in ('01_cours', '02_tp', '03_jeu', '03b_jeu', '04_evaluation'):
                open(os.path.join(OUT, f'{p}_sysml_{d}.html'), 'w', encoding='utf-8').write(G.redirection(f'{p}_sysml_{C["k"]}.html', txt))
            open(os.path.join(OUT, f'00_hub_sysml_{d}_3e.html'), 'w', encoding='utf-8').write(G.redirection(G.HUB, txt))
    if not BRUT:
        run(os.path.join(ICI, '..', 'commun', 'inject_calc.py'), OUT); run(os.path.join(ICI, '..', 'commun', 'securiser.py'), OUT)
