{
const { W, pen, COL } = Lab;
const seg = (g, pts, col, w = 2) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); pts.forEach(p => g.lineTo(...p)); g.stroke(); };
const dot = (g, x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
const text = (g, s, x, y, col = COL.ink, al = 'left', size = 20) => { g.font = `500 ${size}px Archivo, sans-serif`; g.fillStyle = col; g.textAlign = al; g.fillText(s, x, y); };

// The Plough on a card behind an opening, with or without a lens. Lengths in mm, focal length 100
const PLOUGH = [[165.93, 61.75, 1.79], [165.46, 56.38, 2.37], [178.46, 53.69, 2.44], [183.86, 57.03, 3.31], [193.51, 55.96, 1.77], [200.98, 54.93, 2.23], [206.89, 49.31, 1.86]].map(([ra, dec, m]) => {
  const R = Math.PI / 180, a = (ra - 186.5) * R, d = dec * R, c = 56 * R, q = Math.sin(c) * Math.sin(d) + Math.cos(c) * Math.cos(d) * Math.cos(a);
  return [-Math.cos(d) * Math.sin(a) / q, (Math.cos(c) * Math.sin(d) - Math.sin(c) * Math.cos(d) * Math.cos(a)) / q, 10 ** (-.4 * m)]; });
W.image = U => {
  const a = U.canvas('From the side: light from three of the stars', 512, 512), b = U.canvas('What falls on the card, seen from behind it'), F = 100, SIZE = 72, N = 256, MIN = .7;
  U.slider('w', 'Width of the opening', 2, 50, 1, 30, x => x + ' mm'); U.slider('d', 'Distance of the card', 50, 150, 1, 78, x => x + ' mm');
  U.choice('lens', [[1, 'Lens in the opening'], [0, 'No lens']], 1); U.choice('half', [[0, 'Whole opening'], [1, 'Upper half covered']], 0);
  U.draw = () => {
    const { w, d, lens, half } = U.v, k = lens ? 1 - d / F : 1, r = w / 2 * Math.abs(k), I = new Float64Array(N * N), g = pen(a), X = x => 170 + x * 2.05, Y = y => 256 - y * 4.6;
    for (const [tx, ty, f] of PLOUGH) {
      const R = Math.max(r, MIN), cx = -d * tx, cy = -d * ty, hit = [];
      for (let j = 0; j < N; j++) { const v = ((j + .5) / N - .5) * SIZE - cy; if (Math.abs(v) > R || (half && r > MIN && v * Math.sign(k) > 0)) continue;
        for (let i = 0; i < N; i++) { const u = ((i + .5) / N - .5) * SIZE - cx; if (u * u + v * v <= R * R) hit.push(j * N + i); } }
      const area = Math.PI * R * R / (half && r > MIN ? 2 : 1); for (const p of hit) I[p] += f / area;      // the star's light, spread over its spot
    }
    Lab.image(b, I, N, N, { map: 'gray', f: t => t ** .6, smooth: true });
    for (const [t, col] of [[.16, COL.red], [0, COL.gold], [-.16, COL.blue]]) for (let i = 0; i < 7; i++) { const q = (i / 3 - 1) * w / 2; if (half && q > 0) continue; seg(g, [[X(-85), Y(q + 85 * t)], [X(0), Y(q)], [X(d), Y(k * q - d * t)]], col, 1.5); }
    for (const s of [1, -1]) seg(g, [[X(0), Y(s * w / 2)], [X(0), Y(s * 52)]], COL.ink, 6); if (half) seg(g, [[X(0), Y(0)], [X(0), Y(52)]], COL.ink, 6);
    if (lens) { const h = Y(-w / 2) - 256; g.beginPath(); g.moveTo(X(0), 256 - h); g.quadraticCurveTo(X(0) + 26, 256, X(0), 256 + h); g.quadraticCurveTo(X(0) - 26, 256, X(0), 256 - h); g.fillStyle = 'rgba(122,165,255,.25)'; g.fill(); g.strokeStyle = COL.blue; g.lineWidth = 2; g.stroke(); }
    seg(g, [[X(d), Y(36)], [X(d), Y(-36)]], COL.ink, 4); text(g, 'opening', X(0) + 10, 36); text(g, 'card', X(d), Y(-36) + 26, COL.ink, 'center'); g.textAlign = 'left';
    const share = w * w / 2500 * (half ? .5 : 1) * 100;
    U.read({ 'Light let in': (share < 1 ? share.toFixed(2) : share.toFixed(0)) + '% of the widest opening', 'Each star makes a spot': r * 2 < .05 ? 'as small as a point' : (2 * r).toFixed(1) + ' mm wide' });
  };
};

// Which way is quickest from a lamp in air to a target in glass? Centimetres and picoseconds
W.quickest = U => {
  const a = U.canvas('One possible way from the lamp to the target'), b = U.canvas('Time taken, for every place of entry'), L = 15.35, c = .0299792, way = (x, n) => (Math.hypot(x, 10) + n * Math.hypot(L - x, 10)) / c;
  U.slider('x', 'Place where the light enters', 0, L, .01, 7.67, x => x.toFixed(1) + ' cm'); U.slider('n', 'Refractive index of the lower material', 1, 2.5, .01, 1.5, x => x.toFixed(2));
  const best = n => { let lo = 0, hi = L; for (let i = 0; i < 60; i++) { const p = lo + (hi - lo) / 3, q = hi - (hi - lo) / 3; if (way(p, n) < way(q, n)) hi = q; else lo = p; } return (lo + hi) / 2; };
  U.button('Show the quickest way', () => { U.set_x(best(U.v.n)); U.update(); });
  U.draw = () => {
    const { x, n } = U.v, g = pen(a), X = u => 74 + u * 23.5, Y = v => 256 - v * 21.5, t = way(x, n), m = best(n), near = Math.abs(x - m) < .06;
    g.fillStyle = `rgba(122,165,255,${(.05 + .16 * (n - 1)).toFixed(3)})`; g.fillRect(0, 256, 512, 256); seg(g, [[0, 256], [512, 256]], COL.mute, 2);
    g.setLineDash([7, 7]); seg(g, [[X(x), 130], [X(x), 382]], COL.mute, 1.5); g.setLineDash([]);
    seg(g, [[X(0), Y(10)], [X(x), 256], [X(L), Y(-10)]], near ? COL.teal : COL.gold, 4); dot(g, X(0), Y(10), 10, COL.gold); dot(g, X(L), Y(-10), 8, COL.ink); text(g, 'lamp', X(0) + 18, Y(10) + 6); text(g, 'target', X(L) - 16, Y(-10) + 8, COL.ink, 'right'); text(g, 'air', 496, 236, COL.mute, 'right'); text(g, 'n = ' + n.toFixed(2), 16, 286, COL.mute);
    const h = pen(b), lo = way(m, n), hi = Math.max(way(0, n), way(L, n)), P = u => 40 + u / L * 440, Q = v => 420 - (v - lo) / (hi - lo) * 340, pts = []; for (let i = 0; i <= 120; i++) pts.push([P(i * L / 120), Q(way(i * L / 120, n))]);
    seg(h, pts, COL.ink, 3); seg(h, [[40, 450], [480, 450]], COL.mute, 1.5); dot(h, P(x), Q(t), 11, near ? COL.teal : COL.gold); text(h, 'place of entry', 260, 484, COL.mute, 'center'); text(h, 'more time', 40, 40, COL.mute); h.textAlign = 'left';
    const s1 = x / Math.hypot(x, 10), s2 = (L - x) / Math.hypot(L - x, 10);
    U.read({ 'Time taken': t.toFixed(1) + ' ps', 'Slower than the quickest by': (t - lo).toFixed(1) + ' ps', 'sin θ₁': s1.toFixed(3), 'n sin θ₂': (n * s2).toFixed(3) });
  };
};
}
