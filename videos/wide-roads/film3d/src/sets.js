// the places: open country, the boss's office, the driver's cab, the control room in the head
import { T, INK, PI, sin, cos, rng, paint, stone, planks, ground, kit, card, halo, sky, ridge, lights, tone } from './core.js';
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
