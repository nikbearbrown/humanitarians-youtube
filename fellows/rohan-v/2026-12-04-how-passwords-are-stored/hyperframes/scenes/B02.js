// B02 · same password: the pretend site's 1,000 accounts (passwords.py) as tiles, each coloured by its unsalted SHA-256
// fingerprint, so accounts with the same password share a colour. On "patterns" every shared fingerprint rises (taller
// = more accounts share it); on "crack" the biggest group (82 accounts, one fingerprint) turns red and lifts together.
import { COL, stage, groupCol, field, orbit } from "./_pw.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 43 });
  const c = env.cue, D = env.D, acc = env.data.acc;
  const F = field(K, scene);
  const cols = acc.rank.map((k, i) => groupCol(K, k, acc.size[i]));
  return function renderAt(t) {
    const sweep = 1300 * K.prog(t, c.same + 0.2, 2.6, (x) => x);
    const rise = K.prog(t, c.patterns - 0.2, 1.2, K.ease.out);
    const lone = K.prog(t, c.half - 0.2, 0.8);
    const crack = K.prog(t, c.crack - 0.1, 0.7, K.ease.out);
    const pulse = 0.5 + 0.5 * Math.sin((t - c.crack) * 6);
    for (let i = 0; i < 1024; i++) {
      if (i >= 1000) { F.T.set(i, 0, COL.flat); continue; }
      const on = K.clamp((sweep - i - (i % 32) * 6) / 40);
      if (on <= 0) { F.T.set(i, 0.03, COL.flat); continue; }
      const sz = acc.size[i], shared = sz > 1;
      let h = 0.05 + (shared ? rise * 0.12 * Math.log2(sz + 1) : 0);
      let col = K.mix(COL.flat, cols[i], on);
      if (!shared) col = K.mix(col, COL.flat, 0.55 * lone);
      if (acc.rank[i] === 0 && crack > 0) { col = K.mix(col, COL.red, crack); h += crack * (0.5 + 0.1 * pulse); }
      F.T.set(i, h, col);
    }
    F.T.commit();
    orbit(K, cam, t, D, { dist: 12.5, spin0: -20, spin1: 8, tilt0: 34, tilt1: 40, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
