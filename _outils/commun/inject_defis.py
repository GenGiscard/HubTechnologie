"""Ajoute (ou met à jour) le « Défi final » à la fin de chaque TP listé dans defis_tp.py.
Usage : python3 inject_defis.py <dossier du Hub>   (idempotent ; à lancer avant securiser.py)"""
import os, sys, re, json, html
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import defis_tp

ATL = open(os.path.join(ICI, 'atelier.js'), encoding='utf-8').read()
DEB, FIN = '<!--DEFI-FINAL-->', '<!--/DEFI-FINAL-->'
CSS = '''#defi-final{display:none;font-family:Nunito,system-ui,sans-serif;color:#0f172a;text-align:left;line-height:1.45}
#defi-final.df-inline{display:block;max-width:1060px;margin:34px auto 40px;padding:0 14px;box-sizing:border-box}
#defi-final.df-modal{display:block;position:fixed;inset:0;z-index:2147483000;background:rgba(15,23,42,.72);overflow:auto;padding:24px 12px;box-sizing:border-box}
#defi-final .df-in{background:#fff;border:3px solid #4f46e5;border-radius:20px;padding:18px 18px 14px;box-shadow:0 14px 40px rgba(15,23,42,.18);max-width:1060px;margin:0 auto;box-sizing:border-box}
#defi-final .df-tete{display:flex;align-items:center;gap:10px;margin-bottom:6px}
#defi-final .df-badge{background:#4f46e5;color:#fff;font-weight:900;font-size:12px;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:4px 12px}
#defi-final .df-x{margin-left:auto;display:none;font:inherit;font-weight:800;border:0;background:#e2e8f0;border-radius:10px;padding:6px 12px;cursor:pointer;color:#0f172a}
#defi-final.df-modal .df-x{display:inline-block}
#defi-final h2.df-t{font-size:22px;margin:4px 0 4px;color:#1e1b4b;font-weight:900;border:0;padding:0;background:none}
#defi-final p.df-c{margin:0 0 6px;font-size:15px;font-weight:700;color:#334155}
#defi-final .df-corr{margin-top:10px;background:#f0fdf4;border:2px solid #16a34a;border-radius:12px;padding:10px 12px;font-weight:700;font-size:14px;color:#14532d}
#defi-btn{position:fixed;left:14px;bottom:14px;z-index:2147482999;font:800 14px Nunito,system-ui,sans-serif;background:#4f46e5;color:#fff;border:0;border-radius:999px;padding:10px 16px;box-shadow:0 6px 18px rgba(79,70,229,.4);cursor:pointer}
#defi-btn.ok{background:#16a34a;box-shadow:0 6px 18px rgba(22,163,74,.4)}'''

JS = '''(function(){
const S=document.getElementById('defi-final'), B=document.getElementById('defi-btn'), C=document.getElementById('defi-corr');
function place(){ const de=document.documentElement, bs=getComputedStyle(document.body), hs=getComputedStyle(de);
  const bloque=/hidden|clip/.test(bs.overflow+bs.overflowY+hs.overflow+hs.overflowY);
  if(!bloque && de.scrollHeight>innerHeight+80) S.classList.add('df-inline'); }
function ouvrir(){ if(S.classList.contains('df-inline')){ S.scrollIntoView({behavior:'smooth',block:'start'}); return; } S.classList.add('df-modal'); }
B.onclick=ouvrir; S.querySelector('.df-x').onclick=()=>S.classList.remove('df-modal');
S.addEventListener('click',e=>{ if(e.target===S) S.classList.remove('df-modal'); });
const ok=()=>{ C.hidden=false; B.classList.add('ok'); B.textContent='Défi final réussi'; };
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',()=>{ place(); ATELIER.monter('defi-hote',DEFI_CFG,ok); });
else { place(); ATELIER.monter('defi-hote',DEFI_CFG,ok); }
})();'''

def bloc(page, d):
    cfg = dict(d['cfg'], cle='defi-' + page.replace('.html', ''))
    j = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    E = lambda t: html.escape(t, quote=False)
    return (DEB + '<section id="defi-final" aria-label="Défi final"><div class="df-in"><div class="df-tete"><span class="df-badge">Défi final</span>'
            '<button type="button" class="df-x">Fermer</button></div>'
            f'<h2 class="df-t">{E(d["titre"])}</h2><p class="df-c">{E(d["consigne"])}</p><div id="defi-hote"></div>'
            f'<div class="df-corr" id="defi-corr" hidden>Correction — {E(d["corr"])} Recopie ton travail sur ton cahier.</div></div></section>'
            '<button type="button" id="defi-btn">Défi final</button>'
            f'<style>{CSS}</style><script>{ATL}\nconst DEFI_CFG={j};\n{JS}</script>' + FIN)

def main(rep):
    n = 0
    for page, d in defis_tp.DEFIS.items():
        f = os.path.join(rep, page)
        if not os.path.exists(f):
            print('absent :', page); continue
        s = open(f, encoding='utf-8').read()
        b = bloc(page, d)
        if DEB in s:
            s2 = re.sub(re.escape(DEB) + r'[\s\S]*?' + re.escape(FIN), lambda m: b, s, count=1)
        else:
            low = s.lower()
            i = low.rfind('</main>')
            if i < 0: i = low.rfind('</body>')
            if i < 0:
                print('pas de </body> :', page); continue
            s2 = s[:i] + b + s[i:]
        if s2 != s:
            open(f, 'w', encoding='utf-8').write(s2); n += 1
    print(n, 'défis finaux injectés ou mis à jour')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, '..', '..'))
