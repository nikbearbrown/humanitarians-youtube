// _ts.js — shared helpers for the touchscreen scenes: the wire grid of a phone lying at an angle, and its signal map.
export const TEAL = 0x4fd8c8, VIOLET = 0xa79bff, AMBER = 0xffb454, RED = 0xff5a5f, WHITE = 0xf1f5f9;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xffffff, 0.75));
  const k = new THREE.DirectionalLight(0xffffff, 1.5); k.position.set(-3, 6, 7); o.scene.add(k);
  o.dust = K.dust(o.scene, 160, 14, 0x4fd8c8, 0.035, 17);
  return o;
}
// the screen's own frame: x to the right across the columns, y up the rows, z out of the glass
export function tilt(K, scene, P) {
  const { THREE } = K;
  const outer = new THREE.Group(), g = new THREE.Group();
  outer.rotation.x = -0.92; g.rotation.z = P ? 1.18 : 1.05; outer.add(g); scene.add(outer);
  return { outer, g, w: (x, y, z) => { outer.updateMatrixWorld(true); return new THREE.Vector3(x, y, z).applyMatrix4(g.matrixWorld); } };
}
export const S = 0.235;                                   // one crossing spacing, scene units
export const cx = (c, n = 15) => (c - (n - 1) / 2) * S, ry = (r, n = 32) => (r - (n - 1) / 2) * S;
export function bar(K, w, h, d, color, o = 0.6, em = 0.8) {
  const { THREE } = K;
  return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: em, transparent: true,
    opacity: o, roughness: 0.4, depthWrite: false }));
}
// a flat glowing bar in its true colour (no lighting, no tone mapping): wires and beams
export function wire(K, w, h, color, o = 0.6) {
  const { THREE } = K;
  return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color, transparent: true, opacity: o, depthWrite: false, toneMapped: false, side: THREE.DoubleSide }));
}
// the 15 x 32 signal map as tiles whose height and colour follow the value (0..1 of a full touch)
export function signalMap(K, parent, map, scaleZ = 1.5) {
  const { THREE } = K;
  const nr = map.length, nc = map[0].length;
  const geo = new THREE.BoxGeometry(S * 0.86, S * 0.86, 1); geo.translate(0, 0, 0.5);
  const m = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.45, metalness: 0.05, emissive: 0x223044, emissiveIntensity: 0.35 }), nr * nc);
  m.frustumCulled = false; parent.add(m);
  const d = new THREE.Object3D(), lo = new THREE.Color(0x1b2a3c), hi = new THREE.Color(AMBER), tint = new THREE.Color(TEAL), c = new THREE.Color();
  return { m, nr, nc,
    set(val, light = () => 0) {                             // val(r, c) -> 0..1; light(r, c) -> teal tint 0..1
      for (let r = 0; r < nr; r++) for (let k = 0; k < nc; k++) {
        const v = Math.max(0, val(r, k)), i = r * nc + k;
        d.position.set(cx(k, nc), ry(r, nr), 0); d.scale.set(1, 1, 0.03 + v * scaleZ); d.updateMatrix(); m.setMatrixAt(i, d.matrix);
        c.copy(lo).lerp(hi, Math.min(1, Math.pow(v, 0.8) * 1.1)).lerp(tint, K.clamp(light(r, k)) * 0.75); m.setColorAt(i, c);
      }
      m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true;
    } };
}
// a phone outline (rounded rectangle) round the grid
export function outline(K, parent, color = 0x9fb4cc, o = 0.5) {
  const { THREE } = K;
  const w = 15 * S / 2 + 0.16, h = 32 * S / 2 + 0.16, r = 0.35, p = [];
  const arc = (x, y, a0) => { for (let i = 0; i <= 10; i++) { const a = a0 + (i / 10) * Math.PI / 2; p.push(new THREE.Vector3(x + r * Math.cos(a), y + r * Math.sin(a), 0)); } };
  arc(w - r, h - r, 0); arc(-w + r, h - r, Math.PI / 2); arc(-w + r, -h + r, Math.PI); arc(w - r, -h + r, 1.5 * Math.PI); p.push(p[0].clone());
  const g = new THREE.Group();
  const t = K.pathTube(p, 0.018, color, o, 400, 6);
  const shape = new THREE.Shape(p.map((q) => new THREE.Vector2(q.x, q.y)));
  const face = new THREE.Mesh(new THREE.ShapeGeometry(shape), new THREE.MeshBasicMaterial({ color: 0x8fb4d8, transparent: true, opacity: 0.1, depthWrite: false, side: THREE.DoubleSide }));
  g.add(t, face); parent.add(g);
  return { g, t, face };
}
