// B04 · between the wires: 7 x 7 crossings round the touch (one_finger map). The nearest crossing misses; the signal-weighted
// average of the 3 x 3 round the peak lands on the finger.
import { base, AMBER, RED, WHITE } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data, U = 0.78 / d.pitch;        // scene units per mm
  const g = new THREE.Group(); g.rotation.x = -0.72; scene.add(g);
  const pc = Math.round(d.near[0] / d.pitch + 7), pr = Math.round(d.near[1] / d.pitch + 15.5);
  const ox = d.near[0], oy = d.near[1], L = (x, y, z = 0) => new THREE.Vector3((x - ox) * U, (y - oy) * U, z);
  const geo = new THREE.BoxGeometry(0.66, 0.66, 1); geo.translate(0, 0, 0.5);
  const cells = [], lo = new THREE.Color(0x1b2a3c), hi = new THREE.Color(AMBER), co = new THREE.Color(), H = 1.0;
  for (let i = -3; i <= 3; i++) for (let j = -4; j <= 4; j++) {
    const row = pr + i, k = pc + j; if (row < 0 || row > 31 || k < 0 || k > 14) continue;
    const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ color: 0x1b2a3c, emissive: AMBER, emissiveIntensity: 0, roughness: 0.5, transparent: true, opacity: 0.92 }));
    m.position.set(j * 0.78, i * 0.78, 0); g.add(m); cells.push({ m, i, j, v: Math.max(0, d.map[row][k]), near: Math.abs(i) <= 1 && Math.abs(j) <= 1 });
  }
  const top = 1.5, F = L(d.at[0], d.at[1], top), N = L(d.near[0], d.near[1], top), A = L(d.cen[0], d.cen[1], top);
  const patch = K.ring(d.a * U, WHITE, 0.7, 0.018); patch.position.set(F.x, F.y, top - 0.02); g.add(patch);
  const mk = (p, col, s) => { const h = new THREE.Group(), b = new THREE.Mesh(new THREE.SphereGeometry(s, 32, 24), new THREE.MeshBasicMaterial({ color: col, transparent: true, depthTest: false }));
    b.renderOrder = 5; h.add(b, K.glow(col, s * 9, 0.5)); h.position.copy(p); g.add(h); return h; };
  const near = mk(N, RED, 0.085), avg = mk(A, AMBER, 0.1);
  const miss = K.tube([N, N.clone().lerp(F, 0.5), F].map((q) => [q.x, q.y, q.z]), 0.022, RED, 0.9); g.add(miss);
  const links = cells.filter((q) => q.near).map((q) => { const a = new THREE.Vector3(q.j * 0.78, q.i * 0.78, 0.05 + q.v * H), b = A.clone(), mid = a.clone().lerp(b, 0.5); mid.z += 0.12;
    const m = K.tubeN([a, mid, b], 0.008 + 0.034 * q.v, AMBER, 0.85, 80, 8); g.add(m); return m; });
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 0.9), cov = K.prog(t, c.covers - 0.5, 1.0, K.ease.inOut), av = K.prog(t, c.avg - 0.3, 1.1, K.ease.inOut), nr = K.prog(t, c.near - 0.2, 0.6), lk = 1 - 0.75 * K.prog(t, c.near - 0.4, 0.8);
    cells.forEach((q) => { const v = q.v * cov, s = K.prog(t, c.strong - 0.2, 0.7) * (q.near ? 1 : 0);
      q.m.scale.set(1, 1, 0.04 + v * H); q.m.material.color.copy(co.copy(lo).lerp(hi, Math.min(1, v * 1.05))); q.m.material.emissiveIntensity = 0.25 * v + 0.35 * v * s; q.m.material.opacity = 0.92 * a0; });
    patch.material.opacity = 0.75 * cov;
    links.forEach((m) => { K.drawTube(m, av); m.material.opacity = 0.85 * lk; });
    const show = (h, o, s) => { h.visible = o > 0.01; h.scale.setScalar(Math.max(0.001, s)); h.children.forEach((q, i) => { q.material.opacity = o * (i ? 0.5 : 1); }); };
    const pulse = 1 + 0.12 * Math.sin(t * 4);
    show(avg, K.prog(t, c.avg + 0.4, 0.5), K.prog(t, c.avg + 0.4, 0.5, K.ease.back) * pulse); show(near, nr, nr);
    miss.material.opacity = 0.9 * nr;
    g.rotation.z = 0.34 - 0.18 * (t / D);
    const u = t / D;
    cam.position.set(0, 0.5, (P ? 7.4 : 7.6) - 0.7 * u); cam.lookAt(0.1, 0.25, 0);
    g.updateMatrixWorld(true);
    K.pin("p-near", N.clone().applyMatrix4(g.matrixWorld), cam, env, nr, -env.W * (P ? 0.24 : 0.2), env.H * 0.03);
    K.pin("p-avg", A.clone().applyMatrix4(g.matrixWorld), cam, env, K.prog(t, c.avg + 0.6, 0.5), env.W * (P ? 0.28 : 0.24), -env.H * 0.06);
    dust(t); r.render(scene, cam);
  };
}
