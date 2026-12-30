# Partie D — Codeur incrémental, roulement sans glissement, asservissement en vitesse
from gen import fr, vec, cadre, note, fbloc, etapes, svg

D_CODEUR = r'''{W:960,H:540,phases:[
 {t:"Un disque à 100 fentes tourne avec la roue ; une DEL l’éclaire.",d:3.5},
 {t:"Deux détecteurs A et B, décalés d’une demi-fente, voient la lumière passer.",d:4},
 {t:"Les signaux A et B sont des créneaux… décalés d’un quart de période : en quadrature.",d:4.5},
 {t:"Sens horaire : au front montant de A, B vaut 1.",d:4.5},
 {t:"Sens trigonométrique : au front montant de A, B vaut 0. Le sens est détecté.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdfa');
  const sens=ph===4?-1:1, w=sens*.6; const ang=T*w;
  const cx=220,cy=270,R=170,n=24; // 24 fentes dessinées (100 en réalité)
  c.fillStyle='#0f172a'; c.beginPath(); c.arc(cx,cy,R,0,7); c.fill();
  for(let k=0;k<n;k++){ const a0=ang+k*2*Math.PI/n; c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(cx,cy,R-12,a0,a0+Math.PI/n); c.arc(cx,cy,R-40,a0+Math.PI/n,a0,true); c.closePath(); c.fill(); }
  c.fillStyle='#334155'; c.beginPath(); c.arc(cx,cy,R-60,0,7); c.fill(); c.fillStyle='#94a3b8'; c.beginPath(); c.arc(cx,cy,16,0,7); c.fill();
  D.t(c,'100 fentes (24 dessinées)',cx,cy+R+26,{s:13,c:'#475569',w:800});
  // détecteurs en haut du disque : A à l'angle -π/2, B décalé d'un quart de pas angulaire
  const pas=2*Math.PI/n; const aA=-Math.PI/2, aB=-Math.PI/2+pas/4;
  const etat=a=>{ let r=((a-ang)%pas+pas)%pas; return r<pas/2?1:0; };
  const sA=etat(aA), sB=etat(aB);
  if(ph>=1){ [[aA,'A',sA,'#0d9488'],[aB,'B',sB,'#7c3aed']].forEach(([a,l,s,col])=>{ const x=cx+(R-26)*Math.cos(a), y=cy+(R-26)*Math.sin(a); c.fillStyle=s?'#fde047':'#475569'; c.beginPath(); c.arc(x,y,7,0,7); c.fill(); D.pastille(c,l,x+(l==='A'?-24:26),y-34,col,{s:13}); }); }
  if(ph>=0){ D.halo(c,cx,cy-R+26,30,'rgba(253,224,71,.35)'); }
  // chronogrammes
  const ox=470, W=450; const hist=[]; for(let i=0;i<=180;i++){ const tt=-i*0.012; const a=ang - w*i*0.012; hist.push([((aA-a)%pas+pas)%pas<pas/2?1:0, ((aB-a)%pas+pas)%pas<pas/2?1:0]); }
  if(ph>=2){ [[0,'A','#0d9488',150],[1,'B','#7c3aed',290]].forEach(([j,l,col,y0])=>{ D.t(c,l,ox-20,y0-20,{s:18,c:col,w:900}); c.strokeStyle=col; c.lineWidth=3; c.beginPath(); for(let i=0;i<=180;i++){ const x=ox+W-i*W/180, y=y0-hist[i][j]*60; i?c.lineTo(x,y):c.moveTo(x,y); if(i<180&&hist[i+1][j]!==hist[i][j]){ c.lineTo(x,y0-hist[i+1][j]*60); } } c.stroke(); c.strokeStyle='#e2e8f0'; c.lineWidth=1; c.beginPath(); c.moveTo(ox,y0); c.lineTo(ox+W,y0); c.stroke(); }); D.t(c,'temps →',ox+W-30,330,{s:12,c:'#94a3b8',w:800}); }
  if(ph>=3){ const col=sens>0?'#0d9488':'#7c3aed'; D.carte(c,470,380,450,110,col,{f:'#f8fafc',actif:true}); D.t(c,sens>0?'Sens horaire':'Sens trigonométrique',695,410,{s:18,c:col,w:900}); D.t(c,sens>0?'front montant de A pendant que B = 1':'front montant de A pendant que B = 0',695,450,{s:16,c:'#334155',w:700}); D.moment(c,cx,cy,R+30,sens>0?-2.2:-0.9,sens>0?-0.9:-2.2,col,4); }
 }}'''

D_X4 = r'''{W:960,H:540,phases:[
 {t:"Sur une fente, A fait un front montant et un front descendant…",d:4},
 {t:"…et B aussi, décalé d’un quart de période.",d:4},
 {t:"On compte les fronts montants ET descendants des deux voies : 4 incréments par fente.",d:4.5},
 {t:"100 fentes × 4 = 400 incréments par tour, soit 400/(2π) inc par radian.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdfa');
  const ox=80,W=800,pas=W/3; const yA=170,yB=300,h=70;
  const front=[];
  function voie(y,dec,col,lab,act){ c.strokeStyle=act?col:'#cbd5e1'; c.lineWidth=3.5; c.beginPath(); let prev=null; for(let x=0;x<=W;x+=2){ const s=(((x-dec)%pas+pas)%pas)<pas/2?1:0; const yy=y-s*h; if(prev!==null&&s!==prev){ c.lineTo(ox+x,y-prev*h); c.lineTo(ox+x,yy); front.push([ox+x,s?y-h:y,col]); } x?c.lineTo(ox+x,yy):c.moveTo(ox+x,yy); prev=s; } c.stroke(); D.t(c,lab,ox-30,y-h/2,{s:20,c:col,w:900}); }
  voie(yA,0,'#0d9488','A',true); voie(yB,pas/4,'#7c3aed','B',ph>=1);
  c.setLineDash([5,5]); c.strokeStyle='#94a3b8'; c.lineWidth=1.2; for(let k=0;k<=3;k++){ c.beginPath(); c.moveTo(ox+k*pas,90); c.lineTo(ox+k*pas,330); c.stroke(); } c.setLineDash([]);
  D.cote(c,ox,80,ox+pas,80,'1 fente','#475569');
  if(ph>=2){ const tri=front.filter(f=>f[0]>=ox+2&&f[0]<=ox+pas+2).sort((a,b)=>a[0]-b[0]); const vis=ph===2?Math.floor(K.ease(p)*tri.length+.5):tri.length; tri.slice(0,vis).forEach((f,i)=>{ c.fillStyle='#ef4444'; c.beginPath(); c.arc(f[0],f[1],9,0,7); c.fill(); D.t(c,String(i+1),f[0],f[1],{s:12,c:'#fff',w:900}); }); if(vis>=4) D.pastille(c,'4 incréments par fente',ox+pas/2,380,'#dc2626',{s:16}); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,180,420,600,90,'#0d9488',{f:'#f0fdfa',actif:true}); D.tm(c,'K_cod = (100 × 4) / (2π) ≈ 63,7 inc·rad⁻¹',480,465,{s:23,c:'#115e59'}); c.globalAlpha=1; }
 }}'''

D_RSG = r'''{W:960,H:540,phases:[
 {t:"La matière avance à V_x selon +x ; la roue (R = 159 mm) roule dessus en I.",d:4},
 {t:"Roulement sans glissement : en I, la roue et la matière ont la même vitesse.",d:4.5},
 {t:"Champ des vitesses de la roue : V(I,roue/bâti) = V(O,roue/bâti) + IO ∧ Ω(roue/bâti).",d:4.5},
 {t:"O est fixe, IO = R z, Ω = ω y : R z ∧ ω y = −R ω x.",d:4.5},
 {t:"D’où V_x = −R · ω_roue/bâti (ω < 0 : la roue tourne en sens anti-horaire sur la figure).",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdfa'); D.grille(c,30);
  const cx=420,cy=220,R=130; const V=60; const ang=-T*V/R;
  // matière
  const dec=(T*V)%80; c.fillStyle='#0f766e'; c.fillRect(0,cy+R,960,44); c.strokeStyle='rgba(255,255,255,.45)'; c.lineWidth=2; for(let x=-80+dec;x<960;x+=80){ c.beginPath(); c.moveTo(x,cy+R); c.lineTo(x+20,cy+R+44); c.stroke(); } D.t(c,'matière',90,cy+R+22,{s:15,c:'#fff',w:800});
  // roue
  c.save(); c.translate(cx,cy); c.rotate(ang); const g=c.createRadialGradient(-30,-30,5,0,0,R); g.addColorStop(0,'#f8fafc'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; c.beginPath(); c.arc(0,0,R,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=3; c.stroke(); for(let k=0;k<4;k++){ c.rotate(Math.PI/2); c.beginPath(); c.moveTo(0,0); c.lineTo(R-10,0); c.stroke(); } c.fillStyle='#ef4444'; c.beginPath(); c.arc(R*.8,0,7,0,7); c.fill(); c.restore();
  c.fillStyle='#0f172a'; c.beginPath(); c.arc(cx,cy,7,0,7); c.fill(); D.tm(c,'O',cx-22,cy-14,{s:18}); c.fillStyle='#dc2626'; c.beginPath(); c.arc(cx,cy+R,6,0,7); c.fill(); D.tm(c,'I',cx-18,cy+R-16,{s:18,c:'#dc2626'});
  D.t(c,'roue liée au codeur',cx,cy-R-22,{s:14,c:'#334155',w:800});
  D.force(c,650,cy+R+22,770,cy+R+22,'#f59e0b',7,'V_x',{oy:-30});
  // repère : x droite, z haut, y entrant
  D.repere(c,860,110,{ax:[['x',1,0],['z',0,-1]]}); c.strokeStyle='#334155'; c.lineWidth=1.8; c.beginPath(); c.arc(860,110,9,0,7); c.stroke(); c.beginPath(); c.moveTo(854,104); c.lineTo(866,116); c.moveTo(866,104); c.lineTo(854,116); c.stroke(); D.tm(c,'y',842,128,{s:16});
  if(ph>=0) D.moment(c,cx,cy,R+30,Math.PI+.95,Math.PI-.05,'#7c3aed',4); D.tm(c,'ω < 0',cx-R-74,cy-R*.55,{s:18,c:'#7c3aed'});
  if(ph>=1){ D.force(c,cx,cy+R,cx+110,cy+R,'#dc2626',5); D.pastille(c,'V(I, roue/matière) = 0',cx-150,cy+R-50,'#dc2626',{s:14}); }
  if(ph>=2){ D.carte(c,600,170,330,70,'#7c3aed',{f:'#f5f3ff'}); D.tm(c,'V_{I} = V_{O} + IO ∧ Ω',765,205,{s:21,c:'#5b21b6'}); D.fl(c,cx,cy+R,cx,cy+8,'#7c3aed',2.6,11); D.tm(c,'IO',cx+20,cy+R/2,{s:16,c:'#7c3aed'}); }
  if(ph>=3){ D.carte(c,600,260,330,70,'#0d9488',{f:'#f0fdfa'}); D.tm(c,'R z ∧ ω y = −R ω x',765,295,{s:21,c:'#115e59'}); }
  if(ph===4){ c.globalAlpha=K.ease(p); D.carte(c,600,40,330,80,'#16a34a',{f:'#f0fdf4',actif:true}); D.tm(c,'V_x = −R · ω_{roue/bâti}',765,80,{s:23,c:'#14532d'}); c.globalAlpha=1; }
 }}'''

D_BLOC = r'''{W:960,H:540,phases:[
 {t:"Consigne : la vitesse souhaitée Ω_c (rad/s), convertie par un adaptateur en incréments.",d:4},
 {t:"Le comparateur calcule l’écart ε entre consigne et mesure.",d:4},
 {t:"Le correcteur de la carte de commande élabore l’ordre (MLI/PWM).",d:4},
 {t:"Variateur → moteur → réducteur : c’est la chaîne de puissance, sortie Ω (rad/s).",d:4.5},
 {t:"Le codeur incrémental mesure Ω et la renvoie au comparateur : la boucle est fermée.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdfa');
  const y=200, bw=104, bh=64;
  const B=[['adaptateur',152,0],['correcteur',395,2],['variateur',545,3],['moteur',687,3],['réducteur',825,3]];
  const on=n=>ph>=n;
  D.fl(c,14,y,152-bw/2-2,y,'#0f172a',2.4,11); D.tm(c,'Ω_c (rad/s)',62,y-50,{s:15});
  B.forEach(([n,x,k])=>{ if(!on(k)) return; D.carte(c,x-bw/2,y-bh/2,bw,bh,k===3?'#16a34a':'#0d9488',{f:k===3?'#f0fdf4':'#f0fdfa',actif:ph===k}); D.t(c,n,x,y,{s:15,c:'#0f172a',w:800}); });
  if(on(1)){ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.arc(265,y,22,0,7); c.fill(); c.stroke(); c.beginPath(); c.moveTo(250,y-15); c.lineTo(280,y+15); c.moveTo(280,y-15); c.lineTo(250,y+15); c.stroke(); D.t(c,'+',246,y-30,{s:16,w:900}); D.t(c,'−',250,y+38,{s:18,w:900});
   D.fl(c,152+bw/2,y,243,y,'#0f172a',2.4,11); D.tm(c,'(inc)',218,y-50,{s:14,c:'#475569'}); }
  if(on(2)){ D.fl(c,287,y,395-bw/2-1,y,'#0f172a',2.4,11); D.tm(c,'ε (inc)',314,y-50,{s:15,c:'#dc2626'}); }
  if(on(3)){ D.fl(c,395+bw/2,y,545-bw/2-1,y,'#0f172a',2.4,11); D.t(c,'PWM',470,y-50,{s:13,c:'#475569',w:800}); D.fl(c,545+bw/2,y,687-bw/2-1,y,'#0f172a',2.4,11); D.tm(c,'u_m (V)',616,y-50,{s:15}); D.fl(c,687+bw/2,y,825-bw/2-1,y,'#0f172a',2.4,11); D.tm(c,'Ω_m',756,y-50,{s:15}); D.fl(c,825+bw/2,y,950,y,'#0f172a',2.4,11); D.tm(c,'Ω (rad/s)',908,y-50,{s:15}); }
  if(on(4)){ const yr=360; D.carte(c,560,yr-bh/2,170,bh,'#7c3aed',{f:'#f5f3ff',actif:ph===4}); D.t(c,'codeur incrémental',645,yr,{s:15,w:800});
   c.strokeStyle='#0f172a'; c.lineWidth=2.4; c.beginPath(); c.moveTo(905,y); c.lineTo(905,yr); c.lineTo(731,yr); c.stroke(); D.fl(c,745,yr,732,yr,'#0f172a',2.4,11);
   c.beginPath(); c.moveTo(560,yr); c.lineTo(265,yr); c.lineTo(265,y+36); c.stroke(); D.fl(c,265,y+60,265,y+23,'#0f172a',2.4,11); D.tm(c,'mesure (inc)',400,yr-20,{s:14,c:'#7c3aed'});
   const f=(T*.35)%1; const pts=[[905,y],[905,yr],[731,yr],[560,yr],[265,yr],[265,y+22]]; const L=[]; let tot=0; for(let i=1;i<pts.length;i++){ const l=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]); L.push(l); tot+=l; } let d=f*tot, i=0; while(i<L.length-1&&d>L[i]){ d-=L[i]; i++; } const q=d/L[i]; const px=pts[i][0]+(pts[i+1][0]-pts[i][0])*q, py=pts[i][1]+(pts[i+1][1]-pts[i][1])*q; D.halo(c,px,py,16,'rgba(124,58,237,.5)'); c.fillStyle='#7c3aed'; c.beginPath(); c.arc(px,py,6,0,7); c.fill(); }
  D.carte(c,300,450,360,56,'#16a34a',{f:'#f0fdf4',al:on(3)?1:0}); if(on(3)) D.t(c,'chaîne de puissance en vert',480,478,{s:14,c:'#15803d',w:800});
 }}'''

D_BOUCLE = r'''{W:960,H:540,phases:[
 {t:"Pendant la coupe, des vibrations perturbent la vitesse du chariot.",d:4},
 {t:"En boucle ouverte, personne ne corrige : la vitesse dérive.",d:4.5},
 {t:"En boucle fermée, le codeur mesure l’écart et le correcteur le compense.",d:4.5},
 {t:"Résultat : la vitesse du chariot reste égale à celle de la matière (Id 1.2.1.4).",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f0fdfa');
  const ox=90, W=800; function courbe(y0,ferme,col,lab){ D.t(c,lab,ox,y0-90,{s:16,c:col,w:900,a:'left'}); c.strokeStyle='#e2e8f0'; c.lineWidth=1; c.beginPath(); c.moveTo(ox,y0); c.lineTo(ox+W,y0); c.stroke(); D.t(c,'consigne',ox+W+10,y0,{s:12,c:'#94a3b8',a:'left',w:800});
   c.strokeStyle=col; c.lineWidth=3; c.beginPath(); for(let x=0;x<=W;x+=3){ const t=x/W*10; const pert=t>3?Math.sin(t*5)*12+(t-3)*6:0; const e=ferme?pert*Math.exp(-(t-3)*1.2)*(t>3?1:0)*.5+Math.sin(t*5)*1.5*(t>3?1:0):pert; const y=y0+e; x?c.lineTo(ox+x,y):c.moveTo(ox+x,y); } c.stroke(); }
  if(ph>=0){ c.fillStyle='rgba(239,68,68,.08)'; c.fillRect(ox+W*.3,40,W*.7,440); D.t(c,'perturbations (vibrations de coupe)',ox+W*.65,60,{s:14,c:'#dc2626',w:800}); }
  if(ph>=1) courbe(200,false,'#dc2626','boucle ouverte : la vitesse dérive');
  if(ph>=2) courbe(400,true,'#0d9488','boucle fermée : l’écart est corrigé');
  if(ph===3){ c.globalAlpha=K.ease(p); D.pastille(c,'V_chariot = V_matière, avec précision',480,500,'#16a34a',{s:16}); c.globalAlpha=1; }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; D.fond(c,'#042f2e','#134e4a'); const cx=170,cy=200,R=120,n=24,ang=T*.8; c.fillStyle='#0f172a'; c.beginPath(); c.arc(cx,cy,R,0,7); c.fill();
 for(let k=0;k<n;k++){ const a0=ang+k*2*Math.PI/n; c.fillStyle='#99f6e4'; c.beginPath(); c.arc(cx,cy,R-8,a0,a0+Math.PI/n); c.arc(cx,cy,R-30,a0+Math.PI/n,a0,true); c.closePath(); c.fill(); } c.fillStyle='#134e4a'; c.beginPath(); c.arc(cx,cy,R-44,0,7); c.fill();
 const pas=2*Math.PI/n; [[0,'#2dd4bf',140],[pas/4,'#a78bfa',260]].forEach(([d,col,y0])=>{ c.strokeStyle=col; c.lineWidth=3; c.beginPath(); for(let i=0;i<=200;i++){ const a=ang-i*.01*.8; const s=((-Math.PI/2+d-a)%pas+pas)%pas<pas/2?1:0; const x=600-i*1.6, y=y0-s*50; i?c.lineTo(x,y):c.moveTo(x,y); } c.stroke(); }); D.t(c,'A',350,110,{s:16,c:'#2dd4bf',w:900}); D.t(c,'B',350,230,{s:16,c:'#a78bfa',w:900}); D.tm(c,'K_cod = 400 / 2π inc/rad',440,340,{s:20,c:'#ccfbf1'}); }'''

COURS = {
 'sections': [
  {'id': 'codeur', 'court': 'Codeur incrémental', 'titre': 'Comment un codeur incrémental détecte le sens (D.1)',
   'chapo': 'Deux voies décalées d’un quart de période : l’ordre des fronts donne le sens.',
   'html': '<div id="anD1"></div>' + note('info', 'deux détecteurs décalés d’une <b>demi-fente</b> sur le disque produisent des signaux décalés d’un <b>quart de période</b> (une période électrique = une fente + un intervalle) : c’est la quadrature.') + '<div class="copie-modele">Dans le sens horaire, le front montant de A intervient lorsque B = 1.<br>Dans le sens trigonométrique, le front montant de A intervient lorsque B = 0.<br><span class="encadre">L’état de B au front montant de A donne le sens de rotation.</span></div>'},
  {'id': 'gain', 'court': 'Gain du codeur', 'titre': 'Résolution ×4 et gain du codeur (D.2)',
   'chapo': 'Compter les fronts montants ET descendants des deux voies multiplie la résolution par quatre.',
   'html': '<div id="anD2"></div>' + fbloc(f'N = 100 fentes × 4 fronts = 400 inc/tr     K<sub>cod</sub> = {fr("400", "2π")} ≈ {cadre("63,7 inc·rad<sup>−1</sup>")}', 'D.2') + note('piege', 'unité : K<sub>cod</sub> = Imω/ω, en (inc/s)/(rad/s) = <b>inc/rad</b>. Le corrigé publié écrit « inc/s », ce qui est une coquille. Donne l’unité juste.')},
  {'id': 'rsg', 'court': 'Roulement sans glissement', 'titre': 'Roulement sans glissement et composition des vitesses (D.3 à D.5)',
   'chapo': 'Écrire l’hypothèse vectoriellement, composer, puis utiliser le champ des vitesses du solide.',
   'html': '<div id="anD3"></div>' + fbloc(f'{vec("V")}(I, roue/matière) = {vec("0")}', 'D.3 : hypothèse de RSG') + fbloc(f'{vec("V")}(I, roue/bâti) = {vec("V")}(I, matière/bâti) = V<sub>x</sub> {vec("x")}', 'Composition des vitesses') + fbloc(f'{vec("V")}(I, roue/bâti) = {vec("V")}(O, roue/bâti) + {vec("IO")} ∧ {vec("Ω")}(roue/bâti) = R {vec("z")} ∧ ω {vec("y")} = −R ω {vec("x")}   ⇒   {cadre("V<sub>x</sub> = −R · ω<sub>roue/bâti</sub>")}', 'D.4') + fbloc(f'Im<sub>Vx</sub> = K<sub>cod</sub> · ω<sub>roue/bâti</sub> = −{fr("K<sub>cod</sub>", "R")} · V<sub>x</sub>', 'D.5 : image de la vitesse de défilement') + note('astuce', 'vérifie le signe : la matière avance selon +x et la roue posée dessus tourne en sens anti-horaire sur la figure ; avec y entrant, ω < 0. Donc −Rω > 0 : cohérent avec V<sub>x</sub> > 0.') + note('jury', 'D.3 demande une expression <b>vectorielle</b> : une égalité scalaire « V = Rω » ne rapporte pas les points.')},
  {'id': 'asservi', 'court': 'Schéma-bloc', 'titre': 'Le schéma-bloc fonctionnel de l’asservissement (D.6)',
   'chapo': 'Placer chaque composant, nommer chaque grandeur, fermer la boucle.',
   'html': '<div id="anD4"></div>' + etapes(['Entrée : consigne de vitesse Ω<sub>c</sub> (rad/s), puis <b>adaptateur</b> (rad/s → inc), indispensable pour comparer des grandeurs de même nature.', '<b>Comparateur</b> : ε = consigne − mesure (en inc).', '<b>Correcteur</b> (carte de commande) → ordre PWM.', '<b>Variateur</b> → tension u<sub>m</sub> (V) → <b>moteur</b> → Ω<sub>m</sub> → <b>réducteur</b> → Ω (rad/s), sortie.', 'Retour : <b>codeur incrémental</b> mesurant Ω, vers l’entrée − du comparateur.']) + '<div id="anD5"></div>' + note('jury', 'le sujet impose : consigne, sortie, comparateur, écart, correcteur et composants. Chaque élément oublié coûte des points ; les unités sur les flèches en font gagner.')},
 ],
 'objectifs': '<ul><li>Expliquer la détection du sens par un codeur en quadrature.</li><li>Calculer un gain de capteur et son unité.</li><li>Exploiter le roulement sans glissement et le champ des vitesses.</li><li>Construire un schéma-bloc d’asservissement.</li></ul>',
 'competences': '<ul><li>Chaîne d’information : capteurs, traitement.</li><li>Cinématique du solide.</li><li>Systèmes asservis.</li></ul>',
 'questions': '<p>D.1 à D.6 — <b>24,4 %</b> de réussite en 2026.</p>',
 'trace': '''<ul><li>Codeur en quadrature : l’état de B au front montant de A donne le sens.</li>
<li>Comptage ×4 (fronts montants et descendants des deux voies) : résolution = 4 × nombre de fentes. K<sub>cod</sub> = 4N/(2π) inc/rad.</li>
<li>RSG en I : V(I, roue/matière) = 0. Champ des vitesses : V(I) = V(O) + IO ∧ Ω.</li>
<li>Ici V<sub>x</sub> = −R ω<sub>roue/bâti</sub>, ω < 0.</li>
<li>Schéma-bloc : consigne → adaptateur → comparateur → correcteur → variateur → moteur → réducteur → sortie ; retour par le capteur.</li></ul>
<p><b>Valeurs du sujet :</b> 400 inc/tr ; K<sub>cod</sub> ≈ 63,7 inc/rad ; R = 159 mm.</p>''',
 'anims': {'anD1': D_CODEUR, 'anD2': D_X4, 'anD3': D_RSG, 'anD4': D_BLOC, 'anD5': D_BOUCLE},
}

MISSIONS = [
 {'id': 'D1', 'q': 'D.1', 'titre': 'Détecter le sens de rotation avec un codeur', 'pts': 1,
  'enonce': 'À l’aide de la figure 16, expliquer rapidement comment un codeur incrémental permet de détecter le sens de rotation de la roue.',
  'qcm': {'q': 'Quelle explication est juste ?', 'c': [('Au front montant de A : B = 1 dans un sens, B = 0 dans l’autre (voies en quadrature)', True), ('La fréquence des impulsions est plus élevée dans un sens que dans l’autre', False), ('La voie B ne s’allume que dans le sens horaire', False), ('Il faut un troisième détecteur pour connaître le sens', False)]},
  'mini_titre': 'la quadrature', 'mini': '<div id="mD1"></div>',
  'reso': '<p>Les deux détecteurs, décalés d’une demi-fente, donnent deux signaux décalés d’un quart de période. Dans le sens horaire, le front montant de A survient quand B = 1 ; dans le sens trigonométrique, quand B = 0. L’état de B au front montant de A donne donc le sens.</p>',
  'copie': 'Voies A et B en quadrature (décalage d’un quart de période).<br>Sens horaire : front montant de A avec B = 1 ; sens trigo : front montant de A avec B = 0.<br><span class="encadre">Le niveau de B au front montant de A indique le sens.</span>'},
 {'id': 'D2', 'q': 'D.2', 'titre': 'Gain K_cod du codeur et son unité', 'pts': 1,
  'enonce': 'Déterminer la valeur numérique du gain du codeur incrémental K<sub>cod</sub> = Imω<sub>roue</sub>/ω<sub>roue</sub>. Préciser son unité.',
  'donnees': ['100 fentes', 'comptage des fronts montants et descendants de A et B'],
  'champs': [('K_cod', 63.66, 'inc·rad⁻¹', .02)],
  'qcm': {'q': 'Unité de K<sub>cod</sub> :', 'c': [('inc/rad', True), ('inc/s', False), ('rad/inc', False), ('tr/min', False)]},
  'mini_titre': 'comptage ×4', 'mini': '<div id="mD2"></div>',
  'reso': etapes(['Par fente : 2 fronts sur A + 2 fronts sur B = 4 incréments.', '100 fentes ⇒ 400 incréments par tour, soit pour 2π rad.', 'K<sub>cod</sub> = 400/(2π) ≈ <b>63,7 inc/rad</b> (équivalent à (inc/s)/(rad/s)).']),
  'copie': '4 fronts par fente × 100 fentes = 400 inc/tr = 400 inc pour 2π rad.<br><span class="encadre">K<sub>cod</sub> = 400/(2π) ≈ 63,7 inc·rad<sup>−1</sup></span>'},
 {'id': 'D3', 'q': 'D.3', 'titre': 'Roulement sans glissement en I (vectoriel)', 'pts': .5,
  'enonce': 'Exprimer vectoriellement l’hypothèse de roulement sans glissement de la roue sur la matière au point I.',
  'qcm': {'q': 'Expression attendue :', 'c': [('V(I, roue/matière) = 0 (vecteur nul)', True), ('V(I, roue/bâti) = 0', False), ('V<sub>x</sub> = R ω (scalaire)', False), ('Ω(roue/matière) = 0', False)]},
  'mini_titre': 'roulement sans glissement', 'mini': '<div id="mD3"></div>',
  'reso': '<p>Pas de glissement en I : la vitesse de glissement de la roue par rapport à la matière y est nulle : V(I, roue/matière) = 0 (vecteur).</p>',
  'copie': '<span class="encadre">V(I, roue/matière) = 0</span> (vecteur nul)'},
 {'id': 'D4', 'q': 'D.4', 'titre': 'Relation entre V_x et ω_roue/bâti', 'pts': 1.5,
  'enonce': 'Composer les vecteurs vitesse en I et utiliser la relation de champ de moment pour obtenir la relation entre V<sub>x</sub> et ω<sub>roue/bâti</sub>. Application : R = 159 mm, V<sub>x</sub> = 1,3 m/min, calculer ω<sub>roue/bâti</sub>.',
  'donnees': ['R = 159 mm', 'V_x = 1,3 m/min', 'ω_roue/bâti < 0'],
  'champs': [('ω_roue/bâti', -0.1363, 'rad·s⁻¹', .03)],
  'reso': etapes(['Composition : V(I, roue/matière) = V(I, roue/bâti) − V(I, matière/bâti) = 0.', 'V(I, matière/bâti) = V<sub>x</sub> x (glissière).', 'Champ des vitesses de la roue (O fixe) : V(I, roue/bâti) = IO ∧ Ω = R z ∧ ω y = −R ω x.', 'D’où −R ω = V<sub>x</sub> : <b>V<sub>x</sub> = −R ω<sub>roue/bâti</sub></b>.', 'A.N. : ω = −(1,3/60)/0,159 ≈ −0,136 rad/s.']),
  'copie': '0 = V(I,roue/bâti) − V(I,matière/bâti) = V(O,roue/bâti) + IO ∧ Ω(roue/bâti) − V<sub>x</sub>·x<br>= R·z ∧ ω·y − V<sub>x</sub>·x = −R·ω·x − V<sub>x</sub>·x<br><span class="encadre">V<sub>x</sub> = −R·ω<sub>roue/bâti</sub></span>'},
 {'id': 'D5', 'q': 'D.5', 'titre': 'Image de la vitesse de défilement', 'pts': .5,
  'enonce': 'En déduire la relation donnant l’image de la vitesse de défilement de la matière en fonction de la vitesse de rotation de la roue.',
  'qcm': {'q': 'Relation :', 'c': [('Im = K<sub>cod</sub>·ω<sub>roue/bâti</sub> = −(K<sub>cod</sub>/R)·V<sub>x</sub>', True), ('Im = K<sub>cod</sub>·R·V<sub>x</sub>', False), ('Im = V<sub>x</sub>/K<sub>cod</sub>', False), ('Im = 400·V<sub>x</sub>', False)]},
  'reso': '<p>Le codeur donne Im = K<sub>cod</sub> ω<sub>roue/bâti</sub>. Avec ω = −V<sub>x</sub>/R : Im = −(K<sub>cod</sub>/R) V<sub>x</sub>. L’image est proportionnelle à la vitesse de défilement (le signe traduit le sens de rotation).</p>' + note('info', 'le corrigé écrit « ImV<sub>x</sub> = K<sub>cod</sub>·R·ω » : il faut lire l’image de la vitesse <b>linéaire</b> obtenue en multipliant la mesure angulaire par R. Les deux formes sont acceptées si elles sont justifiées.'),
  'copie': 'Im<sub>ω</sub> = K<sub>cod</sub>·ω<sub>roue/bâti</sub> et ω<sub>roue/bâti</sub> = −V<sub>x</sub>/R ⇒ <span class="encadre">Im = −(K<sub>cod</sub>/R)·V<sub>x</sub></span>'},
 {'id': 'D6', 'q': 'D.6', 'titre': 'Schéma-bloc fonctionnel de l’asservissement', 'pts': 1.5,
  'enonce': 'À partir de la figure 18, proposer un schéma-bloc fonctionnel (noms des composants) de l’asservissement en vitesse de l’arbre de sortie du motoréducteur, avec consigne, sortie, comparateur, écart, correcteur et composants utiles.',
  'qcm': {'q': 'Ordre des blocs de la chaîne directe :', 'c': [('adaptateur → comparateur → correcteur → variateur → moteur → réducteur ; retour : codeur', True), ('comparateur → moteur → variateur → correcteur → réducteur ; retour : adaptateur', False), ('correcteur → comparateur → codeur → moteur ; retour : variateur', False), ('variateur → correcteur → moteur → comparateur ; retour : réducteur', False)]},
  'mini_titre': 'construire la boucle', 'mini': '<div id="mD6"></div>',
  'reso': '<p>Ω<sub>c</sub> (rad/s) → <b>adaptateur</b> (inc) → <b>comparateur</b> (+/−) → ε (inc) → <b>correcteur</b> (carte de commande) → PWM → <b>variateur</b> → u<sub>m</sub> (V) → <b>moteur</b> → Ω<sub>m</sub> → <b>réducteur</b> → Ω (rad/s). Retour : <b>codeur incrémental</b> (inc) vers l’entrée − du comparateur.</p>',
  'copie': 'Ω<sub>c</sub> → [adaptateur] → (+) ⊗ (−) → ε → [correcteur] → PWM → [variateur] → u<sub>m</sub> → [moteur] → [réducteur] → Ω<br>retour : Ω → [codeur incrémental] → (−)<br><span class="encadre">unités sur chaque flèche : rad/s, inc, V</span>'},
]

# schéma affiché en tête de chaque question du TP : (animation, étape, légende)
FIGURES = [(D_CODEUR, 2, 'Disque du codeur et signaux A et B'), (D_X4, 1, 'Signaux A et B sur trois fentes'), (D_RSG, 0, 'La roue codeuse roule sur la matière'), (D_RSG, 1, 'Vitesses au point de contact I'), (D_CODEUR, 1, 'Le codeur lié à la roue'), (D_BOUCLE, 1, 'Vitesse sans correction')]
for _m, _f in zip(MISSIONS, FIGURES): _m["fig"] = _f
TP = {'titre': 'TP — Partie D, question par question', 'sous': 'Codeur, roulement sans glissement et schéma-bloc : six questions où la rigueur vectorielle fait la note.',
      'intro': note('info', 'D.3 et D.4 sont très guidées : le sujet te dit quoi composer et quelle relation utiliser. Suis-le à la lettre et écris les vecteurs.'),
      'missions': MISSIONS, 'anims': {'mD1': D_CODEUR, 'mD2': D_X4, 'mD3': D_RSG, 'mD6': D_BLOC}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-d';
 function accueil(){ const best=K.get(cle,0); el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la partie D</span><h2>Quadrature Hero</h2><p>Les signaux A et B défilent. À chaque manche : dans quel sens tourne la roue, et combien d’incréments as-tu comptés (fronts montants et descendants des deux voies) ? Les manches accélèrent.</p><p><b>Record : ${best} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 function manche(i,sc){ if(i>=8) return fin(sc); const sens=Math.random()<.5?1:-1, fentes=1+Math.floor(Math.random()*3)+Math.floor(i/3); const N=fentes*4; const lim=Math.max(6,12-i);
  el.innerHTML=`<div class="hud"><div class="k"><small>Manche</small>${i+1} / 8</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="margin-left:auto;min-width:140px"><small>Temps</small><div style="flex:1;height:8px;border-radius:8px;background:#e2e8f0;overflow:hidden"><i id="tb" style="display:block;height:100%;width:100%;background:var(--c)"></i></div></div></div>
  <canvas id="cvq" style="width:100%;border-radius:16px;border:1px solid var(--ligne);background:#0f172a"></canvas>
  <p style="font-weight:800;margin:12px 0 6px">Sens de rotation</p><div class="qcm" id="qs" style="grid-template-columns:1fr 1fr"><button data-v="1">Horaire (B = 1 au front montant de A)</button><button data-v="-1">Trigonométrique (B = 0 au front montant de A)</button></div>
  <div class="rep"><div class="champ"><label>Incréments comptés</label><div class="in"><input id="ni" inputmode="numeric" placeholder="?"><span class="u">inc</span></div></div><button class="btn p" id="ok">Valider</button></div><div class="retour"></div>`;
  const cv=el.querySelector('#cvq'), c=K.canvas(cv,900,230); const pas=160; let t0=null, raf=0, fini=false, s=null; const dur=2.2;
  function dessine(T){ const D=K.D; c.fillStyle='#0f172a'; c.fillRect(0,0,900,230); const k=Math.min(1,T/dur); const Wv=fentes*pas*k;
   [[0,'A','#2dd4bf',95],[1,'B','#a78bfa',195]].forEach(([j,l,col,y0])=>{ D.t(c,l,24,y0-30,{s:18,c:col,w:900}); c.strokeStyle=col; c.lineWidth=3.5; c.beginPath(); let prev=null;
    for(let x=0;x<=Wv;x+=2){ const d=sens>0?(j?pas/4:0):(j?0:pas/4); const v=(((x+pas/8-d)%pas+pas)%pas)<pas/2?1:0; const y=y0-v*60; if(prev!==null&&v!==prev){ c.lineTo(60+x,y0-prev*60); c.lineTo(60+x,y); } x?c.lineTo(60+x,y):c.moveTo(60+x,y); prev=v; } c.stroke(); });
   D.t(c,'temps →',840,215,{s:12,c:'#64748b',w:800}); }
  function boucle(ts){ raf=requestAnimationFrame(boucle); if(t0===null) t0=ts; const T=(ts-t0)/1000; dessine(T); const tb=el.querySelector('#tb'); if(tb) tb.style.width=Math.max(0,100*(1-T/lim))+'%'; if(T>lim&&!fini) valider(); if(!document.body.contains(cv)) cancelAnimationFrame(raf); }
  raf=requestAnimationFrame(boucle);
  el.querySelectorAll('#qs button').forEach(b=>b.onclick=()=>{ el.querySelectorAll('#qs button').forEach(z=>z.classList.remove('choisi')); b.classList.add('choisi'); s=+b.dataset.v; });
  function valider(){ if(fini) return; fini=true; const n=parseInt(el.querySelector('#ni').value,10); let g=0; if(s===sens) g+=60; if(n===N) g+=60; const r=el.querySelector('.retour'); r.className='retour '+(g===120?'ok':'ko');
   r.innerHTML=`Sens : ${sens>0?'horaire':'trigonométrique'} — ${fentes} fente(s) × 4 = ${N} incréments. +${g}`; el.querySelectorAll('#qs button').forEach(z=>{ if(+z.dataset.v===sens) z.classList.add('bon'); else if(z.classList.contains('choisi')) z.classList.add('faux'); });
   setTimeout(()=>{ cancelAnimationFrame(raf); manche(i+1,sc+g); },2600); }
  el.querySelector('#ok').onclick=valider; el.querySelector('#ni').onkeydown=e=>{ if(e.key==='Enter') valider(); };
 }
 function fin(sc){ const best=Math.max(sc,K.get(cle,0)); K.set(cle,best); el.innerHTML=`<div class="ecran"><span class="pill">Fin</span><div class="big" style="margin:12px 0">${sc} / 960</div><p>60 points pour le sens, 60 pour le comptage. Record : ${best}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>manche(0,0); }
 accueil();
})();
(function(){ const el=document.getElementById('jeu2'); const cle='jeu-d2';
 const BL=['adaptateur','comparateur','correcteur','variateur','moteur','réducteur','codeur incrémental'];
 const AIDE=['convertit la consigne en incréments','fait la différence consigne − mesure','élabore l’ordre à partir de l’écart','module l’énergie (tension moyenne)','convertit l’énergie électrique en mécanique','adapte la vitesse et le couple','mesure la sortie : c’est le retour'];
 function accueil(){ const best=K.get(cle,null); el.innerHTML=`<div class="ecran"><span class="pill">Jeu bonus</span><h2>Ferme la boucle</h2><p>Clique les blocs dans l’ordre du schéma-bloc, de la consigne jusqu’au capteur de retour. Chaque erreur coûte 5 secondes.</p>${best!==null?`<p><b>Meilleur temps : ${best} s</b></p>`:''}<button class="btn p" id="go">Construire</button></div>`; el.querySelector('#go').onclick=jouer; }
 function jouer(){ let k=0, err=0; const t0=Date.now(); const ord=BL.map((b,i)=>i).sort(()=>Math.random()-.5);
  el.innerHTML=`<div class="hud"><div class="k"><small>Blocs placés</small><span id="n">0</span> / ${BL.length}</div><div class="k"><small>Erreurs</small><span id="e">0</span></div></div><div id="ch" style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;min-height:58px;padding:10px;border:2px dashed var(--ligne);border-radius:14px;margin-bottom:14px"><span class="pill">consigne Ω<sub>c</sub></span></div><div id="pl" style="display:flex;flex-wrap:wrap;gap:8px">${ord.map(i=>`<button class="btn s" data-i="${i}">${BL[i]}</button>`).join('')}</div><div class="retour"></div>`;
  el.querySelectorAll('#pl button').forEach(b=>b.onclick=()=>{ const i=+b.dataset.i, r=el.querySelector('.retour'); if(i===k){ const ch=el.querySelector('#ch'); ch.insertAdjacentHTML('beforeend',`<span style="color:var(--gris)">→</span><span class="pill" style="background:${i===6?'#ede9fe':'#ccfbf1'}">${BL[i]}</span>`); b.remove(); k++; el.querySelector('#n').textContent=k; r.className='retour ok'; r.textContent=AIDE[i]; if(k===BL.length){ const s=Math.round((Date.now()-t0)/1000)+err*5; const best=K.get(cle,null); const nb=best===null?s:Math.min(best,s); K.set(cle,nb); setTimeout(()=>{ el.innerHTML=`<div class="ecran"><span class="pill">Boucle fermée</span><div class="big" style="margin:12px 0">${s} s</div><p>Meilleur : ${nb} s</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=jouer; },900); } }
   else { err++; el.querySelector('#e').textContent=err; r.className='retour ko'; r.textContent='Pas encore : '+BL[i]+' '+AIDE[i]+'.'; b.classList.add('shake'); setTimeout(()=>b.classList.remove('shake'),400); } }); }
 accueil();
})();
'''
JEU = {'titre': 'Quadrature Hero', 'sous': 'Lis les signaux A et B : sens de rotation et nombre d’incréments, de plus en plus vite.', 'chips': ['8 manches', 'Comptage ×4', 'Bonus : ferme la boucle'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : ferme la boucle</h2><div class="scene" id="jeu2"></div>', 'js': JEU_JS}

EVAL = {'titre': 'Évaluation — Partie D', 'sous': '10 questions, note sur 20.', 'texte': 'Codeur, cinématique et asservissement.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '''[
 {tag:'D.1',q:'Sens horaire : au front montant de A, B vaut…',c:['1','0','indéterminé','la moitié de A'],r:0},
 {tag:'D.1',q:'Les voies A et B sont décalées de…',c:['un quart de période','une demi-période','une période','zéro'],r:0},
 {tag:'D.2',type:'num',q:'Nombre d’incréments par tour (100 fentes, comptage ×4) ?',r:400,rs:'400',u:'inc',tol:0.001},
 {tag:'D.2',type:'num',q:'K_cod (inc/rad) ?',r:63.66,rs:'63,7',u:'inc/rad'},
 {tag:'D.2',q:'Unité de K_cod :',c:['inc/rad','inc/s','rad/inc','s/inc'],r:0},
 {tag:'D.3',q:'Hypothèse de roulement sans glissement en I :',c:['V(I, roue/matière) = 0','V(I, roue/bâti) = 0','ω = 0','V_x = 0'],r:0},
 {tag:'D.4',q:'Relation obtenue :',c:['V_x = −R ω_roue/bâti','V_x = R ω_roue/bâti','V_x = ω/R','V_x = −ω/R'],r:0},
 {tag:'D.4',type:'num',q:'ω_roue/bâti (rad/s) pour V_x = 1,3 m/min, R = 159 mm ?',r:-0.1363,rs:'−0,136',u:'rad/s'},
 {tag:'D.6',q:'Le bloc qui convertit la consigne en incréments s’appelle…',c:['adaptateur','correcteur','variateur','comparateur'],r:0},
 {tag:'D.6',q:'Le capteur de la boucle de retour est…',c:['le codeur incrémental','le variateur','le réducteur','l’adaptateur'],r:0}]'''}

VIDEO = [
 {'titre': 'C’est pas sorcier — Les robots', 'desc': 'Capteurs, commande, boucle de rétroaction : l’épisode de 1998 pose les bases de la chaîne d’information avec humour.', 'url': 'https://www.youtube.com/results?search_query=c%27est+pas+sorcier+les+robots', 'tag': 'C’est pas sorcier'},
 {'titre': 'Codeur incrémental en quadrature, expliqué', 'desc': 'Disque, fentes, voies A et B, détection du sens : une animation pour visualiser la question D.1.', 'url': 'https://www.youtube.com/results?search_query=codeur+incr%C3%A9mental+quadrature+voie+A+B+sens', 'tag': 'Capteurs'},
]

S = {'court': 'Partie D', 'titre': 'Partie D — Codeur, roulement sans glissement et asservissement', 'couleurs': ('#0d9488', '#115e59', '#ccfbf1'),
 'sous': 'Détecter un sens, calculer un gain de capteur, relier vitesse de défilement et rotation de la roue, puis fermer la boucle d’asservissement.',
 'chips': ['<b>6</b> questions', '<b>24,4 %</b> de réussite en 2026', '5 animations'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL, 'video': VIDEO, 'video_chapo': 'Les liens ouvrent une recherche YouTube.'}
