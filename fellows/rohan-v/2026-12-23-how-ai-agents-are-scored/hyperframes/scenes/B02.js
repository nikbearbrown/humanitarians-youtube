// B02 · by its steps: every route that ended with the right table for one job, drawn from the runs themselves (evals.py). Each
// column is a step; the tube through violet is the route I had written down, the others are different and just as right.
import { base, mixHex, MINT, VIOLET, WHITE, SOFT, RED } from "./_ev.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, R = env.data.routes;
  const g = new THREE.Group(); scene.add(g);
  const X0 = P ? -2.1 : -2.6, X1 = P ? 2.1 : 2.6, HY = P ? 2.6 : 3.3, n = R.length;
  const dot = (p, rad, col) => { const m = new THREE.Mesh(new THREE.SphereGeometry(rad, 24, 16), new THREE.MeshStandardMaterial({ color: col, emissive: col, emissiveIntensity: 0.55, roughness: 0.4, transparent: true })); m.position.copy(p); g.add(m); return m; };
  const A = new THREE.Vector3(X0, 0, 0), Z = new THREE.Vector3(X1, 0, 0), a0 = dot(A, 0.19, WHITE), z0 = dot(Z, 0.24, MINT), zg = K.glow(MINT, 1.5, 0); zg.position.copy(Z); g.add(zg);
  const L = R.map((q, i) => {
    const y = q.ref ? HY / 2 : HY / 2 - (i / Math.max(1, n - 1)) * HY, z = (i % 2 ? 0.35 : -0.35) * (q.ref ? 0 : 1), pts = [A.clone()], ns = [];
    for (let k = 0; k < q.steps; k++) { const f = (k + 1) / (q.steps + 1); const p = new THREE.Vector3(K.lerp(X0 + 0.7, X1 - 0.7, q.steps === 1 ? 0.5 : k / (q.steps - 1)), y + 0.07 * Math.sin(k * 2.1 + i), z); pts.push(p); ns.push(p); }
    pts.push(Z.clone());
    const m = K.tubeN(pts, q.ref ? 0.05 : 0.022, q.ref ? VIOLET : MINT, q.ref ? 1 : 0.75, 260, 8); m.material.blending = THREE.NormalBlending; g.add(m);
    return { q, m, dots: ns.map((p) => dot(p, q.ref ? 0.12 : 0.075, q.ref ? VIOLET : MINT)) };
  });
  const hue = new THREE.Color();
  return function renderAt(t) {
    const u = t / D, fail = K.prog(t, c.failed - 0.2, 0.9), t0 = c.routes - 0.4, span = Math.max(1, c.failed - 0.6 - t0);
    let any = 0;
    L.forEach((k, i) => { const s = k.q.ref ? c.write - 0.3 : t0 + (i / Math.max(1, n)) * span * 0.75, p = K.prog(t, s, 1.0, K.ease.inOut); any = Math.max(any, p > 0.95 ? 1 : 0);
      K.drawTube(k.m, p); hue.set(k.q.ref ? VIOLET : mixHex(MINT, RED, fail)); k.m.material.color.copy(hue);
      k.dots.forEach((m, j) => { const q = K.prog(p, (j + 1) / (k.dots.length + 1.6), 0.12); m.scale.setScalar(Math.max(1e-3, q)); m.material.color.copy(hue); m.material.emissive.copy(hue); }); });
    a0.scale.setScalar(Math.max(1e-3, K.prog(t, 0.3, 0.6, K.ease.back))); z0.scale.setScalar(Math.max(1e-3, K.prog(t, 0.5, 0.6, K.ease.back))); zg.material.opacity = 0.6 * any * (0.8 + 0.2 * Math.sin(t * 3));
    g.rotation.y = -0.22 + 0.4 * u; g.rotation.x = 0.1;
    cam.position.set(0, 0.2, (P ? 9.2 : 10.0) - 0.4 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-start", A.clone().add(new THREE.Vector3(P ? -1.12 : -0.8, 0, 0)).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.5, 0.6));
    K.pin("p-end", Z.clone().add(new THREE.Vector3(P ? 1.06 : 0.8, 0, 0)).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.7, 0.6));
    dust(t); r.render(scene, cam);
  };
}
