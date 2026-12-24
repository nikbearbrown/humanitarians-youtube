// B04 · by the result: one real run. Front: the table the agent left; behind it, outlined, the table I wanted. They slide together;
// the block that shouldn't be there turns red.
import { base, week, cell, MINT, RED, WHITE, GOLD } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const cw = P ? 0.98 : 0.84, ch = P ? 0.36 : 0.4, W = week(K, g, cw, ch), V = week(K, g, cw, ch, MINT);
  const L = Object.entries(d.left).map(([n, s]) => ({ q: W.block(n, WHITE), p: cell(W, s), bad: !d.want[n] || d.want[n].join() !== s.join() }));
  const Q = Object.entries(d.want).map(([n, s]) => { const e = K.frameRect(cw * 0.92, ch * 0.86, 0.03, MINT, 1); V.g.add(e); return { e, p: cell(V, s) }; });
  const col = new THREE.Color();
  return function renderAt(t) {
    const u = t / D, a = K.prog(t, 0.2, 0.8), b = K.prog(t, c.wanted - 0.5, 0.8), m = K.prog(t, c.compare - 0.2, 1.3, K.ease.inOut), sp = (P ? 1.8 : 1.62) * (1 - m) * K.prog(t, c.wanted - 0.9, 0.9, K.ease.inOut), bad = K.prog(t, c.compare + 0.9, 0.6);
    W.g.position.set(-sp, 0.32 * (sp / 1.5), 0); V.g.position.set(sp, -0.32 * (sp / 1.5), 0.32 + 0.1 * Math.sin(t)); const sc = 1 - 0.28 * Math.min(1, sp); W.g.scale.setScalar(sc); V.g.scale.setScalar(sc);
    L.forEach((k, i) => { const q = K.prog(t, 0.4 + 0.12 * i, 0.5); k.q.position.set(k.p.x, k.p.y, 0.08 + 0.7 * (1 - q) + (k.bad ? 0.12 * bad : 0)); K.fade(k.q, q); if (k.bad) { col.set(WHITE).lerp(new THREE.Color(RED), bad); k.q.userData.b.material.color.copy(col); k.q.userData.b.material.emissive.copy(col); k.q.userData.b.material.emissiveIntensity = 0.3 + 0.35 * bad * (0.6 + 0.4 * Math.sin(t * 5)); } });
    Q.forEach((k) => { k.e.position.set(k.p.x, k.p.y, 0.12); k.e.children.forEach((s) => { s.material.opacity = 0.95 * b; }); });
    [W.back, ...W.ln].forEach((s) => K.fade(s, a)); [...V.ln].forEach((s) => K.fade(s, b * (1 - 0.6 * m))); K.fade(V.back, 0.55 * b * (1 - m));
    g.rotation.y = -0.24 + 0.34 * u; g.rotation.x = -0.08;
    cam.position.set(0, 0.1, (P ? 8.9 : 9.8) - 0.3 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true); W.g.updateMatrixWorld(true); V.g.updateMatrixWorld(true);
    const y = W.H / 2 + (P ? 0.42 : 0.36), solo = 1 - m;
    K.pin("p-left", new THREE.Vector3(0, y, 0).applyMatrix4(W.g.matrixWorld), cam, env, a * solo * K.prog(t, c.final - 0.3, 0.6)); K.pin("p-want", new THREE.Vector3(0, -y, 0).applyMatrix4(V.g.matrixWorld), cam, env, b * solo);
    dust(t); r.render(scene, cam);
  };
}
