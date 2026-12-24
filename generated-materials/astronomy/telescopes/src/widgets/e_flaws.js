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
