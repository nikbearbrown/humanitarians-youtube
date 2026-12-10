// B06 · slower near the label: the record seen from above, turning at one steady speed. Two marks ride it, one at the
// outside edge (146 mm, amber) and one by the label (60.3 mm, cyan); each leaves a trail of the same angle in the same
// time, so the outer trail is longer: 0.51 vs 0.21 m/s (results.json spiral, ratio 2.42). On "squeezed" one wiggle of a
// 1 kHz tone is laid beside each: the same three cycles fill 0.51 mm outside and 0.21 mm inside (drawn to that ratio).
import { COL, R_OUT, R_IN, stage, disc } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 67 });
  const c = env.cue, D = env.D, ratio = env.data.ratio;
  const rec = disc(K, scene); rec.material[1].emissiveIntensity = 1.3;   // seen from above: light the grooves
  const ro = R_OUT * 0.94, ri = R_IN * 1.06;
  const mO = K.glow(COL.lat, 0.9, 0), mI = K.glow(COL.vert, 0.9, 0); scene.add(mO, mI);
  const tO = K.trail(80, COL.lat, 0.95), tI = K.trail(80, COL.vert, 0.95); scene.add(tO, tI);
  const W = 1.0, wave = (len, y, x0) => { const p = []; for (let i = 0; i <= 120; i++) { const u = i / 120; p.push([x0 + len * u, y, 0.2 * Math.sin(3 * 2 * Math.PI * u)]); } return p; };
  const wO = K.tubeN(wave(3.4, 0.06, -1.7), 0.04, COL.lat, 0.95, 300, 8), wI = K.tubeN(wave(3.4 / ratio, 0.06, -1.7 / ratio), 0.04, COL.vert, 0.95, 300, 8);
  const gO = new THREE.Group(), gI = new THREE.Group(); gO.add(wO); gI.add(wI); scene.add(gO, gI);
  const SPIN = 0.55;                                   // radians a second, drawn (33⅓ rpm would be 3.5)
  return function renderAt(t) {
    const ang = -t * SPIN;
    rec.rotation.y = ang;
    const on = K.prog(t, c.label - 0.4, 0.8);
    const put = (m, tr, rr, show) => {
      const pts = [];
      for (let j = 0; j < 80; j++) { const a = (t - (79 - j) * 0.02) * SPIN; pts.push(new THREE.Vector3(rr * Math.cos(a), 0.03, rr * Math.sin(a))); }
      m.position.copy(pts[79]); m.material.opacity = show * 0.95; tr.userData.set(pts); tr.visible = show > 0.01;
    };
    put(mO, tO, ro, on * K.prog(t, c.out - 0.6, 0.6) + (t < c.out - 0.6 ? on * 0.6 : 0));
    put(mI, tI, ri, on * K.prog(t, c.in - 0.6, 0.6) + (t < c.in - 0.6 ? on * 0.6 : 0));
    const sq = K.prog(t, c.squeezed - 0.4, 1.4, K.ease.out);
    gO.position.set(0, 0.25, -4.0); gI.position.set(0, 0.25, -3.3);
    K.drawTube(wO, sq); K.drawTube(wI, sq);
    const p = K.prog(t, 0, D, K.ease.inOut), lift = K.prog(t, c.squeezed - 1.0, 2.0, K.ease.inOut);
    cam.position.set(0.6, (env.portrait ? 10.4 : 8.8) - 1.4 * lift, (env.portrait ? 4.0 : 3.6) + 1.2 * lift + 0.4 * p);
    cam.lookAt(0, 0, K.lerp(0, -1.0, lift));
    dust(t);
    r.render(scene, cam);
  };
}
