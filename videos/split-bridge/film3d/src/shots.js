// one acted scene for every phrase
import { T, INK, PI, sin, cos, abs, clamp, lerp, seg, back, smooth, rng, kit, paint, halo } from './core.js';
import { CAST, poly, star, line, shape, dot } from './people.js';
import { cam } from './parts.js';
import { dust, sparks as sparks0, shake } from './things.js';
import { confetti } from './cannon.js';
import { span, saw, cutline, ribbon, river, BW } from './bridge.js';
const C0 = { boot: '#5a3426', specs: null };
Object.assign(CAST, { // the engineer and the boss of the road films, the same clothes: viewers know them
  eng: { ...CAST.pa, ...C0, seed: 1.3, top: '#ff8a3c', hat: 'hard', hatc: '#ffd23a', bun: 1, hairc: '#8a4426', brow: '#8a4426', belt: '#6a4426', w: 33 },
  boss: { ...CAST.min, ...C0, seed: 3.1, top: '#7a4ac0', hat: 'hair', hatc: '#4a3228', brow: '#4a3228', hairc: '#4a3228', stache: 2, tie: '#ffd23a', w: 45, len: 12 },
});
const sparks = (F, key, ...a) => { sparks0(F, key, ...a); F.prop('sg' + key).visible = false; }; // without the white glare
/** long glowing sparks thrown back by the blade */
const spray = (F, key, t, x, y, z, n = 26, k = 1) => { for (let i = 0; i < n; i++) { const r = rng(i * 19 + 4), c = t * (2.4 + 1.6 * r()) + r(), u = c % 1, q = rng(i * 41 + Math.floor(c) * 13), an = PI - .12 - 1.15 * q(), v = (1.5 + 2.2 * q()) * k, m = F.prop('ray' + key + i, () => new T.Mesh(new T.PlaneGeometry(1, 1), new T.MeshBasicMaterial({ color: ['#ffe14a', '#ff9a1e', '#ff6a1a'][i % 3], side: T.DoubleSide, fog: false }))), vx = cos(an) * v, vy = sin(an) * v - 3.4 * k * u; m.position.set(x + cos(an) * v * u, Math.max(.03, y + sin(an) * v * u - 1.7 * k * u * u), z + .14 * q() * u); m.rotation.z = Math.atan2(vy, vx); m.scale.set(.34 * k * (1 - .6 * u), .055 * k * (1 - .5 * u), 1); } };
const SAW = (F, o) => F.prop('saw', saw).set({ spin: F.t * 23, jit: .015 * sin(F.t * 97), ...o });
const scissors = t => g => { const a = .28 + .2 * sin(t * 12); for (const q of [-1, 1]) { g.save(); g.rotate(q * a); poly(g, [[-7, -4], [7, -4], [3, -88], [-3, -88]], '#e4ecfa', 4); g.beginPath(); g.ellipse(q * -10, 20, 13, 17, 0, 0, 7); g.strokeStyle = INK; g.lineWidth = 13; g.stroke(); g.strokeStyle = '#ffd23a'; g.lineWidth = 7; g.stroke(); g.restore(); } dot(g, 0, 0, 5, '#ffd23a', 3); };
const stars = (F, x, y, z, k = 1) => { const f = F.flat('stars', 2.4, 1, 200); f.draw(g => { for (let i = 0; i < 5; i++) { const a = F.t * 5 + i * 1.257; star(g, 1.2 + .85 * cos(a), .5 + .24 * sin(a), .15 + .05 * sin(a), '#ffe14a', .035); } }); f.m.position.set(x, y, z); f.m.scale.setScalar(k); return f.m; };

export const SHOTS = [
  // the ribbon is still up and the boss is celebrating, but the saw is already running
  { loc: 'bridge', act(F, S, t, d, w) { const n = w('new'), b = seg(t, n - .1, n + .25), x = -.12 + .08 * seg(t, 0, n); span(F, 0); confetti(F, t + 3, 0, 0, -1.4, 2.6, 40); ribbon(F, -.35, 0);
      F.actor('boss', 'b', 1.0, 0, -.55, { f: -.1, mouth: 'open', lid: .97, raise: .8, L: [-72, -200 + 8 * sin(t * 11)], R: [74, -220 + 6 * sin(t * 13)], iR: scissors(t), tilt: 6 * sin(t * 9), crouch: 5 * abs(sin(t * 9)) }, 1.2);
      SAW(F, { x, z: .75, k: .7, h: lerp(1.22, .78, b) }); F.actor('eng', 'e', x - .98, 0, 1.05, { f: .4, look: t < n ? [0, 0] : [.8, .5], mouth: t < n ? 'smile' : 'grit', brow: t < n ? .15 : .5, raise: t < n ? .5 : 0, pupil: .85, L: [-10, -96 + 2 * sin(t * 90)], R: [50, -104 + 2 * sin(t * 83)], lean: 3 + 6 * b }, 1.1);
      if (t > n + .12) { sparks(F, 'c', t, x + .3, .1, 1.0, 14, 1.0, '#ffb030'); spray(F, 'a', t, x + .3, .06, .82, 24, .9); }
      return shake(cam(t, [[0, [.45, 1.5, 7.6], [.1, 1.75, 0], 53, .04], [n, [.15, 1.75, 7.6], [.06, 1.6, 0], 53, 0], [d, [-.05, 1.6, 6.7], [.06, 1.4, 0], 53, -.03, 'fast']]), t, n + .12, .06, 1.5); } },
  // straight across the road
  { loc: 'bridge', cut: 'whip', act(F, S, t, d, w) { const x = lerp(-.75, 1.0, smooth(clamp(t / (d + .1)) * .9 + .1)); span(F, 0); cutline(F, -2.3, x + .25, 0); SAW(F, { x, z: 0, k: .82, h: .55 }); sparks(F, 'c', t, x + .3, .12, .15, 16, 1.3, '#ffb030'); spray(F, 'b', t, x + .2, .06, .06, 44, 1.25); dust(F, 'd', t, x + .2, .1, -.6, 6, 1.1, '#fff4e0', .5);
      F.actor('eng', 'e', x - 1.1, 0, .22, { f: .5, walk: t * 9, stride: 24, look: [.8, .5], mouth: 'grit', brow: .7, L: [6, -100 + 3 * sin(t * 80)], R: [54, -106 + 3 * sin(t * 77)], lean: 10 }, 1.18);
      return shake(cam(t, [[0, [1.6, 1.5, 6.0], [-.3, 1.15, 0], 53, .08], [d, [.7, 1.9, 6.4], [.0, 1.1, 0], 53, -.03, 'lin']]), t, 0, .05, 0); } },
  // from the side: the halves part, the boss stands on both
  { loc: 'bridge', act(F, S, t, d, w) { const h = w('half'), u = t - h, o = u < 0 ? 0 : back(t, h, h + .2), g = .08 + 1.2 * o, dip = u > 0 ? .1 * Math.exp(-u * 5) * cos(u * 24) : 0; span(F, g, { ya: -dip, yb: dip, side: 1 }); if (u > 0) { dust(F, 'd', u * .8, 1.8, -.2, 0, 8, 1.3, '#fff4e0', .8 * Math.exp(-u * 3)); }
      F.actor('boss', 'b', 1.2, 0, 0, { f: 0, step: 13 + 46 * o, crouch: 34 * o, mouth: u > 0 ? 'open' : 'o', raise: 1, lid: 0, pupil: .55, brow: -.6, look: [0, u > 0 ? .9 : .4], L: [-74, -168 + 14 * sin(t * 34)], R: [74, -168 + 14 * sin(t * 31)], oL: 1, oR: 1, sweat: 2 }, 1.12);
      F.actor('eng', 'e', .9, 0, 1.5 + .1, { f: .35, look: [.6, 0], mouth: 'smile', raise: .5, L: [-40, -96], R: [78, -172 + 7 * sin(t * 12)], oR: 1 }, 1.0);
      return shake(cam(t, [[0, [8.2, 2.5, .8], [0, .75, .1], 53, .05], [h, [8.0, 2.3, .4], [0, .75, .05], 53, .02], [d, [7.6, 2.0, 0], [0, .72, 0], 53, -.02, 'fast']]), t, h, .16, 5); } },
  // he looks down, sees the river and goes white
  { loc: 'bridge', cut: 'whip', act(F, S, t, d, w) { const k = (t < 9 && w('fainted')) - .05, u = back(t, k, k + .45), wob = sin(t * 9) * (1 - u); span(F, 1.15);
      F.actor('boss', 'b', .28, 0, -1.0, { f: -.05, look: t < .55 ? [0, .95] : [.4 * sin(t * 13), .4 * cos(t * 13)], lid: t < k ? 0 : .5, pupil: .5, raise: 1, brow: -.9, mouth: t < .55 ? 'o' : 'grit', pale: clamp(t * 1.6), sweat: 3, lean: 7 * wob - 27 * u, tilt: 5 * wob - 10 * u, L: [-60 - 10 * u, -150 - 40 * u], R: [58, -118 - 90 * u], oL: 1, oR: 1 }, 1.2);
      F.actor('eng', 'e', -1.0, 0, -.7, { f: .4, look: u > .1 ? [.9, -.1] : [.6, 0], mouth: 'smile', raise: .6, L: [-42, -92], R: u > .02 ? [62, -150] : [40, -100], oR: u > .02, lid: .25 }, 1.06);
      if (t > .5) stars(F, .28 - .95 * u, 2.95 - .3 * u, -.7, .8);
      return cam(t, [[0, [.1, 4.0, 5.4], [.0, .35, -.8], 54, -.04], [.6, [0, 3.5, 4.8], [0, .75, -.8], 53, 0], [d, [-.15, 3.1, 4.5], [-.1, .95, -.8], 53, .03]]); } },
];
while (SHOTS.length < 26) SHOTS.push(SHOTS[3]); // still to be drawn
