// 4K cover picture (2160 x 3840): the driver surfing past the boss
import { T, INK, PI, sin, cos, lerp, cv } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS } from './sets.js';
import { shadesOn } from './shots.js';
import { car } from './things.js';
import { sheet, board, wave, spray } from './water.js';
const W = 2160, H = 3840;
window.thumb = (words) => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = true;
  const S = new T.Scene(); SETS.land(S); S.fog.near = 90;
  const F = { t: 1.3, m: new Map(), prop(k, f) { if (!this.m.has(k)) { const o = f(); this.m.set(k, o); S.add(o); } return this.m.get(k); } };
  sheet(F, 'a', 1.3, 0, .1, -20, 90, 80, 1);
  const v = car('#ff3a2a').set({ x: -.35, y: .72, z: 2.6, ry: .5, roll: .1, pitch: -.12 }); v.scale.setScalar(1.12); S.add(v); v.updateMatrixWorld(true);
  const bd = board(); bd.position.set(-.35, .5, 2.6); bd.rotation.set(-.12, .5, .1); bd.scale.set(1.05, 1, .92); S.add(bd);
  const wv = wave(); wv.position.set(-.3, -.1, -.6); wv.scale.set(1.5, 1.2, 1); S.add(wv);
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); m.castShadow = false; S.add(m); return m; };
  const q0 = v.b.localToWorld(new T.Vector3(0, .62, -.1)), a = act('drv', q0.x, q0.y, q0.z, 1.42, { f: .25, over: shadesOn, mouth: 'open', raise: 1, L: [-92, -190], R: [92, -196], oL: 1, oR: 1, lean: -4 });
  const b = act('boss', 1.38, .1, 4.5, 1.05, { f: -.35, look: [-.8, .1], raise: 1, brow: -.6, mouth: 'open', L: [-70, -196], R: [66, -196], oL: 1, oR: 1, sweat: 4 });
  for (let i = 0; i < 4; i++) spray(F, 'w' + i, 1.1 + i * .7, [-1.5, .3, -1, .8][i], .15, [4, 4.4, 3, 3.6][i], 12, 1.15, [-1, 1, -1, 1][i]);
  const cam = new T.PerspectiveCamera(52, W / H, .1, 900); cam.position.set(.4, 2.2, 10.6); cam.lookAt(.12, 2.95, 0); cam.rotateZ(-.03); for (const m of [a, b]) m.rotation.y = Math.atan2(cam.position.x - m.position.x, cam.position.z - m.position.z);
  R.render(S, cam);
  const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.28) brightness(1.15) contrast(1.04)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  // the hook
  q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; q.save(); q.translate(W / 2, 800); q.rotate(-.045);
  words.forEach(([w, y, max, col]) => { q.font = '600px "Archivo Black"'; const k = max / q.measureText(w).width; q.save(); q.translate(0, y); q.scale(k, k); q.strokeStyle = INK; q.lineWidth = 120 / k; q.shadowColor = 'rgba(10,0,20,.55)'; q.shadowBlur = 50; q.shadowOffsetY = 36; q.strokeText(w, 0, 0); q.shadowColor = 'transparent'; const l = q.createLinearGradient(0, -230, 0, 230); l.addColorStop(0, col[0]); l.addColorStop(1, col[1]); q.fillStyle = l; q.fillText(w, 0, 0); q.restore(); });
  q.restore(); return o.toDataURL('image/png').slice(22);
};
