// B03 · short codes: five letters as bits. First all in 8-bit plain text, then with the codes from the song's own ZIP.
import { base, box, CREAM, MINT, RED, ORANGE } from "./_zip.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, d = env.data;
  const g = new THREE.Group(); scene.add(g);
  const RH = P ? 0.62 : 0.74, S = P ? 0.5 : 0.44, X0 = P ? -1.5 : -1.3;
  const rows = d.rows.map((q, i) => {
    const y = (2 - i) * RH, n = q.code.length, col = n < 8 ? MINT : n === 8 ? CREAM : RED;
    const tex = K.canvasTex(256, 256, (x) => { x.fillStyle = "#F7F1E6"; x.font = "700 210px 'Source Serif 4', Georgia, serif"; x.textAlign = "center"; x.textBaseline = "middle"; x.fillText(q.ch, 128, 128); });
    const L = new THREE.Mesh(new THREE.PlaneGeometry(0.72, 0.72), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, depthWrite: false, toneMapped: false })); L.position.set(X0 - 0.66, y + 0.02, 0.1); g.add(L);
    const bits = []; for (let k = 0; k < 9; k++) { const b = box(K, S * 0.82, RH * 0.6, 0.2, CREAM, 0, 0.3); b.position.set(X0 + k * S, y, 0); g.add(b);
      const o = K.frameRect(S * 0.82, RH * 0.6, 0.012, 0xc6bba8, 0); o.position.set(X0 + k * S, y, 0); g.add(o); bits.push({ b, o }); }
    return { q, L, bits, n, col, y };
  });
  const cu = new THREE.Color(), ca = new THREE.Color(), cb = new THREE.Color();
  return function renderAt(t) {
    rows.forEach((w, i) => {
      const a = K.prog(t, 0.2 + i * 0.15, 0.6), when = i < 2 ? c.common - 0.2 + i * 0.3 : c.rare - 0.2 + (i - 2) * 0.25, sw = K.prog(t, when, 0.8, K.ease.inOut), hot = i === 0 ? c.e : i === 4 ? c.j : 1e9,
        pl = K.prog(t, hot - 0.1, 0.4) * (0.7 + 0.3 * Math.sin((t - hot) * 5));
      w.L.material.opacity = a;
      w.bits.forEach((k, j) => {
        const inA = j < 8, inZ = j < w.n, one = sw < 0.5 ? inA && w.q.ascii[j] === "1" : inZ && w.q.code[j] === "1";
        const on = (inA ? 1 : 0) * (1 - sw) + (inZ ? 1 : 0) * sw, eight = K.prog(t, c.eight - 0.3 + j * 0.05, 0.3);
        cu.copy(ca.set(CREAM)).lerp(cb.set(w.col), sw); k.b.material.color.copy(cu); k.b.material.emissive.copy(cu);
        k.b.material.emissiveIntensity = one ? 0.55 + 0.5 * pl : 0.05 + 0.15 * pl; const o = a * on * (one ? 1 : 0.34); k.b.material.opacity = o; k.b.visible = o > 0.01;
        k.b.position.z = 0.12 * pl + (sw > 0 && sw < 1 ? 0.5 * Math.sin(Math.PI * sw) : 0);
        k.o.children.forEach((s) => { s.material.opacity = inA ? 0.5 * a * Math.max(eight * 0.6, sw) : 0; });
      });
    });
    g.rotation.y = 0.2 - 0.3 * (t / D); g.rotation.x = -0.06;
    const u = t / D;
    cam.position.set(0, 0.1, (P ? 8.9 : 9.6) - 0.5 * u); cam.lookAt(0, 0, 0);
    dust(t); r.render(scene, cam);
  };
}
