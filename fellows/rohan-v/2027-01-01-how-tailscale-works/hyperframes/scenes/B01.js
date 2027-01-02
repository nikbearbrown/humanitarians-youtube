// B01 · the router: the phone calls, its own router lets the call out, the home router keeps every one out.
// 200 blocks, 100 messages each (20,000 sent, 0 in); they drop in front of the closed door and pile up.
import { base, cells, phone, computer, router, floor, AMBER, CORAL } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, N = env.data.n, g = new THREE.Group(); scene.add(g);
  const E = P ? 3.0 : 2.55, WA = P ? -1.6 : -1.5, WB = P ? 1.2 : 1.2, Y0 = -1.62;
  const ph = phone(K, g, 1.0), pc = computer(K, g, 0.95); ph.position.set(-E, 0, 0); pc.position.set(E, 0, 0);
  const ra = router(K, g, WA), rb = router(K, g, WB); floor(K, g, P ? 8 : 6.8, Y0 - 0.02);
  const s = 0.135, C = cells(K, g, N, s * 0.86, s * 0.86, s * 0.86), R = K.rng(3), j = Array.from({ length: N }, () => [R(), R(), R()]);
  const NC = 10, slot = (i) => [WB - 0.16 - (i % NC + 0.5) * s, Y0 + (Math.floor(i / NC / 2) + 0.5) * s, (Math.floor(i / NC) % 2 - 0.5) * s * 2.2 + 0.1];
  const t1 = c.call - 0.1, t0 = c.sent - 0.5, span = Math.max(1.6, c.none + 0.2 - t0);
  return function renderAt(t) {
    const u = t / D; let flash = 0;
    const when = (i) => (i < 6 ? t1 + i * 0.35 : t0 + ((i - 6) / (N - 6)) * span);
    C.set((i) => {
      const a = when(i), f = K.clamp((t - a) / 0.9), d = K.prog(t, a + 0.9, 0.5, (x) => x), [x, y, z] = slot(i), hy = (j[i][0] - 0.5) * 0.3, hz = (j[i][1] - 0.5) * 0.35;
      if (f >= 1 && t - a < 1.15) flash = Math.max(flash, 1 - (t - a - 0.9) / 0.25);
      const hx = WB - 0.14;
      return d > 0 ? { x: K.lerp(hx, x, d), y: K.lerp(hy, y, d * d) + 0.12 * Math.sin(Math.PI * d), z: K.lerp(hz, z, d), s: 1, c: CORAL } : { x: K.lerp(-E + 0.3, hx, f), y: hy * f, z: hz * f, s: t > a ? 1 : 0, c: AMBER };
    });
    const rep = K.prog(t, c.replies - 0.5, 0.5) * (1 - K.prog(t, c.blocks - 0.1, 0.4));
    ra.userData.open(Math.max(rep, K.prog(t, t1 - 0.4, 0.4))); rb.userData.open(rep); rb.userData.hit(flash);
    const br = 0.5 + 0.18 * Math.sin(t * 2); ph.userData.scr.material.emissiveIntensity = br; pc.userData.scr.material.emissiveIntensity = br - 0.05;
    g.rotation.y = 0.17 - 0.24 * u; g.rotation.x = 0.06;
    cam.position.set(0, 0.5, (P ? 9.5 : 9.9) - 0.5 * u); cam.lookAt(0, -0.05, 0); g.updateMatrixWorld(true);
    const a = K.prog(t, 0.3, 0.6); K.pin("p-a", new THREE.Vector3(-E, 1.0, 0).applyMatrix4(g.matrixWorld), cam, env, a); K.pin("p-b", new THREE.Vector3(E, 1.0, 0).applyMatrix4(g.matrixWorld), cam, env, a);
    dust(t); r.render(scene, cam);
  };
}
