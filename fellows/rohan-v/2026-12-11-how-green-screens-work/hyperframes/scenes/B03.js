// B03 · colour difference: the yes/no matte beside the colour-difference matte; the hair and the veil come back.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const hard = pane(K, scene, "gs-alpha-hard", 4, 0xff5a5f), dif = pane(K, scene, "gs-alpha-difference", 4, 0x3bd16f),
    shot = pane(K, scene, "gs-shot-green", 4, 0x3bd16f);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 0.9), a1 = K.prog(t, c.pure - 0.3, 1.1, K.ease.inOut);
    const sx = P ? 2.14 : 2.25;
    shot.g.position.set(0, 0, -0.02); shot.set(a0 * (1 - a1) * 0.9);
    hard.g.position.set(-sx * a1, 0, -0.4 * a1); hard.g.rotation.y = 0.2 * a1; hard.set(a1 * 0.55);
    dif.g.position.set(sx * a1, 0, 0.2 * a1); dif.g.rotation.y = -0.16 * a1; dif.set(a1);
    const veil = K.prog(t, c.veil - 0.4, 1.2, K.ease.inOut) * (1 - K.prog(t, c.hair - 0.6, 1.0, K.ease.inOut));
    const hair = K.prog(t, c.hair - 0.4, 1.3, K.ease.inOut);
    const u = t / D;
    dif.g.updateMatrixWorld(); const pv = dif.at(0.73, 0.55), ph = dif.at(0.5, 0.22);
    const look = pv.clone().multiplyScalar(veil).add(ph.clone().multiplyScalar(hair));
    const k = Math.min(1, veil + hair);
    cam.position.set(look.x * 0.8 * k + 0.2 * (1 - k), 0.4 + look.y * 0.7 * k, (P ? 11.5 : 9.9) - 4.6 * k - 0.6 * u);
    cam.lookAt(look.x * k, look.y * k, -0.1);
    K.pin("p-hard", hard.top(), cam, env, a1 * Math.max(0, 1 - 2.5 * k));
    K.pin("p-diff", dif.top(), cam, env, a1 * Math.max(0, 1 - 2.5 * k));
    dust(t); r.render(scene, cam);
  };
}
