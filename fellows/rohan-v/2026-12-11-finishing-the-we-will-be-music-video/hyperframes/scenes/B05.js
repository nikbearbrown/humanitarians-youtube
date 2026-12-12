// B05 · two cuts: a wide frame and a vertical frame, each carrying the same gold lyric line.
import { base, GOLD, WHITE } from "./_ww.js";
export default function (K, canvas, env) {
  const { THREE } = K;
  const { r, scene, cam, dust } = base(K, canvas, env);
  const c = env.cue, D = env.D, P = env.portrait, line = env.data.line;
  const mk = (w, h, fontPx) => {
    const g = new THREE.Group();
    const fr = K.frameRect(w, h, 0.03, WHITE, 0.8); g.add(fr);
    const tex = K.canvasTex(1024, 256, (x, W, H) => { let fp = fontPx; x.font = `700 ${fp}px Inter, sans-serif`; while (x.measureText(line).width > W * 0.9 && fp > 20) { fp -= 4; x.font = `700 ${fp}px Inter, sans-serif`; } x.textAlign = "center"; x.textBaseline = "middle";
      x.shadowColor = "rgba(242,193,78,0.9)"; x.shadowBlur = 24; x.fillStyle = "#F2C14E"; x.fillText(line, W / 2, H / 2); });
    const tw = Math.min(w * 0.9, 3.2), txt = new THREE.Mesh(new THREE.PlaneGeometry(tw, tw / 4), new THREE.MeshBasicMaterial({ map: tex, transparent: true, opacity: 0, toneMapped: false }));
    txt.position.set(0, -h * 0.3, 0.02); g.add(txt);
    scene.add(g); return { g, fr, txt };
  };
  const wide = mk(4.2, 4.2 * 9 / 16, 96), tall = mk(1.6, 1.6 * 16 / 9, 120);
  // laid out so the pair sits clear of the left edge fade and the spec panel
  wide.g.position.set(-0.85, 0, 0); tall.g.position.set(2.85, 0, 0);
  return function renderAt(t) {
    const a = K.prog(t, c.wide - 0.5, 0.9, K.ease.back), b = K.prog(t, c.vertical - 0.4, 0.9, K.ease.back);
    wide.g.scale.setScalar(Math.max(0.001, a)); tall.g.scale.setScalar(Math.max(0.001, b));
    K.fade(wide.fr, a); K.fade(tall.fr, b);
    const sing = K.prog(t, c.three - 0.4, 0.8);
    wide.txt.material.opacity = a * (0.35 + 0.65 * sing); tall.txt.material.opacity = b * (0.35 + 0.65 * sing);
    const u = t / D;
    cam.position.set(0.3 - 0.6 * u, 0.3, (P ? 9.0 : 9.6) - 0.6 * u); cam.lookAt(P ? 0.35 : 0.4, 0, 0);
    K.pin("p16", wide.g.position.clone().add(new THREE.Vector3(0, 1.55, 0)), cam, env, a);
    K.pin("p9", tall.g.position.clone().add(new THREE.Vector3(0, 1.8, 0)), cam, env, b);
    dust(t); r.render(scene, cam);
  };
}
