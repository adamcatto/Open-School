{
const { W, pen, COL, P } = Lab;

// Two balls (masses 1 and 2) joined by a spring. Break one symmetry at a time and see which total is lost
W.symmetry = U => {
  U.cols(1); const a = U.canvas('Two balls and a spring', 700, 170), b = U.canvas('Total momentum and total energy', 700, 330), END = 12, N = 2400, h = END / N, K = 3, LEN = 1.6; let run, t = 0, last = 0, hold = 0, go = true;
  const stiff = (t, kind) => K * (kind === 'time' ? 1 + .12 * t : 1);
  const rate = (t, [x, y, v, w], kind) => { const F = stiff(t, kind) * (y - x - LEN); return [v, w, F - (kind === 'place' ? 2 * x : 0), -F / 2]; };
  const solve = () => {
    const kind = U.v.kind; let s = [0, 2.4, .5, .1]; run = [];
    for (let i = 0; i <= N; i++) {
      const T = i * h, [x, y, v, w] = s; run.push([x, y, v + 2 * w, v * v / 2 + w * w + stiff(T, kind) * (y - x - LEN) ** 2 / 2 + (kind === 'place' ? x * x : 0)]);
      const add = (k, f) => s.map((q, j) => q + f * k[j]), k1 = rate(T, s, kind), k2 = rate(T + h / 2, add(k1, h / 2), kind), k3 = rate(T + h / 2, add(k2, h / 2), kind), k4 = rate(T + h, add(k3, h), kind);
      s = s.map((q, j) => q + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]));
    }
    t = 0; hold = 0;
  };
  U.choice('kind', [['none', 'Same everywhere, always'], ['place', 'Tie one ball to a wall'], ['time', 'Let the spring grow stiffer']], 'none', () => { solve(); U.update(); });
  const pause = U.button('Pause', () => { go = !go; pause.textContent = go ? 'Pause' : 'Go on'; });
  const spring = (g, x0, x1, y, c, w) => { const n = 14, p = [[x0, y]]; for (let i = 1; i < n; i++) p.push([x0 + (x1 - x0) * i / n, y + (i % 2 ? 11 : -11)]); p.push([x1, y]); P.line(g, p, c, w); };
  solve();
  U.loop(now => { const dt = Math.min(.05, (now - last) / 1000); last = now; if (!go) return; if (t < END) t = Math.min(END, t + dt * 1.5); else if ((hold += dt) > 1.8) { t = 0; hold = 0; } U.draw(); });
  U.draw = () => {
    const i = Math.min(N, Math.round(t / h)), [x, y] = run[i], X = q => 150 + q * 82, kind = U.v.kind; let g = pen(a);
    if (kind === 'place') { P.line(g, [[24, 40], [24, 120]], COL.ink, 6); spring(g, 24, X(x), 80, COL.ink, 2.5); P.text(g, 'wall', 24, 150, COL.ink, 'center', 17); }
    spring(g, X(x), X(y), 80, COL.mute, kind === 'time' ? 2 + t / 3 : 2); P.dot(g, X(x), 80, 15, COL.blue); P.dot(g, X(y), 80, 21, COL.blue); P.text(g, 'mass 1', X(x), 124, COL.mute, 'center', 17); P.text(g, 'mass 2', X(y), 130, COL.mute, 'center', 17);
    g = pen(b); const wide = [2, 3].map(j => { let lo = 1e9, hi = -1e9; for (const r of run) { lo = Math.min(lo, r[j]); hi = Math.max(hi, r[j]); } return hi - lo; });
    [['Total momentum', 2, 95, 25], ['Total energy', 3, 290, 40]].forEach(([name, j, base, scale], k) => {
      const ok = wide[k] < 1e-3, c = ok ? COL.red : COL.blue, T = q => 30 + q / N * 640; P.line(g, [[30, base], [670, base]], COL.line, 1.5); const p = []; for (let q = 0; q <= i; q += 8) p.push([T(q), base - run[q][j] * scale]); p.push([T(i), base - run[i][j] * scale]);
      P.line(g, p, c, 4); P.dot(g, T(i), base - run[i][j] * scale, 7, c); P.text(g, name + (ok ? ': level' : ': not level'), 30, [26, 184][k], COL.ink, 'left', 18); P.text(g, '0', 20, base + 6, COL.mute, 'center', 16);
    });
    U.read({ 'Total momentum': run[i][2].toFixed(2).replace('-', '−'), 'Total energy': run[i][3].toFixed(2), 'Special place': kind === 'place' ? 'the wall' : 'none', 'Special time': kind === 'time' ? 'each moment differs' : 'none' });
  };
};
}
