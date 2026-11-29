/* ---------- éléments propres au cours Intelligence artificielle & données ---------- */
const CIA={c:'#7c3aed',f:'#5b21b6',ok:'#16a34a',ko:'#dc2626'};
function chat(c,x,y,s,col='#f97316',dos=false){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=col; c.beginPath(); c.moveTo(-16,-8); c.lineTo(-20,-30); c.lineTo(-4,-16); c.moveTo(16,-8); c.lineTo(20,-30); c.lineTo(4,-16); c.fill(); c.beginPath(); c.arc(0,0,18,0,7); c.fill();
 if(!dos){ c.fillStyle='#fef9c3'; c.beginPath(); c.ellipse(-7,-3,3.5,4.5,0,0,7); c.ellipse(7,-3,3.5,4.5,0,0,7); c.fill(); c.fillStyle='#111827'; c.beginPath(); c.ellipse(-7,-3,1.4,3.5,0,0,7); c.ellipse(7,-3,1.4,3.5,0,0,7); c.fill(); c.fillStyle='#fda4af'; c.beginPath(); c.moveTo(-3,5); c.lineTo(3,5); c.lineTo(0,8); c.fill(); c.strokeStyle=col==='#111827'?'#e5e7eb':'#78350f'; c.lineWidth=1; c.beginPath(); c.moveTo(-6,8); c.lineTo(-20,6); c.moveTo(-6,10); c.lineTo(-20,12); c.moveTo(6,8); c.lineTo(20,6); c.moveTo(6,10); c.lineTo(20,12); c.stroke(); }
 c.restore(); }
function chien(c,x,y,s,col='#a16207',pointu=false){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=X.rgba(col,.85);
 if(pointu){ c.beginPath(); c.moveTo(-14,-10); c.lineTo(-18,-34); c.lineTo(-2,-16); c.moveTo(14,-10); c.lineTo(18,-34); c.lineTo(2,-16); c.fill(); } else { c.beginPath(); c.ellipse(-18,-2,7,15,.3,0,7); c.ellipse(18,-2,7,15,-.3,0,7); c.fill(); }
 c.fillStyle=col; c.beginPath(); c.arc(0,-2,17,0,7); c.fill(); c.fillStyle='#fde68a'; c.beginPath(); c.ellipse(0,8,10,8,0,0,7); c.fill(); c.fillStyle='#111827'; c.beginPath(); c.arc(-6,-6,2.5,0,7); c.arc(6,-6,2.5,0,7); c.fill(); c.beginPath(); c.ellipse(0,4,4,3,0,0,7); c.fill(); c.restore(); }
function photo(c,x,y,dessin,cadre='#e2e8f0',sombre=false){ c.save(); c.shadowColor='rgba(15,23,42,.15)'; c.shadowBlur=8; c.fillStyle=sombre?'#334155':'#fff'; G.boite(c,x-30,y-30,60,60,8); c.fill(); c.restore(); c.strokeStyle=cadre; c.lineWidth=2; G.boite(c,x-30,y-30,60,60,8); c.stroke(); dessin(); }

/* ====== ANIM 1 : RÈGLES OU EXEMPLES ? ====== */
function sceneRegles(c,W,H,t,q,prop){ X.fond(c,W,H,'#faf5ff','#ffffff');
 X.carte(c,20,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'1. ÉCRIRE LES RÈGLES',210,30,'#475569',12.5);
 X.carte(c,420,30,380,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'2. MONTRER DES EXEMPLES',610,30,CIA.c,12.5);
 const R=['SI oreilles pointues ALORS chat','SAUF SI museau long…','SAUF SI vu de dos…','SAUF SI photo sombre…'], nr=1+Math.floor(clamp(q)*3.99);
 R.slice(0,nr).forEach((r,i)=>{ c.fillStyle=i?'#fef2f2':'#f1f5f9'; G.boite(c,40,64+i*34,340,28,8); c.fill(); G.texte(c,r,52,83+i*34,i?CIA.ko:'#0f172a',12.5,'left'); });
 const cas=[[()=>chien(c,90,250,1,'#a16207',true),'chien oreilles pointues'],[()=>chat(c,210,250,1,'#f97316',true),'chat de dos'],[()=>chat(c,330,250,1,'#111827'),'photo sombre']];
 cas.forEach(([d,n],i)=>{ if(q>(i+.2)/3.2){ photo(c,90+i*120,250,d,'#fca5a5',i===2); X.verdict(c,90+i*120+26,224,false,10); G.texte(c,n,90+i*120,300,CIA.ko,10.5); } });
 // exemples étiquetés
 for(let k=0;k<12;k++){ const x=470+(k%4)*58, y=90+Math.floor(k/4)*58, ch=k%3!==1; c.fillStyle='#fff'; G.boite(c,x-24,y-24,48,48,6); c.fill(); c.strokeStyle=ch?'#fed7aa':'#fde68a'; c.lineWidth=1.5; c.stroke(); if(ch) chat(c,x,y+2,.75,['#f97316','#111827','#e5e7eb','#a8a29e'][k%4]); else chien(c,x,y+2,.75,['#a16207','#78350f','#e5e7eb'][k%3],k%2===0);
  c.fillStyle=ch?CIA.c:'#0d9488'; G.boite(c,x-16,y+16,32,11,3); c.fill(); G.texte(c,ch?'chat':'chien',x,y+25,'#fff',8.5); }
 X.jauge(c,460,300,300,14,q>0?.5+.45*lisse(q):(prop?.95:.5),CIA.c,'le modèle s’ajuste tout seul',q>0||prop?Math.round(50+45*(q>0?lisse(q):1))+' %':'');
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='rgba(255,255,255,.94)'; G.boite(c,40,200,340,140,14); c.fill(); X.lignes(c,['l’IA DÉCOUVRE les règles','cachées dans les données'],210,240,CIA.f,15,24); G.pastille(c,'tout dépend des exemples !',210,310,CIA.ko,13); c.globalAlpha=1; } }
creerAnim('regles','cvRegles','capRegles','ptsRegles',[
 {dur:4400,caption:'STRUCTURE — Mission : trier des photos de chats et de chiens. Méthode 1 : un humain ÉCRIT LES RÈGLES : « si oreilles pointues alors chat »… Méthode 2 : on montre des milliers d’EXEMPLES étiquetés.',draw(c,p,W,H,t){ sceneRegles(c,W,H,t,0,0); }},
 {dur:8000,caption:'ACTION — Les règles écrites CRAQUENT : chien aux oreilles pointues, chat vu de dos, photo sombre… Chaque exception demande une règle de plus, puis une exception à l’exception. Pendant ce temps, le modèle nourri d’exemples s’ajuste tout seul.',draw(c,p,W,H,t){ sceneRegles(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6400,caption:'PROPRIÉTÉ — Une IA par apprentissage n’est PAS programmée avec des règles : elle DÉCOUVRE les règles toute seule, cachées dans les données. Sa force ET sa faiblesse : tout dépend des exemples qu’on lui a montrés.',draw(c,p,W,H,t){ sceneRegles(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 2 : L'ENTRAÎNEMENT ====== */
const precis=f=>50+42*(1-Math.exp(-f*3.2))/(1-Math.exp(-3.2));
function sceneEntr(c,W,H,t,q,prop){ X.fond(c,W,H,'#faf5ff','#ffffff');
 // boucle d'apprentissage
 const B=[['EXEMPLE',90,90],['le modèle DEVINE',290,90],['COMPARE à l’étiquette',290,210],['S’AJUSTE un peu',90,210]], k=q>0?Math.floor((t*1.2)%4):-1;
 B.forEach(([n,x,y],i)=>{ X.carte(c,x-80,y-28,160,56,CIA.c,k===i,14); G.texte(c,n,x,y+5,CIA.f,13); });
 X.fl(c,174,90,206,90,CIA.c,2.6); X.fl(c,290,122,290,178,CIA.c,2.6); X.fl(c,206,210,174,210,CIA.c,2.6); X.fl(c,90,178,90,122,CIA.c,2.6);
 if(q>0&&k>=1){ G.pastille(c,k===1?'« chien ? »':(k===2?'non : « chat ! »':'erreur → réglage'),190,150,k===2?CIA.ko:'#0f172a',12); }
 // courbe de précision
 const x0=430, x1=790, y0=320, y1=60, Y_=v=>y0-(v-50)/50*(y0-y1); c.strokeStyle='#e5e7eb'; c.lineWidth=1; [50,60,70,80,90,100].forEach(v=>{ c.beginPath(); c.moveTo(x0,Y_(v)); c.lineTo(x1,Y_(v)); c.stroke(); G.texte(c,v+' %',x0-8,Y_(v)+4,'#94a3b8',11,'right'); });
 G.texte(c,'précision',x0,48,'#334155',13,'left'); G.texte(c,'exemples vus →',x1,y0+20,'#64748b',11.5,'right');
 const f=prop?1:clamp(q); c.strokeStyle=CIA.c; c.lineWidth=3.5; c.beginPath(); for(let u=0;u<=f;u+=.01){ const v=precis(u)+(u<1?1.5*Math.sin(u*80)*(1-u):0); const X__=x0+(x1-x0)*u; u?c.lineTo(X__,Y_(v)):c.moveTo(X__,Y_(v)); } c.stroke();
 const vf=precis(f); c.fillStyle=CIA.c; c.beginPath(); c.arc(x0+(x1-x0)*f,Y_(vf),6,0,7); c.fill(); G.pastille(c,Math.round(vf)+' %',x0+(x1-x0)*f-30,Y_(vf)-24,CIA.c,13);
 c.strokeStyle='#dc2626'; c.setLineDash([5,4]); c.lineWidth=1.5; c.beginPath(); c.moveTo(x0,Y_(100)); c.lineTo(x1,Y_(100)); c.stroke(); c.setLineDash([]);
 if(q<=0&&!prop) G.pastille(c,'départ : 50 %, pile ou face',190,300,'#475569',13);
 if(prop>0){ c.globalAlpha=prop; G.pastille(c,'92 % sur des exemples JAMAIS VUS',190,290,CIA.ok,13); G.pastille(c,'jamais 100 % : une IA peut TOUJOURS se tromper',410,350,CIA.ko,13); c.globalAlpha=1; } }
creerAnim('entrainement','cvEntrainement','capEntrainement','ptsEntrainement',[
 {dur:4400,caption:'STRUCTURE — Le modèle démarre IGNORANT : ses millions de réglages internes sont au hasard. Sa précision de départ : 50 %, autant que pile ou face. On lui présente le premier exemple étiqueté…',draw(c,p,W,H,t){ sceneEntr(c,W,H,t,0,0); }},
 {dur:8400,caption:'ACTION — La boucle tourne : le modèle DEVINE (« chien ? »), on compare à l’étiquette (« chat ! »), erreur → il S’AJUSTE un tout petit peu. Exemple suivant. Des milliers de fois. La précision grimpe : 60… 75… 90 %.',draw(c,p,W,H,t){ sceneEntr(c,W,H,t,Math.max(.01,p),0); }},
 {dur:6800,caption:'PROPRIÉTÉ — Après l’entraînement : 92 % de précision, mesurée sur des exemples JAMAIS VUS. Plus les exemples sont nombreux et variés, meilleure est la précision… mais elle n’atteint jamais 100 % : une IA peut TOUJOURS se tromper.',draw(c,p,W,H,t){ sceneEntr(c,W,H,t,1,lisse(sous(p,0,.35))); }},
]);

/* ====== ANIM 3 : LE BIAIS ====== */
function sceneBiais(c,W,H,t,etape,q){ X.fond(c,W,H,'#faf5ff','#ffffff');
 X.carte(c,20,30,360,320,'#e2e8f0',false,18,'rgba(255,255,255,.92)'); G.pastille(c,'DONNÉES D’ENTRAÎNEMENT',200,30,CIA.c,12.5);
 const varie=etape===2, cols=varie?['#f97316','#111827','#f8fafc','#a8a29e','#f97316','#111827','#e5e7eb','#78350f','#fdba74','#334155','#f97316','#d6d3d1']:Array(12).fill('#f97316');
 for(let k=0;k<12;k++){ const x=80+(k%4)*80, y=90+Math.floor(k/4)*80; c.fillStyle='#fff'; G.boite(c,x-30,y-30,60,60,8); c.fill(); c.strokeStyle='#fed7aa'; c.lineWidth=1.5; c.stroke(); chat(c,x,y+4,.95,cols[k],varie&&k===5); }
 if(!varie) G.pastille(c,'que des chats ROUX…',200,340,'#ea580c',12.5); else G.pastille(c,'noirs, blancs, tigrés, de dos…',200,340,CIA.ok,12.5);
 // test
 X.carte(c,420,30,380,320,CIA.c,false,18); G.pastille(c,'LE TEST',610,30,CIA.c,12.5); G.pastille(c,'précision annoncée : 98 %',610,70,'#475569',12.5);
 if(etape===0){ photo(c,610,190,()=>chat(c,610,194,1.3,'#f97316')); G.pastille(c,'CHAT',610,262,CIA.ok,15); X.verdict(c,650,160,true,12); }
 else { const a=lisse(sous(q,0,.3)); c.globalAlpha=a; photo(c,610,190,()=>chat(c,610,194,1.3,'#111827')); if(etape===1&&q>.4){ G.pastille(c,'« CHIEN, à 81 % »',610,262,CIA.ko,15); X.verdict(c,650,160,false,12); G.pastille(c,'BIAIS : données non représentatives',610,310,CIA.ko,12.5); }
  if(etape===2&&q>.4){ G.pastille(c,'CHAT',610,262,CIA.ok,15); X.verdict(c,650,160,true,12); G.pastille(c,'une IA vaut ce que valent ses données',610,310,CIA.f,12.5); } c.globalAlpha=1; } }
creerAnim('biais','cvBiais','capBiais','ptsBiais',[
 {dur:4400,caption:'STRUCTURE — Une IA « reconnaisseuse de chats » a été entraînée… uniquement avec des chats ROUX. Précision annoncée : 98 % ! Le centre est fier. Mais regarde bien les données d’entraînement…',draw(c,p,W,H,t){ sceneBiais(c,W,H,t,0,p); }},
 {dur:6400,caption:'ACTION — Un chat NOIR se présente : « euh… CHIEN, à 81 % ». Catastrophe ! Le modèle n’a jamais vu de chat noir : pour lui, chat = roux. Les données n’étaient PAS REPRÉSENTATIVES : c’est un BIAIS.',draw(c,p,W,H,t){ sceneBiais(c,W,H,t,1,p); }},
 {dur:6800,caption:'PROPRIÉTÉ — La parade : COMPLÉTER et VARIER les données — chats noirs, blancs, tigrés, de face, de dos… Le modèle réentraîné reconnaît enfin tout le monde. Un BIAIS = des données non représentatives : une IA vaut ce que valent ses données.',draw(c,p,W,H,t){ sceneBiais(c,W,H,t,2,p); }},
]);
