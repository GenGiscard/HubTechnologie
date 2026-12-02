# Partie 1 — Tolérances dimensionnelles et ajustements
from gen import note, fbloc, etapes, prof, corrige

A_PROD = r'''{W:960,H:540,phases:[
 {t:"Une machine fabrique des axes de Ø20 mm. Aucune pièce ne sort exactement à 20,000 mm.",d:5},
 {t:"On mesure chaque axe : 20,03 ; 19,97 ; 20,08… les valeurs varient un peu.",d:6},
 {t:"On fixe des limites acceptables : de 19,9 à 20,1 mm. C’est la tolérance.",d:5},
 {t:"Entre les limites : pièce bonne. En dehors : pièce refusée.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  const V=[20.03,19.97,20.08,19.94,20.12,20.01,19.99,20.06,19.86,20.04,19.92,20.15,20.00,19.96,20.09,20.02,19.98,20.05];
  // tapis et axes produits
  c.fillStyle=LIA.lin(c,0,250,0,280,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(30,262,420,18); for(let x=30;x<450;x+=24){ const xx=x+((T*40)%24); c.fillStyle='#64748b'; c.fillRect(xx,264,3,14); }
  c.fillStyle=LIA.lin(c,30,0,110,0,[[0,'#334155'],[1,'#64748b']]); D.boite(c,30,150,90,112,12); c.fill(); N.t(c,'machine',75,206,{s:13,c:'#fff'});
  for(let i=0;i<4;i++){ const x=130+((T*40+i*80)%320); if(x>390) continue; N.arbre(c,x,248,56,10,'#94a3b8'); const k=Math.floor((T*40+i*80)/320)*4+i; N.t(c,ph>=1?V[k%V.length].toFixed(2).replace('.',','):'Ø20 ?',x+28,224,{s:13,c:'#334155'}); }
  // axe de mesure
  const X=v=>520+(v-19.8)*1000, y=330; c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.moveTo(500,y); c.lineTo(930,y); c.stroke();
  for(let v=19.8;v<=20.201;v+=.05){ const x=X(v), maj=Math.abs((v*10)-Math.round(v*10))<.01; c.beginPath(); c.moveTo(x,y); c.lineTo(x,y+(maj?12:6)); c.stroke(); if(maj) N.t(c,v.toFixed(1).replace('.',','),x,y+26,{s:13,c:'#334155'}); }
  N.t(c,'diamètre mesuré (mm)',715,y+52,{s:13,c:'#64748b'});
  if(ph>=2){ const e=K.ease(Math.min(1,p*2)); c.fillStyle=`rgba(22,163,74,${.16*e})`; c.fillRect(X(19.9),150,X(20.1)-X(19.9),y-150); c.strokeStyle='#16a34a'; c.lineWidth=2.5; c.setLineDash([7,5]); [19.9,20.1].forEach(v=>{ c.beginPath(); c.moveTo(X(v),140); c.lineTo(X(v),y); c.stroke(); }); c.setLineDash([]); N.t(c,'Cmin = 19,9',X(19.9),128,{s:14,c:'#166534',w:800}); N.t(c,'Cmax = 20,1',X(20.1),128,{s:14,c:'#166534',w:800}); }
  if(ph>=1){ const n=ph===1?Math.min(V.length,Math.floor(p*V.length*1.1)):V.length; const cnt={};
   for(let i=0;i<n;i++){ const v=V[i], k=Math.round(v*100); cnt[k]=(cnt[k]||0)+1; const ok=v>=19.9&&v<=20.1; c.fillStyle=ph>=3?(ok?'#16a34a':'#dc2626'):'#2563eb'; c.beginPath(); c.arc(X(v),y-12-(cnt[k]-1)*20,8,0,7); c.fill(); } }
  if(ph===3){ D.carte(c,560,40,150,52,'#16a34a',{f:'#f0fdf4'}); N.t(c,'bonnes : '+V.filter(v=>v>=19.9&&v<=20.1).length,635,66,{s:16,c:'#166534',w:900}); D.carte(c,740,40,150,52,'#dc2626',{f:'#fef2f2'}); N.t(c,'refusées : '+V.filter(v=>v<19.9||v>20.1).length,815,66,{s:16,c:'#991b1b',w:900}); }
 }}'''

A_COTE = r'''{W:960,H:540,phases:[
 {t:"Sur le dessin, la cote Ø20 ±0,1 donne la dimension visée et l’écart permis.",d:5},
 {t:"Cote nominale : 20 mm. C’est la valeur de référence.",d:4.5},
 {t:"Cote maxi : 20 + 0,1 = 20,1 mm. Cote mini : 20 − 0,1 = 19,9 mm.",d:6},
 {t:"Intervalle de tolérance : IT = Cmax − Cmin = 0,2 mm.",d:5},
 {t:"Autre écriture : 20 avec +0,2 et 0. Alors Cmax = 20,2 et Cmin = 20.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  N.arbre(c,90,290,300,56,'#cbd5e1');
  if(ph<4) N.coteTolV(c,234,346,60,90,'Ø20','±0,1',null); else N.coteTolV(c,234,346,60,90,'Ø20','+0,2','0');
  const k=900, y0=300, Y=v=>y0-(v-20)*k, x=640;
  c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.moveTo(x-90,y0); c.lineTo(x+170,y0); c.stroke(); N.t(c,'20 (nominale)',x-96,y0,{s:14,a:'right',c:'#334155'});
  const hi=ph<4?.1:.2, lo=ph<4?-.1:0;
  if(ph>=2){ const ya=Y(20+hi), yb=Y(20+lo); c.fillStyle='rgba(37,99,235,.16)'; c.fillRect(x,ya,90,yb-ya); c.strokeStyle='#2563eb'; c.lineWidth=2.5; c.strokeRect(x,ya,90,yb-ya);
   N.t(c,'Cmax = '+(20+hi).toFixed(1).replace('.',','),x-12,ya,{s:15,a:'right',c:'#1d4ed8',w:800}); N.t(c,'Cmin = '+(20+lo).toFixed(lo?1:0).replace('.',','),x-12,yb+(lo?0:20),{s:15,a:'right',c:'#1d4ed8',w:800}); }
  if(ph>=3){ const ya=Y(20+hi), yb=Y(20+lo); N.dbl(c,x+130,ya,yb,'#dc2626','IT = '+(hi-lo).toFixed(1).replace('.',','),{dx:46}); }
  if(ph===1) D.pastille(c,'cote nominale',x+40,y0-30,'#0f172a',{s:14});
 }}'''

A_CAL = r'''{W:960,H:540,phases:[
 {t:"À l’atelier, on contrôle avec un calibre : un côté ENTRE (Cmax), un côté N’ENTRE PAS (Cmin).",d:5.5},
 {t:"Pièce de 20,00 : elle entre côté ENTRE et bloque côté N’ENTRE PAS. Pièce bonne.",d:6},
 {t:"Pièce de 20,15 : elle n’entre même pas côté ENTRE. Trop grosse : refusée.",d:6},
 {t:"Pièce de 19,85 : elle passe des deux côtés. Trop petite : refusée.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const W=d=>110+(d-20)*200;
  const slots=[[300,20.1,'ENTRE','20,1'],[660,19.9,'N’ENTRE PAS','19,9']], top=250, bot=420;
  c.fillStyle=LIA.lin(c,0,top,0,bot,[[0,'#e2e8f0'],[1,'#94a3b8']]); c.beginPath(); c.moveTo(120,top); slots.forEach(([x,d])=>{ const w=W(d); c.lineTo(x-w/2,top); c.lineTo(x-w/2,bot-40); c.lineTo(x+w/2,bot-40); c.lineTo(x+w/2,top); }); c.lineTo(840,top); c.lineTo(840,bot); c.lineTo(120,bot); c.closePath(); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.2; c.stroke();
  slots.forEach(([x,d,n,v])=>{ N.t(c,n,x,bot+26,{s:16,c:x<500?'#166534':'#991b1b',w:900}); N.t(c,v+' mm',x,bot+48,{s:14,c:'#475569'}); });
  N.t(c,'écarts très exagérés sur le dessin',480,505,{s:12,c:'#94a3b8'});
  if(ph===0) return;
  const d=[0,20.0,20.15,19.85][ph], r=W(d)/2, col=ph===1?'#2563eb':'#ea580c', u=Math.min(1,p*1.35), seg=u<.5?0:1, q=seg===0?u*2:(u-.5)*2, X=slots[seg][0], w=W(slots[seg][1]);
  const passe=2*r<=w+.01, yStop=passe?bot-40-r:top-r+2, y=120+(yStop-120)*K.ease(Math.min(1,q*1.3));
  for(let s=0;s<seg;s++){ const ws=W(slots[s][1]), ps=2*r<=ws+.01; const yy=ps?bot-40-r:top-r+2; c.globalAlpha=.35; c.fillStyle=col; c.beginPath(); c.arc(slots[s][0],yy,r,0,7); c.fill(); c.globalAlpha=1; N.t(c,ps?'passe':'bloque',slots[s][0],(ps?top:yy-r)-18,{s:14,c:ps?'#166534':'#991b1b',w:800}); }
  const g=c.createRadialGradient(X-r*.3,y-r*.3,r*.1,X,y,r); g.addColorStop(0,'#fff'); g.addColorStop(1,col); c.fillStyle=g; c.beginPath(); c.arc(X,y,r,0,7); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.5; c.stroke(); N.t(c,String(d.toFixed(2)).replace('.',','),X,y,{s:15,c:'#0f172a',w:900});
  if(q>.8) N.t(c,passe?'passe':'bloque',X,(passe?top:y-r)-18,{s:14,c:passe?'#166534':'#991b1b',w:800});
  if(u>=1){ const ok=ph===1; D.carte(c,380,40,200,56,ok?'#16a34a':'#dc2626',{f:ok?'#f0fdf4':'#fef2f2',actif:true}); N.t(c,ok?'pièce bonne':'pièce refusée',480,68,{s:20,c:ok?'#166534':'#991b1b',w:900}); }
 }}'''

A_JEU = r'''{W:960,H:540,phases:[
 {t:"Un arbre doit entrer dans un alésage, c’est-à-dire un trou cylindrique.",d:4.5},
 {t:"Arbre plus petit que l’alésage : il reste un JEU. L’arbre glisse et tourne.",d:6},
 {t:"Arbre plus gros que l’alésage : c’est un SERRAGE. Il faut forcer avec une presse.",d:6.5},
 {t:"Jeu = alésage − arbre. Résultat positif : jeu. Résultat négatif : serrage.",d:6}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const y=250, R=70;
  N.alesage(c,470,y,280,R,56,'#2563eb'); N.t(c,'alésage',610,y-R-74,{s:15,c:'#1d4ed8',w:800});
  if(ph===0){ N.arbre(c,120,y,260,R-6,'#f59e0b'); N.t(c,'arbre',250,y+R+22,{s:15,c:'#b45309',w:800}); }
  if(ph===1){ const r=R-14, x=120+300*K.ease(Math.min(1,p*1.6)); N.arbre(c,x,y,260,r,'#f59e0b'); if(p>.6){ c.strokeStyle='#ffffff'; c.lineWidth=3; for(let j=0;j<3;j++){ const a=T*4+j*2.1, yy=y+r*Math.sin(a)*.9; if(Math.cos(a)>0){ c.beginPath(); c.moveTo(x+4,yy); c.lineTo(x+256,yy); c.stroke(); } } }
   N.dbl(c,800,y-R,y-r,'#16a34a',''); D.pastille(c,'jeu',846,y-R+7,'#16a34a',{s:14}); }
  if(ph===2){ const r=R+6, x=120+Math.max(0,(p-.35))*1.6*190; N.arbre(c,Math.min(x,330),y,260,r,'#f59e0b'); const pousse=p>.35;
   D.fl(c,60,y,110,y,'#dc2626',5,18); D.pastille(c,pousse?'presse':'à la main : impossible',90,y-r-30,'#dc2626',{s:13}); if(Math.min(x,330)+260>470){ c.strokeStyle='#dc2626'; c.lineWidth=4; [y-R,y+R].forEach(yy=>{ c.beginPath(); c.moveTo(470,yy); c.lineTo(Math.min(x,330)+260,yy); c.stroke(); }); D.pastille(c,'serrage',846,y-R-14,'#dc2626',{s:14}); } }
  if(ph===3){ N.arbre(c,120,y,260,R-14,'#f59e0b'); D.carte(c,90,400,370,90,'#16a34a',{f:'#f0fdf4'}); N.t(c,'A − a > 0 : jeu',275,430,{s:20,c:'#166534',w:900,serif:true}); N.t(c,'l’arbre est libre',275,462,{s:14,c:'#166534'}); D.carte(c,500,400,370,90,'#dc2626',{f:'#fef2f2'}); N.t(c,'A − a < 0 : serrage',685,430,{s:20,c:'#991b1b',w:900,serif:true}); N.t(c,'l’arbre est bloqué',685,462,{s:14,c:'#991b1b'}); }
 }}'''

A_AJ = r'''{W:960,H:540,phases:[
 {t:"Pour les pièces qui s’emboîtent, la norme définit des ajustements comme Ø25 H7/g6.",d:5},
 {t:"MAJUSCULE = alésage. minuscule = arbre. Le chiffre est la qualité : plus il est petit, plus c’est précis.",d:7},
 {t:"H : la zone de l’alésage démarre sur la ligne zéro. On parle d’alésage normal.",d:6},
 {t:"g6 : la zone de l’arbre est sous celle de l’alésage. Toujours du jeu.",d:5.5},
 {t:"k6 : les zones se chevauchent. Jeu ou serrage : ajustement incertain.",d:5.5},
 {t:"p6 : la zone de l’arbre est au-dessus. Toujours du serrage.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  if(ph<=1){ N.t(c,'Ø25 H7 / g6',480,200,{s:64,w:900,serif:true}); if(ph===1){ D.fl(c,410,300,452,238,'#2563eb',2.5,12); D.pastille(c,'H7 : l’alésage',380,320,'#2563eb',{s:15}); D.fl(c,560,300,583,238,'#ea580c',2.5,12); D.pastille(c,'g6 : l’arbre',590,320,'#ea580c',{s:15}); D.fl(c,480,130,482,166,'#334155',2,11); D.pastille(c,'7 et 6 : qualités (précision)',480,112,'#334155',{s:14}); } return; }
  const Z=[{lab:'H7',lo:0,hi:21,col:'#2563eb'}], A={3:{lab:'g6',lo:-20,hi:-7,col:'#ea580c'},4:{lab:'k6',lo:2,hi:15,col:'#ea580c'},5:{lab:'p6',lo:22,hi:35,col:'#ea580c'}}[ph];
  if(A) Z.push(A); N.zones(c,330,330,5,Z,{w:110,g:60});
  N.t(c,'écarts en µm (Ø25)',150,120,{s:13,c:'#64748b'});
  if(ph===2) D.pastille(c,'écart inférieur = 0',385,370,'#2563eb',{s:14});
  const fam={3:['avec jeu','#16a34a'],4:['incertain','#d97706'],5:['avec serrage','#dc2626']}[ph];
  if(fam){ D.carte(c,690,190,230,70,fam[1],{f:'#fff',actif:true}); N.t(c,'ajustement '+fam[0],805,225,{s:17,c:fam[1],w:900}); }
 }}'''

A_JM = r'''{W:960,H:540,phases:[
 {t:"Ø25 H7/g6 : l’alésage va de 25,000 à 25,021 mm ; l’arbre de 24,980 à 24,993 mm.",d:6},
 {t:"Jeu maxi : plus grand alésage avec plus petit arbre. Jmax = 21 − (−20) = 41 µm.",d:7},
 {t:"Jeu mini : plus petit alésage avec plus gros arbre. Jmin = 0 − (−7) = 7 µm.",d:7},
 {t:"Les deux jeux sont positifs : l’ajustement H7/g6 est bien un ajustement avec jeu.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9'); const k=6, y0=270;
  N.zones(c,250,y0,k,[{lab:'H7 alésage',lo:0,hi:21,col:'#2563eb'},{lab:'g6 arbre',lo:-20,hi:-7,col:'#ea580c'}],{w:120,g:80});
  if(ph>=1){ c.setLineDash([5,4]); c.strokeStyle='#7c3aed'; c.lineWidth=1.5; c.beginPath(); c.moveTo(370,y0-21*k); c.lineTo(640,y0-21*k); c.moveTo(570,y0+20*k); c.lineTo(640,y0+20*k); c.stroke(); c.setLineDash([]); N.dbl(c,640,y0-21*k,y0+20*k,'#7c3aed','Jmax = 41 µm',{dx:70}); }
  if(ph>=2){ c.setLineDash([5,4]); c.strokeStyle='#16a34a'; c.lineWidth=1.5; c.beginPath(); c.moveTo(370,y0); c.lineTo(800,y0); c.moveTo(570,y0+7*k); c.lineTo(800,y0+7*k); c.stroke(); c.setLineDash([]); N.dbl(c,800,y0,y0+7*k,'#16a34a','Jmin = 7 µm',{dx:64,dy:-26}); }
  if(ph===3){ D.carte(c,220,440,520,60,'#16a34a',{f:'#f0fdf4',actif:true}); N.t(c,'Jmin > 0 : il y a toujours du jeu',480,470,{s:18,c:'#166534',w:900}); }
 }}'''

A_CHAINE = r'''{W:960,H:540,phases:[
 {t:"Condition fonctionnelle : le jeu J entre la bague et le flasque doit rester positif.",d:5.5},
 {t:"On part d’une extrémité de J et on suit les surfaces en contact : la chaîne de cotes.",d:6},
 {t:"J = A − B. Jmax = Amax − Bmin ; Jmin = Amin − Bmax.",d:6.5}],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f1f5f9');
  N.hach(c,150,160,60,240,'#2563eb'); N.hach(c,150,360,560,40,'#2563eb'); N.hach(c,650,160,60,200,'#2563eb'); N.t(c,'bâti',430,420,{s:14,c:'#1d4ed8',w:800});
  N.hach(c,210,230,400,130,'#ea580c'); N.t(c,'bague',410,295,{s:15,c:'#9a3412',w:800});
  const yJ=200; c.strokeStyle='#dc2626'; c.lineWidth=1; c.beginPath(); c.moveTo(610,230); c.lineTo(610,186); c.moveTo(650,160); c.lineTo(650,186); c.stroke();
  D.fl(c,610,yJ-10,650,yJ-10,'#dc2626',2.8,10); N.t(c,'J',630,yJ-28,{s:20,c:'#dc2626',w:900,serif:true});
  if(ph>=1){ const yA=470, yB=130; c.strokeStyle='#64748b'; c.lineWidth=1; c.beginPath(); c.moveTo(210,360); c.lineTo(210,yA+6); c.moveTo(650,360); c.lineTo(650,yA+6); c.moveTo(210,230); c.lineTo(210,yB-6); c.moveTo(610,230); c.lineTo(610,yB-6); c.stroke();
   D.fl(c,210,yA,650,yA,'#16a34a',2.8,13); N.t(c,'A',430,yA+20,{s:20,c:'#166534',w:900,serif:true});
   D.fl(c,610,yB,210,yB,'#7c3aed',2.8,13); N.t(c,'B',410,yB-18,{s:20,c:'#6d28d9',w:900,serif:true}); }
  if(ph===2){ D.carte(c,730,160,210,120,'#0f172a',{f:'#fff',actif:true}); N.t(c,'J = A − B',835,192,{s:20,serif:true,w:900}); N.t(c,'Jmax = Amax − Bmin',835,224,{s:15,serif:true}); N.t(c,'Jmin = Amin − Bmax',835,252,{s:15,serif:true}); }
 }}'''

TAB_AJ = '''<table class="t"><tr><th>Ajustement</th><th>Type</th><th>Fonctionnement</th><th>Exemple</th></tr>
<tr><td><b>H8/f7</b></td><td>avec jeu</td><td>tourne librement</td><td>roue folle sur son axe</td></tr>
<tr><td><b>H7/g6</b></td><td>avec jeu</td><td>glisse avec précision</td><td>piston de vérin</td></tr>
<tr><td><b>H7/h6</b></td><td>jeu très faible</td><td>glissant juste, se monte à la main</td><td>centrage de deux pièces</td></tr>
<tr><td><b>H7/k6</b></td><td>incertain</td><td>se monte au maillet</td><td>bague de roulement sur un arbre</td></tr>
<tr><td><b>H7/p6</b></td><td>avec serrage</td><td>se monte à la presse</td><td>pignon emmanché sans clavette</td></tr></table>'''

P_ISO = prof('''<p>Notations ISO 286 : <b>ES, EI</b> écarts supérieur et inférieur de l’alésage, <b>es, ei</b> pour l’arbre. IT = ES − EI = es − ei. La lettre fixe la position de la zone, le chiffre fixe sa largeur (qualité IT).</p>
<table class="t"><tr><th>Qualité, Ø 18 à 30 mm</th><th>IT5</th><th>IT6</th><th>IT7</th><th>IT8</th><th>IT9</th><th>IT11</th></tr><tr><td>IT (µm)</td><td>9</td><td>13</td><td>21</td><td>33</td><td>52</td><td>130</td></tr></table>
<p>Usage : IT5–IT7 ajustements précis (rectifié), IT8–IT9 tournage soigné, IT11 et plus tolérances générales (ISO 2768).</p>''', 'Vocabulaire ISO et qualités IT')

P_AJ = prof('''<table class="t"><tr><th>Ø 18 à 30 mm</th><th>H7</th><th>H8</th><th>f7</th><th>g6</th><th>h6</th><th>k6</th><th>m6</th><th>p6</th><th>s6</th></tr>
<tr><td>écart sup. (µm)</td><td>+21</td><td>+33</td><td>−20</td><td>−7</td><td>0</td><td>+15</td><td>+21</td><td>+35</td><td>+48</td></tr>
<tr><td>écart inf. (µm)</td><td>0</td><td>0</td><td>−41</td><td>−20</td><td>−13</td><td>+2</td><td>+8</td><td>+22</td><td>+35</td></tr></table>
<p><b>Alésage normal (H)</b> : on usine l’alésage en H et on choisit la lettre de l’arbre ; c’est le système le plus courant car un alésage précis coûte plus cher qu’un arbre. <b>Arbre normal (h)</b> : utilisé avec des arbres étirés calibrés ou des goupilles.</p>
<p><b>Roulements</b> : la bague tournante par rapport à la charge est montée serrée (arbre k6 ou m6), l’autre avec un léger jeu (logement H7 ou J7). La bague serrée n’a pas besoin d’arrêt contre la rotation.</p>''', 'Écarts normalisés et choix des ajustements')

FINAL = '<div id="anA7"></div>' + prof(
 corrige('Ø30 H8/f7. H8 : 0 / +33 µm ; f7 : −20 / −41 µm. Calculer Jmax et Jmin, conclure.',
  '<p>Jmax = ES − ei = 33 − (−41) = <b>74 µm</b>.</p><p>Jmin = EI − es = 0 − (−20) = <b>20 µm</b>.</p><p>Jmin &gt; 0 : ajustement avec jeu, adapté à une rotation (palier lisse, roue folle).</p>', 'Exercice 1')
 + corrige('Ø25 H7/p6. H7 : 0 / +21 ; p6 : +22 / +35 µm. Serrage maxi et mini ?',
  '<p>Jeu maxi = 21 − 22 = −1 µm, jeu mini = 0 − 35 = −35 µm.</p><p>Les deux sont négatifs : serrage mini <b>1 µm</b>, serrage maxi <b>35 µm</b>. Montage à la presse ; transmission d’un petit couple sans clavette.</p>', 'Exercice 2')
 + corrige('Chaîne de cotes : A = 50 +0,1 / 0 ; B = 49,8 ± 0,05. Condition : J = A − B. Calculer Jmax, Jmin et IT(J).',
  '<p>Jmax = Amax − Bmin = 50,1 − 49,75 = <b>0,35 mm</b>.</p><p>Jmin = Amin − Bmax = 50 − 49,85 = <b>0,15 mm</b>.</p><p>IT(J) = 0,20 = IT(A) + IT(B) = 0,10 + 0,10 : l’intervalle de la condition est toujours la somme des IT des cotes de la chaîne. Une chaîne courte est donc plus facile à respecter.</p>', 'Exercice 3')
 + corrige('Un roulement à billes supporte une charge radiale fixe ; l’arbre tourne. Quels ajustements pour l’arbre et le logement ?',
  '<p>La bague intérieure tourne par rapport à la charge : elle est montée <b>serrée</b>, arbre <b>k6</b> (ou m6 si charge forte).</p><p>La bague extérieure est fixe par rapport à la charge : montage glissant, logement <b>H7</b>. Arrêts axiaux : épaulement et anneau élastique.</p>', 'Exercice 4'),
 'Entraînement type concours')

COURS = {
 'sections': [
  {'id': 'imparfait', 'court': 'Aucune pièce parfaite', 'titre': 'Aucune pièce n’est parfaite',
   'chapo': 'Une machine ne fabrique jamais deux fois exactement la même dimension.',
   'html': '<div id="anA1"></div>' + fbloc('Tolérance = écart accepté autour de la cote visée', 'Définition')},
  {'id': 'cote', 'court': 'La cote tolérancée', 'titre': 'Lire une cote tolérancée',
   'chapo': 'Trois valeurs à savoir calculer : Cmax, Cmin et IT.',
   'html': '<div id="anA2"></div>' + fbloc('Cmax = nominale + écart sup. · Cmin = nominale + écart inf. · IT = Cmax − Cmin', 'Formules')
     + note('piege', 'l’écart inférieur est souvent négatif : 20 − 0,1 = 19,9.'), 'prof': P_ISO},
  {'id': 'controle', 'court': 'Contrôler', 'titre': 'Contrôler une pièce',
   'chapo': 'Une pièce est bonne si sa dimension est comprise entre Cmin et Cmax.',
   'html': '<div id="anA3"></div>' + etapes(['Côté ENTRE réglé sur Cmax : la pièce doit passer.', 'Côté N’ENTRE PAS réglé sur Cmin : la pièce doit bloquer.'])},
  {'id': 'jeu', 'court': 'Jeu ou serrage', 'titre': 'Jeu ou serrage',
   'chapo': 'Quand un arbre entre dans un alésage, la différence de diamètre décide de tout.',
   'html': '<div id="anA4"></div>' + note('info', 'on note A le diamètre de l’alésage et a celui de l’arbre.')},
  {'id': 'ajust', 'court': 'Ajustements normalisés', 'titre': 'Les ajustements normalisés',
   'chapo': 'Une lettre et un chiffre pour l’alésage, une lettre et un chiffre pour l’arbre.',
   'html': '<div id="anA5"></div>' + TAB_AJ + note('astuce', 'lettres de a à h : jeu. Vers j, k, m : incertain. De p à z : serrage.'), 'prof': P_AJ},
  {'id': 'calcul', 'court': 'Jeu maxi et mini', 'titre': 'Calculer le jeu maxi et le jeu mini',
   'chapo': 'On combine les cas extrêmes des deux pièces.',
   'html': '<div id="anA6"></div>' + fbloc('Jmax = Alésage max − Arbre min · Jmin = Alésage min − Arbre max', 'Formules') + note('info', '1 µm (micromètre) = 0,001 mm.')},
 ],
 'objectifs': '<ul><li>Calculer Cmax, Cmin et IT d’une cote tolérancée.</li><li>Dire si une pièce est conforme.</li><li>Distinguer jeu et serrage, lire un ajustement H7/g6.</li></ul>',
 'competences': '<ul><li>Lire et interpréter un dessin technique.</li><li>Utiliser un vocabulaire normalisé.</li><li>Effectuer des calculs simples avec des unités.</li></ul>',
 'questions': '<p>Partie 1 sur 4. Durée conseillée : deux séances.</p>',
 'trace': '''<ul><li>Une cote tolérancée donne une cote nominale et deux écarts : Cmax = nominale + écart supérieur, Cmin = nominale + écart inférieur.</li>
<li>L’intervalle de tolérance est IT = Cmax − Cmin. Une pièce est bonne si Cmin ≤ dimension ≤ Cmax.</li>
<li>Arbre plus petit que l’alésage : jeu. Arbre plus gros : serrage.</li>
<li>Ajustement H7/g6 : majuscule pour l’alésage, minuscule pour l’arbre, le chiffre est la qualité.</li>
<li>Jmax = Alésage max − Arbre min ; Jmin = Alésage min − Arbre max.</li></ul>''',
 'prof_final': FINAL,
 'anims': {'anA1': A_PROD, 'anA2': A_COTE, 'anA3': A_CAL, 'anA4': A_JEU, 'anA5': A_AJ, 'anA6': A_JM, 'anA7': A_CHAINE},
}

# ---------- figures du TP ----------
A_FIG = r'''{W:960,H:440,phases:[%s],
 draw(c,ph,p,T){ const D=K.D, N=NRM; D.fond(c,'#ffffff','#f8fafc');
  if(ph===0){ N.arbre(c,300,230,380,60,'#cbd5e1'); N.coteTolV(c,170,290,250,300,'Ø20','±0,1',null); }
  if(ph===1){ N.arbre(c,300,230,380,70,'#cbd5e1'); N.coteTolV(c,160,300,250,300,'Ø35','+0,2','−0,1'); }
  if(ph===2){ N.hach(c,330,160,300,140,'#2563eb'); N.coteTol(c,330,630,110,160,'12','0','−0,05'); }
  if(ph===3){ [20.08,20.12,19.95,19.88].forEach((v,i)=>{ const x=110+i*200; N.arbre(c,x,230,150,40,'#cbd5e1'); N.t(c,String(v.toFixed(2)).replace('.',',')+' mm',x+75,300,{s:18,w:900,serif:true}); N.t(c,'pièce '+(i+1),x+75,160,{s:14,c:'#475569'}); }); N.t(c,'cote demandée : Ø20 ±0,1',480,380,{s:17,c:'#1d4ed8',w:800}); }
  if(ph===4){ const W=d=>110+(d-20)*200, top=250, bot=400; c.fillStyle=LIA.lin(c,0,top,0,bot,[[0,'#e2e8f0'],[1,'#94a3b8']]); c.beginPath(); c.moveTo(200,top); [[380,20.1],[620,19.9]].forEach(([x,d])=>{ const w=W(d); c.lineTo(x-w/2,top); c.lineTo(x-w/2,bot-30); c.lineTo(x+w/2,bot-30); c.lineTo(x+w/2,top); }); c.lineTo(780,top); c.lineTo(780,bot); c.lineTo(200,bot); c.closePath(); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.stroke();
   N.t(c,'ENTRE 20,1',380,bot+22,{s:15,c:'#166534',w:900}); N.t(c,'N’ENTRE PAS 19,9',620,bot+22,{s:15,c:'#991b1b',w:900}); const r=W(20.14)/2; c.fillStyle='#fdba74'; c.beginPath(); c.arc(380,top-r+2,r,0,7); c.fill(); c.strokeStyle='#1e293b'; c.stroke(); N.t(c,'la pièce bloque ici',380,60,{s:15,c:'#991b1b',w:800}); }
  if(ph===5||ph===6){ const A=ph===5?'25,02':'10,00', a=ph===5?'24,98':'10,03'; N.alesage(c,420,220,300,70,50,'#2563eb'); N.arbre(c,180,220,300,ph===5?62:74,'#f59e0b'); N.t(c,'alésage A = '+A+' mm',570,80,{s:17,c:'#1d4ed8',w:900}); N.t(c,'arbre a = '+a+' mm',300,330,{s:17,c:'#b45309',w:900}); }
  if(ph===7) { N.t(c,'Ø25 H7 / g6',480,220,{s:70,w:900,serif:true}); }
  if(ph===8) { N.zones(c,330,250,4.5,[{lab:'H7',lo:0,hi:21,col:'#2563eb'},{lab:'g6',lo:-20,hi:-7,col:'#ea580c'}],{w:110,g:70}); N.t(c,'Ø25 · écarts en µm',150,80,{s:14,c:'#64748b'}); }
  if(ph===9) { N.zones(c,330,270,5,[{lab:'H7',lo:0,hi:21,col:'#2563eb'},{lab:'k6',lo:2,hi:15,col:'#ea580c'}],{w:110,g:70}); N.t(c,'Ø25 · écarts en µm',150,80,{s:14,c:'#64748b'}); }
  if(ph===10){ c.fillStyle='#1f2937'; c.beginPath(); c.arc(480,220,150,0,7); c.fill(); c.fillStyle='#64748b'; c.beginPath(); c.arc(480,220,110,0,7); c.fill(); c.save(); c.translate(480,220); c.rotate(T*1.5); c.strokeStyle='#cbd5e1'; c.lineWidth=6; for(let i=0;i<6;i++){ c.rotate(Math.PI/3); c.beginPath(); c.moveTo(24,0); c.lineTo(108,0); c.stroke(); } c.restore(); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(480,220,24,0,7); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=2; c.stroke(); N.t(c,'la roue tourne librement sur son axe fixe',480,410,{s:15,c:'#334155',w:800}); }
  if(ph===11){ N.zones(c,330,260,3.2,[{lab:'H8',lo:0,hi:39,col:'#2563eb'},{lab:'f7',lo:-50,hi:-25,col:'#ea580c'}],{w:110,g:70}); N.t(c,'Ø40 · écarts en µm',150,70,{s:14,c:'#64748b'}); }
 }}''' % ','.join('{t:"%d"}' % i for i in range(12))
def F(n, leg): return (A_FIG, n, leg)

MISSIONS = [
 {'id': 'A1', 'fig': F(0, 'Axe coté Ø20 ±0,1'), 'q': 'Cote', 'titre': 'Les limites d’une cote', 'enonce': 'Calcule la cote maxi, la cote mini et l’intervalle de tolérance.',
  'champs': [('Cmax', 20.1, 'mm', .001), ('Cmin', 19.9, 'mm', .001), ('IT', 0.2, 'mm', .001)],
  'mini_titre': 'la cote tolérancée', 'mini': '<div id="mA1"></div>',
  'reso': etapes(['Cmax = 20 + 0,1 = 20,1 mm', 'Cmin = 20 − 0,1 = 19,9 mm', 'IT = 20,1 − 19,9 = 0,2 mm'])},
 {'id': 'A2', 'fig': F(1, 'Axe coté Ø35 +0,2 / −0,1'), 'q': 'Cote', 'titre': 'Écarts différents', 'enonce': 'Ici l’écart supérieur et l’écart inférieur ne sont pas égaux.',
  'champs': [('Cmax', 35.2, 'mm', .001), ('Cmin', 34.9, 'mm', .001), ('IT', 0.3, 'mm', .001)],
  'reso': etapes(['Cmax = 35 + 0,2 = 35,2 mm', 'Cmin = 35 − 0,1 = 34,9 mm', 'IT = 35,2 − 34,9 = 0,3 mm'])},
 {'id': 'A3', 'fig': F(2, 'Longueur cotée 12 0 / −0,05'), 'q': 'Cote', 'titre': 'Un écart nul', 'enonce': 'L’écart supérieur vaut 0.',
  'champs': [('Cmax', 12, 'mm', .001), ('Cmin', 11.95, 'mm', .001)],
  'reso': etapes(['Cmax = 12 + 0 = 12 mm', 'Cmin = 12 − 0,05 = 11,95 mm'])},
 {'id': 'A4', 'fig': F(3, 'Quatre axes mesurés'), 'q': 'Contrôle', 'titre': 'Trier les pièces', 'enonce': 'Quelles pièces sont conformes à la cote Ø20 ±0,1 ?',
  'qcm': {'q': 'Pièces conformes (plusieurs réponses) :', 'multi': True, 'fixe': True, 'cols': 4, 'c': [('pièce 1', True), ('pièce 2', False), ('pièce 3', True), ('pièce 4', False)]},
  'reso': etapes(['Limites : 19,9 ≤ d ≤ 20,1.', '20,08 et 19,95 sont dedans. 20,12 est trop grand, 19,88 trop petit.'])},
 {'id': 'A5', 'fig': F(4, 'Contrôle au calibre'), 'q': 'Contrôle', 'titre': 'Le calibre', 'enonce': 'La pièce ne rentre pas du côté ENTRE.',
  'qcm': {'q': 'La pièce est :', 'cols': 3, 'fixe': True, 'c': [('trop grosse', True), ('bonne', False), ('trop petite', False)]},
  'reso': etapes(['Le côté ENTRE est réglé sur Cmax.', 'Si la pièce ne passe pas, son diamètre dépasse Cmax : trop grosse.'])},
 {'id': 'A6', 'fig': F(5, 'Alésage 25,02 et arbre 24,98'), 'q': 'Jeu', 'titre': 'Jeu ou serrage ? (1)', 'enonce': 'Calcule A − a et conclus.',
  'champs': [('A − a', 0.04, 'mm', .001)], 'qcm': {'q': 'C’est :', 'cols': 2, 'fixe': True, 'c': [('un jeu', True), ('un serrage', False)]},
  'reso': etapes(['A − a = 25,02 − 24,98 = 0,04 mm', 'Positif : jeu.'])},
 {'id': 'A7', 'fig': F(6, 'Alésage 10,00 et arbre 10,03'), 'q': 'Jeu', 'titre': 'Jeu ou serrage ? (2)', 'enonce': 'Calcule A − a et conclus.',
  'champs': [('A − a', -0.03, 'mm', .001)], 'qcm': {'q': 'C’est :', 'cols': 2, 'fixe': True, 'c': [('un jeu', False), ('un serrage', True)]},
  'reso': etapes(['A − a = 10,00 − 10,03 = −0,03 mm', 'Négatif : serrage de 0,03 mm. Montage à la presse.'])},
 {'id': 'A8', 'fig': F(7, 'Ajustement'), 'q': 'Ajustement', 'titre': 'Lire l’ajustement', 'enonce': 'Réponds aux trois questions sur cette inscription.',
  'qcm': {'q': 'H7 concerne :', 'cols': 2, 'fixe': True, 'c': [('l’alésage', True), ('l’arbre', False)]},
  'qcms': [{'q': 'g6 concerne :', 'cols': 2, 'fixe': True, 'c': [('l’alésage', False), ('l’arbre', True)]}, {'q': 'Le plus précis est :', 'cols': 2, 'fixe': True, 'c': [('l’arbre (qualité 6)', True), ('l’alésage (qualité 7)', False)]}],
  'reso': etapes(['Majuscule : alésage. Minuscule : arbre.', 'Plus le chiffre est petit, plus la zone est étroite : l’arbre en 6 est plus précis.'])},
 {'id': 'A9', 'fig': F(8, 'Zones H7 et g6, Ø25'), 'q': 'Calcul', 'titre': 'Jeu maxi et jeu mini', 'enonce': 'H7 : 0 à +21 µm. g6 : −20 à −7 µm.',
  'donnees': ['H7 : 0 / +21 µm', 'g6 : −20 / −7 µm'], 'champs': [('Jmax', 41, 'µm', .5), ('Jmin', 7, 'µm', .5)],
  'mini_titre': 'jeu maxi et mini', 'mini': '<div id="mA9"></div>',
  'reso': etapes(['Jmax = 21 − (−20) = 41 µm', 'Jmin = 0 − (−7) = 7 µm'])},
 {'id': 'A10', 'fig': F(9, 'Zones H7 et k6'), 'q': 'Ajustement', 'titre': 'Quel type d’ajustement ?', 'enonce': 'Observe la position des deux zones.',
  'qcm': {'q': 'H7/k6 est un ajustement :', 'cols': 3, 'fixe': True, 'c': [('avec jeu', False), ('incertain', True), ('avec serrage', False)]},
  'reso': etapes(['La zone de l’arbre chevauche celle de l’alésage.', 'Selon les pièces : jeu ou serrage. Ajustement incertain.'])},
 {'id': 'A11', 'fig': F(10, 'Roue folle'), 'q': 'Choix', 'titre': 'Choisir un ajustement', 'enonce': 'La roue doit tourner librement sur son axe fixe.',
  'qcm': {'q': 'Ajustement adapté :', 'cols': 3, 'c': [('H8/f7', True), ('H7/k6', False), ('H7/p6', False)]},
  'reso': etapes(['Il faut un jeu suffisant pour tourner.', 'H8/f7 : ajustement tournant, avec jeu.'])},
 {'id': 'A12', 'fig': F(11, 'Zones H8 et f7, Ø40'), 'q': 'Calcul', 'titre': 'Un ajustement tournant', 'enonce': 'Ø40 H8/f7. H8 : 0 à +39 µm ; f7 : −50 à −25 µm.',
  'donnees': ['H8 : 0 / +39 µm', 'f7 : −50 / −25 µm'], 'champs': [('Jmax', 89, 'µm', .5), ('Jmin', 25, 'µm', .5)],
  'reso': etapes(['Jmax = 39 − (−50) = 89 µm', 'Jmin = 0 − (−25) = 25 µm', 'Jmin positif : toujours du jeu.'])},
 {'id': 'A13', 'q': 'Choix', 'titre': 'Emmancher un pignon', 'enonce': 'Un pignon doit rester fixé sur son arbre, sans clavette ni vis.',
  'qcm': {'q': 'Ajustement adapté :', 'cols': 3, 'c': [('H7/p6', True), ('H7/g6', False), ('H8/f7', False)]},
  'reso': etapes(['Le pignon ne doit ni tourner ni glisser.', 'Il faut un serrage : H7/p6, monté à la presse.'])},
]

TP = {'titre': 'TP — Tolérances et ajustements', 'sous': 'Cotes tolérancées, contrôle des pièces, jeu, serrage et ajustements normalisés.',
      'intro': note('info', 'pour les calculs, écris toujours la formule avant de remplacer par les valeurs.'),
      'missions': MISSIONS, 'anims': {'mA1': A_COTE, 'mA9': A_JM}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'), cle='jeu-a';
 const C=[[20,.1,-.1],[35,.2,-.1],[12,0,-.05],[50,.05,-.05],[8,.1,0]];
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie 1</span><h2>Contrôle qualité</h2><p>Des pièces arrivent sur le tapis avec leur mesure. Clique BONNE ou REBUT avant qu’elles tombent. 20 pièces, de plus en plus vite.</p><p><b>Record : ${K.get(cle,0)} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>start(); }
 function start(){ let i=0, sc=0, err=0;
  el.innerHTML=`<div class="hud"><div class="k"><small>Pièce</small><span id="n">1</span> / 20</div><div class="k"><small>Score</small><span id="s">0</span></div><div class="k"><small>Erreurs</small><span id="e">0</span></div></div><canvas id="cv" style="width:100%;max-width:760px;display:block;margin:6px auto;border-radius:16px;border:1px solid var(--ligne)"></canvas><div class="qcm" style="grid-template-columns:1fr 1fr;max-width:520px;margin:8px auto"><button id="bo">BONNE</button><button id="re">REBUT</button></div><div class="retour"></div>`;
  const c=K.canvas(el.querySelector('#cv'),760,300); let piece=null;
  const nouvelle=()=>{ const t=C[Math.floor(Math.random()*C.length)], [n,s,inf]=t, ok=Math.random()<.5; let v; if(ok) v=n+inf+(s-inf)*Math.random(); else v=Math.random()<.5? n+s+.005+Math.random()*.08 : n+inf-.005-Math.random()*.08; v=Math.round(v*1000)/1000; if(ok) v=Math.min(n+s,Math.max(n+inf,v)); piece={t,v,ok:v>=n+inf-1e-9&&v<=n+s+1e-9,x:-80,vit:120+i*9,fin:false}; };
  const fmt=x=>(x>0?'+':'')+String(x).replace('.',',');
  const rep=b=>{ if(!piece||piece.fin) return; piece.fin=true; const bon=b===piece.ok; const r=el.querySelector('.retour'); const [n,s,inf]=piece.t; r.className='retour '+(bon?'ok':'ko'); r.innerHTML=(bon?'Juste':'Non')+` : ${String(piece.v.toFixed(3)).replace('.',',')} est ${piece.ok?'entre':'hors de'} ${String((n+inf).toFixed(3)).replace('.',',')} et ${String((n+s).toFixed(3)).replace('.',',')}.`; if(bon) sc+=Math.round(50+piece.vit/4); else err++; el.querySelector('#s').textContent=sc; el.querySelector('#e').textContent=err; setTimeout(suite,bon?500:1500); };
  const suite=()=>{ i++; if(i>=20) return fin(sc); el.querySelector('#n').textContent=i+1; nouvelle(); };
  el.querySelector('#bo').onclick=()=>rep(true); el.querySelector('#re').onclick=()=>rep(false);
  nouvelle(); let last=performance.now();
  const loop=now=>{ if(!document.body.contains(c.canvas)) return; const dt=Math.min(.05,(now-last)/1000); last=now; K.D.fond(c,'#fff','#f1f5f9');
   c.fillStyle='#334155'; c.fillRect(0,210,760,20); for(let x=0;x<760;x+=30){ c.fillStyle='#64748b'; c.fillRect((x+now/12)%760,213,4,14); }
   if(piece){ const [n,s,inf]=piece.t; NRM.t(c,'cote demandée : '+n+' '+fmt(s)+' / '+fmt(inf)+' mm',380,40,{s:20,c:'#1d4ed8',w:900});
    if(!piece.fin){ piece.x+=piece.vit*dt; if(piece.x>720){ piece.fin=true; err++; el.querySelector('#e').textContent=err; const r=el.querySelector('.retour'); r.className='retour ko'; r.textContent='Trop tard : la pièce est passée.'; setTimeout(suite,1200); } }
    NRM.arbre(c,piece.x,182,120,26,piece.fin?(piece.ok?'#86efac':'#fca5a5'):'#cbd5e1'); NRM.t(c,String(piece.v.toFixed(3)).replace('.',',')+' mm',piece.x+60,130,{s:20,w:900,serif:true}); }
   requestAnimationFrame(loop); }; requestAnimationFrame(loop); }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} pts</div><p>Record : ${b} pts</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>start(); }
 accueil(); })();
K.jeu.tri('jeu2',{cle:'jeu-a2',titre:'Le rangement des ajustements',sous:'Tri',regle:'Range chaque ajustement ou situation dans le bon bac. +10 s par erreur.',manches:[
 {titre:'Jeu, incertain ou serrage ?',bacs:['avec jeu','incertain','avec serrage'],items:[{t:'H8/f7',b:0},{t:'H7/g6',b:0},{t:'H7/h6',b:0},{t:'H7/k6',b:1},{t:'H7/m6',b:1},{t:'H7/p6',b:2},{t:'H7/s6',b:2},{t:'A − a = +0,03',b:0},{t:'A − a = −0,02',b:2}]},
 {titre:'Alésage ou arbre ?',bacs:['alésage','arbre'],items:[{t:'H7',b:0},{t:'g6',b:1},{t:'H8',b:0},{t:'p6',b:1},{t:'f7',b:1},{t:'trou cylindrique',b:0},{t:'k6',b:1}]}]});
'''
JEU = {'titre': 'Contrôle qualité', 'sous': 'Trie des pièces au vol selon leur cote tolérancée, puis range les ajustements.', 'chips': ['20 pièces chronométrées', 'Tri bonus'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Le rangement des ajustements</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Tolérances et ajustements', 'sous': '14 questions, note sur 20.', 'texte': 'Cotes tolérancées, contrôle, jeu, serrage, ajustements.', 'duree': 1200, 'chips': ['20 minutes', 'Calculatrice autorisée', 'Note sur 20'],
 'Q': '''[
 {q:'La tolérance, c’est :',c:['l’écart accepté autour de la cote visée','la cote exacte de la pièce','le défaut de la machine','la couleur de la pièce'],r:0},
 {type:'num',q:'Cote 30 ±0,2. Cmax (mm) ?',r:30.2,rs:'30,2',u:'mm',tol:.001},
 {type:'num',q:'Cote 30 ±0,2. Cmin (mm) ?',r:29.8,rs:'29,8',u:'mm',tol:.001},
 {type:'num',q:'Cote 30 ±0,2. IT (mm) ?',r:0.4,rs:'0,4',u:'mm',tol:.001},
 {type:'num',q:'Cote 16 +0,1 / −0,05. Cmin (mm) ?',r:15.95,rs:'15,95',u:'mm',tol:.001},
 {q:'Cote 20 ±0,1. Une pièce mesure 20,13 mm. Elle est :',c:['refusée (trop grande)','bonne','refusée (trop petite)','bonne mais limite'],r:0},
 {q:'Au calibre, la pièce passe des deux côtés. Elle est :',c:['trop petite','trop grosse','bonne','impossible à dire'],r:0},
 {q:'L’arbre est plus gros que l’alésage. C’est :',c:['un serrage','un jeu','un ajustement glissant','impossible'],r:0},
 {type:'num',q:'Alésage 40,05 mm, arbre 40,01 mm. Jeu (mm) ?',r:0.04,rs:'0,04',u:'mm',tol:.001},
 {q:'Dans H7/g6, la lettre H concerne :',c:['l’alésage','l’arbre','la hauteur','la dureté'],r:0},
 {q:'H7/p6 est un ajustement :',c:['avec serrage','avec jeu','incertain','glissant'],r:0},
 {q:'Pour une roue qui tourne librement sur son axe, on choisit :',c:['H8/f7','H7/p6','H7/s6','H7/k6'],r:0},
 {type:'num',q:'H7 : 0 / +21 µm ; g6 : −20 / −7 µm. Jmax (µm) ?',r:41,rs:'41',u:'µm',tol:.5},
 {type:'num',q:'H7 : 0 / +21 µm ; g6 : −20 / −7 µm. Jmin (µm) ?',r:7,rs:'7',u:'µm',tol:.5}]'''}

HERO = r'''(c,T)=>{ const D=K.D, N=NRM; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#0f172a'); g.addColorStop(1,'#334155'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.fillStyle='rgba(255,255,255,.95)'; D.boite(c,40,40,560,320,22); c.fill(); N.zones(c,190,215,3.6,[{lab:'H7',lo:0,hi:21,col:'#2563eb'},{lab:['g6','k6','p6'][Math.floor(T/3)%3],lo:[-20,2,22][Math.floor(T/3)%3],hi:[-7,15,35][Math.floor(T/3)%3],col:'#ea580c'}],{w:90,g:60,val:false}); }'''

S = {'court': 'Partie 1 · Tolérances', 'titre': 'Partie 1 — Tolérances et ajustements', 'couleurs': ('#1d4ed8', '#1e3a8a', '#dbeafe'),
 'sous': 'Aucune pièce n’est parfaite : on écrit sur le dessin l’écart que l’on accepte. Cotes tolérancées, contrôle, jeu, serrage et ajustements normalisés.',
 'chips': ['6 parties de cours', '6 animations', '13 missions'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
