// _gs.js — shared helpers for the green-screen scenes: lit panes showing greenscreen.py's real outputs.
export function pane(K, scene, id, w = 4, color = 0xffffff) {
  const { THREE } = K;
  const h = w * 9 / 16, tex = K.imgTex(id);
  const g = new THREE.Group();
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, toneMapped: false }));
  const edge = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(w * 1.015, h * 1.025)),
    new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0 }));
  const glow = K.glow(color, w * 1.5, 0); glow.position.z = -0.08;
  g.add(glow, m, edge); scene.add(g);
  return { g, m, edge, glow, tex, w, h,
    set(o, e = 0.45, gl = 0.18) { tex.userData.ready(); m.material.opacity = o; edge.material.opacity = o * e; glow.material.opacity = o * gl; g.visible = o > 0.002; },
    // a point on the pane, u,v in 0..1 from the top-left corner (image coordinates), in world space
    at(u, v) { return new THREE.Vector3((u - 0.5) * w, (0.5 - v) * h, 0.02).applyMatrix4(g.matrixWorld); },
    top() { g.updateMatrixWorld(); return new THREE.Vector3(0, h / 2 + 0.28, 0).applyMatrix4(g.matrixWorld); } };
}
export function base(K, canvas, env, fov = 32) {
  const { THREE } = K;
  const o = K.setup(canvas, env.W, env.H, { fov, exposure: 1.0 });
  o.scene.add(new THREE.AmbientLight(0xffffff, 1.0));
  o.dust = K.dust(o.scene, 220, 14, 0x3bd16f, 0.04, 16);
  return o;
}
