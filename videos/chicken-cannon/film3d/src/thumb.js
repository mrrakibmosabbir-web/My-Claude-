// 4K cover picture (2160 x 3840): a plane landing on the giant road
import { T, INK, PI, sin, cos, lerp, cv } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS } from './sets.js';
import './shots.js';
import { car } from './things.js';
import { wideroad, plane } from './wide.js';
const W = 2160, H = 3840;
window.thumb = (words) => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = true;
  const S = new T.Scene(); SETS.plain(S); S.fog.near = 90; S.add(wideroad(8));
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); m.castShadow = false; S.add(m); return m; };
  const v = plane('#ff3a2a', false).set({ x: .75, y: .5, z: -2.0, ry: -.3, roll: .1, pitch: .02 }); v.p.rotation.z = .25; S.add(v); v.updateMatrixWorld(true);
  const q0 = v.b.localToWorld(new T.Vector3(0, 1.75, -.2)), a = act('pil', q0.x, q0.y, q0.z, 1.6, { f: -.1, mouth: 'open', raise: 1, L: [-84, -200], R: [84, -200], oL: 1, oR: 1 });
  const b = act('boss', -.72, 0, 4.6, 1.12, { f: .1, look: [.3, -.6], raise: 1, brow: -.6, mouth: 'open', L: [-92, -178], R: [92, -178], oL: 1, oR: 1, sweat: 4 });
  for (const [c, x, z, n] of [['#ffb42e', -6.2, -9, 'p2'], ['#3f9ad8', 6.4, -10, 'p4'], ['#e86aa0', -9, -16, 'p3']]) { const u = car(c).set({ x, z, y: .03 }); S.add(u); act(n, x, .55, z - .1, .95, { mouth: 'open', raise: 1 }); }
  const cam = new T.PerspectiveCamera(56, W / H, .1, 900); cam.position.set(-.1, 1.7, 9.9); cam.lookAt(.05, 2.75, 0); cam.rotateZ(-.03); for (const m of [a, b]) m.rotation.y = Math.atan2(cam.position.x - m.position.x, cam.position.z - m.position.z);
  R.render(S, cam);
  const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.28) brightness(1.15) contrast(1.04)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  // the hook
  q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; q.save(); q.translate(W / 2, 800); q.rotate(-.045);
  words.forEach(([w, y, max, col]) => { q.font = '600px "Archivo Black"'; const k = max / q.measureText(w).width; q.save(); q.translate(0, y); q.scale(k, k); q.strokeStyle = INK; q.lineWidth = 120 / k; q.shadowColor = 'rgba(10,0,20,.55)'; q.shadowBlur = 50; q.shadowOffsetY = 36; q.strokeText(w, 0, 0); q.shadowColor = 'transparent'; const l = q.createLinearGradient(0, -230, 0, 230); l.addColorStop(0, col[0]); l.addColorStop(1, col[1]); q.fillStyle = l; q.fillText(w, 0, 0); q.restore(); });
  q.restore(); return o.toDataURL('image/png').slice(22);
};
