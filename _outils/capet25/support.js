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
// petites aides de rendu « matière »
const lin=(c,x1,y1,x2,y2,stops)=>{ const g=c.createLinearGradient(x1,y1,x2,y2); stops.forEach(([o,col])=>g.addColorStop(o,col)); return g; };
const ombre=(c,b=10,dy=4,al=.28)=>{ c.shadowColor=`rgba(15,23,42,${al})`; c.shadowBlur=b; c.shadowOffsetY=dy; };
const sansOmbre=c=>{ c.shadowColor='transparent'; c.shadowBlur=0; c.shadowOffsetY=0; };
const vis=(c,x,y,r=4)=>{ c.fillStyle=lin(c,x-r,y-r,x+r,y+r,[[0,'#f8fafc'],[1,'#64748b']]); c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=1; c.stroke(); c.beginPath(); c.moveTo(x-r*.6,y); c.lineTo(x+r*.6,y); c.stroke(); };
const axe=(c,x,y,r=6.5)=>{ c.fillStyle=lin(c,x-r,y-r,x+r,y+r,[[0,'#ffffff'],[.5,'#cbd5e1'],[1,'#475569']]); c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=1.8; c.stroke(); c.fillStyle='#0f172a'; c.beginPath(); c.arc(x,y,r*.32,0,7); c.fill(); };
SUP.vis=vis; SUP.axe=axe; SUP.lin=lin;
SUP.metal=(c,x1,y1,x2,y2,col)=>lin(c,x1,y1,x2,y2,[[0,shade(col,.55)],[.45,col],[1,shade(col,-.3)]]);
SUP.ombre=ombre; SUP.sansOmbre=sansOmbre;
SUP.cisaille=(c,ox,oy,s,k,v=0,T=0,o={})=>{ c.save(); c.translate(ox,oy); c.scale(s,s);
 const g=geo(k), Ay=g.A[1], mir=y=>2*Ay-y;
 // bâti en C : tôle d'acier brossé, ombre portée, vis
 c.save(); ombre(c,18,8,.3);
 c.beginPath(); c.moveTo(34,20); c.lineTo(500,20); c.lineTo(500,48); c.lineTo(70,48); c.quadraticCurveTo(56,48,56,62); c.lineTo(56,328); c.quadraticCurveTo(56,342,70,342); c.lineTo(500,342); c.lineTo(500,370); c.lineTo(34,370); c.quadraticCurveTo(20,370,20,356); c.lineTo(20,34); c.quadraticCurveTo(20,20,34,20); c.closePath();
 c.fillStyle=lin(c,0,20,0,370,[[0,'#f1f5f9'],[.5,'#dbe3ec'],[1,'#c4cfdb']]); c.fill(); sansOmbre(c); c.strokeStyle='#94a3b8'; c.lineWidth=1.6; c.stroke(); c.restore();
 c.strokeStyle='rgba(255,255,255,.7)'; c.lineWidth=1.2; c.beginPath(); c.moveTo(36,23); c.lineTo(496,23); c.stroke();
 [[38,34],[480,34],[38,356],[480,356],[38,195],[230,34],[230,356]].forEach(([x,y])=>vis(c,x,y,4.2));
 // rail de guidage vertical
 c.fillStyle=lin(c,402,0,412,0,[[0,'#94a3b8'],[.5,'#e2e8f0'],[1,'#94a3b8']]); c.fillRect(402,48,10,294); c.strokeStyle='#64748b'; c.lineWidth=1; c.strokeRect(402,48,10,294);
 // cames (arrière en retrait, avant au premier plan)
 const C2=[g.C1[0],mir(g.C1[1])];
 const came=(C,col,al)=>{ c.save(); c.globalAlpha=al; ombre(c,12,5,.3); const gr=c.createRadialGradient(C[0]-16,C[1]-16,3,C[0],C[1],g.R*1.2); gr.addColorStop(0,shade(col,.75)); gr.addColorStop(.7,shade(col,.1)); gr.addColorStop(1,shade(col,-.25)); c.fillStyle=gr; c.beginPath(); c.arc(C[0],C[1],g.R,0,7); c.fill(); sansOmbre(c); c.strokeStyle=shade(col,-.4); c.lineWidth=1.8; c.stroke();
  c.strokeStyle='rgba(255,255,255,.55)'; c.lineWidth=2; c.beginPath(); c.arc(C[0],C[1],g.R-4,-2.6,-1.4); c.stroke(); c.restore(); };
 came(C2,'#60a5fa',.6); came(g.C1,'#2563eb',1);
 // moyeu, clavette et repère de rotation
 c.strokeStyle='rgba(15,23,42,.5)'; c.lineWidth=1.5; c.setLineDash([4,4]); c.beginPath(); c.moveTo(g.A[0],g.A[1]); c.lineTo(g.C1[0],g.C1[1]); c.stroke(); c.setLineDash([]);
 c.fillStyle=lin(c,g.A[0]-11,g.A[1]-11,g.A[0]+11,g.A[1]+11,[[0,'#f8fafc'],[1,'#475569']]); c.beginPath(); c.arc(g.A[0],g.A[1],11,0,7); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke();
 c.save(); c.translate(g.A[0],g.A[1]); c.rotate(g.phi); c.fillStyle='#1e293b'; c.fillRect(-2.5,-11,5,6); c.restore();
 c.fillStyle='#ef4444'; c.beginPath(); c.arc(g.C1[0],g.C1[1],3.6,0,7); c.fill();
 // leviers : profil usiné, dégradé « métal peint »
 const levier=(D,B,E,c1,c2)=>{ const w=9.5; c.save(); ombre(c,8,4,.3);
  const seg=(P,Q)=>{ const a=Math.atan2(Q[1]-P[1],Q[0]-P[0]), nx=-Math.sin(a)*w, ny=Math.cos(a)*w; c.beginPath(); c.moveTo(P[0]+nx,P[1]+ny); c.lineTo(Q[0]+nx,Q[1]+ny); c.arc(Q[0],Q[1],w,a+PI/2,a-PI/2,true); c.lineTo(P[0]-nx,P[1]-ny); c.arc(P[0],P[1],w,a-PI/2,a+PI/2,true); c.closePath(); c.fillStyle=lin(c,P[0]+nx,P[1]+ny,P[0]-nx,P[1]-ny,[[0,c1],[.45,shade(c1,.35)],[1,c2]]); c.fill(); };
  seg(D,B); seg(D,E); sansOmbre(c); c.strokeStyle='#92400e'; c.lineWidth=1.4;
  [[D,B],[D,E]].forEach(([P,Q])=>{ const a=Math.atan2(Q[1]-P[1],Q[0]-P[0]), nx=-Math.sin(a)*w, ny=Math.cos(a)*w; c.beginPath(); c.moveTo(P[0]+nx,P[1]+ny); c.lineTo(Q[0]+nx,Q[1]+ny); c.moveTo(P[0]-nx,P[1]-ny); c.lineTo(Q[0]-nx,Q[1]-ny); c.stroke(); });
  c.restore();
  // galet
  c.save(); ombre(c,6,2,.3); c.fillStyle=lin(c,B[0]-g.rg,B[1]-g.rg,B[0]+g.rg,B[1]+g.rg,[[0,'#ffffff'],[1,'#94a3b8']]); c.beginPath(); c.arc(B[0],B[1],g.rg,0,7); c.fill(); sansOmbre(c); c.strokeStyle='#475569'; c.lineWidth=1.8; c.stroke(); c.restore(); axe(c,B[0],B[1],3.6);
  axe(c,D[0],D[1],7); c.fillStyle='#0f172a'; c.beginPath(); c.arc(E[0],E[1],4.2,0,7); c.fill(); };
 levier(g.D1,g.B,g.E,'#f59e0b','#b45309');
 levier([g.D1[0],mir(g.D1[1])],[g.B[0],mir(g.B[1])],[g.E[0],mir(g.E[1])],'#fbbf24','#c2410c');
 // porte-lames
 const yb=191, hS=yb-(E1+4), ys0=g.E[1]+4, ys1=ys0+hS, yi1=mir(g.E[1])-4, yi0=yi1-hS;
 const bloc=(y,h,c1,c2)=>{ c.save(); ombre(c,10,4,.28); c.fillStyle=lin(c,0,y,0,y+h,[[0,c1],[1,c2]]); D.boite(c,282,y,104,h,8); c.fill(); sansOmbre(c); c.strokeStyle=shade(c2,-.3); c.lineWidth=1.4; c.stroke(); c.strokeStyle='rgba(255,255,255,.45)'; c.beginPath(); c.moveTo(290,y+2.5); c.lineTo(378,y+2.5); c.stroke(); c.restore(); vis(c,296,y+h/2,3.4); vis(c,372,y+h/2,3.4); };
 bloc(ys0,hS-8,'#2dd4bf','#0f766e'); bloc(yi0+8,hS-8,'#5eead4','#0d9488');
 // lames en acier, biseautées (la supérieure s'incline pendant la coupe)
 const cut=v*7; c.fillStyle=lin(c,0,ys1-8,0,ys1+cut,[[0,'#e2e8f0'],[1,'#475569']]);
 c.beginPath(); c.moveTo(288,ys1-8); c.lineTo(380,ys1-8); c.lineTo(380,ys1+cut*.4); c.lineTo(288,ys1-2+cut); c.closePath(); c.fill(); c.strokeStyle='#334155'; c.lineWidth=1; c.stroke();
 c.fillStyle=lin(c,0,yi0+2,0,yi0+8,[[0,'#475569'],[1,'#e2e8f0']]); c.beginPath(); c.moveTo(288,yi0+8); c.lineTo(380,yi0+8); c.lineTo(380,yi0+2); c.lineTo(288,yi0+2); c.closePath(); c.fill(); c.stroke();
 // ressorts de rappel (spires claires, double trait)
 [[312],[360]].forEach(([x])=>{ D.ressort(c,x,48,x,ys0,7,8,o.sombre?'#cbd5e1':'#475569'); c.save(); c.globalAlpha=.5; D.ressort(c,x+1.5,48,x+1.5,ys0,7,8,'#ffffff'); c.restore(); });
 // bande à découper
 c.save(); ombre(c,6,2,.25); c.fillStyle=lin(c,0,191,0,199,[[0,'#f9a8d4'],[1,'#be185d']]); c.fillRect(250,191,240,8); c.restore(); c.strokeStyle='#9d174d'; c.lineWidth=.8; c.strokeRect(250,191,240,8);
 // vérin de coupe
 c.save(); ombre(c,8,3,.28); c.fillStyle=lin(c,430,0,460,0,[[0,'#94a3b8'],[.45,'#f1f5f9'],[1,'#64748b']]); D.boite(c,430,62,30,64,6); c.fill(); sansOmbre(c); c.strokeStyle='#475569'; c.lineWidth=1.4; c.stroke(); c.restore();
 c.fillStyle=lin(c,441,0,449,0,[[0,'#94a3b8'],[.5,'#ffffff'],[1,'#94a3b8']]); c.fillRect(441,126,8,Math.max(4,30-v*22));
 c.fillStyle='#475569'; c.fillRect(427,70,4,6); c.fillRect(427,112,4,6);
 if(o.labels!==false){ const L=(t,x,y,col)=>D.pastille(c,t,x,y,col,{s:12});
  L('arbre à cames',96,262,'#1d4ed8'); L('levier sup.',236,72,'#b45309'); L('porte-lame sup.',462,ys0+24,'#0f766e'); L('bande',470,178,'#be185d'); L('vérin',445,48,'#475569'); L('ressorts',336,34,'#334155'); }
 c.restore(); };
})();
