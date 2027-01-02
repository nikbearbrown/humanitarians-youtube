// B06 · rewriting: the same 100 marked texts four times over, one tile per text: as written, reworded, through French and back,
// retold from notes. Each block is filled by tiles flying over from the block before; green = the mark is still found.
import { base, cells, mixHex, GREEN, GREY, PAPER } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, B = env.data.blocks, M = B.length, g = new THREE.Group(); scene.add(g);
  const S = P ? 0.152 : 0.127, GX = P ? 1.78 : 1.46, N = M * 100, C = cells(K, g, N, S * 0.84, S * 0.84, 0.09), F = cells(K, g, N, S * 0.84, S * 0.84, 0.02), R = K.rng(9), j = Array.from({ length: N }, () => R());
  const X = (k) => (k - (M - 1) / 2) * GX, pos = (q, k) => [X(k) + (q % 10 - 4.5) * S, (4.5 - Math.floor(q / 10)) * S];
  const at = [0.3, c.reword - 0.5, c.french - 0.5, c.notes - 0.5], land = [1.0, c.reworded, c.back, c.result];
  return function renderAt(t) {
    const u = t / D;
    C.set((i) => { const k = Math.floor(i / 100), q = i % 100, sp = Math.min(1.2, Math.max(0.5, land[k] - at[k] - 0.7)), f = K.prog(t, at[k] + sp * (k ? q / 100 : j[i]), 0.75, K.ease.inOut), [x1, y1] = pos(q, k), [x0, y0] = pos(q, Math.max(0, k - 1)), n = Math.sin(Math.PI * f), rv = K.prog(t, land[k] + 0.25 * j[i], 0.5);
      return { x: K.lerp(x0, x1, f), y: K.lerp(y0, y1, f) + 0.25 * n * (j[i] - 0.5), z: k ? (0.35 + 0.7 * j[i]) * n : 0.6 * (1 - f), ry: k ? Math.PI * f : 0, s: k ? (f > 0 ? 1 : 0) : f, c: mixHex(PAPER, B[k][q] ? GREEN : GREY, rv) }; });
    F.set((i) => { const k = Math.floor(i / 100), [x, y] = pos(i % 100, k); return { x, y, z: -0.06, s: K.prog(t, 0.2 + 0.15 * k, 0.6), c: 0x2a2620 }; });
    g.rotation.y = -0.2 + 0.34 * u; g.rotation.x = -0.05;
    cam.position.set(0, 0.15, (P ? 9.0 : 9.2) - 0.45 * u); cam.lookAt(0, 0, 0); g.updateMatrixWorld(true);
    B.forEach((_, k) => K.pin("p-" + k, new THREE.Vector3(X(k), 5 * S + (P ? 0.34 : 0.26), 0).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, P ? land[k] : Math.max(0.3, at[k]), 0.5)));
    dust(t); r.render(scene, cam);
  };
}
