#!/usr/bin/env python3
"""Retouches : étiquettes des schémas bac/BTS, correction de calcul du BTS (B3), thème moderne des pages lecture de plan et trajectoires. Idempotent."""
import os,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def maj(f,rs):
    p=os.path.join(R,f); s=open(p,encoding='utf-8').read()
    for a,b in rs:
        if a in s: s=s.replace(a,b)
        elif b not in s: raise SystemExit(f+' : '+a[:70])
    open(p,'w',encoding='utf-8').write(s)
maj('05_bac_si_portail.html',[("c.fillText('cellules',644,196)","c.fillText('cellules',648,250)"),("T2(c,'«deriveReqt»',430,120,10.5,'#94a3b8')","T2(c,'«deriveReqt»',482,117,11,'#64748b')")])
maj('05_bts_cpi_galet.html',[("— pensez à convertir en mètres","— en N·mm et en mm³, la contrainte sort en MPa"),("— pense à convertir en mètres","— en N·mm et en mm³, la contrainte sort en MPa")] if False else [("T2(c,'CHAÎNE DE COTES DE LA CONDITION Ja',430,28","T2(c,'CHAÎNE DE COTES DE LA CONDITION Ja',430,20")])
p=os.path.join(R,'05_bts_cpi_galet.html'); s=open(p,encoding='utf-8').read()
s=s.replace('— pense à convertir en mètres','— en N·mm et en mm³, la contrainte sort en MPa')
s=re.sub(r"Il faut <b>réduire l’IT total de 0,10 mm<\\?/b>.*?seule cote usinée dans l’entreprise\.","Il faut <b>resserrer les tolérances<\\/b>. Par exemple ± 0,03 sur les trois cotes : J<sub>a max<\\/sub> = 0,30 + 0,09 = <b>0,39 mm<\\/b> et J<sub>a min<\\/sub> = 0,21 mm. La condition est alors tenue. Resserrer la cote A toute seule ne suffit pas : même parfaite, il resterait 0,30 + 0,05 + 0,05 = 0,40 mm, sans aucune marge.",s,flags=re.S)
assert '0,39 mm' in s; open(p,'w',encoding='utf-8').write(s)
CSS='''<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800;900&display=swap" rel="stylesheet">
<style id="theme-plan">
:root{--acc:#1d4ed8;--accf:#1e3a8a;--fond:#f4f7fb;--encre:#1b2f4b;--o:0 16px 36px -18px rgba(30,64,175,.42),0 2px 6px rgba(15,23,42,.05)}
body{font-family:Nunito,'Segoe UI',system-ui,sans-serif;background:radial-gradient(900px 600px at 100% 0%,rgba(30,64,175,.12),transparent 70%),radial-gradient(800px 700px at 0% 100%,rgba(30,64,175,.08),transparent 70%),#f4f7fb;background-attachment:fixed}
.estic-bar{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.88);backdrop-filter:blur(14px);border-bottom:1px solid #e3e9f2;padding:10px 22px}
.estic-bar img{height:38px;width:auto}.estic-bar .id b{color:#1b2f4b;font-size:15px}.estic-bar .id span,.estic-bar .copy{color:#64748b;font-size:12.5px}
main{padding:26px 18px 60px}
h1{font-size:clamp(27px,3.4vw,40px);font-weight:900;color:#1b2f4b;line-height:1.1;text-wrap:balance;margin-bottom:10px}.sous{color:#5b6b80;font-size:16px;font-weight:700;margin-bottom:16px}
.materiel{background:#fff;border:0;border-left:7px solid var(--acc);border-radius:18px;text-align:left;font-size:16px;font-weight:700;padding:14px 20px;box-shadow:var(--o);line-height:1.5;margin-bottom:18px}
.seg,.mseg{background:#fff;border-radius:14px;color:#5b6b80;box-shadow:0 6px 16px -12px rgba(30,64,175,.5);font-size:12.5px}.mseg .lab{color:#5b6b80;font-size:12px}.mseg .num{background:#eaf0fc;color:var(--accf)}.seg .et,.mseg .et{color:#a9b6cc}
.seg.faite,.mseg.faite{background:#dcfce7;color:#166534}.seg.faite .et,.mseg.faite .et{color:#16a34a}.mseg.faite .num{background:#16a34a}
.seg.courante,.mseg.courante{outline:0;background:linear-gradient(135deg,var(--acc),var(--accf));color:#fff}.mseg.courante .lab,.seg.courante .et,.mseg.courante .et{color:#fff}
.partie{color:#5b6b80;letter-spacing:0;font-size:15px}
.ex,.carte,.mission{border:0;border-radius:24px;box-shadow:var(--o);padding:24px 26px}
.enonce,.histoire{background:#eaf0fc;border-left:0;border-radius:16px;font-size:16.5px;font-weight:600;line-height:1.55;padding:15px 20px}
.consigne{font-size:18px;font-weight:900;color:#1b2f4b}
.cahier{border-radius:16px;font-size:16px;font-weight:700}.cahier h3{letter-spacing:0;font-size:15px}
.cadre,.vue{border-color:#d9e2f0;border-radius:18px}canvas{border-color:#d9e2f0;border-radius:18px;background:#fff}
.champ input,table.saisie input{border:2px solid #d9e2f0;border-radius:12px;font-weight:800}
table.saisie th,table.saisie td{border-color:#e3e9f2}table.saisie th{background:#eaf0fc}
.qcm button,#choix button,.onglets button,.access button{font-family:inherit;border:2px solid #d9e2f0;border-radius:14px;font-weight:800;color:#1b2f4b}
.onglets{margin-bottom:12px}.onglets button{border-radius:999px}.access button.actif{background:#eaf0fc}
.aide3d,.memo{background:#eaf0fc;border-color:#d9e2f0;border-radius:14px;color:#334155}
.btn{font-family:inherit;border-radius:999px;background:linear-gradient(135deg,var(--acc),var(--accf));box-shadow:0 8px 18px -10px var(--acc);min-height:44px}.btn.sec{background:#e3e9f2;color:#1b2f4b;box-shadow:none}
button:focus-visible,input:focus-visible{outline:3px solid #f59e0b;outline-offset:2px}
</style>
'''
for f in ['02_tp_lecture_plan','08_exo_lecture_plan','06_exo_trajectoires']:
    p=os.path.join(R,f+'.html'); s=open(p,encoding='utf-8').read()
    s=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2\?family=Nunito[^>]*>\n<style id="theme-plan">.*?</style>\n','',s,flags=re.S)
    s=s.replace('</head>',CSS+'</head>',1).replace('<span>Technologie · ESTIC</span>','<span>Sciences de l’ingénieur · ESTIC</span>').replace('<b>bielle 2</b>et le','<b>bielle 2</b> et le')
    open(p,'w',encoding='utf-8').write(s)
f=os.path.join(R,'01_cours_lecture_plan.html'); s=open(f,encoding='utf-8').read(); open(f,'w',encoding='utf-8').write(s.replace('<span>Technologie · ESTIC</span>','<span>Sciences de l’ingénieur · ESTIC</span>'))
print('ok')
