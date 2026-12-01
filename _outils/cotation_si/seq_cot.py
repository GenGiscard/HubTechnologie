# Séquence SI lycée — Cotation géométrique (ISO 1101), d'après la playlist de Hey m'sieur !
from gen import fr, vec, cadre, note, fbloc, etapes, svg

# ---------- aides HTML ----------
_P = {'rect': 'M4 12H20', 'plan': 'M4 17L9 7H20L15 17Z', 'circ': 'M19 12A7 7 0 1 1 5 12A7 7 0 1 1 19 12Z',
      'cyl': 'M17.5 12A5.5 5.5 0 1 1 6.5 12A5.5 5.5 0 1 1 17.5 12ZM4 20L11 4M13 20L20 4', 'para': 'M6 19L11 5M13 19L18 5',
      'perp': 'M12 5V19M4 19H20', 'incl': 'M4 19H20M4 19L18 6', 'loc': 'M17.5 12A5.5 5.5 0 1 1 6.5 12A5.5 5.5 0 1 1 17.5 12ZM12 2.5V21.5M2.5 12H21.5',
      'coax': 'M15.6 12A3.6 3.6 0 1 1 8.4 12A3.6 3.6 0 1 1 15.6 12ZM20.5 12A8.5 8.5 0 1 1 3.5 12A8.5 8.5 0 1 1 20.5 12Z', 'sym': 'M4 12H20M7 7.5H17M7 16.5H17'}
NOM = {'rect': 'rectitude', 'plan': 'planéité', 'circ': 'circularité', 'cyl': 'cylindricité', 'para': 'parallélisme', 'perp': 'perpendicularité', 'incl': 'inclinaison', 'loc': 'localisation', 'coax': 'coaxialité', 'sym': 'symétrie'}
def sy(t):
    return f'<svg class="symh" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="{NOM[t]}"><path d="{_P[t]}"/></svg>'
def cdr(t, *cases):
    return '<span class="cadreh"><span>' + sy(t) + '</span>' + ''.join(f'<span>{c}</span>' for c in cases) + '</span>'

V = {
 'cours': ('f1sgNZOa_aA', 'La cotation géométrique (cours)', '8:09'),
 'compl': ('RlBJhwfansc', 'La cotation géométrique (complément de cours)', '11:33'),
 'rect': ('DWrjjDwhIrc', 'La rectitude', '5:50'), 'circ': ('TELdMtlPxl8', 'La circularité', '2:55'),
 'plan': ('efR-qQyvd3o', 'La planéité', '2:05'), 'cyl': ('BSBYDjygigo', 'La cylindricité', '1:50'),
 'incl': ('k8L4-B-IZRA', 'L’inclinaison', '5:02'), 'para': ('U-OtMJwO_-Q', 'Le parallélisme', '5:13'),
 'perp': ('lyai-vmuYdI', 'La perpendicularité', '4:55'), 'coax': ('PZnffCRm65g', 'La coaxialité', '4:49'),
 'sym': ('YTJxesjkp0E', 'La symétrie', '5:20'), 'loc': ('1u8utpTjdDA', 'La localisation', '4:50'),
}
def yt(k):
    i, t, d = V[k]
    return (f'<div><div class="yt"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{i}?rel=0" title="{t}" '
            f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            f'<p class="ytl">Vidéo · {t} ({d}) — Hey m’sieur ! · <a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener">ouvrir sur YouTube</a></p></div>')
def ytg(*ks): return '<div class="ytg">' + ''.join(yt(k) for k in ks) + '</div>'
def lien(k):
    i, t, d = V[k]
    return f'<a href="https://www.youtube.com/watch?v={i}" target="_blank" rel="noopener">vidéo « {t} »</a>'

# ---------- animations du cours ----------
A_DEF = r'''{W:960,H:540,phases:[
 {t:"Sur le dessin, la pièce est parfaite : faces planes, parallèles, trou bien placé.",d:4},
 {t:"La pièce fabriquée ne l’est jamais. Défaut de FORME : la face n’est pas plane (exagéré).",d:4.5},
 {t:"Défaut d’ORIENTATION : la face supérieure penche par rapport à la face d’appui.",d:4.5},
 {t:"Défaut de POSITION : le trou est décalé par rapport à sa place théorique.",d:4.5},
 {t:"Une cote ± ne limite pas ces défauts : on ajoute une cotation géométrique.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#ecfeff'); D.grille(c,30);
  const x1=130,x2=560,yb=420,yt=220, e=K.ease(p);
  const top=x=>{ const u=(x-x1)/(x2-x1); let y=yt; if(ph===1) y+=e*14*(Math.sin(u*9)+.5*Math.sin(u*21)); if(ph===2) y+=e*40*(u-.5); return y; };
  c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=14; c.shadowOffsetY=6; c.fillStyle=SYM.lin(c,0,yt,0,yb,[[0,'#f1f5f9'],[1,'#94a3b8']]);
  c.beginPath(); c.moveTo(x1,yb); for(let x=x1;x<=x2;x+=3) c.lineTo(x,top(x)); c.lineTo(x2,yb); c.closePath(); c.fill(); c.restore(); c.strokeStyle='#334155'; c.lineWidth=2.4; c.stroke();
  const hx=345+(ph===3?e*38:0), hy=320+(ph===3?-e*24:0); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(hx,hy,34,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.4; c.stroke();
  c.strokeStyle='#0f172a'; c.lineWidth=1; c.setLineDash([12,4,2,4]); c.beginPath(); c.moveTo(hx-50,hy); c.lineTo(hx+50,hy); c.moveTo(hx,hy-50); c.lineTo(hx,hy+50); c.stroke(); c.setLineDash([]);
  if(ph>0&&ph<4){ c.setLineDash([7,6]); c.strokeStyle='#0891b2'; c.lineWidth=2; c.strokeRect(x1,yt,x2-x1,yb-yt); c.beginPath(); c.arc(345,320,34,0,7); c.stroke(); c.setLineDash([]); D.pastille(c,'pièce dessinée (nominale)',345,yt-30,'#0891b2',{s:13}); }
  c.fillStyle=SYM.lin(c,0,yb,0,yb+30,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(90,yb,520,26); D.t(c,'marbre',350,yb+13,{s:13,c:'#e2e8f0',w:800});
  const fam=[['forme','#0891b2',['rect','plan','circ','cyl']],['orientation','#7c3aed',['para','perp','incl']],['position','#db2777',['loc','coax','sym']]];
  fam.forEach(([n,col,ts],i)=>{ const on=ph===4||ph===i+1, y=110+i*120; c.globalAlpha=on?1:.28; D.carte(c,650,y,280,96,col,{f:'#fff',actif:ph===i+1}); D.t(c,'défaut de '+n,790,y+26,{s:16,c:col,w:900}); ts.forEach((t,j)=>SYM.dessin(c,t,790-ts.length*24+j*48+4,y+44,40,col,2.2)); c.globalAlpha=1; });
 }}'''

A_CADRE = r'''{W:960,H:540,phases:[
 {t:"Le cadre de tolérance relie une exigence à un élément de la pièce.",d:4},
 {t:"Case 1 : le symbole de la caractéristique. Ici, le parallélisme.",d:4},
 {t:"Case 2 : la valeur de la tolérance, en mm : la largeur de la zone.",d:4},
 {t:"Case 3 : la référence, repérée sur la pièce par un triangle noirci.",d:4.5},
 {t:"La flèche désigne l’élément tolérancé : la face supérieure.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#ecfeff');
  SYM.bloc(c,170,250,460,170); c.fillStyle=SYM.lin(c,0,420,0,446,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(130,420,540,22);
  const sur=[null,null,1,2,null][ph]; const surS=ph===1;
  SYM.cadre(c,330,90,'para',['0,05','A'],{h:48,s:22,surl:sur,colSym:surS?'#dc2626':'#0f172a'}); if(surS){ c.strokeStyle='#dc2626'; c.lineWidth=3; c.strokeRect(328,88,52,52); }
  // ligne de repère : du cadre vers la face supérieure, pointe sur la face
  if(ph>=0) SYM.repere(c,[[354,138],[354,190],[470,190],[470,250]],ph===4?'#dc2626':'#0f172a');
  SYM.ref(c,400,420+0.1,'A','haut',ph===3?'#dc2626':'#0f172a');
  const lab=[['symbole','parallélisme'],['valeur','0,05 mm'],['référence','face A'],['élément tolérancé','face supérieure']];
  if(ph>=1){ const [a,b]=lab[ph-1]; D.carte(c,690,180,240,110,'#dc2626',{f:'#fef2f2',actif:true}); D.t(c,a,810,214,{s:15,c:'#991b1b',w:800}); D.t(c,b,810,252,{s:22,c:'#7f1d1d',w:900}); }
  if(ph===4){ c.save(); c.fillStyle='rgba(220,38,38,.25)'; c.fillRect(170,244,460,12); c.restore(); }
 }}'''

A_ELEM = r'''{W:960,H:540,phases:[
 {t:"Flèche sur le contour, décalée de la cote : l’élément tolérancé est la SURFACE (ici une génératrice).",d:5},
 {t:"Flèche dans le prolongement de la ligne de cote : l’élément est l’AXE (ou le plan médian).",d:5},
 {t:"Ø devant la valeur : la zone de tolérance est un cylindre de diamètre 0,02 autour de l’axe.",d:5},
 {t:"Une cote encadrée est une dimension théorique exacte : elle n’a pas de tolérance, elle place la zone.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#ecfeff');
  if(ph<3){ const x1=180,x2=700,y1=230,y2=350,ym=290; c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=SYM.lin(c,0,y1,0,y2,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(x1,y1,x2-x1,y2-y1); c.restore(); c.strokeStyle='#334155'; c.lineWidth=2.4; c.strokeRect(x1,y1,x2-x1,y2-y1);
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([16,5,3,5]); c.beginPath(); c.moveTo(x1-40,ym); c.lineTo(x2+40,ym); c.stroke(); c.setLineDash([]);
   // cote Ø40 verticale à x=300
   c.strokeStyle='#334155'; c.lineWidth=1.4; c.beginPath(); c.moveTo(300,y1-70); c.lineTo(300,y1); c.moveTo(300,y2); c.lineTo(300,y2+40); c.stroke(); D.fl(c,300,y1-30,300,y1,'#334155',1.6,10); D.fl(c,300,y2+30,300,y2,'#334155',1.6,10); D.t(c,'Ø40',272,y1-48,{s:16,c:'#334155',w:800});
   if(ph===0){ SYM.cadre(c,470,100,'rect',['0,02'],{h:44,s:20}); SYM.repere(c,[[492,144],[492,180],[560,180],[560,y1]],'#dc2626'); c.fillStyle='rgba(220,38,38,.3)'; c.fillRect(x1,y1-4,x2-x1,8); D.pastille(c,'élément : génératrice (surface)',560,y2+60,'#dc2626',{s:14}); }
   if(ph>=1){ SYM.cadre(c,330,100,'rect',['Ø0,02'],{h:44,s:20}); SYM.repere(c,[[352,144],[352,150],[300,150],[300,y1-36]],'#dc2626'); c.strokeStyle='#dc2626'; c.lineWidth=3.5; c.beginPath(); c.moveTo(x1,ym); c.lineTo(x2,ym); c.stroke(); D.pastille(c,'élément : axe du cylindre',560,y2+60,'#dc2626',{s:14}); }
   if(ph===2){ c.fillStyle='rgba(8,145,178,.18)'; c.fillRect(x1,ym-10,x2-x1,20); c.strokeStyle='#0891b2'; c.lineWidth=1.6; c.setLineDash([6,5]); c.strokeRect(x1,ym-10,x2-x1,20); c.setLineDash([]); c.beginPath(); c.ellipse(x2,ym,5,10,0,0,7); c.stroke(); D.pastille(c,'zone : cylindre Ø0,02',800,ym,'#0891b2',{s:14}); } }
  else { SYM.bloc(c,150,120,500,320); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(450,250,40,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.4; c.stroke();
   c.strokeStyle='#0f172a'; c.lineWidth=1; c.setLineDash([12,4,2,4]); c.beginPath(); c.moveTo(390,250); c.lineTo(510,250); c.moveTo(450,190); c.lineTo(450,310); c.stroke(); c.setLineDash([]);
   const box=(x,y,s)=>{ c.fillStyle='#fff'; c.fillRect(x-26,y-15,52,30); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(x-26,y-15,52,30); D.t(c,s,x,y+1,{s:17,w:900}); };
   c.strokeStyle='#334155'; c.lineWidth=1.4; D.fl(c,300,470,150,470,'#334155',1.6,10); D.fl(c,300,470,450,470,'#334155',1.6,10); c.beginPath(); c.moveTo(450,310); c.lineTo(450,480); c.stroke(); box(300,470,'60');
   D.fl(c,690,185,690,120,'#334155',1.6,10); D.fl(c,690,185,690,250,'#334155',1.6,10); c.beginPath(); c.moveTo(510,250); c.lineTo(700,250); c.stroke(); box(690,185,'40');
   SYM.cadre(c,560,330,'loc',['Ø0,1','A','B'],{h:40,s:18}); SYM.repere(c,[[580,330],[580,300],[480,280]],'#0f172a');
   D.t(c,'(cotes en mm, schéma réduit)',400,505,{s:13,c:'#64748b',w:700}); D.pastille(c,'cotes encadrées : position théorique exacte',790,440,'#db2777',{s:13});
   c.fillStyle='rgba(219,39,119,.25)'; c.beginPath(); c.arc(450,250,9,0,7); c.fill(); c.strokeStyle='#db2777'; c.lineWidth=1.6; c.stroke(); }
 }}'''

A_FORME = r'''{W:960,H:540,phases:[
 {t:"RECTITUDE : la ligne réelle doit tenir entre deux droites parallèles distantes de t.",d:5},
 {t:"PLANÉITÉ : la surface réelle doit tenir entre deux plans parallèles distants de t.",d:5},
 {t:"CIRCULARITÉ : dans chaque section, le profil tient entre deux cercles concentriques d’écart radial t.",d:5.5},
 {t:"CYLINDRICITÉ : la surface tient entre deux cylindres coaxiaux d’écart radial t. Jamais de référence en forme.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#ecfeff'); const col='#0891b2', k=K.ease(Math.min(1,p*1.6)), w=.6+.4*Math.sin(T*1.6);
  const types=['rect','plan','circ','cyl']; SYM.cadre(c,640,60,types[ph],['0,02'],{h:46,s:20}); D.t(c,['rectitude','planéité','circularité','cylindricité'][ph],760,140,{s:20,c:col,w:900});
  D.carte(c,620,200,300,120,col,{f:'#ecfeff'}); D.t(c,'zone de tolérance',770,228,{s:14,c:'#155e75',w:800}); D.t(c,['2 droites parallèles','2 plans parallèles','2 cercles concentriques','2 cylindres coaxiaux'][ph],770,262,{s:18,c:'#164e63',w:900}); D.t(c,'distantes de t = 0,02 mm',770,294,{s:14,c:'#155e75',w:700});
  D.carte(c,620,340,300,64,'#dc2626',{f:'#fff'}); D.t(c,'aucune référence',770,372,{s:17,c:'#991b1b',w:900});
  if(ph===0){ const pts=SYM.profil(c,80,560,280,16*w,1.3); SYM.bande(c,80,280,560,280,70,col); c.globalAlpha=k; SYM.trace(c,pts,'#dc2626',3); c.globalAlpha=1; D.cote(c,575,245,575,315,'t',col); D.pastille(c,'ligne réelle (exagérée)',320,370,'#dc2626',{s:13}); }
  if(ph===1){ const P=(x,y,z)=>[110+x+z*.55,330-y-z*.4]; const plan=(h,st)=>{ c.beginPath(); [[0,h,0],[400,h,0],[400,h,240],[0,h,240]].forEach((q,i)=>{ const [x,y]=P(...q); i?c.lineTo(x,y):c.moveTo(x,y); }); c.closePath(); c.fillStyle=col+'1f'; c.fill(); c.setLineDash(st); c.strokeStyle=col; c.lineWidth=2; c.stroke(); c.setLineDash([]); };
   plan(-34,[8,6]); c.globalAlpha=k; for(let z=0;z<=240;z+=24){ c.strokeStyle='#dc2626'; c.lineWidth=1.6; c.beginPath(); for(let x=0;x<=400;x+=10){ const y=20*w*Math.sin(x/60+z/50)*Math.cos(z/70); const [X,Y]=P(x,y,z); x?c.lineTo(X,Y):c.moveTo(X,Y); } c.stroke(); } c.globalAlpha=1; plan(34,[8,6]); D.cote(c,P(400,34,0)[0]+18,P(400,34,0)[1],P(400,-34,0)[0]+18,P(400,-34,0)[1],'t',col); }
  if(ph===2){ const O=[320,290]; c.fillStyle=col+'22'; c.beginPath(); c.arc(O[0],O[1],160,0,7); c.arc(O[0],O[1],120,0,7,true); c.fill(); c.setLineDash([8,6]); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.arc(O[0],O[1],160,0,7); c.stroke(); c.beginPath(); c.arc(O[0],O[1],120,0,7); c.stroke(); c.setLineDash([]);
   c.globalAlpha=k; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); for(let a=0;a<=6.3;a+=.04){ const r=140+14*w*(Math.sin(3*a)+.5*Math.sin(5*a+1)); const x=O[0]+r*Math.cos(a), y=O[1]+r*Math.sin(a); a?c.lineTo(x,y):c.moveTo(x,y); } c.closePath(); c.stroke(); c.globalAlpha=1; D.cote(c,O[0]+120,O[1],O[0]+160,O[1],'',col); D.pastille(c,'t',O[0]+140,O[1]-18,col,{s:13}); D.t(c,'une section droite',O[0],O[1]+190,{s:14,c:'#475569',w:800}); }
  if(ph===3){ const x1=100,x2=540,ym=290; const band=(r,st)=>{ c.setLineDash(st); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(x1,ym-r); c.lineTo(x2,ym-r); c.moveTo(x1,ym+r); c.lineTo(x2,ym+r); c.stroke(); c.beginPath(); c.ellipse(x2,ym,r*.3,r,0,0,7); c.stroke(); c.setLineDash([]); };
   c.fillStyle=col+'1a'; c.fillRect(x1,ym-130,x2-x1,260); band(130,[8,6]); band(90,[8,6]); c.globalAlpha=k; const pr=s=>SYM.profil(c,x1,x2,ym+s*110,12*w,s>0?2:4); SYM.trace(c,pr(-1),'#dc2626',3); SYM.trace(c,pr(1),'#dc2626',3); c.globalAlpha=1; D.cote(c,x2+50,ym-130,x2+50,ym-90,'',col); D.pastille(c,'t',x2+70,ym-110,col,{s:13}); }
 }}'''

A_ORIENT = r'''{W:960,H:540,phases:[
 {t:"PARALLÉLISME : la face tolérancée tient entre deux plans parallèles à la référence A, distants de t.",d:5.5},
 {t:"PERPENDICULARITÉ : la face tient entre deux plans perpendiculaires à A, distants de t.",d:5},
 {t:"INCLINAISON : deux plans inclinés de l’angle théorique (cote encadrée) par rapport à A.",d:5.5},
 {t:"La zone ne dépend que de la référence : elle peut monter ou descendre, mais pas tourner.",d:5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f5f3ff'); const col='#7c3aed', k=K.ease(Math.min(1,p*1.6)), w=.6+.4*Math.sin(T*1.5);
  const t=['para','perp','incl','para'][ph]; SYM.cadre(c,650,60,t,['0,05','A'],{h:46,s:20}); D.t(c,['parallélisme','perpendicularité','inclinaison','zone flottante'][ph],780,140,{s:20,c:col,w:900});
  c.fillStyle=SYM.lin(c,0,430,0,456,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(60,430,540,24); D.t(c,'marbre',330,443,{s:12,c:'#e2e8f0',w:800});
  if(ph===0||ph===3){ const dz=ph===3?Math.sin(T*1.4)*26:0; SYM.bloc(c,120,250,420,180); SYM.ref(c,330,430,'A','haut'); SYM.bande(c,120,250+dz,540,250+dz,56,col); c.globalAlpha=k; SYM.trace(c,SYM.profil(c,120,540,250+dz,9*w,2,{pente:14}),'#dc2626',3); c.globalAlpha=1; D.cote(c,560,222+dz,560,278+dz,'t',col); if(ph===3) D.pastille(c,'translation libre de la zone',330,190,col,{s:14}); }
  if(ph===1){ SYM.bloc(c,150,190,240,240); SYM.ref(c,270,430,'A','haut'); const xf=390; SYM.bande(c,xf,190,xf,430,56,col); c.globalAlpha=k; const pts=[]; for(let y=190;y<=430;y+=4){ const u=(y-190)/240; pts.push([xf+10*w*Math.sin(u*8)+12*(u-.5),y]); } SYM.trace(c,pts,'#dc2626',3); c.globalAlpha=1; D.cote(c,xf-28,170,xf+28,170,'t',col); D.pastille(c,'face tolérancée',xf+90,300,'#dc2626',{s:13}); }
  if(ph===2){ c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=SYM.lin(c,0,200,0,430,[[0,'#f1f5f9'],[1,'#94a3b8']]); c.beginPath(); c.moveTo(120,430); c.lineTo(540,430); c.lineTo(540,300); c.lineTo(320,200); c.lineTo(120,200); c.closePath(); c.fill(); c.restore(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke();
   SYM.ref(c,330,430,'A','haut'); SYM.bande(c,320,200,540,300,48,col); c.globalAlpha=k; const pts=[]; for(let i=0;i<=40;i++){ const u=i/40; pts.push([320+220*u+6*w*Math.sin(u*9),200+100*u-8*w*Math.sin(u*7)]); } SYM.trace(c,pts,'#dc2626',3); c.globalAlpha=1;
   c.strokeStyle='#334155'; c.lineWidth=1.4; c.beginPath(); c.arc(540,430,90,Math.PI,Math.PI+.43,false); c.stroke(); c.fillStyle='#fff'; c.fillRect(420,384,54,30); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(420,384,54,30); D.t(c,'24,5°',447,400,{s:15,w:900}); D.pastille(c,'angle théorique exact (encadré)',300,160,col,{s:13}); }
  D.carte(c,620,200,310,110,col,{f:'#f5f3ff'}); D.t(c,'zone : 2 plans',775,230,{s:15,c:'#5b21b6',w:800}); D.t(c,['parallèles à A','perpendiculaires à A','inclinés par rapport à A','orientée par A'][ph],775,264,{s:18,c:'#4c1d95',w:900}); D.t(c,'distants de t = 0,05 mm',775,292,{s:13,c:'#5b21b6',w:700});
 }}'''

A_POS = r'''{W:960,H:540,phases:[
 {t:"COAXIALITÉ : l’axe tolérancé tient dans un cylindre Ø t centré sur l’axe de référence A.",d:5.5},
 {t:"SYMÉTRIE : le plan médian tolérancé tient entre deux plans symétriques par rapport au plan de référence.",d:5.5},
 {t:"LOCALISATION : le centre tient dans un cercle (un cylindre) Ø t, centré sur la position théorique exacte.",d:5.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#fdf2f8'); const col='#db2777', k=K.ease(Math.min(1,p*1.6)), w=Math.sin(T*1.3);
  const t=['coax','sym','loc'][ph]; SYM.cadre(c,650,60,t,[ph===1?'0,1':'Ø0,04',ph===2?'A':'A'].concat(ph===2?['B']:[]),{h:46,s:20}); D.t(c,['coaxialité','symétrie','localisation'][ph],790,140,{s:20,c:col,w:900});
  if(ph===0){ const ym=290; c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=SYM.lin(c,0,170,0,410,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(80,170,240,240); c.fillStyle=SYM.lin(c,0,230,0,350,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(320,230+w*4,260,120); c.restore(); c.strokeStyle='#334155'; c.lineWidth=2.2; c.strokeRect(80,170,240,240); c.strokeRect(320,230+w*4,260,120);
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([14,5,3,5]); c.beginPath(); c.moveTo(50,ym); c.lineTo(620,ym); c.stroke(); c.setLineDash([]); SYM.ref(c,200,410,'A','haut');
   c.fillStyle=col+'26'; c.fillRect(320,ym-16,260,32); c.setLineDash([7,5]); c.strokeStyle=col; c.lineWidth=2; c.strokeRect(320,ym-16,260,32); c.setLineDash([]);
   c.globalAlpha=k; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(320,ym+w*4); c.lineTo(580,ym+w*4+6); c.stroke(); c.globalAlpha=1; D.pastille(c,'axe réel du petit diamètre',450,200,'#dc2626',{s:13}); D.cote(c,600,ym-16,600,ym+16,'',col); D.pastille(c,'Ø t',632,ym,col,{s:13}); }
  if(ph===1){ SYM.bloc(c,90,180,500,240); c.fillStyle='#fdf2f8'; const dx=w*10; c.fillRect(280+dx,180,120,140); c.strokeStyle='#475569'; c.lineWidth=2; c.strokeRect(280+dx,180,120,140);
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([14,5,3,5]); c.beginPath(); c.moveTo(340,140); c.lineTo(340,460); c.stroke(); c.setLineDash([]); D.t(c,'plan médian A (faces extérieures)',340,480,{s:13,c:'#334155',w:800});
   c.fillStyle=col+'26'; c.fillRect(325,150,30,300); c.setLineDash([7,5]); c.strokeStyle=col; c.lineWidth=2; c.beginPath(); c.moveTo(325,150); c.lineTo(325,450); c.moveTo(355,150); c.lineTo(355,450); c.stroke(); c.setLineDash([]);
   c.globalAlpha=k; c.strokeStyle='#dc2626'; c.lineWidth=3; c.beginPath(); c.moveTo(340+dx,170); c.lineTo(340+dx,330); c.stroke(); c.globalAlpha=1; D.pastille(c,'plan médian de la rainure',520,140,'#dc2626',{s:13}); D.cote(c,325,130,355,130,'',col); D.pastille(c,'t',372,112,col,{s:12}); }
  if(ph===2){ SYM.bloc(c,90,150,500,300); const cx=350+w*7, cy=280-w*5; c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(cx,cy,44,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.2; c.stroke();
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([12,4,2,4]); c.beginPath(); c.moveTo(280,280); c.lineTo(420,280); c.moveTo(350,210); c.lineTo(350,350); c.stroke(); c.setLineDash([]);
   c.fillStyle=col+'2e'; c.beginPath(); c.arc(350,280,16,0,7); c.fill(); c.setLineDash([5,4]); c.strokeStyle=col; c.lineWidth=2; c.stroke(); c.setLineDash([]);
   c.globalAlpha=k; c.fillStyle='#dc2626'; c.beginPath(); c.arc(cx,cy,5,0,7); c.fill(); c.globalAlpha=1; SYM.ref(c,340,450,'A','haut'); SYM.ref(c,90,300,'B','droite');
   const box=(x,y,s)=>{ c.fillStyle='#fff'; c.fillRect(x-24,y-14,48,28); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(x-24,y-14,48,28); D.t(c,s,x,y+1,{s:15,w:900}); };
   box(220,128,'40'); box(560,215,'25'); D.pastille(c,'zone Ø t centrée sur la position exacte',350,500,col,{s:13}); }
  D.carte(c,620,200,310,110,col,{f:'#fdf2f8'}); D.t(c,'zone',775,230,{s:15,c:'#9d174d',w:800}); D.t(c,['cylindre Ø t sur l’axe A','2 plans symétriques / A','cylindre Ø t à la position exacte'][ph],775,264,{s:16,c:'#831843',w:900}); D.t(c,'référence(s) obligatoire(s)',775,292,{s:13,c:'#9d174d',w:700});
 }}'''

A_MESURE = r'''{W:960,H:540,phases:[
 {t:"Contrôle : la pièce repose sur le marbre par sa face de référence A.",d:4},
 {t:"On déplace le comparateur le long de la face tolérancée et on relève les écarts.",d:6},
 {t:"Défaut = écart maxi − écart mini. Ici 0,04 mm.",d:4.5},
 {t:"0,04 ≤ 0,05 : la face est conforme à la spécification de parallélisme.",d:4.5}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#ecfeff');
  const L=[.000,.012,.026,.038,.031,.018,.040,.022]; const N=L.length, x1=120,x2=500, ys=260;
  c.fillStyle=SYM.lin(c,0,420,0,450,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(70,420,520,28); D.t(c,'marbre',330,434,{s:12,c:'#e2e8f0',w:800});
  SYM.bloc(c,x1,ys,x2-x1,160); SYM.ref(c,310,420,'A','haut');
  const u=ph===0?0:(ph===1?K.ease(p):1); const xi=x1+20+u*(x2-x1-40); const idx=Math.min(N-1,Math.floor(u*(N-1)+.001)); const val=L[Math.round(u*(N-1))];
  SYM.comparateur(c,xi,120,46,val*10,{tige:ys-120-52-val*400});
  c.fillStyle='#64748b'; c.fillRect(xi-60,40,120,10); D.t(c,'support',xi,30,{s:12,c:'#475569',w:800});
  const gx=620,gy=430,gw=300,gh=220; c.strokeStyle='#94a3b8'; c.lineWidth=1; for(let v=0;v<=.05;v+=.01){ const y=gy-v/.05*gh; c.beginPath(); c.moveTo(gx,y); c.lineTo(gx+gw,y); c.stroke(); D.t(c,v.toFixed(2).replace('.',','),gx-24,y,{s:11,c:'#64748b'}); }
  D.fl(c,gx,gy,gx+gw+20,gy,'#334155',2,10); D.fl(c,gx,gy,gx,gy-gh-26,'#334155',2,10); D.t(c,'écart (mm)',gx+40,gy-gh-36,{s:13,w:800}); D.t(c,'position',gx+gw-10,gy+20,{s:12,c:'#64748b',w:700});
  const nb=ph===0?0:(ph===1?Math.floor(u*(N-1))+1:N); c.fillStyle='#0891b2'; for(let i=0;i<nb;i++){ const x=gx+20+i*(gw-40)/(N-1), y=gy-L[i]/.05*gh; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); }
  if(nb>1){ c.strokeStyle='#0891b2'; c.lineWidth=2; c.beginPath(); for(let i=0;i<nb;i++){ const x=gx+20+i*(gw-40)/(N-1), y=gy-L[i]/.05*gh; i?c.lineTo(x,y):c.moveTo(x,y); } c.stroke(); }
  if(ph>=2){ const ymax=gy-.040/.05*gh, ymin=gy; c.setLineDash([6,5]); c.strokeStyle='#dc2626'; c.lineWidth=1.6; c.beginPath(); c.moveTo(gx,ymax); c.lineTo(gx+gw,ymax); c.stroke(); c.setLineDash([]); D.cote(c,gx+gw+10,ymax,gx+gw+10,ymin,'',' #dc2626'.trim()); D.pastille(c,'0,04',gx+gw-20,(ymax+ymin)/2,'#dc2626',{s:13}); }
  if(ph===3){ c.globalAlpha=K.ease(p); D.carte(c,600,40,330,120,'#16a34a',{f:'#f0fdf4',actif:true}); SYM.cadre(c,640,60,'para',['0,05','A'],{h:36,s:17}); D.t(c,'0,04 ≤ 0,05 : conforme',765,128,{s:18,c:'#166534',w:900}); c.globalAlpha=1; }
 }}'''

# ---------- figures des questions de TP (une phase par question) ----------
T_FIG = r'''{W:960,H:500,phases:[{t:"M1"},{t:"M2"},{t:"M3"},{t:"M4"},{t:"M5"},{t:"M6"},{t:"M7"},{t:"M8"},{t:"M9"},{t:"M10"},{t:"M11"},{t:"M12"},{t:"M13"}],
 draw(c,ph,p,T){ const D=K.D; D.fond(c,'#ffffff','#f8fafc');
  const marbre=(x,y,w)=>{ c.fillStyle=SYM.lin(c,0,y,0,y+26,[[0,'#475569'],[1,'#1e293b']]); c.fillRect(x,y,w,24); };
  const tab=(x,y,titre,val,u='mm')=>{ D.carte(c,x,y,300,46+val.length*30,'#0891b2',{f:'#fff'}); D.t(c,titre,x+150,y+24,{s:14,c:'#155e75',w:900}); val.forEach((v,i)=>{ D.t(c,v[0],x+80,y+56+i*30,{s:14,c:'#475569',w:700}); D.t(c,v[1],x+220,y+56+i*30,{s:15,c:'#0f172a',w:900}); }); };
  const box=(x,y,s)=>{ c.fillStyle='#fff'; c.fillRect(x-24,y-14,48,28); c.strokeStyle='#0f172a'; c.lineWidth=2; c.strokeRect(x-24,y-14,48,28); D.t(c,s,x,y+1,{s:15,w:900}); };
  if(ph===0){ SYM.bloc(c,150,230,420,170); marbre(110,400,500); SYM.cadre(c,300,80,'para',['0,05','A'],{h:46,s:20}); SYM.repere(c,[[323,126],[323,170],[460,170],[460,230]]); SYM.ref(c,360,400,'A','haut'); D.t(c,'Pièce : semelle de guidage',600,470,{s:14,c:'#475569',w:800}); }
  if(ph===1){ const L=['rect','para','circ','loc','plan','perp','coax','cyl','incl','sym']; L.forEach((t,i)=>{ const x=70+(i%5)*175, y=80+Math.floor(i/5)*190; D.carte(c,x,y,150,150,'#94a3b8',{f:'#fff'}); SYM.dessin(c,t,x+35,y+25,80,'#0f172a',2.2); D.pastille(c,String(i+1),x+20,y+20,'#0891b2',{s:13}); }); }
  if(ph===2){ const x1=180,x2=700,y1=210,y2=330; c.fillStyle=SYM.lin(c,0,y1,0,y2,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(x1,y1,x2-x1,y2-y1); c.strokeStyle='#334155'; c.lineWidth=2.2; c.strokeRect(x1,y1,x2-x1,y2-y1);
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([16,5,3,5]); c.beginPath(); c.moveTo(x1-40,270); c.lineTo(x2+40,270); c.stroke(); c.setLineDash([]);
   c.strokeStyle='#334155'; c.lineWidth=1.4; c.beginPath(); c.moveTo(300,y1-60); c.lineTo(300,y1); c.moveTo(300,y2); c.lineTo(300,y2+40); c.stroke(); D.fl(c,300,y1-28,300,y1,'#334155',1.6,10); D.fl(c,300,y2+28,300,y2,'#334155',1.6,10); D.t(c,'Ø30',272,y1-44,{s:16,c:'#334155',w:800});
   SYM.cadre(c,320,80,'rect',['Ø0,03'],{h:44,s:20}); SYM.repere(c,[[342,124],[342,132],[300,132],[300,y1-30]]); D.t(c,'Axe de transmission',440,420,{s:14,c:'#475569',w:800}); }
  if(ph===3){ const y=250; c.fillStyle=SYM.lin(c,0,y,0,y+110,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(80,y,460,110); c.strokeStyle='#334155'; c.lineWidth=2; c.strokeRect(80,y,460,110); marbre(60,y+110,500);
   SYM.comparateur(c,320,110,40,.3,{tige:52}); D.fl(c,240,60,400,60,'#0891b2',2.4,12); D.t(c,'déplacement',320,44,{s:13,c:'#0891b2',w:800}); SYM.cadre(c,90,170,'rect',['0,025'],{h:40,s:18}); SYM.repere(c,[[110,210],[110,230],[160,230],[160,y]]);
   tab(610,60,'relevés le long d’une génératrice',[['point 1','0'],['point 2','+0,010'],['point 3','+0,020'],['point 4','+0,015'],['point 5','0'],['point 6','−0,010'],['point 7','−0,005']]); }
  if(ph===4){ const P=(i,j)=>[150+i*120+j*60,360-j*80]; c.fillStyle=SYM.lin(c,100,140,560,420,[[0,'#f1f5f9'],[1,'#94a3b8']]); c.beginPath(); const a=P(-.4,-.4),b=P(2.4,-.4),cc=P(2.4,2.4),d=P(-.4,2.4); c.moveTo(...a); c.lineTo(...b); c.lineTo(...cc); c.lineTo(...d); c.closePath(); c.fill(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke();
   const V=[['0,00','0,01','0,02'],['−0,01','0,00','0,02'],['0,00','0,01','0,03']]; for(let i=0;i<3;i++) for(let j=0;j<3;j++){ const [x,y]=P(i,j); c.fillStyle='#0891b2'; c.beginPath(); c.arc(x,y,6,0,7); c.fill(); D.pastille(c,V[j][i],x,y-22,'#155e75',{s:12}); }
   SYM.cadre(c,620,80,'plan',['0,05'],{h:44,s:20}); D.t(c,'relevés (mm), plateau de table',760,170,{s:14,c:'#475569',w:800}); D.t(c,'9 points mesurés',760,200,{s:14,c:'#475569',w:700}); }
  if(ph===5){ const O=[260,260]; c.fillStyle=SYM.lin(c,O[0]-130,O[1]-130,O[0]+130,O[1]+130,[[0,'#f8fafc'],[1,'#94a3b8']]); c.beginPath(); c.arc(O[0],O[1],130,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.2; c.stroke(); SYM.comparateur(c,O[0],O[1]-230,30,.15,{tige:56});
   const A=['0°','45°','90°','135°','180°','225°','270°','315°']; A.forEach((s,i)=>{ const a=-Math.PI/2+i*Math.PI/4; D.t(c,s,O[0]+152*Math.cos(a),O[1]+152*Math.sin(a),{s:12,c:'#475569',w:800}); }); D.moment(c,O[0],O[1],70,.5,2.4,'#0891b2',2.4,'');
   SYM.cadre(c,470,60,'circ',['0,008'],{h:40,s:18}); tab(470,130,'écarts radiaux dans une section',[['0° / 45°','0 / +0,004'],['90° / 135°','+0,006 / +0,003'],['180° / 225°','−0,002 / −0,004'],['270° / 315°','−0,001 / +0,002']]); }
  if(ph===6){ SYM.bloc(c,90,240,440,140); marbre(60,380,500); SYM.ref(c,310,380,'A','haut'); SYM.comparateur(c,300,100,40,.42,{tige:58}); D.fl(c,200,50,400,50,'#0891b2',2.4,12);
   SYM.cadre(c,90,170,'para',['0,05','A'],{h:40,s:18}); SYM.repere(c,[[110,210],[110,225],[170,225],[170,240]]); D.t(c,'cote : 20 ± 0,1',420,190,{s:15,c:'#334155',w:800});
   tab(610,70,'hauteurs mesurées',[['x = 10 mm','20,02'],['x = 40 mm','20,03'],['x = 70 mm','20,05'],['x = 100 mm','20,04'],['x = 130 mm','20,01']]); }
  if(ph===7){ marbre(60,410,520); SYM.bloc(c,150,170,200,240); SYM.ref(c,250,410,'A','haut'); c.fillStyle=SYM.lin(c,380,0,420,0,[[0,'#cbd5e1'],[1,'#64748b']]); c.fillRect(470,140,30,270); D.t(c,'colonne',485,126,{s:12,c:'#475569',w:800});
   c.save(); c.translate(400,250); c.rotate(-Math.PI/2); SYM.comparateur(c,0,0,28,.2,{tige:14}); c.restore(); D.fl(c,440,360,440,190,'#0891b2',2.4,12); D.t(c,'60 mm',462,280,{s:13,c:'#0891b2',w:800});
   SYM.cadre(c,90,70,'perp',['0,02','A'],{h:40,s:18}); SYM.repere(c,[[180,110],[180,130],[350,130],[350,200]]);
   tab(600,90,'écarts relevés (bas → haut)',[['0 mm','0'],['15 mm','+0,010'],['30 mm','+0,020'],['45 mm','+0,025'],['60 mm','+0,030']]); }
  if(ph===8){ c.save(); c.shadowColor='rgba(15,23,42,.22)'; c.shadowBlur=12; c.shadowOffsetY=5; c.fillStyle=SYM.lin(c,0,160,0,420,[[0,'#f1f5f9'],[1,'#94a3b8']]); c.beginPath(); c.moveTo(100,420); c.lineTo(560,420); c.lineTo(560,320); c.lineTo(330,180); c.lineTo(100,180); c.closePath(); c.fill(); c.restore(); c.strokeStyle='#475569'; c.lineWidth=2; c.stroke();
   SYM.ref(c,330,420,'A','haut'); SYM.cadre(c,460,90,'incl',['0,04','A'],{h:40,s:18}); SYM.repere(c,[[500,130],[500,150],[445,240]]); c.strokeStyle='#334155'; c.lineWidth=1.4; c.beginPath(); c.arc(560,420,110,Math.PI,Math.PI+.55); c.stroke(); box(410,390,'31°'); D.t(c,'Glissière à queue d’aronde',700,470,{s:14,c:'#475569',w:800}); }
  if(ph===9){ const ym=250; c.fillStyle=SYM.lin(c,0,160,0,340,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(120,160,220,180); c.fillStyle=SYM.lin(c,0,200,0,300,[[0,'#94a3b8'],[.35,'#f8fafc'],[1,'#64748b']]); c.fillRect(340,200,240,100); c.strokeStyle='#334155'; c.lineWidth=2; c.strokeRect(120,160,220,180); c.strokeRect(340,200,240,100);
   c.fillStyle='#334155'; c.beginPath(); c.moveTo(70,ym); c.lineTo(120,ym-14); c.lineTo(120,ym+14); c.closePath(); c.fill(); c.beginPath(); c.moveTo(630,ym); c.lineTo(580,ym-14); c.lineTo(580,ym+14); c.closePath(); c.fill(); D.t(c,'entre pointes',350,390,{s:13,c:'#475569',w:800});
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([14,5,3,5]); c.beginPath(); c.moveTo(60,ym); c.lineTo(640,ym); c.stroke(); c.setLineDash([]); SYM.ref(c,230,340,'A','haut'); SYM.comparateur(c,460,70,32,.4,{tige:66});
   SYM.cadre(c,680,80,'coax',['Ø0,03','A'],{h:40,s:18}); tab(640,160,'mesure sur le petit Ø',[['lecture maxi','+0,025'],['lecture mini','−0,015'],['pièce tournée','1 tour']]); }
  if(ph===10){ SYM.bloc(c,90,180,460,220); c.fillStyle='#f8fafc'; c.fillRect(250,180,140,130); c.strokeStyle='#475569'; c.lineWidth=2; c.strokeRect(250,180,140,130);
   D.cote(c,90,150,250,150,'a','#0891b2'); D.cote(c,390,150,550,150,'b','#0891b2'); SYM.cadre(c,240,420,'sym',['0,1','A'],{h:40,s:18}); SYM.repere(c,[[262,420],[262,330],[320,330],[320,312]]);
   D.t(c,'A : plan médian des faces extérieures',320,480,{s:13,c:'#475569',w:800}); tab(620,120,'mesures',[['a (flanc gauche)','20,06'],['b (flanc droit)','19,98']]); }
  if(ph===11){ SYM.bloc(c,90,120,460,300); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(330,250,40,0,7); c.fill(); c.strokeStyle='#334155'; c.lineWidth=2.2; c.stroke(); SYM.ref(c,320,420,'A','haut'); SYM.ref(c,90,260,'B','droite');
   c.strokeStyle='#0f172a'; c.lineWidth=1; c.setLineDash([12,4,2,4]); c.beginPath(); c.moveTo(270,250); c.lineTo(390,250); c.moveTo(330,190); c.lineTo(330,310); c.stroke(); c.setLineDash([]);
   box(210,96,'40'); box(600,335,'25'); SYM.cadre(c,380,60,'loc',['Ø0,12','A','B'],{h:40,s:18}); SYM.repere(c,[[400,100],[400,140],[352,212]]);
   tab(620,150,'centre mesuré du trou',[['x (depuis B)','40,03'],['y (depuis A)','24,96']]); }
  if(ph===12){ SYM.bloc(c,90,200,300,160); c.fillStyle='#e2e8f0'; c.fillRect(220,200,40,160); c.strokeStyle='#334155'; c.lineWidth=2; c.strokeRect(220,200,40,160); SYM.ref(c,240,360,'A','haut');
   c.strokeStyle='#0f172a'; c.lineWidth=1.2; c.setLineDash([14,5,3,5]); c.beginPath(); c.moveTo(240,170); c.lineTo(240,390); c.stroke(); c.setLineDash([]); D.t(c,'perçage Ø10 dans une semelle',240,430,{s:13,c:'#475569',w:800});
   D.carte(c,450,80,470,330,'#0891b2',{f:'#fff'}); D.t(c,'Exigence du cahier des charges',685,112,{s:15,c:'#155e75',w:900}); D.t(c,'« L’axe du perçage doit rester',685,160,{s:15,c:'#334155',w:700}); D.t(c,'perpendiculaire à la face d’appui A,',685,188,{s:15,c:'#334155',w:700}); D.t(c,'dans un cylindre de 0,05 mm',685,216,{s:15,c:'#334155',w:700}); D.t(c,'de diamètre. »',685,244,{s:15,c:'#334155',w:700}); }
 }}'''

HERO = r'''(c,T)=>{ const D=K.D; const g=c.createLinearGradient(0,0,640,400); g.addColorStop(0,'#083344'); g.addColorStop(1,'#0e7490'); c.fillStyle=g; c.fillRect(0,0,640,400);
 c.strokeStyle='rgba(165,243,252,.10)'; for(let x=0;x<640;x+=32){ c.beginPath(); c.moveTo(x,0); c.lineTo(x,400); c.stroke(); } for(let y=0;y<400;y+=32){ c.beginPath(); c.moveTo(0,y); c.lineTo(640,y); c.stroke(); }
 SYM.bloc(c,110,200,420,140); const w=Math.sin(T*1.4); SYM.bande(c,110,200,530,200,34,'#67e8f9'); SYM.trace(c,SYM.profil(c,110,530,200,8*(.6+.4*w),T*.3),'#f472b6',3);
 SYM.cadre(c,250,70,'para',['0,05','A'],{h:46,s:20}); SYM.repere(c,[[273,116],[273,150],[380,150],[380,184]],'#e0f2fe'); SYM.ref(c,320,340,'A','haut','#e0f2fe');
 const L=['rect','plan','circ','cyl','para','perp','incl','loc','coax','sym']; const i=Math.floor(T*.8)%10; SYM.dessin(c,L[i],560,40,48,'#a5f3fc',2.2); }'''

S_DUM = None

COURS = {
 'sections': [
  {'id': 'pourquoi', 'court': 'Pourquoi ?', 'titre': 'Pourquoi une cotation géométrique ?',
   'chapo': 'Une pièce réelle n’est jamais parfaite. La cotation géométrique dit quels défauts sont acceptables.',
   'html': yt('cours') + '<div id="anC1"></div>' + etapes(['Défauts de <b>forme</b> : la surface n’est pas plane, droite ou ronde.', 'Défauts d’<b>orientation</b> : la surface penche par rapport à une autre.', 'Défauts de <b>position</b> : l’élément est décalé de sa place théorique.']) + note('info', 'une cote 20 ± 0,1 limite la taille, pas la forme : une face peut être dans la tolérance et pourtant onduler.')},
  {'id': 'cadre', 'court': 'Le cadre de tolérance', 'titre': 'Lire un cadre de tolérance',
   'chapo': 'Trois cases, lues de gauche à droite : quoi, combien, par rapport à quoi.',
   'html': '<div id="anC2"></div>' + fbloc(f'{cdr("para", "0,05", "A")}   →   symbole · tolérance en mm · référence', 'Lecture') + etapes(['La <b>flèche</b> désigne l’élément tolérancé.', 'Le <b>triangle noirci</b> repère la surface de référence (A, B, C…).', 'Les tolérances de forme n’ont <b>jamais</b> de référence.'])},
  {'id': 'element', 'court': 'Surface ou axe ?', 'titre': 'Surface, axe ou plan médian ?',
   'chapo': 'La place de la flèche change tout : elle désigne la surface ou l’axe.',
   'html': yt('compl') + '<div id="anC3"></div>' + etapes(['Flèche sur le contour, à l’écart de la cote : la <b>surface</b>.', 'Flèche dans le prolongement de la ligne de cote : l’<b>axe</b> ou le <b>plan médian</b>.', 'Ø devant la valeur : zone <b>cylindrique</b>.', 'Cote encadrée : dimension <b>théorique exacte</b>, sans tolérance.'])},
  {'id': 'forme', 'court': 'Forme', 'titre': f'Les tolérances de forme {sy("rect")} {sy("plan")} {sy("circ")} {sy("cyl")}',
   'chapo': 'Elles comparent l’élément à lui-même : pas de référence.',
   'html': '<div id="anC4"></div><table class="t"><tr><th>Symbole</th><th>Caractéristique</th><th>Zone de tolérance</th></tr>' + ''.join(f'<tr><td style="font-size:22px">{sy(t)}</td><td><b>{n}</b></td><td>{z}</td></tr>' for t, n, z in [('rect', 'Rectitude', '2 droites parallèles distantes de t (ou cylindre Ø t pour un axe)'), ('plan', 'Planéité', '2 plans parallèles distants de t'), ('circ', 'Circularité', '2 cercles concentriques d’écart radial t, dans chaque section'), ('cyl', 'Cylindricité', '2 cylindres coaxiaux d’écart radial t')]) + '</table>' + ytg('rect', 'plan', 'circ', 'cyl')},
  {'id': 'orientation', 'court': 'Orientation', 'titre': f'Les tolérances d’orientation {sy("para")} {sy("perp")} {sy("incl")}',
   'chapo': 'Elles orientent l’élément par rapport à une référence.',
   'html': '<div id="anC5"></div><table class="t"><tr><th>Symbole</th><th>Caractéristique</th><th>Zone de tolérance</th></tr>' + ''.join(f'<tr><td style="font-size:22px">{sy(t)}</td><td><b>{n}</b></td><td>{z}</td></tr>' for t, n, z in [('para', 'Parallélisme', '2 plans (ou droites) parallèles à la référence, distants de t'), ('perp', 'Perpendicularité', '2 plans perpendiculaires à la référence, distants de t (Ø t pour un axe)'), ('incl', 'Inclinaison', '2 plans inclinés de l’angle théorique exact, distants de t')]) + '</table>' + ytg('para', 'perp', 'incl') + note('astuce', 'une orientation tient compte de la forme : une face conforme en parallélisme 0,05 est aussi plane à 0,05 près.')},
  {'id': 'position', 'court': 'Position', 'titre': f'Les tolérances de position {sy("coax")} {sy("sym")} {sy("loc")}',
   'chapo': 'Elles placent un élément par rapport à une ou plusieurs références.',
   'html': '<div id="anC6"></div><table class="t"><tr><th>Symbole</th><th>Caractéristique</th><th>Zone de tolérance</th></tr>' + ''.join(f'<tr><td style="font-size:22px">{sy(t)}</td><td><b>{n}</b></td><td>{z}</td></tr>' for t, n, z in [('coax', 'Coaxialité', 'cylindre Ø t centré sur l’axe de référence'), ('sym', 'Symétrie', '2 plans distants de t, symétriques par rapport au plan de référence'), ('loc', 'Localisation', 'cylindre Ø t centré sur la position théorique exacte (cotes encadrées)')]) + '</table>' + ytg('coax', 'sym', 'loc')},
  {'id': 'controle', 'court': 'Contrôler', 'titre': 'Contrôler une spécification',
   'chapo': 'On mesure, on calcule le défaut, on compare à la tolérance.',
   'html': '<div id="anC7"></div>' + fbloc(f'défaut = écart maxi − écart mini   ;   {cadre("défaut ≤ t ⇒ conforme")}', 'Règle de contrôle') + etapes(['Position (coaxialité, localisation) : défaut = <b>2 × l’écart</b> au centre théorique (zone en Ø).', 'Symétrie : défaut = 2 × le décalage du plan médian.'])},
 ],
 'objectifs': '<ul><li>Lire un cadre de tolérance.</li><li>Identifier l’élément tolérancé et la référence.</li><li>Décrire la zone de tolérance.</li><li>Vérifier la conformité d’une pièce à partir de mesures.</li></ul>',
 'competences': '<ul><li>Décoder une spécification géométrique sur un dessin de définition.</li><li>Interpréter des résultats de mesure.</li><li>Valider une solution au regard d’une exigence.</li></ul>',
 'questions': '<p>12 vidéos de la playlist « Cotation géométrique » (Hey m’sieur !) : 2 de cours, puis une par caractéristique.</p>',
 'trace': f'''<ul><li>Cadre : {cdr("para", "0,05", "A")} = symbole · tolérance (mm) · référence(s).</li>
<li>Forme {sy("rect")} {sy("plan")} {sy("circ")} {sy("cyl")} : pas de référence.</li>
<li>Orientation {sy("para")} {sy("perp")} {sy("incl")} et position {sy("coax")} {sy("sym")} {sy("loc")} : au moins une référence.</li>
<li>Flèche sur la surface → surface ; flèche dans le prolongement de la cote → axe ou plan médian.</li>
<li>Ø devant t : zone cylindrique. Cote encadrée : valeur théorique exacte.</li>
<li>Contrôle : défaut = maxi − mini ; position : 2 × écart ; conforme si défaut ≤ t.</li></ul>''',
 'anims': {'anC1': A_DEF, 'anC2': A_CADRE, 'anC3': A_ELEM, 'anC4': A_FORME, 'anC5': A_ORIENT, 'anC6': A_POS, 'anC7': A_MESURE},
}

def F(n, leg): return (T_FIG, n, leg)

MISSIONS = [
 {'id': 'M1', 'fig': F(0, 'Semelle de guidage : spécification sur la face supérieure'), 'q': 'Lire', 'titre': 'Lire un cadre de tolérance',
  'enonce': 'Observe la spécification portée sur la semelle.',
  'qcm': {'q': 'Caractéristique spécifiée :', 'c': [('Parallélisme', True), ('Planéité', False), ('Perpendicularité', False), ('Symétrie', False)]},
  'qcms': [{'q': 'Élément tolérancé :', 'c': [('La face supérieure', True), ('La face d’appui A', False), ('L’axe de la pièce', False)]}],
  'champs': [('tolérance t', 0.05, 'mm', .001)],
  'mini_titre': 'le cadre de tolérance', 'mini': '<div id="mM1"></div>',
  'reso': etapes(['Case 1 : symbole // = parallélisme.', 'Case 2 : t = 0,05 mm.', 'Case 3 : référence A, la face d’appui (triangle noirci).', 'La flèche touche la face supérieure : c’est elle qui est tolérancée.']),
  'copie': f'{cdr("para", "0,05", "A")} : la face supérieure doit être comprise entre deux plans parallèles à A, distants de 0,05 mm.'},
 {'id': 'M2', 'fig': F(1, 'Dix symboles de la norme ISO 1101'), 'q': 'Symboles', 'titre': 'Reconnaître les familles de tolérances',
  'enonce': 'Repère, parmi les symboles numérotés, ceux des tolérances de forme.',
  'qcm': {'q': 'Symboles de forme (plusieurs réponses) :', 'multi': True, 'cols': 5, 'c': [('1', True), ('2', False), ('3', True), ('4', False), ('5', True), ('6', False), ('7', False), ('8', True), ('9', False), ('10', False)]},
  'qcms': [{'q': 'Le symbole 7 est :', 'c': [('la coaxialité', True), ('la circularité', False), ('la cylindricité', False), ('la localisation', False)]}],
  'reso': etapes(['Forme : 1 rectitude, 3 circularité, 5 planéité, 8 cylindricité.', 'Orientation : 2 parallélisme, 6 perpendicularité, 9 inclinaison.', 'Position : 4 localisation, 7 coaxialité, 10 symétrie.']),
  'copie': 'Forme : 1, 3, 5, 8 (sans référence). Orientation : 2, 6, 9. Position : 4, 7, 10.'},
 {'id': 'M3', 'fig': F(2, 'Axe de transmission : rectitude'), 'q': 'Zone', 'titre': 'Surface ou axe ?',
  'enonce': f'Sur l’axe de transmission, la flèche du cadre {cdr("rect", "Ø0,03")} est dans le prolongement de la cote Ø30.',
  'qcm': {'q': 'Élément tolérancé :', 'c': [('L’axe du cylindre', True), ('Une génératrice', False), ('Toute la surface cylindrique', False)]},
  'qcms': [{'q': 'Zone de tolérance :', 'c': [('Un cylindre de diamètre 0,03 mm', True), ('Deux droites distantes de 0,03 mm', False), ('Deux cylindres coaxiaux d’écart 0,03 mm', False)]}],
  'mini_titre': 'la place de la flèche', 'mini': '<div id="mM3"></div>',
  'reso': etapes(['Flèche alignée avec la ligne de cote : l’élément est l’axe.', 'Ø devant 0,03 : la zone est un cylindre de diamètre 0,03 mm.', 'L’axe réel doit rester entièrement dans ce cylindre.']),
  'copie': 'L’axe réel du cylindre Ø30 doit être compris dans un cylindre de diamètre 0,03 mm.'},
 {'id': 'M4', 'donnees': ['relevés (mm) : 0', '+0,010', '+0,020', '+0,015', '0', '−0,010', '−0,005'], 'fig': F(3, 'Contrôle de rectitude d’une génératrice au comparateur'), 'q': 'Contrôle', 'titre': 'Contrôler une rectitude',
  'enonce': f'La génératrice est spécifiée {cdr("rect", "0,025")}. On suppose la pièce réglée parallèlement au déplacement du comparateur. Calcule le défaut, puis conclus.',
  'champs': [('défaut de rectitude', 0.03, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Non conforme (0,030 &gt; 0,025)', True), ('Conforme (0,030 ≤ 0,05)', False), ('Conforme (0,020 ≤ 0,025)', False)]},
  'mini_titre': 'mesurer au comparateur', 'mini': '<div id="mM4"></div>',
  'reso': etapes(['Écart maxi : +0,020 mm (point 3). Écart mini : −0,010 mm (point 6).', 'Défaut = 0,020 − (−0,010) = 0,030 mm.', '0,030 &gt; 0,025 : la génératrice n’est pas conforme.']),
  'copie': 'Défaut = 0,020 − (−0,010) = 0,030 mm &gt; 0,025 mm ⇒ <span class="encadre">non conforme</span>'},
 {'id': 'M5', 'donnees': ['ligne 1 : 0,00 / 0,01 / 0,02', 'ligne 2 : −0,01 / 0,00 / 0,02', 'ligne 3 : 0,00 / 0,01 / 0,03'], 'fig': F(4, 'Plateau de table : 9 relevés de planéité'), 'q': 'Contrôle', 'titre': 'Contrôler une planéité',
  'enonce': f'Le plateau est spécifié {cdr("plan", "0,05")}. Les relevés sont pris par rapport à un plan de référence parallèle au plateau. Calcule le défaut et conclus.',
  'champs': [('défaut de planéité', 0.04, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Conforme (0,04 ≤ 0,05)', True), ('Non conforme (0,04 &gt; 0,03)', False), ('Impossible : il manque une référence', False)]},
  'reso': etapes(['Maxi : 0,03 mm. Mini : −0,01 mm.', 'Défaut = 0,03 − (−0,01) = 0,04 mm.', '0,04 ≤ 0,05 : conforme. La planéité n’a pas besoin de référence.']),
  'copie': 'Défaut = 0,03 − (−0,01) = 0,04 mm ≤ 0,05 mm ⇒ <span class="encadre">conforme</span>'},
 {'id': 'M6', 'donnees': ['0° : 0', '45° : +0,004', '90° : +0,006', '135° : +0,003', '180° : −0,002', '225° : −0,004', '270° : −0,001', '315° : +0,002'], 'fig': F(5, 'Circularité : écarts radiaux dans une section'), 'q': 'Contrôle', 'titre': 'Contrôler une circularité',
  'enonce': f'La section est spécifiée {cdr("circ", "0,008")}. La pièce tourne autour de son axe ; on relève l’écart radial tous les 45°. Calcule le défaut et conclus.',
  'champs': [('défaut de circularité', 0.01, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Non conforme (0,010 &gt; 0,008)', True), ('Conforme (0,006 ≤ 0,008)', False), ('Conforme (0,004 ≤ 0,008)', False)]},
  'reso': etapes(['Maxi : +0,006 mm (90°). Mini : −0,004 mm (225°).', 'Défaut = 0,006 − (−0,004) = 0,010 mm.', '0,010 &gt; 0,008 : non conforme.']),
  'copie': 'Défaut = 0,006 + 0,004 = 0,010 mm &gt; 0,008 mm ⇒ <span class="encadre">non conforme</span>'},
 {'id': 'M7', 'donnees': ['20,02', '20,03', '20,05', '20,04', '20,01 (mm)'], 'fig': F(6, 'Semelle posée sur le marbre par sa face A'), 'q': 'Contrôle', 'titre': 'Parallélisme et cote dimensionnelle',
  'enonce': 'La pièce repose sur le marbre par sa face A. On mesure la hauteur en 5 points. Vérifie la cote 20 ± 0,1, puis le parallélisme.',
  'qcm': {'q': 'La cote 20 ± 0,1 est-elle respectée ?', 'c': [('Oui, toutes les hauteurs sont entre 19,9 et 20,1', True), ('Non, 20,05 dépasse', False)]},
  'champs': [('défaut de parallélisme', 0.04, 'mm', .001)],
  'qcms': [{'q': f'Parallélisme {cdr("para", "0,05", "A")} :', 'c': [('Conforme (0,04 ≤ 0,05)', True), ('Non conforme (0,05 &gt; 0,04)', False)]}],
  'mini_titre': 'contrôle sur marbre', 'mini': '<div id="mM7"></div>',
  'reso': etapes(['Hauteurs entre 20,01 et 20,05 : dans [19,9 ; 20,1].', 'Défaut de parallélisme = 20,05 − 20,01 = 0,04 mm.', '0,04 ≤ 0,05 : conforme. Une cote ± seule aurait toléré 0,2 mm d’écart.']),
  'copie': 'Cote : 20,01 à 20,05 ∈ [19,9 ; 20,1]. Parallélisme : 20,05 − 20,01 = 0,04 ≤ 0,05 ⇒ <span class="encadre">conforme</span>'},
 {'id': 'M8', 'donnees': ['0 mm : 0', '15 mm : +0,010', '30 mm : +0,020', '45 mm : +0,025', '60 mm : +0,030'], 'fig': F(7, 'Perpendicularité contrôlée le long d’une colonne'), 'q': 'Contrôle', 'titre': 'Contrôler une perpendicularité',
  'enonce': f'La face verticale est spécifiée {cdr("perp", "0,02", "A")}. Le comparateur monte le long d’une colonne perpendiculaire au marbre. Calcule le défaut et conclus.',
  'champs': [('défaut de perpendicularité', 0.03, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Non conforme (0,03 &gt; 0,02)', True), ('Conforme (0,025 ≤ 0,03)', False)]},
  'reso': etapes(['Écarts de 0 à +0,030 mm sur 60 mm.', 'Défaut = 0,030 − 0 = 0,030 mm.', '0,030 &gt; 0,020 : non conforme, la face penche.']),
  'copie': 'Défaut = 0,030 − 0 = 0,030 mm &gt; 0,020 mm ⇒ <span class="encadre">non conforme</span>'},
 {'id': 'M9', 'fig': F(8, 'Glissière : face inclinée spécifiée en inclinaison'), 'q': 'Lire', 'titre': 'Interpréter une inclinaison',
  'enonce': f'La face inclinée est spécifiée {cdr("incl", "0,04", "A")} avec un angle encadré de 31°.',
  'qcm': {'q': 'Zone de tolérance :', 'c': [('2 plans inclinés de 31° exactement par rapport à A, distants de 0,04 mm', True), ('2 plans inclinés de 31° ± 0,04°', False), ('Un cylindre Ø0,04 incliné de 31°', False)]},
  'qcms': [{'q': 'Pourquoi l’angle de 31° est-il encadré ?', 'c': [('C’est une valeur théorique exacte, sans tolérance propre', True), ('C’est une cote à vérifier en priorité', False), ('C’est une cote facultative', False)]}],
  'reso': etapes(['L’angle encadré oriente la zone : il n’a pas de tolérance angulaire propre.', 'La tolérance est une largeur : 0,04 mm entre deux plans.']),
  'copie': 'Face comprise entre deux plans distants de 0,04 mm, inclinés de 31° (valeur exacte) par rapport à A.'},
 {'id': 'M10', 'donnees': ['lecture maxi : +0,025 mm', 'lecture mini : −0,015 mm'], 'fig': F(9, 'Arbre étagé entre pointes'), 'q': 'Contrôle', 'titre': 'Contrôler une coaxialité',
  'enonce': f'Le petit diamètre est spécifié {cdr("coax", "Ø0,03", "A")}. Sur un tour complet, le comparateur varie de −0,015 à +0,025 mm. On admet une section parfaitement circulaire.',
  'champs': [('excentration e de l’axe', 0.02, 'mm', .001), ('défaut de coaxialité (2e)', 0.04, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Non conforme (Ø0,04 &gt; Ø0,03)', True), ('Conforme (0,02 ≤ 0,03)', False)]},
  'reso': etapes(['Variation totale (faux-rond) = 0,025 − (−0,015) = 0,040 mm.', 'Elle vaut 2e : e = 0,020 mm.', 'L’axe réel est dans un cylindre Ø 2e = 0,040 mm &gt; 0,03 : non conforme.', 'Piège : comparer e = 0,02 à 0,03 donne une conclusion fausse.']),
  'copie': 'Faux-rond = 0,040 mm = 2e ⇒ e = 0,020 mm ; défaut = Ø0,040 &gt; Ø0,03 ⇒ <span class="encadre">non conforme</span>'},
 {'id': 'M11', 'donnees': ['a = 20,06 mm', 'b = 19,98 mm'], 'fig': F(10, 'Rainure spécifiée en symétrie'), 'q': 'Contrôle', 'titre': 'Contrôler une symétrie',
  'enonce': f'La rainure est spécifiée {cdr("sym", "0,1", "A")}. On mesure a = 20,06 mm et b = 19,98 mm. Calcule le décalage du plan médian, le défaut, puis conclus.',
  'champs': [('décalage du plan médian', 0.04, 'mm', .001), ('défaut de symétrie', 0.08, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Conforme (0,08 ≤ 0,1)', True), ('Non conforme (0,08 &gt; 0,04)', False)]},
  'reso': etapes(['Décalage = (a − b)/2 = (20,06 − 19,98)/2 = 0,04 mm.', 'La zone est centrée sur A : le plan médian doit rester à ± t/2 = ± 0,05 mm.', 'Défaut = 2 × 0,04 = 0,08 mm ≤ 0,1 : conforme.']),
  'copie': 'd = (20,06 − 19,98)/2 = 0,04 mm ; défaut = 2d = 0,08 ≤ 0,1 ⇒ <span class="encadre">conforme</span>'},
 {'id': 'M12', 'donnees': ['théorique : (40 ; 25)', 'mesuré : (40,03 ; 24,96)'], 'fig': F(11, 'Platine : position d’un perçage'), 'q': 'Contrôle', 'titre': 'Contrôler une localisation',
  'enonce': f'Le trou est spécifié {cdr("loc", "Ø0,12", "A", "B")}, position théorique (40 ; 25) en cotes encadrées. Le centre mesuré est en (40,03 ; 24,96).',
  'champs': [('écart au centre théorique', 0.05, 'mm', .001), ('défaut de localisation (Ø)', 0.1, 'mm', .001)],
  'qcm': {'q': 'Conclusion :', 'c': [('Conforme (Ø0,10 ≤ Ø0,12)', True), ('Non conforme (0,07 &gt; 0,06)', False)]},
  'mini_titre': 'zone de localisation', 'mini': '<div id="mM12"></div>',
  'reso': etapes(['Δx = 0,03 mm ; Δy = −0,04 mm.', 'Écart = √(0,03² + 0,04²) = 0,05 mm.', 'Zone en Ø : défaut = 2 × 0,05 = Ø0,10 ≤ Ø0,12 : conforme.']),
  'copie': 'Écart = √(0,03² + 0,04²) = 0,05 mm ; défaut = Ø0,10 ≤ Ø0,12 ⇒ <span class="encadre">conforme</span>'},
 {'id': 'M13', 'fig': F(12, 'Traduire une exigence en spécification'), 'q': 'Écrire', 'titre': 'Choisir la bonne spécification',
  'enonce': 'Choisis le cadre qui traduit l’exigence, puis la bonne position de la flèche.',
  'qcm': {'q': 'Cadre :', 'c': [(cdr('perp', 'Ø0,05', 'A'), True), (cdr('perp', '0,05', 'A'), False), (cdr('para', 'Ø0,05', 'A'), False), (cdr('loc', 'Ø0,05'), False)]},
  'qcms': [{'q': 'La flèche du cadre doit être :', 'c': [('Dans le prolongement de la ligne de cote du Ø10 (axe)', True), ('Sur la surface du perçage, à l’écart de la cote', False), ('Sur la face A', False)]}],
  'reso': etapes(['Perpendiculaire à A : symbole ⊥ et référence A.', 'Zone « cylindre de 0,05 mm de diamètre » : Ø devant la valeur.', 'Élément tolérancé : l’axe ⇒ flèche dans le prolongement de la cote Ø10.']),
  'copie': f'{cdr("perp", "Ø0,05", "A")}, flèche dans le prolongement de la cote Ø10.'},
]

TP = {'titre': 'TP — Lire et contrôler des spécifications', 'sous': 'Treize situations de bureau des méthodes : lire un cadre, décrire la zone, calculer un défaut à partir de mesures et conclure.',
      'intro': note('info', 'garde les vidéos sous la main : chaque mission correspond à une vidéo du cours. Les défauts se calculent toujours de la même façon : maxi − mini, ou 2 × l’écart pour une zone en Ø.'),
      'missions': MISSIONS, 'anims': {'mM1': A_CADRE, 'mM3': A_ELEM, 'mM4': A_MESURE, 'mM7': A_MESURE, 'mM12': A_POS}}

JEU_JS = r'''
(function(){ const el=document.getElementById('jeu'); const cle='jeu-cot';
 const L=['rect','plan','circ','cyl','para','perp','incl','loc','coax','sym'];
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Jeu de la séquence</span><h2>Symboles express</h2><p>Un symbole apparaît : choisis son nom le plus vite possible. 15 symboles, 8 secondes chacun. Les points diminuent avec le temps.</p><p><b>Record : ${K.get(cle,0)} pts</b></p><button class="btn p" id="go">Jouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 function tour(i,sc){ if(i>=15) return fin(sc); const t=L[Math.floor(Math.random()*10)]; const ch=[t]; while(ch.length<4){ const x=L[Math.floor(Math.random()*10)]; if(!ch.includes(x)) ch.push(x); } ch.sort(()=>Math.random()-.5);
  el.innerHTML=`<div class="hud"><div class="k"><small>Symbole</small>${i+1} / 15</div><div class="k"><small>Score</small>${sc}</div><div class="k" style="flex:1;min-width:160px"><div style="height:10px;border-radius:10px;background:#e2e8f0;overflow:hidden"><i id="bt" style="display:block;height:100%;width:100%;background:var(--c)"></i></div></div></div>
  <canvas id="cv" style="width:220px;display:block;margin:6px auto;border-radius:20px;border:1px solid var(--ligne)"></canvas><div class="qcm" style="grid-template-columns:repeat(2,minmax(0,1fr))">${ch.map(x=>`<button data-x="${x}">${SYM.NOMS[x]}</button>`).join('')}</div><div class="retour"></div>`;
  const c=K.canvas(el.querySelector('#cv'),220,220); c.fillStyle='#fff'; c.fillRect(0,0,220,220); SYM.dessin(c,t,40,40,140,SYM.COL[SYM.FAM[t]],2.2);
  const t0=performance.now(); let fini=false; const bt=el.querySelector('#bt');
  const tick=()=>{ if(fini) return; const r=1-(performance.now()-t0)/8000; bt.style.width=Math.max(0,r*100)+'%'; if(r<=0){ rep(null); return; } requestAnimationFrame(tick); }; requestAnimationFrame(tick);
  function rep(x){ if(fini) return; fini=true; const ok=x===t; const g=ok?Math.round(40+60*Math.max(0,1-(performance.now()-t0)/8000)):0;
   el.querySelectorAll('.qcm button').forEach(b=>{ b.disabled=true; if(b.dataset.x===t) b.classList.add('bon'); else if(b.dataset.x===x) b.classList.add('faux'); });
   const r=el.querySelector('.retour'); r.className='retour '+(ok?'ok':'ko'); r.innerHTML=(ok?'Juste, +'+g+'. ':'Non. ')+`C’est la <b>${SYM.NOMS[t]}</b> (tolérance de ${SYM.FAM[t]}).`; setTimeout(()=>tour(i+1,sc+g),ok?900:2200); }
  el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>rep(b.dataset.x)); }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Terminé</span><div class="big" style="margin:12px 0">${sc} pts</div><p>Record : ${b} pts (maximum 1500)</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 accueil(); })();
(function(){ const el=document.getElementById('jeu2'); const cle='jeu-cot2';
 const CAS=[{t:'plan',v:'0,05',r:'',mes:[.00,.01,.03,-.01,.02],tol:.05},{t:'rect',v:'0,02',r:'',mes:[0,.012,.025,.01,-.004],tol:.02},{t:'para',v:'0,03',r:'A',mes:[20.01,20.02,20.03,20.02,20.04],tol:.03},{t:'perp',v:'0,05',r:'A',mes:[0,.01,.02,.03,.04],tol:.05},{t:'circ',v:'0,01',r:'',mes:[0,.004,.007,-.002,-.004],tol:.01},{t:'para',v:'0,05',r:'A',mes:[35.02,35.05,35.08,35.06,35.04],tol:.05},{t:'plan',v:'0,02',r:'',mes:[.005,.012,-.004,.010,.015],tol:.02},{t:'perp',v:'0,02',r:'A',mes:[0,-.005,.008,.012,.019],tol:.02}];
 function accueil(){ el.innerHTML=`<div class="ecran"><span class="pill">Bonus</span><h2>Contrôleur qualité</h2><p>Huit pièces sortent de l’atelier. Pour chacune, calcule défaut = maxi − mini et décide : conforme ou rebut.</p><p><b>Record : ${K.get(cle,0)} / 8</b></p><button class="btn p" id="go">Contrôler</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 function tour(i,sc){ if(i>=CAS.length) return fin(sc); const k=CAS[i]; const d=Math.max(...k.mes)-Math.min(...k.mes); const bon=d<=k.tol+1e-9;
  const f=x=>(Math.abs(x)>=1?x.toFixed(2):x.toFixed(3)).replace('.',',');
  el.innerHTML=`<div class="hud"><div class="k"><small>Pièce</small>${i+1} / ${CAS.length}</div><div class="k"><small>Bonnes décisions</small>${sc}</div></div><canvas id="cv" style="width:100%;max-width:560px;display:block;margin:6px auto;border-radius:16px;border:1px solid var(--ligne)"></canvas>
  <div class="cols">${k.mes.map((m,j)=>`<div class="carte" style="text-align:center"><h4>point ${j+1}</h4><p><b>${f(m)}</b> mm</p></div>`).join('')}</div>
  <div class="qcm" style="grid-template-columns:repeat(2,minmax(0,1fr))"><button data-k="1">Conforme</button><button data-k="0">Rebut</button></div><div class="retour"></div>`;
  const c=K.canvas(el.querySelector('#cv'),560,120); c.fillStyle='#fff'; c.fillRect(0,0,560,120); SYM.cadre(c,180,36,k.t,[k.v].concat(k.r?[k.r]:[]),{h:48,s:22}); K.D.t(c,SYM.NOMS[k.t],420,60,{s:18,c:SYM.COL[SYM.FAM[k.t]],w:900});
  el.querySelectorAll('.qcm button').forEach(b=>b.onclick=()=>{ const ok=(b.dataset.k==='1')===bon; el.querySelectorAll('.qcm button').forEach(z=>{ z.disabled=true; if((z.dataset.k==='1')===bon) z.classList.add('bon'); }); if(!ok) b.classList.add('faux');
   const r=el.querySelector('.retour'); r.className='retour '+(ok?'ok':'ko'); r.innerHTML=`Défaut = ${f(Math.max(...k.mes))} − ${f(Math.min(...k.mes))} = ${d.toFixed(3).replace('.',',')} mm ${bon?'≤':'&gt;'} ${k.v} : ${bon?'conforme':'rebut'}.`; setTimeout(()=>tour(i+1,sc+(ok?1:0)),2600); }); }
 function fin(sc){ const b=Math.max(sc,K.get(cle,0)); K.set(cle,b); el.innerHTML=`<div class="ecran"><span class="pill">Fin de série</span><div class="big" style="margin:12px 0">${sc} / ${CAS.length}</div><p>Record : ${b}</p><button class="btn p" id="go">Rejouer</button></div>`; el.querySelector('#go').onclick=()=>tour(0,0); }
 accueil(); })();
K.jeu.tri('jeu3',{cle:'jeu-cot3',titre:'Forme, orientation ou position ?',sous:'Tri rapide',regle:'Range chaque caractéristique dans sa famille. +10 s par erreur.',manches:[
 {titre:'Les dix caractéristiques',bacs:['Forme','Orientation','Position'],items:[{t:'rectitude',b:0},{t:'planéité',b:0},{t:'circularité',b:0},{t:'cylindricité',b:0},{t:'parallélisme',b:1},{t:'perpendicularité',b:1},{t:'inclinaison',b:1},{t:'coaxialité',b:2},{t:'symétrie',b:2},{t:'localisation',b:2}]},
 {titre:'Quelle zone de tolérance ?',bacs:['2 plans ou 2 droites','2 cercles ou 2 cylindres','1 cylindre Ø t'],items:[{t:'planéité',b:0},{t:'parallélisme d’une face',b:0},{t:'symétrie',b:0},{t:'circularité',b:1},{t:'cylindricité',b:1},{t:'coaxialité',b:2},{t:'localisation d’un trou',b:2},{t:'rectitude d’un axe (Ø t)',b:2}]}]});
'''
JEU = {'titre': 'Symboles express', 'sous': 'Reconnais les symboles le plus vite possible, puis joue au contrôleur qualité et trie les caractéristiques.', 'chips': ['15 symboles chronométrés', 'Contrôleur qualité', 'Tri des familles'],
       'apres': '<h2 style="margin:26px 0 12px;font-size:22px">Bonus : contrôleur qualité</h2><div class="scene" id="jeu2"></div><h2 style="margin:26px 0 12px;font-size:22px">Bonus : forme, orientation ou position ?</h2><div class="scene" id="jeu3"></div>', 'js': JEU_JS}

def q(s): return s.replace("'", "\\'")
EVAL = {'titre': 'Évaluation — Cotation géométrique', 'sous': '14 questions, note sur 20.', 'texte': 'Symboles, lecture de cadres, zones de tolérance et contrôles.', 'duree': 1200, 'chips': ['20 minutes', 'Note sur 20'],
 'Q': '[' + ','.join([
  "{tag:'Symboles',q:'" + q(f'Le symbole {sy("plan")} désigne :') + "',c:['la planéité','le parallélisme','la symétrie','l’inclinaison'],r:0}",
  "{tag:'Symboles',q:'" + q(f'Le symbole {sy("coax")} désigne :') + "',c:['la coaxialité','la circularité','la cylindricité','la localisation'],r:0}",
  "{tag:'Symboles',q:'" + q(f'Le symbole {sy("sym")} désigne :') + "',c:['la symétrie','la rectitude','la planéité','le parallélisme'],r:0}",
  "{tag:'Familles',q:'Une tolérance de forme comporte :',c:['aucune référence','une référence','deux références','trois références'],r:0}",
  "{tag:'Familles',q:'Le parallélisme est une tolérance :',c:['d’orientation','de forme','de position','de battement'],r:0}",
  "{tag:'Cadre',q:'" + q(f'Dans {cdr("perp", "0,02", "B")}, la valeur 0,02 est :') + "',c:['la largeur de la zone, en mm','un angle en degrés','une rugosité','une cote nominale'],r:0}",
  "{tag:'Cadre',q:'Flèche dans le prolongement de la ligne de cote : l’élément tolérancé est…',c:['l’axe ou le plan médian','la surface','la référence','le contour entier'],r:0}",
  "{tag:'Cadre',q:'Une cote encadrée est :',c:['une dimension théorique exacte','une cote à contrôler en priorité','une cote facultative','une cote tolérée à ± 0,1'],r:0}",
  "{tag:'Zone',q:'Zone de tolérance de la circularité :',c:['2 cercles concentriques','2 plans parallèles','1 cylindre Ø t','2 droites parallèles'],r:0}",
  "{tag:'Zone',q:'Ø devant la valeur de tolérance signifie une zone :',c:['cylindrique','plane','sphérique toujours','nulle'],r:0}",
  "{tag:'Contrôle',type:'num',q:'Relevés : 0 ; +0,02 ; +0,035 ; +0,01 ; −0,005 mm. Défaut (mm) ?',r:0.04,rs:'0,04',u:'mm',tol:.001}",
  "{tag:'Contrôle',q:'Ce défaut (0,04 mm) pour une planéité de 0,03 mm :',c:['non conforme','conforme','on ne peut pas conclure','conforme à 0,01 près'],r:0}",
  "{tag:'Contrôle',type:'num',q:'Centre mesuré à 0,06 mm du centre théorique. Défaut de localisation (Ø, mm) ?',r:0.12,rs:'0,12',u:'mm',tol:.001}",
  "{tag:'Contrôle',type:'num',q:'Symétrie : a = 15,05 mm et b = 14,99 mm. Défaut (mm) ?',r:0.06,rs:'0,06',u:'mm',tol:.001}",
 ]) + ']'}

S = {'court': 'Cotation géométrique', 'titre': 'Cotation géométrique — lire et contrôler une spécification', 'couleurs': ('#0891b2', '#155e75', '#cffafe'),
 'sous': 'Formes, orientations, positions : comprendre la norme ISO 1101 avec les vidéos de Hey m’sieur !, puis contrôler de vraies pièces à partir de relevés de mesure.',
 'chips': ['<b>12</b> vidéos intégrées', '<b>7</b> animations', '<b>13</b> missions de contrôle'], 'hero_anim': HERO,
 'cours': COURS, 'tp': TP, 'jeu': JEU, 'eval': EVAL}
