# Engine reference

`story.py` starts with `from engine import *`. The picture is 1080 x 1920.

## A shot

```python
def shot(c, t, T, d, w):
    # c canvas, t seconds in this shot, T seconds in the film, d length of the shot, w('word') = second when the word starts
    cam = path(t, (0, (-1.5, .5, 1.1, 13, 8, -5, 1250)), (d, (0, 1.45, 3.9, 0, -1, 0, 1500)))   # x, y, z, yaw, pitch, roll, lens
    sky(c, cam, 'day', T)
    s = Scene(cam)
    street(s)
    s.actor(0, 0, 6.2, lambda c: actor(c, 'you', t, eyes='wide'), shadow=1.5)
    s.draw(c, focus=4, lens=4)
    light(c, 'day')

SHOTS = [dict(say='The sentence.', draw=shot, cut='whip', sfx=[('whoosh', 0, .4), ('boom', 'word', .5), ('pop', 'word+.2', .3)])]
```

- `cut` (optional): `'whip'` fast swing, `'flash'` light flash. Leave out for a normal cut.
- `sfx`: (name, second in the shot or `'word'` / `'word-.1'`, volume 0..1). `w('eyes', 2)` = second time, `w('eyes', end=True)` = its end.
- Every shot needs at least one spoken word.

## World and camera

Metres: x right, y up, z away. The camera stands at small z and looks towards larger z. Yaw + turns right, pitch + looks up, roll tilts,
lens 1250 wide, 1500 normal, 1900 tele. An actor is about 2 m tall, eyes near y = 1.6. Seen from 2.3 m a standing actor fills the frame;
from 1.5 m you get the face.

| Call | Use |
|---|---|
| `s.actor(x, y, z, fn, layer=2, k=1, sharp=False, shadow=0, size=0)` | upright drawing; inside `fn(c)` 100 units = 1 m, feet at (0, 0), up is negative y. For small things (coins, cards) give `size` = radius in metres: it renders much faster |
| `s.flat(x, y, z, fn)` | drawing on a horizontal surface at height y |
| `s.plane(img, o, u, v, wm, hm, layer)` | picture on a wall or floor: `o` top left corner in the world, `u` / `v` directions of its width / height |
| `s.draw(c, focus, lens)` | draw it all; `lens=0` switches the blur off |
| `cam.see(x, y, z)` | world point -> screen x, screen y, depth |

Layers: 0 ground, 1 houses, 2 actors. In one layer far things are drawn first.

## Sets

- `street(s, 'day' | 'sunset' | 'night', z0, width, town)`; `town=dict(left=[...], right=[...])` with houses
  `(width m, height m, colour, 'SIGN', roof 0-3)`. Use the same word in `sky(...)` and `light(...)`.
- `saloon(s, T)` room of 7 x 9 m, back wall at z = 7; `light(c, 'lamp')`.
- `d = table(s, x, z, r, h)`, then `on_table(s, d, x, z, fn)` (lying) and `stand_table(s, d, x, z, fn)` (standing).
- `eyeball(c, open, T, look, show)` macro eye, returns centre and pupil radius; `lids(c, k)` eyelids, 1 = closed.
- New set: paint walls with `paint(w, h, fn)` (130 pixels per metre, put `@functools.lru_cache(None)` above the function and add
  `import functools`), hang them up with `s.plane`. `planks`, `facade`, `wallpaper`, `window`, `bar` show how.

## Actors

`actor(c, 'you', t, ...)`; cast: `you`, `mabel`, `old`, `jo`. Add your own at the top of `story.py`:

```python
CAST['ana'] = dict(top='#2f8f6a', trim='#f2c14e', hat='slouch', hatc='#3a3448', band='#c9483a', vest='plain', brow='#3a2018', stache='#3a2018')
```
`hat`: bowler, wide, slouch. `vest`: braces, coat, plain. Optional: `hair`, `lash=1`, `beard`, `stache`.

| Argument | Values |
|---|---|
| `eyes` | sly, wide, closed, squint |
| `mouth` | flat, smile, smirk, grit, open, small |
| `talk` | 0..1 opens the mouth (see `mouth()` in the sample) |
| `look=(x, y)`, `blink`, `brow`, `pupil` | -1..1, 0/1, about -1..2, 0..1 |
| `sweat` 0..4, `puffed` 0..1.3, `tint` + `tk`, `dirt=1`, `hatup` | drops, blown-up cheeks, face colour and its strength, dirty face, hat flying up |
| `hl`, `hr` | hand positions; shoulders near (-19, -105) and (19, -105), arms 68 long |
| `el`, `er` | elbow side, 1 or -1 |
| `walk` | walk cycle, e.g. `t * 7` (the actor walks to the right) |
| `lean`, `headrot`, `bob` | degrees, degrees, units |
| `legs=False`, `body=False`, `wear=fn` | sitting at a table, clothes instead of the body |
| `held=fn`, `behind=fn` | drawn in front of / behind the body |
| `open_hand=(4, 4)` | fingers left, right |

`head(c, who, ...)` draws only a head around (0, 0).

## Props and effects

`card(c, rank, suit s/h/c/d, back)`, `suit`, `coin(c, angle)`, `sack`, `chips(c, n, colour, w)`, `barrel`, `lamp`, `tuft`.
`aura(c, t)` golden flames (its own `s.actor` just before the actor), `rays`, `lines` (speed lines), `star`, `puff(c, 0..1)` dust, `drop`,
`motes` floating dust, `glow(x, y, r, colour, a)` paint.

## Drawing something new

`with at(c, x, y, scale, rotation):` moves the pen. `form(c, path, colour, outline)` fills with light and shade and a thick outline; paths:
`poly`, `curve(points, True)`, `oval`, `box`. Lines: `c.drawPath(path, pen(width, colour))`. Flat colour: `fill(colour, alpha, blur)`.
Text: `text(c, 'SIGN', x, y, size, colour)`. Outlines of 4-6 units fit actors, 3-4 small props.

## Time helpers

`ramp(t, a, b)` 0 -> 1 soft, `back(t, a, b)` with a small overshoot, `lerp(a, b, k)` between numbers or tuples, `clamp`. For random
positions use `random.Random(number)`, so that every frame gets the same ones.

## Sound

Built in: whoosh, pop, alarm, steps, thud, bell, sparkle, tick, ding, boing, coins, flutter, chips, twang, fire, riser, buzz, boom, squeak,
rumble. Own files go into the project as `sfx/name.mp3` and are called `('name.mp3', 0, .4)`. `MUSIC = 'auto'` is the built-in western tune;
or a file in the project that the user has the rights to.
