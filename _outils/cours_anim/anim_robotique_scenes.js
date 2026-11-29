/* ---------- éléments propres au cours Robotique & projet ---------- */
const CB3={c:'#0f766e',f:'#115e59',prog:'#7c3aed',ok:'#16a34a',ko:'#dc2626'};

/* ====== ANIM 1 : LA DÉMARCHE DE PROJET ====== */
const ETP=[['BESOIN','un problème réel'],['CAHIER DES CHARGES','critères, niveaux'],['CONCEPTION','solutions sur papier'],['PROTOTYPE','on fabrique'],['TEST','face aux critères'],['AMÉLIORER','on reboucle']];
function sceneProjet(c,W,H,t,n,prop){ X.fond(c,W,H,'#f0fdfa','#ffffff'); const cx=410, cy=200, rx=300, ry=130;
 c.strokeStyle='#ccfbf1'; c.lineWidth=12; c.beginPath(); c.ellipse(cx,cy,rx,ry,0,0,7); c.stroke();
 ETP.forEach(([a,b],i)=>{ const ang=-Math.PI/2+i*Math.PI/3, x=cx+rx*Math.cos(ang), y=cy+ry*Math.sin(ang), on=i<n; const col=i===4&&n>=5?(prop?CB3.ko:CB3.c):(i===5?'#ea580c':CB3.c);
  X.carte(c,x-82,y-28,164,56,on?col:'#e2e8f0',on&&i===n-1,14,on?'#fff':'#f8fafc'); if(on){ G.texte(c,a,x,y-2,col,13); G.texte(c,b,x,y+17,'#64748b',11.5); } if(i===4&&n>=5) X.verdict(c,x+78,y-24,false,11); });
 for(let i=0;i<6;i++){ const ang=-Math.PI/2+i*Math.PI/3+Math.PI/6, x=cx+rx*Math.cos(ang), y=cy+ry*Math.sin(ang), tx=-rx*Math.sin(ang), ty=ry*Math.cos(ang), d=Math.hypot(tx,ty); if(i<n-1||(prop&&i<6)) X.fl(c,x-tx/d*10,y-ty/d*10,x+tx/d*10,y+ty/d*10,i===5?'#ea580c':'#5eead4',3,10); }

 if(prop){ G.pastille(c,'test raté = on AMÉLIORE',cx,cy-10,'#ea580c',14); G.texte(c,'concevoir, c’est ITÉRER',cx,cy+26,CB3.f,16); } }
creerAnim('projet','cvProjet','capProjet','ptsProjet',[
 {dur:3000,caption:'STRUCTURE — Tout projet démarre par un BESOIN : un problème réel à résoudre.',draw(c,p,W,H,t){ sceneProjet(c,W,H,t,1,false); }},
 {dur:4400,caption:'ACTION — On écrit le CAHIER DES CHARGES, puis on CONÇOIT des solutions sur le papier.',draw(c,p,W,H,t){ sceneProjet(c,W,H,t,1+Math.min(2,1+Math.floor(p*2)),false); }},
 {dur:4400,caption:'ACTION — On fabrique un PROTOTYPE… et on le TESTE face aux critères du cahier des charges.',draw(c,p,W,H,t){ sceneProjet(c,W,H,t,3+Math.min(2,1+Math.floor(p*2)),false); }},
 {dur:5000,caption:'PROPRIÉTÉ — Un test raté n’est pas un échec : on AMÉLIORE et on reboucle. Concevoir, c’est itérer !',draw(c,p,W,H,t){ sceneProjet(c,W,H,t,6,true); }},
]);

/* ====== moteur commun : grille + robot + programme ====== */
const GX0=30, GY0=46, CEL=56, NCX=7, NCY=5, DIRS=[[1,0],[0,1],[-1,0],[0,-1]];
function grille(c,obst,etoile){ c.fillStyle='#f8fafc'; G.boite(c,GX0-8,GY0-8,NCX*CEL+16,NCY*CEL+16,14); c.fill(); c.strokeStyle='#e2e8f0'; c.lineWidth=1.5;
 for(let i=0;i<=NCX;i++){ c.beginPath(); c.moveTo(GX0+i*CEL,GY0); c.lineTo(GX0+i*CEL,GY0+NCY*CEL); c.stroke(); } for(let j=0;j<=NCY;j++){ c.beginPath(); c.moveTo(GX0,GY0+j*CEL); c.lineTo(GX0+NCX*CEL,GY0+j*CEL); c.stroke(); }
 (obst||[]).forEach(([i,j])=>{ G.caisse(c,GX0+i*CEL+CEL/2,GY0+j*CEL+CEL-6,40,36); });
 if(etoile){ const [i,j]=etoile, x=GX0+i*CEL+CEL/2, y=GY0+j*CEL+CEL/2; c.fillStyle='#facc15'; c.beginPath(); for(let k=0;k<10;k++){ const a=-Math.PI/2+k*Math.PI/5, r=k%2?8:18; c.lineTo(x+r*Math.cos(a),y+r*Math.sin(a)); } c.fill(); c.strokeStyle='#ca8a04'; c.lineWidth=1.5; c.stroke(); } }
function robot(c,x,y,ang,capteur){ c.save(); c.translate(x,y); c.rotate(ang); c.fillStyle='rgba(15,23,42,.2)'; G.boite(c,-19,-15,40,34,8); c.fill(); c.fillStyle='#0f766e'; G.boite(c,-20,-17,40,34,8); c.fill(); c.fillStyle='#111827'; c.fillRect(-14,-21,14,6); c.fillRect(-14,15,14,6);
 c.fillStyle='#ccfbf1'; G.boite(c,4,-10,12,20,4); c.fill(); c.fillStyle='#f59e0b'; c.beginPath(); c.moveTo(22,0); c.lineTo(14,-6); c.lineTo(14,6); c.fill();
 if(capteur){ c.fillStyle=capteur==='ok'?'rgba(239,68,68,.25)':'rgba(56,189,248,.25)'; c.beginPath(); c.moveTo(20,0); c.lineTo(60,-16); c.lineTo(60,16); c.fill(); } c.restore(); }
function etats(depart,actions){ const L=[{...depart}]; let s={...depart}; actions.forEach(a=>{ s={...s}; if(a==='A'){ s.i+=DIRS[s.d][0]; s.j+=DIRS[s.d][1]; } else if(a==='D') s.d=(s.d+1)%4; L.push(s); }); return L; }
function poseInterp(E,f){ const n=E.length-1, k=Math.min(n-1,Math.floor(f*n)), u=lisse(clamp(f*n-k)), a=E[k], b=E[k+1]||a; let da=b.d-a.d; if(da>2) da-=4; if(da<-2) da+=4;
 return {x:GX0+(a.i+(b.i-a.i)*u)*CEL+CEL/2, y:GY0+(a.j+(b.j-a.j)*u)*CEL+CEL/2, ang:(a.d+da*u)*Math.PI/2, k}; }
function programme(c,lignes,actif,titre){ X.carte(c,450,40,350,300,CB3.prog,false,18); G.texte(c,titre||'PROGRAMME',625,70,CB3.prog,14);
 lignes.forEach(([txt,ind],i)=>{ const y=104+i*38, on=actif===i; c.fillStyle=on?X.rgba(CB3.prog,.15):'#f8fafc'; G.boite(c,468+ind*22,y-18,314-ind*22,30,8); c.fill(); if(on){ c.strokeStyle=CB3.prog; c.lineWidth=2; c.stroke(); } G.texte(c,(i+1)+'',484+ind*22,y+3,'#94a3b8',12,'left'); G.texte(c,txt,504+ind*22,y+3,on?CB3.prog:'#334155',14,'left'); }); }

/* ====== ANIM 2 : LA SÉQUENCE ====== */
const SEQ_A=['A','A','D','A'], SEQ_E=etats({i:0,j:2,d:0},SEQ_A);
function sceneSeq(c,W,H,t,f0,f1,p,prop){ X.fond(c,W,H,'#f0fdfa','#ffffff'); grille(c,[],[2,3]);
 const tot=SEQ_E.length-1, f=(f0+(f1-f0)*p)/tot, pose=poseInterp(SEQ_E,Math.min(.999,f));
 // trace
 c.strokeStyle='rgba(15,118,110,.35)'; c.lineWidth=4; c.setLineDash([6,5]); c.beginPath(); for(let k=0;k<=pose.k;k++){ const s=SEQ_E[k]; const x=GX0+s.i*CEL+CEL/2, y=GY0+s.j*CEL+CEL/2; k?c.lineTo(x,y):c.moveTo(x,y); } c.lineTo(pose.x,pose.y); c.stroke(); c.setLineDash([]);
 robot(c,pose.x,pose.y,pose.ang);
 programme(c,[['avancer',0],['avancer',0],['tourner à droite',0],['avancer',0]],f1>0&&!prop?Math.min(3,Math.floor(f0+(f1-f0)*p)):-1);
 if(f1>=4&&p>.95) G.pastille(c,'objectif atteint !',625,300,CB3.ok,13); if(prop) G.pastille(c,'une à une, dans l’ORDRE écrit',625,300,CB3.prog,13); }
creerAnim('seq','cvSeq','capSeq','ptsSeq',[
 {dur:3000,caption:'STRUCTURE — Un programme de 4 instructions. Le robot doit rejoindre l’étoile.',draw(c,p,W,H,t){ sceneSeq(c,W,H,t,0,0,0,false); }},
 {dur:3000,caption:'ACTION — Instruction 1 : « avancer ». Le robot exécute, sans réfléchir.',draw(c,p,W,H,t){ sceneSeq(c,W,H,t,0,1,p,false); }},
 {dur:3000,caption:'ACTION — Instruction 2 : « avancer ». Toujours DANS L’ORDRE, une par une.',draw(c,p,W,H,t){ sceneSeq(c,W,H,t,1,2,p,false); }},
 {dur:4400,caption:'ACTION — Instructions 3 et 4 : « tourner à droite » puis « avancer ». Objectif atteint !',draw(c,p,W,H,t){ sceneSeq(c,W,H,t,2,4,p,false); }},
 {dur:4400,caption:'PROPRIÉTÉ — La SÉQUENCE : les instructions s’exécutent une à une, dans l’ordre exact où elles sont écrites.',draw(c,p,W,H,t){ sceneSeq(c,W,H,t,4,4,1,true); }},
]);

/* ====== ANIM 3 : LA BOUCLE ====== */
const BOU_A=[].concat(...Array(4).fill(['A','A','D'])), BOU_E=etats({i:1,j:1,d:0},BOU_A);
function sceneBou(c,W,H,t,f0,f1,p,prop){ X.fond(c,W,H,'#f0fdfa','#ffffff'); grille(c,[],null);
 const tot=BOU_E.length-1, g=f0+(f1-f0)*p, pose=poseInterp(BOU_E,Math.min(.999,g/tot));
 c.strokeStyle='rgba(15,118,110,.35)'; c.lineWidth=4; c.setLineDash([6,5]); c.beginPath(); for(let k=0;k<=pose.k;k++){ const s=BOU_E[k]; const x=GX0+s.i*CEL+CEL/2, y=GY0+s.j*CEL+CEL/2; k?c.lineTo(x,y):c.moveTo(x,y); } c.lineTo(pose.x,pose.y); c.stroke(); c.setLineDash([]);
 robot(c,pose.x,pose.y,pose.ang);
 const tour=Math.min(4,Math.floor(g/3)+1), ligne=f1>0&&!prop?1+Math.min(2,Math.floor(g%3)):-1;
 programme(c,[['répéter 4 fois :',0],['avancer',1],['avancer',1],['tourner à droite',1]],ligne);
 if(f1>0&&!prop) G.pastille(c,'tour n°'+Math.min(4,tour),625,260,CB3.prog,14);
 G.texte(c,'12 déplacements · 4 lignes',625,300,'#475569',13);
 if(prop) G.pastille(c,'plus court, plus lisible, plus facile à corriger',625,330,CB3.prog,12); }
creerAnim('boucle','cvBoucle','capBoucle','ptsBoucle',[
 {dur:3000,caption:'STRUCTURE — 12 déplacements à faire… mais seulement 4 lignes de programme, grâce à « répéter ».',draw(c,p,W,H,t){ sceneBou(c,W,H,t,0,0,0,false); }},
 {dur:4400,caption:'ACTION — Tour n°1 : avancer, avancer, tourner. La boucle exécute son contenu…',draw(c,p,W,H,t){ sceneBou(c,W,H,t,0,3,p,false); }},
 {dur:8000,caption:'ACTION — …et RECOMMENCE : tours 2, 3, 4. Même code, exécuté quatre fois.',draw(c,p,W,H,t){ sceneBou(c,W,H,t,3,12,p,false); }},
 {dur:4400,caption:'PROPRIÉTÉ — La BOUCLE évite de recopier le code : programme plus court, plus lisible, plus facile à corriger.',draw(c,p,W,H,t){ sceneBou(c,W,H,t,12,12,1,true); }},
]);

/* ====== ANIM 4 : LA CONDITION ====== */
const OBS=[[3,1]], COND_A=['A','A','D','A','A'], COND_E=etats({i:0,j:1,d:0},COND_A);
function sceneCond(c,W,H,t,f0,f1,p,prop){ X.fond(c,W,H,'#f0fdfa','#ffffff'); grille(c,f1>0||prop?OBS:[],[2,3]);
 if(f1===0&&!prop){ c.fillStyle='rgba(148,163,184,.25)'; G.boite(c,GX0+2*CEL,GY0,5*CEL,NCY*CEL,0); c.fill(); G.texte(c,'?',GX0+4.5*CEL,GY0+2.6*CEL,'#94a3b8',40); }
 const tot=COND_E.length-1, g=f0+(f1-f0)*p, pose=poseInterp(COND_E,Math.min(.999,g/tot)), k=Math.min(tot-1,Math.floor(g));
 const devant=COND_E[k]; const obstDevant=COND_A[k]==='D';
 c.strokeStyle='rgba(15,118,110,.35)'; c.lineWidth=4; c.setLineDash([6,5]); c.beginPath(); for(let q=0;q<=pose.k;q++){ const s=COND_E[q]; const x=GX0+s.i*CEL+CEL/2, y=GY0+s.j*CEL+CEL/2; q?c.lineTo(x,y):c.moveTo(x,y); } c.lineTo(pose.x,pose.y); c.stroke(); c.setLineDash([]);
 robot(c,pose.x,pose.y,pose.ang,f1>0&&!prop?(obstDevant?'ok':'libre'):null);
 const lig=f1>0&&!prop?(obstDevant?2:4):-1;
 programme(c,[['répéter jusqu’à l’étoile :',0],['SI obstacle devant',1],['ALORS tourner à droite',2],['SINON',1],['avancer',2]],lig);
 if(f1>0&&!prop) G.pastille(c,obstDevant?'obstacle : VRAI':'obstacle : FAUX',625,312,obstDevant?CB3.ko:CB3.ok,13);
 if(prop) G.pastille(c,'capteur + décision = robot AUTONOME',625,312,CB3.prog,13); }
creerAnim('cond','cvCond','capCond','ptsCond',[
 {dur:3000,caption:'STRUCTURE — Cette fois, personne ne connaît le terrain à l’avance. Le robot a un capteur d’obstacle.',draw(c,p,W,H,t){ sceneCond(c,W,H,t,0,0,0,false); }},
 {dur:4400,caption:'ACTION — À chaque pas, le robot TESTE : « obstacle devant ? ». Rien devant → SINON → il avance.',draw(c,p,W,H,t){ sceneCond(c,W,H,t,0,2,p,false); }},
 {dur:3600,caption:'ACTION — Il avance encore… et là : OBSTACLE détecté ! Condition VRAIE → ALORS → il tourne à droite.',draw(c,p,W,H,t){ sceneCond(c,W,H,t,2,3,p,false); }},
 {dur:4400,caption:'ACTION — Le chemin est libre à nouveau : il reprend sa route et atteint l’étoile.',draw(c,p,W,H,t){ sceneCond(c,W,H,t,3,5,p,false); }},
 {dur:4400,caption:'PROPRIÉTÉ — La CONDITION relie capteur et décision : le robot devient AUTONOME face à l’imprévu.',draw(c,p,W,H,t){ sceneCond(c,W,H,t,5,5,1,true); }},
]);
