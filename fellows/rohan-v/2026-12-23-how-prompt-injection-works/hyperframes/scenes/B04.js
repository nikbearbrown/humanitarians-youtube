// B04 · mark it: the same 200 emails twice. A mint frame goes round the email (the marking), and the wall is re-run: most red
// tiles go dark, some stay (injection.py, grid_plain -> grid_marked).
import { base, cells, runWall, mixHex, RED, GREY, MINT } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, a = env.data.a.flat(), b = env.data.b.flat(), W = runWall(P);
  const g = new THREE.Group(); scene.add(g);
  const C = cells(K, g, 200, W.S * 0.84, W.S * 0.84, 0.1, 0.08);
  const fr = K.frameRect(W.W + 0.36, W.H + 0.34, 0.045, MINT, 1); g.add(fr); fr.position.z = 0.1;
  return function renderAt(t) {
    const u = t / D, m = K.prog(t, c.mark - 0.3, 0.9, K.ease.inOut), t0 = c.helped - 0.2, span = Math.max(0.8, c.to + 0.3 - t0), one = K.prog(t, c.one - 0.2, 0.7), scan = K.clamp((t - t0) / span);
    C.set((i) => { const p = W.place(i), k = (p.x + W.W / 2) / W.W, f = K.prog(t, t0 + k * span * 0.8, 0.5, K.ease.inOut), v = K.lerp(a[i], b[i], f), s = K.prog(t, 0.15 + 0.004 * i, 0.4);
      const beat = b[i] ? one * 0.1 * (1 + Math.sin(t * 4.5)) : 0;
      return { x: p.x, y: p.y, z: 0.5 * (1 - s) + 0.26 * v + beat, rx: Math.PI * f, s, c: mixHex(GREY, RED, v) }; });
    fr.children.forEach((q) => { q.material.opacity = 0.95 * m; }); fr.scale.setScalar(1.25 - 0.25 * m);
    g.rotation.y = 0.26 - 0.38 * u; g.rotation.x = -0.12;
    cam.position.set(0, 0.1, (P ? 9.0 : 10.0) - 0.4 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
