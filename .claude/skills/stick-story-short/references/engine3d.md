# The 3D engine (three.js)

Real 3D sets with sun, shadows, fog and outlines; the characters are drawn anew for every frame and stand in the set like paper figures
that always face the camera. Files in `<project>/film3d/src/`:

| File | What | Change it? |
|---|---|---|
| `shots.js` | one acted scene per sentence of `story.py`, same order, same number | yes, every film |
| `sets.js` | `SETS = { name(sc) {...} }`, the places | yes, every film |
| `parts.js` | walls, furniture, light beams, signs, camera, things to hold, small effects | add to it |
| `people.js` | the figure, `CAST`, hats, clothes | add clothes or hats when needed |
| `core.js`, `main.js` | materials and geometry; frame loop, cuts, glow, captions | rarely |

`assets/film3d` is the small starter film. `assets/example3d` holds the sets and scenes of a complete 49-second film: read it before the first
3D film, it is the quality to reach.

## Scenes

```js
{ loc: 'room', cut: 'whip', act(F, S, t, d, w) { ...; return cam(t, [...]); } }
```

- `loc` = name in `SETS`. `cut`: nothing (hard cut), `'whip'` (fast swing) or `'flash'` (white).
- `t` seconds in the shot, `d` its length, `w('word')` = when that word starts; `w('word', 2)` second time, `w('word', 1, true)` its end.
- `F.actor(castName, key, x, y, z, pose, scale)` puts a figure on the ground. Same `key` in one shot = same drawing; use another key for each person.
- `F.prop(key, () => object3D)` builds a thing once and returns it each frame: set position, rotation, scale. It is hidden in shots that do not ask for it.
- `F.flat(key, width, height, pixelsPerMetre).draw(g => ...)` a 2D drawing in the world that is redrawn every frame (bird, shadow).
- `F.flash` 0-1 white light, `F.shade` 0-1 dark red tint, `S.night = 1` night light.
- `S.anything` set in the set builder can be moved here; reset it in `sc.reset = shot => {...}`, which runs before every frame.
- `cam(t, [[time, [x,y,z], [target], fov, roll, ease], ...])`; ease `'fast'` rushes in and settles, `'lin'` is steady.
- Helpers: `seg(t, a, b)` 0-1 soft, `back(t, a, b)` 0-1 with overshoot, `K(t, [[time, value or list], ...])`, `lerp`, `clamp`, `sin(t * n)`.

## Poses

A figure is about 1.75 m tall. Hands are in drawing units: x 0 = middle, y 0 = ground, -76 hip, -150 shoulder, -216 middle of the head. Reach is about 80 from the shoulder at (+-31, -150).

| Key | Meaning |
|---|---|
| `f` | looks left -1 ... right 1 |
| `walk` | step phase, e.g. `t * 13` (run 15, stroll 8); leave out to stand. `stride` = step width. Move x at the same time |
| `L`, `R` | hand position `[x, y]`; `oL`, `oR` = open hand; `iL`, `iR` = held thing `envelope(.8)`, `paper(.8, 'TITLE')`, `book()`, `cup`, `handflag` |
| `behind` | `['R']` draws that arm behind the body |
| `lean`, `tilt`, `crouch`, `kneel`, `duck` | body angle, head angle, bent knees, 0-1 kneeling, head down |
| `mouth` | `flat smile frown smirk o open grit`; `talk` 0-1 moves it |
| `brow`, `raise`, `lid`, `look`, `pupil` | -1 sad ... 1 angry, 0-1 surprised, 0-1 closed, `[x, y]` glance, pupil size |
| `sweat`, `red`, `pale` | drops 0-2, 0-1 flushed, 0-1 pale |

Breathing, swaying, blinking and glancing happen by themselves.

`CAST.name = { ...CAST.clerk, seed: 3.1, top: '#...', ... }`. Give each its own `seed`, otherwise two people blink together.
`kit`: `army suit kimono cardi vest work`; `hat`: `cap helmet ushanka hair bun kid flat`; also `top sleeve cuff hatc brow band belt strap boards medals tie specs
stache hairc beard cape legs boot tall len skin rifle`.

## Sets

`sc.fog`, `lights(sc, { at, to, i, h, r, sun, up, down })` (r = half width of the shadow area), outdoors `sky(...)` and `ridge(...)`, then
`sc.add(kit(k => {...}))`. The kit merges everything into one mesh per material and adds the outlines, which is what keeps it fast.

- Pieces: `k.box(m, w, h, d, x, y, z, turn)` (y = bottom), `k.cyl(m, r0, r1, h, x, y, z)`, `k.ball`, `k.floor`, `k.lathe`, `k.add(m, anyGeometry, x, y, z, turn, { line: 0 })`.
- Materials: `paint(color, glow)`, `planks`, `stone`, `roof`, `ground`, `checker`, `glowm`; own pattern with `mat(name, { tile, map: tex(w, h, g => ...) })`.
- `card(w, h, draw, px)` = flat picture, `halo(size, color, strength)` = glow, `sign`, `label`, `windowed` = wall with windows.

## What went wrong before, and the fix

- **Cut off at the sides.** The picture is narrow: the visible width is only about 0.55 x the distance. Two actors need x within +-0.7 at 6 m. Look at every shot in the sheet, early and late.
- **Too dark or washed out.** Indoors use `h` (soft light) 2.6-2.9; keep the lower half of the sky blue, not white; few, small clouds; halos under 0.8.
- **Black or empty frames in a whip cut.** The view turns by up to 30 degrees: rooms need all four walls, also the one behind the camera (z about 9.5).
- **Captions cover things.** They sit at 72% of the height. Faces, signs and held things belong above it.
- **Real-looking flags or uniforms.** Keep them generic; real persons only as a dark shape.
- **Stiff figures.** Nobody only stands: each figure has a walk, a gesture or a held thing that changes on a word, and the camera keeps moving to the end of the shot.

## Time

About 4 pictures per second with 3 workers on 4 cores: 50 seconds of film take about 6 minutes, so render in the background. `FILM_PARTS=2` for little memory.
