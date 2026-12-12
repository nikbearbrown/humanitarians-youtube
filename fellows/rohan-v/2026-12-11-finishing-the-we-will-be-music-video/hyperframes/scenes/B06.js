// B06 · next: three languages of the song. Hindi (in the film) glows gold; Kannada and Tamil (done, in native review) violet.
import { base, GOLD, LAV } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const sp = P ? 3.0 : 2.6;
  const pos = [[-sp, 0.2, 0], [0, -0.1, -0.6], [sp, 0.2, 0]], cols = [GOLD, LAV, LAV];
  const orbs = pos.map((p, i) => { const m = K.rimSphere(0.55, cols[i], cols[i]); m.position.set(...p); const g = K.glow(cols[i], 2.6, 0); g.position.copy(m.position);
    const ringM = K.ring(0.85, cols[i], 0, 0.03); ringM.position.copy(m.position); scene.add(m, g, ringM); return { m, g, ringM }; });
  return function renderAt(t) {
    const at = [c.kannada - 0.6, c.kannada - 0.1, c.kannada + 0.3];
    const rev = K.prog(t, c.native - 0.3, 0.8);
    orbs.forEach((o, i) => {
      const on = K.prog(t, at[i], 0.8, K.ease.back);
      o.m.scale.setScalar(Math.max(0.001, on)); K.fade(o.m, Math.min(1, on));
      o.g.material.opacity = 0.5 * Math.min(1, on);
      o.ringM.material.opacity = i > 0 ? rev * (0.5 + 0.4 * Math.sin(t * 3 + i)) : 0;
      o.ringM.rotation.set(Math.PI / 2 + 0.3 * Math.sin(t + i), t * 0.6, 0);
      K.pin("lg" + i, o.m.position.clone().add(new THREE.Vector3(0, -1.05, 0)), cam, env, Math.min(1, on));
    });
    const u = t / D;
    cam.position.set(0.4 - 0.8 * u, 0.8, (P ? 9.0 : 9.4) - 0.6 * u); cam.lookAt(0, -0.2, -0.2);
    dust(t); r.render(scene, cam);
  };
}
