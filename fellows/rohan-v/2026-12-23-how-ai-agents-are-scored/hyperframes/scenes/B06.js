// B06 · enough runs: the same agent scored again and again with a small test and with a big one. Each block is one whole test's score,
// re-drawn from the measured rates (evals.py, score_marbles); 10-run tests scatter, 400-run tests agree.
import { base, cells, box, MINT, RED, SOFT, GOLD } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g);
  const WX = P ? 6.2 : 5.2, X = (v) => (v / 100 - 0.5) * WX, YT = P ? 0.22 : 0.3, YB = P ? -1.4 : -1.6, s = P ? 0.105 : 0.108;
  const rows = [[d.small, YT, GOLD], [d.big, YB, MINT]].map(([S, y, col]) => {
    const flo = box(K, WX + 0.3, 0.025, 0.5, 0x22403a, 0.9, 0.1); flo.position.set(0, y - 0.03, 0); g.add(flo);
    const seen = {}, bin = s / WX * 100, P0 = S.map((v) => { const b = Math.round(v / bin), k = seen[b] = (seen[b] ?? -1) + 1; return { x: X(b * bin), y: y + (k % 14 + 0.5) * s, z: Math.floor(k / 14) * s }; });
    return { P0, C: cells(K, g, S.length, s * 0.84, s * 0.84, s * 0.84, 0.12), col, y };
  });
  const tru = K.slab(0.02, P ? 3.3 : 3.7, 0xffffff, 0.5); tru.position.set(X(d.rate), (P ? 0.1 : 0.05), 0.2); g.add(tru);
  return function renderAt(t) {
    const u = t / D, T0 = [c.ten - 0.3, c.big - 0.3];
    rows.forEach((q, k) => { const n = q.P0.length; q.C.set((i) => { const a = K.prog(t, T0[k] + (i / n) * 1.7, 0.6, K.ease.inOut), p = q.P0[i]; return { x: p.x, y: p.y + 2.2 * (1 - a), z: p.z, s: a > 0 ? 1 : 0, c: q.col }; }); });
    tru.material.opacity = 0.55 * K.prog(t, 0.6, 0.8);
    g.rotation.y = -0.2 + 0.26 * u; g.rotation.x = 0.05;
    cam.position.set(0, 0.2, (P ? 9.2 : 9.7) - 0.4 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-s", new THREE.Vector3(-WX / 2 + 0.3, YT + 0.95, 0.2).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, T0[0], 0.6)); K.pin("p-b", new THREE.Vector3(-WX / 2 + 0.3, YB + 0.95, 0.2).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, T0[1], 0.6));
    dust(t); r.render(scene, cam);
  };
}
