/* ====== LE THERMOSTAT DE RADIATEUR (tête à cire) ====== */
const TH={c:'#b45309',f:'#92400e',chaud:'#dc2626',froid:'#2563eb',ok:'#16a34a',cire:'#f5c542'};
/* dil : dilatation de la cire (0 → 1) ; le clapet ferme quand dil = 1 */
function tete(c,t,o){ const dil=clamp(o.dil), ouv=1-dil, x=o.x??300, k=o.k??1; c.save(); c.translate(x,o.y??0); c.scale(k,k); c.translate(-300,0);
 // tuyau et siège
 const gp=c.createLinearGradient(0,280,0,330); gp.addColorStop(0,'#cbd5e1'); gp.addColorStop(1,'#94a3b8'); c.fillStyle=gp; c.fillRect(40,280,520,50); c.fillStyle='#fff7ed'; c.fillRect(40,288,520,34);
 c.fillStyle='#94a3b8'; c.fillRect(290,288,20,10); c.fillRect(290,312,20,10); c.fillRect(250,288,10,34); c.fillRect(340,288,10,34); c.fillRect(250,288,100,4);
 // particules d'eau chaude
 const n=Math.round(3+9*ouv); c.fillStyle='rgba(220,38,38,.75)'; for(let i=0;i<n;i++){ const xx=40+((t*(60+140*ouv)+i*520/n)%520); const yy=305+Math.sin(i*1.7)*8; if(xx>250&&xx<350) continue; c.beginPath(); c.arc(xx,yy,3.4,0,7); c.fill(); }
 if(ouv>.03){ c.fillStyle='rgba(220,38,38,.6)'; for(let i=0;i<3;i++){ const yy=292+((t*80*ouv+i*10)%28); c.beginPath(); c.arc(300,yy,2.6,0,7); c.fill(); } }
 // corps de robinet
 c.fillStyle='#cbd5e1'; G.boite(c,262,216,76,72,8); c.fill(); c.strokeStyle='#64748b'; c.lineWidth=2; c.stroke();
 // tête en plastique
 c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=12; c.fillStyle='#fff'; G.boite(c,225,40,150,180,26); c.fill(); c.restore(); c.strokeStyle='#94a3b8'; c.lineWidth=2; G.boite(c,225,40,150,180,26); c.stroke();
 c.fillStyle='#f1f5f9'; G.boite(c,240,56,120,148,18); c.fill();
 // cire
 const hc=40+dil*38; const gc=c.createLinearGradient(0,66,0,66+hc); gc.addColorStop(0,'#fde68a'); gc.addColorStop(1,'#eab308'); c.fillStyle=gc; G.boite(c,262,66,76,hc,14); c.fill(); c.strokeStyle='#a16207'; c.lineWidth=2; c.stroke();
 // pointeau
 const yb=66+hc; const yclap=yb+136; c.fillStyle='#475569'; c.fillRect(295,yb,10,yclap-yb);
 // ressort entre la butée fixe (y 200) et la collerette
 const col=yb+56; c.fillStyle='#334155'; c.fillRect(282,col,36,6); c.fillRect(270,198,60,5);
 c.strokeStyle='#64748b'; c.lineWidth=2; c.beginPath(); for(let i=0;i<=12;i++){ const yy=col+6+(198-col-6)*i/12; c.lineTo(300+(i%2?-15:15),yy); } c.stroke();
 // clapet
 c.fillStyle=TH.f; G.boite(c,284,Math.min(yclap,282),32,8,3); c.fill();
 if(o.labels){ const L=[['capsule de cire : mesure',470,90],['pointeau',150,150],['ressort de rappel',470,175],['clapet',150,262],['eau chaude du radiateur',150,352]];
  L.forEach(([n,xx,yy],i)=>{ if(i<o.labels) G.pastille(c,n,xx,yy,TH.f,12.5); }); }
 c.restore(); }
function radiateurTemp(c,t,T,ouv){ for(let k=0;k<6;k++){ const g=c.createLinearGradient(0,150,0,330); g.addColorStop(0,X.rgba('#ef4444',.25+.6*ouv)); g.addColorStop(1,X.rgba('#b91c1c',.3+.5*ouv)); c.fillStyle=g; G.boite(c,600+k*24,150,18,180,6); c.fill(); }
 if(ouv>.1){ c.strokeStyle=X.rgba('#ef4444',.5*ouv); c.lineWidth=3; for(let k=0;k<3;k++){ const ph=(t*1.1+k*.33)%1; c.globalAlpha=1-ph; c.beginPath(); for(let s=0;s<=28;s+=3) c.lineTo(625+k*40+Math.sin(s/6+t*4)*5,140-ph*70-s); c.stroke(); } c.globalAlpha=1; }
 X.carte(c,630,20,170,60,TH.c,false,14); G.texte(c,'pièce : '+T.toFixed(1).replace('.',',')+' °C',715,57,'#0f172a',16); }
creerAnim('dedans','cvDedans','capDedans','ptsDedans',[
 {dur:5600,caption:'Une capsule de cire, un pointeau, un ressort, un clapet. Pas de pile, pas de fil.',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#f8fafc','#ffffff'); tete(c,t,{dil:.2,labels:Math.floor(p*6.5)}); }},
 {dur:6400,caption:'La pièce se réchauffe : la cire se dilate, pousse le pointeau, le clapet se ferme.',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#f8fafc','#ffffff'); const d=.2+.78*lisse(sous(p,.1,.9)); tete(c,t,{dil:d}); radiateurTemp(c,t,17+3.6*d,1-d); }},
 {dur:6400,caption:'La pièce refroidit : la cire se rétracte, le ressort remonte le pointeau, l’eau repasse.',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#f8fafc','#ffffff'); const d=.98-.6*lisse(sous(p,.1,.9)); tete(c,t,{dil:d}); radiateurTemp(c,t,17+3.6*d,1-d); }},
]);
function graphe(c,x,y,w,h,pts,o){ c.fillStyle='#fff'; G.boite(c,x,y,w,h,12); c.fill(); c.strokeStyle='#e2e8f0'; c.lineWidth=1.5; c.stroke();
 const Y=T=>y+h-12-(T-o.min)/(o.max-o.min)*(h-24);
 (o.lignes||[]).forEach(([v,col,n])=>{ c.strokeStyle=col; c.setLineDash([8,5]); c.lineWidth=1.6; c.beginPath(); c.moveTo(x+8,Y(v)); c.lineTo(x+w-8,Y(v)); c.stroke(); c.setLineDash([]); if(n) G.pastille(c,n,x+w-80,Y(v)-15,col,12); });
 pts.forEach(s=>{ c.strokeStyle=s.col||TH.c; c.lineWidth=3; c.beginPath(); s.p.forEach((T,i)=>{ const xx=x+8+i*(w-16)/(o.n-1); i?c.lineTo(xx,Y(T)):c.moveTo(xx,Y(T)); }); c.stroke(); });
 if(o.titre) G.texte(c,o.titre,x+12,y+20,'#475569',12.5,'left'); }
/* robinet proportionnel : ouverture = consigne + 0,5 − T, bornée entre 0 et 1 */
function serie(n,cons,T0,Te){ const P=[]; let T=T0; for(let i=0;i<n;i++){ const ouv=clamp(cons+.5-T); T+=.45*ouv-.012*(T-Te); P.push(T); } return P; }
creerAnim('mythe','cvMythe','capMythe','ptsMythe',[
 {dur:4400,caption:'Deux pièces identiques à 15 °C. L’une réglée sur 3 (20 °C), l’autre sur 5 (24 °C).',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#fff7ed','#ffffff'); graphe(c,40,30,740,320,[],{min:14,max:26,n:120,titre:'température de la pièce au fil du temps',lignes:[[20,TH.ok,'réglage 3'],[24,TH.chaud,'réglage 5']]}); }},
 {dur:6000,caption:'Au début, les deux robinets sont grands ouverts : les courbes sont identiques.',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#fff7ed','#ffffff'); const A=serie(120,20,15,8), B=serie(120,24,15,8), k=Math.max(2,Math.floor(lisse(p)*26)); graphe(c,40,30,740,320,[{p:B.slice(0,k),col:TH.chaud},{p:A.slice(0,k),col:TH.ok}],{min:14,max:26,n:120,titre:'température de la pièce au fil du temps',lignes:[[20,TH.ok,'réglage 3'],[24,TH.chaud,'réglage 5']]}); }},
 {dur:6400,caption:'Sur 5, la pièce ne chauffe pas plus vite : elle monte juste plus haut, et coûte plus.',
  draw(c,p,W,H,t){ X.fond(c,W,H,'#fff7ed','#ffffff'); const A=serie(120,20,15,8), B=serie(120,24,15,8), k=Math.max(26,Math.floor(26+lisse(p)*94)); graphe(c,40,30,740,320,[{p:B.slice(0,k),col:TH.chaud},{p:A.slice(0,k),col:TH.ok}],{min:14,max:26,n:120,titre:'température de la pièce au fil du temps',lignes:[[20,TH.ok,'réglage 3'],[24,TH.chaud,'réglage 5']]}); X.tampon(c,560,280,'PLUS CHER',TH.chaud,sous(p,.6,.85),-.08,20); }},
]);
/* ====== SIMULATEUR ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const sC=document.getElementById('sCons'), sE=document.getElementById('sExt'), bF=document.getElementById('bFen'), msg=document.getElementById('simMsg');
 let T=16, fen=false, hist=[], last=performance.now(), acc=0, ouv=1;
 const consDe=v=>[0,16,18,20,22,24][v];
 const lab=()=>{ sC.nextElementSibling.textContent=sC.value+' (≈ '+consDe(+sC.value)+' °C)'; sE.nextElementSibling.textContent=sE.value+' °C'; };
 [sC,sE].forEach(s=>s.addEventListener('input',lab)); bF.addEventListener('click',()=>{ fen=!fen; bF.classList.toggle('on',fen); });
 function frame(ts){ const dt=Math.min(.05,(ts-last)/1000); last=ts; acc+=dt; const cons=consDe(+sC.value), Te=+sE.value;
  while(acc>.05){ acc-=.05; ouv=clamp(cons+.5-T); T+=.05*ouv-.0016*(T-Te)-(fen?.03:0); hist.push(T); if(hist.length>360) hist.shift(); }
  c.setTransform(dpr,0,0,dpr,0,0); X.fond(c,W,H,'#f8fafc','#ffffff');
  tete(c,ts/1000,{dil:1-ouv,x:150,y:20,k:.62});
  X.carte(c,40,270,220,90,TH.c,false,16); G.texte(c,'robinet ouvert à',150,302,'#475569',13); G.texte(c,Math.round(ouv*100)+' %',150,340,ouv>.05?TH.chaud:'#64748b',26);
  graphe(c,290,20,510,340,[{p:hist}],{min:Math.min(cons-5,...hist)-.5,max:cons+2.5,n:360,titre:'température de la pièce : '+T.toFixed(1).replace('.',',')+' °C',lignes:[[cons,TH.ok,'réglage']]});
  msg.textContent=fen?'Fenêtre ouverte : la cire se rétracte, le robinet s’ouvre en grand pour compenser.':ouv>.97?'Pièce froide : robinet grand ouvert.':'Près du réglage, le robinet n’est ouvert qu’en partie : '+Math.round(ouv*100)+' %.';
  requestAnimationFrame(frame); }
 lab(); requestAnimationFrame(frame); })();
