"""source_voice.mp3 -> voice.wav + timing.json : shorter pauses, slightly faster, louder, exact word times"""
import json, math, pathlib, re, subprocess, sys
import numpy as np
P = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(pathlib.Path.home() / '.claude/skills/stick-story-short/scripts'), str(P)]
from sound import SR, read
import story
TEMPO, SHORT, LONG, FPS = 1.08, .22, .40, 30
src = P / 'source_voice.mp3'
cache = P / 'out' / 'heard.json'
cache.parent.mkdir(exist_ok=True)
if not cache.exists():
    from faster_whisper import WhisperModel
    seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(str(src), language='en', word_timestamps=True)
    cache.write_text(json.dumps([(w.word.strip(), w.start, w.end) for q in seg for w in q.words]))
heard = json.loads(cache.read_text())
words = ' '.join(s['say'] for s in story.SHOTS).split()
assert len(words) == len(heard), (len(words), len(heard))
log = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(src), '-af', 'silencedetect=n=-40dB:d=0.35', '-f', 'null', '-'], capture_output=True, text=True).stderr
sil = list(zip(map(float, re.findall(r'silence_start: ([\d.]+)', log)), map(float, re.findall(r'silence_end: ([\d.]+)', log))))
ends = [i for i, w in enumerate(words[:-1]) if (w[-1] in '.?' and w != 'mediator.') or w == 'ninth,' or (w == 'bomb,')]
assert len(ends) == len(sil), (len(ends), len(sil))
a, b = [x[1] for x in heard], [x[2] for x in heard]
for i, (s, e) in zip(ends, sil):        # the measured pauses are more exact than the recogniser
    b[i], a[i + 1] = s, e
for i in range(len(a) - 1):
    b[i] = min(b[i], a[i + 1]); a[i + 1] = max(a[i + 1], a[i] + .05)
x, out, marks, last, pos = read(src), [], [(0., 0.)], 0., 0.
for i, (s, e) in zip(ends, sil):
    keep = min(e - s, LONG if words[i] in ('Why?', 'Stalin.', 'arguing.', 'hope.', 'war?', 'bomb,') else SHORT)
    for u, v in ((last, s + keep / 2),):
        out.append(x[int(u * SR):int(v * SR)].copy()); pos += v - u; marks.append((v, pos))
    last = e - keep / 2; marks.append((last + 1e-6, pos))
out.append(x[int(last * SR):].copy()); marks.append((len(x) / SR, pos + len(x) / SR - last))
f = int(.006 * SR)
for q in out:
    q[:f] *= np.linspace(0, 1, f); q[-f:] *= np.linspace(1, 0, f)
y = np.concatenate(out).astype('<f4')
at = lambda t: float(np.interp(t, *zip(*marks))) / TEMPO + .08
flt = f'atempo={TEMPO},highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=6:release=120:makeup=4,equalizer=f=3200:t=q:w=1:g=2,loudnorm=I=-14:TP=-1.5:LRA=7,adelay=80:all=1'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-i', '-', '-af', flt, '-ar', '48000', '-ac', '1', str(P / 'voice.wav')], input=y.tobytes(), check=True)
shots, k = [], 0
for s in story.SHOTS:
    n = len(s['say'].split())
    shots.append(dict(text=s['say'], words=[[words[j], round(at(a[j]), 3), round(at(b[j]), 3)] for j in range(k, k + n)])); k += n
end = math.ceil((shots[-1]['words'][-1][2] + story.TAIL) * FPS) / FPS
for i, s in enumerate(shots):
    s['start'] = 0. if not i else round((s['words'][0][1] - .06) * FPS) / FPS
for i, s in enumerate(shots):
    s['length'] = round((shots[i + 1]['start'] if i + 1 < len(shots) else end) - s['start'], 4)
    print(f"{i + 1:2d} {s['start']:6.2f} {s['length']:5.2f}  {s['text']}")
(P / 'timing.json').write_text(json.dumps(dict(length=end, shots=shots), indent=1))
print('Film length', round(end, 2))
