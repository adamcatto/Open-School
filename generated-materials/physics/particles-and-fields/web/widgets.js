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

// Drawing helpers shared by all widgets of this booklet
Lab.P = (() => {
  const line = (g, p, col, w = 2, dash = []) => { g.save(); g.strokeStyle = col; g.lineWidth = w; g.setLineDash(dash); g.beginPath(); for (const [x, y] of p) g.lineTo(x, y); g.stroke(); g.restore(); };
  const dot = (g, x, y, r, col) => { g.fillStyle = col; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
  const ring = (g, x, y, r, col, w = 1.5, dash = []) => { g.save(); g.strokeStyle = col; g.lineWidth = w; g.setLineDash(dash); g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.restore(); };
  const text = (g, s, x, y, col = Lab.COL.mute, align = 'left', size = 17) => { g.fillStyle = col; g.font = `500 ${size}px Archivo, sans-serif`; g.textAlign = align; g.fillText(s, x, y); g.textAlign = 'left'; };
  const arrow = (g, x, y, dx, dy, col, w = 2.5, head = 11) => { const l = Math.hypot(dx, dy); if (l < 1) return; const h = Math.min(head, l * .6), a = Math.atan2(dy, dx), X = x + dx, Y = y + dy;
    line(g, [[x, y], [X - h * .8 * Math.cos(a), Y - h * .8 * Math.sin(a)]], col, w); g.fillStyle = col; g.beginPath(); g.moveTo(X, Y); for (const s of [-1, 1]) g.lineTo(X - h * Math.cos(a + s * .42), Y - h * Math.sin(a + s * .42)); g.fill(); };
  const at = (c, e) => { const r = c.getBoundingClientRect(); return [(e.clientX - r.left) * c.width / r.width, (e.clientY - r.top) * c.height / r.height]; };
  const sup = n => String(n).replace(/./g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹'[d] || (d === '-' ? '⁻' : '·'));
  return { line, dot, ring, text, arrow, at, sup };
})();
{
const { W, pen, COL, P, TAU } = Lab;

// Alpha particles thrown at a ball of charge (gold, Z = 79). Lengths in fm, energies in MeV.
W.scatter = U => {
  const a = U.canvas('The beam comes from the left'), b = U.canvas('Share of the beam turned by more than each angle'), KQ = 2 * 79 * 1.44, VIEW = 150;
  U.slider('R', 'Radius of the ball of charge', .85, 2.15, .01, .85, x => (10 ** x).toFixed(0) + ' fm'); U.slider('E', 'Energy of each alpha', 5, 30, .5, 8, x => x.toFixed(1) + ' MeV');
  const shoot = (b0, R, E, keep) => { // v = 1 far away, so mass = 2E
    let x = -500, y = b0, vx = Math.sqrt(Math.max(.01, 1 - KQ / Math.hypot(500, b0) / E)), vy = 0, near = 1e9; const path = [], k = KQ / (2 * E);
    for (let i = 0; i < 4000; i++) { const r = Math.hypot(x, y), h = Math.max(.6, Math.min(20, r * .04)), f = r > R ? k / (r * r * r) : k / (R * R * R);
      vx += h * f * x / 2; vy += h * f * y / 2; x += h * vx; y += h * vy; const q = Math.hypot(x, y), F = q > R ? k / (q * q * q) : k / (R * R * R); vx += h * F * x / 2; vy += h * F * y / 2;
      near = Math.min(near, q); if (keep) path.push([x, y]); if (q > 520 && x * vx + y * vy > 0) break; }
    return { path, near, angle: Math.abs(Math.atan2(vy, vx)) * 180 / Math.PI }; };
  U.draw = () => {
    const R = 10 ** U.v.R, E = U.v.E, g = pen(a), X = x => 256 + x * 256 / VIEW, Y = y => 256 - y * 256 / VIEW;
    P.dot(g, 256, 256, Math.max(3, R * 256 / VIEW), 'rgba(230,171,60,.35)'); P.ring(g, 256, 256, Math.max(3, R * 256 / VIEW), COL.gold);
    for (let i = -14; i <= 14; i++) { const s = shoot(i * 10 + .5, R, E, true); P.line(g, s.path.map(([x, y]) => [X(x), Y(y)]), s.angle > 90 ? COL.red : COL.blue, 1.7); }
    const n = 240, th = []; for (let i = 0; i < n; i++) th.push(shoot((i + .5) / n * VIEW, R, E).angle);
    const h = pen(b), over = t => { let s = 0; for (let i = 0; i < n; i++) if (th[i] > t) s += 2 * i + 1; return s / (n * n); }, yy = v => 40 + Math.min(4.4, -Math.log10(Math.max(v, 1e-9))) * 92;
    for (let d = 0; d <= 4; d++) { P.line(h, [[62, 40 + d * 92], [500, 40 + d * 92]], COL.line, 1); P.text(h, ['1', '1/10', '1/100', '1/10³', '1/10⁴'][d], 54, 46 + d * 92, COL.mute, 'right', 15); }
    for (const t of [0, 60, 120, 180]) P.text(h, t + '°', 66 + t * 2.35, 480, COL.mute, 'center', 15);
    const curve = []; for (let t = 1; t < 180; t++) { const v = over(t); if (v <= 0) { curve.push([66 + t * 2.35, 452]); break; } curve.push([66 + t * 2.35, yy(v)]); } P.line(h, curve, COL.blue, 3);
    P.line(h, [[66 + 90 * 2.35, 36], [66 + 90 * 2.35, 452]], COL.red, 1.2, [5, 5]); P.text(h, 'thrown back', 66 + 95 * 2.35, 58, COL.red, 'left', 15);
    const back = over(90), top = Math.max(...th); U.read({ 'Largest angle': top.toFixed(0) + '°', 'Thrown back, of a beam 300 fm wide': back > 0 ? '1 in ' + Math.round(1 / back) : 'none', 'Head on, it gets within': (KQ / E > R ? (KQ / E).toFixed(0) + ' fm of the centre' : 'it goes right through') });
  };
};

// Spacetime diagram seen by a moving observer (c = 1)
W.boost = U => {
  U.cols(1); const c = U.canvas('Time goes up, distance goes sideways. The dots are events', 640, 520); U.slider('v', 'Your speed', -.95, .95, .01, 0, x => (x * 100).toFixed(0) + '% of light speed');
  const ev = [[-2, 1.5, COL.red], [2, 1.5, COL.red], [0, 2.2, COL.blue], [.8, 1.7, COL.blue], [3, 1, COL.teal], [-1.4, 3, COL.blue]];
  U.button('Stand still', () => { U.set_v(0); U.update(); });
  U.draw = () => {
    const v = U.v.v, k = 1 / Math.sqrt(1 - v * v), g = pen(c), s = 78, X = x => 320 + x * s, Y = t => 440 - t * s, to = ([x, t]) => [k * (x - v * t), k * (t - v * x)];
    for (let i = -20; i <= 20; i++) { for (const [p, q] of [[[i, -20], [i, 20]], [[-20, i], [20, i]]]) { const A = to(p), B = to(q); P.line(g, [[X(A[0]), Y(A[1])], [X(B[0]), Y(B[1])]], '#23263a', 1); } }
    P.line(g, [[X(-7), Y(7)], [X(1), Y(-1)]], COL.gold, 2); P.line(g, [[X(7), Y(7)], [X(-1), Y(-1)]], COL.gold, 2); P.text(g, 'light', X(3.0), Y(2.35), COL.gold);
    for (const [x, t] of ev) { const q = t * t - x * x, h = []; for (let u = -2.6; u <= 2.6; u += .05) h.push(q > 0 ? [X(Math.sqrt(q) * Math.sinh(u)), Y(Math.sqrt(q) * Math.cosh(u))] : [X(Math.sign(x) * Math.sqrt(-q) * Math.cosh(u)), Y(Math.sqrt(-q) * Math.sinh(u))]); P.line(g, h, '#4a4e62', 1.2, [4, 5]); }
    for (const [x, t, col] of ev) { const [a, b] = to([x, t]); P.dot(g, X(a), Y(b), 8, col); }
    P.dot(g, X(0), Y(0), 6, COL.ink); P.text(g, 'you, now', X(0) + 28, Y(0) + 7, COL.ink);
    const L = to(ev[0]), R = to(ev[1]), d = R[1] - L[1], [x, t] = to(ev[2]);
    U.read({ 'The two red events': Math.abs(d) < .005 ? 'at the same time' : (d > 0 ? 'left' : 'right') + ' first, by ' + Math.abs(d).toFixed(2), 'The middle blue event': `x = ${x.toFixed(2)}, t = ${t.toFixed(2)}`, 'Its t² − x²': (t * t - x * x).toFixed(2) + ' for everyone', 'Moving clocks run slow by': k.toFixed(2) + '×' });
  };
};

// Drag a path, score its action
W.action = U => {
  U.cols(1); const c = U.canvas('Height against time, for a ball thrown up and caught 2 seconds later. Drag the dots', 700, 440, 'draw'), n = 10, T = 2, dt = T / n; let y, held = -1, settle = false;
  U.slider('g', 'Gravity', 1.6, 24.8, .1, 9.8, x => x.toFixed(1) + ' m/s²' + (x === 1.6 ? ' (Moon)' : x === 9.8 ? ' (Earth)' : x === 24.8 ? ' (Jupiter)' : ''));
  const X = i => 50 + i / n * 610, Y = h => 390 - h * 24, S = p => { let s = 0; for (let i = 0; i < n; i++) s += (p[i + 1] - p[i]) ** 2 / (2 * dt) - U.v.g * (p[i] + p[i + 1]) / 2 * dt; return s; };
  const best = () => Array.from({ length: n + 1 }, (_, i) => U.v.g / 2 * (i * dt) * (T - i * dt)), start = () => { y = Array(n + 1).fill(0).map((_, i) => i && i < n ? 6 + 4 * Math.sin(i * 2.6) : 0); settle = false; }; start();
  U.button('Start again', () => { start(); U.update(); }); U.button('Let it find its way', () => { settle = true; });
  c.onpointerdown = e => { const [x, h] = P.at(c, e); let d = 40; held = -1; for (let i = 1; i < n; i++) { const q = Math.hypot(X(i) - x, Y(y[i]) - h); if (q < d) { d = q; held = i; } } if (held > 0) { settle = false; c.setPointerCapture(e.pointerId); } };
  c.onpointermove = e => { if (held > 0) { y[held] = Math.max(-1.5, Math.min(15.5, (390 - P.at(c, e)[1]) / 24)); U.update(); } }; c.onpointerup = c.onpointercancel = () => { held = -1; };
  U.loop(() => { if (!settle) return; const z = y.slice(); let move = 0; for (let i = 1; i < n; i++) { const want = (z[i - 1] + z[i + 1]) / 2 + U.v.g * dt * dt / 2; y[i] += .5 * (want - z[i]); move += Math.abs(want - z[i]); } if (move < 1e-4) settle = false; U.draw(); });
  U.draw = () => {
    const g = pen(c), b = best(), s = S(y), s0 = S(b); for (let h = 0; h <= 15; h += 5) { P.line(g, [[50, Y(h)], [660, Y(h)]], COL.line, 1); P.text(g, h + ' m', 42, Y(h) + 6, COL.mute, 'right'); }
    for (const t of [0, 1, 2]) P.text(g, t + ' s', X(t / dt), 428, COL.mute, 'center');
    P.line(g, b.map((h, i) => [X(i), Y(h)]), COL.mute, 2, [6, 6]); P.line(g, y.map((h, i) => [X(i), Y(h)]), COL.blue, 3); y.forEach((h, i) => P.dot(g, X(i), Y(h), i && i < n ? 10 : 6, i && i < n ? COL.gold : COL.mute));
    U.read({ 'Your action (per kg)': s.toFixed(2).replace('-', '−'), "Newton's path (dashed)": s0.toFixed(2).replace('-', '−'), 'You are above it by': s - s0 < .005 ? 'nothing: this is the way' : (s - s0).toFixed(2) });
  };
};

// Two slits, one screen, arrows
W.doubleslit = U => {
  const a = U.canvas('The two ways to one point (not to scale)'), b = U.canvas('Their arrows, and the sum'), L = 1000;
  U.slider('x', 'Point on the screen', -30, 30, .1, 8, x => x.toFixed(1) + ' mm'); U.slider('d', 'Distance between slits', .02, .2, .002, .06, x => (x * 1000).toFixed(0) + ' µm'); U.slider('w', 'Wavelength', 420, 680, 5, 530, x => x + ' nm');
  U.choice('det', [['off', 'Nobody can tell'], ['on', 'A detector marks the slit']], 'off');
  const hue = w => `hsl(${Math.max(0, 270 - (w - 420) * 1.04)} 90% 62%)`;
  U.draw = () => {
    const { x, d, w, det } = U.v, phase = q => TAU * d * q / L / (w * 1e-6), I = q => det === 'on' ? .5 : (1 + Math.cos(phase(q))) / 2, col = hue(w), Y = q => 256 - q * 7.6, gap = 30 + d * 420;
    let g = pen(a); for (let y = 14; y < 498; y++) { g.globalAlpha = I((256 - y) / 7.6); g.fillStyle = col; g.fillRect(408, y, 60, 1.5); } g.globalAlpha = 1;
    P.line(g, [[110, 10], [110, 256 - gap - 9]], COL.mute, 6); P.line(g, [[110, 256 - gap + 9], [110, 256 + gap - 9]], COL.mute, 6); P.line(g, [[110, 256 + gap + 9], [110, 502]], COL.mute, 6);
    for (const s of [-1, 1]) { P.line(g, [[20, 256], [110, 256 + s * gap], [408, Y(x)]], det === 'on' ? (s > 0 ? COL.gold : COL.teal) : COL.blue, 2); if (det === 'on') P.ring(g, 110, 256 + s * gap, 14, s > 0 ? COL.gold : COL.teal, 3); }
    P.dot(g, 20, 256, 7, col); P.dot(g, 408, Y(x), 7, COL.ink); P.text(g, 'screen', 438, 504, COL.ink, 'center', 15);
    g = pen(b); const p = phase(x) / 2, r = 100, u = [r * Math.cos(p), -r * Math.sin(p)], v = [r * Math.cos(p), r * Math.sin(p)];
    if (det === 'off') { P.ring(g, 256, 256, 200, COL.line, 1.5, [4, 6]); P.arrow(g, 256, 256, ...u, COL.blue, 5, 20); P.arrow(g, 256 + u[0], 256 + u[1], ...v, COL.blue, 5, 20); P.arrow(g, 256, 256, u[0] + v[0], 0, COL.red, 7, 26); P.text(g, 'add the arrows, then square', 256, 494, COL.mute, 'center'); }
    else { P.arrow(g, 130, 256, ...u, COL.gold, 5, 20); P.arrow(g, 380, 256, ...v, COL.teal, 5, 20); P.text(g, 'square each arrow, then add', 256, 494, COL.mute, 'center'); }
    const turn = Math.abs(phase(x)) / TAU; U.read({ 'One way is longer by': turn.toFixed(2) + ' wavelengths', 'Brightness here': (I(x) * 100).toFixed(0) + '% of the most possible', 'Stripes are apart by': det === 'on' ? 'no stripes' : (w * 1e-6 * L / d).toFixed(1) + ' mm' });
  };
};
}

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

{
const { W, pen, COL, P } = Lab;

// Two balls (masses 1 and 2) joined by a spring. Break one symmetry at a time and see which total is lost
W.symmetry = U => {
  U.cols(1); const a = U.canvas('Two balls and a spring', 700, 170), b = U.canvas('Total momentum and total energy', 700, 330), END = 12, N = 2400, h = END / N, K = 3, LEN = 1.6; let run, t = 0, last = 0, hold = 0, go = true;
  const stiff = (t, kind) => K * (kind === 'time' ? 1 + .12 * t : 1);
  const rate = (t, [x, y, v, w], kind) => { const F = stiff(t, kind) * (y - x - LEN); return [v, w, F - (kind === 'place' ? 2 * x : 0), -F / 2]; };
  const solve = () => {
    const kind = U.v.kind; let s = [0, 2.4, .5, .1]; run = [];
    for (let i = 0; i <= N; i++) {
      const T = i * h, [x, y, v, w] = s; run.push([x, y, v + 2 * w, v * v / 2 + w * w + stiff(T, kind) * (y - x - LEN) ** 2 / 2 + (kind === 'place' ? x * x : 0)]);
      const add = (k, f) => s.map((q, j) => q + f * k[j]), k1 = rate(T, s, kind), k2 = rate(T + h / 2, add(k1, h / 2), kind), k3 = rate(T + h / 2, add(k2, h / 2), kind), k4 = rate(T + h, add(k3, h), kind);
      s = s.map((q, j) => q + h / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j]));
    }
    t = 0; hold = 0;
  };
  U.choice('kind', [['none', 'Same everywhere, always'], ['place', 'Tie one ball to a wall'], ['time', 'Let the spring grow stiffer']], 'none', () => { solve(); U.update(); });
  const pause = U.button('Pause', () => { go = !go; pause.textContent = go ? 'Pause' : 'Go on'; });
  const spring = (g, x0, x1, y, c, w) => { const n = 14, p = [[x0, y]]; for (let i = 1; i < n; i++) p.push([x0 + (x1 - x0) * i / n, y + (i % 2 ? 11 : -11)]); p.push([x1, y]); P.line(g, p, c, w); };
  solve();
  U.loop(now => { const dt = Math.min(.05, (now - last) / 1000); last = now; if (!go) return; if (t < END) t = Math.min(END, t + dt * 1.5); else if ((hold += dt) > 1.8) { t = 0; hold = 0; } U.draw(); });
  U.draw = () => {
    const i = Math.min(N, Math.round(t / h)), [x, y] = run[i], X = q => 150 + q * 82, kind = U.v.kind; let g = pen(a);
    if (kind === 'place') { P.line(g, [[24, 40], [24, 120]], COL.ink, 6); spring(g, 24, X(x), 80, COL.ink, 2.5); P.text(g, 'wall', 24, 150, COL.ink, 'center', 17); }
    spring(g, X(x), X(y), 80, COL.mute, kind === 'time' ? 2 + t / 3 : 2); P.dot(g, X(x), 80, 15, COL.blue); P.dot(g, X(y), 80, 21, COL.blue); P.text(g, 'mass 1', X(x), 124, COL.mute, 'center', 17); P.text(g, 'mass 2', X(y), 130, COL.mute, 'center', 17);
    g = pen(b); const wide = [2, 3].map(j => { let lo = 1e9, hi = -1e9; for (const r of run) { lo = Math.min(lo, r[j]); hi = Math.max(hi, r[j]); } return hi - lo; });
    [['Total momentum', 2, 95, 25], ['Total energy', 3, 290, 40]].forEach(([name, j, base, scale], k) => {
      const ok = wide[k] < 1e-3, c = ok ? COL.red : COL.blue, T = q => 30 + q / N * 640; P.line(g, [[30, base], [670, base]], COL.line, 1.5); const p = []; for (let q = 0; q <= i; q += 8) p.push([T(q), base - run[q][j] * scale]); p.push([T(i), base - run[i][j] * scale]);
      P.line(g, p, c, 4); P.dot(g, T(i), base - run[i][j] * scale, 7, c); P.text(g, name + (ok ? ': level' : ': not level'), 30, [26, 184][k], COL.ink, 'left', 18); P.text(g, '0', 20, base + 6, COL.mute, 'center', 16);
    });
    U.read({ 'Total momentum': run[i][2].toFixed(2).replace('-', '−'), 'Total energy': run[i][3].toFixed(2), 'Special place': kind === 'place' ? 'the wall' : 'none', 'Special time': kind === 'time' ? 'each moment differs' : 'none' });
  };
};
}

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

{
const { W, pen, COL, P, TAU, rng } = Lab;

// Electrons arrive one by one behind two slits. The slits are 7 (and each is 2.2) in units where the screen runs from -1 to 1
W.onebyone = U => {
  U.cols(1); const c = U.canvas('The screen, and below it how many landed in each strip', 700, 460), D = 7, A = 2.2, MARK = 1 / (2 * D), HALF = .013, X = x => 350 + x * 335, N = 2400;
  const sinc = z => Math.abs(z) < 1e-9 ? 1 : Math.sin(Math.PI * z) / (Math.PI * z), cdf = {};
  for (const s of ['two', 'one']) { const q = [0]; for (let i = 0; i < N; i++) { const x = (i + .5) / N * 2 - 1; q.push(q[i] + sinc(A * x) ** 2 * (s === 'two' ? Math.cos(Math.PI * D * x) ** 2 : 1)); } cdf[s] = q.map(v => v / q[N]); }
  let dots = [], run = false, r = rng(7), wait = 0;
  const land = s => { const u = r(), q = cdf[s]; let a = 0, b = N; while (b - a > 1) { const m = (a + b) >> 1; q[m] <= u ? a = m : b = m; } return [(a + (u - q[a]) / (q[b] - q[a])) / N * 2 - 1, r()]; };
  const fire = n => { for (let i = 0; i < n && dots.length < 20000; i++) dots.push(land(U.v.open)); U.update(); };
  U.choice('open', [['two', 'Both slits open'], ['one', 'One slit closed']], 'two', () => { dots = []; r = rng(7); U.update(); });
  U.button('Fire 1', () => fire(1)); U.button('Fire 100', () => fire(100)); const go = U.button('Keep firing', () => { run = !run; go.textContent = run ? 'Pause' : 'Keep firing'; }); U.button('Clear', () => { dots = []; U.update(); });
  for (let i = 0; i < 10; i++) dots.push(land('two'));
  U.loop(() => { if (run && ++wait % 2 === 0) fire(Math.max(1, Math.min(60, Math.round(dots.length * .03)))); });
  U.draw = () => {
    const g = pen(c), n = dots.length, B = 90, h = new Array(B).fill(0); let hit = 0; g.fillStyle = '#12141f'; g.fillRect(X(-1), 10, 670, 270);
    for (const m of [-MARK, MARK]) { g.fillStyle = 'rgba(255,125,119,.20)'; g.fillRect(X(m - HALF), 10, HALF * 670, 436); }
    g.fillStyle = COL.ink; const z = n < 200 ? 5 : n < 2000 ? 3 : 2; for (const [x, y] of dots) { g.fillRect(X(x) - z / 2, 12 + y * 264, z, z); h[Math.min(B - 1, (x + 1) / 2 * B | 0)]++; if (Math.abs(Math.abs(x) - MARK) < HALF) hit++; }
    const top = Math.max(4, ...h); g.fillStyle = COL.blue; h.forEach((v, i) => g.fillRect(X(-1) + i * 670 / B, 446 - v / top * 150, 670 / B - 1, v / top * 150));
    P.line(g, [[X(-1), 446], [X(1), 446]], COL.mute, 1.5);
    U.read({ 'Electrons so far': n.toLocaleString('en-GB'), 'Landed in the two marked strips': hit + (n >= 100 ? ` (${(100 * hit / n).toFixed(1)}%)` : '') });
  };
};

// A family of paths x(t) = parabola + s sin(pi t / T). The action grows as s squared, so the arrow turns by K s^2
W.allpaths = U => {
  const a = U.canvas('Ways to throw a ball up and catch it. Height goes up, time goes right'), b = U.canvas('Arrows of the bright paths, tip to tail'), HALF = .15, M = 31;
  U.slider('s', 'Which paths to add up', -1, 1, .01, .62, x => Math.abs(x) < .005 ? 'the best one and its neighbours' : Math.abs(x * 3).toFixed(1) + ' m ' + (x > 0 ? 'above' : 'below') + ' the best'); U.slider('K', 'Extra action of the outermost path', 0, 2, .02, 1.7, x => (10 ** x).toFixed(0) + ' ħ');
  U.draw = () => {
    const { s, K } = U.v, k = 10 ** K, X = t => 30 + t * 452, Y = h => 470 - h * 50, way = q => Array.from({ length: 41 }, (_, i) => { const t = i / 40; return [X(t), Y(19.6 * t * (1 - t) + 3 * q * Math.sin(Math.PI * t))]; });
    let g = pen(a); for (let i = -12; i <= 12; i++) P.line(g, way(i / 12), '#343848', 1.3); for (let i = -4; i <= 4; i++) P.line(g, way(s + i / 4 * HALF), COL.blue, 1.8); P.line(g, way(0), COL.ink, 2, [7, 7]); P.text(g, 'best path (dashed)', 256, Y(4.9) - 12 < 40 ? 40 : 500, COL.ink, 'center', 17); for (const t of [0, 1]) P.dot(g, X(t), Y(0), 8, COL.gold);
    g = pen(b); const z = [[0, 0]]; for (let i = 0; i < M; i++) { const q = s + (i / (M - 1) * 2 - 1) * HALF, f = k * q * q, [x, y] = z[i]; z.push([x + Math.cos(f), y - Math.sin(f)]); }
    const xs = z.map(p => p[0]), ys = z.map(p => p[1]), w = Math.max(...xs) - Math.min(...xs), h = Math.max(...ys) - Math.min(...ys), S = 430 / M, ox = 256 - S * (Math.min(...xs) + w / 2), oy = 240 - S * (Math.min(...ys) + h / 2), Q = z.map(([x, y]) => [ox + S * x, oy + S * y]), [e0, e1] = [Q[0], Q[M]];
    for (let i = 0; i < M; i++) P.arrow(g, ...Q[i], Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1], COL.blue, 2, 8);
    P.arrow(g, ...e0, e1[0] - e0[0], e1[1] - e0[1], COL.red, 5, 20); P.text(g, 'red: the sum', 256, 500, COL.red, 'center', 17);
    const len = Math.hypot(z[M][0], z[M][1]) / M; U.read({ 'Length of the sum': (len * 100).toFixed(0) + '% of the most possible', 'These arrows differ by up to': (k * ((Math.abs(s) + HALF) ** 2 - Math.max(0, Math.abs(s) - HALF) ** 2) / TAU).toFixed(1) + ' turns' });
  };
};

// Waves of different momentum, added. The weights are a bell curve of width d (standard deviation of the probability)
W.squeeze = U => {
  U.cols(1); const a = U.canvas('Nine of the waves, each with its own momentum. A stronger line counts for more', 700, 330), b = U.canvas('All the waves added up', 700, 210), X = x => 350 + x * 25;
  U.slider('d', 'Spread of momentum, Δp', .06, 1.2, .02, .3, x => x.toFixed(2) + ' ħ per unit'); U.slider('k', 'Average momentum', 2, 8, .1, 5, x => x.toFixed(1) + ' ħ per unit');
  U.draw = () => {
    const { d, k } = U.v; let g = pen(a); P.line(g, [[X(0), 4], [X(0), 326]], COL.gold, 1.5, [5, 6]);
    for (let i = -4; i <= 4; i++) { const q = k + i / 2 * d, p = []; for (let x = -14; x <= 14; x += .04) p.push([X(x), 165 + i * 36 - 14 * Math.cos(q * x)]); g.globalAlpha = .22 + .78 * Math.exp(-(i * i) / 16); P.line(g, p, COL.blue, 1 + 1.6 * Math.exp(-(i * i) / 16)); g.globalAlpha = 1; }
    g = pen(b); const s = 1 / (2 * d), p = [], e = [], f = []; for (let x = -14; x <= 14; x += .03) { const v = Math.exp(-x * x / (4 * s * s)); p.push([X(x), 105 - 90 * v * Math.cos(k * x)]); e.push([X(x), 105 - 90 * v]); f.push([X(x), 105 + 90 * v]); }
    P.line(g, e, COL.mute, 1.3, [5, 5]); P.line(g, f, COL.mute, 1.3, [5, 5]); P.line(g, p, COL.red, 2.4);
    U.read({ 'Spread in place, Δx': s.toFixed(2) + ' units', 'Spread of momentum, Δp': d.toFixed(2) + ' ħ per unit', 'Δx times Δp': (s * d).toFixed(2) + ' ħ' });
  };
};
}

{
const { W, pen, COL, P, TAU } = Lab;

// A row of springs, tied to the ground: the Klein-Gordon field in one dimension
W.ripple = U => {
  U.cols(1); const c = U.canvas('The field along a line. Click or tap to pluck it anywhere', 760, 330, 'draw'), N = 760, dt = .5; let f = new Float64Array(N), v = new Float64Array(N), t0 = 0, x0 = 380, t = 0;
  U.slider('m', 'Mass (stiffness of the tie)', 0, .3, .005, 0, x => x.toFixed(3)); U.slider('k', 'Wave number of the packet', .05, .8, .01, .25, x => x.toFixed(2));
  const clear = () => { f.fill(0); v.fill(0); t = 0; }, pluck = x => { clear(); x0 = x; for (let i = 0; i < N; i++) f[i] = Math.exp(-(((i - x) / 7) ** 2)); };
  const packet = () => { clear(); x0 = 130; const k = U.v.k, w = Math.sqrt(k * k + U.v.m ** 2); for (let i = 0; i < N; i++) { const e = .8 * Math.exp(-(((i - x0) / 45) ** 2)); f[i] = e * Math.cos(k * (i - x0)); v[i] = e * w * Math.sin(k * (i - x0)); } x0 += 90; };
  U.button('Pluck the middle', () => pluck(380)); U.button('Send a packet of waves', packet); U.button('Calm', clear); c.onpointerdown = e => pluck(P.at(c, e)[0]); pluck(380);
  const step = () => { const m2 = U.v.m ** 2; for (let i = 1; i < N - 1; i++) v[i] += dt * (f[i - 1] + f[i + 1] - 2 * f[i] - m2 * f[i]); for (let i = 1; i < N - 1; i++) f[i] += dt * v[i]; f[0] += dt * (f[1] - f[0]); f[N - 1] += dt * (f[N - 2] - f[N - 1]); t += dt; };
  U.loop(() => { for (let i = 0; i < 4; i++) step(); U.draw(); });
  U.draw = () => {
    const g = pen(c); P.line(g, [[0, 165], [760, 165]], COL.line, 1); for (const s of [-1, 1]) { const x = x0 + s * t; if (x > 0 && x < 760) P.line(g, [[x, 12], [x, 318]], COL.gold, 1.5, [5, 6]); } if (x0 + t < 700) P.text(g, 'light', x0 + t + 6, 26, COL.gold);
    P.line(g, Array.from(f, (q, i) => [i, 165 - q * 140]), COL.blue, 3);
    const { m, k } = U.v, w = Math.sqrt(k * k + m * m); U.read({ 'Lowest frequency possible': m.toFixed(3), 'Frequency of the packet': w.toFixed(3), 'Speed of the packet': (k / w * 100).toFixed(0) + '% of light speed' });
  };
};

// The dent round two sources with a carrier of given mass
W.force = U => {
  const a = U.canvas('The field around two sources, 8 fm across'), b = U.canvas('Energy against distance'), n = 128, A = new Float32Array(n * n), HC = 197.327;
  U.slider('m', 'Mass of the carrier', 0, 800, 5, 140, x => x + ' MeV'); U.slider('r', 'Distance between the sources', .5, 5, .05, 1.5, x => x.toFixed(2) + ' fm');
  U.draw = () => {
    const { m, r } = U.v, k = m / HC, V = d => Math.exp(-k * d) / d; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i + .5 - n / 2) / 16, y = (j + .5 - n / 2) / 16; A[j * n + i] = V(Math.max(.12, Math.hypot(x - r / 2, y))) + V(Math.max(.12, Math.hypot(x + r / 2, y))); }
    Lab.image(a, A, n, n, { lo: 0, hi: 5, f: t => Math.sqrt(t), smooth: true }); let g = a.getContext('2d'); for (const s of [-1, 1]) P.dot(g, 256 + s * r * 32, 256, 5, COL.blue);
    g = pen(b); const X = d => 50 + d * 88, Y = e => 60 + e * 190, curve = q => { const p = []; for (let d = .3; d <= 5.2; d += .05) p.push([X(d), Math.min(520, Y(Math.exp(-q * d) / d))]); return p; };
    P.line(g, [[50, 60], [508, 60]], COL.mute, 1); for (let d = 1; d <= 5; d++) P.text(g, d + ' fm', X(d), 46, COL.mute, 'center', 15); P.line(g, curve(0), COL.mute, 2, [6, 6]); P.line(g, curve(k), COL.red, 3.5); P.dot(g, X(r), Math.min(505, Y(V(r))), 9, COL.gold);
    P.text(g, 'dashed: massless carrier', 500, 470, COL.mute, 'right'); P.text(g, 'deeper: more strongly bound', 500, 495, COL.mute, 'right', 15);
    const share = Math.exp(-k * r); U.read({ 'Reach': m ? (HC / m).toFixed(2) + ' fm' : 'unlimited', 'Left of the massless strength': share < .0005 ? 'less than 0.1%' : (share * 100).toFixed(share < .1 ? 1 : 0) + '%', 'So at this distance': share > .5 ? 'they feel each other' : share > .05 ? 'they barely feel each other' : 'they hardly notice' });
  };
};

// A turn of 360 degrees is half a turn of the amplitude
W.spin = U => {
  const a = U.canvas('Where the spin points'), b = U.canvas('Its amplitude, on a strip with one twist'); let go = false;
  U.slider('q', 'Turned by', 0, 720, 1, 0, x => x + '°'); U.button('Turn', () => { go = !go; }); U.loop(() => { if (!go) return; U.set_q((U.v.q + 1.5) % 720); U.draw(); });
  const pr = (x, y, z, s = 170, tilt = .5) => [256 + x * s, 270 - (z * Math.cos(tilt) + y * Math.sin(tilt)) * s, y * Math.cos(tilt) - z * Math.sin(tilt)];
  U.draw = () => {
    const q = U.v.q * TAU / 360, amp = Math.cos(q / 2); let g = pen(a); P.ring(g, 256, 270, 170, COL.line, 2);
    const circ = Array.from({ length: 73 }, (_, i) => pr(Math.cos(i / 72 * TAU), Math.sin(i / 72 * TAU), 0)); P.line(g, circ, COL.mute, 1.5, [5, 6]);
    const e = pr(Math.cos(q - TAU / 4), Math.sin(q - TAU / 4), 0), o = pr(0, 0, 0), s0 = pr(0, -1, 0); P.dot(g, s0[0], s0[1], 5, COL.mute); P.arrow(g, o[0], o[1], e[0] - o[0], e[1] - o[1], COL.blue, 6, 24); P.text(g, `${(U.v.q / 360).toFixed(2)} turns`, 256, 494, COL.ink, 'center');
    g = pen(b); const M = 120, S = (u, w) => { const r = 1 + w * Math.cos(u / 2); return pr(r * Math.cos(u - TAU / 4), r * Math.sin(u - TAU / 4), w * Math.sin(u / 2), 158, .75); }, quads = [];
    for (let i = 0; i < M; i++) { const u = i / M * TAU, v = (i + 1) / M * TAU, p = [S(u, -.28), S(u, .28), S(v, .28), S(v, -.28)]; quads.push([p.reduce((s, z) => s + z[2], 0), p, i]); }
    quads.sort((x, y) => y[0] - x[0]); for (const [z, p, i] of quads) { g.fillStyle = i % 2 ? '#33405f' : '#2c3853'; g.beginPath(); p.forEach(([x, y]) => g.lineTo(x, y)); g.fill(); }
    for (const w of [-.28, .28]) P.line(g, Array.from({ length: 121 }, (_, i) => S(i / 120 * TAU, w)), COL.mute, 1.3);
    const c0 = S(q, 0), c1 = S(q, .28), home = S(0, .28); P.line(g, [S(0, -.28), S(0, .28)], COL.mute, 2); P.ring(g, home[0], home[1], 9, COL.mute, 2); P.arrow(g, c0[0], c0[1], c1[0] - c0[0], c1[1] - c0[1], amp < 0 ? COL.red : COL.gold, 5, 15); P.dot(g, c0[0], c0[1], 6, amp < 0 ? COL.red : COL.gold);
    U.read({ 'The arrow is': U.v.q % 360 === 0 ? 'back where it began' : `${U.v.q % 360}° round`, 'Overlap with the start': amp.toFixed(2).replace('-', '−'), 'In words': U.v.q === 360 ? 'the same arrow, the opposite sign' : U.v.q % 720 === 0 ? 'everything is as at the start' : amp < 0 ? 'the sign is reversed' : 'on the way' });
  };
};

// Three couplings, one line each
W.unify = U => {
  U.cols(1); const c = U.canvas('1 / strength of each force against energy', 760, 440), MZ = 91.19, a0 = [59.01, 29.59, 1 / .118], b0 = [41 / 10, -19 / 6, -7], col = [COL.gold, COL.teal, COL.red], name = ['hypercharge', 'weak', 'strong'];
  U.slider('M', 'Mass of the new particles', 2.5, 16, .1, 3, x => x < 5 ? (10 ** (x - 3)).toFixed(1) + ' TeV' : '10' + P.sup(x.toFixed(1)) + ' GeV');
  const sl = ['They add to hypercharge', 'to weak charge', 'to colour'].map((t, i) => U.slider('d' + i, t, 0, 6, 1 / 60, 0, x => '+' + x.toFixed(2)));
  const set = d => { d.forEach((x, i) => U['set_d' + i](x)); U.update(); }; U.button('Known particles only', () => set([0, 0, 0])); U.button('A partner for each', () => { U.set_M(3); set([2.5, 25 / 6, 4]); });
  U.draw = () => {
    const g = pen(c), { M } = U.v, l10 = Math.LN10 / TAU, m0 = Math.log10(MZ), inv = (i, x) => a0[i] - b0[i] * (x - m0) * l10 - (x > M ? U.v['d' + i] * (x - M) * l10 : 0), X = x => 60 + (x - 2) / 17.1 * 680, Y = v => 400 - v * 5.9;
    for (const x of [4, 8, 12, 16]) { P.line(g, [[X(x), 20], [X(x), 400]], COL.line, 1); P.text(g, '10' + P.sup(x), X(x), 428, COL.mute, 'center'); } P.text(g, 'GeV', X(18.4), 428, COL.mute, 'center'); for (const v of [0, 20, 40, 60]) P.text(g, v, 50, Y(v) + 6, COL.mute, 'right');
    P.line(g, [[60, 20], [60, 400], [740, 400]], COL.mute, 1.2); P.line(g, [[X(M), 20], [X(M), 400]], COL.violet, 1.5, [5, 6]); P.text(g, 'new particles', X(M) + (M > 12 ? -8 : 8), 390, COL.violet, M > 12 ? 'right' : 'left');
    for (let i = 0; i < 3; i++) { const p = []; for (let x = m0; x <= 19.1; x += .1) { const v = inv(i, x); if (v < 0) break; p.push([X(x), Y(v)]); } P.line(g, p, col[i], 3.5); P.text(g, name[i], 74, Y(inv(i, 2)) + (i === 2 ? 26 : -12), col[i]); }
    let hit = 0; for (let x = m0; x < 19.1; x += .01) if ((inv(0, x) - inv(1, x)) * (inv(0, x + .01) - inv(1, x + .01)) <= 0) { hit = x; break; }
    const off = hit ? inv(2, hit) - inv(1, hit) : 0; if (hit) P.ring(g, X(hit), Y(inv(1, hit)), 13, COL.ink, 2);
    U.read({ 'Hypercharge meets weak at': hit ? '10' + P.sup(hit.toFixed(1)) + ' GeV' : 'nowhere below the Planck energy', 'There the strong force misses by': hit ? Math.abs(off).toFixed(1) + (Math.abs(off) < 1 ? ': they meet' : '') : 'no crossing', 'In the simplest unified theories': !hit ? 'no unification' : Math.abs(off) >= 1 ? 'no unification' : hit < 15 ? 'protons would decay too fast' : 'possible' });
  };
};
}

{
const { W, pen, COL, P, TAU } = Lab;

// A field with a mass, shaken at one point. Below the mass it follows the source and fades. Above it, waves run off
W.shake = U => {
  U.cols(1); const c = U.canvas('The field along a line, 30 fm long. The source is in the middle', 760, 300), HC = 197.327; let ph = 0;
  U.slider('E', 'Energy of the shaking', 0, 400, 5, 60, x => x + ' MeV'); U.slider('m', 'Mass of the field’s particle', 0, 300, 5, 140, x => x + ' MeV');
  U.loop(() => { ph += U.v.E / 140 * .045; U.draw(); });
  U.draw = () => {
    const g = pen(c), { E, m } = U.v, off = E > m, k = Math.sqrt(Math.abs(E * E - m * m)) / HC, f = x => off ? Math.sin(k * Math.abs(x) - ph) : -Math.exp(-k * Math.abs(x)) * Math.cos(ph), p = [];
    for (let i = 0; i <= 760; i += 2) p.push([i, 150 - 100 * f((i - 380) / 25.33)]);
    P.line(g, [[0, 150], [760, 150]], COL.line, 1); P.line(g, [[380, 12], [380, 288]], COL.mute, 1.5, [5, 6]); P.line(g, p, COL.blue, 3); P.dot(g, 380, 150 - 100 * f(0), 8, COL.red); P.text(g, 'source', 392, 26, COL.red);
    if (off) for (const s of [-1, 1]) P.arrow(g, 380 + s * 250, 272, s * 70, 0, COL.gold, 3, 14);
    U.read({ 'The disturbance': off ? 'runs away as waves' : 'stays with the source', [off ? 'Wavelength' : 'Reach']: k < 1e-6 ? 'unlimited' : ((off ? TAU : 1) / k).toFixed(1) + ' fm', 'Real particles made': off ? 'yes' : 'none' });
  };
};

// A wave that dies out, and the bump it makes. Rates are in units of the wave's own
W.ring = U => {
  const a = U.canvas('The wave of a particle that decays, against time'), b = U.canvas('Counts against energy, around the mass');
  U.slider('T', 'Lifetime', 3, 40, .5, 10, x => (x / TAU).toFixed(1) + ' beats of the wave');
  U.draw = () => {
    const G = 1 / U.v.T; let g = pen(a), p = [], e = [], d = []; for (let i = 0; i <= 480; i++) { const t = i / 6, q = Math.exp(-G * t / 2), x = 16 + i; p.push([x, 256 - 200 * q * Math.cos(t)]); e.push([x, 256 - 200 * q]); d.push([x, 256 + 200 * q]); }
    P.line(g, [[16, 256], [496, 256]], COL.line, 1); P.line(g, e, COL.mute, 1.5, [6, 6]); P.line(g, d, COL.mute, 1.5, [6, 6]); P.line(g, p, COL.blue, 2.5); P.text(g, 'time', 496, 500, COL.mute, 'right');
    g = pen(b); const X = z => 256 + z * 480, Y = v => 450 - v * 380, q = []; for (let z = -.5; z <= .5; z += .002) q.push([X(z), Y(G * G / 4 / (z * z + G * G / 4))]);
    P.line(g, [[16, 450], [496, 450]], COL.mute, 1.2); P.line(g, [[256, 40], [256, 450]], COL.line, 1); P.line(g, q, COL.red, 3.5); P.line(g, [[X(-G / 2), Y(.5)], [X(G / 2), Y(.5)]], COL.gold, 4); P.text(g, 'width Γ', X(G / 2) + 12, Y(.5) + 6, COL.gold); P.text(g, 'the mass', 256, 482, COL.mute, 'center'); P.text(g, 'energy', 496, 482, COL.mute, 'right');
    U.read({ 'Lifetime τ': (U.v.T / TAU).toFixed(1) + ' beats', 'Width Γ': (G * 100).toFixed(1) + '% of the mass', 'τ times Γ': '1 (in units of ħ)' });
  };
};
}

{
const { W, pen, COL, P, TAU } = Lab;

// The electron's loop, added up as far as a cutoff. Put in any strength there, and see what comes out further away
W.cutoff = U => {
  U.cols(1); const c = U.canvas('1/α against the energy of the probe, with the electron’s loop only', 760, 400), me = Math.log10(.000511), s = 2 / (3 * Math.PI) * Math.LN10;
  U.slider('L', 'Cutoff: the sum stops here', 2, 19, .5, 6, x => '10' + P.sup(x) + ' GeV'); U.slider('b', '1/α that you put in at the cutoff', 125, 137, .01, 130, x => x.toFixed(2));
  U.button('Tune it to the measurement', () => { U.set_b(137.036 - s * (U.v.L - me)); U.update(); });
  U.draw = () => {
    const g = pen(c), { L, b } = U.v, at = x => b + s * (L - x), X = x => 64 + (x + 4.3) / 24 * 680, Y = v => 350 - (v - 123) * 17.5;
    g.fillStyle = COL.line; g.globalAlpha = .45; g.fillRect(X(L), 14, 744 - X(L), 336); g.globalAlpha = 1; if (L < 15) P.text(g, 'not counted', 736, 338, COL.mute, 'right');
    P.line(g, [[64, 14], [64, 350], [744, 350]], COL.mute, 1.2); for (const v of [125, 130, 135, 140]) P.text(g, v, 56, Y(v) + 5, COL.mute, 'right'); for (const x of [-3, 1, 5, 9, 13, 17]) P.text(g, x === 1 ? '10' : '10' + P.sup(x), X(x), 376, COL.mute, 'center'); P.text(g, 'GeV', 744, 376, COL.mute, 'right');
    P.line(g, [[X(1), 14], [X(1), 350]], COL.line, 1.5, [5, 6]); P.line(g, [[X(-4.3), Y(at(me))], [X(me), Y(at(me))], [X(L), Y(b)]], COL.gold, 3.5);
    P.ring(g, X(me), Y(137.036), 11, COL.ink, 2.5); P.text(g, 'measured at rest', X(me) + 18, Y(137.036) + (at(me) > 137 ? 24 : -12), COL.ink); P.dot(g, X(1), Y(at(1)), 6, COL.blue); P.dot(g, X(L), Y(b), 8, COL.violet); P.text(g, 'put in', X(L) - 12, Y(b) + 22, COL.violet, 'right');
    const hit = Math.abs(at(me) - 137.036) < .02; U.read({ 'Comes out at rest': at(me).toFixed(2) + (hit ? ': as measured' : ', measured 137.04'), 'At 10 GeV': at(1).toFixed(2), 'So this theory': hit ? 'fits, and its value at 10 GeV is a prediction' : 'is ruled out' });
  };
};

// A charged particle with spin on a circle in a magnetic field, seen from above. The spin turns 1 + a times per lap (slow particle)
W.spinrace = U => {
  const c = U.canvas('A slow electron circles in a magnetic field'), d = U.canvas('The spin as seen by the electron, which always looks ahead'); let n = 0, t0 = 0;
  U.slider('a', 'g', 0, .1, .00001, .05, x => (2 + 2 * x).toFixed(5)); U.slider('s', 'Laps each second', .1, 2, .1, .4, x => x.toFixed(1)); U.on = k => { if (k === 'a') n = 0; };
  const set = a => { U.set_a(a); n = 0; U.update(); }; U.button('Dirac: g = 2', () => set(0)); U.button('Real electron', () => set(.00116)); U.button('Start again', () => { n = 0; U.update(); });
  U.loop(t => { if (t0) n += Math.min(.1, (t - t0) / 1000) * U.v.s; t0 = t; U.draw(); });
  U.draw = () => {
    const { a } = U.v, h = TAU * n, q = h * (1 + a), x = 256 + 170 * Math.sin(h), y = 256 + 170 * Math.cos(h); let g = pen(c); P.ring(g, 256, 256, 170, COL.line, 2);
    P.arrow(g, x, y, 78 * Math.cos(h), -78 * Math.sin(h), COL.mute, 2.5, 12); P.arrow(g, x, y, 62 * Math.cos(q), -62 * Math.sin(q), COL.gold, 5, 16); P.dot(g, x, y, 9, COL.blue); P.text(g, 'spin', 256, 246, COL.gold, 'center'); P.text(g, 'direction of flight', 256, 272, COL.mute, 'center');
    g = pen(d); P.ring(g, 256, 256, 170, COL.line, 2); P.arrow(g, 256, 256, 0, -200, COL.mute, 2, 12); P.text(g, 'ahead', 268, 50, COL.mute); const e = TAU * a * n; for (let i = Math.max(1, Math.floor(n) - 60); i <= n; i++) P.dot(g, 256 - 170 * Math.sin(TAU * a * i), 256 - 170 * Math.cos(TAU * a * i), 4, COL.gold);
    P.arrow(g, 256, 256, -150 * Math.sin(e), -150 * Math.cos(e), COL.gold, 5, 18); P.text(g, 'one dot for each lap', 256, 470, COL.mute, 'center');
    U.read({ 'Laps': n.toFixed(1), 'The spin has gained': (a * n * 360).toFixed(1) + '°', 'A whole turn takes': a ? (1 / a).toFixed(a < .01 ? 0 : 1) + ' laps' : 'for ever' });
  };
};
}

{
const { W, pen, COL, P, TAU, rng } = Lab;

// An atom prepared "up" meets a second magnet, tilted by q. The amplitude for "up" along it is cos(q/2)
W.tilt = U => {
  const a = U.canvas('The two magnets. Dashed: “up” for the first. Blue: “up” for the second'), b = U.canvas('The two amplitudes at the second magnet'); let r = rng(3), n = 0, up = 0;
  U.slider('q', 'Tilt of the second magnet', 0, 720, 5, 60, x => x + '°'); U.button('Send 100 atoms', () => { const p = Math.cos(U.v.q * TAU / 720) ** 2; for (let i = 0; i < 100; i++) if (r() < p) up++; n += 100; U.draw(); });
  U.on = () => { n = up = 0; };
  U.draw = () => {
    const q = U.v.q * TAU / 360, x = Math.cos(q / 2), y = Math.sin(q / 2), c = x < -.004 ? COL.red : COL.gold, R = 185; let g = pen(a);
    P.ring(g, 256, 256, R, COL.line, 2); P.line(g, [[256, 256], [256, 256 - R]], COL.mute, 2.5, [7, 6]); P.arrow(g, 256, 256, R * Math.sin(q), -R * Math.cos(q), COL.blue, 6, 24); P.text(g, 'first “up”', 256, 46, COL.mute, 'center');
    g = pen(b); P.ring(g, 256, 256, R, COL.line, 2); P.line(g, [[40, 256], [472, 256]], COL.mute, 1.2); P.line(g, [[256, 40], [256, 472]], COL.mute, 1.2); P.text(g, 'up along the second', 266, 52, COL.mute); P.text(g, 'down', 472, 244, COL.mute, 'right');
    const X = 256 + R * y, Y = 256 - R * x; P.line(g, [[256, Y], [X, Y], [X, 256]], COL.mute, 1.8, [4, 5]); P.arrow(g, 256, 256, R * y, -R * x, c, 6, 24); P.text(g, `arrow turned by ${U.v.q / 2}°`, 256, 496, c, 'center');
    const f = z => (Math.abs(z) < .005 ? 0 : z).toFixed(2).replace('-', '−'); U.read({ 'Amplitude for up': f(x), 'Its square': (100 * x * x).toFixed(0) + '%', 'Atoms that went up': n ? `${up} of ${n}` : 'send some' });
  };
};

// Particles in a box in their lowest state. Level n costs n^2 / width^2, and holds two electrons or any number of bosons
W.fill = U => {
  U.cols(1); const c = U.canvas('Waves between two walls, each at its energy', 760, 440);
  U.slider('N', 'Particles', 1, 10, 1, 6); U.slider('L', 'Width of the box', .8, 1.4, .05, 1, x => (100 * x).toFixed(0) + '%'); U.choice('kind', [['e', 'Electrons'], ['b', 'Bosons']], 'e');
  U.draw = () => {
    const g = pen(c), { N, L, kind } = U.v, w = 330 * L, x0 = 380 - w / 2, x1 = 380 + w / 2, Y = e => 415 - e * 9.6, el = kind === 'e'; let sum = 0;
    for (let n = 1; n <= 5; n++) { const e = n * n / L / L, p = []; for (let i = 0; i <= 100; i++) p.push([x0 + w * i / 100, Y(e) - 13 * Math.sin(n * Math.PI * i / 100)]); P.line(g, [[x0, Y(e)], [x1, Y(e)]], COL.line, 1.5); P.line(g, p, COL.mute, 1.3); P.text(g, e.toFixed(1), x1 + 14, Y(e) + 5, COL.mute); }
    P.line(g, [[x0, 8], [x0, 425]], COL.ink, 3); P.line(g, [[x1, 8], [x1, 425]], COL.ink, 3); P.text(g, 'energy', x1 + 60, 24, COL.mute);
    for (let i = 0; i < N; i++) { const n = el ? (i >> 1) + 1 : 1, e = n * n / L / L; sum += e; if (el) { const s = i % 2 ? 1 : -1; P.arrow(g, 380 + s * 14, Y(e) + s * 12, 0, -s * 24, COL.blue, 4, 11); } else P.dot(g, 380 + (i - (N - 1) / 2) * 22, Y(e), 8, COL.gold); }
    U.read({ 'Total energy': sum.toFixed(1), 'Per particle': (sum / N).toFixed(1), 'The same number of bosons': (N / L / L).toFixed(1) });
  };
};
}

{
const { W, pen, COL, P } = Lab;

// Nine masses on a row with fixed ends. Below, the same motion told as nine waves, each a spring of its own.
W.rowwaves = U => {
  U.cols(1); const a = U.canvas('The row. Click or tap to pluck a mass', 760, 250, 'draw'), b = U.canvas('The same motion as nine waves. Bar: energy in the wave. Dot: how far the wave is swung', 760, 270);
  const N = 9, KAP = 1, dt = .02, LAM = 3; let y = new Float64Array(N), v = new Float64Array(N);
  U.slider('m', 'Tie to the ground', 0, 1, .01, .15, x => x.toFixed(2)); U.slider('n', 'Number of half-waves', 1, 9, 1, 3);
  const S = (n, j) => Math.sqrt(2 / (N + 1)) * Math.sin(Math.PI * n * j / (N + 1)), w2 = n => U.v.m + 4 * KAP * Math.sin(Math.PI * n / 2 / (N + 1)) ** 2;
  const pluck = j => { y.fill(0); v.fill(0); y[j] = 1; U.update(); };
  U.button('Pluck one mass', () => pluck(2)); U.button('Start with a single wave', () => { v.fill(0); for (let j = 0; j < N; j++) y[j] = S(U.v.n, j + 1) * 1.6; U.update(); });
  U.choice('kind', [['plain', 'Plain springs'], ['stiff', 'A tie that stiffens']], 'plain');
  const X = j => 40 + j * 68; a.onpointerdown = e => pluck(Math.max(0, Math.min(N - 1, Math.round((P.at(a, e)[0] - 40) / 68) - 1))); pluck(2);
  const push = h => { const l = U.v.kind === 'stiff' ? LAM : 0; for (let j = 0; j < N; j++) v[j] += h * (KAP * ((y[j - 1] || 0) + (y[j + 1] || 0) - 2 * y[j]) - U.v.m * y[j] - l * y[j] ** 3); };
  U.loop(() => { for (let i = 0; i < 4; i++) { push(dt / 2); for (let j = 0; j < N; j++) y[j] += dt * v[j]; push(dt / 2); } U.draw(); });
  U.draw = () => {
    let g = pen(a); P.line(g, [[X(0), 125], [X(10), 125]], COL.line, 1.5); const pts = [[X(0), 125], ...Array.from(y, (h, j) => [X(j + 1), 125 - h * 100]), [X(10), 125]]; for (const [x, h] of pts.slice(1, -1)) P.line(g, [[x, 125], [x, h]], COL.line, 2); P.line(g, pts, COL.mute, 1.5); pts.slice(1, -1).forEach(([x, h]) => P.dot(g, x, h, 11, COL.blue)); for (const q of [0, 10]) P.dot(g, X(q), 125, 5, COL.mute);
    g = pen(b); const E = []; for (let n = 1; n <= N; n++) { let q = 0, p = 0; for (let j = 0; j < N; j++) { q += S(n, j + 1) * y[j]; p += S(n, j + 1) * v[j]; } const e = (p * p + w2(n) * q * q) / 2, x = 60 + (n - 1) * 80; E.push(e); const h = Math.min(205, e * 330); g.fillStyle = COL.blue; g.fillRect(x - 26, 235 - h, 22, h); P.line(g, [[x + 16, 40], [x + 16, 230]], COL.line, 2); P.dot(g, x + 16, 135 - Math.max(-95, Math.min(95, q * 75)), 8, COL.gold); P.text(g, n, x - 5, 260, COL.mute, 'center'); }
    P.line(g, [[24, 235], [740, 235]], COL.mute, 1); const top = E.indexOf(Math.max(...E)); U.read({ 'Most energy is in': `wave ${top + 1}`, 'Its share': (100 * E[top] / E.reduce((s, e) => s + e, 0)).toFixed(0) + '%', 'Its frequency': Math.sqrt(w2(top + 1)).toFixed(2) });
  };
};
}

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

{
const { W, pen, COL, P, TAU } = Lab, wrap = a => a - TAU * Math.round(a / TAU);

// Arrows on a grid, a connection on the links. Ax[j][i] joins (i, j) to (i + 1, j)
W.gauge = U => {
  U.cols(1); const c = U.canvas('Arrows, links (bars) and field (shaded squares). Tap an arrow to move only its zero', 700, 560, 'draw'), n = 11, R = Lab.rng(7), s = 50, id = (i, j) => j * n + i;
  let th = new Float64Array(n * n), ax = new Float64Array(n * n), ay = new Float64Array(n * n), flux = 0;
  U.slider('F', 'A real field through the middle', 0, 6.2, .1, 0, x => x.toFixed(1));
  // adding flux changes the links by a vortex-shaped connection and leaves the choice of zeros alone
  const addFlux = d => { const m = (n - 1) / 2, rad = 2.2, k = (x, y) => { const r2 = x * x + y * y; return d / TAU / Math.max(r2, rad * rad); }; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = i - m, y = j - m; ax[id(i, j)] -= y * k(x + .5, y); ay[id(i, j)] += x * k(x, y + .5); } };
  const turn = (i, j, a) => { th[id(i, j)] += a; ax[id(i, j)] -= a; ay[id(i, j)] -= a; if (i) ax[id(i - 1, j)] += a; if (j) ay[id(i, j - 1)] += a; };
  U.on = k => { if (k === 'F') { addFlux(U.v.F - flux); flux = U.v.F; } };
  U.button('Scramble the zeros', () => { for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) turn(i, j, (R() - .5) * TAU); U.update(); });
  U.button('Let the arrows settle', () => { for (let q = 0; q < 400; q++) for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { let x = 0, y = 0; const add = a => { x += Math.cos(a); y += Math.sin(a); }; if (i < n - 1) add(th[id(i + 1, j)] - ax[id(i, j)]); if (i) add(th[id(i - 1, j)] + ax[id(i - 1, j)]); if (j < n - 1) add(th[id(i, j + 1)] - ay[id(i, j)]); if (j) add(th[id(i, j - 1)] + ay[id(i, j - 1)]); th[id(i, j)] = Math.atan2(y, x); } U.update(); });
  U.button('Start again', () => { th.fill(0); ax.fill(0); ay.fill(0); addFlux(flux); U.update(); });
  c.onpointerdown = e => { const [x, y] = P.at(c, e), i = Math.round((x - 100) / s), j = Math.round((530 - y) / s); if (i >= 0 && i < n && j >= 0 && j < n) { turn(i, j, TAU / 8); U.update(); } };
  U.draw = () => {
    const g = pen(c), X = i => 100 + i * s, Y = j => 530 - j * s; let naive = 0, real = 0, sum = 0;
    for (let j = 0; j < n - 1; j++) for (let i = 0; i < n - 1; i++) { const f = wrap(ax[id(i, j)] + ay[id(i + 1, j)] - ax[id(i, j + 1)] - ay[id(i, j)]); sum += f; g.fillStyle = f > 0 ? `rgba(230,171,60,${Math.min(.9, f * 1.6)})` : `rgba(122,165,255,${Math.min(.9, -f * 1.6)})`; g.fillRect(X(i) + 3, Y(j + 1) + 3, s - 6, s - 6); }
    const link = (x, y, a, d) => { const w = wrap(a), l = Math.abs(w) / Math.PI * 17; P.line(g, d ? [[x, y - l], [x, y + l]] : [[x - l, y], [x + l, y]], w > 0 ? COL.gold : COL.blue, 4); };
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      if (i < n - 1) { P.line(g, [[X(i), Y(j)], [X(i + 1), Y(j)]], COL.line, 1); const d = th[id(i + 1, j)] - th[id(i, j)], a = ax[id(i, j)]; link(X(i) + s / 2, Y(j), a, 0); naive += 1 - Math.cos(d); real += 1 - Math.cos(d - a); }
      if (j < n - 1) { P.line(g, [[X(i), Y(j)], [X(i), Y(j + 1)]], COL.line, 1); const d = th[id(i, j + 1)] - th[id(i, j)], a = ay[id(i, j)]; link(X(i), Y(j) - s / 2, a, 1); naive += 1 - Math.cos(d); real += 1 - Math.cos(d - a); } }
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = th[id(i, j)] + TAU / 4, x = 15 * Math.cos(a), y = -15 * Math.sin(a); P.arrow(g, X(i) - x, Y(j) - y, 2 * x, 2 * y, COL.ink, 2.6, 11); }
    U.read({ 'Energy without the links': naive.toFixed(2), 'Energy with the links': real.toFixed(2), 'Field, summed over all squares': (Math.abs(sum) < .005 ? 0 : sum).toFixed(2) });
  };
};

// Two-dimensional gauge theory with one phase per link, Metropolis updates
W.lattice = U => {
  const n = 40, a = U.canvas('Turn of an arrow round each square'), b = U.canvas('Average of a loop against its area'), R = Lab.rng(3), ux = new Float64Array(n * n), uy = new Float64Array(n * n), F = new Float32Array(n * n), id = (i, j) => ((j + n) % n) * n + (i + n) % n;
  const loops = [[1, 1], [1, 2], [2, 2], [2, 3], [3, 3], [3, 4]]; let sum = loops.map(() => 0), cnt = 0, wait = 60, last = 0;
  U.slider('g', 'Coupling g²', .15, 3, .05, .6, x => x.toFixed(2)); U.on = () => { sum = loops.map(() => 0); cnt = 0; wait = 60; }; U.button('Start hot', () => { for (let k = 0; k < n * n; k++) { ux[k] = R() * TAU; uy[k] = R() * TAU; } U.on(); });
  const plaq = (i, j) => ux[id(i, j)] + uy[id(i + 1, j)] - ux[id(i, j + 1)] - uy[id(i, j)];
  const sweep = () => { const B = 1 / U.v.g, w = Math.min(Math.PI, 1.6 * Math.sqrt(U.v.g)); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) for (const [u, p, q] of [[ux, plaq(i, j), plaq(i, j - 1)], [uy, plaq(i - 1, j), plaq(i, j)]]) {
    const P1 = u === uy ? plaq(i - 1, j) : p, Q1 = u === uy ? plaq(i, j) : q, d = (R() - .5) * 2 * w, dS = B * (Math.cos(P1) - Math.cos(P1 + d) + Math.cos(Q1) - Math.cos(Q1 - d)); if (dS <= 0 || R() < Math.exp(-dS)) u[id(i, j)] += d; } };
  const bessel = (k, x) => { let s = 0; for (let q = 0; q < 400; q++) s += Math.exp(x * Math.cos((q + .5) / 400 * Math.PI) - x) * Math.cos(k * (q + .5) / 400 * Math.PI); return s; };
  U.loop(t => { sweep(); sweep(); if (wait > 0) wait--; else { cnt++; for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) F[id(i, j)] = plaq(i, j); loops.forEach(([p, q], k) => { let s = 0; for (let j = 0; j < n; j += 2) for (let i = 0; i < n; i += 2) { let f = 0; for (let y = 0; y < q; y++) for (let x = 0; x < p; x++) f += F[id(i + x, j + y)]; s += Math.cos(f); } sum[k] += s / (n * n / 4); }); } if (t - last > 90) { last = t; U.draw(); } });
  U.draw = () => {
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) F[id(i, j)] = wrap(plaq(i, j)); Lab.image(a, F, n, n, { lo: -Math.PI, hi: Math.PI, map: 'div' });
    const g = pen(b), w = bessel(1, 1 / U.v.g) / bessel(0, 1 / U.v.g), X = A => 60 + A * 34, Y = v => 40 - Math.log10(Math.max(v, 1e-5)) * 130; for (let d = 0; d <= 3; d++) { P.line(g, [[60, 40 + d * 130], [500, 40 + d * 130]], COL.line, 1); P.text(g, ['1', '1/10', '1/100', '1/10³'][d], 54, 46 + d * 130, COL.mute, 'right', 15); }
    for (const A of [0, 4, 8, 12]) P.text(g, A, X(A), 470, COL.mute, 'center'); P.text(g, 'area of the loop (squares)', 280, 496, COL.mute, 'center'); g.save(); g.beginPath(); g.rect(60, 20, 450, 425); g.clip(); P.line(g, [[X(0), Y(1)], [X(12.6), Y(1) - 12.6 * Math.log10(w) * 130]], COL.mute, 2, [6, 6]);
    if (cnt) loops.forEach(([p, q], k) => { const v = sum[k] / cnt; if (v > 0) P.dot(g, X(p * q), Y(v), 8, COL.red); }); g.restore();
    U.read({ 'One square, measured': cnt ? (sum[0] / cnt).toFixed(3) : 'settling', 'One square, exact': w.toFixed(3), 'Energy per length of string': (-Math.log(w)).toFixed(3), 'Fields averaged': cnt });
  };
};

// Cooling through a phase transition: a field with a direction at each point
W.quench = U => {
  const n = 160, a = U.canvas('The field. Colour is direction, dark is zero'), b = U.canvas('Number of knots against time'), D = a.getContext('2d').createImageData(n, n), tmp = document.createElement('canvas'); tmp.width = tmp.height = n;
  let u = new Float32Array(n * n), v = new Float32Array(n * n), p = new Float32Array(n * n), q = new Float32Array(n * n), t = 0, seed = 1, R = Lab.rng(1), log = [], knots = [];
  U.slider('tau', 'Time taken to cool', 5, 150, 5, 20); const hot = () => { R = Lab.rng(seed++); for (let i = 0; i < n * n; i++) { u[i] = .05 * (R() - .5); v[i] = .05 * (R() - .5); } t = 0; log = []; }; U.button('Cool a new universe', hot); U.on = hot; hot();
  const step = () => { const dt = .2, e = Math.min(1, -1 + 2 * t / U.v.tau); for (let j = 0; j < n; j++) { const s = (j + n - 1) % n * n, m = (j + 1) % n * n, r = j * n; for (let i = 0; i < n; i++) { const l = (i + n - 1) % n, h = (i + 1) % n, k = r + i, x = u[k], y = v[k], f = e - x * x - y * y; p[k] = x + dt * (u[r + l] + u[r + h] + u[s + i] + u[m + i] - 4 * x + f * x) + .012 * (R() - .5); q[k] = y + dt * (v[r + l] + v[r + h] + v[s + i] + v[m + i] - 4 * y + f * y) + .012 * (R() - .5); } } [u, p] = [p, u]; [v, q] = [q, v]; t += dt; };
  const find = () => { knots = []; const A = k => Math.atan2(v[k], u[k]); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const i1 = (i + 1) % n, j1 = (j + 1) % n, z = [A(j * n + i), A(j * n + i1), A(j1 * n + i1), A(j1 * n + i)]; let w = 0; for (let k = 0; k < 4; k++) w += wrap(z[(k + 1) % 4] - z[k]); if (Math.abs(w) > 3) knots.push([i + 1, j + 1, w > 0]); } };
  let fr = 0; U.loop(() => { if (t > 1500) return; for (let k = 0; k < (t > 200 ? 8 : 3); k++) step(); if (fr++ % 2 === 0) U.draw(); });
  U.draw = () => {
    find(); if (t > U.v.tau * .6 && t > 3) log.push([t, knots.length]);
    for (let k = 0; k < n * n; k++) { const h = Math.atan2(v[k], u[k]), m = Math.min(1, Math.hypot(u[k], v[k])) * 255; for (let c = 0; c < 3; c++) D.data[4 * k + c] = m * (.5 + .42 * Math.cos(h - c * TAU / 3)); D.data[4 * k + 3] = 255; }
    tmp.getContext('2d').putImageData(D, 0, 0); let g = pen(a); const s = 512 / n; g.imageSmoothingEnabled = true; g.drawImage(tmp, 0, 0, 512, 512); const cold = t > U.v.tau * .7;
    if (cold) { for (let j = 8; j < n; j += 16) for (let i = 8; i < n; i += 16) { const k = j * n + i, x = 13 * u[k], y = 13 * v[k]; P.arrow(g, i * s - x, j * s - y, 2 * x, 2 * y, 'rgba(255,255,255,.8)', 1.8, 8); } for (const [i, j, w] of knots) { P.dot(g, i * s, j * s, 6, '#000'); P.ring(g, i * s, j * s, 6, '#fff', 2); if (w) P.dot(g, i * s, j * s, 2.5, '#fff'); } }
    g = pen(b); const X = x => 60 + Math.log10(Math.max(x, 3) / 3) / 2.7 * 435, Y = y => 440 - Math.log10(Math.max(y, .8) / .8) / 3 * 400; for (const y of [1, 10, 100]) { P.line(g, [[60, Y(y)], [500, Y(y)]], COL.line, 1); P.text(g, y, 52, Y(y) + 6, COL.mute, 'right'); } for (const x of [10, 100, 1000]) P.text(g, x, X(x), 470, COL.mute, 'center'); P.text(g, 'time', 280, 496, COL.mute, 'center'); P.line(g, log.map(([x, y]) => [X(x), Y(y)]), COL.violet, 3);
    U.read({ 'Time': t.toFixed(0), 'Temperature': t < U.v.tau / 2 ? 'hot: the field is about zero' : t < U.v.tau ? 'falling off the hill' : 'cold', 'Knots (ring), opposite knots (dot in ring)': cold ? knots.filter(k => !k[2]).length + ' and ' + knots.filter(k => k[2]).length : 'not yet' });
  };
};
}

{
const { W, pen, COL, P, TAU } = Lab;

// A field with two components and the energy s R^2 / 2 + R^4 / 4 at each point: a slice through it, and the view from above
W.roll = U => {
  const a = U.canvas('Energy against the value of the field'), b = U.canvas('The same field from above'), f = 76, SX = 84;
  U.slider('s', 'Tie at zero', -4, 4, .5, -4, x => (x > 0 ? 'pulls in, +' : x < 0 ? 'pushes out, ' : 'none, ') + x.toFixed(1)); U.slider('R', 'Put the field at', 0, 3, .1, 1, x => x.toFixed(1));
  U.button('Let it roll to the lowest point', () => { U.set_R(Math.sqrt(Math.max(0, -U.v.s))); U.update(); });
  U.draw = () => {
    const { s, R } = U.v, V = r => s * r * r / 2 + r ** 4 / 4, pull = -(s * R + R ** 3), v = Math.sqrt(Math.max(0, -s)), X = x => 256 + SX * x, Y = e => 330 - 34 * e, near = Math.abs(R - v) < .06, still = Math.abs(pull) < .005;
    let g = pen(a); P.line(g, [[10, Y(0)], [502, Y(0)]], COL.line, 1.5); P.line(g, [[256, 20], [256, 496]], COL.line, 1.5); P.text(g, 'energy', 264, 34, COL.mute);
    const p = []; for (let x = -3.05; x <= 3.05; x += .05) if (Y(V(x)) > 12) p.push([X(x), Y(V(x))]); P.line(g, p, COL.violet, 4);
    const by = Math.max(24, Y(V(R)) - 13); if (!still && !near) P.arrow(g, X(R), by - 24, Math.sign(pull) * (24 + 5 * Math.min(12, Math.abs(pull))), 0, COL.red, 4, 14); P.dot(g, X(R), by, 13, COL.ink);
    g = pen(b); const m = g.createRadialGradient(256, 256, 0, 256, 256, 3 * f); for (let q = 0; q <= 60; q++) m.addColorStop(q / 60, `rgba(177,149,245,${(.06 + .5 * (1 - Math.max(0, Math.min(1, (V(q / 20) + 4) / 8)))).toFixed(3)})`); g.fillStyle = m; g.beginPath(); g.arc(256, 256, 3 * f, 0, TAU); g.fill();
    const F = r => r * f; if (v) { P.ring(g, 256, 256, F(v), COL.ink, 2); P.text(g, 'lowest points', 256, 256 + F(v) + 24, COL.ink, 'center'); } P.dot(g, 256, 256, 4, COL.mute); P.text(g, 'zero', 256, 280, COL.mute, 'center'); P.dot(g, 256 + F(R), 256, 13, COL.ink);
    U.read({ 'Energy': V(R).toFixed(2), 'Pull': still ? 'none' : Math.abs(pull).toFixed(2) + (pull > 0 ? ' outwards' : ' inwards'), 'Lowest point at': v.toFixed(2), 'Stiffness there, for a change of length': (s > 0 ? s : -2 * s).toFixed(1), 'for a change of direction': Math.max(0, s).toFixed(1) });
  };
};

// Mix the carriers B and W3 and see how strongly the mixture turns the arrow of the vacuum
W.compass = U => {
  const a = U.canvas('The mixture'), b = U.canvas('The mass that the vacuum gives it'), g1 = .6517, g2 = .3576, v = 246.22, D = Math.PI / 180;
  U.slider('x', 'Direction of the mixture', 0, 180, .2, 90, x => x.toFixed(1) + '°'); for (const [t, x] of [['Pure B', 0], ['Pure W³', 90]]) U.button(t, () => { U.set_x(x); U.update(); });
  const low = x => (g2 * Math.cos(x * D) - g1 * Math.sin(x * D)) / 2, up = x => (g2 * Math.cos(x * D) + g1 * Math.sin(x * D)) / 2, m = x => v * Math.abs(low(x));
  U.draw = () => {
    const x = U.v.x, c = Math.cos(x * D), s = Math.sin(x * D), hue = m(x) < .2 ? COL.gold : COL.teal; let g = pen(a); P.arrow(g, 60, 380, 400, 0, COL.mute, 2, 12); P.arrow(g, 256, 380, 0, -290, COL.mute, 2, 12); P.text(g, 'B', 470, 386, COL.mute); P.text(g, 'W³', 256, 78, COL.mute, 'center');
    P.arrow(g, 256, 380, 230 * c, -230 * s, hue, 6, 20); P.text(g, x.toFixed(1) + '°', 256, 412, COL.ink, 'center'); P.text(g, `${c.toFixed(2)} of B and ${s.toFixed(2)} of W³`, 256, 460, COL.mute, 'center');
    g = pen(b); const X = q => 64 + q * 2.4, Y = q => 430 - q * 3.9; for (const q of [0, 50, 100]) { P.line(g, [[64, Y(q)], [496, Y(q)]], COL.line, 1); P.text(g, q, 54, Y(q) + 5, COL.mute, 'right'); } for (const q of [0, 90, 180]) P.text(g, q + '°', Math.min(X(q), 490), 456, COL.mute, 'center'); P.text(g, 'direction of the mixture', 280, 484, COL.mute, 'center'); P.text(g, 'GeV', 64, 24, COL.mute, 'center');
    const p = []; for (let q = 0; q <= 180; q++) p.push([X(q), Y(m(q))]); P.line(g, p, COL.teal, 3); P.dot(g, X(x), Y(m(x)), 10, hue);
    const z = q => (Math.abs(q) < .0015 ? 0 : q).toFixed(2); U.read({ 'Turns the vacuum’s arrow by': z(low(x)), 'Turns the other arrow by': z(up(x)), 'Mass': m(x).toFixed(1) + ' GeV' });
  };
};
}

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

{
const { W, pen, COL, P, TAU } = Lab;

// A charged particle crosses the tracker of CMS. Each of 13 layers gives a dot that is off by about 0.05 mm, and the bend is measured from the dots
W.track = U => {
  const a = U.canvas('Seen along the beam, true to scale'), b = U.canvas('How far the track is from a straight line, magnified'), L = 1.08, S = .05, at = [.044, .073, .102, .25, .34, .43, .52, .61, .70, .79, .88, .97, 1.08]; let seed = 3, off = [];
  const shake = () => { const r = Lab.rng(seed++); off = at.map(() => S * Lab.gauss(r)); };
  // least squares: the error of x² in a fit of a parabola to dots that are off by S millimetres
  const n = at.length, sum = f => at.reduce((s, x) => s + f(x), 0), m1 = sum(x => x) / n, var1 = sum(x => (x - m1) ** 2), slope = sum(x => (x - m1) * x * x) / var1, m2 = sum(x => x * x) / n, res = at.map(x => x * x - m2 - slope * (x - m1)), norm = res.reduce((s, q) => s + q * q, 0), dk = 2 * S * 1e-3 / Math.sqrt(norm);
  U.slider('p', 'Momentum', 0, 4, .05, 1, x => { const p = 10 ** x; return (p < 10 ? p.toFixed(1) : p.toFixed(0)) + ' GeV'; }); U.slider('B', 'Magnetic field', .5, 4, .1, 3.8, x => x.toFixed(1) + ' tesla'); U.choice('q', [['1', 'Positive'], ['-1', 'Negative']], '1'); U.button('Another particle, same momentum', () => { shake(); U.update(); }); shake();
  U.draw = () => {
    const p = 10 ** U.v.p, q = +U.v.q, R = p / (.3 * U.v.B), turn = r => Math.asin(Math.min(1, r / 2 / R)), end = turn(L), dev = r => 1e3 * r * Math.sin(end - turn(r)), pos = r => [34 + 410 * r * Math.cos(turn(r)), 256 + q * 410 * r * Math.sin(turn(r))]; let g = pen(a);
    for (const r of at) { g.strokeStyle = COL.line; g.lineWidth = 1.5; g.beginPath(); g.arc(34, 256, 410 * r, -1.25, 1.25); g.stroke(); } const path = []; for (let i = 0; i <= 100; i++) path.push(pos(L * i / 100));
    P.line(g, [[34, 256], pos(L)], COL.mute, 1.5, [6, 6]); P.line(g, path, COL.blue, 3); for (const r of at) P.dot(g, ...pos(r), 4, COL.ink); P.dot(g, 34, 256, 7, COL.gold); P.text(g, 'beam', 14, 288, COL.gold); P.text(g, '1.08 m', 478, 496, COL.mute, 'right');
    let hi = 0; for (let i = 0; i <= 50; i++) hi = Math.max(hi, dev(L * i / 50)); const top = Math.max(.2, 1.35 * hi), X = r => 64 + 420 * r / L, Y = d => 256 - q * d / top * 200; g = pen(b); P.line(g, [[64, 256], [484, 256]], COL.mute, 1.5, [6, 6]);
    const curve = []; for (let i = 0; i <= 80; i++) curve.push([X(L * i / 80), Y(dev(L * i / 80))]); P.line(g, curve, COL.blue, 3); at.forEach((r, i) => P.dot(g, X(r), Y(dev(r) + q * off[i]), 5, COL.ink));
    const st = [.1, .2, .5, 1, 2, 5, 10, 20, 50, 100].filter(x => x < top * .9).pop(); P.line(g, [[40, 256], [40, 256 - 200 * st / top]], COL.gold, 4); P.text(g, st + ' mm', 28, 256 - 200 * st / top - 12, COL.gold); P.text(g, 'distance from the beam', 274, 494, COL.mute, 'center');
    const k = q / R, seen = k - 2e-3 * res.reduce((s, z, i) => s + z * off[i], 0) / norm, pm = .3 * U.v.B / Math.abs(seen), err = dk * R; U.read({ 'Radius': R < 100 ? R.toFixed(1) + ' m' : R.toFixed(0) + ' m', 'Sagitta': hi < 10 ? hi.toFixed(2) + ' mm' : hi.toFixed(0) + ' mm', 'Momentum from the dots': (pm < 10 ? pm.toFixed(2) : pm.toFixed(0)) + ' GeV', 'Charge from the dots': seen > 0 ? 'positive' : 'negative', 'Typical error': err > 1 ? 'more than all of it' : (100 * err).toFixed(err < .01 ? 2 : 1) + '%' });
  };
};
}

{
const { W, pen, COL, P } = Lab;

// Two arrows laid head to tail and their sum, centred on (x, y). Returns the squared length of the sum
const chain = (g, a, b, x, y, f) => {
  const s = [a[0] + b[0], a[1] + b[1]], xs = [0, a[0], s[0]], ys = [0, a[1], s[1]], ox = x - f * (Math.min(...xs) + Math.max(...xs)) / 2, oy = y + f * (Math.min(...ys) + Math.max(...ys)) / 2;
  const to = (p, q, d, col, w, h) => { const l = Math.hypot(...d); if (l * f > 3) P.arrow(g, ox + f * p, oy - f * q, f * d[0], -f * d[1], col, w, Math.min(h, l * f * .6)); };
  to(0, 0, s, COL.ink, 8, 24); to(0, 0, a, COL.blue, 4, 15); to(a[0], a[1], b, COL.gold, 4, 15); if (Math.hypot(...s) * f <= 3) P.dot(g, ox, oy, 7, COL.ink);
  return s[0] * s[0] + s[1] * s[1];
};
const names = (g, y) => { P.text(g, 'wave 1', 128, y, COL.blue, 'center'); P.text(g, 'wave 2', 256, y, COL.gold, 'center'); P.text(g, 'sum: thick', 384, y, COL.ink, 'center'); };

// Two waves with a lag between them, seen as the first kind of neutrino and as the other kind
W.lag = U => {
  const a = U.canvas('Still the first kind?', 512, 400), b = U.canvas('Now the other kind?', 512, 400);
  U.slider('d', 'Wave 2 is behind by', 0, 720, 5, 90, x => x + '°'); U.slider('s', 'Share of wave 2', 0, 1, .05, .5, x => Math.round(100 * x) + '%');
  U.draw = () => {
    const { d, s } = U.v, r = d * Math.PI / 180, z = [Math.cos(r), -Math.sin(r)], m = Math.sqrt(s * (1 - s)); let g = pen(a);
    const p = chain(g, [1 - s, 0], [s * z[0], s * z[1]], 256, 190, 360); names(g, 30); P.text(g, Math.round(100 * p) + '%', 256, 386, COL.ink, 'center', 30);
    g = pen(b); const q = chain(g, [-m, 0], [m * z[0], m * z[1]], 256, 190, 360); names(g, 30); P.text(g, Math.round(100 * q) + '%', 256, 386, COL.ink, 'center', 30);
    U.read({ 'Chance for the first kind': (100 * p).toFixed(1) + '%', 'Chance for the other kind': (100 * q).toFixed(1) + '%', 'Most that can ever change': (400 * s * (1 - s)).toFixed(0) + '%' });
  };
};

// Two ways to one end. The turn on the journey is shared, the turn from the mixing table is reversed for antiparticles
W.cparrows = U => {
  const a = U.canvas('Particle', 512, 400), b = U.canvas('Antiparticle', 512, 400), sg = x => (x < 0 ? '−' : '') + Math.abs(x) + '°';
  U.slider('j', 'Turn on the journey', 0, 180, 5, 60, sg); U.slider('t', 'Turn from the table', -180, 180, 5, 60, sg); U.slider('l', 'Length of the second arrow', 0, 1, .05, 1, x => x.toFixed(2));
  U.draw = () => {
    const { j, t, l } = U.v, out = [];
    [[a, 1], [b, -1]].forEach(([c, k]) => { const g = pen(c), w = (j + k * t) * Math.PI / 180; const p = chain(g, [1, 0], [l * Math.cos(w), l * Math.sin(w)], 256, 185, 170); out.push(p); P.text(g, 'first way', 128, 30, COL.blue, 'center'); P.text(g, 'second way', 256, 30, COL.gold, 'center'); P.text(g, 'sum: thick', 384, 30, COL.ink, 'center'); P.text(g, `${sg(j)} ${k * t < 0 ? '−' : '+'} ${Math.abs(t)}° = ${sg(j + k * t)}`, 256, 386, COL.ink, 'center', 24); });
    const [p, q] = out, n = p + q; U.read({ 'Particle, square of the sum': p.toFixed(2), 'Antiparticle': q.toFixed(2), 'Difference, as a share of both': n < 1e-9 ? 'none' : (100 * Math.abs(p - q) / n).toFixed(0) + '%' });
  };
};
}

{
const { W, pen, COL, P } = Lab;

// Neutrons in the first two minutes. The rates are those of helium.py, with the weak force, the mass gap and the number of neutrinos set free
W.helium = U => {
  U.cols(1); const c = U.canvas('Share of neutrons among neutrons and protons, against the age of the universe', 760, 400), me = .511, GAP = 1.293;
  U.slider('w', 'Strength of the weak force', -1, 1, .1, 0, x => (2 ** x).toFixed(2) + '×'); U.slider('q', 'Neutron heavier than proton by', .7, 2.5, .001, GAP, x => x.toFixed(2) + ' MeV'); U.slider('n', 'Kinds of neutrino', 1, 10, 1, 3);
  U.button('As in our world', () => { U.set_w(0); U.set_q(GAP); U.set_n(3); U.update(); });
  // phase space of the decay n -> p e nu, which sets how the lifetime depends on the gap
  const F = q => { const m = q / me; let s = 0; for (let i = 0; i < 400; i++) { const e = 1 + (m - 1) * (i + .5) / 400; s += e * Math.sqrt(e * e - 1) * (m - e) ** 2; } return s * (m - 1) / 400; }, F0 = F(GAP);
  const run = (w, q, n) => {
    const life = 878.4 * F0 / F(q) / w ** 2, C = 254 / 878.4 / GAP ** 5 * w ** 2, out = []; let T = 10, t = .0074, X = 1 / (1 + Math.exp(q / 10)); const N = 2400, d = Math.log(10 / .105) / N;
    for (let i = 0; i < N; i++) { T *= Math.exp(-d); const g = T > .2 ? 5.5 + 1.75 * n : 2 + .4543 * n, H = 1.66 * Math.sqrt(g) * T * T / 1.22089e22 / 6.5821e-22, x = q / T, f = C * T ** 5 * (12 + 6 * x + x * x), b = f * Math.exp(-x), h = d / H; X = (X + h * b) / (1 + h * (b + f + 1 / life)); t += h; if (i % 8 === 7) out.push([t, X, 1 / (1 + Math.exp(x))]); }
    return { out, life, X }; };
  const ours = run(1, GAP, 3);
  U.draw = () => {
    const g = pen(c), r = run(2 ** U.v.w, U.v.q, U.v.n), X = t => 70 + (Math.log10(t) + 1.7) / 4 * 660, Y = s => 340 - s * 600, clip = o => o.filter(p => p[0] > .02);
    for (const s of [0, .1, .2, .3, .4, .5]) { P.line(g, [[70, Y(s)], [730, Y(s)]], COL.line, 1); P.text(g, s * 100 + '%', 60, Y(s) + 6, COL.mute, 'right'); } for (const [t, n] of [[.1, '0.1 s'], [1, '1 s'], [10, '10 s'], [100, '100 s']]) P.text(g, n, X(t), 368, COL.mute, 'center');
    P.line(g, clip(ours.out).map(p => [X(p[0]), Y(p[1])]), COL.mute, 1.5); P.line(g, clip(r.out).map(p => [X(p[0]), Y(p[2])]), COL.ink, 1.8, [7, 6]); P.line(g, clip(r.out).map(p => [X(p[0]), Y(p[1])]), COL.blue, 3.5); const e = r.out[r.out.length - 1]; P.dot(g, X(e[0]), Y(e[1]), 7, COL.gold);
    P.text(g, 'dashed: if they stayed in balance', 716, 34, COL.ink, 'right'); P.text(g, 'blue: what happens', 716, 60, COL.blue, 'right'); P.text(g, 'thin grey: our world', 716, 86, COL.mute, 'right');
    const L = r.life; U.read({ 'A free neutron lives': L < 100 ? L.toFixed(1) + ' s' : L.toFixed(0) + ' s', 'Protons per neutron at the end': r.X < 1e-3 ? 'over 1,000' : (1 / r.X - 1).toFixed(1), 'Nuclei form after': e[0].toFixed(0) + ' s', 'Helium, share of the mass': (200 * r.X).toFixed(r.X < .05 ? 1 : 0) + '%' });
  };
};
}

{
const { W, pen, COL, P } = Lab;

// Matter thins out and the energy of empty space does not. x is that energy in units of the measured one, matter is kept as it is
W.expand = U => {
  const a = U.canvas('Energy per cubic metre', 512, 400), b = U.canvas('Size of the universe against time', 512, 400), M = .315, L = .685, T = 977.8 / 67.4;
  U.slider('x', 'Energy of empty space', 0, 10, .5, 1, x => x === 1 ? 'as measured' : x + ' × measured'); U.slider('s', 'Size (today = 1)', .1, 2, .01, 1, x => x.toFixed(2));
  // time in thousand million years, summed in the variable s^(3/2), in which the start is smooth
  const time = (s, x) => { const n = 200, h = s ** 1.5 / n; let q = 0; for (let i = 0; i < n; i++) { const w = (i + .5) * h; q += h * 2 / 3 / Math.sqrt(M + L * x * w * w); } return T * q; };
  U.draw = () => {
    const { x, s } = U.v, k = 3.5 / L, m = k * M / s ** 3, v = 3.5 * x, turn = x ? (M / 2 / L / x) ** (1 / 3) : 0; let g = pen(a); const X = q => 50 + 225 * q, Y = e => 350 - 8 * e;
    P.line(g, [[50, 20], [50, 350], [500, 350]], COL.mute, 1.5); for (const e of [0, 20, 40]) P.text(g, e, 42, Y(e) + 5, COL.mute, 'right'); for (const q of [1, 2]) P.text(g, q, X(q), 370, COL.mute, 'center'); P.text(g, 'size of the universe', 275, 392, COL.mute, 'center'); P.text(g, 'in proton masses', 490, 40, COL.mute, 'right');
    const p = []; for (let q = .3; q <= 2; q += .01) if (k * M / q ** 3 < 41) p.push([X(q), Y(k * M / q ** 3)]); P.line(g, p, COL.blue, 3); P.text(g, 'matter', X(.42), Y(26), COL.blue); P.line(g, [[50, Y(v)], [500, Y(v)]], COL.violet, 3); P.text(g, 'empty space', 498, Y(v) - 10, COL.violet, 'right');
    P.line(g, [[X(s), 20], [X(s), 350]], COL.line, 1.5); if (m < 41) P.dot(g, X(s), Y(m), 8, COL.blue); P.dot(g, X(s), Y(v), 8, COL.violet);
    g = pen(b); const X2 = t => 50 + 16 * t, Y2 = q => 350 - 160 * q; P.line(g, [[50, 20], [50, 350], [500, 350]], COL.mute, 1.5); for (const q of [1, 2]) { P.line(g, [[50, Y2(q)], [500, Y2(q)]], COL.line, 1); P.text(g, q, 42, Y2(q) + 5, COL.mute, 'right'); } for (const t of [0, 10, 20]) P.text(g, t, X2(t), 370, COL.mute, 'center'); P.text(g, 'thousand million years', 275, 392, COL.mute, 'center');
    const curve = (z, c, w) => { const r = []; for (let q = .02; q <= 2.001; q += .03) { const t = time(q, z); if (t < 28) r.push([X2(t), Y2(q)]); } P.line(g, r, c, w); }; if (x !== 1) curve(1, COL.mute, 1.5); curve(x, COL.violet, 3.5);
    if (turn && turn < 2) { P.ring(g, X2(time(turn, x)), Y2(turn), 8, COL.ink, 2); } P.dot(g, X2(time(s, x)), Y2(s), 9, COL.violet); P.text(g, 'ring: from here on it speeds up', 492, 336, COL.ink, 'right');
    U.read({ 'Matter': m < 100 ? m.toFixed(1) : m.toFixed(0), 'Empty space': v.toFixed(1), 'Time since the start': time(s, x).toFixed(1) + ' thousand million years', 'Expansion': !x || s < turn - .005 ? 'slowing down' : 'speeding up', 'Speeds up from size': x ? turn.toFixed(2) : 'never' });
  };
};

// The self-coupling of the Higgs field followed up in energy, with the equations of vacuum.py
W.vacrun = U => {
  const a = U.canvas('Self-coupling λ of the Higgs field, against energy', 640, 440); U.cols(1);
  U.slider('t', 'Strength of the top quark', -6, 6, .5, 0, x => x === 0 ? 'as measured' : (x > 0 ? '+' : '−') + Math.abs(x) + '%'); U.slider('h', 'Mass of the Higgs boson', 110, 140, .5, 125, x => x + ' GeV');
  U.button('Measured values', () => { U.set_t(0); U.set_h(125); U.update(); });
  const beta = y => { const [p, w, c, t, l] = y, k = 1 / (16 * Math.PI ** 2); return [41 / 6 * p ** 3, -19 / 6 * w ** 3, -7 * c ** 3, t * (4.5 * t * t - 17 / 12 * p * p - 2.25 * w * w - 8 * c * c), 24 * l * l - 6 * t ** 4 + .375 * (2 * w ** 4 + (p * p + w * w) ** 2) + l * (12 * t * t - 9 * w * w - 3 * p * p)].map(q => q * k); };
  const add = (y, d, h) => y.map((q, i) => q + h * d[i]), run = (t, h) => { let y = [.358, .648, 1.1645, .9359 * (1 + t / 100), .1258 * (h / 125.13) ** 2], L = Math.log(173); const out = [[L / Math.LN10, y[4]]], n = 300, d = (Math.log(1.22e19) - L) / n; for (let i = 0; i < n; i++) { const k1 = beta(y), k2 = beta(add(y, k1, d / 2)), k3 = beta(add(y, k2, d / 2)), k4 = beta(add(y, k3, d)); y = y.map((q, j) => q + d / 6 * (k1[j] + 2 * k2[j] + 2 * k3[j] + k4[j])); L += d; out.push([L / Math.LN10, y[4]]); } return out; };
  U.draw = () => {
    const { t, h } = U.v, r = run(t, h), g = pen(a), X = e => 62 + 32.4 * (e - 2), Y = l => 235 - 1150 * l, neg = r.find(q => q[1] < 0); g.font = '500 18px Archivo, sans-serif'; g.fillStyle = 'rgba(255,125,119,.10)'; g.fillRect(62, Y(0), 560, 400 - Y(0));
    P.line(g, [[62, Y(0)], [622, Y(0)]], COL.ink, 1.5); P.line(g, [[62, 14], [62, 400]], COL.line, 1.5); for (const l of [-.1, 0, .1]) P.text(g, String(l).replace('-', '−'), 54, Y(l) + 6, COL.mute, 'right'); for (const [e, s] of [[4, '10⁴'], [8, '10⁸'], [12, '10¹²'], [16, '10¹⁶']]) P.text(g, s, X(e), 426, COL.mute, 'center'); P.text(g, 'energy (GeV)', 622, 28, COL.mute, 'right'); P.text(g, 'below zero: a deeper valley far out', 78, 386, COL.red);
    const cut = q => q.filter(z => Y(z[1]) > 8 && Y(z[1]) < 400).map(z => [X(z[0]), Y(z[1])]); if (t || h !== 125) P.line(g, cut(run(0, 125)), COL.mute, 2); P.line(g, cut(r), COL.violet, 5); if (neg) P.dot(g, X(neg[0]), Y(0), 10, COL.red);
    U.read({ 'Starts at': r[0][1].toFixed(3), 'Crosses zero at': neg ? '10^' + neg[0].toFixed(1) + ' GeV' : 'nowhere', 'At the Planck energy': r[r.length - 1][1].toFixed(3).replace('-', '−') });
  };
};
}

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
