/* ====== LA CHASSE D'EAU ====== */
const CE={c:'#b45309',f:'#92400e',eau:'#38bdf8',eauF:'#0284c7',ok:'#16a34a',ko:'#dc2626'};
const TK={x0:200,x1:620,y0:60,y1:330}, PIV=[262,104], LBR=230;
/* niveau : y de la surface ; stopY : niveau d'arrêt ; ouv : ouverture forcée (sinon calculée) */
function reservoir(c,W,H,t,o){ X.fond(c,W,H,'#f0f9ff','#ffffff'); const lv=o.niveau, stop=o.stopY??118;
 // eau
 const g=c.createLinearGradient(0,lv,0,TK.y1); g.addColorStop(0,'rgba(56,189,248,.55)'); g.addColorStop(1,'rgba(2,132,199,.65)'); c.fillStyle=g;
 c.beginPath(); c.moveTo(TK.x0,TK.y1); c.lineTo(TK.x0,lv); for(let x=TK.x0;x<=TK.x1;x+=10) c.lineTo(x,lv+Math.sin(x/22+t*3)*2); c.lineTo(TK.x1,TK.y1); c.closePath(); c.fill();
 // réservoir
 c.strokeStyle='#334155'; c.lineWidth=5; c.beginPath(); c.moveTo(TK.x0,TK.y0); c.lineTo(TK.x0,TK.y1); c.lineTo(TK.x1,TK.y1); c.lineTo(TK.x1,TK.y0); c.stroke();
 // trop-plein
 const tpx=560; c.fillStyle='#e2e8f0'; c.fillRect(tpx-9,90,18,TK.y1-90); c.strokeStyle='#64748b'; c.lineWidth=2; c.strokeRect(tpx-9,90,18,TK.y1-90);
 if(o.deborde){ c.fillStyle=CE.eau; for(let k=0;k<5;k++){ const yy=90+((t*120+k*40)%240); c.beginPath(); c.arc(tpx,yy,3,0,7); c.fill(); } }
 // vidange
 const vx=470; c.fillStyle='#94a3b8'; c.fillRect(vx-16,TK.y1,32,34); const lev=o.vidange?14:0; c.fillStyle='#475569'; G.boite(c,vx-22,TK.y1-12-lev,44,12,4); c.fill(); c.fillRect(vx-2,TK.y1-60-lev,4,48);
 if(o.vidange){ c.fillStyle=CE.eau; for(let k=0;k<6;k++){ const yy=TK.y1+((t*200+k*12)%40); c.fillRect(vx-10+((k*7)%20),yy,4,8); } }
 // arrivée d'eau + robinet
 c.fillStyle='#94a3b8'; c.fillRect(140,84,80,14); c.fillStyle='#64748b'; G.boite(c,218,76,40,30,6); c.fill();
 // flotteur : son centre suit la surface, accroché au bras de levier
 const dy=clamp(lv-PIV[1],-LBR+10,LBR-10); const fx=PIV[0]+Math.sqrt(LBR*LBR-dy*dy), fy=PIV[1]+dy;
 const ouv=o.ouv??clamp((lv-stop)/36)*(o.fuite?.85:1)+(o.fuite?.15:0);
 c.strokeStyle='#475569'; c.lineWidth=5; c.lineCap='round'; c.beginPath(); c.moveTo(PIV[0],PIV[1]); c.lineTo(fx,fy); c.stroke();
 c.fillStyle='#fff'; c.beginPath(); c.arc(PIV[0],PIV[1],7,0,7); c.fill(); c.strokeStyle='#1f2937'; c.lineWidth=2.5; c.stroke();
 const gf=c.createRadialGradient(fx-8,fy-8,4,fx,fy,28); gf.addColorStop(0,'#fde68a'); gf.addColorStop(1,'#f59e0b'); c.fillStyle=gf; c.beginPath(); c.ellipse(fx,fy,34,22,0,0,7); c.fill(); c.strokeStyle='#92400e'; c.lineWidth=2; c.stroke();
 // clapet (tige courte qui pousse sur le robinet)
 c.fillStyle=ouv>.02?CE.ok:CE.ko; G.boite(c,236,106,10,8+ (1-ouv)*0,3); c.fill();
 if(ouv>.02){ c.fillStyle='rgba(56,189,248,.85)'; const w=3+9*ouv; for(let k=0;k<8;k++){ const yy=114+((t*260+k*30)%Math.max(20,lv-114)); c.beginPath(); c.ellipse(241,yy,w/2,5,0,0,7); c.fill(); } }
 if(o.labels){ const L=[['robinet',238,46],['pivot',PIV[0]-6,136],['tige',(PIV[0]+fx)/2,(PIV[1]+fy)/2-18],['flotteur',fx+64,fy-30],['trop-plein',660,120],['soupape de vidange',vx+120,TK.y1-28]];
  L.forEach(([n,x,y],i)=>{ if(i<o.labels) G.pastille(c,n,x,y,CE.f,12.5); }); }
 if(o.jauge!=null){ X.jauge(c,660,330,140,10,ouv,CE.eauF,'débit d’entrée',Math.round(ouv*100)+' %'); }
 return {ouv,fy}; }
creerAnim('dedans','cvDedans','capDedans','ptsDedans',[
 {dur:5200,caption:'Quatre pièces utiles : flotteur, tige, pivot, robinet. Plus le trop-plein et la vidange.',
  draw(c,p,W,H,t){ reservoir(c,W,H,t,{niveau:118,labels:Math.floor(p*7.5)}); }},
 {dur:5600,caption:'On tire la chasse : le réservoir se vide, le flotteur descend, le robinet s’ouvre.',
  draw(c,p,W,H,t){ reservoir(c,W,H,t,{niveau:118+180*lisse(sous(p,.1,.85)),vidange:p<.92,jauge:1}); }},
 {dur:7600,caption:'L’eau remonte, le flotteur aussi : le robinet se ferme peu à peu, puis s’arrête.',
  draw(c,p,W,H,t){ const k=1-Math.pow(1-sous(p,0,.9),2); reservoir(c,W,H,t,{niveau:298-180*k,jauge:1}); if(p>.92) G.pastille(c,'arrêt au bon niveau',410,40,CE.ok,14); }},
]);
/* boucle de régulation */
function boucle(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff');
 const B=[['NIVEAU D’EAU','ce qu’on veut régler',410,52],['FLOTTEUR','mesurer',680,170],['TIGE + PIVOT','transmettre',410,290],['ROBINET','agir sur le débit',140,170]];
 const E=['la grandeur réglée','capteur de niveau','programme','électrovanne'];
 B.forEach(([a,b,x,y],i)=>{ const on=i<o.n; X.carte(c,x-105,y-30,210,60,on?CE.c:'#e2e8f0',o.hl===i,16,on?'#fff':'#f8fafc'); if(on){ G.texte(c,a,x,y-3,CE.f,15); G.texte(c,o.elec&&i?E[i]:b,x,y+18,o.elec&&i?'#2563eb':'#64748b',12.5); } });
 const A=[[515,70,640,138],[680,202,520,282],[300,282,145,202],[140,138,300,70]];
 A.forEach((q,i)=>{ if(i<o.n-1||(o.n>=4&&i===3)) X.fl(c,...q,CE.c,2.6,12); });
 if(o.jeton){ const P=[[410,82],[680,140],[680,200],[410,260],[140,200],[140,140],[410,82]]; const q=X.le_long(P,(t*.25)%1); G.halo(c,q[0],q[1],22,'rgba(14,165,233,.5)'); c.fillStyle=CE.eauF; c.beginPath(); c.arc(q[0],q[1],8,0,7); c.fill(); }
 if(o.n>=4) G.texte(c,'boucle fermée',410,176,CE.f,16); if(o.elec) G.pastille(c,'même schéma en électronique',410,354,'#2563eb',13); }
creerAnim('boucle','cvBoucle','capBoucle','ptsBoucle',[
 {dur:5600,caption:'Le niveau fait bouger le flotteur, qui pousse la tige, qui ferme le robinet.',
  draw(c,p,W,H,t){ boucle(c,W,H,t,{n:1+Math.floor(sous(p,0,.85)*3.99)}); }},
 {dur:6400,caption:'Le robinet change le niveau, qui revient au flotteur : la boucle est fermée.',
  draw(c,p,W,H,t){ boucle(c,W,H,t,{n:4,jeton:true}); }},
 {dur:5200,caption:'En électronique, le même schéma : capteur, programme, électrovanne.',
  draw(c,p,W,H,t){ boucle(c,W,H,t,{n:4,elec:true}); }},
]);
/* ====== SIMULATEUR ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const msg=document.getElementById('simMsg'), sl=document.getElementById('regl'), bF=document.getElementById('bFuite');
 let lv=118, vid=false, fuite=false, perdu=0, last=performance.now();
 const cm=y=>(TK.y1-y)/270*25, litres=y=>Math.round(40*15*cm(y)/100)/10;
 const stopY=()=>TK.y1-(+sl.value)/25*270;
 sl.addEventListener('input',()=>{ sl.nextElementSibling.textContent=sl.value+' cm'; });
 document.getElementById('bTire').addEventListener('click',()=>{ vid=true; });
 bF.addEventListener('click',()=>{ fuite=!fuite; perdu=0; bF.classList.toggle('on',fuite); });
 function frame(ts){ const dt=Math.min(.05,(ts-last)/1000); last=ts; const t=ts/1000;
  c.setTransform(dpr,0,0,dpr,0,0); c.clearRect(0,0,W,H);
  const sY=stopY(), over=lv<=94;
  const r=reservoir(c,W,H,t,{niveau:lv,stopY:sY,vidange:vid,fuite,deborde:over&&fuite,jauge:1});
  let q=r.ouv*90; if(vid) q-=260; if(over) { q=Math.min(q,0); if(fuite) perdu+=r.ouv*90*dt*0.02; }
  lv=clamp(lv-q*dt,90,TK.y1-6); if(vid&&lv>=TK.y1-8) vid=false;
  c.strokeStyle=CE.c; c.setLineDash([6,5]); c.lineWidth=2; c.beginPath(); c.moveTo(TK.x0-30,sY); c.lineTo(TK.x0,sY); c.stroke(); c.setLineDash([]); G.texte(c,'arrêt',TK.x0-36,sY+4,CE.f,12,'right');
  G.texte(c,litres(lv).toFixed(1).replace('.',',')+' L dans le réservoir',710,60,'#0f172a',14);
  msg.style.color=fuite?'#b91c1c':'#334155';
  msg.textContent=fuite?(over?'Le clapet fuit : l’eau part sans arrêt dans le trop-plein. '+perdu.toFixed(1).replace('.',',')+' L perdus.':'Le clapet fuit : il ne se ferme jamais complètement.')
   :vid?'Vidange en cours…':r.ouv>.02?'Remplissage : le robinet se ferme à mesure que le flotteur monte.':'Arrêté à '+litres(lv).toFixed(1).replace('.',',')+' L. Règle le flotteur et recommence.';
  requestAnimationFrame(frame); }
 sl.dispatchEvent(new Event('input')); requestAnimationFrame(frame); })();
