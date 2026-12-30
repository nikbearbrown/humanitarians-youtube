// B01 · the job: the studio's week as the agent sees it. Four bookings drop in; one request moves the drums lesson; then the ten
// jobs multiply into 400 runs (one tile each).
import { base, cells, week, cell, mixHex, WHITE, GOLD, MINT, SOFT } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const W = week(K, g, P ? 1.12 : 0.96, P ? 0.4 : 0.44);
  const B = Object.entries(d.start).map(([n, s]) => ({ n, q: W.block(n, n === "drums" ? GOLD : WHITE), p: cell(W, s) })), to = cell(W, ["Friday", "15:00"]);
  const NT = d.tasks, NR = d.trials, N = NT * NR, h = new THREE.Group(); scene.add(h);
  const S = P ? 0.17 : 0.148, C = cells(K, h, N, S * 0.82, S * 0.82, 0.07, 0.08), SY = P ? 0.32 : 0.36;
  return function renderAt(t) {
    const u = t / D, out = K.prog(t, c.ten - 0.5, 0.8, K.ease.inOut), mv = K.prog(t, c.move - 0.1, 1.1, K.ease.inOut);
    B.forEach((b, i) => { const a = K.prog(t, 0.5 + 0.18 * i, 0.6), p = b.n === "drums" ? b.p.clone().lerp(to, mv) : b.p; b.q.position.set(p.x, p.y, 0.1 + 0.9 * (1 - a) + (b.n === "drums" ? 0.55 * Math.sin(Math.PI * mv) : 0)); K.fade(b.q, a * (1 - out)); });
    K.fade(W.back, (1 - out) * K.prog(t, 0.1, 0.7)); W.ln.forEach((s) => K.fade(s, (1 - out) * K.prog(t, 0.1, 0.7)));
    g.position.z = -1.5 * out; g.rotation.y = -0.3 + 0.35 * u; g.rotation.x = -0.12;
    C.set((i) => { const k = Math.floor(i / NR), j = i % NR, first = j === 0 ? K.prog(t, c.ten - 0.2 + 0.05 * k, 0.45, K.ease.back) : K.prog(t, c.forty - 0.3 + 0.022 * j + 0.02 * k, 0.4);
      return { x: (j - (NR - 1) / 2) * S, y: ((NT - 1) / 2 - k) * SY, z: 0.4 * (1 - first), s: first, c: j === 0 ? mixHex(GOLD, WHITE, K.prog(t, c.forty, 0.8)) : WHITE }; });
    h.rotation.y = -0.2 + 0.2 * u; h.rotation.x = -0.08;
    cam.position.set(0, 0.1, (P ? 8.8 : 9.6) - 0.4 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
