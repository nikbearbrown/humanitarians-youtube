// B06 · lighting: an unevenly lit screen and the key it gives (background left behind), then the evenly lit key.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const shot = pane(K, scene, "gs-shot-uneven", 4, 0xff5a5f), un = pane(K, scene, "gs-alpha-uneven", 4, 0xff5a5f),
    ev = pane(K, scene, "gs-alpha-difference", 4, 0xffffff);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 1.0), a1 = K.prog(t, c.third - 0.9, 1.0, K.ease.inOut), a2 = K.prog(t, c.half - 0.8, 1.0, K.ease.inOut);
    const sx = P ? 2.14 : 2.25;
    shot.g.position.set(0, 0, -0.02); shot.set(a0 * (1 - a1));
    un.g.position.set(-sx * a2, 0, -0.3 * a2); un.g.rotation.y = 0.18 * a2; un.set(a1);
    ev.g.position.set(sx * a2, 0, 0); ev.g.rotation.y = -0.18 * a2; ev.set(a2);
    const u = t / D;
    cam.position.set(0.3 - 0.5 * u, 0.4 + 0.2 * u, (P ? 11.4 : 9.9) - 0.8 * u); cam.lookAt(0, 0, 0);
    K.pin("p-un", un.top(), cam, env, a1);
    K.pin("p-ev", ev.top(), cam, env, a2);
    dust(t); r.render(scene, cam);
  };
}
