// the places: open field, workshop, border, beach, hedgerow lane, repair camp
import { T, INK, PI, sin, cos, rng, mat, tex, wash, speck, paint, stone, planks, roof, ground, kit, card, halo, sky, ridge, lights } from './core.js';
import { windowed, table, lamp, beamlight, GOLDM, WOOD, DARKW } from './parts.js';
import { hogK } from './things.js';
const pine = (k, x, z, h, i = 0) => { k.cyl(paint('#7a4a30'), .2 * h, .14 * h, 1.1 * h, x, 0, z, 7); for (let j = 0; j < 4; j++) k.add(paint(['#3f8a5c', '#4a9a62', '#3a7a62'][i % 3]), new T.ConeGeometry((1.75 - j * .36) * h, 1.9 * h, 9), x, (1.7 + j * 1.02) * h, z, j); };
const leafy = (k, x, z, h, i = 0) => { k.cyl(paint('#7a4a30'), .18 * h, .13 * h, 1.4 * h, x, 0, z, 7); for (const [a, b, q] of [[0, 2.2, 1], [.6, 1.8, .7], [-.6, 1.9, .75]]) k.ball(paint(['#6aae54', '#7fbe5c', '#5a9e54'][i % 3]), q * h, x + a * h, b * h, z); };
const bags = (k, x, z, n, rows, ry = 0) => { for (let j = 0; j < rows; j++) for (let i = 0; i < n - j; i++) { const o = (i - (n - j - 1) / 2) * .62; k.add(paint(['#d8bc84', '#ccae74', '#e2c890'][(i + j) % 3]), new T.CapsuleGeometry(.17, .32, 4, 10).rotateZ(PI / 2), x + o * cos(ry), .17 + j * .3, z - o * sin(ry), ry); } };
const rocks = (k, n, seed, near, far) => { const r = rng(seed); for (let i = 0; i < n; i++) { const s = r() < .5 ? -1 : 1, x = s * (near + r() * far), z = -45 + r() * 48; r() < .5 ? k.add(paint('#b0a89c'), new T.IcosahedronGeometry(.2 + r() * .4, 0), x, .1, z, r() * 6) : k.add(paint('#8ab050'), new T.IcosahedronGeometry(.3 + r() * .4, 1), x, .15, z); } };

export const SETS = {
  field(sc) { // where the trap is shown: dirt track, grass, sandbags, hills
    sc.fog = new T.Fog('#e6ead2', 50, 210); sky(sc, '#2f7fe0', '#86c4f4', '#f0f0d8', 18, 8); ridge(sc, 180, 50, '#8a9ed0', 5, 1, -3); ridge(sc, 120, 20, '#7aa47c', 8, 0, -2);
    lights(sc, { at: [9, 14, 13], to: [0, 0, -1], i: 3.5, h: 2.1, r: 13, sun: '#fff0cc', up: '#d8e6ff', down: '#c0a478' });
    sc.add(kit(k => { k.floor(ground('#a8cc68', '#74a448', 9), 300, 300); k.floor(ground('#e0bc84', '#b8925c', 7, 500), 60, 17, 0, .02, 2); k.floor(ground('#e0bc84', '#b8925c', 7, 500), 6, 120, 0, .025, -50); const r = rng(5);
      for (let i = 0; i < 70; i++) { const s = r() < .5 ? -1 : 1; (i % 3 ? leafy : pine)(k, s * (8 + r() * 45), -85 + r() * 74, .9 + r() * .8, i); }
      bags(k, -4.4, -4.6, 6, 3, .25); bags(k, 4.8, -5.2, 6, 3, -.3); rocks(k, 40, 4, 4.4, 14);
      for (let i = 0; i < 9; i++) { const x = -16 + i * 4; k.cyl(planks(WOOD, 3, 1, true), .07, .06, 1.3, x, 0, -8.5, 7); if (i < 8) for (const y of [.6, 1.05]) k.box(paint('#8a8694'), 4, .025, .025, x + 2, y, -8.5, 0, { line: 0 }); } }));
  },
  works(sc) { // steel workshop
    sc.fog = new T.Fog('#f0c898', 14, 42); sc.background = new T.Color('#a8d8f0'); lights(sc, { at: [8, 9, 5], to: [0, 0, -1.5], i: 3.6, h: 2.9, r: 9, sun: '#ffe4b4', up: '#e4ecff', down: '#d0a078' });
    const wall = stone('#d08a64', 6, 2.4), wd = planks('#6a7f98', 4, 1.4, true);
    sc.add(kit(k => { k.floor(planks('#c8a070', 4, 3), 13, 16, 0, 0, 1); windowed(k, wall, wd, 13, 5.2, [-3.6, 0, 3.6], 6.3, 0, -PI / 2, 1.5, 2.7, 1.9); windowed(k, wall, wd, 13, 5.2, [], -6.3, 0, PI / 2); windowed(k, wall, wd, 13, 5.2, [-3, 0, 3], 0, -6, 0, 1.6, 2.7, 1.9); windowed(k, wall, wd, 13, 5.2, [], 0, 9.5, PI);
      k.add(planks('#8a96a8', 5, 2), new T.PlaneGeometry(13, 16).rotateX(PI / 2), 0, 5.2, 1, 0, { line: 0 }); for (const z of [-4, -1, 2]) { k.box(paint('#5a6a84'), 13, .24, .24, 0, 4.7, z); for (const x of [-4, 0, 4]) k.box(paint('#5a6a84'), .1, .7, .1, x, 4.5, z, 0, { rz: .7 }); }
      for (let i = 0; i < 9; i++) k.box(planks('#b4623f', 3, 1.1), 3, .16, .16, -4.2, (i / 3 | 0) * .17, -4.6 + (i % 3) * .2, .1); table(k, 2.4, .9, .85, 3.9, -4.6); k.box(paint('#d8483a'), .7, .4, .4, 3.4, .85, -4.6); k.cyl(paint('#8a90a0'), .16, .16, .3, 4.4, .85, -4.6, 12);
      hogK(k, -3.6, -2.4, .6, .85); hogK(k, 3.8, -2.2, 1.4, .85); lamp(sc, k, -1.9, 3.3, -2); lamp(sc, k, 1.9, 3.3, -2);
      k.cyl(paint('#4a4654'), .5, .42, .25, 0, 0, -4.4, 16); k.cyl(paint('#6a6676'), .24, .2, .5, 0, .25, -4.4, 12); k.box(paint('#7c7888'), 1, .28, .44, 0, .72, -4.4); }));
    for (const z of [-3.6, 0, 3.6]) beamlight(sc, 6.1, 4, z, 1.8, 7, 0, 0, .2).rotation.set(0, 0, -.98);
  },
  border(sc) { // mountains, pines, bunkers, one road through the line
    sc.fog = new T.Fog('#e4e4dc', 45, 190); sky(sc, '#3a78d0', '#90c0ec', '#f4e8cc', 20, 11); ridge(sc, 180, 62, '#8494c8', 9, 1, -3); ridge(sc, 120, 26, '#6f9c80', 6, 0, -2); lights(sc, { at: [14, 15, 14], to: [0, 0, -5], i: 3.4, h: 2, r: 19, sun: '#ffeac4', up: '#d8e4ff', down: '#b8a478' });
    sc.add(kit(k => { k.floor(ground('#a4c464', '#6f9a44', 9), 300, 300); k.floor(ground('#dcb884', '#b08c58', 7, 400), 5.4, 300, 0, .02, 0); const r = rng(9); for (let i = 0; i < 90; i++) { const s = r() < .5 ? -1 : 1; pine(k, s * (9 + r() * 50), -88 + r() * 80, .9 + r() * .9, i); }
      const c = stone('#c4bfb6', 3, 3); for (const s of [-1, 1]) { k.box(c, 4.4, 2.1, 3.4, s * 7.4, 0, -7.5); k.box(paint('#a8c070'), 4.8, .3, 3.8, s * 7.4, 2.1, -7.5); k.box(paint('#2c2834'), 2.2, .3, .1, s * 7.4, 1.25, -5.78); k.box(paint('#8a8690'), 2.6, .12, .3, s * 7.4, 1.6, -5.7); }
      for (let i = 0; i < 6; i++) for (const s of [-1, 1]) { hogK(k, s * (3.6 + i * 2.1), -2.2 - (i % 2) * .5, i * .7); if (i < 5) hogK(k, s * (4.6 + i * 2.1), -4.4, i * 1.1); } rocks(k, 30, 7, 9, 12); }));
    const post = sc.post = new T.Group(); post.add(kit(k => { for (const x of [-2.55, 2.55]) for (let i = 0; i < 6; i++) k.cyl(paint(i % 2 ? '#fbf6ea' : '#3f78c8'), .15, .15, .26, x, i * .26, -.8, 12); })); sc.gate = kit(k => { for (let i = 0; i < 12; i++) k.box(paint(i % 2 ? '#fbf6ea' : '#d8342e'), .42, .16, .13, .25 + i * .42, -.08, 0); }); sc.gate.position.set(-2.5, 1.3, -.8); post.add(sc.gate); sc.add(post); sc.reset = s => { post.visible = s.v !== 'line'; };
  },
  beach(sc) { // sand towards +z, the sea behind
    sc.fog = new T.Fog('#d8ecf4', 60, 240); sky(sc, '#2f80dc', '#7cc4f4', '#e8f4f4', 22, 4); lights(sc, { at: [-12, 16, 12], to: [0, 0, -4], i: 3.4, h: 2.1, r: 20, sun: '#fff0d0', up: '#d4e8ff', down: '#d0b890' });
    const sea = mat('sea', { tile: 14, map: tex(1024, 1024, (g, w) => { g.fillStyle = '#3a98cc'; g.fillRect(0, 0, w, w); wash(g, w, w, 5, .16); const r = rng(3); for (let i = 0; i < 70; i++) { const x = r() * w, y = r() * w; g.strokeStyle = 'rgba(255,255,255,.55)'; g.lineWidth = 4; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + 18, y - 14, x + 36, y); g.quadraticCurveTo(x + 54, y - 14, x + 72, y); g.stroke(); } }) });
    sc.add(kit(k => { k.floor(ground('#f0d49c', '#d0ac70', 8, 500), 300, 90, 0, 0, 30); k.floor(sea, 500, 300, 0, .015, -164); const r = rng(2);
      for (let j = 0; j < 4; j++) for (let i = -7; i < 8; i++) if (j || Math.abs(i) > 1) hogK(k, i * 3 + (j % 2) * 1.5 + (r() - .5) * .5, -3.2 - j * 3, r() * 3, .95);
      const c = stone('#ccc6ba', 3, 3); k.box(c, 5, 2.4, 4, -9, 0, 1); k.box(c, 5.4, .4, 4.4, -9, 2.4, 1); k.box(paint('#2c2834'), 2.6, .4, .1, -8.6, 1.4, -1.02); k.box(paint('#2c2834'), .1, .4, 2.2, -6.48, 1.4, 1); for (let i = 0; i < 26; i++) { const x = (r() < .5 ? -1 : 1) * (7 + r() * 16), z = 1 + r() * 12; k.add(paint('#a8c068'), new T.ConeGeometry(.24, .8 + r() * .5, 5), x, .4, z, r() * 3); }
      for (const [x, z, s] of [[-26, -95, 1], [-4, -120, 1.3], [24, -100, 1.1]]) { k.box(paint('#6a7a90'), 15 * s, 1.8 * s, 3 * s, x, 0, z); k.box(paint('#8494a8'), 5 * s, 2.4 * s, 2.4 * s, x, 1.8 * s, z); k.cyl(paint('#4a5668'), .7 * s, .6 * s, 2.4 * s, x - s, 4 * s, z, 10); k.cyl(paint('#4a5668'), .15 * s, .1 * s, 5 * s, x + 2 * s, 4 * s, z, 6); } }));
    sc.foam = [0, 1].map(i => { const m = card(60, 1.6, (g, w, h) => { g.fillStyle = 'rgba(255,255,255,.9)'; g.beginPath(); g.moveTo(0, 0); for (let x = 0; x <= w; x += 1) g.quadraticCurveTo(x + .25, h * .85, x + .5, h * .5), g.quadraticCurveTo(x + .75, h * .3, x + 1, h * .55); g.lineTo(w, 0); g.fill(); }, 34, { opacity: .9 }); m.rotation.x = -PI / 2; sc.add(m); return m; });
    sc.reset = () => {};
  },
  lane(sc) { // Normandy: sunken lane between tall hedges on earth banks; the hedge across (z = 0) is movable
    sc.fog = new T.Fog('#e0ecd0', 40, 170); sky(sc, '#3a88e0', '#8ccaf4', '#f0f4dc', 20, 6); ridge(sc, 140, 18, '#7aa880', 4, 0, -2); lights(sc, { at: [7, 15, 14], to: [0, 0, 1], i: 3.5, h: 2.2, r: 14, sun: '#fff2cc', up: '#dcecff', down: '#a8b070' });
    const G = ['#5a9a48', '#6cb052', '#4c8a48', '#84bc58'], earth = () => ground('#a8784c', '#7a5434', 3, 400);
    sc.add(kit(k => { k.floor(ground('#a4cc64', '#74a848', 9), 300, 300); k.floor(ground('#dcb880', '#b08c58', 7, 400), 5.6, 300, 0, .02, 0); const r = rng(12);
      for (const s of [-1, 1]) { k.add(earth(), new T.BoxGeometry(2.4, 1.5, 60).translate(0, .4, 0), s * 5, 0, -8, 0); for (let i = 0; i < 80; i++) k.add(paint(G[r() * 4 | 0]), new T.IcosahedronGeometry(.8 + r() * .6, 1), s * (4.5 + r() * 1.3), 1.5 + r() * 1.7, 9 - r() * 45, r() * 6); for (let i = 0; i < 5; i++) { k.cyl(paint('#7a4a30'), .22, .14, 4, s * 5.2, 1, 6 - i * 9, 7); k.ball(paint(G[i % 4]), 1.7, s * 5.2, 5.4, 6 - i * 9); k.ball(paint(G[(i + 1) % 4]), 1.2, s * 5.2 + 1, 4.7, 6 - i * 9); }
        k.add(earth(), new T.BoxGeometry(2.6, 1.5, 1.8).translate(0, .4, 0), s * 3.1, 0, 0); for (let i = 0; i < 9; i++) k.add(paint(G[r() * 4 | 0]), new T.IcosahedronGeometry(.75 + r() * .3, 1), s * (2.5 + r() * 1.6), 1.4 + r() * 1.7, (r() - .5) * 1, r() * 6); }
      k.box(stone('#d8c8a8', 4, 2), 5, 3.4, 4, -10, 0, -22); k.add(roof('#c06a48'), new T.ConeGeometry(4.2, 2.4, 4).rotateY(PI / 4), -10, 4.6, -22); }));
    sc.hedge = new T.Group(); sc.bank = kit(k => k.add(earth(), new T.BoxGeometry(3.8, 1.5, 1.6).translate(0, .4, 0), 0, 0, 0)); sc.hedge.add(sc.bank); const r = rng(8); sc.bush = []; for (let i = 0; i < 20; i++) { const b = kit(k => k.add(paint(G[i % 4]), new T.IcosahedronGeometry(.62 + r() * .3, 1), 0, 0, 0, r() * 6)); b.p0 = [(i % 5 - 2) * .82 + (r() - .5) * .3, 1.35 + (i / 5 | 0) * .52, (r() - .5) * .8 + .2]; sc.hedge.add(b); sc.bush.push(b); } sc.add(sc.hedge);
    /** u < 0: whole; otherwise seconds since it burst towards +z. grow 0-1 */
    sc.burst = (u, grow = 1, sh = 0) => { sc.bank.visible = u < 0; sc.bush.forEach((b, i) => { const q = rng(i + 40), [x, y, z] = b.p0; if (u < 0) { b.position.set(x + sh * sin(i * 3 + sh * 90), y * grow + .06 * sin(sh * 200 + i), z); b.rotation.set(0, 0, 0); b.scale.setScalar(Math.max(.01, grow)); } else { b.position.set(x + (x * 1.6 + (q() - .5) * 3) * u * 1.6, Math.max(.2, y + (2 + q() * 5) * u - 6 * u * u), z + (1 + q() * 5) * u); b.rotation.set(u * 6 * q(), u * 5, u * 4); b.scale.setScalar(Math.max(.01, .75 - u * .3)); } }); };
    sc.reset = () => { sc.burst(-1); sc.hedge.visible = true; };
  },
  camp(sc) { // repair camp behind the front
    sc.fog = new T.Fog('#e6ecd0', 40, 180); sky(sc, '#3a88e0', '#8ccaf4', '#f4f0d4', 18, 13); ridge(sc, 140, 20, '#7aa880', 7, 0, -2); lights(sc, { at: [-8, 13, 12], to: [0, 0, 0], i: 3.4, h: 2.2, r: 12, sun: '#ffeec8', up: '#dcecff', down: '#b8a878' });
    sc.add(kit(k => { k.floor(ground('#a4cc64', '#74a848', 9), 300, 300); k.floor(ground('#dcb880', '#b08c58', 7, 400), 15, 13, 0, .02, 0); const r = rng(3); for (let i = 0; i < 40; i++) leafy(k, (r() < .5 ? -1 : 1) * (6 + r() * 34), -50 + r() * 38, 1 + r() * .8, i);
      for (const [x, z] of [[-6.2, -6.5], [6.4, -7.5]]) { const s = new T.Shape(); s.moveTo(-2, 0); s.lineTo(0, 2.7); s.lineTo(2, 0); k.add(planks('#a8a868', 3, 2), new T.ExtrudeGeometry(s, { depth: 4, bevelEnabled: false }).translate(0, 0, -2), x, 0, z); const d = new T.Shape(); d.moveTo(-.6, 0); d.lineTo(0, 1.9); d.lineTo(.6, 0); k.add(paint('#4a4a34'), new T.ShapeGeometry(d), x, .01, z + 2.03, 0, { line: 0 }); }
      const w = planks('#b8804c', 3, .9); for (const [x, y, z, a] of [[-3.7, 0, -3.4, .2], [-4.6, 0, -2.9, .5], [-4.0, .8, -3.2, .4], [4.3, 0, -3.2, -.3]]) k.box(w, .95, .8, .8, x, y, z, a); for (const [x, z, c] of [[3.4, -3.9, '#d8483a'], [4.1, -4.4, '#6f8a48'], [5.2, -3.4, '#6f8a48']]) { k.cyl(paint(c), .34, .34, .95, x, 0, z, 16); k.cyl(paint('#4a4654'), .35, .35, .06, x, .45, z, 16); }
      hogK(k, -2.8, -5.6, .4); hogK(k, 2.2, -6.4, 1.2); }));
  },
};
