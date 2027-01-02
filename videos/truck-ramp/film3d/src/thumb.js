// cover picture 2160 x 3840: the boss enjoys his beach, the truck is right behind him
import { T, INK, PI, cv, paint } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS, TOP, TILT, H } from './sets.js';
import { SHOTS } from './shots.js';
import { truck } from './things.js';
import { umbrella, deckchair, shades, cocktail, ball, spray } from './beach.js';
const W = 2160, HH = 3840; SHOTS.length;
window.thumb = () => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, HH, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(50, W / HH, .1, 900); SETS.ramp(S); S.level(1); const key = S.children.find(c => c.isDirectionalLight); key.position.set(5, 15, -11); key.target.position.set(0, 0, 3);
  cam.position.set(.3, 3.6, -10.6); cam.lookAt(0, 2.5, 0);
  const v = truck('#ff3b2a'); v.set({ x: .75, y: .35, z: 5.0, ry: PI, roll: .05 }); v.scale.setScalar(1.55); S.add(v); v.updateMatrixWorld(true);
  const put = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); m.rotation.y = PI; S.add(m); return m; };
  const q0 = v.b.localToWorld(new T.Vector3(...v.seat)); put('drv', q0.x, q0.y, q0.z, 1.95, { f: 0, look: [0, .2], mouth: 'open', raise: 1, pupil: .55, lid: 0, L: [-62, -206], R: [62, -206], oL: 1, oR: 1 });
  const ch = deckchair(); ch.position.set(-.5, TOP, -3.3); ch.rotation.y = PI; ch.scale.setScalar(1.25); S.add(ch);
  put('boss', -.5, TOP - .05, -3.75, 1.42, { f: 0, look: [0, 0], mouth: 'smile', raise: .6, lid: 0, over: shades, crouch: 30, L: [-36, -226], behind: 'L', R: [66, -150], iR: cocktail(.85) });
  const bl = ball(); bl.position.set(1.55, TOP, -3.9); bl.scale.setScalar(1.1); S.add(bl);
  const F = { prop: (k, f) => { const m = f(); S.add(m); return m; } }; for (const s of [-1, 1]) spray(F, 'a' + s, .27, s * 2 + .7, TOP, .2, 2.0, 70);
  R.render(S, cam); const o = cv(W, HH), q = o.getContext('2d'); q.filter = 'saturate(1.3) brightness(1.08) contrast(1.04)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round';
  const word = (s, y, w, col) => { q.font = '400px "Archivo Black"'; const px = 400 * w / q.measureText(s).width; q.font = `${px}px "Archivo Black"`; q.lineWidth = 118; q.strokeStyle = INK; q.strokeText(s, W / 2, y); q.lineWidth = 54; q.strokeStyle = '#ffffff'; q.strokeText(s, W / 2, y); q.fillStyle = col; q.fillText(s, W / 2, y); };
  word('WHY', 430, 1000, '#ff3a2a'); word('GRAVEL?', 860, 1840, '#ffd400');
  return o.toDataURL('image/png').slice(22); };
