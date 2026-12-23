"""Makes voice.wav + timing.json (exact word times from ElevenLabs), music.wav and the extra sounds."""
import pathlib, sys, types, wave
import numpy as np
P = pathlib.Path(__file__).resolve().parent
S = P.parent / '.claude/skills/stick-story-short/scripts'
sys.path.insert(0, str(S))
WORDS = """Christmas .08 .48|Eve, .56 1.2|1944. 1.24 2.8|Three 2.88 3.04|American 3.12 3.52|soldiers 3.68 4.08|are 4.16 4.24|hiding 4.32 4.64|in 4.68 4.72|a 4.8 4.88|German 5.04 5.2|mother's 5.32 5.52|cabin. 5.6 6.24|Then... 6.56 7.36|a 7.44 7.52|knock. 7.6 8|Four 8.72 8.96|German 9.04 9.36|soldiers. 9.44 10|Sheltering 10.56 10.96|the 11.04 11.12|enemy 11.2 11.52|means 11.6 11.92|death. 12.08 12.48|But 12.96 13.04|Elisabeth 13.12 13.52|Vincken 13.6 13.92|doesn't 14 14.24|lie. 14.32 14.72|It's 15.253 15.36|Christmas 15.44 15.84|Eve. 15.92 16.48|There 16.52 16.56|will 16.64 16.72|be 16.8 16.88|no 16.96 17.12|shooting 17.28 17.52|here. 17.6 17.92|Slowly, 18.747 19.36|both 19.48 19.6|sides 19.68 20|give 20.08 20.16|up 20.24 20.32|their 20.4 20.56|guns. 20.76 21.24|Seven 21.6 21.84|enemies 21.92 22.4|share 22.56 22.72|one 22.8 22.96|small 23.04 23.36|table. 23.44 24.32|A 24.4 24.48|German 24.64 24.8|with 24.88 25.04|medical 25.2 25.36|training 25.44 25.84|even 25.96 26.08|treats 26.16 26.4|a 26.48 26.56|wounded 26.667 26.88|American. 27.16 27.92|By 28.057 28.08|morning, 28.16 28.8|they 28.88 28.96|shake 29.04 29.28|hands, 29.52 29.92|and 30 30.08|walk 30.16 30.32|away 30.4 30.56|alive. 30.64 31.6|Fifty 31.76 32.08|years 32.16 32.4|later, 32.48 33.04|her 33.16 33.28|son 33.48 33.68|found 33.84 34|one 34.08 34.16|of 34.2 34.24|those 34.32 34.4|Americans. 34.48 35.44|He 35.52 35.6|said, 35.72 36.24|Your 36.28 36.48|mother 36.56 36.88|saved 37.04 37.2|my 37.28 37.44|life. 37.64 38.08"""


class Model:                       # stands in for faster-whisper: the times are already known
    def __init__(s, *a, **k): pass
    def transcribe(s, *a, **k):
        w = [types.SimpleNamespace(word=a, start=float(b), end=float(c)) for a, b, c in (x.rsplit(' ', 2) for x in WORDS.split('|'))]
        return [types.SimpleNamespace(words=w)], None


sys.modules['faster_whisper'] = types.SimpleNamespace(WhisperModel=Model)
import film, sound
film.voice(P, film.load(P))
SR, t_, noise, tone = sound.SR, sound._t, sound.noise, sound.tone


def save(f, x):
    x = np.asarray(x) / np.abs(x).max() * .9
    f.parent.mkdir(exist_ok=True)
    with wave.open(str(f), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())


hit = lambda i: tone(150, .2, 26, -.3) + .8 * noise(.2, 150, 1500, i) * np.exp(-t_(.2) * 55)
save(P / 'sfx/knock.wav', sound.seq((0, hit(1)), (.22, hit(2)), (.44, hit(3) * 1.15)))
w = noise(4, 200, 900, 5) * (.6 + .4 * np.sin(2 * np.pi * .4 * t_(4))) * sound.swell(4, .3) ** .5
save(P / 'sfx/wind.wav', w)
save(P / 'sfx/snowsteps.wav', sound.seq(*[(i * .24, noise(.14, 700, 5000, i) * sound.swell(.14, .3)) for i in range(7)]))

# music: a dark drone until the guns go down, then "Silent Night" (F. X. Gruber, 1818, public domain) on a music box
L = film.json.loads((P / 'timing.json').read_text())['length']
out = np.zeros(int((L + 4) * SR))
hz = lambda n: 440 * 2 ** ((n - 69) / 12)


def put(x, at, v):
    a = int(at * SR); x = x[:max(0, len(out) - a)]; out[a:a + len(x)] += x * v


def box_(f, d=2.4):
    q = t_(d)
    return (np.sin(2 * np.pi * f * q) * np.exp(-q * 2.2) + .35 * np.sin(2 * np.pi * f * 2 * q) * np.exp(-q * 4) + .12 * np.sin(2 * np.pi * f * 5.4 * q) * np.exp(-q * 11)) * np.minimum(1, q / .004)


def pad(ns, d):
    q = t_(d); e = np.minimum(1, q / .7) * np.minimum(1, (d - q) / .7)
    return sum(np.sin(2 * np.pi * hz(n) * q * z) for n in ns for z in (1, 1.004)) * e


TURN = 18.4
for i, ns in enumerate(((38, 45, 50, 53), (38, 46, 50, 53), (38, 43, 50, 55), (37, 45, 49, 52))):
    put(pad(ns, 5.3), i * TURN / 4, .16)
for i, n in enumerate((74, 77, 76, 74)):            # sparse cold notes
    put(box_(hz(n)), .3 + i * .55, .5)
for i in range(int((16.8 - 6.4) / .8)):              # heart beat from the knock on
    for q, v in ((0, .9), (.22, .6)):
        put(tone(55, .3, 13, -.3), 6.4 + i * .8 + q, v)
B = .46                                               # one beat (quarter), 3/4 time
mel = [(67, 1.5), (69, .5), (67, 1), (64, 3), (67, 1.5), (69, .5), (67, 1), (64, 3), (74, 2), (74, 1), (71, 3), (72, 2), (72, 1), (67, 3),
       (69, 2), (69, 1), (72, 1.5), (71, .5), (69, 1), (67, 1.5), (69, .5), (67, 1), (64, 3)]
at = TURN + .1
for n, b in mel:
    put(box_(hz(n + 12)), at, .55); put(box_(hz(n)), at, .3); at += b * B
bars = [(48, 55, 64)] * 4 + [(43, 55, 62)] * 2 + [(48, 55, 64)] * 2 + [(41, 57, 60)] * 2 + [(48, 55, 64)] * 5
for i, ns in enumerate(bars):
    put(pad(ns, 3 * B + .7), TURN + .1 + i * 3 * B, .11)
    for j, n in enumerate(ns):
        put(box_(hz(n + 12), 1.2), TURN + .1 + (i * 3 + j) * B, .16)
save(P / 'music.wav', out[:int(L * SR)])
print('music and sounds ready')
