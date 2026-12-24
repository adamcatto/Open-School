{
const { W, pen, COL, P, TAU, rng } = Lab;

// An atom prepared "up" meets a second magnet, tilted by q. The amplitude for "up" along it is cos(q/2)
W.tilt = U => {
  const a = U.canvas('The two magnets. Dashed: “up” for the first. Blue: “up” for the second'), b = U.canvas('The two amplitudes at the second magnet'); let r = rng(3), n = 0, up = 0;
  U.slider('q', 'Tilt of the second magnet', 0, 720, 5, 60, x => x + '°'); U.button('Send 100 atoms', () => { const p = Math.cos(U.v.q * TAU / 720) ** 2; for (let i = 0; i < 100; i++) if (r() < p) up++; n += 100; U.draw(); });
  U.on = () => { n = up = 0; };
  U.draw = () => {
    const q = U.v.q * TAU / 360, x = Math.cos(q / 2), y = Math.sin(q / 2), c = x < -.004 ? COL.red : COL.gold, R = 185; let g = pen(a);
    P.ring(g, 256, 256, R, COL.line, 2); P.line(g, [[256, 256], [256, 256 - R]], COL.mute, 2.5, [7, 6]); P.arrow(g, 256, 256, R * Math.sin(q), -R * Math.cos(q), COL.blue, 6, 24); P.text(g, 'first “up”', 256, 46, COL.mute, 'center');
    g = pen(b); P.ring(g, 256, 256, R, COL.line, 2); P.line(g, [[40, 256], [472, 256]], COL.mute, 1.2); P.line(g, [[256, 40], [256, 472]], COL.mute, 1.2); P.text(g, 'up along the second', 266, 52, COL.mute); P.text(g, 'down', 472, 244, COL.mute, 'right');
    const X = 256 + R * y, Y = 256 - R * x; P.line(g, [[256, Y], [X, Y], [X, 256]], COL.mute, 1.8, [4, 5]); P.arrow(g, 256, 256, R * y, -R * x, c, 6, 24); P.text(g, `arrow turned by ${U.v.q / 2}°`, 256, 496, c, 'center');
    const f = z => (Math.abs(z) < .005 ? 0 : z).toFixed(2).replace('-', '−'); U.read({ 'Amplitude for up': f(x), 'Its square': (100 * x * x).toFixed(0) + '%', 'Atoms that went up': n ? `${up} of ${n}` : 'send some' });
  };
};

// Particles in a box in their lowest state. Level n costs n^2 / width^2, and holds two electrons or any number of bosons
W.fill = U => {
  U.cols(1); const c = U.canvas('Waves between two walls, each at its energy', 760, 440);
  U.slider('N', 'Particles', 1, 10, 1, 6); U.slider('L', 'Width of the box', .8, 1.4, .05, 1, x => (100 * x).toFixed(0) + '%'); U.choice('kind', [['e', 'Electrons'], ['b', 'Bosons']], 'e');
  U.draw = () => {
    const g = pen(c), { N, L, kind } = U.v, w = 330 * L, x0 = 380 - w / 2, x1 = 380 + w / 2, Y = e => 415 - e * 9.6, el = kind === 'e'; let sum = 0;
    for (let n = 1; n <= 5; n++) { const e = n * n / L / L, p = []; for (let i = 0; i <= 100; i++) p.push([x0 + w * i / 100, Y(e) - 13 * Math.sin(n * Math.PI * i / 100)]); P.line(g, [[x0, Y(e)], [x1, Y(e)]], COL.line, 1.5); P.line(g, p, COL.mute, 1.3); P.text(g, e.toFixed(1), x1 + 14, Y(e) + 5, COL.mute); }
    P.line(g, [[x0, 8], [x0, 425]], COL.ink, 3); P.line(g, [[x1, 8], [x1, 425]], COL.ink, 3); P.text(g, 'energy', x1 + 60, 24, COL.mute);
    for (let i = 0; i < N; i++) { const n = el ? (i >> 1) + 1 : 1, e = n * n / L / L; sum += e; if (el) { const s = i % 2 ? 1 : -1; P.arrow(g, 380 + s * 14, Y(e) + s * 12, 0, -s * 24, COL.blue, 4, 11); } else P.dot(g, 380 + (i - (N - 1) / 2) * 22, Y(e), 8, COL.gold); }
    U.read({ 'Total energy': sum.toFixed(1), 'Per particle': (sum / N).toFixed(1), 'The same number of bosons': (N / L / L).toFixed(1) });
  };
};
}
