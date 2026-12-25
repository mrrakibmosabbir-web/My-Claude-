// one acted scene for every sentence in story.py, in the same order.
//   act(F, S, t, d, w): t = seconds in this shot, d = its length, w('word') = the second that word starts. Must return cam(...).
import { T, INK, PI, sin, cos, abs, clamp, lerp, seg, back, K, card, halo } from './core.js';
import { CAST, poly, star, line, shape, dot } from './people.js';
import { cam, sign, envelope, paper, book, cup, puffs, papers } from './parts.js';
// the cast of this film: change colours, hats and clothes for every new story
CAST.hero = { ...CAST.clerk, seed: 2.2, top: '#3f8fa8', cuff: '#3f8fa8', tie: '#f0a830' }; CAST.pal = { ...CAST.her, seed: 5.1 };

export const SHOTS = [
  { loc: 'room', act(F, S, t, d, w) { const a = w('tickle'), q = seg(t, a - .1, a + .15), s = sin(t * 26) * q; // walks in, then tickles their own side
      F.actor('hero', 'a', lerp(-1.4, 0, seg(t, 0, .5)), 0, 1.6, { f: .4, walk: t < .5 ? t * 13 : null, R: K(t, [[a - .1, [60, -140]], [a + .15, [26, -104]]]).map((v, i) => v + (i ? 5 : 3) * s), L: [-58, -128 + 6 * s], oR: 1, oL: 1, lean: 5 * q, raise: .8 * q, mouth: 'grit' });
      return cam(t, [[0, [-2, 2.2, 7.2], [0, 1.3, 0], 54, .03], [d, [.5, 1.6, 5.8], [0, 1.25, 1], 54, -.02, 'fast']]); } },
  { loc: 'room', cut: 'whip', act(F, S, t, d, w) { const q = back(t, w('happens') - .05, w('happens') + .25); // close-up, shrug
      F.actor('hero', 'a', 0, 0, 1.6, { f: 0, L: [lerp(-46, -84, q), lerp(-90, -140, q)], R: [lerp(46, 84, q), lerp(-90, -140, q)], oL: 1, oR: 1, mouth: 'flat', lid: .4, tilt: 7 * q });
      return cam(t, [[0, [.4, 1.7, 5], [0, 1.5, 1], 50], [d, [-.2, 1.65, 4.3], [0, 1.45, 1], 50, .02, 'lin']]); } },
  { loc: 'meadow', cut: 'flash', act(F, S, t, d, w) { const a = w('friend'), q = seg(t, a, a + .2), s = sin(t * 24) * q; // a friend runs in and tickles: laughing, leaning away
      F.actor('hero', 'a', .55, 0, 1.6, { f: -.4, lean: 12 * q, L: [-60, -170 + 10 * s], R: [64, -160 - 10 * s], oL: 1, oR: 1, mouth: q > .5 ? 'open' : 'o', lid: .5 * q, raise: 1, tilt: 6 * s });
      F.actor('pal', 'b', lerp(-2.6, -.5, seg(t, 0, a)), 0, 1.8, { f: .7, walk: t < a ? t * 14 : null, R: [76, -122 + 7 * s], L: [44, -112 - 7 * s], oR: 1, oL: 1, lean: 8, mouth: 'smile' });
      return cam(t, [[0, [2.6, 2.6, 8.4], [0, 1.3, 0], 55, -.03], [d, [-.3, 1.6, 6], [0, 1.25, 1], 54, .02, 'fast']]); } },
  { loc: 'room', cut: 'whip', act(F, S, t, d, w) { const a = w('predicts'), q = Math.max(.001, back(t, a, a + .3)); // the word lands as a sign
      const m = F.prop('sign', () => sign('PREDICTED!', 1.9, .5, '#ffd84a')); m.position.set(0, 2.75, 1.4); m.scale.setScalar(q); m.rotation.z = .04 * sin(t * 4);
      F.actor('hero', 'a', -.55, 0, 1.6, { f: .3, L: K(t, [[a - .15, [-50, -96]], [a, [-56, -196]]]), look: t > a ? [.3, -.9] : null, talk: t < a ? .8 : 0, mouth: 'smile', raise: .7 });
      F.actor('pal', 'b', .65, 0, 1.6, { f: -.5, R: [44, -88], L: [-30, -120], look: t > a ? [-.3, -.9] : null, mouth: 'o', raise: .6 });
      return cam(t, [[0, [1.2, 1.6, 5.4], [0, 1.5, 1], 54, .02], [d, [-.3, 1.75, 6.5], [0, 1.6, 1], 54, 0, 'lin']]); } },
];
