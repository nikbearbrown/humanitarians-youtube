// B03 · both call: two messages leave at the same moment, each opens its own router's door on the way out, and the other side's
// call comes in through it; then messages run both ways.
import { base, cells, phone, computer, router, floor, AMBER, SKY, GREEN } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, g = new THREE.Group(); scene.add(g);
  const E = P ? 3.0 : 2.55, WA = P ? -1.22 : -1.35, WB = -WA, Y0 = -1.62;
  const ph = phone(K, g, 1.0), pc = computer(K, g, 0.95); ph.position.set(-E, 0, 0); pc.position.set(E, 0, 0);
  const ra = router(K, g, WA), rb = router(K, g, WB); floor(K, g, P ? 8 : 6.8, Y0 - 0.02);
  const big = [AMBER, SKY].map((k) => { const b = new THREE.Group(), m = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.3, 0.3), new THREE.MeshStandardMaterial({ color: k, emissive: k, emissiveIntensity: 0.6, roughness: 0.4, toneMapped: false })); b.add(m, K.glow(k, 1.5, 0.5)); g.add(b); return b; });
  const N = 60, C = cells(K, g, N, 0.13, 0.13, 0.13), line = K.tube([[-E + 0.35, 0, 0], [0, 0, 0], [E - 0.7, 0, 0]], 0.035, GREEN, 0.8); g.add(line);
  const ts = c.both - 0.2, tm = c.saw - 0.2, tl = c.lets - 0.1, X = E - 0.5;
  return function renderAt(t) {
    const u = t / D;
    // 1: both reach the middle (own door opens as each passes); 2: hold; 3: cross and go in
    const out = K.prog(t, ts, Math.max(0.9, tm - ts), K.ease.inOut), inn = K.prog(t, tl - 0.4, 1.0, K.ease.inOut);
    big.forEach((b, i) => { const sg = i ? 1 : -1, x = K.lerp(sg * X, sg * 0.42, out), x2 = K.lerp(x, -sg * X, inn); b.position.set(x2, (i ? -1 : 1) * 0.15 * Math.sin(Math.PI * K.clamp(inn)) , (i ? -1 : 1) * 0.12); b.children[0].rotation.set(t * 0.8, t * 0.6, 0); b.scale.setScalar((t > ts ? 1 : 0) * (1 - K.prog(t, tl + 0.45, 0.3)) + 1e-4); });
    const open = K.prog(t, ts + 0.05, 0.35); ra.userData.open(open); rb.userData.open(open);
    const on = K.prog(t, tl + 0.5, 0.6); line.material.opacity = 0.55 * on; line.visible = on > 0.01;
    C.set((i) => { const dir = i % 2, f = (t * 0.34 + i / N) % 1, x = K.lerp(-X, X, dir ? 1 - f : f); return { x, y: dir ? -0.11 : 0.11, z: dir ? -0.1 : 0.1, s: on * Math.min(1, Math.sin(Math.PI * f) * 4), c: dir ? SKY : AMBER }; });
    g.rotation.y = 0.16 - 0.24 * u; g.rotation.x = 0.06;
    cam.position.set(0, 0.5, (P ? 9.5 : 9.9) - 0.5 * u); cam.lookAt(0, -0.05, 0); g.updateMatrixWorld(true);
    const a = K.prog(t, 0.3, 0.6); K.pin("p-a", new THREE.Vector3(-E, 1.0, 0).applyMatrix4(g.matrixWorld), cam, env, a); K.pin("p-b", new THREE.Vector3(E, 1.0, 0).applyMatrix4(g.matrixWorld), cam, env, a);
    dust(t); r.render(scene, cam);
  };
}
