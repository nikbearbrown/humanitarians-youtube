// B01 · the grid: the glass lifts off, the rows and columns draw in, and the 480 crossings light up.
import { base, tilt, wire, outline, S, cx, ry, TEAL, VIOLET, AMBER } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const T = tilt(K, scene, P), glass = outline(K, T.g, 0xcfe0f2, 0.8), rows = [], cols = [];
  outline(K, T.g, 0x5b7088, 0.35).g.position.z = -0.12;
  for (let i = 0; i < 32; i++) { const b = wire(K, 15 * S, S * 0.6, TEAL, 0); b.position.set(0, ry(i), 0); T.g.add(b); rows.push(b); }
  for (let i = 0; i < 15; i++) { const b = wire(K, S * 0.26, 32 * S, VIOLET, 0); b.position.set(cx(i), 0, 0.1); T.g.add(b); cols.push(b); }
  const pos = new Float32Array(480 * 3), col = new Float32Array(480 * 3), am = new THREE.Color(AMBER);
  for (let i = 0; i < 480; i++) pos.set([cx(i % 15), ry(Math.floor(i / 15)), 0.16], i * 3);
  const geo = new THREE.BufferGeometry(); geo.setAttribute("position", new THREE.BufferAttribute(pos, 3)); geo.setAttribute("color", new THREE.BufferAttribute(col, 3));
  const dots = new THREE.Points(geo, new THREE.PointsMaterial({ map: K.glowTex(), vertexColors: true, size: 0.5, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }));
  T.g.add(dots);
  return function renderAt(t) {
    const g0 = K.prog(t, 0.1, 0.9), up = K.prog(t, c.grid - 0.5, 1.3, K.ease.inOut), gone = K.prog(t, c.fifteen - 0.6, 1.0), lit = K.prog(t, c.cross - 0.3, 1.2);
    glass.g.position.z = 0.2 + 1.2 * up; glass.face.material.opacity = (0.42 - 0.27 * up) * g0 * (1 - gone); glass.t.material.opacity = 0.9 * g0 * (1 - gone);
    rows.forEach((b, i) => { const a = K.prog(t, c.rows - 0.2 + i * 0.025, 0.6); b.scale.x = Math.max(0.001, a); b.material.opacity = (0.4 - 0.16 * lit) * a; });
    cols.forEach((b, i) => { const a = K.prog(t, c.cols - 0.2 + i * 0.05, 0.6); b.scale.y = Math.max(0.001, a); b.material.opacity = (0.75 - 0.3 * lit) * a; });
    for (let i = 0; i < 480; i++) {
      const row = Math.floor(i / 15), a = K.prog(t, c.cross - 0.2 + row * 0.035, 0.35), tw = 0.75 + 0.25 * Math.sin(t * 2.4 + i * 1.7);
      const v = a * tw * (0.75 + 0.25 * K.prog(t, c.field - 0.2, 0.6)); col.set([am.r * v, am.g * v, am.b * v], i * 3);
    }
    geo.attributes.color.needsUpdate = true;
    const u = t / D;
    cam.position.set(0.5 - 1.0 * u, 0.5, (P ? 10.2 : 10.6) - 0.9 * u); cam.lookAt(0, 0.12 * up * (1 - gone) , 0);
    K.pin("p-glass", T.w(P ? 3.15 : 2.72, -0.6, glass.g.position.z), cam, env, K.clamp(up * 2 - 1) * (1 - gone));
    dust(t); r.render(scene, cam);
  };
}
