#!/usr/bin/env python3
"""Pages de chansons pour les élèves. Usage : python3 _outils/chansons/gen.py"""
import os, sys
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); RAC = os.path.dirname(os.path.dirname(ICI)); sys.path.insert(0, ICI)
import sons as S
def page(f, titre, sous, blocs, retour):
    corps = ''.join(f'<h2>{t}</h2>{S.cartes(L)}' for t, L in blocs)
    open(os.path.join(RAC, f), 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{titre} · Sciences de l’ingénieur · ESTIC</title>
<style>*{{box-sizing:border-box}}body{{margin:0;font:17px/1.55 Inter,system-ui,"Segoe UI",Roboto,sans-serif;background:#f5f7fb;color:#0f172a}}header{{background:linear-gradient(135deg,#0f172a,#1e3a8a);color:#fff;padding:26px 20px 34px}}header div,main{{max-width:1120px;margin:auto}}header a{{color:#bfdbfe;font-weight:700;text-decoration:none;display:inline-flex;align-items:center;min-height:44px}}h1{{font-size:clamp(28px,5vw,44px);line-height:1.1;margin:6px 0 8px;font-weight:900}}header p{{margin:0;color:#dbeafe;font-weight:600}}main{{padding:26px 20px 40px}}h2{{font-size:25px;font-weight:900;margin:6px 0 14px}}ol{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr));gap:12px;list-style:none;padding:0;margin:0 0 30px}}ol li{{background:#e0e7ff;border-radius:14px;padding:13px 16px;font-weight:650}}footer{{text-align:center;color:#64748b;font-size:14px;padding:0 20px 30px}}{S.CSS}</style></head><body>
<header><div><a href="{retour}">Retour à la séquence</a><h1>{titre}</h1><p>{sous}</p></div></header>
<main><ol><li>Écoute une fois en lisant les paroles sur Suno.</li><li>Réécoute et réponds au refrain à voix haute.</li><li>Écris la règle sur ton cahier, sans regarder.</li></ol>{corps}</main>
<footer>Professeur AGOSTINI · Sciences de l’ingénieur · ESTIC</footer></body></html>
''')
page('03_chansons_statique_rdm.html', 'Réviser en chansons : statique et RDM', 'Une chanson, une idée. Huit chansons pour préparer le devoir.', [('Statique : pourquoi ça tient', S.STATIQUE), ('Résistance des matériaux : ça casse ou pas', S.RDM)], '00_hub_si_meca_statique.html')
page('03_chansons_gps.html', 'La cotation GPS en chansons', 'Une chanson, une idée. Sept chansons pour lire une tolérance géométrique.', [('Lire, puis comprendre chaque tolérance', S.GPS)], '00_hub_si_cotation.html')
