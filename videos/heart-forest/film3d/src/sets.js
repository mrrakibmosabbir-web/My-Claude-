// the places: an open field that becomes a forest, the forest with its secret middle, the road outside
import { T, INK, PI, sin, cos, rng, paint, planks, ground, kit, sky, ridge, lights, clamp } from './core.js';
const COL = [['#3f9f58', '#56b866'], ['#5cb656', '#78cc60'], ['#348f5a', '#4aa864'], ['#8cbc4a', '#a6d05a']];
const oak = i => kit(k => { const [a, b] = COL[i]; k.cyl(paint('#94603a'), .17, .11, 1.0, 0, 0, 0, 7); for (const [x, y, z, r, c] of [[0, 1.5, 0, .8, a], [-.5, 1.18, .12, .5, a], [.52, 1.25, .1, .52, b], [.06, 2.0, .05, .52, b]]) k.add(paint(c), new T.IcosahedronGeometry(r, 1), x, y, z, i * 1.3 + x); });
/** many oaks at once; sc.grow(f): f(i, x, z) = size 0..1 for every tree */
export function forest(sc, pts) { const M = new T.Matrix4(), V = COL.map((_, i) => { const own = pts.map((p, n) => [...p, n]).filter(p => p[3] === i), ms = []; oak(i).children.forEach(c => { const m = new T.InstancedMesh(c.geometry, c.material, own.length); m.castShadow = c.castShadow; m.receiveShadow = c.receiveShadow; m.frustumCulled = false; sc.add(m); ms.push(m); }); return { own, ms }; });
  const set = f => { for (const { own, ms } of V) { own.forEach(([x, z, h, , n], j) => { const s = Math.max(1e-4, f ? f(n, x, z) : 1), w = f ? s * (1 + .5 * Math.max(0, 1 - s)) : s; M.makeScale(h * Math.min(w, 1.3), h * s, h * Math.min(w, 1.3)).setPosition(x, 0, z); for (const m of ms) m.setMatrixAt(j, M); }); for (const m of ms) m.instanceMatrix.needsUpdate = true; } };
  set(); let dirty = false; sc.grow = f => { set(f); dirty = true; }; sc.reset = () => { if (dirty) { set(); dirty = false; } }; }
/** the secret: > 0 outside. The tip points to +z */
export const R = 13.5; export const heart = (x, z, r = R) => { const a = x / r, b = -(z + 1.5) / r, q = a * a + b * b - 1; return q * q * q - a * a * b * b * b; };
const warm = (sc, at, to, r) => { sc.fog = new T.Fog('#f4ecd0', 45, 190); sky(sc, '#3a9cf0', '#9cd8f8', '#fff2cc', 12, 5); ridge(sc, 185, 26, '#8ab8a8', 5, 0, -3); ridge(sc, 120, 12, '#8cc07a', 9, 0, -1); lights(sc, { at, to, i: 3.4, h: 2.2, r, sun: '#ffe6b0', up: '#dceaff', down: '#c0b070' }); };
const grass = k => k.floor(ground('#9ad65a', '#6cb844', 9, 900), 420, 420);
const flowers = (k, n, f, seed) => { const r = rng(seed); for (let i = 0; i < n; i++) { const [x, z] = f(r); k.ball(paint(['#ffffff', '#ffe14a', '#ffffff', '#b8a0f0'][i % 4]), .04, x, .07, z); } };
export const SETS = {
  field(sc) { warm(sc, [-8, 13, 10], [0, 0, -4], 16); const r = rng(5), pts = []; for (let j = 0; j < 27; j++) for (let i = -13; i <= 13; i++) pts.push([i * 2.5 + (j % 2) * 1.25 + (r() - .5) * .8, -3.4 - j * 2.5 + (r() - .5) * .8, 1.5 + r() * .5, r() * 4 | 0]); forest(sc, pts);
    sc.add(kit(k => { grass(k); flowers(k, 50, r => [(r() - .5) * 16, 5 - r() * 9], 3); for (let j = 0; j < 4; j++) k.box(paint('#b88a54'), 30, .03, .7, 0, 0, .9 + j * 1.9 - 1.9, 0, { line: 0 }); })); },
  wood(sc) { warm(sc, [-9, 15, 9], [0, 0, 0], 22); const r = rng(9), pts = []; for (let x = -42; x <= 42; x += 2.35) for (let z = -38; z <= 36; z += 2.35) { const X = x + (r() - .5) * 1.1, Z = z + (r() - .5) * 1.1; if (heart(X, Z) > .12) pts.push([X, Z, 1.9 + r() * .7, r() * 4 | 0]); } forest(sc, pts);
    sc.add(kit(k => { grass(k); flowers(k, 90, r => { for (;;) { const x = (r() - .5) * 30, z = (r() - .5) * 30; if (heart(x, z) < 0) return [x, z]; } }, 3);
      // the road outside
      k.box(paint('#e0c088'), 260, .03, 5.4, 0, 0, 46, 0, { line: 0 }); k.box(paint('#77778e'), 260, .05, 4.6, 0, 0, 46, 0); for (let i = 0; i < 44; i++) k.box(paint('#ffffff'), 1.3, .02, .13, -86 + i * 4, .05, 46, 0, { line: 0 });
      for (let i = 0; i < 52; i++) { const x = -52 + i * 2; k.cyl(paint('#a8703f'), .08, .08, 1.0, x, 0, 41.2, 8); } for (const y of [.4, .8]) k.box(paint('#b87e4a'), 104, .11, .07, 0, y, 41.2); })); },
};
