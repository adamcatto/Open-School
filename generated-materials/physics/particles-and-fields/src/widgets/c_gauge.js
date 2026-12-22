{
const { W, pen, COL, P, TAU } = Lab, wrap = a => a - TAU * Math.round(a / TAU);

// Arrows on a grid, a connection on the links. Ax[j][i] joins (i, j) to (i + 1, j)
W.gauge = U => {
  U.cols(1); const c = U.canvas('Arrows, links (bars) and field (shaded squares). Tap an arrow to move only its zero', 700, 560, 'draw'), n = 11, R = Lab.rng(7), s = 50, id = (i, j) => j * n + i;
  let th = new Float64Array(n * n), ax = new Float64Array(n * n), ay = new Float64Array(n * n), flux = 0;
  U.slider('F', 'A real field through the middle', 0, 6.2, .1, 0, x => x.toFixed(1));
  // adding flux changes the links by a vortex-shaped connection and leaves the choice of zeros alone
  const addFlux = d => { const m = (n - 1) / 2, rad = 2.2, k = (x, y) => { const r2 = x * x + y * y; return d / TAU / Math.max(r2, rad * rad); }; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = i - m, y = j - m; ax[id(i, j)] -= y * k(x + .5, y); ay[id(i, j)] += x * k(x, y + .5); } };
  const turn = (i, j, a) => { th[id(i, j)] += a; ax[id(i, j)] -= a; ay[id(i, j)] -= a; if (i) ax[id(i - 1, j)] += a; if (j) ay[id(i, j - 1)] += a; };
  U.on = k => { if (k === 'F') { addFlux(U.v.F - flux); flux = U.v.F; } };
  U.button('Scramble the zeros', () => { for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) turn(i, j, (R() - .5) * TAU); U.update(); });
  U.button('Let the arrows settle', () => { for (let q = 0; q < 400; q++) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { let x = 0, y = 0; const add = a => { x += Math.cos(a); y += Math.sin(a); }; if (i < n - 1) add(th[id(i + 1, j)] - ax[id(i, j)]); if (i) add(th[id(i - 1, j)] + ax[id(i - 1, j)]); if (j < n - 1) add(th[id(i, j + 1)] - ay[id(i, j)]); if (j) add(th[id(i, j - 1)] + ay[id(i, j - 1)]); th[id(i, j)] = Math.atan2(y, x); } U.update(); });
  U.button('Start again', () => { th.fill(0); ax.fill(0); ay.fill(0); addFlux(flux); U.update(); });
  c.onpointerdown = e => { const [x, y] = P.at(c, e), i = Math.round((x - 100) / s), j = Math.round((530 - y) / s); if (i >= 0 && i < n && j >= 0 && j < n) { turn(i, j, TAU / 8); U.update(); } };
  U.draw = () => {
    const g = pen(c), X = i => 100 + i * s, Y = j => 530 - j * s; let naive = 0, real = 0, sum = 0;
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const f = wrap(ax[id(i, j)] + ay[id(i + 1, j)] - ax[id(i, j + 1)] - ay[id(i, j)]); sum += f; g.fillStyle = f > 0 ? `rgba(230,171,60,${Math.min(.9, f * 1.6)})` : `rgba(122,165,255,${Math.min(.9, -f * 1.6)})`; g.fillRect(X(i) + 3, Y(j + 1) + 3, s - 6, s - 6); }
    const link = (x, y, a, d) => { const w = wrap(a), l = Math.abs(w) / Math.PI * 17; P.line(g, d ? [[x, y - l], [x, y + l]] : [[x - l, y], [x + l, y]], w > 0 ? COL.gold : COL.blue, 4); };
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      if (i < n - 1) { P.line(g, [[X(i), Y(j)], [X(i + 1), Y(j)]], COL.line, 1); const d = th[id(i + 1, j)] - th[id(i, j)], a = ax[id(i, j)]; link(X(i) + s / 2, Y(j), a, 0); naive += 1 - Math.cos(d); real += 1 - Math.cos(d - a); }
      if (j < n - 1) { P.line(g, [[X(i), Y(j)], [X(i), Y(j + 1)]], COL.line, 1); const d = th[id(i, j + 1)] - th[id(i, j)], a = ay[id(i, j)]; link(X(i), Y(j) - s / 2, a, 1); naive += 1 - Math.cos(d); real += 1 - Math.cos(d - a); } }
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = th[id(i, j)] + TAU / 4, x = 15 * Math.cos(a), y = -15 * Math.sin(a); P.arrow(g, X(i) - x, Y(j) - y, 2 * x, 2 * y, COL.ink, 2.6, 11); }
    U.read({ 'Energy without the links': naive.toFixed(2), 'Energy with the links': real.toFixed(2), 'Field, summed over all squares': (Math.abs(sum) < .005 ? 0 : sum).toFixed(2) });
  };
};

// Two-dimensional gauge theory with one phase per link, Metropolis updates
W.lattice = U => {
  const n = 40, a = U.canvas('Turn of an arrow round each square'), b = U.canvas('Average of a loop against its area'), R = Lab.rng(3), ux = new Float64Array(n * n), uy = new Float64Array(n * n), F = new Float32Array(n * n), id = (i, j) => ((j + n) % n) * n + (i + n) % n;
  const loops = [[1, 1], [1, 2], [2, 2], [2, 3], [3, 3], [3, 4]]; let sum = loops.map(() => 0), cnt = 0, wait = 60, last = 0;
  U.slider('g', 'Coupling g²', .15, 3, .05, .6, x => x.toFixed(2)); U.on = () => { sum = loops.map(() => 0); cnt = 0; wait = 60; }; U.button('Start hot', () => { for (let k = 0; k < n * n; k++) { ux[k] = R() * TAU; uy[k] = R() * TAU; } U.on(); });
  const plaq = (i, j) => ux[id(i, j)] + uy[id(i + 1, j)] - ux[id(i, j + 1)] - uy[id(i, j)];
  const sweep = () => { const B = 1 / U.v.g, w = Math.min(Math.PI, 1.6 * Math.sqrt(U.v.g)); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) for (const [u, p, q] of [[ux, plaq(i, j), plaq(i, j - 1)], [uy, plaq(i - 1, j), plaq(i, j)]]) {
    const P1 = u === uy ? plaq(i - 1, j) : p, Q1 = u === uy ? plaq(i, j) : q, d = (R() - .5) * 2 * w, dS = B * (Math.cos(P1) - Math.cos(P1 + d) + Math.cos(Q1) - Math.cos(Q1 - d)); if (dS <= 0 || R() < Math.exp(-dS)) u[id(i, j)] += d; } };
  const bessel = (k, x) => { let s = 0; for (let q = 0; q < 400; q++) s += Math.exp(x * Math.cos((q + .5) / 400 * Math.PI) - x) * Math.cos(k * (q + .5) / 400 * Math.PI); return s; };
  U.loop(t => { sweep(); sweep(); if (wait > 0) wait--; else { cnt++; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) F[id(i, j)] = plaq(i, j); loops.forEach(([p, q], k) => { let s = 0; for (let j = 0; j < n; j += 2) for (let i = 0; i < n; i += 2) { let f = 0; for (let y = 0; y < q; y++) for (let x = 0; x < p; x++) f += F[id(i + x, j + y)]; s += Math.cos(f); } sum[k] += s / (n * n / 4); }); } if (t - last > 90) { last = t; U.draw(); } });
  U.draw = () => {
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) F[id(i, j)] = wrap(plaq(i, j)); Lab.image(a, F, n, n, { lo: -Math.PI, hi: Math.PI, map: 'div' });
    const g = pen(b), w = bessel(1, 1 / U.v.g) / bessel(0, 1 / U.v.g), X = A => 60 + A * 34, Y = v => 40 - Math.log10(Math.max(v, 1e-5)) * 130; for (let d = 0; d <= 3; d++) { P.line(g, [[60, 40 + d * 130], [500, 40 + d * 130]], COL.line, 1); P.text(g, ['1', '1/10', '1/100', '1/10³'][d], 54, 46 + d * 130, COL.mute, 'right', 15); }
    for (const A of [0, 4, 8, 12]) P.text(g, A, X(A), 470, COL.mute, 'center'); P.text(g, 'area of the loop (squares)', 280, 496, COL.mute, 'center'); g.save(); g.beginPath(); g.rect(60, 20, 450, 425); g.clip(); P.line(g, [[X(0), Y(1)], [X(12.6), Y(1) - 12.6 * Math.log10(w) * 130]], COL.mute, 2, [6, 6]);
    if (cnt) loops.forEach(([p, q], k) => { const v = sum[k] / cnt; if (v > 0) P.dot(g, X(p * q), Y(v), 8, COL.red); }); g.restore();
    U.read({ 'One square, measured': cnt ? (sum[0] / cnt).toFixed(3) : 'settling', 'One square, exact': w.toFixed(3), 'Energy per length of string': (-Math.log(w)).toFixed(3), 'Fields averaged': cnt });
  };
};

// Cooling through a phase transition: a field with a direction at each point
W.quench = U => {
  const n = 160, a = U.canvas('The field. Colour is direction, dark is zero'), b = U.canvas('Number of knots against time'), D = a.getContext('2d').createImageData(n, n), tmp = document.createElement('canvas'); tmp.width = tmp.height = n;
  let u = new Float32Array(n * n), v = new Float32Array(n * n), p = new Float32Array(n * n), q = new Float32Array(n * n), t = 0, seed = 1, R = Lab.rng(1), log = [], knots = [];
  U.slider('tau', 'Time taken to cool', 5, 150, 5, 20); const hot = () => { R = Lab.rng(seed++); for (let i = 0; i < n * n; i++) { u[i] = .05 * (R() - .5); v[i] = .05 * (R() - .5); } t = 0; log = []; }; U.button('Cool a new universe', hot); U.on = hot; hot();
  const step = () => { const dt = .2, e = Math.min(1, -1 + 2 * t / U.v.tau); for (let j = 0; j < n; j++) { const s = (j + n - 1) % n * n, m = (j + 1) % n * n, r = j * n; for (let i = 0; i < n; i++) { const l = (i + n - 1) % n, h = (i + 1) % n, k = r + i, x = u[k], y = v[k], f = e - x * x - y * y; p[k] = x + dt * (u[r + l] + u[r + h] + u[s + i] + u[m + i] - 4 * x + f * x) + .012 * (R() - .5); q[k] = y + dt * (v[r + l] + v[r + h] + v[s + i] + v[m + i] - 4 * y + f * y) + .012 * (R() - .5); } } [u, p] = [p, u]; [v, q] = [q, v]; t += dt; };
  const find = () => { knots = []; const A = k => Math.atan2(v[k], u[k]); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const i1 = (i + 1) % n, j1 = (j + 1) % n, z = [A(j * n + i), A(j * n + i1), A(j1 * n + i1), A(j1 * n + i)]; let w = 0; for (let k = 0; k < 4; k++) w += wrap(z[(k + 1) % 4] - z[k]); if (Math.abs(w) > 3) knots.push([i + 1, j + 1, w > 0]); } };
  let fr = 0; U.loop(() => { if (t > 1500) return; for (let k = 0; k < (t > 200 ? 8 : 3); k++) step(); if (fr++ % 2 === 0) U.draw(); });
  U.draw = () => {
    find(); if (t > U.v.tau * .6 && t > 3) log.push([t, knots.length]);
    for (let k = 0; k < n * n; k++) { const h = Math.atan2(v[k], u[k]), m = Math.min(1, Math.hypot(u[k], v[k])) * 255; for (let c = 0; c < 3; c++) D.data[4 * k + c] = m * (.5 + .42 * Math.cos(h - c * TAU / 3)); D.data[4 * k + 3] = 255; }
    tmp.getContext('2d').putImageData(D, 0, 0); let g = pen(a); const s = 512 / n; g.imageSmoothingEnabled = true; g.drawImage(tmp, 0, 0, 512, 512); const cold = t > U.v.tau * .7;
    if (cold) { for (let j = 8; j < n; j += 16) for (let i = 8; i < n; i += 16) { const k = j * n + i, x = 13 * u[k], y = 13 * v[k]; P.arrow(g, i * s - x, j * s - y, 2 * x, 2 * y, 'rgba(255,255,255,.8)', 1.8, 8); } for (const [i, j, w] of knots) { P.dot(g, i * s, j * s, 6, '#000'); P.ring(g, i * s, j * s, 6, '#fff', 2); if (w) P.dot(g, i * s, j * s, 2.5, '#fff'); } }
    g = pen(b); const X = x => 60 + Math.log10(Math.max(x, 3) / 3) / 2.7 * 435, Y = y => 440 - Math.log10(Math.max(y, .8) / .8) / 3 * 400; for (const y of [1, 10, 100]) { P.line(g, [[60, Y(y)], [500, Y(y)]], COL.line, 1); P.text(g, y, 52, Y(y) + 6, COL.mute, 'right'); } for (const x of [10, 100, 1000]) P.text(g, x, X(x), 470, COL.mute, 'center'); P.text(g, 'time', 280, 496, COL.mute, 'center'); P.line(g, log.map(([x, y]) => [X(x), Y(y)]), COL.violet, 3);
    U.read({ 'Time': t.toFixed(0), 'Temperature': t < U.v.tau / 2 ? 'hot: the field is about zero' : t < U.v.tau ? 'falling off the hill' : 'cold', 'Knots (ring), opposite knots (dot in ring)': cold ? knots.filter(k => !k[2]).length + ' and ' + knots.filter(k => k[2]).length : 'not yet' });
  };
};
}
