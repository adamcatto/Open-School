{
const { W, pen, COL, P, TAU } = Lab;

// Arrows of an electron at rest along a line on which the energy falls steadily. After a time t, arrow i has turned by slope * t * i
W.push = U => {
  U.cols(1); const c = U.canvas('The electron’s arrows along a line, and below them their shadow, a wave', 760, 300), n = 15;
  U.slider('E', 'Slope of the voltage', 0, 3, .5, 1, x => x.toFixed(1)); U.slider('t', 'Time', 0, 10, 1, 4);
  U.draw = () => {
    const g = pen(c), w = 6 * U.v.E * U.v.t, X = i => 44 + i * 48; P.line(g, [[30, 220], [730, 220]], COL.line, 1);
    for (let i = 0; i < n; i++) { const a = w * i * TAU / 360, x = 19 * Math.sin(a), y = -19 * Math.cos(a); P.ring(g, X(i), 90, 21, COL.line, 1.5); P.arrow(g, X(i) - x, 90 - y, 2 * x, 2 * y, COL.blue, 3.4, 12); }
    const p = []; for (let q = 0; q <= 700; q += 2) p.push([30 + q, 220 - 38 * Math.cos(w * (q - 14) / 48 * TAU / 360)]); P.line(g, p, COL.gold, 3);
    U.read({ 'Turn from one arrow to the next': w.toFixed(0) + '°', 'Wavelength, in steps': w ? (360 / w).toFixed(1) : 'endless', 'Momentum': w.toFixed(0) });
  };
};

// Aharonov-Bohm: the flux inside the coil turns the arrow of one way against the other
W.coil = U => {
  const a = U.canvas('The two ways and the coil'), b = U.canvas('Stripes on the screen'); U.slider('F', 'Field inside the coil', 0, 2, .05, 0, x => x.toFixed(2)); U.choice('at', [['in', 'Coil between the ways'], ['out', 'Coil beside them']], 'in');
  U.draw = () => {
    const F = U.v.F, d = U.v.at === 'in' ? F : 0; let g = pen(a); const way = s => { const p = []; for (let i = 0; i <= 60; i++) { const t = i / 60; p.push([256 + s * 330 * t * (1 - t), 470 - 420 * t]); } return p; };
    P.line(g, way(-1), COL.blue, 4); P.line(g, way(1), COL.blue, 4); P.dot(g, 256, 470, 8, COL.ink); P.text(g, 'source', 272, 482, COL.mute); P.line(g, [[60, 50], [452, 50]], COL.ink, 5); P.text(g, 'screen', 60, 36, COL.mute);
    const x = U.v.at === 'in' ? 256 : 430; g.globalAlpha = .12 + .4 * F; P.dot(g, x, 262, 38, COL.gold); g.globalAlpha = 1; P.ring(g, x, 262, 38, COL.gold, 4); P.text(g, 'coil', x, 328, COL.gold, 'center');
    g = pen(b); const H = 1.1, I = u => { const z = Math.PI * H * u, s = z ? Math.sin(z) / z : 1; return s * s * Math.cos(Math.PI * (5 * u - d)) ** 2; }, X = u => 256 + 226 * u, line = [];
    for (let q = -226; q <= 226; q += 2) { g.globalAlpha = I(q / 226); g.fillStyle = COL.blue; g.fillRect(256 + q, 60, 2.4, 110); line.push([256 + q, 440 - 200 * I(q / 226)]); } g.globalAlpha = 1;
    P.line(g, [[30, 440], [482, 440]], COL.line, 1.5); P.line(g, line, COL.blue, 3); P.line(g, [[256, 50], [256, 450]], COL.red, 1.5, [6, 6]); P.text(g, 'straight ahead', 256, 474, COL.red, 'center'); P.text(g, 'where electrons land', 30, 46, COL.mute); P.text(g, 'how many', 30, 226, COL.mute);
    U.read({ 'One arrow turned against the other by': (360 * d).toFixed(0) + '°', 'Stripes moved by': d.toFixed(2) + ' of a stripe', 'Field met by the electrons': 'none' });
  };
};
}
