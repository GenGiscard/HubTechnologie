# Contenus des cours « Comment ça marche ? » — blocs courts, le détail est dans les animations.
OBJETS = {}
OBJETS['serrure'] = dict(
 titre='La serrure à goupilles', menu0='La serrure', img='cm-serrure',
 h1='La serrure<br>à goupilles',
 lead='Dix clés se ressemblent. Une seule ouvre ta porte. Et la serrure ne contient <b>aucune électronique</b>.',
 obj=['Décrire les pièces d’une serrure à goupilles et leur rôle.', 'Expliquer pourquoi une clé mal taillée bloque le barillet.', 'Calculer le nombre de clés différentes possibles.'],
 comp=['T2C4', 'T2C5', 'T1C3'],
 enigme='Ni pile, ni puce, ni capteur. Comment la serrure reconnaît-elle la bonne clé ?',
 enigme2='Rien ne « lit » la clé. Pourtant une seule fait tourner le barillet.',
 parts=[
  ('anim', 'dedans', 'Ce qu’il y a dedans', 'Dedans (animation)'),
  ('anim', 'cle', 'La bonne clé aligne tout', 'La bonne clé (animation)'),
  ('sim', 'Trouve le code de la serrure', 'Simulateur', 'Règle la hauteur des 5 dents, puis essaie de tourner. Une vraie serrure ne t’aide pas : ici, elle compte les goupilles alignées.',
   ''.join(f'<label>Dent {i+1} <input class="dent" type="range" min="1" max="6" value="{v}"><span class="val"></span></label>' for i, v in enumerate([1, 1, 1, 1, 1])) + '<button class="cbtn on" id="tourner">Essayer de tourner</button>'),
  ('anim', 'code', 'Combien de clés différentes ?', 'Le codage (animation)'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Mécanique', 'Cadenas à molettes', '4 molettes de 10 chiffres : 10 000 codes.'),
   ('Numérique', 'Code de carte bancaire', '4 chiffres : 10 000 codes, 3 essais seulement.'),
   ('Numérique', 'Mot de passe', 'Chaque caractère ajouté multiplie les possibilités.'),
   ('Mixte', 'Clé de voiture', 'Une forme taillée et une puce qui envoie un code.')],
   'Partout, la sécurité vient du <b>nombre de combinaisons</b>.')],
 qz=[
  dict(q='Une serrure a <b>5 goupilles</b> à <b>6 hauteurs</b>. Combien de clés différentes ?', a=7776, u='clés', ex='6 × 6 × 6 × 6 × 6 = 7 776.'),
  dict(q='Une clé aligne <b>4 goupilles sur 5</b>. Que se passe-t-il ?', opts=['La porte s’ouvre', 'Le barillet reste bloqué', 'La porte s’ouvre à moitié'], a=1, ex='C’est tout ou rien.'),
  dict(q='On ajoute une 6e goupille à 6 hauteurs. Le nombre de clés est multiplié par :', a=6, ex='Chaque goupille multiplie par 6.'),
  dict(q='Au repos, qu’est-ce qui bloque le barillet ?', opts=['Le pêne', 'Les goupilles qui traversent la ligne de césure', 'La poignée'], a=1),
  dict(q='Un cadenas a <b>3 molettes</b> de 10 chiffres. Combien de codes ?', a=1000, u='codes', ex='10 × 10 × 10 = 1 000.')],
 trace=dict(t='LA SERRURE À GOUPILLES', b=[['LA CLÉ', 'dents taillées'], ['LES GOUPILLES', 'poussées à leur hauteur'], ['LA CÉSURE', 'toutes alignées ?'], ['LE BARILLET', 'tourne : le pêne sort']],
  bas='une seule goupille mal placée suffit à bloquer : c’est tout ou rien',
  l=['Chaque <b>goupille</b> est coupée en deux à une hauteur différente.', 'La bonne clé aligne toutes les coupures sur la <b>ligne de césure</b>.', 'Une seule goupille mal placée <b>bloque</b> le barillet.', 'Nombre de clés = <b>produit</b> des hauteurs possibles de chaque goupille.']))

OBJETS['roue_tramway'] = dict(
 titre='La roue de tramway', menu0='La roue de tramway', img='la-roue-de-tramway-cm',
 h1='La roue<br>de tramway',
 lead='Pas de volant, pas de capteur. Pourtant le tramway prend les virages et <b>revient seul au centre</b> de la voie.',
 obj=['Décrire la forme réelle d’une roue de tramway.', 'Expliquer comment un essieu rigide prend un virage.', 'Distinguer le rôle de la forme conique et celui du boudin.'],
 comp=['T2C4', 'T1C3', 'T1C1'],
 enigme='Les roues sont soudées à l’essieu et rien ne braque. Comment le tramway tourne-t-il ?',
 enigme2='Indice : les réponses « le boudin » ou « les rails inclinés » sont fausses.',
 parts=[
  ('anim', 'conique', 'La roue n’est pas cylindrique', 'La roue conique (animation)'),
  ('anim', 'virage', 'Ce qui se passe en virage', 'Le virage (animation)'),
  ('sim', 'L’essieu revient seul au centre', 'Simulateur', 'Décale l’essieu, puis compare roues coniques et roues cylindriques.',
   '<button class="cbtn on" id="bCon">Roues coniques</button><button class="cbtn" id="bCyl">Roues cylindriques</button><button class="cbtn on" id="bDec">Décaler l’essieu</button>'),
  ('anim', 'boudin', 'Alors, à quoi sert le boudin ?', 'Le boudin (animation)'),
  ('ailleurs', 'Le même concept ailleurs', [
   ('Régulation mécanique', 'La chasse d’eau', 'Le flotteur ferme l’arrivée d’eau tout seul.'),
   ('Régulation mécanique', 'Le régulateur de Watt', 'Des boules qui s’écartent freinent la machine à vapeur.'),
   ('Forme', 'Le culbuto', 'Un jouet lesté qui se redresse toujours.'),
   ('Forme', 'La roue avant du vélo', 'Sa géométrie la ramène droite quand on lâche le guidon.')],
   'Dans chaque cas, <b>la forme de la pièce</b> corrige l’écart, sans capteur ni énergie.')],
 qz=[
  dict(q='Les deux roues d’un même essieu tournent :', opts=['à la même vitesse de rotation', 'à des vitesses différentes', 'chacune à son rythme'], a=0, ex='Elles sont soudées au même axe.'),
  dict(q='En virage, l’essieu se décale vers :', opts=['l’intérieur du virage', 'l’extérieur du virage'], a=1),
  dict(q='Longueur d’un quart de cercle = 3,14 × R ÷ 2. Rail extérieur : R = <b>50 m</b>. Longueur ?', a=78.5, tol=0.2, u='m', ex='3,14 × 50 ÷ 2 = 78,5 m.'),
  dict(q='Rail intérieur : R = <b>48,5 m</b>. Combien de mètres de moins que le rail extérieur ?', a=2.4, tol=0.1, u='m', ex='78,5 − 76,1 ≈ 2,4 m.'),
  dict(q='Le boudin sert à :', opts=['guider la roue en permanence', 'retenir la roue en cas de gros écart', 'freiner le tramway'], a=1, ex='C’est une sécurité.')],
 trace=dict(t='LA ROUE CONIQUE SE GUIDE SEULE', b=[['DÉCALAGE', 'l’essieu s’écarte'], ['DIAMÈTRES', 'un grand, un petit'], ['DISTANCES', 'parcourues différentes'], ['RETOUR', 'au centre, tout seul']],
  bas='la forme de la roue fait le travail : une régulation sans capteur ni électronique',
  l=['La table de roulement est <b>conique</b> : plus large côté boudin.', 'Les deux roues tournent <b>à la même vitesse</b>, mais sur des diamètres différents.', 'L’essieu décalé revient seul au centre : c’est une <b>régulation mécanique</b>.', 'Le <b>boudin</b> est une sécurité, il ne guide pas en temps normal.']))

OBJETS['chasse_eau'] = dict(
 titre='La chasse d’eau', menu0='La chasse d’eau', img='cm-chasse-eau',
 h1='La chasse<br>d’eau',
 lead='Le réservoir se remplit puis s’arrête <b>exactement au bon niveau</b>. Sans électricité, sans capteur électronique.',
 obj=['Nommer les pièces du mécanisme de remplissage.', 'Expliquer comment le flotteur arrête l’arrivée d’eau.', 'Reconnaître une boucle de régulation : mesurer, transmettre, agir.'],
 comp=['T2C4', 'T2C5', 'T1C3'],
 enigme='Le réservoir ne déborde jamais et ne s’arrête jamais à moitié. Qui décide qu’il est plein ?',
 enigme2='Une minuterie ? Un capteur ? Autre chose ?',
 parts=[
  ('anim', 'dedans', 'Le mécanisme en action', 'Le mécanisme (animation)'),
  ('sim', 'À toi de régler la chasse d’eau', 'Simulateur', 'Règle la hauteur d’arrêt, tire la chasse, puis essaie un clapet qui fuit.',
   '<label>Niveau d’arrêt <input id="regl" type="range" min="14" max="22" value="20"><span class="val"></span></label><button class="cbtn on" id="bTire">Tirer la chasse</button><button class="cbtn" id="bFuite">Clapet qui fuit</button>'),
  ('anim', 'boucle', 'Le concept : la boucle de régulation', 'La boucle (animation)'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Régulation', 'Le thermostat', 'Il mesure la température et coupe le chauffage.'),
   ('Régulation', 'Le régulateur de vitesse', 'Il compare la vitesse à la consigne et dose l’accélérateur.'),
   ('Régulation', 'Le château d’eau', 'Le niveau de la cuve commande les pompes.'),
   ('Régulation', 'Le réfrigérateur', 'La sonde déclenche le compresseur.')],
   'Un seul schéma à reconnaître : <b>mesurer, transmettre, agir</b>, puis recommencer.')],
 qz=[
  dict(q='Quelle pièce « mesure » le niveau d’eau ?', opts=['Le flotteur', 'Le robinet', 'Le trop-plein'], a=0),
  dict(q='Le niveau monte. Le robinet :', opts=['s’ouvre davantage', 'se ferme peu à peu', 'ne bouge pas'], a=1),
  dict(q='Un réservoir de <b>6 L</b> se remplit en <b>40 s</b>. Débit moyen en L par minute ?', a=9, u='L/min', ex='6 ÷ 40 × 60 = 9 L/min.'),
  dict(q='Si le robinet fuit, où part l’eau en trop ?', opts=['Dans le trop-plein', 'Dans le flotteur', 'Par le robinet'], a=0),
  dict(q='Une fuite de <b>0,2 L par minute</b> pendant une journée : combien de litres perdus ?', a=288, u='L', ex='0,2 × 60 × 24 = 288 L.')],
 trace=dict(t='LA CHASSE D’EAU : UNE BOUCLE DE RÉGULATION', b=[['MESURER', 'le flotteur'], ['TRANSMETTRE', 'la tige et le pivot'], ['AGIR', 'le robinet'], ['RÉSULTAT', 'le niveau d’eau']],
  bas='boucle fermée : le niveau commande le robinet, qui commande le niveau',
  l=['Le <b>flotteur</b> suit la surface de l’eau : c’est le capteur.', 'La <b>tige</b> et le <b>pivot</b> transmettent son mouvement au robinet.', 'Le robinet se ferme <b>progressivement</b> quand le niveau monte.', 'Le <b>trop-plein</b> évite le débordement si le robinet fuit.']))

OBJETS['thermostat'] = dict(
 titre='Le thermostat de radiateur', menu0='Le thermostat', img='cm-thermostat',
 h1='Le thermostat<br>de radiateur',
 lead='Tu règles sur 3 et la pièce reste à 20 °C. <b>Sans pile, sans fil, sans écran.</b>',
 obj=['Décrire les pièces d’une tête thermostatique et leur rôle.', 'Expliquer comment la cire mesure la température et ferme le robinet.', 'Justifier pourquoi un réglage plus haut ne chauffe pas plus vite.'],
 comp=['T2C4', 'T2C5', 'T3C8'],
 enigme='Le chiffre 3 n’est pas une puissance de chauffe. Que règle-t-il vraiment ?',
 enigme2='Qui mesure la température ? Qui ferme le robinet ?',
 parts=[
  ('anim', 'dedans', 'Ce qu’il y a dedans', 'Dedans (animation)'),
  ('sim', 'Change la température de la pièce', 'Simulateur', 'Règle la tête, change le froid dehors, ouvre la fenêtre.',
   '<label>Réglage <input id="sCons" type="range" min="1" max="5" value="3"><span class="val"></span></label><label>Dehors <input id="sExt" type="range" min="-5" max="15" value="5"><span class="val"></span></label><button class="cbtn" id="bFen">Ouvrir la fenêtre</button>'),
  ('anim', 'mythe', 'Mettre sur 5 chauffe-t-il plus vite ?', 'Erreur classique (animation)'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Même boucle', 'La chasse d’eau', 'Le flotteur mesure et ferme le robinet.'),
   ('Électronique', 'Le thermostat d’ambiance', 'Une sonde et un relais : marche ou arrêt.'),
   ('Dilatation', 'Le bilame du grille-pain', 'Deux métaux soudés se courbent et coupent le courant.'),
   ('Dilatation', 'Le thermostat de voiture', 'Une cire ouvre le circuit de refroidissement à 90 °C.')],
   'Ici, <b>le capteur et l’actionneur sont la même pièce</b> : la cire mesure et agit.')],
 qz=[
  dict(q='Quelle pièce mesure la température de la pièce ?', opts=['La capsule de cire', 'Le ressort', 'Le chiffre de réglage'], a=0),
  dict(q='La pièce se réchauffe. Le robinet :', opts=['se ferme peu à peu', 's’ouvre davantage', 'ne bouge pas'], a=0),
  dict(q='Le chiffre de la tête règle :', opts=['la puissance du radiateur', 'la température voulue'], a=1),
  dict(q='Mettre sur 5 fait chauffer la pièce plus vite.', opts=['Vrai', 'Faux'], a=1, ex='Le robinet est déjà grand ouvert quand la pièce est froide.'),
  dict(q='La cire pousse le pointeau de <b>0,6 mm par °C</b>. La pièce passe de 18 à 21 °C. Déplacement du pointeau ?', a=1.8, tol=0.01, u='mm', ex='3 × 0,6 = 1,8 mm.')],
 trace=dict(t='LE THERMOSTAT DE RADIATEUR', b=[['LA CIRE', 'se dilate : mesure'], ['LE POINTEAU', 'est poussé'], ['LE CLAPET', 'ferme le robinet'], ['LE RESSORT', 'rouvre en refroidissant']],
  bas='capteur et actionneur dans la même pièce : la cire mesure et agit',
  l=['La <b>cire</b> se dilate quand la pièce chauffe et se rétracte quand elle refroidit.', 'Elle pousse le <b>pointeau</b>, qui ferme le <b>clapet</b> : moins d’eau chaude passe.', 'Le <b>ressort</b> rouvre le robinet en refroidissant.', 'Le chiffre règle la <b>température voulue</b>, pas la puissance.']))

OBJETS['differentiel'] = dict(
 titre='Le différentiel', menu0='Le différentiel', img='cm-differentiel',
 h1='Le différentiel',
 lead='Un seul moteur pour deux roues motrices. Pourtant, en virage, elles <b>ne tournent pas à la même vitesse</b>.',
 obj=['Expliquer pourquoi les roues d’un même essieu parcourent des distances différentes en virage.', 'Décrire le rôle du différentiel avec un modèle simple.', 'Identifier son défaut et la solution utilisée en tout-terrain.'],
 comp=['T2C4', 'T2C5', 'T1C3'],
 enigme='Le moteur entraîne les deux roues. Comment l’une peut-elle tourner plus vite que l’autre ?',
 enigme2='Sans cela, une roue devrait glisser à chaque virage.',
 parts=[
  ('anim', 'virage', 'L’énigme du virage', 'Le virage (animation)'),
  ('anim', 'modele', 'Le mécanisme, en modèle déplié', 'Le mécanisme (animation)', 'Le vrai différentiel utilise des engrenages coniques. Ici, une crémaillère par roue montre le même principe.'),
  ('sim', 'Prends le virage', 'Simulateur', 'Change le rayon du virage, puis mets une roue sur la glace.',
   '<label>Rayon du virage <input id="sRay" type="range" min="4" max="40" value="10"><span class="val"></span></label><button class="cbtn" id="bGlace">Roue sur la glace</button>'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Solution', 'Le blocage de différentiel', 'En 4 × 4, on verrouille : les deux roues tournent ensemble.'),
   ('Engrenages', 'Le train épicycloïdal', 'Même famille : il répartit ou additionne des vitesses.'),
   ('Sans moteur', 'Le chariot de supermarché', 'Ses roues sont libres : chacune tourne à sa vitesse.'),
   ('Rails', 'La roue de tramway', 'Pas de différentiel : la forme conique fait le travail.')],
   'Le différentiel <b>répartit</b> le mouvement du moteur entre deux roues.')],
 qz=[
  dict(q='En virage, la roue extérieure tourne :', opts=['plus vite que l’intérieure', 'moins vite que l’intérieure', 'à la même vitesse'], a=0),
  dict(q='Cage à <b>300 tr/min</b>, roue gauche à <b>280 tr/min</b>. Vitesse de la roue droite ?', a=320, u='tr/min', ex='280 + 320 = 600 = 2 × 300.'),
  dict(q='Cage à <b>200 tr/min</b>, une roue immobile. Vitesse de la roue sur la glace ?', a=400, u='tr/min', ex='0 + 400 = 2 × 200.'),
  dict(q='Quart de tour : 3,14 × R ÷ 2. Roue extérieure à <b>R = 6,5 m</b>. Distance parcourue ?', a=10.2, tol=0.05, u='m', ex='3,14 × 6,5 ÷ 2 ≈ 10,2 m.'),
  dict(q='Le défaut du différentiel :', opts=['une roue qui patine prend tout le mouvement', 'il empêche de tourner', 'il fait consommer plus en ligne droite'], a=0)],
 trace=dict(t='LE DIFFÉRENTIEL RÉPARTIT LE MOUVEMENT', b=[['LE MOTEUR', 'fait tourner la cage'], ['LES SATELLITES', 'tournent en virage'], ['LES ROUES', 'vitesses différentes'], ['LE VIRAGE', 'sans glisser']],
  bas='vitesse roue gauche + vitesse roue droite = 2 × vitesse de la cage',
  l=['En virage, la roue extérieure parcourt <b>plus de distance</b>.', 'Le différentiel laisse les roues tourner à des <b>vitesses différentes</b>.', 'En ligne droite, les satellites ne tournent pas : les roues vont à la même vitesse.', 'Défaut : une roue qui <b>patine</b> prend tout le mouvement. Solution : le blocage.']))

OBJETS['epingle_linge'] = dict(
 titre='L’épingle à linge', menu0='L’épingle à linge', img='cm-epingle-linge',
 h1='L’épingle<br>à linge',
 lead='Deux bouts de bois et un ressort. Un objet minuscule qui cache <b>la règle du levier</b>.',
 obj=['Décrire les trois pièces de l’épingle et le rôle du pivot.', 'Appliquer la règle du levier : force × distance.', 'Classer un levier dans l’une des trois familles.'],
 comp=['T2C4', 'T1C3', 'T3C8'],
 enigme='Pourquoi faut-il appuyer au bout de l’épingle, et pas près du ressort ?',
 enigme2='Essaie avec une vraie épingle : près du ressort, c’est presque impossible.',
 parts=[
  ('anim', 'pieces', 'Les trois pièces', 'Les pièces (animation)'),
  ('sim', 'Déplace ton doigt', 'Simulateur', 'Plus le doigt est loin du pivot, moins il faut forcer.',
   '<label>Distance doigt – pivot <input id="sDoigt" type="range" min="1" max="7" value="4"><span class="val"></span></label>'),
  ('anim', 'regle', 'La règle du levier', 'La règle (animation)'),
  ('anim', 'familles', 'Les trois familles de leviers', 'Les familles (animation)'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Inter-appui', 'Les ciseaux', 'Le pivot est la vis entre les deux lames.'),
   ('Inter-résistant', 'La brouette', 'La roue est le pivot, la charge au milieu.'),
   ('Inter-moteur', 'La pince à épiler', 'Les doigts appuient entre le pivot et la pointe.'),
   ('Inter-appui', 'Le pied-de-biche', 'Un long manche pour décoller avec peu d’effort.')],
   'Bras de levier long = <b>effort plus petit</b>. On gagne en force, on perd en déplacement.')],
 qz=[
  dict(q='Le ressort exerce un couple de <b>24 N·cm</b>. Doigt à <b>4 cm</b> du pivot : effort nécessaire ?', a=6, u='N', ex='24 ÷ 4 = 6 N.'),
  dict(q='On éloigne le doigt du pivot. L’effort devient :', opts=['plus petit', 'plus grand', 'identique'], a=0),
  dict(q='Balançoire : un enfant de <b>300 N</b> à <b>2 m</b> du pivot. Un adulte s’assoit à <b>1 m</b>. Son poids pour l’équilibre ?', a=600, u='N', ex='300 × 2 = 600 × 1.'),
  dict(q='La brouette est un levier :', opts=['inter-appui', 'inter-résistant', 'inter-moteur'], a=1),
  dict(q='L’épingle à linge est un levier :', opts=['inter-appui', 'inter-résistant', 'inter-moteur'], a=0)],
 trace=dict(t='L’ÉPINGLE À LINGE : UN LEVIER', b=[['L’EFFORT', 'le doigt appuie'], ['LE PIVOT', 'le ressort'], ['LA RÉSISTANCE', 'les mâchoires s’ouvrent']],
  bas='force × distance d’un côté = force × distance de l’autre',
  l=['Un <b>levier</b> est une barre qui tourne autour d’un <b>pivot</b>.', 'Équilibre : <b>F1 × d1 = F2 × d2</b>.', 'Plus le bras est long, plus l’<b>effort est petit</b>.', 'Trois familles : <b>inter-appui</b>, <b>inter-résistant</b>, <b>inter-moteur</b>.']))

OBJETS['fermeture_eclair'] = dict(
 titre='La fermeture éclair', menu0='La fermeture éclair', img='cm-fermeture-eclair',
 h1='La fermeture<br>éclair',
 lead='Un geste du pouce et des dizaines de dents s’accrochent. Elles <b>tiennent</b>, puis se <b>détachent</b> à volonté.',
 obj=['Décrire les pièces d’une fermeture éclair.', 'Expliquer comment le curseur emboîte et sépare les dents.', 'Justifier pourquoi l’assemblage résiste à une traction sur les côtés.'],
 comp=['T2C4', 'T2C5', 'T1C1'],
 enigme='Tirer sur les côtés ne l’ouvre pas. Un petit curseur l’ouvre sans effort. Pourquoi ?',
 enigme2='Aucune colle, aucun aimant, aucune couture entre les deux rubans.',
 parts=[
  ('anim', 'dedans', 'Ce qu’il y a dedans', 'Dedans (animation)'),
  ('sim', 'Fais glisser le curseur', 'Simulateur', 'Déplace le curseur, tire sur les côtés, puis arrache une dent.',
   '<label>Curseur <input id="sCur" type="range" min="0" max="100" value="60"><span class="val"></span></label><button class="cbtn" id="bTire">Tirer sur les côtés</button><button class="cbtn" id="bCasse">Arracher une dent</button>'),
  ('anim', 'tient', 'Pourquoi ça tient', 'Pourquoi ça tient (animation)'),
  ('ailleurs', 'Le même principe ailleurs', [
   ('Emboîtement', 'Les briques Lego', 'Des tenons pris dans des creux : démontable.'),
   ('Glissière', 'Le sachet de congélation', 'Un profil qui s’emboîte en glissant les doigts.'),
   ('Crochets', 'Le velcro', 'Des milliers de petits crochets dans des boucles.'),
   ('Assemblage', 'La queue d’aronde', 'Une forme en trapèze qui ne peut sortir que dans un sens.')],
   'Un <b>assemblage démontable</b> tient grâce à la forme des pièces.')],
 qz=[
  dict(q='Le rôle du curseur :', opts=['coudre les rubans', 'rapprocher ou écarter les dents', 'colorer les dents'], a=1),
  dict(q='Fermeture de <b>20 cm</b>, une dent tous les <b>2 mm</b> sur chaque ruban. Nombre total de dents ?', a=200, u='dents', ex='200 mm ÷ 2 = 100 par ruban, × 2.'),
  dict(q='Pourquoi tirer sur les côtés ne l’ouvre pas ?', opts=['chaque bosse est prise dans un creux', 'les dents sont collées', 'un aimant les retient'], a=0),
  dict(q='Le curseur avance de <b>5 cm par seconde</b>. Temps pour fermer <b>60 cm</b> ?', a=12, u='s'),
  dict(q='La fermeture éclair est un assemblage :', opts=['démontable', 'permanent'], a=0)],
 trace=dict(t='LA FERMETURE ÉCLAIR : UN ASSEMBLAGE DÉMONTABLE', b=[['LES DENTS', 'une bosse, un creux'], ['LE CURSEUR', 'canal en Y'], ['L’EMBOÎTEMENT', 'bosse dans creux'], ['L’OUVERTURE', 'le coin écarte']],
  bas='le curseur transforme un glissement en emboîtement, et inversement',
  l=['Deux <b>rubans</b> portent des <b>dents</b> décalées d’un demi-pas.', 'Le <b>curseur</b> rapproche les dents, qui s’<b>emboîtent</b> : bosse dans creux.', 'Fermée, elle résiste à une traction sur les côtés.', 'Le <b>coin</b> du curseur incline les dents pour les séparer.']))
