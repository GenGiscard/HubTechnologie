/* ---------- éléments propres au cours Internet & cybersécurité ---------- */
const CW={c:'#0369a1',f:'#075985',p:['#ea580c','#16a34a','#7c3aed'],ko:'#dc2626',ok:'#16a34a'};
function ordi(c,x,y,nom,col='#334155'){ c.fillStyle=col; G.boite(c,x-30,y-22,60,40,5); c.fill(); c.fillStyle='#bae6fd'; G.boite(c,x-26,y-18,52,30,3); c.fill(); c.fillStyle=col; c.fillRect(x-5,y+18,10,8); G.boite(c,x-18,y+25,36,5,2); c.fill(); G.texte(c,nom,x,y+50,'#0f172a',13); }
function serv(c,x,y,nom){ c.fillStyle='#1e293b'; G.boite(c,x-26,y-34,52,68,6); c.fill(); for(let k=0;k<4;k++){ c.fillStyle='#334155'; c.fillRect(x-20,y-28+k*15,40,10); c.fillStyle='#4ade80'; c.beginPath(); c.arc(x+13,y-23+k*15,2.2,0,7); c.fill(); } G.texte(c,nom,x,y+54,'#0f172a',13); }
function routeur(c,x,y,act){ c.save(); c.shadowColor=act?'rgba(3,105,161,.5)':'rgba(15,23,42,.15)'; c.shadowBlur=act?14:8; c.fillStyle=act?'#0369a1':'#475569'; c.beginPath(); c.arc(x,y,16,0,7); c.fill(); c.restore(); c.strokeStyle='#fff'; c.lineWidth=2; c.beginPath(); c.moveTo(x-8,y-4); c.lineTo(x+8,y-4); c.moveTo(x+8,y+4); c.lineTo(x-8,y+4); c.stroke(); c.fillStyle='#fff'; c.beginPath(); c.moveTo(x+8,y-8); c.lineTo(x+12,y-4); c.lineTo(x+8,y); c.moveTo(x-8,y); c.lineTo(x-12,y+4); c.lineTo(x-8,y+8); c.fill(); }
function paquetN(c,x,y,n,col){ G.halo(c,x,y,22,X.rgba(col,.4)); c.fillStyle=col; G.boite(c,x-13,y-10,26,20,5); c.fill(); G.texte(c,String(n),x,y+5,'#fff',13); }

/* ====== ANIM 1 : LES PAQUETS ====== */
const RN={A:[260,100],B:[260,280],C:[410,190],D:[560,100],E:[560,280]};
const LIENS=[['A','C'],['A','D'],['B','C'],['B','E'],['C','D'],['C','E'],['D','E'],['A','B']];
const CL0=[80,190], SV0=[740,190];
const CHEM=[[CL0,RN.A,RN.D,SV0],[CL0,RN.A,RN.C,RN.E,SV0],[CL0,RN.B,RN.E,SV0]];
const CHEM_PANNE=[[CL0,RN.A,RN.D,SV0],[CL0,RN.A,RN.C,RN.D,SV0],[CL0,RN.B,RN.E,SV0]];
function scenePaq(c,W,H,t,etape,q){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 const panne=etape>=2; X.trace(c,[CL0,RN.A],'#cbd5e1',3); X.trace(c,[CL0,RN.B],'#cbd5e1',3); X.trace(c,[RN.D,SV0],'#cbd5e1',3); X.trace(c,[RN.E,SV0],'#cbd5e1',3);
 LIENS.forEach(([a,b])=>{ const brk=panne&&a==='C'&&b==='E'; X.trace(c,[RN[a],RN[b]],brk?'#fca5a5':'#cbd5e1',3,brk?[6,5]:null); if(brk){ const m=[(RN.C[0]+RN.E[0])/2,(RN.C[1]+RN.E[1])/2]; X.verdict(c,m[0],m[1],false,12); } });
 Object.entries(RN).forEach(([k,[x,y]])=>routeur(c,x,y,etape>=1)); ordi(c,CL0[0],CL0[1],'client'); serv(c,SV0[0],SV0[1],'serveur');
 if(etape===0) G.pastille(c,'un MAILLAGE : plusieurs routes possibles',410,40,CW.c,13);
 if(etape>=1&&etape<=2){ const ch=etape===2?CHEM_PANNE:CHEM; ch.forEach((pts,i)=>{ const f=clamp(q*1.3-i*.15); if(f>0&&f<1){ const pos=X.le_long(pts,lisse(f)); paquetN(c,pos[0],pos[1],i+1,CW.p[i]); } else if(f>=1) paquetN(c,SV0[0]+50,SV0[1]-40+i*26,i+1,CW.p[i]); }); if(etape===1&&q<.2){ G.pastille(c,'message découpé en 3 paquets',190,330,CW.c,13); } if(etape===2) G.pastille(c,'liaison en PANNE : on contourne',410,350,CW.ko,13); }
 if(etape===3){ [1,2,3].forEach((n,i)=>paquetN(c,SV0[0]-24+i*26,SV0[1]-62,n,CW.p[i])); G.pastille(c,'RÉASSEMBLÉS dans l’ordre',640,330,CW.ok,13); G.pastille(c,'aucune route n’est indispensable : Internet est ROBUSTE',360,40,CW.c,13); } }
creerAnim('paq','cvPaq','capPaq','ptsPaq',[
 {dur:3400,caption:'STRUCTURE — Un CLIENT, un SERVEUR… et entre les deux, un MAILLAGE de routeurs reliés par plusieurs routes possibles.',draw(c,p,W,H,t){ scenePaq(c,W,H,t,0,p); }},
 {dur:6000,caption:'ACTION — Le message est DÉCOUPÉ en 3 paquets numérotés. Chacun voyage SEUL, de routeur en routeur… pas forcément par le même chemin !',draw(c,p,W,H,t){ scenePaq(c,W,H,t,1,p); }},
 {dur:6000,caption:'ACTION — Une liaison tombe en PANNE ! Pas de panique : les routeurs aiguillent les paquets par les routes restantes.',draw(c,p,W,H,t){ scenePaq(c,W,H,t,2,p); }},
 {dur:5000,caption:'PROPRIÉTÉ — Les paquets arrivent (même en panne !) et sont RÉASSEMBLÉS dans l’ordre. Ce maillage rend Internet ROBUSTE : aucune route n’est indispensable.',draw(c,p,W,H,t){ scenePaq(c,W,H,t,3,p); }},
]);

/* ====== ANIM 2 : LE DNS ====== */
function annuaire(c,x,y){ c.fillStyle='#7c3aed'; G.boite(c,x-34,y-40,68,80,6); c.fill(); c.fillStyle='#ede9fe'; G.boite(c,x-26,y-32,52,64,3); c.fill(); c.fillStyle='#7c3aed'; for(let k=0;k<5;k++) c.fillRect(x-20,y-24+k*11,k%2?30:40,4); G.texte(c,'serveur DNS',x,y+62,'#0f172a',13); G.texte(c,'(l’annuaire)',x,y+80,'#64748b',11.5); }
function sceneDns(c,W,H,t,etape,q){ X.fond(c,W,H,'#f0f9ff','#ffffff'); const moi=[140,180], dns=[410,90], site=[680,180];
 ordi(c,moi[0],moi[1],'toi'); annuaire(c,dns[0],dns[1]); serv(c,site[0],site[1],'serveur du site'); G.texte(c,'92.243.16.108',site[0],site[1]+72,'#64748b',11.5);
 X.trace(c,[[170,160],[370,100]],'#e2e8f0',3); X.trace(c,[[170,180],[650,180]],'#e2e8f0',3);
 c.fillStyle='#fff'; G.boite(c,40,270,300,34,17); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; c.stroke(); G.texte(c,etape>=1?'estic.fr':'',60,292,'#0f172a',14,'left');
 if(etape===1){ const pos=X.le_long([[170,160],[370,100]],lisse(q)); G.pastille(c,'estic.fr = ?',pos[0],pos[1]-14,CW.c,12.5); }
 if(etape===2){ const pos=X.le_long([[370,100],[170,160]],lisse(q)); G.pastille(c,'92.243.16.108',pos[0],pos[1]-14,'#7c3aed',12.5); if(q>.9) G.pastille(c,'ta machine sait OÙ frapper',410,250,'#7c3aed',13); }
 if(etape===3){ const f=lisse(q); const pos=X.le_long([[170,180],[650,180]],Math.min(1,f*1.6)); G.pastille(c,'→ 92.243.16.108',pos[0],pos[1]-16,CW.c,12); if(f>.65){ const p2=X.le_long([[650,196],[170,196]],sous(f,.65,1)); c.fillStyle='#fff'; G.boite(c,p2[0]-16,p2[1]-12,32,24,3); c.fill(); c.strokeStyle=CW.c; c.stroke(); G.texte(c,'page',p2[0],p2[1]+4,CW.c,9); }
  G.pastille(c,'sans DNS : retenir les numéros de TOUS les sites !',410,300,CW.ko,12.5); } }
creerAnim('dns','cvDns','capDns','ptsDns',[
 {dur:3000,caption:'STRUCTURE — Toi, le serveur DNS (l’annuaire), et le serveur du site que tu veux visiter.',draw(c,p,W,H,t){ sceneDns(c,W,H,t,0,p); }},
 {dur:4000,caption:'ACTION — Tu tapes « estic.fr ». Ta machine demande d’abord au DNS : « quelle est son adresse IP ? »',draw(c,p,W,H,t){ sceneDns(c,W,H,t,1,p); }},
 {dur:4000,caption:'ACTION — Le DNS répond : « estic.fr = 92.243.16.108 ». Maintenant ta machine sait OÙ frapper.',draw(c,p,W,H,t){ sceneDns(c,W,H,t,2,p); }},
 {dur:5000,caption:'PROPRIÉTÉ — La vraie connexion part vers l’adresse IP, et la page arrive. Sans DNS, il faudrait retenir les numéros de TOUS les sites du monde !',draw(c,p,W,H,t){ sceneDns(c,W,H,t,3,p); }},
]);

/* ====== ANIM 3 : LE CHIFFREMENT ====== */
function espion(c,x,y){ c.fillStyle='#1f2937'; c.beginPath(); c.arc(x,y-30,14,0,7); c.fill(); G.boite(c,x-18,y-16,36,36,10); c.fill(); c.fillStyle='#111827'; G.boite(c,x-16,y-36,32,8,3); c.fill(); c.fillStyle='#f8fafc'; c.beginPath(); c.arc(x-6,y-31,3,0,7); c.arc(x+6,y-31,3,0,7); c.fill(); G.texte(c,'l’espion',x,y+40,'#475569',12); }
function cadenas(c,x,y,col,ouvert){ c.strokeStyle=col; c.lineWidth=3; c.beginPath(); c.arc(x,y-6,7,Math.PI,ouvert?Math.PI*1.7:0); c.stroke(); c.fillStyle=col; G.boite(c,x-10,y-6,20,15,3); c.fill(); }
function sceneChif(c,W,H,t,etape,q){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 ordi(c,110,130,'Alice'); serv(c,710,130,'le site'); X.trace(c,[[140,130],[680,130]],'#cbd5e1',4); espion(c,410,270); X.trace(c,[[410,134],[410,226]],'#fca5a5',2,[4,4]);
 if(etape===0) G.pastille(c,'Wi-Fi public : quelqu’un ÉCOUTE la ligne',410,40,CW.ko,13);
 if(etape===1||etape===2){ const pos=X.le_long([[140,130],[680,130]],lisse(q)), clair=etape===1, txt=clair?'motdepasse123':'x7#Kq!9zP@2v';
  G.pastille(c,txt,pos[0],pos[1]-26,clair?CW.ko:CW.ok,13); c.fillStyle='#fff'; G.boite(c,40,24,clair?150:160,30,15); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; c.stroke(); if(!clair) cadenas(c,62,42,CW.ok,false); G.texte(c,clair?'http://…':'https://…',clair?60:78,45,clair?CW.ko:CW.ok,13,'left');
  if(q>.4){ X.bulle(c,560,230,clair?200:180,36,clair?'« motdepasse123 » !':'charabia…',clair?CW.ko:'#64748b',14,'bas'); } }
 if(etape===3){ c.fillStyle='#fff'; G.boite(c,250,36,320,40,20); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; c.stroke(); cadenas(c,280,58,CW.ok,false); G.texte(c,'https://site-sur.fr',300,62,'#0f172a',15,'left');
  G.pastille(c,'vérifie le CADENAS avant de taper un mot de passe',410,200,CW.ok,13); G.texte(c,'seul le destinataire sait décoder',410,170,'#334155',14); } }
creerAnim('chif','cvChif','capChif','ptsChif',[
 {dur:3400,caption:'STRUCTURE — Alice envoie son mot de passe au site… mais quelqu’un ÉCOUTE la ligne (Wi-Fi public, par exemple).',draw(c,p,W,H,t){ sceneChif(c,W,H,t,0,p); }},
 {dur:5000,caption:'ACTION — SANS chiffrement (http) : le message passe EN CLAIR. L’espion lit tout : « motdepasse123 » !',draw(c,p,W,H,t){ sceneChif(c,W,H,t,1,p); }},
 {dur:5000,caption:'ACTION — AVEC chiffrement (https) : le message est transformé en code illisible AVANT de partir. L’espion ne voit que du charabia.',draw(c,p,W,H,t){ sceneChif(c,W,H,t,2,p); }},
 {dur:5000,caption:'PROPRIÉTÉ — Le CHIFFREMENT protège les données en transit : seul le destinataire sait décoder. Vérifie toujours le cadenas avant de taper un mot de passe !',draw(c,p,W,H,t){ sceneChif(c,W,H,t,3,p); }},
]);
