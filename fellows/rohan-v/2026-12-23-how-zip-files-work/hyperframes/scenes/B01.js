// B01 · repeats: the test song writes itself out, one block per letter; the three identical choruses light up in turn.
import { base, wall, mixHex, CREAM, ORANGE, GREY } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const W = wall(K, g, d, P), N = d.text.length;
  return function renderAt(t) {
    const wr = K.clamp((t - 0.3) / Math.max(1, c.chars + 0.6 - 0.3)) * (N + 40);
    g.position.x = P ? -1.15 : -0.75;
    const h = [0, 1, 2].map((k) => K.prog(t, c.chorus - 0.1 + k * Math.max(0.35, (c.three + 0.2 - c.chorus) / 3), 0.5));
    const dimv = K.prog(t, c.three, 0.8) * (1 - K.prog(t, c.same - 0.3, 0.8)), rd = K.prog(t, c.read - 0.4, 0.7);
    W.set((q) => {
      const a = K.clamp((wr - q.i) / 30), on = q.ch >= 0 ? h[q.ch] : 0;
      const bump = q.ch >= 0 ? on * (0.16 + (q.ch > 0 ? 0.12 * rd : 0)) : 0;
      return { s: a, z: 0.6 * (1 - a) + bump, c: on > 0 ? mixHex(CREAM, ORANGE, on) : mixHex(CREAM, GREY, 0.65 * dimv) };
    });
    g.rotation.y = -0.2 + 0.22 * (t / D); g.rotation.x = -0.1;
    const u = t / D;
    cam.position.set(0, 0.1, (P ? 9.3 : 11.6) - 0.6 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    [0, 1, 2].forEach((k) => { const p = W.mid(k); p.x = W.W / 2 + (P ? 1.42 : 1.0); p.z = 0.1; K.pin("p-c" + k, p.applyMatrix4(g.matrixWorld), cam, env, h[k]); });
    dust(t); r.render(scene, cam);
  };
}
