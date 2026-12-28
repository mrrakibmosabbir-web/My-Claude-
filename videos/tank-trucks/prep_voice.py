"""source_voice.mp3 -> voice.wav + timing.json : shorter pauses, faster, louder, exact word times"""
import json, math, pathlib, re, subprocess, sys
import numpy as np
P = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(P.parents[1] / '.claude/skills/stick-story-short/scripts'), str(P)]
from sound import SR, read
import story
TEMPO, PAUSE, LONG, FPS = 1.17, .20, .42, 30
src, cache = P / 'source_voice.mp3', P / 'out' / 'heard.json'
cache.parent.mkdir(exist_ok=True)
if not cache.exists():
    from faster_whisper import WhisperModel
    seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(str(src), language='en', word_timestamps=True)
    cache.write_text(json.dumps([(w.word.strip(), w.start, w.end) for q in seg for w in q.words]))
heard = json.loads(cache.read_text())
words = ' '.join(s['say'] for s in story.ALL).split()
bare = lambda w: re.sub(r'\W', '', w).lower()
assert [bare(w) for w in words] == [bare(h[0]) for h in heard], 'the recording and the story differ'
log = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(src), '-af', 'silencedetect=n=-38dB:d=0.22', '-f', 'null', '-'], capture_output=True, text=True).stderr
sil = list(zip(map(float, re.findall(r'silence_start: ([\d.]+)', log)), map(float, re.findall(r'silence_end: ([\d.]+)', log))))
a, b = [x[1] for x in heard], [x[2] for x in heard]
gaps = {}
for s, e in sil:                        # the measured pauses are more exact than the recogniser
    i = min(range(len(a) - 1), key=lambda i: abs(a[i + 1] - e))
    if s < .05 or abs(a[i + 1] - e) > .3 or i in gaps: print('ignored pause', s, e); continue
    gaps[i] = (s, e); b[i], a[i + 1] = s, e
for i in range(len(a) - 1):
    b[i] = min(b[i], a[i + 1]); a[i + 1] = max(a[i + 1], a[i] + .05)
x, out, marks, last, pos = read(src), [], [(0., 0.)], 0., 0.
for i, (s, e) in sorted(gaps.items()):
    keep = min(e - s, LONG if words[i] in ('costume?"', 'boring."', 'looked.', 'too.', 'at.', 'what?"') else PAUSE)
    v = s + keep / 2; out.append(x[int(last * SR):int(v * SR)].copy()); pos += v - last; marks.append((v, pos))
    last = e - keep / 2; marks.append((last + 1e-6, pos))
out.append(x[int(last * SR):].copy()); marks.append((len(x) / SR, pos + len(x) / SR - last))
f = int(.006 * SR)
for q in out:
    q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f)
y = np.concatenate(out).astype('<f4')
trim = lambda t: float(np.interp(t, *zip(*marks)))
n0 = np.cumsum([0] + [len(s['say'].split()) for s in story.ALL]).tolist()
used = [j for i in story.IDS for j in range(n0[i - 1] + story.SKIP.get(i, 0), n0[i])]
runs = []                               # neighbouring words that stay together
for j in used:
    if runs and runs[-1][1] == j - 1: runs[-1][1] = j
    else: runs.append([j, j])
new, parts, pos = {}, [], 0.
for i, j in runs:
    u = 0. if not i else max(trim(a[i]) - .1, (trim(b[i - 1]) + trim(a[i])) / 2)
    v = len(y) / SR if j == len(a) - 1 else (trim(b[j]) + trim(a[j + 1])) / 2
    q = y[int(u * SR):int(v * SR)].copy(); q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f); parts.append(q)
    for k in range(i, j + 1): new[k] = [(trim(t[k]) - u + pos) / TEMPO + .08 for t in (a, b)]
    pos += len(q) / SR
y = np.concatenate(parts).astype('<f4')
flt = f'atempo={TEMPO},highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=6:release=120:makeup=4,equalizer=f=3200:t=q:w=1:g=2,loudnorm=I=-14:TP=-1.5:LRA=7,adelay=80:all=1'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af', flt, '-ar', '48000', '-ac', '1', str(P / 'voice.wav')], input=y.tobytes(), check=True)
for i in story.SKIP: j = n0[i - 1] + story.SKIP[i]; words[j] = words[j].capitalize()
shots, k = [], 0
for s in story.SHOTS:
    n = len(s['say'].split())
    shots.append(dict(text=s['say'], words=[[words[j], round(new[j][0], 3), round(new[j][1], 3)] for j in used[k:k + n]])); k += n
end = math.ceil((shots[-1]['words'][-1][2] + story.TAIL) * FPS) / FPS
for i, s in enumerate(shots):
    s['start'] = 0. if not i else round((s['words'][0][1] - .06) * FPS) / FPS
for i, s in enumerate(shots):
    s['length'] = round((shots[i + 1]['start'] if i + 1 < len(shots) else end) - s['start'], 4)
    print(f"{i + 1:2d} {s['start']:6.2f} {s['length']:5.2f}  {s['text']}")
(P / 'timing.json').write_text(json.dumps(dict(length=end, ids=story.IDS, shots=shots), indent=1))
print('Film length', round(end, 2))
