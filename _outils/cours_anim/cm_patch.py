# Redessine les primitives des cours « Comment ça marche ? » (mêmes signatures, mêmes ancres, rendu plus riche)
# Usage : python3 cm_patch.py fichier.html
import sys, re
f = sys.argv[1]; s = open(f, encoding='utf-8').read()

def remplace(src, nom, code):
    i = src.find('function ' + nom + '(')
    if i < 0: return src
    j = src.index('{', i); d = 0
    for k in range(j, len(src)):
        if src[k] == '{': d += 1
        elif src[k] == '}':
            d -= 1
            if d == 0: return src[:i] + code.strip() + src[k + 1:]
    return src

COMMUN = {
'T': r'''function T(c,s,x,y,t,co,al){ c.font='800 '+(t||14)+'px Nunito, Segoe UI, sans-serif'; c.fillStyle=co||'#334155'; c.textAlign=al||'center'; c.fillText(s,x,y); }''',
'cadre': r'''function cadre(c,x,y,w,h,coul,rempli){
 c.save(); c.shadowColor='rgba(15,23,42,.14)'; c.shadowBlur=12; c.shadowOffsetY=4; c.fillStyle=rempli?coul:'#fff'; c.beginPath(); c.roundRect(x,y,w,h,12); c.fill(); c.restore();
 if(!rempli){ const g=c.createLinearGradient(0,y,0,y+h); g.addColorStop(0,'rgba(255,255,255,0)'); g.addColorStop(1,coul+'14'); c.fillStyle=g; c.beginPath(); c.roundRect(x,y,w,h,12); c.fill(); }
 c.strokeStyle=coul; c.lineWidth=2.2; c.beginPath(); c.roundRect(x,y,w,h,12); c.stroke(); }''',
}
OBJ = {
# ---------------- chasse d'eau ----------------
'reservoir': r'''function reservoir(c,W,H,niv,ouv,legendes){
 c.clearRect(0,0,W,H); c.fillStyle='#fff'; c.fillRect(0,0,W,H);
 const x=210, y=76, w=330, h=210, yEau=y+h-(h-16)*niv;
 // carrosserie céramique en coupe
 c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=16; c.shadowOffsetY=6; c.fillStyle='#f1f5f9'; c.beginPath(); c.roundRect(x-14,y-10,w+28,h+24,16); c.fill(); c.restore();
 const gm=c.createLinearGradient(x-14,0,x+w+14,0); gm.addColorStop(0,'#e2e8f0'); gm.addColorStop(.5,'#ffffff'); gm.addColorStop(1,'#cbd5e1'); c.fillStyle=gm; c.beginPath(); c.roundRect(x-14,y-10,w+28,h+24,16); c.fill();
 c.fillStyle='#f8fafc'; c.fillRect(x,y,w,h); // intérieur
 // eau
 const ge=c.createLinearGradient(0,yEau,0,y+h); ge.addColorStop(0,'#7dd3fc'); ge.addColorStop(1,'#0284c7'); c.fillStyle=ge; c.fillRect(x,yEau,w,y+h-yEau);
 c.strokeStyle='rgba(255,255,255,.7)'; c.lineWidth=2; c.beginPath(); for(let k=0;k<=w;k+=6) c.lineTo(x+k,yEau+2*Math.sin(k/14+Date.now()/400)); c.stroke();
 // couvercle, bouton poussoir
 c.fillStyle='#e2e8f0'; c.beginPath(); c.roundRect(x-20,y-24,w+40,16,8); c.fill(); c.strokeStyle='#94a3b8'; c.lineWidth=1.5; c.stroke(); c.fillStyle='#cbd5e1'; c.beginPath(); c.roundRect(x+w/2-26,y-34,52,12,6); c.fill();
 // soupape de vidange au fond
 c.fillStyle='#475569'; c.fillRect(x+w/2-40,y+h-6,80,8); c.fillStyle='#334155'; c.fillRect(x+w/2-16,y+h+2,32,14);
 // trop-plein
 const xt=x+w-70; c.fillStyle='#94a3b8'; c.fillRect(xt-5,y+26,10,h-26); c.fillStyle='#64748b'; c.beginPath(); c.ellipse(xt,y+26,7,3,0,0,6.284); c.fill();
 // arrivée d'eau + robinet flotteur
 const xa=x+46; const gt=c.createLinearGradient(xa-6,0,xa+6,0); gt.addColorStop(0,'#64748b'); gt.addColorStop(.5,'#cbd5e1'); gt.addColorStop(1,'#64748b'); c.fillStyle=gt; c.fillRect(xa-6,y-44,12,58);
 c.fillStyle='#334155'; c.beginPath(); c.roundRect(xa-14,y+8,28,18,5); c.fill();
 const ok=ouv>0.05; c.fillStyle=ok?'#16a34a':'#dc2626'; c.beginPath(); c.arc(xa,y+30,6,0,6.284); c.fill();
 if(ok){ const gj=c.createLinearGradient(0,y+34,0,yEau); gj.addColorStop(0,'rgba(56,189,248,.95)'); gj.addColorStop(1,'rgba(56,189,248,.4)'); c.strokeStyle=gj; c.lineWidth=2+5*ouv; c.lineCap='round'; c.beginPath(); c.moveTo(xa,y+36); c.lineTo(xa,yEau-2); c.stroke(); c.lineCap='butt';
  c.fillStyle='rgba(255,255,255,.8)'; for(let k=0;k<4;k++){ c.beginPath(); c.arc(xa+(k-1.5)*7,yEau+4,2,0,6.284); c.fill(); } }
 // flotteur + tige articulée
 const xp=x+w-118, yf=yEau-12;
 c.strokeStyle='#92400e'; c.lineWidth=5; c.lineCap='round'; c.beginPath(); c.moveTo(xa+8,y+18); c.lineTo(xp,yf); c.stroke(); c.lineCap='butt';
 c.fillStyle='#78350f'; c.beginPath(); c.arc(xa+8,y+18,5,0,6.284); c.fill(); c.fillStyle='#fde68a'; c.beginPath(); c.arc(xa+8,y+18,2,0,6.284); c.fill();
 const gf=c.createRadialGradient(xp-10,yf-8,3,xp,yf,32); gf.addColorStop(0,'#fde68a'); gf.addColorStop(1,'#f59e0b'); c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=8; c.fillStyle=gf; c.beginPath(); c.ellipse(xp,yf,30,17,0,0,6.284); c.fill(); c.restore(); c.strokeStyle='#b45309'; c.lineWidth=2; c.beginPath(); c.ellipse(xp,yf,30,17,0,0,6.284); c.stroke();
 if(legendes){ T(c,'flotteur',xp,yf+42,13,'#b45309'); T(c,'clapet',xa+22,y+56,13,ok?'#16a34a':'#dc2626','left'); T(c,'arrivée d’eau',xa-22,y-30,13,'#475569','right'); T(c,'tube de trop-plein',x+w-70,y+16,12,'#64748b'); T(c,'tige articulée',(xa+xp)/2,yf-26,13,'#b45309'); }
 return {x:x,y:y,w:w,h:h,yEau:yEau};
}''',
# ---------------- thermostat ----------------
'thermostat': r'''function thermostat(c,x,y,dil,legendes){
 const course=30;
 // corps (tête thermostatique) en coupe
 c.save(); c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=14; c.shadowOffsetY=5; const gb=c.createLinearGradient(x-52,0,x+52,0); gb.addColorStop(0,'#e2e8f0'); gb.addColorStop(.5,'#ffffff'); gb.addColorStop(1,'#cbd5e1'); c.fillStyle=gb; c.beginPath(); c.roundRect(x-52,y-96,104,116,14); c.fill(); c.restore();
 c.strokeStyle='#94a3b8'; c.lineWidth=2; c.beginPath(); c.roundRect(x-52,y-96,104,116,14); c.stroke();
 c.strokeStyle='#cbd5e1'; c.lineWidth=1.5; for(let k=0;k<6;k++){ c.beginPath(); c.moveTo(x-52+8,y-80+k*14); c.lineTo(x-52+2,y-80+k*14); c.moveTo(x+52-8,y-80+k*14); c.lineTo(x+52-2,y-80+k*14); c.stroke(); }
 // capsule de cire
 const hc=26+dil*16; const gc=c.createLinearGradient(0,y-88,0,y-88+hc); gc.addColorStop(0,'#fde68a'); gc.addColorStop(1,'#f59e0b'); c.fillStyle=gc; c.beginPath(); c.roundRect(x-34,y-88,68,hc,9); c.fill(); c.strokeStyle='#b45309'; c.lineWidth=2; c.stroke();
 c.fillStyle='rgba(255,255,255,.5)'; c.beginPath(); c.roundRect(x-28,y-84,14,hc-8,5); c.fill();
 // ressort de rappel (spires)
 const r0=y-50, r1=y-14; c.strokeStyle='#64748b'; c.lineWidth=2.4; c.beginPath(); for(let k=0;k<=40;k++){ const u=k/40, yy=r0+(r1-r0)*u; c.lineTo(x+18*Math.sin(u*Math.PI*8),yy); } c.stroke();
 // pointeau
 const yp=y-6+dil*course; const gp=c.createLinearGradient(x-5,0,x+5,0); gp.addColorStop(0,'#334155'); gp.addColorStop(.5,'#94a3b8'); gp.addColorStop(1,'#334155'); c.fillStyle=gp; c.fillRect(x-4,y-58,8,yp-(y-58));
 c.fillStyle='#1e293b'; c.beginPath(); c.moveTo(x-13,yp); c.lineTo(x+13,yp); c.lineTo(x,yp+20); c.closePath(); c.fill();
 // corps de vanne + tuyau
 const gt=c.createLinearGradient(0,y+30,0,y+54); gt.addColorStop(0,'#94a3b8'); gt.addColorStop(.5,'#e2e8f0'); gt.addColorStop(1,'#64748b'); c.fillStyle=gt; c.fillRect(x-96,y+32,78,20); c.fillRect(x+18,y+32,78,20);
 c.fillStyle='#475569'; c.fillRect(x-20,y+28,6,28); c.fillRect(x+14,y+28,6,28);
 const ouv=1-dil;
 if(ouv>0.04){ const ge=c.createLinearGradient(x-90,0,x+90,0); ge.addColorStop(0,'#ef4444'); ge.addColorStop(1,'#f97316'); c.strokeStyle=ge; c.lineWidth=2+9*ouv; c.lineCap='round'; c.beginPath(); c.moveTo(x-90,y+42); c.lineTo(x+90,y+42); c.stroke(); c.lineCap='butt';
  c.fillStyle='rgba(255,255,255,.75)'; for(let k=0;k<5;k++){ const xx=x-80+((Date.now()/8*ouv+k*36)%160); c.beginPath(); c.arc(xx,y+42,1.8,0,6.284); c.fill(); } }
 if(legendes){ T(c,'capsule de cire',x-64,y-78,12.5,'#b45309','right'); T(c,'ressort de rappel',x-64,y-34,12.5,'#64748b','right'); T(c,'pointeau',x+64,y-30,12.5,'#334155','left'); T(c,'arrivée d’eau chaude',x-96,y+76,12.5,'#b91c1c','left'); }
 return ouv;
}''',
# ---------------- épingle à linge ----------------
'epingle': r'''function epingle(c,px,py,ouv,coul){
 const LM=118, LP=152, a=ouv*Math.PI/180;
 // le linge pincé
 const gl=c.createLinearGradient(px-LM-30,0,px-LM+4,0); gl.addColorStop(0,'#bae6fd'); gl.addColorStop(1,'#e0f2fe'); c.fillStyle=gl; c.beginPath(); c.moveTo(px-LM-34,py-30); c.quadraticCurveTo(px-LM-14,py-36,px-LM+6,py-26); c.lineTo(px-LM+6,py+26); c.quadraticCurveTo(px-LM-14,py+36,px-LM-34,py+30); c.closePath(); c.fill(); c.strokeStyle='#7dd3fc'; c.lineWidth=1.5; c.stroke();
 // les deux branches en bois
 [1,-1].forEach(function(s){
  const pts=[[px-LM,py+s*6],[px,py-s*10],[px+LP,py-s*(10+LP*Math.sin(a))]];
  c.save(); c.shadowColor='rgba(15,23,42,.2)'; c.shadowBlur=6; c.shadowOffsetY=3; c.strokeStyle='#92400e'; c.lineWidth=16; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(pts[0][0],pts[0][1]); c.lineTo(pts[1][0],pts[1][1]); c.lineTo(pts[2][0],pts[2][1]); c.stroke(); c.restore();
  c.strokeStyle=coul; c.lineWidth=12; c.lineCap='round'; c.lineJoin='round'; c.beginPath(); c.moveTo(pts[0][0],pts[0][1]); c.lineTo(pts[1][0],pts[1][1]); c.lineTo(pts[2][0],pts[2][1]); c.stroke();
  c.strokeStyle='rgba(255,255,255,.35)'; c.lineWidth=3; c.beginPath(); c.moveTo(pts[0][0]+4,pts[0][1]-s*3); c.lineTo(pts[1][0],pts[1][1]-s*3); c.lineTo(pts[2][0]-4,pts[2][1]-s*3); c.stroke();
 });
 c.lineCap='butt';
 // ressort métallique
 c.strokeStyle='#475569'; c.lineWidth=3.2; for(let k=0;k<3;k++){ c.beginPath(); c.arc(px,py,11+k*4,0,6.284); c.stroke(); }
 c.strokeStyle='#cbd5e1'; c.lineWidth=1.2; for(let k=0;k<3;k++){ c.beginPath(); c.arc(px,py,11+k*4,-2.4,-1.2); c.stroke(); }
 const gr=c.createRadialGradient(px-1,py-1,1,px,py,5); gr.addColorStop(0,'#e2e8f0'); gr.addColorStop(1,'#334155'); c.fillStyle=gr; c.beginPath(); c.arc(px,py,5,0,6.284); c.fill();
}''',
# ---------------- fermeture éclair ----------------
'dent': r'''function dent(c,x,y,s,coul){
 const L=17, e=9;
 c.beginPath(); c.moveTo(x,y-L/2); c.lineTo(x+s*e,y-L/2); c.lineTo(x+s*e,y-4); c.quadraticCurveTo(x+s*(e+8),y,x+s*e,y+4); c.lineTo(x+s*e,y+L/2); c.lineTo(x,y+L/2); c.lineTo(x,y+3); c.quadraticCurveTo(x-s*6,y,x,y-3); c.closePath();
 const g=c.createLinearGradient(0,y-L/2,0,y+L/2); g.addColorStop(0,'#ffffff'); g.addColorStop(.35,coul); g.addColorStop(1,coul); c.fillStyle=g; c.fill(); c.strokeStyle='rgba(15,23,42,.55)'; c.lineWidth=1.1; c.stroke();
}''',
'curseur': r'''function curseur(c,cx,cy,coul){
 // corps du curseur en Y, métal
 c.save(); c.shadowColor='rgba(15,23,42,.3)'; c.shadowBlur=10; c.shadowOffsetY=4;
 const g=c.createLinearGradient(cx-36,0,cx+36,0); g.addColorStop(0,'#475569'); g.addColorStop(.5,'#cbd5e1'); g.addColorStop(1,'#475569'); c.fillStyle=g;
 c.beginPath(); c.moveTo(cx-40,cy+36); c.lineTo(cx-16,cy-6); c.lineTo(cx-16,cy-40); c.lineTo(cx+16,cy-40); c.lineTo(cx+16,cy-6); c.lineTo(cx+40,cy+36); c.lineTo(cx+28,cy+36); c.lineTo(cx+10,cy+2); c.lineTo(cx-10,cy+2); c.lineTo(cx-28,cy+36); c.closePath(); c.globalAlpha=.55; c.fill(); c.restore();
 c.strokeStyle=coul; c.lineWidth=4; c.lineCap='round';
 c.beginPath(); c.moveTo(cx-34,cy+34); c.lineTo(cx-12,cy-6); c.lineTo(cx-12,cy-36); c.stroke();
 c.beginPath(); c.moveTo(cx+34,cy+34); c.lineTo(cx+12,cy-6); c.lineTo(cx+12,cy-36); c.stroke(); c.lineCap='butt';
 // coin central
 const gc=c.createLinearGradient(cx-11,0,cx+11,0); gc.addColorStop(0,coul); gc.addColorStop(.5,'#fff'); gc.addColorStop(1,coul); c.fillStyle=gc; c.beginPath(); c.moveTo(cx,cy+30); c.lineTo(cx-11,cy-2); c.lineTo(cx+11,cy-2); c.closePath(); c.fill(); c.strokeStyle=coul; c.lineWidth=1.5; c.stroke();
 // tirette
 c.strokeStyle=coul; c.lineWidth=3; c.beginPath(); c.moveTo(cx+30,cy+12); c.lineTo(cx+52,cy+12); c.stroke();
 const gt=c.createLinearGradient(cx+52,0,cx+74,0); gt.addColorStop(0,'#94a3b8'); gt.addColorStop(1,'#e2e8f0'); c.fillStyle=gt; c.beginPath(); c.roundRect(cx+52,cy+2,22,20,6); c.fill(); c.strokeStyle=coul; c.lineWidth=2; c.stroke();
}''',
# ---------------- différentiel ----------------
'roue': r'''function roue(c,x,y,r,n,ang,coul){
 c.save(); c.translate(x,y); c.rotate(ang);
 c.shadowColor='rgba(15,23,42,.18)'; c.shadowBlur=8; c.shadowOffsetY=3;
 c.beginPath(); for(let k=0;k<n*4;k++){ const a=k*Math.PI/(n*2), rr=(k%4===1||k%4===2)?r:r*0.82; const px=rr*Math.cos(a), py=rr*Math.sin(a); if(k) c.lineTo(px,py); else c.moveTo(px,py); } c.closePath();
 const g=c.createRadialGradient(-r*.3,-r*.3,r*.1,0,0,r); g.addColorStop(0,'#ffffff'); g.addColorStop(1,'#e2e8f0'); c.fillStyle=g; c.fill(); c.shadowColor='transparent';
 c.strokeStyle=coul; c.lineWidth=2.4; c.stroke();
 c.beginPath(); c.arc(0,0,r*0.6,0,6.284); c.strokeStyle=coul+'55'; c.lineWidth=1.4; c.stroke();
 c.beginPath(); c.arc(0,0,r*0.22,0,6.284); c.fillStyle='#fff'; c.fill(); c.strokeStyle=coul; c.lineWidth=1.8; c.stroke();
 c.fillStyle=coul; c.beginPath(); c.arc(0,0,r*0.08,0,6.284); c.fill();
 c.strokeStyle=coul; c.lineWidth=3; c.beginPath(); c.moveTo(r*0.30,0); c.lineTo(r*0.74,0); c.stroke();
 c.fillStyle='#dc2626'; c.beginPath(); c.arc(r*0.70,0,3.2,0,6.284); c.fill();
 c.restore();
}''',
# ---------------- maison qui suit le soleil ----------------
'maison': r'''function maison(c,cx,cy,R,rot){
 const a=rot*Math.PI/180;
 // jardin
 c.fillStyle='#dcfce7'; c.beginPath(); c.arc(cx,cy,R+26,0,6.284); c.fill();
 // rail
 c.strokeStyle='#94a3b8'; c.lineWidth=3; c.setLineDash([6,5]); c.beginPath(); c.arc(cx,cy,R+13,0,6.284); c.stroke(); c.setLineDash([]);
 // toit (vue de dessus) : tuiles concentriques
 c.save(); c.shadowColor='rgba(15,23,42,.25)'; c.shadowBlur=14; c.shadowOffsetY=5; const g=c.createRadialGradient(cx-R*.3,cy-R*.3,R*.1,cx,cy,R); g.addColorStop(0,'#fef3c7'); g.addColorStop(1,'#d6b98c'); c.fillStyle=g; c.beginPath(); c.arc(cx,cy,R,0,6.284); c.fill(); c.restore();
 c.strokeStyle='rgba(139,111,71,.35)'; c.lineWidth=1; for(let k=1;k<4;k++){ c.beginPath(); c.arc(cx,cy,R*k/4,0,6.284); c.stroke(); } for(let k=0;k<12;k++){ const b=k*Math.PI/6; c.beginPath(); c.moveTo(cx,cy); c.lineTo(cx+R*Math.cos(b),cy+R*Math.sin(b)); c.stroke(); }
 c.strokeStyle='#8b6f47'; c.lineWidth=3; c.beginPath(); c.arc(cx,cy,R,0,6.284); c.stroke();
 // façade vitrée (secteur de 120°)
 const gv=c.createRadialGradient(cx,cy,R*.3,cx,cy,R); gv.addColorStop(0,'rgba(186,230,253,.35)'); gv.addColorStop(1,'#7dd3fc'); c.fillStyle=gv; c.beginPath(); c.moveTo(cx,cy); c.arc(cx,cy,R,a-Math.PI/2-Math.PI/3,a-Math.PI/2+Math.PI/3); c.closePath(); c.fill();
 c.strokeStyle='#0284c7'; c.lineWidth=5; c.beginPath(); c.arc(cx,cy,R,a-Math.PI/2-Math.PI/3,a-Math.PI/2+Math.PI/3); c.stroke();
 c.strokeStyle='rgba(2,132,199,.5)'; c.lineWidth=1.5; for(let k=-2;k<=2;k++){ const b=a-Math.PI/2+k*Math.PI/7.5; c.beginPath(); c.moveTo(cx+R*.86*Math.cos(b),cy+R*.86*Math.sin(b)); c.lineTo(cx+R*Math.cos(b),cy+R*Math.sin(b)); c.stroke(); }
 c.fillStyle='#64748b'; c.beginPath(); c.arc(cx,cy,6,0,6.284); c.fill(); c.fillStyle='#e2e8f0'; c.beginPath(); c.arc(cx,cy,2.5,0,6.284); c.fill();
}''',
'soleil': r'''function soleil(c,cx,cy,D,ang,coul){
 const a=(ang-90)*Math.PI/180, x=cx+D*Math.cos(a), y=cy+D*Math.sin(a);
 const h=c.createRadialGradient(x,y,0,x,y,50); h.addColorStop(0,'rgba(253,224,71,.55)'); h.addColorStop(1,'rgba(253,224,71,0)'); c.fillStyle=h; c.beginPath(); c.arc(x,y,50,0,6.284); c.fill();
 c.strokeStyle=coul||'#f59e0b'; c.lineWidth=3; c.lineCap='round'; for(let k=0;k<8;k++){ const b=k*Math.PI/4; c.beginPath(); c.moveTo(x+22*Math.cos(b),y+22*Math.sin(b)); c.lineTo(x+30*Math.cos(b),y+30*Math.sin(b)); c.stroke(); } c.lineCap='butt';
 const g=c.createRadialGradient(x-5,y-5,2,x,y,17); g.addColorStop(0,'#fef9c3'); g.addColorStop(1,coul||'#fbbf24'); c.fillStyle=g; c.beginPath(); c.arc(x,y,17,0,6.284); c.fill();
 return {x:x,y:y};
}''',
}
for k, v in {**COMMUN, **OBJ}.items():
    s = remplace(s, k, v)
open(f, 'w', encoding='utf-8').write(s); print('ok', f)
