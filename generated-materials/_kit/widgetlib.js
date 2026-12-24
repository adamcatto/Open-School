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
