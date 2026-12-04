// B05 · listen: the needle in the groove (scene.json lat, looped) while vinyl.py's two clips play (flat.wav, then
// riaa.wav, 6 s each). Hiss grains swarm the needle while a clip plays: bright during NO CURVE, 11 dB quieter (amplitude
// × 0.28) during WITH RIAA. The groove glows in the colour of the clip playing.
import { COL, stage, groovePts, needle } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 66 });
  const D = env.D, win = env.data.win, lat = env.data.lat;
  const loop = lat.concat(lat.slice().reverse()).concat(lat).concat(lat.slice().reverse());
  const LEN = 9.0, AMP = 0.28;
  const gr = K.tubeN(groovePts(loop, null, LEN, AMP), 0.03, COL.groove, 0.9, 1600, 8); scene.add(gr);
  const curve = gr.userData.curve;
  const nd = needle(K, scene); nd.scale.setScalar(1.6);
  const R = K.rng(9601);
  const grains = Array.from({ length: 160 }, () => { const s = K.glow(COL.hiss, 0.08 + 0.1 * R(), 0); scene.add(s); return { s, a: R() * 6.28, rr: 0.15 + 1.4 * R(), y: R() * 1.2, f: 4 + 8 * R() }; });
  const quiet = Math.pow(10, -11 / 20);
  return function renderAt(t) {
    let k = -1; win.forEach((w, i) => { if (t >= w.from && t < w.to) k = i; });
    const env0 = k >= 0 ? K.clamp(Math.min(t - win[k].from, win[k].to - t) / 0.3) : 0;
    const u = K.clamp(0.08 + 0.84 * (t / D));
    const p = curve.getPointAt(u); nd.position.copy(p);
    gr.material.color.setHex(k === 1 ? COL.play : k === 0 ? 0xe8dccb : COL.groove);
    const lvl = env0 * (k === 1 ? quiet : 1);
    grains.forEach((g) => {
      const a = g.a + t * 0.6;
      g.s.position.set(p.x + Math.cos(a) * g.rr, p.y + 0.05 + g.y * 0.6, p.z + Math.sin(a) * g.rr);
      g.s.material.opacity = lvl * (0.45 + 0.55 * Math.abs(Math.sin(t * g.f + g.a)));
    });
    cam.position.set(p.x + 2.4, 2.0, env.portrait ? 5.6 : 4.6);
    cam.lookAt(p.x + 0.3, 0, 0);
    dust(t);
    r.render(scene, cam);
  };
}
