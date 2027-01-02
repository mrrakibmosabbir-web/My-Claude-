"""source_voice.mp3 -> voice.wav + timing.json : breaths and pauses cut, faster, louder, exact word times"""
import json, math, pathlib, re, subprocess, sys
import numpy as np
P = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(P.parents[1] / '.claude/skills/stick-story-short/scripts'), str(P)]
from sound import SR, read
import story
TEMPO, COMMA, STOP, LONG, FPS = 1.06, .14, .24, .36, 30
src, cache = P / 'source_voice.mp3', P / 'out' / 'heard.json'
cache.parent.mkdir(exist_ok=True)
if not cache.exists():
    from faster_whisper import WhisperModel
    seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(str(src), language='en', word_timestamps=True)
    cache.write_text(json.dumps([(w.word.strip(), w.start, w.end) for q in seg for w in q.words]))
heard = json.loads(cache.read_text())
words = ' '.join(s['say'] for s in story.SHOTS).split()
bare = lambda w: re.sub(r'\W', '', w).lower()
print('heard differently:', [(w, h[0]) for w, h in zip(words, heard) if bare(w) != bare(h[0])])
cutoff = (heard[len(words) - 1][2] + heard[len(words)][1]) / 2 if len(heard) > len(words) else None   # only the opening for now
heard = heard[:len(words)]
x = read(src, cutoff); _r = [20 * np.log10(np.sqrt(np.mean(x[int(h[1] * SR):int(h[2] * SR)] ** 2)) + 1e-6) for h in heard]; x = x * 10 ** ((-19 - float(np.median(_r))) / 20)   # this recording is quiet: bring it to the usual level first
n = SR // 100; lev = 20 * np.log10(np.sqrt(np.mean(x[:len(x) // n * n].reshape(-1, n) ** 2, 1)) + 1e-7)
sil, i = [], 0                          # quiet stretches: pauses and the breaths inside them
while i < len(lev):
    j = i
    while j < len(lev) and lev[j] < -41: j += 1
    if j - i >= 23 and lev[i:j].mean() < -48: sil.append((i / 100, j / 100))
    i = max(j, i + 1)
a, b = [x[1] for x in heard], [x[2] for x in heard]
# never cut into a softly ending or whispered word: a pause may start only where the recogniser's word is nearly over
sil = [(max([p] + [v - .05 for u, v in zip(a, b) if u < p < v]), q) for p, q in sil]; sil = [(p, q) for p, q in sil if q - p > .12]
# words spoken much more softly than the rest (the whisper at the end) are lifted, so that they are heard on a phone
db = [20 * np.log10(np.sqrt(np.mean(x[int(p * SR):int(q * SR)] ** 2)) + 1e-6) for p, q in zip(a, b)]
lift = [10 ** (min(18., max(0., -17 - d) * .85) / 20) if d < -21 else 1. for d in db]
print('lifted:', [(w, round(d), round(20 * math.log10(g))) for w, d, g in zip(words, db, lift) if g > 1])
kt, kv = [], []
for p, q, g in zip(a, b, lift): kt += [p + .01, q - .01]; kv += [g, g]
x = np.tanh(x * np.interp(np.arange(len(x)) / SR, kt, kv) * 1.0)
gaps = {}
for s, e in sil:                        # the measured pauses are more exact than the recogniser
    i = min(range(len(a) - 1), key=lambda i: abs(a[i + 1] - e))
    if i < len(a) - 1 and words[i] == 'Boom!' and abs(a[i + 1] - e) < .4: a[i + 1] = max(a[i + 1], e)
    if s < .05 or abs(a[i + 1] - e) > .35 or i in gaps: print('ignored pause', s, e); continue
    gaps[i] = (s, e); b[i], a[i + 1] = s, e
for i in range(len(a) - 1):
    b[i] = min(b[i], a[i + 1]); a[i + 1] = max(a[i + 1], a[i] + .05)
out, marks, last, pos = [], [(0., 0.)], 0., 0.
for i, (s, e) in sorted(gaps.items()):
    keep = min(e - s, .40 if words[i] == 'Boom!' else LONG if words[i] in ('gravel.', 'horn.', 'Stopped.', 'ramp.', 'back.') else STOP if words[i][-1] in '.?"!' else COMMA)
    lead = max(.4 * keep, min(.13, keep * .6)); v = s + keep - lead; out.append(x[int(last * SR):int(v * SR)].copy()); pos += v - last; marks.append((v, pos))
    last = e - lead; marks.append((last + 1e-6, pos))
out.append(x[int(last * SR):].copy()); marks.append((len(x) / SR, pos + len(x) / SR - last))
f = int(.025 * SR)
for q in out:
    q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f)
y = np.concatenate(out).astype('<f4')
trim = lambda t: float(np.interp(t, *zip(*marks)))
new = [[trim(t[k]) / TEMPO + .08 for t in (a, b)] for k in range(len(words))]
flt = f'atempo={TEMPO},highpass=f=75,acompressor=threshold=-26dB:ratio=4.5:attack=4:release=90:makeup=6,equalizer=f=3200:t=q:w=1:g=3,loudnorm=I=-12:TP=-1:LRA=5,adelay=80:all=1'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af', flt, '-ar', '48000', '-ac', '1', str(P / 'voice.wav')], input=y.tobytes(), check=True)
shots, k = [], 0
for s in story.SHOTS:
    n = len(s['say'].split())
    shots.append(dict(text=s['say'], words=[[words[j], round(new[j][0], 3), round(new[j][1], 3)] for j in range(k, k + n)])); k += n
end = math.ceil((shots[-1]['words'][-1][2] + story.TAIL) * FPS) / FPS
for i, s in enumerate(shots):
    s['start'] = 0. if not i else round((s['words'][0][1] - .06) * FPS) / FPS
for i, s in enumerate(shots):
    s['length'] = round((shots[i + 1]['start'] if i + 1 < len(shots) else end) - s['start'], 4)
    print(f"{i + 1:2d} {s['start']:6.2f} {s['length']:5.2f}  {s['text']}")
(P / 'timing.json').write_text(json.dumps(dict(length=end, shots=shots), indent=1))
print('Film length', round(end, 2))
