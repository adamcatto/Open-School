{
const { W, pen, COL, P, TAU, rng } = Lab;

// Two equal light clocks, one at rest and one flying past (c = 1, one beat of the clock at rest = 1)
W.lightclock = U => {
  U.cols(1); const c = U.canvas('Two equal light clocks. Each dot below a clock is one finished beat', 700, 380), H = 84, x0 = 60, ROW = [34, 214]; let t = 0, last = 0, hold = 0, run = true;
  U.slider('v', 'Speed of the lower clock', 0, .98, .01, .8, x => (x * 100).toFixed(0) + '% of light speed'); U.on = () => { t = 0; hold = 0; };
  const pause = U.button('Pause', () => { run = !run; pause.textContent = run ? 'Pause' : 'Go on'; });
  const beatsAll = v => Math.min(10, v > 0 ? 580 / (v * H) : 10), zig = k => { const f = k % 2; return f <= 1 ? f : 2 - f; };       // height of the flash after k beats
  U.loop(now => { const dt = Math.min(.05, (now - last) / 1000); last = now; if (!run) return; const end = beatsAll(U.v.v); if (t < end) t = Math.min(end, t + dt * 1.5); else if ((hold += dt) > 1.8) { t = 0; hold = 0; } U.draw(); });
  U.draw = () => {
    const g = pen(c), v = U.v.v, k = Math.sqrt(1 - v * v), rows = [[0, t, 'at rest'], [v, t * k, 'moving']];
    rows.forEach(([u, beats, name], i) => {
      const y = ROW[i], x = x0 + u * t * H, Y = f => y + H - f * H, per = i ? u * H / k : 0;      // sideways distance in one beat
      if (u) { const p = []; for (let j = 0; j <= Math.floor(beats); j++) p.push([x0 + j * per, Y(j % 2)]); p.push([x, Y(zig(beats))]); P.line(g, p, 'rgba(230,171,60,.55)', 2); }
      for (const f of [0, 1]) P.line(g, [[x - 30, Y(f) + (f ? -5 : 5)], [x + 30, Y(f) + (f ? -5 : 5)]], COL.ink, 5);
      if (!u) P.line(g, [[x, Y(0)], [x, Y(1)]], 'rgba(230,171,60,.35)', 2); P.dot(g, x, Y(zig(beats)), 8, COL.gold);
      for (let j = 1; j <= Math.floor(beats + 1e-9); j++) P.dot(g, 44 + j * 26, y + H + 34, 7, COL.blue); P.text(g, `${name}: ${beats.toFixed(1)} beats`, 690, y + H + 40, COL.ink, 'right', 19);
    });
    U.read({ 'Clock at rest': t.toFixed(1) + ' beats', 'Moving clock': (t * k).toFixed(1) + ' beats', 'Stretch factor γ': (1 / k).toFixed(2) });
  };
};

// A parent decays into two photons. Its mass can be read from the pair, whatever its speed
W.parent = U => {
  U.cols(1); const M = 125, a = U.canvas('The momenta of the two photons. The parent flies to the right', 700, 330), b = U.canvas('Simulated pairs of photons, counted by their invariant mass', 700, 250), r = rng(7), N = 60, TOP = 300, kids = Array(N).fill(0), odd = Array(N).fill(0);
  U.slider('v', 'Speed of the parent', 0, .95, .01, .6, x => (x * 100).toFixed(0) + '% of light speed'); U.slider('q', 'Angle of the decay, seen by the parent', 0, 180, 1, 65, x => x + '°');
  const pair = (v, q) => { const k = 1 / Math.sqrt(1 - v * v); return [1, -1].map(s => { const px = s * M / 2 * Math.cos(q), py = s * M / 2 * Math.sin(q); return [k * (px + v * M / 2), py, k * (M / 2 + v * px)]; }); };      // px, py, energy
  const mass = ([p, q]) => Math.sqrt(Math.max(0, (p[2] + q[2]) ** 2 - (p[0] + q[0]) ** 2 - (p[1] + q[1]) ** 2)), put = (h, m) => { const i = Math.floor(m / TOP * N); if (i < N) h[i]++; };
  const parents = n => { for (let i = 0; i < n; i++) put(kids, mass(pair(.95 * r(), Math.PI * r())) + 1e-6); }, strangers = n => { for (let i = 0; i < n; i++) put(odd, mass([0, 1].map(() => { const E = -70 * Math.log(1 - r()) + 10, q = TAU * r(); return [E * Math.cos(q), E * Math.sin(q), E]; }))); };
  strangers(150); parents(20);
  U.button('20 more from parents', () => { parents(20); U.update(); }); U.button('100 more pairs of strangers', () => { strangers(100); U.update(); }); U.button('Empty the plot', () => { kids.fill(0); odd.fill(0); U.update(); });
  U.draw = () => {
    const { v, q } = U.v, ph = pair(v, q * Math.PI / 180), g = pen(a), ox = 170, oy = 165, s = 1.15, E = ph[0][2] + ph[1][2], px = ph[0][0] + ph[1][0], py = ph[0][1] + ph[1][1];
    P.line(g, [[10, oy], [690, oy]], COL.line, 1); if (v > 0) { P.arrow(g, ox - 20 - 120 * v, oy, 120 * v, 0, COL.violet, 3, 13); } P.dot(g, ox, oy, 13, COL.violet); P.text(g, 'parent', ox - 18, oy + 36, COL.violet, 'right');
    ph.forEach((p, i) => { P.arrow(g, ox, oy, p[0] * s, -p[1] * s, COL.gold, 4, 16); const up = p[1] >= 0 && (p[1] > .01 || i === 0), tx = Math.max(60, Math.min(630, ox + p[0] * s)), ty = Math.max(24, Math.min(318, oy - p[1] * s + (up ? -14 : 30))); P.text(g, p[2].toFixed(0) + ' GeV', tx, ty, COL.ink, 'center', 18); });
    const h = pen(b), top = Math.max(10, ...kids.map((k, i) => k + odd[i])), X = m => 40 + m / TOP * 640, w = 640 / N, Y = n => 205 - n / top * 170;
    for (let i = 0; i < N; i++) { h.fillStyle = '#6b7086'; h.fillRect(40 + i * w, Y(odd[i]), w - 1.5, 205 - Y(odd[i])); h.fillStyle = COL.gold; h.fillRect(40 + i * w, Y(kids[i] + odd[i]), w - 1.5, Y(odd[i]) - Y(kids[i] + odd[i])); }
    P.line(h, [[40, 205], [680, 205]], COL.mute, 1.5); for (const m of [0, 50, 100, 125, 150, 200, 250, 300]) P.text(h, m === 300 ? '300 GeV' : m, X(m) - (m === 300 ? 24 : 0), 232, m === 125 ? COL.gold : COL.mute, 'center', 16);
    P.text(h, 'grey: strangers', 676, 40, COL.mute, 'right', 18); P.text(h, 'gold: from a parent', 676, 64, COL.gold, 'right', 18);
    U.read({ 'Total energy': E.toFixed(0) + ' GeV', 'Total momentum': Math.hypot(px, py).toFixed(0) + ' GeV', 'Invariant mass of the pair': mass(ph).toFixed(0) + ' GeV' });
  };
};
}
