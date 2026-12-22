{
const { W, pen, COL, P, TAU } = Lab;

// A row of springs, tied to the ground: the Klein-Gordon field in one dimension
W.ripple = U => {
  U.cols(1); const c = U.canvas('The field along a line. Click or tap to pluck it anywhere', 760, 330, 'draw'), N = 760, dt = .5; let f = new Float64Array(N), v = new Float64Array(N), t0 = 0, x0 = 380, t = 0;
  U.slider('m', 'Mass (stiffness of the tie)', 0, .3, .005, 0, x => x.toFixed(3)); U.slider('k', 'Wave number of the packet', .05, .8, .01, .25, x => x.toFixed(2));
  const clear = () => { f.fill(0); v.fill(0); t = 0; }, pluck = x => { clear(); x0 = x; for (let i = 0; i < N; i++) f[i] = Math.exp(-(((i - x) / 7) ** 2)); };
  const packet = () => { clear(); x0 = 130; const k = U.v.k, w = Math.sqrt(k * k + U.v.m ** 2); for (let i = 0; i < N; i++) { const e = .8 * Math.exp(-(((i - x0) / 45) ** 2)); f[i] = e * Math.cos(k * (i - x0)); v[i] = e * w * Math.sin(k * (i - x0)); } x0 += 90; };
  U.button('Pluck the middle', () => pluck(380)); U.button('Send a packet of waves', packet); U.button('Calm', clear); c.onpointerdown = e => pluck(P.at(c, e)[0]); pluck(380);
  const step = () => { const m2 = U.v.m ** 2; for (let i = 1; i < N - 1; i++) v[i] += dt * (f[i - 1] + f[i + 1] - 2 * f[i] - m2 * f[i]); for (let i = 1; i < N - 1; i++) f[i] += dt * v[i]; f[0] += dt * (f[1] - f[0]); f[N - 1] += dt * (f[N - 2] - f[N - 1]); t += dt; };
  U.loop(() => { for (let i = 0; i < 4; i++) step(); U.draw(); });
  U.draw = () => {
    const g = pen(c); P.line(g, [[0, 165], [760, 165]], COL.line, 1); for (const s of [-1, 1]) { const x = x0 + s * t; if (x > 0 && x < 760) P.line(g, [[x, 12], [x, 318]], COL.gold, 1.5, [5, 6]); } if (x0 + t < 700) P.text(g, 'light', x0 + t + 6, 26, COL.gold);
    P.line(g, Array.from(f, (q, i) => [i, 165 - q * 140]), COL.blue, 3);
    const { m, k } = U.v, w = Math.sqrt(k * k + m * m); U.read({ 'Lowest frequency possible': m.toFixed(3), 'Frequency of the packet': w.toFixed(3), 'Speed of the packet': (k / w * 100).toFixed(0) + '% of light speed' });
  };
};

// The dent round two sources with a carrier of given mass
W.force = U => {
  const a = U.canvas('The field around two sources, 8 fm across'), b = U.canvas('Energy against distance'), n = 128, A = new Float32Array(n * n), HC = 197.327;
  U.slider('m', 'Mass of the carrier', 0, 800, 5, 140, x => x + ' MeV'); U.slider('r', 'Distance between the sources', .5, 5, .05, 1.5, x => x.toFixed(2) + ' fm');
  U.draw = () => {
    const { m, r } = U.v, k = m / HC, V = d => Math.exp(-k * d) / d; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i + .5 - n / 2) / 16, y = (j + .5 - n / 2) / 16; A[j * n + i] = V(Math.max(.12, Math.hypot(x - r / 2, y))) + V(Math.max(.12, Math.hypot(x + r / 2, y))); }
    Lab.image(a, A, n, n, { lo: 0, hi: 5, f: t => Math.sqrt(t), smooth: true }); let g = a.getContext('2d'); for (const s of [-1, 1]) P.dot(g, 256 + s * r * 32, 256, 5, COL.blue);
    g = pen(b); const X = d => 50 + d * 88, Y = e => 60 + e * 190, curve = q => { const p = []; for (let d = .3; d <= 5.2; d += .05) p.push([X(d), Math.min(520, Y(Math.exp(-q * d) / d))]); return p; };
    P.line(g, [[50, 60], [508, 60]], COL.mute, 1); for (let d = 1; d <= 5; d++) P.text(g, d + ' fm', X(d), 46, COL.mute, 'center', 15); P.line(g, curve(0), COL.mute, 2, [6, 6]); P.line(g, curve(k), COL.red, 3.5); P.dot(g, X(r), Math.min(505, Y(V(r))), 9, COL.gold);
    P.text(g, 'dashed: massless carrier', 500, 470, COL.mute, 'right'); P.text(g, 'deeper: more strongly bound', 500, 495, COL.mute, 'right', 15);
    const share = Math.exp(-k * r); U.read({ 'Reach': m ? (HC / m).toFixed(2) + ' fm' : 'unlimited', 'Left of the massless strength': share < .0005 ? 'less than 0.1%' : (share * 100).toFixed(share < .1 ? 1 : 0) + '%', 'So at this distance': share > .5 ? 'they feel each other' : share > .05 ? 'they barely feel each other' : 'they hardly notice' });
  };
};

// A turn of 360 degrees is half a turn of the amplitude
W.spin = U => {
  const a = U.canvas('Where the spin points'), b = U.canvas('Its amplitude, on a strip with one twist'); let go = false;
  U.slider('q', 'Turned by', 0, 720, 1, 0, x => x + '°'); U.button('Turn', () => { go = !go; }); U.loop(() => { if (!go) return; U.set_q((U.v.q + 1.5) % 720); U.draw(); });
  const pr = (x, y, z, s = 170, tilt = .5) => [256 + x * s, 270 - (z * Math.cos(tilt) + y * Math.sin(tilt)) * s, y * Math.cos(tilt) - z * Math.sin(tilt)];
  U.draw = () => {
    const q = U.v.q * TAU / 360, amp = Math.cos(q / 2); let g = pen(a); P.ring(g, 256, 270, 170, COL.line, 2);
    const circ = Array.from({ length: 73 }, (_, i) => pr(Math.cos(i / 72 * TAU), Math.sin(i / 72 * TAU), 0)); P.line(g, circ, COL.mute, 1.5, [5, 6]);
    const e = pr(Math.cos(q - TAU / 4), Math.sin(q - TAU / 4), 0), o = pr(0, 0, 0), s0 = pr(0, -1, 0); P.dot(g, s0[0], s0[1], 5, COL.mute); P.arrow(g, o[0], o[1], e[0] - o[0], e[1] - o[1], COL.blue, 6, 24); P.text(g, `${(U.v.q / 360).toFixed(2)} turns`, 256, 494, COL.ink, 'center');
    g = pen(b); const M = 120, S = (u, w) => { const r = 1 + w * Math.cos(u / 2); return pr(r * Math.cos(u - TAU / 4), r * Math.sin(u - TAU / 4), w * Math.sin(u / 2), 158, .75); }, quads = [];
    for (let i = 0; i < M; i++) { const u = i / M * TAU, v = (i + 1) / M * TAU, p = [S(u, -.28), S(u, .28), S(v, .28), S(v, -.28)]; quads.push([p.reduce((s, z) => s + z[2], 0), p, i]); }
    quads.sort((x, y) => y[0] - x[0]); for (const [z, p, i] of quads) { g.fillStyle = i % 2 ? '#33405f' : '#2c3853'; g.beginPath(); p.forEach(([x, y]) => g.lineTo(x, y)); g.fill(); }
    for (const w of [-.28, .28]) P.line(g, Array.from({ length: 121 }, (_, i) => S(i / 120 * TAU, w)), COL.mute, 1.3);
    const c0 = S(q, 0), c1 = S(q, .28), home = S(0, .28); P.line(g, [S(0, -.28), S(0, .28)], COL.mute, 2); P.ring(g, home[0], home[1], 9, COL.mute, 2); P.arrow(g, c0[0], c0[1], c1[0] - c0[0], c1[1] - c0[1], amp < 0 ? COL.red : COL.gold, 5, 15); P.dot(g, c0[0], c0[1], 6, amp < 0 ? COL.red : COL.gold);
    U.read({ 'The arrow is': U.v.q % 360 === 0 ? 'back where it began' : `${U.v.q % 360}° round`, 'Overlap with the start': amp.toFixed(2).replace('-', '−'), 'In words': U.v.q === 360 ? 'the same arrow, the opposite sign' : U.v.q % 720 === 0 ? 'everything is as at the start' : amp < 0 ? 'the sign is reversed' : 'on the way' });
  };
};

// Three couplings, one line each
W.unify = U => {
  U.cols(1); const c = U.canvas('1 / strength of each force against energy', 760, 440), MZ = 91.19, a0 = [59.01, 29.59, 1 / .118], b0 = [41 / 10, -19 / 6, -7], col = [COL.gold, COL.teal, COL.red], name = ['hypercharge', 'weak', 'strong'];
  U.slider('M', 'Mass of the new particles', 2.5, 16, .1, 3, x => x < 5 ? (10 ** (x - 3)).toFixed(1) + ' TeV' : '10' + P.sup(x.toFixed(1)) + ' GeV');
  const sl = ['They add to hypercharge', 'to weak charge', 'to colour'].map((t, i) => U.slider('d' + i, t, 0, 6, 1 / 60, 0, x => '+' + x.toFixed(2)));
  const set = d => { d.forEach((x, i) => U['set_d' + i](x)); U.update(); }; U.button('Known particles only', () => set([0, 0, 0])); U.button('A partner for each', () => { U.set_M(3); set([2.5, 25 / 6, 4]); });
  U.draw = () => {
    const g = pen(c), { M } = U.v, l10 = Math.LN10 / TAU, m0 = Math.log10(MZ), inv = (i, x) => a0[i] - b0[i] * (x - m0) * l10 - (x > M ? U.v['d' + i] * (x - M) * l10 : 0), X = x => 60 + (x - 2) / 17.1 * 680, Y = v => 400 - v * 5.9;
    for (const x of [4, 8, 12, 16]) { P.line(g, [[X(x), 20], [X(x), 400]], COL.line, 1); P.text(g, '10' + P.sup(x), X(x), 428, COL.mute, 'center'); } P.text(g, 'GeV', X(18.4), 428, COL.mute, 'center'); for (const v of [0, 20, 40, 60]) P.text(g, v, 50, Y(v) + 6, COL.mute, 'right');
    P.line(g, [[60, 20], [60, 400], [740, 400]], COL.mute, 1.2); P.line(g, [[X(M), 20], [X(M), 400]], COL.violet, 1.5, [5, 6]); P.text(g, 'new particles', X(M) + (M > 12 ? -8 : 8), 390, COL.violet, M > 12 ? 'right' : 'left');
    for (let i = 0; i < 3; i++) { const p = []; for (let x = m0; x <= 19.1; x += .1) { const v = inv(i, x); if (v < 0) break; p.push([X(x), Y(v)]); } P.line(g, p, col[i], 3.5); P.text(g, name[i], 74, Y(inv(i, 2)) + (i === 2 ? 26 : -12), col[i]); }
    let hit = 0; for (let x = m0; x < 19.1; x += .01) if ((inv(0, x) - inv(1, x)) * (inv(0, x + .01) - inv(1, x + .01)) <= 0) { hit = x; break; }
    const off = hit ? inv(2, hit) - inv(1, hit) : 0; if (hit) P.ring(g, X(hit), Y(inv(1, hit)), 13, COL.ink, 2);
    U.read({ 'Hypercharge meets weak at': hit ? '10' + P.sup(hit.toFixed(1)) + ' GeV' : 'nowhere below the Planck energy', 'There the strong force misses by': hit ? Math.abs(off).toFixed(1) + (Math.abs(off) < 1 ? ': they meet' : '') : 'no crossing', 'In the simplest unified theories': !hit ? 'no unification' : Math.abs(off) >= 1 ? 'no unification' : hit < 15 ? 'protons would decay too fast' : 'possible' });
  };
};
}
