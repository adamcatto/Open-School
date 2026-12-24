{
const { W, pen, COL, P } = Lab;

// Nine masses on a row with fixed ends. Below, the same motion told as nine waves, each a spring of its own.
W.rowwaves = U => {
  U.cols(1); const a = U.canvas('The row. Click or tap to pluck a mass', 760, 250, 'draw'), b = U.canvas('The same motion as nine waves. Bar: energy in the wave. Dot: how far the wave is swung', 760, 270);
  const N = 9, KAP = 1, dt = .02, LAM = 3; let y = new Float64Array(N), v = new Float64Array(N);
  U.slider('m', 'Tie to the ground', 0, 1, .01, .15, x => x.toFixed(2)); U.slider('n', 'Number of half-waves', 1, 9, 1, 3);
  const S = (n, j) => Math.sqrt(2 / (N + 1)) * Math.sin(Math.PI * n * j / (N + 1)), w2 = n => U.v.m + 4 * KAP * Math.sin(Math.PI * n / 2 / (N + 1)) ** 2;
  const pluck = j => { y.fill(0); v.fill(0); y[j] = 1; U.update(); };
  U.button('Pluck one mass', () => pluck(2)); U.button('Start with a single wave', () => { v.fill(0); for (let j = 0; j < N; j++) y[j] = S(U.v.n, j + 1) * 1.6; U.update(); });
  U.choice('kind', [['plain', 'Plain springs'], ['stiff', 'A tie that stiffens']], 'plain');
  const X = j => 40 + j * 68; a.onpointerdown = e => pluck(Math.max(0, Math.min(N - 1, Math.round((P.at(a, e)[0] - 40) / 68) - 1))); pluck(2);
  const push = h => { const l = U.v.kind === 'stiff' ? LAM : 0; for (let j = 0; j < N; j++) v[j] += h * (KAP * ((y[j - 1] || 0) + (y[j + 1] || 0) - 2 * y[j]) - U.v.m * y[j] - l * y[j] ** 3); };
  U.loop(() => { for (let i = 0; i < 4; i++) { push(dt / 2); for (let j = 0; j < N; j++) y[j] += dt * v[j]; push(dt / 2); } U.draw(); });
  U.draw = () => {
    let g = pen(a); P.line(g, [[X(0), 125], [X(10), 125]], COL.line, 1.5); const pts = [[X(0), 125], ...Array.from(y, (h, j) => [X(j + 1), 125 - h * 100]), [X(10), 125]]; for (const [x, h] of pts.slice(1, -1)) P.line(g, [[x, 125], [x, h]], COL.line, 2); P.line(g, pts, COL.mute, 1.5); pts.slice(1, -1).forEach(([x, h]) => P.dot(g, x, h, 11, COL.blue)); for (const q of [0, 10]) P.dot(g, X(q), 125, 5, COL.mute);
    g = pen(b); const E = []; for (let n = 1; n <= N; n++) { let q = 0, p = 0; for (let j = 0; j < N; j++) { q += S(n, j + 1) * y[j]; p += S(n, j + 1) * v[j]; } const e = (p * p + w2(n) * q * q) / 2, x = 60 + (n - 1) * 80; E.push(e); const h = Math.min(205, e * 330); g.fillStyle = COL.blue; g.fillRect(x - 26, 235 - h, 22, h); P.line(g, [[x + 16, 40], [x + 16, 230]], COL.line, 2); P.dot(g, x + 16, 135 - Math.max(-95, Math.min(95, q * 75)), 8, COL.gold); P.text(g, n, x - 5, 260, COL.mute, 'center'); }
    P.line(g, [[24, 235], [740, 235]], COL.mute, 1); const top = E.indexOf(Math.max(...E)); U.read({ 'Most energy is in': `wave ${top + 1}`, 'Its share': (100 * E[top] / E.reduce((s, e) => s + e, 0)).toFixed(0) + '%', 'Its frequency': Math.sqrt(w2(top + 1)).toFixed(2) });
  };
};
}
