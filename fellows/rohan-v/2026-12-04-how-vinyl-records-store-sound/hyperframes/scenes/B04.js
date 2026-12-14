// B04 · and back again: the rose cutting curve from B03; on "opposite" it flips into the playback curve (results.json
// curve.play = the mirror image) and turns mint. On "hiss" grains of groove hiss appear over the treble end (above
// 2 kHz); by "eleven" they dim to 11 dB quieter (amplitude × 0.28, vinyl.py hiss_2k_20k_db_quieter).
import { COL, stage } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 65 });
  const c = env.cue, D = env.D, d = env.data;
  const W = 8.0, DB = 0.085;
  const X = (f) => -W / 2 + (W * Math.log10(f / 20)) / 3;
  const n = d.curve.length;
  const mkTube = (sgn) => K.tubeN(d.curve.map(([f, db]) => [X(f), sgn * db * DB, 0]), 0.045, COL.cut, 0.95, 600, 10);
  let cv = mkTube(1); scene.add(cv);
  let pl = mkTube(-1); pl.material.color.setHex(COL.play); scene.add(pl);
  const zero = K.tubeN([[-W / 2, 0, 0], [W / 2, 0, 0]], 0.01, 0x8a7a68, 0.5, 20, 6); scene.add(zero);
  const band = K.slab(X(20000) - X(2000), 3.8, COL.hiss, 0); band.position.set((X(2000) + X(20000)) / 2, 0, -0.1); scene.add(band);
  const R = K.rng(2122);
  const grains = Array.from({ length: 140 }, () => {
    const s = K.glow(COL.hiss, 0.12 + 0.12 * R(), 0); s.position.set(K.lerp(X(2000), X(20000), R()), (R() - 0.5) * 3.4, (R() - 0.5) * 1.2); scene.add(s);
    return { s, ph: R() * 6.28, f: 3 + 6 * R() };
  });
  const quiet = Math.pow(10, -11 / 20);
  return function renderAt(t) {
    const flip = K.prog(t, c.opposite - 0.2, 1.6, K.ease.inOut);
    // the cut curve folds down through 0 dB as the playback curve folds up
    cv.scale.y = 1 - 2 * flip; cv.material.opacity = 0.95 * (1 - flip);
    pl.scale.y = -1 + 2 * flip; pl.material.opacity = 0.95 * flip;
    const show = K.prog(t, c.hiss - 0.4, 0.8), dim = K.prog(t, c.eleven - 2.0, 1.8, K.ease.inOut);
    const lvl = show * K.lerp(1, quiet, dim);
    band.material.opacity = 0.025 * show;
    grains.forEach((g) => { g.s.material.opacity = lvl * (0.5 + 0.5 * Math.sin(t * g.f + g.ph)) * 0.9; });
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(8, -10, p)), rr = env.portrait ? 12.8 : 11.0;
    cam.position.set(Math.sin(a) * rr, 0.6, Math.cos(a) * rr);
    cam.lookAt(0, 0, 0);
    dust(t);
    r.render(scene, cam);
  };
}
