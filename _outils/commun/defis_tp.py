# Défi final de chaque TP : l'élève construit de A à Z la notion vue (graphe, chaîne, algorigramme, programme...).
# Injecté dans les pages par inject_defis.py (moteur : atelier.js). Toutes les réponses sont vérifiables.

def T(k, lab, o=True, b='fleche', tr=None, et=True):
    d = {'k': k, 'lab': lab, 'oriente': o, 'bout': b if o else 'aucun'}
    if tr: d['trait'] = tr
    if not et: d['etiquette'] = False
    return d

def N(id, txt, forme='bloc_simple'):
    return {'id': id, 'txt': txt, 'forme': forme}

def G(noeuds, types, liens, multi=False, aide=None):
    c = {'noeuds': [N(*n) if isinstance(n, tuple) else n for n in noeuds], 'types': types, 'attendu': {'liens': [list(l) for l in liens]}}
    if multi: c['multi'] = True
    if aide: c['aide'] = aide
    return c

def P(blocs, prog, alts=(), titre_blocs=None, aide=None):
    c = {'mode': 'prog', 'blocs': [{'k': k, 'txt': t, 'type': ty} for k, t, ty in blocs], 'attendu': {'prog': list(prog), 'alts': [list(a) for a in alts]}}
    if titre_blocs: c['titreBlocs'] = titre_blocs
    if aide: c['aide'] = aide
    return c

def LIGNES(*txts, intrus=()):
    """Programme sans imbrication : liste de lignes dans l'ordre + intrus."""
    bl = [('l%d' % i, t, 'ins') for i, t in enumerate(txts)] + [('x%d' % i, t, 'ins') for i, t in enumerate(intrus)]
    import random
    random.Random(len(txts) * 7 + len(intrus)).shuffle(bl)
    return P(bl, ['l%d' % i for i in range(len(txts))], titre_blocs='Lignes disponibles', aide='Clique les lignes dans l’ordre pour écrire ta démarche. Attention aux intrus.')

ALG_T = [T('s', 'suite', et=False), T('oui', 'oui'), T('non', 'non')]
def ALG(noeuds, liens):
    return G(noeuds, ALG_T, liens, multi=True, aide='Pose les blocs utiles, puis relie-les dans le sens de lecture. Un test a deux sorties : oui et non.')

def SI(cond):  return (cond, 'ouvre')

LIA = [T('pivot', 'pivot', False), T('glis', 'glissière', False), T('pg', 'pivot glissant', False), T('hel', 'hélicoïdale', False),
       T('rot', 'rotule', False), T('ap', 'appui plan', False), T('enc', 'encastrement', False), T('sc', 'sphère-cylindre', False),
       T('cp', 'cylindre-plan', False), T('sp', 'sphère-plan', False)]
EL, ME, INF = T('el', 'énergie électrique'), T('me', 'énergie mécanique'), T('in', 'information')
CERCLE = 'cercle'

DEFIS = {}
def D(page, titre, consigne, cfg, corr):
    DEFIS[page] = dict(titre=titre, consigne=consigne, cfg=cfg, corr=corr)

# =================================================== CYCLE 4 — TP thématiques
D('02_tp_admin_reseau.html', 'Défi final : construis le réseau du collège',
  'Relie chaque appareil au bon équipement avec le bon support. Tous les postes passent par le commutateur, sauf la tablette.',
  G([('net', 'Internet'), ('rt', 'Routeur (box)'), ('sw', 'Commutateur'), ('srv', 'Serveur du collège'), ('pc1', 'PC du CDI'), ('pc2', 'PC de la salle techno'),
     ('imp', 'Imprimante réseau'), ('wifi', 'Borne Wi-Fi'), ('tab', 'Tablette'), ('usb', 'Clé USB'), ('ecr', 'Écran HDMI')],
    [T('eth', 'câble Ethernet', False), T('wf', 'liaison Wi-Fi', False), T('fib', 'fibre optique', False)],
    [('net', 'rt', 'fib'), ('rt', 'sw', 'eth'), ('sw', 'srv', 'eth'), ('sw', 'pc1', 'eth'), ('sw', 'pc2', 'eth'), ('sw', 'imp', 'eth'), ('sw', 'wifi', 'eth'), ('wifi', 'tab', 'wf')]),
  'Internet arrive en fibre sur le routeur. Le routeur, le serveur, les PC, l’imprimante et la borne sont reliés au commutateur par câble. La tablette passe par le Wi-Fi.')

D('02_tp_atelier_velo.html', 'Défi final : construis la chaîne de transmission du vélo',
  'Pose les éléments qui transmettent le mouvement, du pied du cycliste jusqu’au sol. Relie-les dans l’ordre.',
  G([('pied', 'Pied du cycliste'), ('ped', 'Pédale'), ('man', 'Manivelle et plateau'), ('ch', 'Chaîne'), ('pig', 'Pignon'), ('roue', 'Roue arrière'), ('sol', 'Sol'),
     ('gui', 'Guidon'), ('sel', 'Selle'), ('fr', 'Frein')],
    [T('tr', 'transmet le mouvement', et=False)],
    [('pied', 'ped', 'tr'), ('ped', 'man', 'tr'), ('man', 'ch', 'tr'), ('ch', 'pig', 'tr'), ('pig', 'roue', 'tr'), ('roue', 'sol', 'tr')]),
  'Pied → pédale → manivelle et plateau → chaîne → pignon → roue arrière → sol. Le guidon, la selle et le frein ne transmettent pas le mouvement.')

D('02_tp_bureau_aero.html', 'Défi final : construis le bilan des forces de l’avion',
  'Isole l’avion. Relie chaque élément extérieur à l’avion avec la force qu’il exerce sur lui.',
  G([('av', 'Avion (isolé)', CERCLE), ('air', 'Air', CERCLE), ('ter', 'Terre', CERCLE), ('hel', 'Hélice', CERCLE), ('pil', 'Pilote', CERCLE), ('sol', 'Piste', CERCLE)],
    [T('port', 'portance'), T('tra', 'traînée'), T('poids', 'poids'), T('pou', 'poussée')],
    [('air', 'av', 'port'), ('air', 'av', 'tra'), ('ter', 'av', 'poids'), ('hel', 'av', 'pou')], multi=True,
    aide='Clique d’abord l’élément qui exerce la force, puis l’avion. Deux forces peuvent venir du même élément.'),
  'En vol, l’air exerce la portance et la traînée, la Terre exerce le poids, l’hélice exerce la poussée. Le pilote est dans l’avion, la piste ne le touche plus.')

D('02_tp_bureau_design.html', 'Défi final : dimensionne la chaise à partir du corps',
  'Relie chaque mesure du corps à la dimension de la chaise qu’elle fixe. Deux mesures ne servent à rien.',
  G([('genou', 'Hauteur du creux du genou'), ('cuisse', 'Longueur de la cuisse'), ('hanche', 'Largeur des hanches'), ('dos', 'Hauteur des omoplates (assis)'), ('coude', 'Hauteur du coude (assis)'),
     ('ha', 'Hauteur d’assise'), ('pa', 'Profondeur d’assise'), ('la', 'Largeur d’assise'), ('hd', 'Hauteur du dossier'), ('acc', 'Hauteur des accoudoirs'),
     ('poin', 'Pointure'), ('yeux', 'Couleur des yeux')],
    [T('fixe', 'fixe la dimension', et=False)],
    [('genou', 'ha', 'fixe'), ('cuisse', 'pa', 'fixe'), ('hanche', 'la', 'fixe'), ('dos', 'hd', 'fixe'), ('coude', 'acc', 'fixe')]),
  'Genou → hauteur d’assise ; cuisse → profondeur ; hanches → largeur ; omoplates → dossier ; coude → accoudoirs. La pointure et les yeux ne fixent rien.')

D('02_tp_bureau_methodes.html', 'Défi final : écris la gamme de fabrication de l’équerre',
  'Une équerre en tôle de 3 mm, avec deux trous de Ø6. Écris toute la gamme, de la lecture du plan au contrôle.',
  LIGNES('Lire le dessin de définition', 'Débiter le brut dans la tôle de 3 mm', 'Tracer le contour et les axes des trous', 'Pointer le centre des trous',
         'Percer les deux trous Ø6', 'Ébavurer les arêtes et les trous', 'Plier la tôle à 90°', 'Contrôler les cotes au pied à coulisse',
         intrus=('Peindre la tôle avant de la tracer', 'Souder les deux trous')),
  'Lire → débiter → tracer → pointer → percer → ébavurer → plier → contrôler. On perce à plat, avant le pliage.')

D('02_tp_bureau_projets.html', 'Défi final : construis la pieuvre de la gourde',
  'Relie la gourde à chaque élément de son environnement avec la bonne fonction. La fonction principale relie deux éléments.',
  G([('g', 'Gourde', CERCLE), ('u', 'Utilisateur', CERCLE), ('b', 'Boisson', CERCLE), ('sac', 'Sac à dos', CERCLE), ('env', 'Environnement', CERCLE), ('lv', 'Lave-vaisselle', CERCLE),
     ('tab', 'Table', CERCLE), ('tel', 'Téléphone', CERCLE)],
    [T('fp', 'FP : transporter sa boisson', False), T('fc1', 'FC1 : tenir dans le sac', False), T('fc2', 'FC2 : être recyclable', False), T('fc3', 'FC3 : passer au lave-vaisselle', False)],
    [('g', 'u', 'fp'), ('g', 'b', 'fp'), ('g', 'sac', 'fc1'), ('g', 'env', 'fc2'), ('g', 'lv', 'fc3')]),
  'FP : la gourde permet à l’utilisateur de transporter sa boisson (deux traits). FC1 : sac. FC2 : environnement. FC3 : lave-vaisselle.')

D('02_tp_bureau_simulation.html', 'Défi final : construis l’algorigramme de la simulation',
  'Construis toute la démarche : on recommence le calcul tant que le coefficient de sécurité est trop faible.',
  ALG([('d', 'Début', 'debut'), ('m', 'Modéliser la pièce en 3D', 'action'), ('mat', 'Choisir le matériau', 'action'), ('ef', 'Placer les fixations et les efforts', 'action'),
       ('mail', 'Mailler la pièce', 'action'), ('calc', 'Lancer le calcul', 'action'), ('t', 'Coefficient de sécurité ≥ 2 ?', 'test'), ('mod', 'Renforcer la géométrie', 'action'),
       ('val', 'Valider et fabriquer', 'action'), ('f', 'Fin', 'debut'), ('x1', 'Imprimer la pièce sans calcul', 'action'), ('x2', 'La pièce est-elle jolie ?', 'test')],
      [('d', 'm', 's'), ('m', 'mat', 's'), ('mat', 'ef', 's'), ('ef', 'mail', 's'), ('mail', 'calc', 's'), ('calc', 't', 's'), ('t', 'val', 'oui'), ('t', 'mod', 'non'), ('mod', 'mail', 's'), ('val', 'f', 's')]),
  'Modéliser → matériau → efforts → mailler → calculer → test. Oui : valider puis fin. Non : renforcer, puis on remaille et on recalcule.')

D('02_tp_centre_ia.html', 'Défi final : construis l’algorigramme de l’entraînement',
  'Construis la boucle d’apprentissage : on ajoute des données tant que l’IA n’est pas assez précise.',
  ALG([('d', 'Début', 'debut'), ('col', 'Collecter des images étiquetées', 'action'), ('sep', 'Séparer données d’entraînement et de test', 'action'),
       ('ent', 'Entraîner le modèle', 'action'), ('tes', 'Tester sur les données de test', 'action'), ('t', 'Précision ≥ 90 % ?', 'test'),
       ('aj', 'Ajouter des données variées', 'action'), ('ser', 'Mettre l’IA en service', 'action'), ('f', 'Fin', 'debut'),
       ('x1', 'Effacer les étiquettes', 'action'), ('x2', 'Écrire chaque règle à la main', 'action')],
      [('d', 'col', 's'), ('col', 'sep', 's'), ('sep', 'ent', 's'), ('ent', 'tes', 's'), ('tes', 't', 's'), ('t', 'ser', 'oui'), ('t', 'aj', 'non'), ('aj', 'ent', 's'), ('ser', 'f', 's')]),
  'Collecter → séparer → entraîner → tester → test. Non : ajouter des données et réentraîner. Oui : mise en service, fin.')

D('02_tp_centre_spatial.html', 'Défi final : construis les chaînes du satellite',
  'Relie les éléments du satellite et la station au sol. Choisis énergie électrique ou information pour chaque flèche.',
  G([('pan', 'Panneaux solaires'), ('bat', 'Batterie'), ('ord', 'Ordinateur de bord'), ('cam', 'Caméra'), ('ant', 'Antenne d’émission'), ('sta', 'Station au sol'), ('pro', 'Propulseurs'),
     ('pneu', 'Pneus'), ('pri', 'Prise secteur')],
    [EL, INF],
    [('pan', 'bat', 'el'), ('bat', 'ord', 'el'), ('cam', 'ord', 'in'), ('ord', 'ant', 'in'), ('ant', 'sta', 'in'), ('ord', 'pro', 'in')]),
  'Énergie : panneaux → batterie → ordinateur. Information : caméra → ordinateur → antenne → station au sol, et ordinateur → propulseurs (ordre de correction).')

D('02_tp_dispatching.html', 'Défi final : construis le réseau électrique',
  'Du barrage et de la centrale jusqu’aux maisons : relie chaque élément avec la bonne tension. Le dispatching envoie des consignes.',
  G([('nuc', 'Centrale nucléaire'), ('bar', 'Barrage'), ('el', 'Poste élévateur'), ('ab', 'Poste abaisseur'), ('mai', 'Maisons'), ('dis', 'Dispatching'),
     ('ss', 'Station-service'), ('pile', 'Pile')],
    [T('mt', '20 000 V'), T('tht', '400 000 V'), T('bt', '230 V'), T('cons', 'consigne (information)', tr='tirets')],
    [('nuc', 'el', 'mt'), ('bar', 'el', 'mt'), ('el', 'ab', 'tht'), ('ab', 'mai', 'bt'), ('dis', 'nuc', 'cons'), ('dis', 'bar', 'cons')]),
  'Centrales → poste élévateur (20 000 V) → lignes 400 000 V → poste abaisseur → maisons en 230 V. Le dispatching donne les consignes de production.')

D('02_tp_energies.html', 'Défi final : construis la chaîne de la centrale hydraulique',
  'Pose les éléments de la centrale, de l’eau du lac jusqu’aux maisons. Choisis la forme d’énergie de chaque flèche.',
  G([('lac', 'Réservoir du barrage'), ('cond', 'Conduite forcée'), ('tur', 'Turbine'), ('alt', 'Alternateur'), ('tra', 'Transformateur'), ('mai', 'Maisons'),
     ('pv', 'Panneau solaire'), ('eol', 'Éolienne')],
    [T('hy', 'énergie de l’eau'), ME, EL],
    [('lac', 'cond', 'hy'), ('cond', 'tur', 'hy'), ('tur', 'alt', 'me'), ('alt', 'tra', 'el'), ('tra', 'mai', 'el')]),
  'L’eau descend du réservoir par la conduite forcée et fait tourner la turbine. La turbine entraîne l’alternateur (énergie mécanique), qui produit l’électricité envoyée aux maisons.')

D('02_tp_engrenages.html', 'Défi final : construis le train du treuil',
  'Relie les éléments du treuil : roues qui engrènent, pièces montées sur le même arbre, câble enroulé.',
  G([('mot', 'Moteur'), ('p10', 'Pignon moteur Z = 10'), ('r40', 'Roue Z = 40'), ('p12', 'Pignon Z = 12'), ('r48', 'Roue Z = 48'), ('tam', 'Tambour'), ('cab', 'Câble'),
     ('ch', 'Chaîne de vélo'), ('cr', 'Courroie')],
    [T('arb', 'même arbre', False), T('eng', 'engrène avec', False), T('enr', 'enroule', False)],
    [('mot', 'p10', 'arb'), ('p10', 'r40', 'eng'), ('r40', 'p12', 'arb'), ('p12', 'r48', 'eng'), ('r48', 'tam', 'arb'), ('tam', 'cab', 'enr')]),
  'Moteur–pignon 10 (même arbre) ; 10 engrène avec 40 ; 40 et 12 sur le même arbre ; 12 engrène avec 48 ; 48 et tambour sur le même arbre ; le tambour enroule le câble. Rapport = (10 × 12) ÷ (40 × 48) = 1/16.')

D('02_tp_fablab.html', 'Défi final : construis l’algorigramme de l’imprimante 3D',
  'L’imprimante chauffe la buse jusqu’à 200 °C, puis dépose les couches une par une jusqu’à la dernière.',
  ALG([('d', 'Début', 'debut'), ('ch', 'Chauffer la buse', 'action'), ('t1', 'Température ≥ 200 °C ?', 'test'), ('dep', 'Déposer une couche', 'action'),
       ('pl', 'Descendre le plateau d’une couche', 'action'), ('t2', 'Dernière couche ?', 'test'), ('st', 'Couper la chauffe', 'action'), ('f', 'Fin', 'debut'),
       ('x1', 'Découper au laser', 'action'), ('x2', 'Plateau plein ?', 'test')],
      [('d', 'ch', 's'), ('ch', 't1', 's'), ('t1', 'ch', 'non'), ('t1', 'dep', 'oui'), ('dep', 'pl', 's'), ('pl', 't2', 's'), ('t2', 'dep', 'non'), ('t2', 'st', 'oui'), ('st', 'f', 's')]),
  'Chauffer → test 200 °C (non : on continue de chauffer). Oui : déposer une couche, descendre le plateau, test dernière couche (non : nouvelle couche ; oui : couper la chauffe, fin).')

D('02_tp_garage_vae.html', 'Défi final : construis les deux chaînes du VAE',
  'Construis la chaîne d’énergie et la chaîne d’information du vélo à assistance électrique.',
  G([('bat', 'Batterie'), ('ctl', 'Contrôleur'), ('mot', 'Moteur'), ('roue', 'Roue'), ('cap', 'Capteur de pédalage'), ('bout', 'Bouton d’assistance'), ('ecr', 'Écran'),
     ('anti', 'Antivol'), ('sac', 'Sacoche')],
    [EL, ME, INF],
    [('bat', 'ctl', 'el'), ('ctl', 'mot', 'el'), ('mot', 'roue', 'me'), ('cap', 'ctl', 'in'), ('bout', 'ctl', 'in'), ('ctl', 'ecr', 'in')]),
  'Énergie : batterie → contrôleur → moteur (électrique) → roue (mécanique). Information : capteur et bouton → contrôleur → écran.')

D('02_tp_labo_biomedical.html', 'Défi final : construis l’algorigramme du stimulateur',
  'Le stimulateur surveille le cœur. S’il ne détecte pas de battement à temps, il envoie une impulsion.',
  ALG([('d', 'Début', 'debut'), ('reg', 'Régler la fréquence mini à 60 battements par minute', 'action'), ('mes', 'Écouter l’activité du cœur', 'action'),
       ('t', 'Battement naturel dans le délai ?', 'test'), ('imp', 'Envoyer une impulsion électrique', 'action'),
       ('x1', 'Arrêter le cœur', 'action'), ('x2', 'Batterie neuve ?', 'test')],
      [('d', 'reg', 's'), ('reg', 'mes', 's'), ('mes', 't', 's'), ('t', 'mes', 'oui'), ('t', 'imp', 'non'), ('imp', 'mes', 's')]),
  'Régler 60 /min → écouter le cœur → test. Oui : on continue d’écouter. Non : impulsion, puis on écoute de nouveau. La boucle ne s’arrête jamais.')

D('02_tp_labo_demontage.html', 'Défi final : construis la filière de recyclage du smartphone',
  'Du smartphone usagé jusqu’à la bonne filière pour chaque élément démonté.',
  G([('usa', 'Smartphone usagé'), ('col', 'Point de collecte'), ('dem', 'Atelier de démontage'), ('bat', 'Batterie'), ('cart', 'Carte électronique'), ('coq', 'Coque plastique'), ('ecr', 'Écran'),
     ('rb', 'Recyclage des batteries'), ('rm', 'Récupération des métaux précieux'), ('rp', 'Recyclage du plastique'), ('rv', 'Recyclage du verre'),
     ('pou', 'Poubelle ordinaire'), ('inc', 'Incinération')],
    [T('va', 'va vers', et=False)],
    [('usa', 'col', 'va'), ('col', 'dem', 'va'), ('dem', 'bat', 'va'), ('dem', 'cart', 'va'), ('dem', 'coq', 'va'), ('dem', 'ecr', 'va'),
     ('bat', 'rb', 'va'), ('cart', 'rm', 'va'), ('coq', 'rp', 'va'), ('ecr', 'rv', 'va')]),
  'Collecte → démontage → quatre éléments triés : batterie, carte (métaux précieux), coque (plastique), écran (verre). Jamais à la poubelle ni à l’incinération.')

D('02_tp_lignees.html', 'Défi final : construis la lignée de l’éclairage',
  'Range les objets de la lignée de l’éclairage, du plus ancien au plus récent. Un intrus ne fait pas partie de la lignée.',
  LIGNES('Feu de bois', 'Lampe à huile', 'Bougie', 'Lampe à pétrole', 'Ampoule à incandescence', 'Lampe fluocompacte', 'Lampe à LED', intrus=('Soleil',)),
  'Feu → lampe à huile → bougie → lampe à pétrole (XIXe) → ampoule à incandescence (1879) → fluocompacte (1980) → LED. Le Soleil n’est pas un objet technique.')

D('02_tp_maintenance_ascenseur.html', 'Défi final : construis l’algorigramme de l’ascenseur',
  'L’ascenseur attend un appel, ferme ses portes, monte jusqu’à l’étage, puis ouvre ses portes.',
  ALG([('d', 'Début', 'debut'), ('att', 'Attendre un appel', 'action'), ('t1', 'Bouton d’appel appuyé ?', 'test'), ('fer', 'Fermer les portes', 'action'), ('t2', 'Portes fermées ?', 'test'),
       ('mon', 'Faire monter la cabine', 'action'), ('t3', 'Étage atteint ?', 'test'), ('arr', 'Arrêter le moteur', 'action'), ('ouv', 'Ouvrir les portes', 'action'), ('f', 'Fin', 'debut'),
       ('x1', 'Ouvrir les portes pendant la montée', 'action'), ('x2', 'Cabine pleine ?', 'test')],
      [('d', 'att', 's'), ('att', 't1', 's'), ('t1', 'att', 'non'), ('t1', 'fer', 'oui'), ('fer', 't2', 's'), ('t2', 'fer', 'non'), ('t2', 'mon', 'oui'), ('mon', 't3', 's'), ('t3', 'mon', 'non'),
       ('t3', 'arr', 'oui'), ('arr', 'ouv', 's'), ('ouv', 'f', 's')]),
  'Test appel (non : on attend). Fermer → test portes (non : fermer encore). Monter → test étage (non : monter encore). Arrêter → ouvrir → fin.')

D('02_tp_maison_connectee.html', 'Défi final : écris tout le programme de la maison',
  'Le chauffage s’allume sous 19 °C. Le volet se ferme au-dessus de 800 lux. Le programme tourne sans fin.',
  P([('rep', 'répéter indéfiniment', 'ouvre'), ('frep', 'fin répéter', 'ferme'), ('st', 'si température < 19 °C alors', 'ouvre'), ('sl', 'si luminosité > 800 lux alors', 'ouvre'),
     ('sin', 'sinon', 'milieu'), ('fsi', 'fin si', 'ferme'), ('ch1', 'allumer le chauffage', 'ins'), ('ch0', 'éteindre le chauffage', 'ins'),
     ('vf', 'fermer le volet', 'ins'), ('vo', 'ouvrir le volet', 'ins'), ('x1', 'si luminosité < 800 lux alors', 'ouvre'), ('x2', 'attendre 1 heure', 'ins')],
    ['rep', 'st', 'ch1', 'sin', 'ch0', 'fsi', 'sl', 'vf', 'sin', 'vo', 'fsi', 'frep'],
    [['rep', 'sl', 'vf', 'sin', 'vo', 'fsi', 'st', 'ch1', 'sin', 'ch0', 'fsi', 'frep']]),
  'répéter indéfiniment / si T < 19 °C : allumer, sinon éteindre / si lumière > 800 lux : fermer, sinon ouvrir / fin répéter.')

D('02_tp_mission_acv.html', 'Défi final : construis le cycle de vie de la trottinette',
  'Relie les cinq étapes du cycle de vie dans l’ordre, avec la boucle du recyclage. Rattache chaque exemple à son étape.',
  G([('mp', 'Extraction des matières premières'), ('fab', 'Fabrication'), ('tr', 'Transport'), ('ut', 'Utilisation'), ('fv', 'Fin de vie'),
     ('mine', 'Mine de lithium'), ('usi', 'Usine d’assemblage'), ('carg', 'Porte-conteneurs'), ('rech', 'Recharge de la batterie'), ('tri', 'Centre de tri'),
     ('pub', 'Publicité à la télé')],
    [T('suiv', 'étape suivante', et=False), T('rec', 'recyclage'), T('ex', 'exemple', False, et=False)],
    [('mp', 'fab', 'suiv'), ('fab', 'tr', 'suiv'), ('tr', 'ut', 'suiv'), ('ut', 'fv', 'suiv'), ('fv', 'fab', 'rec'),
     ('mine', 'mp', 'ex'), ('usi', 'fab', 'ex'), ('carg', 'tr', 'ex'), ('rech', 'ut', 'ex'), ('tri', 'fv', 'ex')]),
  'Matières premières → fabrication → transport → utilisation → fin de vie, et la fin de vie renvoie la matière recyclée à la fabrication.')

D('02_tp_objets_connectes.html', 'Défi final : écris le programme du capteur connecté',
  'Le capteur mesure, envoie la mesure, alerte au-dessus de 30 °C, puis dort 10 minutes pour économiser sa pile.',
  P([('rep', 'répéter indéfiniment', 'ouvre'), ('frep', 'fin répéter', 'ferme'), ('mes', 'mesurer la température', 'ins'), ('env', 'envoyer la mesure au serveur', 'ins'),
     ('si', 'si température > 30 °C alors', 'ouvre'), ('fsi', 'fin si', 'ferme'), ('al', 'envoyer une alerte au téléphone', 'ins'), ('vei', 'se mettre en veille 10 min', 'ins'),
     ('x1', 'allumer l’écran en permanence', 'ins'), ('x2', 'si température < 30 °C alors', 'ouvre')],
    ['rep', 'mes', 'env', 'si', 'al', 'fsi', 'vei', 'frep'],
    [['rep', 'mes', 'si', 'al', 'fsi', 'env', 'vei', 'frep']]),
  'répéter : mesurer, envoyer, si > 30 °C alors alerte, puis veille 10 min. La veille économise la pile.')

D('02_tp_pc_mobilite.html', 'Défi final : construis la chaîne d’énergie du tramway',
  'De la sous-station jusqu’aux roues : pose les éléments du tramway et choisis la forme d’énergie.',
  G([('ss', 'Sous-station électrique'), ('cat', 'Ligne aérienne'), ('pan', 'Pantographe'), ('mot', 'Moteurs électriques'), ('roue', 'Roues'),
     ('res', 'Réservoir d’essence'), ('pot', 'Pot d’échappement')],
    [EL, ME],
    [('ss', 'cat', 'el'), ('cat', 'pan', 'el'), ('pan', 'mot', 'el'), ('mot', 'roue', 'me')]),
  'Sous-station → ligne aérienne → pantographe → moteurs (électrique), puis moteurs → roues (mécanique). Pas d’essence ni d’échappement.')

D('02_tp_ponts.html', 'Défi final : construis le chemin des efforts du pont à haubans',
  'Suis la charge de la voiture jusqu’au sol. Pour chaque flèche, l’élément est-il tiré ou comprimé ?',
  G([('voi', 'Voiture'), ('tab', 'Tablier'), ('hau', 'Haubans'), ('pyl', 'Pylône'), ('fon', 'Fondations'), ('bal', 'Ballon'), ('arc', 'Arche en pierre')],
    [T('app', 'appuie (compression)'), T('tir', 'tire (traction)')],
    [('voi', 'tab', 'app'), ('tab', 'hau', 'tir'), ('hau', 'pyl', 'tir'), ('pyl', 'fon', 'app')]),
  'La voiture appuie sur le tablier, le tablier tire sur les haubans, les haubans tirent sur le pylône, le pylône appuie sur les fondations.')

D('02_tp_regie_eaux.html', 'Défi final : construis le circuit complet de l’eau',
  'De la rivière à la rivière : pose chaque étape et choisis le type d’eau qui circule.',
  G([('riv', 'Rivière'), ('pom', 'Station de pompage'), ('pot', 'Usine de potabilisation'), ('cha', 'Château d’eau'), ('mai', 'Maisons'), ('epu', 'Station d’épuration'),
     ('pis', 'Piscine'), ('cen', 'Centrale électrique')],
    [T('br', 'eau brute'), T('po', 'eau potable'), T('us', 'eau usée'), T('tr', 'eau traitée')],
    [('riv', 'pom', 'br'), ('pom', 'pot', 'br'), ('pot', 'cha', 'po'), ('cha', 'mai', 'po'), ('mai', 'epu', 'us'), ('epu', 'riv', 'tr')]),
  'Rivière → pompage → potabilisation (eau brute) → château d’eau → maisons (eau potable) → épuration (eau usée) → rivière (eau traitée).')

D('02_tp_reseau.html', 'Défi final : construis le chemin vers estic.fr',
  'Construis le réseau de la maison et ses liens avec Internet, jusqu’au serveur DNS et au serveur web.',
  G([('pc', 'Ordinateur'), ('imp', 'Imprimante'), ('sw', 'Commutateur'), ('box', 'Box (routeur)'), ('tel', 'Smartphone'), ('net', 'Internet'), ('dns', 'Serveur DNS'), ('web', 'Serveur web estic.fr'),
     ('tv', 'Télécommande'), ('usb', 'Clé USB')],
    [T('eth', 'câble Ethernet', False), T('wf', 'Wi-Fi', False), T('fib', 'fibre optique', False)],
    [('pc', 'sw', 'eth'), ('imp', 'sw', 'eth'), ('sw', 'box', 'eth'), ('tel', 'box', 'wf'), ('box', 'net', 'fib'), ('net', 'dns', 'fib'), ('net', 'web', 'fib')]),
  'PC et imprimante → commutateur → box (câble). Smartphone → box (Wi-Fi). Box → Internet → serveurs DNS et web (fibre).')

D('02_tp_robot.html', 'Défi final : écris tout le programme du robot',
  'Le robot avance. À moins de 20 cm d’un obstacle, il s’arrête et tourne à droite. Le programme tourne sans fin.',
  P([('rep', 'répéter indéfiniment', 'ouvre'), ('frep', 'fin répéter', 'ferme'), ('lire', 'lire la distance', 'ins'), ('si', 'si distance < 20 cm alors', 'ouvre'),
     ('sin', 'sinon', 'milieu'), ('fsi', 'fin si', 'ferme'), ('stop', 'arrêter les moteurs', 'ins'), ('tour', 'tourner à droite de 90°', 'ins'), ('av', 'avancer', 'ins'),
     ('x1', 'reculer de 2 m', 'ins'), ('x2', 'allumer la LED verte', 'ins')],
    ['rep', 'lire', 'si', 'stop', 'tour', 'sin', 'av', 'fsi', 'frep']),
  'répéter : lire la distance ; si < 20 cm alors arrêter puis tourner, sinon avancer ; fin si ; fin répéter.')

D('02_tp_salle_info.html', 'Défi final : construis l’arborescence de ton espace',
  'Range les dossiers et les fichiers dans ton espace personnel. Chaque fichier va dans le dossier de sa matière.',
  G([('p', 'Espace personnel'), ('te', 'Technologie'), ('ma', 'Mathématiques'), ('ph', 'Photos'),
     ('f1', 'expose_velo_techno.odp'), ('f2', 'exercices_fractions.odt'), ('f3', 'sortie_scolaire.jpg'), ('f4', 'tp_reseau_techno.odt'), ('f5', 'brevet_blanc_maths.pdf'),
     ('cor', 'Corbeille du voisin')],
    [T('cont', 'contient', et=False)],
    [('p', 'te', 'cont'), ('p', 'ma', 'cont'), ('p', 'ph', 'cont'), ('te', 'f1', 'cont'), ('te', 'f4', 'cont'), ('ma', 'f2', 'cont'), ('ma', 'f5', 'cont'), ('ph', 'f3', 'cont')]),
  'L’espace contient trois dossiers. Technologie : l’exposé et le TP. Mathématiques : fractions et brevet blanc. Photos : la sortie.')

D('02_tp_securite_routiere.html', 'Défi final : construis les chaînes du freinage ABS',
  'Construis la chaîne d’énergie du freinage et la chaîne d’information de l’ABS.',
  G([('pied', 'Pied du conducteur'), ('ped', 'Pédale de frein'), ('mc', 'Maître-cylindre'), ('blo', 'Bloc hydraulique ABS'), ('etr', 'Étriers'), ('dis', 'Disques'),
     ('cap', 'Capteurs de vitesse des roues'), ('cal', 'Calculateur ABS'), ('voy', 'Voyant au tableau de bord'), ('auto', 'Autoradio'), ('ess', 'Essuie-glace')],
    [ME, T('hy', 'pression du liquide'), INF],
    [('pied', 'ped', 'me'), ('ped', 'mc', 'me'), ('mc', 'blo', 'hy'), ('blo', 'etr', 'hy'), ('etr', 'dis', 'me'), ('cap', 'cal', 'in'), ('cal', 'blo', 'in'), ('cal', 'voy', 'in')]),
  'Énergie : pied → pédale → maître-cylindre → (liquide) bloc ABS → étriers → disques. Information : capteurs → calculateur → bloc ABS et voyant.')

D('02_tp_station_meteo.html', 'Défi final : construis les chaînes de la station météo',
  'Construis la chaîne d’information et la chaîne d’énergie de la station, jusqu’au site internet.',
  G([('ane', 'Anémomètre'), ('the', 'Capteur de température'), ('plu', 'Pluviomètre'), ('car', 'Carte électronique'), ('ecr', 'Écran'), ('emt', 'Émetteur radio'), ('site', 'Site météo'),
     ('pan', 'Panneau solaire'), ('bat', 'Batterie'), ('par', 'Parapluie')],
    [INF, EL],
    [('ane', 'car', 'in'), ('the', 'car', 'in'), ('plu', 'car', 'in'), ('car', 'ecr', 'in'), ('car', 'emt', 'in'), ('emt', 'site', 'in'), ('pan', 'bat', 'el'), ('bat', 'car', 'el')]),
  'Information : capteurs → carte → écran et émetteur → site météo. Énergie : panneau → batterie → carte.')

D('02_tp_studio_code.html', 'Défi final : écris tout le programme de la serre',
  'Arrosage si l’humidité du sol est sous 30 %. Ventilateur si la température dépasse 28 °C. Le programme tourne sans fin.',
  P([('rep', 'répéter indéfiniment', 'ouvre'), ('frep', 'fin répéter', 'ferme'), ('lh', 'lire l’humidité du sol', 'ins'), ('lt', 'lire la température', 'ins'),
     ('sh', 'si humidité < 30 % alors', 'ouvre'), ('st', 'si température > 28 °C alors', 'ouvre'), ('sin', 'sinon', 'milieu'), ('fsi', 'fin si', 'ferme'),
     ('vo', 'ouvrir la vanne d’arrosage', 'ins'), ('vf', 'fermer la vanne d’arrosage', 'ins'), ('v1', 'allumer le ventilateur', 'ins'), ('v0', 'éteindre le ventilateur', 'ins'),
     ('x1', 'si humidité > 30 % alors', 'ouvre'), ('x2', 'arroser pendant 2 heures', 'ins')],
    ['rep', 'lh', 'sh', 'vo', 'sin', 'vf', 'fsi', 'lt', 'st', 'v1', 'sin', 'v0', 'fsi', 'frep'],
    [['rep', 'lt', 'st', 'v1', 'sin', 'v0', 'fsi', 'lh', 'sh', 'vo', 'sin', 'vf', 'fsi', 'frep']]),
  'répéter : lire l’humidité ; si < 30 % ouvrir la vanne, sinon fermer ; lire la température ; si > 28 °C ventilateur, sinon l’éteindre.')

D('02_tp_domespace.html', 'Défi final : construis les chaînes de la maison qui suit le soleil',
  'Construis la chaîne d’énergie, du réseau jusqu’à la maison qui pivote, et la chaîne d’information.',
  G([('res', 'Réseau électrique 230 V'), ('cart', 'Carte de commande'), ('mot', 'Moteur'), ('red', 'Réducteur'), ('cou', 'Couronne de la maison'),
     ('lum', 'Capteurs de lumière'), ('fdc', 'Capteur de fin de course'), ('chau', 'Chaudière'), ('vel', 'Vélo')],
    [EL, ME, INF],
    [('res', 'cart', 'el'), ('cart', 'mot', 'el'), ('mot', 'red', 'me'), ('red', 'cou', 'me'), ('lum', 'cart', 'in'), ('fdc', 'cart', 'in')]),
  'Énergie : réseau → carte → moteur (électrique) → réducteur → couronne (mécanique). Information : capteurs de lumière et de fin de course → carte.')

D('02_tp_dd_carnet.html', 'Défi final : construis le cycle de vie du jean',
  'Relie les étapes du cycle de vie du jean dans l’ordre, puis la boucle de seconde vie.',
  G([('cot', 'Champ de coton'), ('usi', 'Usine textile'), ('car', 'Cargo'), ('lav', 'Portés et lavés'), ('col', 'Conteneur de collecte'), ('iso', 'Isolant pour maisons'),
     ('pet', 'Puits de pétrole')],
    [T('suiv', 'étape suivante', et=False)],
    [('cot', 'usi', 'suiv'), ('usi', 'car', 'suiv'), ('car', 'lav', 'suiv'), ('lav', 'col', 'suiv'), ('col', 'iso', 'suiv')]),
  'Matière première (coton) → fabrication → transport → utilisation → collecte → seconde vie en isolant.')

D('02_tp_lecture_plan.html', 'Défi final : construis le graphe du palier lisse',
  'Relie chaque pièce du palier à sa matière, puis relie les pièces par leurs liaisons. La vis fait partie de l’encastrement.',
  G([('c1', '1 Corps'), ('a2', '2 Arbre'), ('s3', '3 Coussinet'), ('k4', '4 Couvercle'), ('v5', '5 Vis CHc M6'),
     ('gjl', 'EN-GJL-200'), ('cu', 'CuSn8'), ('c45', 'C 45'), ('c35', 'C 35'), ('s235', 'S235'), ('pa', 'PA 6')],
    [T('mat', 'est en', et=False), T('enc', 'encastrement', False), T('piv', 'pivot', False)],
    [('c1', 'gjl', 'mat'), ('k4', 'gjl', 'mat'), ('s3', 'cu', 'mat'), ('a2', 'c45', 'mat'), ('v5', 'c35', 'mat'),
     ('c1', 'k4', 'enc'), ('c1', 's3', 'enc'), ('s3', 'a2', 'piv')]),
  'Matières : corps et couvercle en fonte EN-GJL-200, coussinet en bronze CuSn8, arbre en C 45, vis en C 35. Liaisons : corps–couvercle et corps–coussinet encastrement, coussinet–arbre pivot.')

D('02_tp_materiaux.html', 'Défi final : construis la carte des familles de matériaux',
  'Relie chaque matériau à sa famille. Toutes les familles servent.',
  G([('met', 'Métaux', CERCLE), ('pol', 'Matières plastiques', CERCLE), ('cer', 'Céramiques et verres', CERCLE), ('org', 'Matériaux organiques', CERCLE), ('com', 'Composites', CERCLE),
     ('ac', 'Acier'), ('al', 'Aluminium'), ('pvc', 'PVC'), ('pe', 'Polyéthylène'), ('ver', 'Verre'), ('por', 'Porcelaine'), ('che', 'Chêne'), ('cuir', 'Cuir'), ('car', 'Fibre de carbone'), ('fv', 'Fibre de verre et résine')],
    [T('fam', 'appartient à', et=False)],
    [('ac', 'met', 'fam'), ('al', 'met', 'fam'), ('pvc', 'pol', 'fam'), ('pe', 'pol', 'fam'), ('ver', 'cer', 'fam'), ('por', 'cer', 'fam'), ('che', 'org', 'fam'), ('cuir', 'org', 'fam'), ('car', 'com', 'fam'), ('fv', 'com', 'fam')]),
  'Métaux : acier, aluminium. Plastiques : PVC, polyéthylène. Céramiques et verres : verre, porcelaine. Organiques : chêne, cuir. Composites : carbone, fibre de verre.')

D('02_tp_station_meteo_v3.html', 'Défi final : construis l’algorigramme de l’alerte vent',
  'La station mesure le vent sans arrêt. Au-dessus de 60 km/h, elle affiche et envoie une alerte.',
  ALG([('d', 'Début', 'debut'), ('mes', 'Mesurer la vitesse du vent', 'action'), ('t', 'Vent > 60 km/h ?', 'test'), ('aff', 'Afficher la vitesse', 'action'),
       ('al', 'Afficher l’alerte', 'action'), ('env', 'Envoyer l’alerte au centre régional', 'action'), ('x1', 'Mesurer la pluie au thermomètre', 'action'), ('x2', 'Fin', 'debut')],
      [('d', 'mes', 's'), ('mes', 't', 's'), ('t', 'aff', 'non'), ('aff', 'mes', 's'), ('t', 'al', 'oui'), ('al', 'env', 's'), ('env', 'mes', 's')]),
  'Mesurer → test. Non : afficher la vitesse et remesurer. Oui : afficher l’alerte, l’envoyer, puis remesurer. Pas de fin : la station surveille toujours.')

D('02_tp_calcul_litteral.html', 'Défi final : développe, réduis et calcule de A à Z',
  'E = (2x + 3)(x − 4) − 2(x − 1). Écris toutes les étapes, puis calcule E pour x = 2.',
  LIGNES('E = (2x + 3)(x − 4) − 2(x − 1)', 'E = 2x² − 8x + 3x − 12 − 2x + 2', 'E = 2x² − 7x − 10', 'Pour x = 2 : E = 2 × 2² − 7 × 2 − 10', 'E = 8 − 14 − 10', 'E = −16',
         intrus=('E = 2x² − 8x + 3x − 12 − 2x − 2', 'E = 2x² − 9x − 10', 'E = 4 − 14 − 10')),
  'Double distributivité puis −2(x − 1) = −2x + 2. On réduit : 2x² − 7x − 10. Pour x = 2 : 8 − 14 − 10 = −16.')

D('02_tp_equations.html', 'Défi final : résous un problème de A à Z',
  'Cinéma : formule A à 30 € puis 5 € la séance, formule B à 8 € la séance. Pour combien de séances les deux formules coûtent-elles autant ?',
  LIGNES('Soit x le nombre de séances', '30 + 5x = 8x', '30 = 8x − 5x', '30 = 3x', 'x = 30 ÷ 3 = 10', 'Vérification : 30 + 5 × 10 = 80 et 8 × 10 = 80',
         intrus=('30 = 13x', 'x = 30 − 3 = 27', '35x = 8x')),
  'On égale les deux prix : 30 + 5x = 8x. On retire 5x : 30 = 3x, donc x = 10. Les deux formules coûtent 80 € pour 10 séances.')

# =================================================== BIM
D('02_tp_bim_1_crapauduc.html', 'Défi final : écris le phasage complet de la pose',
  'Range toutes les étapes du chantier du crapauduc, de la préparation au remblai. Le réseau électrique passe dessous.',
  P([(k, t, 'ins') for k, t in [('dict', 'Déclarer les travaux et repérer les réseaux (DT-DICT)'), ('imp', 'Implanter le tracé sur le terrain'), ('ter', 'Terrasser la tranchée'),
     ('fou', 'Protéger le fourreau électrique'), ('lit', 'Réaliser le lit de pose'), ('u', 'Poser les éléments en U'), ('dal', 'Poser les dalles de couverture'), ('rem', 'Remblayer et compacter'),
     ('x1', 'Couler la chaussée avant de terrasser'), ('x2', 'Couper le fourreau électrique')]],
    ['dict', 'imp', 'ter', 'fou', 'lit', 'u', 'dal', 'rem'], [['imp', 'dict', 'ter', 'fou', 'lit', 'u', 'dal', 'rem']],
    titre_blocs='Étapes disponibles', aide='Clique les étapes dans l’ordre. Attention aux intrus.'),
  'DT-DICT et implantation → terrassement → protection du fourreau → lit de pose → éléments en U → dalles → remblai.')

CYCLE_T = [T('vhp', 'vapeur HP'), T('lhp', 'liquide HP'), T('mbp', 'mélange BP'), T('vbp', 'vapeur BP')]
D('02_tp_bim_2_maison.html', 'Défi final : construis le circuit frigorifique de la pompe à chaleur',
  'La maison est chauffée par une pompe à chaleur air-eau. Construis son circuit frigorifique en mode chauffage.',
  G([('cp', 'Compresseur'), ('cd', 'Condenseur (module intérieur)'), ('dt', 'Détendeur'), ('ev', 'Évaporateur (unité extérieure)'), ('rad', 'Radiateur'), ('bal', 'Ballon d’eau chaude')],
    CYCLE_T, [('cp', 'cd', 'vhp'), ('cd', 'dt', 'lhp'), ('dt', 'ev', 'mbp'), ('ev', 'cp', 'vbp')]),
  'Compresseur → condenseur (vapeur HP) → détendeur (liquide HP) → évaporateur (mélange BP) → compresseur (vapeur BP). Le condenseur chauffe l’eau de la maison.')

D('02_tp_bim_3_bureaux.html', 'Défi final : construis le circuit d’air de la centrale de traitement d’air',
  'Construis le trajet de l’air dans les bureaux : de la prise d’air neuf jusqu’au rejet, en passant par la CTA.',
  G([('pan', 'Prise d’air neuf'), ('cta', 'Centrale de traitement d’air'), ('gs', 'Gaines de soufflage'), ('bur', 'Bureaux'), ('gr', 'Gaines de reprise'), ('rej', 'Bouche de rejet'),
     ('chd', 'Chaudière gaz'), ('fen', 'Fenêtre ouverte')],
    [T('neuf', 'air neuf'), T('souf', 'air soufflé'), T('rep', 'air repris'), T('rejt', 'air rejeté')],
    [('pan', 'cta', 'neuf'), ('cta', 'gs', 'souf'), ('gs', 'bur', 'souf'), ('bur', 'gr', 'rep'), ('gr', 'cta', 'rep'), ('cta', 'rej', 'rejt')]),
  'Air neuf → CTA → gaines → bureaux (air soufflé) → reprise → CTA (air repris) → rejet. La CTA récupère la chaleur de l’air repris.')

D('02_tp_bim_4_superette.html', 'Défi final : construis le circuit frigorifique de la vitrine',
  'Construis tout le circuit de la vitrine réfrigérée, avec la bouteille liquide et le filtre déshydrateur.',
  G([('cp', 'Compresseur'), ('cd', 'Condenseur'), ('bl', 'Bouteille liquide'), ('fd', 'Filtre déshydrateur'), ('dt', 'Détendeur'), ('ev', 'Évaporateur de la vitrine'),
     ('rad', 'Radiateur'), ('vent', 'Ventilateur de plafond')],
    CYCLE_T, [('cp', 'cd', 'vhp'), ('cd', 'bl', 'lhp'), ('bl', 'fd', 'lhp'), ('fd', 'dt', 'lhp'), ('dt', 'ev', 'mbp'), ('ev', 'cp', 'vbp')]),
  'Compresseur → condenseur (vapeur HP) → bouteille → filtre → détendeur (liquide HP) → évaporateur (mélange BP) → compresseur (vapeur BP).')

# =================================================== 3e Normes
D('02_tp_normes_3e_a.html', 'Défi final : étudie l’ajustement Ø20 H7/g6 de A à Z',
  'Alésage Ø20 H7 (0 ; +0,021). Arbre Ø20 g6 (−0,020 ; −0,007). Écris toute l’étude dans l’ordre.',
  LIGNES('Alésage : ES = +0,021 et EI = 0', 'Arbre : es = −0,007 et ei = −0,020', 'Jeu maxi = ES − ei = 0,021 + 0,020 = 0,041 mm',
         'Jeu mini = EI − es = 0 + 0,007 = 0,007 mm', 'Jeu mini > 0 : c’est un ajustement avec jeu',
         intrus=('Jeu maxi = ES − es = 0,028 mm', 'Jeu mini < 0 : c’est un ajustement serré')),
  'Jeu maxi = 0,021 − (−0,020) = 0,041 mm. Jeu mini = 0 − (−0,007) = 0,007 mm. Le jeu est toujours positif : ajustement avec jeu (glissant).')

D('02_tp_normes_3e_b.html', 'Défi final : spécifie la plaque de A à Z',
  'La face de dessous est la référence A. Relie chaque élément à sa tolérance, et chaque tolérance à sa référence.',
  G([('dess', 'Face de dessous'), ('dsus', 'Face de dessus'), ('trou', 'Axe du trou Ø10'), ('cote', 'Face de côté'),
     ('A', 'Référence A', CERCLE), ('pla', 'Planéité 0,05'), ('par', 'Parallélisme 0,1 | A'), ('per', 'Perpendicularité Ø0,05 | A'), ('cyl', 'Cylindricité 0,02'), ('cir', 'Circularité 0,01')],
    [T('tol', 'tolérancé par'), T('ref', 'par rapport à', tr='tirets'), T('est', 'est la référence')],
    [('dess', 'A', 'est'), ('dess', 'pla', 'tol'), ('dsus', 'par', 'tol'), ('par', 'A', 'ref'), ('trou', 'per', 'tol'), ('per', 'A', 'ref')]),
  'La face de dessous est la référence A et doit être plane. Le dessus est parallèle à A. L’axe du trou est perpendiculaire à A (zone cylindrique Ø0,05).')

D('02_tp_normes_3e_c.html', 'Défi final : construis le tableau des désignations',
  'Relie chaque désignation normalisée au matériau qu’elle désigne. Deux matériaux n’ont pas de désignation.',
  G([('s235', 'S235'), ('c45', 'C45'), ('crmo', '42CrMo4'), ('x5', 'X5CrNi18-10'), ('gjl', 'EN-GJL-250'), ('gjs', 'EN-GJS-400-15'), ('aw', 'EN AW-6060'), ('cuzn', 'CuZn39Pb3'),
     ('m1', 'Acier de construction'), ('m2', 'Acier non allié pour traitement'), ('m3', 'Acier faiblement allié'), ('m4', 'Acier inoxydable'), ('m5', 'Fonte grise'),
     ('m6', 'Fonte à graphite sphéroïdal'), ('m7', 'Aluminium de profilé'), ('m8', 'Laiton'), ('m9', 'Bronze'), ('m10', 'Polyamide')],
    [T('des', 'désigne', et=False)],
    [('s235', 'm1', 'des'), ('c45', 'm2', 'des'), ('crmo', 'm3', 'des'), ('x5', 'm4', 'des'), ('gjl', 'm5', 'des'), ('gjs', 'm6', 'des'), ('aw', 'm7', 'des'), ('cuzn', 'm8', 'des')]),
  'S235 construction ; C45 non allié ; 42CrMo4 faiblement allié ; X5CrNi18-10 inox ; GJL fonte grise ; GJS graphite sphéroïdal ; AW aluminium ; CuZn laiton.')

D('02_tp_normes_3e_d.html', 'Défi final : construis la nomenclature des composants',
  'Relie chaque désignation au composant normalisé qu’elle désigne. Deux composants sont en trop.',
  G([('d1', 'Vis CHc M6-20'), ('d2', 'Vis H M10-40'), ('d3', 'Écrou H M8'), ('d4', 'Goupille élastique 4 × 20'), ('d5', 'Roulement 6204'), ('d6', 'Clavette A 8 × 7 × 30'),
     ('c1', 'Vis à tête cylindrique à six pans creux'), ('c2', 'Vis à tête hexagonale'), ('c3', 'Écrou hexagonal'), ('c4', 'Tube fendu'), ('c5', 'Roulement à billes à contact radial'),
     ('c6', 'Clavette parallèle à bouts ronds'), ('c7', 'Écrou à oreilles'), ('c8', 'Rondelle plate')],
    [T('des', 'désigne', et=False)],
    [('d1', 'c1', 'des'), ('d2', 'c2', 'des'), ('d3', 'c3', 'des'), ('d4', 'c4', 'des'), ('d5', 'c5', 'des'), ('d6', 'c6', 'des')]),
  'CHc : six pans creux. H : tête hexagonale. Écrou H : hexagonal. Goupille élastique : tube fendu. 6204 : billes à contact radial. Clavette forme A : bouts ronds.')

# =================================================== SI mécanique
D('02_tp_meca_axe.html', 'Défi final : écris l’algorithme de dimensionnement de l’axe',
  'Écris la démarche complète, avec la boucle : on recommence tant que le moteur choisi ne convient pas.',
  P([('p', 'choisir le pas p de la vis', 'ins'), ('k', 'calculer k = p ÷ 2π', 'ins'), ('rep', 'répéter jusqu’à ce que le moteur convienne', 'ouvre'), ('frep', 'fin répéter', 'ferme'),
     ('j', 'calculer J_éq = J_moteur + J_vis + M·k²', 'ins'), ('c', 'calculer C = J_éq·ω̇ + k·F ÷ η', 'ins'), ('cat', 'choisir au catalogue un moteur de couple ≥ C', 'ins'),
     ('x1', 'calculer J_éq = J_moteur + M ÷ k²', 'ins'), ('x2', 'calculer C = k·F × η', 'ins')],
    ['p', 'k', 'rep', 'j', 'c', 'cat', 'frep']),
  'k = p/2π ; J_éq ramène la masse M par M·k² ; C = J_éq·ω̇ + k·F/η. Le moteur choisi modifie J_moteur : on boucle jusqu’à ce que le couple convienne.')

D('02_tp_meca_cinematique.html', 'Défi final : construis le graphe des liaisons du moteur',
  'Construis le graphe des liaisons du système bielle-manivelle du moteur. Le volant est fixé sur le vilebrequin.',
  G([('bat', 'Carter (bâti)', CERCLE), ('vil', 'Vilebrequin + volant', CERCLE), ('bie', 'Bielle', CERCLE), ('pis', 'Piston', CERCLE), ('vol', 'Volant seul', CERCLE), ('sou', 'Soupape', CERCLE)],
    LIA, [('bat', 'vil', 'pivot'), ('vil', 'bie', 'pivot'), ('bie', 'pis', 'pivot'), ('pis', 'bat', 'pg')]),
  'Carter–vilebrequin : pivot. Vilebrequin–bielle : pivot (maneton). Bielle–piston : pivot (axe de piston). Piston–carter : pivot glissant (cylindre).')

D('02_tp_meca_cotation.html', 'Défi final : résous la chaîne de cotes de A à Z',
  'J = A − B − C avec A = 50 (+0,2 ; −0,1), B = 30 ± 0,1, C = 20 (0 ; −0,1). Écris toute l’étude.',
  LIGNES('J = A − B − C', 'J maxi = A maxi − B mini − C mini', 'J maxi = 50,2 − 29,9 − 19,9 = 0,4 mm', 'J mini = A mini − B maxi − C maxi',
         'J mini = 49,9 − 30,1 − 20 = −0,2 mm', 'J mini < 0 : risque de serrage, condition non garantie',
         intrus=('J maxi = A maxi − B maxi − C maxi', 'J mini = 49,9 − 30,1 − 20 = 0,2 mm')),
  'Pour J maxi : A au maxi, B et C au mini. Pour J mini : l’inverse. J mini = −0,2 mm < 0 : il faut resserrer les tolérances.')

D('02_tp_meca_dynamique.html', 'Défi final : résous le démarrage du chariot de A à Z',
  'Chariot de 250 kg, effort moteur 600 N, frottement 100 N. Écris la résolution jusqu’au temps pour atteindre 4 m/s.',
  LIGNES('Isoler le chariot', 'Bilan : poids, action du sol, effort moteur F, frottement f', 'Théorème de la résultante dynamique sur x : F − f = m·a',
         'a = (600 − 100) ÷ 250 = 2 m/s²', 'Mouvement uniformément accéléré : v = a·t', 't = 4 ÷ 2 = 2 s',
         intrus=('Principe fondamental de la statique : F − f = 0', 'a = (600 + 100) ÷ 250 = 2,8 m/s²')),
  'TRD : F − f = m·a donc a = 500 ÷ 250 = 2 m/s². Départ arrêté : t = v ÷ a = 2 s.')

D('02_tp_meca_energetique.html', 'Défi final : construis la chaîne de puissance du treuil',
  'Du réseau jusqu’à la charge : choisis la forme de chaque puissance. N’oublie pas les pertes.',
  G([('res', 'Réseau électrique'), ('mot', 'Moteur'), ('red', 'Réducteur'), ('tam', 'Tambour'), ('ch', 'Charge levée'), ('per', 'Pertes (chaleur)', CERCLE),
     ('bat', 'Batterie de secours'), ('ver', 'Vérin')],
    [T('pe', 'puissance électrique'), T('pr', 'puissance mécanique de rotation'), T('pt', 'puissance mécanique de translation'), T('pq', 'chaleur', tr='tirets')],
    [('res', 'mot', 'pe'), ('mot', 'red', 'pr'), ('red', 'tam', 'pr'), ('tam', 'ch', 'pt'), ('mot', 'per', 'pq'), ('red', 'per', 'pq')]),
  'Électrique → moteur → rotation → réducteur → rotation → tambour → translation de la charge. Le moteur et le réducteur dissipent de la chaleur.')

D('02_tp_meca_frottement.html', 'Défi final : le bloc tient-il ? Résous de A à Z',
  'Bloc posé sur un plan incliné à 20°, coefficient de frottement f = 0,5. Écris toute la démarche.',
  LIGNES('Isoler le bloc', 'Bilan : poids P et action du plan R', 'Équilibre : R est opposée à P, donc verticale',
         'R fait avec la normale un angle égal à α = 20°', 'Angle de frottement : tan φ = f = 0,5, soit φ ≈ 26,6°', 'α ≤ φ : R reste dans le cône, le bloc tient',
         intrus=('tan φ = 1 ÷ f = 2', 'α > φ : le bloc glisse')),
  'R doit être verticale et fait 20° avec la normale. Le cône de frottement a un demi-angle de 26,6° : 20° ≤ 26,6°, le bloc reste immobile.')

D('02_tp_meca_gps.html', 'Défi final : spécifie la bride de A à Z',
  'La face d’appui est la référence A, l’alésage central la référence B. Relie éléments, tolérances et références.',
  G([('app', 'Face d’appui'), ('ale', 'Alésage central'), ('trs', '4 trous de fixation'), ('sup', 'Face supérieure'),
     ('A', 'Référence A', CERCLE), ('B', 'Référence B', CERCLE), ('pla', 'Planéité 0,02'), ('per', 'Perpendicularité Ø0,03 | A'), ('loc', 'Localisation Ø0,1 | A | B'), ('par', 'Parallélisme 0,05 | A'),
     ('sym', 'Symétrie 0,1'), ('cir', 'Circularité 0,01')],
    [T('tol', 'tolérancé par'), T('ref', 'par rapport à', tr='tirets'), T('est', 'est la référence')],
    [('app', 'A', 'est'), ('ale', 'B', 'est'), ('app', 'pla', 'tol'), ('ale', 'per', 'tol'), ('per', 'A', 'ref'), ('trs', 'loc', 'tol'), ('loc', 'A', 'ref'), ('loc', 'B', 'ref'),
     ('sup', 'par', 'tol'), ('par', 'A', 'ref')]),
  'A : face d’appui (plane). B : alésage, perpendiculaire à A. Les 4 trous sont localisés par rapport à A puis B. Le dessus est parallèle à A.')

D('02_tp_meca_hydraulique.html', 'Défi final : construis le circuit hydraulique du vérin',
  'Construis le circuit : moteur, pompe, limiteur de pression, distributeur, vérin et retour au réservoir.',
  G([('mot', 'Moteur électrique'), ('res', 'Réservoir'), ('pom', 'Pompe'), ('lim', 'Limiteur de pression'), ('dis', 'Distributeur 4/3'), ('ver', 'Vérin double effet'),
     ('com', 'Compresseur d’air'), ('bat', 'Batterie')],
    [ME, T('asp', 'aspiration'), T('pre', 'huile sous pression'), T('ret', 'retour au réservoir', tr='tirets')],
    [('mot', 'pom', 'me'), ('res', 'pom', 'asp'), ('pom', 'dis', 'pre'), ('pom', 'lim', 'pre'), ('lim', 'res', 'ret'), ('dis', 'ver', 'pre'), ('ver', 'dis', 'ret'), ('dis', 'res', 'ret')], multi=True),
  'Le moteur entraîne la pompe qui aspire au réservoir. Pression → distributeur → vérin, et limiteur en sécurité. Le vérin renvoie l’huile par le distributeur au réservoir.')

D('02_tp_meca_liaisons.html', 'Défi final : construis un guidage en rotation isostatique',
  'L’arbre est guidé par deux roulements à billes : l’un arrêté axialement, l’autre libre. Le pignon est claveté et arrêté sur l’arbre.',
  G([('bat', 'Bâti', CERCLE), ('arb', 'Arbre', CERCLE), ('pig', 'Pignon', CERCLE), ('cou', 'Couvercle', CERCLE), ('cla', 'Clavette', CERCLE)],
    LIA, [('bat', 'arb', 'rot'), ('bat', 'arb', 'sc'), ('arb', 'pig', 'enc')], multi=True,
    aide='Deux liaisons peuvent relier les mêmes solides. Le couvercle est vissé sur le bâti et la clavette appartient à l’ensemble arbre–pignon.'),
  'Roulement arrêté : rotule. Roulement libre : sphère-cylindre (linéaire annulaire). Ensemble : pivot isostatique (h = 0). Pignon claveté et arrêté : encastrement.')

D('02_tp_meca_materiaux.html', 'Défi final : écris la démarche de choix du matériau du tirant',
  'Tirant de longueur L imposée, effort F, masse la plus faible possible. Écris toute la démarche.',
  LIGNES('Fonction : tirant de longueur L, effort de traction F', 'Objectif : minimiser la masse m = ρ·S·L', 'Contrainte : σ = F ÷ S ≤ Re',
         'Variable libre éliminée : S = F ÷ Re', 'm = F·L·(ρ ÷ Re)', 'Indice de performance à maximiser : Re ÷ ρ', 'Choisir sur la carte d’Ashby le matériau au Re ÷ ρ le plus grand',
         intrus=('Indice de performance à maximiser : E ÷ ρ', 'Objectif : minimiser la section S')),
  'La section libre s’élimine par la contrainte : m = F·L·ρ/Re. On maximise Re/ρ (résistance). E/ρ servirait pour un tirant rigide.')

D('02_tp_meca_rdm.html', 'Défi final : vérifie l’arbre en flexion de A à Z',
  'Arbre de diamètre d sur deux appuis, charge F au milieu, portée L. Écris toute la vérification.',
  LIGNES('Isoler l’arbre : actions aux appuis F ÷ 2', 'Tracer le diagramme du moment fléchissant', 'Mf maxi = F·L ÷ 4 au milieu',
         'Module de flexion : I ÷ v = π·d³ ÷ 32', 'σ maxi = Mf maxi ÷ (I ÷ v)', 'Condition : σ maxi ≤ Re ÷ s',
         intrus=('I ÷ v = π·d⁴ ÷ 64', 'Mf maxi = F·L ÷ 2')),
  'Réactions F/2. Mf maxi = F/2 × L/2 = FL/4. I/v = πd³/32. On compare σ maxi à la résistance pratique Re/s.')

D('02_tp_meca_roulements.html', 'Défi final : écris la démarche de choix du roulement',
  'Roulement à billes, charges Fr et Fa connues, vitesse N en tr/min. Écris toute la démarche.',
  P([('p', 'calculer P = X·Fr + Y·Fa', 'ins'), ('l', 'calculer L10 = (C ÷ P)³ en millions de tours', 'ins'), ('h', 'convertir : L10h = L10 × 10⁶ ÷ (60 × N)', 'ins'),
     ('si', 'si L10h < durée exigée alors', 'ouvre'), ('fsi', 'fin si', 'ferme'), ('cat', 'choisir au catalogue un roulement de charge C plus grande', 'ins'), ('rec', 'recommencer le calcul', 'ins'),
     ('x1', 'calculer L10 = (C ÷ P)^(10/3) pour des billes', 'ins'), ('x2', 'convertir : L10h = L10 × 60 × N', 'ins')],
    ['p', 'l', 'h', 'si', 'cat', 'rec', 'fsi']),
  'Charge équivalente, puis L10 = (C/P)³ pour des billes (10/3 pour des rouleaux), conversion en heures, et changement de roulement si la durée est trop courte.')

D('02_tp_meca_statique.html', 'Défi final : résous la potence de A à Z',
  'Potence articulée au mur en A, tenue par un tirant BD, charge en C. Écris toute la résolution graphique.',
  LIGNES('Isoler le tirant BD : deux forces, portées par la droite (BD)', 'Isoler la potence', 'Bilan : charge en C, action du tirant en B, action du mur en A',
         'Trois forces non parallèles : elles sont concourantes', 'Tracer la direction de A par le point de concours', 'Tracer le triangle des forces fermé', 'Mesurer les intensités à l’échelle',
         intrus=('L’action du mur en A est verticale', 'Les trois forces sont parallèles')),
  'Le tirant est un solide à deux forces : direction BD. Avec la charge, on trouve le point de concours, donc la direction de A, puis le triangle des forces.')

D('02_tp_meca_trains.html', 'Défi final : construis le graphe du train épicycloïdal',
  'Train épicycloïdal à couronne bloquée : relie planétaire, satellites, porte-satellites, couronne et bâti.',
  G([('pla', 'Planétaire', CERCLE), ('sat', 'Satellites', CERCLE), ('ps', 'Porte-satellites', CERCLE), ('cou', 'Couronne', CERCLE), ('bat', 'Bâti', CERCLE), ('cha', 'Chaîne', CERCLE)],
    [T('eng', 'engrène avec', False), T('piv', 'pivot', False), T('enc', 'encastrement', False)],
    [('pla', 'sat', 'eng'), ('sat', 'cou', 'eng'), ('sat', 'ps', 'piv'), ('pla', 'bat', 'piv'), ('ps', 'bat', 'piv'), ('cou', 'bat', 'enc')]),
  'Satellites : engrènent avec planétaire et couronne, pivot sur le porte-satellites. Planétaire et porte-satellites : pivot avec le bâti. Couronne bloquée : encastrement.')

# =================================================== Préparation écrit (sujets 2025-2026)
D('02_tp_capet25_a.html', 'Défi final : construis le diagramme d’états du cycle de coupe',
  'Cycle : attente, avance rapide, coupe, retour. Construis l’état initial, les états et chaque transition avec son événement.',
  G([N('i0', 'état initial', 'init'), N('att', 'Attente', 'etat'), N('ar', 'Avance rapide', 'etat'), N('cou', 'Coupe', 'etat'), N('ret', 'Retour', 'etat'), N('mai', 'Maintenance', 'etat')],
    [T('e0', '(sans événement)', b='ouverte', et=False), T('dcy', 'départ cycle', b='ouverte'), T('cap', 'capteur d’approche', b='ouverte'), T('fc', 'fin de coupe', b='ouverte'),
     T('pos', 'position initiale atteinte', b='ouverte'), T('au', 'arrêt d’urgence', b='ouverte')],
    [('i0', 'att', 'e0'), ('att', 'ar', 'dcy'), ('ar', 'cou', 'cap'), ('cou', 'ret', 'fc'), ('ret', 'att', 'pos')]),
  'Initial → Attente → (départ cycle) Avance rapide → (approche) Coupe → (fin de coupe) Retour → (position initiale) Attente.')

D('02_tp_capet25_b.html', 'Défi final : écris la méthode de la fermeture géométrique',
  'Écris dans l’ordre la méthode complète pour obtenir λ en fonction de β à partir d’une chaîne fermée.',
  LIGNES('Tracer le graphe des liaisons et repérer la chaîne fermée', 'Écrire la fermeture vectorielle : AB + BC + CA = 0', 'Exprimer chaque vecteur dans sa base',
         'Projeter la relation dans la base b₁', 'Obtenir deux équations scalaires', 'Éliminer l’angle intermédiaire avec cos² + sin² = 1', 'Exprimer λ en fonction de β',
         intrus=('Dériver la relation avant de la projeter', 'Écrire le principe fondamental de la statique')),
  'Fermeture vectorielle, projection dans une base, deux équations, élimination de l’inconnue intermédiaire, loi entrée-sortie λ(β).')

D('02_tp_capet25_c.html', 'Défi final : écris la méthode du degré d’hyperstatisme',
  'Écris dans l’ordre la méthode statique complète, jusqu’aux contraintes géométriques à imposer.',
  LIGNES('Tracer le graphe des liaisons', 'Compter le nombre de solides n (bâti compris)', 'Compter les inconnues statiques Ns de toutes les liaisons',
         'Équations disponibles : Es = 6 × (n − 1)', 'Déterminer la mobilité m du mécanisme', 'h = Ns − Es + m', 'h > 0 : imposer h conditions géométriques',
         intrus=('h = Ns + Es − m', 'Équations disponibles : Es = 6 × n')),
  'h = Ns − 6(n − 1) + m. Si h > 0, le modèle est hyperstatique : il faut autant de conditions géométriques (parallélisme, coaxialité…).')

D('02_tp_capet25_d.html', 'Défi final : écris la méthode du théorème de l’énergie cinétique',
  'Écris dans l’ordre la démarche complète pour obtenir le couple moteur.',
  LIGNES('Isoler l’ensemble Σ en mouvement', 'Calculer l’énergie cinétique de chaque solide', 'Ramener tout à l’arbre moteur : Ec = ½·J_éq·ω²',
         'Calculer les puissances des actions extérieures', 'Liaisons parfaites : puissance intérieure nulle', 'Écrire dEc/dt = P_ext + P_int', 'En déduire le couple moteur',
         intrus=('Écrire Ec = J_éq·ω²', 'Les puissances extérieures sont nulles')),
  'Isoler, Ec de chaque solide, inertie équivalente, puissances extérieures et intérieures, TEC dEc/dt = ΣP, puis le couple moteur.')

D('02_tp_capet25_e.html', 'Défi final : écris la vérification de l’axe en flexion',
  'Écris dans l’ordre la démarche complète de vérification de la résistance de l’axe.',
  LIGNES('Modéliser l’axe en poutre et préciser les hypothèses', 'Déterminer les actions aux liaisons', 'Écrire le torseur de cohésion le long de l’axe',
         'Repérer le moment de flexion maximal', 'Calculer I/v = π·d³ ÷ 32', 'σ maxi = Mf maxi ÷ (I/v)', 'Comparer à la limite élastique avec le coefficient de sécurité',
         intrus=('Calculer I0 = π·d⁴ ÷ 32 pour la flexion', 'σ maxi = Mf maxi × (I/v)')),
  'Hypothèses de poutre, actions aux liaisons, torseur de cohésion, Mf maxi, I/v = πd³/32, σ maxi, comparaison à Re/s.')

D('02_tp_capet26_a.html', 'Défi final : écris la méthode de choix du motoréducteur',
  'Écris dans l’ordre la démarche complète, du régime permanent au choix dans le catalogue.',
  LIGNES('Isoler l’ensemble mobile et faire le bilan des actions', 'Régime permanent : écrire l’équilibre et l’effort utile', 'Relier vitesse du chariot et vitesse moteur',
         'Calculer le couple moteur en régime permanent avec le rendement', 'Régime transitoire : appliquer le TEC avec l’inertie équivalente', 'Calculer le couple maxi au démarrage',
         'Choisir au catalogue un motoréducteur qui couvre ces deux couples', intrus=('Ignorer le rendement de la transmission', 'Choisir le moteur avant de calculer')),
  'Permanent puis transitoire : couple utile divisé par le rendement, puis couple dynamique avec J_éq. Le motoréducteur doit couvrir les deux cas.')

D('02_tp_capet26_b.html', 'Défi final : écris la méthode de l’inertie équivalente',
  'Écris dans l’ordre la démarche pour ramener toute l’inertie du système sur l’arbre moteur.',
  LIGNES('Justifier la forme diagonale par les symétries', 'Calculer J de la scie : m·R² ÷ 2', 'Écrire l’énergie cinétique de chaque ensemble',
         'Exprimer chaque vitesse en fonction de ωm', 'Sommer les énergies : Ec = ½·J_éq·ωm²', 'Identifier J_éq',
         intrus=('Calculer J de la scie : m·R²', 'Ajouter les inerties sans les rapports de vitesse')),
  'Disque plein : J = mR²/2. Chaque inertie est ramenée par le carré du rapport de vitesses : J_éq = ΣJ·(ω/ωm)².')

D('02_tp_capet26_c.html', 'Défi final : écris la vérification en torsion',
  'Écris dans l’ordre la démarche complète, jusqu’à la conclusion sur l’exigence.',
  LIGNES('Écrire le torseur de cohésion : seul Mt est non nul', 'Conclure : sollicitation de torsion simple', 'Calculer I0 = π·d⁴ ÷ 32',
         'Angle unitaire : θ = Mt ÷ (G·I0)', 'Déformation angulaire : Δφ = θ·L', 'Ajouter le décalage de l’accouplement', 'Comparer à l’exigence',
         intrus=('Angle unitaire : θ = Mt ÷ (E·I0)', 'Calculer I0 = π·d³ ÷ 16')),
  'Torsion simple : θ = Mt/(G·I0) avec I0 = πd⁴/32 (module G, pas E). On cumule la déformation de l’arbre et celle de l’accouplement.')

D('02_tp_capet26_d.html', 'Défi final : construis le schéma-bloc de l’asservissement',
  'Construis le schéma-bloc fonctionnel de l’asservissement de vitesse, avec la boucle de retour du codeur.',
  G([('cons', 'Consigne de vitesse'), ('ada', 'Adaptateur'), ('comp', 'Comparateur', CERCLE), ('cor', 'Correcteur'), ('var', 'Variateur'), ('mot', 'Moteur'), ('red', 'Réducteur'),
     ('rou', 'Rouleau'), ('cod', 'Codeur'), ('ecr', 'Écran'), ('ver', 'Vérin')],
    [T('sig', 'signal'), T('err', 'écart'), T('mes', 'mesure (−)', tr='tirets')],
    [('cons', 'ada', 'sig'), ('ada', 'comp', 'sig'), ('comp', 'cor', 'err'), ('cor', 'var', 'sig'), ('var', 'mot', 'sig'), ('mot', 'red', 'sig'), ('red', 'rou', 'sig'), ('mot', 'cod', 'sig'), ('cod', 'comp', 'mes')]),
  'Consigne → adaptateur → comparateur → (écart) correcteur → variateur → moteur → réducteur → rouleau. Le codeur sur le moteur renvoie la mesure au comparateur.')

D('02_tp_capet26_e.html', 'Défi final : spécifie le porte-scie de A à Z',
  'Face d’appui : référence A. Centrage : référence B. Relie éléments, tolérances et références.',
  G([('app', 'Face d’appui'), ('cen', 'Centrage du moteur'), ('tro', '4 trous Ø9'), ('A', 'Référence A', CERCLE), ('B', 'Référence B', CERCLE),
     ('pla', 'Planéité 0,05'), ('per', 'Perpendicularité Ø0,1 | A'), ('loc', 'Localisation Ø0,1 | A | B'), ('cir', 'Circularité 0,01'), ('par', 'Parallélisme 0,2 | A')],
    [T('tol', 'tolérancé par'), T('ref', 'par rapport à', tr='tirets'), T('est', 'est la référence')],
    [('app', 'A', 'est'), ('cen', 'B', 'est'), ('app', 'pla', 'tol'), ('cen', 'per', 'tol'), ('per', 'A', 'ref'), ('tro', 'loc', 'tol'), ('loc', 'A', 'ref'), ('loc', 'B', 'ref')]),
  'A : face d’appui plane. B : centrage perpendiculaire à A. Les 4 trous Ø9 sont localisés par rapport à A puis B.')

# =================================================== Lycée SI cotation
D('02_tp_si_cotation.html', 'Défi final : spécifie le support de A à Z',
  'Face de base : référence A. Rainure : plan médian à symétriser par rapport à l’alésage, référence B. Relie tout.',
  G([('bas', 'Face de base'), ('ale', 'Alésage Ø20'), ('rai', 'Rainure'), ('sup', 'Face supérieure'),
     ('A', 'Référence A', CERCLE), ('B', 'Référence B', CERCLE), ('pla', 'Planéité 0,03'), ('per', 'Perpendicularité Ø0,02 | A'), ('sym', 'Symétrie 0,1 | B'), ('par', 'Parallélisme 0,05 | A'),
     ('rec', 'Rectitude 0,01'), ('coa', 'Coaxialité Ø0,05')],
    [T('tol', 'tolérancé par'), T('ref', 'par rapport à', tr='tirets'), T('est', 'est la référence')],
    [('bas', 'A', 'est'), ('ale', 'B', 'est'), ('bas', 'pla', 'tol'), ('ale', 'per', 'tol'), ('per', 'A', 'ref'), ('rai', 'sym', 'tol'), ('sym', 'B', 'ref'), ('sup', 'par', 'tol'), ('par', 'A', 'ref')]),
  'A : base plane. B : axe de l’alésage, perpendiculaire à A. Rainure symétrique par rapport à B. Dessus parallèle à A.')
