{
const { W, pen, COL, P, TAU } = Lab;

// A field with two components and the energy s R^2 / 2 + R^4 / 4 at each point: a slice through it, and the view from above
W.roll = U => {
  const a = U.canvas('Energy against the value of the field'), b = U.canvas('The same field from above'), f = 76, SX = 84;
  U.slider('s', 'Tie at zero', -4, 4, .5, -4, x => (x > 0 ? 'pulls in, +' : x < 0 ? 'pushes out, ' : 'none, ') + x.toFixed(1)); U.slider('R', 'Put the field at', 0, 3, .1, 1, x => x.toFixed(1));
  U.button('Let it roll to the lowest point', () => { U.set_R(Math.sqrt(Math.max(0, -U.v.s))); U.update(); });
  U.draw = () => {
    const { s, R } = U.v, V = r => s * r * r / 2 + r ** 4 / 4, pull = -(s * R + R ** 3), v = Math.sqrt(Math.max(0, -s)), X = x => 256 + SX * x, Y = e => 330 - 34 * e, near = Math.abs(R - v) < .06, still = Math.abs(pull) < .005;
    let g = pen(a); P.line(g, [[10, Y(0)], [502, Y(0)]], COL.line, 1.5); P.line(g, [[256, 20], [256, 496]], COL.line, 1.5); P.text(g, 'energy', 264, 34, COL.mute);
    const p = []; for (let x = -3.05; x <= 3.05; x += .05) if (Y(V(x)) > 12) p.push([X(x), Y(V(x))]); P.line(g, p, COL.violet, 4);
    const by = Math.max(24, Y(V(R)) - 13); if (!still && !near) P.arrow(g, X(R), by - 24, Math.sign(pull) * (24 + 5 * Math.min(12, Math.abs(pull))), 0, COL.red, 4, 14); P.dot(g, X(R), by, 13, COL.ink);
    g = pen(b); const m = g.createRadialGradient(256, 256, 0, 256, 256, 3 * f); for (let q = 0; q <= 60; q++) m.addColorStop(q / 60, `rgba(177,149,245,${(.06 + .5 * (1 - Math.max(0, Math.min(1, (V(q / 20) + 4) / 8)))).toFixed(3)})`); g.fillStyle = m; g.beginPath(); g.arc(256, 256, 3 * f, 0, TAU); g.fill();
    const F = r => r * f; if (v) { P.ring(g, 256, 256, F(v), COL.ink, 2); P.text(g, 'lowest points', 256, 256 + F(v) + 24, COL.ink, 'center'); } P.dot(g, 256, 256, 4, COL.mute); P.text(g, 'zero', 256, 280, COL.mute, 'center'); P.dot(g, 256 + F(R), 256, 13, COL.ink);
    U.read({ 'Energy': V(R).toFixed(2), 'Pull': still ? 'none' : Math.abs(pull).toFixed(2) + (pull > 0 ? ' outwards' : ' inwards'), 'Lowest point at': v.toFixed(2), 'Stiffness there, for a change of length': (s > 0 ? s : -2 * s).toFixed(1), 'for a change of direction': Math.max(0, s).toFixed(1) });
  };
};

// Mix the carriers B and W3 and see how strongly the mixture turns the arrow of the vacuum
W.compass = U => {
  const a = U.canvas('The mixture'), b = U.canvas('The mass that the vacuum gives it'), g1 = .6517, g2 = .3576, v = 246.22, D = Math.PI / 180;
  U.slider('x', 'Direction of the mixture', 0, 180, .2, 90, x => x.toFixed(1) + '°'); for (const [t, x] of [['Pure B', 0], ['Pure W³', 90]]) U.button(t, () => { U.set_x(x); U.update(); });
  const low = x => (g2 * Math.cos(x * D) - g1 * Math.sin(x * D)) / 2, up = x => (g2 * Math.cos(x * D) + g1 * Math.sin(x * D)) / 2, m = x => v * Math.abs(low(x));
  U.draw = () => {
    const x = U.v.x, c = Math.cos(x * D), s = Math.sin(x * D), hue = m(x) < .2 ? COL.gold : COL.teal; let g = pen(a); P.arrow(g, 60, 380, 400, 0, COL.mute, 2, 12); P.arrow(g, 256, 380, 0, -290, COL.mute, 2, 12); P.text(g, 'B', 470, 386, COL.mute); P.text(g, 'W³', 256, 78, COL.mute, 'center');
    P.arrow(g, 256, 380, 230 * c, -230 * s, hue, 6, 20); P.text(g, x.toFixed(1) + '°', 256, 412, COL.ink, 'center'); P.text(g, `${c.toFixed(2)} of B and ${s.toFixed(2)} of W³`, 256, 460, COL.mute, 'center');
    g = pen(b); const X = q => 64 + q * 2.4, Y = q => 430 - q * 3.9; for (const q of [0, 50, 100]) { P.line(g, [[64, Y(q)], [496, Y(q)]], COL.line, 1); P.text(g, q, 54, Y(q) + 5, COL.mute, 'right'); } for (const q of [0, 90, 180]) P.text(g, q + '°', Math.min(X(q), 490), 456, COL.mute, 'center'); P.text(g, 'direction of the mixture', 280, 484, COL.mute, 'center'); P.text(g, 'GeV', 64, 24, COL.mute, 'center');
    const p = []; for (let q = 0; q <= 180; q++) p.push([X(q), Y(m(q))]); P.line(g, p, COL.teal, 3); P.dot(g, X(x), Y(m(x)), 10, hue);
    const z = q => (Math.abs(q) < .0015 ? 0 : q).toFixed(2); U.read({ 'Turns the vacuum’s arrow by': z(low(x)), 'Turns the other arrow by': z(up(x)), 'Mass': m(x).toFixed(1) + ' GeV' });
  };
};
}
