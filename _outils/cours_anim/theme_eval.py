# Refonte graphique des évaluations sur PC (moteur à activités : .panneau / .entete-act / .zone-act …)
# Thème de la séquence, cartes modernes, canvas nets. Le moteur, le verrou et l'envoi Firebase ne sont pas touchés.
# Usage : python3 theme_eval.py fichier.html couleur couleur_foncee slug_image
import re, sys, os
f, C, CF, SLUG = sys.argv[1:5]
s = open(f, encoding='utf-8').read()
s = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n?<style id="theme-eval">.*?</style>\n?', '', s, flags=re.S)
D = os.path.dirname(os.path.abspath(__file__))
if 'id="hidpi-shim"' not in s and 'devicePixelRatio' not in s:
    shim = re.search(r"SHIM = '''(.*?)'''", open(os.path.join(D, 'build_bloc.py'), encoding='utf-8').read(), re.S).group(1)
    s = s.replace('</head>', shim + '</head>', 1)
s = re.sub(r"(function T\([^)]*\)\{[^}]*?c\.font=)'bold '", r"\1'800 '", s)
s = re.sub(r"(function T\([^)]*\)\{[^}]*?)px Segoe UI'", r"\1px Nunito, Segoe UI, sans-serif'", s)
CSS = f'''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<style id="theme-eval">
:root{{--c:{C};--cf:{CF};--ct:color-mix(in srgb,{C} 10%,#fff);--ligne:#e3e9f2;--ombre:0 16px 36px -18px color-mix(in srgb,{C} 45%,transparent),0 2px 6px rgba(15,23,42,.05)}}
body{{font-family:Nunito,'Segoe UI',system-ui,sans-serif;color:#1b2f4b;background:radial-gradient(900px 600px at 100% 0%,color-mix(in srgb,{C} 12%,transparent),transparent 70%),radial-gradient(800px 700px at 0% 100%,color-mix(in srgb,{C} 8%,transparent),transparent 70%),#f4f7fb;background-attachment:fixed}}
.estic-bar{{background:rgba(255,255,255,.85);backdrop-filter:blur(14px);border-bottom:1px solid var(--ligne);box-shadow:none;padding:10px 22px}}
.estic-bar .id b{{color:#1b2f4b;font-size:15px}}
.panneau{{border-radius:26px;background:rgba(255,255,255,.92);border:1px solid #fff;box-shadow:var(--ombre)}}
#ecranLogin::before,#ecranFin::before{{content:"";display:block;height:150px;margin:-1px -1px 18px;border-radius:22px;background:url(img/portail/{SLUG}.webp) center/cover no-repeat,var(--ct)}}
h1{{font-weight:900;color:#1b2f4b;letter-spacing:-.01em}}
.btn{{border-radius:999px;background:linear-gradient(135deg,var(--c),var(--cf));box-shadow:0 8px 18px -10px var(--c);font-family:inherit;font-weight:900}}
.btn.gris{{background:#e2e8f0;color:#1b2f4b;box-shadow:none}}
input,select{{border-radius:14px;font-family:inherit}}
input:focus,select:focus{{border-color:var(--c);box-shadow:0 0 0 4px var(--ct)}}
.barre{{height:9px;border-radius:99px}} .barre div{{background:linear-gradient(90deg,var(--c),var(--cf));border-radius:99px}}
.titre-act{{font-weight:900}}
.consigne-act{{background:var(--ct);border-left:0;border-radius:14px;font-weight:700}}
.zone-act svg,.zone-act canvas{{border-radius:16px;border-color:var(--ligne)}}
.etiqs button,.choix-cartes .cc{{border-radius:16px;font-family:inherit}}
.choix-cartes .cc.sel,.etiqs button.choisi{{border-color:var(--c);background:var(--ct)}}
.feedback{{border-radius:14px}}
.notefinale{{border-radius:22px}}
.notefinale .gros{{color:var(--cf)}}
table.res th{{background:linear-gradient(135deg,var(--c),var(--cf))}}
.vbox{{border-radius:26px;box-shadow:0 30px 60px -20px rgba(0,0,0,.45)}}
#verrouEval{{background:radial-gradient(800px 600px at 50% 30%,color-mix(in srgb,{C} 35%,#0f172a),#0f172a)!important}}
button,input,select{{font-family:inherit}}
button:focus-visible,a:focus-visible,input:focus-visible{{outline:3px solid #f59e0b;outline-offset:2px}}
</style>
'''
s = s.replace('</head>', CSS + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s); print('ok', f)
