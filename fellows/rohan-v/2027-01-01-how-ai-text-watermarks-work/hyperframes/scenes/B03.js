// B03 · counting greens: one marked text and one ordinary text, a tile per word piece, in reading order; the checker's colours
// come on, then each text is sorted into one column: green below, red above, so the share is the height (real pieces).
import { base, cells, mixHex, PAPER, GREEN, ROSE } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, X = env.data.texts, g = new THREE.Group(); scene.add(g);
  const PER = P ? 15 : 13, S = P ? 0.18 : 0.172, CX = P ? [-1.6, 1.6] : [-1.3, 1.3], off = [0, X[0].length], flat = X.flat(), N = flat.length, C = cells(K, g, N, S * 0.84, S * 0.84, 0.09), R = K.rng(8), j = flat.map(() => R());
  const rows = X.map((x) => Math.ceil(x.length / PER)), Hm = Math.max(...rows) * S;
  const from = flat.map((_, n) => { const k = n < off[1] ? 0 : 1, i = n - off[k]; return [CX[k] + (i % PER - (PER - 1) / 2) * S, Hm / 2 - (Math.floor(i / PER) + 0.5) * S]; });
  const order = X.map((x) => [...x.keys()].sort((a, b) => x[b] - x[a] || a - b)), rank = X.map((x, k) => { const q = []; order[k].forEach((i, p) => { q[i] = p; }); return q; });
  const to = flat.map((_, n) => { const k = n < off[1] ? 0 : 1, i = n - off[k], p = rank[k][i]; return [CX[k] + (p % PER - (PER - 1) / 2) * S, -Hm / 2 + (Math.floor(p / PER) + 0.5) * S]; });
  const mid = K.slab((CX[1] - CX[0]) + PER * S + 0.5, 0.025, 0xf4efe4, 0.8); g.add(mid);
  return function renderAt(t) {
    const u = t / D, t0 = c.counts - 0.3, sp = Math.max(1.4, c.half - t0), so = (k) => c.half - 0.5 + k * 0.1;
    C.set((n) => { const k = n < off[1] ? 0 : 1, i = n - off[k], a = K.prog(t, 0.2 + 0.9 * j[n], 0.4), col = K.prog(t, t0 + sp * 0.8 * (i / X[k].length), 0.35), m = K.prog(t, so(k) + 0.5 * j[n], 0.9, K.ease.inOut);
      return { x: K.lerp(from[n][0], to[n][0], m), y: K.lerp(from[n][1], to[n][1], m), z: 0.5 * (1 - a) + 0.5 * Math.sin(Math.PI * m) * (0.4 + j[n]) + 0.1 * Math.sin(Math.PI * col), s: a, c: mixHex(PAPER, X[k][i] ? GREEN : ROSE, col) }; });
    const ml = K.prog(t, c.half + 0.4, 0.7); mid.material.opacity = 0.75 * ml; mid.scale.x = Math.max(0.001, ml); mid.position.set(0, 0, 0.1);
    g.rotation.y = -0.22 + 0.34 * u; g.rotation.x = -0.06;
    cam.position.set(0, 0.2, (P ? 9.2 : 9.7) - 0.45 * u); cam.lookAt(0, 0.1, 0); g.updateMatrixWorld(true);
    CX.forEach((x, k) => K.pin("p-" + k, new THREE.Vector3(x, Hm / 2 + 0.26, 0).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.4, 0.5)));
    dust(t); r.render(scene, cam);
  };
}
