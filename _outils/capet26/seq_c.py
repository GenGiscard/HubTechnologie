# Partie C — Torsion de l'arbre de transmission et accouplements élastiques
from gen import fr, vec, cadre, note, fbloc, etapes, svg

C_COH = r'''{W:960,H:540,phases:[
 {t:"L’arbre reçoit +C_r y en A (côté réducteur) et −C_r y en B (côté poulie).",d:4},
 {t:"On coupe l’arbre en une section d’abscisse y, entre A et B.",d:3.5},
 {t:"On isole la partie gauche : la partie droite agit sur elle par le torseur de cohésion.",d:4.5},
 {t:"Équilibre : M_t = C_r, constant tout le long : c’est de la TORSION simple.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed'); D.grille(c,30);
  const x0=120,x1=840,y=200,r=34; const cut=ph>=1?x0+(x1-x0)*(.45+.08*Math.sin(T*.8)):null;
  function tube(xa,xb,al){ c.save(); c.globalAlpha=al; const g=c.createLinearGradient(0,y-r,0,y+r); g.addColorStop(0,'#fde68a'); g.addColorStop(.5,'#f59e0b'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.fillRect(xa,y-r,xb-xa,2*r);
   c.fillStyle='#fef3c7'; c.beginPath(); c.ellipse(xb,y,10,r,0,0,7); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#fff7ed'; c.beginPath(); c.ellipse(xb,y,6,r*.66,0,0,7); c.fill(); c.restore(); }
  if(ph<2){ tube(x0,x1,1); } else { tube(x0,cut,1); tube(cut+40,x1,.25); }
  if(cut){ c.setLineDash([6,5]); c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(cut+(ph>=2?0:0),y-r-40); c.lineTo(cut,y+r+40); c.stroke(); c.setLineDash([]); D.tm(c,'y',cut,y+r+56,{s:16,c:'#dc2626'}); }
  D.moment(c,x0,y,54,2.2,-0.8,'#2563eb',5); D.tm(c,'+C_r',x0-10,y-80,{s:20,c:'#2563eb'}); D.tm(c,'A',x0-30,y+48,{s:18});
  if(ph<2){ D.moment(c,x1,y,54,-0.8,2.2,'#ea580c',5); D.tm(c,'−C_r',x1+10,y-80,{s:20,c:'#ea580c'}); } D.tm(c,'B',x1+30,y+48,{s:18,al:ph>=2?.3:1});
  if(ph>=2){ D.moment(c,cut,y,54,-0.8,2.2,'#7c3aed',5); D.tm(c,'M_t',cut+50,y-72,{s:20,c:'#7c3aed'}); D.frontiere(c,[[x0-70,y-100],[cut+20,y-100],[cut+20,y+100],[x0-70,y+100]],'#dc2626',T); }
  D.fl(c,60,420,900,420,'#334155',2,11); D.tm(c,'y',910,436,{s:16}); D.fl(c,100,470,100,300,'#334155',2,11); D.tm(c,'M_t',124,300,{s:16});
  if(ph>=3){ const k=K.ease(p); c.strokeStyle='#7c3aed'; c.lineWidth=4; c.beginPath(); c.moveTo(x0,350); c.lineTo(x0+(x1-x0)*k,350); c.stroke(); D.t(c,'C_r = 106 N·m',x0+(x1-x0)*k/2,334,{s:15,c:'#6d28d9',w:800});
   D.carte(c,280,456,400,62,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'{𝒯_coh} = {0 ; C_r y}_G : torsion',480,487,{s:21,c:'#5b21b6'}); }
 }}'''

C_TORSION = r'''{W:960,H:540,phases:[
 {t:"Sous le couple, chaque section tourne d’un petit angle par rapport à sa voisine.",d:4},
 {t:"Les génératrices s’enroulent en hélice : l’angle grandit linéairement avec y.",d:4.5},
 {t:"Angle unitaire de torsion : θ = M_t / (G I_0), en rad/m.",d:4},
 {t:"Rotation de B par rapport à A : α = θ · L ≈ 1,8·10⁻³ rad ≈ 0,10°.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const x0=120,x1=760,y=210,R=70; const tw=(ph===0?K.ease(p):1)*(0.9+0.15*Math.sin(T*1.2));
  const g=c.createLinearGradient(0,y-R,0,y+R); g.addColorStop(0,'#fde68a'); g.addColorStop(.5,'#f59e0b'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.fillRect(x0,y-R,x1-x0,2*R);
  c.fillStyle='#fef3c7'; c.beginPath(); c.ellipse(x1,y,18,R,0,0,7); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#fff7ed'; c.beginPath(); c.ellipse(x1,y,12,R*.66,0,0,7); c.fill(); c.stroke();
  // génératrices
  for(let k=0;k<8;k++){ c.beginPath(); for(let s=0;s<=40;s++){ const xx=x0+(x1-x0)*s/40; const ang=k/8*2*Math.PI + (ph>=1?tw*1.4*s/40:0); const cz=Math.cos(ang); if(cz<0) { c.moveTo(xx,y+R*Math.sin(ang)); continue; } s?c.lineTo(xx,y+R*Math.sin(ang)):c.moveTo(xx,y+R*Math.sin(ang)); } c.strokeStyle='rgba(124,45,18,.75)'; c.lineWidth=2; c.stroke(); }
  // section B : repère tourné
  const a=ph>=1?tw*1.4:0; D.fl(c,x1,y,x1+14*Math.cos(-Math.PI/2+a),y+R*Math.sin(-Math.PI/2+a)*1.05,'#dc2626',3,10); c.setLineDash([4,4]); c.strokeStyle='#94a3b8'; c.beginPath(); c.moveTo(x1,y); c.lineTo(x1,y-R-6); c.stroke(); c.setLineDash([]);
  D.tm(c,'A',x0-26,y,{s:18}); D.tm(c,'B',x1+40,y,{s:18}); D.cote(c,x0,y+R+40,x1,y+R+40,'L = 1400 mm','#475569');
  if(ph>=1){ D.pastille(c,'α(y) proportionnel à y',440,60,'#b45309',{s:15}); }
  if(ph>=2){ D.carte(c,90,400,380,80,'#ea580c',{f:'#fff7ed'}); D.tm(c,'θ = M_t / (G · I_0)',280,440,{s:24,c:'#9a3412'}); }
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,500,400,400,80,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'α = θ L ≈ 1,8·10⁻³ rad ≈ 0,10°',700,440,{s:21,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

C_IO = r'''{W:960,H:540,phases:[
 {t:"Section de l’arbre : un tube, R_e = 30 mm, R_i = 20 mm.",d:3.5},
 {t:"Moment quadratique polaire : I_0 = ∫ r² dS — la matière loin du centre compte beaucoup.",d:4.5},
 {t:"Tube : I_0 = π (D⁴ − d⁴) / 32 = π (60⁴ − 40⁴)/32.",d:4.5},
 {t:"I_0 ≈ 1,02·10⁶ mm⁴ : 80 % de l’arbre plein avec seulement 56 % de sa matière.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const cx=260,cy=270,Re=170,Ri=113;
  c.fillStyle='#f59e0b'; c.beginPath(); c.arc(cx,cy,Re,0,7); c.arc(cx,cy,Ri,2*Math.PI,0,true); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=2.5; c.beginPath(); c.arc(cx,cy,Re,0,7); c.stroke(); c.beginPath(); c.arc(cx,cy,Ri,0,7); c.stroke();
  if(ph>=1){ const n=14; for(let k=0;k<n;k++){ const r=Ri+(Re-Ri)*(k+.5)/n; const a=(T*.6+k*.7)%(2*Math.PI); const w=(r/Re)**2; c.fillStyle=`rgba(124,45,18,${.25+.7*w})`; c.beginPath(); c.arc(cx+r*Math.cos(a),cy+r*Math.sin(a),5,0,7); c.fill(); } D.pastille(c,'poids r² : l’extérieur domine',cx,cy+Re+34,'#9a3412',{s:14}); }
  c.fillStyle='#fff'; c.beginPath(); c.arc(cx,cy,4,0,7); c.fill(); D.cote(c,cx,cy,cx+Re*Math.cos(-.5),cy+Re*Math.sin(-.5),'R_e','#7c2d12'); D.cote(c,cx,cy,cx+Ri*Math.cos(2.4),cy+Ri*Math.sin(2.4),'R_i','#7c2d12');
  if(ph>=2){ D.carte(c,500,90,420,90,'#ea580c',{f:'#fff7ed'}); D.tm(c,'I_0 = π (D⁴ − d⁴) / 32',710,124,{s:24,c:'#9a3412'}); D.tm(c,'= π (60⁴ − 40⁴) / 32 mm⁴',710,158,{s:19,c:'#9a3412'}); }
  if(ph>=3){ const k=K.ease(p); D.carte(c,500,210,420,70,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'I_0 ≈ 1,02·10⁶ mm⁴',710,246,{s:24,c:'#14532d'});
   const bx=540, by=440; [['arbre plein Ø60','#94a3b8',1.272,1],['tube 60/40','#f59e0b',1.021,.556]].forEach(([n,col,i0,m],j)=>{ const x=bx+j*190; c.fillStyle=col; c.fillRect(x,by-120*i0/1.272*k,70,120*i0/1.272*k); c.fillStyle=col; c.globalAlpha=.45; c.fillRect(x+80,by-120*m*k,40,120*m*k); c.globalAlpha=1; D.t(c,n,x+60,by+18,{s:13,c:'#334155',w:800}); });
   D.t(c,'I_0',575,316,{s:13,c:'#64748b',w:800}); D.t(c,'matière',640,316,{s:13,c:'#64748b',w:800}); }
 }}'''

C_TAU = r'''{W:960,H:540,phases:[
 {t:"En torsion, la contrainte tangentielle croît linéairement avec le rayon : τ = M_t r / I_0.",d:4.5},
 {t:"Elle est maximale en surface (r = R_e) et nulle au centre — qui ici est vide.",d:4},
 {t:"τ_max = 106·10³ × 30 / 1,02·10⁶ ≈ 3,1 MPa ≪ 400 MPa : l’arbre ne risque rien.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const cx=300,cy=270,Re=180,Ri=120;
  c.fillStyle='#fde68a'; c.beginPath(); c.arc(cx,cy,Re,0,7); c.arc(cx,cy,Ri,2*Math.PI,0,true); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=2; c.beginPath(); c.arc(cx,cy,Re,0,7); c.stroke(); c.beginPath(); c.arc(cx,cy,Ri,0,7); c.stroke();
  const k=K.ease(ph===0?p:1); for(let a=0;a<2*Math.PI;a+=Math.PI/6){ for(let r=Ri+12;r<=Re;r+=22){ const L=r/Re*46*k; const tx=-Math.sin(a+T*.2), ty=Math.cos(a+T*.2); const x=cx+r*Math.cos(a+T*.2), y=cy+r*Math.sin(a+T*.2); D.fl(c,x-tx*L/2,y-ty*L/2,x+tx*L/2,y+ty*L/2,'#dc2626',2,7); } }
  // profil τ(r)
  const ox=600, oy=450; D.fl(c,ox,oy,ox+300,oy,'#334155',2,10); D.tm(c,'r',ox+310,oy+18,{s:16}); D.fl(c,ox,oy,ox,oy-300,'#334155',2,10); D.tm(c,'τ',ox-16,oy-300,{s:18});
  c.fillStyle='rgba(220,38,38,.15)'; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(ox+Ri*1.4,oy); c.lineTo(ox+Ri*1.4,oy-200*Ri/Re*k); c.lineTo(ox+Re*1.4,oy-200*k); c.lineTo(ox+Re*1.4,oy); c.closePath(); c.fill(); c.stroke();
  c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(ox,oy); c.lineTo(ox+Ri*1.4,oy-200*Ri/Re*k); c.stroke(); c.setLineDash([]);
  D.t(c,'R_i',ox+Ri*1.4,oy+18,{s:14}); D.t(c,'R_e',ox+Re*1.4,oy+18,{s:14});
  if(ph>=1) D.pastille(c,'τ_max en surface',ox+Re*1.4-30,oy-226,'#dc2626',{s:14});
  if(ph===2){ c.globalAlpha=K.ease(p); D.carte(c,90,30,780,60,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'τ_max = M_t R_e / I_0 ≈ 3,1 MPa ≪ τ_adm = 400 MPa',480,60,{s:21,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

C_ROTEX = r'''{W:960,H:540,phases:[
 {t:"ROTEX GS : deux moyeux à crabots et une étoile en polyuréthane entre eux.",d:4},
 {t:"Le couple comprime les branches de l’étoile : les moyeux se décalent d’un angle φ.",d:4.5},
 {t:"Raideur en torsion k (N·m/rad) : φ = C / k. Elle dépend de la dureté Shore.",d:4.5},
 {t:"GS 28 – 98 Sh A : φ_dyn = 106/9920 ≈ 0,61° ; φ_stat = 106/6410 ≈ 0,95°.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const cx=300,cy=270,R=170; const phi=ph>=1?(0.06+0.04*Math.sin(T*1.6)):0;
  // moyeu 1 (bleu) et moyeu 2 (gris), vus de face, avec crabots
  function moyeu(ang,col,dec){ c.save(); c.translate(cx,cy); c.rotate(ang); for(let k=0;k<3;k++){ c.rotate(2*Math.PI/3); c.fillStyle=col; c.beginPath(); c.moveTo(0,0); c.arc(0,0,R,dec-.36,dec+.36); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.35)'; c.lineWidth=1.5; c.stroke(); } c.restore(); }
  c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(cx,cy,R+14,0,7); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=2; c.stroke();
  moyeu(0,'#94a3b8',0); moyeu(phi,'#3b82f6',Math.PI/3);
  // étoile : branches entre les crabots, comprimées
  c.save(); c.translate(cx,cy); for(let k=0;k<6;k++){ const a0=k*Math.PI/3+Math.PI/6+(k%2?phi/2:phi/2); const sq=k%2?1+phi*3:1-phi*3; c.save(); c.rotate(a0); c.scale(1,sq); c.fillStyle='#ef4444'; D.boite(c,30,-14,R-40,28,8); c.fill(); c.restore(); } c.restore();
  c.fillStyle='#1e293b'; c.beginPath(); c.arc(cx,cy,26,0,7); c.fill();
  D.t(c,'moyeu côté réducteur',cx,cy+R+40,{s:14,c:'#475569',w:800}); D.pastille(c,'étoile polyuréthane',cx+R+10,cy-R+10,'#dc2626',{s:13});
  if(ph>=1){ D.moment(c,cx,cy,R+40,-1.9,-1.9+.9,'#2563eb',4,'C'); D.pastille(c,'décalage φ',cx-R-20,cy-R+20,'#2563eb',{s:14}); }
  if(ph>=2){ D.carte(c,560,80,360,80,'#ea580c',{f:'#fff7ed'}); D.tm(c,'φ = C / k',740,120,{s:26,c:'#9a3412'});
   const rows=[['92',95,4080,6745],['98',160,6410,9920],['64 D',200,10260,20177],['72 D',260,21526,36547]]; rows.forEach((r,i)=>{ const y=200+i*44; const sel=ph>=3&&i===1; c.fillStyle=sel?'#dcfce7':(i%2?'#fff':'#fff7ed'); c.fillRect(560,y,360,40); D.t(c,'Shore '+r[0],610,y+20,{s:14,c:'#334155',w:800}); D.t(c,r[1]+' N·m',700,y+20,{s:14,c:r[1]>=106?'#15803d':'#dc2626',w:800}); D.t(c,r[2]+' / '+r[3],830,y+20,{s:13,c:'#475569'}); });
   D.t(c,'dureté',610,184,{s:12,c:'#94a3b8',w:800}); D.t(c,'nominal',700,184,{s:12,c:'#94a3b8',w:800}); D.t(c,'k stat / dyn (N·m/rad)',830,184,{s:12,c:'#94a3b8',w:800}); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,560,390,360,110,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'φ_dyn = 106/9920 ≈ 0,011 rad ≈ 0,61°',740,425,{s:17,c:'#14532d'}); D.tm(c,'φ_stat = 106/6410 ≈ 0,017 rad ≈ 0,95°',740,465,{s:17,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

C_BILAN = r'''{W:960,H:540,phases:[
 {t:"Le décalage total entre réducteur et poulie cumule l’arbre et les accouplements.",d:4},
 {t:"Arbre : 0,10°. Accouplement : 0,61° (dynamique) à 0,95° (statique).",d:4.5},
 {t:"Tous restent faibles : la transmission reste précise, l’exigence Id 1.2.1.3 est satisfaite.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fff7ed');
  const y=200; D.carte(c,60,y-50,140,100,'#16a34a',{f:'#dcfce7'}); D.t(c,'réducteur',130,y,{s:15,c:'#15803d',w:800});
  c.fillStyle='#f97316'; D.boite(c,214,y-30,40,60,8); c.fill(); D.t(c,'ROTEX',234,y+50,{s:12,c:'#c2410c',w:800});
  const g=c.createLinearGradient(0,y-18,0,y+18); g.addColorStop(0,'#fde68a'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.fillRect(254,y-18,450,36); D.t(c,'arbre creux L = 1400 mm',480,y-40,{s:14,c:'#92400e',w:800});
  c.fillStyle='#f97316'; D.boite(c,704,y-30,40,60,8); c.fill(); D.poulie(c,800,y,44,T*1.5); D.t(c,'poulie',800,y+64,{s:14,c:'#475569',w:800});
  const vals=[['accouplement (stat.)',0.95,'#f97316'],['arbre',0.103,'#b45309'],['accouplement (dyn.)',0.61,'#fb923c']];
  if(ph>=1){ vals.forEach(([n,v,col],i)=>{ const w=v/1.2*560*K.ease(ph===1?p:1); const yy=340+i*48; c.fillStyle=col; D.boite(c,280,yy,w,32,8); c.fill(); D.t(c,n,270,yy+16,{s:14,c:'#334155',a:'right',w:800}); D.t(c,String(v).replace('.',',')+'°',290+w,yy+16,{s:14,c:col,a:'left',w:900}); }); }
  if(ph===2){ c.globalAlpha=K.ease(p); D.pastille(c,'exigence Id 1.2.1.3 : décalage acceptable — vérifiée',480,500,'#16a34a',{s:16}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#431407','#7c2d12'); const x0=60,x1=560,y=200,R=60; const tw=1.2+.4*Math.sin(T);
 const g=c.createLinearGradient(0,y-R,0,y+R); g.addColorStop(0,'#fde68a'); g.addColorStop(.5,'#f59e0b'); g.addColorStop(1,'#92400e'); c.fillStyle=g; c.fillRect(x0,y-R,x1-x0,2*R);
 for(let k=0;k<8;k++){ c.beginPath(); let up=false; for(let s=0;s<=40;s++){ const xx=x0+(x1-x0)*s/40, a=k/8*2*Math.PI+tw*s/40; if(Math.cos(a)<0){ up=false; continue; } const yy=y+R*Math.sin(a); if(!up){ c.moveTo(xx,yy); up=true; } else c.lineTo(xx,yy); } c.strokeStyle='rgba(67,20,7,.7)'; c.lineWidth=2; c.stroke(); }
 c.fillStyle='#fef3c7'; c.beginPath(); c.ellipse(x1,y,14,R,0,0,7); c.fill(); c.fillStyle='#7c2d12'; c.beginPath(); c.ellipse(x1,y,9,R*.66,0,0,7); c.fill();
 D.moment(c,x0,y,R+18,2.2,-.6,'#93c5fd',4); D.moment(c,x1,y,R+18,-.6,2.2,'#fdba74',4); D.tm(c,'θ = M_t / (G I_0)',320,340,{s:24,c:'#ffedd5'}); }'''

COURS = {
 'sections': [
  {'id': 'cohesion', 'court': 'Torseur de cohésion', 'titre': 'Le torseur de cohésion le long de l’arbre (C.1)',
   'chapo': 'Couper, isoler un tronçon, écrire son équilibre : la sollicitation apparaît d’elle-même.',
   'html': '<div id="anC1"></div>' + etapes(['Couper l’arbre en une section d’abscisse y (0 < y < L), de centre G.', 'Isoler le tronçon de gauche [A, G] : il reçoit +C<sub>r</sub> y en A et l’action de la partie droite (cohésion) en G.', f'Équilibre du tronçon : {{𝒯<sub>coh</sub>}} = −{{𝒯<sub>ext gauche</sub>}} → seul reste un moment selon {vec("y")}.']) + fbloc(f'{{𝒯<sub>coh</sub>}} = {{ {vec("0")} ; C<sub>r</sub> {vec("y")} }}<sub>G</sub>     M<sub>t</sub> = C<sub>r</sub> = 106 N·m   →   {cadre("torsion simple")}', 'C.1') + note('piege', 'la convention de signe dépend du côté isolé (gauche ou droite). Annonce-la : « torseur des actions de la partie gauche sur la partie droite » (convention du corrigé). Le jury accepte l’une ou l’autre si elle est explicitée.')},
  {'id': 'quadratique', 'court': 'Moment quadratique', 'titre': 'Le moment quadratique polaire d’un tube (C.2)',
   'chapo': 'La grandeur géométrique qui fait la raideur en torsion.',
   'html': '<div id="anC2"></div>' + fbloc(f'I<sub>0</sub> = ∫∫ r² dS = {fr("π (D<sup>4</sup> − d<sup>4</sup>)", "32")} = {fr("π (60<sup>4</sup> − 40<sup>4</sup>)", "32")} ≈ {cadre("1,02·10<sup>6</sup> mm<sup>4</sup>")}', 'C.2') + note('piege', 'le sujet donne des <b>rayons</b> (R<sub>e</sub> = 30 mm, R<sub>i</sub> = 20 mm) ; la formule en π/32 utilise des <b>diamètres</b>. En rayons : I<sub>0</sub> = π(R<sub>e</sub><sup>4</sup> − R<sub>i</sub><sup>4</sup>)/2. Mélanger les deux divise ou multiplie par 16.') + note('info', 'unité : mm<sup>4</sup> ou m<sup>4</sup> (1 mm<sup>4</sup> = 10<sup>−12</sup> m<sup>4</sup>). Garde les mm et les N·mm jusqu’au bout pour éviter les erreurs de puissances de 10.')},
  {'id': 'angle', 'court': 'Angle de torsion', 'titre': 'Angle unitaire et déformation angulaire (C.3)',
   'chapo': 'La loi de comportement en torsion relie le couple à l’angle par unité de longueur.',
   'html': '<div id="anC3"></div>' + fbloc(f'M<sub>t</sub> = G · I<sub>0</sub> · θ   ⇒   θ = {fr("M<sub>t</sub>", "G · I<sub>0</sub>")} = {fr("106·10<sup>3</sup> N·mm", "81 000 MPa × 1,02·10<sup>6</sup> mm<sup>4</sup>")} ≈ 1,28·10<sup>−6</sup> rad/mm', 'Angle unitaire') + fbloc(f'θ ≈ {cadre("1,28·10<sup>−3</sup> rad·m<sup>−1</sup>")}     α<sub>B/A</sub> = θ · L = 1,28·10<sup>−3</sup> × 1,4 ≈ {cadre("1,8·10<sup>−3</sup> rad ≈ 0,10°")}', 'C.3') + note('jury', 'le corrigé publié saute l’angle unitaire et donne directement α ≈ 1,8·10<sup>−3</sup> rad. La question demande les deux : donne θ en rad·m<sup>−1</sup>, puis α.') + '<h3>Bonus : la contrainte maximale</h3><p>Le sujet fournit τ<sub>adm</sub> = 400 MPa sans poser la question : vérifier la résistance montre ta maîtrise.</p><div id="anC4"></div>'},
  {'id': 'rotex', 'court': 'Accouplement élastique', 'titre': 'Choisir et vérifier l’accouplement ROTEX GS (C.4)',
   'chapo': 'Un composant élastique : sa raideur donne directement le décalage angulaire.',
   'html': '<div id="anC5"></div>' + etapes(['Couple à transmettre : C<sub>r</sub> = 106 N·m.', 'Taille 28 : la dureté 92 Sh A n’admet que 95 N·m nominal → refusée. Premier choix cohérent : <b>98 Sh A</b> (160 N·m nominal).', 'Décalage : φ = C/k avec k<sub>dyn</sub> = 9920 N·m/rad et k<sub>stat</sub> = 6410 N·m/rad.']) + fbloc(f'φ<sub>dyn</sub> = {fr(106, 9920)} ≈ 0,011 rad ≈ {cadre("0,61°")}     φ<sub>stat</sub> = {fr(106, 6410)} ≈ 0,017 rad ≈ {cadre("0,95°")}', 'C.4') + note('astuce', 'conversion rapide : 1 rad ≈ 57,3°. Donc 0,011 rad ≈ 0,61°.')},
  {'id': 'conclure', 'court': 'Conclure', 'titre': 'Conclure sur l’exigence (C.5)',
   'chapo': 'Comparer, chiffrer, trancher : la phrase qui rapporte les points.',
   'html': '<div id="anC6"></div>' + note('jury', 'la partie C est la moins réussie de 2026 : <b>5,6 %</b>. Les fondamentaux de RDM y sont jugés « très peu maîtrisés ». C’est donc là que tu peux faire la différence avec peu de questions.') + '<div class="copie-modele">Décalage dû à l’arbre : α ≈ 0,10°. Décalage de l’accouplement GS 28-98 : 0,61° (dyn.) à 0,95° (stat.), pour un couple nominal admissible de 160 N·m &gt; 106 N·m.<br><span class="encadre">Décalages faibles : l’exigence Id 1.2.1.3 est satisfaite.</span></div>'},
 ],
 'objectifs': '<ul><li>Établir un torseur de cohésion et identifier la sollicitation.</li><li>Calculer un moment quadratique polaire de tube.</li><li>Calculer un angle de torsion et une contrainte.</li><li>Exploiter la raideur d’un accouplement élastique.</li></ul>',
 'competences': '<ul><li>Résistance des matériaux (torsion simple).</li><li>Exploitation de documentation constructeur (DT3).</li><li>Validation d’une exigence.</li></ul>',
 'questions': '<p>C.1 à C.5 — seulement <b>5,6 %</b> de réussite en 2026.</p>',
 'trace': '''<ul><li>Torseur de cohésion : on isole un tronçon, la cohésion équilibre les actions qui lui sont extérieures. Ici {0 ; C<sub>r</sub> y}<sub>G</sub> : <b>torsion</b>.</li>
<li>Tube : I<sub>0</sub> = π(D⁴ − d⁴)/32 = π(R<sub>e</sub>⁴ − R<sub>i</sub>⁴)/2.</li>
<li>θ = M<sub>t</sub>/(G I<sub>0</sub>) en rad par unité de longueur ; α = θ L.</li>
<li>τ<sub>max</sub> = M<sub>t</sub> R<sub>e</sub>/I<sub>0</sub> ≤ τ<sub>adm</sub>.</li>
<li>Accouplement élastique : couple nominal ≥ couple transmis, puis φ = C/k (statique et dynamique).</li></ul>
<p><b>Valeurs du sujet :</b> I<sub>0</sub> ≈ 1,02·10⁶ mm⁴ ; θ ≈ 1,28·10⁻³ rad/m ; α ≈ 1,8·10⁻³ rad ≈ 0,10° ; GS 28-98 : 0,61° / 0,95°.</p>''',
 'anims': {'anC1': C_COH, 'anC2': C_IO, 'anC3': C_TORSION, 'anC4': C_TAU, 'anC5': C_ROTEX, 'anC6': C_BILAN},
}

MISSIONS = [
 {'id': 'C1', 'q': 'C.1', 'titre': 'Torseur de cohésion et nature de la sollicitation', 'pts': 1.5,
  'enonce': 'Établir l’expression du torseur de cohésion le long de l’arbre de transmission (actions : +C<sub>r</sub> y en A, −C<sub>r</sub> y en B). Donner la nature de la sollicitation.',
  'qcm': {'q': 'Torseur de cohésion (convention du corrigé) et sollicitation :', 'c': [('{0 ; C<sub>r</sub> y}<sub>G</sub> : torsion', True), ('{C<sub>r</sub> y ; 0}<sub>G</sub> : traction', False), ('{0 ; C<sub>r</sub> x}<sub>G</sub> : flexion', False), ('{0 ; 0} : aucune sollicitation', False)]},
  'mini_titre': 'méthode de la coupure', 'mini': '<div id="mC1"></div>',
  'reso': etapes(['Coupure en G d’abscisse y ∈ ]0 ; L[ ; on isole le tronçon [A, G].', 'Actions extérieures au tronçon : {0 ; +C<sub>r</sub> y}<sub>A</sub> et la cohésion.', 'Convention du corrigé : torseur de cohésion = action de la partie gauche sur la partie droite = somme des actions extérieures appliquées à gauche, d’où {𝒯<sub>coh</sub>} = {0 ; C<sub>r</sub> y}<sub>G</sub> (M<sub>t</sub> = C<sub>r</sub>), constant sur ]A, B[. Avec la convention inverse, le signe change : il suffit de l’annoncer.', 'Seul un moment porté par l’axe de la poutre : <b>torsion simple</b>.']),
  'copie': 'Coupure en G (0 &lt; y &lt; L) ; convention : action de la partie gauche [A,G] sur la partie droite.<br><span class="encadre">{𝒯<sub>coh</sub>} = {0 ; C<sub>r</sub>·y}<sub>G</sub></span>  ∀y ⇒ <span class="souligne">torsion simple</span>, M<sub>t</sub> = C<sub>r</sub> = 106 N·m'},
 {'id': 'C2', 'q': 'C.2', 'titre': 'Moment quadratique polaire I₀', 'pts': 1,
  'enonce': 'Calculer le moment quadratique polaire de l’arbre par rapport à l’axe (A, y), noté I<sub>0</sub>.',
  'donnees': ['R_e = 30 mm', 'R_i = 20 mm'],
  'champs': [('I₀', 1021018, 'mm⁴', .02)],
  'mini_titre': 'moment quadratique', 'mini': '<div id="mC2"></div>',
  'reso': etapes(['I<sub>0</sub> = π(D<sup>4</sup> − d<sup>4</sup>)/32, avec D = 60 mm et d = 40 mm.', '60<sup>4</sup> = 12 960 000 ; 40<sup>4</sup> = 2 560 000 ; différence 10 400 000.', 'I<sub>0</sub> = π × 10 400 000/32 ≈ <b>1,02·10<sup>6</sup> mm<sup>4</sup></b>.']),
  'copie': 'I<sub>0</sub> = π(D<sup>4</sup> − d<sup>4</sup>)/32 = π(60<sup>4</sup> − 40<sup>4</sup>)/32 ≈ <span class="encadre">1,02·10<sup>6</sup> mm<sup>4</sup></span>'},
 {'id': 'C3', 'q': 'C.3', 'titre': 'Angle unitaire et déformation angulaire B/A', 'pts': 1.5,
  'enonce': 'Calculer l’angle unitaire de torsion (rad·m⁻¹). En déduire la déformation angulaire entre les sections B et A.',
  'donnees': ['M_t = 106 N·m', 'G = 81 000 MPa', 'I₀ = 1,02·10⁶ mm⁴', 'L = 1400 mm'],
  'champs': [('θ', 0.0012817, 'rad·m⁻¹', .03), ('α', 0.10281, '°', .03)],
  'mini_titre': 'loi de comportement en torsion', 'mini': '<div id="mC3"></div>',
  'reso': etapes(['θ = M<sub>t</sub>/(G I<sub>0</sub>) = 106 000 N·mm / (81 000 N/mm² × 1,021·10<sup>6</sup> mm<sup>4</sup>) ≈ 1,28·10<sup>−6</sup> rad/mm.', 'Soit θ ≈ <b>1,28·10<sup>−3</sup> rad·m<sup>−1</sup></b>.', 'α = θ L = 1,28·10<sup>−3</sup> × 1,4 ≈ 1,79·10<sup>−3</sup> rad ≈ <b>0,103°</b>.']),
  'copie': 'θ = M<sub>t</sub>/(G·I<sub>0</sub>) = 106·10³/(81 000 × 1,02·10⁶) ≈ <span class="encadre">1,28·10<sup>−3</sup> rad·m<sup>−1</sup></span><br>α<sub>B/A</sub> = θ·L ≈ 1,8·10<sup>−3</sup> rad ≈ <span class="encadre">0,10°</span>'},
 {'id': 'C4', 'q': 'C.4', 'titre': 'Décalage angulaire de l’accouplement ROTEX GS 28', 'pts': 1.5,
  'enonce': 'Calculer le décalage angulaire de l’accouplement pour un couple de 106 N·m en sortie de réducteur, en détaillant la démarche de choix (DT3).',
  'schema': '<div class="tabwrap"><table class="t"><tr><th>Taille 28</th><th>Nominal</th><th>Max</th><th>k statique</th><th>k dynamique</th></tr><tr><td>92 Sh A</td><td>95 N·m</td><td>190 N·m</td><td>4080</td><td>6745</td></tr><tr><td>98 Sh A</td><td>160 N·m</td><td>320 N·m</td><td>6410</td><td>9920</td></tr><tr><td>64 Sh D</td><td>200 N·m</td><td>400 N·m</td><td>10 260</td><td>20 177</td></tr><tr><td>72 Sh D</td><td>260 N·m</td><td>520 N·m</td><td>21 526</td><td>36 547</td></tr></table></div>',
  'champs': [('φ dynamique', 0.612, '°', .03), ('φ statique', 0.947, '°', .03)],
  'mini_titre': 'raideur et décalage', 'mini': '<div id="mC4"></div>',
  'reso': etapes(['Couple nominal ≥ 106 N·m : 92 Sh A (95 N·m) refusé, <b>98 Sh A</b> (160 N·m) retenu.', 'φ<sub>dyn</sub> = 106/9920 ≈ 0,0107 rad ≈ 0,61°.', 'φ<sub>stat</sub> = 106/6410 ≈ 0,0165 rad ≈ 0,95°.']),
  'copie': 'C<sub>nominal</sub> ≥ 106 N·m ⇒ GS 28-<b>98 Sh A</b> (160 N·m).<br>φ<sub>dyn</sub> = C/k<sub>dyn</sub> = 106/9920 ≈ <span class="encadre">0,61°</span> ; φ<sub>stat</sub> = 106/6410 ≈ <span class="encadre">0,95°</span>'},
 {'id': 'C5', 'q': 'C.5', 'titre': 'Conclure sur l’exigence Id 1.2.1.3', 'pts': .5,
  'enonce': 'Conclure quant au respect de l’exigence Id 1.2.1.3 : « le décalage angulaire au niveau des accouplements élastiques doit être acceptable ».',
  'qcm': {'q': 'Conclusion attendue :', 'c': [('Exigence satisfaite : décalages de l’ordre du degré (0,10° pour l’arbre, 0,61° à 0,95° pour l’accouplement)', True), ('Exigence non satisfaite : 0,95° est trop grand', False), ('On ne peut pas conclure sans essai', False), ('Exigence satisfaite car l’arbre est en acier', False)]},
  'reso': '<p>Les décalages calculés restent faibles (≤ 1°) et l’accouplement fonctionne sous son couple nominal (106 &lt; 160 N·m). La transmission reste précise : l’exigence est satisfaite.</p>',
  'copie': 'Arbre : 0,10° ; accouplement : 0,61° à 0,95° ; 106 N·m &lt; 160 N·m nominal.<br><span class="encadre">L’exigence Id 1.2.1.3 est satisfaite.</span>'},
]

# schéma affiché en tête de chaque question du TP : (animation, étape, légende)
FIGURES = [(C_COH, 1, 'L’arbre coupé en une section d’abscisse y'), (C_IO, 0, 'Section creuse de l’arbre'), (C_TORSION, 1, 'Déformation d’un arbre en torsion'), (C_ROTEX, 2, 'Accouplement ROTEX GS et raideurs'), (C_BILAN, 0, 'La chaîne complète, du réducteur à la poulie')]
for _m, _f in zip(MISSIONS, FIGURES): _m["fig"] = _f
TP = {'titre': 'TP — Partie C, question par question', 'sous': 'Cinq questions de RDM et de technologie, la partie la moins réussie de 2026 : chaque point gagné ici compte double.',
      'intro': note('jury', '5,6 % de réussite en 2026 sur cette partie. Elle ne demande pourtant que trois formules : le torseur de cohésion, I<sub>0</sub> et θ = M<sub>t</sub>/(G I<sub>0</sub>).'),
      'missions': MISSIONS, 'anims': {'mC1': C_COH, 'mC2': C_IO, 'mC3': C_TORSION, 'mC4': C_ROTEX}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-c';
 const CAS=[{n:'Arbre du sujet',C:106,L:1.4,thmax:1.5e-3,tau:400},{n:'Arbre de convoyeur',C:240,L:2.0,thmax:2.0e-3,tau:120},{n:'Arbre de broyeur',C:900,L:0.8,thmax:4.0e-3,tau:150},{n:'Arbre de pompe',C:60,L:0.6,thmax:3.0e-3,tau:60}];
 const G=81000;
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie C</span><h2>Banc de torsion</h2><p>Règle les rayons extérieur et intérieur d’un arbre creux. Il doit respecter l’angle unitaire maximal et la contrainte admissible… avec le moins de matière possible. Le score récompense la légèreté.</p><p><b>Record : ${best}</b></p><button class="btn p" id="go">Entrer au labo</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 function manche(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i]; let Re=30, Ri=20;
  el.innerHTML=`<div class="hud"><div class="k"><small>Arbre</small>${i+1} / ${CAS.length}</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto"><small>Cas</small>${k.n}</div></div>
  <canvas id="cvc" style="width:100%;border-radius:16px;border:1px solid var(--ligne)"></canvas>
  <div class="cols"><div class="carte"><h4>Couple</h4><p><b>${k.C} N·m</b>, L = ${k.L} m</p></div><div class="carte"><h4>Angle unitaire maxi</h4><p><b>${(k.thmax*1000).toFixed(1).replace('.',',')}·10⁻³ rad/m</b></p></div><div class="carte"><h4>τ admissible</h4><p><b>${k.tau} MPa</b>, G = 81 000 MPa</p></div></div>
  <div class="rep" style="gap:24px"><div class="champ" style="flex:1"><label>Rayon extérieur R<sub>e</sub> : <b id="vre">30</b> mm</label><input type="range" id="re" min="8" max="60" value="30" step="1" style="width:100%"></div><div class="champ" style="flex:1"><label>Rayon intérieur R<sub>i</sub> : <b id="vri">20</b> mm</label><input type="range" id="ri" min="0" max="58" value="20" step="1" style="width:100%"></div></div>
  <div class="suite"><span class="retour" id="rt"></span><button class="btn p" id="ok">Valider cet arbre</button></div>`;
  const cv=el.querySelector('#cvc'), c=K.canvas(cv,900,240); let T=0,t0=null,raf=0;
  const calc=()=>{ const I0=Math.PI*(Re**4-Ri**4)/2; const th=k.C*1e3/(G*I0)*1e3; const tau=k.C*1e3*Re/I0; const A=Math.PI*(Re*Re-Ri*Ri); return {I0,th,tau,A}; };
  function dessine(){ const D=K.D; D.fond(c,'#ffffff','#fff7ed'); const v=calc(); const okT=v.th<=k.thmax, okS=v.tau<=k.tau;
   const cx=130,cy=120,s=1.6; c.fillStyle='#f59e0b'; c.beginPath(); c.arc(cx,cy,Re*s,0,7); c.arc(cx,cy,Ri*s,2*Math.PI,0,true); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=2; c.beginPath(); c.arc(cx,cy,Re*s,0,7); c.stroke();
   const tw=Math.min(2.5,v.th/k.thmax*1.2)*(0.8+.2*Math.sin(T*2)); const x0=260,x1=560,R=40; const g=c.createLinearGradient(0,cy-R,0,cy+R); g.addColorStop(0,'#fde68a'); g.addColorStop(1,'#b45309'); c.fillStyle=g; c.fillRect(x0,cy-R,x1-x0,2*R);
   for(let q=0;q<6;q++){ c.beginPath(); let up=false; for(let j=0;j<=30;j++){ const xx=x0+(x1-x0)*j/30, a=q/6*2*Math.PI+tw*j/30; if(Math.cos(a)<0){ up=false; continue; } const yy=cy+R*Math.sin(a); if(!up){ c.moveTo(xx,yy); up=true; } else c.lineTo(xx,yy); } c.strokeStyle='rgba(124,45,18,.7)'; c.lineWidth=2; c.stroke(); }
   D.t(c,'θ = '+(v.th*1000).toFixed(2).replace('.',',')+'·10⁻³ rad/m',740,60,{s:16,c:okT?'#16a34a':'#dc2626',w:900}); D.jauge(c,610,78,260,12,v.th/k.thmax/1.5,okT?'#16a34a':'#dc2626');
   D.t(c,'τ_max = '+v.tau.toFixed(1).replace('.',',')+' MPa',740,130,{s:16,c:okS?'#16a34a':'#dc2626',w:900}); D.jauge(c,610,148,260,12,v.tau/k.tau/1.5,okS?'#16a34a':'#dc2626');
   D.t(c,'section : '+Math.round(v.A)+' mm²',740,200,{s:16,c:'#334155',w:900}); }
  function boucle(ts){ raf=requestAnimationFrame(boucle); if(t0===null) t0=ts; T=(ts-t0)/1000; dessine(); if(!document.body.contains(cv)) cancelAnimationFrame(raf); } raf=requestAnimationFrame(boucle);
  const re=el.querySelector('#re'), ri=el.querySelector('#ri');
  const sync=()=>{ Re=+re.value; Ri=Math.min(+ri.value,Re-2); ri.value=Ri; el.querySelector('#vre').textContent=Re; el.querySelector('#vri').textContent=Ri; };
  re.oninput=sync; ri.oninput=sync;
  el.querySelector('#ok').onclick=()=>{ const v=calc(); const ok=v.th<=k.thmax&&v.tau<=k.tau; // aire minimale de référence (recherche fine)
   let best=1e9; for(let a=6;a<=80;a+=.5) for(let b=0;b<a-1;b+=.5){ const I0=Math.PI*(a**4-b**4)/2; if(k.C*1e6/(G*I0)<=k.thmax&&k.C*1e3*a/I0<=k.tau){ const A=Math.PI*(a*a-b*b); if(A<best) best=A; } }
   const g=ok?Math.max(10,Math.round(150*best/v.A)):0; const r=el.querySelector('#rt'); r.className='retour '+(ok?'ok':'ko'); r.innerHTML=ok?`Arbre valide : ${Math.round(v.A)} mm² (le plus léger possible avec ces rayons entiers ≈ ${Math.round(best)} mm²). +${g}`:'Arbre refusé : '+(v.th>k.thmax?'trop souple ':'')+(v.tau>k.tau?'trop sollicité':'')+'. +0';
   el.querySelector('#ok').disabled=true; setTimeout(()=>{ cancelAnimationFrame(raf); manche(i+1,sc+g); },3800); };
 }
 function fin(sc){ const best=Math.max(sc,K.get(cle,0)); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Fin des essais</span><div class="big" style="margin:12px 0">${sc} pts</div><p>Un tube bien choisi est léger ET rigide : la matière loin de l’axe travaille le plus. Record : ${best}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 accueil();
})();
K.jeu.duel('jeu2',{cle:'jeu-c2',titre:'RDM éclair',sous:'Duel express',temps:9,n:12,regle:'Torsion, moments quadratiques, accouplements : réponds vite et juste.',Q:[
 {q:'Torseur de cohésion {0 ; M y}, y étant l’axe de la poutre :',c:['torsion','flexion','traction','cisaillement'],r:0},
 {q:'I₀ d’un tube en diamètres :',c:['π(D⁴−d⁴)/32','π(D⁴−d⁴)/64','π(D²−d²)/4','π(D³−d³)/16'],r:0},
 {q:'I₀ d’un tube en rayons :',c:['π(R⁴−r⁴)/2','π(R⁴−r⁴)/32','π(R²−r²)','π(R⁴−r⁴)/4'],r:0},
 {q:'Angle unitaire de torsion :',c:['M_t/(G I₀)','M_t G/I₀','G I₀/M_t','M_t/(E I)'],r:0},
 {q:'Si on double le diamètre d’un arbre plein, θ est…',c:['divisé par 16','divisé par 2','divisé par 4','inchangé'],r:0,ex:'I₀ en D⁴.'},
 {q:'τ_max en torsion se trouve…',c:['en surface','au centre','à mi-rayon','partout pareil'],r:0},
 {q:'1 rad vaut environ…',c:['57,3°','3,14°','90°','180°'],r:0},
 {q:'Décalage d’un accouplement de raideur 9920 N·m/rad sous 106 N·m :',c:['≈ 0,61°','≈ 6,1°','≈ 0,061°','≈ 94°'],r:0},
 {q:'Pour choisir un ROTEX, on compare d’abord…',c:['le couple nominal au couple transmis','la vitesse maxi au couple','la dureté à la longueur','la masse au prix'],r:0},
 {q:'G pour un acier vaut environ…',c:['81 000 MPa','210 000 MPa','8 100 MPa','400 MPa'],r:0},
 {q:'106 N·m en N·mm :',c:['106 000','10 600','1,06','1 060 000'],r:0},
 {q:'α = θ L : θ en rad/m, L en m, α en…',c:['rad','rad/m','m','degrés'],r:0},
 {q:'La matière la plus utile en torsion est…',c:['loin de l’axe','près de l’axe','aux extrémités de l’arbre','au milieu de la longueur'],r:0}]});
'''
JEU = {'titre': 'Banc de torsion', 'sous': 'Règle un arbre creux : assez raide, assez résistant, le plus léger possible.', 'chips': ['4 arbres', 'Calcul en direct', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : RDM éclair</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie C', 'sous': '10 questions, note sur 20.', 'texte': 'Torsion et accouplements élastiques. Tolérance de 3 %.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'C.1',q:'Sollicitation de l’arbre de transmission :',c:['torsion simple','flexion simple','traction','flexion + torsion'],r:0},
 {tag:'C.1',q:'Le moment de torsion le long de l’arbre est…',c:['constant, égal à C_r','nul en A et maximal en B','linéaire en y','nul partout'],r:0},
 {tag:'C.2',type:'num',q:'I₀ (mm⁴) pour R_e = 30 mm, R_i = 20 mm ?',r:1021018,rs:'1,02·10⁶',u:'mm⁴',ex:'π(60⁴ − 40⁴)/32.'},
 {tag:'C.2',q:'Avec des rayons, I₀ s’écrit…',c:['π(R_e⁴ − R_i⁴)/2','π(R_e⁴ − R_i⁴)/32','π(R_e² − R_i²)','π(R_e⁴ − R_i⁴)/64'],r:0},
 {tag:'C.3',type:'num',q:'Angle unitaire θ (rad/m) ?',r:0.0012817,rs:'1,28·10⁻³',u:'rad/m',ex:'106 000/(81 000 × 1,021·10⁶) rad/mm.'},
 {tag:'C.3',type:'num',q:'Déformation angulaire B/A en degrés ?',r:0.1028,rs:'0,10',u:'°'},
 {tag:'C.4',q:'Dureté de ROTEX GS 28 retenue :',c:['98 Sh A','92 Sh A','64 Sh D','72 Sh D'],r:0,ex:'Premier modèle dont le couple nominal dépasse 106 N·m.'},
 {tag:'C.4',type:'num',q:'Décalage dynamique de l’accouplement (°) ?',r:0.612,rs:'0,61',u:'°'},
 {tag:'C.4',type:'num',q:'Décalage statique de l’accouplement (°) ?',r:0.947,rs:'0,95',u:'°'},
 {tag:'C.5',q:'Conclusion sur Id 1.2.1.3 :',c:['satisfaite','non satisfaite','impossible à conclure','satisfaite seulement en dynamique'],r:0}]'''}

VIDEO = [
 {'titre': 'C’est pas sorcier — Les ponts', 'desc': 'Efforts, déformations, résistance : l’épisode le plus proche de la RDM. Idéal pour se remettre en tête la différence entre effort et contrainte.', 'url': 'https://www.youtube.com/results?search_query=c%27est+pas+sorcier+les+ponts', 'tag': 'C’est pas sorcier'},
 {'titre': 'Essai de torsion sur une éprouvette', 'desc': 'Voir les génératrices s’enrouler et la rupture à 45° : la torsion en vrai.', 'url': 'https://www.youtube.com/results?search_query=essai+de+torsion+%C3%A9prouvette+acier', 'tag': 'Essai'},
]

S = {'court': 'Partie C', 'titre': 'Partie C — Torsion et accouplements élastiques', 'couleurs': ('#ea580c', '#9a3412', '#ffedd5'),
 'sous': 'Torseur de cohésion, moment quadratique polaire, angle de torsion et raideur d’accouplement : la partie la moins réussie de 2026, et la plus courte.',
 'chips': ['<b>5</b> questions', '<b>5,6 %</b> de réussite en 2026', '6 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL, 'video': VIDEO, 'video_chapo': 'Les liens ouvrent une recherche YouTube.'}
