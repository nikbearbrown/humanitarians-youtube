// B04 · repair: qr.py's level-H code (33 x 33). Spare codewords (index >= 36) tint green on "spare"; on "destroyed" the
// damage picture's 13 codewords (results.json picture_cw: the run destroyed exactly these and the code still
// decoded) turn red and lift away; on "maths" they drop back, green, rebuilt, then settle to ink.
import { COL, KCOL, stage, code, paint, orbit } from "./_qr.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 14 });
  const c = env.cue, D = env.D, g = env.data.code, order = env.data.order, hit = new Set(env.data.hit);
  const Q = code(K, scene, g, 0.19);
  const cwOf = {}; order.forEach((o) => { cwOf[o[0] * g.n + o[1]] = o[2]; });
  const R = K.rng(5), jit = Array.from({ length: g.n * g.n }, () => R());
  return function renderAt(t) {
    const spare = K.prog(t, c.spare, 0.8) * (1 - 0.6 * K.prog(t, c.destroyed - 0.3, 0.6));
    paint(K, Q, g.M, (rr, cc, d, b) => {
      const i = rr * g.n + cc, kd = g.K[rr][cc], cw = cwOf[i];
      if (kd !== 7) return { h: b.h, color: d ? K.mix(COL.ink, KCOL[kd] || COL.ink, 0.3) : b.color };
      let col = new THREE.Color(b.color);
      if (cw >= 36) col = K.mix(b.color, d ? COL.green : 0x163024, spare);
      if (!hit.has(cw)) return { h: b.h, color: col };
      const hitp = K.prog(t, c.destroyed + jit[i] * 0.6, 0.45);
      const back = K.prog(t, c.maths - 0.2 + jit[i] * 0.4, 0.7, K.ease.out);
      const up = hitp * (1 - back);
      col = K.mix(col, COL.red, up);
      if (back > 0) col = K.mix(COL.red, d ? COL.green : 0x173326, back);
      if (t > c.maths + 2.2) col = K.mix(col, b.color, K.prog(t, c.maths + 2.2, 1.0));
      return { h: Math.max(0.12, b.h), color: col, z: up * (1.2 + jit[i] * 1.6), s: 1 - 0.25 * up };
    });
    orbit(K, cam, t, D, { dist: 13.6, spin0: -20, spin1: 18, tilt0: 38, tilt1: 30, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
