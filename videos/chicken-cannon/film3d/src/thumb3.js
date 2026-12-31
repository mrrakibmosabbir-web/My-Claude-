// third cover pattern (2160 x 3840): comic page - hot sunburst, slanted split, the chicken flies at the pilot's window, bubble letters on an arc
import { T, INK, PI, sin, cos, paint, cv, halo, lights } from './core.js';
import { CAST, Actor } from './people.js';
import './shots.js';
import { chicken, cannon, blast } from './cannon.js';
const W = 2160, H = 3840;
window.thumb = () => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true }); R.setSize(W, H, false); R.setClearColor(0, 0); R.shadowMap.enabled = false;
  const S = new T.Scene(); lights(S, { at: [4, 8, 12], to: [0, 1, 0], i: 3.0, h: 3.2, r: 12, sun: '#fff6e0', up: '#ffffff', down: '#e8b0c0' });
  const g = cannon().set({ x: 1.2, y: -2.2, z: -1.6, ry: -.5, pitch: -.36 }); g.scale.setScalar(1.35); S.add(g);
  const c = chicken(); c.position.set(-.1, 1.5, 2.6); c.rotation.set(.1, .2, .5); c.scale.setScalar(1.6); S.add(c);
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); S.add(m); };
  act('you', -.98, -2.35, 2.2, 1.95, { f: .15, look: [.3, -.75], raise: 1, lid: 0, pupil: .62, mouth: 'open', L: [-64, -216], R: [64, -216], oL: 1, oR: 1, tilt: -6 });
  const cam = new T.PerspectiveCamera(50, W / H, .1, 100); cam.position.set(0, 1.3, 11.2); cam.lookAt(0, 1.55, 0); R.render(S, cam);
  const o = cv(W, H), q = o.getContext('2d'), X = W * .52, Y = 1980; // sunburst
  const d = q.createRadialGradient(X, Y, 100, X, Y, 2500); d.addColorStop(0, '#fff27a'); d.addColorStop(.45, '#ffc21a'); d.addColorStop(1, '#ff7a1a'); q.fillStyle = d; q.fillRect(0, 0, W, H);
  const e = q.createRadialGradient(X, Y, 100, X, Y, 2500); e.addColorStop(0, '#ffd23a'); e.addColorStop(.4, '#ff5a3a'); e.addColorStop(1, '#f0204a'); q.fillStyle = e; for (let i = 0; i < 18; i++) { const a = i * PI / 9 + .1; q.beginPath(); q.moveTo(X, Y); q.lineTo(X + 4000 * cos(a), Y + 4000 * sin(a)); q.lineTo(X + 4000 * cos(a + PI / 18), Y + 4000 * sin(a + PI / 18)); q.fill(); }
  for (const [r, f] of [[1010, INK], [965, '#ffffff'], [820, '#a8ecff']]) { q.beginPath(); for (let i = 0; i < 32; i++) { const a = i * PI / 16 - .1, z = i % 2 ? r * .76 : r * (1 + .09 * sin(i * 3)); q.lineTo(960 + z * cos(a), 1960 + z * sin(a)); } q.closePath(); q.fillStyle = f; q.fill(); }
  q.filter = 'saturate(1.22) brightness(1.1)'; q.shadowColor = 'rgba(120,0,40,.35)'; q.shadowBlur = 50; q.shadowOffsetY = 30; q.drawImage(R.domElement, 0, 0); q.filter = 'none'; q.shadowColor = 'transparent';
  const word = (s, y, px, x0, x1, bow, f0, f1) => { q.font = `${px}px "Archivo Black"`; q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; const w = [...s].map(k => q.measureText(k).width), tot = w.reduce((a, b) => a + b), k = (x1 - x0) / tot; for (const pass of [0, 1, 2]) { let x = x0; [...s].forEach((l, i) => { const m = x + w[i] * k / 2, u = (m - W / 2) / (W / 2); q.save(); q.translate(m, y + bow * u * u); q.rotate(u * bow / 560); q.scale(k, k); if (pass === 0) { q.strokeStyle = INK; q.lineWidth = 118; q.strokeText(l, 0, 26); q.strokeText(l, 0, 0); } else if (pass === 1) { q.strokeStyle = '#ffffff'; q.lineWidth = 46; q.strokeText(l, 0, 0); } else { const h = q.createLinearGradient(0, -px * .36, 0, px * .36); h.addColorStop(0, f0); h.addColorStop(1, f1); q.fillStyle = h; q.fillText(l, 0, 0); } q.restore(); x += w[i] * k; }); } };
  word('WORST', 500, 470, 190, 1970, 130, '#ff5a7a', '#e0103a'); word('JOB?!', 1010, 520, 420, 1740, 90, '#3a8aff', '#1a3ad0');
  return o.toDataURL('image/png').slice(22);
};
