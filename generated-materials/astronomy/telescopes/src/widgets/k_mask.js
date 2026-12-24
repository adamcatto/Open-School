{
const { W } = Lab, P = 53, Q = P * P;
// Gamma rays through one hole or through many: the shadow on the detector, and the sky worked out from it
W.codedmask = U => {
  U.cols(3); const a = U.canvas('Mask (bright = open)'), b = U.canvas('Photons on the detector'), c = U.canvas('Sky worked out from them');
  U.slider('f', 'Bright star, photons per hole', 0, 100, 1, 5); U.slider('g', 'Faint star, photons per hole', 0, 100, .5, 2.5, x => x.toFixed(1)); U.slider('b', 'Background, photons per cell', 0, 200, 5, 40);
  const sq = new Set(); for (let i = 1; i < P; i++) sq.add(i * i % P);
  const one = new Float64Array(Q), rand = new Float64Array(Q), good = new Float64Array(Q), r0 = Lab.rng(7); one[26 * P + 26] = 1;
  for (let i = 0; i < Q; i++) { const y = i / P | 0, x = i % P; rand[i] = r0() < .5 ? 1 : 0; good[i] = y === 0 ? 0 : x === 0 ? 1 : sq.has(x) === sq.has(y) ? 1 : 0; }
  const masks = { one, rand, good }; let seed = 1; U.choice('m', [['one', 'One hole'], ['rand', 'Random holes'], ['good', 'The special pattern']], 'one'); U.button('New exposure', () => { seed++; U.draw(); });
  const A = [16, 14], B = [34, 35], mod = x => ((x % P) + P) % P;
  U.draw = () => { const M = masks[U.v.m], { f, g, b: bg } = U.v, r = Lab.rng(seed), D = new Float64Array(Q), S = new Float64Array(Q); let open = 0; for (const v of M) open += v; const o = open / Q, w = o / (1 - o);
    const put = (s, n) => { for (let y = 0; y < P; y++) for (let x = 0; x < P; x++) if (M[mod(y - s[0] + 26) * P + mod(x - s[1] + 26)]) D[y * P + x] += n; }; put(A, f); put(B, g); for (let i = 0; i < Q; i++) D[i] = Lab.poisson(D[i] + bg, r);
    // for each place on the sky: photons in the cells it would light, minus the others, weighted so that an even light gives zero
    const on = [], all = D.reduce((s, v) => s + v, 0); for (let i = 0; i < Q; i++) if (M[i]) on.push(i / P | 0, i % P);
    const L = new Float64Array(Q * 4); for (let y = 0; y < 2 * P; y++) for (let x = 0; x < 2 * P; x++) L[y * 2 * P + x] = D[(y % P) * P + x % P];
    for (let y = 0; y < P; y++) for (let x = 0; x < P; x++) { let s = 0; const Y = mod(y - 26), X = mod(x - 26); for (let k = 0; k < on.length; k += 2) s += L[(on[k] + Y) * 2 * P + on[k + 1] + X]; S[y * P + x] = s - w * (all - s); }
    const ia = A[0] * P + A[1], ib = B[0] * P + B[1]; let v = 0; for (let i = 0; i < Q; i++) if (i !== ia && i !== ib) v += S[i] * S[i]; const n = Math.sqrt(v / (Q - 2)) || 1, top = Math.max(8, S[ia] / n, S[ib] / n);
    Lab.image(a, M, P, P, { map: 'gray', hi: 1 }); Lab.image(b, D, P, P, { map: 'gray' }); Lab.image(c, S.map(x => x / n), P, P, { hi: top }); const g2 = c.getContext('2d'); g2.lineWidth = 2; g2.strokeStyle = Lab.COL.blue; for (const s of [A, B]) { g2.beginPath(); g2.arc((s[1] + .5) * 512 / P, 512 - (s[0] + .5) * 512 / P, 16, 0, 7); g2.stroke(); }
    U.read({ 'Holes': open.toLocaleString('en'), 'Photons caught from the bright star': Math.round(f * open).toLocaleString('en'), 'Bright star, S/N': (S[ia] / n).toFixed(1), 'Faint star, S/N': (S[ib] / n).toFixed(1) }); };
};
}
