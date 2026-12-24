{
const { W, pen, COL, P } = Lab;

// Matter thins out and the energy of empty space does not. x is that energy in units of the measured one, matter is kept as it is
W.expand = U => {
  const a = U.canvas('Energy per cubic metre', 512, 400), b = U.canvas('Size of the universe against time', 512, 400), M = .315, L = .685, T = 977.8 / 67.4;
  U.slider('x', 'Energy of empty space', 0, 10, .5, 1, x => x === 1 ? 'as measured' : x + ' × measured'); U.slider('s', 'Size (today = 1)', .1, 2, .01, 1, x => x.toFixed(2));
  // time in thousand million years, summed in the variable s^(3/2), in which the start is smooth
  const time = (s, x) => { const n = 200, h = s ** 1.5 / n; let q = 0; for (let i = 0; i < n; i++) { const w = (i + .5) * h; q += h * 2 / 3 / Math.sqrt(M + L * x * w * w); } return T * q; };
  U.draw = () => {
    const { x, s } = U.v, k = 3.5 / L, m = k * M / s ** 3, v = 3.5 * x, turn = x ? (M / 2 / L / x) ** (1 / 3) : 0; let g = pen(a); const X = q => 50 + 225 * q, Y = e => 350 - 8 * e;
    P.line(g, [[50, 20], [50, 350], [500, 350]], COL.mute, 1.5); for (const e of [0, 20, 40]) P.text(g, e, 42, Y(e) + 5, COL.mute, 'right'); for (const q of [1, 2]) P.text(g, q, X(q), 370, COL.mute, 'center'); P.text(g, 'size of the universe', 275, 392, COL.mute, 'center'); P.text(g, 'in proton masses', 490, 40, COL.mute, 'right');
    const p = []; for (let q = .3; q <= 2; q += .01) if (k * M / q ** 3 < 41) p.push([X(q), Y(k * M / q ** 3)]); P.line(g, p, COL.blue, 3); P.text(g, 'matter', X(.42), Y(26), COL.blue); P.line(g, [[50, Y(v)], [500, Y(v)]], COL.violet, 3); P.text(g, 'empty space', 498, Y(v) - 10, COL.violet, 'right');
    P.line(g, [[X(s), 20], [X(s), 350]], COL.line, 1.5); if (m < 41) P.dot(g, X(s), Y(m), 8, COL.blue); P.dot(g, X(s), Y(v), 8, COL.violet);
    g = pen(b); const X2 = t => 50 + 16 * t, Y2 = q => 350 - 160 * q; P.line(g, [[50, 20], [50, 350], [500, 350]], COL.mute, 1.5); for (const q of [1, 2]) { P.line(g, [[50, Y2(q)], [500, Y2(q)]], COL.line, 1); P.text(g, q, 42, Y2(q) + 5, COL.mute, 'right'); } for (const t of [0, 10, 20]) P.text(g, t, X2(t), 370, COL.mute, 'center'); P.text(g, 'thousand million years', 275, 392, COL.mute, 'center');
    const curve = (z, c, w) => { const r = []; for (let q = .02; q <= 2.001; q += .03) { const t = time(q, z); if (t < 28) r.push([X2(t), Y2(q)]); } P.line(g, r, c, w); }; if (x !== 1) curve(1, COL.mute, 1.5); curve(x, COL.violet, 3.5);
    if (turn && turn < 2) { P.ring(g, X2(time(turn, x)), Y2(turn), 8, COL.ink, 2); } P.dot(g, X2(time(s, x)), Y2(s), 9, COL.violet); P.text(g, 'ring: from here on it speeds up', 492, 336, COL.ink, 'right');
    U.read({ 'Matter': m < 100 ? m.toFixed(1) : m.toFixed(0), 'Empty space': v.toFixed(1), 'Time since the start': time(s, x).toFixed(1) + ' thousand million years', 'Expansion': !x || s < turn - .005 ? 'slowing down' : 'speeding up', 'Speeds up from size': x ? turn.toFixed(2) : 'never' });
  };
};

// The self-coupling of the Higgs field followed up in energy, with the equations of vacuum.py
W.vacrun = U => {
  const a = U.canvas('Self-coupling λ of the Higgs field, against energy', 640, 440); U.cols(1);
  U.slider('t', 'Strength of the top quark', -6, 6, .5, 0, x => x === 0 ? 'as measured' : (x > 0 ? '+' : '−') + Math.abs(x) + '%'); U.slider('h', 'Mass of the Higgs boson', 110, 140, .5, 125, x => x + ' GeV');
  U.button('Measured values', () => { U.set_t(0); U.set_h(125); U.update(); });
  const beta = y => { const [p, w, c, t, l] = y, k = 1 / (16 * Math.PI ** 2); return [41 / 6 * p ** 3, -19 / 6 * w ** 3, -7 * c ** 3, t * (4.5 * t * t - 17 / 12 * p * p - 2.25 * w * w - 8 * c * c), 24 * l * l - 6 * t ** 4 + .375 * (2 * w ** 4 + (p * p + w * w) ** 2) + l * (12 * t * t - 9 * w * w - 3 * p * p)].map(q => q * k); };
  const add = (y, d, h) => y.map((q, i) => q + h * d[i]), run = (t, h) => { let y = [.358, .648, 1.1645, .9359 * (1 + t / 100), .1258 * (h / 125.13) ** 2], L = Math.log(173); const out = [[L / Math.LN10, y[4]]], n = 300, d = (Math.log(1.22e19) - L) / n; for (let i = 0; i < n; i++) { const k1 = beta(y), k2 = beta(add(y, k1, d / 2)), k3 = beta(add(y, k2, d / 2)), k4 = beta(add(y, k3, d)); y = y.map((q, j) => q + d / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j])); L += d; out.push([L / Math.LN10, y[4]]); } return out; };
  U.draw = () => {
    const { t, h } = U.v, r = run(t, h), g = pen(a), X = e => 62 + 32.4 * (e - 2), Y = l => 235 - 1150 * l, neg = r.find(q => q[1] < 0); g.font = '500 18px Archivo, sans-serif'; g.fillStyle = 'rgba(255,125,119,.10)'; g.fillRect(62, Y(0), 560, 400 - Y(0));
    P.line(g, [[62, Y(0)], [622, Y(0)]], COL.ink, 1.5); P.line(g, [[62, 14], [62, 400]], COL.line, 1.5); for (const l of [-.1, 0, .1]) P.text(g, String(l).replace('-', '−'), 54, Y(l) + 6, COL.mute, 'right'); for (const [e, s] of [[4, '10⁴'], [8, '10⁸'], [12, '10¹²'], [16, '10¹⁶']]) P.text(g, s, X(e), 426, COL.mute, 'center'); P.text(g, 'energy (GeV)', 622, 28, COL.mute, 'right'); P.text(g, 'below zero: a deeper valley far out', 78, 386, COL.red);
    const cut = q => q.filter(z => Y(z[1]) > 8 && Y(z[1]) < 400).map(z => [X(z[0]), Y(z[1])]); if (t || h !== 125) P.line(g, cut(run(0, 125)), COL.mute, 2); P.line(g, cut(r), COL.violet, 5); if (neg) P.dot(g, X(neg[0]), Y(0), 10, COL.red);
    U.read({ 'Starts at': r[0][1].toFixed(3), 'Crosses zero at': neg ? '10^' + neg[0].toFixed(1) + ' GeV' : 'nowhere', 'At the Planck energy': r[r.length - 1][1].toFixed(3).replace('-', '−') });
  };
};
}
