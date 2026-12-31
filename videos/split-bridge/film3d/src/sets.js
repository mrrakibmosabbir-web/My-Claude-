// the places: open country, the boss's office, the driver's cab, the control room in the head
import { T, INK, PI, sin, cos, rng, paint, stone, planks, ground, kit, card, halo, sky, ridge, lights, tone } from './core.js';
import { tower, cables, WATER } from './bridge.js';
import { windowed, table, lamp, beamlight, chair, books, GOLDM, DARKW } from './parts.js';
const tree = (k, x, z, h, i) => { k.cyl(paint('#9a6238'), .16 * h, .11 * h, .9 * h, x, 0, z, 8); const c = ['#4fae54', '#6cc45c', '#3f9c5c'][i % 3]; for (const [a, b, r] of [[0, 1.35, .72], [-.42, 1.1, .5], [.44, 1.15, .52], [.1, 1.85, .5]]) k.add(paint(c), new T.IcosahedronGeometry(r * h, 1), x + a * h, b * h, z, i); };
export const SETS = {
  plain(sc) {
    sc.fog = new T.Fog('#d4ecf4', 60, 240); sky(sc, '#1f86e8', '#74c4f8', '#e4f6ff', 13, 5); ridge(sc, 185, 30, '#7ab4c8', 5, 0, -3); ridge(sc, 120, 13, '#6cba7c', 9, 0, -1);
    lights(sc, { at: [9, 15, 11], to: [0, 0, -3], i: 3.3, h: 2.3, r: 17, sun: '#fff2d0', up: '#dcecff', down: '#a8c078' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 420, 420); const r = rng(8); for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1; tree(k, s * (36 + r() * 30), 4 - i * 3.1 + r() * 2, 1.1 + r() * .9, i); } for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1, x = s * (33 + r() * 25), z = 8 - r() * 90; k.add(paint(i % 3 ? '#5cb84c' : '#e8c8a0'), new T.IcosahedronGeometry(.3 + r() * .5, 0), x, .15, z, r() * 6); } }));
  },
  dusk(sc) {
    sc.fog = new T.Fog('#ffc890', 50, 210); sky(sc, '#6a5ad0', '#ff9a6a', '#ffe0a0', 12, 5); ridge(sc, 185, 30, '#a878b8', 5, 0, -3); ridge(sc, 120, 13, '#8a9a6c', 9, 0, -1);
    lights(sc, { at: [9, 15, 11], to: [0, 0, -3], i: 2.7, h: 2.6, r: 17, sun: '#ffc890', up: '#ffd8d0', down: '#a8c078' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 420, 420); const r = rng(8); for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1; tree(k, s * (36 + r() * 30), 4 - i * 3.1 + r() * 2, 1.1 + r() * .9, i); } for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1, x = s * (33 + r() * 25), z = 8 - r() * 90; k.add(paint(i % 3 ? '#5cb84c' : '#e8c8a0'), new T.IcosahedronGeometry(.3 + r() * .5, 0), x, .15, z, r() * 6); } }));
  },
  city(sc) { // a street between coloured houses
    sc.fog = new T.Fog('#d8ecf8', 40, 170); sky(sc, '#1f86e8', '#74c4f8', '#e4f6ff', 13, 5); lights(sc, { at: [7, 16, 11], to: [0, 0, -3], i: 3.1, h: 2.5, r: 15, sun: '#fff2d0', up: '#dcecff', down: '#c8b8a8' });
    const C = ['#ff8a6a', '#ffd070', '#7cc8d8', '#f0a0c0', '#9ad08a', '#b8a0e8'], r = rng(4);
    sc.add(kit(k => { k.floor(paint('#d8ccc0'), 120, 260, 0, 0, -90); for (const s of [-1, 1]) for (let i = 0; i < 15; i++) { const z = 5 - i * 6.4, h = 5 + r() * 6, c = C[(i + (s > 0 ? 3 : 0)) % 6], x = s * 9.6, q = x - s * 2.55; k.box(paint(c), 5, h, 5.8, x, 0, z); k.box(paint(tone(c, -.25)), 5.3, .35, 6.1, x, h, z); for (let a = 0; a < Math.floor(h / 1.9) - 1; a++) for (const o of [-1.6, 0, 1.6]) { k.box(paint('#fffaf0'), .1, 1.15, 1.0, q, 2.4 + a * 1.75, z + o, 0, { line: 0 }); k.box(paint('#4a8ac8', .15), .14, .95, .8, q, 2.5 + a * 1.75, z + o, 0, { line: 0 }); } k.box(paint('#5a4a5c'), .14, 1.7, 1.0, q, 0, z); k.box(paint(i % 2 ? '#ff5a5a' : '#3f9ad8'), 1, .14, 4.4, q - s * .4, 1.85, z); if (i % 2) tree(k, s * 5.6, z + 3, 1.0, i); } }));
  },
  land(sc) {
    sc.fog = new T.Fog('#d4ecf4', 60, 240); sky(sc, '#1f86e8', '#74c4f8', '#e4f6ff', 13, 5); ridge(sc, 185, 30, '#7ab4c8', 5, 0, -3); ridge(sc, 120, 13, '#6cba7c', 9, 0, -1);
    lights(sc, { at: [9, 15, 11], to: [0, 0, -3], i: 3.3, h: 2.3, r: 17, sun: '#fff2d0', up: '#dcecff', down: '#a8c078' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 420, 420); const r = rng(8); for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1; tree(k, s * (15 + r() * 22), 4 - i * 3.1 + r() * 2, 1.1 + r() * .9, i); } for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1, x = s * (13 + r() * 16), z = 8 - r() * 90; k.add(paint(i % 3 ? '#5cb84c' : '#e8c8a0'), new T.IcosahedronGeometry(.3 + r() * .5, 0), x, .15, z, r() * 6); } }));
  },
  storm(sc) {
    sc.fog = new T.Fog('#a8c4dc', 40, 190); sky(sc, '#4a68a8', '#7c9ed0', '#c8dcec', 26, 5); ridge(sc, 185, 30, '#6a94b8', 5, 0, -3); ridge(sc, 120, 13, '#5ca47c', 9, 0, -1);
    lights(sc, { at: [9, 15, 11], to: [0, 0, -3], i: 2.5, h: 2.6, r: 17, sun: '#e8f0ff', up: '#d0e2ff', down: '#a8c078' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 420, 420); const r = rng(8); for (let i = 0; i < 46; i++) { const s = i % 2 ? 1 : -1; tree(k, s * (15 + r() * 22), 4 - i * 3.1 + r() * 2, 1.1 + r() * .9, i); } for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1, x = s * (13 + r() * 16), z = 8 - r() * 90; k.add(paint(i % 3 ? '#5cb84c' : '#e8c8a0'), new T.IcosahedronGeometry(.3 + r() * .5, 0), x, .15, z, r() * 6); } }));
  },
  lab(sc) { // plain studio for the explanation
    sc.fog = new T.Fog('#ffe2a0', 30, 90); sc.background = new T.Color('#ffd98a'); lights(sc, { at: [5, 9, 9], to: [0, 0, 0], i: 2.9, h: 2.6, r: 9, sun: '#fff4dc', up: '#fff4e0', down: '#e0b070' });
    sc.add(kit(k => { const B = c => new T.MeshBasicMaterial({ color: c, fog: false }); k.floor(paint('#f0b45c'), 60, 40, 0, -1.25, 0); k.box(B('#ffd070'), 60, 16, .3, 0, -1.25, -8); for (let i = 0; i < 13; i++) k.box(B('#ffe09c'), .5, 16, .1, (i - 6) * 2.2, -1.25, -7.8, 0, { line: 0 }); }));
  },
  office(sc) {
    sc.fog = new T.Fog('#ffe8cc', 18, 60); sc.background = new T.Color('#a8e0f8'); lights(sc, { at: [6, 8, 8], to: [0, 0, -1], i: 3.2, h: 3, r: 8, sun: '#fff0d0', up: '#f0f4ff', down: '#d8a888' });
    const wall = paint('#7cc8d8'), wd = planks('#e8b880', 4, 1.4, true);
    sc.add(kit(k => { k.floor(planks('#d89a64', 5, 3), 12, 14, 0, 0, 1); windowed(k, wall, wd, 12, 7, [-3.6, 3.6], 0, -3.4, 0, 1.2, 2.2, 1.8); windowed(k, wall, wd, 12, 7, [], 5.8, 1, -PI / 2); windowed(k, wall, wd, 12, 7, [], -5.8, 1, PI / 2);
      k.box(paint('#fffaf0'), 3.4, 2.3, .1, 0, 1.5, -3.18); for (const [w, h, x, y] of [[3.6, .12, 0, 1.42], [3.6, .12, 0, 3.78], [.12, 2.4, -1.75, 1.44], [.12, 2.4, 1.75, 1.44]]) k.box(paint('#d8583a'), w, h, .16, x, y, -3.16); table(k, 2.8, 1, .85, 0, -1.4, '#c07848'); chair(k, -3.2, -1.2, .7, '#e8a83a'); k.box(planks('#a8683c', 3, .9), 1.1, 1.8, .7, 4.4, 0, -2.7); books(k, 3.95, 4.85, 1.8, -2.7); k.cyl(paint('#ffb83a'), .14, .3, .5, 1.0, .85, -1.4, 12); k.box(paint('#e8583a'), .5, .08, .36, -.9, .85, -1.3); }));
    const l = card(3.2, 2.1, (g, w, h) => { g.fillStyle = '#eaf6ff'; g.fillRect(0, 0, w, h); g.strokeStyle = '#9cc4e4'; g.lineWidth = .02; for (let i = 1; i < 11; i++) { g.beginPath(); g.moveTo(i * .3, 0); g.lineTo(i * .3, h); g.stroke(); } for (let i = 1; i < 7; i++) { g.beginPath(); g.moveTo(0, i * .3); g.lineTo(w, i * .3); g.stroke(); } g.strokeStyle = INK; g.lineWidth = .34; g.beginPath(); g.moveTo(.3, h / 2); g.lineTo(w - .3, h / 2); g.stroke(); g.strokeStyle = '#ffd23a'; g.lineWidth = .05; g.setLineDash([.18, .14]); g.stroke(); }); l.position.set(0, 2.62, -3.1); sc.add(l); beamlight(sc, 3.6, 3.5, -2.6, 1.6, 5, 0, .5, .14);
  },
  cab(sc) { // we look in through the windscreen; the country runs away behind the driver
    sc.fog = new T.Fog('#d4ecf4', 50, 200); sky(sc, '#1f86e8', '#74c4f8', '#e4f6ff', 13, 5); ridge(sc, 120, 13, '#6cba7c', 9, 0, -2); lights(sc, { at: [4, 7, 9], to: [0, 1, 0], i: 2.9, h: 2.8, r: 8, sun: '#fff2d0', up: '#e4f0ff', down: '#c8a898' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 300, 300, 0, -1.2); }));
    sc.add(kit(k => { const r = paint('#e8483a'), rd = paint('#b8342c'), t = paint('#e8b88c'), s = paint('#4a6ab0'), d = paint('#5a4a5c'), ch = paint('#eef2f8'); k.box(t, 3.6, 1.05, .12, 0, 0, -1.25); k.box(t, 3.6, .5, .12, 0, 2.45, -1.25); for (const q of [-1, 1]) { k.box(t, .5, 1.5, .12, q * 1.55, 1, -1.25); k.box(rd, .14, 1.05, 2.6, q * 1.8, 0, 0); k.box(r, .16, 1.9, .16, q * 1.82, 1, 1.15); k.box(r, .16, 1.9, .2, q * 1.82, 1, -1.2); k.box(ch, .1, .1, .5, q * 1.72, .8, .3); }
      k.box(r, 3.8, .22, 2.7, 0, 2.86, -.05); k.box(s, 1.35, 1.15, .28, 0, .3, -.62); k.box(s, .8, .42, .26, 0, 1.5, -.62); k.box(d, 3.6, .3, .5, 0, .42, 1.2); k.box(paint('#7a6a7c'), 3.5, .08, .6, 0, .72, 1.2); for (const [x, c] of [[-1.25, '#ffd23a'], [1.2, '#8fe0a0']]) k.cyl(paint(c, .3), .13, .13, .06, x, .8, 1.25, 14); k.box(r, 3.9, 1.6, .2, 0, -1.16, 1.5); k.box(ch, 3.7, .1, .24, 0, .36, 1.52); }));
    const fz = new T.Group(); for (let i = 0; i < 2; i++) { const b = halo(.01, '#fff', 0); fz.add(b); } sc.add(fz);
  },
  mind(sc) {
    sc.fog = new T.Fog('#e8a8c8', 14, 40); sc.background = new T.Color('#d87aa8'); lights(sc, { at: [4, 8, 8], to: [0, 0, -1], i: 2.8, h: 2.9, r: 8, sun: '#fff0e4', up: '#ffe4f4', down: '#c888b8' });
    const wall = paint('#f094b8'), rib = paint('#d86c9c'), con = paint('#6a5ac0'), c2 = paint('#8a7ae0');
    sc.add(kit(k => { k.floor(paint('#c86a9c'), 14, 16, 0, 0, 2); k.box(wall, 14, 8, .3, 0, 0, -3.6); for (const s of [-1, 1]) k.box(wall, .3, 8, 14, s * 5.4, 0, 2); for (let i = 0; i < 9; i++) { const x = (i - 4) * 1.25; k.add(rib, new T.TorusGeometry(.7 + (i % 2) * .25, .13, 8, 20, PI), x, .2 + (i % 3) * 1.7 + 3.0, -3.42, 0, { rz: (i % 2 ? 1 : -1) * .7 }); }
      k.box(paint('#3b3558'), 4.0, 3.0, .2, 0, 1.95, -3.35); k.box(con, 3.8, .85, .8, 0, 0, -1.9); k.box(c2, 3.9, .1, 1, 0, .85, -1.85); for (let i = 0; i < 7; i++) k.cyl(paint(['#ffd23a', '#8fe0a0', '#ff6a5a'][i % 3], .5), .1, .1, .07, -1.5 + i * .3, .95, -1.6, 12); k.cyl(con, .3, .34, .12, 1.35, .95, -1.75, 14); }));
  },
};
// ---------------------------------------------------------------- the airplane factory, the shop, the cabin, the cockpit, the sky
const seatback = (k, x, z, c = '#3f6ad8') => { k.box(paint(c), 1.0, .72, .2, x, .08, z); k.box(paint('#fffaf0'), .62, .16, .06, x, .62, z + .1, 0, { line: 0 }); k.box(paint(tone(c, -.2)), .8, .26, .05, x, .2, z + .11, 0, { line: 0 }); };
Object.assign(SETS, {
  hall(sc) { // big bright test hall
    sc.fog = new T.Fog('#ffe6d0', 26, 80); sc.background = new T.Color('#ffd9b8'); lights(sc, { at: [6, 12, 10], to: [0, 0, -1], i: 3.0, h: 2.9, r: 12, sun: '#fff2dc', up: '#fff0f4', down: '#c8b0d8' });
    const wall = paint('#ffc49a'), beam = paint('#f0607a'), f = paint('#c8bcec'), line = paint('#ffffff'), y = paint('#ffd23a'), d = paint('#3a3458');
    sc.add(kit(k => { k.floor(f, 40, 50, 0, 0, 0); for (const s of [-1, 1]) k.box(line, .12, .012, 40, s * 2.7, 0, 0, 0, { line: 0 }); k.box(wall, 34, 13, .3, 0, 0, -10); for (let i = -3; i < 4; i++) { k.box(beam, .45, 13, .4, i * 4.4 + 2.2, 0, -9.7); k.box(paint('#a8e4ff', .35), 3.0, 2.6, .12, i * 4.4, 6.0, -9.8); k.box(paint('#fffaf0'), .1, 2.6, .16, i * 4.4, 6.0, -9.76, 0, { line: 0 }); k.box(paint('#fffaf0'), 3.0, .1, .16, i * 4.4, 7.25, -9.76, 0, { line: 0 }); }
      for (let i = 0; i < 26; i++) k.box(i % 2 ? y : d, 1.25, .5, .1, (i - 12.5) * 1.25, .0, -9.6, 0, { line: 0 }); k.box(beam, 34, .4, .4, 0, 5.3, -9.65);
      for (const [x, z, h] of [[-5.4, -7.6, 1.6], [-6.6, -6.8, 1.1], [5.8, -7.8, 1.3], [6.6, -6.6, 2.0]]) { k.box(paint('#e8a868'), h, h, h, x, 0, z, .3); k.box(paint('#fffaf0'), h * .22, h * 1.01, h * 1.01, x, 0, z, .3, { line: 0 }); } }));
  },
  store(sc) { // grocery store
    sc.fog = new T.Fog('#f0fff4', 20, 60); sc.background = new T.Color('#c8f4e0'); lights(sc, { at: [5, 9, 8], to: [0, 0, -1], i: 2.9, h: 3, r: 9, sun: '#fffaf0', up: '#f4fbff', down: '#b8d8c8' });
    const C = ['#ff5470', '#ffd23a', '#22b8c0', '#8a6af0', '#ff8a3c', '#5ac05a', '#ff9ac0'], r = rng(12);
    sc.add(kit(k => { k.floor(paint('#f4f0ff'), 24, 24); for (let i = -5; i < 6; i++) for (let j = -5; j < 4; j++) if ((i + j) % 2 === 0) k.box(paint('#a8e0d0'), 1, .01, 1, i, 0, j, 0, { line: 0 }); k.box(paint('#8adcc0'), 24, 9, .3, 0, 0, -4.4);
      for (let s = 0; s < 4; s++) { k.box(paint('#fffaf0'), 11, .12, .8, 0, .5 + s * 1.05, -3.8); for (let x = -5.2; x < 5.2;) { const w = .3 + r() * .28, h = .4 + r() * .42; k.box(paint(C[r() * 7 | 0]), w - .04, h, .5, x + w / 2, .62 + s * 1.05, -3.75); x += w; } } for (const x of [-5.5, 0, 5.5]) k.box(paint('#fffaf0'), .14, 4.6, .8, x, 0, -3.82); }));
    const s = card(4.6, 1.1, (g, w, h) => { g.fillStyle = INK; g.beginPath(); g.roundRect(0, 0, w, h, .2); g.fill(); g.fillStyle = '#ff5470'; g.beginPath(); g.roundRect(.08, .08, w - .16, h - .16, .15); g.fill(); g.font = '.66px Archivo Black'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; g.fillText('GROCERIES', w / 2, h / 2 + .03); }, 200); s.position.set(0, 4.5, -3.2); sc.add(s);
  },
  cabin(sc) { // inside the airliner, we look back along the aisle
    sc.fog = new T.Fog('#fff0e0', 14, 40); sc.background = new T.Color('#ffe8d0'); lights(sc, { at: [2, 6, 7], to: [0, 0, -2], i: 2.4, h: 3.3, r: 7, sun: '#fff4e4', up: '#fff8f0', down: '#d8c0d8' });
    const w = paint('#fff4e4'), s0 = paint('#6ac8ff', .4), tr = paint('#ffffff');
    sc.add(kit(k => { k.floor(paint('#7ab8c8'), 5, 22, 0, 0, -6); k.box(paint('#ffb86a'), 5, 5, .2, 0, 0, -12); for (const q of [-1, 1]) { k.box(w, .2, 2.6, 22, q * 2.05, 0, -6); k.box(w, .2, 1.4, 22, q * 1.88, 2.45, -6, 0, { rz: q * .45 }); k.box(paint('#ffd0a0'), .9, .55, 21, q * 1.45, 2.62, -6); for (let i = 0; i < 12; i++) { k.box(tr, .08, .82, .6, q * 1.95, 1.25, 1.4 - i * 1.6); k.box(s0, .1, .66, .44, q * 1.93, 1.33, 1.4 - i * 1.6, 0, { line: 0 }); k.box(paint('#ff9a5a'), .03, .42, 1.3, q * 1.0, 2.68, 1.4 - i * 1.6, 0, { line: 0 }); } } k.box(paint('#fffaf0', .3), 2.2, .1, 22, 0, 3.42, -6);
      for (const z of [.55, -1.05, -2.65, -4.25, -5.85]) for (const q of [-1, 1]) seatback(k, q * .98, z); }));
  },
  seat(sc) { // window seat, the wall is parallel to the picture
    sc.fog = new T.Fog('#ffe0c8', 60, 260); sky(sc, '#ff9a8a', '#ffc890', '#fff0c8', 24, 7); lights(sc, { at: [-3, 5, 7], to: [0, 1, 0], i: 2.6, h: 3, r: 6, sun: '#ffe4c0', up: '#fff0ec', down: '#d8b0c0' });
    const sh = new T.Shape(); sh.moveTo(-4, -1); sh.lineTo(4, -1); sh.lineTo(4, 7); sh.lineTo(-4, 7); sh.closePath(); const o = new T.Path(), X = -.52, Y = 2.15, a = .92, b = 1.22, R = .6; o.moveTo(X - a + R, Y - b); o.lineTo(X + a - R, Y - b); o.quadraticCurveTo(X + a, Y - b, X + a, Y - b + R); o.lineTo(X + a, Y + b - R); o.quadraticCurveTo(X + a, Y + b, X + a - R, Y + b); o.lineTo(X - a + R, Y + b); o.quadraticCurveTo(X - a, Y + b, X - a, Y + b - R); o.lineTo(X - a, Y - b + R); o.quadraticCurveTo(X - a, Y - b, X - a + R, Y - b); sh.holes.push(o);
    const pts = o.getPoints(10).slice(0, -1).map(p => new T.Vector3(p.x, p.y, .06)); const c = new T.CatmullRomCurve3(pts, true);
    sc.add(kit(k => { k.add(paint('#fff0dc'), new T.ExtrudeGeometry(sh, { depth: .06, bevelEnabled: false }), 0, 0, -.9); k.add(paint('#ffffff'), new T.TubeGeometry(c, 80, .1, 8, true), 0, 0, -.88); k.box(paint('#ff9a5a'), 8, .16, .1, 0, .42, -.82); k.box(paint('#3f6ad8'), 1.5, 2.5, .3, .72, 0, -.45); k.box(paint('#fffaf0'), .95, .4, .06, .72, 2.0, -.28); k.box(paint('#3f6ad8'), 1.5, .62, .3, .62, 0, 1.0); k.box(paint('#fffaf0'), .16, .1, 1.3, -.28, .66, .4); }));
  },
  cockpit(sc) { // the two pilots seen through the front window
    sc.fog = new T.Fog('#dff2ff', 20, 60); sc.background = new T.Color('#5a68a8'); lights(sc, { at: [2, 6, 9], to: [0, 1, 0], i: 2.9, h: 3, r: 7, sun: '#fff4e0', up: '#eef4ff', down: '#8a90c0' });
    const g = paint('#7a88c8'), d = paint('#3a4478'), C = ['#ffd23a', '#5ae08a', '#ff5470', '#6ad8ff'], r = rng(3);
    sc.add(kit(k => { k.floor(d, 8, 8); k.box(g, 8, 6, .3, 0, 0, -2.2); k.box(paint('#a8b4e8'), 1.3, 2.5, .1, 0, 0, -2.0); k.ball(paint('#ffd23a'), .07, .45, 1.2, -1.9); for (const q of [-1, 1]) { k.box(paint('#4a549a'), 2.0, 3.0, .3, q * 2.1, 0, -1.95); for (let i = 0; i < 28; i++) k.box(paint(C[r() * 4 | 0], .5), .13, .1, .06, q * (1.35 + (i % 4) * .22), .9 + (i >> 2) * .27, -1.78, 0, { line: 0 }); k.box(paint('#ff8a3c'), .95, 1.7, .25, q * .78, .1, -.55); }
      k.box(d, 5, .85, .7, 0, 0, 1.0); k.box(paint('#4a549a'), 5, .12, .8, 0, .82, 1.0); for (let i = 0; i < 9; i++) k.cyl(paint(C[i % 4], .5), .05, .05, .06, -1.3 + i * .325, .94, 1.15, 10); k.box(d, 5, .6, .9, 0, 3.1, .3); for (let i = 0; i < 12; i++) k.box(paint(C[i % 4], .5), .11, .09, .05, -1.3 + (i % 6) * .5, 3.2 + (i > 5 ? .2 : 0), .77, 0, { line: 0 }); }));
  },
  air(sc) { // high above the clouds
    sc.fog = new T.Fog('#c8ecff', 60, 220); sky(sc, '#2a7af0', '#6ac4ff', '#dcf6ff', 22, 11); lights(sc, { at: [8, 14, 10], to: [0, 1, -2], i: 3.1, h: 2.7, r: 12, sun: '#fff4d8', up: '#dcecff', down: '#c8dcf4' });
    const r = rng(21); sc.add(kit(k => { const c = paint('#ffffff', .12); for (let i = 0; i < 34; i++) { const x = (r() - .5) * 60, z = -12 - r() * 60, y = -7 - r() * 3; for (let j = 0; j < 5; j++) k.add(c, new T.SphereGeometry(1.6 + r() * 2, 14, 10), x + (j - 2) * 1.9, y + r() * 1.2, z + r() * 2, 0, { line: 0 }); } }));
  },
});

// ---------------------------------------------------------------- the new bridge over the river
const riverside = (sc, o = {}) => {
    sc.fog = new T.Fog(o.fog || '#d4f0ff', 70, 260); sky(sc, ...(o.sky || ['#1288f0', '#5cc4ff', '#dcf6ff', 12, 5])); ridge(sc, 185, 30, o.r1 || '#6cc0b0', 5, 0, -8); ridge(sc, 125, 15, o.r2 || '#5cc468', 9, 0, -8);
    lights(sc, { at: [8, 15, 11], to: [0, 0, -2], i: 3.3, h: 2.5, r: 17, sun: o.sun || '#fff2d0', up: '#dcf0ff', down: '#a0c8d8' });
    sc.add(kit(k => { tower(-17)(k); tower(22)(k); cables([-55, -17, 22, 50])(k);
      const g = ground('#8ee05c', '#5cb844', 9, 900), sand = paint('#ffe0a0'), r = rng(8); // green banks at the end of the bridge and along the sides
      k.box(g, 300, 5.2, 90, 0, -5.4, -104); k.box(sand, 300, 1.2, 3, 0, -5.4, -58.2); for (const s of [-1, 1]) { k.box(g, 60, 4, 260, s * 78, -6, 0); k.box(sand, 4, 1.1, 260, s * 46.5, -5.7, 0); }
      for (let i = 0; i < 34; i++) { const s = i % 2 ? 1 : -1; tree(k, s * (5 + r() * 40), -61 - r() * 26, 1.8 + r() * 1.4, i); } for (let i = 0; i < 40; i++) { const s = i % 2 ? 1 : -1; k.add(paint(['#4fae54', '#6cc45c', '#3f9c5c'][i % 3]), new T.IcosahedronGeometry(1.8 + r() * 1.8, 1), s * (50 + r() * 12), -1 + r(), 30 - i * 2.4, i); }
      for (const [x, z, c] of [[-14, -66, '#ff8a6a'], [13, -68, '#ffd070'], [21, -65, '#8ac8f0']]) { k.box(paint(c), 4, 3.4, 4, x, -.2, z); k.add(paint('#d8483a'), new T.ConeGeometry(3.4, 2, 4).rotateY(PI / 4), x, 4.2, z); } }));
};
Object.assign(SETS, {
  bridge: sc => riverside(sc),
  night: sc => riverside(sc, { fog: '#4a5aa8', sky: ['#1a1f6a', '#3a4ab0', '#7a86dc', 7, 5, 1], r1: '#3f58a0', r2: '#2f6a78' }),
  hot: sc => riverside(sc, { fog: '#ffe6b0', sky: ['#ff8a2a', '#ffc04a', '#fff0b8', 3, 5], r1: '#e8a86a', r2: '#a8c04c', sun: '#ffe0a0' }),
});
