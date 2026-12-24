{
const { W, pen, COL, P, TAU } = Lab;

// A charged particle crosses the tracker of CMS. Each of 13 layers gives a dot that is off by about 0.05 mm, and the bend is measured from the dots
W.track = U => {
  const a = U.canvas('Seen along the beam, true to scale'), b = U.canvas('How far the track is from a straight line, magnified'), L = 1.08, S = .05, at = [.044, .073, .102, .25, .34, .43, .52, .61, .70, .79, .88, .97, 1.08]; let seed = 3, off = [];
  const shake = () => { const r = Lab.rng(seed++); off = at.map(() => S * Lab.gauss(r)); };
  // least squares: the error of x² in a fit of a parabola to dots that are off by S millimetres
  const n = at.length, sum = f => at.reduce((s, x) => s + f(x), 0), m1 = sum(x => x) / n, var1 = sum(x => (x - m1) ** 2), slope = sum(x => (x - m1) * x * x) / var1, m2 = sum(x => x * x) / n, res = at.map(x => x * x - m2 - slope * (x - m1)), norm = res.reduce((s, q) => s + q * q, 0), dk = 2 * S * 1e-3 / Math.sqrt(norm);
  U.slider('p', 'Momentum', 0, 4, .05, 1, x => { const p = 10 ** x; return (p < 10 ? p.toFixed(1) : p.toFixed(0)) + ' GeV'; }); U.slider('B', 'Magnetic field', .5, 4, .1, 3.8, x => x.toFixed(1) + ' tesla'); U.choice('q', [['1', 'Positive'], ['-1', 'Negative']], '1'); U.button('Another particle, same momentum', () => { shake(); U.update(); }); shake();
  U.draw = () => {
    const p = 10 ** U.v.p, q = +U.v.q, R = p / (.3 * U.v.B), turn = r => Math.asin(Math.min(1, r / 2 / R)), end = turn(L), dev = r => 1e3 * r * Math.sin(end - turn(r)), pos = r => [34 + 410 * r * Math.cos(turn(r)), 256 + q * 410 * r * Math.sin(turn(r))]; let g = pen(a);
    for (const r of at) { g.strokeStyle = COL.line; g.lineWidth = 1.5; g.beginPath(); g.arc(34, 256, 410 * r, -1.25, 1.25); g.stroke(); } const path = []; for (let i = 0; i <= 100; i++) path.push(pos(L * i / 100));
    P.line(g, [[34, 256], pos(L)], COL.mute, 1.5, [6, 6]); P.line(g, path, COL.blue, 3); for (const r of at) P.dot(g, ...pos(r), 4, COL.ink); P.dot(g, 34, 256, 7, COL.gold); P.text(g, 'beam', 14, 288, COL.gold); P.text(g, '1.08 m', 478, 496, COL.mute, 'right');
    let hi = 0; for (let i = 0; i <= 50; i++) hi = Math.max(hi, dev(L * i / 50)); const top = Math.max(.2, 1.35 * hi), X = r => 64 + 420 * r / L, Y = d => 256 - q * d / top * 200; g = pen(b); P.line(g, [[64, 256], [484, 256]], COL.mute, 1.5, [6, 6]);
    const curve = []; for (let i = 0; i <= 80; i++) curve.push([X(L * i / 80), Y(dev(L * i / 80))]); P.line(g, curve, COL.blue, 3); at.forEach((r, i) => P.dot(g, X(r), Y(dev(r) + q * off[i]), 5, COL.ink));
    const st = [.1, .2, .5, 1, 2, 5, 10, 20, 50, 100].filter(x => x < top * .9).pop(); P.line(g, [[40, 256], [40, 256 - 200 * st / top]], COL.gold, 4); P.text(g, st + ' mm', 28, 256 - 200 * st / top - 12, COL.gold); P.text(g, 'distance from the beam', 274, 494, COL.mute, 'center');
    const k = q / R, seen = k - 2e-3 * res.reduce((s, z, i) => s + z * off[i], 0) / norm, pm = .3 * U.v.B / Math.abs(seen), err = dk * R; U.read({ 'Radius': R < 100 ? R.toFixed(1) + ' m' : R.toFixed(0) + ' m', 'Sagitta': hi < 10 ? hi.toFixed(2) + ' mm' : hi.toFixed(0) + ' mm', 'Momentum from the dots': (pm < 10 ? pm.toFixed(2) : pm.toFixed(0)) + ' GeV', 'Charge from the dots': seen > 0 ? 'positive' : 'negative', 'Typical error': err > 1 ? 'more than all of it' : (100 * err).toFixed(err < .01 ? 2 : 1) + '%' });
  };
};
}
