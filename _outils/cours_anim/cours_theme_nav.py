# Refonte graphique des cours au gabarit « sommaire latéral » (div.appli > nav + main > section)
# Usage : python3 cours_theme_nav.py fichier.html couleur couleur_foncee slug_image
import re, sys
f, C, CF, SLUG = sys.argv[1:5]
s = open(f, encoding='utf-8').read()
s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n?<style id="theme-nav">.*?</style>\n?', '', s, flags=re.S)
s = re.sub(r'</b>(?=[A-Za-zÀ-ÿ0-9])', '</b> ', s)
# en-tête : titre + sous-titre + image
if 'class="tete-nav"' not in s:
    s = re.sub(r'(<main>\s*)(<h1>.*?</h1>\s*(?:<p class="sous">.*?</p>|<div class="sous">.*?</div>)?)',
               lambda m: m.group(1) + f'<div class="tete-nav"><div class="tete-txt">{m.group(2)}</div><img class="tete-img" src="img/portail/{SLUG}.webp" alt="" onerror="this.remove()"></div>', s, count=1, flags=re.S)
CSS = f'''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<style id="theme-nav">
:root{{--acc:{C};--accf:{CF};--ct:color-mix(in srgb,{C} 10%,#fff);--ink:#1b2f4b;--ligne:#e3e9f2;--ombre:0 16px 36px -18px color-mix(in srgb,{C} 45%,transparent),0 2px 6px rgba(15,23,42,.05)}}
body{{font-family:Nunito,'Segoe UI',system-ui,sans-serif;color:var(--ink);background:radial-gradient(900px 600px at 100% 0%,color-mix(in srgb,{C} 12%,transparent),transparent 70%),radial-gradient(800px 700px at 0% 100%,color-mix(in srgb,{C} 8%,transparent),transparent 70%),#f4f7fb;background-attachment:fixed}}
.estic-bar{{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.85);backdrop-filter:blur(14px);border-bottom:1px solid var(--ligne);padding:10px 22px}}
.estic-bar .id b{{color:var(--ink);font-size:15px}}.estic-bar .id span,.estic-bar .copy{{color:#64748b}}
.appli{{max-width:1240px;gap:18px;padding:0 14px}}
nav{{top:70px;height:auto;max-height:calc(100vh - 90px);margin-top:20px;width:220px;background:rgba(255,255,255,.78);backdrop-filter:blur(14px);border:1px solid #fff;border-radius:22px;box-shadow:var(--ombre);padding:14px 10px}}
nav h2{{letter-spacing:0;text-transform:none;font-size:13px;font-weight:900;color:var(--accf)}}
nav a{{font-weight:800;color:#5b6b80;border-left:0;border-radius:12px}}
nav a:hover{{background:var(--ct);color:var(--accf)}}
nav a.actif{{background:linear-gradient(135deg,var(--acc),var(--accf));color:#fff}}
main{{padding:20px 6px 60px}}
.tete-nav{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:26px;align-items:center;margin:10px 0 26px}}
.tete-nav:has(.tete-txt:only-child){{grid-template-columns:1fr}}
.tete-txt h1{{text-align:left;font-size:clamp(34px,4vw,50px);line-height:1.05;color:var(--ink);font-weight:900;margin:0 0 10px;text-wrap:balance}}
.tete-txt .sous{{text-align:left;font-size:17.5px;color:#3b4d66;line-height:1.55}}
.tete-img{{width:100%;border-radius:26px;aspect-ratio:16/10;object-fit:cover;box-shadow:var(--ombre)}}
section{{background:rgba(255,255,255,.88);border:1px solid #fff;border-radius:24px;box-shadow:var(--ombre);padding:26px 28px}}
section h2{{font-size:clamp(22px,2.4vw,28px);color:var(--ink);font-weight:900;border-bottom:0;padding-bottom:0}}
section h2::after{{content:"";display:block;width:52px;height:6px;border-radius:99px;background:linear-gradient(90deg,var(--acc),color-mix(in srgb,var(--acc) 40%,#fff));margin-top:10px}}
p,li{{color:#334155}} p b,li b{{color:var(--accf)}}
canvas{{border-radius:16px;border:1px solid var(--ligne);background:#fff}}
#sObj{{border-left-color:var(--acc)!important;border-radius:22px!important;box-shadow:var(--ombre);border-color:#fff!important}}
.cmd button{{border-radius:999px;border:1.5px solid var(--ligne);font-weight:800;min-height:42px}}
.cmd button.actif,.cmd button:hover{{border-color:var(--acc);background:var(--ct);color:var(--accf)}}
.legende{{font-size:15px;font-weight:700;color:var(--ink);background:var(--ct);border-left:0;border-radius:14px;padding:12px 16px}}
.enigme{{border-radius:18px}}
.retenir{{border-radius:18px;background:#fff;border:1px solid var(--ligne);box-shadow:var(--ombre)}}
table{{border-radius:14px;overflow:hidden}} th{{background:linear-gradient(135deg,var(--acc),var(--accf));color:#fff}} th,td{{border-color:var(--ligne)}}
button:focus-visible,a:focus-visible{{outline:3px solid #f59e0b;outline-offset:2px}}
@media(max-width:900px){{.tete-nav{{grid-template-columns:1fr}}nav{{display:none}}}}
</style>
'''
s = s.replace('</head>', CSS + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s); print('ok', f)
