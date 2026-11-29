/* ---------- éléments propres au cours Modélisation & simulation ---------- */
const CM3={c:'#0369a1',f:'#075985',ok:'#16a34a',warn:'#ea580c',ko:'#dc2626'};
function arbre(c,x,y,s){ c.fillStyle='#78350f'; c.fillRect(x-3*s,y-30*s,6*s,30*s); c.fillStyle='#16a34a'; c.beginPath(); c.arc(x,y-38*s,18*s,0,7); c.arc(x-12*s,y-28*s,12*s,0,7); c.arc(x+12*s,y-28*s,12*s,0,7); c.fill(); }
function oiseau(c,x,y){ c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(x-8,y); c.quadraticCurveTo(x-4,y-6,x,y); c.quadraticCurveTo(x+4,y-6,x+8,y); c.stroke(); }
function appuiTri(c,x,y){ c.fillStyle='#64748b'; c.beginPath(); c.moveTo(x,y); c.lineTo(x-16,y+24); c.lineTo(x+16,y+24); c.closePath(); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(x-22,y+26); c.lineTo(x+22,y+26); c.stroke(); for(let k=-2;k<=2;k++){ c.beginPath(); c.moveTo(x+k*8,y+26); c.lineTo(x+k*8-6,y+32); c.stroke(); } }

/* ====== ANIM 1 : LE MODÈLE ====== */
function sceneModele(c,W,H,t,q,prop){ const d=1-lisse(q); G.ciel(c,W,H);
 if(d>0){ c.globalAlpha=d; G.nuages(c,W,t,40); G.eau(c,0,W,280,H,t); c.fillStyle='#86efac'; c.fillRect(0,250,140,130); c.fillRect(680,250,140,130); arbre(c,60,250,1.2); arbre(c,760,250,1.1);
  oiseau(c,300+((t*30)%200),70); oiseau(c,340+((t*30)%200),90); G.appui(c,300,212); G.appui(c,520,212); c.fillStyle='#a8a29e'; c.fillRect(110,196,600,18); c.strokeStyle='#475569'; c.lineWidth=2; for(let x=120;x<710;x+=20){ c.beginPath(); c.moveTo(x,196); c.lineTo(x,176); c.stroke(); } c.beginPath(); c.moveTo(110,176); c.lineTo(710,176); c.stroke();
  G.camion(c,260+((t*40)%200),196,1); c.globalAlpha=1; }
 if(q>0){ c.globalAlpha=lisse(q); const y=200; c.fillStyle='#94a3b8'; G.boite(c,150,y-10,520,20,4); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.stroke(); appuiTri(c,180,y+10); appuiTri(c,640,y+10);
  G.fleche(c,410,y-110,410,y-14,CM3.ko,6); G.pastille(c,'POUTRE',300,y+46,CM3.c,13); G.pastille(c,'2 APPUIS',640,y+70,'#475569',13); G.pastille(c,'CHARGE',470,y-80,CM3.ko,13); c.globalAlpha=1; }
 if(q>0&&q<1) G.texte(c,'on jette ce qui ne compte pas : oiseaux, arbres, rambardes…',410,40,'#334155',14);
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'un MODÈLE = une représentation SIMPLIFIÉE pour UNE question',410,40,CM3.f,13); G.pastille(c,'autre question (bruit ? corrosion ?) → autre modèle',410,330,CM3.warn,13); c.globalAlpha=1; } }
creerAnim('modele','cvModele','capModele','ptsModele',[
 {dur:4000,caption:'STRUCTURE — Le pont RÉEL : rambardes, voitures, arbres, oiseaux, rivière… Des milliers de détails. La question de l’ingénieur : « va-t-il tenir sous la charge ? »',draw(c,p,W,H,t){ sceneModele(c,W,H,t,0,0); }},
 {dur:6400,caption:'ACTION — On SIMPLIFIE : on jette tout ce qui ne compte pas pour la question (les oiseaux ne font pas plier un pont !). Il reste : une POUTRE, deux APPUIS, une CHARGE.',draw(c,p,W,H,t){ sceneModele(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Un MODÈLE = une représentation SIMPLIFIÉE, construite pour UNE question. Autre question (le bruit ? la corrosion ?) → autre modèle ! Simplifier n’est pas tricher : c’est choisir ce qui compte.',draw(c,p,W,H,t){ sceneModele(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LE CRASH VIRTUEL ====== */
function couleurCharge(f){ return f<.5?melange3('#16a34a','#f59e0b',f/.5):melange3('#f59e0b','#dc2626',(f-.5)/.5); }
function melange3(a,b,k){ const A=parseInt(a.slice(1),16),B=parseInt(b.slice(1),16); const r=(A>>16)+((B>>16)-(A>>16))*k, g=(A>>8&255)+((B>>8&255)-(A>>8&255))*k, bl=(A&255)+((B&255)-(A&255))*k; return `rgb(${r|0},${g|0},${bl|0})`; }
function sceneCrash(c,W,H,t,charge,casse,prop){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 // écran de logiciel
 c.fillStyle='#0f172a'; G.boite(c,20,20,780,340,16); c.fill(); c.strokeStyle='rgba(148,163,184,.12)'; c.lineWidth=1; for(let x=40;x<800;x+=30){ c.beginPath(); c.moveTo(x,30); c.lineTo(x,350); c.stroke(); } for(let y=40;y<350;y+=30){ c.beginPath(); c.moveTo(30,y); c.lineTo(790,y); c.stroke(); }
 const x0=150, x1=670, y=200, f=clamp(charge/40), fl=60*f*f+(casse?0:0), col=couleurCharge(f);
 appuiTri(c,x0,y+8); appuiTri(c,x1,y+8);
 if(!casse){ c.strokeStyle=col; c.lineWidth=16; c.lineCap='round'; c.beginPath(); for(let x=x0;x<=x1;x+=5){ const u=(x-x0)/(x1-x0); const yy=y+fl*Math.sin(Math.PI*u); x===x0?c.moveTo(x,yy):c.lineTo(x,yy); } c.stroke(); c.lineCap='butt'; }
 else { const ch=sous(casse,0,1); [[x0,410-x0-6,1],[x1,-(x1-410-6),-1]].forEach(([px,L,sd])=>{ c.save(); c.translate(px,y); c.rotate(sd*.3*ch); c.strokeStyle='#dc2626'; c.lineWidth=16; c.lineCap='round'; c.beginPath(); c.moveTo(0,0); c.lineTo(L,0); c.stroke(); c.restore(); }); for(let k=0;k<8;k++){ c.fillStyle='#fca5a5'; c.beginPath(); c.arc(410+(k-4)*8*ch,y+60+k*4*ch,3,0,7); c.fill(); } }
 if(!casse&&!prop){ G.fleche(c,410,y-120,410,y-14+fl*.9,'#f8fafc',6); G.texte(c,Math.round(charge)+' t',430,y-100,'#f8fafc',22,'left'); }
 // légende couleur
 const g=c.createLinearGradient(560,0,760,0); g.addColorStop(0,'#16a34a'); g.addColorStop(.5,'#f59e0b'); g.addColorStop(1,'#dc2626'); c.fillStyle=g; G.boite(c,560,50,200,12,6); c.fill(); G.texte(c,'tranquille',560,80,'#86efac',11,'left'); G.texte(c,'danger',760,80,'#fca5a5',11,'right');
 if(casse) G.pastille(c,'40 t : RUPTURE… dans l’ordinateur seulement',410,320,'#dc2626',13.5,'#1e293b');
 if(prop){ c.fillStyle='#facc15'; G.boite(c,250,250,320,90,12); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=4; G.boite(c,256,256,308,78,9); c.stroke(); G.texte(c,'13 t',410,300,'#0f172a',28); G.texte(c,'40 t ÷ 3 (sécurité) ≈ 13 t',410,326,'#0f172a',13);
  G.pastille(c,'sans risque · presque gratuit · rejouable',410,46,'#0369a1',13,'#1e293b'); } }
creerAnim('crash','cvCrash','capCrash','ptsCrash',[
 {dur:4000,caption:'STRUCTURE — Le modèle du pont est prêt : poutre, appuis. On va le CHARGER virtuellement, tonne par tonne, et observer la flexion. Coût de l’essai : zéro pont cassé.',draw(c,p,W,H,t){ sceneCrash(c,W,H,t,0,0,false); }},
 {dur:6400,caption:'ACTION — La charge monte : 10 t… 25 t… 35 t… La poutre fléchit de plus en plus, la couleur passe du vert (tranquille) à l’orange (ça travaille) puis au ROUGE (danger).',draw(c,p,W,H,t){ sceneCrash(c,W,H,t,35*lisse(p),0,false); }},
 {dur:5000,caption:'ACTION (suite) — 40 tonnes : RUPTURE virtuelle ! La poutre casse… dans l’ordinateur seulement. On vient d’apprendre la limite exacte du pont sans mettre personne en danger.',draw(c,p,W,H,t){ p<.3?sceneCrash(c,W,H,t,35+5*p/.3,0,false):sceneCrash(c,W,H,t,40,lisse(sous(p,.3,.6)),false); }},
 {dur:6400,caption:'PROPRIÉTÉ — La simulation prédit la rupture SANS casser de vrai pont : sans risque, presque gratuit, et rejouable à l’infini. Reste à en tirer la charge d’usage : rupture ÷ coefficient de sécurité (3) → 13 t maxi affichées à l’entrée !',draw(c,p,W,H,t){ sceneCrash(c,W,H,t,0,0,true); }},
]);

/* ====== ANIM 3 : LA BOUCLE DE L'INGÉNIEUR ====== */
const VERS=[['v1','casse à 30 t','trop faible',false],['v2','tient 60 t','trop lourde',false],['v3','45 t, légère','validée en virtuel',true]];
function sceneBoucleS(c,W,H,t,q,prop){ X.fond(c,W,H,'#f0f9ff','#ffffff'); const cx=210, cy=190, R=120;
 const E=['MODÉLISER','SIMULER','ANALYSER','CORRIGER'], k=q>0?Math.floor((t*1.3)%4):-1;
 c.strokeStyle='#bae6fd'; c.lineWidth=10; c.beginPath(); c.arc(cx,cy,R,0,7); c.stroke();
 E.forEach((n,i)=>{ const a=-Math.PI/2+i*Math.PI/2, x=cx+R*Math.cos(a), y=cy+R*Math.sin(a); X.carte(c,x-62,y-20,124,40,CM3.c,k===i,12); G.texte(c,n,x,y+5,CM3.f,12.5); });
 for(let i=0;i<4;i++){ const a=-Math.PI/2+i*Math.PI/2+Math.PI/4, x=cx+R*Math.cos(a), y=cy+R*Math.sin(a), tx=-Math.sin(a), ty=Math.cos(a); X.fl(c,x-tx*9,y-ty*9,x+tx*9,y+ty*9,'#38bdf8',3,9); }
 G.texte(c,'dans l’ordinateur',cx,cy+5,'#64748b',12.5);
 const nv=prop?3:(q>0?Math.min(3,1+Math.floor(q*3)):0);
 VERS.slice(0,nv).forEach(([v,r,j,ok],i)=>{ const y=70+i*74; X.carte(c,400,y-28,260,58,ok?CM3.ok:CM3.ko,false,12); G.texte(c,v,428,y+6,ok?CM3.ok:CM3.ko,18); G.texte(c,r,540,y-2,'#0f172a',13); G.texte(c,j,540,y+18,ok?CM3.ok:CM3.ko,12); X.verdict(c,640,y-14,ok,10); });
 if(nv===3&&!prop) G.pastille(c,'trois versions, zéro copeau',530,300,CM3.c,13);
 if(prop){ G.fleche(c,664,214,700,214,CM3.ok,5); X.carte(c,704,170,100,90,CM3.warn,true,14); X.lignes(c,['ESSAI','RÉEL'],754,206,CM3.warn,14,20); G.pastille(c,'simuler PRÉDIT, l’essai PROUVE',530,330,CM3.warn,14); } }
creerAnim('boucle','cvBoucle','capBoucle','ptsBoucle',[
 {dur:4000,caption:'STRUCTURE — La boucle de l’ingénieur : MODÉLISER, SIMULER, ANALYSER le résultat… et CORRIGER le modèle avant de recommencer. Tout se joue dans l’ordinateur.',draw(c,p,W,H,t){ sceneBoucleS(c,W,H,t,0,false); }},
 {dur:8000,caption:'ACTION — Version 1 : la passerelle casse à 30 t → trop faible. On CORRIGE (poutre plus épaisse) et on re-simule : v2 tient 60 t mais pèse trop → on allège ailleurs… v3 : 45 t, légère. Trois versions, zéro copeau !',draw(c,p,W,H,t){ sceneBoucleS(c,W,H,t,Math.max(.01,p*.999),false); }},
 {dur:6400,caption:'PROPRIÉTÉ — On itère VIRTUELLEMENT et on ne fabrique qu’à la fin… mais la boucle ne se termine JAMAIS sans l’ESSAI RÉEL : c’est lui qui valide que le modèle disait vrai. Simuler prédit, l’essai prouve.',draw(c,p,W,H,t){ sceneBoucleS(c,W,H,t,1,true); }},
]);
