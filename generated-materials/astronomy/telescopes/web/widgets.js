// Small shared library for interactive figures: FFT, colour maps, canvases, sliders.
const Lab = (() => {
  const W = {}, TAU = 2 * Math.PI;
  // In-place radix-2 FFT of complex data (re, im), length n = power of two, stride s, offset o
  const tw = {};
  function fft(re, im, n, o = 0, s = 1) {
    for (let i = 1, j = 0; i < n; i++) { let b = n >> 1; for (; j & b; b >>= 1) j ^= b; j ^= b;
      if (i < j) { const a = o + i * s, c = o + j * s; let t = re[a]; re[a] = re[c]; re[c] = t; t = im[a]; im[a] = im[c]; im[c] = t; } }
    const T = tw[n] ||= (() => { const c = new Float64Array(n / 2), q = new Float64Array(n / 2); for (let i = 0; i < n / 2; i++) { c[i] = Math.cos(TAU * i / n); q[i] = -Math.sin(TAU * i / n); } return [c, q]; })();
    for (let l = 2; l <= n; l <<= 1) { const h = l >> 1, d = n / l;
      for (let i = 0; i < n; i += l) for (let k = 0; k < h; k++) {
        const a = o + (i + k) * s, b = a + h * s, c = T[0][k * d], q = T[1][k * d], x = re[b] * c - im[b] * q, y = re[b] * q + im[b] * c;
        re[b] = re[a] - x; im[b] = im[a] - y; re[a] += x; im[a] += y; } }
  }
  const fft2 = (re, im, n) => { for (let y = 0; y < n; y++) fft(re, im, n, y * n, 1); for (let x = 0; x < n; x++) fft(re, im, n, x, n); };
  const ifft2 = (re, im, n) => { fft2(im, re, n); const k = 1 / (n * n); for (let i = 0; i < n * n; i++) { re[i] *= k; im[i] *= k; } };
  const shift = (a, n) => { const b = new a.constructor(n * n), h = n >> 1; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) b[((y + h) % n) * n + (x + h) % n] = a[y * n + x]; return b; };
  // |FFT|^2 of a pupil with amplitude A and phase P (radians), centred
  function psf(A, P, n) { const re = new Float64Array(n * n), im = new Float64Array(n * n);
    for (let i = 0; i < n * n; i++) if (A[i]) { re[i] = A[i] * (P ? Math.cos(P[i]) : 1); im[i] = P ? A[i] * Math.sin(P[i]) : 0; }
    fft2(re, im, n); for (let i = 0; i < n * n; i++) re[i] = re[i] * re[i] + im[i] * im[i]; return shift(re, n); }
  const convolve = (img, k, n) => { const ar = Float64Array.from(img), ai = new Float64Array(n * n), br = shift(k, n), bi = new Float64Array(n * n);
    fft2(ar, ai, n); fft2(br, bi, n); for (let i = 0; i < n * n; i++) { const x = ar[i] * br[i] - ai[i] * bi[i]; ai[i] = ar[i] * bi[i] + ai[i] * br[i]; ar[i] = x; } ifft2(ar, ai, n); return ar; };
  const ramp = (...st) => { const L = new Uint8ClampedArray(768); for (let i = 0; i < 256; i++) { const t = i / 255 * (st.length - 1), k = Math.min(st.length - 2, t | 0), f = t - k; for (let c = 0; c < 3; c++) L[i * 3 + c] = st[k][c] + f * (st[k + 1][c] - st[k][c]); } return L; };
  const maps = { glow: ramp([0, 0, 0], [27, 17, 64], [106, 36, 112], [200, 65, 63], [245, 154, 58], [255, 246, 216]), gray: ramp([0, 0, 0], [255, 255, 255]), div: ramp([60, 120, 240], [22, 26, 44], [240, 90, 84]) };
  const tmp = document.createElement('canvas');
  // Draw array a (w x h, row 0 at the bottom) scaled to the canvas
  function image(cv, a, w, h, { lo = 0, hi = null, map = 'glow', f = null, smooth = false, crop = null } = {}) {
    if (hi === null) { hi = -1e300; for (const v of a) if (v > hi) hi = v; }
    const [x0, y0, cw, chh] = crop || [0, 0, w, h], M = maps[map]; tmp.width = cw; tmp.height = chh;
    const g = tmp.getContext('2d'), d = g.createImageData(cw, chh);
    for (let y = 0; y < chh; y++) for (let x = 0; x < cw; x++) { const v = a[(y + y0) * w + x + x0]; let t = (v - lo) / (hi - lo); t = t < 0 ? 0 : t > 1 ? 1 : t; if (f) t = f(t); const i = (Math.max(0, Math.min(1, t)) * 255 | 0) * 3, o = ((chh - 1 - y) * cw + x) * 4; if (v < -1e8) { d.data[o + 3] = 255; continue; } d.data[o] = M[i]; d.data[o + 1] = M[i + 1]; d.data[o + 2] = M[i + 2]; d.data[o + 3] = 255; }
    g.putImageData(d, 0, 0); const c = cv.getContext('2d'); c.imageSmoothingEnabled = smooth; c.drawImage(tmp, 0, 0, cv.width, cv.height);
  }
  const logf = dec => t => t <= 0 ? 0 : 1 + Math.log10(t) / dec;
  const rng = (s = 1) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const gauss = r => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(TAU * r());
  const poisson = (m, r) => { if (m > 40) return Math.max(0, Math.round(m + Math.sqrt(m) * gauss(r))); const L = Math.exp(-m); let k = 0, p = 1; do { k++; p *= r(); } while (p > L); return k - 1; };
  // On a phone the whole figure fits on the screen: one picture large, the others small beside it until tapped, controls below or at the side.
  // Inside a frame of this site the screen is that of the page around it.
  const view = (() => { try { return parent.document ? parent : window; } catch { return window; } })();
  const screenHeight = () => { const d = view.document, e = d.createElement('div'); e.style.cssText = 'position:absolute;visibility:hidden;height:100svh'; d.body.append(e); const h = e.offsetHeight || view.innerHeight; e.remove();
    return h - (parseFloat(view.getComputedStyle(d.documentElement).scrollPaddingTop) || 0); };   // less the bar that covers the top
  function fitter(root, cv, side) {
    const small = view.matchMedia('(max-width:600px),(max-height:500px)'), GAP = 10, PAD = 24; let big = 0, was = '', space = '', tall = 0;
    const px = (e, k, x) => e.style.setProperty(k, Math.floor(x) + 'px');
    // Sizes for the pictures in a space of w by h: the large one, the small ones, and whether to stack them instead
    function sizes(figs, w, h) {
      const asp = figs.map(f => { const c = f.lastChild; return c.width / c.height; }), lab = figs.map(f => f.firstChild.offsetHeight + 4), k = figs.length - 1, sum = a => a.reduce((x, y) => x + y, 0);
      const stack = Math.min(w, (h - sum(lab) - k * GAP) / sum(asp.map(a => 1 / a))); if (!k) return { stack: true, L: stack };
      const a = asp[big], b = Math.min(...asp.filter((_, i) => i !== big)), text = k > 2 ? 18 : 32, small = L => ((L / a - (k - 1) * 6) / k - text) * b;
      let L = w * .64; while (L < w * .8 && small(L) < w - GAP - L) L++;
      L = Math.max(40, Math.min(L, (h - lab[big]) * a)); return stack >= .9 * L ? { stack: true, L: stack } : { L, S: Math.max(40, Math.min(L, w - GAP - L, small(L))) };
    }
    function place() {
      const on = small.matches, figs = [...cv.children]; if (!on || !figs.length) { if (was) { root.classList.remove('fit', 'beside', 'tight'); cv.classList.remove('stack'); cv.style.width = side.style.maxHeight = ''; figs.forEach(mark); was = space = ''; } return; }
      root.classList.add('fit'); const w = root.clientWidth - PAD, H = screenHeight(); if (w <= 0) return;
      const beside = w > 500; root.classList.toggle('beside', beside); if (space !== w + ' ' + H) { space = w + ' ' + H; tall = 0; root.classList.remove('tight'); if (beside) px(cv, 'width', w * .56); }
      const over = () => (tall = Math.max(tall, side.scrollHeight)) > H - PAD - (beside ? 0 : GAP + 200); if (over() && !root.classList.contains('tight')) { root.classList.add('tight'); tall = 0; over(); }
      const now = [w, H, tall, big].join(); if (now === was) return; was = now;
      let cw = beside ? w * (root.classList.contains('tight') ? .5 : .56) : w, h = H - PAD - (beside ? 0 : tall + GAP); h = Math.max(h, beside ? 120 : Math.min(170, H * .4));
      for (let i = 0; i < 4; i++) { cv.classList.add('stack'); px(cv, 'width', cw); const z = sizes(figs, cw, h); cv.classList.toggle('stack', !!z.stack); figs.forEach(mark); px(cv, '--large', z.L); px(cv, '--small', z.S || 0); cv.style.setProperty('--others', figs.length - 1); cv.style.setProperty('--lines', figs.length > 3 ? 1 : 2);
        const over = cv.offsetHeight - h; if (over > 0 && z.S !== 40) h -= over; else if (beside && !i) cw = z.stack ? z.L : z.L + GAP + z.S; else break; }
      px(side, 'max-height', beside ? H - PAD : H - PAD - GAP - cv.offsetHeight);
    }
    // A small picture works as a button that makes it the large one
    function mark(f, i) { const s = root.classList.contains('fit') && !cv.classList.contains('stack') && i !== big; f.classList.toggle('small', s); if (s) { f.tabIndex = 0; f.setAttribute('role', 'button'); f.setAttribute('aria-label', 'Enlarge: ' + f.firstChild.textContent); } else { f.removeAttribute('role'); f.removeAttribute('aria-label'); f.removeAttribute('tabindex'); } }
    const pick = e => { const f = e.target.closest('figure.small'); if (!f) return; big = [...cv.children].indexOf(f); place(); };
    cv.addEventListener('click', pick); cv.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { if (e.target.closest('figure.small')) e.preventDefault(); pick(e); } });
    const ro = new ResizeObserver(place); ro.observe(root); [...side.children].forEach(e => ro.observe(e)); view.addEventListener('resize', place); return place;
  }
  function ui(root, name) {
    const mk = (t, c, p) => { const e = document.createElement(t); if (c) e.className = c; p.append(e); return e; };
    const cv = mk('div', 'cv', root), side = mk('div', 'side', root), ctl = mk('div', 'ctl', side), bt = mk('div', 'btns', side), rd = mk('div', 'read', side); rd.setAttribute('aria-live', 'off');
    let n = 0, queued = 0; const v = {}, U = { v, draw: () => { }, cols: k => cv.style.setProperty('--n', k), fit: fitter(root, cv, side) };
    U.update = () => { if (!queued) queued = requestAnimationFrame(() => { queued = 0; U.draw(); }); };
    U.canvas = (lab, w = 512, h = w, cls) => { const f = mk('figure', '', cv); mk('p', 'lab', f).textContent = lab; const c = mk('canvas', cls, f); c.width = w; c.height = h; c.setAttribute('role', 'img'); c.setAttribute('aria-label', lab); return c; };
    U.slider = (k, lab, min, max, step, val, fmt = x => x) => { const l = mk('label', '', ctl); mk('span', '', l).textContent = lab; const o = mk('output', '', l), i = mk('input', '', l);
      i.type = 'range'; i.id = `${name}-${k}`; i.min = min; i.max = max; i.step = step; i.value = val; l.htmlFor = i.id; const set = () => { v[k] = +i.value; o.textContent = fmt(v[k]); }; set(); i.oninput = () => { set(); U.update(k); U.on?.(k); };
      U['set_' + k] = x => { i.value = x; set(); }; return i; };
    U.choice = (k, opts, val, cb) => { v[k] = val; const bs = opts.map(([id, t]) => { const b = mk('button', '', bt); b.type = 'button'; b.textContent = t; b.onclick = () => { v[k] = id; mark(); cb ? cb(id) : U.update(); }; return [id, b]; }); const mark = () => bs.forEach(([id, b]) => b.setAttribute('aria-pressed', id === v[k])); mark(); U['set_' + k] = x => { v[k] = x; mark(); }; };
    U.button = (t, f) => { const b = mk('button', '', bt); b.type = 'button'; b.textContent = t; b.onclick = f; return b; };
    U.read = o => rd.replaceChildren(...Object.entries(o).map(([k, x]) => { const s = document.createElement('span'); s.textContent = k; const b = document.createElement('b'); b.textContent = x; s.append(b); return s; }));
    // animation that runs only while the figure is on screen
    U.loop = f => { let on = false, id = 0; const step = t => { if (!on) return; f(t); id = requestAnimationFrame(step); }; new IntersectionObserver(e => { const w = e[e.length - 1].isIntersecting; if (w && !on) { on = true; id = requestAnimationFrame(step); } if (!w) { on = false; cancelAnimationFrame(id); } }).observe(root); };
    return U;
  }
  const pen = c => { const g = c.getContext('2d'); g.clearRect(0, 0, c.width, c.height); g.lineWidth = 2; g.lineJoin = 'round'; g.font = '500 15px Archivo, sans-serif'; return g; };
  const COL = { ink: '#e9e9ee', mute: '#a9acb8', line: '#373a48', blue: '#7aa5ff', red: '#ff7d77', teal: '#3ec4ae', gold: '#e6ab3c', violet: '#b195f5' };
  addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-w]').forEach(root => {
    const go = () => { const n = root.dataset.w; if (!W[n]) throw Error('no widget ' + n); root.replaceChildren(); const U = ui(root, n); W[n](U, root); U.draw(); U.fit(); };
    const io = new IntersectionObserver(e => { if (e.some(x => x.isIntersecting)) { io.disconnect(); go(); } }, { rootMargin: '600px' }); io.observe(root);
  }));
  return { W, fft, fft2, ifft2, shift, psf, convolve, image, logf, rng, gauss, poisson, pen, COL, TAU };
})();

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

{
const { W, pen, COL } = Lab;
const seg = (g, pts, col, w = 2) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); pts.forEach(p => g.lineTo(...p)); g.stroke(); };
const dot = (g, x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
const text = (g, s, x, y, col = COL.ink, al = 'left', size = 20) => { g.font = `500 ${size}px Archivo, sans-serif`; g.fillStyle = col; g.textAlign = al; g.fillText(s, x, y); };

// The Plough on a card behind an opening, with or without a lens. Lengths in mm, focal length 100
const PLOUGH = [[165.93, 61.75, 1.79], [165.46, 56.38, 2.37], [178.46, 53.69, 2.44], [183.86, 57.03, 3.31], [193.51, 55.96, 1.77], [200.98, 54.93, 2.23], [206.89, 49.31, 1.86]].map(([ra, dec, m]) => {
  const R = Math.PI / 180, a = (ra - 186.5) * R, d = dec * R, c = 56 * R, q = Math.sin(c) * Math.sin(d) + Math.cos(c) * Math.cos(d) * Math.cos(a);
  return [-Math.cos(d) * Math.sin(a) / q, (Math.cos(c) * Math.sin(d) - Math.sin(c) * Math.cos(d) * Math.cos(a)) / q, 10 ** (-.4 * m)]; });
W.image = U => {
  const a = U.canvas('From the side: light from three of the stars', 512, 512), b = U.canvas('What falls on the card, seen from behind it'), F = 100, SIZE = 72, N = 256, MIN = .7;
  U.slider('w', 'Width of the opening', 2, 50, 1, 30, x => x + ' mm'); U.slider('d', 'Distance of the card', 50, 150, 1, 78, x => x + ' mm');
  U.choice('lens', [[1, 'Lens in the opening'], [0, 'No lens']], 1); U.choice('half', [[0, 'Whole opening'], [1, 'Upper half covered']], 0);
  U.draw = () => {
    const { w, d, lens, half } = U.v, k = lens ? 1 - d / F : 1, r = w / 2 * Math.abs(k), I = new Float64Array(N * N), g = pen(a), X = x => 170 + x * 2.05, Y = y => 256 - y * 4.6;
    for (const [tx, ty, f] of PLOUGH) {
      const R = Math.max(r, MIN), cx = -d * tx, cy = -d * ty, hit = [];
      for (let j = 0; j < N; j++) { const v = ((j + .5) / N - .5) * SIZE - cy; if (Math.abs(v) > R || (half && r > MIN && v * Math.sign(k) > 0)) continue;
        for (let i = 0; i < N; i++) { const u = ((i + .5) / N - .5) * SIZE - cx; if (u * u + v * v <= R * R) hit.push(j * N + i); } }
      const area = Math.PI * R * R / (half && r > MIN ? 2 : 1); for (const p of hit) I[p] += f / area;      // the star's light, spread over its spot
    }
    Lab.image(b, I, N, N, { map: 'gray', f: t => t ** .6, smooth: true });
    for (const [t, col] of [[.16, COL.red], [0, COL.gold], [-.16, COL.blue]]) for (let i = 0; i < 7; i++) { const q = (i / 3 - 1) * w / 2; if (half && q > 0) continue; seg(g, [[X(-85), Y(q + 85 * t)], [X(0), Y(q)], [X(d), Y(k * q - d * t)]], col, 1.5); }
    for (const s of [1, -1]) seg(g, [[X(0), Y(s * w / 2)], [X(0), Y(s * 52)]], COL.ink, 6); if (half) seg(g, [[X(0), Y(0)], [X(0), Y(52)]], COL.ink, 6);
    if (lens) { const h = Y(-w / 2) - 256; g.beginPath(); g.moveTo(X(0), 256 - h); g.quadraticCurveTo(X(0) + 26, 256, X(0), 256 + h); g.quadraticCurveTo(X(0) - 26, 256, X(0), 256 - h); g.fillStyle = 'rgba(122,165,255,.25)'; g.fill(); g.strokeStyle = COL.blue; g.lineWidth = 2; g.stroke(); }
    seg(g, [[X(d), Y(36)], [X(d), Y(-36)]], COL.ink, 4); text(g, 'opening', X(0) + 10, 36); text(g, 'card', X(d), Y(-36) + 26, COL.ink, 'center'); g.textAlign = 'left';
    const share = w * w / 2500 * (half ? .5 : 1) * 100;
    U.read({ 'Light let in': (share < 1 ? share.toFixed(2) : share.toFixed(0)) + '% of the widest opening', 'Each star makes a spot': r * 2 < .05 ? 'as small as a point' : (2 * r).toFixed(1) + ' mm wide' });
  };
};

// Which way is quickest from a lamp in air to a target in glass? Centimetres and picoseconds
W.quickest = U => {
  const a = U.canvas('One possible way from the lamp to the target'), b = U.canvas('Time taken, for every place of entry'), L = 15.35, c = .0299792, way = (x, n) => (Math.hypot(x, 10) + n * Math.hypot(L - x, 10)) / c;
  U.slider('x', 'Place where the light enters', 0, L, .01, 7.67, x => x.toFixed(1) + ' cm'); U.slider('n', 'Refractive index of the lower material', 1, 2.5, .01, 1.5, x => x.toFixed(2));
  const best = n => { let lo = 0, hi = L; for (let i = 0; i < 60; i++) { const p = lo + (hi - lo) / 3, q = hi - (hi - lo) / 3; if (way(p, n) < way(q, n)) hi = q; else lo = p; } return (lo + hi) / 2; };
  U.button('Show the quickest way', () => { U.set_x(best(U.v.n)); U.update(); });
  U.draw = () => {
    const { x, n } = U.v, g = pen(a), X = u => 74 + u * 23.5, Y = v => 256 - v * 21.5, t = way(x, n), m = best(n), near = Math.abs(x - m) < .06;
    g.fillStyle = `rgba(122,165,255,${(.05 + .16 * (n - 1)).toFixed(3)})`; g.fillRect(0, 256, 512, 256); seg(g, [[0, 256], [512, 256]], COL.mute, 2);
    g.setLineDash([7, 7]); seg(g, [[X(x), 130], [X(x), 382]], COL.mute, 1.5); g.setLineDash([]);
    seg(g, [[X(0), Y(10)], [X(x), 256], [X(L), Y(-10)]], near ? COL.teal : COL.gold, 4); dot(g, X(0), Y(10), 10, COL.gold); dot(g, X(L), Y(-10), 8, COL.ink); text(g, 'lamp', X(0) + 18, Y(10) + 6); text(g, 'target', X(L) - 16, Y(-10) + 8, COL.ink, 'right'); text(g, 'air', 496, 236, COL.mute, 'right'); text(g, 'n = ' + n.toFixed(2), 16, 286, COL.mute);
    const h = pen(b), lo = way(m, n), hi = Math.max(way(0, n), way(L, n)), P = u => 40 + u / L * 440, Q = v => 420 - (v - lo) / (hi - lo) * 340, pts = []; for (let i = 0; i <= 120; i++) pts.push([P(i * L / 120), Q(way(i * L / 120, n))]);
    seg(h, pts, COL.ink, 3); seg(h, [[40, 450], [480, 450]], COL.mute, 1.5); dot(h, P(x), Q(t), 11, near ? COL.teal : COL.gold); text(h, 'place of entry', 260, 484, COL.mute, 'center'); text(h, 'more time', 40, 40, COL.mute); h.textAlign = 'left';
    const s1 = x / Math.hypot(x, 10), s2 = (L - x) / Math.hypot(L - x, 10);
    U.read({ 'Time taken': t.toFixed(1) + ' ps', 'Slower than the quickest by': (t - lo).toFixed(1) + ' ps', 'sin θ₁': s1.toFixed(3), 'n sin θ₂': (n * s2).toFixed(3) });
  };
};
}

{
const { W, pen, COL } = Lab, N = 128, SC = 512;
// Kolmogorov phase screen, r0 = 1 sample, periodic so the wind can blow for ever
let cache; const screen = () => cache ||= (() => { const n = SC, re = new Float64Array(n * n), im = new Float64Array(n * n), r = Lab.rng(4); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const fx = (i < n / 2 ? i : i - n) / n, fy = (j < n / 2 ? j : j - n) / n, f = Math.hypot(fx, fy); if (!f) continue; const a = Math.sqrt(.0229) * f ** (-11 / 6) / n; re[j * n + i] = a * Lab.gauss(r); im[j * n + i] = a * Lab.gauss(r); } Lab.fft2(re, im, n); return re; })();
function air(U, ao) {
  U.cols(3); const a = U.canvas(ao ? 'Wavefront after the mirror' : 'Wavefront arriving'), b = U.canvas('Star, this instant'), c = U.canvas('Star, long exposure');
  U.slider('r0', 'Air quality r₀ at 0.5 µm', 5, 40, 1, 15, x => x + ' cm'); U.slider('D', 'Aperture', .1, 10, .1, ao ? 8 : 4, x => x.toFixed(1) + ' m'); U.slider('l', 'Wavelength', .5, 5, .05, ao ? 2.2 : .5, x => x.toFixed(2) + ' µm'); U.slider('w', 'Wind', 0, 30, 1, 10, x => x + ' m/s');
  if (ao) { U.slider('n', 'Actuators across the mirror', 2, 40, 1, 16); U.slider('lag', 'Delay of the loop', 0, 10, .5, 2, x => x + ' ms'); U.choice('on', [[1, 'Loop closed'], [0, 'Loop open']], 1); }
  const PX = 60, S = screen(), at = (x, y) => { x = ((x % SC) + SC) % SC; y = ((y % SC) + SC) % SC; const i = x | 0, j = y | 0, u = x - i, v = y - j, I = (i + 1) % SC, J = (j + 1) % SC; return (S[j * SC + i] * (1 - u) + S[j * SC + I] * u) * (1 - v) + (S[J * SC + i] * (1 - u) + S[J * SC + I] * u) * v; };
  const A = new Float64Array(N * N), R = PX / 2; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) if (Math.hypot(i - 64, j - 64) <= R) A[j * N + i] = 1; const pk = Math.max(...Lab.psf(A, null, N));
  let L = new Float64Array(N * N), k = 0, t = 0, sr = 0, seed = 0; U.on = () => { L.fill(0); k = 0; sr = 0; }; const reset = () => U.on();
  const step = () => {
    const { r0, D, l, w, n, lag, on } = U.v, scale = Math.max(1, D / 10 * 1.6), m = D / PX, rs = r0 / 100 * (l / .5) ** 1.2;         // metres per pixel, r0 at this wavelength
    const g = m < .02 ? .02 : m, amp = (g / rs) ** (5 / 6), q = m / g; t += .012;                                                      // screen sample = g metres
    const ox = 40 + t * w / g, oy = 77 + t * w * .13 / g, P = new Float64Array(N * N), corr = ao && on; let mean = 0, cnt = 0;
    let F = null, C = 0; if (corr) { C = Math.max(2, n | 0); const d = lag / 1000 * w / g, sp = PX / (C - 1); F = new Float64Array(C * C); const av = Math.max(1, Math.round(sp * q / 2)); for (let j = 0; j < C; j++) for (let i = 0; i < C; i++) { let s = 0, z = 0; const st = Math.max(1, av / 2); for (let e = -av / 2; e <= av / 2; e += st) for (let h = -av / 2; h <= av / 2; h += st) { s += at(ox - d + (i * sp - R) * q + e, oy + (j * sp - R) * q + h); z++; } F[j * C + i] = s / z; } }
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const z = j * N + i; if (!A[z]) continue; const x = i - 64, y = j - 64; let p = at(ox + x * q, oy + y * q); if (corr) { const sp = PX / (C - 1), u = Math.min(C - 1.0001, Math.max(0, (x + R) / sp)), v = Math.min(C - 1.0001, Math.max(0, (y + R) / sp)), a0 = u | 0, b0 = v | 0, fu = u - a0, fv = v - b0; p -= (F[b0 * C + a0] * (1 - fu) + F[b0 * C + a0 + 1] * fu) * (1 - fv) + (F[(b0 + 1) * C + a0] * (1 - fu) + F[(b0 + 1) * C + a0 + 1] * fu) * fv; } P[z] = p * amp; mean += P[z]; cnt++; }
    mean /= cnt; const sh = new Float64Array(N * N).fill(-1e9); for (let z = 0; z < N * N; z++) if (A[z]) { P[z] -= mean; sh[z] = P[z]; }
    const I = Lab.psf(A, P, N); for (let z = 0; z < N * N; z++) L[z] += I[z]; k++; let v2 = 0; for (let z = 0; z < N * N; z++) v2 += P[z] ** 2; const top = corr ? 6 : Math.max(3, 2 * Math.sqrt(v2 / cnt)); Lab.image(a, sh, N, N, { lo: -top, hi: top, map: 'div', crop: [31, 31, 67, 67] }); Lab.image(b, I, N, N, { f: x => Math.sqrt(x), crop: [24, 24, 80, 80] }); Lab.image(c, L, N, N, { f: x => Math.sqrt(x), crop: [24, 24, 80, 80] });
    let mx = 0; for (const v of L) if (v > mx) mx = v; const ld = l * 1e-6 / D * 206265; U.read({ 'D ÷ r₀ at this wavelength': (D / rs).toFixed(1), 'Diffraction limit': (ld * 1000).toFixed(0) + ' mas', 'Seeing': (.98 * l * 1e-6 / rs * 206265).toFixed(2) + '″', 'Strehl of the long exposure': (mx / k / pk).toFixed(mx / k / pk < .01 ? 4 : 2), 'Frame': (80 / N * PX * ld).toFixed(2) + '″ across' });
  };
  let last = 0; const still = matchMedia('(prefers-reduced-motion: reduce)').matches; U.draw = step; U.button('Restart exposure', reset); if (still) U.button('Advance 40 steps', () => { for (let i = 0; i < 40; i++) step(); }); else U.loop(ts => { if (ts - last > 55) { last = ts; step(); } });
}
W.seeing = U => air(U, false); W.ao = U => air(U, true);
}

{
const { W, pen, COL } = Lab;
// Exposure calculator with a simulated postage stamp
W.etc = U => {
  const a = U.canvas('One simulated exposure of the star'), b = U.canvas('Where the noise comes from'), n = 48;
  U.slider('m', 'Star magnitude (V)', 10, 32, .1, 24, x => x.toFixed(1)); U.slider('t', 'Exposure', 0, 5, .05, 2, x => { const s = 10 ** x; return s < 120 ? s.toFixed(0) + ' s' : s < 7200 ? (s / 60).toFixed(0) + ' min' : (s / 3600).toFixed(1) + ' h'; }); U.slider('D', 'Aperture', .1, 39, .1, 8, x => x.toFixed(1) + ' m'); U.slider('w', 'Image width', .01, 3, .01, .7, x => x.toFixed(2) + '″'); U.slider('s', 'Sky brightness (mag/arcsec²)', 17, 23, .1, 21.8, x => x.toFixed(1)); U.slider('r', 'Read noise', 0, 15, .5, 3, x => x.toFixed(1) + ' e⁻');
  const pre = (m, D, w, s) => { U.set_m(m); U.set_D(D); U.set_w(w); U.set_s(s); U.update(); }; U.button('Backyard, city', () => pre(16, .2, 2.5, 18)); U.button('Backyard, dark', () => pre(18, .2, 2.5, 21.5)); U.button('8 m', () => pre(24, 8, .7, 21.8)); U.button('Hubble', () => pre(27, 2.4, .07, 22.8)); U.button('ELT with AO', () => pre(30, 39, .01, 21.8));
  U.draw = () => { const { m, D, w, s, r } = U.v, t = 10 ** U.v.t, rate = q => 3640e-26 * 10 ** (-.4 * q) * .16 / 6.626e-34 * Math.PI * D * D / 4 * .35, px = w / 4, S = rate(m) * t, sky = rate(s) * t * px * px, np = Math.PI * (.67 * 4) ** 2, Sa = .71 * S, B = sky * np, Rn = np * r * r, N = Math.sqrt(Sa + B + Rn), rg = Lab.rng(7), im = new Float64Array(n * n), sg = 4 / 2.355;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const e = S * Math.exp(-((i - 23.5) ** 2 + (j - 23.5) ** 2) / 2 / sg / sg) / (Lab.TAU * sg * sg) + sky; im[j * n + i] = Lab.poisson(e, rg) + r * Lab.gauss(rg); }
    const sd = Math.sqrt(sky + r * r) + .3, top = S / (Lab.TAU * sg * sg); Lab.image(a, im, n, n, { lo: sky - 2 * sd, hi: sky + Math.max(5 * sd, top + 2 * sd) });
    const g = pen(b), V = [['star’s own photons', Sa, COL.blue], ['sky', B, COL.gold], ['read noise', Rn, COL.violet]], tot = Sa + B + Rn; g.font = '500 21px Archivo'; V.forEach(([k, v, c], i) => { const y = 90 + i * 130; g.fillStyle = COL.mute; g.fillText(k, 30, y - 14); g.fillStyle = '#e9e9ee'; g.textAlign = 'right'; g.fillText((100 * v / tot).toFixed(0) + '%', 482, y - 14); g.textAlign = 'left'; g.fillStyle = '#262833'; g.fillRect(30, y, 452, 24); g.fillStyle = c; g.fillRect(30, y, 452 * v / tot, 24); });
    const snr = Sa / N, sat = snr < 3 ? 'nothing certain' : snr < 5 ? 'a hint' : snr < 20 ? 'detected' : 'measured well'; U.read({ 'Signal-to-noise': snr < 100 ? snr.toFixed(1) : snr.toFixed(0), 'Verdict': sat, 'Photons from the star': S < 1e6 ? Math.round(S).toLocaleString() : S.toExponential(1), 'Sky per pixel': sky < 1e4 ? sky.toFixed(1) : sky.toExponential(1), 'Time for S/N = 5': (() => { const f = Sa / t, bg = (Sa + B) / t, T = (25 * bg + Math.sqrt((25 * bg) ** 2 + 4 * f * f * 25 * Rn)) / 2 / f / f; return T < 120 ? T.toPrecision(2) + ' s' : T < 7200 ? (T / 60).toFixed(0) + ' min' : T < 1e6 ? (T / 3600).toFixed(0) + ' h' : (T / 3.15e7).toPrecision(2) + ' years'; })() }); };
};
// Slit spectrograph
W.slit = U => {
  U.cols(1); const a = U.canvas('The spectrum on the detector', 1100, 90), b = U.canvas('Brightness against wavelength: a made-up star near the green magnesium lines', 1100, 320);
  U.slider('s', 'Slit width on the sky', .05, 3, .05, .8, x => x.toFixed(2) + '″'); U.slider('w', 'Star image width', .05, 2.5, .05, .8, x => x.toFixed(2) + '″'); U.slider('d', 'Beam on the grating', 20, 500, 10, 150, x => x + ' mm'); U.slider('D', 'Telescope aperture', .5, 39, .5, 8, x => x.toFixed(1) + ' m'); U.slider('b', 'Blaze angle', 10, 76, 1, 30, x => x + '°'); U.slider('v', 'Star’s velocity', -300, 300, 5, 0, x => x + ' km/s');
  const n = 4096, L0 = 515, dl = 5 / n, r = Lab.rng(12), lines = [[516.73, .85, .022], [517.27, .93, .022], [518.36, .95, .022]]; for (let i = 0; i < 90; i++) lines.push([513 + 9 * r(), .1 + .6 * r(), .006]);
  U.draw = () => { const { s, w, d, D, b: bl, v } = U.v, eff = Math.min(s, w * 1.1), R = 2 * Math.tan(bl * Math.PI / 180) * (d / 1000) / (D * eff / 206265), lim = 2 * (d / 1000) / Math.cos(bl * Math.PI / 180) * Math.sin(bl * Math.PI / 180) / 517.5e-9, Rr = 1 / Math.hypot(1 / R, 1 / lim), T = new Float64Array(n).fill(1);
    for (const [c, q, g] of lines) { const x = c * (1 + v / 299792); for (let i = Math.max(0, (x - L0 - 6 * g) / dl | 0); i < Math.min(n, (x - L0 + 6 * g) / dl); i++) T[i] *= 1 - q * Math.exp(-(((L0 + i * dl - x) / g) ** 2) / 2); }
    const sg = 517.5 / Rr / 2.355 / dl, h = Math.min(n, Math.ceil(4 * sg)), O = new Float64Array(n); if (sg < .4) O.set(T); else { const K = []; let ks = 0; for (let k = -h; k <= h; k += Math.max(1, h / 300 | 0)) { const g = Math.exp(-(k * k) / 2 / sg / sg); K.push([k, g]); ks += g; } for (let i = 0; i < n; i += 2) { let q = 0; for (const [k, g] of K) q += g * T[Math.max(0, Math.min(n - 1, i + k))]; O[i] = O[i + 1] = q / ks; } }
    const erf = x => { const t = 1 / (1 + .3275911 * x); return 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - .284496736) * t + .254829592) * t * Math.exp(-x * x); }, thru = erf(s / 2 / (w / 2.355) / Math.SQRT2);
    const g = pen(b); g.strokeStyle = COL.line; g.beginPath(); g.moveTo(0, 285); g.lineTo(1100, 285); g.stroke(); g.fillStyle = COL.mute; for (let k = 0; k <= 5; k++) g.fillText(L0 + k + ' nm', Math.min(1040, k * 220 + 4), 310); g.strokeStyle = COL.teal; g.lineWidth = 2; g.beginPath(); for (let i = 0; i < 1100; i++) g.lineTo(i, 285 - 255 * O[i / 1100 * n | 0]); g.stroke();
    const G = pen(a), im = G.createImageData(1100, 90); for (let i = 0; i < 1100; i++) { const q = O[i / 1100 * n | 0] * Math.sqrt(thru); for (let j = 0; j < 90; j++) { const e = q * Math.exp(-(((j - 45) / 20) ** 2) / 2), o = (j * 1100 + i) * 4; im.data[o] = 40 * e; im.data[o + 1] = 255 * e; im.data[o + 2] = 130 * e; im.data[o + 3] = 255; } } G.putImageData(im, 0, 0);
    U.read({ 'Resolving power R': Math.round(Rr).toLocaleString(), 'Velocity width': (299792 / Rr).toPrecision(2) + ' km/s', 'Light through the slit': (100 * thru).toFixed(0) + '%', 'Set by': R < lim ? (s < w * 1.1 ? 'the slit' : 'the star’s image') : 'the grating' }); };
};
}

{
const { W, pen, COL } = Lab, N = 128;
// Drag antennas, rotate the Earth, CLEAN the map
W.array = U => {
  const g0 = U.canvas('Antennas, seen from above: drag them', 512, 512, 'draw'), g1 = U.canvas('Fourier samples (u, v)'), g2 = U.canvas('Dirty image'), g3 = U.canvas('After CLEAN');
  U.slider('h', 'Hours of observing', 0, 12, .5, 4, x => x + ' h'); U.slider('dec', 'Declination of the source', -30, 90, 5, 45, x => x + '°'); U.slider('it', 'CLEAN steps', 0, 1500, 25, 300);
  let ants; const Yy = k => Array.from({ length: k }, (_, i) => { const a = (i % 3) * Lab.TAU / 3 + .1, r = .92 * (((i / 3 | 0) + 1) / Math.ceil(k / 3)) ** 1.5; return [r * Math.sin(a), r * Math.cos(a)]; });
  const set = a => { ants = a; U.update(); }; ants = Yy(9);
  U.button('Two dishes', () => set([[-.6, 0], [.6, .1]])); U.button('Y of 9', () => set(Yy(9))); U.button('Y of 27', () => set(Yy(27))); U.button('Random 12', () => set(Array.from({ length: 12 }, () => { const r = .92 * Math.sqrt(Math.random()), a = Lab.TAU * Math.random(); return [r * Math.cos(a), r * Math.sin(a)]; })));
  const sky = new Float64Array(N * N); const put = (x, y, s, f) => { for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) sky[j * N + i] += f * Math.exp(-((i - 64 - x) ** 2 + (j - 64 - y) ** 2) / 2 / s / s); };
  put(0, 0, .8, 1); put(27, 16, 3.2, .16); put(-27, -16, 3.8, .16); for (let k = 5; k < 25; k++) { put(k, .55 * k + 1.5 * Math.sin(k / 4), .8, .12); put(-k, -.55 * k - 1.5 * Math.sin(k / 4), .8, .07); }
  const Sr = Lab.shift(sky, N), Si = new Float64Array(N * N); Lab.fft2(Sr, Si, N);
  let drag = -1; const pos = e => { const r = g0.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 2 - 1, 1 - (e.clientY - r.top) / r.height * 2]; };
  g0.onpointerdown = e => { const p = pos(e); let b = .12; ants.forEach((a, i) => { const d = Math.hypot(a[0] - p[0], a[1] - p[1]); if (d < b) { b = d; drag = i; } }); if (drag >= 0) g0.setPointerCapture(e.pointerId); }; g0.onpointermove = e => { if (drag < 0) return; const p = pos(e); ants[drag] = p.map(v => Math.max(-.95, Math.min(.95, v))); U.set_it(0); U.update(); }; g0.onpointerup = g0.onpointercancel = () => drag = -1;
  U.draw = () => { const { h, dec, it } = U.v, lat = .6, d = dec * Math.PI / 180, K = N / 2 * .47, M = new Float64Array(N * N); let g = pen(g0); g.strokeStyle = COL.line; g.lineWidth = 1; ants.length < 13 && ants.forEach((a, i) => ants.slice(i + 1).forEach(b => { g.beginPath(); g.moveTo(256 + a[0] * 250, 256 - a[1] * 250); g.lineTo(256 + b[0] * 250, 256 - b[1] * 250); g.stroke(); })); g.fillStyle = COL.gold; ants.forEach(a => { g.beginPath(); g.arc(256 + a[0] * 250, 256 - a[1] * 250, 8, 0, 7); g.fill(); });
    g = pen(g1); g.fillStyle = COL.blue; const st = h ? Math.max(9, Math.round(h * 14)) : 1; ants.forEach((a, i) => ants.slice(i + 1).forEach(b => { const E = b[0] - a[0], No = b[1] - a[1], X = -Math.sin(lat) * No, Z = Math.cos(lat) * No; for (let k = 0; k < st; k++) { const H = st > 1 ? (k / (st - 1) - .5) * h * Math.PI / 12 : 0, u = Math.sin(H) * X + Math.cos(H) * E, v = -Math.sin(d) * Math.cos(H) * X + Math.sin(d) * Math.sin(H) * E + Math.cos(d) * Z; for (const s of [1, -1]) { g.fillRect(256 + s * u * 125 - 1.2, 256 - s * v * 125 - 1.2, 2.4, 2.4); const i0 = (Math.round(s * u * K) + 2 * N) % N, j0 = (Math.round(s * v * K) + 2 * N) % N; M[j0 * N + i0] = 1; } } }));
    let cnt = 0; for (const v of M) cnt += v; const re = Sr.map((v, i) => v * M[i]), im = Si.map((v, i) => v * M[i]), br = Float64Array.from(M), bi = new Float64Array(N * N); Lab.ifft2(re, im, N); Lab.ifft2(br, bi, N); const f = N * N / Math.max(cnt, 1), D = Lab.shift(re, N).map(v => v * f), B = Lab.shift(br, N).map(v => v * f), res = Float64Array.from(D), mod = new Float64Array(N * N);
    for (let q = 0; q < it; q++) { let b = 0, k = 0; for (let j = 24; j < 104; j++) for (let i = 24; i < 104; i++) { const v = res[j * N + i]; if (v > b) { b = v; k = j * N + i; } } if (b < .004) break; const F = .12 * b, y = k / N | 0, x = k % N; mod[k] += F; for (let j = 0; j < N; j++) { const jj = ((j - y + 64 + N) % N) * N; for (let i = 0; i < N; i++) res[j * N + i] -= F * B[jj + (i - x + 64 + N) % N]; } }
    const cb = new Float64Array(N * N); for (let j = 58; j < 71; j++) for (let i = 58; i < 71; i++) cb[j * N + i] = Math.exp(-((i - 64) ** 2 + (j - 64) ** 2) / 2 / 1.1); const fin = it ? Lab.convolve(mod, cb, N).map((v, i) => v + res[i]) : D, sq = t => Math.sqrt(t), top = Math.max(...D); Lab.image(g2, D, N, N, { lo: 0, hi: top * .6, f: sq, crop: [16, 16, 96, 96] }); Lab.image(g3, fin, N, N, { lo: 0, hi: Math.max(...fin) * .6, f: sq, crop: [16, 16, 96, 96] });
    let side = 0; for (let i = 0; i < N * N; i++) if (Math.hypot(i % N - 64, (i / N | 0) - 64) > 5) side = Math.max(side, Math.abs(B[i])); U.read({ 'Antennas': ants.length, 'Baselines': ants.length * (ants.length - 1) / 2, 'Fourier plane filled': (100 * cnt / (Math.PI * (K * 1.9) ** 2)).toFixed(0) + '%', 'Worst sidelobe': (100 * side).toFixed(0) + '%' }); };
};
// Lyot coronagraph
W.corona = U => {
  const n = 256, R = 16; U.cols(3); const a = U.canvas('No coronagraph'), b = U.canvas('Light at the second pupil'), c = U.canvas('After mask and stop');
  U.slider('m', 'Mask half-width', 0, 8, .1, 3, x => x.toFixed(1) + ' λ/D'); U.slider('s', 'Lyot stop radius', .3, 1.1, .02, .74, x => Math.round(x * 100) + '% of pupil'); U.slider('q', 'Planet contrast', 3, 10, .1, 6, x => '10^−' + x.toFixed(1)); U.slider('r', 'Planet angle', 1, 14, .1, 7, x => x.toFixed(1) + ' λ/D'); U.slider('e', 'Mirror error (at 600 nm)', -2, 2, .1, 0, x => (10 ** x).toPrecision(2) + ' nm rms');
  const rg = Lab.rng(3), er = new Float64Array(n * n).map(() => Lab.gauss(rg)), ei = new Float64Array(n * n); Lab.fft2(er, ei, n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = Math.hypot(i < 128 ? i : i - n, j < 128 ? j : j - n) * 2 * R / n, w = k > .7 && k < 20 ? (k + .4) ** -1.3 : 0; er[j * n + i] *= w; ei[j * n + i] *= w; } Lab.ifft2(er, ei, n);
  const soft = (e, i, j) => Math.max(0, Math.min(1, (e - Math.hypot(i - 128, j - 128) / R) * R + .5)); let s2 = 0, s0 = 0; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) if (Math.hypot(i - 128, j - 128) <= R) { s2 += er[j * n + i] ** 2; s0++; } const rms = Math.sqrt(s2 / s0);
  const run = (tilt, mask, stop, nm, amp) => { const re = new Float64Array(n * n), im = new Float64Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const A = soft(1, i, j); if (!A) continue; const p = Lab.TAU * nm / 600 * er[j * n + i] / rms + Math.PI * tilt * (i - 128) / R, k = ((j + 128) % n) * n + (i + 128) % n; re[k] = A * Math.cos(p) * amp; im[k] = A * Math.sin(p) * amp; }
    Lab.fft2(re, im, n); if (mask) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const q = Math.hypot(i < 128 ? i : i - n, j < 128 ? j : j - n) * 2 * R / n, t = 1 - Math.exp(-((q / mask) ** 2) * .6931); re[j * n + i] *= t; im[j * n + i] *= t; } let ly = null; if (stop) { Lab.ifft2(re, im, n); ly = Lab.shift(re.map((v, i) => v * v + im[i] * im[i]), n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const k = ((j + 128) % n) * n + (i + 128) % n, A = soft(stop, i, j); re[k] *= A; im[k] *= A; } Lab.fft2(re, im, n); } return [Lab.shift(re.map((v, i) => v * v + im[i] * im[i]), n), ly]; };
  U.draw = () => { const { m, s, q, r, e } = U.v, nm = 10 ** e, amp = 10 ** (-q / 2), p0 = run(0, 0, 0, nm, 1)[0], pp = run(r, 0, 0, nm, amp)[0], ref = Math.max(...run(0, 0, s, 0, 1)[0]), [st, ly] = run(0, m, s, nm, 1), pl = run(r, m, s, nm, amp)[0], top = Math.max(...p0), tot = p0.map((v, i) => (v + pp[i]) / top), out = st.map((v, i) => (v + pl[i]) / ref), cr = [128 - 76, 128 - 76, 153, 153];
    Lab.image(a, tot, n, n, { hi: 1, f: Lab.logf(q + 3), crop: cr }); Lab.image(b, ly, n, n, { f: t => Math.sqrt(t), crop: [106, 106, 45, 45] }); Lab.image(c, out, n, n, { hi: 1, f: Lab.logf(q + 3), crop: cr }); const g = b.getContext('2d'); g.strokeStyle = COL.teal; g.lineWidth = 3; g.beginPath(); g.arc(256 * 45.0 / 45 , 256, s * R / 45 * 512, 0, 7); g.stroke();
    let z = 0, k = 0; const px = 2 * R / n; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const d = Math.hypot(i - 128, j - 128) * px; if (Math.abs(d - r) < 1) { z += st[j * n + i] / ref; k++; } } z /= k; const P = Math.max(...pl) / ref; U.read({ 'Starlight left at the planet’s radius': z.toExponential(1), 'Planet peak': P.toExponential(1), 'Planet ÷ leftover': (P / z).toPrecision(2), 'Same brightness scale': 'left and right' }); };
};
}

{
const { W, pen, COL } = Lab;
// Raise part of a mirror: the arrows from its strips, and the star
W.dents = U => {
  U.cols(3); const N = 256, R = N / 8, a = U.canvas('Mirror from the side, raised part exaggerated'), b = U.canvas('Arrows from 20 strips; red is their sum'), c = U.canvas('Star');
  U.slider('h', 'Height of the raised part', 0, 300, 1, 69, x => x + ' nm'); U.slider('p', 'Raised part of the area', 0, 100, 5, 50, x => x + '%'); U.slider('l', 'Wavelength', 400, 2200, 10, 550, x => x < 1000 ? x + ' nm' : (x / 1000).toFixed(2) + ' µm');
  const A = new Float64Array(N * N), on = []; for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const x = (i - N / 2) / R, y = (j - N / 2) / R; if (Math.hypot(x, y) <= 1) { A[j * N + i] = 1; on.push([x + y * 1e-6, j * N + i]); } }
  on.sort((s, t) => s[0] - t[0]); const top = Math.max(...Lab.psf(A, null, N));
  const arrow = (g, x0, y0, x1, y1, col, w, s) => { const d = Math.atan2(y1 - y0, x1 - x0), e = Math.hypot(x1 - x0, y1 - y0); if (e < 2) return; g.strokeStyle = g.fillStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1 - s * .7 * Math.cos(d), y1 - s * .7 * Math.sin(d)); g.stroke(); g.beginPath(); g.moveTo(x1, y1); for (const q of [-.4, .4]) g.lineTo(x1 - s * Math.cos(d + q), y1 - s * Math.sin(d + q)); g.fill(); };
  U.draw = () => { const { h, p, l } = U.v, q = p / 100, f = 2 * h / l * Lab.TAU, cut = Math.round(on.length * (1 - q)), P = new Float64Array(N * N); for (let k = cut; k < on.length; k++) P[on[k][1]] = f;
    const edge = q >= 1 ? -1 : q <= 0 ? 1 : on[cut][0]; let g = pen(a); const X = x => 256 + x * 215, y0 = 300, y1 = y0 - h * .5; g.beginPath(); g.moveTo(X(-1), 400); g.lineTo(X(-1), y0); g.lineTo(X(edge), y0); g.lineTo(X(edge), y1); g.lineTo(X(1), y1); g.lineTo(X(1), 400); g.fillStyle = '#2a3b5e'; g.fill();
    g.beginPath(); if (q < 1) g.moveTo(X(-1), y0); g.lineTo(X(edge), y0); g.lineTo(X(edge), y1); if (q > 0) g.lineTo(X(1), y1); g.strokeStyle = COL.blue; g.lineWidth = 4; g.stroke();
    g = pen(b); const m = 20, k = Math.round(m * (1 - q)), L = 400 / m; let x = 56, y = 330; const sx = x, sy = y; for (let i = 0; i < m; i++) { const t = i < k ? 0 : f, u = x + L * Math.cos(t), v = y - L * Math.sin(t); arrow(g, x, y, u, v, COL.blue, 2, 9); x = u; y = v; } arrow(g, sx, sy + (Math.abs(y - sy) < 12 ? 14 : 0), x, y + (Math.abs(y - sy) < 12 ? 14 : 0), COL.red, 4, 16);
    Lab.image(c, Lab.psf(A, P, N), N, N, { hi: top, f: t => Math.sqrt(t), crop: [102, 102, 53, 53] });
    const S = (1 - q + q * Math.cos(f)) ** 2 + (q * Math.sin(f)) ** 2; U.read({ 'Dent in the wave': 2 * h + ' nm', 'In wavelengths': (2 * h / l).toFixed(2), 'Centre, compared with a perfect mirror': (100 * S).toFixed(0) + '%' }); };
};
}

{
const { W, pen, COL } = Lab;
// One error, corrected by a loop that is late: gain against delay
W.gain = U => {
  U.cols(1); const c = U.canvas('What is left of the dent, step by step (grey: the dent without correction)', 1024, 400), n = 60, long = 400;
  U.slider('g', 'Gain', .05, 1.5, .05, .5, x => x.toFixed(2)); U.slider('d', 'Delay', 0, 4, 1, 1, x => x === 1 ? '1 step' : x + ' steps'); U.choice('air', [[0, 'A sudden dent'], [1, 'Changing air, noisy sensor']], 0);
  const wave = Array.from({ length: long }, (_, t) => [[23, .1], [37, .45], [61, .7], [97, .25]].reduce((s, [p, f]) => s + Math.cos(Lab.TAU * (t / p + f)), 0) * 70.7);
  const r = Lab.rng(5), noise = wave.map(() => 40 * Lab.gauss(r));
  U.draw = () => {
    const { g, d, air } = U.v, e = []; let a = 0; const q = Array(d + 1).fill(0), dent = t => air ? wave[t] : 100;
    for (let t = 0; t < long; t++) { e.push(dent(t) - q.shift()); a += g * (e[t] + (air ? noise[t] : 0)); q.push(a); }
    const p = pen(c), X = t => 60 + t * 940 / n, Y = v => 200 - Math.max(-1e4, Math.min(1e4, v)) * .62; p.save(); p.beginPath(); p.rect(56, 10, 960, 380); p.clip();
    p.strokeStyle = COL.line; p.beginPath(); p.moveTo(60, 200); p.lineTo(1010, 200); p.stroke();
    const line = (f, col, w) => { p.strokeStyle = col; p.lineWidth = w; p.beginPath(); for (let t = 0; t <= n; t++) p.lineTo(X(t), Y(f(t))); p.stroke(); };
    line(dent, COL.mute, 2); line(t => e[t], COL.blue, 3); p.fillStyle = COL.blue; for (let t = 0; t <= n; t++) { p.beginPath(); p.arc(X(t), Y(e[t]), 4, 0, 7); p.fill(); } p.restore();
    p.fillStyle = COL.mute; p.font = '500 22px Archivo, sans-serif'; for (const v of [-200, 0, 200]) p.fillText(v, 4, Y(v) + 7);
    const rms = Math.sqrt(e.slice(40).reduce((s, x) => s + x * x, 0) / (long - 40)); U.read({ 'First steps': e.slice(0, 7).map(x => Math.abs(x) < .5 ? 0 : x.toFixed(0)).join(', '), 'Left over after step 40, rms': rms > 9999 ? 'growing without limit' : rms.toFixed(0) }); };
};
}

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

{
const { W, pen, COL } = Lab;
// Find the period of a hidden planet by folding the star's measured velocities
W.wobble = U => {
  U.cols(2); const a = U.canvas('Measured velocity of the star, night by night (m/s)', 640, 400), b = U.canvas('The same points, folded at your trial period', 640, 400), SPAN = 60;
  U.slider('p', 'Trial period', 2, 20, .01, 11, x => x.toFixed(2) + ' days'); U.slider('e', 'Error of each measurement', .2, 10, .1, 3, x => x.toFixed(1) + ' m/s'); U.slider('n', 'Nights observed', 6, 60, 1, 30);
  U.choice('s', [['A', 'Star A'], ['B', 'Star B'], ['C', 'Star C']], 'A');
  const S = { A: [55.8, 4.23, .4], B: [12, 15.3, 1], C: [1.2, 9.9, 2.2] }, r = Lab.rng(4), nights = Array.from({ length: SPAN }, (_, i) => [r(), i]).sort((x, y) => x[0] - y[0]).map(x => x[1] + .3 * r()), noise = nights.map(() => Lab.gauss(r));
  // best wave c0 + c1 sin + c2 cos at period p: normal equations by elimination
  const fit = (t, y, p) => { const M = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]; t.forEach((x, i) => { const q = [1, Math.sin(Lab.TAU * x / p), Math.cos(Lab.TAU * x / p), y[i]]; for (let j = 0; j < 3; j++) for (let k = 0; k < 4; k++) M[j][k] += q[j] * q[k]; });
    for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) if (i !== j) { const f = M[i][j] / M[j][j]; for (let k = 0; k < 4; k++) M[i][k] -= f * M[j][k]; } return M.map((m, j) => m[3] / m[j]); };
  U.draw = () => { const { p, e, n, s } = U.v, [K, P, ph] = S[s], t = nights.slice(0, n), y = t.map((x, i) => K * Math.sin(Lab.TAU * x / P + ph) + e * noise[i]), c = fit(t, y, p), wave = x => c[0] + c[1] * Math.sin(Lab.TAU * x / p) + c[2] * Math.cos(Lab.TAU * x / p), top = 1.15 * Math.max(...y.map(v => Math.abs(v) + e)), Y = v => 185 - 165 * v / top;
    const plot = (cv, T, xs, curve) => { const g = pen(cv), X = x => 60 + 560 * x / T; g.font = '500 20px Archivo, sans-serif'; g.strokeStyle = COL.line; g.beginPath(); g.moveTo(60, Y(0)); g.lineTo(620, Y(0)); g.stroke(); g.fillStyle = COL.mute; const u = top > 40 ? 40 : top > 15 ? 10 : top > 6 ? 5 : top > 2.5 ? 2 : 1; g.textAlign = 'right'; for (const v of [-u, 0, u]) g.fillText(v, 48, Y(v) + 7); g.textAlign = 'center'; for (let k = 0; k <= 4; k++) g.fillText((T * k / 4).toFixed(T > 30 ? 0 : 1), Math.min(600, X(T * k / 4)), 385);
      if (curve) { g.strokeStyle = COL.gold; g.beginPath(); for (let i = 0; i <= 200; i++) g.lineTo(X(T * i / 200), Y(curve(T * i / 200))); g.stroke(); }
      xs.forEach((x, i) => { g.strokeStyle = COL.blue; g.lineWidth = 2; g.beginPath(); g.moveTo(X(x), Y(y[i] - e)); g.lineTo(X(x), Y(y[i] + e)); g.stroke(); g.fillStyle = COL.blue; g.beginPath(); g.arc(X(x), Y(y[i]), 6, 0, 7); g.fill(); }); };
    plot(a, SPAN, t); plot(b, p, t.map(x => x % p), wave);
    const A = Math.hypot(c[1], c[2]), left = Math.sqrt(t.reduce((q, x, i) => q + (y[i] - wave(x)) ** 2, 0) / (n - 3));
    U.read({ 'Wobble of the best wave': A.toFixed(1) + ' m/s', 'Left over around that wave': left.toFixed(1) + ' m/s', 'Mass of such a planet, at least': (A / 28.43 * Math.cbrt(p / 365.25) * 317.8).toFixed(0) + ' Earths' }); };
};
}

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

{
const { W, pen, COL } = Lab;
// One pair of telescopes: the stripes it lays over a source, and the arrow it measures
W.pair = U => {
  U.cols(3); const a = U.canvas('Source: blue counts +, red −'), b = U.canvas('Fringe strength'), c = U.canvas('The arrow measured'), n = 160, J = (m, x) => { let s = 0; for (let i = 0; i < 200; i++) { const t = Math.PI * (i + .5) / 200; s += Math.cos(m * t - x * Math.sin(t)); } return s / 200; };
  const shapes = { disc: [q => q < 1e-6 ? 1 : 2 * J(1, Math.PI * q) / (Math.PI * q), (x, y) => Math.hypot(x, y) < .5 ? 1 : 0], two: [q => Math.cos(Math.PI * q), (x, y) => Math.hypot(Math.abs(x) - .5, y) < .08 ? 1 : 0], ring: [q => J(0, Math.PI * q), (x, y) => Math.abs(Math.hypot(x, y) - .5) < .045 ? 1 : 0], blob: [q => Math.exp(-((Math.PI * q) ** 2) / 4 / Math.LN2), (x, y) => Math.exp(-(x * x + y * y) * 4 * Math.LN2)] };
  U.slider('q', 'Baseline × size ÷ λ', 0, 3, .01, .7, x => x.toFixed(2)); U.slider('s', 'Move the source sideways', -.5, .5, .01, 0, x => x.toFixed(2) + ' × its size'); U.choice('k', [['disc', 'Disc'], ['two', 'Two stars'], ['ring', 'Thin ring'], ['blob', 'Soft blob']], 'disc');
  const im = new ImageData(n, n), tmp = document.createElement('canvas'); tmp.width = tmp.height = n;
  U.draw = () => { const { q, s, k } = U.v, [V, I] = shapes[k], v = V(q), ph = Lab.TAU * q * s + (v < 0 ? Math.PI : 0), m = Math.abs(v);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i + .5) / n * 2.4 - 1.2, y = (j + .5) / n * 2.4 - 1.2, w = Math.cos(Lab.TAU * q * x), t = I(x - s, y), l = Math.abs(w) * (.2 + .8 * t), o = 4 * (j * n + i), g = 14 + 46 * t, col = w > 0 ? [122, 165, 255] : [255, 105, 98]; for (let z = 0; z < 3; z++) im.data[o + z] = g + (col[z] - g) * l; im.data[o + 3] = 255; }
    tmp.getContext('2d').putImageData(im, 0, 0); let g = pen(a); g.drawImage(tmp, 0, 0, 512, 512);
    g = pen(b); g.font = '500 20px Archivo, sans-serif'; const X = u => 50 + u * 144, Y = u => 440 - u * 370; g.strokeStyle = COL.line; g.beginPath(); g.moveTo(X(0), Y(1)); g.lineTo(X(0), Y(0)); g.lineTo(X(3), Y(0)); g.stroke(); g.fillStyle = COL.mute; g.textAlign = 'center'; for (const u of [0, 1, 2, 3]) g.fillText(u, X(u), 470); g.fillText('baseline × size ÷ λ', 266, 500); g.fillText('1', 32, Y(1) + 6);
    g.strokeStyle = COL.blue; g.lineWidth = 3; g.beginPath(); for (let i = 0; i <= 300; i++) g.lineTo(X(i / 100), Y(Math.abs(V(i / 100)))); g.stroke(); g.fillStyle = COL.gold; g.beginPath(); g.arc(X(q), Y(m), 9, 0, 7); g.fill();
    g = pen(c); g.strokeStyle = COL.line; g.beginPath(); g.arc(256, 256, 200, 0, 7); g.moveTo(56, 256); g.lineTo(456, 256); g.moveTo(256, 56); g.lineTo(256, 456); g.stroke(); const x = 256 + 200 * m * Math.cos(ph), y = 256 - 200 * m * Math.sin(ph); g.strokeStyle = g.fillStyle = COL.gold; g.lineWidth = 5; g.beginPath(); g.moveTo(256, 256); g.lineTo(x, y); g.stroke(); g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill();
    const d = Math.round(ph * 180 / Math.PI); U.read({ 'Stripes are apart': q ? (1 / q).toFixed(2) + ' × the size' : 'infinitely far', 'Fringe strength': m.toFixed(2), 'Phase': m < .005 ? 'none' : (180 - (1620 - d) % 360) + '°' }); };
};
}

{
const { W, pen, COL } = Lab, D2R = Math.PI / 180, K = Math.PI * Math.PI / 648e9 * 1e9;   // K: baseline in 1e9 wavelengths times size in µas, times pi
// Made by code/eht_image.py from the public data of 11 April 2017: east-west and north-south baseline (1e9 wavelengths), strength and its error (Jy)
const AMP = '-4.405 -4.522 .1598 .0163 -4.428 -4.559 .1518 .0155 -4.422 -4.546 .1498 .0288 -4.444 -4.596 .1442 .0147 -4.445 -4.595 .1409 .0149 -4.452 -4.701 .1384 .0142 -4.453 -4.699 .1356 .0143 -4.443 -4.738 .1399 .0143 -4.447 -4.727 .1352 .0165 -4.373 -4.848 .1342 .0137 -4.374 -4.847 .1335 .0139 1.855 -4.901 .108 .0112 -4.336 -4.885 .1277 .0131 1.854 -4.899 .106 .0121 -4.337 -4.883 .1308 .0138 -6.191 .015 .0812 .01 2.113 -4.854 .1106 .0115 1.977 -3.617 .0682 .0207 -4.199 -4.985 .1305 .0134 1.977 -3.615 .0727 .023 2.112 -4.852 .1151 .0132 -4.199 -4.984 .1227 .0132 -6.312 -.131 .0804 .01 -.136 1.237 .2769 .0836 -6.176 -1.369 .0896 .0277 2.023 -3.599 .073 .0221 2.202 -4.835 .1149 .0119 2.023 -3.598 .0654 .0204 2.201 -4.834 .1192 .0132 -.179 1.236 .2989 .09 2.439 -4.777 .1146 .0118 2.139 -3.547 .0548 .0167 -3.913 -5.123 .128 .0131 -3.914 -5.121 .1309 .0138 2.439 -4.775 .1102 .0125 2.138 -3.545 .0752 .0232 -.301 1.23 .2726 .0821 -6.352 -.346 .0839 .0104 -6.052 -1.576 .0868 .0266 2.512 -4.756 .1139 .0118 2.171 -3.529 .0602 .0183 2.511 -4.754 .1031 .0128 2.17 -3.527 .0551 .0176 -.341 1.227 .3003 .0903 -3.554 -5.242 .1339 .0137 2.692 -4.695 .1166 .012 2.243 -3.477 .065 .0197 2.692 -4.693 .1128 .0127 2.242 -3.475 .0625 .0194 -3.555 -5.241 .1371 .0145 -.449 1.218 .3504 .1053 -6.246 -.547 .0953 .0114 -5.797 -1.765 .0946 .0288 2.262 -3.457 .0632 .0192 -3.443 -5.273 .1309 .0134 2.751 -4.671 .1102 .0114 -3.443 -5.271 .13 .0138 2.75 -4.67 .1049 .0125 2.262 -3.456 .0724 .0222 -6.193 -.601 .0967 .0117 -.488 1.214 .3428 .103 -5.705 -1.815 .1025 .0311 2.299 -3.4 .0752 .0227 -3.089 -5.355 .1281 .0132 5.064 -4.208 .054 .0062 2.895 -4.6 .1091 .0113 2.298 -3.398 .0687 .0211 5.063 -4.207 .024 .0125 -3.089 -5.353 .1335 .0144 2.895 -4.599 .1063 .0127 2.169 .392 .0632 .0168 -5.984 -.754 .1243 .0141 -.596 1.2 .4205 .1263 -8.152 -1.146 .0189 .0128 -2.765 .808 .001 .0104 -5.387 -1.955 .1523 .0459 -2.96 -5.38 .1299 .0133 2.304 -3.381 .0744 .0225 2.934 -4.576 .114 .0118 5.203 -4.165 .0584 .0066 2.303 -3.379 .0809 .0246 2.934 -4.574 .115 .0132 5.203 -4.163 .001 .0113 -2.96 -5.379 .1277 .0139 -5.894 -.805 .1317 .0149 2.269 .411 .075 .0175 -.631 1.195 .4316 .1296 -2.899 .784 .0302 .0135 -8.163 -1.215 .001 .0134 -5.264 -2 .1504 .0454 5.548 -4.039 .079 .0085 -2.579 -5.445 .125 .0129 5.548 -4.039 .0768 .0088 2.299 -3.327 .0598 .0182 3.021 -4.506 .1156 .0119 5.545 -4.038 .0485 .0149 2.299 -3.325 .0554 .0174 3.02 -4.504 .1147 .0138 -2.581 -5.443 .119 .0138 5.545 -4.038 .07 .012 2.527 .467 .001 .048 -.721 1.179 .3331 .1001 -5.599 -.94 .1287 .0153 2.527 .467 .1029 .0165 -3.248 .712 .001 .0298 -8.126 -1.407 .001 .046 -4.878 -2.119 .1221 .037 3.248 -.712 .001 .0083 8.126 1.406 .0416 .0125 5.658 -3.99 .0834 .0089 3.043 -4.479 .1152 .0119 -2.43 -5.467 .1214 .0125 2.291 -3.307 .0556 .017 5.658 -3.99 .0821 .0087 2.29 -3.305 .06 .0184 3.043 -4.478 .1173 .0133 5.658 -3.989 .0524 .0129 5.658 -3.988 .0834 .0132 -2.43 -5.465 .1167 .0132 2.615 .489 .0513 .0165 -.753 1.173 .3241 .0974 -5.473 -.988 .1289 .015 2.615 .489 .1376 .0188 -3.368 .683 .0222 .0103 -8.088 -1.477 .0434 .013 3.368 -.684 .001 .0092 -4.72 -2.16 .1228 .0372 8.088 1.477 .001 .0143 3.084 -4.36 .1196 .0123 6.037 -3.763 .0638 .0071 2.207 -3.219 .0666 .0202 6.037 -3.763 .064 .0071 2.207 -3.218 .0701 .0214 3.084 -4.359 .117 .013 6.038 -3.761 .075 .0091 6.038 -3.761 .0506 .0106 2.954 .597 .001 .0134 2.954 .597 .0661 .0097 -.877 1.141 .3754 .1127 -3.831 .544 .0247 .0115 3.831 -.544 .0527 .0165 6.194 -3.585 .0597 .0067 6.194 -3.585 .0597 .0067 3.048 -4.271 .1188 .0123 2.096 -3.157 .0297 .0094 3.048 -4.269 .1168 .013 6.194 -3.583 .0543 .0077 2.097 -3.155 .0329 .0105 6.194 -3.583 .0639 .0105 3.146 .686 .001 .0075 3.146 .686 .001 .0121 -.952 1.114 .1694 .0511 -4.097 .428 .001 .0073 4.097 -.428 .0331 .011 6.234 -3.386 .062 .0069 1.931 -3.092 .0796 .0241 2.945 -4.175 .1172 .0121 6.234 -3.386 .0624 .0069 6.235 -3.384 .0656 .0085 1.931 -3.091 .0762 .0232 6.235 -3.384 .0601 .0114 2.945 -4.173 .1216 .0138 3.289 .789 .001 .0116 -1.014 1.083 .385 .1156 3.289 .789 .001 .0074 -4.303 .294 .073 .0231 4.303 -.294 .0728 .0222 1.743 -3.039 .0947 .0286 6.151 -3.206 .0676 .0074 2.794 -4.091 .107 .0111 6.151 -3.205 .0679 .0074 2.804 -4.094 .1121 .0168 1.755 -3.04 .0853 .0268 6.16 -3.214 .0597 .0128 6.16 -3.214 .001 .016 3.357 .886 .0242 .0112 3.357 .886 .0179 .0072 -1.051 1.053 .3985 .1197 -4.408 .167 .087 .027 4.408 -.167 .0957 .029 1.659 -3.019 .0802 .0242 6.087 -3.135 .0736 .008 6.087 -3.135 .0734 .0079 2.719 -4.06 .1047 .0109 3.367 .925 .001 .0182 -1.06 1.041 .3249 .0979 3.367 .925 .001 .0108 -4.428 .116 .06 .0217 4.428 -.116 .0714 .0227'.split(' ').map(Number);
// The three baselines of each triangle, the closure phase and its error (degrees)
const TRI = '1.855 -4.901 -6.191 .015 4.336 4.885 131.4 4.6 1.854 -4.899 -6.191 .015 4.337 4.883 129.9 5.8 2.113 -4.854 -.136 1.237 -1.977 3.617 32.2 2.9 2.113 -4.854 -6.312 -.131 4.199 4.985 135.3 4.8 1.977 -3.617 -6.176 -1.369 4.199 4.985 96.4 4.7 2.112 -4.852 -.136 1.237 -1.977 3.615 42.1 7.1 2.112 -4.852 -6.312 -.131 4.199 4.984 133.3 6.2 1.977 -3.615 -6.176 -1.369 4.199 4.984 84.1 7.7 -.136 1.237 -6.176 -1.369 6.312 .131 -14.2 6.6 2.202 -4.835 -.179 1.236 -2.023 3.599 26.9 2.6 2.201 -4.834 -.179 1.236 -2.023 3.598 31.6 6 2.439 -4.777 -.301 1.23 -2.139 3.547 28.3 2.7 2.439 -4.777 -6.352 -.346 3.913 5.123 133 4.7 2.139 -3.547 -6.052 -1.576 3.913 5.123 91.8 4.2 2.439 -4.775 -.301 1.23 -2.138 3.545 36.7 5.7 2.439 -4.775 -6.352 -.346 3.914 5.121 133.1 5.9 2.138 -3.545 -6.052 -1.576 3.914 5.121 85.2 6.1 -.301 1.23 -6.052 -1.576 6.352 .346 -14.9 6.1 2.512 -4.756 -.341 1.227 -2.171 3.529 30 2.4 2.511 -4.754 -.341 1.227 -2.17 3.527 28.2 7.9 2.692 -4.695 -.449 1.218 -2.243 3.477 34.6 2.4 2.692 -4.695 -6.246 -.547 3.554 5.242 146.3 4.3 2.243 -3.477 -5.797 -1.765 3.554 5.242 101.1 3.6 2.692 -4.693 -.449 1.218 -2.242 3.475 23.2 5.8 2.692 -4.693 -6.246 -.547 3.555 5.241 141.7 5.6 2.242 -3.475 -5.797 -1.765 3.555 5.241 112.9 6 -.449 1.218 -5.797 -1.765 6.246 .547 -10.8 5.3 2.751 -4.671 -.488 1.214 -2.262 3.457 37.3 2.3 2.751 -4.671 -6.193 -.601 3.443 5.273 152.6 4.4 2.262 -3.457 -5.705 -1.815 3.443 5.273 96 3.4 2.75 -4.67 -.488 1.214 -2.262 3.456 35.8 5.7 2.75 -4.67 -6.193 -.601 3.443 5.271 146.6 6.1 2.262 -3.456 -5.705 -1.815 3.443 5.271 95.2 5.4 -.488 1.214 -5.705 -1.815 6.193 .601 -19.2 5.2 2.895 -4.6 2.169 .392 -5.064 4.208 -29.8 14.3 2.895 -4.6 -.596 1.2 -2.299 3.4 40.5 2.2 2.895 -4.6 -5.984 -.754 3.089 5.355 152.8 3.7 2.299 -3.4 -5.387 -1.955 3.089 5.355 102.3 2.7 2.895 -4.599 -.596 1.2 -2.298 3.398 36.2 5.8 2.895 -4.599 -5.984 -.754 3.089 5.353 153 5.7 2.298 -3.398 -5.387 -1.955 3.089 5.353 105.9 5.2 -.596 1.2 -5.387 -1.955 5.984 .754 -9.9 4.1 2.934 -4.576 2.269 .411 -5.203 4.165 -26.8 12.4 2.934 -4.576 -.631 1.195 -2.304 3.381 44.1 2.2 2.934 -4.576 -5.894 -.805 2.96 5.38 156.9 3.7 5.203 -4.165 -2.899 .784 -2.304 3.381 26.2 19.3 2.304 -3.381 -5.264 -2 2.96 5.38 103.8 2.7 2.934 -4.574 -.631 1.195 -2.303 3.379 51.8 4.9 2.934 -4.574 -5.894 -.805 2.96 5.379 168.1 5.4 2.303 -3.379 -5.264 -2 2.96 5.379 107.5 4.7 2.269 .411 -2.899 .784 .631 -1.195 -48.4 22.7 -.631 1.195 -5.264 -2 5.894 .805 -8.7 4.1 3.021 -4.506 -.721 1.179 -2.299 3.327 51.2 2.3 3.021 -4.506 -5.599 -.94 2.579 5.445 159.8 4.2 3.021 -4.506 2.527 .467 -5.548 4.039 -8.2 7.5 2.299 -3.327 -4.878 -2.119 2.579 5.445 101.4 3.3 -2.579 -5.445 8.126 1.406 -5.548 4.039 -36.5 16.4 3.02 -4.504 -.721 1.179 -2.299 3.325 55.6 6.9 3.02 -4.504 -5.599 -.94 2.581 5.443 163.7 6.6 3.02 -4.504 2.527 .467 -5.545 4.038 -19 11.7 2.299 -3.325 -4.878 -2.119 2.581 5.443 101.7 7 -2.581 -5.443 8.126 1.406 -5.545 4.038 -77.2 19 -.721 1.179 -4.878 -2.119 5.599 .94 -5.6 5 -5.599 -.94 8.126 1.406 -2.527 -.467 56 18.3 3.043 -4.479 2.615 .489 -5.658 3.99 -17.2 5.8 3.043 -4.479 -.753 1.173 -2.291 3.307 50.5 2.3 3.043 -4.479 -5.473 -.988 2.43 5.467 165 4 3.043 -4.479 2.615 .489 -5.658 3.99 -19.4 17.7 5.658 -3.99 -3.368 .683 -2.291 3.307 -75.5 20.4 5.658 -3.99 -8.088 -1.477 2.43 5.467 112.4 16.3 2.291 -3.307 -4.72 -2.16 2.43 5.467 109.2 3.1 3.043 -4.478 2.615 .489 -5.658 3.988 -16.1 9.5 3.043 -4.478 -.753 1.173 -2.29 3.305 62.3 5.4 3.043 -4.478 -5.473 -.988 2.43 5.465 174.1 5.8 3.043 -4.478 2.615 .489 -5.658 3.989 -11.7 22.1 5.658 -3.988 -3.368 .683 -2.29 3.305 -35.3 21.9 5.658 -3.988 -8.088 -1.477 2.43 5.465 132.9 17.9 2.29 -3.305 -4.72 -2.16 2.43 5.465 106.1 5.7 2.615 .489 -3.368 .683 .753 -1.173 -164.6 21.1 2.615 .489 -8.088 -1.477 5.473 .988 -121.4 17.4 -.753 1.173 -4.72 -2.16 5.473 .988 -4.7 4.7 -3.368 .683 -4.72 -2.16 8.088 1.477 -64.3 26.1 3.084 -4.36 -.877 1.141 -2.207 3.219 62 2.3 3.084 -4.36 2.954 .597 -6.037 3.763 -14 6.5 6.037 -3.763 -3.831 .544 -2.207 3.219 -58.9 20.4 2.207 -3.219 3.831 -.544 -6.037 3.763 75 5.4 3.084 -4.359 -.877 1.141 -2.207 3.218 63.9 4.7 3.084 -4.359 2.954 .597 -6.038 3.761 -4.6 8.1 6.038 -3.761 -3.831 .544 -2.207 3.218 -67.9 23.1 2.207 -3.218 3.831 -.544 -6.038 3.761 77.5 7.2 -.877 1.141 3.831 -.544 -2.954 -.597 147.7 8.2 3.048 -4.271 -.952 1.114 -2.096 3.157 68.3 2.9 2.096 -3.157 4.097 -.428 -6.194 3.585 69.9 8.5 3.048 -4.269 -.952 1.114 -2.097 3.155 74 7.4 2.097 -3.155 4.097 -.428 -6.194 3.583 64.7 12 2.945 -4.175 -1.014 1.083 -1.931 3.092 76.7 2.2 6.234 -3.386 -4.303 .294 -1.931 3.092 -68.1 6.1 1.931 -3.092 4.303 -.294 -6.234 3.386 69.5 3.9 2.945 -4.173 -1.014 1.083 -1.931 3.091 79 4.9 6.235 -3.384 -4.303 .294 -1.931 3.091 -66.9 11.4 1.931 -3.091 4.303 -.294 -6.235 3.384 64.5 6.8 2.794 -4.091 3.357 .886 -6.151 3.205 148.7 26.1 2.794 -4.091 -1.051 1.053 -1.743 3.039 81.2 2.2 2.794 -4.091 3.357 .886 -6.151 3.206 -160.1 22.5 6.151 -3.205 -4.408 .167 -1.743 3.039 -58.9 5 1.743 -3.039 4.408 -.167 -6.151 3.206 62.6 3.4 2.804 -4.094 -1.051 1.053 -1.755 3.04 73.5 8.6 1.755 -3.04 4.408 -.167 -6.16 3.214 82.2 12.9 3.357 .886 -4.408 .167 1.051 -1.053 2.3 26.4 -1.051 1.053 4.408 -.167 -3.357 -.886 -51.2 22.6 2.719 -4.06 -1.06 1.041 -1.659 3.019 82 2.7 6.087 -3.135 -4.428 .116 -1.659 3.019 -60.4 11.9 1.659 -3.019 4.428 -.116 -6.087 3.135 61 6.5'.split(' ').map(Number);
const nA = AMP.length / 4, nT = TRI.length / 8;
const J = (m, x) => { let s = 0; for (let i = 0; i < 60; i++) { const t = Math.PI * (i + .5) / 60; s += Math.cos(m * t - x * Math.sin(t)); } return s / 60; };
// Fit a simple shape to the visibilities of M87* by hand
W.ehtshapes = U => {
  U.cols(3); const a = U.canvas('The shape you propose'), b = U.canvas('Strength: data grey, shape red'), c = U.canvas('Closure phase: shape against data');
  const shape = { blob: [() => [1, 0], (r, k, R) => Math.exp(-4 * Math.LN2 * (r / (2 * R)) ** 2)], disc: [(x, k) => [2 * J(1, x) / x, 2 * J(2, x) / x * k], (r, k, R) => r < R ? 1 + k * r / R : 0], ring: [(x, k) => [J(0, x), J(1, x) * k], (r, k, R) => Math.abs(r - R) < 1 ? 1 + k : 0], two: [(x, k, h) => [Math.cos(x * h), k / (h || 1e-9) * Math.sin(x * h)], null] };
  U.choice('k', [['blob', 'Soft blob'], ['disc', 'Disc'], ['two', 'Two spots'], ['ring', 'Ring']], 'blob');
  U.slider('d', 'Diameter, or distance', 15, 80, 1, 42, x => x + ' µas'); U.slider('w', 'Blur', 5, 30, 1, 15, x => x + ' µas'); U.slider('l', 'Brighter side by', 0, 1, .05, 0, x => Math.round(x * 100) + '%'); U.slider('p', 'Direction of that side', 0, 345, 15, 0, x => x + '°' + ({ 0: ' (north)', 90: ' (east)', 180: ' (south)', 270: ' (west)' }[x] || ''));
  const vis = (u, v) => { const { k, d, w, l, p } = U.v, q = Math.hypot(u, v), x = K * d * q + 1e-9, h = Math.cos(Math.atan2(u, v) - p * D2R); if (k === 'blob') return [.6 * Math.exp(-(x * x) / 4 / Math.LN2), 0]; const g = .6 * Math.exp(-((K * w * q) ** 2) / 4 / Math.LN2), [re, im] = shape[k][0](x, l * h, h); return [g * re, g * im]; };
  const n = 128, im = new ImageData(n, n), tmp = document.createElement('canvas'); tmp.width = tmp.height = n;
  const heat = t => { const s = [[0, 0, 0], [27, 17, 64], [106, 36, 112], [200, 65, 63], [245, 154, 58], [255, 246, 216]], i = Math.min(4, Math.floor(t * 5)), f = t * 5 - i; return s[i].map((q, j) => q + (s[i + 1][j] - q) * f); };
  U.draw = () => { const { k, d, w, l, p } = U.v, R = d / 2, sp = 1.0, I = new Float32Array(n * n), P = p * D2R, E = (dx, dy, s) => Math.exp(-4 * Math.LN2 * (dx * dx + dy * dy) / s / s); let top = 0;
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (n / 2 - i - .5) * sp, y = (n / 2 - j - .5) * sp, r = Math.hypot(x, y); let t = 0;
      if (k === 'blob') t = E(x, y, d); else if (k === 'two') { const X = R * Math.sin(P), Y = R * Math.cos(P); t = (1 + l) * E(x - X, y - Y, w) + (1 - l) * E(x + X, y + Y, w); }
      else { const N = 72, rs = k === 'ring' ? [R] : [.1, .2, .3, .4, .5, .6, .7, .8, .9, 1].map(z => (z - .05) * R); for (const Q of rs) for (let m = 0; m < N; m += k === 'ring' ? 1 : 3) { const f = m / N * Lab.TAU; t += E(x - Q * Math.sin(f), y - Q * Math.cos(f), w) * (1 + l * Q / R * Math.cos(f - P)) * Q; } }
      I[j * n + i] = t; if (t > top) top = t; }
    for (let i = 0; i < n * n; i++) { const [r, g, z] = heat(I[i] / top); im.data.set([r, g, z, 255], 4 * i); } tmp.getContext('2d').putImageData(im, 0, 0);
    let g = pen(a); g.drawImage(tmp, 0, 0, 512, 512); g.fillStyle = '#fff'; g.font = '500 22px Archivo, sans-serif'; g.textAlign = 'center'; g.fillText('north', 256, 28); g.fillText('40 µas', 412, 474); g.fillRect(332, 484, 160, 4);
    g = pen(b); g.font = '500 20px Archivo, sans-serif'; const X = q => 60 + q * 50, Y = v => 440 - Math.max(0, Math.log10(Math.max(v, 1e-9) / .003)) * 160; g.strokeStyle = COL.line; g.beginPath(); g.moveTo(X(0), 30); g.lineTo(X(0), 440); g.lineTo(X(8.8), 440); g.stroke(); g.fillStyle = COL.mute; for (const u of [0, 2, 4, 6, 8]) g.fillText(u, X(u), 468); g.fillText('baseline (billions of λ)', 280, 500); for (const v of [.01, .1, 1]) g.fillText(v, 30, Y(v) + 7);
    let m1 = 0, m2 = 0; const pts = []; for (let i = 0; i < nA; i++) { const [u, v, s, e] = AMP.slice(4 * i, 4 * i + 4), m = Math.hypot(...vis(u, v)), q = Math.hypot(u, v); m1 += ((m - s) / e) ** 2 / nA; g.fillStyle = COL.mute; g.beginPath(); g.arc(X(q), Y(s), 5, 0, 7); g.fill(); pts.push([X(q), Y(m)]); } g.fillStyle = COL.red; for (const [x, y] of pts) g.fillRect(x - 3, y - 3, 6, 6);
    g = pen(c); g.font = '500 20px Archivo, sans-serif'; const Z = t => 270 + t * 1.12; g.strokeStyle = COL.line; g.lineWidth = 6; g.beginPath(); g.moveTo(Z(-180), 512 - Z(-180) - 30); g.lineTo(Z(180), 512 - Z(180) - 30); g.stroke(); g.lineWidth = 1; g.strokeRect(Z(-180), 482 - Z(180), 403, 403); g.fillStyle = COL.mute; g.textAlign = 'center'; for (const t of [-180, 0, 180]) { g.fillText(t + '°', Z(t) + (t < 0 ? 16 : t > 0 ? -16 : 0), 438 + 4); g.fillText(t + '°', 34, 482 - Z(t) + 7); } g.fillText('measured', 270, 480);
    g.fillStyle = COL.teal; for (let i = 0; i < nT; i++) { const t = TRI.slice(8 * i, 8 * i + 8); let s = 0; for (let j = 0; j < 3; j++) { const [x, y] = vis(t[2 * j], t[2 * j + 1]); s += Math.atan2(y, x); } m2 += 2 * (1 - Math.cos(s - t[6] * D2R)) / (t[7] * D2R) ** 2 / nT; s = Math.atan2(Math.sin(s), Math.cos(s)) / D2R; g.beginPath(); g.arc(Z(t[6]), 482 - Z(s), 5, 0, 7); g.fill(); }
    U.read({ 'Misfit of the strengths': m1.toFixed(1), 'Misfit of the closure phases': m2.toFixed(1) }); };
};
}

{
const { W, pen, COL } = Lab;
// One ripple in the starlight makes two false planets. Cancel it with a ripple of the flexible mirror
W.nuller = U => {
  U.cols(3); const a = U.canvas('The starlight across the mirror'), b = U.canvas('What the camera sees'), c = U.canvas('What it cannot see: the arrows'), M = 7, PX = 17, EARTH = 1.2e-10, R = 160;
  let flaw = [10, 130]; const C = h => (Math.PI * h / 6e5) ** 2, J1 = x => { let s = 0; for (let i = 0; i < 60; i++) { const t = Math.PI * (i + .5) / 60; s += Math.cos(t - x * Math.sin(t)); } return s / 60; }, airy = r => r < 1e-3 ? 1 : (2 * J1(Math.PI * r) / Math.PI / r) ** 2;
  U.slider('h', 'Mirror’s ripple: height', 0, 20, .5, 0, x => x.toFixed(1) + ' pm'); U.slider('s', 'Mirror’s ripple: shift', 0, 355, 5, 0, x => x + '°'); U.slider('d', 'Then the flaw grows by', 0, 5, .5, 0, x => x.toFixed(1) + ' pm');
  U.button('Another flaw', () => { flaw = [4 + Math.floor(Math.random() * 25) / 2, 5 * Math.floor(Math.random() * 72)]; U.set_h(0); U.set_d(0); U.update(); });
  const n = 128, spot = new Float64Array(n * n), earth = new Float64Array(n * n); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i - n / 2 + .5) * 30 / n, y = (j + .5 - n / 2) * 30 / n; spot[j * n + i] = airy(Math.hypot(x - M, y)) + airy(Math.hypot(x + M, y)); earth[j * n + i] = airy(Math.hypot(x - 5, y - 9)); }
  U.draw = () => { const { h, s, d } = U.v, rad = Math.PI / 180, F = flaw[0] + d, fx = F * Math.cos(flaw[1] * rad), fy = F * Math.sin(flaw[1] * rad), mx = h * Math.cos(s * rad), my = h * Math.sin(s * rad), rx = fx + mx, ry = fy + my, left = Math.hypot(rx, ry), bright = C(left);
    let g = pen(a); g.font = '500 21px Archivo, sans-serif'; [['flaw', fx, fy, COL.red], ['mirror', mx, my, COL.blue], ['sum', rx, ry, COL.gold]].forEach(([t, x, y, col], k) => { const y0 = 105 + k * 155; g.strokeStyle = COL.line; g.lineWidth = 1; g.beginPath(); g.moveTo(16, y0); g.lineTo(496, y0); g.stroke(); g.strokeStyle = g.fillStyle = col; g.lineWidth = 3; g.beginPath(); for (let i = 0; i <= 480; i++) { const p = Lab.TAU * M * i / 480; g.lineTo(16 + i, y0 - 2.3 * (x * Math.cos(p) + y * Math.sin(p))); } g.stroke(); g.fillText(t, 18, y0 - 56); });
    Lab.image(b, spot.map((v, i) => bright * v + EARTH * earth[i]), n, n, { hi: 3e-9, f: t => t ** .35 }); g = b.getContext('2d'); g.strokeStyle = COL.teal; g.lineWidth = 2; g.setLineDash([7, 7]); g.beginPath(); g.arc(256, 256, 4 * PX, 0, 7); g.stroke(); g.setLineDash([]); g.font = '500 20px Archivo, sans-serif'; g.fillStyle = COL.teal; g.textAlign = 'center'; g.fillText('star, hidden', 256, 262); g.textAlign = 'left';
    g = pen(c); g.font = '500 21px Archivo, sans-serif'; const S = R / 15, arr = (x0, y0, x, y, col, w) => { if (Math.hypot(x, y) < .02) return; const X = 256 + (x0 + x) * S, Y = 256 - (y0 + y) * S, t = Math.atan2(-y, x), q = Math.min(18, Math.hypot(x, y) * S * .6); g.strokeStyle = g.fillStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(256 + x0 * S, 256 - y0 * S); g.lineTo(X, Y); g.stroke(); g.beginPath(); g.moveTo(X, Y); g.lineTo(X - q * Math.cos(t - .45), Y - q * Math.sin(t - .45)); g.lineTo(X - q * Math.cos(t + .45), Y - q * Math.sin(t + .45)); g.fill(); };
    g.strokeStyle = COL.line; g.beginPath(); g.moveTo(20, 256); g.lineTo(492, 256); g.moveTo(256, 20); g.lineTo(256, 492); g.stroke(); arr(0, 0, fx, fy, COL.red, 5); arr(fx, fy, mx, my, COL.blue, 5); arr(0, 0, rx, ry, COL.gold, 3); [['flaw', COL.red], ['mirror', COL.blue], ['sum', COL.gold]].forEach(([t, col], k) => { g.fillStyle = col; g.fillText(t, 20 + k * 90, 40); });
    const v = x => x < 5e-14 ? 'gone' : (x / 1e-10).toFixed(1) + ' × 10⁻¹⁰'; U.read({ 'Ripple left': left.toFixed(1) + ' pm', 'Each false planet': v(bright), 'The Earth': v(EARTH) }); };
};
}

{
const { W, pen, COL } = Lab;
const font = (g, s = 20) => { g.font = `500 ${s}px Archivo, sans-serif`; };
// Two stars in one blur: a camera against a sorter of shapes, many tries
W.split = U => {
  U.cols(2); const a = U.canvas('What the camera records'), b = U.canvas('Separation found in 40 tries'), n = 97, dx = 12 / (n - 1), X = i => -6 + i * dx, TRY = 40; let seed = 3;
  U.slider('s', 'True separation', 0, 4, .05, .5, x => x.toFixed(2) + ' σ'); U.slider('N', 'Photons', 2.3, 5, .1, 3.3, x => Math.round(10 ** x / 10) * 10 + ''); U.button('Again', () => { seed++; U.update(); });
  const G = x => Math.exp(-x * x / 2) * .3989, I = (x, s) => (G(x - s / 2) + G(x + s / 2)) / 2;
  const fit = c => { const L = s => { let t = 0; for (let i = 0; i < n; i++) if (c[i]) t -= c[i] * Math.log(I(X(i), s) + 1e-300); return t; }; let lo = 0, hi = 6; for (let k = 0; k < 30; k++) { const p = lo + (hi - lo) * .382, q = lo + (hi - lo) * .618; if (L(p) < L(q)) hi = q; else lo = p; } return (lo + hi) / 2; };
  U.draw = () => { const { s } = U.v, N = Math.round(10 ** U.v.N / 10) * 10, r = Lab.rng(seed * 7919), cam = [], sort = []; let first;
    for (let t = 0; t < TRY; t++) { const c = Array.from({ length: n }, (_, i) => Lab.poisson(N * I(X(i), s) * dx, r)); first ||= c; const e = fit(c); cam.push(e < .02 ? 0 : e); sort.push(4 * Math.sqrt(Lab.poisson(N * s * s / 16, r) / N)); }
    let g = pen(a); font(g); const top = N * .3989 * dx * 1.25, Y = v => 460 - v / top * 420, P = i => 16 + i * 480 / (n - 1); g.fillStyle = COL.blue; first.forEach((v, i) => g.fillRect(P(i) - 2, Y(v), 4, 460 - Y(v)));
    g.strokeStyle = COL.gold; g.lineWidth = 3; g.setLineDash([8, 6]); g.beginPath(); for (let i = 0; i < n; i++) g.lineTo(P(i), Y(N * G(X(i)) * dx)); g.stroke(); g.setLineDash([]); g.fillStyle = COL.gold; g.fillText('one star', 330, 60); g.fillStyle = COL.blue; g.fillText('photons', 330, 88); g.fillStyle = COL.mute; g.textAlign = 'center'; for (const v of [-4, -2, 0, 2, 4]) g.fillText(v + ' σ', 256 + v * 40, 490); g.textAlign = 'left';
    g = pen(b); font(g); const top2 = Math.max(1, 1.5 * s), V = v => 440 - Math.min(v / top2, 1.03) * 390; g.strokeStyle = COL.line; for (let k = 0; k <= 4; k++) { const v = top2 * k / 4; g.beginPath(); g.moveTo(60, V(v)); g.lineTo(500, V(v)); g.stroke(); g.fillStyle = COL.mute; g.fillText(v.toFixed(2), 8, V(v) + 7); }
    g.strokeStyle = COL.gold; g.setLineDash([8, 6]); g.beginPath(); g.moveTo(60, V(s)); g.lineTo(500, V(s)); g.stroke(); g.setLineDash([]); [[cam, COL.blue, 85, 'camera'], [sort, COL.red, 305, 'sorter']].forEach(([e, col, x0, t]) => { g.fillStyle = col; e.forEach((v, i) => { g.beginPath(); g.arc(x0 + i * 4.5, V(v), 5, 0, 7); g.fill(); }); g.fillText(t, x0 + 55, 486); }); g.fillStyle = COL.gold; g.fillText('truth', 252, V(s) - 9);
    const rms = e => Math.sqrt(e.reduce((q, v) => q + (v - s) ** 2, 0) / TRY).toFixed(3) + ' σ'; U.read({ 'Typical error of the camera': rms(cam), 'of the sorter': rms(sort), 'Photons in the sorter’s second box': '≈ ' + (N * s * s / 16).toFixed(N * s * s < 160 ? 1 : 0) }); };
};
// Choose a space telescope and count the Earths it can study
W.mission = U => {
  U.cols(2); const a = U.canvas('Angle between planet and star, in milliarcseconds'), b = U.canvas('Hours for one spectrum'), MAX = 40;
  U.slider('D', 'Mirror', 3, 12, .1, 6, x => x.toFixed(1) + ' m'); U.slider('l', 'Colour', 400, 1000, 10, 760, x => x + ' nm'); U.slider('k', 'Mask hides planets within', 2, 5, .1, 3, x => x.toFixed(1) + ' λ/D'); U.slider('q', 'Leftover starlight at the planet', 0, 20, .5, 2, x => x + ' × planet');
  const axes = (g, t, ys, Y) => { font(g, 19); g.strokeStyle = COL.line; g.fillStyle = COL.mute; for (const [v, s] of ys) { g.beginPath(); g.moveTo(62, Y(v)); g.lineTo(500, Y(v)); g.stroke(); g.textAlign = 'right'; g.fillText(s, 56, Y(v) + 6); } g.textAlign = 'center'; for (const v of [10, 20, 30]) g.fillText(v, X(v), 474); g.fillText('distance of the star (parsecs)', 281, 500); g.textAlign = 'left'; }, X = d => 62 + d / MAX * 438;
  U.draw = () => { const { D, l, k, q } = U.v, d = D / (k * l * 1e-9) / 206265, stars = 26 * (d / 10) ** 3, pl = .24 * stars, H = x => 100 * (1 + q) / (8.8e9 * 10 ** (-.4 * (29.6 + 5 * Math.log10(x / 10))) * Math.PI * D * D / 4 * .1 / 22.4) / 3600, edge = H(d);
    let g = pen(a); const Y = v => 450 - v / 220 * 420; g.fillStyle = '#2a2f42'; g.fillRect(62, Y(1000 / d), 438, 450 - Y(1000 / d)); axes(g, '', [[50, '50'], [100, '100'], [150, '150'], [200, '200']], Y); g.lineWidth = 4;
    for (const [lo, hi, col] of [[4.55, Math.min(d, MAX), COL.blue], [d, MAX, COL.mute]]) { if (lo >= hi) continue; g.strokeStyle = col; g.beginPath(); for (let x = lo; x <= hi; x += .1) g.lineTo(X(x), Y(1000 / x)); g.stroke(); } font(g, 20); g.fillStyle = COL.mute; g.fillText('hidden by the mask', 72, 440); g.fillStyle = COL.blue; g.fillText('an Earth beside a Sun', 170, 100);
    g = pen(b); const T = [1, 10, 100, 1000], Z = v => 450 - Math.max(0, Math.log10(v)) / 3.3 * 420; axes(g, '', T.map(v => [v, v + '']), Z); g.strokeStyle = COL.teal; g.lineWidth = 4; g.beginPath(); for (let x = 1; x <= Math.min(d, MAX); x += .1) if (H(x) >= 1) g.lineTo(X(x), Z(H(x))); g.stroke(); if (d < MAX) { g.fillStyle = COL.gold; g.beginPath(); g.arc(X(d), Z(edge), 9, 0, 7); g.fill(); font(g, 20); g.textAlign = d > 24 ? 'right' : 'left'; g.fillText('last star in reach', X(d) + (d > 24 ? -16 : 16), Z(edge) - 10); g.textAlign = 'left'; }
    U.read({ 'Reach': d.toFixed(1) + ' parsecs', 'Stars like the Sun': stars.toFixed(0), 'Planets, if 24% have one': pl.toFixed(0) + (pl < 25 ? ' (too few)' : ''), 'Spectrum at the edge': edge.toFixed(0) + ' hours', 'All spectra': (pl * .6 * edge / 24).toFixed(0) + ' days', 'In a rocket 5.4 m wide': D >= 5.4 ? 'must be folded' : 'fits in one piece' }); };
};
}
