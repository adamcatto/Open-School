{
const { W, pen, COL } = Lab;
// Two lenses: drag the focal lengths, watch magnification and exit pupil
W.telescope = U => {
  U.cols(1); const c = U.canvas('Two stars, red and blue, seen through an objective (left) and an eyepiece', 1100, 380);
  U.slider('D', 'Aperture', 50, 400, 10, 200, x => x + ' mm'); U.slider('fo', 'Objective focal length', 500, 3000, 50, 1500, x => x + ' mm');
  U.slider('fe', 'Eyepiece focal length', 4, 40, 1, 20, x => x + ' mm'); U.slider('th', 'Angle between the stars', 0, 60, 1, 15, x => x + '′');
  U.draw = () => {
    const { D, fo, fe, th } = U.v, g = pen(c), y0 = 190, x0 = 70, sx = 860 / 3040, fE = Math.max(fe * 4, 24) * sx * 1.6, xf = x0 + fo * sx + 120, xe = xf + fE, h = D * .36;
    const lens = (x, hh, w) => { g.beginPath(); g.moveTo(x, y0 - hh); g.quadraticCurveTo(x + w, y0, x, y0 + hh); g.quadraticCurveTo(x - w, y0, x, y0 - hh); g.fillStyle = '#2a3b5e'; g.fill(); g.strokeStyle = COL.blue; g.stroke(); };
    const tilt = th * .9;
    for (const [col, t] of [[COL.blue, 0], [COL.red, tilt]]) { g.strokeStyle = col; g.lineWidth = 1.6; for (const k of [-1, -.5, 0, .5, 1]) {
      const a = k * h, slope = (t - a) / (xf - x0), ye = a + slope * (xe - x0), out = slope - ye / fE; g.beginPath(); g.moveTo(0, y0 + a - t / (xf - x0) * x0); g.lineTo(x0, y0 + a); g.lineTo(xe, y0 + ye); const X = 1100; g.lineTo(X, y0 + ye + out * (X - xe)); g.stroke(); } }
    g.lineWidth = 2; lens(x0, h + 8, 16); lens(xe, Math.max(26, h * fE / (xf - x0) + tilt * 1.3 + 14), 9);
    g.fillStyle = COL.mute; g.fillText('focus', xf - 20, y0 + 175);
    const M = fo / fe, ep = D / M; U.read({ 'Magnification': M.toFixed(0) + '×', 'Focal ratio': 'f/' + (fo / D).toFixed(1), 'Exit pupil': ep.toFixed(1) + ' mm' + (ep > 7 ? ' (wider than your eye: light lost)' : ep < .5 ? ' (too thin: dim, empty)' : ''), 'Stars appear apart by': (th * M / 60).toFixed(1) + '°', 'Useful limit': '≈ ' + 2 * D + '×' });
  };
};
// Magnify a model Jupiter: more power enlarges the blur and thins the light
W.magnify = U => {
  const n = 256, half = 240, c = U.canvas('Jupiter in the eyepiece, 8° of your view'), c2 = U.canvas('The same size, if nothing were lost');
  U.slider('D', 'Diameter of the opening', 7, 400, 1, 60, x => x + ' mm'); U.slider('M', 'Magnification', 1, 600, 1, 600, x => x + '×');
  U.choice('air', [[0, 'Above the air'], [1, 'Through average air, 1″']], 0);
  for (const [t, D, M] of [['Bare eye', 7, 1], ['Toy at 600×', 60, 600], ['Same toy at 100×', 60, 100], ['200 mm at 200×', 200, 200]]) U.button(t, () => { U.set_D(D); U.set_M(M); U.update(); });
  const G = (x, c, w) => Math.exp(-(((x - c) / w) ** 2)), belts = [[.17, .085, -.42], [-.2, .1, -.36], [.45, .04, -.2], [-.5, .045, -.18], [.8, .16, -.25], [-.82, .16, -.25]];
  const blur = (a, s) => { const h = Math.min(n, Math.ceil(3.5 * s)), k = []; let t = 0; for (let i = -h; i <= h; i++) { const q = Math.exp(-i * i / 2 / s / s); k.push(q); t += q; }
    const go = (src, dx, dy) => { const o = new Float64Array(n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let v = 0; for (let i = -h; i <= h; i++) { const X = x + i * dx, Y = y + i * dy; if (X >= 0 && Y >= 0 && X < n && Y < n) v += k[i + h] * src[Y * n + X]; } o[y * n + x] = v / t; } return o; }; return go(go(a, 1, 0), 0, 1); };
  U.draw = () => { const { D, M, air } = U.v, d = Math.min(D, 7 * M), th = 1.03 * 550e-6 / d * 206265, seen = Math.hypot(th, air) * M / 60, R = 22.5 * M / 60, px = 2 * half / n, a = new Float64Array(n * n);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const u = ((i + .5) * px - half) / R, v = ((j + .5) * px - half) / R / .935, r2 = u * u + v * v, e = Math.max(0, Math.min(1, (1 - Math.sqrt(r2)) * R / px + .5)); if (!e) continue;
      let b = .8 - .28 * G(u, .32, .13) * G(v, -.36, .065); for (const [q, w, s] of belts) b += s * G(v + .02 * Math.sin(9 * u + 40 * q) + .008 * Math.sin(31 * u + 9 * q), q, w); a[j * n + i] = b * Math.sqrt(Math.max(0, 1 - .75 * r2)) * e; }
    if (R < 1) for (const j of [n / 2 - 1, n / 2]) for (const i of [n / 2 - 1, n / 2]) a[j * n + i] = 3 * (Math.PI * R * R / 4 / px / px) ** .25; // smaller than a pixel
    const light = Math.min(1, d / M / 7) ** 2; Lab.image(c, blur(a, Math.hypot(seen, 1) / 2.355 / px).map(v => v * light ** .25), n, n, { hi: .62, map: 'gray', smooth: true }); Lab.image(c2, a, n, n, { hi: 1, map: 'gray', smooth: true });
    U.read({ 'Finest detail let through': (seen * 60 / M).toFixed(1) + '″', 'How wide it looks to you': seen < 10 ? seen.toFixed(1) + '′' : seen.toFixed(0) + '′', 'Light per patch, next to the bare eye': light > .995 ? '100%' : light < .01 ? (100 * light).toFixed(2) + '%' : (100 * light).toFixed(0) + '%', 'Verdict': M === 1 ? 'no magnification' : seen < 1 ? 'too small for your eye: magnify more' : seen < 4 ? 'you see all there is' : 'only a bigger blur' }); };
};
// Conic mirror spot diagram
W.conic = U => {
  const a = U.canvas('Rays crossing near the focus'), b = U.canvas('Spot on the detector');
  U.slider('K', 'Conic constant K (0 sphere, −1 parabola)', -2, .5, .01, 0, x => x.toFixed(2)); U.slider('F', 'Focal ratio', 1.5, 10, .1, 4, x => 'f/' + x.toFixed(1)); U.slider('q', 'Star off axis by', 0, 1800, 30, 0, x => (x / 60).toFixed(1) + '′');
  U.draw = () => {
    const { K, F, q } = U.v, R = 2 * F, f = F, t = q / 206265, pts = [], rays = [];
    const go = (x, y) => { const s2 = x * x + y * y, z = s2 / (R * (1 + Math.sqrt(1 - (1 + K) * s2 / R / R))); let n = [x, y, (1 + K) * z - R], l = Math.hypot(...n); n = n.map(v => v / l); const d = [Math.sin(t), 0, -Math.cos(t)], dn = d[0] * n[0] + d[2] * n[2], o = d.map((v, i) => v - 2 * dn * n[i]), s = (f - z) / o[2]; return [x + s * o[0], y + s * o[1], o[0] / o[2]]; };
    for (let i = 0; i < 26; i++) for (let j = 0; j < 44; j++) { const r = .5 * Math.sqrt((i + .5) / 26), p = j / 44 * Lab.TAU; pts.push(go(r * Math.cos(p), r * Math.sin(p))); }
    for (let i = -10; i <= 10; i++) rays.push(go(i / 20, 0));
    const mx = pts.reduce((s, p) => s + p[0], 0) / pts.length, my = pts.reduce((s, p) => s + p[1], 0) / pts.length, rms = Math.sqrt(pts.reduce((s, p) => s + (p[0] - mx) ** 2 + (p[1] - my) ** 2, 0) / pts.length) / f * 206265;
    let g = pen(b), ext = 1; const need = Math.max(1, ...pts.map(p => Math.hypot(p[0] - mx, p[1] - my) / f * 206265)); for (const e of [2, 5, 10, 30, 100, 300, 1000, 3000]) { ext = e; if (need < e) break; }
    g.fillStyle = COL.gold; for (const p of pts) g.fillRect(256 + (p[0] - mx) / f * 206265 / ext * 240 - 1.3, 256 - (p[1] - my) / f * 206265 / ext * 240 - 1.3, 2.6, 2.6);
    g.strokeStyle = COL.line; g.beginPath(); g.arc(256, 256, 240 / ext, 0, 7); g.stroke(); g.fillStyle = COL.mute; g.fillText(`full width ${2 * ext}″`, 14, 496);
    g = pen(a); g.strokeStyle = COL.red; g.lineWidth = 1.3; const span = Math.max(ext / 206265 * f * 1.4, 1e-6) * F * 1.6; for (const r of rays) { g.beginPath(); for (const s of [-1, 1]) { const x = r[0] + s * span * r[2]; g.lineTo(256 + (x - mx) / (span / F / 1.6) * 230, 256 - s * 256); } g.stroke(); }
    g.strokeStyle = COL.blue; g.lineWidth = 2; g.beginPath(); g.moveTo(20, 256); g.lineTo(492, 256); g.stroke(); g.fillStyle = COL.mute; g.fillText('detector', 20, 246);
    U.read({ 'rms blur': rms < .005 ? '0.00″' : rms.toFixed(2) + '″', 'Compared with 1″ of seeing': rms < 1 ? 'hidden' : 'visible' });
  };
};
// Two mirrors: bend the first away from a paraboloid, let the second make up for it
W.twomirror = U => {
  U.cols(1); const c = U.canvas('One star at three places in the picture: in the centre, 5 and 10 arcminutes off the axis', 1100, 420);
  const f1 = 16, F = 64, s0 = 3.4, sep = f1 - s0, R2 = 2 * s0 * 4 / 3, match = K => { const x = K + 1; return -2.77776 + 11.175 * x + .3379 * x * x; }; // the K of the second mirror that keeps the centre sharp
  U.slider('K', 'Main mirror K', -1.1, -.9, .001, -1, x => x.toFixed(3).replace('-', '−'));
  U.choice('m', [[1, 'Second mirror makes up for it'], [0, 'Second mirror stays as it was']], 1);
  U.button('Main mirror a paraboloid', () => { U.set_K(-1); U.update(); }); U.button('Ritchey–Chrétien', () => { U.set_K(-1.034); U.update(); });
  const hit = (p, d, z0, R, K) => { const w = p[2] - z0, a = d[0] ** 2 + d[1] ** 2 + (1 + K) * d[2] ** 2, b = p[0] * d[0] + p[1] * d[1] - R * d[2] + (1 + K) * w * d[2], q = p[0] ** 2 + p[1] ** 2 - 2 * R * w + (1 + K) * w * w, h = -(b + (b > 0 ? 1 : -1) * Math.sqrt(b * b - a * q)), t2 = q / h, t1 = Math.abs(a) > 1e-15 ? h / a : 1e9, t = Math.abs(w + t1 * d[2]) < Math.abs(w + t2 * d[2]) ? t1 : t2;
    const g = p.map((v, i) => v + t * d[i]); let n = [g[0], g[1], (1 + K) * (g[2] - z0) - R]; const l = Math.hypot(...n); n = n.map(v => v / l); const k = d[0] * n[0] + d[1] * n[1] + d[2] * n[2]; return [g, d.map((v, i) => v - 2 * k * n[i])]; };
  const spot = (K1, K2, th) => { const t = th / 206265, A = [], S = []; for (let i = 0; i < 16; i++) for (let j = 0; j < 40; j++) { const r = 4 * Math.sqrt(.09 + .91 * (i + .5) / 16), a = j / 40 * Lab.TAU; let [p, d] = hit([r * Math.cos(a), r * Math.sin(a), 6], [Math.sin(t), 0, -Math.cos(t)], 0, 2 * f1, K1); [p, d] = hit(p, d, sep, R2, K2); const u = d[0] / d[2], v = d[1] / d[2]; A.push([p[0] - u * p[2], p[1] - v * p[2]]); S.push([u, v]); }
    const mid = L => { const m = [0, 1].map(k => L.reduce((s, q) => s + q[k], 0) / L.length); return L.map(q => [q[0] - m[0], q[1] - m[1]]); }, a = mid(A), s = mid(S); let x = 0, y = 0; a.forEach((q, i) => { x += q[0] * s[i][0] + q[1] * s[i][1]; y += s[i][0] ** 2 + s[i][1] ** 2; }); // each star at its own best focus
    return a.map((q, i) => [q[0] - s[i][0] * x / y, q[1] - s[i][1] * x / y].map(v => v / F * 206265)); };
  U.draw = () => {
    const K1 = U.v.K, K2 = match(U.v.m ? K1 : -1), P = [0, 300, 600].map(t => spot(K1, K2, t)), rms = P.map(p => Math.sqrt(p.reduce((s, q) => s + q[0] ** 2 + q[1] ** 2, 0) / p.length)), g = pen(c), need = Math.max(...P.flat().map(q => Math.hypot(...q)));
    const e = [1.2, 2.5, 5, 10, 20].find(v => v > need) || 40; P.forEach((p, i) => { const x = 190 + i * 360, y = 190; g.strokeStyle = COL.line; g.lineWidth = 2; g.strokeRect(x - 170, y - 170, 340, 340); g.fillStyle = COL.gold; for (const q of p) g.fillRect(x + q[0] / e * 170 - 1.5, y - q[1] / e * 170 - 1.5, 3, 3); const r = .35 / e * 170; g.strokeStyle = COL.red; g.beginPath(); g.arc(x - 162 + r, y + 162 - r, r, 0, 7); g.stroke(); g.fillStyle = COL.mute; g.fillText(['in the centre', '5′ off the axis', '10′ off the axis'][i], x - 165, y + 210); });
    g.fillText(`box ${2 * e}″`, 990, 400);
    U.read({ 'Second mirror K': K2.toFixed(2).replace('-', '−'), 'Blur in the centre': rms[0].toFixed(2) + '″ rms', 'at 5′': rms[1].toFixed(2) + '″', 'at 10′': rms[2].toFixed(2) + '″' });
  };
};
const N = 256;
const hex = (x, y) => { const P = .406, q = P / 2 * .96; for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) { if (Math.max(Math.abs(a), Math.abs(b), Math.abs(a + b)) > 2 || (!a && !b)) continue; const u = x - P * .866 * b, v = y - P * (a + b / 2); if (Math.abs(v) < q && Math.abs(u * .866 + v / 2) < q && Math.abs(u * .866 - v / 2) < q) return 1; } return 0; };
const SH = { disc: (x, y, r) => r <= 1, obstructed: (x, y, r) => r <= 1 && r > .33 && Math.abs(x) > .025 && Math.abs(y) > .025, jwst: hex, square: (x, y) => Math.abs(x) < .8 && Math.abs(y) < .8, triangle: (x, y) => y > -.5 && y < 1 - 1.732 * Math.abs(x), two: (x, y) => Math.hypot(Math.abs(x) - .75, y) < .2, golay: (x, y) => [[0, .8], [-.75, -.35], [.75, -.35], [.3, .1]].some(([a, b]) => Math.hypot(x - a, y - b) < .17) };
const fill = f => { const A = new Float64Array(N * N), R = N / 8; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i - N / 2) / R, y = (j - N / 2) / R; if (Math.abs(x) <= 1.2 && Math.abs(y) <= 1.2 && f(x, y, Math.hypot(x, y))) A[j * N + i] = 1; } return A; };
// The chain of arrows from strips of a mirror, square or round
W.chain = U => {
  const K = 24, a = U.canvas('The mirror in 24 strips, and the arrow of each'), b = U.canvas('The arrows joined up: red is the sum'), c = U.canvas('Brightness across the image of a star'); U.cols(3);
  const area = x => x * Math.sqrt(Math.max(0, 1 - x * x)) + Math.asin(x), ks = Array.from({ length: K }, (_, k) => k);
  const wt = { square: ks.map(() => 1 / K), round: ks.map(k => (area(2 * (k + 1) / K - 1) - area(2 * k / K - 1)) / Math.PI) };
  const chain = (w, q) => { let x = 0, y = 0; return [[0, 0], ...w.map((v, k) => { const p = Lab.TAU * q * (k + .5) / K; return [x += v * Math.cos(p), y += v * Math.sin(p)]; })]; }, len = z => Math.hypot(...z[K]);
  U.slider('q', 'Angle from the centre of the image', 0, 3, .01, .5, x => x.toFixed(2) + ' λ/D'); U.choice('m', [['square', 'Square mirror'], ['round', 'Round mirror']], 'square');
  const arr = (g, x0, y0, x1, y1, h) => { const t = Math.atan2(y1 - y0, x1 - x0); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1 - h * Math.cos(t - .45), y1 - h * Math.sin(t - .45)); g.lineTo(x1 - h * Math.cos(t + .45), y1 - h * Math.sin(t + .45)); g.fill(); };
  U.draw = () => { const { q, m } = U.v, w = wt[m], z = chain(w, q), L = len(z), s = 460 / K; let g = pen(a);
    ks.forEach(k => { const x = 26 + k * s, u = (k + .5) / K * 2 - 1, h = 230 * (m === 'round' ? Math.sqrt(1 - u * u) : 1), p = Lab.TAU * q * (k + .5) / K; g.fillStyle = '#20263a'; g.fillRect(x + 1, 256 - h, s - 2, 2 * h); g.strokeStyle = g.fillStyle = COL.blue; arr(g, x + s / 2 - 8 * Math.cos(p), 256 + 8 * Math.sin(p), x + s / 2 + 8 * Math.cos(p), 256 - 8 * Math.sin(p), 6); });
    g = pen(b); const xs = z.map(p => p[0]), ys = z.map(p => p[1]), cx = (Math.min(...xs) + Math.max(...xs)) / 2, cy = (Math.min(...ys) + Math.max(...ys)) / 2, P = p => [256 + (p[0] - cx) * 470, 256 - (p[1] - cy) * 470]; g.strokeStyle = g.fillStyle = COL.blue; for (let k = 0; k < K; k++) arr(g, ...P(z[k]), ...P(z[k + 1]), Math.min(8, 300 * w[k])); if (L > .01) { g.strokeStyle = g.fillStyle = COL.red; g.lineWidth = 4; arr(g, ...P(z[0]), ...P(z[K]), 15); }
    g = pen(c); const X = v => 256 + v * 80, Y = v => 470 - v * 430; g.strokeStyle = COL.line; g.beginPath(); g.moveTo(16, 470); g.lineTo(496, 470); g.stroke(); g.strokeStyle = COL.blue; g.lineWidth = 3; g.beginPath(); for (let v = -3; v <= 3.001; v += .02) g.lineTo(X(v), Y(len(chain(w, v)) ** 2)); g.stroke(); g.fillStyle = COL.red; g.beginPath(); g.arc(X(q), Y(L * L), 8, 0, 7); g.fill(); g.fillStyle = COL.mute; g.textAlign = 'center'; for (const v of [-2, -1, 0, 1, 2]) g.fillText(v, X(v), 492); g.textAlign = 'left';
    U.read({ 'Lag from edge to edge': q.toFixed(2) + ' wavelengths', 'Length of the sum': L.toFixed(2), 'Brightness (its square)': (L * L).toFixed(3) }); };
};
// Paint any aperture, see the star it makes
W.aperture = U => {
  let A = fill(SH.jwst); const w = 80, o = (N - w) / 2; const a = U.canvas('Aperture: draw on it', 512, 512, 'draw'), b = U.canvas('Image of a star, log brightness');
  const sum = () => A.reduce((s, v) => s + v, 0);
  U.choice('s', [['disc', 'Disc'], ['obstructed', 'Hubble-like'], ['jwst', 'JWST'], ['square', 'Square'], ['triangle', 'Triangle'], ['two', 'Two holes'], ['golay', 'Four holes']], 'jwst', k => { A = fill(SH[k]); U.update(); });
  U.choice('m', [[1, 'Brush: add glass'], [0, 'Brush: block']], 0); U.button('Clear all', () => { A.fill(0); U.update(); });
  U.slider('b', 'Brush size', 1, 12, 1, 3); U.slider('dec', 'Faintest level shown', 1, 5, .5, 3.5, x => '1 / ' + Math.round(10 ** x).toLocaleString());
  let down = false; const paint = e => { const r = a.getBoundingClientRect(), x = o + (e.clientX - r.left) / r.width * w, y = o + (1 - (e.clientY - r.top) / r.height) * w, q = U.v.b; for (let j = -q; j <= q; j++) for (let i = -q; i <= q; i++) if (i * i + j * j <= q * q) { const X = Math.floor(x + i), Y = Math.floor(y + j); if (X >= o && X < o + w && Y >= o && Y < o + w) A[Y * N + X] = U.v.m; } U.update(); };
  a.onpointerdown = e => { down = true; a.setPointerCapture(e.pointerId); paint(e); }; a.onpointermove = e => down && paint(e); a.onpointerup = a.onpointercancel = () => down = false;
  U.draw = () => { Lab.image(a, A, N, N, { hi: 1.25, map: 'gray', crop: [o, o, w, w] }); const p = Lab.psf(A, null, N); Lab.image(b, p, N, N, { f: Lab.logf(U.v.dec), crop: [64, 64, 128, 128] }); const s = sum(); U.read({ 'Glass, relative to a full disc': (100 * s / (Math.PI * (N / 8) ** 2)).toFixed(0) + '%', 'Shown on the right': '32 λ/D across' }); };
};
// Two stars approaching
W.resolve = U => {
  const M = 129, a = U.canvas('What the camera records'), b = U.canvas('Brightness along the line joining them');
  U.slider('s', 'Separation', 0, 200, 1, 60, x => x + ' mas'); U.slider('D', 'Aperture', .5, 39, .1, 2.4, x => x.toFixed(1) + ' m'); U.slider('l', 'Wavelength', 300, 5000, 10, 550, x => x < 1000 ? x + ' nm' : (x / 1000).toFixed(2) + ' µm'); U.slider('p', 'Photons', 2, 7, .1, 5.5, x => Math.round(10 ** x).toLocaleString()); U.slider('c', 'Brightness of the second star', .01, 1, .01, 1, x => Math.round(x * 100) + '%');
  const J1 = x => { if (x < 8) { let t = x / 2, s = t, k = 1, z = t; while (Math.abs(z) > 1e-12 && k < 60) { z *= -(x * x / 4) / (k * (k + 1)); s += z; k++; } return s; } return Math.sqrt(2 / Math.PI / x) * (Math.cos(x - 2.35619449) - .375 / x * Math.sin(x - 2.35619449)); };
  const tab = new Float64Array(6000).map((_, i) => { const v = Math.PI * i / 150; return v ? (2 * J1(v) / v) ** 2 : 1; }), airy = q => { const i = Math.abs(q) * 150; return i < 5998 ? tab[i | 0] : 0; };
  U.draw = () => { const { s, D, l, p, c } = U.v, ld = l * 1e-9 / D * 206265e3, half = 200, I = new Float64Array(M * M); let tot = 0; const r = Lab.rng(5);
    for (let j = 0; j < M; j++) for (let i = 0; i < M; i++) { const x = (i / (M - 1) * 2 - 1) * half, y = (j / (M - 1) * 2 - 1) * half; tot += I[j * M + i] = airy(Math.hypot(x + s / 2, y) / ld) + c * airy(Math.hypot(x - s / 2, y) / ld); }
    const k = 10 ** p / tot; Lab.image(a, I.map(v => Lab.poisson(v * k, r)), M, M, { f: t => t ** .6 });
    const g = pen(b); const plot = (f, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); for (let i = 0; i <= 500; i++) { const x = (i / 250 - 1) * half; g.lineTo(6 + i, 480 - f(x) * 215); } g.stroke(); }; const f1 = x => airy((x + s / 2) / ld), f2 = x => c * airy((x - s / 2) / ld); plot(f1, COL.mute, 1.5); plot(f2, COL.mute, 1.5); plot(x => f1(x) + f2(x), COL.red, 3);
    const R = 1.22 * ld; U.read({ 'Rayleigh limit 1.22 λ/D': R.toFixed(R < 10 ? 1 : 0) + ' mas', 'Separation ÷ limit': (s / R).toFixed(2), 'Frame': '0.4″ across' }); };
};
// Zernike explorer
const Z = [['Defocus', (x, y, r2) => Math.sqrt(3) * (2 * r2 - 1)], ['Astigmatism', (x, y) => Math.sqrt(6) * (x * x - y * y)], ['Coma', (x, y, r2) => Math.sqrt(8) * (3 * r2 - 2) * x], ['Trefoil', (x, y) => Math.sqrt(8) * (x * x * x - 3 * x * y * y)], ['Spherical', (x, y, r2) => Math.sqrt(5) * (6 * r2 * r2 - 6 * r2 + 1)]];
W.zernike = U => {
  U.cols(3); const a = U.canvas('Wavefront error'), b = U.canvas('Star, in focus'), c = U.canvas('Contrast kept, coarse to fine');
  Z.forEach(([n], i) => U.slider('z' + i, n, -.5, .5, .01, i === 2 ? .12 : 0, x => x.toFixed(2) + ' waves rms'));
  const set = v => { v.forEach((x, i) => U['set_z' + i](x)); U.update(); }; U.button('Perfect', () => set([0, 0, 0, 0, 0])); U.button('Hubble, 1990', () => set([0, 0, 0, 0, .48])); U.button('Random mirror', () => set(Z.map(() => +((Math.random() - .5) * .3).toFixed(2))));
  const A = fill(SH.disc), ref = Lab.psf(A, null, N), pk = Math.max(...ref);
  const mtf = p => { const re = Lab.shift(p, N), im = new Float64Array(N * N); Lab.fft2(re, im, N); const o = []; for (let i = 0; i <= 64; i++) o.push(Math.hypot(re[i], im[i]) / re[0]); return o; }, m0 = mtf(ref);
  U.draw = () => { const P = new Float64Array(N * N), S = new Float64Array(N * N).fill(-1e9), R = N / 8; for (let j = 95; j < 162; j++) for (let i = 95; i < 162; i++) { const k = j * N + i; if (!A[k]) continue; const x = (i - 128) / R, y = (j - 128) / R, r2 = x * x + y * y; let w = 0; Z.forEach(([, f], q) => w += U.v['z' + q] * f(x, y, r2)); P[k] = w * Lab.TAU; S[k] = w; }
    Lab.image(a, S, N, N, { lo: -1, hi: 1, map: 'div', crop: [92, 92, 73, 73] }); const p = Lab.psf(A, P, N), s = Math.max(...p) / pk; Lab.image(b, p, N, N, { hi: Math.max(...p), f: t => Math.sqrt(t), crop: [92, 92, 73, 73] });
    const g = pen(c), pl = (m, col, w) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); m.forEach((v, i) => g.lineTo(20 + i * 7.4, 480 - v * 450)); g.stroke(); }; pl(m0, COL.mute, 2); pl(mtf(p), COL.red, 4); g.font = '500 20px Archivo'; g.fillStyle = COL.mute; g.fillText('perfect', 300, 200);
    const rms = Math.hypot(...Z.map((_, i) => U.v['z' + i])); U.read({ 'Total error': rms.toFixed(2) + ' waves rms', 'Strehl (peak ÷ perfect)': s.toFixed(2), 'exp(−σ²) predicts': Math.exp(-((Lab.TAU * rms) ** 2)).toFixed(2) }); };
};
}
