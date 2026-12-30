// B02 · the finger: a slice through one crossing. Field lines are touchscreen.py's own (traced through the solved field):
// untouched they arc from the row back to the column; under a fingertip, most of them end on the finger.
import { base, bar, TEAL, VIOLET, AMBER } from "./_ts.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const X = (x) => x * 0.92, Y = (z) => (z <= d.top ? z * 1.75 : d.top * 1.75 + (z - d.top) * 0.72);    // the thin layers are stretched upward
  const DEP = 2.6;
  const row = bar(K, 10, 0.12, DEP, TEAL, 0.75, 0.8); row.position.set(0, Y(d.row) - 0.06, -DEP / 2 + 0.3); scene.add(row);
  const col = bar(K, X(d.cw), Y(d.col[1]) - Y(d.col[0]) + 0.05, DEP, VIOLET, 0.95, 0.9); col.position.set(0, Y((d.col[0] + d.col[1]) / 2), -DEP / 2 + 0.3); scene.add(col);
  const gy0 = Y(d.col[1] + 0.1), gy1 = Y(d.top);
  const glass = new THREE.Mesh(new THREE.BoxGeometry(10, gy1 - gy0, DEP), new THREE.MeshBasicMaterial({ color: 0x9cc4ea, transparent: true, opacity: 0.1, depthWrite: false }));
  glass.position.set(0, (gy0 + gy1) / 2, -DEP / 2 + 0.3); scene.add(glass);
  const rim = K.slab(10, 0.03, 0xd8ecff, 0.7); rim.position.set(0, gy1, 0.31); scene.add(rim);
  const mk = (L, on) => L.filter((l) => l.pts.length > 3).map((l) => {
    const pts = l.pts.filter((p) => Math.abs(p[0]) < 5.6 && Y(p[1]) < 6.4).map((p) => [X(p[0]), Y(p[1]), 0.32]);
    const m = K.tubeN(pts, 0.026, l.end === "finger" ? AMBER : TEAL, 0.95, 160, 8); scene.add(m); return m;
  });
  const off = mk(d.off), on = mk(d.on);
  // the fingertip: a dome pressed flat over its contact patch (radius a), standing on the glass
  const prof = [[0.001, 0], [X(d.a), 0]], cc = Math.sqrt(d.R * d.R - d.a * d.a);
  for (let i = 1; i <= 24; i++) { const z = (i / 24) * cc; prof.push([X(Math.sqrt(d.R * d.R - (z - cc) * (z - cc))), z * 0.72]); }
  const fing = new THREE.Mesh(new THREE.LatheGeometry(prof.map((p) => new THREE.Vector2(p[0], p[1])), 96), new THREE.ShaderMaterial({
    uniforms: { c: { value: new THREE.Color(AMBER) }, k: { value: 0 } },
    vertexShader: "varying vec3 vN; varying vec3 vV; void main(){ vec4 mv = modelViewMatrix*vec4(position,1.0); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }",
    fragmentShader: "uniform vec3 c; uniform float k; varying vec3 vN; varying vec3 vV; void main(){ float f = 0.13 + 0.75*pow(1.0-abs(dot(normalize(vN),normalize(vV))), 2.2); gl_FragColor = vec4(c*f*k, f*k); }",
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide }));
  scene.add(fing);
  const pad = K.slab(2 * X(d.a), 0.06, AMBER, 0); pad.position.set(0, gy1 + 0.02, 0.33); scene.add(pad);
  return function renderAt(t) {
    const a0 = K.prog(t, 0.2, 1.4, K.ease.inOut), dn = K.prog(t, c.close - 0.3, 1.1, K.ease.inOut), sw = K.prog(t, c.close + 0.25, 0.8, K.ease.inOut);
    off.forEach((m, i) => { K.drawTube(m, a0); m.material.opacity = 0.95 * (1 - sw); });
    on.forEach((m) => { K.drawTube(m, 1); m.material.opacity = 0.95 * sw; m.visible = sw > 0.01; });
    fing.position.set(0, gy1 + 3.4 * (1 - dn), 0); fing.material.uniforms.k.value = 0.95 * K.prog(t, c.conducts - 0.8, 0.8);
    pad.material.opacity = 0.7 * sw * (0.8 + 0.2 * Math.sin(t * 3));
    const u = t / D;
    cam.position.set(1.7 - 0.9 * u, 3.3, (P ? 9.6 : 10.2) - 0.7 * u); cam.lookAt(0, P ? 2.0 : 2.25, 0);
    const lab = 1 - 0.0 * u;
    K.pin("p-row", new THREE.Vector3(P ? -2.75 : -2.7, Y(d.row) - 0.42, 0.3), cam, env, a0 * lab);
    K.pin("p-col", new THREE.Vector3(0, Y(d.row) - 0.42, 0.3), cam, env, a0 * lab);
    K.pin("p-fin", new THREE.Vector3(0, gy1 + 1.5, 0), cam, env, dn);
    dust(t); r.render(scene, cam);
  };
}
