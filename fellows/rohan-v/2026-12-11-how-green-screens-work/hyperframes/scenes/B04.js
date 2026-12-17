// B04 · spill: the composite with green edges, then with green suppressed; close on the shirt's edge.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const sp = pane(K, scene, "gs-composite-spill", 4, 0xd7f25a), ds = pane(K, scene, "gs-composite-despill", 4, 0xffffff);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 1.0), fix = K.prog(t, c.zero - 0.9, 0.9, K.ease.inOut);
    sp.set(a0 * (1 - fix)); ds.g.position.z = 0.005; ds.set(fix);
    const push = K.prog(t, c.tint - 0.3, 1.5, K.ease.inOut);
    sp.g.updateMatrixWorld(); const e = sp.at(0.27, 0.82);
    const u = t / D;
    cam.position.set(e.x * 0.85 * push, 0.4 * (1 - push) + e.y * 0.8 * push, (P ? 10.8 : 9.6) - 6.6 * push - 0.4 * u);
    cam.lookAt(e.x * push, e.y * push, 0);
    K.pin("p-sp", sp.top(), cam, env, a0 * (1 - push) * (1 - fix));
    K.pin("p-ds", ds.top(), cam, env, fix * (1 - push));
    dust(t); r.render(scene, cam);
  };
}
