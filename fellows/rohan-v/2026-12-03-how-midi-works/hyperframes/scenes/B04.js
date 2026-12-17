// B04 · edits: the first 200 bytes of tune.mid as tiles (height = the byte's value). On "tempo" the three tempo bytes
// (07 A1 20 = 500,000 µs a beat) light amber and on "three" change to 05 B8 D8 (375,000 µs = 160 BPM); on "swap" the
// melody's program byte lights lime and changes from 4 to 81. Nothing else in the file moves.
import { COL, stage } from "./_midi.js";
export default function (K, canvas, env) {
  const { r, scene, cam, dust } = stage(K, canvas, env, { seed: 34 });
  const c = env.cue, D = env.D, B = env.data.bytes, TA = env.data.tempo_at, PA = env.data.prog_at;
  const n = 15, T = K.tiles(scene, n, 0.34, 0.06, { rough: 0.35 });
  const base = (v) => 0.04 + (v / 255) * 1.1;
  return function renderAt(t) {
    const hiT = K.prog(t, c.tempo, 0.5), chT = K.prog(t, c.three - 0.3, 0.6, K.ease.inOut);
    const hiP = K.prog(t, c.swap, 0.5), chP = K.prog(t, c.one - 0.3, 0.6, K.ease.inOut);
    const intro = (i) => K.prog(t, 0.2 + (i / B.length) * 1.4, 0.5, K.ease.back);
    for (let i = 0; i < n * n; i++) {
      if (i >= B.length) { T.set(i, 0); continue; }
      let v = B[i], col = K.mix(0x2d5a54, 0xbfe8e0, v / 255), lift = 0;
      if (i >= TA && i < TA + 3) {
        v = K.lerp(B[i], env.data.new_t[i - TA], chT);
        col = K.mix(col, COL.amber, hiT); lift = 0.25 * hiT * (1 - 0.5 * hiP);
      } else if (i === PA) {
        v = K.lerp(B[i], env.data.new_p, chP);
        col = K.mix(col, COL.mel, hiP); lift = 0.25 * hiP;
      } else col = K.mix(col, 0x18302d, 0.5 * Math.max(hiT, hiP));
      T.set(i, Math.max(base(v) * intro(i), 1e-4), col, lift);
    }
    T.commit();
    T.mesh.rotation.set(0, 0, 0);
    const p = K.prog(t, 0, D, K.ease.inOut);
    const tilt = K.deg(K.lerp(40, 30, p)), spin = K.deg(K.lerp(-16, 14, p)), dist = env.portrait ? 9.4 : 8.6;
    cam.up.set(0, 0, 1);
    cam.position.set(Math.sin(spin) * Math.sin(tilt) * dist, -Math.cos(spin) * Math.sin(tilt) * dist, Math.cos(tilt) * dist);
    cam.lookAt(0, 0, 0.3);
    dust(t);
    r.render(scene, cam);
  };
}
