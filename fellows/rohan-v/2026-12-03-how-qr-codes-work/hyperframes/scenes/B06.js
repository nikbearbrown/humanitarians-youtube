// B06 · origin: the level-M code floats and turns; a scan beam sweeps it; on "link" its data tiles ripple outward
// and a thin line rises from the code to a glowing point above it (a QR code is a link in disguise).
import { COL, KCOL, stage, code, paint } from "./_qr.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 16 });
  const c = env.cue, D = env.D, g = env.data.code;
  const Q = code(K, scene, g);
  const grp = new THREE.Group(); scene.add(grp); scene.remove(Q.T.mesh); grp.add(Q.T.mesh);
  const beam = K.slab(6.6, 0.06, 0x4fd1ff, 0); grp.add(beam);
  const beamG = K.slab(6.6, 0.5, 0x4fd1ff, 0); grp.add(beamG);
  const dot = K.source(0xff6fa8, 0.16, true); scene.add(dot);
  const ln = K.slab(0.04, 1, 0xff6fa8, 0); scene.add(ln);
  return function renderAt(t) {
    const rip = K.prog(t, c.link - 0.2, 2.4, (x) => x);
    paint(K, Q, g.M, (rr, cc, d, b) => {
      const kd = g.K[rr][cc];
      const dist = Math.hypot(rr - g.n / 2, cc - g.n / 2) / (g.n / 2);
      const wave = rip > 0 && rip < 1 ? Math.max(0, 1 - Math.abs(dist - rip * 1.6) * 5) : 0;
      return { h: b.h + (d ? 0.22 * wave : 0),
        color: d ? (kd === 7 ? K.mix(COL.ink, 0xff6fa8, wave) : K.mix(COL.ink, KCOL[kd] || COL.ink, 0.35)) : b.color };
    });
    const sweep = (((t - 0.6) / 3.2) % 1 + 1) % 1;
    beam.position.set(0, 3.1 - 6.2 * sweep, 0.35); beamG.position.copy(beam.position);
    const bo = (t > 0.6 ? Math.sin(Math.PI * sweep) : 0) * (1 - K.prog(t, c.link, 0.5));
    beam.material.opacity = 0.8 * bo; beamG.material.opacity = 0.16 * bo;
    grp.rotation.set(-K.deg(58), 0, K.deg(-16 + 10 * Math.sin(t * 0.22)));
    const up = K.prog(t, c.link, 0.9, K.ease.out);
    dot.position.set(0, 2.2 + 1.0 * up, 1.6 * up); dot.visible = up > 0.01;
    ln.scale.set(1, Math.max(up * 2.6, 1e-3), 1); ln.position.set(0, 0.9 + 1.3 * up, 0.8 * up); ln.rotation.x = -0.5;
    ln.material.opacity = 0.5 * up;
    cam.up.set(0, 1, 0);
    const cr = env.portrait ? 12.4 : 11.6, a = K.deg(-10 + 16 * K.prog(t, 0, D, K.ease.inOut));
    cam.position.set(Math.sin(a) * cr, 1.2, Math.cos(a) * cr);
    cam.lookAt(0, 0.4, 0);
    dust(t);
    r.render(scene, cam);
  };
}
