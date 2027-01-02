// B05 · the relay: the direct way is blocked, so the message goes up through a relay: readable blocks turn into scrambled ones
// before they leave the phone, stay scrambled inside the relay (its keys don't fit), and turn readable on the computer.
import { base, cells, box, phone, computer, key, AMBER, SKY, GREEN, CORAL, PALE } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, hex = env.data.hex, g = new THREE.Group(); scene.add(g);
  const E = P ? 2.9 : 2.35, DY = -0.85, RY = 0.72;
  const ph = phone(K, g, 1.0), pc = computer(K, g, 0.95); ph.position.set(-E, DY, 0); pc.position.set(E, DY, 0);
  const no = K.tube([[-E + 0.5, DY, 0], [0, DY, 0], [E - 0.8, DY, 0]], 0.02, PALE, 0.5), x1 = box(K, 0.62, 0.1, 0.1, CORAL, 0.6), x2 = box(K, 0.62, 0.1, 0.1, CORAL, 0.6); x1.rotation.z = 0.78; x2.rotation.z = -0.78; x1.position.set(0, DY, 0); x2.position.set(0, DY, 0); g.add(no, x1, x2);
  const rel = new THREE.Group(); rel.position.set(0, RY, 0); g.add(rel);
  const gl = new THREE.Mesh(new THREE.BoxGeometry(1.9, 1.1, 1.0), new THREE.MeshPhysicalMaterial({ color: 0x86a9c4, emissive: 0x3e6482, emissiveIntensity: 0.3, transparent: true, opacity: 0.17, roughness: 0.1, depthWrite: false })); rel.add(gl);
  const ed = new THREE.LineSegments(new THREE.EdgesGeometry(gl.geometry), new THREE.LineBasicMaterial({ color: 0x9cc3df, transparent: true, opacity: 0.9 })); rel.add(ed);
  for (const z of [-0.5, 0.5]) { const f = K.frameRect(1.9, 1.1, 0.03, 0x9cc3df, 0.6); f.position.z = z; rel.add(f); }
  const curve = new THREE.CatmullRomCurve3([[-E + 0.1, DY + 0.1, 0.1], [-E * 0.62, 0.35, 0.1], [0, RY, 0], [E * 0.62, 0.35, 0.1], [E - 0.1, DY + 0.25, 0.1]].map((p) => new THREE.Vector3(...p)));
  const path = K.tube(curve.points.map((p) => [p.x, p.y, p.z]), 0.014, PALE, 0.35); g.add(path);
  const N = 32, by = Array.from({ length: N }, (_, i) => parseInt(hex.substr(i * 2, 2), 16) / 255), C = cells(K, g, N, 0.15, 0.15, 0.15);
  const ks = [0, 1, 2, 3].map((i) => key(K, g, PALE, 0.75, 0.2));
  const a0 = c.photo - 0.5, a1 = c.sees - 0.3, b0 = c.none + 1.5, b1 = Math.max(b0 + 1.0, c.opened + 0.3);
  return function renderAt(t) {
    const u = t / D, go = K.prog(t, a0 + 0.5, a1 - a0 - 0.3, K.ease.inOut) * 0.5 + K.prog(t, Math.min(b0, c.opened - 0.9), 1.3, K.ease.inOut) * 0.5;
    const lockd = K.prog(t, a0 + 0.35, 0.5), un = K.prog(t, c.opened + 0.25, 0.5), show = K.prog(t, a0 - 0.3, 0.5), p = curve.getPointAt(K.clamp(go));
    C.set((i) => { const col = i % 8, row = Math.floor(i / 8), m = lockd * (1 - un), jx = (by[i] - 0.5) * 0.1 * m, sc = 1 + (by[(i * 5) % N] - 0.5) * 0.55 * m;
      return { x: p.x + (col - 3.5) * 0.175 * (1 - 0.35 * un) + jx, y: p.y + (1.5 - row) * 0.175 * (1 - 0.35 * un) + (by[(i * 3) % N] - 0.5) * 0.08 * m, z: p.z + 0.14 + (by[(i * 7) % N] - 0.5) * 0.3 * m, rz: (by[i] - 0.5) * 2.4 * m, rx: by[(i * 11) % N] * 2 * m, s: show * sc * (1 - 0.35 * un), c: un > 0.5 ? GREEN : m > 0.5 ? K.mix(CORAL, 0xffd0c8, by[i] * 0.7) : AMBER }; });
    const bl = K.prog(t, 0.3, 0.6); x1.scale.setScalar(bl + 1e-4); x2.scale.setScalar(bl + 1e-4); no.material.opacity = 0.5 * bl;
    const rv = K.prog(t, c.relay - 0.4, 0.7); rel.scale.setScalar(Math.max(1e-3, rv)); path.material.opacity = 0.35 * rv;
    ks.forEach((k, i) => { const a = c.none - 0.35 + i * 0.28, f = K.prog(t, a, 0.45), back = K.prog(t, a + 0.5, 0.5), sx = (i - 1.5) * 0.52; k.position.set(sx, K.lerp(RY + 1.15, RY + 0.72, f * (1 - back)), 0.35); k.rotation.z = -Math.PI / 2 + 0.25 * Math.sin(Math.max(0, t - a - 0.35) * 22) * f * (1 - back); k.scale.setScalar(0.75 * K.prog(t, c.none - 0.6, 0.4) * (1 - K.prog(t, c.opened - 0.2, 0.4)) + 1e-4); });
    g.rotation.y = -0.2 + 0.34 * u; g.rotation.x = 0.05;
    cam.position.set(0, 0.3, (P ? 9.7 : 9.9) - 0.4 * u); cam.lookAt(0, 0.1, 0); g.updateMatrixWorld(true);
    const at = (x, y) => new THREE.Vector3(x, y, 0).applyMatrix4(g.matrixWorld), a = K.prog(t, 0.3, 0.6);
    K.pin("p-a", at(-E, DY - 0.88), cam, env, a); K.pin("p-b", at(E, DY - 0.88), cam, env, a); K.pin("p-r", at(0, RY - 0.82), cam, env, rv);
    dust(t); r.render(scene, cam);
  };
}
