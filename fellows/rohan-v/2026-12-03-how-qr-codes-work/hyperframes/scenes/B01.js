// B01 · parts: qr.py's level-M code (29 x 29) rises as tiles; on "corners" each part takes its colour in the order
// the HUD bars grow (corner squares, timing, alignment, format); on "stripes" a beam reads across a corner square.
import { COL, KCOL, stage, code, paint, orbit } from "./_qr.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 11 });
  const c = env.cue, D = env.D, g = env.data.code;
  const Q = code(K, scene, g);
  const half = ((g.n - 1) * Q.size) / 2;
  const tOf = { 1: 0, 2: 0, 3: 0.15, 4: 0.3, 5: 0.45, 6: 0.45 };
  const beam = K.slab(0.06, Q.size * 1.2, 0xffb547, 0); scene.add(beam);
  const beamG = K.glow(0xffb547, 1.0, 0); scene.add(beamG);
  return function renderAt(t) {
    paint(K, Q, g.M, (rr, cc, d, b) => {
      const dist = Math.hypot(rr - g.n / 2, cc - g.n / 2) / g.n;
      const rise = K.prog(t, 0.15 + dist * 1.4, 0.7, K.ease.back);
      const k = g.K[rr][cc];
      let color = new THREE.Color(b.color), h = b.h;
      if (k !== 7 && k !== 0) {
        const p = K.prog(t, c.corners + tOf[k], 0.6);
        color = K.mix(b.color, d ? KCOL[k] : 0x2a2418, p);
        if (d) h = b.h + 0.14 * p;
      }
      return { h: Math.max(h * rise, 1e-4), color };
    });
    // the 1:1:3:1:1 read across the top-left corner square (row 3, columns 0..6)
    const sp = K.prog(t, c.stripes + 0.2, 1.6, K.ease.inOut);
    const on = K.prog(t, c.stripes, 0.3) * (1 - K.prog(t, c.rare + 0.8, 0.6));
    const p0 = Q.T.pos(3, 0), p1 = Q.T.pos(3, 6);
    const bx = K.lerp(p0.x - Q.size / 2, p1.x + Q.size / 2, sp);
    beam.position.set(bx, p0.y, 0.4); beam.material.opacity = 0.85 * on;
    beamG.position.set(bx, p0.y, 0.45); beamG.material.opacity = 0.9 * on;
    // camera: the whole code, then a drift toward the top-left corner square for the stripes, then back
    const f = K.prog(t, c.stripes - 0.4, 1.4, K.ease.inOut) * (1 - K.prog(t, c.rare + 0.6, 1.2, K.ease.inOut));
    orbit(K, cam, t, D, { dist: K.lerp(13, 9.5, f), tx: K.lerp(0, -half * 0.55, f), ty: K.lerp(0, half * 0.45, f), portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
