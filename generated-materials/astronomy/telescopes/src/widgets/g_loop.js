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
