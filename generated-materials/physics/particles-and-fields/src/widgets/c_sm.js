{
const { W, pen, COL, P } = Lab;

// Particles without mass on a ring: E = p (flying right) and E = -p (flying left). A push raises every charged momentum by s steps
W.sea = U => {
  U.cols(1); const c = U.canvas('Energy (up) against momentum (across), one dot for each level', 760, 440);
  U.slider('s', 'Push, in steps of momentum', 0, 4, .1, 1, x => x.toFixed(1)); U.choice('who', [['both', 'Both kinds have charge'], ['one', 'Only those flying right']], 'both');
  U.draw = () => {
    const g = pen(c), d = 31, y0 = 215, both = U.v.who === 'both', n = [0, 0];
    [1, -1].forEach((sg, i) => {
      const x0 = i ? 565 : 195, push = both || !i ? U.v.s : 0; P.text(g, (i ? 'flying left' : 'flying right') + (both || !i ? '' : ' (no charge)'), x0, 24, COL.ink, 'center', 18); P.line(g, [[x0 - 180, y0], [x0 + 180, y0]], COL.mute, 1.5);
      for (let k = -12; k < 12; k++) {
        const p = k + .5 + push, E = sg * p, full = sg * (k + .5) < 0; if (Math.abs(p) > 5.6) continue; const x = x0 + p * d, y = y0 - E * d;
        if (full && E > 1e-9) { P.dot(g, x, y, 11, COL.gold); n[0] += 1; } else if (full) P.dot(g, x, y, 9, COL.blue); else if (E < -1e-9) { P.ring(g, x, y, 9, COL.red, 3); n[1] += 1; } else P.ring(g, x, y, 9, COL.line, 2);
      }
    });
    P.text(g, 'zero', 380, y0 - 9, COL.mute, 'center'); P.text(g, 'gold: new particle', 195, 425, COL.gold, 'center'); P.text(g, 'red ring: hole', 565, 425, COL.red, 'center');
    const q = n[0] - n[1]; U.read({ 'New particles flying right': n[0], 'Holes among those flying left': n[1], 'Total charge': q ? '+' + q + ', from nowhere' : '0' });
  };
};

// The four sums for one family, with leptons as in nature. Hypercharges of the quarks in steps of 1/24
W.sums = U => {
  U.cols(1); const c = U.canvas('Left-handed minus right-handed, for each of the four sums', 760, 330);
  const gcd = (a, b) => b ? gcd(b, a % b) : a, fr = n => { if (!n) return '0'; const a = Math.abs(n), k = gcd(a, 24); return (n < 0 ? '−' : '+') + a / k + (24 / k > 1 ? '/' + 24 / k : ''); };
  U.slider('N', 'Colours', 1, 4, 1, 3); U.slider('q', 'Y of the left-handed quarks', -24, 24, 1, 4, fr); U.slider('u', 'Y of the right-handed up', -24, 24, 1, 16, fr); U.slider('d', 'Y of the right-handed down', -24, 24, 1, -8, fr);
  U.button('As in nature', () => { U.set_N(3); U.set_q(4); U.set_u(16); U.set_d(-8); U.update(); });
  U.draw = () => {
    const g = pen(c), { N, q, u, d } = U.v, X = v => 470 + v * 125, clip = v => Math.max(225, Math.min(745, X(v))), cube = x => x * x * x / 13824;
    const rows = [['three hypercharges', .75, N * (2 * cube(q) - cube(u) - cube(d))], ['weak, weak, hyper', -.5, N * q / 24], ['strong, strong, hyper', 0, (2 * q - u - d) / 24], ['gravity, hyper', 0, N * (2 * q - u - d) / 24]]; let ok = 0;
    P.line(g, [[X(0), 14], [X(0), 316]], COL.mute, 1.5);
    rows.forEach(([n, l, k], i) => {
      const y = 26 + i * 76, t = l + k, good = Math.abs(t) < 1e-9; ok += good; P.text(g, n, 12, y + 24, COL.ink, 'left', 18); P.text(g, good ? 'zero' : (t < 0 ? '−' : '+') + Math.abs(t).toFixed(3), 12, y + 46, good ? COL.teal : COL.red, 'left', 17);
      const bar = (a, b, yy, col) => { g.fillStyle = col; const p = clip(a), r = clip(b); g.fillRect(Math.min(p, r), yy, Math.abs(p - r), 18); }; bar(0, l, y, COL.gold); bar(l, t, y + 22, COL.blue); P.line(g, [[clip(t), y - 6], [clip(t), y + 46]], good ? COL.teal : COL.red, 4);
    });
    U.read({ 'Sums at zero': ok + ' of 4', 'Charge of the up quark, left and right': fr(q + 12) + ' and ' + fr(u), 'Charge of the down quark, left and right': fr(q - 12) + ' and ' + fr(d) });
  };
};
}
