# Partie E — Centrage court, procédés d'obtention, spécifications GPS (DR1 à DR3)
from gen import fr, vec, cadre, note, fbloc, etapes, svg

SYM = {
 'planeite': '<svg width="34" height="22" viewBox="0 0 34 22"><path d="M8 18L14 4h18l-6 14z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'perp': '<svg width="26" height="22" viewBox="0 0 26 22"><path d="M13 3v16M3 19h20" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>',
 'loc': '<svg width="26" height="26" viewBox="0 0 26 26"><circle cx="13" cy="13" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M13 2v22M2 13h22" stroke="currentColor" stroke-width="2"/></svg>',
 'para': '<svg width="26" height="22" viewBox="0 0 26 22"><path d="M8 19L14 3M14 19L20 3" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>',
 'coax': '<svg width="26" height="26" viewBox="0 0 26 26"><circle cx="13" cy="13" r="10" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="13" cy="13" r="5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'circ': '<svg width="26" height="26" viewBox="0 0 26 26"><circle cx="13" cy="13" r="9" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'cyl': '<svg width="34" height="26" viewBox="0 0 34 26"><circle cx="17" cy="13" r="8" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 22L16 4M18 22L24 4" stroke="currentColor" stroke-width="2"/></svg>',
 'batt': '<svg width="26" height="26" viewBox="0 0 26 26"><path d="M5 21L19 7" stroke="currentColor" stroke-width="2.2"/><path d="M21 5l-8 2 6 6z" fill="currentColor"/></svg>',
}
def cartouche(sym, val, refs=()):
    cases = f'<span style="display:grid;place-items:center;padding:4px 8px;border-right:1.6px solid #0f172a">{SYM[sym]}</span><span style="padding:4px 10px;font-weight:700{";border-right:1.6px solid #0f172a" if refs else ""}">{val}</span>' + ''.join(f'<span style="padding:4px 10px;font-weight:700;{"border-right:1.6px solid #0f172a" if i < len(refs) - 1 else ""}">{r}</span>' for i, r in enumerate(refs))
    return f'<span style="display:inline-flex;align-items:stretch;border:1.6px solid #0f172a;border-radius:3px;background:#fff;color:#0f172a;vertical-align:middle;font-family:Inter,sans-serif">{cases}</span>'

E_CENTRAGE = r'''{W:960,H:540,phases:[
 {t:"Le moteur se fixe sur le porte-scie par sa bride FF130.",d:3.5},
 {t:"Mise en position : appui-plan prépondérant sur A…",d:3.5},
 {t:"…et centrage court sur B : un épaulement Ø110 j6 de longueur T = 3,5 mm.",d:4},
 {t:"Rapport de guidage : L/D = T/N = 3,5/110 ≈ 0,032 < 0,8 : centrage court.",d:4.5},
 {t:"Maintien en position : quatre boulons H M8-60 sur un rayon de 65 mm.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8'); D.grille(c,30);
  const x0=420, cy=270; const ins=ph===0?1-K.ease(p):0; const dx=ins*160;
  // porte-scie (plaque)
  c.fillStyle='#fbcfe8'; c.strokeStyle='#be185d'; c.lineWidth=2.5; c.fillRect(x0,90,60,360); c.strokeRect(x0,90,60,360); c.fillStyle='#fff'; c.fillRect(x0,cy-56,60,112); c.strokeRect(x0,cy-56,60,112);
  D.t(c,'porte-scie (3)',x0+30,72,{s:14,c:'#be185d',w:800});
  // moteur (corps + bride + centrage)
  const xm=x0+12-dx; c.fillStyle='#16a34a'; D.boite(c,xm-300,cy-110,240,220,18); c.fill(); for(let k=0;k<9;k++){ c.strokeStyle='#15803d'; c.lineWidth=3; c.beginPath(); c.moveTo(xm-290+k*26,cy-104); c.lineTo(xm-290+k*26,cy+104); c.stroke(); }
  c.fillStyle='#86efac'; c.strokeStyle='#15803d'; c.lineWidth=2; c.fillRect(xm-60,cy-160,48,320); c.strokeRect(xm-60,cy-160,48,320);
  c.fillStyle=ph>=2?'#fde047':'#bbf7d0'; c.fillRect(xm-12,cy-55,12+(ph>=2?0:0),110); c.strokeRect(xm-12,cy-55,12,110);
  c.fillStyle='#475569'; c.fillRect(xm,cy-12,140,24); D.t(c,'arbre moteur',xm+192,cy-10,{s:13,c:'#475569',w:800});
  if(ph>=1){ c.fillStyle='rgba(219,39,119,.25)'; c.fillRect(x0-4,90,8,cy-56-90); c.fillRect(x0-4,cy+56,8,450-cy-56); D.pastille(c,'A : appui-plan prépondérant',x0+150,130,'#db2777',{s:14}); }
  if(ph>=2){ D.pastille(c,'B : centrage court Ø110 j6',x0+190,cy+36,'#ca8a04',{s:14}); D.tm(c,'T',xm-6,cy-74,{s:18,c:'#ca8a04'}); D.cote(c,xm-82,cy-55,xm-82,cy+55,'','#ca8a04',0); D.pastille(c,'N = Ø110',xm-150,cy,'#ca8a04',{s:14}); }
  if(ph>=3){ D.carte(c,560,330,370,100,'#db2777',{f:'#fdf2f8',actif:ph===3}); D.tm(c,'L/D = 3,5/110 ≈ 0,032',745,365,{s:22,c:'#9d174d'}); D.t(c,'≪ 0,8 : centrage court',745,402,{s:16,c:'#9d174d',w:800}); }
  if(ph>=4){ [-1,1].forEach(s=>{ const y=cy+s*95; c.fillStyle='#334155'; c.fillRect(xm-70,y-6,200,12); c.fillStyle='#1e293b'; c.fillRect(xm-80,y-14,14,28); c.fillRect(x0+60,y-12,16,24); }); D.pastille(c,'4 × H M8-60',x0-200,cy+150,'#334155',{s:14}); }
 }}'''

E_PROCEDES = r'''{W:960,H:540,phases:[
 {t:"Six postes produits, des plats d’acier allié de 10 mm : la mécanosoudure s’impose.",d:4},
 {t:"Les plats sont découpés (laser ou plasma), puis assemblés par soudage (MAG).",d:4.5},
 {t:"Surface A : surfaçage par fraisage.",d:4},
 {t:"Surface B : alésage (barre d’alésage ou alésoir) sur fraiseuse.",d:4},
 {t:"Quatre trous Ø9 H13 : perçage sur fraiseuse ou perceuse à colonne.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  if(ph<=1){ const k=ph===1?K.ease(p):0; const P=[[180,150,280,24],[180,174,24,220],[436,174,24,220],[180,394,280,24]]; P.forEach(([x,y,w,h],i)=>{ const ox=(i-1.5)*60*(1-k), oy=(i%2?1:-1)*40*(1-k); c.fillStyle='#cbd5e1'; c.strokeStyle='#475569'; c.lineWidth=2; c.fillRect(x+ox,y+oy,w,h); c.strokeRect(x+ox,y+oy,w,h); });
   if(ph===1&&p>.5){ const q=(p-.5)*2; c.strokeStyle='#f59e0b'; c.lineWidth=6; c.lineCap='round'; [[204,174,204,174+220*q],[436,174,436,174+220*q]].forEach(([a,b,c2,d])=>{ c.beginPath(); c.moveTo(a,b); c.lineTo(c2,d); c.stroke(); }); D.halo(c,204,174+220*q,30,'rgba(253,224,71,.6)'); c.lineCap='butt'; }
   const crit=[['petite série : 6 postes',0],['plats d’acier allié ≥ 10 mm',0],['géométrie de tôles planes',0],['rigidité et coût d’outillage nul',0]]; crit.forEach(([s],i)=>{ D.carte(c,560,110+i*80,360,60,'#db2777',{f:'#fdf2f8',al:K.ease(ph===0?p*4-i:1)}); c.globalAlpha=K.ease(ph===0?p*4-i:1); D.t(c,s,740,140+i*80,{s:16,c:'#9d174d',w:800}); c.globalAlpha=1; });
   D.pastille(c,ph===1?'découpe puis soudage MAG':'plats d’acier à assembler',320,90,'#be185d',{s:15}); }
  if(ph===2){ c.fillStyle='#e2e8f0'; c.fillRect(120,300,520,90); c.strokeStyle='#475569'; c.lineWidth=2; c.strokeRect(120,300,520,90); const xf=140+((T*120)%480); c.fillStyle='rgba(219,39,119,.25)'; c.fillRect(120,296,xf-120,6);
   c.save(); c.translate(xf,250); c.fillStyle='#64748b'; c.fillRect(-14,-140,28,110); c.save(); c.scale(1,.3); c.rotate(T*12); for(let k=0;k<6;k++){ c.rotate(Math.PI/3); c.fillStyle=k%2?'#94a3b8':'#cbd5e1'; c.fillRect(0,-12,70,24); } c.restore(); c.restore(); D.pastille(c,'fraise à surfacer → surface A',380,450,'#db2777',{s:15}); }
  if(ph===3){ c.fillStyle='#e2e8f0'; c.fillRect(200,150,400,260); c.strokeStyle='#475569'; c.lineWidth=2; c.strokeRect(200,150,400,260); c.fillStyle='#fff'; c.fillRect(350,150,100,260); c.strokeRect(350,150,100,260);
   const yb=150+((T*60)%240); c.fillStyle='#475569'; c.fillRect(392,40,16,yb-30); c.save(); c.translate(400,yb+10); c.rotate(T*10); c.fillStyle='#f59e0b'; c.fillRect(-48,-4,48,8); c.restore(); D.pastille(c,'barre d’alésage → Ø110 H7 (surface B)',400,460,'#db2777',{s:15}); }
  if(ph===4){ c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(400,280,180,0,7); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke(); c.fillStyle='#fff'; c.beginPath(); c.arc(400,280,70,0,7); c.fill(); c.stroke();
   const n=Math.min(4,Math.floor(K.ease(p)*4.99)); for(let k=0;k<4;k++){ const a=Math.PI/4+k*Math.PI/2; const x=400+130*Math.cos(a), y=280+130*Math.sin(a); c.fillStyle=k<n?'#334155':'#cbd5e1'; c.beginPath(); c.arc(x,y,12,0,7); c.fill(); }
   const k=Math.min(3,n); const a=Math.PI/4+k*Math.PI/2; const xf=400+130*Math.cos(a), yf=280+130*Math.sin(a); c.fillStyle='#94a3b8'; c.fillRect(xf-6,yf-150,12,140); c.strokeStyle='#475569'; for(let y=yf-150;y<yf-14;y+=10){ c.beginPath(); c.moveTo(xf-6,y); c.lineTo(xf+6,y+6); c.stroke(); }
   D.pastille(c,'4 × Ø9 H13 sur R65, perçage',400,500,'#db2777',{s:15}); }
 }}'''

E_PLAN = r'''{W:960,H:540,phases:[
 {t:"Élément tolérancé : la surface réelle, nominalement plane (skin model).",d:4},
 {t:"Zone de tolérance : l’espace entre deux plans parallèles distants de 0,05 mm.",d:4},
 {t:"Pas de référence : la zone est libre de s’orienter au mieux.",d:4},
 {t:"Conforme si toute la surface réelle est dans la zone.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const P=SUP.iso(470,320,1); const L=360, Wd=220; const pts=[]; const zf=(x,y)=>6*Math.sin(x/40+T*.6)*Math.cos(y/50)+4*Math.sin(y/30);
  // surface ondulée par lignes
  for(let j=0;j<=10;j++){ c.beginPath(); for(let i=0;i<=24;i++){ const x=-L/2+i*L/24, y=-Wd/2+j*Wd/10, z=zf(x,y); const q=P(x,y,z); i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.strokeStyle='rgba(190,24,93,.75)'; c.lineWidth=1.6; c.stroke(); }
  for(let i=0;i<=12;i++){ c.beginPath(); for(let j=0;j<=10;j++){ const x=-L/2+i*L/12, y=-Wd/2+j*Wd/10, z=zf(x,y); const q=P(x,y,z); j?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.strokeStyle='rgba(190,24,93,.35)'; c.lineWidth=1; c.stroke(); }
  if(ph>=1){ const k=ph===1?K.ease(p):1; [-12,12].forEach(z0=>{ const q=[[-L/2,-Wd/2],[L/2,-Wd/2],[L/2,Wd/2],[-L/2,Wd/2]].map(([x,y])=>P(x,y,z0*k+(1-k)*z0*3)); c.beginPath(); q.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1])); c.closePath(); c.fillStyle='rgba(37,99,235,.10)'; c.fill(); c.strokeStyle='#2563eb'; c.lineWidth=2; c.stroke(); });
   const a=P(L/2,Wd/2,-12), b=P(L/2,Wd/2,12); D.cote(c,a[0]+30,a[1],b[0]+30,b[1],'0,05','#2563eb'); }
  if(ph>=2) D.pastille(c,'zone libre : aucune référence',480,60,'#2563eb',{s:15});
  if(ph>=3) D.pastille(c,'surface réelle entièrement dans la zone : conforme',480,480,'#16a34a',{s:15});
 }}'''

E_PERP = r'''{W:960,H:540,phases:[
 {t:"Élément tolérancé : l’axe réel du cylindre Ø110 H7 (surface B).",d:4},
 {t:"Référence A : plan tangent à la surface A, côté libre de la matière, minimisant les écarts.",d:4.5},
 {t:"Zone : un cylindre de diamètre 0,1 mm, d’axe perpendiculaire au PLAN-A.",d:4.5},
 {t:"Conforme si l’axe réel est entièrement dans ce petit cylindre.",d:4}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8');
  const P=SUP.iso(480,330,1);
  // surface A (plan réel ondulé) et plan associé
  const zA=(x,y)=>3*Math.sin(x/30)+2*Math.cos(y/25);
  for(let j=0;j<=8;j++){ c.beginPath(); for(let i=0;i<=20;i++){ const x=-200+i*20, y=-160+j*40; const q=P(x,y,zA(x,y)-4); i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.strokeStyle='rgba(100,116,139,.6)'; c.lineWidth=1.2; c.stroke(); }
  D.t(c,'surface A réelle',220,430,{s:14,c:'#475569',w:800});
  if(ph>=1){ const q=[[-200,-160],[200,-160],[200,160],[-200,160]].map(([x,y])=>P(x,y,3)); c.beginPath(); q.forEach((v,i)=>i?c.lineTo(v[0],v[1]):c.moveTo(v[0],v[1])); c.closePath(); c.fillStyle='rgba(219,39,119,.12)'; c.fill(); c.strokeStyle='#db2777'; c.lineWidth=2; c.stroke(); D.pastille(c,'PLAN-A associé',760,420,'#db2777',{s:14}); }
  // axe réel (ligne légèrement gauche)
  c.beginPath(); for(let k=0;k<=20;k++){ const z=k*12, x=Math.sin(k/3+T)*3+k*.35, y=Math.cos(k/4)*3; const q=P(x,y,z); k?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.strokeStyle='#0f172a'; c.lineWidth=3; c.stroke(); { const q=P(8,0,250); D.t(c,'axe réel de B',q[0]+70,q[1],{s:14,c:'#0f172a',w:800}); }
  if(ph>=2){ const k=ph===2?K.ease(p):1; const r=12; for(let z of [0,240*k]){ c.beginPath(); for(let a=0;a<=40;a++){ const an=a/40*2*Math.PI; const q=P(r*Math.cos(an),r*Math.sin(an),z); a?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.strokeStyle='#2563eb'; c.lineWidth=2; c.stroke(); }
   [[r,0],[-r,0],[0,r],[0,-r]].forEach(([x,y])=>{ const a=P(x,y,0), b=P(x,y,240*k); c.strokeStyle='rgba(37,99,235,.6)'; c.beginPath(); c.moveTo(a[0],a[1]); c.lineTo(b[0],b[1]); c.stroke(); }); D.pastille(c,'zone : cylindre Ø0,1 ⊥ PLAN-A',260,80,'#2563eb',{s:14}); }
  if(ph>=3) D.pastille(c,'axe réel dans la zone : conforme',480,490,'#16a34a',{s:14});
 }}'''

E_LOC = r'''{W:960,H:540,phases:[
 {t:"Éléments tolérancés : les axes réels des 4 trous Ø9 H13 (un groupe).",d:4},
 {t:"Référence primaire A : le PLAN-A associé à la surface A.",d:4},
 {t:"Référence secondaire B : l’axe du cylindre associé à B, perpendiculaire au PLAN-A.",d:4.5},
 {t:"Zones : 4 cylindres Ø0,1 à 90° sur un rayon de 65 mm, perpendiculaires à A, centrés sur B.",d:5},
 {t:"Leur orientation autour de B est fixée par l’angle de 45° : système de références A puis B.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8'); D.grille(c,30);
  const cx=360,cy=280,R=170; // vue de face (plan A)
  c.fillStyle='#fbcfe8'; c.beginPath(); c.arc(cx,cy,R+60,0,7); c.fill(); c.strokeStyle='#be185d'; c.lineWidth=2; c.stroke(); c.fillStyle='#fff'; c.beginPath(); c.arc(cx,cy,72,0,7); c.fill(); c.stroke();
  for(let k=0;k<4;k++){ const a=Math.PI/4+k*Math.PI/2; const x=cx+R*Math.cos(a)+Math.sin(T+k)*2.5, y=cy+R*Math.sin(a)+Math.cos(T*1.2+k)*2.5; c.fillStyle='#fff'; c.beginPath(); c.arc(cx+R*Math.cos(a),cy+R*Math.sin(a),20,0,7); c.fill(); c.strokeStyle='#be185d'; c.stroke(); if(ph>=0){ c.fillStyle='#0f172a'; c.beginPath(); c.arc(x,y,4,0,7); c.fill(); } }
  if(ph>=1) D.pastille(c,'A : plan de la face (primaire)',cx,40,'#db2777',{s:14});
  if(ph>=2){ c.strokeStyle='#0f172a'; c.lineWidth=1.5; c.setLineDash([8,4,2,4]); c.beginPath(); c.moveTo(cx-R-80,cy); c.lineTo(cx+R+80,cy); c.moveTo(cx,cy-R-80); c.lineTo(cx,cy+R+80); c.stroke(); c.setLineDash([]); c.fillStyle='#0f172a'; c.beginPath(); c.arc(cx,cy,5,0,7); c.fill(); D.pastille(c,'B : DROITE-B (secondaire)',cx-135,cy+22,'#0f172a',{s:13}); }
  if(ph>=3){ const k=ph===3?K.ease(p):1; c.strokeStyle='#2563eb'; c.lineWidth=1.5; c.setLineDash([5,4]); c.beginPath(); c.arc(cx,cy,R,0,7); c.stroke(); c.setLineDash([]);
   for(let j=0;j<4;j++){ const a=Math.PI/4+j*Math.PI/2; c.strokeStyle='#2563eb'; c.lineWidth=2.5; c.beginPath(); c.arc(cx+R*Math.cos(a),cy+R*Math.sin(a),9*k,0,7); c.stroke(); } D.cote(c,cx,cy,cx+R*Math.cos(Math.PI/4),cy+R*Math.sin(Math.PI/4),'R65','#2563eb'); }
  if(ph>=4){ c.strokeStyle='#ea580c'; c.lineWidth=2.5; c.beginPath(); c.arc(cx,cy,110,0,Math.PI/4); c.stroke(); D.t(c,'45°',cx+134,cy+34,{s:16,c:'#ea580c',w:900}); }
  // cartouche
  D.carte(c,640,120,290,300,'#db2777',{f:'#fff'}); D.t(c,'4 × Ø9 H13',785,150,{s:18,c:'#0f172a',w:800});
  c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(670,175,230,46); [710,790,845].forEach(x=>{ c.beginPath(); c.moveTo(x,175); c.lineTo(x,221); c.stroke(); }); c.beginPath(); c.arc(690,198,10,0,7); c.stroke(); c.beginPath(); c.moveTo(690,184); c.lineTo(690,212); c.moveTo(676,198); c.lineTo(704,198); c.stroke();
  D.t(c,'Ø0,1',750,198,{s:16,c:'#0f172a',w:800}); D.t(c,'A',817,198,{s:16,c:'#0f172a',w:800}); D.t(c,'B',872,198,{s:16,c:'#0f172a',w:800});
  const lig=[['localisation (position)',0],['groupe de 4 éléments',0],['références : système A puis B',1],['zone composée : 4 cylindres',3]]; lig.forEach(([s,k],i)=>{ if(ph>=k&&!c.FIG) D.t(c,'• '+s,665,260+i*36,{s:15,c:'#334155',a:'left',w:700}); });
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#500724','#831843'); const cx=230,cy=200,R=110; c.fillStyle='#fbcfe8'; c.beginPath(); c.arc(cx,cy,R+40,0,7); c.fill(); c.fillStyle='#831843'; c.beginPath(); c.arc(cx,cy,48,0,7); c.fill();
 for(let k=0;k<4;k++){ const a=Math.PI/4+k*Math.PI/2+T*.15; const x=cx+R*Math.cos(a), y=cy+R*Math.sin(a); c.fillStyle='#831843'; c.beginPath(); c.arc(x,y,14,0,7); c.fill(); c.strokeStyle='#93c5fd'; c.lineWidth=2; c.beginPath(); c.arc(x,y,7+2*Math.sin(T*2),0,7); c.stroke(); }
 c.strokeStyle='#fdf2f8'; c.lineWidth=2; c.strokeRect(410,170,190,44); [450,520].forEach(x=>{ c.beginPath(); c.moveTo(x,170); c.lineTo(x,214); c.stroke(); }); c.beginPath(); c.arc(430,192,9,0,7); c.stroke(); c.beginPath(); c.moveTo(430,180); c.lineTo(430,204); c.moveTo(418,192); c.lineTo(442,192); c.stroke(); D.t(c,'Ø0,1',485,192,{s:16,c:'#fdf2f8',w:800}); D.t(c,'A  B',560,192,{s:16,c:'#fdf2f8',w:800}); D.t(c,'tolérancement normalisé',505,250,{s:14,c:'#fbcfe8',w:800}); }'''

COURS = {
 'sections': [
  {'id': 'centrage', 'court': 'Centrage court', 'titre': 'Montrer que le centrage du moteur est court (E.1)',
   'chapo': 'Comparer une longueur et un diamètre : un critère, un calcul, une conclusion.',
   'html': '<div id="anE1"></div>' + fbloc(f'{fr("L", "D")} = {fr("T", "N")} = {fr("3,5", "110")} ≈ 0,032   ≪ 0,8   ⇒   {cadre("centrage court")}', 'E.1') + '<table class="t"><tr><th>Bride FF130</th><th>M</th><th>N j6</th><th>P</th><th>T</th><th>n</th><th>S</th><th>LA</th></tr><tr><td>valeurs (mm)</td><td>130</td><td>110</td><td>160</td><td>3,5</td><td>4</td><td>10</td><td>10</td></tr></table>' + note('info', 'centrage court (L/D < 0,8) : il ne fait que <b>centrer</b> (2 degrés de liberté supprimés), l’orientation vient de l’<b>appui-plan prépondérant</b>. Un centrage long (L/D > 1,5) orienterait lui-même l’axe : associé à un appui plan, le montage serait hyperstatique.')},
  {'id': 'assemblage', 'court': 'Assemblage permanent', 'titre': 'Proposer un procédé d’assemblage permanent (E.2)',
   'chapo': 'La question demande des critères de choix : quantité, matériau, géométrie, coût.',
   'html': '<div id="anE2"></div>' + '<div class="cols"><div class="carte"><h4>Quantité</h4><p>Six postes : petite série, pas d’outillage coûteux (moulage, forge) à amortir.</p></div><div class="carte"><h4>Matériau et forme</h4><p>Plats d’acier allié de 10 mm minimum : des tôles planes, faciles à découper et à souder.</p></div><div class="carte"><h4>Procédé</h4><p>Découpe laser ou plasma des plats, puis <b>soudage à l’arc (MAG)</b> : ensemble mécanosoudé.</p></div></div>' + note('astuce', 'après soudage, l’ensemble se déforme et garde des contraintes résiduelles : on prévoit un détensionnement puis on usine les surfaces fonctionnelles <b>après</b> soudage. Le dire montre ta culture de fabrication.')},
  {'id': 'usinage', 'court': 'Procédés d’usinage', 'titre': 'Obtenir les surfaces A, B et les trous (E.3)',
   'chapo': 'Une surface, un procédé, une justification par la tolérance demandée.',
   'html': '<table class="t"><tr><th>Surface</th><th>Exigence</th><th>Procédé</th></tr><tr><td>A (plan d’appui)</td><td>planéité 0,05</td><td>surfaçage par <b>fraisage</b> (fraise à surfacer)</td></tr><tr><td>B (Ø110 H7)</td><td>IT 7, perpendicularité Ø0,1 / A</td><td><b>alésage</b> à la barre d’alésage sur fraiseuse (ou alésoir), dans la même prise de pièce que A</td></tr><tr><td>4 × Ø9 H13</td><td>IT 13, localisation Ø0,1 / A B</td><td><b>perçage</b> sur fraiseuse (ou perceuse à colonne)</td></tr></table>' + note('jury', 'la partie E est la mieux réussie (28,3 %) et certains candidats ne traitent presque qu’elle. Elle ne suffit pas pour être admissible, mais elle doit être <b>parfaite</b>.')},
  {'id': 'planeite', 'court': 'Planéité (DR1)', 'titre': 'Décoder la planéité 0,05 (E.4)',
   'chapo': 'Une spécification de forme : un élément, aucune référence.',
   'html': f'<p style="text-align:center;margin:10px 0">{cartouche("planeite", "0,05")}</p><div id="anE3"></div>' + '<table class="t"><tr><th>Rubrique du DR1</th><th>Réponse</th></tr><tr><td>Désignation, type</td><td>Planéité, <b>forme</b></td></tr><tr><td>Élément tolérancé</td><td><b>unique</b> : surface nominalement plane</td></tr><tr><td>Élément de référence / référence spécifiée</td><td>aucun</td></tr><tr><td>Zone de tolérance</td><td><b>simple</b> : volume limité par deux plans parallèles distants de 0,05 mm</td></tr><tr><td>Contraintes</td><td>aucune (zone libre)</td></tr><tr><td>Condition de conformité</td><td>l’élément tolérancé doit se situer tout entier dans la zone</td></tr></table>'},
  {'id': 'perpendicularite', 'court': 'Perpendicularité (DR2)', 'titre': 'Décoder la perpendicularité Ø0,1 A (E.5)',
   'chapo': 'Une spécification d’orientation : la zone est orientée par rapport à la référence.',
   'html': f'<p style="text-align:center;margin:10px 0">{cartouche("perp", "Ø0,1", ["A"])}</p><div id="anE4"></div>' + '<table class="t"><tr><th>Rubrique du DR2</th><th>Réponse</th></tr><tr><td>Désignation, type</td><td>Perpendicularité, <b>orientation</b></td></tr><tr><td>Élément tolérancé</td><td><b>unique</b> : ligne nominalement rectiligne, axe réel du cylindre B</td></tr><tr><td>Élément de référence</td><td><b>unique</b> : surface A nominalement plane</td></tr><tr><td>Référence spécifiée</td><td><b>simple</b> : PLAN-A associé, tangent côté libre de la matière, minimisant les écarts</td></tr><tr><td>Zone</td><td><b>simple</b> : cylindre de diamètre 0,1 mm</td></tr><tr><td>Contraintes</td><td>axe de la zone perpendiculaire au PLAN-A</td></tr></table>' + note('piege', 'le symbole Ø devant 0,1 change tout : la zone est un <b>cylindre</b>, pas deux plans parallèles.')},
  {'id': 'localisation', 'court': 'Localisation (DR3)', 'titre': 'Décoder la localisation 4 × Ø9 H13, Ø0,1 A B (E.6)',
   'chapo': 'Une spécification de position sur un groupe, avec un système de références.',
   'html': f'<p style="text-align:center;margin:10px 0">4 × Ø9 H13<br>{cartouche("loc", "Ø0,1", ["A", "B"])}</p><div id="anE5"></div>' + '<table class="t"><tr><th>Rubrique du DR3</th><th>Réponse</th></tr><tr><td>Désignation, type</td><td>Localisation, <b>position</b></td></tr><tr><td>Élément tolérancé</td><td><b>groupe</b> : 4 lignes nominalement rectilignes, axes réels des 4 trous</td></tr><tr><td>Éléments de référence</td><td><b>multiples</b> : surface A et axe réel de la surface B</td></tr><tr><td>Références spécifiées</td><td><b>système</b> : primaire PLAN-A (tangent côté libre de la matière) ; secondaire DROITE-B, axe du cylindre associé à B, perpendiculaire au PLAN-A, critère diamètre mini</td></tr><tr><td>Zone</td><td><b>composée</b> : 4 cylindres de Ø0,1 mm, axes parallèles, à 90° sur un rayon de 65 mm</td></tr><tr><td>Contraintes</td><td>axes perpendiculaires au PLAN-A, à 65 mm de DROITE-B, position angulaire fixée par l’angle de 45°</td></tr></table>' + note('jury', 'le DR est un document à cases : coche <b>toutes</b> les cases, remplis <b>tous</b> les cadres, et dessine les éléments idéaux. Un DR à moitié rempli perd la moitié des points.')},
 ],
 'objectifs': '<ul><li>Justifier un type de centrage par le rapport L/D.</li><li>Choisir et justifier un procédé d’assemblage et d’usinage.</li><li>Décoder une spécification GPS de forme, d’orientation et de position.</li></ul>',
 'competences': '<ul><li>Pré-industrialisation.</li><li>Tolérancement normalisé ISO GPS.</li><li>Lecture de dessin de définition.</li></ul>',
 'questions': '<p>E.1 à E.6 (dont DR1, DR2, DR3) — <b>28,3 %</b> de réussite en 2026, la meilleure partie.</p>',
 'trace': '''<ul><li>Centrage : L/D < 0,8 court, > 1,5 long. Court + appui plan prépondérant : montage isostatique.</li>
<li>Petite série en tôles épaisses : mécanosoudage (découpe + soudage MAG), usinage après soudage.</li>
<li>Plan précis : fraisage ; alésage IT7 : barre d’alésage ou alésoir ; trous IT13 : perçage.</li>
<li>Forme (planéité) : pas de référence, zone entre deux plans. Orientation (perpendicularité) : zone orientée / référence. Position (localisation) : zone orientée et positionnée / système de références.</li>
<li>Ø devant la tolérance : zone cylindrique.</li></ul>''',
 'anims': {'anE1': E_CENTRAGE, 'anE2': E_PROCEDES, 'anE3': E_PLAN, 'anE4': E_PERP, 'anE5': E_LOC},
}

def dr(groupes):
    return groupes

MISSIONS = [
 {'id': 'E1', 'q': 'E.1', 'titre': 'Le centrage court du moteur', 'pts': 1,
  'enonce': 'En comparant les dimensions de longueur et de diamètre, montrer que la liaison par centrage court du moteur sur l’ensemble porte-scie est correcte.',
  'donnees': ['N j6 = 110 mm', 'T = 3,5 mm', 'centrage court : L/D < 0,8'],
  'champs': [('rapport L/D', 0.0318, '', .03)],
  'mini_titre': 'centrage court ou long', 'mini': '<div id="mE1"></div>',
  'reso': etapes(['Diamètre de centrage : N = 110 mm ; longueur : T = 3,5 mm.', 'L/D = 3,5/110 ≈ 0,032.', '0,032 ≪ 0,8 : centrage court, associé à l’appui-plan prépondérant A : la mise en position est correcte (isostatique).']),
  'copie': 'L/D = T/N = 3,5/110 ≈ <span class="encadre">0,032 &lt; 0,8</span> ⇒ centrage court, cohérent avec l’appui-plan prépondérant A.'},
 {'id': 'E2', 'q': 'E.2', 'titre': 'Procédé d’assemblage permanent', 'pts': 1,
  'enonce': 'En précisant les critères de choix, proposer un procédé d’assemblage permanent des pièces de l’ensemble porte-scie (3).',
  'qcm': {'q': 'Procédé et critères :', 'c': [('Mécanosoudage (découpe des plats + soudage MAG) : petite série, plats acier ≥ 10 mm', True), ('Moulage au sable : grande série, forme complexe', False), ('Collage structural : matériaux composites', False), ('Rivetage : tôles minces aéronautiques', False)]},
  'mini_titre': 'critères de choix', 'mini': '<div id="mE2"></div>',
  'reso': '<p>Six postes seulement (petite série), plats d’acier allié de 10 mm : on découpe les plats (laser, plasma) et on les assemble par soudage à l’arc (MAG). Pas d’outillage coûteux, bonne rigidité. Prévoir l’usinage des surfaces fonctionnelles après soudage.</p>',
  'copie': 'Critères : 6 postes (petite série), plats d’acier allié ép. ≥ 10 mm, géométrie de tôles planes.<br><span class="encadre">Ensemble mécanosoudé : découpe laser/plasma + soudage MAG</span>, usinage après soudage.'},
 {'id': 'E3', 'q': 'E.3', 'titre': 'Procédés d’obtention de A, B et des trous', 'pts': 1,
  'enonce': 'En précisant les critères de choix, proposer un procédé d’obtention des surfaces de référence A, B ainsi que des quatre trous Ø9 H13.',
  'qcms': [{'q': 'Surface A (planéité 0,05) :', 'c': [('Surfaçage par fraisage', True), ('Perçage', False), ('Oxycoupage', False)], 'cols': 3},
           {'q': 'Surface B (Ø110 H7) :', 'c': [('Alésage (barre d’alésage ou alésoir)', True), ('Perçage au foret Ø110', False), ('Meulage à la main', False)], 'cols': 3},
           {'q': 'Trous Ø9 H13 :', 'c': [('Perçage', True), ('Rectification', False), ('Rodage', False)], 'cols': 3}],
  'reso': '<p>A : surfaçage par fraisage (planéité 0,05). B : alésage à la barre d’alésage sur fraiseuse ou à l’alésoir (IT 7), dans la même prise que A pour garantir la perpendicularité. Trous Ø9 H13 : perçage conventionnel (IT 13, tolérance large) sur fraiseuse ou perceuse à colonne.</p>',
  'copie': 'A : <span class="souligne">fraisage</span> (surfaçage). B : <span class="souligne">alésage</span> (barre d’alésage), même prise que A. 4 × Ø9 H13 : <span class="souligne">perçage</span>.'},
 {'id': 'E4', 'q': 'E.4', 'titre': 'DR1 : décoder la planéité 0,05', 'pts': 1.5,
  'enonce': f'Décoder la spécification GPS {cartouche("planeite", "0,05")} (document réponse DR1).',
  'qcms': [{'q': 'Type de spécification :', 'c': [('Forme', True), ('Orientation', False), ('Position', False), ('Battement', False)], 'cols': 4, 'fixe': 1},
           {'q': 'Élément tolérancé :', 'c': [('Unique', True), ('Groupe', False)], 'cols': 2, 'fixe': 1},
           {'q': 'Zone de tolérance :', 'c': [('Deux plans parallèles distants de 0,05 mm', True), ('Un cylindre de Ø0,05 mm', False), ('Deux plans parallèles au PLAN-A', False)]}],
  'mini_titre': 'la zone de planéité', 'mini': '<div id="mE4"></div>',
  'reso': '<p>Planéité : spécification de <b>forme</b>. Élément tolérancé <b>unique</b> : la surface nominalement plane. Aucune référence. Zone <b>simple</b> : volume limité par deux plans parallèles distants de 0,05 mm, sans contrainte d’orientation ni de position. Conforme si la surface réelle est tout entière dans la zone.</p>',
  'copie': 'Planéité — forme — élément tolérancé unique (surface nominalement plane) — pas de référence — <span class="encadre">zone : 2 plans // distants de 0,05 mm, libres</span>'},
 {'id': 'E5', 'q': 'E.5', 'titre': 'DR2 : décoder la perpendicularité Ø0,1 A', 'pts': 1.5,
  'enonce': f'Décoder la spécification GPS {cartouche("perp", "Ø0,1", ["A"])} (document réponse DR2).',
  'qcms': [{'q': 'Type de spécification :', 'c': [('Orientation', True), ('Forme', False), ('Position', False), ('Battement', False)], 'cols': 4, 'fixe': 1},
           {'q': 'Élément tolérancé :', 'c': [('L’axe réel du cylindre B', True), ('La surface A', False), ('Le cylindre B lui-même (surface)', False)]},
           {'q': 'Référence spécifiée :', 'c': [('PLAN-A, tangent côté libre de la matière, minimisant les écarts', True), ('Le plan moyen des moindres carrés de A', False), ('L’axe du cylindre B', False)]},
           {'q': 'Zone :', 'c': [('Cylindre Ø0,1 d’axe perpendiculaire au PLAN-A', True), ('Deux plans distants de 0,1 perpendiculaires à A', False), ('Cylindre Ø0,1 coaxial à B', False)]}],
  'mini_titre': 'la zone de perpendicularité', 'mini': '<div id="mE5"></div>',
  'reso': '<p>Perpendicularité : <b>orientation</b>. Élément tolérancé <b>unique</b> : axe réel de la surface cylindrique B. Élément de référence <b>unique</b> : surface A. Référence spécifiée <b>simple</b> : PLAN-A associé, contraint tangent côté libre de la matière en minimisant les écarts. Zone <b>simple</b> : cylindre de Ø0,1 mm dont l’axe est contraint perpendiculaire au PLAN-A.</p>',
  'copie': 'Perpendicularité — orientation — tolérancé : axe réel de B — référence : PLAN-A (tangent côté libre de matière)<br><span class="encadre">zone : cylindre Ø0,1 d’axe ⊥ PLAN-A</span>'},
 {'id': 'E6', 'q': 'E.6', 'titre': 'DR3 : décoder la localisation 4 × Ø9 H13, Ø0,1 A B', 'pts': 2,
  'enonce': f'Décoder la spécification GPS 4 × Ø9 H13 {cartouche("loc", "Ø0,1", ["A", "B"])} (document réponse DR3).',
  'qcms': [{'q': 'Type :', 'c': [('Position', True), ('Orientation', False), ('Forme', False), ('Battement', False)], 'cols': 4, 'fixe': 1},
           {'q': 'Élément tolérancé :', 'c': [('Groupe (4 axes)', True), ('Unique', False)], 'cols': 2, 'fixe': 1},
           {'q': 'Références spécifiées :', 'c': [('Système : primaire PLAN-A, secondaire DROITE-B ⊥ PLAN-A', True), ('Commune A-B', False), ('Simple : A seulement', False)]},
           {'q': 'Zone :', 'c': [('Composée : 4 cylindres Ø0,1 à 90° sur R65, ⊥ PLAN-A, calés à 45°', True), ('Un seul cylindre Ø0,1 coaxial à B', False), ('4 cylindres Ø9 H13 libres', False)]}],
  'mini_titre': 'système de références', 'mini': '<div id="mE6"></div>',
  'reso': '<p>Localisation : <b>position</b>. Éléments tolérancés : <b>groupe</b> de 4 axes réels. Éléments de référence <b>multiples</b> : surface A et axe réel de B. Références spécifiées en <b>système</b> : primaire PLAN-A (tangent côté libre de matière, minimisant les écarts), secondaire DROITE-B (axe du cylindre associé à B, perpendiculaire au PLAN-A, critère diamètre mini). Zone <b>composée</b> : 4 cylindres Ø0,1, axes parallèles, à 90° sur un rayon de 65 mm, perpendiculaires au PLAN-A, à 65 mm de DROITE-B, position angulaire fixée par l’angle de 45°.</p>',
  'copie': 'Localisation — position — groupe de 4 axes — références multiples en <span class="souligne">système</span> : A (primaire) puis B (secondaire, ⊥ A)<br><span class="encadre">zone composée : 4 cylindres Ø0,1 à 90° sur R65, ⊥ PLAN-A, centrés sur DROITE-B, calés à 45°</span>'},
]

# schéma affiché en tête de chaque question du TP : (animation, étape, légende)
FIGURES = [(E_CENTRAGE, 2, 'Montage du moteur sur le porte-scie'), (E_PROCEDES, 0, 'Les plats du porte-scie'), (E_LOC, 0, 'Surfaces A, B et les quatre trous'), (E_PLAN, 0, 'Surface réelle, très agrandie'), (E_PERP, 0, 'Surface A et axe réel du cylindre B'), (E_LOC, 0, 'Les quatre trous Ø9 H13')]
for _m, _f in zip(MISSIONS, FIGURES): _m["fig"] = _f
TP = {'titre': 'TP — Partie E, question par question', 'sous': 'Centrage, procédés et les trois documents réponses : la partie la mieux réussie, à rendre parfaite.',
      'intro': note('jury', 'les documents réponses sont à rendre « même non complétés ». Remplis-les toujours : chaque case cochée juste rapporte.'),
      'missions': MISSIONS, 'anims': {'mE1': E_CENTRAGE, 'mE2': E_PROCEDES, 'mE4': E_PLAN, 'mE5': E_PERP, 'mE6': E_LOC}}

PAIRES = [
 [SYM['planeite'] + '<br>planéité', 'zone : 2 plans parallèles, sans référence'],
 [SYM['perp'] + '<br>perpendicularité', 'zone orientée à 90° d’une référence'],
 [SYM['loc'] + '<br>localisation', 'zone orientée ET positionnée / système de références'],
 [SYM['para'] + '<br>parallélisme', 'zone parallèle à une référence'],
 [SYM['coax'] + '<br>coaxialité', 'zone cylindrique centrée sur un axe de référence'],
 [SYM['circ'] + '<br>circularité', 'zone : 2 cercles concentriques dans une section'],
 [SYM['cyl'] + '<br>cylindricité', 'zone : 2 cylindres coaxiaux, sans référence'],
 [SYM['batt'] + '<br>battement', 'contrôle en rotation autour d’un axe de référence'],
]
import json as _j
JEU_JS = 'K.jeu.paires("jeu",{cle:"jeu-e",titre:"GPS Memory",sous:"Jeu de la partie E",regle:"Retourne les cartes deux par deux pour associer chaque symbole GPS à sa zone de tolérance. Le moins de coups possible !",paires:' + _j.dumps(PAIRES, ensure_ascii=False) + ',ex:' + _j.dumps(['Forme : pas de référence.', 'Orientation : la zone tourne avec la référence, mais peut glisser.', 'Position : la zone est entièrement fixée par les références.', 'Orientation.', 'Position (cas particulier).', 'Forme, dans une section droite.', 'Forme, sur toute la longueur.', 'Battement : mesuré au comparateur en faisant tourner la pièce.'], ensure_ascii=False) + '});' + r'''
K.jeu.tri('jeu2',{cle:'jeu-e2',titre:'Forme, orientation ou position ?',sous:'Tri express',regle:'Range chaque situation dans la bonne famille de spécification. Clique une étiquette, puis le bac.',manches:[
 {titre:'Quelle famille ?',bacs:['Forme','Orientation','Position'],items:[{t:'planéité 0,05',b:0},{t:'perpendicularité Ø0,1 A',b:1},{t:'localisation Ø0,1 A B',b:2},{t:'cylindricité',b:0},{t:'parallélisme / A',b:1},{t:'coaxialité / B',b:2},{t:'rectitude d’un axe',b:0},{t:'inclinaison à 30° / A',b:1},{t:'symétrie / plan médian',b:2}]},
 {titre:'Procédé le plus adapté',bacs:['Fraisage','Alésage','Perçage','Soudage'],items:[{t:'plan d’appui planéité 0,05',b:0},{t:'Ø110 H7',b:1},{t:'4 × Ø9 H13',b:2},{t:'assemblage des plats',b:3},{t:'rainure de clavette',b:0},{t:'trou de passage de vis',b:2},{t:'logement de roulement IT6',b:1},{t:'cordon d’angle',b:3}]}]});'''
JEU = {'titre': 'GPS Memory', 'sous': 'Associe chaque symbole à sa zone de tolérance, puis trie spécifications et procédés.', 'chips': ['8 symboles', 'Tri des familles', 'Tri des procédés'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : forme, orientation ou position ?</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie E', 'sous': '12 questions, note sur 20.', 'texte': 'Centrage, procédés et tolérancement.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'E.1',type:'num',q:'Rapport L/D du centrage (T = 3,5 mm, N = 110 mm) ?',r:0.0318,rs:'0,032',u:''},
 {tag:'E.1',q:'Un centrage est court si L/D est…',c:['inférieur à 0,8','supérieur à 1,5','égal à 1','supérieur à 0,8'],r:0},
 {tag:'E.2',q:'Procédé d’assemblage permanent retenu :',c:['mécanosoudage (soudage MAG)','moulage sous pression','vissage','frettage'],r:0},
 {tag:'E.3',q:'Obtention de la surface B (Ø110 H7) :',c:['alésage','perçage','sciage','oxycoupage'],r:0},
 {tag:'E.3',q:'Obtention des trous Ø9 H13 :',c:['perçage','rectification','rodage','électroérosion'],r:0},
 {tag:'E.4',q:'La planéité est une spécification de…',c:['forme','orientation','position','battement'],r:0},
 {tag:'E.4',q:'Zone de tolérance de la planéité 0,05 :',c:['deux plans parallèles distants de 0,05','un cylindre Ø0,05','deux plans parallèles à A','une sphère Ø0,05'],r:0},
 {tag:'E.5',q:'Élément tolérancé de la perpendicularité Ø0,1 A :',c:['axe réel du cylindre B','surface A','surface B','plan médian'],r:0},
 {tag:'E.5',q:'Zone de la perpendicularité :',c:['cylindre Ø0,1 d’axe ⊥ PLAN-A','deux plans ⊥ A distants de 0,1','cylindre Ø0,1 coaxial à B','deux plans // A'],r:0},
 {tag:'E.6',q:'Les références « A B » de la localisation forment…',c:['un système (A primaire, B secondaire)','une référence commune','deux références indépendantes','une référence simple'],r:0},
 {tag:'E.6',q:'La zone de la localisation des 4 trous est…',c:['composée de 4 cylindres Ø0,1','un cylindre unique','4 couples de plans','libre en rotation autour de B'],r:0,ex:'La rotation est bloquée par l’angle de 45°.'},
 {tag:'E.6',type:'num',q:'Rayon (mm) du cercle sur lequel sont placés les 4 axes ?',r:65,rs:'65',u:'mm',tol:0.001}]'''}

VIDEO = [
 {'titre': 'C’est pas sorcier — Comment fabrique-t-on l’acier ?', 'desc': 'Haut-fourneau, convertisseur, laminoir : d’où viennent les plats d’acier allié de l’ensemble porte-scie.', 'url': 'https://www.youtube.com/results?search_query=c%27est+pas+sorcier+fabrication+acier', 'tag': 'C’est pas sorcier'},
 {'titre': 'Soudage MAG et mécanosoudure', 'desc': 'Découpe des plats, pointage, cordons : la fabrication d’un bâti mécanosoudé.', 'url': 'https://www.youtube.com/results?search_query=m%C3%A9canosoudure+soudage+MAG+b%C3%A2ti', 'tag': 'Fabrication'},
 {'titre': 'Tolérancement GPS : planéité, perpendicularité, localisation', 'desc': 'Les zones de tolérance animées en 3D, pour remplir un DR sans hésiter.', 'url': 'https://www.youtube.com/results?search_query=tol%C3%A9rancement+GPS+localisation+zone+de+tol%C3%A9rance', 'tag': 'Cotation'},
]

S = {'court': 'Partie E', 'titre': 'Partie E — Procédés et cotation GPS du porte-scie', 'couleurs': ('#db2777', '#9d174d', '#fce7f3'),
 'sous': 'Centrage court, mécanosoudage, fraisage, alésage, perçage, puis le décodage des trois spécifications GPS des documents réponses.',
 'chips': ['<b>6</b> questions, 3 DR', '<b>28,3 %</b> de réussite en 2026', '5 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL, 'video': VIDEO, 'video_chapo': 'Les liens ouvrent une recherche YouTube.'}
