{
const { W, pen, COL, P } = Lab, RGB = [COL.red, COL.teal, COL.blue], rad = Math.PI / 180;

// A red quark carried round a square. Links to the right turn red into green, links up turn green into blue
W.colourloop = U => {
  U.cols(1); const c = U.canvas('One trip round the square, starting at the lower left', 760, 500);
  U.slider('a', 'Turn on each link to the right', 0, 90, 5, 90, x => x + '°'); U.slider('b', 'Turn on each link up', 0, 90, 5, 90, x => x + '°');
  for (const x of [10, 20, 40, 90]) U.button('Both ' + x + '°', () => { U.set_a(x); U.set_b(x); U.update(); });
  const mix = (q, i, j, a) => { const r = [...q], s = Math.sin(a * rad), k = Math.cos(a * rad); r[i] = k * q[i] - s * q[j]; r[j] = s * q[i] + k * q[j]; return r; };
  U.draw = () => {
    const g = pen(c), { a, b } = U.v, L = 230, R = 530, T = 100, B = 350, q = [[1, 0, 0]]; q.push(mix(q[0], 0, 1, a)); q.push(mix(q[1], 1, 2, b)); q.push(mix(q[2], 0, 1, -a)); q.push(mix(q[3], 1, 2, -b));
    const bars = (x, y, v, t) => { P.line(g, [[x - 48, y], [x + 48, y]], COL.mute, 1); v.forEach((h, k) => { g.fillStyle = RGB[k]; g.fillRect(x - 42 + 30 * k, y - Math.max(0, h) * 62, 24, Math.abs(h) * 62); P.text(g, 'rgb'[k], x - 30 + 30 * k, y + (h < -.05 ? -6 : 18), COL.mute, 'center'); }); P.text(g, t, x, y - 74, COL.ink, 'center'); };
    P.line(g, [[L, B], [R, B], [R, T], [L, T], [L, B]], COL.line, 3); P.arrow(g, 360, B, 50, 0, COL.mute, 3, 14); P.arrow(g, R, 245, 0, -50, COL.mute, 3, 14); P.arrow(g, 405, T, -50, 0, COL.mute, 3, 14); P.arrow(g, L, 205, 0, 50, COL.mute, 3, 14);
    P.text(g, `red to green, ${a}°`, 380, B - 16, COL.mute, 'center'); P.text(g, `red to green, −${a}°`, 380, T + 30, COL.mute, 'center'); P.text(g, `green to blue, ${b}°`, R - 14, 206, COL.mute, 'right'); P.text(g, `green to blue, −${b}°`, L + 14, 260, COL.mute);
    bars(130, 330, q[0], 'start'); bars(630, 330, q[1], 'after 1 side'); bars(630, 120, q[2], 'after 2'); bars(130, 120, q[3], 'after 3'); bars(230, 460, q[4], 'back');
    const w = 4 * Math.asin(Math.sin(a * rad / 2) * Math.sin(b * rad / 2)) / rad, s = x => x.toFixed(2).replace('-', '−'); U.read({ 'Back with red, green, blue': q[4].map(x => s(Math.abs(x) < .005 ? 0 : x)).join(', '), 'Axes turned by the round trip': w.toFixed(1) + '°', 'With one arrow, as for an electron': '0.0°' });
  };
};

// Energy of a quark and an antiquark: a 1/r part with a fixed strength of 0.3 and a tube of 0.9 GeV per fm
W.pull = U => {
  const c = U.canvas('The pair and the field between them'), d = U.canvas('Energy of the pair (GeV) against distance (fm)'), K = 4 / 3 * .3 * .19733, S = .9, rc = 1.25, E = r => -K / r + S * r;
  U.slider('r', 'Distance', .1, 2, .05, 1, x => x.toFixed(2) + ' fm'); U.choice('snap', [['no', 'The tube holds'], ['yes', 'Let the tube snap']], 'no');
  U.draw = () => {
    const { r } = U.v, cut = U.v.snap === 'yes' && r > rc; let g = pen(c); const px = 210, y = 230, x0 = 256 - r * px / 2, x1 = 256 + r * px / 2;
    const tube = (a, b) => { for (let k = -4; k <= 4; k++) { const p = []; for (let i = 0; i <= 60; i++) { const t = i / 60; p.push([a + (b - a) * t, y + k * Math.min(9, (b - a) * .16) * Math.sqrt(1 - Math.abs(2 * t - 1) ** 10)]); } P.line(g, p, COL.red, 1.6); } };
    if (cut) { const m = .3 * px; tube(x0, x0 + m); tube(x1 - m, x1); P.dot(g, x0 + m, y, 9, COL.violet); P.dot(g, x1 - m, y, 9, COL.violet); P.text(g, 'two mesons', 256, y - 70, COL.ink, 'center'); P.text(g, 'new pair (violet)', 256, y + 75, COL.violet, 'center'); } else tube(x0, x1);
    P.dot(g, x0, y, 10, COL.blue); P.dot(g, x1, y, 10, COL.blue); P.line(g, [[256 - px / 2, 440], [256 + px / 2, 440]], COL.mute, 3); P.text(g, '1 fm', 256, 466, COL.mute, 'center');
    g = pen(d); const X = x => 60 + x * 215, Y = e => 300 - e * 150, pts = (f, a, b) => Array.from({ length: 121 }, (_, i) => { const x = a + (b - a) * i / 120; return [X(x), Y(f(x))]; });
    for (const e of [-1, 0, 1]) { P.line(g, [[60, Y(e)], [490, Y(e)]], COL.line, 1); P.text(g, String(e).replace('-', '−'), 50, Y(e) + 5, COL.mute, 'right'); } for (const x of [.5, 1, 1.5, 2]) P.text(g, x, X(x), 486, COL.mute, 'center');
    P.line(g, pts(x => -K / x, .068, 2), COL.gold, 2.5, [7, 6]); P.text(g, '1/r part alone', X(1.95), Y(-.25), COL.gold, 'right'); const s = U.v.snap === 'yes'; P.line(g, pts(E, .073, s ? rc : 2), COL.red, 3.5); if (s) P.line(g, [[X(rc), Y(E(rc))], [X(2), Y(E(rc))]], COL.violet, 3.5);
    P.dot(g, X(r), Y(cut ? E(rc) : E(r)), 8, COL.ink); const f = cut ? 0 : K / r / r + S;
    U.read({ 'Pull': f.toFixed(1) + ' GeV per fm', 'As a weight': (f * 1.602e5 / 9.81 / 1000).toFixed(0) + ' tonnes', 'Of this, the 1/r part': (cut ? 0 : K / r / r).toFixed(1) + ' GeV per fm' });
  };
};
}
