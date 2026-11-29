/* ---------- éléments propres au cours Le réseau électrique intelligent ---------- */
const CN3={c:'#ca8a04',f:'#854d0e',nuc:'#64748b',sol:'#facc15',eol:'#38bdf8',hyd:'#2563eb',gaz:'#ea580c',info:'#7c3aed'};
function centraleNuc(c,x,y,s){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#cbd5e1'; c.beginPath(); c.moveTo(-26,0); c.quadraticCurveTo(-14,-40,-20,-70); c.lineTo(20,-70); c.quadraticCurveTo(14,-40,26,0); c.fill(); c.fillStyle='rgba(255,255,255,.9)'; for(let k=0;k<3;k++){ c.beginPath(); c.arc(-6+k*8,-82-k*8,10+k*3,0,7); c.fill(); } c.restore(); }
function barrage(c,x,y,s,ouvert,t){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#2563eb'; c.fillRect(-40,-50,30,50); c.fillStyle='#94a3b8'; c.beginPath(); c.moveTo(-10,-56); c.lineTo(6,-56); c.lineTo(16,0); c.lineTo(-10,0); c.fill(); if(ouvert){ c.fillStyle='rgba(56,189,248,.8)'; c.beginPath(); c.moveTo(14,-14); c.quadraticCurveTo(30,-12,34,0); c.lineTo(20,0); c.fill(); } c.restore(); }
function eolienne(c,x,y,s,t){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='#e2e8f0'; c.beginPath(); c.moveTo(-3,0); c.lineTo(-1.5,-70); c.lineTo(1.5,-70); c.lineTo(3,0); c.fill(); c.translate(0,-70); c.rotate(t*2); c.fillStyle='#f8fafc'; for(let k=0;k<3;k++){ c.rotate(2.094); c.beginPath(); c.moveTo(0,0); c.quadraticCurveTo(5,-18,0,-36); c.quadraticCurveTo(-3,-18,0,0); c.fill(); c.strokeStyle='#cbd5e1'; c.lineWidth=.8; c.stroke(); } c.restore(); }
function ville(c,x,y,on){ [[0,60,30],[34,90,26],[64,50,34],[102,76,28],[134,40,30]].forEach(([dx,h,w])=>{ c.fillStyle='#475569'; c.fillRect(x+dx,y-h,w,h); for(let r=0;r<Math.floor(h/14);r++) for(let k=0;k<2;k++){ c.fillStyle=on&&((r+k+dx)%3)?'#fde047':'#1e293b'; c.fillRect(x+dx+5+k*12,y-h+6+r*14,7,7); } }); }

/* ====== ANIM 1 : L'ÉQUILIBRE DU RÉSEAU ====== */
function sceneEq(c,W,H,t,q,prop){ const nuit=q>0||prop?.6:0; G.ciel(c,W,H,nuit?'#1e293b':'#bfe3ff',nuit?'#475569':'#f2f9ff'); c.fillStyle=nuit?'#334155':'#86efac'; c.fillRect(0,300,W,80);
 const conso=q>0?(.5+.35*lisse(sous(q,0,.3))):.5, prod=q>0?(.5+.35*lisse(sous(q,.45,.8))):.5, f=50+(prod-conso)*.25;
 centraleNuc(c,70,300,1); barrage(c,160,300,1,q>.45,t); eolienne(c,230,300,1,t); ville(c,600,300,q>0||prop);
 G.texte(c,'PRODUCTION',150,330,'#e2e8f0',13); G.texte(c,'CONSOMMATION',680,330,'#e2e8f0',13);
 X.jauge(c,70,350,180,12,prod,CN3.hyd,'',''); X.jauge(c,600,350,180,12,conso,CN3.gaz,'','');
 // cadran fréquence
 X.cadran(c,410,170,92,f,Math.abs(f-50)>.04?'#dc2626':'#16a34a',49.8,50.2,'Hz',4); G.texte(c,f.toFixed(2)+' Hz',410,300,Math.abs(f-50)>.04?'#fca5a5':(nuit?'#bbf7d0':'#166534'),22);
 G.texte(c,'49,8',338,250,'#94a3b8',11); G.texte(c,'50,2',482,250,'#94a3b8',11);
 if(q>0&&q<.5) G.pastille(c,'19 h : la consommation BONDIT',410,40,CN3.gaz,13); if(q>=.5&&q<1) G.pastille(c,'dispatching : barrages ouverts, effacements',410,40,CN3.hyd,13);
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'production = consommation, à chaque instant',410,40,'#0f172a',13,'#fef9c3'); G.pastille(c,'trop d’écart sans correction : BLACKOUT',410,74,'#dc2626',13); c.globalAlpha=1; } }
creerAnim('equilibre','cvEquilibre','capEquilibre','ptsEquilibre',[
 {dur:4400,caption:'STRUCTURE — À gauche, les centrales qui PRODUISENT. À droite, la ville qui CONSOMME. Au centre, le cadran de la FRÉQUENCE : tant que production = consommation, l’aiguille reste clouée sur 50 Hz. C’est la balance du réseau.',draw(c,p,W,H,t){ sceneEq(c,W,H,t,0,0); }},
 {dur:8000,caption:'ACTION — 19 h : toute la France allume fours et plaques. La consommation BONDIT, la production n’a pas suivi… l’aiguille GLISSE : 49,92 Hz ! Le dispatching réagit en secondes : vannes des barrages ouvertes, effacements déclenchés… l’aiguille remonte à 50.',draw(c,p,W,H,t){ sceneEq(c,W,H,t,Math.max(.01,p),0); }},
 {dur:7000,caption:'PROPRIÉTÉ — L’électricité du réseau ne s’entrepose pas dans un coin : ce qui est consommé DOIT être produit au même instant. La fréquence est l’alarme instantanée du déséquilibre — et si elle s’écarte trop sans correction, les protections décrochent : c’est le BLACKOUT.',draw(c,p,W,H,t){ sceneEq(c,W,H,t,0,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : LE MIX DE LA JOURNÉE ====== */
const consoH=h=>52+11*Math.exp(-Math.pow((h-19.5)/2.2,2))+6*Math.exp(-Math.pow((h-12.5)/3,2))-9*Math.exp(-Math.pow((h-4)/3,2));
const solH=h=>h>7&&h<19?16*Math.pow(Math.sin(Math.PI*(h-7)/12),1.4):0, eolH=h=>6+2.5*Math.sin(h/2.6+1), NUC=34;
function sceneMix(c,W,H,t,hmax,prop){ X.fond(c,W,H,'#fefce8','#ffffff'); const x0=70, x1=780, y0=320, sy=3.6, X_=h=>x0+(x1-x0)*h/24, Y_=v=>y0-v*sy;
 c.strokeStyle='#e5e7eb'; c.lineWidth=1; for(let h=0;h<=24;h+=3){ c.beginPath(); c.moveTo(X_(h),y0); c.lineTo(X_(h),40); c.stroke(); G.texte(c,h+' h',X_(h),y0+18,'#64748b',11); }
 const couches=[['nucléaire',CN3.nuc,h=>NUC],['éolien',CN3.eol,h=>eolH(h)],['solaire',CN3.sol,h=>solH(h)],['hydraulique, gaz',CN3.hyd,h=>Math.max(0,consoH(h)-NUC-eolH(h)-solH(h))]];
 const hm=hmax; let base=h=>0;
 couches.forEach(([n,col,fn],i)=>{ if(hm<=0&&i>0) return; const b=base, top=h=>b(h)+fn(h), hh=i===0?24:hm; c.fillStyle=col; c.globalAlpha=.85; c.beginPath(); c.moveTo(X_(0),Y_(b(0))); for(let h=0;h<=hh;h+=.25) c.lineTo(X_(h),Y_(top(h))); for(let h=hh;h>=0;h-=.25) c.lineTo(X_(h),Y_(b(h))); c.closePath(); c.fill(); c.globalAlpha=1; base=top; });
 c.strokeStyle='#0f172a'; c.lineWidth=3; c.beginPath(); for(let h=0;h<=24;h+=.25) h?c.lineTo(X_(h),Y_(consoH(h))):c.moveTo(X_(h),Y_(consoH(h))); c.stroke(); G.texte(c,'consommation',X_(22.5),Y_(consoH(22.5))-12,'#0f172a',12);
 G.texte(c,'nucléaire : le SOCLE',X_(3),Y_(NUC/2)+4,'#fff',13);
 if(hm>0){ c.strokeStyle='rgba(15,23,42,.4)'; c.setLineDash([4,4]); c.beginPath(); c.moveTo(X_(hm),40); c.lineTo(X_(hm),y0); c.stroke(); c.setLineDash([]); G.soleil(c,X_(Math.min(19,Math.max(7,hm))),70-30*Math.sin(Math.PI*clamp((hm-7)/12)),12); }
 if(hm>=12) G.texte(c,'solaire',X_(13),Y_(NUC+eolH(13)+solH(13)/2)+4,'#854d0e',13); if(hm>=20) { G.pastille(c,'pic de 19 h : hydraulique et gaz',X_(17),60,CN3.hyd,12.5); }
 // légende
 [['nucléaire',CN3.nuc],['éolien',CN3.eol],['solaire',CN3.sol],['hydraulique, gaz',CN3.hyd]].forEach(([n,col],i)=>{ c.fillStyle=col; G.boite(c,90+i*130,352,14,14,3); c.fill(); G.texte(c,n,110+i*130,364,'#334155',12,'left'); });
 if(prop>0){ c.globalAlpha=prop; X.carte(c,80,40,330,90,CN3.c,false,14); G.texte(c,'la veille, on prévoit :',245,66,CN3.f,14); G.texte(c,'la MÉTÉO (soleil ? vent ?)',245,90,'#0f172a',13); G.texte(c,'la CONSOMMATION (froid ? match ?)',245,112,'#0f172a',13); c.globalAlpha=1; } }
creerAnim('mix','cvMix','capMix','ptsMix',[
 {dur:4400,caption:'STRUCTURE — Le graphe d’une journée : en bas, le SOCLE nucléaire, stable. Par-dessus viendront le solaire (la bosse de midi), l’éolien (selon le vent)… et les renforts pilotables. La ligne noire : la consommation à suivre, minute par minute.',draw(c,p,W,H,t){ sceneMix(c,W,H,t,0,0); }},
 {dur:8000,caption:'ACTION — Le soleil se lève : la bosse SOLAIRE gonfle jusqu’à midi puis fond au crépuscule. À 19 h, la consommation fait son pic… pile quand le solaire disparaît ! L’HYDRAULIQUE et le gaz bouchent le trou en quelques minutes. Le mix se recompose en continu.',draw(c,p,W,H,t){ sceneMix(c,W,H,t,Math.max(.25,24*p),0); }},
 {dur:7000,caption:'PROPRIÉTÉ — Le pilotage du mix, c’est de l’ANTICIPATION : la prévision MÉTÉO (soleil ? vent ?) et la prévision de CONSOMMATION (match de foot ? vague de froid ?) décident la veille quelles centrales tourneront demain. Plus de renouvelables = plus de prévision, de stockage et d’intelligence.',draw(c,p,W,H,t){ sceneMix(c,W,H,t,24,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : LE SMART GRID ====== */
function maisonPV(c,x,y,actif,t){ c.fillStyle='#fef3c7'; c.fillRect(x-30,y-34,60,34); c.fillStyle='#1e3a8a'; c.beginPath(); c.moveTo(x-36,y-32); c.lineTo(x,y-58); c.lineTo(x+36,y-32); c.fill(); c.strokeStyle='#93c5fd'; c.lineWidth=1; for(let k=1;k<4;k++){ c.beginPath(); c.moveTo(x-36+k*18,y-32-k*0); c.lineTo(x-36+k*9+ (k*9),y-32); c.stroke(); } c.beginPath(); c.moveTo(x-18,y-45); c.lineTo(x+18,y-45); c.stroke();
 if(actif) G.halo(c,x,y-46,30,'rgba(250,204,21,.45)'); c.fillStyle='#7c3aed'; G.boite(c,x+18,y-22,12,14,2); c.fill(); }
function sceneGrid(c,W,H,t,q,prop){ G.ciel(c,W,H); G.soleil(c,90,50,20); c.fillStyle='#bbf7d0'; c.fillRect(0,260,W,120);
 const midi=q>0||prop; const H_=[[100,250],[200,250],[300,250],[540,250],[640,250],[740,250]];
 H_.forEach(([x,y])=>maisonPV(c,x,y,midi,t));
 // batterie de quartier, voitures, dispatching
 c.fillStyle='#16a34a'; G.boite(c,380,300,70,40,6); c.fill(); const ch=midi?.3+.6*lisse(q||1):.3; c.fillStyle='#bbf7d0'; c.fillRect(388,308,54*ch,24); G.texte(c,'batterie',415,356,'#166534',12);
 [[160,330],[600,330]].forEach(([x,y])=>{ c.fillStyle='#ef4444'; G.boite(c,x-24,y-14,48,14,5); c.fill(); c.beginPath(); c.moveTo(x-12,y-14); c.lineTo(x-6,y-24); c.lineTo(x+10,y-24); c.lineTo(x+16,y-14); c.fill(); c.fillStyle='#111827'; c.beginPath(); c.arc(x-14,y,5,0,7); c.arc(x+14,y,5,0,7); c.fill(); G.texte(c,'voiture',x,y+22,'#334155',11); });
 c.fillStyle='#1e293b'; G.boite(c,350,110,120,70,10); c.fill(); for(let k=0;k<3;k++){ c.fillStyle=midi&&((k+Math.floor(t*4))%3===0)?'#a78bfa':'#334155'; c.fillRect(362+k*34,124,26,16); } G.texte(c,'DISPATCHING',410,166,'#e9d5ff',11.5);
 if(midi){ H_.forEach(([x,y])=>{ X.flux(c,[[x+24,y-16],[x+24,y-2],[410,290]],t*.4,2,'#facc15',3.5); X.flux(c,[[x+24,y-15],[410,182]],(t*.5)%1,1,CN3.info,3); });
  [[160,316],[600,316]].forEach(([x,y])=>X.flux(c,[[415,300],[x,y]],t*.5,2,'#16a34a',3.5)); }
 if(q>0&&!prop){ const k=Math.min(2,Math.floor(q*3)); [['ACQUÉRIR : les compteurs signalent',CN3.info],['TRAITER : l’algorithme décide',CN3.info],['AGIR : batterie, ballons, voitures','#16a34a']].forEach(([n,col],i)=>{ if(i<=k) G.pastille(c,n,410,30+i*30,col,12); }); }
 if(prop>0){ c.globalAlpha=prop; X.carte(c,180,14,460,76,CN3.info,false,14); G.texte(c,'la chaîne d’INFORMATION pilote la chaîne d’ÉNERGIE',410,44,CN3.info,14); G.texte(c,'enjeu vital : la CYBERSÉCURITÉ',410,72,'#dc2626',13.5); c.globalAlpha=1; } }
creerAnim('smartgrid','cvSmartgrid','capSmartgrid','ptsSmartgrid',[
 {dur:4400,caption:'STRUCTURE — Un quartier moderne : maisons à panneaux solaires, batterie de quartier, voitures en charge, ballons d’eau chaude… et partout des COMPTEURS COMMUNICANTS. Au centre : le dispatching et ses algorithmes. Le réseau a désormais des yeux.',draw(c,p,W,H,t){ sceneGrid(c,W,H,t,0,0); }},
 {dur:8000,caption:'ACTION — Midi, grand soleil : les toits produisent PLUS que le quartier ne consomme. Les compteurs le signalent (ACQUÉRIR), l’algorithme décide (TRAITER) : charger la batterie de quartier, lancer les ballons d’eau chaude, charger les voitures (AGIR). Rien ne se perd.',draw(c,p,W,H,t){ sceneGrid(c,W,H,t,Math.max(.01,p),0); }},
 {dur:7600,caption:'PROPRIÉTÉ — Le smart grid, c’est une chaîne d’INFORMATION qui pilote la chaîne d’ÉNERGIE : capteurs et compteurs ACQUIÈRENT, les algorithmes du dispatching TRAITENT, batteries, effacements et recharges AGISSENT. Tes séquences Objets connectés + Algorithmes… à l’échelle d’un pays. Avec, comme toujours : la cybersécurité en enjeu vital.',draw(c,p,W,H,t){ sceneGrid(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);
