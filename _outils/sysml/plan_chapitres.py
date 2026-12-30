"""Séquence SysML 3e en 3 chapitres : chaque chapitre réunit deux diagrammes.
Contenus d'origine : contenu.py et contenu_tp.py ; pages de cours et hub : gen_chapitres.py."""
from contenu import SEQ
PAR = {S['cle']: S for S in SEQ}
CH = [
 dict(k='1', duo=('req', 'uc'), titre='Exprimer le besoin', court='Chapitre 1', couleurs=('#c2410c', '#7c2d12', '#ffedd5'), fb='sysml_ch1_3e', code_eval='BESOIN61', code_jeux='BESOIN3'),
 dict(k='2', duo=('bdd', 'ibd'), titre='Décrire la structure', court='Chapitre 2', couleurs=('#4f46e5', '#312e81', '#e0e7ff'), fb='sysml_ch2_3e', code_eval='BLOCS72', code_jeux='BLOCS3'),
 dict(k='3', duo=('seq', 'stm'), titre='Décrire le comportement', court='Chapitre 3', couleurs=('#15803d', '#14532d', '#dcfce7'), fb='sysml_ch3_3e', code_eval='ETATS83', code_jeux='ETATS3'),
]
