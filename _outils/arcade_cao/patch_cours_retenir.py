# Cours CAO 4e et 3e : partie « À retenir » avec schéma à recopier, sur le modèle du cours de 5e.
import re
def fleche(x1, x2, y, col='#0f4c81'):
    # trait jusqu'à la base de la pointe, pointe pleine de 10 px
    return (f'<line x1="{x1}" y1="{y}" x2="{x2-10}" y2="{y}" stroke="{col}" stroke-width="3"/>'
            f'<polygon points="{x2-10},{y-6} {x2},{y} {x2-10},{y+6}" fill="{col}"/>')
def schema(titre, boites, legende, col='#0f4c81', fond='#e0f2fe'):
    n = len(boites); W = 900; w = 150; gap = (W - 40 - n * w) / (n - 1); y = 70
    out = [f'<svg viewBox="0 0 {W} 190" role="img" aria-label="{titre}" style="width:100%;height:auto;display:block">',
           f'<text x="{W/2}" y="30" text-anchor="middle" font-size="17" font-weight="800" fill="{col}">{titre.upper()}</text>']
    for i, (a, b) in enumerate(boites):
        x = 20 + i * (w + gap)
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="12" fill="{fond}" stroke="{col}" stroke-width="2.5"/>'
                   f'<text x="{x+w/2}" y="{y+31}" text-anchor="middle" font-size="15" font-weight="800" fill="#0f172a">{a}</text>'
                   f'<text x="{x+w/2}" y="{y+52}" text-anchor="middle" font-size="12.5" font-weight="600" fill="#334155">{b}</text>')
        if i < n - 1: out.append(fleche(x + w + 4, x + w + gap - 4, y + 35, col))
    out.append(f'<text x="{W/2}" y="172" text-anchor="middle" font-size="14" font-weight="700" fill="#334155">{legende}</text></svg>')
    return ''.join(out)
CSS = '<style>.retenir-schema{background:#fff;border-radius:20px;padding:16px 18px;margin:12px 0 16px;box-shadow:0 10px 26px -18px rgba(15,23,42,.3)}.aretenir h3{font-size:16px;margin:14px 0 4px}.aretenir .rec{font-size:14px;font-weight:700;color:#64748b;margin:0 0 6px}</style>'
DATA = {
 '01_cours_cao_4e.html': (schema('Modéliser puis calculer une pièce', [('DESSIN COTÉ', 'cotes en mm'), ('PLAN', 'Dessus, Face, Droite'), ('ESQUISSE', 'fermée et cotée'), ('FONCTION', 'bossage / enlèvement'), ('MASSE', 'm = ρ × V')],
        'on calcule les cotes manquantes avant de dessiner ; la masse se lit avant de fabriquer'), '4ème'),
 '01_cours_cao_3e.html': (schema('Valider une pièce par simulation', [('MATÉRIAU', 'Re en MPa'), ('ENCASTREMENT', 'la pièce est tenue'), ('EFFORT', 'intensité, direction'), ('CONTRAINTE', 'σmax en MPa'), ('SÉCURITÉ', 's = Re ÷ σmax ≥ 2')],
        'si s < 1, la pièce casse ou se déforme : on épaissit, on change la forme ou le matériau', col='#7c2d12', fond='#ffedd5'), '3ème'),
}
for f, (svg, niv) in DATA.items():
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<section class="bloc" id="sTrace"><h2>Trace écrite</h2>(<ul class="trace">.*?</ul>)</section>', s, re.S)
    assert m, f
    new = (f'<section class="bloc aretenir" id="sTrace"><h2>À retenir</h2><div class="retenir-schema">{svg}</div>'
           f'<h3>Trace écrite</h3><p class="rec">À recopier sur le cahier, schéma compris.</p>{m.group(1)}</section>')
    s = s.replace(m.group(0), new)
    if '.retenir-schema' not in s: s = s.replace('</head>', CSS + '</head>', 1)
    s = s.replace(f'Séquence {niv} · Programmation', f'Séquence {niv} · CAO')
    open(f, 'w', encoding='utf-8').write(s); print('ok', f)
