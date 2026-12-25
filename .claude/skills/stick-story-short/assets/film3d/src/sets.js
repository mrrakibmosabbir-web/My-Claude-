// the places of the film: one function per set. Metres; +z comes towards the camera, actors stand around z 0..2.5
import { T, PI, rng, mat, tex, wash, paint, stone, planks, roof, ground, checker, kit, card, halo, sky, ridge, lights } from './core.js';
import { windowed, table, chair, lamp, books, drape, beamlight, GOLDM, WOOD, DARKW } from './parts.js';

export const SETS = {
  room(sc) { // an interior: fog + light + floor, walls, furniture merged into one kit
    sc.fog = new T.Fog('#e8c89a', 14, 40); sc.background = new T.Color('#9ed0f0');
    lights(sc, { at: [9, 8.5, 3.5], to: [0, 0, -1.5], i: 3.8, h: 2.9, sun: '#ffe6b8', up: '#dfe8ff', down: '#d0a078', r: 9 });
    const wall = mat('wallpaper', { tile: 1.5, map: tex(512, 512, (g, w) => { g.fillStyle = '#6f9fb0'; g.fillRect(0, 0, w, w); wash(g, w, w, 2, .08); g.fillStyle = 'rgba(255,255,255,.12)'; for (let i = 0; i < 4; i++) g.fillRect(i * 128, 0, 64, w); }) });
    sc.add(kit(k => {
      k.floor(planks('#c08048', 5, 2), 13, 13); k.floor(checker('#d8604a', '#f0c070', 1.2), 6, 5, 0, .02, .6);
      const wd = planks(WOOD, 4, 1.4, true);
      windowed(k, wall, wd, 13, 4.6, [-3.6, 0, 3.6], 6.3, 0, -PI / 2); windowed(k, wall, wd, 13, 4.6, [], -6.3, 0, PI / 2); windowed(k, wall, wd, 13, 4.6, [-2.2, 2.2], 0, -5, 0);
      windowed(k, wall, wd, 13, 4.6, [], 0, 9.5, PI); // the wall behind the camera must be there: whip cuts turn the view
      k.add(planks('#a8683c', 5, 2), new T.PlaneGeometry(13, 16).rotateX(PI / 2), 0, 4.6, 1, 0, { line: 0 });
      table(k, 2.2, 1, .8, 0, -3.4); chair(k, 0, -4.2, 0); books(k, -.8, .2, .8, -3.5, 0, 4); drape(k, paint('#c8483a'), -3.5, -4.7, 4.2, .6); drape(k, paint('#c8483a'), 3.5, -4.7, 4.2, .6);
      k.lathe(paint('#3f78b8'), [[.001, 0], [.14, 0], [.24, .2], [.2, .42], [.08, .56], [.12, .66]], .6, .8, -3.4); lamp(sc, k, -1.5, 3, -1.6); lamp(sc, k, 1.5, 3, -1.6);
    }));
    for (const z of [-3.6, 0, 3.6]) beamlight(sc, 6.1, 3.7, z, 1.5, 6.5, 0, 0, .2).rotation.set(0, 0, -.98);
  },
  meadow(sc) { // an exterior: sky + mountains + ground
    sc.fog = new T.Fog('#e8ecd8', 45, 200); sky(sc, '#2f78d8', '#8cc4f0', '#eaf4e0', 20, 8); ridge(sc, 180, 52, '#8a9ac8', 5, 1, -3); ridge(sc, 120, 20, '#7a9a78', 8, 0, -2);
    lights(sc, { at: [16, 15, 12], i: 3.4, h: 2, r: 16, sun: '#fff0d0' });
    sc.add(kit(k => {
      k.floor(ground('#a4c868', '#6f9f48', 9), 300, 300); k.floor(ground('#e2c088', '#c09a60', 7, 400), 6, 300, 0, .02, 0); const r = rng(5);
      for (let i = 0; i < 60; i++) { const s = r() < .5 ? -1 : 1, x = s * (5 + r() * 24), z = -50 + r() * 50, h = 1 + r() * .9; k.cyl(paint('#7a4a30'), .18 * h, .13 * h, 1.4 * h, x, 0, z, 7); for (const [a, b, q] of [[0, 2.2, 1], [.6, 1.8, .7], [-.6, 1.9, .75]]) k.ball(paint(['#5a9a4c', '#6fae54', '#4a8a50'][i % 3]), q * h, x + a * h, b * h, z); }
      for (const [x, z, c] of [[-6.5, -9, '#f4e6c8'], [7, -13, '#e8c898']]) { k.box(paint(c), 4, 2.6, 3.4, x, 0, z); k.add(roof('#a8483a'), new T.ConeGeometry(3.4, 1.8, 4).rotateY(PI / 4), x, 3.5, z); k.box(planks(WOOD, 4, 1), .9, 1.7, .1, x, 0, z + 1.72); k.box(stone('#b8b0a4'), 4.2, .4, 3.6, x, 0, z); }
    }));
  },
};
