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
