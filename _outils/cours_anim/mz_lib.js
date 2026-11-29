/* MZ — outils de dessin des « animations mystère » des évaluations (même style que les cours) */
const MZ=(function(){
 const P="'Segoe UI',Nunito,system-ui,sans-serif";
 const rgba=(c,a)=>{ const n=parseInt(c.slice(1),16); return `rgba(${n>>16},${n>>8&255},${n&255},${a})`; };
 const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v));
 const lisse=v=>{ v=cl(v); return v*v*(3-2*v); };
 const I={
  poste:'M3 4h18v12H3zM8 20h8M12 16v4', serveur:'M5 3h14v6H5zM5 9h14v6H5zM5 15h14v6H5zM8.5 6h.01M8.5 12h.01M8.5 18h.01',
  imprimante:'M6 9V3h12v6M6 18H4v-7h16v7h-2M7 14h10v7H7z', switch:'M2 9h20v7H2zM5.5 12.5h1M9 12.5h1M12.5 12.5h1M16 12.5h1',
  document:'M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6', enveloppe:'M3 6h18v12H3zM3 7l9 6 9-6',
  loupe:'M15.5 15.5L21 21M4 10.5a6.5 6.5 0 1 0 13 0a6.5 6.5 0 1 0-13 0', cadenas:'M6 11h12v10H6zM8 11V7.5a4 4 0 0 1 8 0V11M12 15v2.5',
  usine:'M3 21V11l5 3v-3l5 3V6h4l1 15zM7 18h2M12 18h2', eclair:'M13 2L5 14h6l-1 8 8-12h-6z',
  maison:'M3 11l9-8 9 8M5 9.5V21h14V9.5M10 21v-6h4v6', immeuble:'M5 21V3h14v18M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2M3 21h18',
  velo:'M2 17a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0M15 17a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0M5.5 17L9 10h6l3.5 7M9 10l3 7M13 6h2.5l-1 4',
  train:'M5 4h14v12H5zM5 11h14M8 20l2-4M16 20l-2-4M8.5 14h.01M15.5 14h.01', tram:'M6 6h12v11H6zM6 12h12M9 21l1.5-4M15 21l-1.5-4M9 3h6M12 3v3',
  cerveau:'M12 4v16M12 4a3 3 0 0 0-5 2 3 3 0 0 0-2 5 3 3 0 0 0 1 5 3 3 0 0 0 6 3M12 4a3 3 0 0 1 5 2 3 3 0 0 1 2 5 3 3 0 0 1-1 5 3 3 0 0 1-6 3',
  chat:'M5 20V9l3-5 2 4h4l2-4 3 5v11zM9 13h.01M15 13h.01M10.5 16.5h3', chien:'M6 20v-8a6 6 0 0 1 12 0v8zM6 12L3 6l5 2M18 12l3-6-5 2M10 13h.01M14 13h.01M11 16.5h2',
  personne:'M8.5 6.5a3.5 3.5 0 1 0 7 0a3.5 3.5 0 1 0-7 0M5 21c0-4 3-7 7-7s7 3 7 7', satellite:'M10 10l4 4M3 7l4-4 4 4-4 4zM13 17l4-4 4 4-4 4z',
  extraction:'M4 20l9-9M14 4l6 6-3 3-6-6zM20 20l-9-9', fabrication:'M3 21V11l5 3v-3l5 3V6h4l1 15z', utilisation:'M7 2h10v20H7zM11 18h2',
  recyclage:'M8 6l2-3h4l2 3M17 9l2 3-2 4h-3M7 16H4l-1-3 2-3M9 4l-3 5M18 15l-3 5M8 20l-4-5', radiateur:'M5 5v14M9 5v14M13 5v14M17 5v14M3 19h18M3 5h18',
  thermo:'M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0zM12 10v6', puce:'M7 7h10v10H7zM10 10h4v4h-4zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4',
  wifi:'M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9 9 0 0 1 13 0M8.5 16a4.5 4.5 0 0 1 7 0M12 19.5h.01', soleil:'M8 12a4 4 0 1 0 8 0a4 4 0 1 0-8 0M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
 };
 const M={
  P, rgba, cl, lisse,
  fond(c,W,H,haut='#eef6ff',bas='#fbfdff'){ const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,haut); g.addColorStop(1,bas); c.fillStyle=g; c.fillRect(0,0,W,H); },
  boite(c,x,y,w,h,r=10){ c.beginPath(); c.roundRect(x,y,w,h,r); },
  carte(c,x,y,w,h,col,actif=false,r=14,fond='#fff'){ c.save(); c.shadowColor=actif?rgba(col,.5):'rgba(15,23,42,.14)'; c.shadowBlur=actif?18:12; c.shadowOffsetY=4; c.fillStyle=fond; M.boite(c,x,y,w,h,r); c.fill(); c.restore(); c.strokeStyle=col; c.lineWidth=actif?3:2; M.boite(c,x,y,w,h,r); c.stroke(); },
  texte(c,txt,x,y,col='#334155',taille=13,al='center',poids=800){ c.font=`${poids} ${taille}px ${P}`; c.fillStyle=col; c.textAlign=al; c.textBaseline='alphabetic'; c.fillText(txt,x,y); },
  pastille(c,txt,x,y,col,taille=13,fond='#fff'){ c.font=`900 ${taille}px ${P}`; const w=c.measureText(txt).width+taille*1.3, h=taille*1.85;
   c.save(); c.shadowColor='rgba(15,23,42,.16)'; c.shadowBlur=8; c.shadowOffsetY=2; c.fillStyle=fond; M.boite(c,x-w/2,y-h/2,w,h,h/2); c.fill(); c.restore();
   c.strokeStyle=col; c.lineWidth=2; M.boite(c,x-w/2,y-h/2,w,h,h/2); c.stroke(); c.fillStyle=col; c.textAlign='center'; c.textBaseline='middle'; c.fillText(txt,x,y+1); c.textBaseline='alphabetic'; },
  // flèche fine : trait arrêté à la base de la pointe, pointe jusqu'à (x2,y2)
  fl(c,x1,y1,x2,y2,col,ep=2.6,L=12){ const a=Math.atan2(y2-y1,x2-x1), bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a), l=L*.5;
   c.strokeStyle=col; c.lineWidth=ep; c.lineCap='butt'; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx,by); c.stroke();
   c.fillStyle=col; c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); c.fill(); },
  // flèche épaisse à liseré blanc
  fleche(c,x1,y1,x2,y2,col,ep=7){ const a=Math.atan2(y2-y1,x2-x1), L=ep*2.4+6, l=ep*1.6+4, bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a);
   const tete=()=>{ c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); };
   c.lineCap='butt'; c.lineJoin='round'; c.strokeStyle='#fff'; c.lineWidth=ep+5; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx,by); c.stroke(); tete(); c.lineWidth=5; c.stroke();
   c.strokeStyle=col; c.lineWidth=ep; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx+Math.cos(a),by+Math.sin(a)); c.stroke(); c.fillStyle=col; tete(); c.fill(); },
  halo(c,x,y,r,col){ const g=c.createRadialGradient(x,y,0,x,y,r); g.addColorStop(0,col); g.addColorStop(1,'rgba(255,255,255,0)'); c.fillStyle=g; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); },
  ombre(c,x,y,rx,ry=5){ c.fillStyle='rgba(15,23,42,.14)'; c.beginPath(); c.ellipse(x,y,rx,ry,0,0,7); c.fill(); },
  icone(c,k,x,y,taille,col,ep=2){ if(!I[k]) return; c.save(); c.translate(x-taille/2,y-taille/2); c.scale(taille/24,taille/24); c.strokeStyle=col; c.lineWidth=ep*24/taille*taille/24*1; c.lineWidth=ep; c.lineCap='round'; c.lineJoin='round'; c.stroke(new Path2D(I[k])); c.restore(); },
  // pastille ronde contenant un pictogramme
  rond(c,k,x,y,r,col,actif=false){ c.save(); c.shadowColor='rgba(15,23,42,.15)'; c.shadowBlur=10; c.shadowOffsetY=3; c.fillStyle=actif?col:'#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.restore();
   c.strokeStyle=col; c.lineWidth=2.4; c.beginPath(); c.arc(x,y,r,0,7); c.stroke(); M.icone(c,k,x,y,r*1.05,actif?'#fff':col,2); },
  jauge(c,x,y,w,h,val,col,fondC='#e2e8f0'){ c.fillStyle=fondC; M.boite(c,x,y,w,h,h/2); c.fill(); if(val>0){ const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,rgba(col,.75)); g.addColorStop(1,col); c.fillStyle=g; M.boite(c,x,y,Math.max(h,w*cl(val)),h,h/2); c.fill(); } },
  jaugeV(c,x,y,w,h,val,col){ c.fillStyle='#e2e8f0'; M.boite(c,x,y,w,h,w/2); c.fill(); if(val>0){ const hh=Math.max(w,h*cl(val)); const g=c.createLinearGradient(0,y+h,0,y+h-hh); g.addColorStop(0,col); g.addColorStop(1,rgba(col,.7)); c.fillStyle=g; M.boite(c,x,y+h-hh,w,hh,w/2); c.fill(); } },
  // roue dentée pleine avec dents trapézoïdales, moyeu et repère rouge
  engrenage(c,x,y,r,n,ang,col){ const h=Math.max(6,r*.16); c.save(); c.translate(x,y); c.rotate(ang);
   c.beginPath(); for(let k=0;k<n;k++){ const a0=k*2*Math.PI/n, d=Math.PI/n; [[a0-d*.5,r],[a0-d*.3,r+h],[a0+d*.3,r+h],[a0+d*.5,r],[a0+d*1.5,r]].forEach(([a,rr],i)=>{ const px=rr*Math.cos(a), py=rr*Math.sin(a); (k||i)?c.lineTo(px,py):c.moveTo(px,py); }); } c.closePath();
   const g=c.createRadialGradient(-r*.3,-r*.3,r*.1,0,0,r+h); g.addColorStop(0,rgba(col,.75)); g.addColorStop(1,col); c.fillStyle=g; c.fill(); c.strokeStyle='rgba(15,23,42,.25)'; c.lineWidth=1.2; c.stroke();
   c.fillStyle='rgba(255,255,255,.28)'; c.beginPath(); c.arc(0,0,r*.62,0,7); c.fill(); c.fillStyle='#334155'; c.beginPath(); c.arc(0,0,r*.16,0,7); c.fill();
   c.fillStyle='#dc2626'; c.strokeStyle='#fff'; c.lineWidth=2; c.beginPath(); c.arc(r*.72,0,Math.max(4,r*.1),0,7); c.fill(); c.stroke(); c.restore(); },
  maison(c,x,y,s=1,toit='#ea580c',lum=false){ c.save(); c.translate(x,y); c.scale(s,s); M.ombre(c,0,1,30,4); c.fillStyle='#fff7ed'; c.fillRect(-22,-30,44,30); c.strokeStyle='#9a3412'; c.lineWidth=1.5; c.strokeRect(-22,-30,44,30);
   c.fillStyle=toit; c.beginPath(); c.moveTo(-28,-28); c.lineTo(0,-50); c.lineTo(28,-28); c.closePath(); c.fill(); c.fillStyle=lum?'#fde047':'#bae6fd'; c.fillRect(-15,-22,10,9); c.fillStyle='#92400e'; c.fillRect(4,-18,10,18); c.restore(); },
  immeuble(c,x,y,w,h,col='#64748b',lum=false){ M.ombre(c,x+w/2,y+1,w*.6,4); const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,col); g.addColorStop(1,rgba(col,.8)); c.fillStyle=g; c.fillRect(x,y-h,w,h);
   c.fillStyle=lum?'#fde68a':'rgba(255,255,255,.55)'; for(let yy=y-h+8;yy<y-8;yy+=13) for(let xx=x+6;xx<x+w-8;xx+=11) c.fillRect(xx,yy,6,7); },
  usine(c,x,y,s=1,t=0){ c.save(); c.translate(x,y); c.scale(s,s); M.ombre(c,0,1,48,5); c.fillStyle='#94a3b8'; c.fillRect(22,-78,12,60); c.fillStyle='#cbd5e1'; c.beginPath(); c.moveTo(-44,0); c.lineTo(-44,-34); c.lineTo(-22,-20); c.lineTo(-22,-34); c.lineTo(0,-20); c.lineTo(0,-34); c.lineTo(22,-20); c.lineTo(44,-20); c.lineTo(44,0); c.closePath(); c.fill(); c.strokeStyle='#64748b'; c.lineWidth=1.5; c.stroke();
   c.fillStyle='#fde68a'; [-36,-14,8,28].forEach(xx=>c.fillRect(xx,-14,8,7)); for(let k=0;k<3;k++){ const f=((t*.6+k/3)%1); c.fillStyle=`rgba(226,232,240,${.8*(1-f)})`; c.beginPath(); c.arc(28+f*14,-84-f*30,6+f*10,0,7); c.fill(); } c.restore(); },
  nuage(c,x,y,s=1,col='#fff'){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=col; c.beginPath(); c.arc(-18,4,14,0,7); c.arc(0,-6,18,0,7); c.arc(20,4,13,0,7); c.rect(-18,4,38,13); c.fill(); c.restore(); },
  soleil(c,x,y,r=18){ M.halo(c,x,y,r*3,'rgba(253,224,71,.45)'); c.fillStyle='#facc15'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); },
  coeur(c,x,y,s,col='#dc2626'){ c.save(); c.translate(x,y); c.scale(s,s); const g=c.createRadialGradient(-6,-8,2,0,0,22); g.addColorStop(0,'#fb7185'); g.addColorStop(1,col); c.fillStyle=g; c.beginPath(); c.moveTo(0,12); c.bezierCurveTo(-22,-6,-14,-28,0,-14); c.bezierCurveTo(14,-28,22,-6,0,12); c.fill(); c.restore(); },
  goutte(c,x,y,s=1,col='#0ea5e9'){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=col; c.beginPath(); c.moveTo(0,-10); c.bezierCurveTo(6,-2,8,2,8,5); c.arc(0,5,8,0,Math.PI); c.bezierCurveTo(-8,2,-6,-2,0,-10); c.fill(); c.restore(); },
  ecran(c,x,y,w,h,col='#334155'){ M.ombre(c,x,y+h/2+16,w*.4,4); c.fillStyle=col; M.boite(c,x-w/2,y-h/2,w,h,5); c.fill(); const g=c.createLinearGradient(0,y-h/2,0,y+h/2); g.addColorStop(0,'#bae6fd'); g.addColorStop(1,'#38bdf8'); c.fillStyle=g; c.fillRect(x-w/2+4,y-h/2+4,w-8,h-8); c.fillStyle=col; c.fillRect(x-3,y+h/2,6,10); c.fillRect(x-14,y+h/2+9,28,4); },
  baie(c,x,y,w=34,h=46){ M.ombre(c,x,y+h/2+2,w*.6,4); c.fillStyle='#1e293b'; M.boite(c,x-w/2,y-h/2,w,h,5); c.fill(); for(let k=0;k<3;k++){ c.fillStyle='#334155'; c.fillRect(x-w/2+4,y-h/2+5+k*14,w-8,10); c.fillStyle='#4ade80'; c.beginPath(); c.arc(x+w/2-9,y-h/2+10+k*14,2,0,7); c.fill(); } },
  appui(c,x,y,col='#475569'){ c.fillStyle=col; c.beginPath(); c.moveTo(x,y); c.lineTo(x-16,y+24); c.lineTo(x+16,y+24); c.closePath(); c.fill(); c.strokeStyle=col; c.lineWidth=2; for(let k=-16;k<=12;k+=7){ c.beginPath(); c.moveTo(x+k,y+30); c.lineTo(x+k+5,y+25); c.stroke(); } c.beginPath(); c.moveTo(x-20,y+25); c.lineTo(x+20,y+25); c.stroke(); },
 };
 return M;
})();
