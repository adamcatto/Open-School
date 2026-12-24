{
const { W, pen, COL, P } = Lab;

// Two arrows laid head to tail and their sum, centred on (x, y). Returns the squared length of the sum
const chain = (g, a, b, x, y, f) => {
  const s = [a[0] + b[0], a[1] + b[1]], xs = [0, a[0], s[0]], ys = [0, a[1], s[1]], ox = x - f * (Math.min(...xs) + Math.max(...xs)) / 2, oy = y + f * (Math.min(...ys) + Math.max(...ys)) / 2;
  const to = (p, q, d, col, w, h) => { const l = Math.hypot(...d); if (l * f > 3) P.arrow(g, ox + f * p, oy - f * q, f * d[0], -f * d[1], col, w, Math.min(h, l * f * .6)); };
  to(0, 0, s, COL.ink, 8, 24); to(0, 0, a, COL.blue, 4, 15); to(a[0], a[1], b, COL.gold, 4, 15); if (Math.hypot(...s) * f <= 3) P.dot(g, ox, oy, 7, COL.ink);
  return s[0] * s[0] + s[1] * s[1];
};
const names = (g, y) => { P.text(g, 'wave 1', 128, y, COL.blue, 'center'); P.text(g, 'wave 2', 256, y, COL.gold, 'center'); P.text(g, 'sum: thick', 384, y, COL.ink, 'center'); };

// Two waves with a lag between them, seen as the first kind of neutrino and as the other kind
W.lag = U => {
  const a = U.canvas('Still the first kind?', 512, 400), b = U.canvas('Now the other kind?', 512, 400);
  U.slider('d', 'Wave 2 is behind by', 0, 720, 5, 90, x => x + '°'); U.slider('s', 'Share of wave 2', 0, 1, .05, .5, x => Math.round(100 * x) + '%');
  U.draw = () => {
    const { d, s } = U.v, r = d * Math.PI / 180, z = [Math.cos(r), -Math.sin(r)], m = Math.sqrt(s * (1 - s)); let g = pen(a);
    const p = chain(g, [1 - s, 0], [s * z[0], s * z[1]], 256, 190, 360); names(g, 30); P.text(g, Math.round(100 * p) + '%', 256, 386, COL.ink, 'center', 30);
    g = pen(b); const q = chain(g, [-m, 0], [m * z[0], m * z[1]], 256, 190, 360); names(g, 30); P.text(g, Math.round(100 * q) + '%', 256, 386, COL.ink, 'center', 30);
    U.read({ 'Chance for the first kind': (100 * p).toFixed(1) + '%', 'Chance for the other kind': (100 * q).toFixed(1) + '%', 'Most that can ever change': (400 * s * (1 - s)).toFixed(0) + '%' });
  };
};

// Two ways to one end. The turn on the journey is shared, the turn from the mixing table is reversed for antiparticles
W.cparrows = U => {
  const a = U.canvas('Particle', 512, 400), b = U.canvas('Antiparticle', 512, 400), sg = x => (x < 0 ? '−' : '') + Math.abs(x) + '°';
  U.slider('j', 'Turn on the journey', 0, 180, 5, 60, sg); U.slider('t', 'Turn from the table', -180, 180, 5, 60, sg); U.slider('l', 'Length of the second arrow', 0, 1, .05, 1, x => x.toFixed(2));
  U.draw = () => {
    const { j, t, l } = U.v, out = [];
    [[a, 1], [b, -1]].forEach(([c, k]) => { const g = pen(c), w = (j + k * t) * Math.PI / 180; const p = chain(g, [1, 0], [l * Math.cos(w), l * Math.sin(w)], 256, 185, 170); out.push(p); P.text(g, 'first way', 128, 30, COL.blue, 'center'); P.text(g, 'second way', 256, 30, COL.gold, 'center'); P.text(g, 'sum: thick', 384, 30, COL.ink, 'center'); P.text(g, `${sg(j)} ${k * t < 0 ? '−' : '+'} ${Math.abs(t)}° = ${sg(j + k * t)}`, 256, 386, COL.ink, 'center', 24); });
    const [p, q] = out, n = p + q; U.read({ 'Particle, square of the sum': p.toFixed(2), 'Antiparticle': q.toFixed(2), 'Difference, as a share of both': n < 1e-9 ? 'none' : (100 * Math.abs(p - q) / n).toFixed(0) + '%' });
  };
};
}
