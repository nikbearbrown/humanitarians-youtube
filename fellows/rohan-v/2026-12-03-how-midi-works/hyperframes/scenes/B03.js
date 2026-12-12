// B03 · the wire: one MIDI cable between two boxes; bits run along it as small pulses (31,250 a second, drawn slowed).
// On "chord" the four notes of a chord leave together but travel one after another (midi.py: 0.96 / 1.92 / 2.88 /
// 3.84 ms with full 3-byte messages), each its own colour; time on the wire is stretched about 600 times to be seen.
import { COL, stage } from "./_midi.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 33 });
  const c = env.cue, D = env.D, arrive = env.data.arrive;
  const A = K.glowBox(1.3, 0.5, 1.0, 0x2e6a5e, 0.7), B = K.glowBox(1.3, 0.5, 1.0, 0x6a4a2e, 0.7);
  A.position.set(-3.9, 0, 0); B.position.set(3.9, 0, 0); scene.add(A, B);
  const pts = []; for (let i = 0; i <= 40; i++) { const x = -3.7 + 7.4 * i / 40; pts.push([x, -0.25 - 0.55 * Math.sin(Math.PI * i / 40), 0]); }
  const cable = K.tubeN(pts, 0.06, 0x3c6f68, 0.9); scene.add(cable);
  const curve = cable.userData.curve;
  const bits = Array.from({ length: 24 }, () => { const s = K.glow(0xbfe8e0, 0.28, 0); scene.add(s); return s; });
  const cols = [COL.mel, COL.bass, COL.pads, COL.drums];
  const packs = cols.map((h) => { const g = new THREE.Group(); g.add(K.glowBox(0.42, 0.22, 0.22, h, 1.5)); g.add(K.glow(h, 1.1, 0.8)); scene.add(g); return g; });
  const lamps = cols.map((h, i) => { const s = K.glow(h, 0.9, 0); s.position.set(4.0 + 0.0 * i, 0.55 + 0.32 * i, 0.4); scene.add(s); return s; });
  const STRETCH = 0.6;                                // seconds of film per millisecond on the wire
  return function renderAt(t) {
    // the idle bit stream
    const on = K.prog(t, c.bits - 0.4, 0.6) * (1 - K.prog(t, c.chord - 0.6, 0.5));
    bits.forEach((s, i) => { const u = ((t * 0.22 + i / bits.length) % 1); s.position.copy(curve.getPointAt(u)); s.material.opacity = 0.8 * on * Math.sin(Math.PI * u); });
    // the chord: all pressed at once, each needs its own slot on the wire
    const tc = c.chord + 0.4;
    packs.forEach((g, i) => {
      const t0 = tc + (i === 0 ? 0 : arrive[i - 1]) * STRETCH, t1 = tc + arrive[i] * STRETCH;
      const u = K.clamp((t - t0) / (t1 - t0));
      g.visible = t >= tc - 0.2 && t < t1 + 0.05;
      const wait = t < t0;
      g.position.copy(wait ? new THREE.Vector3(-3.6, 0.45 + 0.3 * i, 0) : curve.getPointAt(u));
      lamps[i].material.opacity = t >= t1 ? 0.95 : 0;
    });
    const p = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(-12, 10, p)), rr = env.portrait ? 11.5 : 10.2;
    cam.position.set(Math.sin(a) * rr, 2.6 - 0.6 * p, Math.cos(a) * rr);
    cam.lookAt(0, -0.1, 0);
    dust(t);
    r.render(scene, cam);
  };
}
