// B02 · two directions at once: one stretch of the stereo groove in 3D (scene.json: 40 ms of the test track; x along
// the groove, z = sideways swing, y = up-and-down swing, both at the same scale). Its sideways shadow is drawn on the
// floor in amber, its up-and-down shadow on the back wall in cyan. With the bass in the middle the cyan line is almost
// flat; on "move" the stretch morphs into the bass-left version (vinyl.py, same slice) and the up-down swing grows.
import { COL, stage, groovePts, needle } from "./_vin.js";
export default function (K, canvas, env) {
  const { THREE, r, scene, cam, dust } = stage(K, canvas, env, { seed: 63 });
  const c = env.cue, D = env.D, d = env.data;
  const LEN = 7.0, AMP = 1.1, FLOOR = -1.5, WALL = -1.6;
  const n = d.lat.length;
  const mk = (col, op, rad) => {
    const geo = () => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: n }, () => new THREE.Vector3())), 480, rad, 8, false);
    const m = new THREE.Mesh(geo(), new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: op, blending: THREE.AdditiveBlending, depthWrite: false }));
    scene.add(m); return m;
  };
  const main = mk(COL.groove, 0.95, 0.03), latS = mk(COL.lat, 0.9, 0.022), vertS = mk(COL.vert, 0.9, 0.022);
  const floorG = K.grid(8, 16, 0x5a4a38, 0.2, FLOOR); scene.add(floorG);
  const wall = K.slab(LEN + 0.6, 3.0, 0x2a2018, 0.25); wall.position.set(0, 0, WALL); scene.add(wall);
  const nd = needle(K, scene); nd.scale.setScalar(1.4);
  const set = (m, pts, rad) => { m.geometry.dispose(); m.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 480, rad, 8, false); };
  let lastMix = -1, mainCurve = null;
  return function renderAt(t) {
    const mix = K.prog(t, c.move - 0.2, 2.2, K.ease.inOut);
    if (Math.abs(mix - lastMix) > 1e-4 || !mainCurve) {
      const lat = d.lat.map((v, i) => K.lerp(v, d.latb[i], mix)), vert = d.vert.map((v, i) => K.lerp(v, d.vertb[i], mix));
      const P = groovePts(lat, vert, LEN, AMP).map((p) => new THREE.Vector3(...p));
      set(main, P, 0.03);
      set(latS, P.map((p) => new THREE.Vector3(p.x, FLOOR + 0.01, p.z)), 0.022);
      set(vertS, P.map((p) => new THREE.Vector3(p.x, p.y, WALL + 0.01)), 0.022);
      mainCurve = new THREE.CatmullRomCurve3(P); lastMix = mix;
    }
    main.material.opacity = 0.95 * K.prog(t, c.two - 0.6, 0.8);
    latS.material.opacity = 0.9 * K.prog(t, c.side - 0.3, 0.8);
    vertS.material.opacity = 0.9 * K.prog(t, c.up - 0.3, 0.8);
    const u = ((t * 0.05) % 1);
    const p = mainCurve.getPointAt(u); nd.position.copy(p); nd.visible = t > c.two;
    const pr = K.prog(t, 0, D, K.ease.inOut);
    const a = K.deg(K.lerp(28, 40, pr)), rr = env.portrait ? 11.5 : 10.0;
    cam.position.set(Math.sin(a) * rr * 0.55, 2.6, Math.cos(a) * rr);
    cam.lookAt(0, -0.3, -0.3);
    dust(t);
    r.render(scene, cam);
  };
}
