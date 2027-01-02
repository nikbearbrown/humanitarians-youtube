// B05 · swapping words: one real marked text, a tile per piece as wide as the piece. Tiles are swapped for others (gold flash)
// and come back with a fair coin's colour, so green drains toward half.
import { base, cells, textLines, mixHex, GREEN, ROSE, GOLD } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, { pieces, green } = env.data, g = new THREE.Group(); scene.add(g);
  const W = P ? 6.3 : 5.0, T = textLines(pieces, W, 1, P ? 0.062 : 0.064, 0.035), rows = T[0].R, H = Math.min(0.3, 3.5 / rows), N = T.length, C = cells(K, g, N, 1, H * 0.72, 0.07), R = K.rng(17), ord = T.map(() => R()), coin = T.map(() => R() < 0.5), dir = T.map(() => R() - 0.5);
  return function renderAt(t) {
    const u = t / D, share = 0.1 * K.prog(t, c.ten - 0.3, 0.9, (x) => x) + 0.2 * K.prog(t, c.thirty - 0.3, 1.0, (x) => x) + 0.2 * K.prog(t, c.half - 0.3, 1.0, (x) => x);
    // when tile i is swapped: invert share(t) for its order number
    const at = (o) => o < 0.1 ? c.ten - 0.3 + 9 * o : o < 0.3 ? c.thirty - 0.3 + (o - 0.1) * 5 : o < 0.5 ? c.half - 0.3 + (o - 0.3) * 5 : 1e9;
    C.set((i) => { const q = T[i], a = K.prog(t, 0.15 + 0.7 * (i / N), 0.35), f = K.clamp((t - at(ord[i])) / 0.7), b = Math.sin(Math.PI * f), base0 = green[i] ? GREEN : ROSE, c1 = coin[i] ? GREEN : ROSE;
      return { x: q.x, y: q.y * H, z: 0.4 * (1 - a) + 0.9 * b, rx: Math.PI * 2 * f, rz: dir[i] * b, s: a, sx: q.w, sy: 1, sz: 1, c: f <= 0 ? base0 : f < 0.5 ? mixHex(base0, GOLD, f * 2) : mixHex(GOLD, c1, f * 2 - 1) }; });
    g.rotation.y = 0.2 - 0.34 * u; g.rotation.x = -0.05;
    cam.position.set(0, 0.1, (P ? 9.1 : 9.7) - 0.45 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
