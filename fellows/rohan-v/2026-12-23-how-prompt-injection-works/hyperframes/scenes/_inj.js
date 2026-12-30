// _inj.js — shared helpers for the prompt-injection scenes: small paper tiles (one per word piece or per test run) and the assistant.
export const BLUE = 0x8fb4ff, PAPER = 0xf3f1fa, RED = 0xff5f6b, MINT = 0x6fe3b2, GREY = 0x3a3658, LILAC = 0xb9b5cf;
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.05 });
  o.scene.add(new THREE.AmbientLight(0xf2f0ff, 0.9));
  const k = new THREE.DirectionalLight(0xffffff, 1.6); k.position.set(-3, 5, 8); o.scene.add(k);
  o.dust = K.dust(o.scene, 160, 14, 0x8fb4ff, 0.035, 21);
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
      m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.set(q.c ?? PAPER));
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
// the assistant: a glassy blue sphere with a soft core
export function orb(K, parent, rad = 0.6) {
  const g = K.rimSphere(rad, 0x4a6fd0, BLUE), core = K.glow(BLUE, rad * 4.2, 0.45); g.userData.core.material.emissive.set(0x2b4fb0); g.userData.core.material.emissiveIntensity = 0.55; g.add(core); g.userData.core2 = core; parent.add(g); return g;
}
// the wall of runs: 5 wordings, each two lines of 20 runs; place(i) for run i of the flat 200
export function runWall(P) {
  const S = P ? 0.258 : 0.262, GAP = P ? 0.1 : 0.15, H = 10 * S + 4 * GAP;
  return { S, H, W: 20 * S, place(i) {
    const w = Math.floor(i / 40), k = i % 40, line = Math.floor(k / 20), c = k % 20;
    return { w, x: (c - 9.5) * S, y: H / 2 - S / 2 - (w * 2 + line) * S - w * GAP };
  } };
}
