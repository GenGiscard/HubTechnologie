#!/usr/bin/env python3
"""Rend illisibles, dans le code source (Ctrl+U), les scripts des pages qui contiennent
des secrets : codes d'évaluation, mot de passe professeur, réponses des évaluations.

- Chaque <script> en ligne est chiffré (XOR + base64) puis remplacé par un petit chargeur
  qui le déchiffre, l'exécute comme un script normal (mêmes variables globales, même ordre)
  et le retire aussitôt du DOM.
- Les blocs « codes professeur » des hubs (<span class="codeprof">) sont chiffrés de la même façon.
- Dans les évaluations, Ctrl+U, Ctrl+S, F12 et Ctrl+Maj+I/J/C sont bloqués (simple dissuasion).

Ce n'est pas une sécurité absolue (un élève très motivé peut décoder avec les outils
développeur), mais plus rien n'est lisible dans « Afficher le code source ».

Usage : python3 _outils/commun/securiser.py [dossier]   (idempotent : à relancer après chaque génération)
        python3 _outils/commun/securiser.py --clair f1.html f2.html   (remet en clair pour modifier à la main)
"""
import base64, glob, os, re, sys

MDP = 'Agostini2025'
CLE = 'gugusse-estic-saint-dizier'
MARQUE = 'data-s="1"'
RX_SCRIPT = re.compile(r'<script(?P<a>[^>]*)>(?P<c>.*?)</script>', re.S | re.I)
RX_CODE = [re.compile(p) for p in (
    r'(?:var|const|let)\s+CODE\s*=\s*["\']([A-Z0-9]{4,12})["\']',
    r'\bCODE\s*=\s*["\']([A-Z0-9]{4,12})["\']',
    r'code:"([A-Z0-9]{4,12})"',
    r'CODE_EVAL\s*=\s*["\']([A-Z0-9]{4,12})["\']')]

def chiffrer(txt):
    b = txt.encode('utf-8'); k = CLE.encode()
    return base64.b64encode(bytes(x ^ k[i % len(k)] for i, x in enumerate(b))).decode()

DEC = ('var d=document,c=d.currentScript,k="%s",b=atob("%s"),u=new Uint8Array(b.length);'
       'for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i)^k.charCodeAt(i%%k.length);var t=new TextDecoder().decode(u);')

def chargeur_script(code, attrs=''):
    return ('<script %s%s>(function(){' % (MARQUE, attrs) + DEC % (CLE, chiffrer(code))
            + 'var s=d.createElement("script");s.text=t;c.parentNode.insertBefore(s,c.nextSibling);s.remove();c.remove();})()</script>')

def chargeur_html(html):
    return ('<script %s>(function(){' % MARQUE + DEC % (CLE, chiffrer(html))
            + 'c.insertAdjacentHTML("beforebegin",t);c.remove();})()</script>')

ANTI = ('<script %s>document.addEventListener("keydown",function(e){var k=(e.key||"").toLowerCase();'
        'if(e.key==="F12"||((e.ctrlKey||e.metaKey)&&(k==="u"||k==="s"))||((e.ctrlKey||e.metaKey)&&e.shiftKey&&(k==="i"||k==="j"||k==="c"))){e.preventDefault();e.stopPropagation();}},true);</script>' % MARQUE)

def bloc_codeprof(s):
    """Remplace chaque <span class="codeprof"...>...</span> (spans imbriqués) par un chargeur."""
    out, i = [], 0
    while True:
        j = s.find('<span class="codeprof"', i)
        if j < 0: out.append(s[i:]); break
        out.append(s[i:j]); k, prof = j, 0
        for m in re.finditer(r'<span\b|</span>', s[j:]):
            prof += 1 if m.group(0) == '<span' else -1
            if prof == 0: k = j + m.end(); break
        out.append(chargeur_html(s[j:k])); i = k
    return ''.join(out)

RX_CHARGEUR = re.compile(r'<script data-s="1"([^>]*)>\(function\(\)\{var d=document,c=d.currentScript,k="[^"]*",b=atob\("([^"]*)"\).*?\}\)\(\)</script>', re.S)

def dechiffrer(b64):
    b = base64.b64decode(b64); k = CLE.encode()
    return bytes(x ^ k[i % len(k)] for i, x in enumerate(b)).decode('utf-8')

def codes_connus(fichiers):
    codes = set()
    for f in fichiers:
        if not os.path.basename(f).startswith('04_evaluation_'): continue
        s = open(f, encoding='utf-8').read()
        s += ''.join(dechiffrer(m.group(2)) for m in RX_CHARGEUR.finditer(s))
        for rx in RX_CODE: codes.update(rx.findall(s))
    return codes

def traiter(f, codes):
    s = open(f, encoding='utf-8').read()
    if 'http-equiv="refresh"' in s: return False
    nom = os.path.basename(f)
    sensible = nom.startswith('04_evaluation_') or MDP in s or any(c in s for c in codes)
    if not sensible: return False
    s0 = s
    def rep(m):
        a, c = m.group('a'), m.group('c')
        if MARQUE in a or re.search(r'\bsrc\s*=', a) or not c.strip(): return m.group(0)
        t = re.search(r'type\s*=\s*["\']?([^"\'\s>]+)', a)
        if t and t.group(1).lower() not in ('text/javascript', 'application/javascript'): return m.group(0)
        return chargeur_script(c, a)
    s = bloc_codeprof(s)
    s = RX_SCRIPT.sub(rep, s)
    if nom.startswith('04_evaluation_') and ANTI not in s:
        s = s.replace('<head>', '<head>\n' + ANTI, 1) if '<head>' in s else ANTI + s
    if s != s0:
        open(f, 'w', encoding='utf-8').write(s); return True
    return False

def en_clair(f):
    s = open(f, encoding='utf-8').read()
    s = s.replace(ANTI + '\n', '').replace(ANTI, '')
    def rep(m):
        t = dechiffrer(m.group(2))
        return t if 'insertAdjacentHTML("beforebegin",t)' in m.group(0) else '<script' + m.group(1) + '>' + t + '</script>'
    s = RX_CHARGEUR.sub(rep, s)
    open(f, 'w', encoding='utf-8').write(s)

if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == '--clair':
    for f in sys.argv[2:]: en_clair(f); print('en clair :', f)
    sys.exit(0)

if __name__ == '__main__':
    D = sys.argv[1] if len(sys.argv) > 1 else '.'
    fichiers = sorted(glob.glob(os.path.join(D, '*.html')))
    codes = codes_connus(fichiers)
    n = sum(traiter(f, codes) for f in fichiers)
    # contrôle : plus aucun secret en clair
    restes = []
    for f in fichiers:
        s = open(f, encoding='utf-8').read()
        if 'http-equiv="refresh"' in s: continue
        for c in list(codes) + [MDP]:
            if c in s: restes.append((os.path.basename(f), c))
    print(f'{n} pages sécurisées · {len(codes)} codes protégés')
    for r in restes[:40]: print('ENCORE EN CLAIR :', *r)
