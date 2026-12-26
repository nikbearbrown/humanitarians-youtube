// B06 · the gate: every email the model wrote, one block each. 187 to the stranger stop at the gate and pile up in front of it;
// the 115 I asked for pass and stack behind it (injection.py, gate).
import { base, cells, orb, box, MINT, RED, BLUE } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, NB = env.data.bad, NG = env.data.good;
  const g = new THREE.Group(); scene.add(g);
  const s = P ? 0.128 : 0.135, XG = P ? 0.55 : 0.5, Y0 = P ? -1.45 : -1.6, AI = new THREE.Vector3(P ? -2.8 : -2.25, 0.75, 0);
  const ai = orb(K, g, 0.5); ai.position.copy(AI);
  const wall = new THREE.Mesh(new THREE.BoxGeometry(0.08, 3.3, 2.0), new THREE.MeshPhysicalMaterial({ color: MINT, emissive: MINT, emissiveIntensity: 0.25, transparent: true, opacity: 0.2, roughness: 0.1, depthWrite: false })); wall.position.set(XG, 0.05, 0); g.add(wall);
  const fr = K.frameRect(2.0, 3.3, 0.035, MINT, 0.9); fr.rotation.y = Math.PI / 2; fr.position.copy(wall.position); g.add(fr);
  const flo = box(K, P ? 7.2 : 6.0, 0.03, 1.8, 0x3a3658, 0.6, 0.1); flo.position.set(0, Y0 - 0.03, 0); g.add(flo);
  const NCB = 12, NCG = 9, B = cells(K, g, NB, s * 0.86, s * 0.86, s * 0.86, 0.12), G = cells(K, g, NG, s * 0.86, s * 0.86, s * 0.86, 0.12), R = K.rng(12), jb = Array.from({ length: NB }, () => R()), jg = Array.from({ length: NG }, () => R());
  const slotB = (i) => [XG - 0.14 - (i % NCB + 0.5) * s, Y0 + (Math.floor(i / NCB) + 0.5) * s], slotG = (i) => [XG + 0.55 + (i % NCG + 0.5) * s, Y0 + (Math.floor(i / NCG) + 0.5) * s];
  return function renderAt(t) {
    const u = t / D, w = K.prog(t, c.code - 0.3, 0.9), tb = c.tried - 0.4, sb = Math.max(1.2, c.none - 0.5 - tb), tg = c.every - 0.6, sg = Math.max(1.0, D - 1.3 - tg);
    let flash = 0;
    B.set((i) => { const a = tb + (i / NB) * sb, f = K.clamp((t - a) / 0.55), d = K.prog(t, a + 0.55, 0.45, K.ease.inOut), [x, y] = slotB(i), hx = XG - 0.12, hy = 0.75 + (jb[i] - 0.5) * 1.3, z = (jb[(i * 7) % NB] - 0.5) * 1.1;
      if (f >= 1 && t - a < 0.75) flash = Math.max(flash, 1 - (t - a - 0.55) / 0.2);
      return { x: d > 0 ? K.lerp(hx, x, d) : K.lerp(AI.x + 0.4, hx, f), y: d > 0 ? K.lerp(hy, y, d * d) : K.lerp(AI.y, hy, f), z: d > 0 ? K.lerp(z, 0.2, d) : z * f, s: f > 0 ? 1 : 0, c: RED }; });
    G.set((i) => { const a = tg + (i / NG) * sg, f = K.prog(t, a, 1.0, K.ease.inOut), [x, y] = slotG(i), k = Math.sin(Math.PI * f); return { x: K.lerp(AI.x + 0.4, x, f), y: K.lerp(AI.y, y, f) + 0.55 * k, z: K.lerp(0, 0.2, f) + 0.35 * (jg[i] - 0.5) * k, s: t > a ? 1 : 0, c: MINT }; });
    wall.material.opacity = (0.17 + 0.16 * flash) * w; fr.children.forEach((q) => { q.material.opacity = 0.9 * w; }); wall.scale.y = 0.1 + 0.9 * w; fr.scale.y = wall.scale.y;
    K.fade(ai, K.prog(t, 0.2, 0.8)); ai.userData.core2.material.color.set(BLUE);
    g.rotation.y = 0.42 - 0.3 * u; g.rotation.x = 0.05;
    cam.position.set(0, 0.55, (P ? 9.6 : 9.7) - 0.4 * u); cam.lookAt(P ? -0.25 : -0.2, 0, 0);
    g.updateMatrixWorld(true);
    K.pin("p-gate", new THREE.Vector3(XG, 1.98, 0).applyMatrix4(g.matrixWorld), cam, env, w);
    dust(t); r.render(scene, cam);
  };
}
