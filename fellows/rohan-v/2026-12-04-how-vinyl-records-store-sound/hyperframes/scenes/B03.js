// B03 · turn the bass down: the RIAA cutting curve (results.json curve.cut, 20 Hz to 20 kHz on a log axis, relative to
// 1 kHz) draws itself on "cut" in rose over a 0 dB line; the bass end glows on "nineteen", the treble end on "treble".
// On "seven" two groove stretches rise in front: the same 40 ms cut flat (scene.json lat_flat) and cut with the curve
// (lat), at the same scale: the flat one swings about seven times wider.
import { COL, stage, groovePts } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 64 });
  const c = env.cue, D = env.D, d = env.data;
  const W = 8.0, DB = 0.085;
  const X = (f) => -W / 2 + (W * Math.log10(f / 20)) / 3;
  const pts = d.curve.map(([f, db]) => [X(f), db * DB, 0]);
  const cv = K.tubeN(pts, 0.045, COL.cut, 0.95, 600, 10); scene.add(cv);
  const zero = K.tubeN([[-W / 2, 0, 0], [W / 2, 0, 0]], 0.01, 0x8a7a68, 0.5, 20, 6); scene.add(zero);
  const ticks = [20, 100, 1000, 10000, 20000].map((f) => { const l = K.slab(0.012, 3.6, 0x6a5a48, 0.25); l.position.set(X(f), 0, -0.05); scene.add(l); return l; });
  const gBass = K.glow(COL.cut, 1.6, 0); gBass.position.set(X(20), d.curve[0][1] * DB, 0.05); scene.add(gBass);
  const gTreb = K.glow(COL.cut, 1.6, 0); gTreb.position.set(X(20000), d.curve[d.curve.length - 1][1] * DB, 0.05); scene.add(gTreb);
  const AMP = 0.16, LEN = 3.4;
  const flat = K.tubeN(groovePts(d.flat, null, LEN, AMP).map(([x, y, z]) => [x - 2.0, -2.9 + z, 1.2]), 0.022, COL.lat, 0.95, 600, 8);
  const riaa = K.tubeN(groovePts(d.lat, null, LEN, AMP).map(([x, y, z]) => [x + 2.0, -2.9 + z, 1.2]), 0.022, COL.lat, 0.95, 600, 8);
  scene.add(flat, riaa);
  return function renderAt(t) {
    K.drawTube(cv, K.prog(t, c.cut - 0.3, 2.4, K.ease.inOut));
    zero.material.opacity = 0.5 * K.prog(t, c.bass - 0.2, 0.8);
    ticks.forEach((l) => { l.material.opacity = 0.22 * K.prog(t, c.bass, 0.8); });
    gBass.material.opacity = 0.85 * Math.exp(-Math.pow((t - c.nineteen - 0.3) / 1.0, 2));
    gTreb.material.opacity = 0.85 * Math.exp(-Math.pow((t - c.treble - 0.5) / 1.0, 2));
    const g = K.prog(t, c.seven - 0.8, 1.4, K.ease.inOut);
    K.drawTube(flat, g); K.drawTube(riaa, g);
    const down = K.prog(t, c.seven - 1.2, 2.0, K.ease.inOut);
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(-10, 8, p)), rr = env.portrait ? 12.8 : 11.0;
    cam.position.set(Math.sin(a) * rr, K.lerp(0.6, -0.2, down), Math.cos(a) * rr);
    cam.lookAt(0, K.lerp(0, -1.3, down), 0);
    dust(t);
    r.render(scene, cam);
  };
}
