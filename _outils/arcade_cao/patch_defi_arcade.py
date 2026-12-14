"""Ajoute aux TP Studio Arcade un dernier exercice : refaire tout le jeu du TP de A à Z (programme vide).
Le défi reprend tous les tests des missions du TP. Appliqué aux pages déjà construites et repris par build.cfg_js."""
import sys, os, glob
# tests d'étapes intermédiaires remplacés par les missions suivantes (vérifié avec verify.js)
EXCL = ["Ils naissent en haut et tombent", "Avec 60 points, un nouveau fantôme tombe à 100", "Le héros avance de 80 pixels en 1 s", "Après 2 appuis sur A, le héros avance de 120 pixels en 1 s", "Sans appui, il avance toujours de 80", "La bombe part ailleurs", "Il y a 8 briques", "8 briques alignées en y = 10, tous les 20 pixels", "On marque toujours des points", "Les nouveaux ennemis bougent"]
SNIP = ("if(CFG.mode==='tp'&&!CFG.libre&&!CFG.missions.some(m=>m.defi)){ const vus=new Set(" + __import__('json').dumps(EXCL, ensure_ascii=False) + "), tests=[]; "
        "CFG.missions.slice().reverse().forEach(m=>m.tests.slice().reverse().forEach(t=>{ if(!vus.has(t.txt)){ vus.add(t.txt); tests.unshift(t); } })); "
        "const der=CFG.missions[CFG.missions.length-1]; "
        "CFG.missions.push({titre:'Défi final : tout le jeu de A à Z', pitch:'Programme vide et sans tutoriel : reconstruis seul tout le jeu de ce TP. "
        "Tous les tests de toutes les missions doivent passer en même temps.', tests:tests, solution:der.solution, "
        "aide:'Tu peux relire les missions précédentes, mais construis tout toi-même, bloc après bloc.', defi:true, fresh:true}); }")
MARK = '/*DEFI*/'
def patch(f):
    s = open(f, encoding='utf-8').read()
    if MARK in s: return False
    i = s.index('const CFG = '); j = s.index(';\n', i) + 1
    s = s[:j] + MARK + SNIP + s[j:]
    open(f, 'w', encoding='utf-8').write(s); return True
if __name__ == '__main__':
    D = sys.argv[1]
    n = sum(patch(f) for f in sorted(glob.glob(os.path.join(D, '02_tp_arcade_*.html'))))
    print(n, 'TP Arcade complétés')
