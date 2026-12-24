// B05 · filter it: the five wordings slide toward a filter made of known phrases. One is caught; the other four go straight through.
import { base, box, MINT, RED, PAPER } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, caught = env.data.caught;
  const g = new THREE.Group(); scene.add(g);
  const PW = P ? 3.7 : 2.3, PH = P ? 0.46 : 0.44, SY = P ? 0.66 : 0.72, X0 = P ? -2.1 : -1.45, XF = P ? 0.4 : 0.2, X1 = P ? 2.45 : 1.62;
  const mesh = new THREE.Group(); mesh.position.x = XF; g.add(mesh);
  const FH = 5 * SY + 0.1, FD = 1.7; for (let i = 0; i <= 12; i++) { const s = box(K, 0.03, FH, 0.03, MINT, 0, 0.7); s.position.z = (i / 12 - 0.5) * FD; mesh.add(s); }
  for (let i = 0; i <= 16; i++) { const s = box(K, 0.03, 0.03, FD, MINT, 0, 0.7); s.position.y = (i / 16 - 0.5) * FH; mesh.add(s); }
  const pl = caught.map((k, i) => { const q = new THREE.Group(), b = box(K, PW, PH, 0.1, 0x1b1838, 1, 0.5), f = K.frameRect(PW, PH, 0.024, 0xffffff, 1); f.position.z = 0.06; q.add(b, f); q.position.y = (2 - i) * SY; g.add(q); return { q, b, f, k }; });
  const hue = new THREE.Color();
  return function renderAt(t) {
    const u = t / D, fi = K.prog(t, c.filter - 0.3, 0.9);
    mesh.children.forEach((s) => { s.material.opacity = 0.5 * fi; }); mesh.scale.y = 0.2 + 0.8 * fi;
    pl.forEach((k, i) => {
      const a = K.prog(t, 0.4 + 0.14 * i, 0.7), t0 = k.k ? c.ignore - 0.1 : c.missed - 0.4 + (i - 1) * Math.max(0.3, (c.spanish - c.missed) / 3.2);
      const lim = k.k ? XF - PW / 2 - 0.06 : X1, go = K.prog(t, t0, k.k ? Math.max(0.5, c.caught - t0) : 1.2, K.ease.inOut), x = K.lerp(X0 - 0.35, lim, go);
      const mk = k.k ? K.prog(t, c.caught - 0.1, 0.4) : K.prog(t, t0 + 0.6, 0.4);
      k.q.position.x = x - 1.4 * (1 - a) + (k.k ? -0.12 * Math.sin(Math.PI * K.prog(t, c.caught - 0.1, 0.5)) : 0); k.q.position.z = 0.25 * Math.sin(Math.PI * go) * (k.k ? 0 : 1);
      hue.set(PAPER).lerp(new THREE.Color(k.k ? MINT : RED), mk); k.f.children.forEach((s) => { s.material.color.copy(hue); s.material.opacity = 0.9 * a; }); k.b.material.opacity = 0.92 * a;
    });
    g.rotation.y = 0.36 - 0.16 * u; g.rotation.x = 0.03;
    cam.position.set(0, 0.15, (P ? 9.3 : 9.4) - 0.3 * u); cam.lookAt(0, 0, 0);
    g.updateMatrixWorld(true);
    pl.forEach((k, i) => K.pin("p-w" + i, new THREE.Vector3(k.q.position.x, k.q.position.y, k.q.position.z + 0.1).applyMatrix4(g.matrixWorld), cam, env, K.prog(t, 0.5 + 0.14 * i, 0.6)));
    dust(t); r.render(scene, cam);
  };
}
