// B03 · salt: the field opens as B02 left it (shared fingerprints raised, in their group colours). On "random" peach
// grains of salt rain onto every account; from "every" each tile takes a colour of its own and settles to one height:
// with a random salt per account, no two fingerprints match (results.json salted: 1,000 distinct, 0 shared).
// On "beside" one account (user0000) lifts with its salt tile standing next to it.
import { COL, stage, groupCol, field, orbit } from "./_pw.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 44 });
  const c = env.cue, D = env.D, acc = env.data.acc;
  const F = field(K, scene);
  const cols = acc.rank.map((k, i) => groupCol(K, k, acc.size[i]));
  const R = K.rng(1204);
  const own = Array.from({ length: 1000 }, () => new THREE.Color().setHSL(R(), 0.55 + 0.3 * R(), 0.45 + 0.2 * R()));
  const delay = Array.from({ length: 1000 }, () => R());
  const grains = Array.from({ length: 90 }, () => { const s = K.glow(COL.peach, 0.16, 0); scene.add(s); return { s, i: Math.floor(R() * 1000), t: R() }; });
  const salt = K.glowBox(0.21, 0.21, 0.4, COL.peach, 1.4); scene.add(salt);
  const p0 = F.T.pos(0, 0);
  return function renderAt(t) {
    const rain = K.prog(t, c.random - 0.3, 0.5) * (1 - K.prog(t, c.beside - 0.6, 0.6));
    grains.forEach((g) => {
      const u = ((t - c.random) * 0.7 + g.t) % 1;
      const p = F.T.pos(Math.floor(g.i / 32), g.i % 32);
      g.s.position.set(p.x, p.y, 0.2 + 3.2 * (1 - u));
      g.s.material.opacity = t > c.random - 0.3 ? 0.9 * rain * Math.sin(Math.PI * u) : 0;
    });
    const uniq = K.prog(t, c.every - 0.6, 3.0, (x) => x);
    const lift = K.prog(t, c.beside - 0.3, 0.8, K.ease.out);
    for (let i = 0; i < 1024; i++) {
      if (i >= 1000) { F.T.set(i, 0, COL.flat); continue; }
      const u = K.clamp((uniq - delay[i] * 0.7) / 0.3);
      const sz = acc.size[i];
      const h0 = 0.05 + (sz > 1 ? 0.12 * Math.log2(sz + 1) : 0);
      let h = K.lerp(h0, 0.14, u);
      let col = K.mix(cols[i], own[i], u);
      if (i === 0) { h += lift * 0.9; col = K.mix(col, COL.blue, lift); }
      else if (lift > 0) col = K.mix(col, COL.flat, lift * 0.35);
      F.T.set(i, h, col);
    }
    F.T.commit();
    salt.position.set(p0.x - 0.27, p0.y, 0.2 + lift * 0.85);
    salt.visible = lift > 0.01; salt.scale.setScalar(Math.max(lift, 0.01));
    const tx = K.lerp(0, p0.x - 0.1, K.prog(t, c.beside - 0.4, 1.6, K.ease.inOut));
    const ty = K.lerp(0, p0.y, K.prog(t, c.beside - 0.4, 1.6, K.ease.inOut));
    const back = K.prog(t, c.thousand - 1.0, 1.6, K.ease.inOut);
    orbit(K, cam, t, D, { dist: K.lerp(K.lerp(12.5, 6.0, K.prog(t, c.beside - 0.4, 1.6, K.ease.inOut)), 12.5, back),
      tx: K.lerp(tx, 0, back), ty: K.lerp(ty, 0, back), spin0: 8, spin1: -10, tilt0: 40, tilt1: 34, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
