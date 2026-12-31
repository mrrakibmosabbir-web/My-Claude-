// the places of the opening: the mountain race, the hospital room, Grandpa's farm
import { T, INK, PI, sin, cos, rng, paint, planks, ground, kit, card, halo, sky, ridge, lights, tone, checker } from './core.js';
import { windowed, beamlight, GOLDM } from './parts.js';
import { road, snakeX } from './things.js';
import { barrow } from './soup.js';
export const tree = (k, x, z, h, i, y = 0) => { k.cyl(paint('#9a6238'), .16 * h, .11 * h, .9 * h, x, y, z, 8); const c = ['#4fae54', '#6cc45c', '#3f9c5c'][i % 3]; for (const [a, b, r] of [[0, 1.35, .72], [-.42, 1.1, .5], [.44, 1.15, .52], [.1, 1.85, .5]]) k.add(paint(c), new T.IcosahedronGeometry(r * h, 1), x + a * h, y + b * h, z, i); };
const pine = (k, x, z, h, i) => { k.cyl(paint('#8a5a34'), .12 * h, .1 * h, .5 * h, x, 0, z, 8); for (let j = 0; j < 3; j++) k.add(paint(['#2f9a5c', '#46ae62', '#2a8a58'][(i + j) % 3]), new T.ConeGeometry((.85 - j * .2) * h, 1.05 * h, 9).translate(0, .52 * h, 0), x, (.4 + j * .58) * h, z, i); };
export const P = snakeX(0, 2.6, .085);
export const SETS = {
  pass(sc) { // Eagle Pass: a mountain road, rock on the left, the valley on the right
    sc.fog = new T.Fog('#cfe6fa', 70, 300); sky(sc, '#1878e0', '#6cc0fa', '#e8f8ff', 14, 5); ridge(sc, 230, 95, '#7a9ad8', 5, 1, -8); ridge(sc, 150, 40, '#6aa8b8', 9, 1, -4);
    lights(sc, { at: [9, 15, 11], to: [0, 0, 0], i: 3.3, h: 2.3, r: 15, sun: '#fff2d0', up: '#dcecff', down: '#b8b080' });
    sc.add(road(P, 26, -150, 7.6, '#6f7090'));
    sc.add(kit(k => { k.floor(ground('#86cf58', '#5fae44', 9, 900), 420, 420); const r = rng(8), R = ['#d89a6a', '#c8845a', '#e8b084', '#b87850'];
      for (let i = 0; i < 74; i++) { const z = 24 - i * 2.4, x = P(z) - 8.6 - r() * 1.6; k.add(paint(R[i % 4]), new T.IcosahedronGeometry(1.7 + r() * 1.7, 0), x, .5 + r() * 1.2, z, r() * 6); if (i % 2) k.add(paint(R[(i + 1) % 4]), new T.IcosahedronGeometry(3 + r() * 2.4, 0), x - 4.4, 2.6 + r() * 2.2, z, r() * 6); }
      for (let i = 0; i < 88; i++) { const z = 25 - i * 2, x = P(z) + 4.9; k.box(paint(i % 2 ? '#f0382f' : '#ffffff'), .16, .34, 2.02, x, .42, z, Math.atan(2.6 * .085 * cos(z * .085))); if (i % 2) k.box(paint('#8a90a8'), .14, .5, .14, x + .1, 0, z); }
      for (let i = 0; i < 60; i++) { const z = 22 - i * 2.8; pine(k, P(z) + 8 + r() * 26, z, 1.1 + r() * 1.3, i); } }));
  },
  ward(sc) { // sunny hospital room, the wall behind is at z = -4
    sc.fog = new T.Fog('#dff4ff', 40, 90); sc.background = new T.Color('#bfe8ff'); sky(sc, '#3f9cf0', '#9ad8fa', '#f0fbff', 9, 3);
    lights(sc, { at: [1, 9, 10], to: [0, 0, -1], i: 2.5, h: 2.5, r: 9, sun: '#fff0d4', up: '#eef6ff', down: '#d8c8b8' });
    sc.add(kit(k => { k.floor(checker('#ffffff', '#a8e0dc', 2.2), 18, 16, 0, 0, 1); windowed(k, paint('#ffe08a'), paint('#ffffff'), 18, 5, [-5.2, -1.4], 0, -4, 0, 1.3, 2.3, 2.1); for (const s of [-1, 1]) { k.box(paint('#ffd672'), .3, 5, 14, s * 8, 0, 3); }
      for (let i = 0; i < 6; i++) tree(k, -9 + i * 3, -9 - (i % 2) * 2, 1.7, i, -1.2);
      // door frame
      k.box(paint('#4a5a7a'), 1.75, 3.2, .1, 3.6, 0, -3.84); for (const q of [-.95, .95]) k.box(paint('#ffffff'), .16, 3.3, .3, 3.6 + q, 0, -3.8); k.box(paint('#ffffff'), 2.06, .18, .3, 3.6, 3.22, -3.8);
      // mother's bed
      const w = paint('#ffffff'), m = paint('#ff8fb0'), s = paint('#cfd8ea'); k.box(s, 2.0, .5, 3.0, -4.3, .1, -2.2); k.box(w, 1.9, .26, 2.9, -4.3, .6, -2.2); k.box(m, 2.04, .3, 1.75, -4.3, .66, -1.55); k.box(paint('#ffc4d6'), 2.06, .12, .34, -4.3, .9, -2.35); k.box(paint('#58c0f0'), 2.1, 1.75, .14, -4.3, 0, -3.72); k.box(w, 1.3, .7, .3, -4.3, .95, -3.5); k.box(paint('#58c0f0'), 2.1, 1.0, .12, -4.3, 0, -.66);
      k.box(paint('#ffffff'), .8, .95, .7, -2.65, 0, -3.4); k.cyl(paint('#58c0f0'), .13, .17, .34, -2.65, .95, -3.4, 14); for (const [a, b, c] of [[-.16, .42, '#ff5a8a'], [.14, .46, '#ffd23a'], [0, .62, '#b06af0']]) k.ball(paint(c), .15, -2.65 + a, .95 + b, -3.4);
      k.box(paint('#ffffff'), 1.0, .7, .12, 1.2, 2.5, -3.8); k.box(paint('#f0382f'), .5, .14, .14, 1.2, 2.78, -3.76); k.box(paint('#f0382f'), .14, .5, .14, 1.2, 2.6, -3.76); k.box(paint('#58c0f0'), 18, .16, .1, 0, 1.0, -3.82); }));
    beamlight(sc, -1.4, 3.4, -3.6, 2.2, 5, 0, .25, .16); beamlight(sc, -5.2, 3.4, -3.6, 2.2, 5, 0, .25, .12);
  },
  farm(sc) { // Grandpa's yard on the left, a bumpy path, Grandma's house on the right
    sc.fog = new T.Fog('#d4ecf4', 60, 240); sky(sc, '#1f86e8', '#74c4f8', '#e4f6ff', 13, 5); ridge(sc, 185, 34, '#7ab4c8', 5, 0, -3); ridge(sc, 100, 13, '#6cba7c', 9, 0, -1);
    lights(sc, { at: [-3, 12, 11], to: [3, 0, 0], i: 3.3, h: 2.4, r: 15, sun: '#fff0cc', up: '#dcecff', down: '#a8c078' });
    sc.add(kit(k => { k.floor(ground('#8ed45c', '#62b044', 9, 900), 420, 420); const r = rng(8), so = paint('#e0b070'), sd = paint('#cc9656');
      k.box(so, 24, .03, 1.9, 4, 0, 0, 0, { line: 0 }); for (let i = 0; i < 46; i++) k.add(so, new T.CylinderGeometry(.5, .5, .034, 14), -7.6 + i * .52, .016, (i % 2 ? 1 : -1) * (.86 + r() * .16), 0, { line: 0 });
      for (let i = 0; i < 9; i++) { const x = 1.2 + i * 1.15; k.add(i % 2 ? sd : so, new T.SphereGeometry(.62, 18, 10).scale(.95, .3 + r() * .22, 1.25), x, 0, (r() - .5) * .5); } for (let i = 0; i < 22; i++) k.add(paint(i % 2 ? '#b8b4c4' : '#d4d0dc'), new T.IcosahedronGeometry(.09 + r() * .13, 0), 0 + r() * 11, .06, (r() - .5) * 2.2, r() * 6);
      // the barn
      k.box(planks('#d8433a', 5, 1.6, true), 6, 4, 4, -7.6, 0, -6.6); k.add(paint('#8a3a34'), new T.CylinderGeometry(.01, 3.9, 2.0, 4, 1).rotateY(PI / 4).scale(1.18, 1, .85), -7.6, 5, -6.6); k.box(paint('#ffffff'), 2.3, 2.9, .1, -7.6, 0, -4.58); k.box(planks('#b8332c', 5, 1.6, true), 2.0, 2.7, .14, -7.6, 0, -4.56); for (const q of [-1, 1]) k.add(paint('#ffffff'), new T.BoxGeometry(.16, 3.0, .08), -7.6, 1.35, -4.46, 0, { rz: q * .62 });
      // Grandma's house
      k.box(paint('#ffe08a'), 4.4, 3.0, 4, 13.6, 0, -3.4); k.add(paint('#f0633a'), new T.CylinderGeometry(.01, 3.6, 2.1, 4, 1).rotateY(PI / 4).scale(1.05, 1, .98), 13.6, 4.0, -3.4); for (const x of [12.4, 14.9]) { k.box(paint('#ffffff'), 1.05, 1.15, .1, x, 1.2, -1.37); k.box(paint('#5ab8f0', .15), .8, .9, .14, x, 1.32, -1.36); } k.box(paint('#3f9a6a'), .9, 2.0, .14, 13.6, 0, -1.36); k.box(paint('#ffffff'), .5, 1.4, .5, 14.8, 4.0, -4.2);
      // fence behind the path, trees and hay
      for (let i = 0; i < 20; i++) { const x = -4 + i * .82; k.box(paint('#ffffff'), .16, 1.0, .08, x, 0, -3.3); k.add(paint('#ffffff'), new T.ConeGeometry(.115, .18, 4).rotateY(PI / 4), x, 1.08, -3.3); } for (const y of [.32, .7]) k.box(paint('#f4f0ff'), 16.4, .1, .06, 3.8, y, -3.24);
      for (let i = 0; i < 34; i++) tree(k, -26 + i * 1.9 + r() * 1.4, -9 - r() * 22, 1.3 + r() * 1.1, i); for (const [x, z, a] of [[-3.6, -4.6, .2], [-2.2, -5.0, .5]]) k.add(paint('#ffd45a'), new T.CylinderGeometry(.7, .7, 1.0, 20).rotateX(PI / 2), x, .7, z, a);
      for (let i = 0; i < 46; i++) { const x = -8 + r() * 22, z = r() < .5 ? 1.6 + r() * 3.4 : -1.4 - r() * 1.6; k.ball(paint(['#ffffff', '#ff8ab0', '#ffe14a'][i % 3]), .07, x, .12, z, { line: 1 }); } }));
  },
};
