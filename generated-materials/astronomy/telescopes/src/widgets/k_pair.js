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
