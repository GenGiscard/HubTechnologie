# Contenu supplémentaire des TP SysML (version longue) : 2e objet approfondi, 3e objet (arrosage automatique).
# Toutes les réponses sont vérifiables sur le diagramme affiché.
VF = ['Vrai', 'Faux']
EXTRA = {
# =====================================================================
'req': dict(
 lecture=dict(modele='req_trott', items=[
  ('Quelle est la vitesse maximale exigée ?', ['25 km/h', '15 km/h', '4 km/h'], 0),
  ('Quel bloc satisfait l’exigence de freinage ?', ['Frein à disque', 'Moteur', 'Guidon'], 0),
  ('Quel est l’identifiant de l’exigence de masse ?', ['1.3', '1.2', '1'], 0),
  ('Combien d’exigences sont contenues dans l’exigence 1 ?', ['3', '2', '4'], 0),
  ('Quelle exigence n’a encore aucun bloc qui la satisfait ?', ['Masse (1.3)', 'Vitesse (1.1)', 'Freinage (1.2)'], 0)]),
 cliquer2=[('Clique l’exigence qui limite la vitesse.', 'e1'), ('Clique le bloc qui satisfait le freinage.', 'b2'),
  ('Clique l’exigence que l’on vérifie avec une balance.', 'e3'), ('Clique l’exigence qui contient toutes les autres.', 'e0')],
 erreur2=dict(modele='req_trott', remplis={'e2': 'Bien freiner'}, cible='e2', expl='« Bien freiner » ne se mesure pas : il faut une distance, comme 4 m.'),
 vf=[('Une exigence doit pouvoir se vérifier.', 0), ('« Être joli » est une bonne exigence.', 1),
  ('L’exigence 1.2 est contenue dans l’exigence 1.', 0), ('La flèche «satisfy» part de l’exigence vers le bloc.', 1),
  ('Un critère chiffré permet de vérifier par une mesure.', 0), ('Le cadre « req » signifie « requête ».', 1)],
 classer2=dict(consigne='Avec quel instrument vérifier chaque exigence ? Clique le bon.', cats=['Balance', 'Chronomètre', 'Sonomètre'], items=[
  ('Peser moins de 15 kg', 0), ('Nettoyer 90 min sans recharge', 1), ('Bruit inférieur à 65 dB', 2),
  ('Masse inférieure à 3,5 kg', 0), ('Arroser 20 min au plus', 1), ('Moins de 40 dB la nuit', 2)]),
 lecture3=dict(modele='req_arro', items=[
  ('Quelle exigence fixe une durée ?', ['1.1 Durée', '1.2 Autonomie', '1.3 Débit'], 0),
  ('Quel bloc satisfait l’exigence d’autonomie ?', ['Piles', 'Programmateur', 'Électrovanne'], 0),
  ('Combien de temps l’appareil doit-il tenir sur piles ?', ['6 mois', '20 min', '15 jours'], 0),
  ('Quel bloc satisfait l’exigence de débit ?', ['Électrovanne', 'Piles', 'Programmateur'], 0)]),
 completer3=dict(modele='req_arro', trous=['e2', 'e3', 'b1', 'b3'], etiq=['Fonctionner 6 mois sur piles', 'Débit inférieur à 15 L/min', 'Programmateur', 'Électrovanne', 'Arroser joliment', 'Jardinier']),
 erreur3=dict(modele='req_arro', remplis={'b3': 'Jardinier'}, cible='b3', expl='Le jardinier est un acteur extérieur, pas un bloc du système : c’est l’électrovanne qui règle le débit.'),
 ordre2=dict(consigne='Remets dans l’ordre la démarche pour une exigence.', items=['Écrire l’exigence', 'Fixer un critère chiffré', 'Choisir le bloc qui la satisfait', 'Vérifier par une mesure'])),
# =====================================================================
'uc': dict(
 lecture=dict(modele='uc_portail', items=[
  ('Combien d’acteurs utilisent le portail ?', ['3', '2', '4'], 0),
  ('Qui peut régler la vitesse ?', ['l’installateur', 'le visiteur', 'l’habitant'], 0),
  ('Que peut faire le visiteur ?', ['Sonner à l’interphone', 'Ouvrir le portail', 'Régler la vitesse'], 0),
  ('Combien de cas d’utilisation compte le portail ?', ['3', '2', '4'], 0)]),
 cliquer2=[('Clique l’acteur qui ouvre le portail.', 'a1'), ('Clique le service utilisé par le visiteur.', 'c2'),
  ('Clique l’acteur professionnel.', 'a3'), ('Clique le nom de la frontière du système.', 'sys')],
 erreur2=dict(modele='uc_portail', remplis={'c3': 'Moteur électrique'}, cible='c3', expl='Un moteur est une pièce : le service est « Régler la vitesse ».'),
 vf=[('Un acteur est toujours une personne.', 1), ('Un cas d’utilisation commence par un verbe.', 0),
  ('Les acteurs sont dessinés dans la frontière.', 1), ('Un acteur peut utiliser plusieurs services.', 0),
  ('« Batterie » est un cas d’utilisation.', 1), ('Un trait d’association relie un acteur à un service.', 0)],
 classer2=dict(consigne='Arrosage automatique : acteur, cas d’utilisation ou pièce du système ?', cats=['Acteur', 'Cas d’utilisation', 'Pièce du système'], items=[
  ('Jardinier', 0), ('Programmer l’arrosage', 1), ('Électrovanne', 2), ('Réseau d’eau', 0), ('Consulter l’historique', 1), ('Programmateur', 2)]),
 lecture3=dict(modele='uc_arro', items=[
  ('Quel acteur programme l’arrosage ?', ['le jardinier', 'le réseau d’eau', 'l’électrovanne'], 0),
  ('Combien de services le jardinier utilise-t-il ?', ['3', '4', '1'], 0),
  ('Le réseau d’eau est relié au service :', ['Arroser le jardin', 'Consulter l’historique', 'Programmer l’arrosage'], 0),
  ('Combien de cas d’utilisation compte le système ?', ['4', '2', '3'], 0)]),
 completer3=dict(modele='uc_arro', trous=['a1', 'a2', 'c2', 'c4'], etiq=['Jardinier', 'Réseau d’eau', 'Lancer un arrosage manuel', 'Arroser le jardin', 'Électrovanne', 'Tuyau']),
 erreur3=dict(modele='uc_arro', remplis={'a2': 'Électrovanne'}, cible='a2', expl='L’électrovanne fait partie du système : un acteur est extérieur. Ici, c’est le réseau d’eau.'),
 ordre2=dict(consigne='Remets dans l’ordre la méthode pour lire un diagramme uc.', items=['Lire le nom du système', 'Repérer les acteurs', 'Lire les services', 'Suivre les traits'])),
# =====================================================================
'bdd': dict(
 lecture=dict(modele='bdd_trott', items=[
  ('Combien de roues a la trottinette ?', ['2', '1', '4'], 0),
  ('Quelle est la puissance du moteur ?', ['350 W', '360 Wh', '42 cm'], 0),
  ('Quelle valeur donne l’énergie de la batterie ?', ['360 Wh', '350 W', '8,5 pouces'], 0),
  ('Le losange noir est placé du côté :', ['de la trottinette (le tout)', 'des parties', 'du guidon seulement'], 0)]),
 cliquer2=[('Clique le bloc du système entier.', 'b0'), ('Clique le bloc qui donne la puissance.', 'b2'),
  ('Clique le bloc présent en 2 exemplaires.', 'b3'), ('Clique le bloc dont la largeur est donnée.', 'b4')],
 erreur2=dict(modele='bdd_trott', remplis={'b4': 'Rouler'}, cible='b4', expl='« Rouler » est une action : un bloc est un élément matériel, ici le guidon.'),
 vf=[('Un bloc peut représenter le système entier.', 0), ('Le losange noir est placé côté partie.', 1),
  ('Le chiffre 2 près d’un lien indique 2 exemplaires.', 0), ('« Nettoyer » peut être un bloc.', 1),
  ('Les propriétés donnent des valeurs chiffrées.', 0), ('Le cadre « bdd » montre l’ordre des actions.', 1)],
 classer2=dict(consigne='Nom de bloc ou propriété avec sa valeur ?', cats=['Nom de bloc', 'Propriété (valeur)'], items=[
  ('Batterie', 0), ('capacité = 2600 mAh', 1), ('Électrovanne', 0), ('débit = 15 L/min', 1), ('Guidon', 0), ('largeur = 42 cm', 1)]),
 lecture3=dict(modele='bdd_arro', items=[
  ('Combien de piles faut-il ?', ['2', '1', '4'], 0),
  ('Quelle est la tension d’une pile ?', ['1,5 V', '15 V', '30 V'], 0),
  ('Quel bloc a un débit de 15 L/min ?', ['Électrovanne', 'Programmateur', 'Pile'], 0),
  ('À partir de quel seuil le capteur réagit-il ?', ['30 %', '15 %', '120 %'], 0)]),
 completer3=dict(modele='bdd_arro', trous=['b0', 'b1', 'b3', 'b4'], etiq=['Arrosage automatique', 'Programmateur', 'Capteur d’humidité', 'Pile', 'Arroser', 'Jardinier']),
 erreur3=dict(modele='bdd_arro', remplis={'b1': 'Jardinier'}, cible='b1', expl='Le jardinier est un acteur extérieur : il n’est pas une partie du système.'),
 ordre2=dict(consigne='Range du plus grand ensemble au plus petit élément.', items=['Arrosage automatique', 'Électrovanne', 'Bobine de l’électrovanne'])),
# =====================================================================
'ibd': dict(
 lecture=dict(modele='ibd_lampe', items=[
  ('Quelle partie reçoit la luminosité ?', ['module : Carte Wi-Fi', 'led : DEL', 'pile : Batterie'], 0),
  ('Quel flux va de la carte à la DEL ?', ['énergie électrique', 'luminosité', 'eau'], 0),
  ('De quelle nature est le flux « luminosité » ?', ['information', 'énergie', 'matière'], 0),
  ('Quel est le type de la partie « led » ?', ['DEL', 'Carte Wi-Fi', 'Batterie'], 0)]),
 cliquer2=[('Clique le flux d’information.', 'f3'), ('Clique la partie qui produit la lumière.', 'p3'),
  ('Clique la partie qui stocke l’énergie.', 'p1'), ('Clique la partie qui commande la DEL.', 'p2')],
 erreur2=dict(modele='ibd_lampe', remplis={'f3': 'énergie électrique'}, cible='f3', expl='Le capteur envoie une information, la luminosité : ce n’est pas de l’énergie.'),
 vf=[('Une partie s’écrit « nom : Type ».', 0), ('Un flux de matière transporte de l’énergie électrique.', 1),
  ('« obstacle détecté » est une information.', 0), ('La flèche d’un flux montre son sens.', 0),
  ('Le diagramme ibd montre l’ordre des messages.', 1), ('L’eau qui circule est un flux d’énergie.', 1)],
 classer2=dict(consigne='Arrosage automatique : de quelle nature est chaque flux ?', cats=['Énergie', 'Information', 'Matière'], items=[
  ('humidité du sol', 1), ('eau', 2), ('énergie électrique', 0), ('ordre d’ouverture', 1), ('air aspiré', 2), ('énergie mécanique', 0)]),
 lecture3=dict(modele='ibd_arro', items=[
  ('Quelle information envoie le capteur ?', ['humidité du sol', 'eau', 'énergie électrique'], 0),
  ('Où va l’eau qui sort de la vanne ?', ['vers le tuyau d’arrosage', 'vers les piles', 'vers le capteur'], 0),
  ('Quelle partie fournit l’énergie électrique ?', ['piles : Pile', 'vanne : Électrovanne', 'capteur : Capteur d’humidité'], 0),
  ('Le flux « ordre d’ouverture » est de nature :', ['information', 'matière', 'énergie'], 0)]),
 completer3=dict(modele='ibd_arro', trous=['f1', 'f3', 'f4', 'p3'], etiq=['énergie électrique', 'humidité du sol', 'eau', 'vanne : Électrovanne', 'poussière', 'Arroser']),
 erreur3=dict(modele='ibd_arro', remplis={'f4': 'humidité du sol'}, cible='f4', expl='Entre la vanne et le tuyau circule de l’eau : c’est un flux de matière.'),
 ordre2=dict(consigne='Remets dans l’ordre la chaîne, de la mesure jusqu’à l’eau.', items=['capteur d’humidité', 'programmateur', 'électrovanne', 'tuyau d’arrosage'])),
# =====================================================================
'seq': dict(
 lecture=dict(modele='seq_portail', items=[
  ('Qui envoie le signal radio ?', ['la télécommande', 'l’habitant', 'le portail'], 0),
  ('Quel est le premier message ?', ['appuyer sur le bouton', 'portail ouvert', 'feu orange clignote'], 0),
  ('Quel est le dernier message ?', ['portail ouvert', 'signal radio « ouvrir »', 'appuyer sur le bouton'], 0),
  ('Combien de lignes de vie compte ce scénario ?', ['3', '4', '2'], 0)]),
 cliquer2=[('Clique la ligne de vie de la télécommande.', 'v2'), ('Clique le message envoyé par l’habitant.', 'm1'),
  ('Clique le message « feu orange clignote ».', 'm4'), ('Clique la ligne de vie du portail.', 'v3')],
 erreur2=dict(modele='seq_portail', remplis={'m5': 'appuyer sur le bouton'}, cible='m5', expl='C’est l’habitant qui appuie, au début : ce message ne peut pas venir du portail à la fin.'),
 vf=[('Le temps s’écoule de haut en bas.', 0), ('Un message en pointillés est un retour.', 0),
  ('Le premier message est tout en bas.', 1), ('Une ligne de vie représente un participant.', 0),
  ('Une flèche de message relie deux états.', 1), ('Ce diagramme montre de quoi l’objet est fait.', 1)],
 classer2=dict(consigne='Scénario du robot : qui envoie chaque message ?', cats=['l’utilisateur', 'l’application', 'le robot'], items=[
  ('appuyer sur « Nettoyer »', 0), ('ordre de démarrage', 1), ('état : en cours', 2), ('afficher « nettoyage »', 1), ('nettoyage terminé', 2), ('notification', 1)]),
 lecture3=dict(modele='seq_arro', items=[
  ('Qui envoie « ouvrir la vanne » ?', ['le programmateur', 'le jardinier', 'l’électrovanne'], 0),
  ('Que répond l’électrovanne ?', ['vanne ouverte', 'arrosage terminé', 'programme enregistré'], 0),
  ('Quel message arrive en dernier au jardinier ?', ['arrosage terminé', 'programme enregistré', 'régler 7 h, 20 min'], 0),
  ('« programme enregistré » est :', ['un retour en pointillés', 'un message du jardinier', 'une ligne de vie'], 0)]),
 completer3=dict(modele='seq_arro', trous=['v2', 'm1', 'm3', 'm6'], etiq=['Programmateur', 'régler 7 h, 20 min', 'ouvrir la vanne', 'arrosage terminé', 'Tuyau', 'eau']),
 erreur3=dict(modele='seq_arro', remplis={'m5': 'ouvrir la vanne'}, cible='m5', expl='La vanne est déjà ouverte : à la fin, le programmateur doit la fermer.'),
 ordre2=dict(consigne='Remets les messages de l’arrosage dans l’ordre du temps.', items=['régler 7 h, 20 min', 'programme enregistré', 'ouvrir la vanne', 'vanne ouverte', 'fermer la vanne', 'arrosage terminé'])),
# =====================================================================
'stm': dict(
 lecture=dict(modele='stm_portail', items=[
  ('Quel est l’état de départ du portail ?', ['Fermé', 'Ouvert', 'Ouverture'], 0),
  ('Quel événement fait passer de « Ouvert » à « Fermeture » ?', ['après 30 s', 'bouton appuyé', 'fin de course'], 0),
  ('Après « Ouverture », le portail passe à l’état :', ['Ouvert', 'Fermé', 'Fermeture'], 0),
  ('Combien d’états compte ce diagramme ?', ['4', '5', '3'], 0)]),
 cliquer2=[('Clique l’état où le portail est grand ouvert.', 's3'), ('Clique l’état initial.', 'i0'),
  ('Clique la transition déclenchée par le bouton.', 't1'), ('Clique l’état où le portail se ferme.', 's4')],
 erreur2=dict(modele='stm_portail', remplis={'s2': 'Moteur'}, cible='s2', expl='« Moteur » est une pièce, pas une situation : l’état est « Ouverture ».'),
 vf=[('Un état décrit une situation stable.', 0), ('Le point noir est l’état initial.', 0),
  ('« Batterie » peut être un état.', 1), ('Une transition est déclenchée par un événement.', 0),
  ('Ici, le système peut être dans deux états à la fois.', 1), ('Une transition se dessine avec une flèche.', 0)],
 classer2=dict(consigne='Arrosage et portail : état ou événement ?', cats=['État', 'Événement'], items=[
  ('Attente', 0), ('sol sec', 1), ('Arrosage', 0), ('après 20 min', 1), ('Fermé', 0), ('fin de course', 1)]),
 lecture3=dict(modele='stm_arro', items=[
  ('Quel événement lance la mesure du sol ?', ['il est 7 h', 'sol sec', 'après 20 min'], 0),
  ('Combien de temps dure l’arrosage ?', ['20 min', '7 h', '30 s'], 0),
  ('Après « Fermeture », l’arrosage revient en :', ['Attente', 'Arrosage', 'Mesure du sol'], 0),
  ('Quel est l’état de départ ?', ['Attente', 'Arrosage', 'Fermeture'], 0)]),
 completer3=dict(modele='stm_arro', trous=['s2', 's3', 't2', 't3'], etiq=['Mesure du sol', 'Arrosage', 'sol sec', 'après 20 min', 'Électrovanne', 'Jardinier']),
 erreur3=dict(modele='stm_arro', remplis={'t1': 'Jardinier'}, cible='t1', expl='« Jardinier » n’est pas un événement : la mesure démarre quand il est 7 h.'),
 ordre2=dict(consigne='Remets les états de l’arrosage dans l’ordre d’un cycle.', items=['Attente', 'Mesure du sol', 'Arrosage', 'Fermeture'])),
}
