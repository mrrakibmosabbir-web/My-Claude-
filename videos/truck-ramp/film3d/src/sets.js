// a road on a mountain: it runs level to the edge of a cliff; behind the camera the highway comes down a long hill
import { T, INK, PI, sin, cos, abs, rng, paint, planks, ground, kit, sky, ridge, lights, clamp, lerp } from './core.js';
export const END = -15, HILL = 17, TILT = .2, TOP = .42;      // edge of the cliff, foot of the hill, its slope, height of the gravel
/** height of the ground at z */
export const H = z => z > HILL ? (z - HILL) * Math.tan(TILT) : 0;
const pine = (k, x, y, z, h, i) => { k.cyl(paint('#94603a'), h * .05, h * .04, h * .3, x, y, z, 7); for (let j = 0; j < 3; j++) k.add(paint(['#2f9a68', '#3fb076', '#48a45c'][(i + j) % 3]), new T.ConeGeometry(h * (.3 - j * .07), h * .42, 9), x, y + h * (.4 + j * .22), z); };
export const SETS = {
  ramp(sc) {
    sc.fog = new T.Fog('#d8f0fa', 70, 300); sky(sc, '#1687ea', '#6cc8f8', '#eafaff', 15, 8); ridge(sc, 200, 92, '#7ea6dc', 5, 1, -44).rotation.y = .5; ridge(sc, 140, 52, '#62b49c', 9, 0, -42).rotation.y = 1.9;
    lights(sc, { at: [8, 15, 11], to: [0, 0, -2], i: 3.4, h: 2.3, r: 17, sun: '#fff0cc', up: '#dcf0ff', down: '#c8b890' });
    const road = paint('#6f7088'), wh = paint('#ffffff'), r = rng(4), rock = paint('#c89a72'), rk2 = paint('#a87a5c');
    sc.add(kit(k => { const g = ground('#9ade62', '#6cbc4c', 9, 700), L = HILL - END; k.box(g, 300, 3, L, 0, -3, END + L / 2, 0, { line: 0 }); k.box(road, 7, .06, L, 0, 0, END + L / 2, 0); for (const s of [-1, 1]) k.box(wh, .16, .02, L, s * 3.1, .065, END + L / 2, 0, { line: 0 }); for (let z = END + 1; z < HILL; z += 3) k.box(wh, .18, .02, 1.5, 0, .065, z, 0, { line: 0 });
      // cliff
      for (let i = 0; i < 60; i++) { const x = (i - 30) * 2.6 + r(), h = 7 + r() * 9; k.add(i % 3 ? rock : rk2, new T.DodecahedronGeometry(1.9 + r() * .8, 0).scale(1, h / 3, .8), x, -h * .62 - .7, END - .1 - r() * .4, r() * 6); }
      k.box(paint('#7cc878'), 700, 1, 500, 0, -44, END - 250, 0, { line: 0 });
      // hill with the highway
      const len = 130, c = cos(TILT), s0 = sin(TILT), at = (x, y, u) => [x, u * s0 + y * c, HILL + u * c - y * s0]; for (const [m, w, h, y] of [[g, 300, 2, -1], [road, 7, .06, .03]]) { const [X, Y, Z] = at(0, y, len / 2); k.add(m, new T.BoxGeometry(w, h, len), X, Y, Z, 0, { rx: -TILT, line: 0 }); }
      for (const s of [-1, 1]) { const [X, Y, Z] = at(s * 3.1, .07, len / 2); k.add(wh, new T.BoxGeometry(.16, .02, len), X, Y, Z, 0, { rx: -TILT, line: 0 }); } for (let u = 1; u < len; u += 3) { const [X, Y, Z] = at(0, .07, u); k.add(wh, new T.BoxGeometry(.18, .02, 1.5), X, Y, Z, 0, { rx: -TILT, line: 0 }); }
      for (let i = 0; i < 74; i++) { const s = i % 2 ? 1 : -1, z = END + 3 + r() * 110, x = s * (7.5 + r() * 34); pine(k, x, H(z) - .1, z, 3.4 + r() * 3.6, i); }
      for (let i = 0; i < 34; i++) { const s = i % 2 ? 1 : -1, z = END + 1 + r() * 50; k.add(paint(i % 3 ? '#b8b0c0' : '#d8ccc0'), new T.DodecahedronGeometry(.25 + r() * .45, 0), s * (4.6 + r() * 7), H(z) + .1, z, r() * 6); } }));
    // gravel bed, level(0..1)
    const bed = sc.bed = new T.Group(), L = 24; bed.add(kit(k => { for (const q of [-1, 1]) { for (let z = END + .5; z < 9.5; z += 2) k.box(paint((z - END) % 4 < 2 ? '#ff4a3a' : '#ffffff'), .2, 1.0, .2, q * 4.15, 0, z); k.box(paint('#e8eef6'), .1, .22, 24, q * 4.05, .55, END + 12.2, 0); } k.box(ground('#f2e0b4', '#d8bc88', 3, 1600), 7.3, TOP, L, 0, 0, END + L / 2 + .1, 0); })); const ms = ['#fff4d8', '#d8b888', '#b8c0d0', '#f4c89a'].map((c, q) => { const n = 900, m = new T.InstancedMesh(new T.IcosahedronGeometry(1, 0), paint(c), n), M = new T.Matrix4(), Q = new T.Quaternion(), E = new T.Euler(); for (let i = 0; i < n; i++) { const e = r() < .12, x = e ? (r() < .5 ? -1 : 1) * (3.55 + r() * .35) : (r() - .5) * 7.2, z = END + .3 + r() * (L - .1), s = .04 + r() * .075; E.set(r() * 6, r() * 6, r() * 6); M.compose(new T.Vector3(x, e ? r() * TOP : TOP + .01, z), Q.setFromEuler(E), new T.Vector3(s, s * .75, s)); m.setMatrixAt(i, M); } m.castShadow = m.receiveShadow = true; m.frustumCulled = false; bed.add(m); return m; }); sc.add(bed);
    sc.level = u => { bed.visible = u > .01; bed.scale.y = Math.max(.01, u); }; sc.reset = () => { sc.level(1); sc.key.target.position.set(0, 0, -2); };
  },
};
