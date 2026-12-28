// B01 · alpha: the shot, its true alpha and the composite (greenscreen.py's own images) fan out of one pane.
import { pane, base } from "./_gs.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const shot = pane(K, scene, "gs-shot-green", 4, 0x3bd16f), al = pane(K, scene, "gs-alpha-true", 4, 0xffffff),
    comp = pane(K, scene, "gs-composite-true", 4, 0xb9bdb5);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 1.0), a1 = K.prog(t, c.alpha - 0.3, 1.1, K.ease.inOut), a2 = K.prog(t, c.shows - 0.4, 1.1, K.ease.inOut);
    const sx = P ? 2.18 : 2.34;
    // the shot slides left and the alpha right; then the shot steps back and fades, the alpha takes its place on
    // the left and the composite comes in on the right, so no two panes (or labels) ever sit on top of each other
    shot.g.position.set(-sx * a1 - 1.6 * a2, 0.15 * a1, -0.6 * a1 - 1.2 * a2); shot.g.rotation.y = 0.28 * a1;
    al.g.position.set(sx * a1 * (1 - 2 * a2), -0.05, 0.4 * a1 * (1 - a2) - 0.6 * a2);
    al.g.rotation.y = -0.1 * a1 * (1 - a2) + 0.28 * a2;
    comp.g.position.set(sx + 1.4 * (1 - a2), -0.1, -0.6); comp.g.rotation.y = -0.28 * a2;
    const sOut = Math.min(1, a2 * 3);
    shot.set(a0 * (1 - sOut)); al.set(a1); comp.set(a2);
    const u = t / D;
    cam.position.set(0.3 - 0.6 * u, 0.5 + 0.2 * u, (P ? 11.4 : 10.1) - 1.0 * u); cam.lookAt(0, 0, -0.2);
    K.pin("p-shot", shot.top(), cam, env, a0 * (1 - sOut));
    K.pin("p-alpha", al.top(), cam, env, 0.95 * K.clamp((a1 - 0.6) / 0.4, 0, 1) * (a2 > 0.05 && a2 < 0.95 ? 0 : 1));
    K.pin("p-comp", comp.top(), cam, env, K.clamp((a2 - 0.6) / 0.4, 0, 1));
    dust(t); r.render(scene, cam);
  };
}
