"""Défi final des TP CAO : une dernière pièce à modéliser de A à Z, sans méthode ni tutoriel.
python3 patch_defi_cao.py <dossier du Hub>  : ajoute (ou met à jour) la mission dans les pages construites.
make_all.py / cao.py : ajouter(T, fichier) ajoute la même mission aux configurations sources."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cao import boss, cut, R, C, OB, NP, PL, L, D, TX, TOP, FRONT, RIGHT, QV, QM, QN

METH = ['Aucune méthode donnée : choisis toi-même tes esquisses, tes plans et tes fonctions.',
        'Compare souvent ta pièce au modèle et à ses cotes, puis clique sur Vérifier.']

def M(titre, pitch, cible, cotes, q):
    return dict(titre='Défi final : ' + titre, pitch=pitch + ' Cette fois, aucune méthode : à toi de construire la pièce de A à Z.',
                cible=cible, cotes=cotes, methode=METH, question=q, defi=True)

DEFIS = {
 '02_tp_cao.html': M('la plaque de porte', 'Une plaque de 90 × 40 × 4. Deux trous de Ø5 à 10 mm des bouts, au milieu de la hauteur. Une fenêtre rectangulaire 30 × 10 au centre.',
   [boss(TOP(), [R(0, 0, 90, 40)], 4), cut(TOP(4), [C(10, 20, 5), C(80, 20, 5), R(30, 15, 30, 10)], 4, thru=True)],
   [L((0, 0, 0), (90, 0, 0), (0, -10, 0), 90), L((90, 0, 0), (90, 40, 0), (10, 0, 0), 40), L((0, 0, 0), (0, 0, 4), (-7, -7, 0), 4), D((80, 20, 4), (0, 0, 1), 5), TX((45, 20, 10), 'fenêtre 30 × 10 centrée')],
   QV(dec=2)),
 '02_tp_cao_5e_2.html': M('la médaille hexagonale', 'Un hexagone de Ø60 entre sommets, épaisseur 4, centré en (30 ; 30). Un trou de Ø20 au centre et une fente oblongue (longueur 16, Ø5) centrée en (30 ; 48).',
   [boss(TOP(), [NP(30, 30, 6, 60)], 4), cut(TOP(4), [C(30, 30, 20), OB(30, 48, 16, 5)], 4, thru=True)],
   [TX((30, 30, 14), 'hexagone Ø60 entre sommets'), L((60, 30, 0), (60, 30, 4), (10, 0, 0), 4), D((30, 30, 4), (0, 0, 1), 20), TX((30, 48, 10), 'oblong 16 × 5')],
   QV(dec=2)),
 '02_tp_cao_5e_3.html': M('le bloc percé sur trois faces', 'Un bloc 50 × 30 × 30. Un trou de Ø10 traverse la face avant, centré à (25 ; 15). Un trou de Ø8 traverse le côté droit, centré à 15 du fond et 15 du sol.',
   [boss(TOP(), [R(0, 0, 50, 30)], 30), cut(FRONT, [C(25, 15, 10)], 30, thru=True), cut(RIGHT(50), [C(15, 15, 8)], 50, thru=True)],
   [L((0, 0, 0), (50, 0, 0), (0, -10, 0), 50), L((50, 0, 0), (50, 30, 0), (10, 0, 0), 30), L((50, 30, 0), (50, 30, 30), (8, 0, 0), 30), D((25, 0, 15), (0, -1, 0), 10), D((50, 15, 15), (1, 0, 0), 8)],
   QV(dec=2)),
 '02_tp_cao_5e_4.html': M('le tabouret au 1/10', 'Quatre pieds de 4 × 4, hauteur 40, aux coins d’un carré de 30 × 30. Une assise de 30 × 30, épaisseur 4, posée sur les pieds.',
   [boss(TOP(), [R(0, 0, 4, 4), R(26, 0, 4, 4), R(0, 26, 4, 4), R(26, 26, 4, 4)], 40), boss(TOP(40), [R(0, 0, 30, 30)], 4)],
   [L((0, 0, 0), (30, 0, 0), (0, -10, 0), 30), L((30, 0, 0), (30, 30, 0), (10, 0, 0), 30), L((30, 30, 0), (30, 30, 40), (8, 0, 0), 40), L((30, 30, 40), (30, 30, 44), (8, 0, 0), 4), TX((15, 15, 52), 'pieds 4 × 4')],
   QV(dec=2)),
 '02_tp_cao_4e_1.html': M('la platine', 'Une platine 100 × 60 × 8. Quatre trous de Ø10 aux coins d’un rectangle d’entraxes 70 × 30, centré sur la platine. Une fente oblongue (longueur 40, Ø12) au centre.',
   [boss(TOP(), [R(0, 0, 100, 60)], 8), cut(TOP(8), [C(15, 15, 10), C(85, 15, 10), C(15, 45, 10), C(85, 45, 10), OB(50, 30, 40, 12)], 8, thru=True)],
   [L((0, 0, 0), (100, 0, 0), (0, -10, 0), 100), L((100, 0, 0), (100, 60, 0), (10, 0, 0), 60), L((15, 15, 8), (85, 15, 8), (0, -8, 0), 70), L((85, 15, 8), (85, 45, 8), (8, 0, 0), 30), D((15, 45, 8), (0, 0, 1), 10), TX((50, 30, 16), 'oblong 40 × 12')],
   QN('À quelle distance du bord gauche se trouve le centre des trous ?', 15, expl='(100 − 70) ÷ 2 = 15 mm.')),
 '02_tp_cao_4e_2.html': M('le contrepoids', 'Un cylindre de Ø50, hauteur 30, percé d’un alésage de Ø12 sur toute sa hauteur. Il est en acier.',
   [boss(TOP(), [C(25, 25, 50)], 30), cut(TOP(30), [C(25, 25, 12)], 30, thru=True)],
   [D((25, 25, 30), (0, 0, 1), 50, 30, 18), L((50, 25, 0), (50, 25, 30), (10, 0, 0), 30), D((25, 25, 30), (0, 0, 1), 12, 120, 22)],
   QM('Acier')),
 '02_tp_cao_4e_3.html': M('le guide en U percé', 'Un profilé en U de 50 de large et 30 de haut, ailes de 10 d’épaisseur, fond de 8 d’épaisseur, sur 40 de long. Deux trous de Ø8 dans le fond, centrés en (25 ; 10) et (25 ; 30).',
   [boss(FRONT, [PL((0, 0), (50, 0), (50, 30), (40, 30), (40, 8), (10, 8), (10, 30), (0, 30))], 40, -1), cut(TOP(8), [C(25, 10, 8), C(25, 30, 8)], 8, thru=True)],
   [L((0, 0, 0), (50, 0, 0), (0, -10, 0), 50), L((0, 0, 0), (0, 0, 30), (-8, 0, 0), 30), L((50, 0, 0), (50, 40, 0), (10, 0, 0), 40), TX((25, 20, 38), 'ailes de 10, fond de 8'), D((25, 30, 8), (0, 0, 1), 8)],
   QV(dec=2)),
 '02_tp_cao_4e_4.html': M('le support de téléphone', 'Profil vu de face : base 70 × 6, dossier vertical 6 × 60 à gauche, butée avant de 6 × 15 à droite. Largeur 60. Une fente oblongue (longueur 20, Ø8) dans la base, centrée en (35 ; 30), pour le câble.',
   [boss(FRONT, [PL((0, 0), (70, 0), (70, 15), (64, 15), (64, 6), (6, 6), (6, 60), (0, 60))], 60, -1), cut(TOP(6), [OB(35, 30, 20, 8)], 6, thru=True)],
   [L((0, 0, 0), (70, 0, 0), (0, -10, 0), 70), L((0, 0, 0), (0, 0, 60), (-8, 0, 0), 60), L((70, 0, 0), (70, 0, 15), (8, 0, 0), 15), L((70, 0, 0), (70, 60, 0), (10, 0, 0), 60), TX((35, 30, 14), 'oblong 20 × 8')],
   QV(dec=2)),
 '02_tp_cao_4e_5.html': M('la chape à rainure', 'Un bloc 60 × 40 × 30. Une rainure de 20 de large et 12 de profondeur au milieu, sur toute la longueur y. Un axe de Ø8 traverse le bloc de gauche à droite, centré à 20 du fond et 22 du sol.',
   [boss(TOP(), [R(0, 0, 60, 40)], 30), cut(TOP(30), [R(20, 0, 20, 40)], 12), cut(RIGHT(60), [C(20, 22, 8)], 60, thru=True)],
   [L((0, 0, 0), (60, 0, 0), (0, -10, 0), 60), L((60, 0, 0), (60, 40, 0), (10, 0, 0), 40), L((60, 40, 0), (60, 40, 30), (8, 0, 0), 30), L((20, 0, 30), (40, 0, 30), (0, -8, 6), 20), D((60, 20, 22), (1, 0, 0), 8)],
   QV(dec=2)),
 '02_tp_cao_3e_1.html': M('le palier à semelle', 'Une semelle 80 × 30 × 10. Au-dessus, un pied 40 × 20 (x de 20 à 60) sur 30 de profondeur, puis un moyeu cylindrique de Ø40 d’axe y, centré à 30 du sol. Alésage Ø20. Deux trous Ø8 dans la semelle à 8 des bouts.',
   [boss(TOP(), [R(0, 0, 80, 30)], 10), boss(FRONT, [R(20, 10, 40, 20)], 30, -1), boss(FRONT, [C(40, 30, 40)], 30, -1),
    cut(FRONT, [C(40, 30, 20)], 30, thru=True), cut(TOP(10), [C(8, 15, 8), C(72, 15, 8)], 10, thru=True)],
   [L((0, 0, 0), (80, 0, 0), (0, -10, 0), 80), L((80, 0, 0), (80, 30, 0), (10, 0, 0), 30), L((80, 0, 0), (80, 0, 10), (8, 0, 0), 10), D((40, 0, 30), (0, -1, 0), 40), D((40, 0, 30), (0, -1, 0), 20, 120, 16), TX((40, 15, 58), 'axe du moyeu à 30 du sol')],
   QM('Fonte')),
 '02_tp_cao_3e_2.html': M('l’équerre de fixation', 'Une équerre vue de face : aile horizontale 60 × 6, aile verticale 6 × 50, largeur 30. Un trou Ø8 dans l’aile horizontale centré en (40 ; 15), un trou Ø8 dans l’aile verticale centré à 15 du fond et 35 du sol.',
   [boss(FRONT, [PL((0, 0), (60, 0), (60, 6), (6, 6), (6, 50), (0, 50))], 30, -1), cut(TOP(6), [C(40, 15, 8)], 6, thru=True), cut(RIGHT(6), [C(15, 35, 8)], 6, thru=True)],
   [L((0, 0, 0), (60, 0, 0), (0, -10, 0), 60), L((0, 0, 0), (0, 0, 50), (-8, 0, 0), 50), L((60, 0, 0), (60, 30, 0), (10, 0, 0), 30), D((40, 15, 6), (0, 0, 1), 8), D((6, 15, 35), (1, 0, 0), 8)],
   QV(dec=2)),
 '02_tp_cao_3e_3.html': M('la manivelle', 'Un bras 60 × 20 × 8 terminé par deux bossages de Ø20 centrés sur ses deux bouts, (0 ; 10) et (60 ; 10). Alésages Ø8 et Ø6.',
   [boss(TOP(), [R(0, 0, 60, 20)], 8), boss(TOP(), [C(0, 10, 20)], 8), boss(TOP(), [C(60, 10, 20)], 8), cut(TOP(8), [C(0, 10, 8), C(60, 10, 6)], 8, thru=True)],
   [L((0, 0, 8), (60, 0, 8), (0, -14, 0), 60), D((0, 10, 8), (0, 0, 1), 20), D((0, 10, 8), (0, 0, 1), 8, 120, 14), D((60, 10, 8), (0, 0, 1), 6, 60, 14), L((70, 10, 0), (70, 10, 8), (8, 0, 0), 8)],
   QV(dec=2)),
 '02_tp_cao_3e_4.html': M('le crochet mural', 'Profil vu de face : plaque murale 8 × 68, bras horizontal en haut jusqu’à x = 40 (épaisseur 8, de z = 60 à 68), lèvre de 8 × 15 au bout du bras. Largeur 30. Deux trous Ø5 dans la plaque, centrés à 15 du fond, à 20 et 45 du sol.',
   [boss(FRONT, [PL((0, 0), (8, 0), (8, 60), (32, 60), (32, 53), (40, 53), (40, 68), (0, 68))], 30, -1), cut(RIGHT(8), [C(15, 20, 5), C(15, 45, 5)], 8, thru=True)],
   [L((0, 0, 0), (8, 0, 0), (0, -10, 0), 8), L((0, 0, 0), (0, 0, 68), (-8, 0, 0), 68), L((0, 0, 68), (40, 0, 68), (0, -8, 8), 40), L((40, 0, 53), (40, 0, 68), (8, 0, 0), 15), D((8, 15, 45), (1, 0, 0), 5)],
   QV(dec=2)),
 '02_tp_cao_3e_5.html': M('la biellette', 'Un corps 80 × 16 × 6 terminé par deux bossages de Ø24 centrés en (0 ; 8) et (80 ; 8). Deux alésages de Ø10.',
   [boss(TOP(), [R(0, 0, 80, 16)], 6), boss(TOP(), [C(0, 8, 24)], 6), boss(TOP(), [C(80, 8, 24)], 6), cut(TOP(6), [C(0, 8, 10), C(80, 8, 10)], 6, thru=True)],
   [L((0, -4, 6), (80, -4, 6), (0, -12, 0), 80), D((80, 8, 6), (0, 0, 1), 24), D((0, 8, 6), (0, 0, 1), 10, 120, 14), L((95, 8, 0), (95, 8, 6), (8, 0, 0), 6)],
   QM('Acier')),
 '02_tp_cao_si_1.html': M('la potence renforcée', 'Profil vu de face : semelle 80 × 8, montant 8 × 80, largeur 30. Un gousset triangulaire de 42 × 42, épais de 6, posé dans l’angle contre la face avant. Un trou Ø8 dans la semelle en (60 ; 15) et un dans le montant à 15 du fond et 60 du sol.',
   [boss(FRONT, [PL((0, 0), (80, 0), (80, 8), (8, 8), (8, 80), (0, 80))], 30, -1), boss(FRONT, [PL((8, 8), (50, 8), (8, 50))], 6, -1),
    cut(TOP(8), [C(60, 15, 8)], 8, thru=True), cut(RIGHT(8), [C(15, 60, 8)], 8, thru=True)],
   [L((0, 0, 0), (80, 0, 0), (0, -10, 0), 80), L((0, 0, 0), (0, 0, 80), (-8, 0, 0), 80), L((80, 0, 0), (80, 30, 0), (10, 0, 0), 30), L((8, 0, 8), (50, 0, 8), (0, -8, -6), 42), TX((25, 3, 30), 'gousset épais de 6')],
   QM('Acier')),
}

def ajouter(T, fichier):
    """Ajoute la mission défi à une configuration source (si absente)."""
    m = DEFIS.get(fichier)
    if m and not any(x.get('defi') for x in T['missions']): T['missions'].append(json.loads(json.dumps(m)))
    return T

def patch(f, nom):
    s = open(f, encoding='utf-8').read()
    i = s.index('\nconst CFG = ') + 13; j = s.index('\n', i)
    c = json.loads(s[i:j].rstrip().rstrip(';'))
    c['missions'] = [m for m in c['missions'] if not m.get('defi')] + [json.loads(json.dumps(DEFIS[nom]))]
    s = s[:i] + json.dumps(c, ensure_ascii=False) + ';' + s[j:]
    open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__':
    rep = sys.argv[1]
    for nom in DEFIS: patch(os.path.join(rep, nom), nom)
    print(len(DEFIS), 'TP CAO complétés')
