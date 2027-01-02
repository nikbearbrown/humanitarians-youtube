// B02 · the lean: the same four cards. The secret key (gold) colours each one; then the heights move to the real chances after
// the lean toward green.
import { base, box, mixHex, PAPER, GREEN, ROSE, GOLD } from "./_wm.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, { before, after, green } = env.data, g = new THREE.Group(); scene.add(g);
  const BX = (k) => (k - 1.5) * (P ? 1.78 : 1.22), Y0 = -1.55, HH = (q) => 0.12 + 2.95 * q / 100, cw = P ? 0.95 : 0.8;
  const cards = before.map(() => { const b = box(K, cw, 1, 0.3, PAPER, 0.15); g.add(b); return b; }), ghost = before.map((q, k) => { const f = K.frameRect(cw + 0.04, HH(q), 0.018, PAPER, 0.7); f.position.set(BX(k), Y0 + HH(q) / 2, 0.17); g.add(f); return f; });
  const fl = box(K, P ? 7.2 : 5.4, 0.03, 1.2, 0x4a4640, 0.25); fl.position.set(0, Y0 - 0.03, 0); g.add(fl);
  const key = new THREE.Group(), m = new THREE.MeshStandardMaterial({ color: GOLD, emissive: GOLD, emissiveIntensity: 0.55, roughness: 0.35, metalness: 0.2, toneMapped: false });
  const tor = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.07, 18, 48), m); tor.position.x = -0.38; const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.75, 18), m); sh.rotation.z = Math.PI / 2; sh.position.x = 0.2; key.add(tor, sh);
  for (const [x, h] of [[0.38, 0.22], [0.53, 0.16]]) { const q = new THREE.Mesh(new THREE.BoxGeometry(0.08, h, 0.09), m); q.position.set(x, -h / 2, 0); key.add(q); } key.add(K.glow(GOLD, 1.9, 0.35)); g.add(key);
  const sweep = K.glow(GOLD, 1.5, 0); g.add(sweep);
  return function renderAt(t) {
    const u = t / D, kin = K.prog(t, c.key - 0.5, 0.8), t0 = c.colours - 0.25, sp = 0.28, ln = K.prog(t, c.leans - 0.1, 1.3, K.ease.inOut);
    key.position.set(0, 1.55 + 1.2 * (1 - kin) + 0.04 * Math.sin(t * 1.4), 0.3); key.rotation.set(0, 0.6 * Math.sin(t * 0.8), 0); key.scale.setScalar(Math.max(1e-3, kin));
    cards.forEach((b, k) => { const col = K.prog(t, t0 + k * sp, 0.5), h = HH(K.lerp(before[k], after[k], ln)), hop = Math.sin(Math.PI * K.clamp((t - t0 - k * sp) / 0.5)); b.scale.set(1, h, 1); b.position.set(BX(k), Y0 + h / 2, 0.12 * hop); const cc = mixHex(PAPER, green[k] ? GREEN : ROSE, col); b.material.color.set(cc); b.material.emissive.set(cc); ghost[k].children.forEach((s) => { s.material.opacity = 0.75 * ln; s.visible = ln > 0.01; }); });
    const s = K.clamp((t - t0) / (sp * 4)); sweep.position.set(K.lerp(BX(0) - 0.6, BX(3) + 0.6, s), 0, 0.5); sweep.material.opacity = s > 0 && s < 1 ? 0.5 : 0;
    g.rotation.y = 0.18 - 0.32 * u; g.rotation.x = 0.02;
    cam.position.set(0, 0.35, (P ? 9.2 : 9.7) - 0.45 * u); cam.lookAt(0, 0.1, 0); g.updateMatrixWorld(true);
    before.forEach((q, k) => { const h = Math.max(HH(K.lerp(before[k], after[k], ln)), ln > 0.02 ? HH(before[k]) : 0); K.pin("p-" + k, new THREE.Vector3(BX(k), Y0 + h + 0.2, 0.15).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.3, 0.5)); });
    dust(t); r.render(scene, cam);
  };
}
