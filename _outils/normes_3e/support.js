/* Séquence 3e « Liaisons mécaniques » : repère 3D, cube, mouvements, symboles normalisés */
(function(){
'use strict';
const D=K.D, PI=Math.PI;
const L=window.LIA={};
const lin=(c,x1,y1,x2,y2,st)=>{ const g=c.createLinearGradient(x1,y1,x2,y2); st.forEach(([o,col])=>g.addColorStop(o,col)); return g; };
L.lin=lin;
const shade=(hex,k)=>{ const n=parseInt(hex.slice(1),16); let r=n>>16,g=n>>8&255,b=n&255; const f=v=>Math.round(k>0?v+(255-v)*k:v*(1+k)); return `rgb(${f(r)},${f(g)},${f(b)})`; }; L.shade=shade;
L.COL={x:'#dc2626',y:'#16a34a',z:'#2563eb',A:'#2563eb',B:'#ea580c',C:'#16a34a',D:'#9333ea'};
// noms et mobilités (Tx Ty Tz Rx Ry Rz) des 11 liaisons, axe principal x (ou normale z)
L.LIAISONS={
 enc:{nom:'encastrement',m:[0,0,0,0,0,0],ex:'pièces vissées, soudées ou collées'},
 piv:{nom:'pivot',m:[0,0,0,1,0,0],ex:'charnière de porte, roue sur son axe'},
 glis:{nom:'glissière',m:[1,0,0,0,0,0],ex:'tiroir, coulisse de fenêtre'},
 hel:{nom:'hélicoïdale',m:[1,0,0,1,0,0],ex:'vis et écrou, bouchon vissé'},
 pg:{nom:'pivot glissant',m:[1,0,0,1,0,0],ex:'tige de vérin, axe libre dans un trou'},
 rot:{nom:'rotule (sphérique)',m:[0,0,0,1,1,1],ex:'joystick, attelage de remorque'},
 ap:{nom:'appui plan',m:[1,1,0,0,0,1],ex:'souris sur le bureau, fer sur la planche'},
 sc:{nom:'sphère-cylindre',m:[1,0,0,1,1,1],ex:'bille dans un tube'},
 cp:{nom:'cylindre-plan',m:[1,1,0,0,0,1],ex:'rouleau à pâtisserie sur la table'},
 sp:{nom:'sphère-plan',m:[1,1,0,1,1,1],ex:'bille sur la table, pied réglable'},
};
L.LIAISONS.cp.m=[1,1,0,1,0,1];
L.NB=k=>L.LIAISONS[k].m.reduce((a,b)=>a+b,0);
L.MV=['Tx','Ty','Tz','Rx','Ry','Rz'];
// ---------- projection isométrique ----------
L.iso=(ox,oy,s)=>(x,y,z)=>[ox+(x-y)*0.866*s, oy+(x+y)*0.5*s-z*s];
L.repere=(c,P,l=1.6,o={})=>{ const O=P(0,0,0); [['x',[l,0,0]],['y',[0,l,0]],['z',[0,0,l]]].forEach(([n,v])=>{ const E=P(...v); D.fl(c,O[0],O[1],E[0],E[1],L.COL[n],3,13); const E2=P(...v.map(a=>a*1.16)); D.tm(c,n,E2[0],E2[1],{s:20,c:L.COL[n]}); }); c.fillStyle='#0f172a'; c.beginPath(); c.arc(O[0],O[1],4,0,7); c.fill(); };
// cube (pavé) en isométrique, déplacé de (dx,dy,dz) et tourné de (rx,ry,rz) autour de son centre
L.cube=(c,P,cx,cy,cz,a,o={})=>{ const t=o.t||[0,0,0], r=o.r||[0,0,0], h=a/2, col=o.col||'#f59e0b';
 const rot=p=>{ let [x,y,z]=p; let cs=Math.cos(r[0]),sn=Math.sin(r[0]); [y,z]=[y*cs-z*sn,y*sn+z*cs]; cs=Math.cos(r[1]); sn=Math.sin(r[1]); [x,z]=[x*cs+z*sn,-x*sn+z*cs]; cs=Math.cos(r[2]); sn=Math.sin(r[2]); [x,y]=[x*cs-y*sn,x*sn+y*cs]; return [x+cx+t[0],y+cy+t[1],z+cz+t[2]]; };
 const V=[[-h,-h,-h],[h,-h,-h],[h,h,-h],[-h,h,-h],[-h,-h,h],[h,-h,h],[h,h,h],[-h,h,h]].map(rot);
 const F=[[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[0,3,2,1]];
 // profondeur : on trie les faces par (x+y+z) moyen croissant (vue de face isométrique)
 const fs=F.map(f=>({f,d:f.reduce((s,i)=>s+V[i][0]+V[i][1]+V[i][2],0)/4})).sort((a,b)=>a.d-b.d);
 const sh=[.35,.15,-.05,-.2,.0,-.3];
 fs.forEach(({f},k)=>{ const pts=f.map(i=>P(...V[i])); const n=(()=>{ const a=V[f[0]],b=V[f[1]],d=V[f[3]]; const u=[b[0]-a[0],b[1]-a[1],b[2]-a[2]], v=[d[0]-a[0],d[1]-a[1],d[2]-a[2]]; return [u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]; })();
  const l=Math.max(-.35,Math.min(.5,(n[2]*.6+n[0]*.25+n[1]*.1)/(Math.hypot(...n)||1)*.5));
  c.fillStyle=shade(col,l); c.beginPath(); pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.6; c.stroke(); });
 return V; };
// flèche de translation et flèche de rotation (arc autour d'un axe) en isométrique
L.trans=(c,P,p,v,col,lab,o={})=>{ const A=P(...p), B=P(p[0]+v[0],p[1]+v[1],p[2]+v[2]); if(o.double){ const M=[(A[0]+B[0])/2,(A[1]+B[1])/2]; D.fl(c,M[0],M[1],B[0],B[1],col,4,14); D.fl(c,M[0],M[1],A[0],A[1],col,4,14); } else D.fl(c,A[0],A[1],B[0],B[1],col,4,14); if(lab) D.pastille(c,lab,B[0]+(o.lx||18),B[1]+(o.ly||0),col,{s:13}); };
L.rotA=(c,P,ctr,axe,r,col,lab)=>{ // arc de 270° dans le plan perpendiculaire à l'axe, pointe en bout d'arc
 const u=axe==='x'?[0,1,0]:axe==='y'?[1,0,0]:[1,0,0], w=axe==='x'?[0,0,1]:axe==='y'?[0,0,1]:[0,1,0];
 const pt=t=>P(ctr[0]+r*(u[0]*Math.cos(t)+w[0]*Math.sin(t)),ctr[1]+r*(u[1]*Math.cos(t)+w[1]*Math.sin(t)),ctr[2]+r*(u[2]*Math.cos(t)+w[2]*Math.sin(t)));
 c.strokeStyle=col; c.lineWidth=4; c.lineCap='round'; c.beginPath(); const N=40, t1=PI*1.45; for(let i=0;i<=N;i++){ const q=pt(i/N*t1); i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); } c.stroke(); c.lineCap='butt';
 const a=pt(t1-.25), b=pt(t1+.05); D.fl(c,a[0],a[1],b[0],b[1],col,4,15); if(lab){ const q=pt(t1*.5); D.pastille(c,lab,q[0],q[1],col,{s:13}); } };
// tableau des mobilités (6 cases), valeurs 0/1 ou null (inconnu)
L.tableau=(c,x,y,m,o={})=>{ const w=o.w||54, h=o.h||38; c.save(); c.font="800 15px 'Inter',system-ui,sans-serif"; c.textAlign='center'; c.textBaseline='middle';
 L.MV.forEach((n,i)=>{ const xx=x+i*w, on=m&&m[i]===1, off=m&&m[i]===0, col=i<3?'#0f4c81':'#7c2d12';
  c.fillStyle=col; c.fillRect(xx,y,w-3,h-6); c.fillStyle='#fff'; c.fillText(n,xx+(w-3)/2,y+(h-6)/2+1);
  c.fillStyle=on?'#dcfce7':(off?'#fee2e2':'#f8fafc'); c.fillRect(xx,y+h-3,w-3,h); c.strokeStyle='#cbd5e1'; c.lineWidth=1; c.strokeRect(xx,y+h-3,w-3,h);
  c.fillStyle=on?'#166534':(off?'#991b1b':'#94a3b8'); c.font="900 19px 'Inter',system-ui,sans-serif"; c.fillText(m?(m[i]==null?'?':String(m[i])):'?',xx+(w-3)/2,y+h-3+h/2+1); c.font="800 15px 'Inter',system-ui,sans-serif"; });
 c.restore(); };
// ---------- symboles normalisés (vue plane), deux couleurs : A (bâti) et B (pièce mobile) ----------
L.sym=(c,t,x,y,s=1,o={})=>{ const A=o.A||L.COL.A, B=o.B||L.COL.B, lw=3.2; c.save(); c.translate(x,y); c.rotate(o.a||0); c.scale(s,s); c.lineCap='round'; c.lineJoin='round';
 const ln=(col,pts,w=lw)=>{ c.strokeStyle=col; c.lineWidth=w; c.beginPath(); pts.forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b)); c.stroke(); };
 const rect=(col,x0,y0,w,h)=>{ c.strokeStyle=col; c.lineWidth=lw; c.strokeRect(x0,y0,w,h); };
 if(t==='enc'){ /* symbole normalisé : les deux pièces soudées, triangle noir plein dans l'angle */ ln(A,[[-60,0],[60,0]]); ln(B,[[0,0],[0,-52]]); c.fillStyle='#0f172a'; c.beginPath(); c.moveTo(0,0); c.lineTo(18,0); c.lineTo(0,-18); c.closePath(); c.fill(); }
 if(t==='piv'){ rect(A,-24,-14,48,28); ln(A,[[0,14],[0,40]]); ln(B,[[-64,0],[64,0]]); ln(B,[[-32,-12],[-32,12]]); ln(B,[[32,-12],[32,12]]); }
 if(t==='pg'){ rect(A,-24,-14,48,28); ln(A,[[0,14],[0,40]]); ln(B,[[-64,0],[64,0]]); }
 if(t==='glis'){ /* symbole normalisé : coulisseau (rectangle) traversé par la pièce guide, tige du coulisseau vers le haut ; vue en bout : carré barré d'une croix */
   ln(A,[[-66,0],[-27,0]]); ln(A,[[27,0],[66,0]]); c.fillStyle='#fff'; c.fillRect(-27,-15,54,30); rect(B,-27,-15,54,30); ln(B,[[0,-15],[0,-44]]);
   if(o.bout){ const X=o.bout; ln(A,[[X,15],[X,46]]); c.fillStyle='#fff'; c.fillRect(X-15,-15,30,30); rect(B,X-15,-15,30,30); ln(B,[[X-15,-15],[X+15,15]]); ln(B,[[X+15,-15],[X-15,15]]); ln(B,[[X,-15],[X,-44]]); } }
 if(t==='hel'){ rect(A,-24,-14,48,28); ln(A,[[0,14],[0,40]]); ln(A,[[-16,14],[-4,-14]]); ln(A,[[4,14],[16,-14]]); ln(B,[[-64,0],[64,0]]); }
 if(t==='rot'){ c.strokeStyle=A; c.lineWidth=lw; c.beginPath(); c.arc(0,0,22,PI*.35,PI*1.65,false); c.stroke(); ln(A,[[-22,0],[-58,0]]); c.strokeStyle=B; c.beginPath(); c.arc(0,0,13,0,7); c.stroke(); ln(B,[[9,-9],[40,-40]]); }
 if(t==='ap'){ ln(A,[[-46,5],[46,5]],4); ln(A,[[0,5],[0,40]]); ln(B,[[-34,-5],[34,-5]],4); ln(B,[[0,-5],[0,-40]]); }
 if(t==='sc'){ ln(A,[[-46,-16],[46,-16]]); ln(A,[[-46,16],[46,16]]); ln(A,[[0,16],[0,42]]); c.strokeStyle=B; c.lineWidth=lw; c.beginPath(); c.arc(0,0,14,0,7); c.stroke(); ln(B,[[0,-14],[0,-48]]); }
 if(t==='cp'){ ln(A,[[-50,6],[50,6]],4); ln(A,[[0,6],[0,40]]); c.strokeStyle=B; c.lineWidth=lw; c.beginPath(); c.moveTo(-34,-28); c.lineTo(-34,-14); c.quadraticCurveTo(-34,4,0,4); c.quadraticCurveTo(34,4,34,-14); c.lineTo(34,-28); c.closePath(); c.stroke(); ln(B,[[0,-28],[0,-48]]); }
 if(t==='sp'){ ln(A,[[-50,6],[50,6]],4); ln(A,[[0,6],[0,40]]); c.strokeStyle=B; c.lineWidth=lw; c.beginPath(); c.arc(0,-9,14,0,7); c.stroke(); ln(B,[[0,-23],[0,-48]]); c.fillStyle='#0f172a'; c.beginPath(); c.arc(0,5,2.6,0,7); c.fill(); }
 c.restore(); };
// pièce plate colorée (classe d'équivalence)
L.piece=(c,pts,col,o={})=>{ c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=o.ombre===false?0:10; c.shadowOffsetY=4; const ys=pts.map(p=>p[1]); c.fillStyle=lin(c,0,Math.min(...ys),0,Math.max(...ys),[[0,shade(col,.45)],[1,col]]); c.beginPath(); pts.forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b)); c.closePath(); c.fill(); c.restore(); c.strokeStyle='rgba(15,23,42,.6)'; c.lineWidth=1.8; c.stroke(); };
L.axe=(c,x,y,r=6)=>{ c.fillStyle=lin(c,x-r,y-r,x+r,y+r,[[0,'#ffffff'],[.5,'#cbd5e1'],[1,'#475569']]); c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#0f172a'; c.lineWidth=1.6; c.stroke(); };
L.bati=(c,x,y,w)=>K.D.bati(c,x,y,w,'#334155');

// ---------- démonstrateurs animés des 10 liaisons (vue réaliste, A = bleu fixe, B = orange mobile) ----------
const CA='#2563eb', CB='#ea580c';
const rectP=(c,x,y,w,h,col)=>L.piece(c,[[x,y],[x+w,y],[x+w,y+h],[x,y+h]],col);
const cylH=(c,x0,x1,y,r,col,rot)=>{ c.fillStyle=lin(c,0,y-r,0,y+r,[[0,shade(col,.6)],[.4,col],[1,shade(col,-.4)]]); c.fillRect(x0,y-r,x1-x0,2*r); c.strokeStyle='rgba(15,23,42,.6)'; c.lineWidth=1.5; c.strokeRect(x0,y-r,x1-x0,2*r);
 if(rot!==undefined) for(let j=0;j<4;j++){ const a=rot+j*PI/2; if(Math.cos(a)<=0.05) continue; c.strokeStyle=`rgba(255,255,255,${.85*Math.cos(a)})`; c.lineWidth=3; const yy=y+r*Math.sin(a)*.92; c.beginPath(); c.moveTo(x0+3,yy); c.lineTo(x1-3,yy); c.stroke(); } };
const ball=(c,x,y,r,col,rot=0)=>{ const g=c.createRadialGradient(x-r*.35,y-r*.35,r*.1,x,y,r); g.addColorStop(0,shade(col,.7)); g.addColorStop(1,col); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='rgba(15,23,42,.6)'; c.lineWidth=1.5; c.stroke();
 c.strokeStyle='rgba(255,255,255,.8)'; c.lineWidth=2.5; const k=Math.cos(rot); c.beginPath(); c.ellipse(x,y,Math.abs(k)*r*.98+.1,r*.98,0,-PI/2,PI/2,k<0); c.stroke(); };
const rotX=(c,x,y,ry,col,lab)=>{ const pts=[]; for(let a=-2.2;a<=2.2;a+=.1) pts.push([x+ry*.3*Math.cos(a),y+ry*Math.sin(a)]); c.strokeStyle=col; c.lineWidth=3.5; c.beginPath(); pts.slice(0,-1).forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b)); c.stroke(); const n=pts.length; D.fl(c,pts[n-3][0],pts[n-3][1],pts[n-1][0],pts[n-1][1],col,3.5,14); if(lab) D.pastille(c,lab,x+ry*.3+26,y-ry-6,col,{s:12}); };
const flH=(c,x0,x1,y,col,lab)=>{ D.fl(c,(x0+x1)/2,y,x1,y,col,3.5,14); D.fl(c,(x0+x1)/2,y,x0,y,col,3.5,14); if(lab) D.pastille(c,lab,(x0+x1)/2,y-18,col,{s:12}); };
const plan=(c,P,col)=>{ const q=[[-2.6,-1.8,0],[2.6,-1.8,0],[2.6,1.8,0],[-2.6,1.8,0]].map(v=>P(...v)); c.fillStyle=lin(c,0,q[0][1],0,q[2][1],[[0,shade(col,.55)],[1,col]]); c.beginPath(); q.forEach((a,i)=>i?c.lineTo(a[0],a[1]):c.moveTo(a[0],a[1])); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=2; c.stroke(); };
L.demo=(c,k,T,cx,cy,s=1,o={})=>{ c.save(); c.translate(cx,cy); c.scale(s,s); const f=o.fleches!==false; const sn=Math.sin(T*1.3);
 if(k==='enc'){ rectP(c,-200,10,400,60,CA); rectP(c,-120,-50,240,60,CB); for(const x of [-60,60]){ c.fillStyle=lin(c,x-10,0,x+10,0,[[0,'#f8fafc'],[1,'#64748b']]); c.fillRect(x-7,-60,14,112); c.fillRect(x-20,-72,40,14); c.strokeStyle='#334155'; c.lineWidth=1.4; c.strokeRect(x-7,-60,14,112); c.strokeRect(x-20,-72,40,14); }
  if(f) D.pastille(c,'vis serrées : aucun mouvement',0,110,'#dc2626',{s:13}); }
 if(k==='piv'||k==='pg'){ const tx=k==='pg'?55*sn:0, a=T*3; rectP(c,-90,-80,180,48,CA); rectP(c,-90,32,180,48,CA); cylH(c,-210+tx,210+tx,0,30,CB,a);
  if(k==='piv') for(const x of [-104,104]) cylH(c,x-10,x+10,0,44,CB,a);
  if(f){ rotX(c,232+tx,0,50,'#dc2626','Rx'); if(k==='pg') flH(c,-120,120,120,'#dc2626','Tx'); else D.pastille(c,'épaulements : pas de translation',0,120,'#334155',{s:12}); } }
 if(k==='glis'){ const S=74, kc=.5*Math.cos(.6), ks=.5*Math.sin(.6), tx=1.1*sn;
  /* perspective cavalière : la vue de face (y,z) est en vraie grandeur, l'axe x (glissement) part en profondeur vers le haut à droite */
  const P=(x,y,z)=>[ (y+x*kc)*S, (-z-x*ks)*S+70 ];
  const vis=(nx,ny,nz)=>nx-kc*ny-ks*nz<-.02, prof=(x,y,z)=>x-kc*y-ks*z;
  const cotes=(pr,x0,x1,col,cache,b0=true,b1=true)=>{ let A=0; pr.forEach((p,i)=>{ const q=pr[(i+1)%pr.length]; A+=p[0]*q[1]-q[0]*p[1]; }); const sg=A>0?1:-1, F=[];
   pr.forEach((p,i)=>{ const q=pr[(i+1)%pr.length], ny=sg*(q[1]-p[1]), nz=-sg*(q[0]-p[0]), n=Math.hypot(ny,nz); if(!vis(0,ny/n,nz/n)) return; if(cache&&cache(p,q)) return;
    F.push({d:prof((x0+x1)/2,(p[0]+q[0])/2,(p[1]+q[1])/2),l:.5+.5*(nz/n)-.2*(ny/n),pts:[P(x0,...p),P(x1,...p),P(x1,...q),P(x0,...q)]}); });
   const seg=(u,v)=>{ c.moveTo(u[0],u[1]); c.lineTo(v[0],v[1]); };
   F.sort((a,b)=>b.d-a.d).forEach(f2=>{ c.fillStyle=shade(col,-.4+.6*f2.l); c.beginPath(); f2.pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.closePath(); c.fill(); const [a0,a1,b1p,b0p]=f2.pts; c.beginPath(); seg(a0,a1); seg(b0p,b1p); if(b0) seg(a0,b0p); if(b1) seg(a1,b1p); c.strokeStyle='rgba(15,23,42,.5)'; c.lineWidth=1.3; c.stroke(); }); };
  const face=(pr,x,col)=>{ c.fillStyle=shade(col,.12); c.beginPath(); pr.forEach((p,i)=>{ const q=P(x,...p); i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]); }); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.65)'; c.lineWidth=1.6; c.stroke(); };
  const rail=[[-1.25,0],[1.25,0],[1.25,.32],[.45,.32],[.72,.8],[-.72,.8],[-.45,.32],[-1.25,.32]];
  const cou=[[-1.05,.34],[-.47,.34],[-.74,.82],[.74,.82],[.47,.34],[1.05,.34],[1.05,1.35],[-1.05,1.35]];
  // ordre du peintre : partie du rail derrière le coulisseau, coulisseau, puis partie du rail devant lui
  cotes(rail,tx-.76,2.4,CA,null,false,true);
  cotes(cou,tx-.7,tx+.7,CB,(p,q)=>Math.abs(p[0]+q[0])/2<.9&&(p[1]+q[1])/2<.83); face(cou,tx-.7,CB);
  cotes(rail,-2.4,tx-.7,CA,null,true,false); face(rail,-2.4,CA);
  if(f){ const a=P(-1.6,-1.15,1.75), b=P(1.6,-1.15,1.75), m=P(0,-1.15,1.75); D.fl(c,m[0],m[1],b[0],b[1],'#dc2626',3.5,14); D.fl(c,m[0],m[1],a[0],a[1],'#dc2626',3.5,14); D.pastille(c,'Tx',m[0]-14,m[1]-20,'#dc2626',{s:12});
   const e=P(-2.4,0,0); D.pastille(c,'rail en queue d’aronde, vu de face',e[0],e[1]+26,'#475569',{s:11}); } }
 if(k==='hel'){ const u=Math.sin(T*.9), tx=60*u, a=tx/14*PI; cylH(c,-190+tx,190+tx,0,24,CB); c.strokeStyle='rgba(124,45,18,.5)'; c.lineWidth=2; for(let x=-186;x<186;x+=14){ c.beginPath(); c.moveTo(x+tx,-24); c.lineTo(x+tx+9,24); c.stroke(); }
  c.fillStyle='#334155'; c.fillRect(186+tx,-34,10,68);
  rectP(c,-42,-50,84,100,CA); [-24,0,24].forEach(x=>{ c.strokeStyle='rgba(30,58,138,.55)'; c.lineWidth=2; c.beginPath(); c.moveTo(x,-50); c.lineTo(x,50); c.stroke(); });
  if(f){ rotX(c,215+tx,0,48,'#dc2626','Rx'); flH(c,-110,110,110,'#dc2626','Tx liée à Rx'); } }
 if(k==='rot'){ const ax=.45*Math.sin(T*1.2), ay=.35*Math.cos(T*.9); c.fillStyle=lin(c,0,20,0,110,[[0,shade(CA,.4)],[1,CA]]); c.beginPath(); c.arc(0,40,66,PI*1.08,PI*1.92,true); c.lineTo(66*Math.cos(PI*1.92)*.82,40+66*Math.sin(PI*1.92)*.82); c.arc(0,40,54,PI*1.92,PI*1.08,false); c.closePath(); c.fill(); rectP(c,-90,100,180,30,CA);
  c.save(); c.translate(0,40); c.rotate(ax); c.fillStyle=lin(c,-8,0,8,0,[[0,shade(CB,.4)],[1,CB]]); c.fillRect(-8,-170*Math.cos(ay),16,170*Math.cos(ay)); c.restore(); ball(c,0,40,46,CB,T*1.5);
  c.fillStyle=lin(c,0,20,0,110,[[0,shade(CA,.4)],[1,CA]]); c.beginPath(); c.arc(0,40,66,PI*.1,PI*.9,false); c.arc(0,40,54,PI*.9,PI*.1,true); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.5; c.stroke();
  if(f) D.pastille(c,'Rx, Ry, Rz',150,-60,'#dc2626',{s:13}); }
 if(k==='ap'||k==='sp'||k==='cp'){ const P=L.iso(0,10,62); plan(c,P,CA);
  if(k==='ap') L.cube(c,P,0,0,.45,.9,{t:[.9*Math.sin(T*.8),.6*Math.cos(T*.7),0],r:[0,0,T*.7],col:CB});
  if(k==='sp'){ const x=1.3*Math.sin(T*.8), y=.9*Math.cos(T*.6), q=P(x,y,.5); ball(c,q[0],q[1],30,CB,T*2.5); }
  if(k==='cp'){ const x=.8*Math.sin(T*.5), y=.9*Math.sin(T*.9), r=.42, a=y/r, S=62;
   /* cylindre d'axe x posé sur le plan (z = r), projeté en iso : cercles d'extrémité dans le plan (y,z) */
   const cerc=(xx,rr,n=40)=>[...Array(n)].map((_,i)=>{ const b=i/n*2*PI; return P(xx,y+rr*Math.cos(b),r+rr*Math.sin(b)); });
   const env=pts=>{ const p=pts.slice().sort((u,v)=>u[0]-v[0]||u[1]-v[1]), cr=(o,u,v)=>(u[0]-o[0])*(v[1]-o[1])-(u[1]-o[1])*(v[0]-o[0]), lo=[], hi=[];
    for(const q of p){ while(lo.length>1&&cr(lo[lo.length-2],lo[lo.length-1],q)<=0) lo.pop(); lo.push(q); }
    for(const q of p.slice().reverse()){ while(hi.length>1&&cr(hi[hi.length-2],hi[hi.length-1],q)<=0) hi.pop(); hi.push(q); } return lo.slice(0,-1).concat(hi.slice(0,-1)); };
   const poly=pts=>{ c.beginPath(); pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.closePath(); };
   const ux=.5, uy=-.866; // perpendiculaire à l'axe x à l'écran
   const tronc=(x0,x1,rr,col)=>{ const A=cerc(x0,rr), B=cerc(x1,rr), m=P((x0+x1)/2,y,r), R=rr*S;
    c.fillStyle=lin(c,m[0]+ux*R,m[1]+uy*R,m[0]-ux*R,m[1]-uy*R,[[0,shade(col,.55)],[.45,col],[1,shade(col,-.45)]]); poly(env(A.concat(B))); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.5; c.stroke();
    return B; };
   // ombre de contact sur la table
   const o1=P(x-1.35,y,0), o2=P(x+1.35,y,0); c.strokeStyle='rgba(15,23,42,.28)'; c.lineWidth=7; c.lineCap='round'; c.beginPath(); c.moveTo(o1[0],o1[1]); c.lineTo(o2[0],o2[1]); c.stroke();
   tronc(x-1.75,x-1.15,.13,shade(CB,-.15));
   const B=tronc(x-1.15,x+1.15,r,CB);
   // génératrices tournantes (montrent Rx) : seulement sur la face visible (normale vers l'observateur)
   for(let j=0;j<6;j++){ const b=a+j*PI/3, vis=Math.cos(b)+Math.sin(b); if(vis<=.15) continue; const p1=P(x-1.15,y+r*Math.cos(b),r+r*Math.sin(b)), p2=P(x+1.15,y+r*Math.cos(b),r+r*Math.sin(b));
    c.strokeStyle=`rgba(255,255,255,${Math.min(.8,vis*.55)})`; c.lineWidth=2.5; c.beginPath(); c.moveTo(p1[0],p1[1]); c.lineTo(p2[0],p2[1]); c.stroke(); }
   // face d'extrémité visible (x+)
   c.fillStyle=shade(CB,.3); poly(B); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.5; c.stroke();
   for(let j=0;j<3;j++){ const b=a+j*2*PI/3, q=P(x+1.15,y+r*.8*Math.cos(b),r+r*.8*Math.sin(b)), m=P(x+1.15,y,r); c.strokeStyle=shade(CB,-.2); c.lineWidth=2; c.beginPath(); c.moveTo(m[0],m[1]); c.lineTo(q[0],q[1]); c.stroke(); }
   const Bp=tronc(x+1.15,x+1.75,.13,shade(CB,-.15)); c.fillStyle=shade(CB,.15); poly(Bp); c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.2; c.stroke(); }
  if(f) D.pastille(c,{ap:'Tx, Ty, Rz',sp:'Tx, Ty, Rx, Ry, Rz',cp:'Tx, Ty, Rx, Rz'}[k],0,150,'#dc2626',{s:13}); }
 if(k==='sc'){ const tx=120*sn; c.fillStyle='rgba(37,99,235,.10)'; c.fillRect(-215,-44,430,88); rectP(c,-215,-64,430,20,CA); rectP(c,-215,44,430,20,CA); ball(c,tx,0,43,CB,T*2.2);
  if(f){ flH(c,-120,120,110,'#dc2626','Tx'); D.pastille(c,'+ Rx, Ry, Rz',0,-96,'#dc2626',{s:13}); } }
 c.restore(); };
// ---------- classes d'équivalence, graphes, schémas ----------
const CC='#16a34a', CD='#9333ea'; L.CC=CC; L.CD=CD;
// symbole pivot vu suivant l'axe (axe perpendiculaire à la feuille)
L.pivz=(c,x,y,A,B,o={})=>{ c.save(); c.lineCap='round'; if(o.berceau!==false){ c.strokeStyle=B; c.lineWidth=3.2; c.beginPath(); c.arc(x,y,18,PI*.12,PI*.88); c.stroke(); if(o.pied){ c.beginPath(); c.moveTo(x,y+18); c.lineTo(x,y+o.pied); c.stroke(); } }
 c.fillStyle='#fff'; c.strokeStyle=A; c.lineWidth=3.2; c.beginPath(); c.arc(x,y,10,0,7); c.fill(); c.stroke(); c.restore(); };
L.seg=(c,pts,col,w=4)=>{ c.save(); c.strokeStyle=col; c.lineWidth=w; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); pts.forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b)); c.stroke(); c.restore(); };
L.sol=(c,x,y,w,col='#2563eb')=>{ c.save(); c.strokeStyle=col; c.lineWidth=4; c.beginPath(); c.moveTo(x-w/2,y); c.lineTo(x+w/2,y); c.stroke(); c.lineWidth=2; for(let i=x-w/2+6;i<=x+w/2;i+=12){ c.beginPath(); c.moveTo(i,y); c.lineTo(i-10,y+12); c.stroke(); } c.restore(); };
// graphe des liaisons : noeuds {x,y,t,col}, arcs [i,j,lab]
L.graphe=(c,N,E,o={})=>{ const r=o.r||36; c.save(); E.forEach(([i,j,lab],k)=>{ if(o.n!==undefined&&k>=o.n) return; const a=N[i], b=N[j]; c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.moveTo(a.x,a.y); c.lineTo(b.x,b.y); c.stroke(); if(lab){ D.pastille(c,lab,(a.x+b.x)/2+(o.dx||0),(a.y+b.y)/2+(o.dy||0),'#0f172a',{s:13}); } });
 N.forEach(n=>{ c.fillStyle=shade(n.col,.82); c.strokeStyle=n.col; c.lineWidth=4; c.beginPath(); c.arc(n.x,n.y,r,0,7); c.fill(); c.stroke(); D.t(c,n.t,n.x,n.y,{s:n.s||14,c:shade(n.col,-.35),w:900}); }); c.restore(); };
// étau : mode 'gris' ou 'couleur'
L.etau=(c,T,ox,oy,sc=1,mode='couleur',o={})=>{ c.save(); c.translate(ox,oy); c.scale(sc,sc); const g=mode==='gris'; const u=o.fixe?0:Math.sin(T*.7), x0=180+45*u, rot=u*9;
 const cA=g?'#94a3b8':CA, cB=g?'#a3aec0':CB, cV=g?'#7b8aa0':CC;
 rectP(c,0,140,520,50,cA); rectP(c,0,0,70,140,cA); rectP(c,450,60,70,80,cA); rectP(c,70,26,10,70,g?'#cbd5e1':shade(CA,.35));
 [44,78].forEach(y=>{ c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(75,y,4,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=1.2; c.stroke(); });
 rectP(c,x0,30,90,110,cB); rectP(c,x0-10,26,10,70,g?'#cbd5e1':shade(CB,.35));
 cylH(c,x0+60,x0+400,96,14,cV); c.strokeStyle='rgba(15,23,42,.35)'; c.lineWidth=1.6; for(let x=x0+250;x<x0+392;x+=9){ const xx=x+((rot*3)%9); c.beginPath(); c.moveTo(xx,82); c.lineTo(xx+6,110); c.stroke(); }
 rectP(c,450,60,70,80,cA);
 const hx=x0+400, hl=80*Math.cos(rot); c.fillStyle=lin(c,hx-6,0,hx+6,0,[[0,shade(cV,.4)],[1,cV]]); c.fillRect(hx-6,96-Math.abs(hl),12,2*Math.abs(hl)); [96-hl,96+hl].forEach(y=>ball(c,hx,y,11,cV));
 if(o.noms){ D.pastille(c,'corps + mors fixe',110,215,CA,{s:14}); D.pastille(c,'mors mobile',x0+45,0,CB,{s:14}); D.pastille(c,'vis de manœuvre',hx-40,-14,CC,{s:14}); }
 c.restore(); };
// schéma cinématique de l'étau
L.schemaEtau=(c,T,ox,oy,sc=1,o={})=>{ c.save(); c.translate(ox,oy); c.scale(sc,sc); const dx=o.fixe?0:26*Math.sin(T*.7);
 L.seg(c,[[20,0],[20,170],[400,170]],CA); L.seg(c,[[340,170],[340,104]],CA); L.sol(c,210,184,300,CA);
 L.sym(c,'glis',160+dx,170,.75,{B:CB,A:CA});
 L.seg(c,[[160+dx,139],[160+dx,20]],CB); L.seg(c,[[160+dx,124],[240+dx,124],[240+dx,104]],CB);
 L.sym(c,'piv',240+dx,80,.6,{A:CB,B:CC,a:0}); L.sym(c,'hel',340,80,.6,{A:CA,B:CC});
 L.seg(c,[[200+dx,80],[440+dx,80]],CC); const hl=34*Math.cos(dx/26*3); L.seg(c,[[440+dx,80-hl],[440+dx,80+hl]],CC);
 if(o.noms){ D.pastille(c,'glissière',160,200,'#0f172a',{s:12}); D.pastille(c,'pivot',240,30,'#0f172a',{s:12}); D.pastille(c,'hélicoïdale',350,30,'#0f172a',{s:12}); }
 c.restore(); };
// ciseaux : deux lames en pivot
L.ciseaux=(c,T,ox,oy,sc=1,mode='reel')=>{ c.save(); c.translate(ox,oy); c.scale(sc,sc); const a=.22+.2*Math.sin(T*2);
 [[a,CA],[-a,CB]].forEach(([b,col],i)=>{ c.save(); c.rotate(b); if(mode==='reel'){ L.piece(c,[[-20,-13],[200,-6],[240,3],[200,8],[-20,13]],col); c.strokeStyle=col; c.lineWidth=12; c.beginPath(); c.ellipse(-110,i?26:-26,44,26,0,0,7); c.stroke(); c.lineWidth=10; c.beginPath(); c.moveTo(-20,0); c.lineTo(-70,i?18:-18); c.stroke(); }
  else { L.seg(c,[[-150,i?26:-26],[0,0],[230,0]],col); } c.restore(); });
 if(mode==='reel') L.axe(c,0,0,9); else L.pivz(c,0,0,CA,CB,{berceau:false});
 c.restore(); };
// système bielle-manivelle : mode 'reel' ou 'schema'
L.bm=(c,T,ox,oy,sc=1,mode='reel',o={})=>{ c.save(); c.translate(ox,oy); c.scale(sc,sc); const a=o.a!==undefined?o.a:T*1.6, R=70, Lb=200, Ax=R*Math.cos(a), Ay=-R*Math.sin(a), Bx=Ax+Math.sqrt(Lb*Lb-Ay*Ay);
 if(mode==='reel'){ c.fillStyle='rgba(37,99,235,.12)'; c.fillRect(98,-50,362,100); rectP(c,98,-62,362,12,CA); rectP(c,98,50,362,12,CA); ball(c,0,0,96,'#dbeafe'); rectP(c,-40,96,80,30,CA);
  c.save(); c.translate(0,0); c.rotate(-a); L.piece(c,[[-26,-24],[R,-16],[R+20,0],[R,16],[-26,24]],CB); c.restore();
  c.save(); c.translate(Ax,Ay); c.rotate(Math.atan2(-Ay,Bx-Ax)); L.piece(c,[[-14,-12],[Lb,-9],[Lb,9],[-14,12]],CC); c.restore();
  rectP(c,Bx-30,-48,90,96,CD); L.axe(c,0,0,10); L.axe(c,Ax,Ay,8); L.axe(c,Bx,0,8);
  if(o.noms){ D.pastille(c,'bâti',330,-90,CA,{s:13}); D.pastille(c,'manivelle',-10,-120,CB,{s:13}); D.pastille(c,'bielle',(Ax+Bx)/2,Ay/2+40,CC,{s:13}); D.pastille(c,'piston',Bx+15,80,CD,{s:13}); } }
 else { L.sol(c,0,40,90,CA); L.seg(c,[[0,40],[0,18]],CA,3.2); L.seg(c,[[Bx-60,40],[Bx+120,40]],CA,3.2); L.sol(c,Bx+30,54,180,CA);
  L.seg(c,[[0,0],[Ax,Ay]],CB); L.seg(c,[[Ax,Ay],[Bx,0]],CC); L.sym(c,'glis',Bx+20,40,.6,{B:CD,A:CA}); L.seg(c,[[Bx,0],[Bx+20,0],[Bx+20,18]],CD);
  L.pivz(c,0,0,CB,CA); L.pivz(c,Ax,Ay,CC,CB,{berceau:false}); L.pivz(c,Bx,0,CC,CD,{berceau:false});
  if(o.noms){ D.pastille(c,'pivot',-50,-30,'#0f172a',{s:12}); D.pastille(c,'glissière',Bx+20,90,'#0f172a',{s:12}); } }
 c.restore(); };
// lampe de bureau articulée (schéma coloré)
L.lampe=(c,T,ox,oy,sc=1)=>{ c.save(); c.translate(ox,oy); c.scale(sc,sc); const a1=-1.15+.15*Math.sin(T*1.1), a2=.95+.25*Math.sin(T*.8+1), a3=.6+.3*Math.sin(T*1.3+2);
 const P0=[0,0], P1=[P0[0]+150*Math.cos(a1),P0[1]+150*Math.sin(a1)], P2=[P1[0]+150*Math.cos(a1+a2),P1[1]+150*Math.sin(a1+a2)];
 rectP(c,-70,10,140,26,CA); L.seg(c,[[0,10],[0,0]],CA); L.seg(c,[P0,P1],CB,7); L.seg(c,[P1,P2],CC,7);
 c.save(); c.translate(P2[0],P2[1]); c.rotate(a1+a2+a3); L.piece(c,[[0,-10],[30,-10],[70,-40],[70,40],[30,10],[0,10]],CD); c.restore();
 L.pivz(c,P0[0],P0[1],CB,CA,{berceau:false}); L.pivz(c,P1[0],P1[1],CC,CB,{berceau:false}); L.pivz(c,P2[0],P2[1],CD,CC,{berceau:false}); c.restore(); };

// ---------- solutions technologiques (vues en coupe) ----------
const ACIER='#94a3b8';
L.hrect=(c,x,y,w,h,col)=>{ c.save(); c.fillStyle=shade(col,.75); c.fillRect(x,y,w,h); c.beginPath(); c.rect(x,y,w,h); c.clip(); c.strokeStyle=col; c.lineWidth=1.6; for(let k=-h;k<w;k+=9){ c.beginPath(); c.moveTo(x+k,y+h); c.lineTo(x+k+h,y); c.stroke(); } c.restore(); c.strokeStyle=shade(col,-.3); c.lineWidth=2; c.strokeRect(x,y,w,h); };
const acier=(c,x,y,w,h)=>{ c.fillStyle=lin(c,x,y,x+w,y,[[0,'#e2e8f0'],[.5,'#94a3b8'],[1,'#475569']]); c.fillRect(x,y,w,h); c.strokeStyle='#334155'; c.lineWidth=1.5; c.strokeRect(x,y,w,h); };
const acierH=(c,x,y,w,h)=>{ c.fillStyle=lin(c,x,y,x,y+h,[[0,'#e2e8f0'],[.5,'#94a3b8'],[1,'#475569']]); c.fillRect(x,y,w,h); c.strokeStyle='#334155'; c.lineWidth=1.5; c.strokeRect(x,y,w,h); };
const lab=(c,t,x,y,col='#0f172a')=>D.pastille(c,t,x,y,col,{s:12});
L.techno=(c,k,T,cx,cy,s=1,o={})=>{ c.save(); c.translate(cx,cy); c.scale(s,s); const u=Math.max(0,Math.sin(T*1.1)), off=u*70, nm=o.noms!==false;
 if(k==='boulon'||k==='rivet'){ L.hrect(c,-180,-40,360,40,CA); L.hrect(c,-180,0,360,40,CB); c.fillStyle='#fff'; c.fillRect(-12,-40,24,80);
  if(k==='boulon'){ acier(c,-10,-40-off,20,106); c.strokeStyle='rgba(15,23,42,.45)'; for(let y=20-off;y<64-off;y+=6){ c.beginPath(); c.moveTo(-10,y); c.lineTo(10,y+4); c.stroke(); } acierH(c,-30,-62-off,60,22); acierH(c,-26,42+off*1.1,52,22); if(nm){ lab(c,'vis',80,-90); lab(c,'écrou',90,90); } }
  else { const v=(Math.sin(T*1.1)+1)/2; acier(c,-10,-40,20,80+30*(1-v)); c.fillStyle=lin(c,0,-60,0,-40,[[0,'#e2e8f0'],[1,'#64748b']]); c.beginPath(); c.ellipse(0,-40,28,18,0,PI,0); c.fill(); c.strokeStyle='#334155'; c.stroke(); if(v>0.02){ c.beginPath(); c.ellipse(0,40,28*v+10*(1-v),18*v,0,0,PI); c.fill(); c.stroke(); } if(nm) lab(c,'rivet : on écrase la tige',0,100); } }
 if(k==='goupille'){ L.hrect(c,-80,-80,160,48,CA); L.hrect(c,-80,32,160,48,CA); cylH(c,-210,210,0,32,CB); acier(c,-8,-96-off,16,192); if(nm){ lab(c,'goupille',90,-110); lab(c,'moyeu',-150,-60,CA); lab(c,'arbre',170,60,CB); } }
 if(k==='soudure'){ L.hrect(c,-200,-20,186,40,CA); L.hrect(c,14,-20,186,40,CB); c.fillStyle='#6b7280'; c.beginPath(); c.moveTo(-26,-20); c.quadraticCurveTo(0,-44,26,-20); c.lineTo(14,20); c.lineTo(-14,20); c.closePath(); c.fill(); c.strokeStyle='#374151'; c.lineWidth=1.5; c.stroke(); for(let i=-18;i<=18;i+=6){ c.beginPath(); c.arc(i,-24,5,PI,0); c.stroke(); }
  const g=c.createRadialGradient(0,-30,2,0,-30,60); g.addColorStop(0,`rgba(251,146,60,${.25+.35*u})`); g.addColorStop(1,'rgba(251,146,60,0)'); c.fillStyle=g; c.fillRect(-70,-90,140,120); if(nm) lab(c,'cordon de soudure',0,-80); }
 if(k==='colle'){ L.hrect(c,-200,-40,260,36,CA); c.fillStyle='#facc15'; c.fillRect(-60,-4,120,8); c.strokeStyle='#a16207'; c.strokeRect(-60,-4,120,8); L.hrect(c,-60,4,260,36,CB); if(nm) lab(c,'couche de colle',0,-70,'#a16207'); }
 if(k==='direct'||k==='coussinet'){ const a=T*3; L.hrect(c,-100,-90,200,50,CA); L.hrect(c,-100,40,200,50,CA); if(k==='coussinet'){ L.hrect(c,-100,-40,200,10,'#b45309'); L.hrect(c,-100,30,200,10,'#b45309'); cylH(c,-210,210,0,30,CB,a); if(nm) lab(c,'coussinet (bague en bronze)',0,120,'#b45309'); }
  else { cylH(c,-210,210,0,40,CB,a); c.fillStyle=`rgba(220,38,38,${.25+.25*Math.sin(T*6)})`; c.fillRect(-100,-44,200,8); c.fillRect(-100,36,200,8); if(nm) lab(c,'frottement direct : usure et chaleur',0,120,'#dc2626'); } }
 if(k==='roulement'){ const a=T*3; L.hrect(c,-120,-104,240,46,CA); L.hrect(c,-120,58,240,46,CA); cylH(c,-210,210,0,30,CB,a);
  for(const x of [-60,60]){ [-1,1].forEach(sg=>{ acierH(c,x-20,sg<0?-58:48,40,10); acierH(c,x-20,sg<0?-40:30,40,10); ball(c,x,sg*44,8,'#cbd5e1',a*.5); }); } if(nm) lab(c,'deux roulements à billes',0,130); }
 if(k==='roulface'){ const a=T*1.2; c.fillStyle=lin(c,-110,-110,110,110,[[0,'#f1f5f9'],[1,'#64748b']]); c.beginPath(); c.arc(0,0,110,0,7); c.moveTo(86,0); c.arc(0,0,86,0,7,true); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.arc(0,0,110,0,7); c.stroke(); c.beginPath(); c.arc(0,0,86,0,7); c.stroke();
  c.fillStyle=lin(c,-60,-60,60,60,[[0,'#f1f5f9'],[1,'#64748b']]); c.beginPath(); c.arc(0,0,62,0,7); c.moveTo(40,0); c.arc(0,0,40,0,7,true); c.fill(); c.beginPath(); c.arc(0,0,62,0,7); c.stroke(); c.beginPath(); c.arc(0,0,40,0,7); c.stroke();
  for(let i=0;i<10;i++){ const b=a*.5+i*PI/5; ball(c,74*Math.cos(b),74*Math.sin(b),11,'#e2e8f0',a*2); } c.save(); c.rotate(a); c.fillStyle=CB; c.beginPath(); c.arc(0,0,40,0,7); c.fill(); c.strokeStyle='#fff'; c.lineWidth=3; c.beginPath(); c.moveTo(0,0); c.lineTo(36,0); c.stroke(); c.restore();
  if(nm){ lab(c,'bague extérieure (fixe)',0,-128); lab(c,'billes',150,40); lab(c,'arbre',0,138,CB); } }
 if(k==='arrets'){ const tx=3*Math.sin(T*5); L.hrect(c,-90,-80,180,50,CA); L.hrect(c,-90,30,180,50,CA); cylH(c,-210+tx,-90+tx,0,46,CB); cylH(c,-90+tx,210+tx,0,30,CB); c.fillStyle='#111827'; c.fillRect(92+tx,-38,8,76);
  if(nm){ lab(c,'épaulement',-150,-70,CB); lab(c,'anneau élastique (circlip)',130,-70); D.fl(c,-150,-56,-96,-38,'#334155',2,10); D.fl(c,120,-56,98,-40,'#334155',2,10); lab(c,'la translation est bloquée des deux côtés',0,115,'#dc2626'); } }
 if(k==='aronde'){ c.fillStyle='#fff'; L.hrect(c,-160,30,320,60,CA); c.fillStyle=shade(CA,.75); c.beginPath(); c.moveTo(-160,30); c.lineTo(-90,30); c.lineTo(-70,-30); c.lineTo(-160,-30); c.closePath(); c.fill(); c.beginPath(); c.moveTo(160,30); c.lineTo(90,30); c.lineTo(70,-30); c.lineTo(160,-30); c.closePath(); c.fill(); c.strokeStyle=shade(CA,-.3); c.lineWidth=2; c.stroke();
  c.save(); c.beginPath(); c.moveTo(-160,-30); c.lineTo(-70,-30); c.lineTo(-90,30); c.lineTo(-160,30); c.closePath(); c.moveTo(160,-30); c.lineTo(70,-30); c.lineTo(90,30); c.lineTo(160,30); c.closePath(); c.clip(); c.strokeStyle=CA; c.lineWidth=1.6; for(let q=-260;q<260;q+=9){ c.beginPath(); c.moveTo(q,30); c.lineTo(q+60,-30); c.stroke(); } c.restore();
  c.save(); c.fillStyle=shade(CB,.75); c.beginPath(); c.moveTo(-68,-30); c.lineTo(68,-30); c.lineTo(88,28); c.lineTo(-88,28); c.closePath(); c.fill(); c.strokeStyle=shade(CB,-.3); c.lineWidth=2; c.stroke(); c.clip(); c.strokeStyle=CB; c.lineWidth=1.6; for(let q=-200;q<200;q+=9){ c.beginPath(); c.moveTo(q,28); c.lineTo(q+60,-32); c.stroke(); } c.restore(); L.hrect(c,-120,-90,240,60,CB);
  if(nm){ lab(c,'coulisseau',0,-110,CB); lab(c,'glissière en queue d’aronde (vue en bout)',0,118); } }
 if(k==='rail'){ const tx=110*Math.sin(T*1.1); acierH(c,-215,20,430,34); for(let x=-210;x<215;x+=40){ c.fillStyle='#334155'; c.beginPath(); c.arc(x+20,37,5,0,7); c.fill(); } rectP(c,-70+tx,-40,140,56,CB); for(let i=0;i<7;i++){ ball(c,-54+tx+i*18,18,6,'#e2e8f0',T*5); }
  if(nm){ lab(c,'rail',-150,80); lab(c,'patin à billes',tx,-62,CB); } }
 if(k==='clavette'){ const tx=50*Math.sin(T*1.1); c.save(); c.translate(-110,0); L.hrect(c,-10,-10,20,20,CB); c.fillStyle=shade(CA,.75); c.beginPath(); c.arc(0,0,80,0,7); c.moveTo(40,0); c.arc(0,0,40,0,7,true); c.fill('evenodd'); c.save(); c.beginPath(); c.arc(0,0,80,0,7); c.moveTo(40,0); c.arc(0,0,40,0,7,true); c.clip('evenodd'); c.strokeStyle=CA; c.lineWidth=1.6; for(let q=-170;q<170;q+=9){ c.beginPath(); c.moveTo(q,80); c.lineTo(q+160,-80); c.stroke(); } c.restore(); c.strokeStyle=shade(CA,-.3); c.lineWidth=2; c.beginPath(); c.arc(0,0,80,0,7); c.stroke();
   c.fillStyle=shade(CB,.75); c.beginPath(); c.arc(0,0,40,0,7); c.fill(); c.save(); c.beginPath(); c.arc(0,0,40,0,7); c.clip(); c.strokeStyle=CB; for(let q=-90;q<90;q+=9){ c.beginPath(); c.moveTo(q,40); c.lineTo(q+80,-40); c.stroke(); } c.restore(); c.strokeStyle=shade(CB,-.3); c.beginPath(); c.arc(0,0,40,0,7); c.stroke(); acierH(c,-10,-52,20,22); c.restore();
  cylH(c,10,215,0,26,CB); L.hrect(c,90+tx,-56,60,30,CA); L.hrect(c,90+tx,26,60,30,CA); acierH(c,90+tx,-34,60,8);
  if(nm){ lab(c,'clavette',-110,-100); lab(c,'vue en coupe',-110,105); lab(c,'le moyeu coulisse sans tourner',110,105); } }
 if(k==='vispas'){ const n=(T*.45)%4, pp=32, x=-150+n*pp, a=n*2*PI; cylH(c,-215,215,0,22,CA); c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=2; for(let xx=-214;xx<214;xx+=pp){ c.beginPath(); c.moveTo(xx,-22); c.lineTo(xx+16,22); c.stroke(); }
  rectP(c,x-30,-44,60,88,CB); for(let j=0;j<6;j++){ const b=a+j*PI/3; if(Math.cos(b)<0) continue; c.strokeStyle='rgba(124,45,18,.6)'; c.lineWidth=2; c.beginPath(); c.moveTo(x+28*Math.sin(b),-44); c.lineTo(x+28*Math.sin(b),44); c.stroke(); }
  c.strokeStyle='#334155'; c.lineWidth=2; c.beginPath(); c.moveTo(-150,80); c.lineTo(10,80); c.stroke(); for(let i=0;i<=4;i++){ c.beginPath(); c.moveTo(-150+i*pp,72); c.lineTo(-150+i*pp,88); c.stroke(); if(i<4) D.t(c,'1 pas',-130+i*pp,100,{s:10,c:'#475569',w:700}); } if(x>-136) D.fl(c,-150,62,x,62,'#dc2626',3,12);
  D.carte(c,60,-120,170,64,'#0f4c81',{f:'#fff'}); D.t(c,Math.floor(n)+' tour'+(Math.floor(n)>1?'s':''),145,-100,{s:17,c:'#0f4c81',w:900}); D.t(c,'avance : '+Math.floor(n)+' pas',145,-74,{s:14,c:'#dc2626',w:800}); }
 c.restore(); };

// ---------- transmission / transformation de mouvement ----------
L.roue=(c,x,y,n,ang,col,m=8)=>{ const rp=m*n/2, h=m*.55; c.save(); c.translate(x,y); c.rotate(ang); c.beginPath();
 for(let k=0;k<n;k++){ const a0=k*2*PI/n, d=PI/n; [[a0-d*.55,rp-h],[a0-d*.3,rp+h],[a0+d*.3,rp+h],[a0+d*.55,rp-h],[a0+d*1.45,rp-h]].forEach(([a,rr],i)=>{ const px=rr*Math.cos(a), py=rr*Math.sin(a); (k||i)?c.lineTo(px,py):c.moveTo(px,py); }); } c.closePath();
 const g=c.createRadialGradient(-rp*.3,-rp*.3,rp*.1,0,0,rp+h); g.addColorStop(0,shade(col,.55)); g.addColorStop(1,col); c.fillStyle=g; c.fill(); c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=1.3; c.stroke();
 c.fillStyle='rgba(255,255,255,.28)'; c.beginPath(); c.arc(0,0,rp*.62,0,7); c.fill(); c.fillStyle='#1e293b'; c.beginPath(); c.arc(0,0,Math.max(5,rp*.13),0,7); c.fill(); c.fillStyle='#fde047'; c.beginPath(); c.arc(rp*.75,0,Math.max(4,rp*.08),0,7); c.fill(); c.strokeStyle='#713f12'; c.lineWidth=1; c.stroke(); c.restore(); return rp; };
const tours=(c,x,y,t,col)=>{ D.carte(c,x-70,y-24,140,48,col,{f:'#fff'}); D.t(c,t,x,y,{s:15,c:col,w:900}); };
L.meca=(c,k,T,cx,cy,s=1,o={})=>{ c.save(); c.translate(cx,cy); c.scale(s,s);
 if(k==='engr'){ const Z1=o.Z1||12, Z2=o.Z2||24, m=o.m||8, r1=m*Z1/2, r2=m*Z2/2, x1=-(r1+r2)/2, x2=x1+r1+r2, w=o.w===undefined?1.2:o.w, a1=T*w, a2=-a1*Z1/Z2+PI+PI/Z2;
  L.roue(c,x1,0,Z1,a1,CB,m); L.roue(c,x2,0,Z2,a2,CA,m);
  if(o.fleches!==false){ D.moment(c,x1,0,r1+22,-2.4,-.8,CB,3.5,''); D.moment(c,x2,0,r2+22,-.8,-2.4,CA,3.5,''); }
  if(o.noms!==false){ D.pastille(c,'Z1 = '+Z1+' dents',x1,r1+46,CB,{s:13}); D.pastille(c,'Z2 = '+Z2+' dents',x2,r2+40,CA,{s:13}); }
  if(o.compte){ const t1=a1/(2*PI); tours(c,x1,-r2-40,'menante : '+t1.toFixed(1)+' tr',CB); tours(c,x2+40,-r2-40,'menée : '+(t1*Z1/Z2).toFixed(1)+' tr',CA); } }
 if(k==='poulies'){ const r1=o.r1||40, r2=o.r2||80, x1=-140, x2=140, d=x2-x1, b=Math.asin((r1-r2)/d), a1=T*(o.w||1.5), a2=a1*r1/r2;
  const T1=[x1+r1*Math.sin(b),-r1*Math.cos(b)], T2=[x2+r2*Math.sin(b),-r2*Math.cos(b)], B1=[x1+r1*Math.sin(b),r1*Math.cos(b)], B2=[x2+r2*Math.sin(b),r2*Math.cos(b)];
  c.save(); c.strokeStyle='#1f2937'; c.lineWidth=9; c.lineCap='round'; c.beginPath(); c.moveTo(...T1); c.lineTo(...T2); c.moveTo(...B1); c.lineTo(...B2); c.stroke(); c.beginPath(); c.arc(x1,0,r1+2,-PI/2-b,PI/2+b,true); c.stroke(); c.beginPath(); c.arc(x2,0,r2+2,-PI/2-b,PI/2+b); c.stroke(); c.restore();
  c.save(); c.strokeStyle='#fbbf24'; c.lineWidth=2; c.setLineDash([10,14]); c.lineDashOffset=-a1*r1; c.beginPath(); c.moveTo(...T1); c.lineTo(...T2); c.stroke(); c.lineDashOffset=a1*r1; c.beginPath(); c.moveTo(...B1); c.lineTo(...B2); c.stroke(); c.restore();
  D.poulie(c,x1,0,r1,a1,CB); D.poulie(c,x2,0,r2,a2,CA);
  if(o.noms!==false){ D.pastille(c,'D1',x1,r1+40,CB,{s:13}); D.pastille(c,'D2',x2,r2+36,CA,{s:13}); D.pastille(c,'courroie',0,-r2-14,'#1f2937',{s:12}); }
  if(o.compte){ const t1=a1/(2*PI); tours(c,x1,-r2-60,'menante : '+t1.toFixed(1)+' tr',CB); tours(c,x2,-r2-60,'menée : '+(t1*r1/r2).toFixed(1)+' tr',CA); } }
 if(k==='crem'){ const n=16, m=8, rp=m*n/2, p=PI*m, a=o.a!==undefined?o.a:1.3*Math.sin(T*.7), off=-rp*a, yr=rp-30; const h=m*.55;
  c.save(); c.beginPath(); c.rect(-250,yr-30,500,90); c.clip(); c.fillStyle=lin(c,0,yr,0,yr+40,[[0,shade(CC,.4)],[1,CC]]); c.beginPath(); c.moveTo(-260,yr+40); for(let x=-260+((off%p)+p)%p-p*2+p/2;x<280;x+=p){ c.lineTo(x-p*.275,yr+h); c.lineTo(x-p*.15,yr-h); c.lineTo(x+p*.15,yr-h); c.lineTo(x+p*.275,yr+h); } c.lineTo(280,yr+h); c.lineTo(280,yr+40); c.closePath(); c.fill(); c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=1.3; c.stroke(); c.restore();
  L.roue(c,0,-30,n,a,CB,m);
  if(o.noms!==false){ D.pastille(c,'pignon',0,-30-rp-26,CB,{s:13}); D.pastille(c,'crémaillère',-170,yr+60,CC,{s:13}); }
  if(o.fleches!==false){ const v=Math.cos(T*.7); if(Math.abs(v)>.2){ const sg=v>0?-1:1; D.fl(c,120,yr+70,120+sg*60,yr+70,'#dc2626',3.5,14); } } }
 if(k==='came'){ const a=T*1.3, R=70, e=28, ex=e*Math.cos(a), ey=e*Math.sin(a), yt=ey-Math.sqrt(R*R-ex*ex);
  c.fillStyle=lin(c,0,-R,0,R,[[0,shade(CB,.5)],[1,CB]]); c.beginPath(); c.arc(ex,ey,R,0,7); c.fill(); c.strokeStyle='rgba(15,23,42,.5)'; c.lineWidth=1.5; c.stroke(); L.axe(c,0,0,9);
  acier(c,-9,yt-170,18,170); c.fillStyle='#475569'; c.beginPath(); c.arc(0,yt-4,9,0,7); c.fill(); L.hrect(c,-60,-210,40,50,CA); L.hrect(c,20,-210,40,50,CA);
  if(o.noms!==false){ D.pastille(c,'came',ex+90,ey+60,CB,{s:13}); D.pastille(c,'poussoir',135,yt-120,'#334155',{s:13}); }
  if(o.graphe){ const gx=180, gy=-60; c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.beginPath(); c.moveTo(gx,gy-60); c.lineTo(gx,gy+60); c.lineTo(gx+220,gy+60); c.stroke(); c.strokeStyle=CB; c.lineWidth=3; c.beginPath(); for(let i=0;i<=200;i++){ const aa=a-(200-i)*.03; const yy=(e*Math.sin(aa)-Math.sqrt(R*R-Math.pow(e*Math.cos(aa),2))+R)*1.4; i?c.lineTo(gx+i,gy+yy):c.moveTo(gx+i,gy+yy); } c.stroke(); D.t(c,'hauteur du poussoir',gx+110,gy+80,{s:12,c:'#475569',w:800}); } }
 if(k==='bmc'){ L.bm(c,T,-150,0,1,'reel',{a:o.a}); c.save(); c.setLineDash([6,5]); c.strokeStyle='#7c3aed'; c.lineWidth=2; c.strokeRect(-150+130-30,-48,90,96); c.strokeRect(-150+270-30,-48,90,96); c.restore();
  D.cote(c,-150+100,-80,-150+240,-80,'',CD); D.pastille(c,'course = 2 × R',-150+170,-112,CD,{s:14}); D.cote(c,-150,0,-150+70*Math.cos(o.a||T*1.6),-70*Math.sin(o.a||T*1.6),'',CB); }
 c.restore(); };

// ---------- études de cas : portail coulissant, vélo ----------
L.portail=(c,T,cx,cy,s=1,o={})=>{ c.save(); c.translate(cx,cy); c.scale(s,s); const dx=o.dx!==undefined?o.dx:80+70*Math.sin(T*.45), rp=20, a=dx/rp;
 c.fillStyle=lin(c,0,58,0,80,[[0,'#d6d3d1'],[1,'#a8a29e']]); c.fillRect(-330,58,660,24); acierH(c,-330,52,660,6);
 c.save(); c.translate(dx-120,0); rectP(c,-220,-170,440,14,CB); rectP(c,-220,22,440,14,CB); for(let x=-210;x<=210;x+=30){ c.fillStyle=lin(c,x-4,0,x+4,0,[[0,shade(CB,.4)],[1,CB]]); c.fillRect(x-4,-158,8,182); }
  c.fillStyle=lin(c,0,-10,0,6,[[0,shade(CC,.4)],[1,CC]]); c.fillRect(-220,-8,440,10); c.fillStyle=CC; for(let x=-218;x<220;x+=PI*4){ c.beginPath(); c.moveTo(x,2); c.lineTo(x+2,7); c.lineTo(x+6.5,7); c.lineTo(x+8.5,2); c.closePath(); c.fill(); }
  [-170,170].forEach(x=>{ ball(c,x,44,12,'#64748b',dx/12); }); c.restore();
 L.roue(c,0,4+rp+3,10,a,'#f59e0b',4); rectP(c,-46,34,92,24,'#475569'); D.t(c,'moteur',0,46,{s:11,c:'#fff',w:800});
 if(o.noms){ D.pastille(c,'portail',dx-120,-196,CB,{s:13}); D.pastille(c,'crémaillère',dx+30,-30,CC,{s:12}); D.pastille(c,'pignon',70,64,'#b45309',{s:12}); D.pastille(c,'galets sur rail',-250,96,'#475569',{s:12}); }
 c.restore(); };
L.velo=(c,T,cx,cy,s=1,o={})=>{ c.save(); c.translate(cx,cy); c.scale(s,s); const Z1=o.Z1||32, Z2=o.Z2||12, m=4, r1=m*Z1/2, r2=m*Z2/2, x1=-110, x2=170, a1=T*(o.w||.9), a2=a1*Z1/Z2, R=150;
 c.save(); c.translate(x2,0); c.rotate(a2); c.strokeStyle='#1f2937'; c.lineWidth=12; c.beginPath(); c.arc(0,0,R,0,7); c.stroke(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; for(let i=0;i<16;i++){ const b=i*PI/8; c.beginPath(); c.moveTo(0,0); c.lineTo(R*Math.cos(b),R*Math.sin(b)); c.stroke(); } c.fillStyle='#fde047'; c.beginPath(); c.arc(R*.8,0,6,0,7); c.fill(); c.restore();
 L.seg(c,[[x1,0],[x2,0]],'#64748b',8); L.seg(c,[[x1,0],[x1+60,-170],[x2,0]],'#64748b',8); L.seg(c,[[x1+60,-170],[x1+230,-170]],'#64748b',8); L.seg(c,[[x1+60,-170],[x1+50,-200]],'#64748b',6); c.fillStyle='#1f2937'; D.boite(c,x1+15,-212,70,14,7); c.fill();
 const d=x2-x1, b=Math.asin((r1-r2)/d); c.save(); c.strokeStyle='#111827'; c.lineWidth=5; c.setLineDash([5,3]); c.lineDashOffset=-a1*r1; c.beginPath(); c.moveTo(x1+r1*Math.sin(b),-r1*Math.cos(b)); c.lineTo(x2+r2*Math.sin(b),-r2*Math.cos(b)); c.stroke(); c.lineDashOffset=a1*r1; c.beginPath(); c.moveTo(x1+r1*Math.sin(b),r1*Math.cos(b)); c.lineTo(x2+r2*Math.sin(b),r2*Math.cos(b)); c.stroke(); c.restore();
 L.roue(c,x1,0,Z1,a1,CB,m); L.roue(c,x2,0,Z2,a2,CA,m);
 const px=x1+80*Math.cos(a1), py=80*Math.sin(a1); L.seg(c,[[x1,0],[px,py]],'#334155',10); c.fillStyle='#111827'; c.fillRect(px-22,py-6,44,12);
 if(o.noms!==false){ D.pastille(c,'plateau Z1 = '+Z1,x1,r1+60,CB,{s:12}); D.pastille(c,'pignon Z2 = '+Z2,x2,-R-24,CA,{s:12}); D.pastille(c,'chaîne',30,-r1-6,'#111827',{s:11}); }
 if(o.compte){ const t=a1/(2*PI); D.carte(c,-300,-200,160,70,'#0f4c81',{f:'#fff'}); D.t(c,'pédalier : '+t.toFixed(1)+' tr',-220,-176,{s:13,c:CB,w:900}); D.t(c,'roue : '+(t*Z1/Z2).toFixed(1)+' tr',-220,-150,{s:13,c:CA,w:900}); }
 c.restore(); };

L.img=(k,w=200,h=120,sc=1)=>{ const cv=document.createElement('canvas'); cv.width=w*2; cv.height=h*2; const c=cv.getContext('2d'); c.scale(2,2); c.fillStyle='#fff'; c.fillRect(0,0,w,h); L.sym(c,k,w/2,h/2,sc); return `<img alt="symbole" src="${cv.toDataURL()}" style="width:${w}px;max-width:100%;height:auto;display:block;margin:6px auto;border-radius:10px;border:1px solid #e2e8f0">`; };
})();

/* ===================== NRM : dessins de la séquence « Mécanique normalisée » ===================== */
const NRM=(()=>{ const N={}, D=K.D, PI=Math.PI, L=LIA;
 const lin=L.lin, shade=(c,a)=>{ const n=parseInt(c.slice(1),16); let r=n>>16, g=(n>>8)&255, b=n&255; if(a>=0){ r+=(255-r)*a; g+=(255-g)*a; b+=(255-b)*a; } else { r*=1+a; g*=1+a; b*=1+a; } return `rgb(${r|0},${g|0},${b|0})`; };
 N.shade=shade; N.BLEU='#2563eb'; N.ORANGE='#ea580c'; N.VERT='#16a34a'; N.ROUGE='#dc2626'; N.GRIS='#475569';
 // trait mixte (axe)
 N.axe=(c,x1,y1,x2,y2,col='#64748b')=>{ c.save(); c.strokeStyle=col; c.lineWidth=1.3; c.setLineDash([16,4,3,4]); c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); c.restore(); };
 // arbre vu de côté (cylindre horizontal)
 N.arbre=(c,x,y,Lg,R,col='#94a3b8')=>{ c.save(); c.fillStyle=lin(c,0,y-R,0,y+R,[[0,shade(col,.6)],[.45,col],[1,shade(col,-.45)]]); c.fillRect(x,y-R,Lg,2*R); c.strokeStyle='#1e293b'; c.lineWidth=1.8; c.strokeRect(x,y-R,Lg,2*R); c.restore(); N.axe(c,x-14,y,x+Lg+14,y); };
 // hachures dans un rectangle
 N.hach=(c,x,y,w,h,col='#475569',pas=8)=>{ c.save(); c.fillStyle='#f8fafc'; c.fillRect(x,y,w,h); c.beginPath(); c.rect(x,y,w,h); c.clip(); c.strokeStyle=col; c.lineWidth=1.2; for(let k=-h;k<w;k+=pas){ c.beginPath(); c.moveTo(x+k,y+h); c.lineTo(x+k+h,y); c.stroke(); } c.restore(); c.strokeStyle='#1e293b'; c.lineWidth=1.8; c.strokeRect(x,y,w,h); };
 // alésage en coupe : deux bandes hachurées
 N.alesage=(c,x,y,Lg,R,ep,col='#2563eb')=>{ N.hach(c,x,y-R-ep,Lg,ep,col); N.hach(c,x,y+R,Lg,ep,col); N.axe(c,x-14,y,x+Lg+14,y); };
 // cote horizontale avec lignes d'attache
 N.coteH=(c,x1,x2,y,yA,txt,col='#0f172a',o={})=>{ c.save(); c.strokeStyle=col; c.lineWidth=1.1; if(yA!==null){ c.beginPath(); c.moveTo(x1,yA); c.lineTo(x1,y+(y>yA?6:-6)); c.moveTo(x2,yA); c.lineTo(x2,y+(y>yA?6:-6)); c.stroke(); } c.restore();
  D.fl(c,(x1+x2)/2,y,x1,y,col,1.4,10); D.fl(c,(x1+x2)/2,y,x2,y,col,1.4,10); if(txt){ c.save(); c.font=`${o.w||700} ${o.s||16}px Cambria,'Times New Roman',serif`; c.textAlign='center'; c.textBaseline='bottom'; const w=c.measureText(txt).width+8; c.fillStyle=o.fond||'rgba(255,255,255,.92)'; c.fillRect((x1+x2)/2-w/2,y-(o.s||16)-6,w,(o.s||16)+4); c.fillStyle=col; c.fillText(txt,(x1+x2)/2,y-3); c.restore(); } };
 // cote verticale (diamètre) avec lignes d'attache
 N.coteV=(c,y1,y2,x,xA,txt,col='#0f172a',o={})=>{ c.save(); c.strokeStyle=col; c.lineWidth=1.1; if(xA!==null){ c.beginPath(); c.moveTo(xA,y1); c.lineTo(x+(x>xA?6:-6),y1); c.moveTo(xA,y2); c.lineTo(x+(x>xA?6:-6),y2); c.stroke(); } c.restore();
  D.fl(c,x,(y1+y2)/2,x,y1,col,1.4,10); D.fl(c,x,(y1+y2)/2,x,y2,col,1.4,10); if(txt){ c.save(); c.translate(x-5,(y1+y2)/2); c.rotate(-PI/2); c.font=`${o.w||700} ${o.s||16}px Cambria,'Times New Roman',serif`; c.textAlign='center'; c.textBaseline='bottom'; const w=c.measureText(txt).width+8; c.fillStyle=o.fond||'rgba(255,255,255,.92)'; c.fillRect(-w/2,-(o.s||16)-4,w,(o.s||16)+4); c.fillStyle=col; c.fillText(txt,0,-1); c.restore(); } };
 // texte simple
 N.t=(c,txt,x,y,o={})=>{ c.save(); c.font=`${o.w||700} ${o.s||15}px ${o.serif?"Cambria,'Times New Roman',serif":"Inter,'Segoe UI',sans-serif"}`; c.textAlign=o.a||'center'; c.textBaseline=o.b||'middle'; c.fillStyle=o.c||'#0f172a'; c.fillText(txt,x,y); c.restore(); };
 // diagramme des zones de tolérance (ligne zéro, échelle en µm)
 N.zones=(c,x0,y0,k,Z,o={})=>{ const w=o.w||90, g=o.g||40; c.save(); c.strokeStyle='#0f172a'; c.lineWidth=2.2; c.beginPath(); c.moveTo(x0-30,y0); c.lineTo(x0+Z.length*(w+g)+10,y0); c.stroke(); N.t(c,'ligne zéro (cote nominale)',x0-30,y0+16,{s:12,a:'left',c:'#334155'});
  Z.forEach((z,i)=>{ if(!z) return; const x=x0+i*(w+g), ya=y0-z.hi*k, yb=y0-z.lo*k; c.globalAlpha=z.al??1; c.fillStyle=shade(z.col,.55); c.fillRect(x,ya,w,yb-ya); c.strokeStyle=z.col; c.lineWidth=2.5; c.strokeRect(x,ya,w,yb-ya);
   c.save(); c.beginPath(); c.rect(x,ya,w,yb-ya); c.clip(); c.strokeStyle=shade(z.col,.15); c.lineWidth=1.2; for(let q=-200;q<w+200;q+=10){ c.beginPath(); c.moveTo(x+q,yb); c.lineTo(x+q+(yb-ya),ya); c.stroke(); } c.restore();
   N.t(c,z.lab,x+w/2,Math.min(ya,yb)-14,{s:17,c:shade(z.col,-.35),w:900}); if(o.val!==false){ N.t(c,(z.hi>0?'+':'')+z.hi,x+w+6,ya,{s:12,a:'left',c:'#334155'}); N.t(c,(z.lo>0?'+':'')+z.lo,x+w+6,yb,{s:12,a:'left',c:'#334155'}); } c.globalAlpha=1; });
  c.restore(); };
 // flèche double verticale avec étiquette
 N.dbl=(c,x,y1,y2,col,lab,o={})=>{ const m=(y1+y2)/2; if(Math.abs(y2-y1)>22){ D.fl(c,x,m,x,y1,col,2.2,11); D.fl(c,x,m,x,y2,col,2.2,11); } else { c.strokeStyle=col; c.lineWidth=2.2; c.beginPath(); c.moveTo(x,y1); c.lineTo(x,y2); c.stroke(); } if(lab) D.pastille(c,lab,x+(o.dx??0),m+(o.dy??0),col,{s:13}); };
 // cote tolérancée : texte nominal + écarts superposés (sup au-dessus, inf en dessous) ou ±
 N.lab=(c,x,y,nom,sup,inf,col='#0f172a',s=17)=>{ c.save(); c.font=`700 ${s}px Cambria,'Times New Roman',serif`; const w1=c.measureText(nom).width; c.font=`700 ${s*.68}px Cambria,'Times New Roman',serif`;
  const pm=inf===null; const w2=pm?0:Math.max(c.measureText(sup).width,c.measureText(inf).width); c.font=`700 ${s}px Cambria,'Times New Roman',serif`; const w3=pm?c.measureText(sup).width:0; const W=w1+w2+w3+12;
  c.fillStyle='rgba(255,255,255,.94)'; c.fillRect(x-W/2,y-s-8,W,s+12); c.fillStyle=col; c.textBaseline='alphabetic'; c.textAlign='left'; c.fillText(nom+(pm?sup:''),x-W/2+6,y);
  if(!pm){ c.font=`700 ${s*.68}px Cambria,'Times New Roman',serif`; c.fillText(sup,x-W/2+6+w1+2,y-s*.5); c.fillText(inf,x-W/2+6+w1+2,y+2); } c.restore(); };
 N.coteTol=(c,x1,x2,y,yA,nom,sup,inf,col='#0f172a')=>{ N.coteH(c,x1,x2,y,yA,'',col); N.lab(c,(x1+x2)/2,y-6,nom,sup,inf,col); };
 N.coteTolV=(c,y1,y2,x,xA,nom,sup,inf,col='#0f172a')=>{ N.coteV(c,y1,y2,x,xA,'',col); c.save(); c.translate(x-8,(y1+y2)/2); c.rotate(-PI/2); N.lab(c,0,0,nom,sup,inf,col); c.restore(); };
 // ---------- tolérances géométriques ----------
 N.GPS={rect:['rectitude','forme'],plan:['planéité','forme'],circ:['circularité','forme'],cyl:['cylindricité','forme'],profL:['forme d’une ligne','forme'],profS:['forme d’une surface','forme'],
  para:['parallélisme','orientation'],perp:['perpendicularité','orientation'],incl:['inclinaison','orientation'],loc:['localisation','position'],coax:['coaxialité','position'],sym:['symétrie','position'],batt:['battement simple','battement'],battT:['battement total','battement']};
 N.GPSK=Object.keys(N.GPS);
 // symbole dans un carré de côté u centré en (x,y)
 N.sym=(c,k,x,y,u=40,col='#0f172a')=>{ const h=u/2; c.save(); c.translate(x,y); c.strokeStyle=col; c.fillStyle=col; c.lineWidth=Math.max(1.6,u/18); c.lineCap='round'; c.lineJoin='round'; const L=(...p)=>{ c.beginPath(); p.forEach(([a,b],i)=>i?c.lineTo(a*h,b*h):c.moveTo(a*h,b*h)); c.stroke(); };
  const fh=(x1,y1,x2,y2)=>{ const a=Math.atan2(y2-y1,x2-x1), l=h*.42; c.beginPath(); c.moveTo(x2*h,y2*h); c.lineTo(x2*h-l*Math.cos(a-.42),y2*h-l*Math.sin(a-.42)); c.lineTo(x2*h-l*Math.cos(a+.42),y2*h-l*Math.sin(a+.42)); c.closePath(); c.fill(); };
  switch(k){
   case 'rect': L([-.7,0],[.7,0]); break;
   case 'plan': L([-.75,.4],[.35,.4],[.75,-.4],[-.35,-.4],[-.75,.4]); break;
   case 'circ': c.beginPath(); c.arc(0,0,h*.6,0,7); c.stroke(); break;
   case 'cyl': c.beginPath(); c.arc(0,0,h*.42,0,7); c.stroke(); L([-.75,.62],[-.2,-.62]); L([.2,.62],[.75,-.62]); break;
   case 'profL': c.beginPath(); c.arc(0,h*.3,h*.62,PI,0); c.stroke(); break;
   case 'profS': c.beginPath(); c.arc(0,h*.3,h*.62,PI,0); c.closePath(); c.stroke(); break;
   case 'para': L([-.62,.6],[-.12,-.6]); L([.12,.6],[.62,-.6]); break;
   case 'perp': L([-.7,.6],[.7,.6]); L([0,.6],[0,-.7]); break;
   case 'incl': L([.75,.6],[-.75,.6],[.55,-.55]); break;
   case 'loc': c.beginPath(); c.arc(0,0,h*.42,0,7); c.stroke(); L([-.78,0],[.78,0]); L([0,-.78],[0,.78]); break;
   case 'coax': c.beginPath(); c.arc(0,0,h*.66,0,7); c.stroke(); c.beginPath(); c.arc(0,0,h*.3,0,7); c.stroke(); break;
   case 'sym': L([-.7,0],[.7,0]); L([-.42,-.42],[.42,-.42]); L([-.42,.42],[.42,.42]); break;
   case 'batt': L([-.55,.7],[.4,-.45]); fh(-.55,.7,.55,-.62); break;
   case 'battT': L([-.75,.7],[.25,.7]); L([-.75,.7],[-.05,-.4]); fh(-.75,.7,.05,-.55); L([-.25,.7],[.45,-.4]); fh(-.25,.7,.55,-.55); break;
  } c.restore(); };
 // cadre de tolérance : cases [k symbole, 'valeur', 'A', ...] ; renvoie {x,y,w,h}
 N.cadre=(c,x,y,cases,h=44,col='#0f172a')=>{ c.save(); c.font=`700 ${h*.5}px Cambria,'Times New Roman',serif`; let xx=x; const ws=cases.map((v,i)=>i===0?h:Math.max(h,c.measureText(v).width+h*.5));
  c.fillStyle='#fff'; c.fillRect(x,y,ws.reduce((a,b)=>a+b,0),h); c.strokeStyle=col; c.lineWidth=2;
  cases.forEach((v,i)=>{ c.strokeRect(xx,y,ws[i],h); if(i===0){ if(v) N.sym(c,v,xx+h/2,y+h/2,h*.8,col); } else { c.fillStyle=col; c.textAlign='center'; c.textBaseline='middle'; c.fillText(v,xx+ws[i]/2,y+h/2+1); } xx+=ws[i]; }); c.restore(); return {x,y,w:xx-x,h}; };
 // référence : triangle noirci posé sur la surface (x,y), direction de la ligne d=(dx,dy) vers le cadre de la lettre
 N.ref=(c,x,y,lettre,dx=0,dy=1,L=46,col='#0f172a')=>{ const n=Math.hypot(dx,dy), ux=dx/n, uy=dy/n, px=-uy, py=ux, s=12; c.save(); c.fillStyle=col; c.strokeStyle=col; c.lineWidth=2;
  c.beginPath(); c.moveTo(x+px*s,y+py*s); c.lineTo(x-px*s,y-py*s); c.lineTo(x+ux*s*1.4,y+uy*s*1.4); c.closePath(); c.fill();
  const ex=x+ux*L, ey=y+uy*L; c.beginPath(); c.moveTo(x+ux*s*1.4,y+uy*s*1.4); c.lineTo(ex,ey); c.stroke(); const b=34; const bx=ex+ux*b/2-b/2, by=ey+uy*b/2-b/2; c.fillStyle='#fff'; c.fillRect(bx,by,b,b); c.strokeRect(bx,by,b,b);
  c.fillStyle=col; c.font=`700 21px Cambria,'Times New Roman',serif`; c.textAlign='center'; c.textBaseline='middle'; c.fillText(lettre,bx+b/2,by+b/2+1); c.restore(); };
 // ligne de repère : du cadre (x1,y1) avec un coude, flèche finale vers (x2,y2)
 N.repere=(c,pts,col='#0f172a')=>{ c.save(); c.strokeStyle=col; c.lineWidth=1.8; c.beginPath(); pts.slice(0,-1).forEach(([a,b],i)=>i?c.lineTo(a,b):c.moveTo(a,b)); c.stroke(); c.restore(); const n=pts.length; D.fl(c,pts[n-2][0],pts[n-2][1],pts[n-1][0],pts[n-1][1],col,1.8,12); };
 // image d'un symbole (pour les jeux et les évaluations)
 N.img=(k,w=120,h=90,u=60)=>{ const cv=document.createElement('canvas'); cv.width=w*2; cv.height=h*2; const c=cv.getContext('2d'); c.scale(2,2); c.fillStyle='#fff'; c.fillRect(0,0,w,h); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(w/2-u/2-6,h/2-u/2-6,u+12,u+12); N.sym(c,k,w/2,h/2,u); return `<img alt="symbole" src="${cv.toDataURL()}" style="width:${w}px;max-width:100%;height:auto;display:block;margin:6px auto;border-radius:10px;border:1px solid #e2e8f0">`; };
 // ---------- décodage d'une désignation ----------
 // segs : [[debut, fin, 'explication', couleur], ...] ; n segments visibles ; e : progression du dernier (0..1)
 N.decode=(c,txt,segs,n,e=1,o={})=>{ const y=o.y||170, s=o.s||76, cx=o.cx||480; c.save(); c.font=`900 ${s}px Cambria,'Times New Roman',serif`; const W=c.measureText(txt).width, x0=cx-W/2, X=i=>x0+c.measureText(txt.slice(0,i)).width;
  c.textBaseline='alphabetic'; c.textAlign='left';
  for(let i=0;i<txt.length;i++){ let col='#0f172a'; segs.forEach(([a,b,,cc],k)=>{ if(k<n&&i>=a&&i<b) col=cc; }); if(n>0&&!segs.slice(0,n).some(([a,b])=>i>=a&&i<b)) col='#cbd5e1'; c.fillStyle=col; c.fillText(txt[i],X(i),y); }
  const m=Math.min(n,segs.length), ly=o.ly||330, lw=o.lw||Math.min(220,(o.W||900)/Math.max(1,segs.length)-14);
  for(let k=0;k<m;k++){ const [a,b,lab,col]=segs[k], xa=X(a), xb=X(b), xm=(xa+xb)/2; const al=k===m-1?e:1; c.globalAlpha=al;
   c.fillStyle=col; c.fillRect(xa+2,y+12,xb-xa-4,6);
   const tx=o.pos?o.pos[k]:cx+(k-(segs.length-1)/2)*(lw+14); D.fl(c,xm,y+24,tx,ly-44,col,2.4,11);
   D.carte(c,tx-lw/2,ly-38,lw,o.lh||86,col,{f:'#fff',actif:k===m-1}); const lines=String(lab).split('\n'); lines.forEach((l,j)=>N.t(c,l,tx,ly-38+(o.lh||86)/2+(j-(lines.length-1)/2)*20,{s:j===0?16:14,c:j===0?col:'#334155',w:j===0?900:700}));
   c.globalAlpha=1; }
  c.restore(); };
 // ---------- composants normalisés (dessins simplifiés, centrés en x,y, échelle s) ----------
 N.COMP={visH:'vis à tête hexagonale (H)',visCHC:'vis à tête cylindrique à six pans creux (CHC)',visFHC:'vis à tête fraisée à six pans creux (FHC)',visSTHC:'vis sans tête (de pression)',ecrouH:'écrou hexagonal (H)',ecrouFrein:'écrou autofreiné (à bague nylon)',rondPlate:'rondelle plate',grower:'rondelle Grower (élastique fendue)',eventail:'rondelle à dents (éventail)',goupCyl:'goupille cylindrique',goupElast:'goupille élastique',clavA:'clavette parallèle forme A',clavB:'clavette parallèle forme B',circArbre:'anneau élastique pour arbre',circAlesage:'anneau élastique pour alésage',roulBilles:'roulement à billes',roulCyl:'roulement à rouleaux cylindriques',roulConique:'roulement à rouleaux coniques',roulAiguilles:'roulement à aiguilles',butee:'butée à billes'};
 const ac=(c,x,y,w,h,v=true)=>{ c.fillStyle=v?lin(c,x,0,x+w,0,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]):lin(c,0,y,0,y+h,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]); c.fillRect(x,y,w,h); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.strokeRect(x,y,w,h); };
 const fil=(c,x,y,w,h,pas=7)=>{ c.save(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.2; for(let yy=y+3;yy<y+h-2;yy+=pas){ c.beginPath(); c.moveTo(x,yy); c.lineTo(x+w,yy+pas*.5); c.stroke(); } c.restore(); };
 const tir=(c,x1,y1,x2,y2)=>{ c.save(); c.strokeStyle='#1e293b'; c.lineWidth=1.3; c.setLineDash([5,4]); c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); c.restore(); };
 const anneau=(c,x,y,R,r,col='#94a3b8')=>{ const g=c.createRadialGradient(x-R*.3,y-R*.3,r*.5,x,y,R); g.addColorStop(0,shade(col,.6)); g.addColorStop(1,shade(col,-.3)); c.fillStyle=g; c.beginPath(); c.arc(x,y,R,0,7); c.moveTo(x+r,y); c.arc(x,y,r,0,7,true); c.fill('evenodd'); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.beginPath(); c.arc(x,y,R,0,7); c.stroke(); c.beginPath(); c.arc(x,y,r,0,7); c.stroke(); };
 N.comp=(c,k,x,y,s=1)=>{ c.save(); c.translate(x,y); c.scale(s,s);
  if(k==='visH'){ ac(c,-30,-80,60,24); c.strokeStyle='#1e293b'; c.lineWidth=1.4; c.beginPath(); c.moveTo(-14,-80); c.lineTo(-14,-56); c.moveTo(14,-80); c.lineTo(14,-56); c.stroke(); ac(c,-15,-56,30,136); fil(c,-15,0,30,80); }
  if(k==='visCHC'){ ac(c,-24,-80,48,30); tir(c,-10,-80,-10,-62); tir(c,10,-80,10,-62); tir(c,-10,-62,10,-62); ac(c,-15,-50,30,130); fil(c,-15,10,30,70); }
  if(k==='visFHC'){ c.fillStyle=lin(c,-30,0,30,0,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]); c.beginPath(); c.moveTo(-32,-80); c.lineTo(32,-80); c.lineTo(15,-60); c.lineTo(-15,-60); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); tir(c,-9,-80,-9,-66); tir(c,9,-80,9,-66); ac(c,-15,-60,30,140); fil(c,-15,0,30,80); }
  if(k==='visSTHC'){ ac(c,-15,-60,30,120); fil(c,-15,-56,30,112); tir(c,-8,-60,-8,-40); tir(c,8,-60,8,-40); tir(c,-8,-40,8,-40); c.fillStyle='#475569'; c.beginPath(); c.moveTo(-15,60); c.lineTo(15,60); c.lineTo(0,74); c.closePath(); c.fill(); }
  if(k==='ecrouH'){ ac(c,-60,-20,120,40); c.strokeStyle='#1e293b'; c.lineWidth=1.4; c.beginPath(); c.moveTo(-30,-20); c.lineTo(-30,20); c.moveTo(30,-20); c.lineTo(30,20); c.stroke(); c.save(); c.translate(0,-80); c.fillStyle='#cbd5e1'; c.beginPath(); for(let i=0;i<6;i++){ const a=i*Math.PI/3; c.lineTo(48*Math.cos(a),48*Math.sin(a)); } c.closePath(); c.fill(); c.stroke(); c.fillStyle='#fff'; c.beginPath(); c.arc(0,0,20,0,7); c.fill(); c.stroke(); c.restore(); }
  if(k==='ecrouFrein'){ ac(c,-60,-10,120,40); c.strokeStyle='#1e293b'; c.lineWidth=1.4; c.beginPath(); c.moveTo(-30,-10); c.lineTo(-30,30); c.moveTo(30,-10); c.lineTo(30,30); c.stroke(); c.fillStyle='#94a3b8'; c.beginPath(); c.moveTo(-50,-10); c.lineTo(-40,-34); c.lineTo(40,-34); c.lineTo(50,-10); c.closePath(); c.fill(); c.stroke(); c.fillStyle='#3b82f6'; c.fillRect(-22,-30,44,14); c.strokeRect(-22,-30,44,14); }
  if(k==='rondPlate'){ anneau(c,0,-30,62,24); ac(c,-62,52,124,10,false); }
  if(k==='grower'){ c.save(); anneau(c,0,-30,50,30); c.fillStyle='#f8fafc'; c.fillRect(-4,-82,8,26); c.restore(); c.save(); c.translate(0,52); c.rotate(-.08); ac(c,-52,-6,104,12,false); c.restore(); }
  if(k==='eventail'){ c.fillStyle='#94a3b8'; c.beginPath(); for(let i=0;i<=24;i++){ const a=i*Math.PI/12, R=i%2?52:62; c.lineTo(R*Math.cos(a),-30+R*Math.sin(a)); } c.closePath(); c.moveTo(24,-30); c.arc(0,-30,24,0,7,true); c.fill('evenodd'); c.strokeStyle='#1e293b'; c.lineWidth=1.5; c.stroke(); }
  if(k==='goupCyl'){ c.fillStyle=lin(c,0,-18,0,18,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]); c.beginPath(); c.moveTo(-90,-12); c.lineTo(-84,-18); c.lineTo(84,-18); c.lineTo(90,-12); c.lineTo(90,12); c.lineTo(84,18); c.lineTo(-84,18); c.lineTo(-90,12); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); }
  if(k==='goupElast'){ c.fillStyle=lin(c,0,-20,0,20,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]); c.fillRect(-90,-20,180,40); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.strokeRect(-90,-20,180,40); c.beginPath(); c.moveTo(-90,-4); c.lineTo(90,-4); c.stroke(); c.save(); c.translate(0,-80); c.strokeStyle='#64748b'; c.lineWidth=9; c.beginPath(); c.arc(0,0,26,-Math.PI/2+.25,3*Math.PI/2-.25); c.stroke(); c.restore(); }
  if(k==='clavA'||k==='clavB'){ c.fillStyle=lin(c,0,-22,0,22,[[0,'#e2e8f0'],[.45,'#94a3b8'],[1,'#475569']]); c.beginPath(); if(k==='clavA'){ c.arc(-68,0,22,Math.PI/2,3*Math.PI/2); c.lineTo(68,-22); c.arc(68,0,22,-Math.PI/2,Math.PI/2); } else c.rect(-90,-22,180,44); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); N.t(c,'vue de dessus',0,44,{s:11,c:'#64748b'}); }
  if(k==='circArbre'||k==='circAlesage'){ const int=k==='circAlesage'; c.fillStyle='#64748b'; c.beginPath(); c.arc(0,0,62,-Math.PI/2+.42,3*Math.PI/2-.42); c.arc(0,0,int?50:48,3*Math.PI/2-.42,-Math.PI/2+.42,true); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.4; c.stroke();
   [-1,1].forEach(sg=>{ const a=-Math.PI/2+sg*.42, r=int?40:72; const ox=r*Math.cos(a)+sg*(int?2:0), oy=r*Math.sin(a); c.fillStyle='#64748b'; c.beginPath(); c.arc(ox,oy,11,0,7); c.fill(); c.stroke(); c.fillStyle='#f8fafc'; c.beginPath(); c.arc(ox,oy,4,0,7); c.fill(); });
 }
  if(k.startsWith('roul')||k==='butee'){ // demi-coupe au-dessus de l'axe
   const hatch=(x,yy,w,h)=>{ N.hach(c,x,yy,w,h,'#475569',6); };
   if(k==='butee'){ hatch(-60,-90,120,18); hatch(-60,-30,120,18); [-1,1].forEach(sg=>{ const g=c.createRadialGradient(sg*30-4,-55,2,sg*30,-51,14); g.addColorStop(0,'#fff'); g.addColorStop(1,'#64748b'); c.fillStyle=g; c.beginPath(); c.arc(sg*30,-51,15,0,7); c.fill(); c.strokeStyle='#1e293b'; c.stroke(); }); N.axe(c,0,-110,0,30); }
   else { hatch(-40,-96,80,20); if(k!=='roulAiguilles') hatch(-40,-36,80,20); else { c.fillStyle='#cbd5e1'; c.fillRect(-70,-36,140,36); c.strokeStyle='#1e293b'; c.lineWidth=1.4; c.strokeRect(-70,-36,140,36); N.t(c,'arbre',0,-18,{s:12,c:'#334155',w:800}); } N.axe(c,-70,0,70,0);
    if(k==='roulBilles'){ const g=c.createRadialGradient(-5,-61,2,0,-56,18); g.addColorStop(0,'#fff'); g.addColorStop(1,'#64748b'); c.fillStyle=g; c.beginPath(); c.arc(0,-56,19,0,7); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); }
    if(k==='roulCyl') ac(c,-20,-75,40,38,false);
    if(k==='roulAiguilles') ac(c,-34,-75,68,38,false);
    if(k==='roulConique'){ c.fillStyle=lin(c,0,-80,0,-36,[[0,'#e2e8f0'],[1,'#64748b']]); c.beginPath(); c.moveTo(-20,-68); c.lineTo(22,-76); c.lineTo(22,-38); c.lineTo(-20,-42); c.closePath(); c.fill(); c.strokeStyle='#1e293b'; c.lineWidth=1.6; c.stroke(); } }
  }
  c.restore(); };
 N.compImg=(k,w=150,h=130,s=.62)=>{ const cv=document.createElement('canvas'); cv.width=w*2; cv.height=h*2; const c=cv.getContext('2d'); c.scale(2,2); c.fillStyle='#fff'; c.fillRect(0,0,w,h); const dy=(k.startsWith('roul')||k==='butee')?h*.72:(k.startsWith('vis')?h*.52:h*.56); N.comp(c,k,w/2,dy,s); return `<img alt="composant" src="${cv.toDataURL()}" style="width:${w}px;max-width:100%;height:auto;display:block;margin:6px auto;border-radius:10px;border:1px solid #e2e8f0">`; };
 return N; })();
