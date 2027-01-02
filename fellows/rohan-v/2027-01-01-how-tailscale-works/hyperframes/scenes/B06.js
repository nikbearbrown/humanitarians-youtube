// B06 · no middle: ten devices first wired through one central computer, which fades; then all 45 direct links (90 keys to copy),
// with messages running straight between devices; two links light up for the two machines measured on my own network.
import { base, cells, box, AMBER, SKY, GOLD, GREEN, CORAL, PALE } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, N = env.data.n, g = new THREE.Group(); scene.add(g);
  const RX = P ? 2.9 : 2.25, RZ = P ? 1.9 : 1.75, pt = (i) => { const a = (i / N) * Math.PI * 2 + 0.16; return new THREE.Vector3(RX * Math.cos(a), 0.35 * Math.sin(a * 3) * 0.6, RZ * Math.sin(a)); }, V = Array.from({ length: N }, (_, i) => pt(i));
  const nodes = V.map((v, i) => { const q = new THREE.Group(), b = box(K, i ? 0.42 : 0.3, i ? 0.32 : 0.54, 0.12, i ? SKY : AMBER, 0.5), h = K.glow(i ? SKY : AMBER, 1.3, 0.4); q.add(b, h); q.position.copy(v); g.add(q); return q; });
  const hub = new THREE.Group(), hb = box(K, 0.7, 0.9, 0.7, CORAL, 0.45); hub.add(hb, K.glow(CORAL, 2.4, 0.4)); g.add(hub);
  const spoke = V.map((v) => { const m = K.tube([[0, 0, 0], [v.x / 2, v.y / 2, v.z / 2], [v.x, v.y, v.z]], 0.022, CORAL, 0.7); g.add(m); return m; });
  const pairs = []; for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) pairs.push([i, j]);
  const L = pairs.map(([i, j]) => { const m = K.tubeN([V[i], V[i].clone().add(V[j]).multiplyScalar(0.5), V[j]], 0.014, GOLD, 0.6, 40, 8); g.add(m); return m; });
  const own = [[0, 3], [0, 6]], O = own.map(([i, j]) => { const m = K.tubeN([V[i], V[i].clone().add(V[j]).multiplyScalar(0.5), V[j]], 0.05, GREEN, 1, 40, 10); g.add(m); return m; });
  const C = cells(K, g, 90, 0.085, 0.085, 0.085);
  return function renderAt(t) {
    const u = t / D, gone = K.prog(t, c.central + 0.3, 1.0, K.ease.inOut), t0 = c.ten, t1 = c.ninety + 0.4, ow = K.prog(t, c.own - 0.3, 0.7);
    nodes.forEach((q, i) => { q.scale.setScalar(K.prog(t, 0.1 + i * 0.05, 0.5, K.ease.back) + 1e-4); q.rotation.y = -g.rotation.y; });
    K.fade(hub, 1 - gone); hub.scale.setScalar(1 - 0.5 * gone); spoke.forEach((m) => { m.material.opacity = 0.7 * (1 - gone) * K.prog(t, 0.4, 0.6); m.visible = gone < 0.99; });
    L.forEach((m, k) => { K.drawTube(m, K.prog(t, t0 - 0.2 + (k / L.length) * (t1 - t0), 0.5, K.ease.inOut)); m.material.opacity = 0.55 - 0.38 * ow; });
    O.forEach((m, k) => { K.drawTube(m, K.prog(t, c.own - 0.1 + 0.4 * k, 0.7, K.ease.inOut)); });
    const run = K.prog(t, c.does - 0.2, 0.6);
    C.set((i) => { const two = ow > 0.5 && i % 2 === 0, [a, b] = two ? own[(i / 2) % 2] : pairs[Math.floor(i / 2)], f = (t * (two ? 0.55 : 0.32) + i * 0.137) % 1, d = i % 4 < 2 ? f : 1 - f, q = V[a].clone().lerp(V[b], d); return { x: q.x, y: q.y, z: q.z, s: run * (two ? 1.35 : 1 - 0.5 * ow), c: two ? GREEN : GOLD, rx: t, ry: t * 0.7 }; });
    g.rotation.y = -0.4 + 0.75 * u; g.rotation.x = 0.0;
    const z = (P ? 9.4 : 9.6) - 0.5 * u; cam.position.set(0, 4.3, z * 0.9); cam.lookAt(0, -0.1, 0); g.updateMatrixWorld(true);
    K.pin("p-hub", new THREE.Vector3(0, 1.0, 0).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.4, 0.5) * (1 - gone));
    dust(t); r.render(scene, cam);
  };
}
