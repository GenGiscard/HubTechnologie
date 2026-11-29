# Refonte d'un cours Cycle 4 (ancien gabarit diaporama) :
#  1) remplace le moteur + les 3 animations par anim_lib.js + anim_c4.js + scènes redessinées
#  2) redessine la trace écrite (même contenu, rendu net HiDPI, flèches propres)
#  3) applique le thème moderne (cours_theme.py) avec l'image d'intro du portail
# Usage : python3 build_c4.py fichier.html couleur couleur_foncee slug scenes.js
import re, sys, subprocess, json, os
f, C, CF, SLUG, SC = sys.argv[1:6]
D = os.path.dirname(os.path.abspath(__file__))
s = open(f, encoding='utf-8').read()

# 1) animations
DEB = "/* ====== Moteur d'animations pédagogiques en phases ====== */"
FIN = "/* ---------- Boutons + auto + menu + clavier ---------- */"
if DEB in s:
    a = s.index(DEB); b = s.index(FIN, a)
else:  # déjà refait : on repart du bloc précédent
    a = s.index("/* ============================================================\n MOTEUR D'ANIMATIONS"); b = s.index(FIN, a)
js = open(os.path.join(D, 'anim_lib.js'), encoding='utf-8').read() + '\n' + open(os.path.join(D, 'anim_c4.js'), encoding='utf-8').read() + '\n' + open(SC, encoding='utf-8').read()
s = s[:a] + js + '\n' + s[b:]

# 2) trace écrite
m = re.search(r'<script>\s*\(function\(\)\{\s*var cv=document\.getElementById\("cvTrace"\).*?</script>', s, re.S)
if m:
    t = m.group(0)
    B = json.loads(re.search(r'var B=(\[.*?\]), A=', t).group(1))
    T = re.findall(r'T\("([^"]+)",430', t)
    new = '''<script>
/* ═══ schéma de la trace écrite ═══ */
window.addEventListener('DOMContentLoaded',function(){
  const cv=document.getElementById("cvTrace"); if(!cv) return;
  const W=860,H=200,dpr=2.5; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext("2d"); c.setTransform(dpr,0,0,dpr,0,0);
  const B=%s, A="%s", F="%s", TI=%s, BAS=%s;
  const fond=n=>{ const v=parseInt(A.slice(1),16); return `rgba(${v>>16},${v>>8&255},${v&255},${n})`; };
  const dessin=()=>{ c.clearRect(0,0,W,H); c.fillStyle="#fff"; c.fillRect(0,0,W,H);
   G.texte(c,TI,430,30,F,15);
   const n=B.length, m=24, e=30, w=Math.floor((W-2*m-(n-1)*e)/n);
   B.forEach((b,i)=>{ const x=m+i*(w+e);
    c.save(); c.shadowColor=fond(.2); c.shadowBlur=10; c.shadowOffsetY=3; const g=c.createLinearGradient(0,56,0,128); g.addColorStop(0,fond(.05)); g.addColorStop(1,fond(.13)); c.fillStyle='#fff'; G.boite(c,x,56,w,72,14); c.fill(); c.fillStyle=g; c.fill(); c.restore();
    c.strokeStyle=A; c.lineWidth=2; G.boite(c,x,56,w,72,14); c.stroke();
    c.fillStyle=A; c.beginPath(); c.arc(x+18,74,10,0,7); c.fill(); G.texte(c,String(i+1),x+18,78.5,'#fff',12);
    G.texte(c,b[0],x+w/2+8,90,F,13); G.texte(c,b[1],x+w/2,111,"#52627a",11.5);
    if(i<n-1) G.fleche(c,x+w+3,92,x+w+e-3,92,A,4);
   });
   G.texte(c,BAS,430,170,"#475569",13.5);
  };
  dessin(); document.fonts&&document.fonts.ready&&document.fonts.ready.then(dessin);
});
</script>''' % (json.dumps(B, ensure_ascii=False), C, CF, json.dumps(T[0], ensure_ascii=False), json.dumps(T[-1], ensure_ascii=False))
    s = s[:m.start()] + new + s[m.end():]
open(f, 'w', encoding='utf-8').write(s)
r = subprocess.run(['python3', os.path.join(D, 'cours_theme.py'), f, C, CF, SLUG], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-300:])
