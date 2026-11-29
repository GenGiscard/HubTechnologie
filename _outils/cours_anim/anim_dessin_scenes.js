/* ---------- éléments propres au cours Dessin technique ---------- */
const CG={c:'#1d4ed8',f:'#1e3a8a',trait:'#0f172a',cache:'#64748b'};
// pièce en L : profil (x,z), profondeur y
const PROF=[[0,0],[4,0],[4,1],[1.5,1],[1.5,3],[0,3]], PROFY=2;
function iso(x,y,z,ox,oy,s){ return [ox+(x-y)*s*.866, oy+(x+y)*s*.5-z*s]; }
function pieceIso(c,ox,oy,s){ const P=(x,y,z)=>iso(x,y,z,ox,oy,s);
 const face=(pts,col)=>{ c.fillStyle=col; c.beginPath(); pts.forEach((q,i)=>{ const r=P(...q); i?c.lineTo(r[0],r[1]):c.moveTo(r[0],r[1]); }); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); };
 face([[1.5,0,1],[4,0,1],[4,PROFY,1],[1.5,PROFY,1]],'#dbeafe');
 face([[1.5,0,1],[1.5,PROFY,1],[1.5,PROFY,3],[1.5,0,3]],'#60a5fa');
 face([[0,0,3],[1.5,0,3],[1.5,PROFY,3],[0,PROFY,3]],'#dbeafe');
 face([[4,0,0],[4,PROFY,0],[4,PROFY,1],[4,0,1]],'#60a5fa');
 face([[0,PROFY,0],[4,PROFY,0],[4,PROFY,1],[1.5,PROFY,1],[1.5,PROFY,3],[0,PROFY,3]],'#93c5fd'); }
function vueRect(c,x,y,pts,s,col){ c.strokeStyle=col; c.lineWidth=2.5; c.beginPath(); pts.forEach((q,i)=>{ const X_=x+q[0]*s, Y_=y-q[1]*s; i?c.lineTo(X_,Y_):c.moveTo(X_,Y_); }); c.closePath(); c.stroke(); }
function ligne(c,x1,y1,x2,y2,col,cache){ c.strokeStyle=col; c.lineWidth=cache?1.8:2.5; if(cache) c.setLineDash([6,4]); c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); c.setLineDash([]); }

/* ====== ANIM 1 : LES TROIS VUES ====== */
function sceneVues(c,W,H,t,q,prop){ X.fond(c,W,H,'#eff6ff','#ffffff');
 // la pièce en volume
 const ox=215, oy=196, s=40; pieceIso(c,ox,oy,s);
 const fF=iso(2,PROFY+3.2,1.5,ox,oy,s), fD=iso(2,1,5.2,ox,oy,s), fG=iso(-2.6,1,1.5,ox,oy,s);
 X.fl(c,fF[0]+20,fF[1]+18,fF[0]+6,fF[1]+2,'#dc2626',3,12); G.pastille(c,'FACE',fF[0]+40,fF[1]+34,'#dc2626',12);
 X.fl(c,fD[0],fD[1]-30,fD[0],fD[1]-6,'#16a34a',3,12); G.pastille(c,'DESSUS',fD[0],fD[1]-44,'#16a34a',12);
 X.fl(c,fG[0]-30,fG[1]+14,fG[0]-8,fG[1]+4,'#7c3aed',3,12); G.pastille(c,'GAUCHE',fG[0]-50,fG[1]+30,'#7c3aed',12);
 // la feuille
 X.carte(c,380,18,420,344,'#cbd5e1',false,10,'#fff'); const S=38, fx=420, fy=160, a=q>0?1:0;
 const n=q>0?Math.min(3,Math.floor(q*3.2)+1):0;
 if(n>=1){ vueRect(c,fx,fy,PROF,S,CG.trait); G.texte(c,'vue de FACE',fx+2*S,fy+24,'#dc2626',12); }
 if(n>=2){ const y2=fy+42+PROFY*S; vueRect(c,fx,y2,[[0,0],[4,0],[4,PROFY],[0,PROFY]],S,CG.trait); ligne(c,fx+1.5*S,y2,fx+1.5*S,y2-PROFY*S,CG.trait,false); G.texte(c,'vue de DESSUS',fx+2*S,y2+24,'#16a34a',12); }
 if(n>=3){ const x3=fx+4*S+44; vueRect(c,x3,fy,[[0,0],[PROFY,0],[PROFY,3],[0,3]],S,CG.trait); ligne(c,x3,fy-1*S,x3+PROFY*S,fy-1*S,CG.cache,true); G.texte(c,'vue de GAUCHE',x3+PROFY*S/2,fy+24,'#7c3aed',12); }
 if(prop>0){ c.globalAlpha=prop; ligne(c,fx-10,fy+30,fx+4*S+10,fy+30,'#cbd5e1',false); ligne(c,fx+4*S+30,fy-3*S-10,fx+4*S+30,fy+10,'#cbd5e1',false);
  G.pastille(c,'trait caché = pointillés',fx+4*S+44+PROFY*S/2,fy+70,CG.cache,12); G.pastille(c,'dessus SOUS la face',600,330,'#16a34a',12); G.pastille(c,'côté à DROITE',700,40,'#7c3aed',12); c.globalAlpha=1; } }
creerAnim('vues','cvVues','capVues','ptsVues',[
 {dur:3600,caption:'STRUCTURE — Une pièce en forme de L, en volume. Comment la décrire À PLAT, sur une feuille, sans rien perdre ? En la regardant depuis trois directions : de FACE, de DESSUS, de CÔTÉ.',
  draw(c,p,W,H,t){ sceneVues(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Chaque regard PROJETTE la pièce sur un plan : de face, on voit le L ; de dessus, un rectangle coupé par l’arête de la marche ; de côté, un rectangle où la marche, cachée derrière, apparaît en pointillés. Trois photos plates, prises à angle droit.',
  draw(c,p,W,H,t){ sceneVues(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6000,caption:'PROPRIÉTÉ — Trois vues à plat suffisent à décrire le volume SANS AMBIGUÏTÉ : leur disposition est normée (le dessus sous la face, le côté à sa droite) — le monde entier les lit pareil. Et les pointillés révèlent ce qui se cache !',
  draw(c,p,W,H,t){ sceneVues(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LES COTES ====== */
function cale(c,x,y,w,h,col){ c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=10; c.shadowOffsetY=4; const g=c.createLinearGradient(x,y,x,y+h); g.addColorStop(0,'#fcd34d'); g.addColorStop(1,'#d97706'); c.fillStyle=g; G.boite(c,x,y,w,h,4); c.fill(); c.restore(); c.strokeStyle=col||'#92400e'; c.lineWidth=2; G.boite(c,x,y,w,h,4); c.stroke(); }
function cote(c,x1,y1,x2,y2,txt,dec,col=CG.c){ // cote horizontale ou verticale avec lignes de rappel
 const hor=y1===y2; c.strokeStyle=col; c.lineWidth=1.2;
 if(hor){ const y=y1-dec; c.beginPath(); c.moveTo(x1,y1-4); c.lineTo(x1,y-8); c.moveTo(x2,y1-4); c.lineTo(x2,y-8); c.stroke(); X.fl(c,(x1+x2)/2,y,x1,y,col,1.6,10); X.fl(c,(x1+x2)/2,y,x2,y,col,1.6,10); c.fillStyle='#fff'; c.fillRect((x1+x2)/2-20,y-17,40,14); G.texte(c,txt,(x1+x2)/2,y-5,col,14); }
 else { const x=x1-dec; c.beginPath(); c.moveTo(x1-4,y1); c.lineTo(x-8,y1); c.moveTo(x1-4,y2); c.lineTo(x-8,y2); c.stroke(); X.fl(c,x,(y1+y2)/2,x,y1,col,1.6,10); X.fl(c,x,(y1+y2)/2,x,y2,col,1.6,10); c.save(); c.translate(x-6,(y1+y2)/2); c.rotate(-Math.PI/2); G.texte(c,txt,0,0,col,14); c.restore(); } }
function sceneCotes(c,W,H,t,q,prop){ X.fond(c,W,H,'#eff6ff','#ffffff');
 // le croquis envoyé
 X.carte(c,30,40,230,230,'#cbd5e1',false,10,'#fff'); G.texte(c,'le croquis',145,30,'#334155',13); c.strokeStyle=CG.trait; c.lineWidth=2.5; c.strokeRect(70,120,150,60);
 if(prop>0){ c.globalAlpha=prop; cote(c,70,120,220,120,'150',22); cote(c,70,120,70,180,'60',20); c.globalAlpha=1; }
 G.fleche(c,270,155,330,105,'#94a3b8',4); G.fleche(c,270,175,330,245,'#94a3b8',4);
 [[340,30,'ATELIER A'],[340,200,'ATELIER B']].forEach(([x,y,n],i)=>{ X.carte(c,x,y,450,150,'#e2e8f0',false,16,'rgba(255,255,255,.9)'); G.pastille(c,n,x+70,y,CG.c,12);
  const a=lisse(q), w=prop>0?150:(i===0?260:90), h=prop>0?60:(i===0?100:36);
  if(a>0||prop>0){ cale(c,x+225-w/2,y+80-h/2+6,w,h); if(prop>0) X.verdict(c,x+420,y+40,true,13); else { X.verdict(c,x+420,y+40,false,13); G.texte(c,i===0?'trop GRANDE':'trop PETITE',x+225,y+140,'#dc2626',13); } } });
 if(q>.9&&!prop) G.pastille(c,'deux lots à la poubelle',145,320,'#dc2626',13);
 if(prop>0){ c.globalAlpha=prop; G.texte(c,'valeurs en mm (l’unité ne s’écrit pas)',145,300,CG.f,12.5); G.pastille(c,'la MÊME pièce partout',145,336,'#16a34a',13); c.globalAlpha=1; } }
creerAnim('cotes','cvCotes','capCotes','ptsCotes',[
 {dur:3600,caption:'STRUCTURE — Un même croquis SANS COTES est envoyé à deux ateliers : « fabriquez cette cale rectangulaire ». Joli dessin… mais quelle largeur ? Quelle hauteur ? Chacun devine.',
  draw(c,p,W,H,t){ sceneCotes(c,W,H,t,0,0); }},
 {dur:5600,caption:'ACTION — Catastrophe : l’atelier A a fabriqué une GRANDE cale, l’atelier B une PETITE. Les deux « respectent » le croquis… Aucune n’est montable. Deux lots à la poubelle.',
  draw(c,p,W,H,t){ sceneCotes(c,W,H,t,p,0); }},
 {dur:6000,caption:'PROPRIÉTÉ — On ajoute les COTES : lignes de rappel, flèches, valeur en millimètres (l’unité ne s’écrit pas). « 150 » = 150 mm, partout, pour tout le monde. Les deux ateliers produisent maintenant la MÊME pièce.',
  draw(c,p,W,H,t){ sceneCotes(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : L'ÉCHELLE ====== */
function maisonDessin(c,x,y,w,col='#0f172a'){ const h=w*.55; c.strokeStyle=col; c.lineWidth=Math.max(1.5,w/140); c.strokeRect(x,y-h,w,h); c.beginPath(); c.moveTo(x-w*.04,y-h); c.lineTo(x+w/2,y-h-w*.32); c.lineTo(x+w*1.04,y-h); c.stroke(); c.strokeRect(x+w*.12,y-h*.62,w*.18,h*.26); c.strokeRect(x+w*.7,y-h*.62,w*.18,h*.26); c.strokeRect(x+w*.43,y-h*.5,w*.14,h*.5); }
function sceneEchelle(c,W,H,t,q,prop){ X.fond(c,W,H,'#eff6ff','#ffffff');
 // feuille A4 (21 cm = 210 px)
 const fx=70, fy=40, fw=210, fh=297*.95; c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=12; c.fillStyle='#fff'; c.fillRect(fx,fy,fw,fh); c.restore(); c.strokeStyle='#cbd5e1'; c.strokeRect(fx,fy,fw,fh); G.texte(c,'feuille A4 : 21 cm',fx+fw/2,fy+fh+22,'#475569',13);
 if(prop>0){ c.globalAlpha=prop; X.carte(c,320,30,480,320,CG.c,false,18); G.texte(c,'échelle = dessin ÷ réel',560,74,CG.f,19);
  G.pastille(c,'1:50  réduction',440,124,CG.c,13); G.texte(c,'réel = dessin × 50',440,158,'#0f172a',14); G.pastille(c,'2:1  agrandissement',680,124,'#7c3aed',13); G.texte(c,'réel = dessin ÷ 2',680,158,'#0f172a',14);
  // petite vis agrandie
  c.fillStyle='#64748b'; c.fillRect(632,200,8,40); c.fillRect(624,192,24,8); c.fillStyle='#64748b'; c.fillRect(690,190,16,80); c.fillRect(674,174,48,16); c.strokeStyle='#e2e8f0'; c.lineWidth=2; for(let k=0;k<7;k++){ c.beginPath(); c.moveTo(690,198+k*10); c.lineTo(706,204+k*10); c.stroke(); } X.fl(c,650,220,668,220,'#7c3aed',2,8); G.texte(c,'vis × 2',690,292,'#7c3aed',12);
  G.texte(c,'l’échelle est dans le CARTOUCHE',440,250,'#475569',13); G.texte(c,'à lire en premier !',440,272,'#dc2626',13); maisonDessin(c,fx+5,fy+fh-20,200,CG.c); c.globalAlpha=1; return; }
 const red=lisse(q), wr=1000*(1-red)+200*red; // 10 m = 1000 px en vraie grandeur (hors de la vue)
 c.globalAlpha=q>0?1:.45; maisonDessin(c,fx+5,fy+fh-20,wr,q>0?CG.c:'#dc2626'); c.globalAlpha=1;
 if(q<.05){ G.pastille(c,'maison réelle : 10 m = 1 000 cm',560,80,'#dc2626',14); G.texte(c,'ça ne rentre pas !',560,118,'#dc2626',15); }
 if(q>.05){ G.pastille(c,'échelle 1:50',560,80,CG.c,15); G.texte(c,'1 000 cm ÷ 50 = 20 cm',560,124,'#0f172a',16); if(q>.9){ G.texte(c,'elle rentre, et les proportions',560,170,'#16a34a',14); G.texte(c,'sont toutes conservées',560,192,'#16a34a',14); cote(c,fx+5,fy+fh-20-110-64,fx+205,fy+fh-20-110-64,'20 cm',14); } } }
creerAnim('echelle','cvEchelle','capEchelle','ptsEchelle',[
 {dur:3600,caption:'STRUCTURE — Problème : une maison de 10 mètres de large… et une feuille A4 de 21 centimètres. Impossible de dessiner en vraie grandeur (échelle 1:1) !',
  draw(c,p,W,H,t){ sceneEchelle(c,W,H,t,0,0); }},
 {dur:6000,caption:'ACTION — On RÉDUIT tout d’un même facteur : à l’échelle 1:50, chaque dimension est divisée par 50. Les 10 m (1 000 cm) deviennent 20 cm sur le papier : la maison rentre, et TOUTES les proportions sont conservées.',
  draw(c,p,W,H,t){ sceneEchelle(c,W,H,t,Math.max(.06,p),0); }},
 {dur:6600,caption:'PROPRIÉTÉ — échelle = taille du dessin ÷ taille réelle. En 1:50 (réduction) : réel = dessin × 50. Et pour une minuscule vis, on AGRANDIT : en 2:1, elle est dessinée 2 fois plus grande (réel = dessin ÷ 2). L’échelle est écrite dans le cartouche — toujours la lire d’abord !',
  draw(c,p,W,H,t){ sceneEchelle(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
