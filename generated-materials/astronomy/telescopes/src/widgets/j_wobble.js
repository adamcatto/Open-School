{
const { W, pen, COL } = Lab;
// Find the period of a hidden planet by folding the star's measured velocities
W.wobble = U => {
  U.cols(2); const a = U.canvas('Measured velocity of the star, night by night (m/s)', 640, 400), b = U.canvas('The same points, folded at your trial period', 640, 400), SPAN = 60;
  U.slider('p', 'Trial period', 2, 20, .01, 11, x => x.toFixed(2) + ' days'); U.slider('e', 'Error of each measurement', .2, 10, .1, 3, x => x.toFixed(1) + ' m/s'); U.slider('n', 'Nights observed', 6, 60, 1, 30);
  U.choice('s', [['A', 'Star A'], ['B', 'Star B'], ['C', 'Star C']], 'A');
  const S = { A: [55.8, 4.23, .4], B: [12, 15.3, 1], C: [1.2, 9.9, 2.2] }, r = Lab.rng(4), nights = Array.from({ length: SPAN }, (_, i) => [r(), i]).sort((x, y) => x[0] - y[0]).map(x => x[1] + .3 * r()), noise = nights.map(() => Lab.gauss(r));
  // best wave c0 + c1 sin + c2 cos at period p: normal equations by elimination
  const fit = (t, y, p) => { const M = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]; t.forEach((x, i) => { const q = [1, Math.sin(Lab.TAU * x / p), Math.cos(Lab.TAU * x / p), y[i]]; for (let j = 0; j < 3; j++) for (let k = 0; k < 4; k++) M[j][k] += q[j] * q[k]; });
    for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) if (i !== j) { const f = M[i][j] / M[j][j]; for (let k = 0; k < 4; k++) M[i][k] -= f * M[j][k]; } return M.map((m, j) => m[3] / m[j]); };
  U.draw = () => { const { p, e, n, s } = U.v, [K, P, ph] = S[s], t = nights.slice(0, n), y = t.map((x, i) => K * Math.sin(Lab.TAU * x / P + ph) + e * noise[i]), c = fit(t, y, p), wave = x => c[0] + c[1] * Math.sin(Lab.TAU * x / p) + c[2] * Math.cos(Lab.TAU * x / p), top = 1.15 * Math.max(...y.map(v => Math.abs(v) + e)), Y = v => 185 - 165 * v / top;
    const plot = (cv, T, xs, curve) => { const g = pen(cv), X = x => 60 + 560 * x / T; g.font = '500 20px Archivo, sans-serif'; g.strokeStyle = COL.line; g.beginPath(); g.moveTo(60, Y(0)); g.lineTo(620, Y(0)); g.stroke(); g.fillStyle = COL.mute; const u = top > 40 ? 40 : top > 15 ? 10 : top > 6 ? 5 : top > 2.5 ? 2 : 1; g.textAlign = 'right'; for (const v of [-u, 0, u]) g.fillText(v, 48, Y(v) + 7); g.textAlign = 'center'; for (let k = 0; k <= 4; k++) g.fillText((T * k / 4).toFixed(T > 30 ? 0 : 1), Math.min(600, X(T * k / 4)), 385);
      if (curve) { g.strokeStyle = COL.gold; g.beginPath(); for (let i = 0; i <= 200; i++) g.lineTo(X(T * i / 200), Y(curve(T * i / 200))); g.stroke(); }
      xs.forEach((x, i) => { g.strokeStyle = COL.blue; g.lineWidth = 2; g.beginPath(); g.moveTo(X(x), Y(y[i] - e)); g.lineTo(X(x), Y(y[i] + e)); g.stroke(); g.fillStyle = COL.blue; g.beginPath(); g.arc(X(x), Y(y[i]), 6, 0, 7); g.fill(); }); };
    plot(a, SPAN, t); plot(b, p, t.map(x => x % p), wave);
    const A = Math.hypot(c[1], c[2]), left = Math.sqrt(t.reduce((q, x, i) => q + (y[i] - wave(x)) ** 2, 0) / (n - 3));
    U.read({ 'Wobble of the best wave': A.toFixed(1) + ' m/s', 'Left over around that wave': left.toFixed(1) + ' m/s', 'Mass of such a planet, at least': (A / 28.43 * Math.cbrt(p / 365.25) * 317.8).toFixed(0) + ' Earths' }); };
};
}
