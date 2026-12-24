// _ev.js — shared helpers for the agent-scoring scenes: tiles (one per test run) and the studio's week as a 3D calendar.
export const WHITE = 0xf0f6f4, RED = 0xff5f6b, MINT = 0x5fe0a8, VIOLET = 0xb79cff, GOLD = 0xffc857, GREY = 0x2c3d3b, SOFT = 0xa9bdb8;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xeefaf6, 0.9));
  const k = new THREE.DirectionalLight(0xffffff, 1.6); k.position.set(-3, 5, 8); o.scene.add(k);
  o.dust = K.dust(o.scene, 160, 14, 0x5fe0a8, 0.035, 23);
  return o;
}
// n boxes in one instanced mesh; set(fn) with fn(i) -> {x, y, z, s, sx, rz, c}
export function cells(K, parent, n, w, h, d) {
  const { THREE } = K;
  const m = new THREE.InstancedMesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ roughness: 0.6, emissive: 0x000000, toneMapped: false }), n);
  m.frustumCulled = false; parent.add(m);
  const o = new THREE.Object3D(), c = new THREE.Color();
  return { m, n, set(fn) {
    for (let i = 0; i < n; i++) {
      const q = fn(i), s = Math.max(1e-4, q.s ?? 1);
      o.position.set(q.x, q.y, q.z ?? 0); o.rotation.set(q.rx ?? 0, q.ry ?? 0, q.rz ?? 0); o.scale.set(s * (q.sx ?? 1), s, s); o.updateMatrix();
      m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.set(q.c ?? WHITE));
    }
    m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true;
  } };
}
export function mixHex(a, b, t) {
  t = Math.min(1, Math.max(0, t)); const f = (s) => Math.round(((a >> s) & 255) + (((b >> s) & 255) - ((a >> s) & 255)) * t);
  return (f(16) << 16) | (f(8) << 8) | f(0);
}
export function box(K, w, h, d, color, o = 1, em = 0.35) {
  const { THREE } = K;
  return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: em, roughness: 0.45, transparent: true, opacity: o, toneMapped: false }));
}
// the week: 5 days across, the hours 10:00-17:00 down, bookings as blocks. slot(day, hour) -> centre of a cell
export const DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"];
export function week(K, parent, cw = 0.86, ch = 0.36, color = 0xa9bdb8) {
  const { THREE } = K, g = new THREE.Group(), H0 = 10, NH = 8; parent.add(g);
  const slot = (d, h) => new THREE.Vector3((d - 2) * cw, ((NH - 1) / 2 - (h - H0)) * ch, 0);
  const back = new THREE.Mesh(new THREE.BoxGeometry(5 * cw + 0.16, NH * ch + 0.16, 0.05), new THREE.MeshPhysicalMaterial({ color: 0x16302b, transparent: true, opacity: 0.8, roughness: 0.4, clearcoat: 0.5 })); back.position.z = -0.05; g.add(back);
  const ln = []; for (let i = 0; i <= 5; i++) { const s = K.slab(i % 5 ? 0.012 : 0.022, NH * ch, color, 0.4); s.position.x = (i - 2.5) * cw; ln.push(s); g.add(s); }
  for (let i = 0; i <= NH; i++) { const s = K.slab(5 * cw, i % NH ? 0.012 : 0.022, color, 0.3); s.position.y = (i - NH / 2) * ch; ln.push(s); g.add(s); }
  const label = (text) => { const tx = K.canvasTex(512, 160, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = "#06120f"; x.font = "800 " + (text.length > 5 ? 96 : 112) + "px Inter, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(text.toUpperCase(), w / 2, h / 2 + 6); });
    return new THREE.Mesh(new THREE.PlaneGeometry(cw * 0.86, cw * 0.86 * 160 / 512), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthWrite: false })); };
  const block = (name, col) => { const q = new THREE.Group(), b = box(K, cw * 0.9, ch * 0.82, 0.16, col, 1, 0.3), l = label(name); l.position.z = 0.085; q.add(b, l); q.userData = { b, l }; g.add(q); return q; };
  return { g, slot, block, W: 5 * cw, H: NH * ch, back, ln };
}
export const cell = (W, [day, time]) => W.slot(DAYS.indexOf(day), parseInt(time, 10));
