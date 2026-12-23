// B06 · the limit: random bytes come out a sliver bigger; then the counting argument, drawn in full for 3-bit files: eight of
// them (000 to 111), seven shorter files (empty, 0, 1, 00, 01, 10, 11), so two would have to share one.
import { base, box, CREAM, MINT, RED, GREY } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait;
  const g = new THREE.Group(), h = new THREE.Group(); scene.add(g, h);
  const NX = P ? 44 : 34, NY = P ? 20 : 22, s = 0.13, R = K.rng(17), n = NX * NY;
  const m = new THREE.InstancedMesh(new THREE.BoxGeometry(s * 0.84, s * 0.84, 0.08), new THREE.MeshStandardMaterial({ roughness: 0.5, emissive: 0xffffff, emissiveIntensity: 0.04, transparent: true }), n);
  m.frustumCulled = false; const o = new THREE.Object3D(), k = new THREE.Color(), rnd = [];
  for (let i = 0; i < n; i++) { const v = R(); rnd.push(R()); k.setHSL(0.09, 0.35 * R(), 0.12 + 0.75 * v); m.setColorAt(i, k); }
  g.add(m);
  const ext = []; for (let i = 0; i < NY; i++) { const b = box(K, s * 0.84, s * 0.84, 0.14, RED, 0, 0.9); b.position.set((NX / 2 + 0.75) * s, (i - (NY - 1) / 2) * s, 0); g.add(b); ext.push(b); }
  const fr = K.frameRect(NX * s + 0.1, NY * s + 0.1, 0.02, CREAM, 0); g.add(fr);
  const B = 0.17, YT = P ? 0.85 : 1.15, YB = P ? -0.85 : -1.15, SX = P ? 0.76 : 0.68;
  const file = (bits, x, y, up) => { const q = new THREE.Group(); q.position.set(x, y, 0);
    const col = up ? CREAM : MINT; const w = up ? 3 : 2; const e = K.frameRect(w * B + 0.09, B * 1.7 + 0.09, 0.014, col, 0.7); q.add(e);
    [...bits].forEach((b, i) => { const z = box(K, B * 0.82, B * 1.6, 0.12, col, b === "1" ? 1 : 0.3, b === "1" ? 0.6 : 0.05); z.position.x = (i - (bits.length - 1) / 2) * B; q.add(z); }); h.add(q); return q; };
  const top = Array.from({ length: 8 }, (_, i) => file(i.toString(2).padStart(3, "0"), (i - 3.5) * SX, YT, true));
  const bot = ["", "0", "1", "00", "01", "10", "11"].map((b, i) => file(b, (i - 3) * SX, YB, false));
  const link = Array.from({ length: 8 }, (_, i) => { const j = Math.min(i, 6), a = top[i].position, b = bot[j].position; const t = K.tubeN([[a.x, a.y - 0.24, 0], [a.x, a.y - 0.6, 0.12], [b.x, b.y + 0.6, 0.12], [b.x, b.y + 0.24, 0]], i === 7 ? 0.032 : 0.018, i === 7 ? RED : GREY, 1, 120, 8); h.add(t); return t; });
  const setO = (q, v) => K.fade(q, v);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 0.9), big = K.prog(t, c.bigger - 0.5, 0.8), out = K.prog(t, c.eight - 0.9, 0.7, K.ease.inOut), e = K.prog(t, c.eight - 0.4, 0.5), sv = c.seven - 0.2, sh = K.prog(t, c.share - 0.3, 0.6);
    for (let i = 0; i < n; i++) { const x = i % NX, y = Math.floor(i / NX), a = K.clamp((a0 * 1.6 - rnd[i] * 0.6)); o.position.set((x - (NX - 1) / 2) * s, (y - (NY - 1) / 2) * s, 0.16 * rnd[i] * Math.sin(t * 1.3 + rnd[i] * 40)); const z = Math.max(1e-4, a * (1 - out)); o.scale.set(z, z, z); o.updateMatrix(); m.setMatrixAt(i, o.matrix); }
    m.instanceMatrix.needsUpdate = true;
    ext.forEach((b, i) => { b.material.opacity = big * (1 - out); b.position.z = 0.6 * (1 - big); b.visible = b.material.opacity > 0.01; });
    fr.children.forEach((q) => { q.material.opacity = 0.5 * a0 * (1 - out); });
    top.forEach((q, i) => setO(q, K.clamp(e * 2.4 - i * 0.18)));
    bot.forEach((q, i) => setO(q, K.prog(t, sv + i * 0.08, 0.4)));
    link.forEach((q, i) => { K.drawTube(q, i < 7 ? K.prog(t, sv + 0.6 + i * 0.09, 0.5) : sh); });
    if (sh > 0) { const pu = 1 + 0.12 * sh * Math.sin(t * 6); bot[6].scale.setScalar(pu); } else bot[6].scale.setScalar(1);
    g.rotation.y = -0.22 + 0.16 * (t / D); g.rotation.x = -0.08; h.rotation.y = 0.12 - 0.12 * (t / D);
    const u = t / D;
    cam.position.set(0, 0.2, (P ? 8.7 : 9.4) - 0.4 * u); cam.lookAt(0, 0, 0);
    K.pin("p-8", new THREE.Vector3(0, YT + 0.62, 0), cam, env, e); K.pin("p-7", new THREE.Vector3(0, YB - 0.62, 0), cam, env, K.prog(t, sv, 0.5));
    dust(t); r.render(scene, cam);
  };
}
