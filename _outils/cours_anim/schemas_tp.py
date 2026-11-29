#!/usr/bin/env python3
"""Enrichit les schémas « rangée de 4 blocs » des TP missions :
pictogramme dessiné par bloc, numéro d'étape, carte avec ombre, flèches propres
(trait arrêté à la base de la pointe). Usage : schemas_tp.py fichier.html"""
import re, sys, json

def c(cx, cy, r):
    return f"M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0"

I = {
 'poste': "M3 4h18v12H3zM8 20h8M12 16v4",
 'switch': "M2 9h20v7H2zM5.5 12.5h1M9 12.5h1M12.5 12.5h1M16 12.5h1M7 9V6h10v3",
 'routeur': "M3 13h18v6H3zM7 16h.01M11 16h.01M8 13L6 8M16 13l2-5M9.5 5.5a4 4 0 0 1 5 0M7.5 3.2a7 7 0 0 1 9 0",
 'serveur': "M4 3h16v6H4zM4 9h16v6H4zM4 15h16v6H4zM8 6h.01M8 12h.01M8 18h.01",
 'cycliste': c(5,17,3)+c(19,17,3)+"M5 17l4-6h6l4 6M9 11l3 6M13 7h3l-1 4"+c(16,4,1.5),
 'pedalier': c(10,12,6)+c(10,12,2)+"M10 6V4M10 20v-2M4 12H2M18 12h-2M14 16l5 4h2",
 'chaine': "M8 8h3a4 4 0 0 1 0 8H8a4 4 0 0 1 0-8zM13 8h3a4 4 0 0 1 0 8h-3",
 'roue': c(12,12,9)+c(12,12,2)+"M12 3v7M12 14v7M3 12h7M14 12h7",
 'poids': "M12 3v13M7 11l5 5 5-5M4 21h16",
 'portance': "M12 21V8M7 13l5-5 5 5M4 3h16",
 'traction': "M3 12h13M11 7l5 5-5 5M21 4v16",
 'trainee': "M21 12H8M13 7l-5 5 5 5M3 4v16",
 'personne': c(12,7,3.5)+"M5 21c0-4 3-7 7-7s7 3 7 7",
 'forme': "M12 3l7 9-7 9-7-9zM12 3v7.5"+c(12,12,1.5),
 'main': "M8 13V5a1.5 1.5 0 0 1 3 0v6M11 11V4a1.5 1.5 0 0 1 3 0v7M14 11V5.5a1.5 1.5 0 0 1 3 0V14c0 4-3 7-7 7-3 0-5-2-6-4l-2-4a1.5 1.5 0 0 1 2.5-1.5L8 14",
 'liste': "M10 6h10M10 12h10M10 18h10M3.5 6l1.5 1.5L8 4.5M3.5 12l1.5 1.5L8 10.5M3.5 18l1.5 1.5L8 16.5",
 'fusee': "M12 2c3 3 4 7 4 11l-1.5 4h-5L8 13c0-4 1-8 4-11zM8 13l-3 3 1 3 3-2M16 13l3 3-1 3-3-2M10.5 20l1.5 2 1.5-2"+c(12,9,1.5),
 'etages': "M12 2l3 3v6H9V5zM9 14h6v7H9zM5 12.5h2M17 12.5h2",
 'orbite': c(12,12,4)+"M2 12a10 4.5 0 1 0 20 0a10 4.5 0 1 0-20 0"+c(20,9,1),
 'satellite': "M10 10l4 4M3 7l4-4 4 4-4 4zM13 17l4-4 4 4-4 4zM4 16a4 4 0 0 0 4 4",
 'batterie': "M5 7h12a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2zM19 10h2v4h-2M10 9l-2 3h4l-2 3",
 'puce': "M7 7h10v10H7zM10 10h4v4h-4zM10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4",
 'moteur': "M3 8h12v9H3zM15 11h3v3h-3M18 12.5h3M6 8V6h6v2M6 17v2M12 17v2",
 'ondes': "M12 12h.01M8.5 8.5a5 5 0 0 0 0 7M15.5 8.5a5 5 0 0 1 0 7M5.5 5.5a9 9 0 0 0 0 13M18.5 5.5a9 9 0 0 1 0 13",
 'wifi': "M2.5 9a14 14 0 0 1 19 0M5.5 12.5a9 9 0 0 1 13 0M8.5 16a4.5 4.5 0 0 1 7 0M12 19.5h.01",
 'antenne': "M12 22V11M8.5 7a5 5 0 0 1 7 0M5.5 4a9 9 0 0 1 13 0M8 22h8"+c(12,9.5,1.5),
 'tel': "M7 2h10v20H7zM11 18h2",
 'bouton': c(12,12,8)+"M12 16V8M8.5 11.5L12 8l3.5 3.5",
 'armoire': "M5 3h14v18H5zM12 3v18M9.5 11v2M14.5 11v2",
 'treuil': c(12,8,5)+c(12,8,1)+"M7 8v13M17 8v10M15 18h4v3h-4z",
 'cabine': "M5 3h14v18H5zM9 9l3-3 3 3M9 15l3 3 3-3",
 'cible': c(12,12,9)+c(12,12,5)+c(12,12,1),
 'bus': "M5 4h14v13H5zM5 11h14M7 17v3M17 17v3"+c(8.5,14,.8)+c(15.5,14,.8),
 'balance': "M12 3v18M8 21h8M4 7h16M4 7l-2.5 6a3 3 0 0 0 5 0zM20 7l-2.5 6a3 3 0 0 0 5 0z",
 'repere': "M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"+c(12,10,2.2),
 'goutte': "M12 3s6 7 6 11.5a6 6 0 0 1-12 0C6 10 12 3 12 3z",
 'filtre': "M3 4h18l-7 8v7l-4 2v-9z",
 'chateau': "M6 3h12l-1.5 7h-9zM9 10L7 21M15 10l2 11M8 16h8",
 'goutte_ok': "M12 3s6 7 6 11.5a6 6 0 0 1-12 0C6 10 12 3 12 3zM9 14.5l2 2 4-4",
 'cadenas': "M6 11h12v10H6zM8 11V7.5a4 4 0 0 1 8 0V11M12 15v2.5",
 'reseau': c(12,5,2)+c(5,19,2)+c(19,19,2)+"M12 7v5M12 12l-5.5 5.5M12 12l5.5 5.5",
 'thermo': "M10 14V5a2 2 0 0 1 4 0v9a4 4 0 1 1-4 0zM12 10v6",
 'base': "M4 5c0 1.7 3.6 3 8 3s8-1.3 8-3-3.6-3-8-3-8 1.3-8 3zM4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
 'nuage': "M7 19h10a4 4 0 0 0 .5-8A6 6 0 0 0 6 11.5 3.8 3.8 0 0 0 7 19z",
 'ampoule': "M9 18h6M10 21h4M12 3a6 6 0 0 0-4 10.5c.8.8 1 1.5 1 2.5h6c0-1 .2-1.7 1-2.5A6 6 0 0 0 12 3z",
 'crayon': "M4 20l1-5L16 4l4 4L9 19zM14 6l4 4",
 'cote': "M6 4h12v8H6zM3 17h18M3 14.5v5M21 14.5v5M6 17l2-1.5M6 17l2 1.5M18 17l-2-1.5M18 17l-2 1.5",
 'cle': "M14.5 6.5a4 4 0 0 0-5 5L3 18l3 3 6.5-6.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5z",
 'cube': "M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12L4 7.5",
 'efforts': "M3 19h18M7 4v10M4.5 11.5L7 14l2.5-2.5M17 4v10M14.5 11.5L17 14l2.5-2.5",
 'courbe': "M3 3v18h18M7 15l4-5 3 3 5-7",
 'valide': c(12,12,9)+"M8 12l3 3 5-6",
 'neurones': c(5,6,1.8)+c(5,18,1.8)+c(12,12,1.8)+c(19,6,1.8)+c(19,18,1.8)+"M6.5 7l4 4M6.5 17l4-4M13.5 11l4-4M13.5 13l4 4",
 'panneau': "M12 3v18M12 5h7l2 2.5-2 2.5h-7M12 12H5l-2 2.5L5 17h7",
 'fichier': "M6 3h8l4 4v14H6zM14 3v4h4M12 10v7M9 14l3 3 3-3",
 'couches': "M12 4l9 4.5-9 4.5-9-4.5zM3 12.5l9 4.5 9-4.5M3 16.5l9 4.5 9-4.5",
 'imprimante3d': "M4 3h16v18H4zM4 7h16M8 7v3h4V7M9.5 10v2M7 18h10M8.5 18v-3h7v3",
 'ecg': "M2 12h4l2-5 3 10 2.5-7 1.5 2h7",
 'loupe': c(10.5,10.5,6.5)+"M15.5 15.5L21 21",
 'eclair': "M13 2L5 14h6l-1 8 8-12h-6z",
 'coeur': "M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11zM7 11.5h2.5l1-2 2 4 1-2H17",
 'oeil': "M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"+c(12,12,3),
 'chrono': c(12,13.5,7.5)+"M12 13.5V9.5M10 2h4M12 2v4M18 7l1.5-1.5",
 'frein': c(12,12,9)+c(12,12,3)+"M15.5 4.2a9 9 0 0 1 4.3 4.3l-3.2 1.3a5.5 5.5 0 0 0-2.4-2.4z",
 'stop': "M8 3h8l5 5v8l-5 5H8l-5-5V8zM8 12h8",
}

ICONES = {
 '02_tp_admin_reseau.html': ['poste', 'switch', 'routeur', 'serveur'],
 '02_tp_atelier_velo.html': ['cycliste', 'pedalier', 'chaine', 'roue'],
 '02_tp_bureau_aero.html': ['poids', 'portance', 'traction', 'trainee'],
 '02_tp_bureau_design.html': ['personne', 'forme', 'main', 'liste'],
 '02_tp_centre_spatial.html': ['fusee', 'etages', 'orbite', 'satellite'],
 '02_tp_garage_vae.html': ['batterie', 'puce', 'moteur', 'chaine'],
 '02_tp_labo_demontage.html': ['batterie', 'puce', 'ondes', 'tel'],
 '02_tp_maintenance_ascenseur.html': ['bouton', 'armoire', 'treuil', 'cabine'],
 '02_tp_objets_connectes.html': ['thermo', 'puce', 'wifi', 'tel'],
 '02_tp_pc_mobilite.html': ['cible', 'bus', 'balance', 'repere'],
 '02_tp_regie_eaux.html': ['goutte', 'filtre', 'chateau', 'goutte_ok'],
 '02_tp_salle_info.html': ['poste', 'cadenas', 'reseau', 'serveur'],
 '02_tp_station_meteo.html': ['thermo', 'base', 'antenne', 'nuage'],
 '02_tp_bureau_methodes.html': ['ampoule', 'crayon', 'cote', 'cle'],
 '02_tp_bureau_simulation.html': ['cube', 'efforts', 'courbe', 'valide'],
 '02_tp_centre_ia.html': ['base', 'neurones', 'liste', 'panneau'],
 '02_tp_fablab.html': ['cube', 'fichier', 'couches', 'imprimante3d'],
 '02_tp_labo_biomedical.html': ['ecg', 'loupe', 'eclair', 'coeur'],
 '02_tp_securite_routiere.html': ['oeil', 'chrono', 'frein', 'stop'],
}

NOUVEAU_DESSINE = r'''function dessine(c,H,yb,surbrillance,t){
    c.clearRect(0,0,860,H);
    c.fillStyle='#fff'; c.fillRect(0,0,860,H);
    Z.forEach((z,i)=>{
      const on = surbrillance && surbrillance.includes(z.id), cx=z.x+z.w/2;
      /* carte : ombre douce, bandeau teinté en haut */
      c.save(); c.shadowColor='rgba(15,23,42,.13)'; c.shadowBlur=14; c.shadowOffsetY=5;
      c.fillStyle= on? ACC : '#fff'; c.beginPath(); c.roundRect(z.x,yb,z.w,z.h,14); c.fill(); c.restore();
      if(!on){ c.save(); c.beginPath(); c.roundRect(z.x,yb,z.w,z.h,14); c.clip();
        c.fillStyle=ACC+'14'; c.fillRect(z.x,yb,z.w,52); c.restore(); }
      c.strokeStyle=ACC; c.lineWidth= on? 3.4 : 2.2;
      c.beginPath(); c.roundRect(z.x,yb,z.w,z.h,14); c.stroke();
      /* pastille du pictogramme */
      c.beginPath(); c.arc(cx,yb+30,20,0,6.284); c.fillStyle= on? '#fff' : '#fff'; c.fill();
      c.lineWidth=2; c.strokeStyle= on? '#fff' : ACC+'55'; c.stroke();
      if(ICO[i]){ c.save(); c.translate(cx-14.4,yb+15.6); c.scale(1.2,1.2); c.strokeStyle=ACC; c.lineWidth=1.75;
        c.lineCap='round'; c.lineJoin='round'; c.stroke(new Path2D(ICO[i])); c.restore(); }
      /* numéro d'étape */
      c.beginPath(); c.arc(z.x+16,yb+16,10,0,6.284); c.fillStyle= on? '#fff' : ACC; c.fill();
      c.font='bold 11px Segoe UI'; c.textAlign='center'; c.textBaseline='middle';
      c.fillStyle= on? ACC : '#fff'; c.fillText(String(i+1),z.x+16,yb+16.5); c.textBaseline='alphabetic';
      ligne(c,z.nom.toUpperCase(),cx,yb+72,z.w-14,13,on?'#fff':ACC);
      ligne(c,z.court||'',cx,yb+92,z.w-14,11.5,on?'#e2e8f0':'#5b544a');
      if(i<n-1){
        /* flèche : le trait s'arrête à la base de la pointe */
        const x0=z.x+z.w+3, x1=z.x+z.w+esp-2, ym=yb+30, base=x1-10;
        c.strokeStyle=ACC; c.fillStyle=ACC; c.lineWidth=2.6; c.lineCap='butt';
        c.beginPath(); c.moveTo(x0,ym); c.lineTo(base,ym); c.stroke();
        c.beginPath(); c.moveTo(x1,ym); c.lineTo(base,ym-6); c.lineTo(base,ym+6); c.closePath(); c.fill();
        const p=(t/1400+i/n)%1;
        c.globalAlpha=Math.sin(p*Math.PI); c.beginPath(); c.arc(x0+(base-x0)*p, ym, 3.2, 0, 6.284); c.fill(); c.globalAlpha=1;
      }
    });
  }
  '''

NOUVELLE_TRACE = r''' B.forEach((b,i)=>{
  const x=marge+i*(w+esp), cx=x+w/2;
  c.save(); c.shadowColor='rgba(15,23,42,.12)'; c.shadowBlur=12; c.shadowOffsetY=4;
  c.fillStyle='#fff'; c.beginPath(); c.roundRect(x,46,w,96,13); c.fill(); c.restore();
  c.save(); c.beginPath(); c.roundRect(x,46,w,96,13); c.clip(); c.fillStyle=A+'14'; c.fillRect(x,46,w,44); c.restore();
  c.strokeStyle=A; c.lineWidth=2.2; c.beginPath(); c.roundRect(x,46,w,96,13); c.stroke();
  c.beginPath(); c.arc(cx,72,18,0,6.284); c.fillStyle='#fff'; c.fill(); c.lineWidth=2; c.strokeStyle=A+'55'; c.stroke();
  if(ICO[i]){ c.save(); c.translate(cx-11,61); c.scale(22/24,22/24); c.strokeStyle=A; c.lineWidth=2;
   c.lineCap='round'; c.lineJoin='round'; c.stroke(new Path2D(ICO[i])); c.restore(); }
  T(b[0],cx,111,13,F); T(b[1],cx,130,11.5,'#5b544a');
  if(i<n-1){
   const x0=x+w+2, x1=x+w+esp-1, base=x1-9;
   c.strokeStyle=A; c.fillStyle=A; c.lineWidth=2.6; c.lineCap='butt';
   c.beginPath(); c.moveTo(x0,72); c.lineTo(base,72); c.stroke();
   c.beginPath(); c.moveTo(x1,72); c.lineTo(base,66.5); c.lineTo(base,77.5); c.closePath(); c.fill();
  }
 });'''

def patch(f):
    s = open(f, encoding='utf-8').read()
    if 'SCHEMAS_ENRICHIS' in s:
        return 'deja'
    nom = f.split('/')[-1]
    ico = json.dumps([I[k] for k in ICONES[nom]])
    n = 0
    # schéma cliquable A1/A3
    m = re.search(r"function dessine\(c,H,yb,surbrillance,t\)\{.*?\n  (?=function bulle\()", s, re.S)
    if m:
        s = s[:m.start()] + NOUVEAU_DESSINE + s[m.end():]
        s = s.replace("bh=86;", "bh=110;", 1)
        s = re.sub(r'(const ACC="#[0-9a-fA-F]{6}";)', r'\1 /* SCHEMAS_ENRICHIS */ const ICO=' + ico.replace('\\', '\\\\') + ';', s, count=1)
        n += 1
    # schéma de la trace
    m = re.search(r" B\.forEach\(\(b,i\)=>\{\n  const x=marge\+i\*\(w\+esp\);.*?\n \}\);", s, re.S)
    if m:
        s = s[:m.start()] + NOUVELLE_TRACE + s[m.end():]
        s = s.replace("c.fillStyle='#fff'; c.fillRect(0,0,860,200);",
                      "c.fillStyle='#fff'; c.fillRect(0,0,860,200); const ICO=" + ico + ";", 1)
        s = s.replace("const n=B.length, marge=24, esp=18;", "const n=B.length, marge=24, esp=26;", 1)
        n += 1
    open(f, 'w', encoding='utf-8').write(s)
    return n

if __name__ == '__main__':
    for f in sys.argv[1:]:
        print(f, patch(f))
