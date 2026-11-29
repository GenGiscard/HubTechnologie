# Refonte d'un cours au gabarit « bloc » : thème moderne (cours_theme_bloc.py) + rendu net des canvas (HiDPI)
# Usage : python3 build_bloc.py fichier.html couleur couleur_foncee slug [hidpi]
import sys, subprocess, os
f, C, CF, SLUG = sys.argv[1:5]; HD = len(sys.argv) > 5 and sys.argv[5] == 'hidpi'
D = os.path.dirname(os.path.abspath(__file__))
s = open(f, encoding='utf-8').read()
SHIM = '''<script id="hidpi-shim">
/* Rendu net sur écran haute définition : le canvas garde ses dimensions logiques
   (width/height lus et écrits par les scripts), la mémoire d'image est agrandie. */
(function(){ const P=HTMLCanvasElement.prototype, gc=P.getContext, dW=Object.getOwnPropertyDescriptor(P,'width'), dH=Object.getOwnPropertyDescriptor(P,'height');
 const R=Math.min(3,Math.max(2,(window.devicePixelRatio||1)*1.5));
 P.getContext=function(t,o){ const c=gc.call(this,t,o); if(t!=='2d'||this.__hd) return c; const cv=this; cv.__hd=1;
  let lw=dW.get.call(cv), lh=dH.get.call(cv); const cw=cv.isConnected?getComputedStyle(cv).width:''; if(!cv.style.width&&(!cw||cw===lw+'px'||cw==='auto')){ cv.style.width=lw+'px'; cv.style.maxWidth=cv.style.maxWidth||'100%'; } cv.style.height='auto';
  const st=c.setTransform.bind(c), rt=c.resetTransform?c.resetTransform.bind(c):null;
  const appl=()=>{ dW.set.call(cv,Math.round(lw*R)); dH.set.call(cv,Math.round(lh*R)); st(R,0,0,R,0,0); };
  Object.defineProperty(cv,'width',{get:()=>lw,set:v=>{ lw=+v; appl(); },configurable:true});
  Object.defineProperty(cv,'height',{get:()=>lh,set:v=>{ lh=+v; appl(); },configurable:true});
  c.setTransform=function(a,b,cc,d,e,f){ if(typeof a==='object') return st(a); st(a*R,b*R,cc*R,d*R,e*R,f*R); };
  if(rt) c.resetTransform=function(){ st(R,0,0,R,0,0); };
  appl(); return c; };
})();
</script>
'''
if HD and 'id="hidpi-shim"' not in s:
    s = s.replace('</head>', SHIM + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s)
import re
s2 = open(f, encoding='utf-8').read()
s2 = re.sub(r"(function T\(c,s,x,y,t,co,al(?:,b)?\)\{c\.font=)'bold '", r"\1'800 '", s2)
s2 = re.sub(r"(function T\(c,s,x,y,t,co,al,b\)\{c\.font=\(b===false\?'':)'bold '", r"\1'800 '", s2)
s2 = re.sub(r"(function T\([^)]*\)\{[^}]*?)px Segoe UI'", r"\1px Nunito, Segoe UI, sans-serif'", s2)
open(f, 'w', encoding='utf-8').write(s2)
TH = 'cours_theme_nav.py' if '<div class="appli">' in s2 else 'cours_theme_bloc.py'
r = subprocess.run(['python3', os.path.join(D, TH), f, C, CF, SLUG], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-300:])
