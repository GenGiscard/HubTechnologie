# Partie 5 — Ressorts, énergies cinétiques, TEC et couple du servomoteur
from gen import fr, vec, cadre, note, fbloc, etapes, svg

D_RESS = r'''{W:960,H:540,phases:[
 {t:"Porte-lame supérieur en position haute : poids m4·g vers le bas, deux ressorts vers le haut.",d:4.5},
 {t:"Longueur à vide l0 = 130 mm, longueur en position haute l1 = 155 mm : ΔL = 25 mm.",d:4.5},
 {t:"TRS sur z1 : −m4·g + 2k·ΔL = 0 ⇒ k = m4·g / (2ΔL) = 0,88 N/mm.",d:5},
 {t:"Ressorts du sujet : k = 1 N/mm > 0,88 N/mm. L’équilibre en position haute est assuré.",d:4.5},
 {t:"Position basse : l = 155 + 21 = 176 mm, ΔL = 46 mm ⇒ Fmax = 2·1·46 = 92 N.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  const bas=ph===4?K.ease(p):0; const y0=110, l=155+21*bas, sc=1.5, yb=y0+l*sc;
  c.fillStyle='#e2e8f0'; c.fillRect(120,70,320,40); D.bati(c,120,70,320,'#475569');
  D.ressort(c,200,y0,200,yb,9,16,'#2563eb'); D.ressort(c,360,y0,360,yb,9,16,'#2563eb');
  c.fillStyle=SUP.lin(c,0,yb,0,yb+70,[[0,'#2dd4bf'],[1,'#0f766e']]); c.strokeStyle='#115e59'; c.lineWidth=2; D.boite(c,150,yb,260,70,10); c.fill(); c.stroke(); D.t(c,'S4 : m4 = 4,5 kg',280,yb+36,{s:15,c:'#fff',w:800});
  D.force(c,280,yb+70,280,yb+150,'#dc2626',6,'m4·g',{ox:46});
  if(ph>=0){ D.force(c,200,yb,200,yb-70,'#2563eb',5,'k·ΔL',{ox:-48}); D.force(c,360,yb,360,yb-70,'#2563eb',5,'k·ΔL',{ox:48}); }
  if(ph>=1){ D.cote(c,470,y0,470,y0+130*sc,'l0 = 130','#7c3aed'); D.cote(c,540,y0,540,yb,'l = '+Math.round(l),'#0f766e'); }
  const box=(y,s,col,on)=>{ D.carte(c,600,y,330,64,col,{f:on?'#eff6ff':'#fff',actif:on}); D.tm(c,s,765,y+32,{s:19,c:'#1e3a8a'}); };
  if(ph>=2) box(120,'k = m_4·g / (2·ΔL)',  '#2563eb',ph===2);
  if(ph>=2) box(200,'= 4,5·9,81/(2·25) = 0,88 N/mm','#2563eb',ph===2);
  if(ph>=3){ D.carte(c,600,280,330,64,'#16a34a',{f:'#f0fdf4',actif:ph===3}); D.t(c,'1 N/mm > 0,88 N/mm : OK',765,312,{s:18,c:'#166534',w:900}); }
  if(ph>=4){ D.carte(c,600,370,330,80,'#ea580c',{f:'#fff7ed',actif:true}); D.tm(c,'F_{max} = 2k(l_1 + C − l_0) = 92 N',765,410,{s:19,c:'#9a3412'}); }
 }}'''

D_LIN = r'''{W:960,H:540,phases:[
 {t:"Autour de α_pic = 65°, on remplace la courbe λ(α) par sa tangente.",d:4.5},
 {t:"Pente lue sur le DR3 : (14 − 25) / (100 − 35) ≈ −0,17 mm/°.",d:5},
 {t:"En SI : −0,17 × 180/π ≈ −9,7 mm/rad ≈ −0,01 m/rad. Donc λ̇ = Kλ·α̇.",d:5},
 {t:"Même méthode sur le DR4 : Kβ = (3,4 − 0,2) / (100 − 35) ≈ 0,05 (rad/rad).",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  const beta=ph===3; const x0=90,y0=470,W=560,H=380, X=a=>x0+W*a/200, Y=v=>y0-H*(beta?v/7:v/30);
  for(let a=0;a<=200;a+=20){ c.strokeStyle='#e2e8f0'; c.lineWidth=1; c.beginPath(); c.moveTo(X(a),y0); c.lineTo(X(a),y0-H); c.stroke(); D.t(c,String(a),X(a),y0+18,{s:12,c:'#64748b'}); }
  const vmax=beta?7:30, st=beta?1:5; for(let v=0;v<=vmax;v+=st){ c.beginPath(); c.moveTo(x0,Y(v)); c.lineTo(X(200),Y(v)); c.stroke(); D.t(c,String(v),x0-18,Y(v),{s:12,c:'#64748b'}); }
  D.fl(c,x0,y0,x0+W+24,y0,'#334155',2,10); D.fl(c,x0,y0,x0,y0-H-24,'#334155',2,10); D.t(c,'α (°)',x0+W+20,y0+26,{s:14,w:800}); D.t(c,beta?'β (°)':'λ (mm)',x0+40,y0-H-20,{s:14,w:800});
  const f=beta?SUP.beta:SUP.lambda; c.strokeStyle='#2563eb'; c.lineWidth=3.5; c.beginPath(); for(let a=0;a<=180;a+=2){ a?c.lineTo(X(a),Y(f(a))):c.moveTo(X(a),Y(f(a))); } c.stroke();
  const a0=65, v0=f(a0), s=beta?(3.4-.2)/65:(14-25)/65; const k=ph===0?K.ease(p):1;
  c.strokeStyle='#dc2626'; c.lineWidth=2.5; c.beginPath(); c.moveTo(X(a0-30-15*k),Y(v0+s*(-30-15*k))); c.lineTo(X(a0+35*k),Y(v0+s*35*k)); c.stroke();
  c.fillStyle='#dc2626'; c.beginPath(); c.arc(X(a0),Y(v0),7,0,7); c.fill(); D.pastille(c,'α_pic = 65°',X(a0)-62,Y(v0)+(beta?-22:26),'#dc2626',{s:13});
  if(ph>=1){ const A=[35,beta?.2:25], B=[100,beta?3.4:14]; c.setLineDash([5,5]); c.strokeStyle='#7c3aed'; c.lineWidth=1.8; c.beginPath(); c.moveTo(X(A[0]),Y(A[1])); c.lineTo(X(B[0]),Y(A[1])); c.lineTo(X(B[0]),Y(B[1])); c.stroke(); c.setLineDash([]); D.pastille(c,'Δα = 65°',(X(A[0])+X(B[0]))/2,Y(A[1])+(beta?22:-20),'#7c3aed',{s:13}); D.pastille(c,beta?'Δβ = 3,2°':'Δλ = −11 mm',X(B[0])+60,(Y(A[1])+Y(B[1]))/2,'#7c3aed',{s:13}); }
  const box=(y,s,col)=>{ D.carte(c,680,y,260,70,col,{f:'#fff',actif:true}); D.tm(c,s,810,y+35,{s:18,c:col}); };
  if(ph===1) box(120,'K_λ ≈ −0,17 mm/°','#7c3aed');
  if(ph===2){ box(120,'K_λ ≈ −0,17 mm/°','#7c3aed'); box(210,'≈ −0,01 m/rad','#dc2626'); box(300,'λ̇ = K_λ · α̇','#16a34a'); }
  if(ph===3){ box(120,'K_β ≈ 0,05','#7c3aed'); box(210,'β̇ = K_β · α̇','#16a34a'); }
 }}'''

D_JEQ = r'''{W:960,H:540,phases:[
 {t:"Arbre à cames : Ec = ½B2·α̇² = ½B2·Kred²·ωm² ⇒ J2 = B2·Kred².",d:5},
 {t:"Levier + porte-lame : ½(B3·Kβ² + m4·Kλ²)·Kred²·ωm² ⇒ J34.",d:5},
 {t:"Côté inférieur : J34i = 0,75·J34. Moteur + réducteur + accouplement : JMRA = 1,5 + 1 = 2,5 kg·cm².",d:5.5},
 {t:"Jeq = J2 + 1,75·J34 + JMRA = 2,6·10⁻⁴ kg·m² : l’inertie vient presque toute du moteur.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  const items=[['J_2 = B_2·K_{red}²',0,'#2563eb',.04],['J_{34} = (B_3K_β² + m_4K_λ²)K_{red}²',1,'#7c3aed',.035],['J_{34i} = 0,75·J_{34}',2,'#a855f7',.026],['J_{MRA} = 2,5·10⁻⁴',2,'#0f766e',2.5]];
  items.forEach(([s,k,col,v],i)=>{ if(ph<k) return; const y=70+i*80, a=ph===k?K.ease(p):1; c.globalAlpha=a; D.carte(c,40,y,420,60,col,{f:'#fff'}); D.tm(c,s,250,y+30,{s:18,c:col}); const w=Math.max(4,v/2.6*380); c.fillStyle=col; D.boite(c,500,y+12,w*a,36,8); c.fill(); c.globalAlpha=1; });
  D.t(c,'part dans J_éq (échelle)',690,52,{s:13,c:'#64748b',w:800});
  if(ph>=3){ c.globalAlpha=K.ease(p); D.carte(c,140,410,680,90,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'J_{éq} = J_2 + 1,75·J_{34} + J_{MRA} = 2,6·10⁻⁴ kg·m²',480,455,{s:22,c:'#14532d'}); c.globalAlpha=1; }
  const tour=T*4; c.save(); c.translate(880,190); c.rotate(tour); c.strokeStyle='#0f766e'; c.lineWidth=3; c.beginPath(); c.arc(0,0,30,0,7); c.stroke(); c.beginPath(); c.moveTo(0,0); c.lineTo(30,0); c.stroke(); c.restore(); D.t(c,'ω_m',880,240,{s:14,c:'#0f766e',w:800});
 }}'''

D_PUISS = r'''{W:960,H:540,phases:[
 {t:"Fermeture : α augmente, λ diminue. Kλ < 0, donc λ̇ = Kλ·α̇ < 0 : S4 descend.",d:5},
 {t:"Ressorts : force +Fmax·z1, vitesse λ̇·z1 vers le bas. P = Fmax·λ̇ < 0 : puissance résistante.",d:5.5},
 {t:"Porte-lame inférieur : il monte (vitesse −λ̇), son poids est vers le bas. P = m4i·g·λ̇ < 0 : résistante aussi.",d:5.5},
 {t:"Moteur : P = Cm·ωm > 0, motrice. Toutes les liaisons sont parfaites : aucune autre puissance.",d:5},
 {t:"TEC : Cm·ωm + (Fmax + m4i·g)·Kλ·Kred·ωm = Jeq·ωm·ω̇m ⇒ Cm = Jeq·ω̇m + (Fmax + m4i·g)·|Kλ|·Kred.",d:6.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  const m=(Math.sin(T*1.6)*.5+.5)*30;
  c.fillStyle=SUP.lin(c,0,90+m,0,150+m,[[0,'#2dd4bf'],[1,'#0f766e']]); c.strokeStyle='#115e59'; c.lineWidth=2; D.boite(c,120,90+m,200,60,10); c.fill(); c.stroke(); D.t(c,'S4',220,120+m,{s:16,c:'#fff',w:900});
  c.fillStyle=SUP.lin(c,0,370-m,0,430-m,[[0,'#5eead4'],[1,'#0d9488']]); D.boite(c,120,370-m,200,60,10); c.fill(); c.stroke(); D.t(c,'S4i',220,400-m,{s:16,c:'#fff',w:900});
  D.fl(c,350,100+m,350,150+m,'#475569',3,12); D.t(c,'λ̇ < 0',390,124+m,{s:14,c:'#475569',w:800});
  D.fl(c,350,420-m,350,370-m,'#475569',3,12); D.t(c,'−λ̇ > 0',398,396-m,{s:14,c:'#475569',w:800});
  if(ph>=1) D.force(c,180,90+m,180,30+m,'#2563eb',5,'F_max',{ox:-46});
  if(ph>=2) D.force(c,260,430-m,260,500-m,'#dc2626',5,'m4i·g',{ox:52});
  const L=[['P_{res} = F_{max}·K_λ·K_{red}·ω_m < 0',1,'#2563eb'],['P_{pes} = m_{4i}·g·K_λ·K_{red}·ω_m < 0',2,'#dc2626'],['P_{mot} = C_m·ω_m > 0',3,'#16a34a']];
  L.forEach(([s,k,col],i)=>{ if(ph<k) return; D.carte(c,480,70+i*86,450,66,col,{f:'#fff',actif:ph===k}); D.tm(c,s,705,103+i*86,{s:18,c:col}); });
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,440,340,500,150,'#0f766e',{f:'#f0fdfa',actif:true}); D.tm(c,'C_m = J_{éq}·ω̇_m + (F_{max} + m_{4i}·g)·|K_λ|·K_{red}',690,390,{s:17,c:'#134e4a'}); D.t(c,'les deux puissances résistantes',690,432,{s:14,c:'#134e4a',w:800}); D.t(c,'augmentent le couple nécessaire',690,456,{s:14,c:'#134e4a',w:800}); c.globalAlpha=1; }
 }}'''

D_PROFIL = r'''{W:960,H:540,phases:[
 {t:"Profil du sujet : accélération 0,1 s, palier 0,4 s, décélération 0,1 s. ωmot = 4000 tr/min.",d:5},
 {t:"ω̇m = ωmot / 0,1 = 418,9 / 0,1 ≈ 4,2·10³ rad/s² (position pic en fin d’accélération).",d:5},
 {t:"Angle parcouru = aire sous la courbe = 0,5·ωmot.",d:4.5},
 {t:"Rampes divisées par 2 : aire = (dc + 0,05)·ωmot = 0,5·ωmot ⇒ dc = 0,45 s.",d:5.5},
 {t:"Fermeture et ouverture gagnent 0,05 s chacune : 2,2 → 2,1 s, soit environ +5 % de cadence.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  const x0=100,y0=430,W=600,H=300, X=t=>x0+W*t/.7, Y=w=>y0-H*w/1.15;
  D.fl(c,x0,y0,x0+W+30,y0,'#334155',2,10); D.fl(c,x0,y0,x0,y0-H-40,'#334155',2,10); D.t(c,'t (s)',x0+W+26,y0+26,{s:14,w:800}); D.tm(c,'ω_m',x0+34,y0-H-36,{s:17});
  [0,.05,.1,.5,.55,.6].forEach(t=>{ c.strokeStyle='#cbd5e1'; c.lineWidth=1; c.beginPath(); c.moveTo(X(t),y0); c.lineTo(X(t),y0+6); c.stroke(); D.t(c,String(t).replace('.',','),X(t),y0+20,{s:12,c:'#64748b'}); });
  D.t(c,'ω_mot',x0-34,Y(1),{s:14,c:'#0f172a',w:800});
  const prof=(r,dc)=>[[0,0],[r,1],[r+dc,1],[2*r+dc,0]];
  const dessine=(P,col,fill)=>{ c.beginPath(); P.forEach(([t,w],i)=>i?c.lineTo(X(t),Y(w)):c.moveTo(X(t),Y(w))); if(fill){ c.closePath(); c.fillStyle=fill; c.fill(); } else { c.strokeStyle=col; c.lineWidth=4; c.stroke(); } };
  const A=prof(.1,.4); if(ph>=2) dessine(A,null,'rgba(37,99,235,.16)'); dessine(A,'#2563eb');
  if(ph>=1){ D.pastille(c,'pente = ω̇_m',X(.05)+70,Y(.5),'#dc2626',{s:13}); c.fillStyle='#dc2626'; c.beginPath(); c.arc(X(.1),Y(1),7,0,7); c.fill(); D.pastille(c,'pic',X(.1),Y(1)-26,'#dc2626',{s:12}); }
  if(ph>=2) D.t(c,'aire = 0,5·ω_mot',X(.3),Y(.5),{s:17,c:'#1e3a8a',w:800});
  if(ph>=3){ const B=prof(.05,.45*K.ease(ph===3?p:1)); dessine(B,'#ea580c'); D.pastille(c,'d_c = 0,45 s',X(.3),Y(1)-26,'#ea580c',{s:13}); }
  const box=(y,s,col,on)=>{ D.carte(c,720,y,220,68,col,{f:'#fff',actif:on}); D.tm(c,s,830,y+34,{s:17,c:col}); };
  if(ph>=1) box(80,'ω̇_m ≈ 4,2·10³','#dc2626',ph===1);
  if(ph>=3) box(170,'d_c = 0,45 s','#ea580c',ph===3);
  if(ph>=4){ box(260,'2,2 → 2,1 s','#16a34a',true); box(350,'≈ +5 %','#16a34a',true); }
 }}'''

D_FIG = r'''{W:960,H:480,phases:[
 {t:"Porte-lame supérieur et ressorts de rappel (fig. 12).",d:3},
 {t:"Profil de vitesse du servomoteur (fig. 13).",d:3},
 {t:"Modèle dynamique (Annexe J) : arbre à cames S2, levier S3, porte-lame S4.",d:3}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#eff6ff');
  if(ph===0){ c.fillStyle=SUP.lin(c,0,60,0,100,[[0,'#f1f5f9'],[1,'#cbd5e1']]); c.fillRect(160,60,300,36); D.bati(c,160,60,300,'#475569');
   D.ressort(c,230,96,230,330,10,14,'#2563eb'); D.ressort(c,390,96,390,330,10,14,'#2563eb');
   c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=SUP.lin(c,0,330,0,400,[[0,'#2dd4bf'],[1,'#0f766e']]); D.boite(c,180,330,260,64,10); c.fill(); c.restore(); D.t(c,'porte-lame S4 : m4 = 4,5 kg',310,362,{s:15,c:'#fff',w:800});
   D.cote(c,520,96,520,330,'l1 = 155 mm (ouvert)','#0f766e'); D.t(c,'l0 = 130 mm à vide · k = 1 N/mm',310,440,{s:15,c:'#334155',w:800});
   SUP.axe(c,230,96,5); SUP.axe(c,390,96,5); D.fl(c,780,330,780,250,'#334155',2.4,12); D.tm(c,'z_1',780,234,{s:18}); }
  if(ph===1){ const x0=120,y0=400,W=640,H=280,X=t=>x0+W*t/.7,Y=w=>y0-H*w; D.fl(c,x0,y0,x0+W+30,y0,'#334155',2.2,11); D.fl(c,x0,y0,x0,y0-H-40,'#334155',2.2,11); D.t(c,'t (s)',x0+W+26,y0+26,{s:14,w:800}); D.tm(c,'ω_m (t)',x0+40,y0-H-36,{s:17});
   c.fillStyle='rgba(37,99,235,.12)'; c.beginPath(); c.moveTo(X(0),Y(0)); c.lineTo(X(.1),Y(1)); c.lineTo(X(.5),Y(1)); c.lineTo(X(.6),Y(0)); c.closePath(); c.fill(); c.strokeStyle='#2563eb'; c.lineWidth=4; c.stroke();
   [0,.1,.5,.6].forEach(t=>D.t(c,String(t).replace('.',','),X(t),y0+20,{s:13,c:'#475569'})); D.t(c,'ω_mot = 4000 tr/min',x0+W/2,Y(1)-22,{s:15,c:'#1d4ed8',w:800}); c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.4; c.beginPath(); c.moveTo(X(.1),y0); c.lineTo(X(.1),Y(1)); c.moveTo(X(.5),y0); c.lineTo(X(.5),Y(1)); c.stroke(); c.setLineDash([]); }
  if(ph===2){ SUP.cisaille(c,40,40,1,.45,0,T,{labels:false}); const L=(t,x,y,col)=>D.pastille(c,t,x,y,col,{s:13});
   L('S2 : arbre à cames (B2)',150,340,'#1d4ed8'); L('S3 : levier (B3)',300,76,'#b45309'); L('S4 : porte-lame (m4)',470,160,'#0f766e'); L('S3i, S4i : côté inférieur',300,420,'#c2410c');
   D.carte(c,600,90,330,170,'#2563eb',{f:'#fff'}); D.tm(c,'α = (x_1, x_2)',765,128,{s:18,c:'#1e3a8a'}); D.tm(c,'β = (x_1, x_3)',765,166,{s:18,c:'#1e3a8a'}); D.tm(c,'λ = AF·z_1',765,204,{s:18,c:'#1e3a8a'}); D.tm(c,'α̇ = K_{red}·ω_m',765,240,{s:18,c:'#1e3a8a'}); }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#0b1220','#1e3a8a'); const x0=60,y0=330,W=520,H=230; const X=t=>x0+W*t/.6, Y=w=>y0-H*w;
 c.strokeStyle='rgba(191,219,254,.5)'; c.lineWidth=2; c.beginPath(); c.moveTo(x0,y0); c.lineTo(x0+W,y0); c.stroke();
 const k=(T*.25)%1; c.fillStyle='rgba(96,165,250,.25)'; c.beginPath(); c.moveTo(X(0),Y(0)); c.lineTo(X(.1),Y(1)); c.lineTo(X(.5),Y(1)); c.lineTo(X(.6),Y(0)); c.closePath(); c.fill();
 c.strokeStyle='#93c5fd'; c.lineWidth=4; c.beginPath(); c.moveTo(X(0),Y(0)); c.lineTo(X(.1),Y(1)); c.lineTo(X(.5),Y(1)); c.lineTo(X(.6),Y(0)); c.stroke();
 const t=k*.6, w=t<.1?t/.1:(t<.5?1:(.6-t)/.1); c.fillStyle='#fbbf24'; c.beginPath(); c.arc(X(t),Y(w),8,0,7); c.fill();
 D.tm(c,'C_m = J_éq ω̇_m + …',320,60,{s:24,c:'#dbeafe'}); }'''

COURS = {
 'sections': [
  {'id': 'ressorts', 'court': 'Ressorts de rappel', 'titre': 'Équilibre en position haute et effort maximal (Q22 à Q25)',
   'chapo': 'Bilan complet sous forme de torseurs, puis une seule projection : sur z₁.',
   'html': '<div id="anD1"></div>' + etapes(['Q22 : pesanteur {−m<sub>4</sub>g z<sub>1</sub> ; 0⃗}<sub>G4</sub>, ressorts {2kΔL z<sub>1</sub> ; 0⃗}, glissière S1→S4 (Z<sub>14</sub> = 0), sphère-plan S3→S4 en E (seulement Z<sub>34</sub>).', 'Q23 : TRS sur z<sub>1</sub>, levier négligé en position haute : k = m<sub>4</sub>g/(2ΔL).', 'Q24 : ΔL = 155 − 130 = 25 mm ⇒ k = 0,88 N/mm &lt; 1 N/mm : équilibre assuré.', 'Q25 : position basse, ΔL = 155 + 21 − 130 = 46 mm ⇒ F<sub>max</sub> = 2 × 1 × 46 = 92 N.']) + note('jury', 'le rapport signale des bilans incomplets et des torseurs incohérents. Écris la forme de chaque torseur, avec son point et sa base.')},
  {'id': 'energies', 'court': 'Énergies cinétiques', 'titre': 'Matrices d’inertie et énergies cinétiques (Q26 à Q29)',
   'chapo': 'Rotation autour d’un axe fixe : ½·(moment d’inertie autour de cet axe)·ω². Translation : ½·m·v².',
   'html': fbloc(f'E<sub>c2/1</sub> = {fr(1,2)}B<sub>2</sub>α̇²    E<sub>c3/1</sub> = {fr(1,2)}B<sub>3</sub>β̇²    E<sub>c4/1</sub> = {fr(1,2)}m<sub>4</sub>λ̇²', 'Q27 à Q29') + etapes(['Arbre à cames : (A, y<sub>2</sub>) axe de révolution ⇒ matrice diagonale, A<sub>2</sub> = C<sub>2</sub>.', 'Levier : (D, x<sub>3</sub>, z<sub>3</sub>) plan de symétrie ⇒ D<sub>3</sub> = F<sub>3</sub> = 0, il reste −E<sub>3</sub>.', 'Les deux tournent autour d’un axe fixe y, porté par leur centre d’inertie : seul le terme B intervient.']) + note('piege', 'une énergie cinétique est un scalaire positif. Le jury relève des « énergie cinétique = vecteur » : à bannir.')},
  {'id': 'lineariser', 'court': 'Linéarisation', 'titre': 'Linéariser autour de la position pic (Q30, Q31)',
   'chapo': 'La tangente au point pic remplace la courbe : la dérivée devient une constante.',
   'html': '<div id="anD2"></div>' + fbloc(f'λ̇ = {fr("dλ","dα")}·α̇ ≈ K<sub>λ</sub>·α̇ avec {cadre("K<sub>λ</sub> ≈ −0,17 mm/° ≈ −0,01 m/rad")}   ;   β̇ = K<sub>β</sub>·α̇ avec {cadre("K<sub>β</sub> ≈ 0,05")}', 'Q30 et Q31') + note('piege', 'K<sub>λ</sub> est négatif : λ diminue quand α augmente. Garde le signe dans les puissances ; le corrigé officiel travaille avec la valeur absolue 0,01.')},
  {'id': 'jeq', 'court': 'Inertie équivalente', 'titre': 'Ramener les inerties sur l’arbre moteur (Q32 à Q35)',
   'chapo': 'Écrire chaque énergie avec ω<sub>m</sub>, puis identifier le coefficient de ½ω<sub>m</sub>².',
   'html': '<div id="anD3"></div>' + fbloc(f'J<sub>2</sub> = B<sub>2</sub>K<sub>red</sub>²   J<sub>34</sub> = (B<sub>3</sub>K<sub>β</sub>² + m<sub>4</sub>K<sub>λ</sub>²)K<sub>red</sub>²   J<sub>MRA</sub> = 2,5 kg·cm²   {cadre("J<sub>éq</sub> = J<sub>2</sub> + 1,75·J<sub>34</sub> + J<sub>MRA</sub>")}', 'Q32 à Q35') + note('info', '1 kg·cm² = 10⁻⁴ kg·m². Avec K<sub>red</sub> = 1/40, tout ce qui est en aval est divisé par 1600 : l’inertie du servomoteur domine.')},
  {'id': 'tec', 'court': 'Puissances et TEC', 'titre': 'Puissances et théorème de l’énergie cinétique (Q36 à Q39)',
   'chapo': 'Une puissance = force · vitesse du point d’application (ou couple · vitesse angulaire). Le signe dit si elle est motrice ou résistante.',
   'html': '<div id="anD4"></div>' + fbloc(f'{fr("dE<sub>cΣ/1</sub>","dt")} = P<sub>res</sub> + P<sub>pes</sub> + P<sub>mot</sub>   ⇒   {cadre("C<sub>m</sub> = J<sub>éq</sub>·ω̇<sub>m</sub> + (F<sub>max</sub> + m<sub>4i</sub>g)·|K<sub>λ</sub>|·K<sub>red</sub>")}', 'Q39') + note('jury', '« signes des puissances motrices / résistantes » : c’est une critique explicite du rapport. Vérifie le résultat : les efforts résistants doivent augmenter le couple moteur.')},
  {'id': 'couple', 'court': 'Couple et cadence', 'titre': 'Couple moteur, puis cadence +5 % (Q40 à Q43)',
   'chapo': 'Profil trapézoïdal : la pente donne ω̇, l’aire donne l’angle parcouru.',
   'html': '<div id="anD5"></div>' + fbloc(f'ω̇<sub>m</sub> = {fr("4000·2π/60","0,1")} ≈ 4,2·10³ rad/s²   ⇒   C<sub>m</sub> = 2,6·10⁻⁴ × 4189 + 111,8 × 0,01 / 40 ≈ {cadre("1,1 N·m &lt; 2,9 N·m")}', 'Q40 et Q41') + fbloc(f'd<sub>c</sub> = 0,45 s ; 2,2 → 2,1 s (+5 %) ; ω̇<sub>m</sub> ≈ 8,4·10³ rad/s² ⇒ {cadre("C<sub>m</sub> ≈ 2,2 N·m &lt; 2,9 N·m")}', 'Q42 et Q43') + note('astuce', 'le terme d’inertie fait 97 % du couple : doubler l’accélération double presque le couple. Une phrase de ce type montre du recul.')},
 ],
 'objectifs': '<ul><li>Faire un bilan d’actions mécaniques sous forme de torseurs.</li><li>Écrire des énergies cinétiques et une inertie équivalente.</li><li>Calculer des puissances avec leur signe.</li><li>Appliquer le TEC pour choisir ou valider un moteur.</li></ul>',
 'competences': '<ul><li>Statique (TRS).</li><li>Cinétique et approche énergétique.</li><li>Exploitation d’un profil de vitesse, validation d’un actionneur.</li></ul>',
 'questions': '<p>Q22 à Q43 : <b>22 questions</b>, la plus longue partie. Traitée par <b>85 %</b> des candidats, avec des lacunes sur le TEC.</p>',
 'trace': '''<ul><li>Ressort : F = k·ΔL ; deux ressorts en parallèle : 2kΔL.</li>
<li>E<sub>c</sub> rotation autour d’un axe fixe : ½Jω² ; translation : ½mv².</li>
<li>Inertie ramenée : J<sub>éq</sub> = Σ J<sub>i</sub>(ω<sub>i</sub>/ω<sub>m</sub>)² + Σ m<sub>j</sub>(v<sub>j</sub>/ω<sub>m</sub>)².</li>
<li>TEC : dE<sub>c</sub>/dt = ΣP<sub>ext</sub> + P<sub>int</sub> ; liaisons parfaites ⇒ puissances des liaisons nulles.</li>
<li>Profil trapézoïdal : pente = accélération, aire = angle parcouru.</li></ul>
<p><b>Valeurs du sujet :</b> k ≥ 0,88 N/mm ; F<sub>max</sub> = 92 N ; K<sub>λ</sub> ≈ −0,01 m/rad ; K<sub>β</sub> ≈ 0,05 ; J<sub>MRA</sub> = 2,5 kg·cm² ; C<sub>m</sub> ≈ 1,1 N·m puis 2,2 N·m, toujours &lt; 2,9 N·m.</p>''',
 'anims': {'anD1': D_RESS, 'anD2': D_LIN, 'anD3': D_JEQ, 'anD4': D_PUISS, 'anD5': D_PROFIL},
}

MISSIONS = [
 {'id': 'D1', 'fig': (D_FIG, 0, 'Figure 12 : porte-lame et ressorts'), 'q': 'Q22', 'titre': 'Bilan des actions sur le porte-lame supérieur', 'pts': 1,
  'enonce': 'Faire le bilan des actions mécaniques extérieures sur l’ensemble porte-lame supérieur pendant l’ouverture, sous forme de torseurs.',
  'qcm': {'q': 'Actions et formes correctes (plusieurs) :', 'multi': True, 'c': [('Pesanteur : {−m<sub>4</sub>g·z<sub>1</sub> ; 0⃗} en G<sub>4</sub>', True), ('Ressorts : {2k·ΔL·z<sub>1</sub> ; 0⃗}', True), ('Glissière S1→S4 : Z<sub>14</sub> = 0, les 5 autres composantes inconnues', True), ('Sphère-plan S3→S4 en E : {Z<sub>34</sub>·z<sub>1</sub> ; 0⃗}', True), ('Couple moteur C<sub>m</sub>·y<sub>1</sub>', False)]},
  'reso': etapes(['Quatre actions extérieures : pesanteur, deux ressorts, glissière avec le bâti, contact avec le levier en E.', 'Glissière de direction z<sub>1</sub> : pas de résultante selon z<sub>1</sub>.', 'Sphère-plan de normale z<sub>1</sub> : une seule composante, Z<sub>34</sub>.']),
  'copie': '{T<sub>pes→S4</sub>} = {−m<sub>4</sub>g z⃗<sub>1</sub> ; 0⃗}<sub>G4</sub> ; {T<sub>ress→S4</sub>} = {2kΔL z⃗<sub>1</sub> ; 0⃗} ; {T<sub>S1→S4</sub>} = {X<sub>14</sub> L<sub>14</sub> ; Y<sub>14</sub> M<sub>14</sub> ; 0 N<sub>14</sub>}<sub>P,b1</sub> ; {T<sub>S3→S4</sub>} = {Z<sub>34</sub> z⃗<sub>1</sub> ; 0⃗}<sub>E</sub>'},
 {'id': 'D2', 'fig': (D_FIG, 0, 'Figure 12 : porte-lame et ressorts'), 'q': 'Q23', 'titre': 'Raideur minimale en position haute', 'pts': .5,
  'enonce': 'Par le TRS projeté sur z<sub>1</sub> (équilibre en position haute, action du levier négligée), exprimer k en fonction de m<sub>4</sub>, ΔL et g.',
  'qcm': {'q': 'k = ?', 'c': [('m<sub>4</sub>g / (2ΔL)', True), ('m<sub>4</sub>g / ΔL', False), ('2m<sub>4</sub>g / ΔL', False), ('m<sub>4</sub>g·ΔL / 2', False)]},
  'mini_titre': 'équilibre et ressorts', 'mini': '<div id="mD2"></div>',
  'reso': etapes(['TRS sur z<sub>1</sub> : −m<sub>4</sub>g + 2kΔL + 0 + 0 = 0 (glissière : Z<sub>14</sub> = 0 ; levier négligé).', 'k = m<sub>4</sub>g/(2ΔL).']),
  'copie': 'TRS · z⃗<sub>1</sub> : −m<sub>4</sub>g + 2kΔL = 0 ⇒ <span class="encadre">k = m<sub>4</sub>g/(2ΔL)</span>'},
 {'id': 'D3', 'fig': (D_RESS, 1, 'Position haute : ΔL = l1 − l0'), 'q': 'Q24', 'titre': 'Les ressorts assurent-ils l’équilibre ?', 'pts': .5,
  'enonce': 'Avec l<sub>0</sub> = 130 mm, l<sub>1</sub> = 155 mm et m<sub>4</sub> = 4,5 kg, calculer la raideur nécessaire et conclure (k = 1 N/mm).',
  'champs': [('k nécessaire', 0.883, 'N/mm', .02)],
  'qcm': {'q': 'Conclusion :', 'c': [('1 N/mm ≥ 0,88 N/mm : équilibre assuré', True), ('1 N/mm &lt; 1,77 N/mm : équilibre non assuré', False)]},
  'reso': etapes(['ΔL = 155 − 130 = 25 mm = 0,025 m.', 'k = 4,5 × 9,81 / (2 × 0,025) = 883 N/m = 0,88 N/mm.', '1 N/mm &gt; 0,88 N/mm : les ressorts maintiennent S4 en position haute.']),
  'copie': 'k = 4,5 × 9,81/(2 × 25·10⁻³) ≈ 883 N/m = 0,88 N/mm &lt; 1 N/mm ⇒ <span class="encadre">équilibre assuré</span>'},
 {'id': 'D4', 'fig': (D_RESS, 3, 'Position haute, puis position basse'), 'q': 'Q25', 'titre': 'Effort maximal des ressorts F_max', 'pts': .5,
  'enonce': 'Calculer F<sub>max</sub>, effort des deux ressorts en position basse, pour satisfaire Id 1.6.1 (course du porte-lame ≈ 21 mm).',
  'champs': [('F_max', 92, 'N', .02)],
  'reso': etapes(['Position basse : l = l<sub>1</sub> + course = 155 + 21 = 176 mm.', 'ΔL = 176 − 130 = 46 mm.', 'F<sub>max</sub> = 2 × 1 × 46 = 92 N.']),
  'copie': 'F<sub>max</sub> = 2k(l<sub>1</sub> + course − l<sub>0</sub>) = 2 × 1 × (155 + 21 − 130) = <span class="encadre">92 N</span>'},
 {'id': 'D5', 'fig': (D_FIG, 2, 'Annexe J : modèle dynamique'), 'q': 'Q26', 'titre': 'Hypothèses sur les matrices d’inertie', 'pts': .5,
  'enonce': 'Exprimer les hypothèses justifiant la forme des matrices d’inertie de l’arbre à cames et du levier supérieur (Annexe J).',
  'qcm': {'q': 'Hypothèses (plusieurs) :', 'multi': True, 'c': [('(A, y<sub>2</sub>) est axe de révolution de l’arbre à cames', True), ('(D, x<sub>3</sub>, z<sub>3</sub>) est plan de symétrie du levier', True), ('Le levier est un disque mince', False), ('L’arbre à cames a trois plans de symétrie quelconques', False)]},
  'reso': etapes(['Arbre : matrice diagonale avec A<sub>2</sub> deux fois ⇒ révolution autour de y<sub>2</sub>.', 'Levier : seuls les produits liés à y<sub>3</sub> sont nuls ⇒ plan de symétrie (D, x<sub>3</sub>, z<sub>3</sub>).']),
  'copie': 'Arbre à cames : (A, y⃗<sub>2</sub>) axe de révolution. Levier : (D, x⃗<sub>3</sub>, z⃗<sub>3</sub>) plan de symétrie matérielle.'},
 {'id': 'D6', 'fig': (D_FIG, 2, 'Annexe J : modèle dynamique'), 'q': 'Q27 à Q29', 'titre': 'Énergies cinétiques de S2, S3, S4', 'pts': 1.5,
  'enonce': 'Exprimer E<sub>c2/1</sub> (B<sub>2</sub>, α̇), E<sub>c3/1</sub> (B<sub>3</sub>, β̇) et E<sub>c4/1</sub> (m<sub>4</sub>, λ̇).',
  'qcm': {'q': 'Expressions correctes (plusieurs) :', 'multi': True, 'c': [('E<sub>c2/1</sub> = ½B<sub>2</sub>α̇²', True), ('E<sub>c3/1</sub> = ½B<sub>3</sub>β̇²', True), ('E<sub>c4/1</sub> = ½m<sub>4</sub>λ̇²', True), ('E<sub>c3/1</sub> = ½(B<sub>3</sub> + m<sub>3</sub>·DB²)β̇²', False), ('E<sub>c2/1</sub> = ½A<sub>2</sub>α̇²', False)]},
  'reso': etapes(['S2 tourne autour de (A, y<sub>1</sub>) fixe, A centre d’inertie : ½B<sub>2</sub>α̇².', 'S3 tourne autour de (D, y<sub>1</sub>) fixe, D centre d’inertie : ½B<sub>3</sub>β̇².', 'S4 en translation : ½m<sub>4</sub>λ̇².']),
  'copie': '<span class="encadre">E<sub>c2/1</sub> = ½B<sub>2</sub>α̇² ; E<sub>c3/1</sub> = ½B<sub>3</sub>β̇² ; E<sub>c4/1</sub> = ½m<sub>4</sub>λ̇²</span>'},
 {'id': 'D7', 'fig': (D_LIN, 0, 'DR3 : tangente au point pic'), 'q': 'Q30, Q31', 'titre': 'Linéariser : K_λ et K_β', 'pts': 1.5,
  'enonce': 'En linéarisant λ = f(α) (DR3) et β = f(α) (DR4) autour de α<sub>pic</sub> = 65°, déterminer K<sub>λ</sub> (en mm/° puis m/rad) et K<sub>β</sub>.',
  'donnees': ['tangente DR3 : de (35° ; 25 mm) à (100° ; 14 mm)', 'tangente DR4 : de (35° ; 0,2°) à (100° ; 3,4°)'],
  'champs': [('K_λ', -0.17, 'mm/°', .06), ('K_λ', -0.0097, 'm/rad', .06), ('K_β', 0.05, '', .06)],
  'mini_titre': 'tangente au point pic', 'mini': '<div id="mD7"></div>',
  'reso': etapes(['λ̇ = (dλ/dα)·α̇ ; autour du pic, dλ/dα ≈ pente de la tangente = K<sub>λ</sub>.', 'K<sub>λ</sub> = (14 − 25)/(100 − 35) = −0,17 mm/° = −0,17 × 180/π mm/rad ≈ −9,7 mm/rad ≈ −0,01 m/rad.', 'K<sub>β</sub> = (3,4 − 0,2)/(100 − 35) ≈ 0,05 (°/°, donc aussi rad/rad).']),
  'copie': 'λ̇ = (dλ/dα)α̇ ≈ K<sub>λ</sub>α̇ ; tracé de la tangente en α = 65° sur DR3 : <span class="encadre">K<sub>λ</sub> ≈ −0,17 mm/° ≈ −0,01 m/rad</span> ; sur DR4 : <span class="encadre">K<sub>β</sub> ≈ 0,05</span>'},
 {'id': 'D8', 'fig': (D_FIG, 2, 'Chaîne cinématique ramenée au moteur'), 'q': 'Q32, Q33', 'titre': 'Inerties ramenées J₂ et J₃₄', 'pts': 1,
  'enonce': 'Avec α̇ = K<sub>red</sub>·ω<sub>m</sub> (K<sub>red</sub> = 1/40), exprimer J<sub>2</sub> puis J<sub>34</sub> (ensemble S3 + S4).',
  'qcm': {'q': 'Expressions (plusieurs) :', 'multi': True, 'c': [('J<sub>2</sub> = B<sub>2</sub>·K<sub>red</sub>²', True), ('J<sub>34</sub> = (B<sub>3</sub>K<sub>β</sub>² + m<sub>4</sub>K<sub>λ</sub>²)·K<sub>red</sub>²', True), ('J<sub>2</sub> = B<sub>2</sub>/K<sub>red</sub>²', False), ('J<sub>34</sub> = (B<sub>3</sub> + m<sub>4</sub>)·K<sub>red</sub>', False)]},
  'mini_titre': 'inertie ramenée', 'mini': '<div id="mD8"></div>',
  'reso': etapes(['E<sub>c2/1</sub> = ½B<sub>2</sub>(K<sub>red</sub>ω<sub>m</sub>)² ⇒ J<sub>2</sub> = B<sub>2</sub>K<sub>red</sub>².', 'E<sub>c(3+4)/1</sub> = ½(B<sub>3</sub>K<sub>β</sub>² + m<sub>4</sub>K<sub>λ</sub>²)α̇² = ½(B<sub>3</sub>K<sub>β</sub>² + m<sub>4</sub>K<sub>λ</sub>²)K<sub>red</sub>²ω<sub>m</sub>².']),
  'copie': '<span class="encadre">J<sub>2</sub> = B<sub>2</sub>K<sub>red</sub>²</span> ; <span class="encadre">J<sub>34</sub> = (B<sub>3</sub>K<sub>β</sub>² + m<sub>4</sub>K<sub>λ</sub>²)K<sub>red</sub>²</span>'},
 {'id': 'D9', 'fig': (D_FIG, 2, 'Ensemble Σ isolé'), 'q': 'Q34, Q35', 'titre': 'J_MRA et inertie équivalente J_éq', 'pts': 1,
  'enonce': 'Calculer J<sub>MRA</sub> (servomoteur 1,5 kg·cm², J<sub>RA</sub> = 1·10⁻⁴ kg·m²) puis exprimer J<sub>éq</sub> avec J<sub>34i</sub> = 0,75·J<sub>34</sub>.',
  'champs': [('J_MRA', 2.5, 'kg·cm²', .02)],
  'qcm': {'q': 'J<sub>éq</sub> = ?', 'c': [('J<sub>2</sub> + 1,75·J<sub>34</sub> + J<sub>MRA</sub>', True), ('J<sub>2</sub> + J<sub>34</sub> + J<sub>MRA</sub>', False), ('J<sub>2</sub> + 0,75·J<sub>34</sub> + J<sub>MRA</sub>', False), ('(J<sub>2</sub> + J<sub>34</sub>)·K<sub>red</sub>² + J<sub>MRA</sub>', False)]},
  'reso': etapes(['J<sub>RA</sub> = 1·10⁻⁴ kg·m² = 1 kg·cm².', 'J<sub>MRA</sub> = 1,5 + 1 = 2,5 kg·cm² = 2,5·10⁻⁴ kg·m².', 'J<sub>éq</sub> = J<sub>2</sub> + J<sub>34</sub> + J<sub>34i</sub> + J<sub>MRA</sub> = J<sub>2</sub> + 1,75·J<sub>34</sub> + J<sub>MRA</sub>.']),
  'copie': 'J<sub>MRA</sub> = J<sub>M</sub> + J<sub>RA</sub> = 1,5 + 1 = <span class="encadre">2,5 kg·cm²</span> ; <span class="encadre">J<sub>éq</sub> = J<sub>2</sub> + 1,75·J<sub>34</sub> + J<sub>MRA</sub></span>'},
 {'id': 'D10', 'fig': (D_PUISS, 0, 'Sens des mouvements pendant la fermeture'), 'q': 'Q36 à Q38', 'titre': 'Les trois puissances extérieures', 'pts': 1.5,
  'enonce': 'Exprimer les puissances des ressorts (F<sub>max</sub>), de la pesanteur sur S4i et du couple moteur, en fonction de K<sub>λ</sub>, K<sub>red</sub> et ω<sub>m</sub>.',
  'qcm': {'q': 'Expressions correctes avec K<sub>λ</sub> &lt; 0 (plusieurs) :', 'multi': True, 'c': [('P<sub>res</sub> = F<sub>max</sub>·K<sub>λ</sub>·K<sub>red</sub>·ω<sub>m</sub> (négative)', True), ('P<sub>pes</sub> = m<sub>4i</sub>·g·K<sub>λ</sub>·K<sub>red</sub>·ω<sub>m</sub> (négative)', True), ('P<sub>mot</sub> = C<sub>m</sub>·ω<sub>m</sub>', True), ('P<sub>res</sub> = ½F<sub>max</sub>λ̇²', False), ('P<sub>pes</sub> = 0 car le porte-lame inférieur est en translation', False)]},
  'mini_titre': 'signe d’une puissance', 'mini': '<div id="mD10"></div>',
  'reso': etapes(['Ressorts : F<sub>max</sub>z<sub>1</sub> · λ̇z<sub>1</sub> = F<sub>max</sub>K<sub>λ</sub>K<sub>red</sub>ω<sub>m</sub> &lt; 0 (S4 descend contre les ressorts).', 'S4i monte à la vitesse −λ̇z<sub>1</sub> : −m<sub>4i</sub>g z<sub>1</sub> · (−λ̇z<sub>1</sub>) = m<sub>4i</sub>gK<sub>λ</sub>K<sub>red</sub>ω<sub>m</sub> &lt; 0.', 'Moteur : C<sub>m</sub>y<sub>1</sub> · ω<sub>m</sub>y<sub>1</sub> = C<sub>m</sub>ω<sub>m</sub>.', 'Le corrigé officiel écrit ces puissances avec un signe « − » et K<sub>λ</sub> pris positif : même valeur, mêmes conclusions.']),
  'copie': 'P<sub>res→Σ/1</sub> = F<sub>max</sub>·K<sub>λ</sub>·K<sub>red</sub>·ω<sub>m</sub> (&lt; 0, résistante) ; P<sub>pes→Σ/1</sub> = m<sub>4i</sub>g·K<sub>λ</sub>·K<sub>red</sub>·ω<sub>m</sub> (&lt; 0) ; P<sub>mot→Σ/1</sub> = C<sub>m</sub>·ω<sub>m</sub>'},
 {'id': 'D11', 'fig': (D_PUISS, 0, 'Sens des mouvements pendant la fermeture'), 'q': 'Q39', 'titre': 'TEC : expression du couple moteur', 'pts': 1.5,
  'enonce': 'Appliquer le TEC à Σ et exprimer C<sub>m</sub> en fonction de F<sub>max</sub>, m<sub>4i</sub>, g, K<sub>λ</sub>, K<sub>red</sub>, J<sub>éq</sub> et ω̇<sub>m</sub>.',
  'qcm': {'q': 'C<sub>m</sub> = ?', 'c': [('J<sub>éq</sub>ω̇<sub>m</sub> + (F<sub>max</sub> + m<sub>4i</sub>g)·|K<sub>λ</sub>|·K<sub>red</sub>', True), ('J<sub>éq</sub>ω̇<sub>m</sub> − (F<sub>max</sub> + m<sub>4i</sub>g)·|K<sub>λ</sub>|·K<sub>red</sub>', False), ('J<sub>éq</sub>ω<sub>m</sub>² + F<sub>max</sub>K<sub>λ</sub>', False), ('(F<sub>max</sub> + m<sub>4i</sub>g)·|K<sub>λ</sub>|/K<sub>red</sub>', False)]},
  'mini_titre': 'le TEC pas à pas', 'mini': '<div id="mD11"></div>',
  'reso': etapes(['Liaisons parfaites : puissances des liaisons nulles (intérieures et extérieures).', 'TEC : J<sub>éq</sub>ω<sub>m</sub>ω̇<sub>m</sub> = C<sub>m</sub>ω<sub>m</sub> + (F<sub>max</sub> + m<sub>4i</sub>g)K<sub>λ</sub>K<sub>red</sub>ω<sub>m</sub>.', 'On simplifie par ω<sub>m</sub> ≠ 0 : C<sub>m</sub> = J<sub>éq</sub>ω̇<sub>m</sub> − (F<sub>max</sub> + m<sub>4i</sub>g)K<sub>λ</sub>K<sub>red</sub> = J<sub>éq</sub>ω̇<sub>m</sub> + (F<sub>max</sub> + m<sub>4i</sub>g)|K<sub>λ</sub>|K<sub>red</sub>.', 'Contrôle : les actions résistantes augmentent bien C<sub>m</sub>.']),
  'copie': 'TEC à Σ dans R<sub>1</sub> galiléen : dE<sub>cΣ/1</sub>/dt = P<sub>res</sub> + P<sub>pes</sub> + P<sub>mot</sub> (liaisons parfaites)<br><span class="encadre">C<sub>m</sub> = J<sub>éq</sub>·ω̇<sub>m</sub> + (F<sub>max</sub> + m<sub>4i</sub>g)·|K<sub>λ</sub>|·K<sub>red</sub></span>'},
 {'id': 'D12', 'fig': (D_FIG, 1, 'Figure 13 : profil de vitesse'), 'q': 'Q40', 'titre': 'Accélération angulaire à la position pic', 'pts': .5,
  'enonce': 'Profil : accélération uniforme de 0 à 0,1 s jusqu’à ω<sub>mot</sub> = 4000 tr/min. Calculer ω̇<sub>m</sub> à la position pic.',
  'champs': [('ω̇_m', 4189, 'rad/s²', .03)],
  'mini_titre': 'lire un profil trapézoïdal', 'mini': '<div id="mD12"></div>',
  'reso': etapes(['ω<sub>mot</sub> = 4000 × 2π/60 ≈ 418,9 rad/s.', 'ω̇<sub>m</sub> = 418,9/0,1 ≈ 4,2·10³ rad/s².']),
  'copie': 'ω̇<sub>m</sub> = ω<sub>mot</sub>/0,1 = 4000 × 2π/(60 × 0,1) ≈ <span class="encadre">4,2·10³ rad·s⁻²</span>'},
 {'id': 'D13', 'fig': (D_FIG, 1, 'Figure 13 : profil de vitesse'), 'q': 'Q41', 'titre': 'Couple moteur et validation du servomoteur', 'pts': 1,
  'enonce': 'Calculer C<sub>m</sub> (J<sub>éq</sub> = 2,6·10⁻⁴ kg·m², F<sub>max</sub> = 100 N, m<sub>4i</sub> = 1,2 kg, |K<sub>λ</sub>| = 0,01 m/rad, K<sub>red</sub> = 1/40) et conclure avec l’Annexe K.',
  'champs': [('C_m', 1.117, 'N·m', .04)],
  'qcm': {'q': 'Conclusion :', 'c': [('C<sub>m</sub> ≈ 1,1 N·m &lt; 2,9 N·m (couple nominal) : servomoteur apte', True), ('C<sub>m</sub> &gt; 2,9 N·m : servomoteur sous-dimensionné', False), ('On compare à la puissance 910 W uniquement', False)]},
  'reso': etapes(['Terme d’inertie : 2,6·10⁻⁴ × 4189 ≈ 1,09 N·m.', 'Terme d’efforts : (100 + 1,2 × 9,81) × 0,01 / 40 ≈ 0,028 N·m.', 'C<sub>m</sub> ≈ 1,1 N·m &lt; 2,9 N·m : le servomoteur convient.']),
  'copie': 'C<sub>m</sub> = 2,6·10⁻⁴ × 4,2·10³ + (100 + 11,8) × 0,01 × 1/40 ≈ <span class="encadre">1,1 N·m &lt; 2,9 N·m</span> ⇒ servomoteur apte.'},
 {'id': 'D14', 'fig': (D_PROFIL, 2, 'Angle parcouru = aire sous ω(t)'), 'q': 'Q42', 'titre': 'Nouvelle durée à vitesse constante et gain de cadence', 'pts': 1,
  'enonce': 'On divise par deux les temps d’accélération et de décélération (0,05 s), ω<sub>mot</sub> inchangée. Calculer d<sub>c</sub> pour garder le même angle, puis le nouveau temps entre deux coupes.',
  'champs': [('d_c', 0.45, 's', .02), ('nouveau temps entre deux coupes', 2.1, 's', .01), ('augmentation de cadence', 4.8, '%', .1)],
  'reso': etapes(['Angle = aire : ancien profil 0,05 + 0,4 + 0,05 = 0,5 s × ω<sub>mot</sub>.', 'Nouveau : 0,025 + d<sub>c</sub> + 0,025 = 0,5 ⇒ d<sub>c</sub> = 0,45 s.', 'Fermeture : 0,55 s au lieu de 0,6 s ; ouverture idem : −0,1 s par cycle ⇒ 2,1 s.', 'Cadence : 2,2/2,1 = 1,048 ⇒ environ +5 %.']),
  'copie': 'Aires égales : 0,5·ω<sub>mot</sub> = (d<sub>c</sub> + 0,05)·ω<sub>mot</sub> ⇒ <span class="encadre">d<sub>c</sub> = 0,45 s</span> ; 2,2 − 2 × 0,05 = 2,1 s ⇒ <span class="encadre">+5 % environ</span>'},
 {'id': 'D15', 'fig': (D_PROFIL, 3, 'Rampes divisées par deux'), 'q': 'Q43', 'titre': 'Le moteur suit-il la nouvelle cadence ?', 'pts': 1,
  'enonce': 'Calculer la nouvelle accélération et le nouveau couple (K<sub>β</sub>, K<sub>λ</sub> inchangés) et conclure.',
  'champs': [('ω̇_m', 8378, 'rad/s²', .03), ('C_m', 2.206, 'N·m', .04)],
  'qcm': {'q': 'Conclusion :', 'c': [('2,2 N·m &lt; 2,9 N·m : le moteur convient encore', True), ('2,2 N·m &gt; 1,1 N·m : le moteur ne convient plus', False), ('Il faut comparer à la vitesse maxi 6400 tr/min seulement', False)]},
  'reso': etapes(['ω̇<sub>m</sub> = 418,9/0,05 ≈ 8,4·10³ rad/s².', 'C<sub>m</sub> = 2,6·10⁻⁴ × 8378 + 0,028 ≈ 2,2 N·m.', '2,2 N·m &lt; 2,9 N·m : apte, mais la marge se réduit (76 % du nominal).']),
  'copie': 'ω̇<sub>m</sub> = ω<sub>mot</sub>/0,05 ≈ 8,4·10³ rad·s⁻² ; C<sub>m</sub> ≈ 2,2 N·m <span class="encadre">&lt; 2,9 N·m : moteur apte</span>'},
]

TP = {'titre': 'TP — Partie 5, question par question', 'sous': 'Ressorts, énergies, linéarisation, inertie équivalente, TEC et cadence : les 22 questions, regroupées en 15 missions.',
      'intro': note('info', 'partie la plus longue (22 questions, environ 1 h 30). Les questions Q27 à Q38 sont courtes et très guidées : ne les saute pas.'),
      'missions': MISSIONS, 'anims': {'mD2': D_RESS, 'mD7': D_LIN, 'mD8': D_JEQ, 'mD10': D_PUISS, 'mD11': D_PUISS, 'mD12': D_PROFIL}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-d';
 const MOT=[{n:'Servo A',Cn:0.68,J:0.32},{n:'Servo B',Cn:1.5,J:0.9},{n:'Servo C (sujet)',Cn:2.9,J:1.5},{n:'Servo D',Cn:5.3,J:2.6},{n:'Servo E',Cn:8.5,J:3.8}];
 const CAS=[{t:.1,F:100,txt:'Cadence actuelle'},{t:.05,F:100,txt:'Cadence +5 %'},{t:.05,F:400,txt:'Ressorts 4 fois plus raides'},{t:.035,F:100,txt:'Rampes de 35 ms'},{t:.025,F:100,txt:'Rampes de 25 ms'}];
 function Cm(m,k){ const Jeq=(2.6-1.5)*1e-4+m.J*1e-4; const w=4000*2*Math.PI/60/k.t; return Jeq*w+(k.F+1.2*9.81)*0.01/40; }
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie 5</span><h2>Le bon servomoteur</h2><p>Cinq cahiers des charges. Catalogue fictif, sauf le servo C (celui du sujet). Choisis le plus petit servomoteur dont le couple nominal couvre le couple calculé par le TEC. Attention : un moteur plus gros ajoute sa propre inertie.</p><p><b>Record : ${K.get(cle,0)} / 500</b></p><button class="btn p" id="go">Choisir</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 function tour(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i]; const ok=MOT.findIndex(m=>Cm(m,k)<=m.Cn);
  el.innerHTML=`<div class="hud"><div class="k"><small>Cas</small>${i+1} / ${CAS.length}</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto"><small>Situation</small>${k.txt}</div></div>
  <div class="cols"><div class="carte"><h4>Rampe</h4><p><b>${String(k.t*1000)} ms</b> jusqu’à 4000 tr/min</p></div><div class="carte"><h4>Ressorts</h4><p><b>F<sub>max</sub> = ${k.F} N</b></p></div><div class="carte"><h4>Inertie hors moteur</h4><p><b>1,1 kg·cm²</b> ramenée</p></div></div>
  <div class="qcm" style="grid-template-columns:repeat(5,minmax(0,1fr))">${MOT.map((m,j)=>`<button data-j="${j}"><b>${m.n}</b><br>C<sub>n</sub> = ${String(m.Cn).replace('.',',')} N·m<br>J = ${String(m.J).replace('.',',')} kg·cm²</button>`).join('')}</div><div class="retour"></div>`;
  el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>{ const j=+b.dataset.j, m=MOT[j], c=Cm(m,k); const bon=j===ok; const g=bon?100:(c<=m.Cn?40:0);
   el.querySelectorAll('.qcm button').forEach(z=>{ z.disabled=true; if(+z.dataset.j===ok) z.classList.add('bon'); }); if(!bon) b.classList.add('faux');
   const r=el.querySelector('.retour'); r.className='retour '+(bon?'ok':'ko'); r.innerHTML=`Avec ${m.n} : C<sub>m</sub> ≈ ${c.toFixed(2).replace('.',',')} N·m pour ${String(m.Cn).replace('.',',')} N·m disponibles. ${ok<0?'Aucun moteur ne convient.':'Meilleur choix : '+MOT[ok].n+'.'} +${g}`;
   setTimeout(()=>tour(i+1,sc+g),3800); }); }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} / 500</div><p>100 pour le bon choix, 40 pour un moteur surdimensionné. Record : ${b}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 accueil(); })();
K.jeu.duel('jeu2',{cle:'jeu-d2',titre:'TEC express',sous:'Duel express',temps:9,n:12,regle:'Énergies, puissances, unités : réponds vite et juste.',Q:[
 {q:'E_c d’un solide en translation :',c:['½ m v²','½ J ω²','m v','½ m v'],r:0},
 {q:'1 kg·cm² en kg·m² :',c:['10⁻⁴','10⁻²','10⁻⁶','10²'],r:0},
 {q:'K_red = 1/40 : une inertie aval est divisée par…',c:['1600','40','80','6,3'],r:0},
 {q:'4000 tr/min en rad/s :',c:['≈ 419','≈ 67','≈ 4000','≈ 24 000'],r:0},
 {q:'Une puissance résistante est :',c:['négative','positive','nulle','un vecteur'],r:0},
 {q:'Liaisons parfaites ⇒ puissance des liaisons :',c:['nulle','maximale','égale à C_m ω_m','négative'],r:0},
 {q:'K_λ en m/rad pour −0,17 mm/° :',c:['≈ −0,01','≈ −0,17','≈ −10','≈ −0,003'],r:0},
 {q:'k pour m = 4,5 kg, ΔL = 25 mm, deux ressorts :',c:['0,88 N/mm','1,77 N/mm','0,44 N/mm','8,8 N/mm'],r:0},
 {q:'Aire sous ω(t) :',c:['angle parcouru','accélération','couple','puissance'],r:0},
 {q:'Rampes divisées par 2 : ω̇ est…',c:['multipliée par 2','divisée par 2','inchangée','multipliée par 4'],r:0},
 {q:'Couple nominal du servomoteur :',c:['2,9 N·m','1,1 N·m','910 N·m','6,4 N·m'],r:0},
 {q:'Le TEC s’écrit :',c:['dE_c/dt = ΣP','E_c = ΣP','ΣF = m a','dE_c/dt = 0'],r:0}]});
'''
JEU = {'titre': 'Le bon servomoteur', 'sous': 'Cinq cahiers des charges, un catalogue de servomoteurs : applique le TEC pour choisir juste. Puis un duel express.', 'chips': ['5 cas', 'Catalogue', 'Duel bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : TEC express</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie 5', 'sous': '12 questions, note sur 20.', 'texte': 'Ressorts, énergies cinétiques, inertie équivalente, TEC et cadence. Tolérance de 3 à 5 % sur les valeurs.', 'duree': 1500, 'chips': ['25 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'Q23',q:'k = ?',c:['m4 g / (2ΔL)','m4 g / ΔL','2 m4 g ΔL','m4 g ΔL'],r:0},
 {tag:'Q24',type:'num',q:'Raideur nécessaire (N/mm) ?',r:0.883,rs:'0,88',u:'N/mm',tol:.03},
 {tag:'Q25',type:'num',q:'F_max (N) ?',r:92,rs:'92',u:'N',tol:.02},
 {tag:'Q27',q:'E_c de l’arbre à cames :',c:['½ B2 α̇²','½ A2 α̇²','B2 α̇','½ m2 α̇²'],r:0},
 {tag:'Q30',q:'Signe de K_λ :',c:['négatif','positif','nul','dépend de β'],r:0},
 {tag:'Q32',q:'J2 = ?',c:['B2 Kred²','B2 / Kred²','B2 Kred','B2'],r:0},
 {tag:'Q34',type:'num',q:'J_MRA (kg·cm²) ?',r:2.5,rs:'2,5',u:'kg·cm²',tol:.02},
 {tag:'Q36',q:'Puissance des ressorts pendant la fermeture :',c:['résistante (négative)','motrice (positive)','nulle','égale à F_max'],r:0},
 {tag:'Q40',type:'num',q:'ω̇_m à la position pic (rad/s²) ?',r:4189,rs:'4,2·10³',u:'rad/s²',tol:.03},
 {tag:'Q41',type:'num',q:'C_m (N·m) ?',r:1.117,rs:'1,1',u:'N·m',tol:.05},
 {tag:'Q42',type:'num',q:'d_c (s) ?',r:0.45,rs:'0,45',u:'s',tol:.02},
 {tag:'Q43',type:'num',q:'Nouveau C_m (N·m) ?',r:2.206,rs:'2,2',u:'N·m',tol:.05}]'''}

S = {'court': 'Partie 5', 'titre': 'Partie 5 — Couple du servomoteur : ressorts, énergies et TEC', 'couleurs': ('#2563eb', '#1e3a8a', '#dbeafe'),
 'sous': 'Ressorts de rappel, énergies cinétiques, linéarisation, inertie équivalente, puissances, TEC et augmentation de cadence : questions 22 à 43.',
 'chips': ['<b>22</b> questions', 'Traitée par <b>85 %</b> des candidats', '5 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
