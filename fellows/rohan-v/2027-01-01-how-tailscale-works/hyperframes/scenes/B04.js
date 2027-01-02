// B04 · random doors: one dot per door (65,535), 256 opened at random (blue), then real random knocks (coral) until one meets an
// open door (green). One run of the same search as tailscale_test.py, chosen because its first hit is the median one.
import { base, AMBER, SKY, GREEN, CORAL } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, { open, knocks, hit, ports } = env.data, g = new THREE.Group(); scene.add(g);
  const NX = P ? 340 : 292, NY = Math.ceil(ports / NX), W = P ? 7.0 : 5.5, S = W / NX, pos = (p) => [((p - 1) % NX - (NX - 1) / 2) * S, ((NY - 1) / 2 - Math.floor((p - 1) / NX)) * S];
  const cloud = (ids, size, color, op, tex) => { const a = new Float32Array(ids.length * 3); ids.forEach((p, i) => { const [x, y] = pos(p); a.set([x, y, 0], i * 3); }); const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(a, 3)); const m = new THREE.Points(geo, new THREE.PointsMaterial({ color, size, transparent: true, opacity: op, depthWrite: false, toneMapped: false, sizeAttenuation: true, ...(tex ? { map: K.glowTex(), blending: THREE.AdditiveBlending } : {}) })); g.add(m); return m; };
  const wall = cloud(Array.from({ length: ports }, (_, i) => i + 1), S * 2.3, 0x7fa6c4, 0.8);
  const A = cloud(open, 0.15, SKY, 1), Ag = cloud(open, 0.55, SKY, 0.6, true); A.position.z = Ag.position.z = 0.02;
  const Kn = cloud(knocks, 0.12, CORAL, 1); Kn.position.z = 0.04;
  const [hx, hy] = pos(knocks[hit]), win = K.glow(GREEN, 1.5, 0), ringG = K.ring(0.2, GREEN, 0, 0.018), door = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.11, 0.11), new THREE.MeshBasicMaterial({ color: GREEN, toneMapped: false }));
  for (const o of [win, ringG, door]) { o.position.set(hx, hy, 0.1); g.add(o); }
  const fly = Array.from({ length: 26 }, () => { const m = K.glow(AMBER, 0.26, 0.9); g.add(m); return m; });
  const t0 = c.knocks, t1 = c.about + 0.1, t2 = c.thousand + 0.6, n1 = hit + 1;
  const count = (t) => t < t0 ? 0 : t < t1 ? n1 * K.clamp((t - t0) / (t1 - t0)) : t < c.thousand - 0.3 ? n1 : n1 + (knocks.length - n1) * K.clamp((t - c.thousand + 0.3) / (t2 - c.thousand + 0.3));
  return function renderAt(t) {
    const u = t / D, n = Math.floor(count(t)), ap = K.prog(t, 0.2, 1.2), op = K.clamp((t - c.opens + 0.1) / 1.3);
    wall.material.opacity = 0.8 * ap * (1 - 0.55 * K.prog(t, c.opens, 0.8));
    A.geometry.setDrawRange(0, Math.floor(open.length * op)); Ag.geometry.setDrawRange(0, Math.floor(open.length * op)); Kn.geometry.setDrawRange(0, n);
    const w = K.prog(t, t1 - 0.05, 0.6, K.ease.back), q = (t - t1) % 1.6 / 1.6;
    win.material.opacity = t > t1 ? 0.95 : 0; door.scale.setScalar(Math.max(1e-4, w)); ringG.material.opacity = t > t1 ? 0.9 * (1 - q) : 0; ringG.scale.setScalar(1 + 3.2 * q);
    fly.forEach((m, k) => { const rate = t < t1 ? n1 / (t1 - t0) : 60, i = Math.floor(Math.max(0, t - t0) * 16) + k, a = t0 + i / 16 - 0.55, f = (t - a) / 0.55, id = knocks[Math.min(knocks.length - 1, Math.floor(Math.max(0, count(a + 0.55))))]; const [x, y] = pos(id); const live = t > t0 - 0.5 && f > 0 && f < 1 && a + 0.55 < t1; m.visible = live; if (live) m.position.set(K.lerp((i * 0.61 % 1 - 0.5) * 1.2, x, f), K.lerp(-1.6, y, f), K.lerp(3.2, 0.05, f)); });
    g.rotation.y = -0.34 + 0.42 * u; g.rotation.x = -0.1 + 0.05 * u;
    const z = (P ? 9.6 : 9.4) - 0.7 * u; cam.position.set(0, 0.1, z); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
