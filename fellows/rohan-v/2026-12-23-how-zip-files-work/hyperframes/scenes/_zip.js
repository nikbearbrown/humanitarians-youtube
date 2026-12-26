// _zip.js — shared helpers for the ZIP scenes: the test song as a wall of blocks, one per letter, laid out line by line.
export const CREAM = 0xf7f1e6, ORANGE = 0xff9a3d, MINT = 0x6fe3b2, RED = 0xff5a5f, GREY = 0x6d6458;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xfff4e6, 0.9));
  const k = new THREE.DirectionalLight(0xffffff, 1.6); k.position.set(-3, 5, 8); o.scene.add(k);
  o.dust = K.dust(o.scene, 160, 14, 0xff9a3d, 0.035, 18);
  return o;
}
export function wall(K, parent, d, P) {
  const { THREE } = K;
  const CW = P ? 0.092 : 0.094, LH = P ? 0.146 : 0.172, lines = d.text.split("\n"), cells = [];
  const maxc = Math.max(...lines.map((l) => l.length)), H = (lines.length - 2) * LH;
  let i = 0;
  lines.forEach((l, r) => { for (let c = 0; c < l.length; c++, i++) if (l[c] !== " ") cells.push({ i, x: (c - maxc / 2) * CW, y: H / 2 - r * LH, r }); i++; });
  const inCh = (q) => d.chorus.findIndex((s) => q >= s && q < s + d.clen);
  cells.forEach((q) => { q.ch = inCh(q.i); });
  const geo = new THREE.BoxGeometry(CW * 0.8, LH * 0.62, 0.05);
  const m = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({ roughness: 0.5, emissive: 0xffffff, emissiveIntensity: 0.05 }), cells.length);
  m.frustumCulled = false; parent.add(m);
  const o = new THREE.Object3D(), c = new THREE.Color();
  const mid = (s) => { const q = cells.filter((k) => k.ch === s); return new THREE.Vector3(0, (q[0].y + q[q.length - 1].y) / 2, 0); };
  return { m, cells, W: maxc * CW, H, CW, LH, mid,
    set(fn) { cells.forEach((q, k) => { const s = fn(q, k); o.position.set(s.x ?? q.x, s.y ?? q.y, s.z ?? 0); const z = Math.max(1e-4, s.s ?? 1); o.scale.set(z, z, z); o.updateMatrix(); m.setMatrixAt(k, o.matrix); m.setColorAt(k, c.set(s.c ?? CREAM)); });
      m.instanceMatrix.needsUpdate = true; m.instanceColor.needsUpdate = true; } };
}
// colours mixed as numbers, so a cell can fade between two meanings
export function mixHex(a, b, t) {
  t = Math.min(1, Math.max(0, t)); const f = (s) => Math.round(((a >> s) & 255) + (((b >> s) & 255) - ((a >> s) & 255)) * t);
  return (f(16) << 16) | (f(8) << 8) | f(0);
}
export function box(K, w, h, d, color, o = 1, em = 0.35) {
  const { THREE } = K;
  return new THREE.Mesh(new THREE.BoxGeometry(w, h, d), new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: em, roughness: 0.45, transparent: true, opacity: o }));
}
