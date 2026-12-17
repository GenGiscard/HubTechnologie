/* ====== LA FERMETURE ÉCLAIR ====== */
const FE={c:'#b45309',f:'#92400e',rubG:'#2563eb',rubD:'#7c3aed',ok:'#16a34a',ko:'#dc2626'};
const ZX=410, PAS=16, N=21;
/* ys : position du curseur (y) ; au-dessous : fermé ; au-dessus : ouvert. tire : écart latéral imposé ; casse : indice de dent arrachée */
function dent(c,x,y,dir,col){ c.save(); c.translate(x,y); c.scale(dir,1); const g=c.createLinearGradient(0,-6,0,6); g.addColorStop(0,'#f1f5f9'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; G.boite(c,-2,-3.5,34,7,3); c.fill(); c.strokeStyle='#475569'; c.lineWidth=1.1; G.boite(c,-2,-3.5,34,7,3); c.stroke(); c.fillStyle='#64748b'; c.beginPath(); c.arc(26,0,2.4,0,7); c.fill(); c.restore(); }
function ecart(y,ys,o){ let s=y<ys-30?Math.min(130,(ys-30-y)*.55+24):y<ys+18?24*(ys+18-y)/48:0; if(o.tire&&y>ys+18&&o.casse!=null&&y<20+o.casse*PAS) s=Math.max(s,o.tire*60); return s; }
function fermeture(c,W,H,t,o){ X.fond(c,W,H,'#f8fafc','#ffffff'); const ys=o.ys;
 // rubans
 [[-1,FE.rubG],[1,FE.rubD]].forEach(([d,col])=>{ c.fillStyle=X.rgba(col,.2); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); for(let y=0;y<=H;y+=8){ const x=ZX+d*(26+ecart(y,ys,o)/2); y?c.lineTo(x,y):c.moveTo(x,y); } for(let y=H;y>=0;y-=8){ const x=ZX+d*(26+ecart(y,ys,o)/2+90); c.lineTo(x,y); } c.closePath(); c.fill(); c.stroke(); });
 let n=0;
 for(let k=0;k<N;k++){ const yl=20+k*PAS, yr=20+(k+.5)*PAS;
  if(!(o.casse===k)){ const s=ecart(yl,ys,o); dent(c,ZX-24-s/2,yl,1,FE.rubG); }
  const s2=ecart(yr,ys,o); dent(c,ZX+24+s2/2,yr,-1,FE.rubD); if(ecart(yl,ys,o)<1&&s2<1) n++; }
 // curseur
 if(ys<H+40){ c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=10; c.shadowOffsetY=3; const g=c.createLinearGradient(ZX-50,0,ZX+50,0); g.addColorStop(0,'#64748b'); g.addColorStop(.5,'#cbd5e1'); g.addColorStop(1,'#475569'); c.fillStyle=g;
  c.beginPath(); c.moveTo(ZX-56,ys-46); c.lineTo(ZX-18,ys-46); c.lineTo(ZX,ys-22); c.lineTo(ZX+18,ys-46); c.lineTo(ZX+56,ys-46); c.lineTo(ZX+34,ys+20); c.lineTo(ZX-34,ys+20); c.closePath(); c.fill(); c.restore();
  c.strokeStyle='#334155'; c.lineWidth=2; c.stroke(); c.fillStyle='#94a3b8'; G.boite(c,ZX+28,ys-14,64,22,10); c.fill(); c.strokeStyle='#334155'; c.stroke(); }
 if(o.tire){ X.fl(c,ZX-150,300,ZX-150-50*o.tire,300,FE.ko,4,14); X.fl(c,ZX+150,300,ZX+150+50*o.tire,300,FE.ko,4,14); }
 if(o.labels){ const L=[['dents',ZX-140,90],['ruban',ZX+190,250],['curseur',ZX-140,Math.min(ys,360)-30]]; L.forEach(([nm,x,y],i)=>{ if(i<o.labels) G.pastille(c,nm,x,y,FE.f,13); }); }
 return n; }
creerAnim('dedans','cvDedans','capDedans','ptsDedans',[
 {dur:4400,caption:'Deux rubans, chacun bordé de petites dents décalées d’un demi-pas.',
  draw(c,p,W,H,t){ fermeture(c,W,H,t,{ys:420,labels:Math.floor(p*3.5)}); }},
 {dur:6200,caption:'Le curseur monte : son canal en Y rapproche les dents, qui s’emboîtent une à une.',
  draw(c,p,W,H,t){ fermeture(c,W,H,t,{ys:410-330*lisse(sous(p,.05,.95)),labels:3}); }},
 {dur:6200,caption:'Il redescend : le coin central écarte les dents. Le même geste à l’envers.',
  draw(c,p,W,H,t){ fermeture(c,W,H,t,{ys:80+330*lisse(sous(p,.05,.95)),labels:3}); }},
]);
/* zoom sur trois dents */
function zoom(c,W,H,t,o){ X.fond(c,W,H,'#fff7ed','#ffffff'); const sep=o.sep||0, cx=410;
 for(let k=0;k<5;k++){ const left=k%2===0, y=70+k*48, on=k<o.nsep, s=(left?-1:1)*sep*(on?1:0), ang=on?(left?-.22:.22)*sep/60:0;
  c.save(); c.translate(cx+(left?-70:70)+s,y); c.rotate(ang); c.scale(left?1:-1,1);
  const g=c.createLinearGradient(0,-24,0,24); g.addColorStop(0,'#f1f5f9'); g.addColorStop(1,'#94a3b8'); c.fillStyle=g; G.boite(c,-110,-24,200,48,12); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; G.boite(c,-110,-24,200,48,12); c.stroke();
  if(k>0){ c.fillStyle=FE.c; c.beginPath(); c.ellipse(70,-24,18,12,0,Math.PI,0); c.fill(); }
  c.fillStyle='#fff7ed'; c.beginPath(); c.ellipse(70,24,18,12,0,Math.PI,2*Math.PI); c.fill(); c.strokeStyle='#475569'; c.lineWidth=1.5; c.beginPath(); c.ellipse(70,24,18,12,0,Math.PI,2*Math.PI); c.stroke();
  c.fillStyle=left?FE.rubG:FE.rubD; c.fillRect(-150,-28,40,56); c.restore(); }
 if(o.labels){ G.pastille(c,'bosse',640,100,FE.f,13); c.strokeStyle=FE.f; c.lineWidth=1.5; c.beginPath(); c.moveTo(600,100); c.lineTo(cx+8,112); c.stroke();
  G.pastille(c,'creux',180,40,FE.f,13); c.beginPath(); c.moveTo(214,44); c.lineTo(cx-10,90); c.stroke(); }
 if(o.tire){ X.fl(c,170,330,90,330,FE.ko,4,14); X.fl(c,650,330,730,330,FE.ko,4,14); X.verdict(c,410,340,true,15); G.texte(c,'chaque bosse est prise dans un creux : ça tient',410,372,FE.ok,14); }
 if(o.coin!=null){ c.fillStyle='#475569'; c.beginPath(); c.moveTo(410,o.coin+14); c.lineTo(390,o.coin-40); c.lineTo(430,o.coin-40); c.closePath(); c.fill(); G.texte(c,'coin du curseur',520,40,'#334155',13); } }
creerAnim('tient','cvTient','capTient','ptsTient',[
 {dur:4200,caption:'Chaque dent porte une bosse dessus et un creux dessous.',
  draw(c,p,W,H,t){ zoom(c,W,H,t,{labels:p>.3}); }},
 {dur:4600,caption:'On tire sur les côtés : les bosses restent coincées dans les creux. Ça tient.',
  draw(c,p,W,H,t){ zoom(c,W,H,t,{tire:true,sep:Math.sin(t*12)*1.5,nsep:4}); }},
 {dur:5600,caption:'Le coin du curseur incline les dents une à une : elles se dégagent sans forcer.',
  draw(c,p,W,H,t){ const q=lisse(sous(p,.05,.9)); zoom(c,W,H,t,{coin:40+q*230,sep:40,nsep:Math.min(5,Math.floor(q*5.4))}); }},
]);
/* ====== SIMULATEUR ====== */
(function(){ const cv=document.getElementById('cvSim'); const W=820,H=380,dpr=Math.min(2,devicePixelRatio||1)*1.25; cv.width=W*dpr; cv.height=H*dpr; const c=cv.getContext('2d');
 const sC=document.getElementById('sCur'), bT=document.getElementById('bTire'), bK=document.getElementById('bCasse'), msg=document.getElementById('simMsg'); let tire=0, casse=false, cible=0;
 bT.addEventListener('click',()=>{ cible=cible?0:1; bT.classList.toggle('on',!!cible); }); bK.addEventListener('click',()=>{ casse=!casse; bK.classList.toggle('on',casse); });
 function frame(){ tire+=(cible-tire)*.12; const ys=410-(+sC.value)/100*340; sC.nextElementSibling.textContent=sC.value+' %';
  c.setTransform(dpr,0,0,dpr,0,0); const n=fermeture(c,W,H,0,{ys,tire,casse:casse?12:null});
  X.carte(c,620,20,180,70,FE.c,false,16); G.texte(c,n+' paires',710,52,FE.f,20); G.texte(c,'emboîtées',710,76,'#64748b',12.5);
  msg.style.color=casse&&cible?'#b91c1c':'#334155';
  msg.textContent=casse&&cible?'Une dent manque : au-dessus d’elle, plus rien ne retient. La fermeture s’ouvre.':cible?'Fermée, elle résiste à la traction : les dents sont prises les unes dans les autres.':'Monte et descends le curseur.';
  requestAnimationFrame(frame); }
 requestAnimationFrame(frame); })();
