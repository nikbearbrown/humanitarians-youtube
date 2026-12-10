// B03 · masks: the unmasked level-M code first (its data can form false corner-like patterns: tinted red on "fake"),
// then qr.py's eight masked versions in turn (a module the mask flips glows amber as it changes), then the winner.
import { COL, KCOL, stage, code, paint, orbit } from "./_qr.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 13 });
  const c = env.cue, D = env.D, g = env.data.code, U = env.data.unmasked, MS = env.data.masked, best = env.data.chosen;
  const Q = code(K, scene, g);
  const tA = c.flips - 0.1, tB = Math.max(c.keeps, tA + 8 * 0.42), step = (tB - tA) / 8;
  return function renderAt(t) {
    let cur = U, prev = U, ph = 1;
    if (t >= tA && t < tB) {
      const w = Math.floor((t - tA) / step);
      cur = MS[w]; prev = w ? MS[w - 1] : U; ph = K.clamp((t - tA - w * step) / (step * 0.6));
    } else if (t >= tB) { cur = MS[best]; prev = MS[7]; ph = K.prog(t, tB, 0.5); }
    const fake = K.prog(t, c.fake, 0.4) * (1 - K.prog(t, tA, 0.4));
    const win = t >= tB ? K.prog(t, tB, 0.6) * (1 - K.prog(t, tB + 1.4, 0.8)) : 0;
    paint(K, Q, cur, (rr, cc, d, b) => {
      const kd = g.K[rr][cc];
      if (kd !== 7) return { h: b.h, color: d ? K.mix(COL.ink, KCOL[kd] || COL.ink, 0.35) : b.color };
      const changed = cur[rr][cc] !== prev[rr][cc];
      const was = prev[rr][cc] === 1;
      const h = changed ? K.lerp(was ? 0.16 : 0.025, d ? 0.16 : 0.025, K.ease.out(ph)) : b.h;
      let col = new THREE.Color(b.color);
      if (changed) col = K.mix(0xffb547, b.color, ph);
      if (fake > 0 && d) col = K.mix(b.color, COL.red, 0.55 * fake);
      if (win > 0 && d) col = K.mix(b.color, 0xffd890, 0.4 * win);
      return { h, color: col };
    });
    orbit(K, cam, t, D, { dist: 12.4, spin0: 16, spin1: -16, tilt0: 28, tilt1: 34, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
