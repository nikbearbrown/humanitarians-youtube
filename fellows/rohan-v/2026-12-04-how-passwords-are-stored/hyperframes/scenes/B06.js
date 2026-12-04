// B06 · lessons: first the stolen field from B05, all red (LinkedIn, 2012: fast hashes, no salt), sinking away on
// "today". Then on "length" four towers rise, one per password shape in results.json length; height is the number of
// possible passwords on a log scale (each unit tenfold). Long lowercase towers over short "clever" ones.
import { COL, stage, field } from "./_pw.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 47 });
  const c = env.cue, D = env.D, LEN = env.data.len, acc = env.data.acc;
  const F = field(K, scene, 0.2);
  F.T.mesh.rotation.x = -Math.PI / 2; F.T.mesh.position.set(0, -1.6, 0);
  const tcol = { "8 lowercase": 0x5b6290, "8 any keyboard": COL.violet, "12 lowercase": COL.mint, "16 lowercase": COL.mint };
  const towers = LEN.map(([lab, lg], i) => {
    const h = (lg - 10) * 0.32;
    const m = K.glowBox(0.9, 1, 0.9, tcol[lab] || COL.blue, 0.55); m.position.set((i - 1.5) * (env.portrait ? 2.5 : 1.85), -1.6, 0); scene.add(m);
    const cap = K.glow(tcol[lab] || COL.blue, 1.3, 0); scene.add(cap);
    return { m, h, cap, lab };
  });
  const floor = K.grid(9, 18, 0x3a4170, 0.25, -1.6); scene.add(floor);
  return function renderAt(t) {
    const red = K.prog(t, c.linkedin - 0.3, 0.8), sink = K.prog(t, c.today - 0.2, 1.4, K.ease.inOut);
    for (let i = 0; i < 1024; i++) {
      if (i >= 1000 || sink >= 0.999) { F.T.set(i, 0, COL.flat); continue; }
      F.T.set(i, (0.06 + 0.12 * red) * (1 - sink), K.mix(K.mix(COL.blue, COL.flat, 0.5), COL.red, red * (acc.onlist[i] ? 1 : 0.35)), -sink * 1.5);
    }
    F.T.commit();
    floor.material.opacity = 0.25 * K.prog(t, c.length - 1.0, 0.8);
    // camera first, so the labels below are placed with this frame's view
    const p = K.prog(t, 0, D, K.ease.inOut);
    const up = K.prog(t, c.length - 0.6, 2.4, K.ease.inOut);
    const a = K.deg(K.lerp(-18, 14, p)), rr = (env.portrait ? 13.0 : 13.2);
    cam.position.set(Math.sin(a) * rr, K.lerp(4.6, 1.8, up), Math.cos(a) * rr);
    cam.lookAt(0, K.lerp(-1.6, 0.4, up), 0);
    towers.forEach((w, i) => {
      const g = K.prog(t, c.length - 0.2 + i * 0.35, 1.4, K.ease.out);
      const hh = Math.max(w.h * g, 0.001);
      w.m.scale.set(1, hh, 1); w.m.position.y = -1.6 + hh / 2; w.m.visible = g > 0.002;
      const hot = (w.lab.startsWith("12") || w.lab.startsWith("16")) ? K.prog(t, c.fifteen - 0.2, 0.8) : 0;
      w.m.material.emissiveIntensity = 0.45 + 0.9 * hot;
      w.cap.position.set(w.m.position.x, -1.6 + hh + 0.15, 0); w.cap.material.opacity = g > 0.02 ? 0.4 + 0.5 * hot : 0;
      // pinned to the tower's front bottom edge, pushed down by the label's own height: always under its tower
      K.pin("tw" + i, new THREE.Vector3(w.m.position.x, -1.6, 0.45), cam, env, K.prog(t, c.length - 0.2 + i * 0.35, 0.8), 0, env.data.pin_dy);
    });
    dust(t);
    r.render(scene, cam);
  };
}
