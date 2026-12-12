// B01 · one long spiral: the record turns; on "spiral" a lit groove traces from the edge to the label (drawn with 30
// turns; vinyl.py's 20-minute side has 667). On "wiggle" the camera dives to the edge, where a stretch of the groove is
// shown with its real sideways wiggle (scene.json lat: 40 ms of the test track, cut with RIAA; width exaggerated to be
// seen) and the needle rides it, swinging side to side with the wiggle. On "side" the camera pulls back.
import { COL, R_OUT, stage, disc, spiralPts, groovePts, needle } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 62 });
  const c = env.cue, D = env.D, lat = env.data.lat;
  const rec = disc(K, scene);
  const sp = K.tubeN(spiralPts(30, 3000, 0.01), 0.012, COL.lat, 0.9, 6000, 6); scene.add(sp);
  const X0 = R_OUT * 0.8, LEN = 1.4, AMP = 0.07;
  const gpts = groovePts(lat, null, LEN, AMP, 0, 0.02, 0).map(([x, y, z]) => [X0 + z, y, x]);     // runs along z at the edge
  const gr = K.tubeN(gpts, 0.012, COL.lat, 0.95, 800, 8); scene.add(gr);
  const curve = gr.userData.curve;
  const nd = needle(K, scene);
  return function renderAt(t) {
    rec.rotation.y = -t * 0.35;
    K.drawTube(sp, K.prog(t, c.spiral - 0.2, 2.6, K.ease.inOut));
    sp.material.opacity = 0.9 - 0.6 * K.prog(t, c.wiggle - 0.6, 0.8) + 0.5 * K.prog(t, c.turns - 0.3, 0.8) * (1 - K.prog(t, c.long + 0.6, 1.0));
    sp.rotation.y = rec.rotation.y;
    const gOn = K.prog(t, c.wiggle - 0.4, 0.8);
    K.drawTube(gr, K.prog(t, c.wiggle - 0.2, 1.4, K.ease.inOut)); gr.material.opacity = 0.95 * gOn * (1 - 0.7 * K.prog(t, c.side + 0.6, 1.2));
    // the needle rides the wiggle from "needle" on
    const u = 0.05 + 0.9 * (((t - c.needle) * 0.12) % 1 + 1) % 1;
    const p = curve.getPointAt(u);
    nd.position.set(p.x, 0.02, p.z);
    nd.visible = t > c.needle - 0.6;
    nd.scale.setScalar(K.prog(t, c.needle - 0.6, 0.6, K.ease.out) + 1e-3);
    // camera: wide -> dive to the edge on "wiggle" -> back out on "side"
    const dive = K.prog(t, c.wiggle - 0.8, 1.8, K.ease.inOut) * (1 - K.prog(t, c.side - 0.2, 2.2, K.ease.inOut));
    const wide = new THREE.Vector3(0.6, env.portrait ? 6.6 : 5.2, env.portrait ? 9.6 : 8.2);
    const near = new THREE.Vector3(X0 + 1.1, 0.85, 1.25);
    cam.position.lerpVectors(wide, near, dive);
    const look = new THREE.Vector3().lerpVectors(new THREE.Vector3(0, -0.3, 0), new THREE.Vector3(X0, 0, 0), dive);
    cam.lookAt(look);
    dust(t);
    r.render(scene, cam);
  };
}
