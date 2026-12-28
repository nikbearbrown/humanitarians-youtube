// B01 · the team: four stations joined by a gold thread: song, visuals, edit, lyrics.
import { base, GOLD, WHITE, LAV } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const sp = P ? 2.2 : 2.4;
  const pos = [[-1.5 * sp, -0.5, 0], [-0.5 * sp, 0.6, -0.8], [0.5 * sp, -0.4, -0.4], [1.5 * sp, 0.5, 0.3]];
  const cols = [GOLD, LAV, WHITE, GOLD];
  const nodes = pos.map((p, i) => { const m = K.rimSphere(0.42, cols[i], cols[i]); m.position.set(...p); const g = K.glow(cols[i], 2.2, 0); g.position.copy(m.position); scene.add(m, g); return { m, g }; });
  const pts = [];
  for (let i = 0; i < 3; i++) for (let k = 0; k <= 20; k++) { const a = new THREE.Vector3(...pos[i]), b = new THREE.Vector3(...pos[i + 1]); const v = a.clone().lerp(b, k / 20); v.y += Math.sin(Math.PI * k / 20) * 0.5; pts.push(v); }
  const thread = K.tubeN(pts, 0.035, GOLD, 0.9); scene.add(thread);
  const at = [c.suno, c.three, c.editor, c.words];
  return function renderAt(t) {
    nodes.forEach((n, i) => { const o = K.prog(t, at[i] - 0.4, 0.8, K.ease.back); n.m.scale.setScalar(Math.max(0.001, o)); K.fade(n.m, Math.min(1, o)); n.g.material.opacity = 0.55 * Math.min(1, o) + 0.5 * Math.exp(-Math.pow((t - at[i]) / 0.5, 2)); });
    const draw = (t < at[0] ? 0 : t < at[3] ? (() => { let k = 0; for (let i = 0; i < 3; i++) k += K.clamp((t - at[i]) / (at[i + 1] - at[i])); return k / 3; })() : 1);
    K.drawTube(thread, draw);
    const u = t / D;
    cam.position.set(-0.8 + 1.6 * u, 1.2, (P ? 11.8 : 10.6) - 1.0 * u); cam.lookAt(0, 0, -0.2);
    nodes.forEach((n, i) => K.pin("n" + i, n.m.position.clone().add(new THREE.Vector3(0, 0.95, 0)), cam, env, K.prog(t, at[i] - 0.2, 0.6)));
    dust(t); r.render(scene, cam);
  };
}
