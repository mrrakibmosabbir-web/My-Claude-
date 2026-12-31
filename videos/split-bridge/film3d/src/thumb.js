// cover picture 2160 x 3840: the boss stands on both halves; the lettering is sawn through as well
import { T, INK, PI, sin, cos, rng, cv } from './core.js';
import { CAST, Actor } from './people.js';
import { SETS } from './sets.js';
import { SHOTS } from './shots.js';
import { span, saw } from './bridge.js';
const W = 2160, H = 3840; SHOTS.length;
window.thumb = () => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(50, W / H, .1, 900); SETS.bridge(S);
  const F = { t: 1.3, S, prop: (k, f) => { const o = f(); S.add(o); return o; } }; span(F, 1.5, { side: 1 });
  cam.position.set(8.6, 1.9, 0); cam.lookAt(0, 1.15, 0);
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.rotation.y = PI / 2; m.scale.setScalar(k); m.castShadow = false; S.add(m); };
  act('boss', 1.6, -.02, -.12, 1.62, { f: 0, step: 40, crouch: 26, mouth: 'open', raise: 1, lid: 0, pupil: .6, brow: -.7, look: [-.1, .8], L: [-76, -186], R: [76, -186], oL: 1, oR: 1, sweat: 3 });
  act('eng', 1.2, 0, 1.44, 1.14, { f: .35, look: [.8, 0], mouth: 'smirk', lid: .3, raise: .6, L: [-34, -100], R: [44, -112] });
  R.render(S, cam); const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.36) brightness(1.08) contrast(1.03)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  // lettering, cut along a slanting line and pulled apart
  const c = cv(W, 1500), g = c.getContext('2d'); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  const word = (s, y, w, col) => { g.font = '400px "Archivo Black"'; const px = 400 * w / g.measureText(s).width; g.font = `${px}px "Archivo Black"`; g.lineWidth = 118; g.strokeStyle = INK; g.strokeText(s, W / 2, y); g.lineWidth = 54; g.strokeStyle = '#ffffff'; g.strokeText(s, W / 2, y); g.fillStyle = col; g.fillText(s, W / 2, y); };
  word('CUT IT?', 960, 1800, '#ffd400');
  const X = y => W * .622 - (y - 400) * .27; for (const s of [-1, 1]) { q.save(); q.translate(s * 26, 190 - s * 34); q.beginPath(); const e = s < 0 ? -200 : W + 200; q.moveTo(e, -200); q.lineTo(X(-200) + s * 12, -200); q.lineTo(X(1500) + s * 12, 1500); q.lineTo(e, 1500); q.clip(); q.drawImage(c, 0, 0); q.restore(); }
  g.clearRect(0, 0, W, 1500); word('WHY', 400, 1130, '#ff3a2a'); q.drawImage(c, 0, 150);
  return o.toDataURL('image/png').slice(22); };
