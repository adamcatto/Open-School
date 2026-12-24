{
const { W, pen, COL, P, TAU } = Lab;

// The electron's loop, added up as far as a cutoff. Put in any strength there, and see what comes out further away
W.cutoff = U => {
  U.cols(1); const c = U.canvas('1/α against the energy of the probe, with the electron’s loop only', 760, 400), me = Math.log10(.000511), s = 2 / (3 * Math.PI) * Math.LN10;
  U.slider('L', 'Cutoff: the sum stops here', 2, 19, .5, 6, x => '10' + P.sup(x) + ' GeV'); U.slider('b', '1/α that you put in at the cutoff', 125, 137, .01, 130, x => x.toFixed(2));
  U.button('Tune it to the measurement', () => { U.set_b(137.036 - s * (U.v.L - me)); U.update(); });
  U.draw = () => {
    const g = pen(c), { L, b } = U.v, at = x => b + s * (L - x), X = x => 64 + (x + 4.3) / 24 * 680, Y = v => 350 - (v - 123) * 17.5;
    g.fillStyle = COL.line; g.globalAlpha = .45; g.fillRect(X(L), 14, 744 - X(L), 336); g.globalAlpha = 1; if (L < 15) P.text(g, 'not counted', 736, 338, COL.mute, 'right');
    P.line(g, [[64, 14], [64, 350], [744, 350]], COL.mute, 1.2); for (const v of [125, 130, 135, 140]) P.text(g, v, 56, Y(v) + 5, COL.mute, 'right'); for (const x of [-3, 1, 5, 9, 13, 17]) P.text(g, x === 1 ? '10' : '10' + P.sup(x), X(x), 376, COL.mute, 'center'); P.text(g, 'GeV', 744, 376, COL.mute, 'right');
    P.line(g, [[X(1), 14], [X(1), 350]], COL.line, 1.5, [5, 6]); P.line(g, [[X(-4.3), Y(at(me))], [X(me), Y(at(me))], [X(L), Y(b)]], COL.gold, 3.5);
    P.ring(g, X(me), Y(137.036), 11, COL.ink, 2.5); P.text(g, 'measured at rest', X(me) + 18, Y(137.036) + (at(me) > 137 ? 24 : -12), COL.ink); P.dot(g, X(1), Y(at(1)), 6, COL.blue); P.dot(g, X(L), Y(b), 8, COL.violet); P.text(g, 'put in', X(L) - 12, Y(b) + 22, COL.violet, 'right');
    const hit = Math.abs(at(me) - 137.036) < .02; U.read({ 'Comes out at rest': at(me).toFixed(2) + (hit ? ': as measured' : ', measured 137.04'), 'At 10 GeV': at(1).toFixed(2), 'So this theory': hit ? 'fits, and its value at 10 GeV is a prediction' : 'is ruled out' });
  };
};

// A charged particle with spin on a circle in a magnetic field, seen from above. The spin turns 1 + a times per lap (slow particle)
W.spinrace = U => {
  const c = U.canvas('A slow electron circles in a magnetic field'), d = U.canvas('The spin as seen by the electron, which always looks ahead'); let n = 0, t0 = 0;
  U.slider('a', 'g', 0, .1, .00001, .05, x => (2 + 2 * x).toFixed(5)); U.slider('s', 'Laps each second', .1, 2, .1, .4, x => x.toFixed(1)); U.on = k => { if (k === 'a') n = 0; };
  const set = a => { U.set_a(a); n = 0; U.update(); }; U.button('Dirac: g = 2', () => set(0)); U.button('Real electron', () => set(.00116)); U.button('Start again', () => { n = 0; U.update(); });
  U.loop(t => { if (t0) n += Math.min(.1, (t - t0) / 1000) * U.v.s; t0 = t; U.draw(); });
  U.draw = () => {
    const { a } = U.v, h = TAU * n, q = h * (1 + a), x = 256 + 170 * Math.sin(h), y = 256 + 170 * Math.cos(h); let g = pen(c); P.ring(g, 256, 256, 170, COL.line, 2);
    P.arrow(g, x, y, 78 * Math.cos(h), -78 * Math.sin(h), COL.mute, 2.5, 12); P.arrow(g, x, y, 62 * Math.cos(q), -62 * Math.sin(q), COL.gold, 5, 16); P.dot(g, x, y, 9, COL.blue); P.text(g, 'spin', 256, 246, COL.gold, 'center'); P.text(g, 'direction of flight', 256, 272, COL.mute, 'center');
    g = pen(d); P.ring(g, 256, 256, 170, COL.line, 2); P.arrow(g, 256, 256, 0, -200, COL.mute, 2, 12); P.text(g, 'ahead', 268, 50, COL.mute); const e = TAU * a * n; for (let i = Math.max(1, Math.floor(n) - 60); i <= n; i++) P.dot(g, 256 - 170 * Math.sin(TAU * a * i), 256 - 170 * Math.cos(TAU * a * i), 4, COL.gold);
    P.arrow(g, 256, 256, -150 * Math.sin(e), -150 * Math.cos(e), COL.gold, 5, 18); P.text(g, 'one dot for each lap', 256, 470, COL.mute, 'center');
    U.read({ 'Laps': n.toFixed(1), 'The spin has gained': (a * n * 360).toFixed(1) + '°', 'A whole turn takes': a ? (1 / a).toFixed(a < .01 ? 0 : 1) + ' laps' : 'for ever' });
  };
};
}
