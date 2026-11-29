# Retire les emojis d'une page : les décoratifs (suivis d'une espace) disparaissent, les autres sont remplacés
# à l'affichage par des pictogrammes vectoriels (texte HTML, SVG et canvas).
# Usage : python3 sans_emoji.py fichier.html
import re, sys, json
f = sys.argv[1]; s = open(f, encoding='utf-8').read()
VS = '️?'
EMO = r'[\U0001F300-\U0001FAFF☀-➿⭐⭕]'
# 1) préfixes décoratifs : « 🎯 Titre », « … ✨ » → supprimés
s = re.sub(r' ' + EMO + VS + r'(?=<|\'|"|$)', '', s)            # « texte ✨</div> »
s = re.sub(EMO + VS + r' (?=\S)', '', s)                           # « 🎯 Titre »
s = s.replace("content: '📖 DÉFINITION'", "content: 'DÉFINITION'").replace("content: '🎮 INTERACTIF'", "content: 'INTERACTIF'")
# 2) pictogrammes vectoriels (24×24, trait = couleur courante)
P = {
 '💰': '<circle cx="12" cy="13" r="7"/><path d="M12 9v8M14.5 10.5c-.5-1-1.5-1.3-2.5-1.3-1.4 0-2.5.8-2.5 1.9 0 2.6 5 1.4 5 4 0 1.1-1.1 1.9-2.5 1.9-1 0-2-.4-2.5-1.3M9 4h6l-1.5 2.5h-3z"/>',
 '🤝': '<path d="M3 11l4-4 4 2 3-2 7 5-3 3M7 7l-4 4 6 6 2-1M11 16l2 2 2-1M13 14l2 2 2-1"/>',
 '🌱': '<path d="M12 21v-9M12 12c0-4-3-7-8-7 0 5 3 7 8 7zM12 14c0-3 2.5-6 8-6 0 4-3 6-8 6z"/>',
 '🌍': '<circle cx="12" cy="12" r="9"/><path d="M5 8c3 0 3 3 5 3s2 3 1 5M14 3c0 3 3 3 3 6s-2 3-1 6"/>',
 '⛏': '<path d="M4 9c4-5 12-5 16 0M12 6l-6 15"/>',
 '🏭': '<path d="M3 21V11l5 3v-3l5 3V6h4l1 15zM7 18h2M12 18h2"/>',
 '🚚': '<path d="M2 7h11v9H2zM13 10h4l4 3v3h-8"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>',
 '📱': '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
 '♻': '<path d="M8 6l2-3h4l2 3M17 9l2 3-2 4h-3M7 16H4l-1-3 2-3M9 4l-3 5M18 15l-3 5M8 20l-4-5"/>',
 '🗑': '<path d="M4 7h16M10 7V4h4v3M6 7l1 14h10l1-14M10 11v6M14 11v6"/>',
 '⚡': '<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>',
 '🌳': '<path d="M12 22v-7M12 15a6 6 0 1 0-5-9 5 5 0 0 0 0 8 5 5 0 0 0 10 0 5 5 0 0 0 0-8"/>',
 '🚗': '<path d="M3 15v-3l2-5h14l2 5v3zM5 12h14"/><circle cx="7" cy="16" r="2"/><circle cx="17" cy="16" r="2"/>',
 '🍌': '<path d="M5 5c-1 8 4 14 14 12-7-1-11-6-11-12z"/><path d="M5 5l-1-2"/>',
 '🍶': '<path d="M10 2h4v4l2 3v13H8V9l2-3zM8 13h8"/>',
 '🔋': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M19 10h2v4h-2M7 12h3M8.5 10.5v3M13 12h3"/>',
 '📦': '<path d="M3 7l9-4 9 4v10l-9 4-9-4zM3 7l9 4 9-4M12 11v10"/>',
 '🥤': '<path d="M6 6h12l-1.5 16h-9zM9 2l3 4M5 6h14"/>',
 '☕': '<path d="M4 9h12v6a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM16 11h2a2 2 0 0 1 0 4h-2M8 3v3M12 3v3"/>',
 '💡': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z"/>',
 '🥫': '<ellipse cx="12" cy="5" rx="6" ry="2"/><path d="M6 5v14c0 1 3 2 6 2s6-1 6-2V5M6 10h12"/>',
 '🔥': '<path d="M12 22c4 0 7-3 7-7 0-5-4-7-5-12-2 3-3 5-3 7-1-1-2-2-2-4-2 2-4 5-4 9 0 4 3 7 7 7z"/>',
 '🏗': '<path d="M4 21V6M4 6h16M8 6l-4 4M20 6v5M18 11h4v4h-4zM2 21h20"/>',
 '🛒': '<path d="M3 4h3l3 11h10l2-8H7"/><circle cx="10" cy="19" r="1.6"/><circle cx="17" cy="19" r="1.6"/>',
 '❤': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z" fill="#f43f5e" stroke="#f43f5e"/>',
 '🖤': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z" fill="none" stroke="#64748b"/>',
 '💔': '<path d="M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8l-1 4 3 2-2 3 2 4.8M12 6.2A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11"/>',
 '🌟': '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
 '🎉': '<path d="M3 21l5-14 9 9zM14 3v3M19 8h3M17 4l-2 2M20 12l-2-1"/>',
 '📘': '<path d="M4 4h6a2 2 0 0 1 2 2v14a2 2 0 0 0-2-2H4zM20 4h-6a2 2 0 0 0-2 2v14a2 2 0 0 1 2-2h6z"/>',
 '🎮': '<path d="M6 9h12a4 4 0 0 1 4 4v1a3 3 0 0 1-5.4 1.8L15 14H9l-1.6 1.8A3 3 0 0 1 2 14v-1a4 4 0 0 1 4-4zM7 11.5v3M5.5 13h3"/>',
 '🟢': '<circle cx="12" cy="12" r="8" fill="#4ade80" stroke="#4ade80"/>',
 '🟧': '<rect x="4" y="4" width="16" height="16" rx="3" fill="#fbbf24" stroke="#fbbf24"/>',
 '🟠': '<circle cx="12" cy="12" r="8" fill="#fb923c" stroke="#fb923c"/>',
 '🔴': '<circle cx="12" cy="12" r="8" fill="#fb7185" stroke="#fb7185"/>',
}

def en_chemins(svg):
    out=[]
    for m in re.finditer(r'<(\w+)([^>]*)/>', svg):
        tag, at = m.group(1), dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(2)))
        fill = at.get('fill') if at.get('fill') not in (None,'none') else None
        g = lambda k: float(at.get(k,0))
        if tag=='path': d=at['d']
        elif tag=='circle': cx,cy,r=g('cx'),g('cy'),g('r'); d=f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0'
        elif tag=='ellipse': cx,cy,rx,ry=g('cx'),g('cy'),g('rx'),g('ry'); d=f'M{cx-rx} {cy}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0'
        elif tag=='rect':
            x,y,w,h,r=g('x'),g('y'),g('width'),g('height'),g('rx'); d=f'M{x+r} {y}h{w-2*r}a{r} {r} 0 0 1 {r} {r}v{h-2*r}a{r} {r} 0 0 1 {-r} {r}h{-(w-2*r)}a{r} {r} 0 0 1 {-r} {-r}v{-(h-2*r)}a{r} {r} 0 0 1 {r} {-r}z'
        else: continue
        out.append([d, fill, at.get('stroke')])
    return out
PC = {k: en_chemins(v) for k,v in P.items()}
JS = '''<script id="pictos-js">
/* Remplace à l'affichage les emojis restants par des pictogrammes dessinés (texte, SVG, canvas). */
(function(){ const P=%s; const PC=%s; const RX=/(%s)\\uFE0F?/gu; const NS='http://www.w3.org/2000/svg';
 const svgStr=(k,col)=>'<svg xmlns="'+NS+'" viewBox="0 0 24 24" width="1em" height="1em" fill="none" stroke="'+(col||'currentColor')+'" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="vertical-align:-0.15em">'+P[k]+'</svg>';
 function textes(root){ const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT); const L=[]; let n; while(n=w.nextNode()){ RX.lastIndex=0; if(RX.test(n.nodeValue)) L.push(n); }
  L.forEach(n=>{ const par=n.parentNode; if(!par||par.nodeName==='SCRIPT'||par.nodeName==='STYLE') return;
   if(par.namespaceURI===NS&&par.nodeName.toLowerCase()==='text'){ const k=(RX.lastIndex=0,[...n.nodeValue.matchAll(RX)])[0][1], fs=parseFloat(par.getAttribute('font-size')||16), x=parseFloat(par.getAttribute('x')||0), y=parseFloat(par.getAttribute('y')||0), col=par.getAttribute('fill');
    const g=document.createElementNS(NS,'g'); g.setAttribute('transform','translate('+(x-fs/2)+','+(y-fs*0.85)+') scale('+(fs/24)+')'); g.setAttribute('fill','none'); g.setAttribute('stroke',col||'currentColor'); g.setAttribute('stroke-width','2'); g.setAttribute('stroke-linecap','round'); g.setAttribute('stroke-linejoin','round');
    const tmp=document.createElementNS(NS,'svg'); tmp.innerHTML=P[k]; while(tmp.firstChild) g.appendChild(tmp.firstChild); par.replaceWith(g); return; }
   const span=document.createElement('span'); span.innerHTML=n.nodeValue.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'})[c]).replace(RX,(m,k)=>svgStr(k)); n.replaceWith(...span.childNodes); }); }
 const C=CanvasRenderingContext2D.prototype, ft=C.fillText;
 function dessine(ctx,k,x,y,fs){ ctx.save(); ctx.translate(x,y); ctx.scale(fs/24,fs/24); ctx.lineCap='round'; ctx.lineJoin='round';
  PC[k].forEach(([d,fill,st])=>{ const p=new Path2D(d); if(fill){ ctx.fillStyle=fill; ctx.fill(p); } else { ctx.strokeStyle='rgba(11,18,32,.85)'; ctx.lineWidth=4.2; ctx.stroke(p); ctx.strokeStyle='#ffffff'; ctx.lineWidth=2; ctx.stroke(p); } }); ctx.restore(); }
 C.fillText=function(t,x,y,mw){ t=String(t); RX.lastIndex=0; if(!RX.test(t)) return ft.call(this,t,x,y,mw); const m=/([\\d.]+)px/.exec(this.font||''), fs=m?parseFloat(m[1]):16; RX.lastIndex=0; const ks=[...t.matchAll(RX)].map(a=>a[1]); const reste=t.replace(RX,'').trim();
  const al=this.textAlign; let x0=al==='center'?x-fs*ks.length/2:(al==='right'||al==='end'?x-fs*ks.length:x);
  const tb=this.textBaseline, y0=tb==='middle'?y-fs/2:(tb==='top'||tb==='hanging'?y:(tb==='bottom'||tb==='ideographic'?y-fs:y-fs*0.85)); ks.forEach((k,i)=>dessine(this,k,x0+i*fs,y0,fs));
  if(reste) ft.call(this,reste,al==='center'?x:x+fs*ks.length+4,y,mw); };
 const go=()=>{ textes(document.body); new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(n=>{ if(n.nodeType===3&&n.parentNode) textes(n.parentNode); else if(n.nodeType===1) textes(n); }))).observe(document.body,{childList:true,subtree:true,characterData:false}); };
 document.readyState==='loading'?document.addEventListener('DOMContentLoaded',go):go();
})();
</script>
''' % (json.dumps(P, ensure_ascii=False), json.dumps(PC), '|'.join(re.escape(k) for k in sorted(P, key=len, reverse=True)))
s = re.sub(r'<script id="pictos-js">.*?</script>\n?', '', s, flags=re.S)
s = s.replace('</head>', JS + '</head>', 1)
open(f, 'w', encoding='utf-8').write(s)
reste = sorted(set(m.group(0) for m in re.finditer(EMO + VS, re.sub(r'<script id="pictos-js">.*?</script>', '', s, flags=re.S))))
print('ok', f, 'emojis restants (gérés par les pictogrammes) :', ''.join(reste))
