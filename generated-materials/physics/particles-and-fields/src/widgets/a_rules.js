// Drawing helpers shared by all widgets of this booklet
Lab.P = (() => {
  const line = (g, p, col, w = 2, dash = []) => { g.save(); g.strokeStyle = col; g.lineWidth = w; g.setLineDash(dash); g.beginPath(); for (const [x, y] of p) g.lineTo(x, y); g.stroke(); g.restore(); };
  const dot = (g, x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  const ring = (g, x, y, r, col, w = 1.5, dash = []) => { g.save(); g.strokeStyle = col; g.lineWidth = w; g.setLineDash(dash); g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore(); };
  const text = (g, s, x, y, col = Lab.COL.mute, align = 'left', size = 17) => { g.fillStyle = col; g.font = `500 ${size}px Archivo, sans-serif`; g.textAlign = align; g.fillText(s, x, y); g.textAlign = 'left'; };
  const arrow = (g, x, y, dx, dy, col, w = 2.5, head = 11) => { const l = Math.hypot(dx, dy); if (l < 1) return; const h = Math.min(head, l * .6), a = Math.atan2(dy, dx), X = x + dx, Y = y + dy;
    line(g, [[x, y], [X - h * .8 * Math.cos(a), Y - h * .8 * Math.sin(a)]], col, w); g.fillStyle = col; g.beginPath(); g.moveTo(X, Y); for (const s of [-1, 1]) g.lineTo(X - h * Math.cos(a + s * .42), Y - h * Math.sin(a + s * .42)); g.fill(); };
  const at = (c, e) => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  const sup = n => String(n).replace(/./g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d] || (d === '-' ? '⁻' : '·'));
  return { line, dot, ring, text, arrow, at, sup };
})();
{
const { W, pen, COL, P, TAU } = Lab;

// Alpha particles thrown at a ball of charge (gold, Z = 79). Lengths in fm, energies in MeV.
W.scatter = U => {
  const a = U.canvas('The beam comes from the left'), b = U.canvas('Share of the beam turned by more than each angle'), KQ = 2 * 79 * 1.44, VIEW = 150;
  U.slider('R', 'Radius of the ball of charge', .85, 2.15, .01, .85, x => (10 ** x).toFixed(0) + ' fm'); U.slider('E', 'Energy of each alpha', 5, 30, .5, 8, x => x.toFixed(1) + ' MeV');
  const shoot = (b0, R, E, keep) => { // v = 1 far away, so mass = 2E
    let x = -500, y = b0, vx = Math.sqrt(Math.max(.01, 1 - KQ / Math.hypot(500, b0) / E)), vy = 0, near = 1e9; const path = [], k = KQ / (2 * E);
    for (let i = 0; i < 4000; i++) { const r = Math.hypot(x, y), h = Math.max(.6, Math.min(20, r * .04)), f = r > R ? k / (r * r * r) : k / (R * R * R);
      vx += h * f * x / 2; vy += h * f * y / 2; x += h * vx; y += h * vy; const q = Math.hypot(x, y), F = q > R ? k / (q * q * q) : k / (R * R * R); vx += h * F * x / 2; vy += h * F * y / 2;
      near = Math.min(near, q); if (keep) path.push([x, y]); if (q > 520 && x * vx + y * vy > 0) break; }
    return { path, near, angle: Math.abs(Math.atan2(vy, vx)) * 180 / Math.PI }; };
  U.draw = () => {
    const R = 10 ** U.v.R, E = U.v.E, g = pen(a), X = x => 256 + x * 256 / VIEW, Y = y => 256 - y * 256 / VIEW;
    P.dot(g, 256, 256, Math.max(3, R * 256 / VIEW), 'rgba(230,171,60,.35)'); P.ring(g, 256, 256, Math.max(3, R * 256 / VIEW), COL.gold);
    for (let i = -14; i <= 14; i++) { const s = shoot(i * 10 + .5, R, E, true); P.line(g, s.path.map(([x, y]) => [X(x), Y(y)]), s.angle > 90 ? COL.red : COL.blue, 1.7); }
    const n = 240, th = []; for (let i = 0; i < n; i++) th.push(shoot((i + .5) / n * VIEW, R, E).angle);
    const h = pen(b), over = t => { let s = 0; for (let i = 0; i < n; i++) if (th[i] > t) s += 2 * i + 1; return s / (n * n); }, yy = v => 40 + Math.min(4.4, -Math.log10(Math.max(v, 1e-9))) * 92;
    for (let d = 0; d <= 4; d++) { P.line(h, [[62, 40 + d * 92], [500, 40 + d * 92]], COL.line, 1); P.text(h, ['1', '1/10', '1/100', '1/10³', '1/10⁴'][d], 54, 46 + d * 92, COL.mute, 'right', 15); }
    for (const t of [0, 60, 120, 180]) P.text(h, t + '°', 66 + t * 2.35, 480, COL.mute, 'center', 15);
    const curve = []; for (let t = 1; t < 180; t++) { const v = over(t); if (v <= 0) { curve.push([66 + t * 2.35, 452]); break; } curve.push([66 + t * 2.35, yy(v)]); } P.line(h, curve, COL.blue, 3);
    P.line(h, [[66 + 90 * 2.35, 36], [66 + 90 * 2.35, 452]], COL.red, 1.2, [5, 5]); P.text(h, 'thrown back', 66 + 95 * 2.35, 58, COL.red, 'left', 15);
    const back = over(90), top = Math.max(...th); U.read({ 'Largest angle': top.toFixed(0) + '°', 'Thrown back, of a beam 300 fm wide': back > 0 ? '1 in ' + Math.round(1 / back) : 'none', 'Head on, it gets within': (KQ / E > R ? (KQ / E).toFixed(0) + ' fm of the centre' : 'it goes right through') });
  };
};

// Spacetime diagram seen by a moving observer (c = 1)
W.boost = U => {
  U.cols(1); const c = U.canvas('Time goes up, distance goes sideways. The dots are events', 640, 520); U.slider('v', 'Your speed', -.95, .95, .01, 0, x => (x * 100).toFixed(0) + '% of light speed');
  const ev = [[-2, 1.5, COL.red], [2, 1.5, COL.red], [0, 2.2, COL.blue], [.8, 1.7, COL.blue], [3, 1, COL.teal], [-1.4, 3, COL.blue]];
  U.button('Stand still', () => { U.set_v(0); U.update(); });
  U.draw = () => {
    const v = U.v.v, k = 1 / Math.sqrt(1 - v * v), g = pen(c), s = 78, X = x => 320 + x * s, Y = t => 440 - t * s, to = ([x, t]) => [k * (x - v * t), k * (t - v * x)];
    for (let i = -20; i <= 20; i++) { for (const [p, q] of [[[i, -20], [i, 20]], [[-20, i], [20, i]]]) { const A = to(p), B = to(q); P.line(g, [[X(A[0]), Y(A[1])], [X(B[0]), Y(B[1])]], '#23263a', 1); } }
    P.line(g, [[X(-7), Y(7)], [X(1), Y(-1)]], COL.gold, 2); P.line(g, [[X(7), Y(7)], [X(-1), Y(-1)]], COL.gold, 2); P.text(g, 'light', X(3.0), Y(2.35), COL.gold);
    for (const [x, t] of ev) { const q = t * t - x * x, h = []; for (let u = -2.6; u <= 2.6; u += .05) h.push(q > 0 ? [X(Math.sqrt(q) * Math.sinh(u)), Y(Math.sqrt(q) * Math.cosh(u))] : [X(Math.sign(x) * Math.sqrt(-q) * Math.cosh(u)), Y(Math.sqrt(-q) * Math.sinh(u))]); P.line(g, h, '#4a4e62', 1.2, [4, 5]); }
    for (const [x, t, col] of ev) { const [a, b] = to([x, t]); P.dot(g, X(a), Y(b), 8, col); }
    P.dot(g, X(0), Y(0), 6, COL.ink); P.text(g, 'you, now', X(0) + 28, Y(0) + 7, COL.ink);
    const L = to(ev[0]), R = to(ev[1]), d = R[1] - L[1], [x, t] = to(ev[2]);
    U.read({ 'The two red events': Math.abs(d) < .005 ? 'at the same time' : (d > 0 ? 'left' : 'right') + ' first, by ' + Math.abs(d).toFixed(2), 'The middle blue event': `x = ${x.toFixed(2)}, t = ${t.toFixed(2)}`, 'Its t² − x²': (t * t - x * x).toFixed(2) + ' for everyone', 'Moving clocks run slow by': k.toFixed(2) + '×' });
  };
};

// Drag a path, score its action
W.action = U => {
  U.cols(1); const c = U.canvas('Height against time, for a ball thrown up and caught 2 seconds later. Drag the dots', 700, 440, 'draw'), n = 10, T = 2, dt = T / n; let y, held = -1, settle = false;
  U.slider('g', 'Gravity', 1.6, 24.8, .1, 9.8, x => x.toFixed(1) + ' m/s²' + (x === 1.6 ? ' (Moon)' : x === 9.8 ? ' (Earth)' : x === 24.8 ? ' (Jupiter)' : ''));
  const X = i => 50 + i / n * 610, Y = h => 390 - h * 24, S = p => { let s = 0; for (let i = 0; i < n; i++) s += (p[i + 1] - p[i]) ** 2 / (2 * dt) - U.v.g * (p[i] + p[i + 1]) / 2 * dt; return s; };
  const best = () => Array.from({ length: n + 1 }, (_, i) => U.v.g / 2 * (i * dt) * (T - i * dt)), start = () => { y = Array(n + 1).fill(0).map((_, i) => i && i < n ? 6 + 4 * Math.sin(i * 2.6) : 0); settle = false; }; start();
  U.button('Start again', () => { start(); U.update(); }); U.button('Let it find its way', () => { settle = true; });
  c.onpointerdown = e => { const [x, h] = P.at(c, e); let d = 40; held = -1; for (let i = 1; i < n; i++) { const q = Math.hypot(X(i) - x, Y(y[i]) - h); if (q < d) { d = q; held = i; } } if (held > 0) { settle = false; c.setPointerCapture(e.pointerId); } };
  c.onpointermove = e => { if (held > 0) { y[held] = Math.max(-1.5, Math.min(15.5, (390 - P.at(c, e)[1]) / 24)); U.update(); } }; c.onpointerup = c.onpointercancel = () => { held = -1; };
  U.loop(() => { if (!settle) return; const z = y.slice(); let move = 0; for (let i = 1; i < n; i++) { const want = (z[i - 1] + z[i + 1]) / 2 + U.v.g * dt * dt / 2; y[i] += .5 * (want - z[i]); move += Math.abs(want - z[i]); } if (move < 1e-4) settle = false; U.draw(); });
  U.draw = () => {
    const g = pen(c), b = best(), s = S(y), s0 = S(b); for (let h = 0; h <= 15; h += 5) { P.line(g, [[50, Y(h)], [660, Y(h)]], COL.line, 1); P.text(g, h + ' m', 42, Y(h) + 6, COL.mute, 'right'); }
    for (const t of [0, 1, 2]) P.text(g, t + ' s', X(t / dt), 428, COL.mute, 'center');
    P.line(g, b.map((h, i) => [X(i), Y(h)]), COL.mute, 2, [6, 6]); P.line(g, y.map((h, i) => [X(i), Y(h)]), COL.blue, 3); y.forEach((h, i) => P.dot(g, X(i), Y(h), i && i < n ? 10 : 6, i && i < n ? COL.gold : COL.mute));
    U.read({ 'Your action (per kg)': s.toFixed(2).replace('-', '−'), "Newton's path (dashed)": s0.toFixed(2).replace('-', '−'), 'You are above it by': s - s0 < .005 ? 'nothing: this is the way' : (s - s0).toFixed(2) });
  };
};

// Two slits, one screen, arrows
W.doubleslit = U => {
  const a = U.canvas('The two ways to one point (not to scale)'), b = U.canvas('Their arrows, and the sum'), L = 1000;
  U.slider('x', 'Point on the screen', -30, 30, .1, 8, x => x.toFixed(1) + ' mm'); U.slider('d', 'Distance between slits', .02, .2, .002, .06, x => (x * 1000).toFixed(0) + ' µm'); U.slider('w', 'Wavelength', 420, 680, 5, 530, x => x + ' nm');
  U.choice('det', [['off', 'Nobody can tell'], ['on', 'A detector marks the slit']], 'off');
  const hue = w => `hsl(${Math.max(0, 270 - (w - 420) * 1.04)} 90% 62%)`;
  U.draw = () => {
    const { x, d, w, det } = U.v, phase = q => TAU * d * q / L / (w * 1e-6), I = q => det === 'on' ? .5 : (1 + Math.cos(phase(q))) / 2, col = hue(w), Y = q => 256 - q * 7.6, gap = 30 + d * 420;
    let g = pen(a); for (let y = 14; y < 498; y++) { g.globalAlpha = I((256 - y) / 7.6); g.fillStyle = col; g.fillRect(408, y, 60, 1.5); } g.globalAlpha = 1;
    P.line(g, [[110, 10], [110, 256 - gap - 9]], COL.mute, 6); P.line(g, [[110, 256 - gap + 9], [110, 256 + gap - 9]], COL.mute, 6); P.line(g, [[110, 256 + gap + 9], [110, 502]], COL.mute, 6);
    for (const s of [-1, 1]) { P.line(g, [[20, 256], [110, 256 + s * gap], [408, Y(x)]], det === 'on' ? (s > 0 ? COL.gold : COL.teal) : COL.blue, 2); if (det === 'on') P.ring(g, 110, 256 + s * gap, 14, s > 0 ? COL.gold : COL.teal, 3); }
    P.dot(g, 20, 256, 7, col); P.dot(g, 408, Y(x), 7, COL.ink); P.text(g, 'screen', 438, 504, COL.ink, 'center', 15);
    g = pen(b); const p = phase(x) / 2, r = 100, u = [r * Math.cos(p), -r * Math.sin(p)], v = [r * Math.cos(p), r * Math.sin(p)];
    if (det === 'off') { P.ring(g, 256, 256, 200, COL.line, 1.5, [4, 6]); P.arrow(g, 256, 256, ...u, COL.blue, 5, 20); P.arrow(g, 256 + u[0], 256 + u[1], ...v, COL.blue, 5, 20); P.arrow(g, 256, 256, u[0] + v[0], 0, COL.red, 7, 26); P.text(g, 'add the arrows, then square', 256, 494, COL.mute, 'center'); }
    else { P.arrow(g, 130, 256, ...u, COL.gold, 5, 20); P.arrow(g, 380, 256, ...v, COL.teal, 5, 20); P.text(g, 'square each arrow, then add', 256, 494, COL.mute, 'center'); }
    const turn = Math.abs(phase(x)) / TAU; U.read({ 'One way is longer by': turn.toFixed(2) + ' wavelengths', 'Brightness here': (I(x) * 100).toFixed(0) + '% of the most possible', 'Stripes are apart by': det === 'on' ? 'no stripes' : (w * 1e-6 * L / d).toFixed(1) + ' mm' });
  };
};
}
