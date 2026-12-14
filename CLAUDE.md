# Hub technologie — consignes de travail

- Toujours `git pull` avant de modifier.
- Pages qui contiennent des secrets (codes d'évaluation, mot de passe professeur, réponses) :
  leurs scripts sont chiffrés par `_outils/commun/securiser.py` (rien de lisible avec Ctrl+U).
  - Après toute génération ou modification : `python3 _outils/commun/inject_calc.py .` puis
    `python3 _outils/commun/securiser.py .` (idempotent ; la dernière ligne liste ce qui resterait en clair).
  - Pour modifier une page à la main (ex. tableau EVALS de `000_tableau_de_bord.html`) :
    `python3 _outils/commun/securiser.py --clair fichier.html`, modifier, puis relancer `securiser.py .`.
  - Ne jamais écrire un code ou le mot de passe en clair hors d'un `<script>` (texte HTML visible).
- Contenus élèves : pas d'emojis, aucune mention « CAPET ».
- Chaque TP finit par un « Défi final » (construction de A à Z) : contenus dans `_outils/commun/defis_tp.py`,
  moteur `_outils/commun/atelier.js`, injection par `inject_defis.py` (lancé automatiquement par `inject_calc.py`).
  Liaisons 4e et SysML ont leur défi dans leur générateur ; Studio Arcade et CAO dans leurs configurations.
