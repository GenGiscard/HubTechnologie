/* ===== Robot aspirateur du fil rouge : dessins partagés par les simulateurs et les en-têtes ===== */
const ROB=(()=>{ const D=K.D, PI=Math.PI;
 // robot vu de dessus ; a : direction (rad), o.led : couleur du voyant, o.t : temps pour la brosse
 const corps=(c,x,y,r,a=0,o={})=>{ c.save(); c.translate(x,y); c.rotate(a); c.save(); c.shadowColor='rgba(15,23,42,.4)'; c.shadowBlur=r*.4; c.shadowOffsetY=r*.12; const g=c.createRadialGradient(-r*.3,-r*.35,r*.1,0,0,r); g.addColorStop(0,'#64748b'); g.addColorStop(1,'#1e293b'); c.fillStyle=g; c.beginPath(); c.arc(0,0,r,0,7); c.fill(); c.restore();
  c.strokeStyle='#0f172a'; c.lineWidth=r*.12; c.beginPath(); c.arc(0,0,r*.95,-PI*.38,PI*.38); c.stroke(); c.strokeStyle='rgba(255,255,255,.18)'; c.lineWidth=r*.05; c.beginPath(); c.arc(0,0,r*.72,0,7); c.stroke();
  c.fillStyle=o.led||'#22c55e'; c.save(); c.shadowColor=o.led||'#22c55e'; c.shadowBlur=r*.5; c.beginPath(); c.arc(-r*.15,0,r*.17,0,7); c.fill(); c.restore();
  if(o.brosse){ c.save(); c.translate(r*.72,r*.62); c.rotate((o.t||0)*9); c.strokeStyle='#f8fafc'; c.lineWidth=r*.06; for(let i=0;i<3;i++){ c.rotate(2*PI/3); c.beginPath(); c.moveTo(0,0); c.lineTo(r*.42,0); c.stroke(); } c.restore(); } c.restore(); };
 // sol de la pièce ; o.esc : escalier à droite, o.base : base de charge
 const piece=(c,x,y,w,h,o={})=>{ c.save(); c.beginPath(); c.roundRect(x,y,w,h,18); c.clip(); c.fillStyle='#e7cfa8'; c.fillRect(x,y,w,h); for(let j=0;j*26<h;j++){ c.fillStyle=j%2?'rgba(120,72,20,.07)':'rgba(255,255,255,.10)'; c.fillRect(x,y+j*26,w,26); c.strokeStyle='rgba(120,72,20,.22)'; c.lineWidth=1; c.beginPath(); c.moveTo(x,y+j*26); c.lineTo(x+w,y+j*26); for(let k=(j%2)*55;k<w;k+=110){ c.moveTo(x+k,y+j*26); c.lineTo(x+k,y+j*26+26); } c.stroke(); }
  c.fillStyle='#7c93b8'; c.beginPath(); c.roundRect(x+w*.28,y+h*.30,w*.34,h*.34,10); c.fill(); c.strokeStyle='#dbe4f3'; c.lineWidth=3; c.strokeRect(x+w*.28+9,y+h*.30+9,w*.34-18,h*.34-18);
  if(o.esc){ const n=5,l=17; for(let i=0;i<n;i++){ const k=1-i*.17; c.fillStyle=`rgb(${Math.round(150*k)},${Math.round(110*k)},${Math.round(75*k)})`; c.fillRect(x+w-n*l+i*l,y+h*.12,l,h*.76); c.strokeStyle='rgba(255,255,255,.35)'; c.lineWidth=2; c.beginPath(); c.moveTo(x+w-n*l+i*l+1,y+h*.12); c.lineTo(x+w-n*l+i*l+1,y+h*.88); c.stroke(); } }
  if(o.base){ const [bx,by]=o.base; c.fillStyle='#0f172a'; c.beginPath(); c.roundRect(bx-14,by-30,20,60,6); c.fill(); c.fillStyle='#22c55e'; c.beginPath(); c.arc(bx-4,by,4,0,7); c.fill(); }
  c.restore(); c.strokeStyle='#8b7355'; c.lineWidth=5; c.beginPath(); c.roundRect(x,y,w,h,18); c.stroke(); };
 const poussiere=(c,L)=>L.forEach(([x,y,r])=>{ c.fillStyle='rgba(87,60,35,.55)'; c.beginPath(); c.arc(x,y,r,0,7); c.fill(); });
 const pile=(c,x,y,p,o={})=>{ const w=o.w||110,h=o.h||38; c.strokeStyle='#334155'; c.lineWidth=3; c.fillStyle='#fff'; D.boite(c,x,y,w,h,8); c.fill(); c.stroke(); c.fillStyle='#334155'; c.fillRect(x+w+1,y+h*.3,6,h*.4); const col=p<15?'#dc2626':p<40?'#f59e0b':'#16a34a'; if(p>0){ c.fillStyle=col; D.boite(c,x+4,y+4,Math.max(6,(w-8)*Math.min(100,p)/100),h-8,5); c.fill(); } D.t(c,Math.round(p)+' %',x+w/2,y+h/2+1,{s:15,c:p>55?'#fff':'#0f172a',w:900}); };
 // point à la fraction f d'une ligne brisée
 const sur=(P,f)=>{ const S=[]; let t=0; for(let i=1;i<P.length;i++){ const l=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]); S.push(l); t+=l; } let d=f*t,i=0; while(i<S.length-1&&d>S[i]){ d-=S[i]; i++; } const q=S[i]?d/S[i]:0; return [P[i][0]+(P[i+1][0]-P[i][0])*q,P[i][1]+(P[i+1][1]-P[i][1])*q]; };
 return {corps,piece,poussiere,pile,sur}; })();
/* animation K.anim construite à partir d'un scénario de contenu.py : [légende, éléments montrés, surlignés, faux, remplacements] */
const DIAG=def=>{ const M=MODELES[def.modele], tous=[...M.el.map(e=>e.id),...M.liens.map(l=>l.id||(l.de+'>'+l.a))]; let deja=[];
 const PH=def.phases.map(([t,show,hl,faux,rempl])=>{ const nouv=show.includes('*')?tous.filter(i=>!deja.includes(i)):show, avant=deja.slice(); deja=deja.concat(nouv); return {t,d:Math.max(3,1.6+nouv.length*.45),nouv,avant,hl,faux:faux||[],rempl:rempl||{}}; });
 return {W:820,H:420,phases:PH,draw(c,i,p,T){ const q=PH[i], n=Math.max(1,q.nouv.length); K.D.fond(c,'#ffffff','#f5f8ff'); c.fillStyle='rgba(30,41,59,.05)'; for(let x=14;x<820;x+=24) for(let y=14;y<420;y+=24){ c.beginPath(); c.arc(x,y,1.2,0,7); c.fill(); }
  const vis=id=>q.avant.includes(id)?1:(k=>k<0?0:K.cl((p*1.4-k/n*.9)*n/1.2))(q.nouv.indexOf(id)); SYS.dessiner(c,M,{vis,hl:p>.15?q.hl:[],faux:q.faux,remplis:q.rempl});
  M.liens.filter(l=>l.type==='flux'&&vis(l.id)>=1).forEach(l=>{ const P=SYS.chemin(M,l.id), col=SYS.COUL[l.nature]; for(let k=0;k<3;k++){ const f=((T*.45+k/3)%1)*.9, [x,y]=ROB.sur(P,f); c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); c.fillStyle=col; c.beginPath(); c.arc(x,y,4,0,7); c.fill(); } }); }}; };
const TRACE=m=>({W:820,H:420,phases:[{t:''}],draw(c){ c.fillStyle='#fff'; c.fillRect(0,0,820,420); SYS.dessiner(c,MODELES[m],{}); }});
const HEROS=(dessin)=>(c,T)=>{ const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#0f172a'); g.addColorStop(1,'#1e3a5f'); c.fillStyle=g; c.fillRect(0,0,640,400); dessin(c,T); };
