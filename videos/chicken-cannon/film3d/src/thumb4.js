// three more covers (2160 x 3840), each with its own place, colours and lettering: thumb('speed' | 'bill' | 'shop')
import { T, INK, PI, sin, cos, rng, card, cv } from './core.js';
import { CAST, Actor, poly, line, dot } from './people.js';
import { SETS } from './sets.js';
import { SHOTS } from './shots.js';
import { chicken, jetnose, NOSE, glass, bird, bill } from './cannon.js';
const W = 2160, H = 3840;
const font = (q, px) => { q.font = `${px}px "Archivo Black"`; q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; };
const fit = (q, s, w) => { font(q, 400); return 400 * w / q.measureText(s).width; };
window.thumb = kind => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(50, W / H, .1, 900); let mute = 0;
  const act = (n, x, y, z, k, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.scale.setScalar(k); m.castShadow = false; S.add(m); return m; };
  const hen = (x, y, z, k, a, b, c) => { const h = chicken(); h.position.set(x, y, z); h.rotation.set(a, b, c); h.scale.setScalar(k); S.add(h); return h; };
  const F = { t: 1.3, prop: (k, f) => { const o = f(); S.add(o); return o; }, actor: () => {} };
  const shot = () => { R.render(S, cam); const o = cv(W, H), q = o.getContext('2d'); q.filter = 'saturate(1.34) brightness(1.07) contrast(1.03)'; q.drawImage(R.domElement, 0, 0); q.filter = 'none'; return [o, q]; };
  let o, q;
  if (kind === 'speed') { // the chicken overtakes a goose
    SETS.air(S); hen(.15, -.35, 2.2, 2.45, -.15, .45, -1.15);
    const b = bird('#ffffff').flap(.1, 13, .9); b.position.set(-.75, 2.05, .2); b.rotation.set(0, .3, .12); b.scale.setScalar(1.6); S.add(b);
    cam.position.set(0, 1.8, 11.2); cam.lookAt(0, 1.9, 0); [o, q] = shot();
    const c = cv(W, H), g = c.getContext('2d'); g.drawImage(o, 0, 0); q.save(); q.globalCompositeOperation = 'source-over'; const r = rng(9); for (let i = 0; i < 34; i++) { const y = 900 + r() * 2700, l = 300 + r() * 800, x = r() < .5 ? -80 : W - l + 80, h = 8 + r() * 20; q.fillStyle = `rgba(255,255,255,${.55 + r() * .4})`; q.beginPath(); q.moveTo(x, y); q.lineTo(x + l, y + (x < 0 ? h / 2 : 0)); q.lineTo(x, y + h); q.fill(); } q.restore();
    q.save(); q.translate(W / 2, 560); q.transform(1, 0, -.22, 1, 0, 0); q.rotate(-.05); const a = fit(q, '400', 1500); font(q, a * .82); for (const [x, y, w, col] of [[26, 34, 150, INK], [0, 0, 120, INK], [0, 0, 48, '#ffffff']]) { q.strokeStyle = col; q.lineWidth = w; q.strokeText('400', x - 60, y - 60); } const d = q.createLinearGradient(0, -400, 0, 260); d.addColorStop(0, '#fff04a'); d.addColorStop(1, '#ff6a1a'); q.fillStyle = d; q.fillText('400', -60, -60); font(q, 330); q.translate(330, 420); for (const [w, col] of [[110, INK], [40, '#ffffff']]) { q.strokeStyle = col; q.lineWidth = w; q.strokeText('MPH?!', 0, 0); } q.fillStyle = '#f0204a'; q.fillText('MPH?!', 0, 0); q.restore();
  }
  if (kind === 'bill') { // the engineer, the broken window and the bill
    SETS.hall(S); const j = jetnose(); j.position.set(.1, 1.15, -2.6); j.scale.setScalar(1.3); S.add(j);
    const g = card(2.1, 1.16, q => glass(q, 2.1, 1.16, 1, 0, 0, 3), 900); g.position.set(.1, 1.15 + NOSE[1] * 1.3, -2.6 + NOSE[2] * 1.3); g.rotation.x = -.16; g.scale.setScalar(1.3); S.add(g);
    act('prof', -.42, .02, 2.6, 2.05, { f: .12, look: [.1, 0], raise: .4, lid: 0, pupil: .5, brow: 1, red: 1, mouth: 'open', L: [-66, -210], R: [84, -196], oL: 1, iR: bill(176), tilt: -5 });
    cam.position.set(0, 2.5, 9.9); cam.lookAt(0, 2.65, 0); [o, q] = shot();
    q.save(); q.translate(W / 2, 560); q.rotate(-.035); q.shadowColor = 'rgba(60,0,40,.45)'; q.shadowBlur = 50; q.shadowOffsetY = 34; q.beginPath(); const w = 960, h = 330; q.moveTo(-w, -h); q.lineTo(w, -h); for (let i = 0; i <= 16; i++) q.lineTo(w - i * w / 8 + (i % 2 ? -0 : 0), h + (i % 2 ? 80 : 0)); q.closePath(); q.fillStyle = '#fffdf2'; q.fill(); q.shadowColor = 'transparent'; q.strokeStyle = INK; q.lineWidth = 26; q.stroke(); font(q, fit(q, 'WHO PAYS?!', 1700)); q.fillStyle = '#e0102f'; q.fillText('WHO PAYS?!', 0, -30); q.fillStyle = INK; for (let x = -840; x < 840; x += 70) q.fillRect(x, 170, 42, 16); q.restore();
  }
  if (kind === 'shop') { // a trolley full of chickens
    SETS.store(S); for (const m of [...S.children]) if (m.isMesh && m.geometry.type === 'PlaneGeometry') S.remove(m); const n0 = S.children.length; SHOTS[3].act(F, S, 1.1, 1.3, () => .4); S.children.slice(n0).forEach((c, i) => { if (i) S.remove(c); else { c.position.set(.62, 0, 2.1); c.rotation.set(0, -.12, 0); c.scale.setScalar(1.42); } });
    hen(.95, 2.75, 2.3, 1.2, .1, .2, -.3); act('you', -.98, .02, 2.4, 2.0, { f: .2, look: [0, 0], raise: 1, mouth: 'open', L: [-50, -100], R: [78, -132], tilt: -5, lid: .05 }); 
    cam.position.set(0, 2.4, 10.2); cam.lookAt(0, 2.45, 0); [o, q] = shot();
    const letters = (s, y, w, bg, fg) => { const n = s.length, u = w / n; [...s].forEach((l, i) => { q.save(); q.translate(W / 2 + (i - (n - 1) / 2) * u, y + 26 * sin(i * 2.1)); q.rotate(.055 * sin(i * 3.7 + 1)); const a = u * .93; q.shadowColor = 'rgba(0,50,50,.4)'; q.shadowBlur = 24; q.shadowOffsetY = 20; q.fillStyle = INK; q.beginPath(); q.roundRect(-a / 2, -a * .68, a, a * 1.36, 34); q.fill(); q.shadowColor = 'transparent'; q.fillStyle = bg[i % bg.length]; q.beginPath(); q.roundRect(-a / 2 + 14, -a * .68 + 14, a - 28, a * 1.36 - 28, 24); q.fill(); font(q, a * .98); q.fillStyle = fg; q.fillText(l, 0, a * .06, a * .84); q.restore(); }); }; // price-card letters
    letters('100', 470, 1290, ['#ffe21a'], '#e0102f'); letters('CHICKENS?', 1010, 2030, ['#ffffff'], INK);
  }
  return o.toDataURL('image/png').slice(22);
};
