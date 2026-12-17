// B05 · logo: on the level-H code a blank square grows from the centre to qr.py's measured limit (13 x 13 modules:
// the largest that still decoded); a glowing plate stands in for the logo. On "four" the level-L code (25 x 25)
// slides in with its own limit, 4 x 4.
import { COL, KCOL, stage, code, paint, orbit } from "./_qr.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 15 });
  const c = env.cue, D = env.D, gH = env.data.code, gL = env.data.codeL;
  const QH = code(K, scene, gH, 0.19), QL = code(K, scene, gL, 0.19);
  const plate = (hex) => { const m = K.glowBox(1, 1, 0.06, hex, 0.55); scene.add(m); return m; };
  const pH = plate(0x5ce19a), pL = plate(0xff5a5a);
  const blank = (g, side) => (rr, cc, d, b) => {
    const m = (g.n - 1) / 2, inside = Math.abs(rr - m) < side / 2 && Math.abs(cc - m) < side / 2;
    const kd = g.K[rr][cc];
    if (inside) return { h: 0.015, color: 0x0d1117 };
    return { h: b.h, color: d && kd !== 7 ? K.mix(COL.ink, KCOL[kd] || COL.ink, 0.3) : b.color };
  };
  return function renderAt(t) {
    const sw = K.prog(t, c.four - 1.4, 0.8, K.ease.inOut);
    const sideH = env.data.side * K.prog(t, c.thirteen - 0.6, 1.0, K.ease.out);
    const sideL = env.data.sideL * K.prog(t, c.four - 0.5, 0.6, K.ease.out);
    paint(K, QH, gH.M, blank(gH, sideH));
    paint(K, QL, gL.M, blank(gL, sideL));
    QH.T.mesh.position.set(K.lerp(0, -10, sw), 0, 0); QH.T.mesh.visible = sw < 0.999;
    QL.T.mesh.position.set(K.lerp(10, 0, sw), 0, 0); QL.T.mesh.visible = sw > 0.001;
    const sH = Math.max(sideH * 0.19, 1e-3), sL = Math.max(sideL * 0.19, 1e-3);
    pH.scale.set(sH, sH, 1); pH.position.set(QH.T.mesh.position.x, 0, 0.05 + 0.25 * K.prog(t, c.thirteen, 0.6));
    pH.visible = sideH > 0.05 && sw < 0.999;
    pL.scale.set(sL, sL, 1); pL.position.set(QL.T.mesh.position.x, 0, 0.3); pL.visible = sideL > 0.05;
    orbit(K, cam, t, D, { dist: 12.8, spin0: 12, spin1: -14, tilt0: 34, tilt1: 26, portrait: env.portrait });
    dust(t);
    r.render(scene, cam);
  };
}
