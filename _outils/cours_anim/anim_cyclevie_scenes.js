/* ---------- éléments propres au cours Éco-conception & cycle de vie ---------- */
const CY={c:'#15803d',f:'#166534',co2:'#64748b',warn:'#ea580c'};
function picCycle(c,i,x,y,col){ c.save(); c.translate(x,y); c.strokeStyle=col; c.fillStyle=col; c.lineWidth=2.6; c.lineCap='round'; c.lineJoin='round';
 if(i===0){ c.beginPath(); c.moveTo(-16,12); c.lineTo(-4,-8); c.lineTo(4,2); c.lineTo(10,-6); c.lineTo(18,12); c.closePath(); c.stroke(); c.beginPath(); c.moveTo(-8,-14); c.lineTo(2,-4); c.stroke(); }
 else if(i===1){ c.beginPath(); c.moveTo(-16,12); c.lineTo(-16,-2); c.lineTo(-6,4); c.lineTo(-6,-2); c.lineTo(4,4); c.lineTo(4,-12); c.lineTo(12,-12); c.lineTo(12,12); c.closePath(); c.stroke(); }
 else if(i===2){ c.strokeRect(-16,-8,20,14); c.beginPath(); c.moveTo(4,-4); c.lineTo(12,-4); c.lineTo(16,2); c.lineTo(16,6); c.lineTo(4,6); c.stroke(); c.beginPath(); c.arc(-10,9,3,0,7); c.arc(10,9,3,0,7); c.fill(); }
 else if(i===3){ G.boite(c,-8,-14,16,28,4); c.stroke(); c.beginPath(); c.arc(0,9,1.6,0,7); c.fill(); }
 else { for(let k=0;k<3;k++){ c.save(); c.rotate(k*2.094); c.beginPath(); c.moveTo(-2,-14); c.lineTo(8,-4); c.stroke(); c.beginPath(); c.moveTo(8,-4); c.lineTo(9,-11); c.lineTo(2,-6); c.fill(); c.restore(); } }
 c.restore(); }
const ETAP=['Extraction','Fabrication','Distribution','Utilisation','Fin de vie'], PART=[5,80,4,10,1];

/* ====== ANIM 1 : LE CYCLE DE VIE ====== */
function sceneCycle(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 const xs=[90,250,410,570,730], y=110, k=q>0?Math.min(4,Math.floor(q*5)):-1;
 xs.forEach((x,i)=>{ const act=i===k||(prop&&i===1); X.carte(c,x-66,y-46,132,92,act?(i===1?CY.warn:CY.c):'#cbd5e1',act,16); c.fillStyle=X.rgba(i===1&&prop?CY.warn:CY.c,.12); c.beginPath(); c.arc(x,y-12,22,0,7); c.fill(); picCycle(c,i,x,y-12,i===1&&prop?CY.warn:CY.c); G.texte(c,ETAP[i],x,y+30,'#0f172a',13); if(i<4) G.fleche(c,x+70,y,xs[i+1]-70,y,'#86efac',4); });
 // jauge d'impact cumulé
 const x0=60, L=700, yb=230; G.texte(c,'impact cumulé (CO₂, eau, énergie)',x0,yb-12,'#334155',13,'left'); c.fillStyle='#f1f5f9'; G.boite(c,x0,yb,L,30,10); c.fill();
 let cum=0; const avance=q>0?q*5:(prop?5:0); PART.forEach((pc,i)=>{ const f=clamp(avance-i), w=L*pc/100*f; if(w>0){ c.fillStyle=i===1?CY.warn:[CY.co2,'',  '#94a3b8','#475569','#16a34a'][i]; G.boite(c,x0+L*cum/100,yb,Math.max(2,w),30,i===0?10:3); c.fill(); if(pc>=10&&f>=1) G.texte(c,pc+' %',x0+L*(cum+pc/2)/100,yb+21,'#fff',14); } cum+=pc; });
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'≈ 80 % de l’impact AVANT le premier allumage',410,300,CY.warn,14); G.pastille(c,'le geste le plus écologique : le GARDER longtemps',410,344,CY.c,14); c.globalAlpha=1; } }
creerAnim('cycle','cvCycle','capCycle','ptsCycle',[
 {dur:3000,caption:'STRUCTURE — Les 5 étapes de la vie d’un smartphone, de la mine à la borne de recyclage.',draw(c,p,W,H,t){ sceneCycle(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Suivons-le : à CHAQUE étape, des impacts s’ajoutent (CO₂, eau, énergie). Regarde surtout la fabrication…',draw(c,p,W,H,t){ sceneCycle(c,W,H,t,Math.max(.01,p*.999),0); }},
 {dur:5600,caption:'PROPRIÉTÉ — Pour un smartphone, l’essentiel de l’impact est émis AVANT le premier allumage : ~80 % à la fabrication. Le geste le plus écologique ? Le GARDER longtemps.',draw(c,p,W,H,t){ sceneCycle(c,W,H,t,0,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LINÉAIRE OU CIRCULAIRE ====== */
function sceneBoucle(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 X.carte(c,20,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'LINÉAIRE',210,30,'#dc2626',13);
 X.carte(c,420,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'CIRCULAIRE',610,30,CY.c,13);
 const L=['extraire','fabriquer','utiliser','jeter']; L.forEach((n,i)=>{ const y=80+i*62; X.carte(c,60,y,150,40,i===3?'#dc2626':'#94a3b8',false,10); G.texte(c,n,135,y+26,i===3?'#dc2626':'#334155',14); if(i<3) X.fl(c,135,y+42,135,y+60,'#94a3b8',2.5,9); });
 // poubelle qui se remplit
 const pile=q>0?Math.min(1,q*1.1):(prop?1:0); c.fillStyle='#475569'; c.beginPath(); c.moveTo(270,320); c.lineTo(262,220); c.lineTo(358,220); c.lineTo(350,320); c.fill(); c.fillStyle='#334155'; c.fillRect(254,210,112,12);
 for(let k=0;k<Math.floor(pile*14);k++){ c.fillStyle=['#a16207','#94a3b8','#ef4444','#3b82f6'][k%4]; c.save(); c.translate(280+(k*23)%62,206-Math.floor(k/4)*14); c.rotate(k*.7); G.boite(c,-9,-5,18,10,2); c.fill(); c.restore(); }
 G.texte(c,'déchets',310,342,'#475569',12);
 if(q>0){ const f=(t*.5)%1, pos=X.le_long([[135,100],[135,286],[262,286]],f); c.fillStyle='#dc2626'; c.beginPath(); c.arc(pos[0],pos[1],7,0,7); c.fill(); G.pastille(c,'toujours RE-extraire',290,100,'#dc2626',12); }
 // boucle
 const cx=610, cy=200, R=100, B=['fabriquer','utiliser','réparer · réemployer','recycler'];
 c.strokeStyle='#bbf7d0'; c.lineWidth=12; c.beginPath(); c.arc(cx,cy,R,0,7); c.stroke();
 B.forEach((n,i)=>{ const a=-Math.PI/2+i*Math.PI/2, x=cx+R*Math.cos(a), y=cy+R*Math.sin(a); G.pastille(c,n,x,y,CY.c,12.5); });
 for(let i=0;i<4;i++){ const a=-Math.PI/2+i*Math.PI/2+Math.PI/4, x=cx+R*Math.cos(a), y=cy+R*Math.sin(a), tx=-Math.sin(a), ty=Math.cos(a); X.fl(c,x-tx*9,y-ty*9,x+tx*9,y+ty*9,'#4ade80',3,9); }
 if(q>0||prop){ const a=-Math.PI/2+t*1.2; G.halo(c,cx+R*Math.cos(a),cy+R*Math.sin(a),22,'rgba(234,88,12,.5)'); c.fillStyle=CY.warn; c.beginPath(); c.arc(cx+R*Math.cos(a),cy+R*Math.sin(a),8,0,7); c.fill(); G.texte(c,'la fin de vie',cx,cy-6,CY.f,13); G.texte(c,'redevient MATIÈRE',cx,cy+14,CY.f,13); }
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'moins d’extraction ET moins de déchets',610,336,CY.c,12); G.pastille(c,'recycler consomme aussi : le mieux, consommer moins',410,368,CY.warn,12); c.globalAlpha=1; } }
creerAnim('boucle','cvBoucle','capBoucle','ptsBoucle',[
 {dur:3400,caption:'STRUCTURE — Deux modèles face à face : à gauche la ligne droite (extraire → jeter), à droite la boucle.',draw(c,p,W,H,t){ sceneBoucle(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — À gauche, chaque objet finit à la poubelle : les déchets s’empilent et il faut TOUJOURS re-extraire. À droite, le point orange boucle : la fin de vie redevient MATIÈRE.',draw(c,p,W,H,t){ sceneBoucle(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — L’économie CIRCULAIRE réduit l’extraction ET les déchets : recycler, réparer, réemployer, c’est refermer la boucle. (Mais attention : recycler consomme aussi de l’énergie — le mieux reste de consommer moins !)',draw(c,p,W,H,t){ sceneBoucle(c,W,H,t,0,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : L'ÉCO-CONCEPTION ====== */
function bouteille(c,x,y,s,eco){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='rgba(15,23,42,.12)'; c.beginPath(); c.ellipse(0,2,26,5,0,0,7); c.fill();
 const g=c.createLinearGradient(-24,0,24,0); g.addColorStop(0,eco?'rgba(134,239,172,.7)':'rgba(147,197,253,.7)'); g.addColorStop(.5,'rgba(255,255,255,.85)'); g.addColorStop(1,eco?'rgba(74,222,128,.7)':'rgba(96,165,250,.7)'); c.fillStyle=g;
 c.beginPath(); c.moveTo(-24,0); c.lineTo(-24,-80); c.quadraticCurveTo(-24,-100,-8,-112); c.lineTo(-8,-126); c.lineTo(8,-126); c.lineTo(8,-112); c.quadraticCurveTo(24,-100,24,-80); c.lineTo(24,0); c.closePath(); c.fill(); c.strokeStyle=eco?'#16a34a':'#2563eb'; c.lineWidth=eco?1.2:2.6; c.stroke();
 c.fillStyle=eco?'#16a34a':'#1d4ed8'; G.boite(c,-10,-136,20,12,3); c.fill(); c.fillStyle='rgba(56,189,248,.35)'; c.fillRect(-23,-70,46,69);
 if(eco){ c.fillStyle='#16a34a'; G.boite(c,-22,-52,44,22,4); c.fill(); G.texte(c,'recyclé',0,-37,'#fff',10); } c.restore(); }
const CRIT_E=[['matière','−33 %','alléger'],['CO₂','','plastique recyclé'],['déchets','','consigne']];
function sceneEco(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0fdf4','#ffffff');
 bouteille(c,110,300,1.3,false); G.texte(c,'classique',110,330,'#1d4ed8',14); bouteille(c,250,300,1.3,true); G.texte(c,'éco-conçue',250,330,CY.c,14);
 const red=[.67,.6,.3]; CRIT_E.forEach(([n,g,a],i)=>{ const y=60+i*76; G.texte(c,n,370,y+16,'#0f172a',14,'left');
  X.jauge(c,460,y,300,14,1,'#60a5fa','',''); const f=clamp(q*3-i), v=1-(1-red[i])*lisse(f); X.jauge(c,460,y+26,300,14,prop?red[i]:(q>0?v:1),CY.c,'','');
  if(f>0||prop){ G.pastille(c,a+'  '+g,610,y+62,CY.c,12); } });
 G.texte(c,'classique',455,72,'#60a5fa',11,'right'); G.texte(c,'éco-conçue',455,98,CY.c,11,'right');
 if(prop>0){ c.globalAlpha=prop; X.carte(c,330,300,470,64,CY.c,false,16); G.texte(c,'≈ 80 % de l’impact se décide au BUREAU D’ÉTUDES',565,326,CY.f,14); G.texte(c,'léger · recyclé · réparable',565,350,'#475569',13); c.globalAlpha=1; } }
creerAnim('eco','cvEco','capEco','ptsEco',[
 {dur:3400,caption:'STRUCTURE — Même besoin (contenir 1 L d’eau), deux conceptions : la bouteille classique et sa version éco-conçue au bureau d’études.',draw(c,p,W,H,t){ sceneEco(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Les barres d’impact se remplissent : alléger (−33 % de matière), intégrer du plastique recyclé, prévoir la consigne… chaque choix de CONCEPTION fait baisser une barre.',draw(c,p,W,H,t){ sceneEco(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — L’éco-conception agit AVANT la fabrication : c’est au bureau d’études que 80 % de l’impact d’un produit se décide. Concevoir léger, recyclé, réparable = tout le cycle en profite.',draw(c,p,W,H,t){ sceneEco(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
