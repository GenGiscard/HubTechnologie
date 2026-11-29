/* ---------- éléments propres au cours Les réseaux informatiques ---------- */
const CR={c:'#4f46e5',f:'#3730a3',ok:'#16a34a',ko:'#dc2626',web:'#0284c7'};
function pc(c,x,y,nom,col='#475569',on){ c.fillStyle='#334155'; c.fillRect(x-4,y+18,8,8); G.boite(c,x-16,y+25,32,4,2); c.fill(); c.fillStyle=on?'#1e293b':col; G.boite(c,x-26,y-14,52,34,5); c.fill(); c.fillStyle=on?'#c7d2fe':'#94a3b8'; G.boite(c,x-22,y-10,44,26,3); c.fill(); G.texte(c,nom,x,y+46,'#334155',12); }
function imprimante(c,x,y,nom,on){ c.fillStyle='#e2e8f0'; G.boite(c,x-30,y-8,60,28,6); c.fill(); c.fillStyle='#94a3b8'; G.boite(c,x-22,y-22,44,16,3); c.fill(); c.fillStyle='#fff'; c.fillRect(x-16,y+16,32,on?18:6); c.strokeStyle='#cbd5e1'; c.strokeRect(x-16,y+16,32,on?18:6); G.texte(c,nom,x,y+50,'#334155',12); }
function serveurR(c,x,y,nom,on){ c.fillStyle='#1e293b'; G.boite(c,x-24,y-28,48,58,6); c.fill(); for(let k=0;k<3;k++){ c.fillStyle='#334155'; c.fillRect(x-18,y-22+k*17,36,12); c.fillStyle=on?'#4ade80':'#60a5fa'; c.beginPath(); c.arc(x+12,y-16+k*17,2.5,0,7); c.fill(); } G.texte(c,nom,x,y+48,'#334155',12); }
function switchR2(c,x,y){ c.fillStyle='#0f172a'; G.boite(c,x-50,y-12,100,24,6); c.fill(); for(let k=0;k<7;k++){ c.fillStyle='#22c55e'; c.fillRect(x-40+k*12,y-3,7,6); } G.texte(c,'switch',x,y+30,'#334155',12); }
function boxR(c,x,y,ko){ c.fillStyle='#1e293b'; G.boite(c,x-34,y-14,68,28,7); c.fill(); for(let k=0;k<3;k++){ c.fillStyle=ko?'#dc2626':'#4ade80'; c.beginPath(); c.arc(x-16+k*16,y,3,0,7); c.fill(); } G.texte(c,'la box',x,y+32,'#334155',12); }
function nuageWeb(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#e0f2fe'; c.beginPath(); [[-30,6,22],[0,-8,28],[32,4,22],[0,12,24]].forEach(([dx,dy,r])=>{ c.moveTo(dx+r,dy); c.arc(dx,dy,r,0,7); }); c.fill(); c.strokeStyle='#7dd3fc'; c.lineWidth=2; c.stroke(); G.texte(c,'INTERNET',0,8,CR.web,14); c.restore(); }
function paquet(c,x,y,txt,col){ G.halo(c,x,y,26,X.rgba(col,.35)); c.fillStyle=col; G.boite(c,x-14,y-10,28,20,4); c.fill(); c.strokeStyle='#fff'; c.lineWidth=1.5; c.beginPath(); c.moveTo(x-14,y-10); c.lineTo(x,y+2); c.lineTo(x+14,y-10); c.stroke(); if(txt) G.pastille(c,txt,x,y-28,col,11.5); }

/* ====== ANIM 1 : L'ADRESSE IP ====== */
const APP=[['poste A','.12',140,90,'pc'],['poste B','.20',140,270,'pc'],['serveur','.5',680,90,'srv'],['imprimante','.35',680,270,'imp']];
function sceneIp(c,W,H,t,etape,q){ X.fond(c,W,H,'#eef2ff','#ffffff'); const sx=410, sy=190;
 APP.forEach(([n,ip,x,y,typ],i)=>{ X.trace(c,[[x+(x<sx?30:-30),y],[x<sx?sx-50:sx+50,sy]],'#cbd5e1',4); });
 switchR2(c,sx,sy); boxR(c,410,330,false); X.trace(c,[[410,202],[410,316]],'#cbd5e1',4);
 APP.forEach(([n,ip,x,y,typ],i)=>{ const conflit=etape===3&&i===1, on=etape===2&&(i===0||i===3)&&q>.8;
  if(typ==='pc') pc(c,x,y,n,'#475569',etape===2&&i===0); else if(typ==='srv') serveurR(c,x,y,n); else imprimante(c,x,y,n,on);
  if(etape>=1){ const txt='192.168.1'+(conflit?'.35':ip); G.pastille(c,txt,x,y-36,conflit?CR.ko:CR.c,11.5); } });
 if(etape===1) G.pastille(c,'la box distribue une adresse UNIQUE à chacun',410,40,CR.c,13);
 if(etape===2){ const pts=[[166,96],[sx-50,sy],[sx+50,sy],[650,270]], f=lisse(q); const pos=X.le_long(pts,f); paquet(c,pos[0],pos[1],f<.95?'→ 192.168.1.35':'',CR.c); if(f>.45&&f<.55) G.pastille(c,'le switch lit l’adresse',sx,sy-40,'#0f172a',12); if(f>=.95) X.verdict(c,730,250,true,12); }
 if(etape===3){ X.verdict(c,186,262,false,12); X.verdict(c,730,250,false,12); G.pastille(c,'CONFLIT D’IP : deux fois .35, les messages se perdent',410,40,CR.ko,13); } }
creerAnim('ip','cvIp','capIp','ptsIp',[
 {dur:3600,caption:'STRUCTURE — Quatre appareils reliés au switch par des câbles : deux postes, le serveur, l’imprimante. Mais comment envoyer un document à l’imprimante et pas au serveur ?',draw(c,p,W,H,t){ sceneIp(c,W,H,t,0,p); }},
 {dur:4400,caption:'ACTION 1/2 — La box distribue à chaque appareil une ADRESSE IP unique : 192.168.1.12 pour le poste A, .35 pour l’imprimante… Le numéro de maison de chacun !',draw(c,p,W,H,t){ sceneIp(c,W,H,t,1,p); }},
 {dur:5600,caption:'ACTION 2/2 — Le poste A imprime : son message part avec l’adresse de DESTINATION « 192.168.1.35 ». Le switch lit l’adresse… et l’aiguille vers l’imprimante. Pas vers le serveur !',draw(c,p,W,H,t){ sceneIp(c,W,H,t,2,p); }},
 {dur:5600,caption:'PROPRIÉTÉ — Une adresse IP UNIQUE par appareil = chaque message arrive au bon destinataire. Deux appareils avec le même numéro ? C’est le CONFLIT D’IP : les messages se perdent !',draw(c,p,W,H,t){ sceneIp(c,W,H,t,3,p); }},
]);

/* ====== ANIM 2 : LOCAL OU INTERNET ? ====== */
function sceneTrajet(c,W,H,t,etape,q){ X.fond(c,W,H,'#eef2ff','#ffffff');
 c.strokeStyle=CR.c; c.lineWidth=2.5; c.setLineDash([8,6]); G.boite(c,30,40,500,300,22); c.stroke(); c.setLineDash([]); G.pastille(c,'RÉSEAU LOCAL du collège',150,40,CR.c,12.5);
 c.fillStyle=X.rgba(CR.web,.06); G.boite(c,560,40,240,300,22); c.fill(); nuageWeb(c,690,140,1.2); G.texte(c,'sites web',690,206,'#475569',12);
 pc(c,110,190,'poste'); switchR2(c,280,190); serveurR(c,280,80,'serveur',etape===1&&q>.9); boxR(c,530,190,etape===3);
 X.trace(c,[[140,190],[230,190]],'#cbd5e1',4); X.trace(c,[[280,178],[280,112]],'#cbd5e1',4); X.trace(c,[[330,190],[496,190]],'#cbd5e1',4); X.trace(c,[[564,190],[640,150]],'#cbd5e1',4);
 if(etape===1){ const pos=X.le_long([[140,190],[280,190],[280,112]],lisse(q)); paquet(c,pos[0],pos[1],'',CR.c); G.pastille(c,'trafic LOCAL : rapide, même sans internet',280,300,CR.c,13); }
 if(etape===2){ const pos=X.le_long([[140,190],[530,190],[640,150]],lisse(q)); paquet(c,pos[0],pos[1],'',CR.web); G.pastille(c,'trafic INTERNET : il FRANCHIT la box',400,300,CR.web,13); }
 if(etape===3){ X.verdict(c,330,60,true,13); G.texte(c,'le serveur répond',352,65,CR.ok,13,'left'); X.verdict(c,560,150,false,14); G.texte(c,'le web ne répond pas',690,250,CR.ko,13); G.pastille(c,'diagnostic : BOX en panne, réseau local innocent',400,300,CR.ko,13); } }
creerAnim('trajet','cvTrajet','capTrajet','ptsTrajet',[
 {dur:3600,caption:'STRUCTURE — Le poste, le switch et le serveur sont DANS le réseau local (le cadre pointillé). La box est à la frontière : derrière elle, internet.',draw(c,p,W,H,t){ sceneTrajet(c,W,H,t,0,p); }},
 {dur:5000,caption:'ACTION 1/2 — Ouvrir son dossier personnel : poste → switch → SERVEUR. Le message reste DANS le collège : c’est du trafic LOCAL — rapide, et ça marche même si internet est coupé !',draw(c,p,W,H,t){ sceneTrajet(c,W,H,t,1,p); }},
 {dur:5000,caption:'ACTION 2/2 — Ouvrir un site web : poste → switch → BOX… et la requête FRANCHIT la frontière vers internet. Sans box en état de marche, impossible de sortir !',draw(c,p,W,H,t){ sceneTrajet(c,W,H,t,2,p); }},
 {dur:6000,caption:'PROPRIÉTÉ — Deux mondes : le trafic LOCAL (fichiers, impressions) ne passe jamais par la box ; le trafic INTERNET doit franchir la box. D’où le diagnostic : « le serveur répond mais pas le web » = box en panne, réseau local innocent !',draw(c,p,W,H,t){ sceneTrajet(c,W,H,t,3,p); }},
]);

/* ====== ANIM 3 : CÂBLE OU WIFI ? ====== */
function tablette(c,x,y){ c.fillStyle='#0f172a'; G.boite(c,x-22,y-30,44,60,6); c.fill(); c.fillStyle='#c7d2fe'; G.boite(c,x-18,y-25,36,48,3); c.fill(); }
function borne(c,x,y,t,on){ c.fillStyle='#f8fafc'; G.boite(c,x-22,y-10,44,20,10); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#4ade80'; c.beginPath(); c.arc(x,y,3,0,7); c.fill(); if(on) for(let k=1;k<=3;k++){ c.strokeStyle=X.rgba(CR.web,.8-.2*k); c.lineWidth=2.5; c.beginPath(); c.arc(x,y,k*12+((t*20)%12),Math.PI*.15,Math.PI*.85); c.stroke(); } }
function sceneWifi(c,W,H,t,q,prop){ X.fond(c,W,H,'#eef2ff','#ffffff');
 [[30,'CÂBLE',CR.c],[200,'WIFI',CR.web]].forEach(([y,n,col],i)=>{ X.carte(c,16,y,788,150,'#e2e8f0',false,16,'rgba(255,255,255,.9)'); G.pastille(c,n,70,y,col,12.5);
  if(i===0){ pc(c,120,y+70,'poste'); switchR2(c,330,y+70); X.trace(c,[[150,y+70],[280,y+70]],'#94a3b8',5); if(q>0) X.flux(c,[[150,y+70],[280,y+70]],t*1.2,4,CR.c,4); }
  else { tablette(c,120,y+70); G.texte(c,'tablette',120,y+120,'#334155',12); borne(c,330,y+50,t,q>0); c.fillStyle='#d6d3d1'; c.fillRect(220,y+20,10,100); G.texte(c,'mur',225,y+138,'#78716c',11);
   if(q>0){ for(let k=0;k<5;k++){ const f=((t*.5+k/5)%1), x=320-180*f, yy=y+60+10*Math.sin(f*12); c.globalAlpha=f>.55&&k%2?.25:1; c.fillStyle=CR.web; c.beginPath(); c.arc(x,yy,4,0,7); c.fill(); c.globalAlpha=1; } G.texte(c,'30 tablettes se partagent la borne',560,y+118,'#64748b',12); } }
  const v=i===0?1:.42, prog=clamp(q*v*1.15); X.jauge(c,460,y+64,300,16,prog,col,'téléchargement',prog>=1?'terminé':Math.round(prog*100)+' %'); });
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'rapide, stable, fiable : postes fixes',560,150,CR.c,12.5); G.pastille(c,'liberté, aucun fil : tablettes, téléphones',560,320,CR.web,12.5); G.pastille(c,'un bon réseau utilise LES DEUX',410,190,'#0f172a',13); c.globalAlpha=1; } }
creerAnim('match','cvMatch','capMatch','ptsMatch',[
 {dur:3600,caption:'STRUCTURE — Deux façons de rejoindre le réseau : le poste par CÂBLE jusqu’au switch, la tablette par ONDES RADIO jusqu’à la borne wifi.',draw(c,p,W,H,t){ sceneWifi(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — Top départ : chacun télécharge LE MÊME fichier. Le câble file tout droit… le wifi avance moins vite : les ondes traversent les murs, se partagent entre 30 tablettes, et perdent des morceaux qu’il faut renvoyer.',draw(c,p,W,H,t){ sceneWifi(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Le câble gagne : rapide, stable, fiable — idéal pour les postes fixes. Le wifi gagne en liberté : aucun fil — idéal pour tablettes et téléphones. Un bon réseau utilise LES DEUX au bon endroit !',draw(c,p,W,H,t){ sceneWifi(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
