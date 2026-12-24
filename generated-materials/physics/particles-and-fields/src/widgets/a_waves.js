{
const { W, pen, COL, P, TAU, rng } = Lab;

// Electrons arrive one by one behind two slits. The slits are 7 (and each is 2.2) in units where the screen runs from -1 to 1
W.onebyone = U => {
  U.cols(1); const c = U.canvas('The screen, and below it how many landed in each strip', 700, 460), D = 7, A = 2.2, MARK = 1 / (2 * D), HALF = .013, X = x => 350 + x * 335, N = 2400;
  const sinc = z => Math.abs(z) < 1e-9 ? 1 : Math.sin(Math.PI * z) / (Math.PI * z), cdf = {};
  for (const s of ['two', 'one']) { const q = [0]; for (let i = 0; i < N; i++) { const x = (i + .5) / N * 2 - 1; q.push(q[i] + sinc(A * x) ** 2 * (s === 'two' ? Math.cos(Math.PI * D * x) ** 2 : 1)); } cdf[s] = q.map(v => v / q[N]); }
  let dots = [], run = false, r = rng(7), wait = 0;
  const land = s => { const u = r(), q = cdf[s]; let a = 0, b = N; while (b - a > 1) { const m = (a + b) >> 1; q[m] <= u ? a = m : b = m; } return [(a + (u - q[a]) / (q[b] - q[a])) / N * 2 - 1, r()]; };
  const fire = n => { for (let i = 0; i < n && dots.length < 20000; i++) dots.push(land(U.v.open)); U.update(); };
  U.choice('open', [['two', 'Both slits open'], ['one', 'One slit closed']], 'two', () => { dots = []; r = rng(7); U.update(); });
  U.button('Fire 1', () => fire(1)); U.button('Fire 100', () => fire(100)); const go = U.button('Keep firing', () => { run = !run; go.textContent = run ? 'Pause' : 'Keep firing'; }); U.button('Clear', () => { dots = []; U.update(); });
  for (let i = 0; i < 10; i++) dots.push(land('two'));
  U.loop(() => { if (run && ++wait % 2 === 0) fire(Math.max(1, Math.min(60, Math.round(dots.length * .03)))); });
  U.draw = () => {
    const g = pen(c), n = dots.length, B = 90, h = new Array(B).fill(0); let hit = 0; g.fillStyle = '#12141f'; g.fillRect(X(-1), 10, 670, 270);
    for (const m of [-MARK, MARK]) { g.fillStyle = 'rgba(255,125,119,.20)'; g.fillRect(X(m - HALF), 10, HALF * 670, 436); }
    g.fillStyle = COL.ink; const z = n < 200 ? 5 : n < 2000 ? 3 : 2; for (const [x, y] of dots) { g.fillRect(X(x) - z / 2, 12 + y * 264, z, z); h[Math.min(B - 1, (x + 1) / 2 * B | 0)]++; if (Math.abs(Math.abs(x) - MARK) < HALF) hit++; }
    const top = Math.max(4, ...h); g.fillStyle = COL.blue; h.forEach((v, i) => g.fillRect(X(-1) + i * 670 / B, 446 - v / top * 150, 670 / B - 1, v / top * 150));
    P.line(g, [[X(-1), 446], [X(1), 446]], COL.mute, 1.5);
    U.read({ 'Electrons so far': n.toLocaleString('en-GB'), 'Landed in the two marked strips': hit + (n >= 100 ? ` (${(100 * hit / n).toFixed(1)}%)` : '') });
  };
};

// A family of paths x(t) = parabola + s sin(pi t / T). The action grows as s squared, so the arrow turns by K s^2
W.allpaths = U => {
  const a = U.canvas('Ways to throw a ball up and catch it. Height goes up, time goes right'), b = U.canvas('Arrows of the bright paths, tip to tail'), HALF = .15, M = 31;
  U.slider('s', 'Which paths to add up', -1, 1, .01, .62, x => Math.abs(x) < .005 ? 'the best one and its neighbours' : Math.abs(x * 3).toFixed(1) + ' m ' + (x > 0 ? 'above' : 'below') + ' the best'); U.slider('K', 'Extra action of the outermost path', 0, 2, .02, 1.7, x => (10 ** x).toFixed(0) + ' ħ');
  U.draw = () => {
    const { s, K } = U.v, k = 10 ** K, X = t => 30 + t * 452, Y = h => 470 - h * 50, way = q => Array.from({ length: 41 }, (_, i) => { const t = i / 40; return [X(t), Y(19.6 * t * (1 - t) + 3 * q * Math.sin(Math.PI * t))]; });
    let g = pen(a); for (let i = -12; i <= 12; i++) P.line(g, way(i / 12), '#343848', 1.3); for (let i = -4; i <= 4; i++) P.line(g, way(s + i / 4 * HALF), COL.blue, 1.8); P.line(g, way(0), COL.ink, 2, [7, 7]); P.text(g, 'best path (dashed)', 256, Y(4.9) - 12 < 40 ? 40 : 500, COL.ink, 'center', 17); for (const t of [0, 1]) P.dot(g, X(t), Y(0), 8, COL.gold);
    g = pen(b); const z = [[0, 0]]; for (let i = 0; i < M; i++) { const q = s + (i / (M - 1) * 2 - 1) * HALF, f = k * q * q, [x, y] = z[i]; z.push([x + Math.cos(f), y - Math.sin(f)]); }
    const xs = z.map(p => p[0]), ys = z.map(p => p[1]), w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys), S = 430 / M, ox = 256 - S * (Math.min(...xs) + w / 2), oy = 240 - S * (Math.min(...ys) + h / 2), Q = z.map(([x, y]) => [ox + S * x, oy + S * y]), [e0, e1] = [Q[0], Q[M]];
    for (let i = 0; i < M; i++) P.arrow(g, ...Q[i], Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1], COL.blue, 2, 8);
    P.arrow(g, ...e0, e1[0] - e0[0], e1[1] - e0[1], COL.red, 5, 20); P.text(g, 'red: the sum', 256, 500, COL.red, 'center', 17);
    const len = Math.hypot(z[M][0], z[M][1]) / M; U.read({ 'Length of the sum': (len * 100).toFixed(0) + '% of the most possible', 'These arrows differ by up to': (k * ((Math.abs(s) + HALF) ** 2 - Math.max(0, Math.abs(s) - HALF) ** 2) / TAU).toFixed(1) + ' turns' });
  };
};

// Waves of different momentum, added. The weights are a bell curve of width d (standard deviation of the probability)
W.squeeze = U => {
  U.cols(1); const a = U.canvas('Nine of the waves, each with its own momentum. A stronger line counts for more', 700, 330), b = U.canvas('All the waves added up', 700, 210), X = x => 350 + x * 25;
  U.slider('d', 'Spread of momentum, Δp', .06, 1.2, .02, .3, x => x.toFixed(2) + ' ħ per unit'); U.slider('k', 'Average momentum', 2, 8, .1, 5, x => x.toFixed(1) + ' ħ per unit');
  U.draw = () => {
    const { d, k } = U.v; let g = pen(a); P.line(g, [[X(0), 4], [X(0), 326]], COL.gold, 1.5, [5, 6]);
    for (let i = -4; i <= 4; i++) { const q = k + i / 2 * d, p = []; for (let x = -14; x <= 14; x += .04) p.push([X(x), 165 + i * 36 - 14 * Math.cos(q * x)]); g.globalAlpha = .22 + .78 * Math.exp(-(i * i) / 16); P.line(g, p, COL.blue, 1 + 1.6 * Math.exp(-(i * i) / 16)); g.globalAlpha = 1; }
    g = pen(b); const s = 1 / (2 * d), p = [], e = [], f = []; for (let x = -14; x <= 14; x += .03) { const v = Math.exp(-x * x / (4 * s * s)); p.push([X(x), 105 - 90 * v * Math.cos(k * x)]); e.push([X(x), 105 - 90 * v]); f.push([X(x), 105 + 90 * v]); }
    P.line(g, e, COL.mute, 1.3, [5, 5]); P.line(g, f, COL.mute, 1.3, [5, 5]); P.line(g, p, COL.red, 2.4);
    U.read({ 'Spread in place, Δx': s.toFixed(2) + ' units', 'Spread of momentum, Δp': d.toFixed(2) + ' ħ per unit', 'Δx times Δp': (s * d).toFixed(2) + ' ħ' });
  };
};
}
