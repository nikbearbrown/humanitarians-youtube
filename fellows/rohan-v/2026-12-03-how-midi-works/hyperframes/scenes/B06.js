// B06 · rivals agree: two different synths (two boxes, two colours) joined by one cable; messages flow both ways once
// they share a language. On "forty" more devices join the same network (a keyboard, a laptop, a phone: plain boxes),
// and on "usb" the links brighten. No brand marks are drawn.
import { COL, stage } from "./_midi.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 36 });
  const c = env.cue, D = env.D;
  const dev = (w, h, d, hex, x, y, z) => { const m = K.glowBox(w, h, d, hex, 0.45); m.position.set(x, y, z); scene.add(m); return m; };
  const A = dev(2.0, 0.4, 1.0, 0x2e5a3a, -3.4, 0, 0), B = dev(2.0, 0.4, 1.0, 0x5a3a20, 3.4, 0, 0);
  const more = [dev(1.6, 0.25, 0.7, 0x24465a, -2.2, -1.9, 1.4), dev(1.3, 0.12, 0.9, 0x24465a, 0, -2.1, 2.0), dev(0.5, 0.06, 0.9, 0x24465a, 2.2, -1.9, 1.4)];
  const link = (a, b) => { const m = K.tubeN([a, [(a[0] + b[0]) / 2, Math.min(a[1], b[1]) - 0.5, (a[2] + b[2]) / 2], b], 0.04, 0x6fa8a0, 0.0); scene.add(m); return m; };
  const main = link([-2.4, 0, 0], [2.4, 0, 0]);
  const subs = more.map((m) => link([m.position.x, m.position.y + 0.2, m.position.z], [0, -0.35, 0.1]));
  const pulses = Array.from({ length: 6 }, (_, i) => { const s = K.glow(i % 2 ? COL.bass : COL.mel, 0.6, 0); scene.add(s); return s; });
  const subP = more.map(() => { const s = K.glow(COL.pads, 0.5, 0); scene.add(s); return s; });
  return function renderAt(t) {
    const agree = K.prog(t, c.rivals - 0.2, 1.0);
    main.material.opacity = 0.85 * agree;
    pulses.forEach((s, i) => {
      const u = ((t * 0.35 + i / pulses.length) % 1), fwd = i % 2 === 0;
      s.position.copy(main.userData.curve.getPointAt(fwd ? u : 1 - u)); s.material.opacity = 0.9 * agree * K.prog(t, c["1983"], 0.8) * Math.sin(Math.PI * u);
    });
    const grow = K.prog(t, c.forty - 0.2, 1.2, K.ease.out), bright = K.prog(t, c.usb - 0.4, 0.6);
    more.forEach((m, i) => { const g = K.prog(t, c.forty - 0.2 + 0.25 * i, 0.8, K.ease.back); m.scale.setScalar(Math.max(g, 1e-3)); m.visible = g > 0.01; });
    subs.forEach((m, i) => { m.material.opacity = (0.55 + 0.4 * bright) * K.prog(t, c.forty + 0.2 + 0.25 * i, 0.6); });
    subP.forEach((s, i) => { const u = ((t * 0.4 + i * 0.33) % 1); s.position.copy(subs[i].userData.curve.getPointAt(u)); s.material.opacity = 0.9 * grow * Math.sin(Math.PI * u); });
    A.material.emissiveIntensity = 0.45 + 0.5 * agree; B.material.emissiveIntensity = 0.45 + 0.5 * agree;
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(-14, 12, p)), rr = env.portrait ? 12.2 : 10.6;
    cam.position.set(Math.sin(a) * rr, 3.2, Math.cos(a) * rr);
    cam.lookAt(0, -0.7, 0.4);
    dust(t);
    r.render(scene, cam);
  };
}
