/* ---------- éléments propres au cours Besoin & cahier des charges ---------- */
const CB={user:'#db2777',mat:'#1d4ed8',but:'#16a34a',obj:'#0e7490'};
// gourde vectorielle (sobre ou décorée)
function gourde(c,x,y,s,style){ c.save(); c.translate(x,y); c.scale(s,s);
 c.fillStyle='rgba(15,23,42,.15)'; c.beginPath(); c.ellipse(0,2,26,5,0,0,7); c.fill();
 let g=c.createLinearGradient(-24,0,24,0);
 if(style==='deco'){ g.addColorStop(0,'#f9a8d4'); g.addColorStop(.5,'#c4b5fd'); g.addColorStop(1,'#93c5fd'); } else { g.addColorStop(0,'#94a3b8'); g.addColorStop(.45,'#e2e8f0'); g.addColorStop(1,'#64748b'); }
 c.fillStyle=g; c.beginPath(); c.moveTo(-22,0); c.lineTo(-22,-74); c.quadraticCurveTo(-22,-92,-10,-96); c.lineTo(-10,-104); c.lineTo(10,-104); c.lineTo(10,-96); c.quadraticCurveTo(22,-92,22,-74); c.lineTo(22,0); c.quadraticCurveTo(0,6,-22,0); c.fill();
 c.fillStyle=style==='deco'?'#7c3aed':'#334155'; G.boite(c,-13,-118,26,16,5); c.fill(); c.strokeStyle=c.fillStyle; c.lineWidth=3; c.beginPath(); c.arc(16,-110,7,-1.6,1.6); c.stroke();
 c.fillStyle='rgba(255,255,255,.45)'; G.boite(c,-15,-80,6,64,3); c.fill();
 if(style==='deco'){ const etoile=(ex,ey,r)=>{ c.fillStyle='#fff'; c.beginPath(); for(let k=0;k<8;k++){ const a=k*Math.PI/4, rr=k%2?r*.4:r; c.lineTo(ex+rr*Math.cos(a),ey+rr*Math.sin(a)); } c.fill(); };
  etoile(6,-60,7); etoile(-6,-34,5); etoile(10,-18,4); etoile(-10,-70,4); c.fillStyle='#fde68a'; c.beginPath(); c.moveTo(-4,-50); c.lineTo(0,-66); c.lineTo(4,-50); c.fill(); }
 else { c.strokeStyle='rgba(51,65,85,.5)'; c.lineWidth=1.5; for(let k=0;k<3;k++){ c.beginPath(); c.moveTo(-22,-30-k*8); c.lineTo(22,-30-k*8); c.stroke(); } }
 c.restore(); }
function goutte(c,x,y,r,col='#38bdf8'){ const g=c.createLinearGradient(x,y-r*1.6,x,y+r); g.addColorStop(0,'#bae6fd'); g.addColorStop(1,col); c.fillStyle=g; c.beginPath(); c.moveTo(x,y-r*1.7); c.bezierCurveTo(x+r*.9,y-r*.6,x+r,y-r*.1,x+r,y+.1*r); c.arc(x,y,r,0,Math.PI); c.bezierCurveTo(x-r,y-r*.1,x-r*.9,y-r*.6,x,y-r*1.7); c.fill(); c.fillStyle='rgba(255,255,255,.6)'; c.beginPath(); c.ellipse(x-r*.35,y-r*.2,r*.18,r*.35,.3,0,7); c.fill(); }
function randonneur(c,x,y,s){ X.perso(c,x,y,s,'#db2777'); c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#92400e'; G.boite(c,18,-48,14,34,5); c.fill(); c.strokeStyle='#78350f'; c.lineWidth=3; c.beginPath(); c.moveTo(-30,4); c.lineTo(-22,-40); c.stroke(); c.restore(); }

/* ====== ANIM 1 : LA BÊTE À CORNES ====== */
const BC={u:[140,60,200,76], m:[480,60,200,76], o:[410,196], b:[410,326]};
function beteCornes(c,W,H,t,n,hl){ X.fond(c,W,H,'#f0f9ff','#ffffff');
 const [ux,uy,uw,uh]=BC.u, [mx,my,mw,mh]=BC.m;
 // corne : arc qui relie les deux cases en passant sous l'objet, flèche vers le but
 c.strokeStyle='#334155'; c.lineWidth=3; c.beginPath(); c.moveTo(ux+uw/2,uy+uh); c.bezierCurveTo(ux+uw/2,270,mx+mw/2,270,mx+mw/2,my+mh); c.stroke();
 X.fl(c,410,252,410,BC.b[1]-34,'#334155',3,13);
 X.carte(c,ux,uy,uw,uh,CB.user,n>=1); X.carte(c,mx,my,mw,mh,CB.mat,n>=2);
 G.texte(c,'À QUI rend-il service ?',ux+uw/2,uy-12,CB.user,14); G.texte(c,'Sur QUOI agit-il ?',mx+mw/2,my-12,CB.mat,14);
 if(n>=1){ randonneur(c,ux+40,uy+uh-6,.62); G.texte(c,'au randonneur',ux+uw/2+28,uy+uh/2+5,CB.user,15); } else G.texte(c,'?',ux+uw/2,uy+uh/2+9,'#cbd5e1',28);
 if(n>=2){ goutte(c,mx+42,uy+uh/2+8,13); G.texte(c,'sur l’eau',mx+mw/2+24,my+mh/2+5,CB.mat,15); } else G.texte(c,'?',mx+mw/2,my+mh/2+9,'#cbd5e1',28);
 // objet au centre
 c.save(); c.shadowColor='rgba(14,116,144,.3)'; c.shadowBlur=16; c.fillStyle='#fff'; c.beginPath(); c.ellipse(410,196,84,52,0,0,7); c.fill(); c.restore();
 c.strokeStyle=CB.obj; c.lineWidth=2.5; c.beginPath(); c.ellipse(410,196,84,52,0,0,7); c.stroke(); gourde(c,378,228,.5,'sobre'); G.texte(c,'la gourde',438,202,CB.obj,15);
 // bulle du but
 const [bx,by]=BC.b, bw=hl?350:(n>=3?340:300); if(hl){ G.halo(c,bx,by,190,'rgba(234,88,12,'+(.18+.1*Math.sin(t*4))+')'); }
 c.save(); c.shadowColor='rgba(22,163,74,.3)'; c.shadowBlur=14; c.fillStyle='#fff'; c.beginPath(); c.ellipse(bx,by,bw/2,34,0,0,7); c.fill(); c.restore();
 c.strokeStyle=hl?'#ea580c':CB.but; c.lineWidth=hl?3.5:2.5; c.beginPath(); c.ellipse(bx,by,bw/2,34,0,0,7); c.stroke();
 G.texte(c,n>=3?'lui permettre de boire pendant l’effort':'Dans quel BUT ?',bx,by+5,n>=3?CB.but:'#94a3b8',n>=3?16:15);
 if(hl){ G.pastille(c,'LE BESOIN',bx+bw/2+60,by,'#ea580c',14); } }
creerAnim('bete','cvBete','capBete','ptsBete',[
 {dur:2800,caption:'STRUCTURE — Le schéma de la bête à cornes : deux « cornes » en haut, une bulle en bas, et l’objet étudié au centre.',
  draw(c,p,W,H,t){ beteCornes(c,W,H,t,0,false); }},
 {dur:5600,caption:'ACTION — On répond aux 3 questions pour la gourde : elle rend service au RANDONNEUR… elle agit sur L’EAU… dans le but de BOIRE pendant l’effort.',
  draw(c,p,W,H,t){ beteCornes(c,W,H,t,Math.min(3,Math.floor(p*3.3)+ (p>0.05?1:0)),false); }},
 {dur:4200,caption:'PROPRIÉTÉ — La bulle du bas EST le besoin. Si le besoin disparaît (plus de randonneurs assoiffés ?), l’objet n’a plus de raison d’exister. C’est toujours la 1ère étape d’un projet.',
  draw(c,p,W,H,t){ beteCornes(c,W,H,t,3,true); }},
]);

/* ====== ANIM 2 : USAGE vs ESTIME ====== */
function rayon(c,W,H){ X.fond(c,W,H,'#fdf4ff','#ffffff'); c.fillStyle='#e7e5e4'; c.fillRect(0,196,W,10); c.fillStyle='#d6d3d1'; c.fillRect(0,206,W,4); }
function etiquettePrix(c,x,y,txt,col){ c.save(); c.translate(x,y); c.rotate(-.08); c.fillStyle=col; c.beginPath(); c.moveTo(-34,-14); c.lineTo(26,-14); c.lineTo(38,0); c.lineTo(26,14); c.lineTo(-34,14); c.closePath(); c.fill(); c.fillStyle='#fff'; c.beginPath(); c.arc(24,0,3,0,7); c.fill(); G.texte(c,txt,-6,5,'#fff',15); c.restore(); }
function duel(c,W,H,t,q,q2,prop){ rayon(c,W,H);
 const xs=[220,600]; gourde(c,xs[0]-10,196,1,'sobre'); gourde(c,xs[1]-10,196,1,'deco');
 etiquettePrix(c,xs[0]+70,150,'8 €','#475569'); etiquettePrix(c,xs[1]+70,150,'25 €','#7c3aed');
 G.texte(c,'gourde sobre',xs[0],230,'#475569',14); G.texte(c,'édition licorne pailletée',xs[1],230,'#7c3aed',14);
 if(q>0){ xs.forEach(x=>X.jauge(c,x-110,272,220,14,q,'#db2777','contenir 0,5 L, étanche',q>=1?'100 %':'')); if(!prop) G.texte(c,'USAGE',410,284,'#db2777',15); }
 if(q2>0){ const e=[[.35,.9],[.85,.3]]; xs.forEach((x,i)=>{ X.jauge(c,x-110,320,105,12,e[i][0]*q2,'#7c3aed','Zoé'); X.jauge(c,x+5,320,105,12,e[i][1]*q2,'#0e7490','Nino'); }); if(!prop) G.texte(c,'ESTIME',410,332,'#7c3aed',15); }
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'OBJECTIF',410,279,'#db2777',13); G.pastille(c,'SUBJECTIF',410,327,'#7c3aed',13); G.texte(c,'usage : mesurable, pareil pour tous  ·  estime : chacun son goût',410,368,'#475569',14); c.globalAlpha=1; } }
creerAnim('duel','cvDuel','capDuel','ptsDuel',[
 {dur:3000,caption:'STRUCTURE — Deux gourdes en rayon : la sobre à 8 € et l’édition licorne pailletée à 25 €. Testons leurs fonctions.',
  draw(c,p,W,H,t){ duel(c,W,H,t,0,0,0); }},
 {dur:5200,caption:'ACTION — Fonction d’USAGE (contenir 0,5 L, être étanche) : jauges IDENTIQUES, les deux font parfaitement le travail. Fonction d’ESTIME : là, tout dépend… de TOI !',
  draw(c,p,W,H,t){ duel(c,W,H,t,lisse(sous(p,0,.45)),lisse(sous(p,.5,1)),0); }},
 {dur:4400,caption:'PROPRIÉTÉ — L’usage est OBJECTIF (mesurable, identique pour tous) ; l’estime est SUBJECTIVE (Zoé craque pour la licorne, Nino préfère la sobre). Les marques vendent souvent… l’estime !',
  draw(c,p,W,H,t){ duel(c,W,H,t,1,1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 3 : LE CAHIER DES CHARGES ====== */
const CDC=[['Contenir l’eau','contenance','0,5 L','0,5 L',true],['Être léger','masse','≤ 150 g','180 g',false],['Être étanche','fuite retournée','aucune','aucune',true],['Être abordable','prix de vente','≤ 10 €','8 €',true]];
function balance(c,x,y,val,a){ c.fillStyle='#334155'; G.boite(c,x-60,y,120,18,6); c.fill(); c.fillStyle='#0f172a'; G.boite(c,x-34,y+3,68,12,3); c.fill(); c.font=`900 11px ${POLICE}`; c.fillStyle=a>.98?'#f87171':'#4ade80'; c.textAlign='center'; c.fillText(Math.round(val)+' g',x,y+13);
 c.fillStyle='#94a3b8'; G.boite(c,x-50,y-6,100,7,3); c.fill(); }
function tableCdc(c,W,H,t,nLig,mes,verdict){ X.fond(c,W,H,'#f0fdfa','#ffffff');
 const x0=24, cols=[0,190,340,450,560], y0=40, lh=58;
 c.fillStyle='#0e7490'; G.boite(c,x0,y0,560,38,12); c.fill(); ['FONCTION','CRITÈRE','NIVEAU','MESURE'].forEach((h,i)=>G.texte(c,h,x0+cols[i]+12,y0+25,'#fff',13,'left'));
 for(let i=0;i<nLig;i++){ const L=CDC[i], y=y0+44+i*lh, bad=verdict>0&&!L[4];
  X.carte(c,x0,y,560,lh-8,bad?'#dc2626':'#cbd5e1',bad,12,bad?'#fef2f2':'#fff');
  G.texte(c,L[0],x0+12,y+30,'#0f172a',14.5,'left'); G.texte(c,L[1],x0+cols[1]+12,y+30,'#475569',14,'left'); G.texte(c,L[2],x0+cols[2]+12,y+30,'#0e7490',15,'left');
  if(mes>(i+.3)/4){ G.texte(c,L[3],x0+cols[3]+12,y+30,L[4]?'#16a34a':'#dc2626',15,'left'); X.verdict(c,x0+cols[3]+90,y+25,L[4],12); } }
 // prototype sur la balance
 const px=700, pm=mes>.25?Math.min(180,180*sous(mes,.25,.5)*1.02):0; gourde(c,px-4,250-(pm>0?0:0),.95,'sobre'); balance(c,px,252,pm,sous(mes,.25,.5));
 G.texte(c,'prototype',px,300,'#475569',13);
 if(verdict>0) X.tampon(c,px,110,'NON CONFORME','#dc2626',verdict,-.14,20); }
creerAnim('cdc','cvCdc','capCdc','ptsCdc',[
 {dur:5200,caption:'STRUCTURE — Le cahier des charges de la gourde s’écrit ligne par ligne : pour chaque FONCTION, un CRITÈRE (ce qu’on mesurera) et un NIVEAU (la valeur exigée, chiffrée !).',
  draw(c,p,W,H,t){ tableCdc(c,W,H,t,Math.max(1,Math.ceil(lisse(p)*4)),0,0); }},
 {dur:5600,caption:'ACTION — Le prototype arrive du labo : on MESURE, et on compare chaque valeur au niveau exigé. Contenance ✓… masse ✗ (180 g > 150 g !)… étanchéité ✓… prix ✓.',
  draw(c,p,W,H,t){ tableCdc(c,W,H,t,4,p,0); }},
 {dur:4400,caption:'PROPRIÉTÉ — Verdict : NON CONFORME à cause d’un seul critère. Le cahier des charges est un CONTRAT : on ne discute pas avec lui, on améliore le prototype (alléger !) et on re-teste.',
  draw(c,p,W,H,t){ tableCdc(c,W,H,t,4,1,lisse(sous(p,0,.4))); G.texte(c,'1 critère raté = prototype NON CONFORME → retour au labo',304,350,'#dc2626',15); }},
]);
