// _vin.js — the listening room: a black record with a lit groove. Colour keeps one meaning: sideways swing amber,
// up-and-down cyan, the cutting curve rose, the playback curve mint, hiss warm grey.
export const COL = { lat: 0xffc15e, vert: 0x6fd8ff, cut: 0xff6f91, play: 0x5be3b0, hiss: 0xd8cfc3, groove: 0xf2e8dc,
  vinyl: 0x0d0c0b, label: 0xb8492f };
export const R_OUT = 3.0, R_IN = 3.0 * 60.3 / 146;     // vinyl.py: 146 mm outside, 60.3 mm inside

export function stage(K, canvas, env, o = {}) {
  const { r, scene, cam } = K.setup(canvas, env.W, env.H, { fov: o.fov || 30, exposure: 1.12 });
  K.lights(scene, 0xfff1e0, 0x3a2a1a);
  const dust = K.dust(scene, 240, 14, 0xffd9a8, 0.05, o.seed || 61);
  return { THREE: K.THREE, r, scene, cam, dust };
}

// the record lying flat (y up): fine spiral grooves painted on its face, a label, a soft sheen
export function disc(K, scene) {
  const { THREE } = K;
  const tex = K.canvasTex(2048, 2048, (g, w, h) => {
    g.fillStyle = "#16130f"; g.fillRect(0, 0, w, h);
    const c = w / 2, ro = c * 0.985, ri = ro * (R_IN / R_OUT);
    for (let k = 0; k < 220; k++) {
      const rr = ro - (ro - ri) * (k / 220);
      g.strokeStyle = `rgba(255,236,210,${0.10 + 0.08 * ((k * 7) % 3 === 0)})`; g.lineWidth = 1.6;
      g.beginPath(); g.arc(c, c, rr, 0, Math.PI * 2); g.stroke();
    }
    const grd = g.createLinearGradient(0, 0, w, h);
    grd.addColorStop(0.35, "rgba(255,255,255,0)"); grd.addColorStop(0.5, "rgba(255,235,210,0.05)"); grd.addColorStop(0.65, "rgba(255,255,255,0)");
    g.fillStyle = grd; g.beginPath(); g.arc(c, c, ro, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#b8492f"; g.beginPath(); g.arc(c, c, ri * 0.82, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#e8d6b8"; g.beginPath(); g.arc(c, c, ri * 0.06, 0, Math.PI * 2); g.fill();
  });
  const top = new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, metalness: 0.05, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: 0.35 });
  const side = new THREE.MeshStandardMaterial({ color: 0x141210, roughness: 0.5 });
  const m = new THREE.Mesh(new THREE.CylinderGeometry(R_OUT, R_OUT, 0.08, 160), [side, top, side]);
  m.position.y = -0.04; scene.add(m);
  return m;
}

// points of a spiral on the disc face (outside -> in); turns drawn, not the real 667
export function spiralPts(turns, n, y = 0.005) {
  const pts = [];
  for (let i = 0; i <= n; i++) {
    const u = i / n, a = turns * 2 * Math.PI * u, rr = R_OUT * 0.97 - (R_OUT * 0.97 - R_IN * 1.02) * u;
    pts.push([rr * Math.cos(a), y, rr * Math.sin(a)]);
  }
  return pts;
}

// a groove stretch along x: lat = sideways (z), vert = up-down (y); data normalised, amp scales both equally
export function groovePts(lat, vert, len, amp, x0 = 0, y0 = 0, z0 = 0) {
  return lat.map((l, i) => [x0 - len / 2 + (len * i) / (lat.length - 1), y0 + (vert ? vert[i] : 0) * amp, z0 + l * amp]);
}

// a stylus: a thin cone, tip down, with a glow at the tip
export function needle(K, scene, col = 0xf2e8dc) {
  const { THREE } = K;
  const g = new THREE.Group();
  const cone = new THREE.Mesh(new THREE.ConeGeometry(0.035, 0.5, 24), new THREE.MeshStandardMaterial({ color: col, roughness: 0.3, metalness: 0.6 }));
  cone.rotation.x = Math.PI; cone.position.y = 0.25; g.add(cone);
  const arm = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.05, 1.6), new THREE.MeshStandardMaterial({ color: 0x8a8076, roughness: 0.35, metalness: 0.7 }));
  arm.position.set(0, 0.52, -0.75); g.add(arm);
  const tip = K.glow(0xffe2b8, 0.35, 0.9); g.add(tip);
  scene.add(g);
  return g;
}
