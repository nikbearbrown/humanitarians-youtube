// B05 · run it again: the chance that all of k tries work (mint, falling) and that at least one does (gold, rising), measured from
// the 40 tries of each job (evals.py, all_of_k and any_of_k). Bars stand on a floor marked 1..10 tries.
import { base, box, MINT, GOLD, SOFT, WHITE } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, A = env.data.all, B = env.data.any, n = A.length;
  const g = new THREE.Group(); scene.add(g);
  const SX = P ? 0.62 : 0.52, H = P ? 2.5 : 3.0, Y0 = -H / 2 - 0.05, X = (k) => (k - (n - 1) / 2) * SX;
  const flo = box(K, n * SX + 0.3, 0.03, 1.5, 0x22403a, 0.8, 0.1); flo.position.y = Y0 - 0.02; g.add(flo);
  [25, 50, 75, 100].forEach((p) => { const s = K.slab(n * SX + 0.2, 0.012, SOFT, 0.28); s.position.set(0, Y0 + H * p / 100, -0.45); g.add(s); });
  const bar = (v, k, z, col) => { const b = box(K, SX * 0.62, 1, 0.3, col, 0.95, 0.35); b.geometry.translate(0, 0.5, 0); b.position.set(X(k), Y0, z); g.add(b); return { b, v, k }; };
  const bb = B.map((v, k) => bar(v, k, -0.3, GOLD)), aa = A.map((v, k) => bar(v, k, 0.3, MINT));
  return function renderAt(t) {
    const u = t / D, one = K.prog(t, 0.4, 0.8), t1 = c.every - 0.3, t2 = c.once - 0.3;
    aa.forEach(({ b, v, k }) => { const p = k ? K.prog(t, t1 + 0.12 * k, 0.7, K.ease.back) : one; b.scale.y = Math.max(1e-3, H * v / 100 * p); b.visible = p > 0; });
    bb.forEach(({ b, v, k }) => { const p = K.prog(t, t2 + 0.1 * k, 0.7, K.ease.back); b.scale.y = Math.max(1e-3, H * v / 100 * p); b.visible = p > 0; b.material.opacity = 0.55; });
    g.rotation.y = -0.42 + 0.34 * u; g.rotation.x = 0.12;
    cam.position.set(0, 0.35, (P ? 9.2 : 9.9) - 0.4 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-k1", new THREE.Vector3(X(0), Y0 - (P ? 0.32 : 0.3), 0.6).applyMatrix4(g.matrixWorld), cam, env, one); K.pin("p-kn", new THREE.Vector3(X(n - 1), Y0 - (P ? 0.32 : 0.3), 0.6).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, t1 + 0.8, 0.6));
    dust(t); r.render(scene, cam);
  };
}
