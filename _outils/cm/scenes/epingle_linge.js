/* ====== L'ÉPINGLE À LINGE ====== */
const EP={c:'#b45309',f:'#92400e',bois:'#e9c48a',boisF:'#c9974f',F:'#16a34a',R:'#dc2626'};
const PV=[420,200], PXCM=30;
function branche(c,haut){ const s=haut?-1:1; const ext=x=>x<=0?26:26+14*x/225, int=x=>x<=0?4:4+16*x/225;
 c.beginPath(); c.moveTo(-250,s*4); c.lineTo(-250,s*24); c.lineTo(-150,s*26); c.lineTo(-130,s*14); c.lineTo(-110,s*26); for(let x=0;x<=200;x+=25) c.lineTo(x,s*ext(x)); c.quadraticCurveTo(225,s*ext(225),225,s*(ext(225)-8)); c.lineTo(225,s*int(225)); c.lineTo(0,s*4); c.closePath();
 const g=c.createLinearGradient(0,s*4,0,s*40); g.addColorStop(0,'#f3d9a8'); g.addColorStop(1,EP.boisF); c.fillStyle=g; c.fill(); c.strokeStyle='#8a5a22'; c.lineWidth=1.8; c.stroke();
 c.strokeStyle='rgba(138,90,34,.25)'; c.lineWidth=1; for(let k=0;k<4;k++){ c.beginPath(); c.moveTo(-90+k*70,s*(12+k%2*5)); c.quadraticCurveTo(-50+k*70,s*(16+k%2*4),-10+k*70,s*(13+k%2*5)); c.stroke(); } }
/* a : demi-angle d'ouverture (rad) ; ecl : écartement vertical (vue éclatée) */
function epingle(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff'); const a=o.a||0, e=o.ecl||0;
 if(o.corde){ c.strokeStyle='#64748b'; c.lineWidth=3; c.beginPath(); c.moveTo(0,PV[1]-6); c.quadraticCurveTo(200,PV[1]+2,410,PV[1]-30); c.stroke(); }
 c.save(); c.translate(PV[0],PV[1]-e); c.rotate(a); branche(c,true); c.restore();
 c.save(); c.translate(PV[0],PV[1]+e); c.rotate(-a); branche(c,false); c.restore();
 // ressort
 c.save(); c.translate(PV[0],PV[1]); c.strokeStyle='#64748b'; c.lineWidth=3; for(let k=-2;k<=2;k++){ c.beginPath(); c.ellipse(k*4,0,7,16,0,0,7); c.stroke(); }
 c.restore();
 if(o.labels){ const L=[['branche en bois',250,PV[1]-90-e],['ressort : le pivot',PV[0],PV[1]-60-(e?0:0)],['branche en bois',250,PV[1]+95+e],['mâchoires',110,PV[1]+(e?0:55)]]; L.forEach(([n,x,y],i)=>{ if(i<o.labels) G.pastille(c,n,x,y,EP.f,12.5); }); }
 if(o.doigt){ const d=o.doigt*PXCM, F=o.F||1, L=24+F*7, ex=26+14*d/225; const yU=PV[1]-ex*Math.cos(a)+d*Math.sin(a), yD=PV[1]+ex*Math.cos(a)-d*Math.sin(a); const x=PV[0]+d*Math.cos(a);
  X.fl(c,x,yU-L-6,x,yU-4,EP.F,4,14); X.fl(c,x,yD+L+6,x,yD+4,EP.F,4,14); G.texte(c,'doigts',x+30,yU-L,EP.F,13,'left'); }
 if(o.ouvre){ const xm=PV[0]-200; const yU=PV[1]-4-200*Math.sin(a), yD=PV[1]+4+200*Math.sin(a); c.strokeStyle=EP.R; c.lineWidth=2; c.setLineDash([4,4]); c.beginPath(); c.moveTo(xm,yU); c.lineTo(xm,yD); c.stroke(); c.setLineDash([]); if(a>.05) G.texte(c,'ouverture',xm-50,PV[1]+5,EP.R,13); } }
creerAnim('pieces','cvPieces','capPieces','ptsPieces',[
 {dur:4600,caption:'Trois pièces seulement : deux branches en bois et un ressort.',
  draw(c,p,W,H,t){ epingle(c,W,H,t,{ecl:70,labels:Math.floor(p*4.5)}); }},
 {dur:3800,caption:'Le ressort serre les branches : c’est aussi le pivot autour duquel elles tournent.',
  draw(c,p,W,H,t){ epingle(c,W,H,t,{ecl:70*(1-lisse(sous(p,.1,.8))),labels:p>.85?4:0}); }},
 {dur:5200,caption:'On appuie derrière le pivot : les mâchoires s’ouvrent devant.',
  draw(c,p,W,H,t){ const a=.085*lisse(sous(p,.1,.6)); epingle(c,W,H,t,{a,doigt:5,F:1.5,ouvre:true}); }},
]);
/* balançoire */
function balancoire(c,W,H,t,o){ X.fond(c,W,H,'#f0f9ff','#ffffff'); const cx=410, cy=270, ang=o.ang||0;
 c.fillStyle='#e7e5e4'; c.fillRect(0,330,W,H); c.fillStyle='#475569'; c.beginPath(); c.moveTo(cx,cy+6); c.lineTo(cx-34,330); c.lineTo(cx+34,330); c.closePath(); c.fill();
 c.save(); c.translate(cx,cy); c.rotate(ang); const g=c.createLinearGradient(0,-8,0,8); g.addColorStop(0,'#f3d9a8'); g.addColorStop(1,EP.boisF); c.fillStyle=g; G.boite(c,-330,-8,660,16,6); c.fill(); c.strokeStyle='#8a5a22'; c.lineWidth=1.5; c.stroke();
 o.m.forEach(([pos,N,col])=>{ const x=pos*100, h=18+N/15; c.fillStyle=col; G.boite(c,x-26,-8-h,52,h,8); c.fill(); G.texte(c,N+' N',x,-8-h/2+5,'#fff',13);
  X.fl(c,x,-8-h-58,x,-8-h-4,EP.R,3,11);
  c.strokeStyle='#64748b'; c.lineWidth=1.5; c.setLineDash([3,3]); c.beginPath(); c.moveTo(x,12); c.lineTo(x,42); c.stroke(); c.setLineDash([]);
  X.fl(c,x/2,36,x,36,'#475569',1.8,8); X.fl(c,x/2,36,0,36,'#475569',1.8,8); G.texte(c,Math.abs(pos)+' m',x/2,56,'#334155',13); });
 c.restore(); }
creerAnim('regle','cvRegle','capRegle','ptsRegle',[
 {dur:4200,caption:'Deux poids égaux à la même distance du pivot : équilibre.',
  draw(c,p,W,H,t){ balancoire(c,W,H,t,{m:[[-2,300,'#2563eb'],[2,300,'#7c3aed']]}); }},
 {dur:6000,caption:'Un poids double doit se placer deux fois plus près du pivot.',
  draw(c,p,W,H,t){ const pos=2-lisse(sous(p,.35,.85)); const M=300*2-600*pos; balancoire(c,W,H,t,{ang:clamp(M/1200,-.14,.14),m:[[-2,300,'#2563eb'],[pos,600,'#dc2626']]}); }},
 {dur:4600,caption:'La règle : force × distance d’un côté = force × distance de l’autre.',
  draw(c,p,W,H,t){ balancoire(c,W,H,t,{m:[[-2,300,'#2563eb'],[1,600,'#dc2626']]}); X.carte(c,250,36,320,56,EP.c,true,16); G.texte(c,'300 × 2 = 600 × 1',410,72,EP.f,22); }},
]);
/* familles de leviers */
function levier(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff'); const y=210, x0=180, x1=640; const X0=v=>x0+(x1-x0)*v;
 c.fillStyle='#94a3b8'; G.boite(c,x0,y-7,x1-x0,14,7); c.fill();
 c.fillStyle='#334155'; c.beginPath(); c.moveTo(X0(o.p),y+7); c.lineTo(X0(o.p)-22,y+46); c.lineTo(X0(o.p)+22,y+46); c.closePath(); c.fill(); G.texte(c,'pivot',X0(o.p),y+66,'#334155',13);
 const fl=(v,col,txt,sens)=>{ const x=X0(v); if(sens>0){ X.fl(c,x,y-90,x,y-9,col,4,14); G.texte(c,txt,x,y-100,col,14); } else { X.fl(c,x,y+90,x,y+9,col,4,14); G.texte(c,txt,x,y+108,col,14); } };
 fl(o.r,EP.R,'résistance',o.rs); fl(o.f,EP.F,'effort',o.fs);
 X.carte(c,250,26,320,56,EP.c,true,16); G.texte(c,o.nom,410,60,EP.f,19); G.texte(c,o.ex,410,350,'#334155',15); }
creerAnim('familles','cvFamilles','capFamilles','ptsFamilles',[
 {dur:4200,caption:'Pivot au milieu : levier inter-appui. C’est le cas de l’épingle à linge.',
  draw(c,p,W,H,t){ levier(c,W,H,t,{p:.5,r:.05,f:.95,rs:1,fs:1,nom:'INTER-APPUI',ex:'épingle à linge, ciseaux, balançoire'}); }},
 {dur:4200,caption:'Résistance au milieu : levier inter-résistant. Il démultiplie l’effort.',
  draw(c,p,W,H,t){ levier(c,W,H,t,{p:.03,r:.4,f:.97,rs:1,fs:-1,nom:'INTER-RÉSISTANT',ex:'brouette, casse-noix, décapsuleur'}); }},
 {dur:4200,caption:'Effort au milieu : levier inter-moteur. Il donne de la précision, pas de la force.',
  draw(c,p,W,H,t){ levier(c,W,H,t,{p:.03,r:.97,f:.45,rs:1,fs:-1,nom:'INTER-MOTEUR',ex:'pince à épiler, canne à pêche, avant-bras'}); }},
]);
/* ====== SIMULATEUR ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const sD=document.getElementById('sDoigt'), msg=document.getElementById('simMsg');
 function draw(){ const d=+sD.value, F=24/d; sD.nextElementSibling.textContent=d+' cm'; c.setTransform(dpr,0,0,dpr,0,0);
  epingle(c,W,H,0,{a:.08,doigt:d,F:F/3,ouvre:true});
  X.carte(c,600,280,200,80,EP.c,false,16); G.texte(c,'effort du doigt',700,310,'#475569',13); G.texte(c,(Math.round(F*10)/10).toString().replace('.',',')+' N',700,342,EP.F,22);
  msg.textContent='Doigt à '+d+' cm du pivot : '+d+' × '+(Math.round(F*10)/10).toString().replace('.',',')+' = 24 N·cm, le couple du ressort.'; }
 sD.addEventListener('input',draw); draw(); document.fonts&&document.fonts.ready.then(draw); })();
