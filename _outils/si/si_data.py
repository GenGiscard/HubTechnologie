"""Rassemble les contenus de data/<theme>.py (chaque fichier définit C = dict(...))."""
import os, runpy
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
COURS = {f[:-3]: runpy.run_path(os.path.join(_D, f))['C'] for f in sorted(os.listdir(_D)) if f.endswith('.py')}
