// second 4K cover (2160 x 3840): camping half way across the giant road, warm evening colours, words on tilted blocks
import { T, INK, card, kit, paint, cv } from './core.js';
import { CAST, Actor, line } from './people.js';
import { SETS } from './sets.js';
import './shots.js';
import { car } from './things.js';
import { wideroad, tent, logs, flames } from './wide.js';
const W = 2160, H = 3840;
window.thumb = () => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(); SETS.dusk(S); S.fog.near = 90; S.add(wideroad(8));
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); m.castShadow = false; S.add(m); return m; };
  const F = { t: 1.32, flat: (key, w, h, px) => { let m; return { get m() { return m; }, draw: f => { m = card(w, h, f, px * 3); S.add(m); } }; } };
  const a = tent(); a.position.set(.95, .03, .2); a.rotation.y = -.25; a.scale.setScalar(1.45); S.add(a);
  const l = logs(); l.position.set(.62, .04, 3.9); l.scale.setScalar(1.15); S.add(l); flames(F, 'f', 1.3, .62, .12, 4.0, .85);
  act('boss', -.72, 0, 4.2, 1.42, { f: .15, look: [0, 0], lid: .42, brow: .1, mouth: 'flat', L: [-44, -92], R: [62, -112], iR: g => { line(g, [[-8, 6], [80, -14]], INK, 8); line(g, [[-8, 6], [80, -14]], '#a8683c', 4); g.beginPath(); g.roundRect(68, -34, 34, 31, 9); g.fillStyle = '#fffaf0'; g.fill(); g.strokeStyle = INK; g.lineWidth = 5; g.stroke(); } });
  const s = new T.Group(); s.add(kit(k => k.cyl(paint('#a8683c'), .1, .09, 3.4, 0, 0, -.12, 9))); const c = card(2.9, 1.4, q => { q.fillStyle = INK; q.beginPath(); q.roundRect(0, 0, 2.9, 1.4, .17); q.fill(); q.fillStyle = '#17a558'; q.beginPath(); q.roundRect(.08, .08, 2.74, 1.24, .12); q.fill(); q.font = '.35px Archivo Black'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.fillStyle = '#fff'; q.fillText('OTHER SIDE', 1.45, .42); q.fillStyle = '#ffe14a'; q.font = '.52px Archivo Black'; q.fillText('9 MILES', 1.45, .93); }, 700); c.position.set(0, 3.5, 0); s.add(c); s.position.set(-1.18, 0, 0); s.rotation.z = .05; S.add(s);
  for (const [o, x, z, n] of [['#3fb8e8', -5.0, -13, 'p2'], ['#4fc86c', 6.0, -15, 'p4']]) { S.add(car(o).set({ x, z, y: .03 })); act(n, x, .55, z - .1, .95, { mouth: 'open', raise: 1 }); }
  const cam = new T.PerspectiveCamera(54, W / H, .1, 900); cam.position.set(0, 2.1, 10.2); cam.lookAt(0, 2.75, 0);
  R.render(S, cam);
  const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.3) brightness(1.2) contrast(1.04)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none';
  q.textAlign = 'center'; q.textBaseline = 'middle';
  for (const [w, x, y, wide, r, bg, fg] of [['STILL', 760, 560, 1080, -.05, '#ffe21a', INK], ['CROSSING?!', 1090, 1010, 1900, .025, '#ff2f3f', '#ffffff']]) { q.font = '400px "Archivo Black"'; const k = (wide - 170) / q.measureText(w).width, h = 400 * k * .74 + 170; q.save(); q.translate(x, y); q.rotate(r); q.shadowColor = 'rgba(40,0,30,.5)'; q.shadowBlur = 40; q.shadowOffsetY = 30; q.fillStyle = INK; q.beginPath(); q.roundRect(-wide / 2 - 26, -h / 2 - 26, wide + 52, h + 52, 60); q.fill(); q.shadowColor = 'transparent'; q.fillStyle = bg; q.beginPath(); q.roundRect(-wide / 2, -h / 2, wide, h, 40); q.fill(); q.scale(k, k); q.fillStyle = fg; q.fillText(w, 0, 14); q.restore(); }
  return o.toDataURL('image/png').slice(22);
};
