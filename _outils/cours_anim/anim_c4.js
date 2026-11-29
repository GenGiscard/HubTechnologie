/* ---------- Outils de dessin communs aux cours Cycle 4 refaits ---------- */
const X={
 rgba(col,a){ const n=parseInt(col.slice(1),16); return `rgba(${n>>16},${n>>8&255},${n&255},${a})`; },
 fond(c,W,H,haut='#eef6ff',bas='#fbfdff'){ const g=c.createLinearGradient(0,0,0,H); g.addColorStop(0,haut); g.addColorStop(1,bas); c.fillStyle=g; c.fillRect(0,0,W,H); },
 // carte blanche ombrée avec liseré coloré
 carte(c,x,y,w,h,col,actif=false,r=16,fond='#fff'){ c.save(); c.shadowColor=actif?X.rgba(col,.55):'rgba(15,23,42,.13)'; c.shadowBlur=actif?20:12; c.shadowOffsetY=4; c.fillStyle=fond; G.boite(c,x,y,w,h,r); c.fill(); c.restore();
  c.strokeStyle=col; c.lineWidth=actif?3:2; G.boite(c,x,y,w,h,r); c.stroke(); },
 // pastille numérotée
 puce(c,x,y,txt,col,r=12){ c.fillStyle=col; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.font=`900 ${Math.round(r*1.05)}px ${POLICE}`; c.fillStyle='#fff'; c.textAlign='center'; c.textBaseline='middle'; c.fillText(txt,x,y+1); c.textBaseline='alphabetic'; },
 // coche / croix vectorielles dans un disque
 verdict(c,x,y,ok,r=13){ c.fillStyle=ok?'#16a34a':'#dc2626'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#fff'; c.lineWidth=r*.26; c.lineCap='round'; c.lineJoin='round'; c.beginPath();
  if(ok){ c.moveTo(x-r*.45,y); c.lineTo(x-r*.1,y+r*.38); c.lineTo(x+r*.5,y-r*.38); } else { c.moveTo(x-r*.4,y-r*.4); c.lineTo(x+r*.4,y+r*.4); c.moveTo(x+r*.4,y-r*.4); c.lineTo(x-r*.4,y+r*.4); } c.stroke(); },
 // jauge horizontale arrondie
 jauge(c,x,y,w,h,val,col,label,valTxt){ c.fillStyle='#e2e8f0'; G.boite(c,x,y,w,h,h/2); c.fill(); if(val>0){ const g=c.createLinearGradient(x,0,x+w,0); g.addColorStop(0,X.rgba(col,.75)); g.addColorStop(1,col); c.fillStyle=g; G.boite(c,x,y,Math.max(h,w*clamp(val)),h,h/2); c.fill(); }
  if(label) G.texte(c,label,x,y-8,'#475569',13,'left'); if(valTxt) G.texte(c,valTxt,x+w,y-8,col,13,'right'); },
 // polyligne
 trace(c,pts,col,ep=3,dash){ c.strokeStyle=col; c.lineWidth=ep; c.lineCap='round'; c.lineJoin='round'; if(dash) c.setLineDash(dash); c.beginPath(); pts.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])); c.stroke(); c.setLineDash([]); },
 // position le long d'une polyligne (f de 0 à 1)
 le_long(pts,f){ const L=[]; let tot=0; for(let i=1;i<pts.length;i++){ const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]); L.push(d); tot+=d; }
  let s=clamp(f)*tot, i=0; while(i<L.length-1&&s>L[i]){ s-=L[i]; i++; } const k=L[i]?s/L[i]:0; return [pts[i][0]+(pts[i+1][0]-pts[i][0])*k, pts[i][1]+(pts[i+1][1]-pts[i][1])*k]; },
 // particules qui circulent le long d'un trajet
 flux(c,pts,avance,n,col,r=4.5){ for(let k=0;k<n;k++){ const q=X.le_long(pts,((avance+k/n)%1+1)%1); G.halo(c,q[0],q[1],r*2.4,X.rgba(col,.55)); c.fillStyle=col; c.beginPath(); c.arc(q[0],q[1],r,0,7); c.fill(); } },
 // personnage stylisé (vue de face) : tête + buste arrondi
 perso(c,x,y,s,col,peau='#f2c7a5',cheveux='#3f2a1d'){ c.save(); c.translate(x,y); c.scale(s,s);
  c.fillStyle='rgba(15,23,42,.14)'; c.beginPath(); c.ellipse(0,2,30,5,0,0,7); c.fill();
  const g=c.createLinearGradient(0,-58,0,0); g.addColorStop(0,col); g.addColorStop(1,X.rgba(col,.8)); c.fillStyle=g; c.beginPath(); c.moveTo(-26,0); c.quadraticCurveTo(-28,-50,0,-52); c.quadraticCurveTo(28,-50,26,0); c.closePath(); c.fill();
  c.fillStyle=peau; c.beginPath(); c.arc(0,-70,17,0,7); c.fill(); c.fillStyle=cheveux; c.beginPath(); c.arc(0,-73,17.5,Math.PI*1.05,Math.PI*1.95); c.quadraticCurveTo(10,-80,-16,-74); c.fill();
  c.fillStyle='#1f2937'; c.beginPath(); c.arc(-6,-69,1.9,0,7); c.arc(6,-69,1.9,0,7); c.fill(); c.strokeStyle='#9a3412'; c.lineWidth=1.6; c.lineCap='round'; c.beginPath(); c.arc(0,-65,5,.3,Math.PI-.3); c.stroke();
  c.restore(); },
 // bulle de dialogue
 bulle(c,x,y,w,h,txt,col,taille=13.5,queue='bas'){ c.save(); c.shadowColor='rgba(15,23,42,.15)'; c.shadowBlur=10; c.shadowOffsetY=3; c.fillStyle='#fff'; G.boite(c,x-w/2,y-h/2,w,h,h/2); c.fill();
  c.beginPath(); if(queue==='bas'){ c.moveTo(x-8,y+h/2-2); c.lineTo(x,y+h/2+10); c.lineTo(x+8,y+h/2-2); } c.fill(); c.restore(); c.strokeStyle=col; c.lineWidth=2; G.boite(c,x-w/2,y-h/2,w,h,h/2); c.stroke(); G.texte(c,txt,x,y+5,col,taille); },
 // tampon incliné (verdict)
 tampon(c,x,y,txt,col,a,rot=-.12,taille=26){ if(a<=0) return; c.save(); c.globalAlpha=clamp(a); c.translate(x,y); c.rotate(rot); const sc=1+(1-clamp(a))*.6; c.scale(sc,sc); c.font=`900 ${taille}px ${POLICE}`; const w=c.measureText(txt).width+34;
  c.strokeStyle=col; c.lineWidth=4; G.boite(c,-w/2,-taille*.95,w,taille*1.9,10); c.stroke(); c.lineWidth=1.5; G.boite(c,-w/2+5,-taille*.95+5,w-10,taille*1.9-10,7); c.stroke(); c.fillStyle=col; c.textAlign='center'; c.fillText(txt,0,taille*.35); c.restore(); },
 // cadran à aiguille
 cadran(c,x,y,r,val,col,min,max,unite,grad=5){ c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=12; c.shadowOffsetY=4; c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.restore();
  c.strokeStyle='#cbd5e1'; c.lineWidth=3; c.beginPath(); c.arc(x,y,r,0,7); c.stroke(); const a0=Math.PI*.75, a1=Math.PI*2.25;
  for(let k=0;k<=grad*4;k++){ const a=a0+(a1-a0)*k/(grad*4), l=k%4?6:11; c.strokeStyle=k%4?'#94a3b8':'#334155'; c.lineWidth=k%4?1.4:2.4; c.beginPath(); c.moveTo(x+(r-4)*Math.cos(a),y+(r-4)*Math.sin(a)); c.lineTo(x+(r-4-l)*Math.cos(a),y+(r-4-l)*Math.sin(a)); c.stroke(); }
  const a=a0+(a1-a0)*clamp((val-min)/(max-min)); c.strokeStyle=col; c.lineWidth=4; c.lineCap='round'; c.beginPath(); c.moveTo(x-10*Math.cos(a),y-10*Math.sin(a)); c.lineTo(x+(r-16)*Math.cos(a),y+(r-16)*Math.sin(a)); c.stroke();
  c.fillStyle='#334155'; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); if(unite) G.texte(c,unite,x,y+r*.55,'#64748b',11.5); },
 // horloge qui tourne
 horloge(c,x,y,r,f){ c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.5; c.stroke(); for(let k=0;k<12;k++){ const a=k*Math.PI/6; c.beginPath(); c.moveTo(x+(r-3)*Math.cos(a),y+(r-3)*Math.sin(a)); c.lineTo(x+(r-7)*Math.cos(a),y+(r-7)*Math.sin(a)); c.stroke(); }
  c.lineCap='round'; const am=-Math.PI/2+f*Math.PI*2, ah=-Math.PI/2+f*Math.PI/6; c.lineWidth=3; c.beginPath(); c.moveTo(x,y); c.lineTo(x+r*.48*Math.cos(ah),y+r*.48*Math.sin(ah)); c.stroke(); c.strokeStyle='#dc2626'; c.lineWidth=2; c.beginPath(); c.moveTo(x,y); c.lineTo(x+r*.75*Math.cos(am),y+r*.75*Math.sin(am)); c.stroke(); },
 // texte sur plusieurs lignes centrées
 lignes(c,txts,x,y,col,taille=13,ecart=18){ txts.forEach((t,i)=>G.texte(c,t,x,y+i*ecart,col,taille)); },
 // flèche fine à pointe pleine (trait arrêté à la base de la pointe)
 fl(c,x1,y1,x2,y2,col,ep=2.4,L=11){ const a=Math.atan2(y2-y1,x2-x1), bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a), l=L*.5;
  c.strokeStyle=col; c.lineWidth=ep; c.lineCap='butt'; c.beginPath(); c.moveTo(x1,y1); c.lineTo(bx,by); c.stroke();
  c.fillStyle=col; c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); c.fill(); },
 // flèche courbe (quadratique) : pointe orientée selon la tangente finale
 flc(c,x1,y1,cx,cy,x2,y2,col,ep=2.4,L=11){ const a=Math.atan2(y2-cy,x2-cx), bx=x2-L*Math.cos(a), by=y2-L*Math.sin(a), l=L*.5;
  c.strokeStyle=col; c.lineWidth=ep; c.lineCap='butt'; c.beginPath(); c.moveTo(x1,y1); c.quadraticCurveTo(cx,cy,bx,by); c.stroke();
  c.fillStyle=col; c.beginPath(); c.moveTo(x2,y2); c.lineTo(bx-l*Math.sin(a),by+l*Math.cos(a)); c.lineTo(bx+l*Math.sin(a),by-l*Math.cos(a)); c.closePath(); c.fill(); }
};
