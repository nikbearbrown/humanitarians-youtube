// B05 · what shrinks: five files as glass columns; the solid part is what is left after zipping (zipfiles.py's sizes).
import { base, box, CREAM, MINT, RED } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g); const SX = P ? 1.5 : 1.02, H = P ? 2.7 : 3.2, w = P ? 0.8 : 0.66, y0 = -H / 2 + 0.15;
  const cols = d.types.map((q, i) => {
    const x = (i - 2) * SX, col = q.left < 0.5 ? MINT : q.left < 0.95 ? CREAM : RED;
    const b = box(K, w, 1, w, CREAM, 0, 0.3); b.geometry.translate(0, 0.5, 0); b.position.set(x, y0, 0); g.add(b);
    const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(w * 1.04, H, w * 1.04)), new THREE.LineBasicMaterial({ color: 0xc6bba8, transparent: true, opacity: 0 })); e.position.set(x, y0 + H / 2, 0); g.add(e);
    const f = new THREE.Mesh(new THREE.BoxGeometry(w * 1.04, H, w * 1.04), new THREE.MeshBasicMaterial({ color: 0xc6bba8, transparent: true, opacity: 0, depthWrite: false })); f.position.copy(e.position); g.add(f);
    return { q, x, col: new THREE.Color(col), b, e, f, t0: c[q.cue] + (i === 4 ? 0.5 : 0) };
  });
  const cr = new THREE.Color(CREAM), cc = new THREE.Color();
  return function renderAt(t) {
    cols.forEach((k, i) => {
      const a = K.prog(t, 0.2 + i * 0.12, 0.8), z = K.prog(t, k.t0 - 0.1, 1.1, K.ease.inOut);
      k.b.scale.y = Math.max(0.001, H * a * (1 - (1 - k.q.left) * z)); k.b.material.opacity = 0.95 * a; cc.copy(cr).lerp(k.col, z); k.b.material.color.copy(cc); k.b.material.emissive.copy(cc);
      k.e.material.opacity = 0.55 * a; k.f.material.opacity = 0.05 * a;
    });
    g.rotation.y = 0.24 - 0.34 * (t / D);
    const u = t / D;
    cam.position.set(0, 0.9, (P ? 9.8 : 9.9) - 0.4 * u); cam.lookAt(0, -0.1, 0);
    g.updateMatrixWorld(true);
    cols.forEach((k) => K.pin(k.q.id, new THREE.Vector3(k.x, y0 - (P ? 0.36 : 0.34), w / 2).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.6, 0.6)));
    dust(t); r.render(scene, cam);
  };
}
