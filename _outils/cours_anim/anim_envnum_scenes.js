/* ---------- éléments propres au cours L'environnement numérique ---------- */
const CN={c:'#4f46e5',f:'#3730a3',dos:'#f59e0b',ok:'#16a34a'};
function dossier(c,x,y,s,col,actif){ c.save(); c.translate(x,y); c.scale(s,s); if(actif){ c.shadowColor=X.rgba(CN.c,.6); c.shadowBlur=16; }
 c.fillStyle=X.rgba(col,.85); G.boite(c,-22,-16,18,8,3); c.fill(); const g=c.createLinearGradient(0,-14,0,16); g.addColorStop(0,'#fcd34d'); g.addColorStop(1,col); c.fillStyle=g; G.boite(c,-22,-12,44,28,4); c.fill(); c.restore(); }
function fichier(c,x,y,s,col='#2563eb',txt){ c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle='rgba(15,23,42,.15)'; G.boite(c,-13,-15,28,36,3); c.fill(); c.fillStyle='#fff'; c.beginPath(); c.moveTo(-14,-18); c.lineTo(6,-18); c.lineTo(14,-10); c.lineTo(14,18); c.lineTo(-14,18); c.closePath(); c.fill(); c.strokeStyle=col; c.lineWidth=2; c.stroke();
 c.fillStyle=col; c.fillRect(-9,-6,16,2.5); c.fillRect(-9,0,18,2.5); c.fillRect(-9,6,12,2.5); if(txt){ c.fillStyle=col; G.boite(c,-14,9,28,9,2); c.fill(); c.font=`900 7px ${POLICE}`; c.fillStyle='#fff'; c.textAlign='center'; c.fillText(txt,0,16); } c.restore(); }

/* ====== ANIM 1 : L'ARBORESCENCE ====== */
const NOEUDS={trav:[270,40,'Travail'],a5:[110,112,'5A'],b5:[270,112,'5B'],c5:[430,112,'5C'],zoe:[170,186,'zoe'],nino:[270,186,'nino'],lina:[370,186,'lina'],tech:[120,260,'techno'],math:[220,260,'maths'],exp:[120,334,'expose.odt']};
const ARCS=[['trav','a5'],['trav','b5'],['trav','c5'],['b5','zoe'],['b5','nino'],['b5','lina'],['zoe','tech'],['zoe','math'],['tech','exp']];
const CHEMIN=['trav','b5','zoe','tech','exp'];
function sceneArbo(c,W,H,t,n,f,prop){ X.fond(c,W,H,'#eef2ff','#ffffff');
 ARCS.forEach(([a,b])=>{ const A=NOEUDS[a],B=NOEUDS[b], on=CHEMIN.indexOf(b)>=0&&CHEMIN.indexOf(b)<n; c.strokeStyle=on?CN.c:'#cbd5e1'; c.lineWidth=on?4:2.5; c.beginPath(); c.moveTo(A[0],A[1]+18); c.lineTo(A[0],(A[1]+B[1])/2+4); c.lineTo(B[0],(A[1]+B[1])/2+4); c.lineTo(B[0],B[1]-20); c.stroke(); });
 Object.entries(NOEUDS).forEach(([k,[x,y,nom]])=>{ const on=CHEMIN.indexOf(k)>=0&&CHEMIN.indexOf(k)<n;
  if(k==='exp') fichier(c,x-36,y,.85,on?CN.c:'#64748b','ODT'); else dossier(c,x-30,y,.8,on?'#f59e0b':'#fbbf24',on);
  G.texte(c,nom,x-8,y+5,on?CN.f:'#475569',on?14:13,'left'); });
 // étages
 ['racine','classe','élève','matière','fichier'].forEach((e,i)=>G.texte(c,e,14,[40,112,186,260,334][i]+5,'#94a3b8',11.5,'left'));
 if(f>=0){ const k=Math.min(CHEMIN.length-1,Math.floor(f*(CHEMIN.length-.01))), q=f*(CHEMIN.length-1)-Math.min(k,CHEMIN.length-2); }
 // panneau chemin
 X.carte(c,540,40,256,300,CN.c,prop>0,20); G.texte(c,'LE CHEMIN',668,72,CN.f,15);
 CHEMIN.slice(0,n).forEach((k,i)=>{ const y=104+i*46; c.fillStyle=i===n-1?X.rgba(CN.c,.14):'#f8fafc'; G.boite(c,560,y-18,216,36,10); c.fill(); X.puce(c,580,y,String(i+1),CN.c,11); G.texte(c,NOEUDS[k][2],600,y+5,CN.f,14,'left'); if(i<n-1) X.fl(c,668,y+18,668,y+28,'#a5b4fc',2,7); });
 if(prop>0){ c.globalAlpha=prop; c.fillStyle='#0f172a'; G.boite(c,40,350,740,24,8); c.fill(); G.texte(c,'Travail ▸ 5B ▸ zoe ▸ techno ▸ expose.odt',410,367,'#a5b4fc',13.5); c.globalAlpha=1; } }
creerAnim('arbo','cvArbo','capArbo','ptsArbo',[
 {dur:3600,caption:'STRUCTURE — Sur le serveur, les dossiers s’emboîtent comme des poupées russes : la racine « Travail », puis un dossier par classe, puis un dossier par élève : c’est l’ARBORESCENCE.',
  draw(c,p,W,H,t){ sceneArbo(c,W,H,t,0,-1,0); }},
 {dur:5600,caption:'ACTION — L’exposé de Zoé descend l’arbre : Travail → 5B → zoe → techno. À chaque étage, on choisit UNE branche : impossible de se perdre.',
  draw(c,p,W,H,t){ sceneArbo(c,W,H,t,Math.min(5,1+Math.floor(p*5)),p,0); }},
 {dur:5200,caption:'PROPRIÉTÉ — L’adresse complète du fichier s’appelle son CHEMIN : Travail ▸ 5B ▸ zoe ▸ techno ▸ expose.odt. Qui connaît le chemin retrouve le fichier en 3 secondes — sur n’importe quel poste.',
  draw(c,p,W,H,t){ sceneArbo(c,W,H,t,5,-1,lisse(sous(p,0,.4))); }},
]);

/* ====== ANIM 2 : LE VOYAGE DU FICHIER ====== */
function poste(c,x,y,nom,actif,doc){ c.fillStyle='#334155'; c.fillRect(x-4,y+22,8,10); G.boite(c,x-18,y+30,36,5,2); c.fill();
 c.fillStyle=actif?'#1e293b':'#475569'; G.boite(c,x-30,y-14,60,40,5); c.fill(); c.fillStyle=actif?'#c7d2fe':'#94a3b8'; G.boite(c,x-26,y-10,52,32,3); c.fill(); if(doc) fichier(c,x,y+6,.62,CN.c);
 G.texte(c,nom,x,y+52,actif?CN.f:'#64748b',12); }
function serveur(c,x,y,dossierZoe){ c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=14; c.shadowOffsetY=4; c.fillStyle='#1e293b'; G.boite(c,x-46,y-40,92,88,10); c.fill(); c.restore();
 for(let k=0;k<4;k++){ c.fillStyle='#334155'; G.boite(c,x-38,y-32+k*20,76,15,3); c.fill(); c.fillStyle=k%2?'#4ade80':'#60a5fa'; c.beginPath(); c.arc(x+28,y-24.5+k*20,2.6,0,7); c.fill(); }
 G.texte(c,'SERVEUR',x,y+68,'#0f172a',13); if(dossierZoe){ dossier(c,x+74,y,.8,'#f59e0b',true); G.texte(c,'zoe',x+74,y+26,CN.f,12); if(dossierZoe>1) fichier(c,x+80,y-4,.45,CN.c); } }
function switchR(c,x,y){ c.fillStyle='#0f172a'; G.boite(c,x-44,y-12,88,24,6); c.fill(); for(let k=0;k<6;k++){ c.fillStyle='#22c55e'; c.fillRect(x-34+k*12,y-3,7,6); } G.texte(c,'switch',x,y+30,'#334155',12); }
const RES={p12:[150,210],cdi:[670,210],sw:[410,288],srv:[410,92]};
function sceneVoyage(c,W,H,t,phase,q){ X.fond(c,W,H,'#f5f3ff','#ffffff');
 X.carte(c,40,140,240,140,'#cbd5e1',false,18,'rgba(255,255,255,.9)'); G.pastille(c,'SALLE INFO · lundi',160,140,CN.c,12);
 X.carte(c,540,140,240,140,'#cbd5e1',false,18,'rgba(255,255,255,.9)'); G.pastille(c,'CDI · mardi',660,140,CN.c,12);
 const L1=[[150,245],[150,288],[366,288]], L2=[[670,245],[670,288],[454,288]], L3=[[410,276],[410,140]];
 [L1,L2,L3].forEach(L=>{ X.trace(c,L,'#94a3b8',4); });
 poste(c,90,200,'poste 11',false); poste(c,150,200,'poste 12',phase===1||phase===3,phase===1&&q<.15); poste(c,214,200,'poste 13',false);
 poste(c,630,200,'poste 2',false); poste(c,690,200,'poste 3',phase===2||phase===3,phase===2&&q>.9);
 switchR(c,410,288); serveur(c,410,92,phase===0?0:(phase===1&&q<.85?1:2));
 if(phase===1&&q>.1&&q<.9){ const pos=X.le_long([[150,206],[150,288],[410,288],[410,92]],sous(q,.1,.9)); G.halo(c,pos[0],pos[1],30,X.rgba(CN.c,.35)); fichier(c,pos[0],pos[1],.75,CN.c); G.pastille(c,'Enregistrer',150,104,CN.c,13); }
 if(phase===2&&q>.1&&q<.9){ const pos=X.le_long([[410,92],[410,288],[690,288],[690,206]],sous(q,.1,.9)); G.halo(c,pos[0],pos[1],30,X.rgba(CN.c,.35)); fichier(c,pos[0],pos[1],.75,CN.c); G.pastille(c,'Ouvrir',690,104,CN.c,13); }
 if(phase===3){ const a=lisse(sous(q,0,.4)); c.globalAlpha=a; X.verdict(c,520,92,true,14); G.texte(c,'sur le serveur : partout',542,97,CN.ok,14,'left'); G.texte(c,'+ sauvegardé chaque nuit',542,117,'#475569',12.5,'left');
  X.verdict(c,90,330,false,13); G.texte(c,'sur le bureau du poste 12 : invisible au CDI',110,335,'#dc2626',13.5,'left'); c.globalAlpha=1; } }
creerAnim('voyage','cvVoyage','capVoyage','ptsVoyage',[
 {dur:3600,caption:'STRUCTURE — Le réseau du collège : des postes partout (salle info, CDI…), reliés par le switch au SERVEUR, l’ordinateur central toujours allumé.',
  draw(c,p,W,H,t){ sceneVoyage(c,W,H,t,0,0); }},
 {dur:5000,caption:'ACTION 1/2 — Lundi, salle info, poste 12 : Zoé clique « Enregistrer » DANS SON DOSSIER RÉSEAU. Le fichier file par le câble, passe le switch… et se range sur le serveur.',
  draw(c,p,W,H,t){ sceneVoyage(c,W,H,t,1,p); }},
 {dur:5000,caption:'ACTION 2/2 — Mardi, CDI, poste 3 : Zoé ouvre sa session. Son dossier apparaît, elle double-clique… le serveur renvoie le fichier. Même exposé, autre poste !',
  draw(c,p,W,H,t){ sceneVoyage(c,W,H,t,2,p); }},
 {dur:5200,caption:'PROPRIÉTÉ — Enregistré sur le SERVEUR, ton fichier te suit sur n’importe quel poste du collège (et il est sauvegardé chaque nuit). Laissé sur le bureau du poste 12… il y serait resté, invisible depuis le CDI !',
  draw(c,p,W,H,t){ sceneVoyage(c,W,H,t,3,p); }},
]);

/* ====== ANIM 3 : KO, MO, GO ====== */
const FIC=[['exposé (texte)',50,'50 Ko','#2563eb'],['photo',4000,'4 Mo','#db2777'],['chanson',8000,'8 Mo','#7c3aed'],['film HD',4000000,'4 Go','#ea580c']];
function sceneOctets(c,W,H,t,n,echelle,prop){ X.fond(c,W,H,'#fff7ed','#ffffff'); const x0=170, L=560;
 G.texte(c,'échelle : 0 → '+(echelle>=1000?(Math.round(echelle/1000))+' Mo':Math.round(echelle)+' Ko'),x0+L,32,'#64748b',12.5,'right');
 c.strokeStyle='#e2e8f0'; c.lineWidth=1; for(let k=0;k<=4;k++){ c.beginPath(); c.moveTo(x0+k*L/4,44); c.lineTo(x0+k*L/4,300); c.stroke(); }
 FIC.slice(0,n).forEach(([nom,ko,txt,col],i)=>{ const y=60+i*60, w=L*ko/echelle, deb=w>L;
  G.texte(c,nom,x0-14,y+24,'#334155',14,'right'); const g=c.createLinearGradient(x0,0,x0+Math.min(w,L),0); g.addColorStop(0,X.rgba(col,.7)); g.addColorStop(1,col); c.fillStyle=g; G.boite(c,x0,y+6,Math.max(4,Math.min(w,L+30)),30,8); c.fill();
  if(deb){ X.fl(c,x0+L+30,y+21,x0+L+70,y+21,col,4,12); G.texte(c,txt+' : hors échelle !',x0+L+40,y+56,col,13,'right'); } else G.texte(c,txt,x0+Math.max(4,w)+10,y+27,col,15,'left'); });
 if(prop>0){ c.globalAlpha=prop; const yk=320; c.fillStyle='#0f172a'; G.boite(c,40,yk-6,90,44,8); c.fill(); c.fillStyle='#94a3b8'; c.fillRect(130,yk+6,22,20); G.texte(c,'32 Go',85,yk+21,'#fff',14);
  G.texte(c,'= 32 000 Mo',170,yk+21,'#0f172a',14,'left'); G.pastille(c,'÷ 4 Mo → 8 000 photos',420,yk+16,'#db2777',13); G.pastille(c,'÷ 4 Go → 8 films',650,yk+16,'#ea580c',13); c.globalAlpha=1; } }
creerAnim('octets','cvOctets','capOctets','ptsOctets',[
 {dur:3400,caption:'STRUCTURE — Chaque fichier « pèse » un certain nombre d’octets. Petit poids : le texte (des Ko, kilo-octets). Regarde son échelle : minuscule !',
  draw(c,p,W,H,t){ sceneOctets(c,W,H,t,1,100*(1+0*p),0); }},
 {dur:6400,caption:'ACTION — La photo pèse des Mo (méga-octets) : 80 fois l’exposé ! La chanson, le double. Et le film HD explose l’échelle : des Go (giga-octets), MILLE fois la photo.',
  draw(c,p,W,H,t){ const e=100*Math.pow(100,lisse(sous(p,0,.5))); sceneOctets(c,W,H,t,p<.15?1:(p<.55?3:4),e,0); }},
 {dur:5600,caption:'PROPRIÉTÉ — Texte = Ko, photo/musique = Mo, vidéo = Go : connaître les ordres de grandeur permet de prévoir : une clé de 32 Go emporte 8 000 photos de 4 Mo (32 000 ÷ 4)… mais seulement 8 films !',
  draw(c,p,W,H,t){ sceneOctets(c,W,H,t,4,10000,lisse(sous(p,0,.4))); }},
]);
