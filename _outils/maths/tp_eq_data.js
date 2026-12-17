/* =====================================================================
   ANIMATIONS — équations (mini-cours)
   ===================================================================== */
function unites(c, x, y, n, col, a){ for (let i = 0; i < n; i++){ const cx = x + (i % 4) * 30 - 45, cy = y - Math.floor(i / 4) * 30; c.save(); c.globalAlpha = a == null ? 1 : a; rr(c, cx - 13, cy - 26, 26, 26, 5); c.fillStyle = col; c.fill(); c.restore(); } }
/* balance : g = { x: nombre de blocs x, u: unités }, d = { u } ; enl : unités retirées (animées par p) */
function dessBalance(c, g, d, enl, p, tilt){
  const cx = 440, py = 300, by = 150, L = 230, ang = tilt || 0;
  c.fillStyle = '#475569'; c.beginPath(); c.moveTo(cx, by + 6); c.lineTo(cx - 36, py); c.lineTo(cx + 36, py); c.closePath(); c.fill();
  c.fillStyle = '#cbd5e1'; rr(c, cx - 120, py, 240, 14, 6); c.fill();
  c.save(); c.translate(cx, by); c.rotate(ang); c.fillStyle = '#334155'; rr(c, -L - 10, -6, 2 * L + 20, 12, 6); c.fill(); c.restore();
  [-1, 1].forEach(function(s){
    const px = cx + s * L * Math.cos(ang), pyy = by + s * L * Math.sin(ang);
    c.strokeStyle = '#64748b'; c.lineWidth = 2; c.beginPath(); c.moveTo(px, pyy); c.lineTo(px - 80, pyy + 90); c.moveTo(px, pyy); c.lineTo(px + 80, pyy + 90); c.stroke();
    c.fillStyle = '#94a3b8'; rr(c, px - 95, pyy + 90, 190, 10, 5); c.fill();
    const side = s < 0 ? g : d, base = pyy + 88;
    let k = 0;
    for (let i = 0; i < (side.x || 0); i++){ carte(c, px - 60 + i * 50, base - 22, 44, 44, 'x', C_.x, { t: 24 }); k++; }
    const ux = px + (side.x ? 30 : 0);
    unites(c, ux, base, side.u - (enl || 0), C_.n, 1);
    if (enl){ for (let i = 0; i < enl; i++){ const n = side.u - enl + i, cx2 = ux + (n % 4) * 30 - 45, cy2 = base - Math.floor(n / 4) * 30;
      c.save(); c.globalAlpha = 1 - p; rr(c, cx2 - 13, cy2 - 26 - p * 70, 26, 26, 5); c.fillStyle = C_.neg; c.fill(); c.restore(); } }
  });
}
const ANIMS = {
balance: { titre: 'La balance : faire la même chose des deux côtés', dur: 9, draw: function(c, t){
  fond(c);
  const p = ez(ph(t, 2.2, 4.2));
  if (t < 4.3) jetons(c, [{ s: 'x', c: C_.x }, { s: ' + 3', c: C_.n }, { s: ' = ' }, { s: '7', c: C_.n }], 440, 40, { t: 30 });
  else jetons(c, [{ s: 'x', c: C_.x }, { s: ' = ' }, { s: '4', c: C_.ok }], 440, 40, { t: 32 });
  if (t < 4.3) dessBalance(c, { x: 1, u: 3 }, { u: 7 }, 3, p, 0); else dessBalance(c, { x: 1, u: 0 }, { u: 4 }, 0, 0, 0);
  bulle(c, 700, 70, 'On enlève 3 de chaque côté', 'la balance reste en équilibre', C_.neg, ez(ph(t, 1.8, 2.4)) * (1 - ez(ph(t, 6, 6.5))));
  txt(c, 'Solution : x = 4', 440, 345, { t: 22, c: C_.ok, a: ez(ph(t, 5, 5.8)) });
  coche(c, 600, 345, 14, ez(ph(t, 6.2, 6.8)));
}},
deuxcotes: { titre: 'L’inconnue des deux côtés', dur: 10.5, draw: function(c, t){
  fond(c);
  const L = [
    [[{ s: '5x', c: C_.x }, { s: ' − 3 = ' }, { s: '2x', c: C_.x }, { s: ' + 9' }], ''],
    [[{ s: '5x − 2x', c: C_.x }, { s: ' − 3 = 9' }], '− 2x de chaque côté'],
    [[{ s: '3x', c: C_.x }, { s: ' = 9 + 3' }], '+ 3 de chaque côté'],
    [[{ s: '3x', c: C_.x }, { s: ' = 12' }], 'on calcule'],
    [[{ s: 'x = 12 ÷ 3 = ' }, { s: '4', c: C_.ok }], '÷ 3 de chaque côté']];
  L.forEach(function(k, i){
    const p = ez(ph(t, .3 + i * 1.6, 1 + i * 1.6)); if (p <= 0) return;
    jetons(c, k[0], 300, 52 + i * 62, { t: 28, a: p });
    if (k[1]) bulle(c, 680, 52 + i * 62, k[1], '', i === 4 ? C_.ok : C_.fac, p);
  });
  txt(c, 'Vérification : 5 × 4 − 3 = 17  et  2 × 4 + 9 = 17', 440, 345, { t: 18, c: C_.fac, a: ez(ph(t, 8.4, 9.2)) });
}},
mettre: { titre: 'Mettre un problème en équation', dur: 9.6, draw: function(c, t){
  fond(c);
  txt(c, '« Le triple d’un nombre, augmenté de 5, vaut 26. »', 440, 34, { t: 20, c: C_.gris });
  const E = [['1. Choisir l’inconnue', 'x = le nombre cherché', C_.x], ['2. Traduire', '3x + 5 = 26', C_.fac], ['3. Résoudre', '3x = 21   donc   x = 7', C_.n], ['4. Vérifier', '3 × 7 + 5 = 26', C_.ok]];
  E.forEach(function(e, i){
    const p = ez(ph(t, .6 + i * 2, 1.3 + i * 2)); if (p <= 0) return;
    const y = 90 + i * 66;
    c.save(); c.globalAlpha = p; rr(c, 70, y - 26, 740, 52, 12); c.fillStyle = '#f8fafc'; c.fill(); c.strokeStyle = e[2]; c.lineWidth = 2.4; c.stroke(); c.restore();
    txt(c, e[0], 100, y, { t: 19, c: e[2], al: 'left', a: p });
    txt(c, e[1], 520, y, { t: 24, a: p });
  });
  coche(c, 760, 288, 16, ez(ph(t, 8.2, 8.8)));
}},
produit: { titre: 'L’équation produit nul', dur: 9.6, draw: function(c, t){
  fond(c);
  jetons(c, [{ s: 'A', c: C_.x }, { s: ' × ' }, { s: 'B', c: C_.n }, { s: ' = 0   donc   ' }, { s: 'A', c: C_.x }, { s: ' = 0  ou  ' }, { s: 'B', c: C_.n }, { s: ' = 0' }], 440, 36, { t: 24, a: ez(ph(t, .2, .9)) });
  const P = jetons(c, [{ s: '(x − 3)', c: C_.x }, { s: '(x + 5)', c: C_.n }, { s: ' = 0' }], 440, 108, { t: 32, a: ez(ph(t, 1.4, 2)) });
  const a = ez(ph(t, 2.6, 3.4)), b = ez(ph(t, 3.6, 4.4));
  if (a > 0) fleche(c, P[0].cx, 132, 250, 186, C_.x, 3);
  if (b > 0) fleche(c, P[1].cx, 132, 630, 186, C_.n, 3);
  carte(c, 230, 214, 200, 50, 'x − 3 = 0', C_.x, { a: a, t: 24 }); carte(c, 650, 214, 200, 50, 'x + 5 = 0', C_.n, { a: b, t: 24 });
  carte(c, 230, 284, 150, 46, 'x = 3', C_.ok, { a: ez(ph(t, 5, 5.7)), t: 24 }); carte(c, 650, 284, 150, 46, 'x = −5', C_.ok, { a: ez(ph(t, 5.8, 6.5)), t: 24 });
  txt(c, 'Deux solutions : 3 et −5', 440, 344, { t: 22, c: C_.ok, a: ez(ph(t, 7, 7.7)) });
}},
carre: { titre: 'L’équation x² = a', dur: 10.5, draw: function(c, t){
  fond(c); parabole(c, t);
}}
};
function parabole(c, t, fixe){
  const ox = 440, oy = 300, sx = 34, sy = 3.6;
  c.strokeStyle = '#94a3b8'; c.lineWidth = 1.5; c.beginPath(); c.moveTo(60, oy); c.lineTo(820, oy); c.moveTo(ox, 335); c.lineTo(ox, 20); c.stroke();
  for (let k = -10; k <= 10; k++){ if (!k) continue; c.beginPath(); c.moveTo(ox + k * sx, oy - 4); c.lineTo(ox + k * sx, oy + 4); c.stroke(); }
  txt(c, '0', ox - 10, oy + 14, { t: 13, c: C_.gris, b: false });
  c.strokeStyle = C_.x2; c.lineWidth = 3.5; c.beginPath(); for (let x = -8.6; x <= 8.6; x += .1){ const X = ox + x * sx, Y = oy - x * x * sy; x > -8.6 ? c.lineTo(X, Y) : c.moveTo(X, Y); } c.stroke();
  txt(c, 'y = x²', ox + 6.2 * sx + 70, oy - 38 * sy, { t: 18, c: C_.x2 });
  const cas = [[49, 7, 'x² = 49 : deux solutions, 7 et −7', C_.ok, .6], [0, 0, 'x² = 0 : une seule solution, 0', C_.fac, 4], [-4, null, 'x² = −4 : aucune solution', C_.neg, 7]];
  cas.forEach(function(k, i){
    const a = fixe ? 1 : ez(ph(t, k[4], k[4] + .8)) * (i < 2 && !fixe ? 1 - ez(ph(t, cas[i + 1][4] - .3, cas[i + 1][4])) : 1); if (a <= 0) return;
    const Y = oy - k[0] * sy;
    c.save(); c.globalAlpha = a; c.strokeStyle = k[3]; c.lineWidth = 2.4; c.setLineDash([8, 6]); c.beginPath(); c.moveTo(60, Y); c.lineTo(820, Y); c.stroke(); c.setLineDash([]);
    if (k[1] !== null){ [k[1], -k[1]].forEach(function(v){ c.fillStyle = k[3]; c.beginPath(); c.arc(ox + v * sx, Y, 7, 0, 7); c.fill(); }); }
    c.restore();
    if (!fixe) txt(c, k[2], 440, 344 - (i === 2 ? 0 : 0), { t: 20, c: k[3], a: a });
    else txt(c, ['a = 49', 'a = 0', 'a = −4'][i], 110, Y + (i === 2 ? 16 : -12), { t: 15, c: k[3] });
  });
}
/* Lecteur : dessine une animation sur un canvas, à l'échelle de l'écran. */
