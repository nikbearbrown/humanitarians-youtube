// B05 · the attack: the stolen table is the 1,000-account field. Three sweeps, one per storage method (results.json
// attack): no salt, salt + fast hash, salt + slow hash. In the first two the sweep turns every account whose password is
// on the 1,296-pattern list red (877 of them); the third barely starts before the beat ends (3.5 days, projected).
// The 123 random 16-character passwords are never on the list and stay mint throughout.
import { COL, stage, field, orbit } from "./_pw.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 46 });
  const c = env.cue, D = env.D, acc = env.data.acc;
  const F = field(K, scene);
  const beam = K.slab(0.08, 32 * 0.25 + 0.6, COL.red, 0); beam.material.blending = THREE.AdditiveBlending; scene.add(beam);
  const half = (31 * 0.25) / 2;
  // [start, sweep seconds] per attack; the third is the slow hash, crawling
  const runs = [[c.nosalt + 0.3, 0.7], [c.salt + 0.2, 2.2], [c.slow + 0.3, 600]];
  const resetAt = [c.salt - 0.2, c.slow - 0.2];
  return function renderAt(t) {
    let k = -1, x = -1;
    runs.forEach(([a, d], j) => { if (t >= a - 0.3) { k = j; x = 34 * K.clamp((t - a) / d); } });
    const fresh = (k === 1 && t < runs[1][0]) || (k === 2 && t < runs[2][0]);
    const safeGlow = K.prog(t, c.random - 0.4, 0.8);
    for (let i = 0; i < 1024; i++) {
      if (i >= 1000) { F.T.set(i, 0, COL.flat); continue; }
      const col32 = i % 32;
      const hit = k >= 0 && !fresh && acc.onlist[i] && col32 < x;
      const ph = hit ? K.clamp((x - col32) / 2) : 0;
      let colr, h = 0.08;
      if (!acc.onlist[i]) { colr = K.mix(0x1f3a35, COL.mint, 0.35 + 0.65 * safeGlow); h = 0.08 + 0.18 * safeGlow; }
      else if (hit) { colr = K.mix(COL.blue, COL.red, ph); h = 0.08 + 0.16 * Math.sin(Math.PI * Math.min(ph, 1) * 0.5); }
      else colr = K.mix(COL.flat, COL.blue, 0.5);
      F.T.set(i, h, colr);
    }
    F.T.commit();
    const live = k >= 0 && !fresh && x > 0 && x < 33.5;
    beam.position.set(-half + (x - 0.5) * 0.25, 0, 0.3);
    beam.material.color.setHex(k === 2 ? COL.violet : COL.red);
    beam.material.opacity = live ? 0.8 : 0;
    orbit(K, cam, t, D, { dist: 12.4, spin0: 14, spin1: -12, tilt0: 30, tilt1: 38, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
