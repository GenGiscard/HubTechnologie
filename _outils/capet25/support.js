/* Support du sujet 2025 : cisaille CNT4 (vue de côté schématique) */
(function(){
'use strict';
const D=K.D, PI=Math.PI;
const SUP=window.SUP={};
function shade(hex,k){ const n=parseInt(hex.slice(1),16); let r=n>>16,g=n>>8&255,b=n&255; const f=v=>Math.round(k>0?v+(255-v)*k:v*(1+k)); return `rgb(${f(r)},${f(g)},${f(b)})`; }
SUP.shade=shade;
// lois du sujet (lecture DR3 et DR4) : alpha en degrés, phase rapide 35° → 180°
SUP.lambda=a=>15.9+10.1*Math.cos(a*PI/180);       // écartement λ (mm)
SUP.beta=a=>3.05*(1-Math.cos(a*PI/180));          // angle du levier β (°)
// came : excentrique de centre C (AC = e) et de rayon R, plus profil en spirale
SUP.came=(c,x,y,R,ang,o={})=>{ const e=o.e??R*.28, col=o.col||'#2563eb'; c.save(); c.translate(x,y); c.rotate(ang);
 const g=c.createRadialGradient(-R*.3,-R*.3,2,0,0,R*1.4); g.addColorStop(0,shade(col,.75)); g.addColorStop(1,shade(col,.2));
 c.fillStyle=g; c.strokeStyle=shade(col,-.35); c.lineWidth=2;
 c.beginPath(); c.arc(e,0,R,-PI/2,PI/2,false); // demi-cercle (profil circulaire)
 for(let k=0;k<=24;k++){ const t=PI/2+k/24*PI, r=R*(1.0-.32*k/24); c.lineTo(r*Math.cos(t)+e*(1-k/24)*0, r*Math.sin(t)); }
 c.closePath(); c.fill(); c.stroke();
 if(o.marque!==false){ c.strokeStyle='rgba(15,23,42,.35)'; c.setLineDash([4,4]); c.beginPath(); c.moveTo(0,0); c.lineTo(e,0); c.stroke(); c.setLineDash([]); c.fillStyle='#ef4444'; c.beginPath(); c.arc(e,0,3.4,0,7); c.fill(); }
 c.fillStyle='#1e293b'; c.beginPath(); c.arc(0,0,5,0,7); c.fill(); c.restore(); };
// galet (rouleau) de levier
SUP.galet=(c,x,y,r,col='#475569')=>{ c.fillStyle='#e2e8f0'; c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.stroke(); c.fillStyle=col; c.beginPath(); c.arc(x,y,r*.32,0,7); c.fill(); };
// pivot schématique (cercle + hachures de bâti)
SUP.pivot=(c,x,y,r=7,col='#0f172a',bati=true)=>{ if(bati){ c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(x-r*1.8,y+r*2.2); c.lineTo(x,y); c.lineTo(x+r*1.8,y+r*2.2); c.stroke(); D.bati(c,x-r*2.4,y+r*2.2,r*4.8,col); }
 c.fillStyle='#fff'; c.strokeStyle=col; c.lineWidth=2.2; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.stroke(); };
/* cisaille complète, vue de côté (repère local 520 × 380). k : fermeture 0 → 1 ; v : coupe 0 → 1 */
const geo=(k)=>{ const A=[120,195], e=14, R=40, rg=10, phi=PI*k; const C1=[A[0]+e*Math.sin(phi),A[1]+e*Math.cos(phi)];
 const D1=[190,105], b0=[-62,55], e0=[112,6];
 const rot=(v,t)=>[v[0]*Math.cos(t)-v[1]*Math.sin(t),v[0]*Math.sin(t)+v[1]*Math.cos(t)];
 const f=t=>{ const B=rot(b0,t); return Math.hypot(D1[0]+B[0]-C1[0],D1[1]+B[1]-C1[1])-(R+rg); };
 let lo=-.3, hi=.7; for(let i=0;i<40;i++){ const m=(lo+hi)/2; if(f(lo)*f(m)<=0) hi=m; else lo=m; } const t=(lo+hi)/2;
 const B=rot(b0,t), E=rot(e0,t); return {A,e,R,rg,phi,C1,D1,t,B:[D1[0]+B[0],D1[1]+B[1]],E:[D1[0]+E[0],D1[1]+E[1]]}; };
SUP.geo=geo;
const E0=geo(0).E[1], E1=geo(1).E[1];
SUP.cisaille=(c,ox,oy,s,k,v=0,T=0,o={})=>{ c.save(); c.translate(ox,oy); c.scale(s,s);
 const g=geo(k), Ay=g.A[1], mir=y=>2*Ay-y;
 // bâti en C
 c.fillStyle='#e2e8f0'; c.strokeStyle='#94a3b8'; c.lineWidth=2;
 c.beginPath(); c.moveTo(20,20); c.lineTo(500,20); c.lineTo(500,48); c.lineTo(56,48); c.lineTo(56,342); c.lineTo(500,342); c.lineTo(500,370); c.lineTo(20,370); c.closePath(); c.fill(); c.stroke();
 // rail de guidage vertical
 c.fillStyle='#cbd5e1'; c.fillRect(402,48,10,294); c.strokeStyle='#94a3b8'; c.lineWidth=1; c.strokeRect(402,48,10,294);
 // came arrière (levier inférieur), en retrait
 const C2=[g.C1[0],mir(g.C1[1])];
 const disque=(C,col,al)=>{ c.save(); c.globalAlpha=al; const gr=c.createRadialGradient(C[0]-14,C[1]-14,2,C[0],C[1],g.R*1.3); gr.addColorStop(0,shade(col,.7)); gr.addColorStop(1,shade(col,.15)); c.fillStyle=gr; c.strokeStyle=shade(col,-.35); c.lineWidth=2; c.beginPath(); c.arc(C[0],C[1],g.R,0,7); c.fill(); c.stroke(); c.restore(); };
 disque(C2,'#60a5fa',.55); disque(g.C1,'#2563eb',1);
 // repère tournant de la came (fait voir la rotation)
 c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=1.6; c.setLineDash([4,4]); c.beginPath(); c.moveTo(g.A[0],g.A[1]); c.lineTo(g.C1[0],g.C1[1]); c.stroke(); c.setLineDash([]);
 c.fillStyle='#ef4444'; c.beginPath(); c.arc(g.C1[0],g.C1[1],3.5,0,7); c.fill();
 c.fillStyle='#1e293b'; c.beginPath(); c.arc(g.A[0],g.A[1],6,0,7); c.fill();
 // leviers (supérieur puis inférieur, symétrique)
 const levier=(D,B,E,col,sg)=>{ c.fillStyle=col; c.strokeStyle='#b45309'; c.lineWidth=2; c.lineJoin='round';
  const w=9, seg=(P,Q)=>{ const a=Math.atan2(Q[1]-P[1],Q[0]-P[0]), nx=-Math.sin(a)*w, ny=Math.cos(a)*w; c.beginPath(); c.moveTo(P[0]+nx,P[1]+ny); c.lineTo(Q[0]+nx,Q[1]+ny); c.arc(Q[0],Q[1],w,a+PI/2,a-PI/2,true); c.lineTo(P[0]-nx,P[1]-ny); c.arc(P[0],P[1],w,a-PI/2,a+PI/2,true); c.closePath(); c.fill(); c.stroke(); };
  seg(D,B); seg(D,E);
  SUP.galet(c,B[0],B[1],g.rg,'#b45309');
  c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2.2; c.beginPath(); c.arc(D[0],D[1],6.5,0,7); c.fill(); c.stroke();
  c.fillStyle='#0f172a'; c.beginPath(); c.arc(E[0],E[1],4,0,7); c.fill(); };
 levier(g.D1,g.B,g.E,'#f59e0b',1);
 levier([g.D1[0],mir(g.D1[1])],[g.B[0],mir(g.B[1])],[g.E[0],mir(g.E[1])],'#fbbf24',-1);
 // porte-lames : le supérieur repose sur E, l'inférieur sur E'
 const dy=(g.E[1]-E0)*(1+ (191-48-E1+E0>0?0:0));
 const topS=g.E[1]+4, botS=topS+52+ (E1-E0)*0, yb=191;
 const hS=yb-(E1+4); // hauteur pour que la lame touche la bande en fin de fermeture
 const ys0=topS, ys1=topS+hS; const yi1=mir(g.E[1])-4, yi0=yi1-hS;
 c.fillStyle='#0d9488'; c.strokeStyle='#115e59'; c.lineWidth=2; D.boite(c,282,ys0,104,hS-8,8); c.fill(); c.stroke();
 c.fillStyle='#14b8a6'; D.boite(c,282,yi0+8,104,hS-8,8); c.fill(); c.stroke();
 // lames (la supérieure s'incline pendant la coupe)
 const cut=v*7; c.fillStyle='#475569';
 c.beginPath(); c.moveTo(288,ys1-8); c.lineTo(380,ys1-8); c.lineTo(380,ys1+cut*.4); c.lineTo(288,ys1-2+cut); c.closePath(); c.fill();
 c.beginPath(); c.moveTo(288,yi0+8); c.lineTo(380,yi0+8); c.lineTo(380,yi0+2); c.lineTo(288,yi0+2); c.closePath(); c.fill();
 // ressorts de rappel entre le bâti et le porte-lame supérieur
 D.ressort(c,312,48,312,ys0,7,7,'#334155'); D.ressort(c,360,48,360,ys0,7,7,'#334155');
 // bande
 c.fillStyle='rgba(236,72,153,.6)'; c.fillRect(250,191,240,8); c.strokeStyle='#be185d'; c.lineWidth=1; c.strokeRect(250,191,240,8);
 // vérin de coupe
 c.fillStyle='#cbd5e1'; c.strokeStyle='#475569'; c.lineWidth=2; D.boite(c,430,62,30,64,6); c.fill(); c.stroke(); c.fillStyle='#94a3b8'; c.fillRect(441,126,8,Math.max(4,30-v*22));
 if(o.labels!==false){ const L=(t,x,y,col)=>D.pastille(c,t,x,y,col,{s:12});
  L('arbre à cames',96,262,'#1d4ed8'); L('levier sup.',236,72,'#b45309'); L('porte-lame sup.',462,ys0+24,'#0f766e'); L('bande',470,178,'#be185d'); L('vérin',445,48,'#475569'); L('ressorts',336,34,'#334155'); }
 c.restore(); };
})();
