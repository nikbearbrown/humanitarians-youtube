// B02 · the keys: each device makes a pair; the public ones go up to the shared box and come down on the other side;
// own private + other public make the same gold secret on both, and a locked beam joins them.
import { base, box, phone, computer, key, AMBER, SKY, GOLD, GREEN, PALE } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K, { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, g = new THREE.Group(); scene.add(g);
  const E = P ? 2.55 : 2.1, DY = -0.95, BY = 1.15, S = [-1, 1];
  const dev = [phone(K, g, 1.0), computer(K, g, 1.0)]; dev[0].position.set(-E, DY, 0); dev[1].position.set(E, DY + 0.05, 0);
  // the drop box: an open tray
  const tray = new THREE.Group(); g.add(tray); tray.position.set(0, BY, 0);
  const W = 1.9, H = 0.62, Z = 0.8, em = 0.3;
  for (const [w, h, d, x, y, z] of [[W, 0.05, Z, 0, -H / 2, 0], [0.05, H, Z, -W / 2, 0, 0], [0.05, H, Z, W / 2, 0, 0], [W, H, 0.05, 0, 0, -Z / 2]]) { const b = box(K, w, h, d, 0x50708a, em); b.position.set(x, y, z); tray.add(b); }
  const lip = box(K, W, 0.16, 0.05, 0x6b93b3, 0.4); lip.position.set(0, -H / 2 + 0.08, Z / 2); tray.add(lip);
  const col = [AMBER, SKY], priv = S.map((_, i) => key(K, g, col[i], 0.95, 0.8)), pub = S.map((_, i) => key(K, g, col[i], 0.95, 0.35)), copy = S.map((_, i) => key(K, g, col[i], 0.95, 0.35));
  const sec = S.map(() => key(K, g, GOLD, 1.25, 1.0)), shell = S.map((_, i) => { const q = K.rimSphere(0.5, 0x0c1a26, col[i]); q.userData.core.material.opacity = 0.18; q.userData.core.material.depthWrite = false; g.add(q); return q; });
  const beam = K.tube([[-E + 0.6, DY, 0], [0, DY + 0.06, 0], [E - 0.85, DY, 0]], 0.05, GOLD, 0.9), pulse = [0, 1, 2, 3].map(() => { const b = box(K, 0.17, 0.17, 0.17, GOLD, 0.8); g.add(b); return b; }); g.add(beam);
  const home = (i) => [S[i] * (E - (P ? 1.15 : 1.0)) , DY + 1.15, 0.35];
  return function renderAt(t) {
    const u = t / D, mk = K.prog(t, c.pair - 0.4, 0.7, K.ease.back), up = K.prog(t, c.public + 0.2, 1.4, K.ease.inOut), dn = K.prog(t, c.mix - 0.5, 1.3, K.ease.inOut), mix = K.prog(t, c.same - 0.5, 0.8, K.ease.inOut), lk = K.prog(t, c.locks - 0.1, 0.9);
    S.forEach((sg, i) => {
      const px = S[i] * E, hx = sg * (E - 0.02), hy = DY + 1.18;                       // private key floats above its own device, in a glass shell
      priv[i].position.set(K.lerp(px, hx, mk), K.lerp(DY, hy, mk), 0.1); priv[i].scale.setScalar(0.95 * mk * (1 - mix) + 1e-4); priv[i].rotation.set(0, 0.5 * Math.sin(t * 0.9 + i), 0.15);
      const safe = K.prog(t, c.private - 0.2, 0.6) * (1 - 0.9 * mix); shell[i].position.copy(priv[i].position); shell[i].scale.setScalar(Math.max(1e-3, safe)); shell[i].userData.rim.material.uniforms.k.value = 1.3;
      const [ax, ay] = [sg * (E - (P ? 1.25 : 1.05)), DY + 0.75], bx = sg * 0.42, by = BY - 0.02;
      const rise = Math.sin(Math.PI * up) * 0.35;
      pub[i].position.set(K.lerp(K.lerp(px, ax, mk), bx, up), K.lerp(K.lerp(DY, ay, mk), by, up) + rise, 0.15); pub[i].scale.setScalar(0.95 * mk + 1e-4); pub[i].rotation.set(0, 0.4 * Math.sin(t * 0.8 + 2 * i), 0);
      const ox = -sg * (E - 0.02), oy = DY + 1.18;                                      // a copy of the public key comes down to the other device
      copy[i].position.set(K.lerp(bx, ox - Math.sign(ox) * 0.85 * (1 - mix), dn), K.lerp(by, oy - 0.25 * (1 - mix), dn), 0.3); copy[i].scale.setScalar((t > c.mix - 0.5 ? 0.95 : 0) * (1 - mix) + 1e-4);
      sec[i].position.set(hx, hy, 0.2); sec[i].scale.setScalar(1.25 * K.prog(t, c.same - 0.1, 0.7, K.ease.back) + 1e-4); sec[i].rotation.set(0, 0.55 * Math.sin(t * 0.9), 0.15);
    });
    beam.material.opacity = 0.75 * lk; beam.visible = lk > 0.01;
    pulse.forEach((b, k) => { const f = ((t * 0.45 + k / 4) % 1), d = k % 2 ? 1 - f : f; b.position.set(K.lerp(-E + 0.7, E - 0.95, d), DY + 0.03, 0.02); b.rotation.set(t, t * 0.7, 0); b.scale.setScalar(lk * Math.sin(Math.PI * f) ** 0.5 + 1e-4); });
    g.rotation.y = -0.18 + 0.32 * u; g.rotation.x = 0.06;
    cam.position.set(0, 0.35, (P ? 9.6 : 9.8) - 0.5 * u); cam.lookAt(0, 0.05, 0); g.updateMatrixWorld(true);
    const at = (x, y) => new THREE.Vector3(x, y, 0).applyMatrix4(g.matrixWorld), a = K.prog(t, 0.3, 0.6);
    K.pin("p-box", at(0, BY + 0.62), cam, env, K.prog(t, c.box - 0.4, 0.5)); K.pin("p-a", at(-E, DY - 0.86), cam, env, a); K.pin("p-b", at(E, DY - 0.86), cam, env, a);
    dust(t); r.render(scene, cam);
  };
}
