/* TP 2 SI : supports de statique (hayon élévateur), dynamique (ascenseur à contrepoids), cinématique (pompe à piston) */
(function(){
'use strict';
const D=K.D, PI=Math.PI, rgba=K.rgba, cl=K.cl;
const T2=window.T2={};
function shade(hex,k){ const n=parseInt(hex.slice(1),16); let r=n>>16,g=n>>8&255,b=n&255; const f=v=>Math.round(k>0?v+(255-v)*k:v*(1+k)); return `rgb(${f(r)},${f(g)},${f(b)})`; }
const lin=(c,x1,y1,x2,y2,col)=>{ const g=c.createLinearGradient(x1,y1,x2,y2); g.addColorStop(0,shade(col,.5)); g.addColorStop(.5,col); g.addColorStop(1,shade(col,-.25)); return g; };
const ombre=c=>{ c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=10; c.shadowOffsetY=4; };
const nette=c=>{ c.shadowColor='transparent'; c.shadowBlur=0; c.shadowOffsetY=0; };
const rotule=(c,x,y,col='#0f172a')=>{ c.fillStyle='#fff'; c.strokeStyle=col; c.lineWidth=2.2; c.beginPath(); c.arc(x,y,7.5,0,7); c.fill(); c.stroke(); c.fillStyle=col; c.beginPath(); c.arc(x,y,2.6,0,7); c.fill(); };
const pt=(c,x,y,lab,col='#0f172a',dx=12,dy=-12)=>{ c.fillStyle=col; c.beginPath(); c.arc(x,y,3.6,0,7); c.fill(); if(lab) D.tm(c,lab,x+dx,y+dy,{s:18,c:col,w:700}); };
const tiret=(c,x1,y1,x2,y2,col='#64748b',w=1.6,d=[7,6])=>{ c.save(); c.setLineDash(d); c.strokeStyle=col; c.lineWidth=w; c.beginPath(); c.moveTo(x1,y1); c.lineTo(x2,y2); c.stroke(); c.restore(); };
const titre=(c,s,x=480,y=26,col='#1e3a8a')=>D.pastille(c,s,x,y,col,{s:14});
T2.utils={shade,lin,ombre,nette,rotule,pt,tiret,titre};
// mode énoncé : les valeurs calculées sont remplacées par « ? »
const ORIG={t:D.t,cote:D.cote,pastille:D.pastille};
const cache=s=>{ s=String(s); const m=/[=≈]/.exec(s); if(!m) return s; const reste=s.slice(m.index+1); return /\d/.test(reste)?s.slice(0,m.index+1)+' ?':s; };
const F2=v=>String(Math.round(v*100)/100).replace('.',',').replace(/^(\d+)$/,'$1,00').replace(/,(\d)$/,',$10');
T2.F2=F2;
// mode évaluation : pas de cartouches (données, formules, résultats), valeurs masquées
T2.eval=false;
T2.modeEval=on=>{ T2.eval=on; T2.masque(on); if(on){ const t=D.t, ca=D.carte, lcd=D.lcd; ORIG.carte=ca; ORIG.lcd=lcd; D.carte=()=>{}; D.lcd=()=>{}; D.t=(c,s,x,...a)=>{ if(x>=545) return; t(c,s,x,...a); }; } else if(ORIG.carte){ D.carte=ORIG.carte; D.lcd=ORIG.lcd; } };
T2.masque=on=>{ if(on){ D.t=(c,s,...a)=>ORIG.t(c,cache(s),...a); D.cote=(c,x1,y1,x2,y2,lab,...a)=>ORIG.cote(c,x1,y1,x2,y2,lab&&cache(lab),...a); D.pastille=(c,s,x,y,...a)=>ORIG.pastille(c,y>40?cache(s):s,x,y,...a); }
 else { D.t=ORIG.t; D.cote=ORIG.cote; D.pastille=ORIG.pastille; } };

/* =====================================================================
   STATIQUE — hayon élévateur : plateau OB articulé en O, vérin CD à rotules
   O(0;0)  C(0,10;−0,50)  D(0,40;0)  charge P = 6000 N en x = 0,90  plateau 800 N en x = 0,60
   ===================================================================== */
const SO={x:205,y:300,s:285};
const sp=(x,y)=>[SO.x+x*SO.s, SO.y-y*SO.s];
const H={C:[0.10,-0.50], D:[0.40,0], xP:0.90, xPp:0.60, L:1.50};
const UCD=(()=>{ const dx=H.D[0]-H.C[0], dy=H.D[1]-H.C[1], l=Math.hypot(dx,dy); return [dx/l,dy/l,l]; })();
T2.hayon=(c,o={})=>{ const al=o.fade?.28:1, xL=o.xP??H.xP;
 // châssis du camion
 c.save(); c.globalAlpha=o.chassisAl??al;
 const [cx0,cy0]=sp(-0.62,0.04), [cx1,cy1]=sp(-0.05,-0.62); ombre(c); c.fillStyle=lin(c,cx0,cy0,cx0,cy1,'#64748b'); c.fillRect(cx0,cy0,cx1-cx0,cy1-cy0); nette(c);
 const [bx0,by0]=sp(-0.62,-0.53), [bx1,by1]=sp(0.24,-0.62); c.fillStyle=lin(c,bx0,by0,bx0,by1,'#475569'); c.fillRect(bx0,by0,bx1-bx0,by1-by0);
 c.strokeStyle='#334155'; c.lineWidth=1.5; c.strokeRect(cx0,cy0,cx1-cx0,cy1-cy0); c.strokeRect(bx0,by0,bx1-bx0,by1-by0);
 D.t(c,'châssis du camion',(cx0+cx1)/2,(cy0+cy1)/2-20,{s:13,c:'#f8fafc',w:800});
 // chape en O
 const [ox,oy]=sp(0,0); c.fillStyle='#334155'; c.beginPath(); c.moveTo(ox-24,oy+18); c.lineTo(ox-2,oy-8); c.lineTo(ox+8,oy+2); c.lineTo(ox-6,oy+22); c.closePath(); c.fill();
 // chape en C
 const [ccx,ccy]=sp(H.C[0],H.C[1]); c.beginPath(); c.moveTo(ccx-12,by0); c.lineTo(ccx,ccy); c.lineTo(ccx+12,by0); c.closePath(); c.fill();
 c.restore();
 // vérin
 c.save(); c.globalAlpha=o.verinAl??al; const [dx,dy]=sp(H.D[0],H.D[1]); const a=Math.atan2(dy-ccy,dx-ccx), lpx=Math.hypot(dx-ccx,dy-ccy);
 c.translate(ccx,ccy); c.rotate(a); ombre(c); c.fillStyle=lin(c,0,-11,0,11,'#0e7490'); D.boite(c,6,-11,lpx*.58,22,5); c.fill(); nette(c);
 c.fillStyle=lin(c,0,-4,0,4,'#cbd5e1'); c.fillRect(lpx*.58+6,-4,lpx*.42-14,8); c.strokeStyle='#155e75'; c.lineWidth=1.4; D.boite(c,6,-11,lpx*.58,22,5); c.stroke();
 c.restore();
 // plateau
 c.save(); c.globalAlpha=o.plateauAl??1; const [px0,py0]=sp(-0.02,0.055), [px1,py1]=sp(H.L,0); ombre(c); c.fillStyle=lin(c,px0,py0,px0,py1,'#ea580c'); D.boite(c,px0,py0,px1-px0,py1-py0,3); c.fill(); nette(c);
 c.strokeStyle='#9a3412'; c.lineWidth=1.4; D.boite(c,px0,py0,px1-px0,py1-py0,3); c.stroke();
 // charge (caisse) centrée en xL
 if(o.charge!==false){ const [lx0,ly0]=sp(xL-0.24,0.44), [lx1,ly1]=sp(xL+0.24,0.055); ombre(c); c.fillStyle=lin(c,lx0,ly0,lx1,ly0,'#d6a35c'); c.fillRect(lx0,ly0,lx1-lx0,ly1-ly0); nette(c); c.strokeStyle='#92400e'; c.lineWidth=1.6; c.strokeRect(lx0,ly0,lx1-lx0,ly1-ly0);
  c.beginPath(); c.moveTo(lx0,ly0); c.lineTo(lx1,ly1); c.moveTo(lx1,ly0); c.lineTo(lx0,ly1); c.strokeStyle='rgba(146,64,14,.45)'; c.stroke(); D.t(c,'charge',(lx0+lx1)/2,ly0+16,{s:13,c:'#78350f',w:800}); }
 c.restore();
 rotule(c,ccx,ccy); rotule(c,dx,dy); rotule(c,ox,oy);
 if(o.points!==false){ pt(c,ox,oy,'O','#0f172a',-16,-16); pt(c,ccx,ccy,'C','#0f172a',18,8); pt(c,dx,dy,'D','#0f172a',6,22); const [gx,gy]=sp(xL,0); pt(c,gx,gy,'G','#0f172a',12,20); }
};
T2.hayonGeo=()=>({sp,H,UCD,SO});
T2.hayonParams=o=>{ if(o.xP!==undefined) H.xP=o.xP; if(o.xPp!==undefined) H.xPp=o.xPp; };
// support drawn as a whole for each figure phase
T2.statique=(c,ph,p,T)=>{ D.fond(c,'#ffffff','#f4f7fb'); D.grille(c,30,'rgba(148,163,184,.10)'); const [ox,oy]=sp(0,0), [dx,dy]=sp(H.D[0],0), [gx,gy]=sp(H.xP,0), [ppx]=sp(H.xPp,0), [ccx,ccy]=sp(H.C[0],H.C[1]);
 const R='#dc2626', B='#2563eb', V='#0e7490', G='#7c3aed';
 const fv=(len,lab,col=V,o={})=>D.force(c,dx-UCD[0]*len,dy+UCD[1]*len,dx,dy,col,6,lab,{ox:o.ox??-34,oy:o.oy??10});
 if(ph===0){ titre(c,'Hayon élévateur : plateau articulé en O, vérin CD'); T2.hayon(c,{}); D.repere(c,590,480,{L:40});
  // cotes au-dessus du plateau
  const yc=sp(0,0.58)[1]; [[F2(H.D[0]),H.D[0]],[F2(H.xP),H.xP],[F2(H.L),H.L]].forEach(([l,x],i)=>{ const [x2]=sp(x,0); tiret(c,x2,dy-14,x2,yc-26+i*0,'#94a3b8',1.2,[3,4]); D.cote(c,ox,yc-i*0+(-i*26),x2,yc-i*26,l+' m','#475569'); });
  tiret(c,ox,oy-14,ox,yc-60,'#94a3b8',1.2,[3,4]);
  D.cote(c,ccx+150,oy,ccx+150,ccy,'0,50 m','#475569'); tiret(c,ccx+20,ccy,ccx+160,ccy,'#94a3b8',1.2,[3,4]);
  
  D.carte(c,640,300,290,150,'#1e3a8a'); D.t(c,'Données',785,322,{s:15,c:'#1e3a8a',w:900}); ['C (0,10 ; −0,50)   D (0,40 ; 0)','Charge P = 6 000 N en G','Plateau : 800 N à 0,60 m de O','Rotules en C et D, vérin sans poids'].forEach((s,i)=>D.t(c,s,785,350+i*24,{s:13.5,c:'#334155',w:700}));
 }
 if(ph===1){ titre(c,'Isolement du plateau {plateau + charge}'); T2.hayon(c,{fade:true,plateauAl:1});
  D.frontiere(c,[[ox-26,oy+22],[ox-26,sp(0,0.5)[1]],[sp(1.56,0)[0],sp(0,0.5)[1]],[sp(1.56,0)[0],oy+22]],R,T);
  D.force(c,gx,gy-70,gx,gy+60,R,6,'P',{ox:18,oy:0}); D.force(c,ppx,gy-34,ppx,gy+26,'#f97316',5,'P_p',{ox:20,oy:0});
  fv(120,'F_{CD} ?'); [.5,2,3.6,5.2].forEach(a=>D.fl(c,ox+16*Math.cos(a),oy+16*Math.sin(a),ox+62*Math.cos(a),oy+62*Math.sin(a),B,2.4,10)); D.pastille(c,'action en O : direction ?',ox-10,oy+112,B,{s:12.5});
  D.carte(c,650,330,280,120,'#1e3a8a'); D.t(c,'Inconnues : F_CD, et l’action en O',790,350,{s:14,c:'#1e3a8a',w:800}); D.t(c,'(direction et valeur) : 3 en tout',790,374,{s:14,c:'#334155',w:700}); D.t(c,'3 équations dans le plan : on sait résoudre',790,410,{s:12.5,c:'#16a34a',w:800}); }
 if(ph===2){ titre(c,'Le vérin seul : solide soumis à deux actions'); T2.hayon(c,{fade:true,verinAl:1});
  const m=8; D.frontiere(c,[[ccx-m-6,ccy+m+6],[ccx+m+6,ccy+m+10],[dx+m+8,dy-m+6],[dx-m-8,dy-m-6]],R,T);
  D.force(c,dx+UCD[0]*80,dy-UCD[1]*80,dx,dy,V,6,'',{}); D.force(c,ccx-UCD[0]*55,ccy+UCD[1]*55,ccx,ccy,V,6,'',{}); D.pastille(c,'action du plateau en D',dx+120,dy-70,V,{s:12}); D.pastille(c,'action du châssis en C',ccx+140,ccy+18,V,{s:12});
  tiret(c,ccx-UCD[0]*60,ccy+UCD[1]*60,dx+UCD[0]*110,dy-UCD[1]*110,'#0e7490',1.6);
  D.carte(c,620,300,310,150,'#0e7490'); ['Deux rotules, poids négligé :','deux actions seulement.','Elles sont opposées','et portées par la droite CD.'].forEach((s,i)=>D.t(c,s,775,328+i*26,{s:14,c:i===3?'#0e7490':'#334155',w:i===3?900:700})); }
 if(ph===3){ titre(c,'Résultats : actions sur le plateau'); T2.hayon(c,{fade:true,plateauAl:1});
  D.force(c,gx,gy-70,gx,gy+60,R,6,'',{}); D.force(c,ppx,gy-34,ppx,gy+26,'#f97316',5,'',{}); D.pastille(c,'P = 6 000 N',gx+72,gy+50,R,{s:13}); D.pastille(c,'800 N',ppx-6,gy+48,'#f97316',{s:12});
  fv(150,'',V); D.pastille(c,'F_CD = 17 143 N',dx+40,dy+150,V,{s:13});
  const r=[-8820,-7900], k=130/11841; D.force(c,ox,oy,ox+r[0]*k,oy-r[1]*k,B,6,'',{}); // action du châssis sur le plateau, appliquée en O
  D.pastille(c,'R_O = 11 841 N',ox-60,oy+138,B,{s:13});
  D.carte(c,640,60,300,300,'#1e3a8a',{al:.98}); D.t(c,'Triangle des forces (1 cm : 2 000 N)',790,82,{s:13,c:'#1e3a8a',w:900}); { const q=.0125,a0=[800,190],a1=[800,190+6800*q],a2=[800+8820*q,190+6800*q-14700*q]; D.force(c,a0[0],a0[1],a1[0],a1[1],R,5,'',{}); D.force(c,a1[0],a1[1],a2[0],a2[1],V,5,'',{}); D.force(c,a2[0],a2[1],a0[0],a0[1],B,5,'',{}); D.t(c,'poids',a0[0]-34,a0[1]+44,{s:13,c:R,w:900}); D.t(c,'3,4 cm',a0[0]-34,a0[1]+62,{s:13,c:R,w:800}); D.t(c,'vérin 8,6 cm',a1[0]+92,a1[1]-40,{s:13,c:V,w:900}); D.t(c,'action en O',a0[0]-14,a0[1]-62,{s:13,c:B,w:900}); D.t(c,'5,9 cm',a0[0]-14,a0[1]-44,{s:13,c:B,w:800}); D.t(c,'le châssis retient le plateau',790,336,{s:13,c:'#334155',w:800}); } }
 if(ph===4){ titre(c,'Méthode graphique : trois forces concourantes (charge seule)'); const S2=0.62; c.save(); c.translate(SO.x*(1-S2)+10,SO.y*(1-S2)+120); c.scale(S2,S2); T2.hayon(c,{fade:true,plateauAl:1,points:false}); c.restore();
  const tr=(x,y)=>{ const [a,b]=sp(x,y); return [a*S2+SO.x*(1-S2)+10, b*S2+SO.y*(1-S2)+120]; };
  const O2=tr(0,0), D2=tr(H.D[0],0), G2=tr(H.xP,0), I2=tr(H.xP,0.8333);
  tiret(c,G2[0],G2[1]+70,I2[0],I2[1]-30,R,2); const e=tr(H.D[0]-UCD[0]*0.25,-UCD[1]*0.25), f=tr(H.xP+UCD[0]*0.12,0.8333+UCD[1]*0.12); tiret(c,e[0],e[1],f[0],f[1],V,2); tiret(c,O2[0],O2[1],I2[0]+(I2[0]-O2[0])*.12,I2[1]+(I2[1]-O2[1])*.12,B,2);
  pt(c,O2[0],O2[1],'O','#0f172a',-14,-12); pt(c,D2[0],D2[1],'D','#0f172a',4,20); pt(c,G2[0],G2[1],'G','#0f172a',12,18); c.fillStyle=R; c.beginPath(); c.arc(I2[0],I2[1],6,0,7); c.fill(); D.tm(c,'I',I2[0]+14,I2[1]-10,{s:20,c:R,w:800});
  D.cote(c,I2[0]+70,G2[1],I2[0]+70,I2[1],'y_I = 0,833 m','#475569'); tiret(c,I2[0],I2[1],I2[0]+80,I2[1],'#94a3b8',1.2,[3,4]);
  // dynamique des forces : échelle 50 N par pixel
  const S=[760,120], A=[S[0],S[1]+120], Bp=[A[0]-162,A[1]+150];
  D.carte(c,560,70,380,410,'#1e3a8a',{al:.98}); D.t(c,'Triangle des forces (1 mm : 50 N)',750,92,{s:13.5,c:'#1e3a8a',w:900});
  D.force(c,S[0],S[1],A[0],A[1],R,5,'P',{ox:18,oy:0}); D.force(c,A[0],A[1],Bp[0],Bp[1],B,5,'R_O',{ox:20,oy:14}); D.force(c,Bp[0],Bp[1],S[0],S[1],V,5,'F_{CD}',{ox:-30,oy:-6});
  D.t(c,'F_CD ≈ 15 744 N   R_O ≈ 11 039 N',750,455,{s:13,c:'#334155',w:800}); }
 if(ph===5){ titre(c,'Le vérin : pression = effort / surface du piston'); T2.hayon(c,{fade:true,verinAl:1,points:false});
  const x0=560,y0=170; D.carte(c,x0-20,y0-80,400,300,'#0e7490');
  c.fillStyle='#e2e8f0'; c.fillRect(x0,y0-50,320,100); c.strokeStyle='#334155'; c.lineWidth=2; c.strokeRect(x0,y0-50,320,100);
  c.fillStyle='rgba(56,189,248,.35)'; c.fillRect(x0+2,y0-48,150,96); D.t(c,'huile sous pression p',x0+76,y0-62+130,{s:13,c:'#0369a1',w:800});
  c.fillStyle=lin(c,x0+150,0,x0+178,0,'#64748b'); c.fillRect(x0+152,y0-48,26,96); c.fillStyle=lin(c,0,y0-8,0,y0+8,'#cbd5e1'); c.fillRect(x0+178,y0-8,180,16);
  for(let k=-3;k<=3;k++) D.fl(c,x0+110,y0+k*13,x0+150,y0+k*13,'#0284c7',2,9);
  D.force(c,x0+300,y0,x0+380,y0,V,6,'F',{ox:0,oy:-22}); D.cote(c,x0+100,y0-50,x0+100,y0+50,'','#475569',0); D.t(c,'Ø 40',x0+70,y0-36,{s:13,c:'#475569',w:800});
  D.t(c,'p = F / S     avec S = π d² / 4',x0+180,y0+108,{s:15,c:'#0f172a',w:900}); D.t(c,'1 bar : 10⁵ Pa, soit 0,1 MPa',x0+180,y0+136,{s:13,c:'#475569',w:700}); }
 if(ph===6){ titre(c,'L’axe en O : cisaillement double'); T2.hayon(c,{fade:true,points:false});
  const x0=560,y0=110; D.carte(c,x0-20,y0-40,400,360,'#7c3aed');
  const ch=(y,col)=>{ c.fillStyle=lin(c,x0+60,y,x0+60,y+46,col); c.fillRect(x0+60,y,250,46); c.strokeStyle='#334155'; c.lineWidth=1.5; c.strokeRect(x0+60,y,250,46); };
  ch(y0+10,'#64748b'); ch(y0+66,'#ea580c'); ch(y0+122,'#64748b'); D.t(c,'chape',x0+250,y0+33,{s:12.5,c:'#fff',w:800}); D.t(c,'oreille',x0+250,y0+89,{s:12.5,c:'#fff',w:800}); D.t(c,'chape',x0+250,y0+145,{s:12.5,c:'#fff',w:800}); D.t(c,'axe',x0+164,y0-18,{s:12.5,c:'#334155',w:800});
  c.fillStyle=lin(c,x0+150,0,x0+178,0,'#94a3b8'); c.fillRect(x0+150,y0-6,28,190); c.strokeStyle='#334155'; c.strokeRect(x0+150,y0-6,28,190);
  [y0+63,y0+119].forEach(y=>{ c.strokeStyle=R; c.lineWidth=3; c.setLineDash([6,4]); c.beginPath(); c.moveTo(x0+130,y); c.lineTo(x0+198,y); c.stroke(); c.setLineDash([]); }); D.t(c,'2 sections',x0+20,y0+80,{s:12,c:R,w:900}); D.t(c,'cisaillées',x0+20,y0+98,{s:12,c:R,w:900}); D.fl(c,x0+40,y0+70,x0+126,y0+63,R,1.8,9); D.fl(c,x0+40,y0+106,x0+126,y0+119,R,1.8,9);
  D.t(c,'τ = R_O / (2 × π d² / 4)',x0+180,y0+225,{s:15,c:'#0f172a',w:900}); D.t(c,'τ_adm = 0,5 × Re / s',x0+180,y0+253,{s:14,c:'#475569',w:800}); }
 if(ph===7){ titre(c,'Charge poussée en bout de plateau (x = 1,40 m)'); T2.hayon(c,{xP:1.40}); const [g2]=sp(1.40,0); D.force(c,g2,gy-70,g2,gy+50,R,6,'P',{ox:16,oy:0}); fv(150,'',V); D.pastille(c,'F_CD = 25 889 N',dx+50,dy+150,V,{s:13});
  // manomètre
  const mx=820,my=380,r=62; c.fillStyle='#fff'; c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.arc(mx,my,r,0,7); c.fill(); c.stroke();
  const ang=v=>PI*0.8+v/250*PI*1.4; c.lineWidth=7; c.strokeStyle='#bbf7d0'; c.beginPath(); c.arc(mx,my,r-10,ang(0),ang(160)); c.stroke(); c.strokeStyle='#fecaca'; c.beginPath(); c.arc(mx,my,r-10,ang(160),ang(250)); c.stroke();
  for(let v=0;v<=250;v+=50){ const a=ang(v); D.t(c,String(v),mx+(r-26)*Math.cos(a),my+(r-26)*Math.sin(a),{s:10,c:'#475569',w:700}); }
  const v=206, a=ang(v); c.strokeStyle=R; c.lineWidth=3; c.beginPath(); c.moveTo(mx,my); c.lineTo(mx+(r-14)*Math.cos(a),my+(r-14)*Math.sin(a)); c.stroke(); c.fillStyle='#0f172a'; c.beginPath(); c.arc(mx,my,5,0,7); c.fill(); D.t(c,'bar',mx,my+28,{s:11,c:'#475569'}); D.pastille(c,'206 bar > 160 bar',mx,my-r-20,R,{s:13}); }
 if(ph===8){ titre(c,'Moments en O : bras de levier de chaque action'); T2.hayon(c,{fade:true,plateauAl:1});
  D.force(c,gx,gy-70,gx,gy+60,R,6,'P',{ox:16,oy:0}); D.force(c,ppx,gy-34,ppx,gy+26,'#f97316',5,'P_p',{ox:20,oy:0});
  fv(150,'F_{CD}',V); { const t=(ox-dx)*UCD[0]-(oy-dy)*UCD[1], hx=dx+t*UCD[0], hy=dy-t*UCD[1]; tiret(c,dx,dy,hx-(dx-hx)*.25,hy-(dy-hy)*.25,V,1.5); c.strokeStyle='#ea580c'; c.lineWidth=4; c.beginPath(); c.moveTo(ox,oy); c.lineTo(hx,hy); c.stroke(); D.pastille(c,'0,343 m',ox+(hx-ox)*.4-46,oy+(hy-oy)*.4+26,'#ea580c',{s:13}); }
  const yb=sp(0,0.52)[1];  D.cote(c,ox,yb-26,ppx,yb-26,F2(H.xPp),'#f97316'); D.cote(c,ox,yb-52,gx,yb-52,F2(H.xP),R);
  [ppx,gx].forEach(x=>tiret(c,x,dy-12,x,yb-58,'#cbd5e1',1.2,[3,4])); tiret(c,ox,oy-12,ox,yb-58,'#cbd5e1',1.2,[3,4]);
  D.moment(c,ox,oy,34,PI*.15,-PI*.85,'#0f172a',3); D.carte(c,640,330,290,120,'#1e3a8a'); D.t(c,'vérin : 0,343 × F_CD',785,362,{s:13.5,c:V,w:800}); D.t(c,'poids : '+F2(H.xP)+' × P + '+F2(H.xPp)+' × P plateau',785,388,{s:13.5,c:R,w:800}); D.t(c,'Les actions en O : moment nul',785,414,{s:13,c:'#334155',w:700}); }
};

/* =====================================================================
   DYNAMIQUE — ascenseur à contrepoids : poulie motrice R = 0,30 m, réducteur 1/40
   ===================================================================== */
T2.ascenseur=(c,o={})=>{ const z=o.z??0, ang=o.ang??0, al=o.al??1, PX=300, PY=118, R=60, xc=PX-R, xp=PX+R;
 const yc=300-z*60, yp=300+z*60; c.save(); c.globalAlpha=al;
 // gaine
 c.fillStyle='#f1f5f9'; c.fillRect(150,170,300,320); c.strokeStyle='#cbd5e1'; c.lineWidth=2; c.strokeRect(150,170,300,320);
 // salle des machines
 c.fillStyle='#e2e8f0'; c.fillRect(150,40,450,130); c.strokeStyle='#94a3b8'; c.strokeRect(150,40,450,130); D.t(c,'local des machines',230,58,{al,s:12,c:'#64748b',w:800});
 // câbles
 c.strokeStyle='#1e293b'; c.lineWidth=3; c.beginPath(); c.moveTo(xc,PY); c.lineTo(xc,yc-58); c.moveTo(xp,PY); c.lineTo(xp,yp-34); c.stroke();
 // poulie
 D.poulie(c,PX,PY,R,ang); c.strokeStyle='#1e293b'; c.lineWidth=3; c.beginPath(); c.arc(PX,PY,R,PI,0); c.stroke();
 // réducteur + moteur
 c.fillStyle='#475569'; c.fillRect(PX,PY-6,120,12); ombre(c); c.fillStyle=lin(c,0,PY-30,0,PY+30,'#7c3aed'); D.boite(c,PX+90,PY-32,70,64,8); c.fill(); c.fillStyle=lin(c,0,PY-26,0,PY+26,'#0e7490'); D.boite(c,PX+180,PY-26,90,52,10); c.fill(); nette(c);
 c.fillStyle='#475569'; c.fillRect(PX+160,PY-5,20,10); D.t(c,'réducteur',PX+125,PY+46,{al,s:12,c:'#5b21b6',w:800}); D.t(c,'moteur',PX+225,PY+42,{al,s:12,c:'#155e75',w:800});
 // cabine
 ombre(c); c.fillStyle=lin(c,xc-58,0,xc+58,0,'#f59e0b'); c.fillRect(xc-58,yc-58,116,130); nette(c); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(xc-58,yc-58,116,130); c.fillStyle='#fef3c7'; c.fillRect(xc-40,yc-36,34,92); c.fillRect(xc+6,yc-36,34,92); D.t(c,'cabine',xc,yc+86,{al,s:12,c:'#92400e',w:800});
 // contrepoids
 ombre(c); c.fillStyle=lin(c,xp-24,0,xp+24,0,'#64748b'); c.fillRect(xp-24,yp-34,48,96); nette(c); c.strokeStyle='#1e293b'; c.lineWidth=1.6; for(let k=0;k<4;k++) c.strokeRect(xp-24,yp-34+k*24,48,24); D.t(c,'contrepoids',xp+2,yp+78,{al,s:12,c:'#334155',w:800});
 c.restore(); return {PX,PY,R,xc,xp,yc,yp};
};
const graphe=(c,x0,y0,w,h,o)=>{ c.save(); c.strokeStyle='#334155'; c.lineWidth=1.8; D.fl(c,x0,y0,x0+w+14,y0,'#334155',1.8,10); D.fl(c,x0,y0,x0,y0-h-14,'#334155',1.8,10); D.t(c,o.xl,x0+w+34,y0,{s:13,c:'#334155',w:800}); D.t(c,o.yl,x0+6,y0-h-26,{s:13,c:'#334155',w:800,a:'left'}); c.restore(); };
T2.dynamique=(c,ph,p,T)=>{ D.fond(c,'#ffffff','#f4f7fb'); D.grille(c,30,'rgba(148,163,184,.10)'); const R='#dc2626', B='#2563eb', V='#0e7490', G='#16a34a';
 const cyc=(t)=>{ const tt=t%14; if(tt<2) return [0.25*tt*tt,0.5*tt]; if(tt<10) return [1+(tt-2),1]; if(tt<12){ const u=tt-10; return [9+u-0.25*u*u,1-0.5*u]; } return [10,0]; };
 if(ph===0){ titre(c,'Ascenseur à contrepoids : la cabine monte de 10 m',480); const [z,v]=cyc(T*1.2); const g=T2.ascenseur(c,{z:(z-5)/5*1.2,ang:z/0.30});
  D.carte(c,630,200,300,250,'#1e3a8a'); D.t(c,'Données',780,222,{s:15,c:'#1e3a8a',w:900}); ['Cabine chargée : m₁ = 900 kg','Contrepoids : m₂ = 700 kg','Poulie : R = 0,30 m, J_p = 4 kg·m²','Réducteur 1/40, rendement 0,85','Moteur : J_m = 0,02 kg·m²','v = 1 m/s atteinte en 2 s','g = 9,81 N/kg'].forEach((s,i)=>D.t(c,s,780,250+i*27,{s:13.5,c:'#334155',w:700}));
  D.lcd(c,'v = '+v.toFixed(2).replace('.',',')+' m/s',780,470,'#4ade80',14); }
 if(ph===1||ph===7){ const x0=120,y0=400,w=ph===1?720:560,h=260; titre(c,ph===1?'Loi de vitesse de la cabine (montée de 10 m)':'Arrêt d’urgence en descente : de 1 m/s à 0 en 0,5 s'); graphe(c,x0,y0,w,h,{xl:'t (s)',yl:'v (m/s)'});
  if(ph===1){ const sx=w/12, sy=h; const P=[[0,0],[2,1],[10,1],[12,0]]; c.fillStyle='rgba(37,99,235,.18)'; c.beginPath(); c.moveTo(x0,y0); c.lineTo(x0+2*sx,y0-sy); c.lineTo(x0+2*sx,y0); c.closePath(); c.fill();
   c.strokeStyle=B; c.lineWidth=3.5; c.beginPath(); P.forEach(([t,v],i)=>{ const X=x0+t*sx, Y=y0-v*sy; i?c.lineTo(X,Y):c.moveTo(X,Y); }); c.stroke();
   [0,2,10,12].forEach(t=>D.t(c,String(t),x0+t*sx,y0+18,{s:12,c:'#475569'})); D.t(c,'1',x0-14,y0-sy,{s:12,c:'#475569'}); tiret(c,x0,y0-sy,x0+2*sx,y0-sy,'#94a3b8',1.2,[3,4]);
   D.t(c,'aire = 1 m',x0+1.3*sx,y0-60,{s:13,c:B,w:900}); D.t(c,'a = 1 / 2 = 0,5 m/s²',x0+2*sx+20,y0-sy+28,{s:13,c:'#0f172a',w:800,a:'left'}); D.t(c,'vitesse constante : 8 m en 8 s',x0+6*sx,y0-sy-18,{s:13,c:'#334155',w:800}); D.t(c,'freinage : 1 m',x0+11*sx,y0+42,{s:13,c:B,w:800}); }
  else { const sx=w/1, sy=h; c.fillStyle='rgba(220,38,38,.16)'; c.beginPath(); c.moveTo(x0,y0); c.lineTo(x0,y0-sy); c.lineTo(x0+0.5*sx,y0); c.closePath(); c.fill(); c.strokeStyle=R; c.lineWidth=3.5; c.beginPath(); c.moveTo(x0-0,y0-sy); c.lineTo(x0+0.5*sx,y0); c.lineTo(x0+w,y0); c.stroke();
   D.t(c,'0',x0,y0+18,{s:12}); D.t(c,'0,5',x0+0.5*sx,y0+18,{s:12}); D.t(c,'1',x0-14,y0-sy,{s:12}); D.t(c,'aire = distance d’arrêt = 0,25 m',x0+0.32*sx,y0-sy*0.42,{s:13,c:R,w:900,a:'left'}); D.t(c,'décélération = 1 / 0,5 = 2 m/s²',x0+0.3*sx,y0-sy-10,{s:13,c:'#0f172a',w:800,a:'left'});
   const cx=800, cy=250; ombre(c); c.fillStyle=lin(c,cx-50,0,cx+50,0,'#f59e0b'); c.fillRect(cx-50,cy-50,100,112); nette(c); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(cx-50,cy-50,100,112); D.t(c,'cabine',cx,cy+78,{s:12,c:'#92400e',w:800});
   D.force(c,cx,cy-50,cx,cy-140,'#0f172a',5,'T₁',{ox:18,oy:0}); D.fl(c,cx-80,cy+40,cx-80,cy-30,G,3,12); D.t(c,'a',cx-98,cy+5,{s:16,c:G,w:900}); D.fl(c,cx+80,cy-30,cx+80,cy+40,'#475569',2.5,11); D.t(c,'v',cx+96,cy+5,{s:16,c:'#475569',w:900});
   D.t(c,'T₁ = m₁ (g + 2) = 10 629 N',cx,cy+130,{s:14,c:'#0f172a',w:900}); } }
 if(ph===2||ph===3){ const g=T2.ascenseur(c,{al:.25}); const cab=ph===2;
  titre(c,cab?'Isolement de la cabine (montée, phase d’accélération)':'Isolement du contrepoids (il descend en accélérant)');
  const x=cab?g.xc:g.xp, y=cab?g.yc:g.yp, w=cab?58:24, hT=cab?58:34, hB=cab?72:62;
  // redessine le solide isolé
  if(cab){ ombre(c); c.fillStyle=lin(c,x-58,0,x+58,0,'#f59e0b'); c.fillRect(x-58,y-58,116,130); nette(c); c.strokeStyle='#92400e'; c.lineWidth=2; c.strokeRect(x-58,y-58,116,130); }
  else { ombre(c); c.fillStyle=lin(c,x-24,0,x+24,0,'#64748b'); c.fillRect(x-24,y-34,48,96); nette(c); }
  D.frontiere(c,[[x-w-14,y-hT-14],[x+w+14,y-hT-14],[x+w+14,y+hB+14],[x-w-14,y+hB+14]],R,T);
  D.force(c,x,y-hT,x,y-hT-100,'#0f172a',6,cab?'T₁':'T₂',{ox:20,oy:0}); D.force(c,x,y+4,x,y+4+(cab?110:86),R,6,cab?'m₁ g':'m₂ g',{ox:26,oy:0});
  D.fl(c,x+w+46,cab?y+40:y-30,x+w+46,cab?y-30:y+40,G,3,12); D.t(c,'a',x+w+62,y+5,{s:17,c:G,w:900});
  D.carte(c,600,250,330,190,cab?'#b45309':'#334155'); const L=cab?['PFD en projection sur l’axe vertical (haut +) :','T₁ − m₁ g = m₁ a','T₁ = m₁ (g + a)','= 900 × (9,81 + 0,5) = 9 279 N']:['Axe vertical orienté vers le bas (+) :','m₂ g − T₂ = m₂ a','T₂ = m₂ (g − a)','= 700 × (9,81 − 0,5) = 6 517 N'];
  L.forEach((s,i)=>D.t(c,s,765,280+i*38,{s:i?16:13,c:i===3?'#16a34a':'#0f172a',w:i?900:700})); }
 if(ph===4){ titre(c,'Isolement de la poulie motrice'); const PX=330, PY=230, Rr=90; D.poulie(c,PX,PY,Rr,T*.6); c.strokeStyle='#1e293b'; c.lineWidth=3.5; c.beginPath(); c.arc(PX,PY,Rr,PI,0); c.stroke();
  D.frontiere(c,[[PX-Rr-26,PY-Rr-26],[PX+Rr+26,PY-Rr-26],[PX+Rr+26,PY+Rr+26],[PX-Rr-26,PY+Rr+26]],R,T);
  D.force(c,PX-Rr,PY,PX-Rr,PY+150,'#0f172a',6,'T₁',{ox:-24,oy:20}); D.force(c,PX+Rr,PY,PX+Rr,PY+120,'#0f172a',6,'T₂',{ox:24,oy:20});
  D.moment(c,PX,PY,Rr+44,-PI*.95,-PI*.2,'#0e7490',4,'C_p'); D.cote(c,PX,PY,PX+Rr,PY,'R','#475569',-14);
  D.carte(c,580,140,350,230,'#0e7490'); ['Moments en l’axe (sens de montée +) :','C_p + T₂ R − T₁ R = J_p ω̇','ω̇ = a / R = 0,5 / 0,30 = 1,667 rad/s²','C_p = (T₁ − T₂) R + J_p ω̇','= 2 762 × 0,30 + 4 × 1,667','= 835 N·m'].forEach((s,i)=>D.t(c,s,755,170+i*34,{s:i?15:13,c:i===5?'#16a34a':'#0f172a',w:i?900:700})); }
 if(ph===5){ titre(c,'Du moteur au câble : rapport, rendement, couple'); const bl=(x,lab,s1,s2,col)=>{ D.carte(c,x,170,160,120,col); D.t(c,lab,x+80,196,{s:15,c:col,w:900}); D.t(c,s1,x+80,232,{s:13,c:'#334155',w:800}); D.t(c,s2,x+80,258,{s:13,c:'#334155',w:800}); };
  bl(40,'Moteur','N_m = 1 273 tr/min','C_m = ?','#0e7490'); bl(290,'Réducteur','rapport 1/40','rendement 0,85','#7c3aed'); bl(540,'Poulie','ω_p = 3,33 rad/s','C_p = 835 N·m','#334155'); bl(780,'Câble','v : 1 m/s','T₁ − T₂','#b45309');
  [[200,290],[450,540],[700,780]].forEach(([a,b])=>D.fl(c,a+6,230,b-6,230,'#0f172a',3,13));
  D.t(c,'C_m = C_p / (40 × 0,85) + J_m × 40 × ω̇_p',480,350,{s:17,c:'#0f172a',w:900}); D.t(c,'= 835,3 / 34 + 0,02 × 66,7 = 24,57 + 1,33 = 25,9 N·m',480,384,{s:15,c:'#16a34a',w:900});
  D.t(c,'Le rendement ne s’applique qu’à ce qui traverse le réducteur : J_m est sur l’arbre moteur.',480,428,{s:13,c:'#475569',w:700}); }
 if(ph===6){ titre(c,'Inertie équivalente ramenée sur l’arbre moteur'); const x0=150,y0=400,h=280; graphe(c,x0,y0,620,h,{xl:'',yl:'J (kg·m²)'});
  const vals=[['J_m',0.02,'#0e7490'],['J_p / 40²',0.0025,'#334155'],['(m₁+m₂)(R/40)²',0.09,'#b45309'],['J_éq',0.1125,'#1e3a8a']], k=h/0.12;
  vals.forEach(([l,v,col],i)=>{ const X=x0+50+i*150; c.fillStyle=col; c.fillRect(X,y0-v*k,90,v*k); D.t(c,l,X+45,y0+20,{s:13,c:col,w:900}); D.t(c,String(v).replace('.',','),X+45,y0-v*k-14,{s:13,c:'#0f172a',w:900}); });
  D.t(c,'Les masses en translation pèsent 80 % de l’inertie vue par le moteur.',480,456,{s:13.5,c:'#475569',w:800}); }
};

/* =====================================================================
   CINÉMATIQUE — pompe à piston : R = 30 mm, L = 105 mm, N = 900 tr/min, alésage 40 mm
   ===================================================================== */
let PR=30, PL=105, PN=900, PD=40;
T2.pompeParams=o=>{ PR=o.R??PR; PL=o.L??PL; PN=o.N??PN; PD=o.D??PD; };
const xB=t=>PR*Math.cos(t)+Math.sqrt(PL*PL-Math.pow(PR*Math.sin(t),2));
T2.xB=xB;
T2.pompe=(c,th,o={})=>{ const k=o.k??2.4, Ox=o.Ox??190, Oy=o.Oy??250, al=o.al??1; const S=(x,y)=>[Ox+x*k,Oy-y*k];
 const A=S(PR*Math.cos(th),PR*Math.sin(th)), xb=xB(th), B=S(xb,0); c.save(); c.globalAlpha=al;
 // cylindre
 const hb=PD/2+4, [c0x,c0y]=S(PL-PR-15,hb), [c1x,c1y]=S(PR+PL+43,-hb); c.fillStyle='#f1f5f9'; c.fillRect(c0x,c0y,c1x-c0x,c1y-c0y); c.fillStyle='#94a3b8'; c.fillRect(c0x,c0y-10,c1x-c0x+12,10); c.fillRect(c0x,c1y,c1x-c0x+12,10); c.fillRect(c1x,c0y-10,12,c1y-c0y+20);
 c.strokeStyle='#475569'; c.lineWidth=1.5; c.strokeRect(c0x,c0y-10,c1x-c0x+12,c1y-c0y+20);
 // chambre
 const pf=S(xb+28,0)[0]; c.fillStyle='rgba(56,189,248,.25)'; c.fillRect(pf,c0y,c1x-pf,c1y-c0y);
 // bâti du vilebrequin
 c.fillStyle='rgba(148,163,184,.25)'; c.beginPath(); c.arc(Ox,Oy,(PR+16)*k,0,7); c.fill();
 // piston
 const [p0x,p0y]=S(xb-18,PD/2+2), [p1x,p1y]=S(xb+28,-PD/2-2); ombre(c); c.fillStyle=lin(c,0,p0y,0,p1y,'#7c3aed'); c.fillRect(p0x,p0y,p1x-p0x,p1y-p0y); nette(c); c.strokeStyle='#4c1d95'; c.lineWidth=1.5; c.strokeRect(p0x,p0y,p1x-p0x,p1y-p0y);
 // manivelle
 c.strokeStyle='#ea580c'; c.lineWidth=13; c.lineCap='round'; c.beginPath(); c.moveTo(Ox,Oy); c.lineTo(A[0],A[1]); c.stroke();
 // bielle
 c.strokeStyle='#16a34a'; c.lineWidth=10; c.beginPath(); c.moveTo(A[0],A[1]); c.lineTo(B[0],B[1]); c.stroke(); c.lineCap='butt';
 [[Ox,Oy],A,B].forEach(([x,y])=>{ c.fillStyle='#fff'; c.strokeStyle='#0f172a'; c.lineWidth=2; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); c.stroke(); });
 c.restore();
 if(o.points!==false){ pt(c,Ox,Oy,'O','#0f172a',-14,18); pt(c,A[0],A[1],'A','#0f172a',-4,-18); pt(c,B[0],B[1],'B','#0f172a',0,-34); }
 return {A,B,S,k,Ox,Oy,xb};
};
T2.cinematique=(c,ph,p,T)=>{ D.fond(c,'#ffffff','#f4f7fb'); D.grille(c,30,'rgba(148,163,184,.10)'); const R='#dc2626', B='#2563eb', V='#0e7490', G='#16a34a', w=PN*2*PI/60, VA=PR*w/1000, kv=40;
 if(ph===0){ titre(c,'Pompe à piston : système bielle-manivelle'); const g=T2.pompe(c,T*1.3,{});
  [['manivelle (1)','#ea580c'],['bielle (2)','#16a34a'],['piston (3)','#5b21b6'],['cylindre (0)','#475569']].forEach(([t,col],i)=>{ c.fillStyle=col; c.fillRect(110+i*118,396,14,14); D.t(c,t,130+i*118,403,{s:13,c:col,w:800,a:'left'}); });
  D.carte(c,690,120,250,250,'#1e3a8a'); D.t(c,'Données',815,142,{s:15,c:'#1e3a8a',w:900}); ['OA = R = 30 mm','AB = L = 105 mm','alésage : Ø 40 mm','N = 900 tr/min','1 aller-retour par tour'].forEach((s,i)=>D.t(c,s,815,176+i*34,{s:14,c:'#334155',w:700})); D.repere(c,70,440,{L:40}); }
 if(ph===1){ titre(c,'Points morts haut et bas : la course'); const g0=T2.pompe(c,PI,{al:.35,points:false}); const g=T2.pompe(c,0,{});
  const xH=PR+PL, xL=PL-PR, yb=g.Oy+90; tiret(c,g.S(xH,0)[0],g.Oy+30,g.S(xH,0)[0],yb+10,'#94a3b8',1.2,[3,4]); tiret(c,g.S(xL,0)[0],g.Oy+30,g.S(xL,0)[0],yb+10,'#94a3b8',1.2,[3,4]);
  D.cote(c,g.S(xL,0)[0],yb,g.S(xH,0)[0],yb,'course = 2R = '+2*PR+' mm',R); D.pastille(c,'PMB',g.S(xL,0)[0],g.Oy-80,'#64748b',{s:12}); D.pastille(c,'PMH',g.S(xH,0)[0],g.Oy-80,'#7c3aed',{s:12});
  D.cote(c,g.S(xH+15,PD/2+4)[0],g.S(0,PD/2+4)[1],g.S(xH+15,-PD/2-4)[0],g.S(0,-PD/2-4)[1],'Ø '+PD,'#475569',-26); D.t(c,'V = π D² / 4 × course',780,420,{s:16,c:'#0f172a',w:900}); }
 if(ph===2||ph===3){ const g=T2.pompe(c,PI/2,{}); titre(c,ph===2?'θ = 90° : position du piston':'θ = 90° : vitesses de A et de B');
  if(ph===2){ T2.pompe(c,0,{al:.18,points:false}); const yb=g.Oy+70; D.cote(c,g.Ox,yb,g.B[0],yb,'x_B = 100,62 mm','#0f172a'); D.cote(c,g.B[0],yb+34,g.S(PR+PL,0)[0],yb+34,'Δx = 34,38 mm',R); tiret(c,g.S(PR+PL,0)[0],g.Oy,g.S(PR+PL,0)[0],yb+44,'#94a3b8',1.2,[3,4]); tiret(c,g.B[0],g.Oy+20,g.B[0],yb+44,'#94a3b8',1.2,[3,4]);
   D.carte(c,640,300,290,140,'#1e3a8a'); D.t(c,'x_B = R cos θ + √(L² − R² sin² θ)',785,330,{s:14,c:'#0f172a',w:800}); D.t(c,'= 0 + √(105² − 30²) = 100,62 mm',785,360,{s:14,c:'#16a34a',w:900}); D.t(c,'Plus de la moitié de la course',785,394,{s:13,c:'#334155',w:700}); D.t(c,'à mi-tour : effet d’obliquité.',785,416,{s:13,c:'#334155',w:700}); }
  else { const L=VA*kv; D.force(c,g.A[0],g.A[1],g.A[0]-L,g.A[1],B,5,'V_A',{ox:0,oy:-20}); D.force(c,g.B[0],g.B[1],g.B[0]-L,g.B[1],R,5,'V_B',{ox:0,oy:24});
   tiret(c,g.A[0],g.A[1]-80,g.Ox,g.Oy+60,'#64748b',1.4); tiret(c,g.B[0],g.B[1]-80,g.B[0],g.Oy+60,'#64748b',1.4); D.t(c,'⊥ V_A',g.A[0]+24,g.A[1]-70,{s:13,c:'#475569',w:800}); D.t(c,'⊥ V_B',g.B[0]+24,g.B[1]-70,{s:13,c:'#475569',w:800});
   D.carte(c,640,300,290,140,'#1e3a8a'); D.t(c,'Les deux perpendiculaires',785,330,{s:14,c:'#0f172a',w:800}); D.t(c,'sont parallèles : I à l’infini.',785,356,{s:14,c:'#0f172a',w:800}); D.t(c,'Bielle en translation instantanée',785,388,{s:14,c:'#16a34a',w:900}); D.t(c,'V_B = V_A = 2,83 m/s',785,416,{s:14,c:'#16a34a',w:900}); } }
 if(ph===4||ph===5){ const th=PI/3, g=T2.pompe(c,th,{}); titre(c,ph===4?'θ = 60° : position du piston':'θ = 60° : équiprojectivité entre A et B');
  if(ph===4){ const yb=g.Oy+70; D.cote(c,g.Ox,yb,g.B[0],yb,'x_B = 116,73 mm','#0f172a'); tiret(c,g.B[0],g.Oy+20,g.B[0],yb+10,'#94a3b8',1.2,[3,4]); D.moment(c,g.Ox,g.Oy,42,0,-th,'#ea580c',2.5,'θ'); }
  else { const ux=(g.B[0]-g.A[0]), uy=(g.B[1]-g.A[1]), ul=Math.hypot(ux,uy), u=[ux/ul,uy/ul]; const va=[-Math.sin(th)*VA*kv, -Math.cos(th)*VA*kv];
   const proj=va[0]*u[0]+va[1]*u[1]; tiret(c,g.A[0]-u[0]*140,g.A[1]-u[1]*140,g.B[0]+u[0]*60,g.B[1]+u[1]*60,'#16a34a',1.3);
   const pa=[g.A[0]+proj*u[0],g.A[1]+proj*u[1]], pb=[g.B[0]+proj*u[0],g.B[1]+proj*u[1]];
   D.force(c,g.A[0],g.A[1],g.A[0]+va[0],g.A[1]+va[1],B,5,'V_A',{ox:-20,oy:-14}); tiret(c,g.A[0]+va[0],g.A[1]+va[1],pa[0],pa[1],B,1.4,[4,4]);
   c.strokeStyle='#f59e0b'; c.lineWidth=6; c.beginPath(); c.moveTo(g.A[0],g.A[1]); c.lineTo(pa[0],pa[1]); c.moveTo(g.B[0],g.B[1]); c.lineTo(pb[0],pb[1]); c.stroke();
   const vb=proj/u[0]; const tip=[g.B[0]+vb,g.B[1]]; tiret(c,pb[0],pb[1],tip[0],tip[1],R,1.4,[4,4]); D.force(c,g.B[0],g.B[1],tip[0],tip[1],R,5,'V_B',{ox:0,oy:28});
   D.carte(c,620,330,310,120,'#1e3a8a'); D.t(c,'V_A · AB = V_B · AB',775,358,{s:15,c:'#0f172a',w:900}); D.t(c,'V_A cos 15,67° = V_B cos 14,33°',775,386,{s:14,c:'#0f172a',w:800}); D.t(c,'V_B = 2,83 × 0,9628 / 0,9689 = 2,81 m/s',775,414,{s:13.5,c:'#16a34a',w:900}); } }
 if(ph===6){ titre(c,'θ = 60° : centre instantané de rotation de la bielle'); const th=PI/3, g=T2.pompe(c,th,{k:1.45,Ox:150,Oy:440}); const I=g.S(xB(th),xB(th)*Math.tan(th));
  tiret(c,g.Ox,g.Oy,I[0]+(I[0]-g.Ox)*.06,I[1]+(I[1]-g.Oy)*.06,'#ea580c',1.6); tiret(c,g.B[0],g.B[1]+20,g.B[0],I[1]-20,R,1.6);
  c.fillStyle='#0f172a'; c.beginPath(); c.arc(I[0],I[1],6,0,7); c.fill(); D.tm(c,'I',I[0]+14,I[1]-6,{s:20,c:'#0f172a',w:800});
  c.strokeStyle='rgba(22,163,74,.55)'; c.lineWidth=1.5; c.setLineDash([3,4]); c.beginPath(); c.moveTo(I[0],I[1]); c.lineTo(g.A[0],g.A[1]); c.stroke(); c.setLineDash([]);
  const va=[-Math.sin(th)*VA*30,-Math.cos(th)*VA*30]; D.force(c,g.A[0],g.A[1],g.A[0]+va[0],g.A[1]+va[1],B,4,'V_A',{ox:-18,oy:-12}); D.force(c,g.B[0],g.B[1],g.B[0]-2.81*30,g.B[1],R,4,'V_B',{ox:0,oy:22});
  D.cote(c,g.B[0]+40,g.B[1],g.B[0]+40,I[1],'IB = 202,2 mm','#475569'); D.carte(c,600,170,330,180,'#1e3a8a');
  ['I : intersection de (OA) et de la','perpendiculaire à V_B en B','ω_bielle = V_A / IA = 2,827 / 0,2035','= 13,9 rad/s','V_B = ω × IB = 13,9 × 0,2022 = 2,81 m/s'].forEach((s,i)=>D.t(c,s,765,200+i*30,{s:13.5,c:i>=3?'#16a34a':'#0f172a',w:i>=3?900:700})); }
 if(ph===7){ titre(c,'Vitesse du piston sur un tour'); const x0=110,y0=260,wg=740,sy=60; c.strokeStyle='#334155'; c.lineWidth=1.6; D.fl(c,x0,y0,x0+wg+16,y0,'#334155',1.6,10); D.fl(c,x0,y0+200,x0,y0-200,'#334155',1.6,10); D.t(c,'θ (°)',x0+wg+12,y0+20,{s:13,c:'#334155',w:800}); D.t(c,'V_B (m/s)',x0+8,y0-212,{s:13,c:'#334155',w:800,a:'left'});
  [0,90,180,270,360].forEach(d=>{ const X=x0+d/360*wg; D.t(c,String(d),X,y0+18,{s:12,c:'#475569'}); tiret(c,X,y0-190,X,y0+190,'#e2e8f0',1,[2,4]); }); [-3,-2,-1,1,2,3].forEach(v=>D.t(c,String(v),x0-16,y0-v*sy,{s:11,c:'#475569'}));
  
  c.strokeStyle=B; c.lineWidth=3; c.beginPath(); for(let d=0;d<=360;d+=2){ const t=d*PI/180, h=1e-4, v=(xB(t+h)-xB(t-h))/(2*h)*w/1000; const X=x0+d/360*wg, Y=y0-v*sy; d?c.lineTo(X,Y):c.moveTo(X,Y); } c.stroke();
  const tm=75.1*PI/180, vm=(xB(tm+1e-4)-xB(tm-1e-4))/2e-4*w/1000; const X=x0+75.1/360*wg, Y=y0-vm*sy; c.fillStyle=R; c.beginPath(); c.arc(X,Y,6,0,7); c.fill(); D.pastille(c,'|V_B| max = 2,94 m/s vers θ = 75°',X+150,Y+44,R,{s:12});
  [[60,2.81],[90,2.83]].forEach(([d,v])=>{ const Xd=x0+d/360*wg, Yd=y0+v*sy; c.fillStyle='#0f172a'; c.beginPath(); c.arc(Xd,Yd,4,0,7); c.fill(); }); }
};
/* =====================================================================
   RADIAN : pourquoi un tour vaut 2π rad, de tr/min à rad/s, et a = R ω̇
   ===================================================================== */
T2.radian=(c,ph,p,T)=>{ D.fond(c,'#ffffff','#f4f7fb'); D.grille(c,30,'rgba(148,163,184,.10)'); const O=[290,265], R=150, OR='#ea580c', B='#2563eb', G='#16a34a';
 const cercle=()=>{ c.strokeStyle='#cbd5e1'; c.lineWidth=3; c.beginPath(); c.arc(O[0],O[1],R,0,7); c.stroke(); c.fillStyle='#0f172a'; c.beginPath(); c.arc(O[0],O[1],4,0,7); c.fill(); D.tm(c,'O',O[0]-16,O[1]+16,{s:18}); };
 const rayon=(a,col,lab)=>{ c.strokeStyle=col; c.lineWidth=3; c.beginPath(); c.moveTo(O[0],O[1]); c.lineTo(O[0]+R*Math.cos(-a),O[1]+R*Math.sin(-a)); c.stroke(); if(lab) D.tm(c,lab,O[0]+R*.5*Math.cos(-a)-16*Math.sin(-a),O[1]+R*.5*Math.sin(-a)-16*Math.cos(-a),{s:18,c:col}); };
 const arc=(a0,a1,col,w=8)=>{ c.strokeStyle=col; c.lineWidth=w; c.lineCap='round'; c.beginPath(); c.arc(O[0],O[1],R,-a0,-a1,true); c.stroke(); c.lineCap='butt'; };
 const carte=(L,y0=150)=>{ D.carte(c,560,y0,370,40+L.length*40,'#1e3a8a'); L.forEach((l,i)=>D.t(c,l[0],745,y0+38+i*40,{s:l[1]||16,c:l[2]||'#0f172a',w:l[3]||800})); };
 if(ph===0){ titre(c,'Le radian : un arc aussi long que le rayon'); cercle(); const a=Math.min(1,p*1.25);
  // le rayon « se courbe » sur le cercle : arc de longueur R
  rayon(0,'#334155','R'); arc(0,a,OR); if(a>=1){ rayon(1,'#334155'); D.moment(c,O[0],O[1],46,0,-1,B,3); D.t(c,'1 rad',O[0]+96,O[1]-54,{s:15,c:B,w:900}); D.t(c,'longueur R',O[0]+R*1.13*Math.cos(-.5)+18,O[1]+R*1.13*Math.sin(-.5),{s:14,c:OR,w:900}); }
  carte([['Angle = arc ÷ rayon'],['arc = R  →  angle = 1 rad',16,OR],['1 rad ≈ 57,3°',15,B]]); }
 if(ph===1){ titre(c,'Un tour complet : 2π rayons sur le cercle'); cercle(); const n=Math.min(2*PI,p*1.15*2*PI), cols=[OR,'#f59e0b'];
  for(let k=0;k<Math.ceil(n);k++){ const a0=k, a1=Math.min(k+1,n); arc(a0,a1,k===6?'#dc2626':cols[k%2],9); if(a1-a0>.6){ const m=(a0+a1)/2; D.t(c,String(k+1),O[0]+(R+24)*Math.cos(-m),O[1]+(R+24)*Math.sin(-m),{s:14,c:'#334155',w:900}); } }
  rayon(0,'#334155'); D.lcd(c,(n).toFixed(2).replace('.',',')+' rad',O[0]+R+80,O[1]+R+20,'#4ade80',15);
  carte([['Périmètre = 2π R'],['on y place 2π ≈ 6,28 rayons',15,'#334155',700],['1 tour = 2π rad = 360°',18,B,900]]); }
 if(ph===2){ titre(c,'De tr/min à rad/s'); cercle(); const a=T*1.4; rayon(a,OR); c.fillStyle=OR; c.beginPath(); c.arc(O[0]+R*Math.cos(-a),O[1]+R*Math.sin(-a),8,0,7); c.fill();
  carte([['N tours par minute'],['= N / 60 tours par seconde',15,'#334155',700],['× 2π rad par tour',15,'#334155',700],['ω = 2π N / 60  (rad/s)',18,B,900],['900 tr/min → 94,2 rad/s',15,G,800]],120); }
 if(ph===3){ titre(c,'Du tour au mouvement linéaire : a = R ω̇'); const a=T*1.1; D.poulie(c,O[0],O[1]-40,110,a); c.strokeStyle='#1e293b'; c.lineWidth=4; c.beginPath(); c.moveTo(O[0]+110,O[1]-40); c.lineTo(O[0]+110,O[1]+190); c.stroke();
  const y=O[1]+120+((a*110)%60)-30; c.fillStyle='#f59e0b'; c.fillRect(O[0]+96,y,28,22); D.fl(c,O[0]+150,O[1]+80,O[0]+150,O[1]+150,G,3,12); D.t(c,'v, a',O[0]+178,O[1]+115,{s:15,c:G,w:900}); D.moment(c,O[0],O[1]-40,140,-PI*.9,-PI*.35,B,3); D.t(c,'ω, ω̇',O[0]-40,O[1]-205,{s:15,c:B,w:900});
  carte([['Câble sans glissement :'],['s = R θ    v = R ω',16,'#0f172a',800],['a = R ω̇',18,G,900],['a : m/s² (translation)',14,'#334155',700],['ω̇ ou α : rad/s² (rotation)',14,'#334155',700]],110); }
};

})();
