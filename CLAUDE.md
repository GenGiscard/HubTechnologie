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
