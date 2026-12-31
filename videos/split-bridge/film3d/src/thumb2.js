// three more covers (2160 x 3840): thumb('saw' | 'camp' | 'who')
import { T, INK, PI, sin, cos, rng, cv, kit, paint } from './core.js';
import { CAST, Actor, line, dot, poly } from './people.js';
import { SETS } from './sets.js';
import { SHOTS } from './shots.js';
import { span, saw, popup, plug, signature, sunny, pentip } from './bridge.js';
import { flames, logs } from './wide.js';
const W = 2160, H = 3840; SHOTS.length;
window.thumb = kind => {
  const R = new T.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
  const S = new T.Scene(), cam = new T.PerspectiveCamera(50, W / H, .1, 900), pool = {};
  const F = { t: 1.3, S, prop: (k, f) => { if (!pool[k]) S.add(pool[k] = f()); return pool[k]; }, flat: (key, w, h) => { const px = 480, c = cv(w * px, h * px), g = c.getContext('2d'), x = new T.CanvasTexture(c); x.colorSpace = T.SRGBColorSpace; const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ map: x, transparent: true, alphaTest: .3, side: T.DoubleSide })); S.add(m); return { m, draw: f => { g.scale(px, px); f(g); x.needsUpdate = true; } }; } };
  const act = (n, x, y, z, k, ry, p) => { const A = new Actor(CAST[n], 6); A.draw({ t: 1.3, ...p }); const m = A.mesh(); m.position.set(x, y, z); m.rotation.y = ry; m.scale.setScalar(k); m.castShadow = false; S.add(m); return m; };
  const shot = (f = 'saturate(1.36) brightness(1.08) contrast(1.03)') => { R.render(S, cam); const o = cv(W, H), q = o.getContext('2d'); q.filter = f; q.drawImage(R.domElement, 0, 0); q.filter = 'none'; q.textAlign = 'center'; q.textBaseline = 'middle'; q.lineJoin = 'round'; return [o, q]; };
  const text = (q, s, x, y, w, layers, max = 900) => { q.font = '400px "Archivo Black"'; const px = Math.min(max, 400 * w / q.measureText(s).width); q.font = `${px}px "Archivo Black"`; for (const [c, l, dx = 0, dy = 0] of layers) { if (l) { q.lineWidth = l; q.strokeStyle = c; q.strokeText(s, x + dx, y + dy); } else { q.fillStyle = c; q.fillText(s, x + dx, y + dy); } } return px; };
  let o, q;
  if (kind === 'saw') { // she holds the huge blade towards us
    SETS.bridge(S); span(F, 0); const s = F.prop('saw', saw).set({ x: .32, z: 1.6, k: 1.5, h: .62, spin: 1.1 }); s.c.visible = false;
    act('eng', -.62, .1, 1.0, 1.95, 0, { f: .35, look: [.2, 0], mouth: 'smirk', brow: .55, raise: .3, L: [-52, -112], R: [70, -120] });
    act('boss', 1.2, .78, -.6, 1.75, 0, { f: -.3, look: [-.7, .3], mouth: 'open', raise: 1, lid: 0, pupil: .5, brow: -.8, L: [-78, -200], R: [78, -200], oL: 1, oR: 1 });
    cam.position.set(.1, 2.0, 9.4); cam.lookAt(.1, 2.55, 0); [o, q] = shot();
    const r = rng(5), cx = 880, cy = 3230; for (let i = 0; i < 90; i++) { const a = PI + .05 + r() * 1.15, d0 = 60 + r() * 500, l = 90 + r() * 330, w = 10 + r() * 22; q.strokeStyle = ['#fff6b0', '#ffd21e', '#ff8a1e', '#ff5a1a'][i % 4]; q.lineWidth = w; q.lineCap = 'round'; q.beginPath(); q.moveTo(cx + d0 * cos(a), cy + d0 * sin(a) * .8); q.lineTo(cx + (d0 + l) * cos(a), cy + (d0 + l) * sin(a) * .8); q.stroke(); }
    q.save(); q.translate(W / 2, 640); q.rotate(-.045); q.fillStyle = INK; q.beginPath(); q.roundRect(-985, -330, 1970, 660, 90); q.fill(); q.fillStyle = '#ff2f3a'; q.beginPath(); q.roundRect(-945, -290, 1890, 580, 64); q.fill(); text(q, 'BRAND NEW?', 0, 12, 1740, [[INK, 0, 14, 18], ['#ffffff', 0]]); q.restore();
  }
  if (kind === 'camp') { // the road is a tent
    SETS.hot(S); popup(F, .9, { side: 1 }); sunny(F, -30, 7.4, 0, 1.7).rotation.set(0, PI / 2, 0); const lg = F.prop('logs', logs); lg.position.set(2.3, -.28, -.8); lg.scale.setScalar(.7); flames(F, 'f', 1.3, 2.35, -.22, -.8, .72).rotation.set(0, PI / 2, 0);
    act('camper', 1.7, -.3, .18, 1.16, PI / 2, { f: .2, kneel: .95, look: [.2, 0], lid: .2, mouth: 'smile', raise: .5, L: [-34, -40], R: [54, -74], iR: g => { line(g, [[-6, 6], [52, -18]], '#8a5430', 6); dot(g, 54, -19, 12, '#fff6e8', 4); } });
    act('boss', 1.9, 0, -1.82, 1.25, PI / 2, { f: -.35, look: [-.9, .3], mouth: 'open', raise: 1, lid: 0, pupil: .55, brow: -.8, L: [-50, -212], R: [46, -212], oL: 1, oR: 1 });
    act('eng', 1.9, 0, 1.86, 1.2, PI / 2, { f: .35, look: [.9, .3], mouth: 'flat', lid: .35, raise: .2, L: [-34, -100], R: [14, -196] });
    cam.position.set(11.3, 1.6, 0); cam.lookAt(0, 1.55, 0); [o, q] = shot();
    q.save(); q.translate(W / 2, 0); text(q, 'NICE', 0, 1010 - 560, 1050, [[INK, 130], ['#ffffff', 62], ['#12b86a', 0]]); text(q, 'TENT!', 0, 960, 1500, [[INK, 130], ['#ffffff', 62], ['#12b86a', 0]]); q.restore();
  }
  if (kind === 'who') { // caught in the torch light
    SETS.night(S); S.night = 1; for (const c of S.children) { if (c.isDirectionalLight) { c.color.set('#c0ccff'); c.intensity = 3.2; } if (c.isHemisphereLight) { c.color.set('#c0c4ff'); c.intensity = 2.7; } } span(F, .95); plug(F, .95, 0); signature(F, .72, 0, .035, 0, .92); const [px, pz] = pentip(.72, .92);
    const st = F.prop('stick', () => kit(k => k.add(paint('#c8783c'), new T.CylinderGeometry(.07, .025, 1.3, 8).translate(0, .65, 0)))); st.position.set(px, .03, pz); st.rotation.set(-.75, 0, .1);
    act('thief', .1, .05, -1.0, 1.85, 0, { f: 0, look: [0, 0], lid: 0, pupil: .6, raise: 1, brow: -.7, mouth: 'grit', sweat: 3, L: [-44, -88], R: [28, -96] }).rotation.x = -.2;
    cam.position.set(0, 4.5, 5.6); cam.lookAt(0, 1.55, -.5); [o, q] = shot('saturate(1.3) brightness(1.12)');
    const l = q.createRadialGradient(W / 2, 2050, 700, W / 2, 2050, 1500); l.addColorStop(0, 'rgba(255,240,150,.0)'); l.addColorStop(.5, 'rgba(30,24,110,.22)'); l.addColorStop(1, 'rgba(20,14,80,.4)'); q.fillStyle = l; q.fillRect(0, 0, W, H); q.globalCompositeOperation = 'soft-light'; const h = q.createRadialGradient(W / 2, 2050, 0, W / 2, 2050, 1050); h.addColorStop(0, 'rgba(255,240,130,.95)'); h.addColorStop(1, 'rgba(255,240,130,0)'); q.fillStyle = h; q.fillRect(0, 0, W, H); q.globalCompositeOperation = 'source-over';
    const tape = (y, a, s, col) => { q.save(); q.translate(W / 2, y); q.rotate(a); q.fillStyle = INK; q.fillRect(-1500, -262, 3000, 524); q.fillStyle = col; q.fillRect(-1500, -230, 3000, 460); for (const e of [-1, 1]) for (let i = -30; i < 30; i++) { q.fillStyle = INK; q.beginPath(); const x = i * 100, y0 = e * 230, y1 = e * 172; q.moveTo(x, y0); q.lineTo(x + 50, y0); q.lineTo(x + 80, y1); q.lineTo(x + 30, y1); q.fill(); } text(q, s, 0, 16, 1700, [[INK, 0]], 420); q.restore(); };
    tape(470, -.07, 'WHO DID IT?', '#ffd91a');
  }
  return o.toDataURL('image/png').slice(22); };
