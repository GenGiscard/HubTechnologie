/* Support du sujet : module de coupe à la volée (vue isométrique) */
(function(){
'use strict';
const D=K.D, rgba=K.rgba, PI=Math.PI;
const SUP=window.SUP={};
// projection isométrique : x vers la droite-bas, y vers la gauche-bas, z vers le haut
SUP.iso=(ox,oy,s)=>{ const cx=Math.cos(PI/6)*s, sy=Math.sin(PI/6)*s; return (x,y,z)=>[ox+(x-y)*cx, oy+(x+y)*sy-z*s]; };
const poly=(c,pts)=>{ c.beginPath(); pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y)); c.closePath(); };
// parallélépipède : trois faces visibles (dessus, face +x, face +y)
SUP.boite=(c,P,x,y,z,dx,dy,dz,col,o={})=>{ const a=o.al??1; c.save(); c.globalAlpha=a;
 const A=P(x,y,z+dz),B=P(x+dx,y,z+dz),C=P(x+dx,y+dy,z+dz),Dd=P(x,y+dy,z+dz),E=P(x+dx,y,z),F=P(x+dx,y+dy,z),G=P(x,y+dy,z);
 poly(c,[A,B,C,Dd]); c.fillStyle=o.top||shade(col,.18); c.fill();
 poly(c,[B,C,F,E]); c.fillStyle=o.fx||shade(col,-.12); c.fill();
 poly(c,[Dd,C,F,G]); c.fillStyle=o.fy||col; c.fill();
 c.strokeStyle=o.trait||'rgba(15,23,42,.35)'; c.lineWidth=o.ep||1; c.lineJoin='round';
 poly(c,[A,B,C,Dd]); c.stroke(); poly(c,[B,C,F,E]); c.stroke(); poly(c,[Dd,C,F,G]); c.stroke();
 if(o.halo){ c.shadowColor=o.halo; c.shadowBlur=18; c.strokeStyle=o.halo; c.lineWidth=2.4; poly(c,[A,B,E,F,G,Dd]); c.stroke(); }
 c.restore(); };
function shade(hex,k){ const n=parseInt(hex.slice(1),16); let r=n>>16,g=n>>8&255,b=n&255; const f=v=>Math.round(k>0?v+(255-v)*k:v*(1+k)); return `rgb(${f(r)},${f(g)},${f(b)})`; }
SUP.shade=shade;
// disque dans le plan (y,z), axe de rotation x
SUP.disque=(c,P,x,y,z,R,ang,col='#94a3b8',o={})=>{ c.save(); c.globalAlpha=o.al??1; const pts=[]; for(let k=0;k<=48;k++){ const a=k/48*2*PI; pts.push(P(x,y+R*Math.cos(a),z+R*Math.sin(a))); }
 poly(c,pts); const g=c.createLinearGradient(pts[0][0],pts[12][1],pts[24][0],pts[36][1]); g.addColorStop(0,shade(col,.45)); g.addColorStop(1,shade(col,-.1)); c.fillStyle=g; c.fill(); c.strokeStyle='rgba(15,23,42,.45)'; c.lineWidth=1.2; c.stroke();
 // dents
 c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1; for(let k=0;k<36;k++){ const a=ang+k/36*2*PI, p1=P(x,y+R*Math.cos(a),z+R*Math.sin(a)), p2=P(x,y+(R+R*.06)*Math.cos(a+.05),z+(R+R*.06)*Math.sin(a+.05)); c.beginPath(); c.moveTo(p1[0],p1[1]); c.lineTo(p2[0],p2[1]); c.stroke(); }
 // rayons et moyeu (font voir la rotation)
 c.strokeStyle='rgba(15,23,42,.35)'; c.lineWidth=1.6; for(let k=0;k<3;k++){ const a=ang+k*2*PI/3, p1=P(x,y,z), p2=P(x,y+R*.8*Math.cos(a),z+R*.8*Math.sin(a)); c.beginPath(); c.moveTo(p1[0],p1[1]); c.lineTo(p2[0],p2[1]); c.stroke(); }
 const m=P(x,y,z); c.fillStyle='#334155'; c.beginPath(); c.ellipse(m[0],m[1],4,7,0,0,7); c.fill();
 const rp=P(x,y+R*.72*Math.cos(ang),z+R*.72*Math.sin(ang)); c.fillStyle='#ef4444'; c.beginPath(); c.arc(rp[0],rp[1],3.4,0,7); c.fill(); c.restore(); };

// le module de coupe complet. st = {x,y,z,th,prof,coupe,hl:{0,1,2,3,4,p},al:{...}}
SUP.dims={L:620,lar:240,h0:110};
SUP.module=(c,P,st)=>{ const L=620, lar=240, h0=110, H=250;
 const hl=st.hl||{}, al=st.al||{}, gb='#64748b';
 const s0=P(-50,-40,0), s1=P(L+50,-40,0), s2=P(L+50,lar+40,0), s3=P(-50,lar+40,0); poly(c,[s0,s1,s2,s3]); c.fillStyle='rgba(148,163,184,.18)'; c.fill();
 const b0={al:al[0]??1,halo:hl[0]?'#f59e0b':0};
 // bâti (0) : pieds et longeron arrière
 SUP.boite(c,P,0,0,0,18,18,h0,gb,b0); SUP.boite(c,P,L-18,0,0,18,18,h0,gb,b0);
 SUP.boite(c,P,0,0,h0,L,20,12,gb,b0);
 // chariot (1)
 const x1=st.x??220, w1=150, b1={al:al[1]??1,halo:hl[1]?'#60a5fa':0}, bleu='#2563eb';
 SUP.boite(c,P,x1,-4,h0+12,w1,lar+8,10,bleu,b1);
 SUP.boite(c,P,x1,-4,h0+22,16,16,H-22,'#1d4ed8',b1); SUP.boite(c,P,x1+w1-16,-4,h0+22,16,16,H-22,'#1d4ed8',b1);
 // profilé en défilement continu
 const yP=lar/2-15, zP=h0+44;
 if(st.profil!==false){ const ap={al:al.p??1,halo:hl.p?'#14b8a6':0}; SUP.boite(c,P,-80,yP,zP,L+160,30,22,'#0f766e',ap);
  const dec=((st.prof||0)%50+50)%50; c.save(); c.globalAlpha=al.p??1; c.strokeStyle='rgba(255,255,255,.4)'; c.lineWidth=1.3; for(let x=-80+dec;x<L+80;x+=50){ const a=P(x,yP,zP+22), b=P(x,yP+30,zP+22), d=P(x,yP+30,zP); c.beginPath(); c.moveTo(a[0],a[1]); c.lineTo(b[0],b[1]); c.lineTo(d[0],d[1]); c.stroke(); } c.restore();
  if(st.coupe!=null){ const xc=st.coupe; const a=P(xc,yP,zP+22), b=P(xc,yP+30,zP+22), d=P(xc,yP+30,zP); c.strokeStyle='#fde047'; c.lineWidth=3; c.beginPath(); c.moveTo(a[0],a[1]); c.lineTo(b[0],b[1]); c.lineTo(d[0],d[1]); c.stroke(); } }
 // poutre haute du chariot (le long de y)
 SUP.boite(c,P,x1+50,-4,h0+H,50,lar+8,16,'#1d4ed8',b1);
 // traverse (2) : chariot de la poutre, se déplace selon y
 const y2=st.y??0, yc=lar/2+y2, b2={al:al[2]??1,halo:hl[2]?'#a78bfa':0};
 SUP.boite(c,P,x1+44,yc-34,h0+H-20,62,68,20,'#7c3aed',b2);
 // ensemble porte-scie (3) : se déplace selon z
 const z3=st.z??0, b3={al:al[3]??1,halo:hl[3]?'#f472b6':0}, zs=h0+H-40-z3;
 SUP.boite(c,P,x1+56,yc-30,zs-60,14,60,80,'#db2777',b3);
 SUP.boite(c,P,x1+70,yc+8,zs-28,46,34,34,'#16a34a',b3);
 // scie (4) : rotation autour de x
 const zc=zs-70; SUP.disque(c,P,x1+50,yc,zc,64,st.th||0,'#cbd5e1',{al:al[4]??1});
 if(hl[4]){ const m=P(x1+50,yc,zc); D.halo(c,m[0],m[1],78,'rgba(250,204,21,.28)'); SUP.disque(c,P,x1+50,yc,zc,64,st.th||0,'#cbd5e1'); }
 // montants avant du chariot, longeron et pieds avant
 SUP.boite(c,P,x1,lar-12,h0+22,16,16,H-22,'#1d4ed8',b1); SUP.boite(c,P,x1+w1-16,lar-12,h0+22,16,16,H-22,'#1d4ed8',b1);
 SUP.boite(c,P,0,lar-20,h0,L,20,12,gb,b0); SUP.boite(c,P,0,lar-18,0,18,18,h0,gb,b0); SUP.boite(c,P,L-18,lar-18,0,18,18,h0,gb,b0);
 return {zc, yc, x1};
};
// repère isométrique
SUP.triedre=(c,P,x,y,z,L=60,col='#334155')=>{ const o=P(x,y,z); [['x',L,0,0],['y',0,L,0],['z',0,0,L]].forEach(([n,a,b,d])=>{ const e=P(x+a,y+b,z+d); D.fl(c,o[0],o[1],e[0],e[1],col,2.2,10); const t=P(x+a*1.25,y+b*1.25,z+d*1.25); D.tm(c,n,t[0],t[1],{s:17,c:col}); }); };
})();
