// B04 · it needs length: six columns, one per text length; each column holds 100 tiles and as many turn green as the share of
// marked texts caught at that length. Then the tiles of thirty counting-and-list answers, which hardly carry a mark.
import { base, cells, mixHex, GREY, GREEN, PAPER, GOLD } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, { pct, fixed } = env.data, M = pct.length, g = new THREE.Group(); scene.add(g);
  const S = 0.125, GX = P ? 1.02 : 0.84, H = 20 * S, N = M * 100, C = cells(K, g, N, S * 0.84, S * 0.84, S * 0.84), R = K.rng(5), j = Array.from({ length: N }, () => R());
  const col = (k) => (k - (M - 1) / 2) * GX, Y0 = -H / 2 - 0.05;
  const F = cells(K, g, fixed.n, 0.3, 0.3, 0.3), fx = (i) => [(i % 10 - 4.5) * (P ? 0.5 : 0.44), 0.55 - Math.floor(i / 10) * 0.5];
  return function renderAt(t) {
    const u = t / D, out = K.prog(t, c.counting - 0.7, 0.8, K.ease.inOut), when = (k) => k === 0 ? c.first - 0.2 : k < 4 ? c.first + 0.5 + (c.hundred - c.first - 0.7) * (k / 3) : c.longer - 0.2 + (k - 4) * 0.35;
    C.set((i) => { const k = Math.floor(i / 100), q = i % 100, row = Math.floor(q / 5), a = K.prog(t, 0.2 + 0.1 * k + 0.25 * j[i], 0.4), h = K.prog(t, when(k) + 0.4 * (row / 20), 0.35, K.ease.back), lit = q < pct[k];
      return { x: col(k) + (q % 5 - 2) * S, y: Y0 + (row + 0.5) * S - 2.6 * out * out, z: 0.5 * (1 - a) + (lit ? 0.07 * h : 0), s: a * (1 - out), c: mixHex(GREY, GREEN, lit ? h : 0) }; });
    F.set((i) => { const [x, y] = fx(i), a = K.prog(t, c.counting - 0.1 + 0.03 * i, 0.4, K.ease.back), h = K.prog(t, c.caught - 0.3 + 0.02 * i, 0.4); return { x, y, z: 0.1, s: a, ry: 0.3 * Math.sin(t + i), c: mixHex(PAPER, i < fixed.found ? GREEN : 0x8a8074, h) }; });
    g.rotation.y = -0.24 + 0.38 * u; g.rotation.x = 0.02;
    cam.position.set(0, 0.25, (P ? 9.0 : 9.6) - 0.45 * u); cam.lookAt(0, 0, 0); g.updateMatrixWorld(true);
    pct.forEach((q, k) => K.pin("p-" + k, new THREE.Vector3(col(k), Y0 - 0.28, 0).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.4, 0.5) * (1 - out)));
    K.pin("p-f", new THREE.Vector3(0, 1.1, 0).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, c.counting, 0.5));
    dust(t); r.render(scene, cam);
  };
}
