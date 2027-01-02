// _wm.js — shared helpers for the watermark scenes: small paper tiles (one per word piece or per text) that turn green or rose.
export const GREEN = 0x4fd38a, ROSE = 0xf08aa0, PAPER = 0xf4efe4, GREY = 0x4a4640, GOLD = 0xffd27a, DARK = 0x2a2824;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xfff8ec, 0.95));
  const k = new THREE.DirectionalLight(0xffffff, 1.5); k.position.set(-3, 5, 8); o.scene.add(k);
  o.dust = K.dust(o.scene, 140, 14, 0xffd27a, 0.03, 41);
  return o;
}
export function cells(K, parent, n, w, h, d, em = 0) {
  const { THREE } = K;
  const m = new THREE.InstancedMesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ roughness: 0.6, toneMapped: false }), n);
  m.frustumCulled = false; parent.add(m);
  const o = new THREE.Object3D(), c = new THREE.Color();
  return { m, n, set(fn) {
    for (let i = 0; i < n; i++) {
      const q = fn(i), s = Math.max(1e-4, q.s ?? 1);
      o.position.set(q.x, q.y, q.z ?? 0); o.rotation.set(q.rx ?? 0, q.ry ?? 0, q.rz ?? 0); o.scale.set(s * (q.sx ?? 1), s * (q.sy ?? 1), s * (q.sz ?? 1)); o.updateMatrix();
      m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.set(q.c ?? PAPER));
    }
    m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true;
  } };
}
export function mixHex(a, b, t) {
  t = Math.min(1, Math.max(0, t)); const f = (s) => Math.round(((a >> s) & 255) + (((b >> s) & 255) - ((a >> s) & 255)) * t);
  return (f(16) << 16) | (f(8) << 8) | f(0);
}
export function box(K, w, h, d, color, em = 0.25, o = 1) {
  const { THREE } = K;
  return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: em, roughness: 0.5, transparent: o < 1, opacity: o, toneMapped: false }));
}
// pieces laid out like text: each tile as wide as its piece, wrapped in lines of width W; returns centres and widths
export function textLines(pieces, W, H, unit, gap) {
  const out = []; let x = 0, r = 0;
  for (const p of pieces) { const brk = p.includes("\n"), w = Math.max(0.55, Math.min(7, p.trim().length || 0.5)) * unit; if (x + w > W) { x = 0; r++; } out.push({ x: x + w / 2, r, w }); x += w + gap; if (brk) { x = 0; r++; } }
  const R = r + 1; return out.map((o) => ({ x: o.x - W / 2, y: ((R - 1) / 2 - o.r) * H, w: o.w, r: o.r, R }));
}
