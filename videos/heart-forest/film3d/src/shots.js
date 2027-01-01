// one acted scene for every phrase
import { T, INK, PI, sin, cos, abs, clamp, lerp, seg, back, smooth, rng, kit, paint, halo } from './core.js';
import { CAST, line, dot, shape } from './people.js';
import { cam } from './parts.js';
import { dust, shake, car, driver } from './things.js';
import { spade, sapling, house, barnh, scarecrow, puff, sheep, butterfly } from './props.js';
const C0 = { boot: '#5a3426', specs: null };
Object.assign(CAST, {
  win: { ...CAST.pa, ...C0, seed: 2.9, kit: 'dung', top: '#4f7ab8', shirt: '#fff6e0', stripe: '#d8705a', hat: 'flat', hatc: '#9a8a62', brow: '#dcd6d0', belt: null, w: 38 },
  lady: { ...CAST.pa, ...C0, seed: 4.6, kit: 'polo', top: '#f0609a', trim: '#ffffff', hat: 'pony', hatc: '#6a3f2a', brow: '#6a3f2a', belt: null, w: 34 },
});
const num = (F, n, u, y = 420) => { F.over = (g, W) => { const k = .6 + .4 * back(u, 0, .2); g.translate(W / 2, y); g.scale(k, k); g.font = '190px "Archivo Black"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.strokeStyle = INK; g.lineWidth = 44; g.strokeText(n, 0, 0); g.fillStyle = '#ffe14a'; g.fillText(n, 0, 0); }; };
const drop = (t, at) => { const u = clamp((t - at) / .16); return 5 * (1 - u * u); };
/** something stands in the middle for a moment, then it is gone */
const gone = (F, t, key, make, end, k = 1) => { const u = t - end; if (u < 0) { const m = F.prop(key, make), y = drop(t, 0), q = t > .16 ? Math.exp(-(t - .16) * 14) * cos((t - .16) * 40) : 0; m.position.set(0, y, -3); m.scale.set(k * (1 + .12 * q), k * (1 - .16 * q), k * (1 + .12 * q)); m.rotation.y = -.35; if (t > .14) dust(F, key, t, 0, .1, -1.4, 8, 1.5, '#fff4d8', .6 * Math.exp(-(t - .14) * 4)); } else puff(F, key, u, 0, 1.2, -3, 1.25); };
const meadow = (F, t) => { butterfly(F, 1, 1.5 + .7 * sin(t * 2.3), 1.9 + .3 * sin(t * 5), 1.6, .9); butterfly(F, 2, -1.7 + .6 * cos(t * 2), 1.2 + .3 * cos(t * 4), 1.0, .8, '#6cb8ff'); };

export const SHOTS = [
  // he plants one little oak after another, and the forest already stands up behind him
  { loc: 'field', act(F, S, t, d, w) { const p = w('plant'), st = Math.floor(t / .5), u = (t % .5) / .5, dig = sin(u * PI); S.grow((i, x, z) => back(t + 1.05 - (-z - 3) * .055 - abs(x) * .028, 0, .28));
      const s = F.prop('sap', sapling), g = back(t, .28, .5); s.visible = g > 0; s.position.set(.75, 0, .95); s.scale.setScalar(Math.max(.01, 1.15 * g) * (1 + 1.1 * back(t, p, p + .2)));
      F.actor('win', 'w', -.45, 0, .6, { f: .42, look: [.7, .75], mouth: t > p ? 'smile' : 'flat', raise: t > p ? .7 : .1, lean: 7 + 7 * dig, crouch: 8 * dig, L: [22, -126 + 20 * dig], R: [58, -104 + 20 * dig], iR: spade(-.18), tilt: 3 * dig }, 1.25); if (t < p) dust(F, 'x', t, .6, .05, .9, 5, .55, '#a87848', .7 * dig);
      return cam(t, [[0, [1.1, 1.8, 6.4], [.18, .95, 0], 50, .03], [d, [.5, 2.0, 5.7], [.25, .95, 0], 50, -.02]]); } },
  // the camera rises, trees pop up everywhere
  { loc: 'field', act(F, S, t, d, w) { const q = clamp(t / (d * .8)); S.grow((i, x, z) => back(t + .25 - (70 + z) * .011 - abs(x) * .006, 0, .24)); F.actor('win', 'w', -.3, 0, 1.2, { f: .2, look: [0, -.4], mouth: 'smile', raise: .6, L: [-38, -96], R: [58, -116], iR: spade(.05) }, 1.25); num(F, (Math.round(6000 * Math.pow(q, .8) / 50) * 50).toLocaleString('en-US'), t);
      return cam(t, [[0, [.4, 2.4, 7.0], [0, .9, -1], 52, 0], [d, [-.5, 8.0, 10.6], [0, -.4, -3.2], 52, .03]]); } },
  // and in the middle: nothing
  { loc: 'wood', cut: 'whip', act(F, S, t, d, w) { const e = w('empty'); meadow(F, t); F.actor('win', 'w', -.6, 0, 3.0, { f: .25, look: t > e ? [0, 0] : [.8 * sin(t * 3), -.1], mouth: t > e ? 'smile' : 'flat', raise: t > e ? .5 : .2, L: [-40, -94], R: [56, -118], iR: spade(.05) }, 1.15);
      return cam(t, [[0, [1.0, 1.6, 7.4], [-.1, .9, 2], 54, .03], [e, [.5, 2.4, 9.0], [-.1, .55, 1], 54, 0], [d, [.2, 2.9, 9.8], [-.1, .35, 1], 54, -.01]]); } },
  { loc: 'wood', act(F, S, t, d, w) { meadow(F, t + 2); gone(F, t, 'house', house, d - .3, 1.1); return shake(cam(t, [[0, [-.6, 1.5, 8.4], [0, 1.0, -3], 50, .02], [d, [-.2, 1.5, 7.6], [0, 1.0, -3], 50, 0]]), t, .16, .1, 7); } },
  { loc: 'wood', act(F, S, t, d, w) { meadow(F, t + 3); gone(F, t, 'barn', barnh, d - .3, 1.1); return shake(cam(t, [[0, [.6, 1.5, 8.4], [0, 1.0, -3], 50, -.02], [d, [.2, 1.5, 7.6], [0, 1.0, -3], 50, 0]]), t, .16, .1, 7); } },
  { loc: 'wood', act(F, S, t, d, w) { const e = d - .42; meadow(F, t + 4); if (t < e) { const y = drop(t, 0); scarecrow(F, 0, y * .6, -.6, 1.15, 1, { roll: t > .16 ? .12 * Math.exp(-(t - .16) * 5) * sin(t * 30) : 0 }); } else puff(F, 'c', t - e, 0, 1.2, -.6, .75);
      F.actor('win', 'w', -1.55, 0, .2, { f: .4, look: [.8, t < e ? -.25 : .1], mouth: t < e ? 'flat' : 'o', raise: t < e ? .1 : 1, L: [-38, -92], R: [40, -96] }, 1.15); return cam(t, [[0, [.3, 1.8, 7.2], [-.45, 1.1, -.6], 50, .02], [d, [-.1, 1.7, 6.3], [-.5, 1.1, -.6], 50, -.01]]); } },
  // ------------------------------------------------ from the road
  { loc: 'wood', cut: 'whip', act(F, S, t, d, w) { S.key.position.z = S.key0[0].z + 44; S.key.target.position.set(0, 0, 44); const x = lerp(-6.5, 1.2, clamp(t / d)), v = F.prop('car', () => car('#ff6a4a')).set({ x, z: 46.9, ry: PI / 2, d: x, bob: .02 * abs(sin(t * 20)) }); driver(F, v, 'lady', 'l', { f: .5, look: [.9, 0], mouth: 'smile', L: [16, -116], R: [56, -116] }); dust(F, 'x', t, x - 2, .1, 46.9, 6, 1, '#f0e2c8', .6);
      return cam(t, [[0, [-1.6, 1.8, 55.6], [-1.9, .7, 46], 50, .03], [d, [1.0, 1.8, 54.2], [1.1, .6, 46], 50, 0]]); } },
  { loc: 'wood', act(F, S, t, d, w) { S.key.position.z = S.key0[0].z + 44; S.key.target.position.set(t * 7, 0, 44); S.key.position.x = S.key0[0].x + t * 7; const x = 2 + 7 * t, v = F.prop('car', () => car('#ff6a4a')).set({ x, z: 46.9, ry: PI / 2, d: x, bob: .02 * abs(sin(t * 20)) }); driver(F, v, 'lady', 'l', { f: .35, look: [.85, -.1], mouth: 'o', lid: .3, raise: .4, tilt: 7 * sin(t * 7), L: [16, -116], R: [56, -116 - 6 * abs(sin(t * 7))] }, .1);
      return cam(t, [[0, [x + .9, 1.9, 51.6], [x + .1, 1.1, 46], 46, 0], [d, [x + .5, 1.8, 51.0], [x + .1, 1.1, 46], 46, -.02]]); } },
  { loc: 'wood', act(F, S, t, d, w) { S.key.position.z = S.key0[0].z + 40; S.key.target.position.set(0, 0, 40); const r = w('trees'); sheep(F, 1, -.5, 0, 42.6, 1.25, { dir: 1, look: 0, baa: t > r + .02 && t < r + .42 }); sheep(F, 2, 1.9, 0, 40.2, 1.05, { dir: -1, look: .6 }); sheep(F, 3, -2.3, 0, 39.6, 1.0, { dir: 1, look: .6 });
      return cam(t, [[0, [.6, 2.6, 52.0], [0, 1.6, 40], 50, .01], [d, [.1, 1.9, 48.4], [-.05, .85, 42], 50, 0]]); } },
];
