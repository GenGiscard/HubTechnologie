/* ---------- éléments propres au cours Santé & technologie ---------- */
const CH={c:'#e11d48',f:'#9f1239',info:'#2563eb',ok:'#16a34a',num:'#7c3aed'};

/* ====== ANIM 1 : LA PROTHÈSE SUR MESURE ====== */
const POSTES_P=[['SCANNER','capture la forme'],['CAO','modélise, ajuste'],['IMPRESSION 3D','couche par couche'],['PATIENT','essaie, le juge final']];
function picPro(c,i,x,y,t,act){ c.save(); c.translate(x,y);
 if(i===0){ c.fillStyle='#f2c7a5'; G.boite(c,-10,-34,20,68,10); c.fill(); c.fillStyle='#334155'; G.boite(c,18,-14,22,28,5); c.fill(); if(act){ const yy=-30+((t*40)%60); c.strokeStyle='rgba(239,68,68,.8)'; c.lineWidth=2; c.beginPath(); c.moveTo(18,0); c.lineTo(-14,yy); c.lineTo(14,yy); c.closePath(); c.stroke(); } }
 else if(i===1){ c.fillStyle='#1e293b'; G.boite(c,-36,-26,72,48,5); c.fill(); c.strokeStyle='#a78bfa'; c.lineWidth=1.2; for(let k=-2;k<=2;k++){ c.beginPath(); c.ellipse(0,-2,10+(k%2)*2,20,0,0,7); c.stroke(); c.beginPath(); c.moveTo(-12,k*8-2); c.lineTo(12,k*8-2); c.stroke(); } c.fillStyle='#334155'; c.fillRect(-5,22,10,8); }
 else if(i===2){ c.fillStyle='#1e293b'; c.fillRect(-34,-34,6,64); c.fillRect(28,-34,6,64); c.fillRect(-34,-34,68,6); c.fillStyle='#334155'; c.fillRect(-34,26,68,6); const h=act?Math.min(40,(t*12)%44):20; c.fillStyle='#f97316'; for(let k=0;k<h;k+=4) c.fillRect(-10,24-k-4,20,3); c.fillStyle='#475569'; c.fillRect(-8+((t*30)%16)-8,22-h-14,16,10); }
 else { X.perso(c,0,34,.7,CH.c); c.fillStyle='#f97316'; G.boite(c,16,-10,12,40,5); c.fill(); }
 c.restore(); }
function scenePro(c,W,H,t,q,prop){ X.fond(c,W,H,'#fff1f2','#ffffff'); const xs=[110,310,510,710], y=170, k=q>0?Math.min(3,Math.floor(q*4)):-1;
 xs.forEach((x,i)=>{ const act=k===i||(q<=0&&!prop&&false); X.carte(c,x-86,y-80,172,170,act?(i<3?CH.num:CH.c):'#e2e8f0',act,18,'rgba(255,255,255,.95)'); picPro(c,i,x,y-14,t,act||prop); G.texte(c,POSTES_P[i][0],x,y+58,i<3?CH.num:CH.c,13.5); G.texte(c,POSTES_P[i][1],x,y+78,'#64748b',11.5); if(i<3) G.fleche(c,x+90,y,xs[i+1]-90,y,'#c4b5fd',5); });
 if(q>0){ const pos=X.le_long([[110,y-96],[710,y-96]],q); c.fillStyle=CH.num; c.beginPath(); c.arc(pos[0],pos[1],6,0,7); c.fill(); G.texte(c,'flux numérique',pos[0],pos[1]-12,CH.num,11); }
 if(prop){ c.strokeStyle=CH.c; c.lineWidth=3; c.setLineDash([7,5]); c.beginPath(); c.moveTo(710,y+94); c.quadraticCurveTo(410,y+170,118,y+96); c.stroke(); c.setLineDash([]); X.fl(c,140,y+104,110,y+92,CH.c,3,12); G.pastille(c,'serre ou blesse ? on RE-SCANNE',410,y+150,CH.c,13);
  G.pastille(c,'= TA chaîne numérique : CAO + impression 3D',410,40,CH.num,13); } }
creerAnim('prothese','cvProthese','capProthese','ptsProthese',[
 {dur:4400,caption:'STRUCTURE — Chaque corps est unique : une prothèse ne s’achète pas en rayon, elle se fabrique SUR MESURE. La chaîne complète tient en quatre postes : le scanner, l’ordinateur, l’imprimante 3D… et le patient.',draw(c,p,W,H,t){ scenePro(c,W,H,t,0,false); }},
 {dur:8000,caption:'ACTION — Le flux numérique circule : le SCAN capture la forme exacte du membre, la CAO modélise et ajuste, l’imprimante 3D matérialise couche par couche, puis viennent l’essayage et les réglages AVEC le patient — le juge final.',draw(c,p,W,H,t){ scenePro(c,W,H,t,Math.max(.01,p*.999),false); }},
 {dur:7600,caption:'PROPRIÉTÉ — Tu reconnais TA chaîne numérique : modélisation 3D + impression 3D, exactement tes séquences ! Le sur-mesure change tout : une prothèse d’enfant se réimprime à chaque poussée de croissance pour quelques euros de matière. Et si elle serre ou blesse : on RE-SCANNE et on ajuste.',draw(c,p,W,H,t){ scenePro(c,W,H,t,0,true); }},
]);

/* ====== ANIM 2 : LE PACEMAKER ====== */
function coeur(c,x,y,s,col){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=col; c.beginPath(); c.moveTo(0,18); c.bezierCurveTo(-34,-4,-20,-34,0,-16); c.bezierCurveTo(20,-34,34,-4,0,18); c.fill(); c.restore(); }
function ecg(c,x0,y0,w,t,lent,stim){ c.strokeStyle='#16a34a'; c.lineWidth=2.2; c.beginPath(); const per=lent?120:70; for(let x=0;x<=w;x+=2){ const u=((x+t*90)%per)/per; let y=0; if(u>.4&&u<.44) y=-6; else if(u>.47&&u<.5) y=-34; else if(u>.5&&u<.53) y=12; else if(u>.6&&u<.7) y=-8*Math.sin((u-.6)/.1*Math.PI); x?c.lineTo(x0+x,y0+y):c.moveTo(x0+x,y0+y); } c.stroke();
 if(stim){ c.strokeStyle='#f59e0b'; c.lineWidth=2.5; c.beginPath(); c.moveTo(x0+w-30,y0); c.lineTo(x0+w-30,y0-44); c.stroke(); } }
function scenePace(c,W,H,t,etape,q){ X.fond(c,W,H,'#fff1f2','#ffffff');
 // buste
 c.fillStyle='#fde4cf'; c.beginPath(); c.moveTo(80,370); c.quadraticCurveTo(70,120,190,90); c.quadraticCurveTo(250,80,310,90); c.quadraticCurveTo(430,120,420,370); c.fill(); c.fillStyle='#f2c7a5'; c.beginPath(); c.arc(250,50,34,0,7); c.fill();
 const lent=etape===1&&q<.55, stim=etape===1&&q>=.5&&q<.7, bat=1+.12*Math.max(0,Math.sin(t*(lent?4:7.5)));
 coeur(c,270,230,1.6*bat,stim?'#f59e0b':'#e11d48');
 c.fillStyle='#94a3b8'; G.boite(c,150,120,46,34,10); c.fill(); c.strokeStyle='#64748b'; c.lineWidth=1.5; c.stroke(); c.strokeStyle='#475569'; c.lineWidth=2.5; c.beginPath(); c.moveTo(186,148); c.bezierCurveTo(220,170,250,180,262,222); c.stroke(); G.texte(c,'25 g',173,141,'#fff',10);
 // panneau chaîne
 const B=[['ACQUÉRIR','le capteur écoute'],['TRAITER','« trop lent ! »'],['AGIR','impulsion électrique'],['TRANSMETTRE','données à l’hôpital']];
 const k=etape===1?Math.min(2,Math.floor(q*3.2)):-1;
 B.forEach(([n,s],i)=>{ if(i===3&&etape<2) return; const y=60+i*66, act=k===i||(etape===2); X.carte(c,470,y-26,320,54,i===3?CH.info:CH.c,act,14); G.texte(c,n,560,y-2,i===3?CH.info:CH.f,13.5); G.texte(c,s,690,y-2,'#475569',12.5); if(i<2||(i===2&&etape===2)) X.fl(c,630,y+30,630,y+38,'#fda4af',2.4,8); });
 X.carte(c,470,290,320,74,'#e2e8f0',false,12,'#052e16'); ecg(c,480,336,300,t,lent,stim); G.texte(c,lent?'rythme trop LENT':'rythme normal',630,308,lent?'#fca5a5':'#86efac',12);
 if(etape===0) G.pastille(c,'pile prévue pour ~10 ans',250,330,CH.f,12.5);
 if(etape===2){ X.fl(c,196,130,320,30,CH.info,2.6,10); G.pastille(c,'chaque nuit → hôpital',360,24,CH.info,12); G.pastille(c,'objet connecté VITAL : cybersécurité',250,330,CH.c,12); } }
creerAnim('pacemaker','cvPacemaker','capPacemaker','ptsPacemaker',[
 {dur:4400,caption:'STRUCTURE — Sous la clavicule, un boîtier de 25 grammes ; une sonde court jusqu’au cœur. Dedans : un CAPTEUR qui écoute chaque battement, un mini-ordinateur qui TRAITE, et un générateur d’impulsions prêt à AGIR. Pile prévue pour ~10 ans.',draw(c,p,W,H,t){ scenePace(c,W,H,t,0,p); }},
 {dur:8000,caption:'ACTION — Le cœur RALENTIT anormalement… Le capteur le détecte (ACQUÉRIR), le processeur compare au seuil (TRAITER : « trop lent ! »), le générateur envoie une impulsion électrique (AGIR)… et le cœur repart au bon rythme. Le tout en une fraction de seconde.',draw(c,p,W,H,t){ scenePace(c,W,H,t,1,p); }},
 {dur:7600,caption:'PROPRIÉTÉ — ACQUÉRIR → TRAITER → AGIR : le pacemaker est une chaîne d’information COMPLÈTE qui vit dans le corps. Version connectée, il ajoute TRANSMETTRE : chaque nuit, il envoie ses données à l’hôpital — l’anomalie est vue avant les symptômes. Un objet connecté vital… avec ses exigences de cybersécurité.',draw(c,p,W,H,t){ scenePace(c,W,H,t,2,p); }},
]);

/* ====== ANIM 3 : L'IMAGERIE MÉDICALE ====== */
function main(c,x,y,os){ if(!os){ c.fillStyle='#f2c7a5'; } else c.fillStyle='rgba(148,163,184,.35)'; G.boite(c,x-22,y-10,44,56,14); c.fill(); for(let k=0;k<4;k++) { G.boite(c,x-20+k*11,y-50,9,44,4.5); c.fill(); }
 if(os){ c.fillStyle='#f8fafc'; for(let k=0;k<4;k++){ c.fillRect(x-17+k*11,y-46,3,20); c.fillRect(x-17+k*11,y-24,3,16); c.fillRect(x-17+k*11,y-4,3,36); } } }
function sceneImg(c,W,H,t,etape){ X.fond(c,W,H,'#fff1f2','#ffffff');
 const P=[['RADIOGRAPHIE','rayons X'],['ÉCHOGRAPHIE','ultrasons'],['IRM','aimant géant']];
 P.forEach(([n,s],i)=>{ const x=20+i*265; X.carte(c,x,40,250,260,CH.c,etape===1,18,'rgba(255,255,255,.95)'); G.pastille(c,n,x+125,40,CH.c,13); G.texte(c,s,x+125,72,'#475569',12.5); });
 // radio : écran sombre, os blancs
 c.fillStyle=etape>=1?'#0f172a':'#e2e8f0'; G.boite(c,60,96,170,150,10); c.fill(); main(c,145,196,etape>=1); if(etape>=1){ for(let k=0;k<5;k++){ const yy=100+((t*80+k*30)%140); c.strokeStyle='rgba(250,204,21,.5)'; c.beginPath(); c.moveTo(70,yy); c.lineTo(220,yy); c.stroke(); } G.texte(c,'les os ARRÊTENT les rayons',145,272,'#334155',11.5); }
 // écho : sonde + ondes
 c.fillStyle='#fde4cf'; c.beginPath(); c.ellipse(410,220,90,56,0,Math.PI,0); c.fill(); c.fillStyle='#e2e8f0'; c.fillRect(320,220,180,20); c.fillStyle='#334155'; G.boite(c,398,120,24,44,6); c.fill();
 if(etape>=1){ for(let k=0;k<3;k++){ const r=((t*60+k*30)%90); c.strokeStyle=`rgba(37,99,235,${1-r/90})`; c.lineWidth=2; c.beginPath(); c.arc(410,166,r,.3*Math.PI,.7*Math.PI); c.stroke(); } c.fillStyle='rgba(225,29,72,.35)'; c.beginPath(); c.ellipse(410,206,24,12,0,0,7); c.fill(); G.texte(c,'l’ÉCHO dessine l’image, sans danger',410,272,'#334155',11.5); }
 // IRM : anneau
 c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(675,175,72,0,7); c.fill(); c.fillStyle='#fff'; c.beginPath(); c.arc(675,175,40,0,7); c.fill(); c.fillStyle='#cbd5e1'; c.fillRect(600,190,150,14);
 if(etape>=1){ c.strokeStyle='rgba(124,58,237,.6)'; c.lineWidth=2; for(let k=0;k<3;k++){ c.beginPath(); c.ellipse(675,175,52+k*8,52+k*8,t+k,0,Math.PI*1.2); c.stroke(); } G.texte(c,'les atomes « répondent » : ZÉRO rayon X',675,272,'#334155',11.5); }
 if(etape===2){ G.pastille(c,'os cassé',145,330,CH.c,13); G.pastille(c,'bébé à surveiller',410,330,CH.c,13); G.pastille(c,'cerveau en détail',675,330,CH.c,13); G.pastille(c,'pacemaker : attention à l’aimant !',675,366,'#dc2626',11.5); G.texte(c,'le bon capteur dépend du BESOIN',410,368,'#475569',13); } }
creerAnim('imagerie','cvImagerie','capImagerie','ptsImagerie',[
 {dur:4400,caption:'STRUCTURE — Trois cabines, trois technologies pour voir l’intérieur du corps sans l’ouvrir : la RADIOGRAPHIE et ses rayons X, l’ÉCHOGRAPHIE et ses ultrasons, l’IRM et son aimant géant.',draw(c,p,W,H,t){ sceneImg(c,W,H,t,0); }},
 {dur:8400,caption:'ACTION — Trois principes physiques : les RAYONS X traversent la chair mais sont ARRÊTÉS par les os (l’ombre des os fait l’image). Les ULTRASONS rebondissent sur les organes : l’écho dessine l’image, sans aucun danger. L’IRM fait « répondre » les atomes avec un champ magnétique : détails extrêmes, ZÉRO rayon X.',draw(c,p,W,H,t){ sceneImg(c,W,H,t,1); }},
 {dur:8400,caption:'PROPRIÉTÉ — À chaque question son outil : un os cassé → radiographie (rapide, mais rayons X à doser). Un bébé à surveiller → échographie (inoffensive). Le cerveau en détail → IRM (précise, sans rayons X, mais lente, bruyante… et interdite avec un pacemaker : l’aimant !). Le bon capteur dépend du besoin — comme toujours en technologie.',draw(c,p,W,H,t){ sceneImg(c,W,H,t,2); }},
]);
