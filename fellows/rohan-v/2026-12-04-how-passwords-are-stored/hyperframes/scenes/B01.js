// B01 · fingerprint: the password (a peach spark) drops into the hash ring and comes out as 256 bits, a 16 × 16 field
// (results.json avalanche.a, SHA-256 of maple2019). Logging in: the typed password is hashed again and the field pulses
// mint on a match. On "change", maple2018 goes in: its 256 bits (avalanche.b) replace the old ones and the 127 that
// differ rise and turn violet.
import { COL, stage, orbit } from "./_pw.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 42 });
  const c = env.cue, D = env.D, A = env.data.a, B = env.data.b;
  const T = K.tiles(scene, 16, 0.3, 0.05, { rough: 0.4 });
  const GX = 1.0;
  T.mesh.position.x = GX;
  const ring = K.ring(0.85, COL.blue, 0.85, 0.05); ring.position.set(-3.1, 0, 0.6); scene.add(ring);
  const ring2 = K.ring(0.6, COL.blue, 0.4, 0.03); ring2.position.set(-3.1, 0, 0.6); scene.add(ring2);
  const orb = K.glow(COL.peach, 0.9, 0); scene.add(orb);
  const halo = K.glow(COL.blue, 3.2, 0); halo.position.set(-3.1, 0, 0.6); scene.add(halo);
  // three drops: the first hash, the login, the one-letter change
  const drops = [[c.finger - 0.3, c.hash, COL.peach], [c.login, c.login + 1.1, COL.peach], [c.change - 0.2, c.change + 0.9, COL.violet]];
  const order = Array.from({ length: 256 }, (_, i) => i).sort((i, j) => ((i % 16) + Math.floor(i / 16)) - ((j % 16) + Math.floor(j / 16)));
  const rankOf = new Int16Array(256); order.forEach((i, k) => { rankOf[i] = k; });
  return function renderAt(t) {
    // the falling spark
    let o = 0;
    drops.forEach(([a, b, col]) => {
      if (t >= a - 0.1 && t <= b + 0.2) {
        const u = K.clamp((t - a) / (b - a));
        orb.position.set(-3.1 - 2.2 * (1 - u), 0, 0.6 + 2.6 * (1 - u) * (1 - u));
        orb.material.color.setHex(col); o = Math.sin(Math.PI * Math.min(u * 1.2, 1)) * 0.95 + (u < 0.1 ? 0.3 : 0);
      }
    });
    orb.material.opacity = K.clamp(o);
    const spin = t * 0.9;
    ring.rotation.z = spin; ring2.rotation.z = -spin * 1.4;
    const flash = Math.max(...drops.map(([, b]) => Math.exp(-Math.pow((t - b) / 0.35, 2))));
    halo.material.opacity = 0.15 + 0.6 * flash;
    // bits sweep out of the ring after the first hash; morph to B after the change
    const sweep = 256 * K.prog(t, c.hash, 1.4, (x) => x);
    const morph = 256 * K.prog(t, c.change + 0.9, 1.6, (x) => x);
    const match = Math.exp(-Math.pow((t - (c.compare + 0.2)) / 0.5, 2));
    for (let i = 0; i < 256; i++) {
      const k = rankOf[i];
      const shown = K.clamp(sweep - k, 0, 8) / 8;
      const m = K.clamp(morph - k, 0, 8) / 8;
      const bit = m > 0.5 ? B[i] : A[i];
      const diff = A[i] !== B[i];
      let col = bit ? COL.blue : COL.dim, h = bit ? 0.32 : 0.06, z = 0;
      if (m > 0 && diff) { col = bit ? COL.violet : 0x3a2a55; h = (bit ? 0.32 : 0.06) + 0.25 * Math.sin(Math.PI * m) + (m >= 1 ? 0.12 : 0); }
      if (match > 0.01 && m === 0) col = K.mix(col, COL.mint, match * 0.85).getHex();
      if (shown <= 0) { T.set(i, 0, COL.flat); continue; }
      z = 0;
      T.set(i, Math.max(0.02, h * K.ease.back(shown)), col, z, 1);
    }
    T.commit();
    orbit(K, cam, t, D, { dist: 12.0, tx: -0.4, spin0: -14, spin1: 10, tilt0: 36, tilt1: 28, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
