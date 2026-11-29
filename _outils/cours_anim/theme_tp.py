# Refonte graphique des TP « missions » (header.tp / .progression / .acti > .boite) : thème de la séquence,
# en-tête avec image, cartes modernes, canvas nets (HiDPI) et police des schémas.
# Usage : python3 theme_tp.py fichier.html couleur couleur_foncee slug_image
import re, sys, os
f, C, CF, SLUG = sys.argv[1:5]
s = open(f, encoding='utf-8').read()
s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n?<style id="theme-tp">.*?</style>\n?', '', s, flags=re.S)
D = os.path.dirname(os.path.abspath(__file__))
# rendu net des canvas (même cale que les cours « blocs »)
if 'id="hidpi-shim"' not in s:
    shim = re.search(r"SHIM = '''(.*?)'''", open(os.path.join(D, 'build_bloc.py'), encoding='utf-8').read(), re.S).group(1)
    s = s.replace('</head>', shim + '</head>', 1)
# police des textes dessinés
s = re.sub(r"(function T\([^)]*\)\{[^}]*?c\.font=)'bold '", r"\1'800 '", s)
s = re.sub(r"(function T\([^)]*\)\{[^}]*?)px Segoe UI'", r"\1px Nunito, Segoe UI, sans-serif'", s)
# couleur des schémas : la teinte générique du gabarit prend la couleur de la séquence
s = re.sub(r'<script(?![^>]*src)[^>]*>.*?</script>', lambda m: m.group(0).replace("'#0e7490'", "'"+C+"'").replace('"#0e7490"', '"'+C+'"').replace("'#155e75'", "'"+CF+"'").replace('"#155e75"', '"'+CF+'"'), s, flags=re.S)
# en-tête : texte + image de la séquence
if 'class="tp-txt"' not in s:
    s = re.sub(r'<header class="tp">(.*?)</header>', lambda m: f'<header class="tp"><div class="tp-txt">{m.group(1)}</div><img class="tp-img" src="img/portail/{SLUG}.webp" alt="" onerror="this.remove()"></header>', s, count=1, flags=re.S)
CSS = f'''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<style id="theme-tp">
:root{{--cyan:{C};--c:{C};--cf:{CF};--ct:color-mix(in srgb,{C} 10%,#fff);--ink:#1b2f4b;--ligne:#e3e9f2;--ombre:0 16px 36px -18px color-mix(in srgb,{C} 45%,transparent),0 2px 6px rgba(15,23,42,.05)}}
body{{font-family:Nunito,'Segoe UI',system-ui,sans-serif;color:var(--ink);background:radial-gradient(900px 600px at 100% 0%,color-mix(in srgb,{C} 12%,transparent),transparent 70%),radial-gradient(800px 700px at 0% 100%,color-mix(in srgb,{C} 8%,transparent),transparent 70%),#f4f7fb;background-attachment:fixed}}
.estic-bar{{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.85);backdrop-filter:blur(14px);border-bottom:1px solid var(--ligne);box-shadow:none;padding:10px 22px}}
.estic-bar .id b{{color:var(--ink);font-size:15px}}
header.tp{{max-width:1020px;display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:26px;align-items:center;margin-top:30px}}
header.tp:has(.tp-txt:only-child){{grid-template-columns:1fr}}
header.tp h1{{font-size:clamp(30px,3.6vw,44px);line-height:1.08;color:var(--ink);font-weight:900;text-wrap:balance}}
header.tp p{{font-size:16.5px;color:#3b4d66;line-height:1.55}}
.tp-img{{width:100%;border-radius:24px;aspect-ratio:16/10;object-fit:cover;box-shadow:var(--ombre)}}
.progression{{max-width:1020px}}
.progression .seg{{height:9px;border-radius:99px}}
.progression .seg.ok{{background:linear-gradient(90deg,var(--c),var(--cf))}}
.progression .score{{background:#fff;border-radius:999px;padding:5px 14px;box-shadow:var(--ombre);color:var(--cf)}}
.acti{{max-width:1020px}}
.boite{{border-top:0;border-radius:24px;background:rgba(255,255,255,.9);border:1px solid #fff;box-shadow:var(--ombre);padding:26px 28px}}
.boite h2{{color:var(--ink);font-weight:900;font-size:22px}}
.boite h2 .badge{{background:linear-gradient(135deg,var(--c),var(--cf));border-radius:12px;box-shadow:0 8px 18px -10px var(--c)}}
.boite .consigne{{background:var(--ct);border-left:0;border-radius:14px;font-weight:700;color:var(--ink)}}
.verrou{{border-radius:24px;background:rgba(244,247,251,.8)}}
.canvatp{{border-radius:16px;border-color:var(--ligne);background:#fff}}
.btn{{border-radius:999px;background:linear-gradient(135deg,var(--c),var(--cf));box-shadow:0 8px 18px -10px var(--c);min-height:44px;padding:0 22px}}
.etiqbar button,.minicas .cas button,.ordre button,.blocs-diag button{{border-radius:999px;font-family:inherit}}
.ordre button,.blocs-diag button,.slots .slot,.panne,.minicas .cas,.question{{border-radius:16px}}
.verdict{{border-radius:14px}}
.rappel{{border-radius:14px}}
input,select,button,textarea{{font-family:inherit}}
button:focus-visible,a:focus-visible,input:focus-visible{{outline:3px solid #f59e0b;outline-offset:2px}}
@media(max-width:820px){{header.tp{{grid-template-columns:1fr}}.tp-img{{max-width:460px}}}}
</style>
'''
s = s.replace('</head>', CSS + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s); print('ok', f)
