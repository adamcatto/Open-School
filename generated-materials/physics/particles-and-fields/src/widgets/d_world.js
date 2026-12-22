{
const { W, pen, COL, P, TAU } = Lab;

// Bookkeeping for reactions. Mass in MeV (PDG 2026), then charge, baryons, e / mu / tau family, strangeness
const T = { 'γ': [0, 0, 0, 0, 0, 0, 0], 'e⁻': [.511, -1, 0, 1, 0, 0, 0], 'e⁺': [.511, 1, 0, -1, 0, 0, 0], 'µ⁻': [105.66, -1, 0, 0, 1, 0, 0], 'µ⁺': [105.66, 1, 0, 0, -1, 0, 0], 'νₑ': [0, 0, 0, 1, 0, 0, 0], 'ν̄ₑ': [0, 0, 0, -1, 0, 0, 0], 'νµ': [0, 0, 0, 0, 1, 0, 0], 'ν̄µ': [0, 0, 0, 0, -1, 0, 0], 'τ⁻': [1776.93, -1, 0, 0, 0, 1, 0], 'ντ': [0, 0, 0, 0, 0, 1, 0],
  'p': [938.272, 1, 1, 0, 0, 0, 0], 'p̄': [938.272, -1, -1, 0, 0, 0, 0], 'n': [939.565, 0, 1, 0, 0, 0, 0], 'π⁺': [139.57, 1, 0, 0, 0, 0, 0], 'π⁻': [139.57, -1, 0, 0, 0, 0, 0], 'π⁰': [134.98, 0, 0, 0, 0, 0, 0], 'K⁺': [493.68, 1, 0, 0, 0, 0, 1], 'K⁻': [493.68, -1, 0, 0, 0, 0, -1], 'Λ': [1115.68, 0, 1, 0, 0, 0, -1], 'Δ⁺⁺': [1232, 2, 1, 0, 0, 0, 0] };
const EX = [['n', 'p e⁻ ν̄ₑ'], ['p', 'e⁺ π⁰'], ['µ⁻', 'e⁻ γ'], ['µ⁻', 'e⁻ ν̄ₑ νµ'], ['π⁰', 'γ γ'], ['Δ⁺⁺', 'p π⁺'], ['Λ', 'p π⁻'], ['π⁻ p', 'Λ K⁺ π⁻'], ['p p', 'p p p p̄'], ['ν̄ₑ p', 'e⁺ n'], ['e⁺ e⁻', 'µ⁺ µ⁻'], ['p', 'n e⁺ νₑ'], ['π⁺', 'µ⁺ νµ'], ['p p̄', 'π⁺ π⁻ π⁰'], ['K⁺', 'π⁺ π⁰'], ['e⁻', 'e⁻ γ']].map(([a, b]) => [a.split(' '), b.split(' ')]);
W.reaction = U => {
  U.cols(1); const c = U.canvas('Tap particles to add them', 760, 500, 'draw'), K = Object.keys(T); let side, k = 0; const w = 66, h = 50, tile = i => [18 + i % 11 * w, 18 + (i / 11 | 0) * (h + 8)];
  let S = EX[0].map(x => x.slice()); U.choice('s', [['0', 'Add to: before'], ['1', 'Add to: after']], '1'); U.button('Undo', () => { S[+U.v.s].pop(); U.update(); }); U.button('Empty', () => { S = [[], []]; U.set_s('0'); U.update(); }); U.button('Next example', () => { k = (k + 1) % EX.length; S = EX[k].map(x => x.slice()); U.update(); });
  c.onpointerdown = e => { const [x, y] = P.at(c, e); K.forEach((n, i) => { const [a, b] = tile(i); if (x > a && x < a + w - 6 && y > b && y < b + h) { const q = S[+U.v.s]; if (q.length < 5) q.push(n); U.update(); } }); };
  U.draw = () => {
    const g = pen(c); K.forEach((n, i) => { const [x, y] = tile(i), lep = i > 0 && i < 11; g.fillStyle = i === 0 ? '#5a4417' : lep ? '#24365f' : '#5b2a2c'; g.fillRect(x, y, w - 6, h); P.text(g, n, x + w / 2 - 3, y + 33, COL.ink, 'center', 22); });
    const [A, B] = S; P.text(g, (A.join(' + ') || '?') + '   →   ' + (B.join(' + ') || '?'), 380, 190, COL.ink, 'center', 32);
    const tot = (s, q) => s.reduce((z, n) => z + T[n][q], 0), rows = [['charge', 1], ['baryons', 2], ['electron family', 3], ['muon family', 4], ['tau family', 5]], full = A.length && B.length; let ok = true; const broken = [], sg = x => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(x);
    P.text(g, 'before', 380, 236, COL.mute, 'center'); P.text(g, 'after', 500, 236, COL.mute, 'center');
    rows.forEach(([n, q], i) => { const a = tot(A, q), b = tot(B, q), y = 268 + i * 36, good = a === b; if (!good) { ok = false; broken.push(n); } P.line(g, [[120, y - 24], [660, y - 24]], COL.line, 1); P.text(g, n, 130, y, COL.ink, 'left', 19); P.text(g, sg(a), 380, y, COL.ink, 'center', 19); P.text(g, sg(b), 500, y, COL.ink, 'center', 19); if (full) P.text(g, good ? 'balances' : 'broken', 610, y, good ? COL.teal : COL.red, 'center', 19); });
    const mA = tot(A, 0), mB = tot(B, 0), one = A.length === 1, join = B.length === 1; let en = 'enough', bad = false; if (one && mA <= mB) { en = `needs ${(mB - mA).toFixed(0)} MeV more: not in empty space`; bad = true; } else if (one && join) { en = 'one body cannot turn into one lighter body'; bad = true; } else if (join && mB <= mA) { en = 'nothing to carry off the rest'; bad = true; } else if (!one && mB > mA) en = `the beam must bring ${(mB - mA).toFixed(0)} MeV or more`;
    P.line(g, [[120, 424], [660, 424]], COL.line, 1); P.text(g, 'energy', 130, 448, COL.ink, 'left', 19); P.text(g, full ? en : '', 660, 448, bad ? COL.red : COL.teal, 'right', 19);
    const all = [...A, ...B], ds = Math.abs(tot(A, 6) - tot(B, 6)), nu = all.some(n => n[0] === 'ν'), em = all.some(n => n === 'γ' || /^[eµτ]/.test(n)); const force = nu || ds ? 'weak' : em ? 'electromagnetic' : 'strong';
    const same = full && [...A].sort().join() === [...B].sort().join(); U.read(!full ? { 'Verdict': 'Add particles on both sides' } : { 'Verdict': !ok ? 'Never seen: breaks ' + broken.join(', ') : bad ? 'Forbidden by energy and momentum' : 'Allowed', 'Force that can do it': ok && !bad ? force + (ds > 1 ? ', in several steps: very rare' : '') : 'none', 'Why': !ok || bad ? 'see the red line' : same ? 'a plain collision' : nu ? 'a neutrino feels only the weak force' : ds ? 'a strange quark appears or vanishes' : em ? 'light or charged leptons take part' : 'only quarks take part' });
  };
};

// Three-flavour neutrino oscillation in empty space
W.nu = U => {
  U.cols(1); const c = U.canvas('What the beam has become, along its way', 760, 380), col = [COL.blue, COL.gold, COL.red], nm = ['electron', 'muon', 'tau']; let L0 = 1300;
  U.slider('E', 'Energy', -.5, 1, .01, .3, x => (10 ** x).toFixed(2) + ' GeV'); U.slider('L', 'Detector at', 0, 13000, 10, 1300, x => x + ' km'); U.slider('a', 'Mixing θ₂₃', 0, 90, .5, 43.5, x => x + '°'); U.slider('b', 'Mixing θ₁₃', 0, 45, .5, 8.5, x => x + '°');
  U.choice('s', [['1', 'Muon type sent'], ['0', 'Electron type sent'], ['2', 'Tau type sent']], '1');
  const prob = (L, E, M, s) => { const ph = [0, 7.49e-5, 2.513e-3].map(d => -2 * 1.26693 * d * L / E); return [0, 1, 2].map(f => { let x = 0, y = 0; for (let i = 0; i < 3; i++) { const [a, b] = M[f][i], [p, q] = M[s][i], r = a * p + b * q, z = b * p - a * q, C = Math.cos(ph[i]), D = Math.sin(ph[i]); x += r * C - z * D; y += r * D + z * C; } return x * x + y * y; }); };
  U.draw = () => {
    const E = 10 ** U.v.E, s = +U.v.s, D = Math.PI / 180, s12 = Math.sqrt(.308), c12 = Math.sqrt(.692), s23 = Math.sin(U.v.a * D), c23 = Math.cos(U.v.a * D), s13 = Math.sin(U.v.b * D), c13 = Math.cos(U.v.b * D), cd = Math.cos(212 * D), sd = Math.sin(212 * D);
    const M = [[[c12 * c13, 0], [s12 * c13, 0], [s13 * cd, -s13 * sd]], [[-s12 * c23 - c12 * s23 * s13 * cd, -c12 * s23 * s13 * sd], [c12 * c23 - s12 * s23 * s13 * cd, -s12 * s23 * s13 * sd], [s23 * c13, 0]], [[s12 * s23 - c12 * c23 * s13 * cd, -c12 * c23 * s13 * sd], [-c12 * s23 - s12 * c23 * s13 * cd, -s12 * c23 * s13 * sd], [c23 * c13, 0]]];
    const g = pen(c), Lm = 13000, X = L => 40 + L / Lm * 700; for (let x = 40; x < 740; x++) { const p = prob((x - 40 + .5) / 700 * Lm, E, M, s); let y = 320; for (const f of [1, 2, 0]) { g.fillStyle = col[f]; g.fillRect(x, y - p[f] * 270, 1.2, p[f] * 270 + .5); y -= p[f] * 270; } }
    nm.forEach((q, i) => { P.dot(g, 250 + i * 130, 24, 8, col[i]); P.text(g, q, 266 + i * 130, 30, COL.ink); }); for (const L of [0, 4000, 8000, 12000]) P.text(g, L.toLocaleString('en') + ' km', Math.max(66, X(L)), 350, COL.mute, 'center');
    P.line(g, [[X(U.v.L), 42], [X(U.v.L), 328]], '#fff', 3); P.text(g, 'detector', Math.min(690, Math.max(74, X(U.v.L))), 374, COL.ink, 'center'); const p = prob(U.v.L, E, M, s);
    U.read({ 'Electron type': (p[0] * 100).toFixed(1) + '%', 'Muon type': (p[1] * 100).toFixed(1) + '%', 'Tau type': (p[2] * 100).toFixed(1) + '%', 'First full swing at': (Math.PI / (2 * 1.26693 * 2.513e-3) * E).toFixed(0) + ' km' });
  };
};

// Hunting a bump: simulated events on a falling background
W.bump = U => {
  U.cols(1); const c = U.canvas('Simulated collisions, sorted by mass', 760, 380), d = U.canvas('How surprising each window is, if there is no new particle', 760, 220), nb = 60, LO = 100, w = .028, norm = 1 - Math.exp(-w * 60); let H, n = 0, seed = 5, R, hid;
  const reset = () => { R = Lab.rng(seed++); H = new Float64Array(nb); n = 0; hid = U.v.where === 'hidden' ? 108 + 44 * R() : 125; };
  U.slider('goal', 'Data to collect (years)', .5, 20, .5, 4, x => x.toFixed(1)); U.slider('s', 'Strength of the new particle', 0, 3, .1, 1, x => x === 0 ? 'there is none' : x.toFixed(1) + '×'); U.choice('where', [['known', 'Particle at 125 GeV'], ['hidden', 'Hide it somewhere']], 'known', () => { reset(); U.update(); });
  U.button('Start again', () => { reset(); U.update(); }); U.on = k => { if (k === 's' || U.v.goal < n) reset(); }; reset();
  const bg = i => n * 3000 * (Math.exp(-w * i) - Math.exp(-w * (i + 1))) / norm, add = y => { n += y; const N = Lab.poisson(3000 * y, R), S = Lab.poisson(40 * U.v.s * y, R); for (let k = 0; k < N; k++) H[Math.min(nb - 1, -Math.log(1 - R() * norm) / w | 0)]++; for (let k = 0; k < S; k++) { const m = hid + 1.7 * Lab.gauss(R) - LO | 0; if (m >= 0 && m < nb) H[m]++; } };
  U.loop(() => { if (n < U.v.goal - 1e-6) { add(Math.min(.05, U.v.goal - n)); U.draw(); } });
  U.draw = () => {
    const g = pen(c), top = Math.max(20, ...H) * 1.12, X = m => 60 + (m - LO) * 11.4, Y = v => 340 - v / top * 320; for (let i = 0; i < nb; i++) { const e = Math.sqrt(H[i]); P.line(g, [[X(LO + i + .5), Y(H[i] - e)], [X(LO + i + .5), Y(H[i] + e)]], COL.ink, 1.5); P.dot(g, X(LO + i + .5), Y(H[i]), 3.5, COL.ink); }
    P.line(g, Array.from({ length: nb }, (_, i) => [X(LO + i + .5), Y(bg(i))]), COL.blue, 2.5); for (const m of [100, 120, 140, 160]) P.text(g, m + (m === 160 ? '' : ' GeV'), X(m), 368, COL.mute, 'center'); P.text(g, 'blue: expected without a new particle', 740, 34, COL.blue, 'right');
    const z = []; for (let i = 2; i < nb - 2; i++) { let o = 0, b = 0; for (let k = i - 2; k <= i + 2; k++) { o += H[k]; b += bg(k); } z.push([LO + i + .5, b ? Math.sign(o - b) * Math.sqrt(Math.max(0, 2 * ((o ? o * Math.log(o / b) : 0) - o + b))) : 0]); }
    const h = pen(d), m = Math.max(6, ...z.map(q => q[1])) * 1.1, V = v => 180 - Math.max(0, v) / m * 165; for (const [s, col] of [[3, COL.gold], [5, COL.red]]) { P.line(h, [[60, V(s)], [745, V(s)]], col, 1.5, [6, 6]); P.text(h, s + 'σ', 52, V(s) + 6, col, 'right'); } P.line(h, [[60, 180], [745, 180]], COL.mute, 1); P.line(h, z.map(q => [X(q[0]), V(q[1])]), COL.violet, 3);
    const best = z.reduce((a, b) => b[1] > a[1] ? b : a); P.dot(h, X(best[0]), V(best[1]), 7, COL.violet); U.read({ 'Collisions kept': H.reduce((a, b) => a + b, 0).toLocaleString('en'), 'Largest bump': n ? `${best[1].toFixed(1)}σ at ${best[0].toFixed(0)} GeV` : 'none yet', 'Verdict': best[1] >= 5 ? 'a discovery' : best[1] >= 3 ? 'interesting: get more data' : 'nothing to report' });
  };
};

// Free fall round a black hole. Units of its mass M = 1 (G = c = 1), hole of radius 2, proper time
W.orbit = U => {
  U.cols(1); const c = U.canvas('Black: the hole. Dashed ring: last stable circle. Grey: what Newton says', 640, 560); let path = [], newt = [], i = 0, view = 50, fate = '', turn = 0, near = 0;
  U.slider('r', 'Starting distance (radii of the hole)', 2, 60, .5, 12, x => x.toFixed(1)); U.slider('v', 'Speed (1 = circle, for Newton)', .2, 1.6, .01, .8, x => x.toFixed(2)); U.slider('p', 'Thrown outward by', -90, 90, 1, 0, x => x + '°');
  const run = gr => { const r0 = 2 * U.v.r, v = U.v.v / Math.sqrt(r0), a = U.v.p * TAU / 360, L = r0 * v * Math.cos(a), f = r => -1 / (r * r) + L * L / (r * r * r) - (gr ? 3 * L * L / r ** 4 : 0); let r = r0, w = v * Math.sin(a), q = 0; const out = [[r, q]], per = []; let end = 'stays in orbit', lo = r;
    for (let k = 0; k < 60000 && q < TAU * 12; k++) { const h = .02 * Math.min(Math.sqrt(r * r * r), 400); w += h * f(r) / 2; r += h * w; if (r < 2 && gr) { end = 'falls in'; out.push([2, q]); break; } if (r < .1) { end = 'hits the centre'; break; } const w0 = w; q += h * L / (r * r); w += h * f(r) / 2; if (w0 < 0 && w >= 0 || (out.length > 1 && w0 < 0 && w0 + h * f(r) >= 0 && w < 0)) per.push(q); lo = Math.min(lo, r); if (r > 6 * r0) { end = 'escapes'; out.push([r, q]); break; } if (k % 2 === 0) out.push([r, q]); }
    return { p: out.map(([r, q]) => [r * Math.cos(q), r * Math.sin(q)]), end, per, lo }; };
  const redo = () => { const A = run(true), B = run(false); path = A.p; newt = B.p; fate = A.end; near = A.lo; turn = A.per.length > 1 ? (A.per[1] - A.per[0] - TAU) * 360 / TAU : null; view = Math.min(3 * 2 * U.v.r, Math.max(8, 2 * U.v.r, ...path.map(([x, y]) => Math.hypot(x, y)))) * 1.08; i = 0; };
  U.on = redo; redo(); U.button('Throw again', () => { i = 0; }); U.loop(() => { if (i < path.length) { i += Math.max(2, path.length / 900); U.draw(); } });
  U.draw = () => {
    const g = pen(c), s = 270 / view, q = ([x, y]) => [320 + x * s, 280 - y * s], n = Math.min(path.length, i | 0); P.line(g, newt.slice(0, 4000).map(q), '#5d6176', 1.3); P.ring(g, 320, 280, 6 * s, COL.mute, 1.5, [5, 6]); P.line(g, path.slice(0, n).map(q), fate === 'falls in' ? COL.red : COL.blue, 2.4); P.dot(g, 320, 280, Math.max(2.5, 2 * s), '#000'); P.ring(g, 320, 280, Math.max(2.5, 2 * s), COL.ink, 1.5);
    const e = q(path[Math.max(0, Math.min(path.length, n) - 1)]); P.dot(g, ...e, 7, COL.gold); U.read({ 'Closest approach': fate === 'falls in' ? 'inside' : (near / 2).toFixed(1) + ' radii', 'Orbit turns each time by': turn === null || fate !== 'stays in orbit' ? 'none' : turn.toFixed(1) + '°', 'What happens': fate });
  };
};
}
