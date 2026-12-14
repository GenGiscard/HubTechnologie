# Défi final des TP SysML : construire de A à Z le diagramme du robot tondeuse (nouvel objet).
DEP = 'Pour une flèche, clique d’abord l’élément de départ, puis celui d’arrivée.'

def X(id, titre, num, txt, intrus=False):
    return {'id': id, 'forme': 'exig', 'titre': titre, 'num': num, 'txt': txt}

def B(id, txt, forme='bloc'):
    return {'id': id, 'txt': txt, 'forme': forme}

DEFIS = {
 'req': dict(
  consigne='Construis le diagramme des exigences du robot tondeuse : exigence principale, sous-exigences, et blocs qui les satisfont. Attention aux intrus.',
  cfg={'aide': 'Pose les éléments utiles. ' + DEP,
       'noeuds': [X('e0', 'Tondre le jardin', '1', 'Couper l’herbe d’un jardin sans aide'),
                  X('e1', 'Hauteur', '1.1', 'Couper l’herbe entre 2 et 6 cm'),
                  X('e2', 'Autonomie', '1.2', 'Tondre 60 min sans recharge'),
                  X('e3', 'Sécurité', '1.3', 'Arrêter la lame en moins de 2 s si soulevé'),
                  X('ex', 'Beauté', '1.4', 'Être joli dans le jardin'),
                  B('b1', 'Lame réglable'), B('b2', 'Batterie'), B('b3', 'Capteur de soulèvement'), B('bx', 'Bac à herbe')],
       'types': [{'k': 'contient', 'lab': 'contient (⊕)', 'oriente': True, 'bout': 'contient', 'etiquette': False},
                 {'k': 'satisfait', 'lab': '«satisfy»', 'oriente': True, 'trait': 'tirets', 'bout': 'ouverte'},
                 {'k': 'verifie', 'lab': '«verify»', 'oriente': True, 'trait': 'tirets', 'bout': 'ouverte'}],
       'attendu': {'liens': [['e0', 'e1', 'contient'], ['e0', 'e2', 'contient'], ['e0', 'e3', 'contient'],
                             ['b1', 'e1', 'satisfait'], ['b2', 'e2', 'satisfait'], ['b3', 'e3', 'satisfait']]}},
  cahier='Recopie ton diagramme réussi. « Être joli » ne se mesure pas : ce n’est pas une exigence. Le robot n’a pas de bac.'),
 'uc': dict(
  consigne='Construis le diagramme des cas d’utilisation du robot tondeuse : les acteurs, les cas d’utilisation, et leurs liens.',
  cfg={'aide': 'Pose les acteurs et les cas utiles. ' + DEP,
       'noeuds': [B('a1', 'Propriétaire', 'acteur'), B('a2', 'Station de charge', 'acteur'), B('ax', 'Robot tondeuse', 'acteur'),
                  B('c1', 'Tondre la pelouse', 'cu'), B('c2', 'Programmer la tonte', 'cu'), B('c3', 'Recharger la batterie', 'cu'),
                  B('c4', 'Détecter les obstacles', 'cu'), B('cx', 'Arroser la pelouse', 'cu')],
       'types': [{'k': 'assoc', 'lab': 'association (trait)', 'etiquette': False},
                 {'k': 'include', 'lab': '«include»', 'oriente': True, 'trait': 'tirets', 'bout': 'ouverte'},
                 {'k': 'extend', 'lab': '«extend»', 'oriente': True, 'trait': 'tirets', 'bout': 'ouverte'}],
       'attendu': {'liens': [['a1', 'c1', 'assoc'], ['a1', 'c2', 'assoc'], ['a2', 'c3', 'assoc'], ['c1', 'c4', 'include']]}},
  cahier='Le robot est le système : ce n’est pas un acteur. Tondre inclut toujours la détection des obstacles.'),
 'bdd': dict(
  consigne='Construis le diagramme de définition de blocs du robot tondeuse : le bloc système et les blocs qui le composent.',
  cfg={'aide': 'Pose les blocs utiles. Pour une composition, clique d’abord le tout, puis la partie.',
       'noeuds': [B('b0', 'Robot tondeuse'), B('b1', 'Batterie'), B('b2', 'Moteur de lame'), B('b3', 'Moteur de roue'),
                  B('b4', 'Capteur de pluie'), B('b5', 'Carte de commande'), B('bx', 'Jardin'), B('by', 'Propriétaire')],
       'types': [{'k': 'compo', 'lab': 'composition (losange plein)', 'oriente': True, 'bout': 'losange', 'etiquette': False},
                 {'k': 'assoc', 'lab': 'association (trait)', 'etiquette': False}],
       'attendu': {'liens': [['b0', b, 'compo'] for b in ['b1', 'b2', 'b3', 'b4', 'b5']]}},
  cahier='Le losange plein est collé au tout : le robot. Le jardin et le propriétaire ne sont pas des pièces du robot.'),
 'ibd': dict(
  consigne='Construis le diagramme de blocs internes du robot tondeuse : les parties et les flux qui circulent entre elles.',
  cfg={'aide': 'Pose les parties utiles. Un flux va de la partie qui envoie vers celle qui reçoit.',
       'noeuds': [B('p1', 'batterie : Batterie', 'part'), B('p2', 'carte : Carte de commande', 'part'), B('p3', 'moteur : Moteur de lame', 'part'),
                  B('p4', 'lame : Lame', 'part'), B('p5', 'capteur : Capteur de pluie', 'part'), B('px', 'Propriétaire', 'part')],
       'types': [{'k': 'elec', 'lab': 'énergie électrique', 'oriente': True, 'bout': 'fleche'},
                 {'k': 'meca', 'lab': 'énergie mécanique', 'oriente': True, 'bout': 'fleche'},
                 {'k': 'info', 'lab': 'information', 'oriente': True, 'bout': 'fleche'},
                 {'k': 'mat', 'lab': 'matière', 'oriente': True, 'bout': 'fleche'}],
       'attendu': {'liens': [['p1', 'p2', 'elec'], ['p2', 'p3', 'elec'], ['p3', 'p4', 'meca'], ['p5', 'p2', 'info']]}},
  cahier='Batterie vers carte, puis carte vers moteur : électrique. Moteur vers lame : mécanique. Capteur vers carte : information.'),
 'seq': dict(
  consigne='Construis le diagramme de séquence « Lancer une tonte depuis le téléphone », message après message, dans l’ordre.',
  cfg={'mode': 'seq',
       'vies': [{'id': 'v1', 'txt': 'Propriétaire'}, {'id': 'v2', 'txt': 'Application'}, {'id': 'v3', 'txt': 'Robot tondeuse'},
                {'id': 'vx', 'txt': 'Voisin'}, {'id': 'vy', 'txt': 'Station météo'}],
       'messages': [{'k': 'm1', 'lab': 'appuyer sur « Tondre »'}, {'k': 'm2', 'lab': 'ordre de tonte'}, {'k': 'm3', 'lab': 'état : tonte en cours'},
                    {'k': 'm4', 'lab': 'tonte terminée'}, {'k': 'm5', 'lab': 'notification'}, {'k': 'mx', 'lab': 'arroser'}],
       'types': [{'k': 'msg', 'lab': 'synchrone (pointe pleine)', 'bout': 'fleche'},
                 {'k': 'retour', 'lab': 'retour (pointillés)', 'trait': 'tirets', 'bout': 'ouverte'},
                 {'k': 'async', 'lab': 'asynchrone (pointe ouverte)', 'bout': 'ouverte'}],
       'attendu': {'vies': ['v1', 'v2', 'v3'],
                   'msgs': [['v1', 'v2', 'm1', 'msg'], ['v2', 'v3', 'm2', 'msg'], ['v3', 'v2', 'm3', 'retour'],
                            ['v3', 'v2', 'm4', 'async'], ['v2', 'v1', 'm5', 'async']]}},
  cahier='1 Propriétaire → Application : appuyer (synchrone). 2 Application → Robot : ordre (synchrone). 3 Robot → Application : état (retour). 4 Robot → Application : terminée (asynchrone). 5 Application → Propriétaire : notification (asynchrone).'),
 'stm': dict(
  consigne='Construis le diagramme d’états du robot tondeuse : l’état initial, les états, et les transitions avec leur événement.',
  cfg={'aide': 'Pose les états utiles. Une transition va de l’état de départ vers l’état d’arrivée.',
       'noeuds': [{'id': 'i0', 'txt': 'état initial', 'forme': 'init'}, B('s1', 'Repos', 'etat'), B('s2', 'Tonte', 'etat'),
                  B('s3', 'Retour à la base', 'etat'), B('s4', 'Charge', 'etat'), B('sx', 'Arrosage', 'etat')],
       'types': [{'k': 'e0', 'lab': '(sans événement)', 'oriente': True, 'bout': 'ouverte', 'etiquette': False},
                 {'k': 'e1', 'lab': 'heure programmée', 'oriente': True, 'bout': 'ouverte'},
                 {'k': 'e2', 'lab': 'batterie < 20 %', 'oriente': True, 'bout': 'ouverte'},
                 {'k': 'e3', 'lab': 'arrivé à la base', 'oriente': True, 'bout': 'ouverte'},
                 {'k': 'e4', 'lab': 'batterie pleine', 'oriente': True, 'bout': 'ouverte'},
                 {'k': 'ex', 'lab': 'bouton appuyé', 'oriente': True, 'bout': 'ouverte'}],
       'attendu': {'liens': [['i0', 's1', 'e0'], ['s1', 's2', 'e1'], ['s2', 's3', 'e2'], ['s3', 's4', 'e3'], ['s4', 's1', 'e4']]}},
  cahier='Initial → Repos. Repos → Tonte : heure programmée. Tonte → Retour : batterie < 20 %. Retour → Charge : arrivé. Charge → Repos : batterie pleine.'),
}

def mission(cle):
    d = DEFIS[cle]
    return dict(type='atelier', titre='Défi : construis tout le diagramme', consigne=d['consigne'],
                cfg=dict(d['cfg'], cle='tp-sysml-' + cle), corr=d['cahier'])
