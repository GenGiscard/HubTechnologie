/* Support de la séquence « Cotation géométrique » : symboles ISO 1101, cadres, pièces, zones */
(function(){
'use strict';
const D=K.D, PI=Math.PI;
const SYM=window.SYM={};
const lin=(c,x1,y1,x2,y2,st)=>{ const g=c.createLinearGradient(x1,y1,x2,y2); st.forEach(([o,col])=>g.addColorStop(o,col)); return g; };
SYM.lin=lin;
SYM.NOMS={rect:'rectitude',plan:'planéité',circ:'circularité',cyl:'cylindricité',para:'parallélisme',perp:'perpendicularité',incl:'inclinaison',loc:'localisation',coax:'coaxialité',sym:'symétrie'};
SYM.FAM={rect:'forme',plan:'forme',circ:'forme',cyl:'forme',para:'orientation',perp:'orientation',incl:'orientation',loc:'position',coax:'position',sym:'position'};
SYM.COL={forme:'#0891b2',orientation:'#7c3aed',position:'#db2777'};
// symbole dans une boîte de côté s, coin haut-gauche (x, y)
SYM.dessin=(c,t,x,y,s,col='#0f172a',lw)=>{ c.save(); c.translate(x,y); c.scale(s/24,s/24); c.strokeStyle=col; c.lineWidth=lw||2; c.lineCap='round'; c.lineJoin='round'; c.beginPath();
 const L=(a,b,cc,d)=>{ c.moveTo(a,b); c.lineTo(cc,d); }, C=(cx,cy,r)=>{ c.moveTo(cx+r,cy); c.arc(cx,cy,r,0,7); };
 if(t==='rect') L(4,12,20,12);
 if(t==='plan'){ c.moveTo(4,17); c.lineTo(9,7); c.lineTo(20,7); c.lineTo(15,17); c.closePath(); }
 if(t==='circ') C(12,12,7);
 if(t==='cyl'){ C(12,12,5.5); L(4,20,11,4); L(13,20,20,4); }
 if(t==='para'){ L(6,19,11,5); L(13,19,18,5); }
 if(t==='perp'){ L(12,5,12,19); L(4,19,20,19); }
 if(t==='incl'){ L(4,19,20,19); L(4,19,18,6); }
 if(t==='loc'){ C(12,12,5.5); L(12,2.5,12,21.5); L(2.5,12,21.5,12); }
 if(t==='coax'){ C(12,12,3.6); C(12,12,8.5); }
 if(t==='sym'){ L(4,12,20,12); L(7,7.5,17,7.5); L(7,16.5,17,16.5); }
 c.stroke(); c.restore(); };
// cadre de tolérance : cases [symbole, valeur, référence...] ; renvoie la largeur
SYM.cadre=(c,x,y,t,cases,o={})=>{ const h=o.h||40, col=o.col||'#0f172a', f=o.s||20; c.save(); c.font=`700 ${f}px 'Inter',system-ui,sans-serif`;
 const ws=[h, ...cases.map(s=>Math.max(h,c.measureText(s).width+22))]; const W=ws.reduce((a,b)=>a+b,0);
 c.fillStyle=o.fond||'#fff'; c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=o.ombre===false?0:8; c.shadowOffsetY=3; c.fillRect(x,y,W,h); c.shadowColor='transparent';
 c.strokeStyle=col; c.lineWidth=2; c.strokeRect(x,y,W,h); let xx=x+h; SYM.dessin(c,t,x+h*.14,y+h*.14,h*.72,o.colSym||col,2.2);
 cases.forEach((s,i)=>{ c.beginPath(); c.moveTo(xx,y); c.lineTo(xx,y+h); c.stroke(); c.fillStyle=(o.surl&&o.surl===i+1)?'#dc2626':col; c.textAlign='center'; c.textBaseline='middle'; c.fillText(s,xx+ws[i+1]/2,y+h/2+1); xx+=ws[i+1]; });
 if(o.surl!=null){ const k=o.surl; let x0=x; for(let i=0;i<k;i++) x0+=ws[i]; c.strokeStyle='#dc2626'; c.lineWidth=3; c.strokeRect(x0-2,y-2,ws[k]+4,h+4); }
 c.restore(); return W; };
// triangle de référence (repère A) posé sur une surface, base sur la surface
SYM.ref=(c,x,y,lettre,dir='bas',col='#0f172a')=>{ c.save(); c.translate(x,y); const r={bas:0,haut:PI,gauche:PI/2,droite:-PI/2}[dir]; c.rotate(r);
 c.fillStyle=col; c.beginPath(); c.moveTo(-9,0); c.lineTo(9,0); c.lineTo(0,-12); c.closePath(); c.fill(); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(0,-12); c.lineTo(0,-30); c.stroke(); c.restore();
 const off={bas:[0,-48],haut:[0,48],gauche:[48,0],droite:[-48,0]}[dir]; c.save(); c.fillStyle='#fff'; c.strokeStyle=col; c.lineWidth=2; c.fillRect(x+off[0]-15,y+off[1]-15,30,30); c.strokeRect(x+off[0]-15,y+off[1]-15,30,30);
 c.fillStyle=(col==='#0f172a'||col==='#dc2626')?col:'#0f172a'; c.font="800 18px 'Inter',system-ui,sans-serif"; c.textAlign='center'; c.textBaseline='middle'; c.fillText(lettre,x+off[0],y+off[1]+1); c.restore(); };
// ligne de repère du cadre vers l'élément tolérancé : flèche dont la pointe touche l'élément
SYM.repere=(c,pts,col='#0f172a')=>{ c.save(); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y)); const n=pts.length; const [x1,y1]=pts[n-2], [x2,y2]=pts[n-1]; const a=Math.atan2(y2-y1,x2-x1), L=14;
 // la ligne s'arrête à la base de la pointe
 c.stroke(); c.restore(); c.save(); c.fillStyle=col; c.beginPath(); c.moveTo(x2,y2); c.lineTo(x2-L*Math.cos(a)+5*Math.sin(a),y2-L*Math.sin(a)-5*Math.cos(a)); c.lineTo(x2-L*Math.cos(a)-5*Math.sin(a),y2-L*Math.sin(a)+5*Math.cos(a)); c.closePath(); c.fill(); c.restore(); };
// pièce usinée en coupe (bloc acier)
SYM.bloc=(c,x,y,w,h,col='#94a3b8')=>{ c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=lin(c,x,y,x,y+h,[[0,'#f1f5f9'],[.5,'#cbd5e1'],[1,'#94a3b8']]); c.fillRect(x,y,w,h); c.restore(); c.strokeStyle='#475569'; c.lineWidth=2; c.strokeRect(x,y,w,h); c.strokeStyle='rgba(255,255,255,.7)'; c.lineWidth=1.2; c.beginPath(); c.moveTo(x+2,y+2); c.lineTo(x+w-2,y+2); c.stroke(); };
// surface réelle ondulée entre x1 et x2 autour de y (amplitude a, en px)
SYM.profil=(c,x1,x2,y,a,graine=1,o={})=>{ const pts=[]; for(let x=x1;x<=x2;x+=4){ const u=(x-x1)/(x2-x1); pts.push([x,y+a*(Math.sin(u*7.3+graine)*.6+Math.sin(u*17.1+graine*2)*.3+Math.sin(u*3.1+graine*.5)*.4)+(o.pente||0)*(u-.5)]); } return pts; };
SYM.trace=(c,pts,col,lw=2.5)=>{ c.strokeStyle=col; c.lineWidth=lw; c.lineJoin='round'; c.beginPath(); pts.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y)); c.stroke(); };
// zone entre deux droites (bande) : pointillés + remplissage léger
SYM.bande=(c,x1,y1,x2,y2,ep,col,lab)=>{ const a=Math.atan2(y2-y1,x2-x1), nx=-Math.sin(a)*ep/2, ny=Math.cos(a)*ep/2; c.save(); c.fillStyle=col+'22'; c.beginPath(); c.moveTo(x1+nx,y1+ny); c.lineTo(x2+nx,y2+ny); c.lineTo(x2-nx,y2-ny); c.lineTo(x1-nx,y1-ny); c.closePath(); c.fill(); c.setLineDash([8,6]); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(x1+nx,y1+ny); c.lineTo(x2+nx,y2+ny); c.moveTo(x1-nx,y1-ny); c.lineTo(x2-nx,y2-ny); c.stroke(); c.setLineDash([]); c.restore();
 if(lab){ D.cote(c,x2+24,y2-ep/2,x2+24,y2+ep/2,'',col); D.pastille(c,lab,x2+70,y2,col,{s:13}); } };
// comparateur (cadran) avec aiguille
SYM.comparateur=(c,x,y,r,val,o={})=>{ c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=10; c.shadowOffsetY=4; c.fillStyle=lin(c,x-r,y-r,x+r,y+r,[[0,'#f8fafc'],[1,'#94a3b8']]); c.beginPath(); c.arc(x,y,r+6,0,7); c.fill(); c.restore();
 c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=1.5; c.stroke();
 for(let i=0;i<50;i++){ const a=-PI/2+i/50*2*PI, l=i%5?6:12; c.beginPath(); c.moveTo(x+(r-2)*Math.cos(a),y+(r-2)*Math.sin(a)); c.lineTo(x+(r-2-l)*Math.cos(a),y+(r-2-l)*Math.sin(a)); c.stroke(); }
 const a=-PI/2+val*2*PI/1; c.strokeStyle='#dc2626'; c.lineWidth=2.5; c.beginPath(); c.moveTo(x,y); c.lineTo(x+(r-14)*Math.cos(a),y+(r-14)*Math.sin(a)); c.stroke(); c.fillStyle='#0f172a'; c.beginPath(); c.arc(x,y,4,0,7); c.fill();
 if(o.tige!==false){ c.fillStyle=lin(c,x-4,0,x+4,0,[[0,'#94a3b8'],[.5,'#fff'],[1,'#94a3b8']]); c.fillRect(x-4,y+r+6,8,o.tige||40); c.fillStyle='#334155'; c.beginPath(); c.arc(x,y+r+6+(o.tige||40),4.5,0,7); c.fill(); } };
})();
