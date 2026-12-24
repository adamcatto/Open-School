{
const { W, pen, COL, P, TAU } = Lab;

// A plane wave meets a hard disc of radius 1. This is the exact solution, a sum of ring-shaped waves (Bessel functions)
W.probe = U => {
  const a = U.canvas('The wave runs to the right and meets the disc'), b = U.canvas('What a screen behind the disc records'), n = 180, L = 6, M = 700, R1 = 8.6, half = n / 2;
  const D = a.getContext('2d').createImageData(n, n), tmp = document.createElement('canvas'); tmp.width = tmp.height = n;
  const re = new Float64Array(half * n), im = new Float64Array(half * n); let disc = true, made = '', phase = 0, last = 0, run = true;
  U.slider('w', 'Wavelength, compared with the width of the disc', -2, 3, .05, -1.5, x => (2 ** x).toFixed(2) + ' ×');
  const take = U.button('Take the disc away', () => { disc = !disc; take.textContent = disc ? 'Take the disc away' : 'Put the disc back'; U.update(); });
  const pause = U.button('Pause', () => { run = !run; pause.textContent = run ? 'Pause' : 'Go on'; });
  // J_0..J_N and Y_0..Y_N at x: J from the top down, Y from the bottom up
  const bessel = (x, N) => {
    const top = 2 * Math.ceil((Math.max(x, N) + 30) / 2), J = new Float64Array(top + 2), Y = new Float64Array(N + 1); J[top] = 1e-250;
    for (let k = top; k > 0; k--) { J[k - 1] = 2 * k / x * J[k] - J[k + 1]; if (Math.abs(J[k - 1]) > 1e200) for (let i = k - 1; i <= top; i++) J[i] *= 1e-200; }
    let s = J[0]; for (let k = 2; k <= top; k += 2) s += 2 * J[k]; for (let k = 0; k <= top; k++) J[k] /= s;
    const g = Math.log(x / 2) + .5772156649015329; let y0 = g * J[0], y1 = -J[0] / x + (g - 1) * J[1];
    for (let k = 1; 2 * k + 1 <= top; k++) { const q = k % 2 ? -1 : 1; y0 -= 2 * q * J[2 * k] / k; y1 -= q * (2 * k + 1) / (k * (k + 1)) * J[2 * k + 1]; }
    Y[0] = 2 / Math.PI * y0; Y[1] = 2 / Math.PI * y1; for (let k = 1; k < N; k++) Y[k + 1] = 2 * k / x * Y[k] - Y[k - 1]; return [J, Y]; };
  const solve = () => {
    const k = Math.PI / 2 ** U.v.w, N = Math.ceil(k) + 10, C = [], [J, Y] = bessel(k, N + 1), d = (F, m) => m ? (F[m - 1] - F[m + 1]) / 2 : -F[1];
    for (let m = 0; m <= N; m++) { const p = d(J, m), q = d(Y, m), z = p * p + q * q, e = -(m ? 2 : 1) / z, x = e * p * p, y = -e * p * q, t = m % 4; C.push(t === 0 ? [x, y] : t === 1 ? [-y, x] : t === 2 ? [-x, -y] : [y, -x]); }      // times i^m
    const A = [], B = []; for (let j = 0; j <= M; j++) { const [p, q] = bessel(k * (1 + (R1 - 1) * j / M), N + 1); const u = new Float64Array(N + 1), v = new Float64Array(N + 1); for (let m = 0; m <= N; m++) { u[m] = C[m][0] * p[m] - C[m][1] * q[m]; v[m] = C[m][0] * q[m] + C[m][1] * p[m]; } A.push(u); B.push(v); }
    for (let j = 0; j < half; j++) for (let i = 0; i < n; i++) {
      const x = (i + .5) / n * 2 * L - L, y = (j + .5) / n * 2 * L, r = Math.hypot(x, y), o = j * n + i; let u = 0, v = 0; if (r < 1 && disc) { re[o] = NaN; continue; }
      if (disc) { const f = (r - 1) / (R1 - 1) * M, l = Math.min(M - 1, f | 0), h = f - l, c = x / r; let c0 = 1, c1 = c; for (let m = 0; m <= N; m++) { u += c0 * (A[l][m] * (1 - h) + A[l + 1][m] * h); v += c0 * (B[l][m] * (1 - h) + B[l + 1][m] * h); [c0, c1] = [c1, 2 * c * c1 - c0]; } }
      re[o] = u + Math.cos(k * x); im[o] = v + Math.sin(k * x); } };
  const paint = () => {
    const c = Math.cos(phase), s = Math.sin(phase), lo = [60, 120, 240], md = [22, 26, 44], hi = [240, 90, 84];
    for (let j = 0; j < half; j++) for (let i = 0; i < n; i++) { const o = j * n + i, w = re[o] * c + im[o] * s, t = Math.min(1, Math.abs(w) / 1.7), e = w > 0 ? hi : lo; for (const y of [half + j, half - 1 - j]) { const q = 4 * (y * n + i); for (let z = 0; z < 3; z++) D.data[q + z] = Number.isNaN(w) ? 14 : md[z] + t * (e[z] - md[z]); D.data[q + 3] = 255; } }
    tmp.getContext('2d').putImageData(D, 0, 0); const g = pen(a); g.imageSmoothingEnabled = true; g.drawImage(tmp, 0, 0, 512, 512); if (disc) { P.dot(g, 256, 256, 256 / L, '#0b0c12'); P.ring(g, 256, 256, 256 / L, COL.ink, 2.5); P.text(g, 'disc', 256, 262, COL.ink, 'center', 18); } P.line(g, [[509, 0], [509, 512]], COL.gold, 5); };
  U.loop(t => { const dt = Math.min(.05, (t - last) / 1000); last = t; if (run && made) { phase = (phase + dt * 3) % TAU; paint(); } });
  U.draw = () => {
    const key = U.v.w + ' ' + disc; if (key !== made) { solve(); made = key; } paint();
    const g = pen(b), X = v => 60 + v * 210, Y = j => 256 - j * 256 / half, I = j => re[j * n + n - 1] ** 2 + im[j * n + n - 1] ** 2, pts = []; for (let j = half - 1; j >= 0; j--) pts.push([X(I(j)), Y(j + .5)]); for (let j = 0; j < half; j++) pts.push([X(I(j)), Y(-j - .5)]);
    g.fillStyle = 'rgba(230,171,60,.10)'; g.fillRect(60, 256 - 256 / L, 440, 512 / L); P.text(g, 'straight behind the disc', 490, 256 - 256 / L - 8, COL.mute, 'right', 16);
    P.line(g, [[X(0), 8], [X(0), 470]], COL.mute, 1.5); P.line(g, [[X(1), 8], [X(1), 470]], COL.mute, 1.5, [6, 6]); P.text(g, 'none', X(0), 494, COL.mute, 'center', 16); P.text(g, 'as without the disc', X(1), 494, COL.mute, 'center', 16); g.save(); g.beginPath(); g.rect(0, 0, 512, 470); g.clip(); P.line(g, pts, COL.gold, 3); g.restore();
    let least = 9, most = 0; for (let j = 0; j < half; j++) { least = Math.min(least, I(j)); most = Math.max(most, I(j)); }
    U.read({ 'Wavelength': (2 ** U.v.w).toFixed(2) + ' × the width of the disc', 'Weakest place on the screen': (least * 100).toFixed(0) + '%', 'Strongest place': (most * 100).toFixed(0) + '%' });
  };
};
}
