// B06 · gloves and pens: three things on the glass and the signal each one makes underneath (pillar height = signal against a
// bare fingertip, from touchscreen.py). The conductive thread then links the gloved finger to the glass.
import { base, bar, AMBER, RED, WHITE, TEAL } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data, SX = P ? 2.15 : 1.72, H = 1.7;
  const plate = new THREE.Mesh(new THREE.BoxGeometry(SX * 3 + 0.4, 0.14, 1.9), new THREE.MeshPhysicalMaterial({ color: 0x86aed6, transparent: true, opacity: 0.22, roughness: 0.1, depthWrite: false }));
  scene.add(plate); const edge = K.slab(SX * 3 + 0.4, 0.03, 0xd8ecff, 0.6); edge.position.set(0, 0.07, 0.96); scene.add(edge);
  const dome = (color, rad, len) => { const m = new THREE.Mesh(new THREE.CapsuleGeometry(rad, len, 24, 48), new THREE.MeshPhysicalMaterial({ color, emissive: color, emissiveIntensity: 0.12, roughness: 0.45, clearcoat: 0.4, transparent: true, opacity: 0 })); return m; };
  const st = [-SX, 0, SX].map((x) => { const g = new THREE.Group(); g.position.x = x; scene.add(g); return g; });
  const f0 = dome(0xffb454, 0.5, 1.3), f1 = dome(0xffb454, 0.5, 1.3), cloth = dome(0x8b97a8, 0.66, 1.0);
  const pen = new THREE.Group(), body = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.17, 1.9, 32), new THREE.MeshPhysicalMaterial({ color: 0x9fb3cc, emissive: 0x9fb3cc, emissiveIntensity: 0.18, roughness: 0.3, clearcoat: 1, transparent: true, opacity: 0 })),
    nib = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.45, 32), body.material); nib.rotation.x = Math.PI; nib.position.y = -1.17; pen.add(body, nib); pen.rotation.z = -0.12;
  st[0].add(f0); st[1].add(f1, cloth); st[2].add(pen); cloth.material.depthWrite = false; cloth.material.side = THREE.FrontSide;
  const pillar = (g, col) => { const b = bar(K, 0.85, 1, 0.85, col, 0, 0.55); b.geometry.translate(0, 0.5, 0); b.position.y = -0.12 - H; g.add(b);
    const o = K.frameRect(0.85, H, 0.02, 0xb9c7d8, 0); o.position.set(0, -0.12 - H / 2, 0.43); g.add(o); return { b, o }; };
  const pl = [pillar(st[0], AMBER), pillar(st[1], AMBER), pillar(st[2], RED)];
  const thr = []; for (let i = 0; i < 7; i++) { const x = (i - 3) * 0.12; const m = K.tubeN([[x, 0.09, 0.45], [x * 1.2 + 0.05, 0.22, 0.62], [x * 1.05 - 0.04, 0.38, 0.6], [x, 0.56, 0.5]], 0.017, 0xffe0a8, 1, 80, 8); st[1].add(m); thr.push(m); }
  return function renderAt(t) {
    const land = (t0) => K.prog(t, t0, 0.8, K.ease.inOut), a = land(0.3), b = land(c.gloves - 0.5), p = land(c.pen - 0.4), th = K.prog(t, c.thread - 0.2, 0.9, K.ease.inOut), lk = K.prog(t, c.links - 0.3, 0.9, K.ease.inOut);
    f0.position.y = 0.09 + 1.15 + 1.6 * (1 - a); f0.material.opacity = 0.95 * a;
    f1.position.y = 0.27 + 1.15 + 1.6 * (1 - b); f1.material.opacity = 0.95 * b; cloth.position.y = 0.09 + 1.16 + 1.6 * (1 - b); cloth.material.opacity = 0.42 * b;
    pen.position.set(0.14, 0.09 + 1.39 + 1.6 * (1 - p), 0); body.material.opacity = p;
    const v = [a, d.glove * K.prog(t, c.one - 0.2, 1.0) + (Math.min(1, d.tip) - d.glove) * lk, d.pen];
    pl.forEach((q, i) => { const on = [a, b, p][i], h = Math.max(0.012, v[i] * H); q.b.scale.y = h; q.b.material.opacity = 0.85 * on; q.o.children.forEach((s) => { s.material.opacity = 0.5 * on; }); });
    thr.forEach((m) => { K.drawTube(m, th); m.material.opacity = 0.7 + 0.3 * Math.sin(t * 5); });
    const u = t / D;
    cam.position.set(0.9 - 1.5 * u, 1.35, (P ? 10.2 : 10.6) - 0.5 * u); cam.lookAt(0, P ? 0.08 : 0.12, 0);
    ["p-bare", "p-glove", "p-pen"].forEach((id, i) => K.pin(id, new THREE.Vector3((i - 1) * SX, -0.12 - H - 0.32, 0.4), cam, env, [a, b, p][i]));
    dust(t); r.render(scene, cam);
  };
}
