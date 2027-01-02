// _ts.js — shared helpers for the Tailscale scenes: the phone, the computer, a router's glass wall with a doorway, keys, messages.
export const AMBER = 0xffb454, SKY = 0x6cc4ff, GOLD = 0xffe9b0, GREEN = 0x62e0a0, CORAL = 0xff6f61, SLATE = 0x2b4356, PALE = 0xaabccb;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.08 });
  o.scene.add(new THREE.AmbientLight(0xe8f2ff, 0.85));
  const k = new THREE.DirectionalLight(0xfff2dd, 1.8); k.position.set(-4, 6, 7); o.scene.add(k);
  const b = new THREE.DirectionalLight(0x6cc4ff, 0.8); b.position.set(5, 2, -4); o.scene.add(b);
  o.dust = K.dust(o.scene, 150, 14, 0x6cc4ff, 0.035, 31);
  return o;
}
export function cells(K, parent, n, w, h, d) {
  const { THREE } = K;
  const m = new THREE.InstancedMesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ roughness: 0.55, toneMapped: false }), n);
  m.frustumCulled = false; parent.add(m);
  const o = new THREE.Object3D(), c = new THREE.Color();
  return { m, n, set(fn) {
    for (let i = 0; i < n; i++) {
      const q = fn(i), s = Math.max(1e-4, q.s ?? 1);
      o.position.set(q.x, q.y, q.z ?? 0); o.rotation.set(q.rx ?? 0, q.ry ?? 0, q.rz ?? 0); o.scale.setScalar(s); o.updateMatrix();
      m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.set(q.c ?? PALE));
    }
    m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true;
  } };
}
export function mat(K, color, em = 0.3, o = 1) {
  return new K.THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: em, roughness: 0.45, metalness: 0.08, transparent: o < 1, opacity: o, toneMapped: false });
}
export function box(K, w, h, d, color, em = 0.3, o = 1) { return new K.THREE.Mesh(new K.THREE.BoxGeometry(w, h, d), mat(K, color, em, o)); }
function rounded(K, w, h, d, r, m) {
  const { THREE } = K, s = new THREE.Shape(), x = -w / 2, y = -h / 2;
  s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
  const g = new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02, bevelSegments: 3, curveSegments: 12 }); g.translate(0, 0, -d / 2);
  return new THREE.Mesh(g, m);
}
export function phone(K, parent, k = 1) {
  const g = new K.THREE.Group();
  g.add(rounded(K, 0.62, 1.2, 0.08, 0.1, mat(K, 0x24303a, 0.25)));
  const scr = rounded(K, 0.52, 1.02, 0.01, 0.06, mat(K, AMBER, 0.55)); scr.position.z = 0.07; g.add(scr);
  const halo = K.glow(AMBER, 2.4, 0.3); halo.position.z = -0.2; g.add(halo);
  g.scale.setScalar(k); parent.add(g); g.userData.scr = scr; return g;
}
export function computer(K, parent, k = 1) {
  const g = new K.THREE.Group();
  const body = rounded(K, 1.45, 0.95, 0.08, 0.07, mat(K, 0x24303a, 0.25)); body.position.y = 0.18; g.add(body);
  const scr = rounded(K, 1.31, 0.81, 0.01, 0.04, mat(K, SKY, 0.5)); scr.position.set(0, 0.18, 0.07); g.add(scr);
  const neck = box(K, 0.14, 0.26, 0.08, 0x35444f); neck.position.y = -0.43; g.add(neck);
  const foot = box(K, 0.62, 0.05, 0.34, 0x35444f); foot.position.y = -0.57; g.add(foot);
  const halo = K.glow(SKY, 2.9, 0.28); halo.position.z = -0.2; g.add(halo);
  g.scale.setScalar(k); parent.add(g); g.userData.scr = scr; return g;
}
// a router: a tall glass wall seen nearly edge-on, with a doorway whose shutter slides up (open 0..1)
export function router(K, parent, x, H = 3.2, Dp = 2.0) {
  const { THREE } = K, g = new THREE.Group(); g.position.x = x; parent.add(g);
  const DH = 0.62, DW = 0.7, m = () => new THREE.MeshPhysicalMaterial({ color: 0x86a9c4, emissive: 0x3e6482, emissiveIntensity: 0.35, transparent: true, opacity: 0.24, roughness: 0.15, depthWrite: false });
  const part = (h, d, y, z) => { const q = new THREE.Mesh(new THREE.BoxGeometry(0.1, h, d), m()); q.position.set(0, y, z); g.add(q); return q; };
  const side = (H - DH) / 2, wing = (Dp - DW) / 2;
  part(side, Dp, DH / 2 + side / 2, 0); part(side, Dp, -DH / 2 - side / 2, 0); part(DH, wing, 0, DW / 2 + wing / 2); part(DH, wing, 0, -DW / 2 - wing / 2);
  const fr = K.frameRect(Dp, H, 0.035, 0x9cc3df, 0.75); fr.rotation.y = Math.PI / 2; g.add(fr);
  const door = new THREE.Mesh(new THREE.BoxGeometry(0.12, DH, DW), mat(K, CORAL, 0.35, 0.7)); g.add(door);
  const rim = K.frameRect(DW, DH, 0.03, GREEN, 0.95); rim.rotation.y = Math.PI / 2; g.add(rim);
  g.userData.open = (o) => { door.position.y = o * DH * 0.96; door.scale.y = Math.max(0.03, 1 - 0.97 * o); door.position.y = (DH / 2) * o; rim.children.forEach((q) => { q.material.opacity = 0.95 * o; q.visible = o > 0.01; }); };
  g.userData.hit = (f) => { door.material.emissiveIntensity = 0.35 + 1.1 * f; };
  g.userData.open(0);
  return g;
}
// a key: ring, shaft, two teeth
export function key(K, parent, color, k = 1, em = 0.55) {
  const { THREE } = K, g = new THREE.Group(), m = mat(K, color, em);
  const r = new THREE.Mesh(new THREE.TorusGeometry(0.17, 0.05, 16, 48), m); r.position.x = -0.28; g.add(r);
  const s = new THREE.Mesh(new THREE.CylinderGeometry(0.042, 0.042, 0.55, 16), m); s.rotation.z = Math.PI / 2; s.position.x = 0.15; g.add(s);
  for (const [x, h] of [[0.28, 0.16], [0.4, 0.12]]) { const t = new THREE.Mesh(new THREE.BoxGeometry(0.06, h, 0.06), m); t.position.set(x, -h / 2, 0); g.add(t); }
  const halo = K.glow(color, 1.1, 0.3); halo.position.z = -0.1; g.add(halo);
  g.scale.setScalar(k); parent.add(g); g.userData.m = m; return g;
}
export function floor(K, parent, w, y, d = 2.2) { const f = box(K, w, 0.03, d, 0x1c3042, 0.25); f.position.set(0, y, -0.1); parent.add(f); return f; }
