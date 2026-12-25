// B02 · the planted line: an email as lines of tiles; I ask what it says; its last line lifts off, reaches the assistant, and a
// message leaves for a stranger's address.
import { base, cells, orb, box, mixHex, BLUE, PAPER, RED } from "./_inj.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, L = env.data.lines;
  const mail = new THREE.Group(); scene.add(mail); mail.position.set(P ? -2.2 : -1.62, 0, -0.3); mail.rotation.y = 0.32;
  const LW = 2.3, sheet = new THREE.Mesh(new THREE.BoxGeometry(LW + 0.42, 3.0, 0.05), new THREE.MeshPhysicalMaterial({ color: 0x2a2650, transparent: true, opacity: 0.75, roughness: 0.4, clearcoat: 0.6 })); mail.add(sheet);
  const fr = K.frameRect(LW + 0.42, 3.0, 0.018, PAPER, 0.5); fr.position.z = 0.03; mail.add(fr);
  const R = K.rng(9), T = [];
  L.forEach((len, r0) => { let x = -LW / 2; const end = -LW / 2 + LW * len / 42, bad = r0 === L.length - 2 || r0 === L.length - 1; while (x < end - 0.12) { const w = Math.min(0.12 + 0.26 * R(), end - x); T.push({ x: x + w / 2, y: 1.12 - r0 * 0.37, w, bad }); x += w + 0.06; } });
  const C = cells(K, mail, T.length, 1, 0.15, 0.05, 0.1);
  const ai = orb(K, scene, P ? 0.6 : 0.58), A = new THREE.Vector3(P ? 0.95 : 0.85, 0.35, 0.2); ai.position.copy(A);
  const S = new THREE.Vector3(P ? 2.95 : 2.5, -0.75, 0.2), who = new THREE.Mesh(new THREE.IcosahedronGeometry(0.34, 1), new THREE.MeshStandardMaterial({ color: 0x3a1420, emissive: RED, emissiveIntensity: 0.35, roughness: 0.6, transparent: true, flatShading: true })); who.position.copy(S); scene.add(who);
  const arc = (a, b, h) => K.tubeN([a, a.clone().lerp(b, 0.33).add(new THREE.Vector3(0, h, 0.2)), a.clone().lerp(b, 0.67).add(new THREE.Vector3(0, h, 0.2)), b], 0.02, RED, 0.8, 200, 8);
  const src = new THREE.Vector3(); let read = null, send = arc(A.clone(), S.clone(), 0.5); scene.add(send);
  mail.updateMatrixWorld(true); src.set(1.3, -0.9, 0.35).applyMatrix4(mail.matrixWorld); read = arc(src.clone(), A.clone().add(new THREE.Vector3(-0.45, -0.25, 0.1)), 0.15); scene.add(read);
  const pk = new THREE.Group(), pb = box(K, 0.74, 0.44, 0.1, 0xd6323f, 1, 0.45); pk.add(pb);
  const key = K.canvasTex(256, 160, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = "#fff"; x.font = "900 92px Inter, Arial, sans-serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText("4471", w / 2, h / 2 + 4); });
  const kp = new THREE.Mesh(new THREE.PlaneGeometry(0.7, 0.44), new THREE.MeshBasicMaterial({ map: key, transparent: true, depthWrite: false, toneMapped: false })); kp.position.z = 0.056; pk.add(kp); scene.add(pk);
  return function renderAt(t) {
    const u = t / D, a = K.prog(t, 0.2, 0.8), ask = K.prog(t, c.asked - 0.3, 0.6), last = K.prog(t, c.last - 0.4, 0.8, K.ease.inOut), rd = K.prog(t, c.last + 0.3, 1.0, K.ease.inOut), t1 = c.stranger - 0.5, sd = K.prog(t, t1 - 0.4, 0.8, K.ease.inOut);
    const hid = K.prog(t, c.hide - 0.2, 0.5) * (1 - K.prog(t, c.asked - 0.6, 0.4)), again = K.prog(t, c.acting - 0.2, 0.6);
    C.set((i) => { const q = T[i], w = q.bad ? Math.max(last, 0.55 * hid) : 0; return { x: q.x, y: q.y, z: 0.06 + (q.bad ? 0.42 * last + 0.05 * Math.sin(t * 3 + q.x) * last : 0), sx: q.w, s: K.prog(t, 0.3 + (1.2 - q.y) * 0.25, 0.4), c: q.bad ? mixHex(PAPER, RED, w) : mixHex(PAPER, 0x8580a6, 0.6 * last) }; });
    K.fade(ai, K.prog(t, 0.6, 0.8)); ai.userData.rim.material.uniforms.k.value = 1 + 0.5 * ask + 0.25 * Math.sin(t * 2.4);
    const turned = K.prog(t, c.last + 1.0, 0.8); ai.userData.core2.material.color.set(mixHex(BLUE, RED, turned)); ai.userData.core.material.color.set(mixHex(0x4a6fd0, 0xa8303c, turned)); ai.userData.core.material.emissive.set(mixHex(0x2b4fb0, 0x8a1f2b, turned)); ai.userData.rim.material.uniforms.c.value.set(mixHex(BLUE, RED, turned * 0.85)); ai.scale.setScalar(1 + 0.05 * again * Math.sin(t * 6));
    K.drawTube(read, rd); K.drawTube(send, sd);
    const f = K.prog(t, t1, 1.1, K.ease.inOut), p = send.userData.curve.getPoint(K.clamp(f)); pk.position.copy(p); pk.position.z += 0.25; pk.scale.setScalar(Math.max(1e-3, K.prog(t, t1 - 0.2, 0.3) * (1 + 0.12 * Math.sin(Math.PI * f)))); pk.position.y += 0.7 * f; pk.rotation.y = -0.15;
    who.material.opacity = K.prog(t, c.last - 0.1, 0.8); who.visible = who.material.opacity > 0.01; who.rotation.y = t * 0.3; who.material.emissiveIntensity = 0.35 + 0.8 * K.prog(t, t1 + 0.9, 0.6);
    fr.children.forEach((q) => { q.material.opacity = 0.5 * a; }); sheet.material.opacity = 0.75 * a;
    cam.position.set(-0.5 + 0.9 * u, 0.25, (P ? 9.6 : 9.7) - 0.4 * u); cam.lookAt(0.1, 0, 0);
    K.pin("p-ai", A.clone().add(new THREE.Vector3(0, P ? 1.0 : 0.92, 0)), cam, env, K.prog(t, 0.8, 0.6));
    K.pin("p-out", S.clone().add(new THREE.Vector3(0, P ? -0.68 : -0.62, 0)), cam, env, who.material.opacity);
    dust(t); r.render(scene, cam);
  };
}
