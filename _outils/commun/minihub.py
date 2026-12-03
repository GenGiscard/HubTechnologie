"""Mini-hub « Ressources de séance » : une grille de cartes a.card (h2 + p) par partie.
Le script Tampermonkey du cahier de textes École Directe ajoute un bouton sur chaque a.card."""
import html as _h

MINI_CSS = r"""
.mh{display:grid;gap:14px}
.mh .mg{background:#fff;border:1px solid #e2e8f0;border-radius:18px;padding:14px 14px 16px;border-top:5px solid var(--sc,#334155)}
.mh .mg h4{font-size:15px;font-weight:900;margin:0 0 10px;color:#0f172a}
.mh .mgr{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.mh a.card{display:block;position:relative;text-decoration:none;color:inherit;background:#f8fafc;border:1px solid #e2e8f0;border-radius:14px;padding:12px 14px 12px;min-height:108px;transition:transform .15s,box-shadow .15s}
.mh a.card:hover{transform:translateY(-2px);box-shadow:0 10px 24px -14px rgba(15,23,42,.45);background:#fff}
.mh a.card .ty{display:inline-block;font-size:11px;font-weight:900;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:var(--sc,#334155);border-radius:999px;padding:3px 9px;margin-bottom:8px}
.mh a.card h2{font-size:15px;font-weight:800;line-height:1.3;margin:0 0 5px;padding-right:96px;color:#0f172a;letter-spacing:0}
.mh a.card p{font-size:13px;color:#64748b;line-height:1.45;margin:0}
"""

def carte(href, type_, titre, desc, col=None):
    st = f' style="--sc:{col}"' if col else ''
    return f'<a class="card" href="{href}"{st}><span class="ty">{type_}</span><h2>{titre}</h2><p>{_h.escape(desc)}</p></a>'

def section(groupes, titre='Ressources de séance', sous='Le bouton « Cahier de textes » de chaque carte remplit la séance en cours dans École Directe.'):
    """groupes : liste de (nom du groupe, couleur, [cartes html])."""
    g = ''.join(f'<div class="mg" style="--sc:{col}"><h4>{nom}</h4><div class="mgr">{"".join(cs)}</div></div>' for nom, col, cs in groupes)
    return f'<div class="titre-z"><h2>{titre}</h2><p>{sous}</p></div><div class="mh">{g}</div>'
