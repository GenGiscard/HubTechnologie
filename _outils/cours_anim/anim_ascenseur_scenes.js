/* ---------- éléments propres au cours L'ascenseur ---------- */
const CS={c:'#7c3aed',f:'#5b21b6',cab:'#0ea5e9',cp:'#475569'};
function mur(c,x,y,w,h){ const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,'#e7e5e4'); g.addColorStop(1,'#d6d3d1'); c.fillStyle=g; c.fillRect(x,y,w,h); }
function cabine(c,x,y,w,h,pers){ c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=10; const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,'#bae6fd'); g.addColorStop(1,'#7dd3fc'); c.fillStyle=g; G.boite(c,x,y,w,h,6); c.fill(); c.restore();
 c.strokeStyle='#0369a1'; c.lineWidth=2.5; G.boite(c,x,y,w,h,6); c.stroke(); c.beginPath(); c.moveTo(x+w/2,y+6); c.lineTo(x+w/2,y+h-4); c.stroke();
 for(let k=0;k<pers;k++){ const px=x+16+k*((w-32)/Math.max(1,pers-1)); c.fillStyle='#334155'; c.beginPath(); c.arc(px,y+h-36,6,0,7); c.fill(); G.boite(c,px-6,y+h-29,12,26,5); c.fill(); } }
function poulie(c,x,y,r,a){ c.fillStyle='#334155'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.fillStyle='#94a3b8'; c.beginPath(); c.arc(x,y,r-5,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=3; for(let k=0;k<4;k++){ const b=a+k*Math.PI/2; c.beginPath(); c.moveTo(x,y); c.lineTo(x+(r-5)*Math.cos(b),y+(r-5)*Math.sin(b)); c.stroke(); } c.fillStyle='#1e293b'; c.beginPath(); c.arc(x,y,4,0,7); c.fill(); }

/* ====== ANIM 1 : LE CONTREPOIDS ====== */
function sceneCP(c,W,H,t,q,prop){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 mur(c,150,20,20,350); mur(c,470,20,20,350); c.fillStyle='#f8fafc'; c.fillRect(170,20,300,350); c.fillStyle='#334155'; G.boite(c,170,20,300,14,4); c.fill();
 const XC=325, py=92, R=56, mont=lisse(q)*90;
 c.strokeStyle='#334155'; c.lineWidth=5; c.beginPath(); c.moveTo(XC,34); c.lineTo(XC,py); c.stroke(); poulie(c,XC,py,R,mont/R); c.fillStyle=CS.c; G.boite(c,XC+64,py-22,60,40,8); c.fill(); G.texte(c,'MOTEUR',XC+94,py+3,'#fff',10.5);
 const cabY=240-mont, cpY=150+mont;
 c.strokeStyle='#1f2937'; c.lineWidth=3; c.beginPath(); c.moveTo(XC-R,py); c.lineTo(XC-R,cabY); c.moveTo(XC+R,py); c.lineTo(XC+R,cpY); c.stroke();
 cabine(c,XC-R-50,cabY,100,108,3);
 const g=c.createLinearGradient(0,cpY,0,cpY+120); g.addColorStop(0,'#64748b'); g.addColorStop(1,'#334155'); c.fillStyle=g; G.boite(c,XC+R-22,cpY,44,120,4); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.2; for(let k=1;k<6;k++){ c.beginPath(); c.moveTo(XC+R-22,cpY+k*20); c.lineTo(XC+R+22,cpY+k*20); c.stroke(); }
 G.pastille(c,'CABINE',96,cabY+40,CS.cab,12.5); G.pastille(c,'CONTREPOIDS',560,cpY+50,CS.cp,12.5); G.texte(c,'poulie motrice',XC-R-14,py-44,'#64748b',11.5,'right');
 if(q>0){ X.fl(c,60,cabY+90,60,cabY+60,CS.cab,4,12); X.fl(c,630,cpY+80,630,cpY+110,CS.cp,4,12); }
 X.carte(c,580,30,226,110,CS.c,false,16); G.texte(c,'effort du moteur',693,56,CS.f,13);
 if(prop>0){ X.jauge(c,598,84,190,12,1*prop,'#dc2626','sans contrepoids','100 %'); X.jauge(c,598,122,190,12,.12,'#16a34a','avec','≈ 10 %'); }
 else X.jauge(c,598,100,190,14,q>0?.12:0,'#16a34a','',q>0?'tout petit !':'');
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'contrepoids = cabine vide + ½ charge maxi',410,356,CS.c,12.5); c.globalAlpha=1; } }
creerAnim('contrepoids','cvContrepoids','capContrepoids','ptsContrepoids',[
 {dur:3800,caption:'STRUCTURE — Dans la gaine : la cabine à gauche, le CONTREPOIDS à droite, reliés par les câbles qui passent sur la poulie motrice du treuil, tout en haut. Le contrepoids pèse : cabine vide + la moitié de la charge maxi.',
  draw(c,p,W,H,t){ sceneCP(c,W,H,t,0,0); }},
 {dur:6000,caption:'ACTION — La cabine MONTE… et le contrepoids DESCEND, exactement en même temps : sa masse « tire » de l’autre côté de la poulie. Regarde la jauge du moteur : il ne fournit qu’un tout petit effort — l’équilibre fait presque tout le travail.',
  draw(c,p,W,H,t){ sceneCP(c,W,H,t,p,0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Sans contrepoids, le moteur soulèverait TOUT le poids à chaque trajet : moteur géant, facture géante. Avec lui, il ne compense que la différence. C’est pour ça qu’un ascenseur consomme souvent moins qu’un grille-pain en fonctionnement !',
  draw(c,p,W,H,t){ sceneCP(c,W,H,t,1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LE PARACHUTE D'OTIS ====== */
function machoire(c,x,y,sd,ouv){ c.save(); c.translate(x,y); c.scale(sd,1); c.fillStyle='#b45309'; c.beginPath(); c.moveTo(0,-14); c.lineTo(14+ouv*14,-6); c.lineTo(14+ouv*14,6); c.lineTo(0,14); c.closePath(); c.fill(); c.fillStyle='#fde68a'; for(let k=-1;k<=1;k++){ c.beginPath(); c.moveTo(14+ouv*14,k*5-2); c.lineTo(19+ouv*14,k*5); c.lineTo(14+ouv*14,k*5+2); c.fill(); } c.restore(); }
function sceneOtis(c,W,H,t,q,prop){ X.fond(c,W,H,'#fef3c7','#fffbeb');
 if(prop){ // schéma du principe
  [[0,'câble TENDU','le ressort est retenu','#16a34a',0],[1,'câble CASSÉ','ressort libéré → les mâchoires MORDENT','#dc2626',1]].forEach(([i,t1,t2,col,lib])=>{ const ox=40+i*390;
   X.carte(c,ox,30,350,300,col,false,18); G.pastille(c,t1,ox+175,30,col,13);
   c.fillStyle='#78716c'; c.fillRect(ox+60,60,14,240); c.fillRect(ox+276,60,14,240); c.fillStyle='#a8a29e'; for(let y=66;y<300;y+=12){ c.fillRect(ox+74,y,6,6); c.fillRect(ox+270,y,6,6); }
   c.fillStyle='#e2e8f0'; G.boite(c,ox+100,200,150,24,4); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.stroke();
   const fl=lib?24:6; c.strokeStyle='#1f2937'; c.lineWidth=5; c.beginPath(); c.moveTo(ox+100,190-fl); c.quadraticCurveTo(ox+175,190+fl*1.4-fl,ox+250,190-fl); c.stroke(); G.texte(c,'ressort',ox+175,182-fl,'#334155',12);
   machoire(c,ox+100,170-fl*1.2,-1,lib?1:0); machoire(c,ox+250,170-fl*1.2,1,lib?1:0);
   if(!lib){ c.strokeStyle='#111827'; c.lineWidth=3; c.beginPath(); c.moveTo(ox+175,50); c.lineTo(ox+175,186); c.stroke(); X.fl(c,ox+190,120,ox+190,70,'#16a34a',2.4); }
   else { c.strokeStyle='#111827'; c.lineWidth=3; c.beginPath(); c.moveTo(ox+175,50); c.lineTo(ox+175,92); c.moveTo(ox+178,108); c.lineTo(ox+175,150); c.stroke(); }
   G.texte(c,t2,ox+175,270,col,13.5); });
  G.texte(c,'sans électricité, sans réflexe humain : la panne déclenche la sécurité',410,360,'#7c2d12',14); return; }
 // la scène de 1854
 c.fillStyle='#d6d3d1'; c.fillRect(0,330,W,50); for(let k=0;k<12;k++){ c.fillStyle=['#44403c','#57534e','#292524'][k%3]; const x=30+k*24+(k>5?440:0); c.beginPath(); c.arc(x,300,10,0,7); c.fill(); G.boite(c,x-10,310,20,26,6); c.fill(); }
 c.fillStyle='#78716c'; c.fillRect(300,20,12,316); c.fillRect(508,20,12,316); c.fillStyle='#57534e'; c.fillRect(290,14,240,14);
 const coupe=sous(q,.15,.3), chute=q>.3?Math.min(14,(q-.3)*200):0, stop=q>.38;
 const py=170+chute;
 // câble
 c.strokeStyle='#111827'; c.lineWidth=3; c.beginPath(); c.moveTo(410,28); c.lineTo(410,coupe>=1?70:py-62); if(coupe>=1){ c.moveTo(410,90+chute); c.lineTo(410,py-62); } c.stroke();
 // assistant à la hache
 c.fillStyle='#292524'; c.beginPath(); c.arc(460,44,9,0,7); c.fill(); G.boite(c,452,54,16,24,5); c.fill(); const ah=-.9+1.6*sous(q,.05,.18); c.save(); c.translate(464,60); c.rotate(ah); c.strokeStyle='#78350f'; c.lineWidth=4; c.beginPath(); c.moveTo(0,0); c.lineTo(-40,0); c.stroke(); c.fillStyle='#94a3b8'; c.beginPath(); c.moveTo(-40,-8); c.lineTo(-52,-10); c.lineTo(-52,10); c.lineTo(-40,8); c.fill(); c.restore();
 // plateforme + Otis
 c.fillStyle='#a16207'; G.boite(c,318,py,184,14,3); c.fill(); c.strokeStyle='#713f12'; c.lineWidth=2; c.beginPath(); c.moveTo(330,py); c.lineTo(410,py-62); c.lineTo(490,py); c.stroke();
 c.fillStyle='#1f2937'; c.beginPath(); c.arc(400,py-48,10,0,7); c.fill(); G.boite(c,390,py-38,20,38,6); c.fill(); const ch=stop?Math.min(16,(q-.4)*120):0; c.fillStyle='#111827'; c.fillRect(390,py-70-ch,20,14); c.fillRect(386,py-58-ch,28,4);
 machoire(c,318,py+7,-1,stop?1:0); machoire(c,502,py+7,1,stop?1:0);
 if(coupe>=1&&q<.5) G.pastille(c,'« Coupez le câble ! »',150,80,'#7c2d12',14);
 if(stop) { G.pastille(c,'STOP : les mâchoires mordent les rails',410,250,'#16a34a',13.5); if(q>.6) G.pastille(c,'« Tout est sûr, messieurs ! »',660,80,'#7c2d12',14); }
 G.texte(c,'New York, 1854',90,40,'#7c2d12',15); }
creerAnim('parachute','cvParachute','capParachute','ptsParachute',[
 {dur:4400,caption:'STRUCTURE — New York, 1854. Elisha Otis grimpe sur une plateforme suspendue, devant la foule. Sous la plateforme, son invention : des mâchoires à ressort prêtes à MORDRE les rails de guidage. Et au-dessus… un assistant, une hache à la main.',
  draw(c,p,W,H,t){ sceneOtis(c,W,H,t,0,false); }},
 {dur:6400,caption:'ACTION — « Coupez le câble ! » La hache tombe, le câble lâche… la plateforme chute de quelques centimètres — et STOP : le ressort, plus rien pour le retenir, projette les mâchoires dans les rails. Otis lève son chapeau : « Tout est sûr, messieurs ! »',
  draw(c,p,W,H,t){ sceneOtis(c,W,H,t,p,false); }},
 {dur:7000,caption:'PROPRIÉTÉ — Le génie du parachute : c’est le câble TENDU qui retient le ressort. Câble cassé = ressort libéré = blocage AUTOMATIQUE, sans électricité, sans réflexe humain. Une sécurité qui fonctionne PARCE QUE la panne a lieu — c’est elle qui a rendu les gratte-ciel habitables.',
  draw(c,p,W,H,t){ sceneOtis(c,W,H,t,1,true); }},
]);

/* ====== ANIM 3 : L'ARMOIRE DE COMMANDE ====== */
const NIV_Y=n=>330-n*50;
// trajet : 0 → 2 (arrêt) → 5 (arrêt) → 4 (arrêt)
const ETAPES=[[0,0],[.18,2],[.3,2],[.55,5],[.67,5],[.82,4],[1,4]];
function etageCabine(q){ for(let i=1;i<ETAPES.length;i++) if(q<=ETAPES[i][0]){ const [a,na]=ETAPES[i-1], [b,nb]=ETAPES[i]; return na+(nb-na)*lisse((q-a)/(b-a)); } return 4; }
function sceneAppels(c,W,H,t,q,prop){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 c.fillStyle='#e7e5e4'; c.fillRect(60,20,250,340); c.fillStyle='#f8fafc'; c.fillRect(150,20,70,340);
 const e=etageCabine(q), servis=[q>.2,q>.57,q>.84];
 for(let n=0;n<=5;n++){ const y=NIV_Y(n); c.strokeStyle='#a8a29e'; c.lineWidth=2; c.beginPath(); c.moveTo(60,y+30); c.lineTo(310,y+30); c.stroke(); G.texte(c,n===0?'RDC':'N'+n,92,y+10,'#57534e',13);
  if(n===4){ c.fillStyle=servis[2]?'#cbd5e1':'#f59e0b'; c.beginPath(); c.moveTo(250,y+2); c.lineTo(262,y+2); c.lineTo(256,y+12); c.fill(); G.texte(c,'descendre',270,y+11,'#92400e',11,'left'); }
  if(n===2){ c.fillStyle=servis[0]?'#cbd5e1':'#f59e0b'; c.beginPath(); c.moveTo(250,y+12); c.lineTo(262,y+12); c.lineTo(256,y+2); c.fill(); G.texte(c,'monter',270,y+11,'#92400e',11,'left'); } }
 cabine(c,156,NIV_Y(e)-16,58,44,1); if(!servis[1]) G.pastille(c,'cabine : N5',185,NIV_Y(e)-30,CS.cab,11);
 // carnet de bord
 X.carte(c,350,30,440,190,CS.c,false,18); G.texte(c,'L’ARMOIRE DE COMMANDE',570,58,CS.f,14);
 const reg=['1. je monte : je sers les appels DANS MON SENS','2. N2 veut monter → arrêt','3. N4 veut descendre → je continue au N5','4. puis je redescends prendre le N4'];
 reg.forEach((r,i)=>{ const on=q>0&&q>=[0,.2,.4,.7][i]; G.texte(c,r,370,92+i*30,on?'#0f172a':'#cbd5e1',13.5,'left'); if(on) X.verdict(c,772,87+i*30,true,8); });
 if(q<=0) G.texte(c,'3 appels en même temps : qui décide ?',570,250,'#64748b',14);
 if(prop>0){ c.globalAlpha=prop; const B=[['ACQUÉRIR','boutons'],['TRAITER','ordre de desserte'],['AGIR','moteur, portes'],['RESTITUER','voyants, gong']];
  B.forEach(([n,s],i)=>{ const x=350+i*112; X.carte(c,x,250,100,64,CS.c,false,12); G.texte(c,n,x+50,276,CS.f,12.5); G.texte(c,s,x+50,298,'#64748b',10.5); if(i<3) X.fl(c,x+100,282,x+112,282,CS.c,2,7); });
  G.pastille(c,'C’EST UN ALGORITHME',570,342,CS.c,13); c.globalAlpha=1; } }
creerAnim('appels','cvAppels','capAppels','ptsAppels',[
 {dur:4400,caption:'STRUCTURE — Un immeuble de 6 niveaux, la cabine au rez-de-chaussée. Trois appels s’allument presque en même temps : niveau 4 pour descendre, niveau 2 pour monter, et un passager en cabine veut le 5. Qui décide de l’ordre ? L’armoire de commande.',
  draw(c,p,W,H,t){ sceneAppels(c,W,H,t,0,0); }},
 {dur:9000,caption:'ACTION — L’armoire TRAITE : « je monte, je sers les appels DANS MON SENS » — arrêt au N2 (montée), puis N4… non ! N4 veut DESCENDRE : je continue au N5 (cabine), et je redescends prendre le N4. Personne ne fait le yoyo, tout le monde gagne du temps.',
  draw(c,p,W,H,t){ sceneAppels(c,W,H,t,Math.max(.001,p),0); }},
 {dur:7000,caption:'PROPRIÉTÉ — C’est un ALGORITHME : des règles précises (servir dans le sens de marche, ne pas inverser pour un appel opposé) exécutées des milliers de fois par jour. ACQUÉRIR les boutons → TRAITER l’ordre de desserte → AGIR sur moteur et portes → RESTITUER voyants et gong. L’ascenseur pense — à sa façon.',
  draw(c,p,W,H,t){ sceneAppels(c,W,H,t,1,lisse(sous(p,0,.4))); }},
]);
