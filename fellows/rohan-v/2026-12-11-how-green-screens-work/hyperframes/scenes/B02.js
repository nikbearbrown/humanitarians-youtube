// B02 · hard key: the shot turns into the yes/no matte (best threshold by sweep); the hair and the veil are gone.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const shot = pane(K, scene, "gs-shot-green", 4, 0x3bd16f), hard = pane(K, scene, "gs-alpha-hard", 4, 0xff5a5f),
    tru = pane(K, scene, "gs-alpha-true", 4, 0xffffff);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 1.0), sw = K.prog(t, c.yesno - 0.2, 0.9, K.ease.inOut), sp = K.prog(t, c.hair - 0.3, 1.2, K.ease.inOut);
    const sx = P ? 2.14 : 2.25;
    shot.g.position.set(0, 0, -0.01); shot.set(a0 * (1 - sw));
    hard.g.position.set(-sx * sp, 0, 0); hard.g.rotation.y = 0.18 * sp; hard.set(sw);
    tru.g.position.set(sx * sp, 0, -0.3 * sp); tru.g.rotation.y = -0.18 * sp; tru.set(sp);
    // push in on the hair at "hair", ease back out for the veil
    const push = K.prog(t, c.hair - 0.2, 1.4, K.ease.inOut) * (1 - K.prog(t, c.veil + 0.4, 1.4, K.ease.inOut));
    const u = t / D;
    cam.position.set(0.2 * (1 - push), 0.4 + 0.9 * push, (P ? 11.5 : 9.9) - 4.5 * push - 0.6 * u);
    cam.lookAt(0, 0.55 * push, -0.1);
    K.pin("p-hard", hard.top(), cam, env, sw * Math.max(0, 1 - 2.5 * push));
    K.pin("p-true", tru.top(), cam, env, sp * Math.max(0, 1 - 2.5 * push));
    dust(t); r.render(scene, cam);
  };
}
