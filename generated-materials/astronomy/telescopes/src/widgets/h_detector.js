{
const { W, COL } = Lab;
// Calibrate a raw frame step by step, with as many calibration frames as you like
W.calibrate = U => {
  const N = 96, M = N * N, K = 25, T = 60, READ = 4, HI = 1500; U.cols(2);
  const a = U.canvas('Your picture'), b = U.canvas('What was removed in the last step');
  U.slider('n', 'Calibration frames of each kind', 1, K, 2, 15); U.slider('s', 'Sky light per pixel', 0, 1000, 10, 100, x => x + ' e⁻');
  U.choice('k', [['raw', 'Raw'], ['bias', '− bias'], ['dark', '− dark'], ['flat', '÷ flat']], 'raw');
  U.choice('c', [['med', 'Combine by median'], ['avg', 'by average']], 'med');
  // the detector: sensitivity, dark electrons in one exposure, a fixed offset pattern, and the sky's stars
  const r = Lab.rng(11), G = () => Lab.gauss(r), P = m => Lab.poisson(m, r), qe = new Float64Array(M), dk = new Float64Array(M), off = new Float64Array(M), stars = new Float64Array(M), col = Array.from({ length: N }, () => 6 * G());
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const k = j * N + i, x = i - N / 2, y = j - N / 2; qe[k] = (1 + .015 * G() - .25 * (x * x + y * y) / (N * N)) * ((i - 26) ** 2 + (j - 66) ** 2 < 30 ? .85 : 1); dk[k] = r() < .004 ? 480 : 1; off[k] = 1000 + col[i]; }
  for (let q = 0; q < 14; q++) { const f = 10 ** (2.7 + 1.5 * r()), u = N * r(), v = N * r(); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) stars[j * N + i] += f * Math.exp(-((i - u) ** 2 + (j - v) ** 2) / 4.5) / 14.1; }
  const frame = (light, d) => { const o = new Float32Array(M); for (let k = 0; k < M; k++) o[k] = off[k] + P(light * qe[k] + d * dk[k]) + READ * G(); return o; };
  const hits = o => { for (let q = 0; q < 10; q++) { let i = N * r(), j = N * r(); const t = 6.28 * r(), l = 1 + 7 * r() ** 2; for (let s = 0; s < l; s++) { const x = i + s * Math.cos(t) | 0, y = j + s * Math.sin(t) | 0; if (x >= 0 && x < N && y >= 0 && y < N) o[y * N + x] += HI; } } return o; };
  const B = Array.from({ length: K }, () => frame(0, 0)), D = Array.from({ length: K }, () => hits(frame(0, 1))), F = Array.from({ length: K }, () => frame(20000, 0));
  const noise = Array.from({ length: M }, G), rn = Array.from({ length: M }, () => READ * G()), memo = {};
  const comb = (set, id, n, how) => memo[id + n + how] ||= (() => { const o = new Float32Array(M), t = new Float32Array(n); for (let k = 0; k < M; k++) { let s = 0; for (let q = 0; q < n; q++) s += t[q] = set[q][k]; o[k] = how === 'avg' ? s / n : t.sort()[n >> 1]; } return o; })();
  U.draw = () => { const { n, s, k, c } = U.v, step = ['raw', 'bias', 'dark', 'flat'].indexOf(k), bi = comb(B, 'b', n, c), da = comb(D, 'd', n, c), fl = comb(F, 'f', n, c), im = new Float64Array(M), last = new Float64Array(M); let mf = 0; for (let q = 0; q < M; q++) mf += (fl[q] - bi[q]) / M;
    const sky = []; for (let q = 0; q < M; q++) { const e = (s + stars[q]) * qe[q] + dk[q]; let v = off[q] + Math.max(0, Math.round(e + Math.sqrt(e) * noise[q])) + rn[q]; if (step > 0) { v -= bi[q]; last[q] = bi[q]; } if (step > 1) { last[q] = da[q] - bi[q]; v -= last[q]; } if (step > 2) { last[q] = (fl[q] - bi[q]) / mf; v /= last[q]; } im[q] = v; if (stars[q] < .3) sky.push(v); }
    const m = sky.reduce((x, y) => x + y, 0) / sky.length, sd = Math.sqrt(sky.reduce((x, y) => x + (y - m) ** 2, 0) / sky.length), med = sky.slice().sort((x, y) => x - y)[sky.length >> 1];
    Lab.image(a, im, N, N, { lo: med - 40, hi: med + 200, map: 'gray' }); const R = [[0, 1], [985, 1025], [-5, 60], [.8, 1.06]][step]; Lab.image(b, last, N, N, { lo: R[0], hi: R[1], map: 'gray' });
    U.read({ 'Scatter of the blank sky': sd.toFixed(1) + ' e⁻', 'Best possible: photons and one reading': Math.sqrt(s * mf / 20000 + READ * READ).toFixed(1) + ' e⁻', 'Level of the blank sky': m.toFixed(0) + ' e⁻' }); };
};
}
