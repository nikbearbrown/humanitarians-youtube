// B05 · two fingers: whole-column and whole-row totals (sums of the two_fingers map) give two peaks each, so four possible
// spots; the full map has only the two real ones.
import { base, tilt, bar, wire, outline, signalMap, S, cx, ry, TEAL, VIOLET, AMBER, RED } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data, map = d.map;
  const T = tilt(K, scene, P); T.outer.scale.setScalar(0.84); T.outer.position.x = -0.3; outline(K, T.g).g.position.z = -0.02;
  const M = signalMap(K, T.g, map, 1.5);
  const colS = Array.from({ length: 15 }, (_, k) => Math.max(0, map.reduce((a, q) => a + q[k], 0))), rowS = map.map((q) => Math.max(0, q.reduce((a, b) => a + b, 0)));
  const cm = Math.max(...colS), rm = Math.max(...rowS), Y0 = -16 * S - 0.3, X0 = 7.5 * S + 0.3;
  const cb = colS.map((v, k) => { const b = bar(K, S * 0.7, S * 0.7, 1, VIOLET, 0.95, 0.7); b.geometry.translate(0, 0, 0.5); b.position.set(cx(k), Y0, 0); T.g.add(b); return { b, v: v / cm }; });
  const rb = rowS.map((v, k) => { const b = bar(K, S * 0.7, S * 0.7, 1, TEAL, 0.95, 0.7); b.geometry.translate(0, 0, 0.5); b.position.set(X0, ry(k), 0); T.g.add(b); return { b, v: v / rm }; });
  const cl = d.cp.map((k) => { const b = wire(K, S * 0.5, 32 * S + 0.3, VIOLET, 0); b.position.set(cx(k), -0.15, 0.12); T.g.add(b); return b; });
  const rl = d.rp.map((k) => { const b = wire(K, 15 * S + 0.3, S * 0.5, TEAL, 0); b.position.set(0.15, ry(k), 0.12); T.g.add(b); return b; });
  const spot = (row, k, col) => { const g = new THREE.Group(), q = new THREE.Mesh(new THREE.SphereGeometry(0.15, 32, 24), new THREE.MeshBasicMaterial({ color: col, transparent: true })); g.add(q, K.glow(col, 1.5, 0.6));
    g.position.set(cx(k), ry(row), 0.35); T.g.add(g); return g; };
  const real = d.real.map(([a, b]) => spot(a, b, AMBER)), gh = d.ghosts.map(([a, b]) => spot(a, b, RED));
  const op = (g, o, s) => { g.visible = o > 0.01; g.scale.setScalar(Math.max(0.001, s)); g.children.forEach((m, i) => { m.material.opacity = o * (i ? 0.55 : 1); }); };
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 0.8), tot = K.prog(t, c.whole - 0.2, 1.0, K.ease.inOut), two = K.prog(t, c.two - 0.1, 0.8), four = K.prog(t, c.four - 0.3, 0.6, K.ease.back),
      gg = K.prog(t, c.ghosts - 0.3, 0.5), rd = K.prog(t, c.read - 0.1, 1.0, K.ease.inOut);
    M.set((row, k) => a0 * map[row][k] * rd);
    cb.forEach((q) => { q.b.scale.z = 0.03 + 1.1 * q.v * two; q.b.material.opacity = 0.9 * tot * (1 - 0.8 * rd); });
    rb.forEach((q) => { q.b.scale.z = 0.03 + 1.1 * q.v * two; q.b.material.opacity = 0.9 * tot * (1 - 0.8 * rd); });
    [...cl, ...rl].forEach((b) => { b.material.opacity = 0.55 * K.prog(t, c.two + 0.3, 0.7) * (1 - rd); });
    real.forEach((g) => op(g, four * (1 - rd), four)); gh.forEach((g) => op(g, four * (1 - rd), four * (1 + 0.25 * gg * (0.5 + 0.5 * Math.sin(t * 7)))));
    // before "ghosts" all four look alike
    gh.forEach((g) => { g.children.forEach((m) => m.material.color.set(gg > 0.5 ? RED : AMBER)); });
    const pz = 1 + 0.0 * t, u = t / D;
    cam.position.set(0.4 - 0.8 * u, 0.6, (P ? 11.2 : 11.9) - 0.8 * u); cam.lookAt(P ? -0.15 : -0.25, 0.05, 0);
    d.ghosts.forEach(([a, b], i) => K.pin("p-g" + i, T.w(cx(b), ry(a), 0.35), cam, env, gg * (1 - rd) * pz, P && i === 1 ? env.W * 0.065 : 0, env.H * (P ? 0.085 : 0.072)));
    dust(t); r.render(scene, cam);
  };
}
