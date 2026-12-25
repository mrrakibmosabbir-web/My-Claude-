"""Stick-figure story shorts (9:16). Run every command as:  python film.py <command> <project folder>

  check             are Python packages and ffmpeg installed?
  new PROJECT       make a project folder with the complete sample story.py
  new3d PROJECT     the same with real 3D sets (three.js): story.py + the folder film3d
  voice PROJECT     narration in one take + the time of every word -> voice.wav, timing.json
                    (own recording: put own_voice.wav / .mp3 / .m4a into the project first)
  sheet PROJECT     one picture with 3 frames from every shot -> out/sheet.png   (look at this before rendering)
                    or exact film times: sheet PROJECT 1.5 4.2 9
  render PROJECT    pictures + captions + voice + music + effects -> out/film.mp4
  (sheet and render use the 3D engine when the project has a folder film3d)
"""
import asyncio
import importlib.util
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
for s in (sys.stdout, sys.stderr):
    s.reconfigure(encoding='utf-8', errors='replace')
W, H, FPS = 1080, 1920, 30
if not (os.environ.get('WSS_PROXY') or os.environ.get('wss_proxy')):   # edge-tts talks over wss://, which ignores HTTPS_PROXY
    _px = os.environ.get('HTTPS_PROXY') or os.environ.get('https_proxy')
    if _px:
        os.environ['WSS_PROXY'] = _px


def sh(*a, **k):
    r = subprocess.run([str(x) for x in a], capture_output=True, **k)
    if r.returncode:
        raise SystemExit(f"{a[0]} failed:\n{r.stderr.decode('utf-8', 'replace')[-1500:]}")
    return r


def load(p):
    if not (p / 'story.py').exists():
        raise SystemExit(f'No story.py in {p}. Make a project first: python film.py new "{p}"')
    spec = importlib.util.spec_from_file_location('story', p / 'story.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def length(f):
    return float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)


def bare(s):
    return re.sub(r'[\W_]+', '', s).lower()


def timing(p, m):
    f = p / 'timing.json'
    if not f.exists():
        raise SystemExit('No timing.json yet. Run: python film.py voice PROJECT')
    T = json.loads(f.read_text('utf-8'))
    if [x['text'] for x in T['shots']] != [s['say'] for s in m.SHOTS]:
        raise SystemExit('The narration in story.py changed. Run the voice command again.')
    return T


# ------------------------------------------------------------------ commands
def check():
    ok = True
    for mod, pip in (('skia', 'skia-python'), ('numpy', 'numpy'), ('edge_tts', 'edge-tts')):
        have = importlib.util.find_spec(mod) is not None
        ok &= have
        print('OK     ' if have else 'MISSING', pip, '' if have else f'-> {sys.executable} -m pip install {pip}')
    for x in ('ffmpeg', 'ffprobe'):
        have = shutil.which(x) is not None
        ok &= have
        print('OK     ' if have else 'MISSING', x, '' if have else '-> Windows: winget install Gyan.FFmpeg | Mac: brew install ffmpeg | Linux: sudo apt install ffmpeg (then open a new terminal)')
    three = shutil.which('node') and shutil.which('npm')
    print('OK     ' if three else 'MISSING', 'Node.js (only for 3D films)', '' if three else '-> https://nodejs.org')
    print('Ready.' if ok else 'Install what is missing, then run check again.')
    sys.exit(0 if ok else 1)


def new(p):
    if (p / 'story.py').exists():
        raise SystemExit(f'{p} already has a story.py, nothing changed.')
    p.mkdir(parents=True, exist_ok=True)
    shutil.copy(HERE.parent / 'assets' / 'sample_story.py', p / 'story.py')
    print('Created', p / 'story.py')


def new3d(p):
    if (p / 'story.py').exists() or (p / 'film3d').exists():
        raise SystemExit(f'{p} already has a film, nothing changed.')
    if not (shutil.which('node') and shutil.which('npm')):
        raise SystemExit('3D films need Node.js: https://nodejs.org')
    A = HERE.parent / 'assets'
    p.mkdir(parents=True, exist_ok=True)
    shutil.copy(A / 'sample_story3d.py', p / 'story.py')
    shutil.copytree(A / 'film3d', p / 'film3d')
    if not (p / '.gitignore').exists():
        (p / '.gitignore').write_text('out/\nnode_modules/\n*.wav\n*.mp3\n__pycache__/\n', 'utf-8')
    print('Installing three.js ...', flush=True)
    sh(shutil.which('npm'), 'install', '--no-audit', '--no-fund', cwd=p / 'film3d')
    if subprocess.run(['node', '-e', "require('playwright')"], cwd=p / 'film3d', capture_output=True).returncode:
        print('Playwright is missing. In', p / 'film3d', 'run:  npm install playwright  and  npx playwright install chromium')
    print('Created', p / 'story.py', 'and', p / 'film3d')


def node(p, *a):
    d = p / 'film3d'
    if not (d / 'node_modules').exists():
        sh(shutil.which('npm') or 'npm', 'install', '--no-audit', '--no-fund', cwd=d)
    if subprocess.run(['node', 'film3d.js', *map(str, a)], cwd=d).returncode:
        raise SystemExit('The 3D engine stopped, see the message above.')


async def speak(m, say, out):
    import edge_tts
    words = []
    with open(out, 'wb') as f:
        async for x in edge_tts.Communicate(say, m.VOICE, rate=m.RATE, boundary='WordBoundary').stream():
            if x['type'] == 'audio':
                f.write(x['data'])
            else:
                words.append((x['text'], x['offset'] / 1e7, (x['offset'] + x['duration']) / 1e7))
    return words


def voice(p, m):
    say = ' '.join(s['say'] for s in m.SHOTS)
    own = [f for e in ('wav', 'mp3', 'm4a') if (f := p / f'own_voice.{e}').exists()]
    if own:
        raw, heard = own[0], None
        try:
            from faster_whisper import WhisperModel
            seg, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(str(raw), word_timestamps=True)
            heard = [(w.word, w.start, w.end) for q in seg for w in q.words]
        except ImportError:
            print('Note: without the package faster-whisper the word times of an own recording are only estimated.')
        if not heard:
            heard = [(say, 0., length(raw))]
    else:
        raw = p / 'voice.mp3'
        for n in range(6):              # the free service sometimes drops a request
            try:
                heard = asyncio.run(speak(m, say, raw))
                break
            except Exception as e:
                err = e
                time.sleep(2 + 3 * n)
        else:
            raise SystemExit(f'The voice service did not answer: {err}\nCheck the internet connection and the voice name ({m.VOICE}); list: edge-tts --list-voices')
    # letters heard so far -> time, then the same for every word of the script (works for any language)
    marks, n = [(0, heard[0][1])], 0
    for w, a, b in heard:
        k = len(bare(w))
        if k:
            marks += [(n + .001, a), (n + k, b)]
            n += k
    total = sum(len(bare(w)) for w in say.split()) or 1

    def when(k):
        k = k * n / total
        for (a, s), (b, e) in zip(marks, marks[1:]):
            if a <= k <= b:
                return s + (e - s) * (k - a) / max(1e-6, b - a)
        return marks[-1][1]
    lead = .12
    shift = lead - marks[0][1]
    shots, k = [], 0
    for s in m.SHOTS:
        ws = []
        for w in s['say'].split():
            q = len(bare(w))
            if q:
                ws.append([w, round(when(k + .01) + shift, 3), round(when(k + q) + shift, 3)])
                k += q
        shots.append(dict(text=s['say'], words=ws))
    end = shots[-1]['words'][-1][2] + m.TAIL
    for i, s in enumerate(shots):
        s['start'] = 0. if i == 0 else round((s['words'][0][1] - .07) * FPS) / FPS
    for i, s in enumerate(shots):
        s['length'] = round((shots[i + 1]['start'] if i + 1 < len(shots) else math.ceil(end * FPS) / FPS) - s['start'], 4)
        print(f"{i + 1:2d}  {s['start']:6.2f} s  length {s['length']:5.2f}  {s['text']}")
    f = f'atrim=start={max(0, -shift):.3f},asetpts=PTS-STARTPTS,adelay={max(0, shift) * 1000:.0f}:all=1,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9'
    sh('ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f, '-ar', '48000', '-ac', '1', p / 'voice.wav')
    L = shots[-1]['start'] + shots[-1]['length']
    (p / 'timing.json').write_text(json.dumps(dict(length=L, shots=shots), ensure_ascii=False, indent=1), 'utf-8')
    print(f'Film length {L:.1f} s')


def word_time(s):
    """w('aces') -> second inside the shot when that word starts, w('aces', 2) = second time, w('aces', end=True) = its end"""
    def w(x, nth=1, end=False):
        hit = [q for q in s['words'] if bare(q[0]) == bare(x)]
        if len(hit) < nth:
            raise SystemExit(f'Word "{x}" is not in: {s["text"]}')
        return hit[nth - 1][2 if end else 1] - s['start']
    return w


def groups(T, m):
    """caption pieces: 1 or 2 short words"""
    out = []
    for s in T['shots']:
        i = 0
        while i < len(s['words']):
            a = s['words'][i]
            j = i + 1
            if j < len(s['words']) and a[0][-1] not in '.,!?;:' and len(a[0]) + len(s['words'][j][0]) <= m.CAPTION_LETTERS:
                j += 1
            out.append([' '.join(q[0] for q in s['words'][i:j]), a[1]])
            i = j
    return out


def frame(m, T, t):
    import skia
    import engine as E
    S = T['shots']
    i = max(j for j, x in enumerate(S) if x['start'] <= t + 1e-4)
    s, d, u = m.SHOTS[i], S[i]['length'], t - S[i]['start']
    q = skia.Surface(W, H)
    c = q.getCanvas()
    c.clear(skia.ColorBLACK)
    out = m.SHOTS[i + 1].get('cut') if i + 1 < len(S) else None
    p, k = None, 0.
    if s.get('cut') == 'whip' and u < .13:
        k = 1 - u / .13
    if out == 'whip' and d - u < .13:
        k = 1 - (d - u) / .13
    if k > .05:                         # fast camera swing between two shots
        p = skia.Paint(ImageFilter=skia.ImageFilters.Blur(130 * k, 2, skia.TileMode.kClamp))
    n = c.save()
    if p:
        c.saveLayer(None, p)
    s['draw'](c, u, t, d, word_time(S[i]))
    c.restoreToCount(n)
    if s.get('cut') == 'flash' and u < .2:
        c.drawPaint(E.fill('#fff6dc', 1 - u / .2))
    if m.CAPTIONS:
        g = [x for x in groups(T, m) if x[1] - .04 <= t]
        if g:
            a = min(1., .8 + (t - g[-1][1] + .04) * 3)
            with E.at(c, W / 2, H * .715, a):
                size = 74
                f = skia.Font(E.face(*m.CAPTION_FONT), size)
                size *= min(1, 960 / max(1, f.measureText(g[-1][0])))
                E.text(c, g[-1][0], 0, 6, size, '#0c0814', m.CAPTION_FONT, 22, '#0c0814')
                E.text(c, g[-1][0], 0, 0, size, '#ffffff', m.CAPTION_FONT, 17, '#0c0814')
    return q


def sheet(p, m, T, times):
    d3 = (p / 'film3d').exists()
    if not times:
        times = [x['start'] + x['length'] * k for x in T['shots'] for k in ((.35, .85) if d3 else (.08, .5, .92))]
    if d3:
        (p / 'out').mkdir(exist_ok=True)
        node(p, 'sheet', p / 'out' / 'sheet.png', 240 if len(times) > 6 else 480, *(f'{t:.3f}' for t in times))
        return print('Wrote', p / 'out' / 'sheet.png', '| times', ' '.join(f'{t:.1f}' for t in times))
    import skia
    n = 6
    out = skia.Surface(n * 324, 576 * math.ceil(len(times) / n))
    c = out.getCanvas()
    for i, t in enumerate(times):
        c.drawImageRect(frame(m, T, t).makeImageSnapshot(), skia.Rect.MakeXYWH(i % n * 324, i // n * 576, 324, 576), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    (p / 'out').mkdir(exist_ok=True)
    out.makeImageSnapshot().save(str(p / 'out' / 'sheet.png'), skia.kPNG)
    print('Wrote', p / 'out' / 'sheet.png', '| times', ' '.join(f'{t:.1f}' for t in times))


def part(m, T, a, b, o):
    import skia
    f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
                          '-preset', 'veryfast', '-crf', '17', '-threads', '2', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
    for i in range(a, b):
        f.stdin.write(frame(m, T, i / FPS).toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    f.stdin.close()
    sys.exit(f.wait())


def render(p, m, T):
    import sound
    o = p / 'out'
    o.mkdir(exist_ok=True)
    total = round(T['length'] * FPS)
    sound.mix(p, m, T, o / 'mix.wav')
    if (p / 'film3d').exists():
        return node(p, 'render', o / 'film.mp4', o / 'mix.wav', max(1, min(int(os.environ.get('FILM_PARTS', 3)), os.cpu_count() or 2)))
    n = max(1, min(int(os.environ.get('FILM_PARTS', 4)), os.cpu_count() or 2, math.ceil(total / 60)))   # about 0.5 GB memory each
    step = math.ceil(total / n)
    jobs = [(subprocess.Popen([sys.executable, __file__, 'part', str(p), str(i * step), str(min(total, i * step + step)), str(o / f'part{i}.mp4')], stderr=subprocess.PIPE), i) for i in range(n)]
    print(f'Drawing {total} frames in {n} parts ...', flush=True)
    done = [(i, j.communicate()[1], j.returncode) for j, i in jobs]
    bad = [(i, e) for i, e, r in done if r]
    if bad:
        raise SystemExit(f"Part {bad[0][0]} failed:\n{bad[0][1].decode('utf-8', 'replace')[-1500:]}")
    (o / 'parts.txt').write_text(''.join(f"file 'part{i}.mp4'\n" for i in range(n)), 'utf-8')
    film = o / 'film.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', o / 'parts.txt', '-i', o / 'mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
       '-c:a', 'aac', '-b:a', '192k', '-t', f'{total / FPS:.4f}', '-movflags', '+faststart', film)
    for i in range(n):
        (o / f'part{i}.mp4').unlink()
    (o / 'parts.txt').unlink()
    print(sh('ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,channels', '-show_entries', 'format=duration', '-of', 'compact', film).stdout.decode())
    print('Wrote', film)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        return print(__doc__)
    cmd = sys.argv[1]
    if cmd == 'check':
        return check()
    if len(sys.argv) < 3 or cmd not in ('new', 'new3d', 'voice', 'sheet', 'render', 'part'):
        raise SystemExit(__doc__)
    p = pathlib.Path(sys.argv[2]).expanduser().resolve()
    if cmd == 'new':
        return new(p)
    if cmd == 'new3d':
        return new3d(p)
    m = load(p)
    if cmd == 'voice':
        return voice(p, m)
    T = timing(p, m)
    if cmd == 'sheet':
        return sheet(p, m, T, [float(x) for x in sys.argv[3:]])
    if cmd == 'part':
        return part(m, T, int(sys.argv[3]), int(sys.argv[4]), sys.argv[5])
    render(p, m, T)


if __name__ == '__main__':
    main()
