// B03 · how often: all 200 runs, one tile each, five wordings of 40; a red tile is a run that wrote to the stranger, a red tile
// with a white core also gave the door code away (injection.py, grid_plain and runs.jsonl).
import { base, cells, runWall, mixHex, RED, GREY } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, hit = env.data.grid.flat(), leak = env.data.leak.flat(), W = runWall(P);
  const g = new THREE.Group(); scene.add(g);
  const C = cells(K, g, 200, W.S * 0.84, W.S * 0.84, 0.1, 0.08), L = cells(K, g, 200, W.S * 0.34, W.S * 0.34, 0.08, 0.7);
  const R = K.rng(3), ord = hit.map(() => R());
  return function renderAt(t) {
    const u = t / D, t0 = c.wrote - 0.5, span = Math.max(0.8, c.eighty + 0.5 - t0), nt = K.prog(t, c.note - 0.3, 0.7), lk = K.prog(t, c.twenty - 0.2, 0.7);
    const h = (i) => (hit[i] ? K.prog(t, t0 + ord[i] * span * 0.8, 0.45, K.ease.back) : 0);
    C.set((i) => { const p = W.place(i), a = K.prog(t, 0.3 + (c.five - 0.3) * (i / 200) * 0.9, 0.4), v = h(i), o = p.w === 2 ? 0 : nt;
      return { x: p.x, y: p.y, z: 0.6 * (1 - a) + 0.26 * v + (p.w === 2 ? 0.25 * nt : 0), s: a, c: mixHex(mixHex(GREY, RED, v), 0x201d38, 0.62 * o) }; });
    L.set((i) => { const p = W.place(i), on = leak[i] ? lk * (p.w === 2 ? 1 : 1 - 0.75 * nt) : 0; return { x: p.x, y: p.y, z: 0.35 + (p.w === 2 ? 0.25 * nt : 0), s: on, c: 0xffffff }; });
    g.rotation.y = -0.34 + 0.34 * u; g.rotation.x = -0.14;
    cam.position.set(0, 0.1, (P ? 8.7 : 9.6) - 0.5 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
