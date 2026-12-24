{
const { W, pen, COL, P } = Lab;

// Neutrons in the first two minutes. The rates are those of helium.py, with the weak force, the mass gap and the number of neutrinos set free
W.helium = U => {
  U.cols(1); const c = U.canvas('Share of neutrons among neutrons and protons, against the age of the universe', 760, 400), me = .511, GAP = 1.293;
  U.slider('w', 'Strength of the weak force', -1, 1, .1, 0, x => (2 ** x).toFixed(2) + '×'); U.slider('q', 'Neutron heavier than proton by', .7, 2.5, .001, GAP, x => x.toFixed(2) + ' MeV'); U.slider('n', 'Kinds of neutrino', 1, 10, 1, 3);
  U.button('As in our world', () => { U.set_w(0); U.set_q(GAP); U.set_n(3); U.update(); });
  // phase space of the decay n -> p e nu, which sets how the lifetime depends on the gap
  const F = q => { const m = q / me; let s = 0; for (let i = 0; i < 400; i++) { const e = 1 + (m - 1) * (i + .5) / 400; s += e * Math.sqrt(e * e - 1) * (m - e) ** 2; } return s * (m - 1) / 400; }, F0 = F(GAP);
  const run = (w, q, n) => {
    const life = 878.4 * F0 / F(q) / w ** 2, C = 254 / 878.4 / GAP ** 5 * w ** 2, out = []; let T = 10, t = .0074, X = 1 / (1 + Math.exp(q / 10)); const N = 2400, d = Math.log(10 / .105) / N;
    for (let i = 0; i < N; i++) { T *= Math.exp(-d); const g = T > .2 ? 5.5 + 1.75 * n : 2 + .4543 * n, H = 1.66 * Math.sqrt(g) * T * T / 1.22089e22 / 6.5821e-22, x = q / T, f = C * T ** 5 * (12 + 6 * x + x * x), b = f * Math.exp(-x), h = d / H; X = (X + h * b) / (1 + h * (b + f + 1 / life)); t += h; if (i % 8 === 7) out.push([t, X, 1 / (1 + Math.exp(x))]); }
    return { out, life, X }; };
  const ours = run(1, GAP, 3);
  U.draw = () => {
    const g = pen(c), r = run(2 ** U.v.w, U.v.q, U.v.n), X = t => 70 + (Math.log10(t) + 1.7) / 4 * 660, Y = s => 340 - s * 600, clip = o => o.filter(p => p[0] > .02);
    for (const s of [0, .1, .2, .3, .4, .5]) { P.line(g, [[70, Y(s)], [730, Y(s)]], COL.line, 1); P.text(g, s * 100 + '%', 60, Y(s) + 6, COL.mute, 'right'); } for (const [t, n] of [[.1, '0.1 s'], [1, '1 s'], [10, '10 s'], [100, '100 s']]) P.text(g, n, X(t), 368, COL.mute, 'center');
    P.line(g, clip(ours.out).map(p => [X(p[0]), Y(p[1])]), COL.mute, 1.5); P.line(g, clip(r.out).map(p => [X(p[0]), Y(p[2])]), COL.ink, 1.8, [7, 6]); P.line(g, clip(r.out).map(p => [X(p[0]), Y(p[1])]), COL.blue, 3.5); const e = r.out[r.out.length - 1]; P.dot(g, X(e[0]), Y(e[1]), 7, COL.gold);
    P.text(g, 'dashed: if they stayed in balance', 716, 34, COL.ink, 'right'); P.text(g, 'blue: what happens', 716, 60, COL.blue, 'right'); P.text(g, 'thin grey: our world', 716, 86, COL.mute, 'right');
    const L = r.life; U.read({ 'A free neutron lives': L < 100 ? L.toFixed(1) + ' s' : L.toFixed(0) + ' s', 'Protons per neutron at the end': r.X < 1e-3 ? 'over 1,000' : (1 / r.X - 1).toFixed(1), 'Nuclei form after': e[0].toFixed(0) + ' s', 'Helium, share of the mass': (200 * r.X).toFixed(r.X < .05 ? 1 : 0) + '%' });
  };
};
}
