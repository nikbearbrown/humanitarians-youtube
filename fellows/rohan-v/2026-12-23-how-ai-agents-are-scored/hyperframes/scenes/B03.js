// B03 · by its word: all 400 runs. Gold = the agent said it was finished. Then the tiles whose table was wrong turn red
// (evals.py, grid: result, steps, said).
import { base, cells, mixHex, RED, GOLD, GREY } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, G = env.data.grid.flat(), N = G.length, COL = P ? 25 : 20, ROW = N / COL;
  const S = P ? 0.232 : 0.182, SX = P ? 0.232 : 0.262, g = new THREE.Group(); scene.add(g);
  const T = cells(K, g, N, SX * 0.84, (P ? S * 0.74 : S * 0.82), 0.1, 0.08), R = K.rng(4), o = G.map(() => R());
  const SY = P ? S * 0.88 : S;
  return function renderAt(t) {
    const u = t / D, sd = c.said - 0.3, sp = Math.max(0.8, c.count + 0.3 - sd), wr = c.wrong - 0.4;
    T.set((i) => { const [ok, , said] = G[i], x = i % COL, y = Math.floor(i / COL), a = K.prog(t, 0.2 + 0.0022 * i, 0.4), v = said ? K.prog(t, sd + o[i] * sp * 0.7, 0.45, K.ease.back) : 0, w = said && !ok ? K.prog(t, wr + o[i] * 0.9, 0.5) : 0;
      return { x: (x - (COL - 1) / 2) * SX, y: ((ROW - 1) / 2 - y) * SY, z: 0.6 * (1 - a) + 0.12 * v + 0.26 * w, rx: Math.PI * w, s: a, c: mixHex(mixHex(GREY, GOLD, v), RED, w) }; });
    g.rotation.y = 0.32 - 0.38 * u; g.rotation.x = -0.14;
    cam.position.set(0, 0.1, (P ? 8.9 : 9.4) - 0.4 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
