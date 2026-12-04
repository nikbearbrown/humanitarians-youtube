// B01 · messages: a two-octave keyboard. On "press" middle C (key 60) goes down and lights; its message leaves as three
// glowing bytes, one per cue (note on = amber, which key = lime, how hard = sky), along a wire to the right.
// On "off" the key comes back up and a note-off message (rose) follows.
import { COL, stage, keyboard } from "./_midi.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 31 });
  const c = env.cue, D = env.D;
  const kb = keyboard(K, scene, 48, 72, 0.36);
  const key = kb.keys[60];
  const wire = K.tubeN([[key.x, 0.2, -1.0], [key.x + 1.2, 0.5, -1.6], [3.4, 0.8, -1.8], [5.6, 0.8, -1.8]], 0.025, 0x6fa8a0, 0.5);
  scene.add(wire);
  const curve = wire.userData.curve;
  const mk = (hex) => { const g = new THREE.Group(); const b = K.glowBox(0.34, 0.34, 0.34, hex, 1.4); g.add(b); g.add(K.glow(hex, 1.4, 0.7)); scene.add(g); return g; };
  const bytes = [[c.on, mk(COL.amber)], [c.which, mk(COL.mel)], [c.hard, mk(COL.pads)]];
  const offB = mk(COL.drums);
  const halo = K.glow(COL.mel, 2.2, 0); scene.add(halo);
  const fly = (g, t0, t) => {
    const p = K.prog(t, t0, 2.6, K.ease.inOut);
    g.visible = t >= t0 - 0.05 && p < 0.999;
    const s = K.prog(t, t0 - 0.05, 0.3, K.ease.back);
    g.scale.setScalar(Math.max(s, 1e-3));
    g.position.copy(curve.getPointAt(Math.min(p, 1)));
  };
  return function renderAt(t) {
    const down = K.prog(t, c.press - 0.1, 0.18) * (1 - K.prog(t, c.off - 0.1, 0.25));
    key.mesh.position.y = -0.09 * down;
    key.mesh.material.emissive.setHex(COL.mel); key.mesh.material.emissiveIntensity = 0.9 * down;
    halo.position.set(key.x, 0.4, 0.2); halo.material.opacity = 0.7 * down;
    bytes.forEach(([t0, g]) => fly(g, t0, t));
    fly(offB, c.off, t);
    wire.material.opacity = 0.25 + 0.35 * K.prog(t, c.three - 0.4, 0.6);
    // camera: low over the keys, easing round toward the wire as the bytes leave
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(-18, 14, p)), rr = env.portrait ? 7.6 : 7.0;
    cam.position.set(0.4 + Math.sin(a) * rr, 3.6 - 0.6 * p, Math.cos(a) * rr);
    cam.lookAt(0.9, 0.1, -0.6);
    dust(t);
    r.render(scene, cam);
  };
}
