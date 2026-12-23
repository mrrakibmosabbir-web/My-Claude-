import base64, html, io, json, pathlib, re, subprocess, sys
from data import *
import numpy as np
P = pathlib.Path(__file__).parent
VID, AUD = sys.argv[1:3]
tc = lambda f: f'{f / FPS:.2f}'


def lock(ids):
    out = []
    for i in ids:
        g = next((g for g in GROUPS if g[0] == i), None)
        for c in (g[2] if g else [i] if i in CH else []):
            if c not in out: out.append(c)
    return out


name = {**{k: v[0] for k, v in CH.items()}, **{g[0]: g[1] for g in GROUPS}, **{k: v[0] for k, v in ENV.items()}, 'P1': PROP[1]}


def chars(s):
    ids = lock(s['refs']) if s['who'] is None else s['who']
    out = ' '.join(f'{SHORT[c][0].upper() + SHORT[c][1:]}: {CH[c][2]}.' for c in ids)
    hats = [c for c in ids if c in HAT]
    if hats: out += (' Every soldier is bareheaded indoors.' if s['env'] == 'E2' else ' Headgear worn: ' + '; '.join(f'{SHORT[c]}, {HAT[c]}' for c in hats) + '.')
    return out
def attach(s): return ', '.join(f'{r} ({name[r]})' for r in s['refs'] + [s['env']])


def img(s, d):
    p = 'The compass: worn brass, hinged round lid with one deep curved scratch, black dial, frayed brown cord. ' if 'P1' in s['refs'] else ''
    return (f"Use the attached reference images for exact character, costume, prop and location design. {d} "
            f"{chars(s)} {p}Lighting: {s['light']} {STYLE}")


def vid(s):
    return (f"{s['act']} Faces: {s['face']} Bodies: {s['body']} Camera: {s['cam']} Environment: {s['envm']} Light: {s['light']} {RULES}")


for s in S:
    s['image'], s['video'] = img(s, s['img']), vid(s)
    s['endp'] = img({**s, 'who': []} if s['n'] == 20 else s, 'Use the finished start frame of this scene as the main reference. ' + s['end_img']) if s['end_img'] else ''
    s['att'], s['len'] = attach(s), s['b'] - s['a']

# ---- checks: fail the build rather than publish a wrong plan
norm = lambda t: re.sub(r'[^\w ]', '', t).split()
assert norm(' '.join(s['vo'] for s in S)) == norm(VO), 'narration changed'
assert ' '.join(s['vo'] for s in S) == VO, 'narration punctuation'
assert S[0]['a'] == 0 and S[-1]['b'] == 39 * FPS and all(a['b'] == b['a'] for a, b in zip(S, S[1:]))
exec(re.search(r'WORDS = """.*?"""', (P.parent / 'prepare.py').read_text(), re.S)[0])
wt = [(w, float(a), float(b)) for w, a, b in (x.rsplit(' ', 2) for x in WORDS.split('|'))]
i = 0
for s in S:
    k = len(s['vo'].split()); a, b = wt[i][1], wt[i + k - 1][2]; i += k
    assert s['a'] / FPS <= a + .02 and s['b'] / FPS >= b - .02, (s['n'], a, b, s['a'] / FPS, s['b'] / FPS)
    assert s['len'] / FPS + .3 <= s['gen'], s['n']
    assert all(r in name for r in s['refs']) and s['env'] in ENV and len(s['refs']) <= 3
assert i == len(wt)
print(len(S), 'scenes; image prompt chars', max(len(s['image']) for s in S), 'video', max(len(s['video']) for s in S))

hat = lambda c: f'Headgear in the full-body views: {HAT[c]}. All head-and-shoulders portraits and head studies are bareheaded. ' if c in HAT else ''
sheet = lambda c: (f"Character reference sheet on a plain light-grey background. One single character shown five times in one row, identical in every view: full-body front, full-body three-quarter, full-body side, full-body back, and one large head-and-shoulders portrait. Below the row, three small head studies: neutral, worried, quietly moved. {CH[c][0]}: {CH[c][2]}. {hat(c)}Relaxed standing pose, arms slightly away from the body, both hands visible with five fingers. Even soft studio light. "
                   if c not in ('C4', 'C8', 'C10') else
                   f"Character reference sheet on a plain light-grey background. " + {
                    'C4': "One single character shown four times, identical in every view: seated on a wooden stool front, seated three-quarter with the bandaged right leg stretched out, lying propped on one elbow, and one large head-and-shoulders portrait. ",
                    'C8': "Two characters standing side by side, the same pair shown three times: full-body front, full-body three-quarter, full-body back, plus one large portrait of each. ",
                    'C10': "One single character shown four times, identical in every view: seated in an armchair front, seated three-quarter, one large front portrait and one side portrait. "}[c]
                   + f"{CH[c][0]}: {CH[c][2]}. {hat(c)}Both hands visible with five fingers. Even soft studio light. ") + STYLE.replace('Vertical 9:16 composition, faces in the upper two thirds, lower quarter calm and uncluttered. ', 'Wide 16:9 sheet. ')
gsheet = lambda g: (f"Use the attached character sheets {', '.join(g[2])} for exact design. Group line-up on a plain light-grey background, full bodies, same scale, correct height differences: {g[3]}. " + ' '.join(f'{SHORT[c][0].upper() + SHORT[c][1:]}: {CH[c][2]}.' for c in g[2]) + (' Headgear: ' + '; '.join(f'{SHORT[c]}, {HAT[c]}' for c in g[2] if c in HAT) + '.' if g[0] != 'G3' else '') + ' Even soft studio light. ' + STYLE.replace('Vertical 9:16 composition, faces in the upper two thirds, lower quarter calm and uncluttered. ', 'Wide 16:9 sheet. '))
envp = lambda k: ('Use the attached E1 image as the exact building and clearing. ' if k == 'E3' else '') + ENV[k][1] + ' ' + STYLE.replace('realistic adult proportions about seven heads tall, natural hands with five fingers, small expressive eyes with visible irises, restrained believable emotion, ', '').replace('faces in the upper two thirds, ', '').replace('Plain unmarked uniforms, no', 'No')

FACTS = [
 ('Supported by published accounts', ['Elisabeth and 12-year-old Fritz sheltered three Americans, one badly wounded, and four Germans on Christmas Eve 1944.', 'Weapons from both sides were set aside at the front of the house (scene 12).', 'The meal was a rooster and potatoes, and a German soldier offered wine (scene 13).', 'In the morning a stretcher was made from poles and a tablecloth, and the corporal used a map and compass to show the way (scenes 16 and 17).', 'Ralph Blank and Fritz met in Maryland in January 1996. Ralph reportedly still had the German compass (scene 19).']),
 ('Staging choices, not facts', ['Faces, hair, exact ages, the medic\'s glasses and the seating order are designs. No photo reference was used.', 'Handing over the compass during the handshake condenses the morning into one gesture.', 'The helmet on the table, the boy\'s spoon and the boot in the snow are visual storytelling.', 'Accounts differ on which American Ralph was. The plan treats him as the sergeant who receives the compass and never says so in words.']),
 ('Removed from the old film', ['The decorated tree, door wreath and red curtains. I found no source for them.', 'The wounded man walking without help.', 'Spectacles on old Ralph, so his eyes match the young sergeant.']),
]
SRC = [('ABMC', 'https://www.abmc.gov/news-events/news/christmas-eve-1944-brief-moment-peace-battlefield/'), ('Wikipedia', 'https://en.wikipedia.org/wiki/Christmas_Eve_truce_of_1944'), ('Legion Magazine', 'https://legionmagazine.com/christmas-at-war-a-cabin-in-the-hurtgen-forest/'), ('Military.com', 'https://www.military.com/battle-of-the-bulge-christmas-dinner-american-german-soldiers'), ('DVIDS', 'https://www.dvidshub.net/news/436015/o-silent-night')]
STEPS = [
 ('Make the references first', 'Create E1, E2, E4 and P1, then C1 to C10. Build G1, G2 and G3 from the finished sheets, and E3 from E1. Regenerate a sheet until it is right: every later error starts here.'),
 ('Make each start frame', 'Attach only the references listed on the scene, paste the image prompt, choose 9:16. Reject a frame with the wrong number of people, a wrong costume or damaged hands before you animate it.'),
 ('Animate with Frames', 'Choose Video, then Frames, add the start frame and paste the video prompt. Scenes 9, 12 and 20 also have an end frame. Generate at the clip length shown, 9:16.'),
 ('Trim to the frame count', 'Set the editing timeline to 1080 x 1920, 30 fps. Put the original voiceover at 0:00.00 and do not stretch it. Skip the first few frames of each clip if the motion starts late, then cut to the exact length. If a clip arrives at 24 fps, let the editor conform it to 30.'),
 ('Fix late action', 'If the key movement comes after the trim point, speed the clip up to 1.25x at most, or regenerate. Do not freeze a frame to fill time.'),
 ('Sound', 'Mute the generated clip audio. Voice peaks near -3 dB, music 16 to 20 dB below it, effects placed at the times listed. Silent Night is a public-domain melody; use your own recording or the music track already in this project.'),
 ('Captions', 'White heavy sans, thin dark outline, 2 to 4 words, no bounce. Centre them near y = 1330 px. Keep the bottom 380 px and the right 130 px free for the Shorts buttons. For scene 1 add one hook line at the top until 0:02: "7 enemies. 1 cabin."'),
]
QC = [
 ('Narration', f'All {len(wt)} words present, in order, unchanged. Checked by script against the word times of your voice file.'),
 ('Synchronisation', 'Each scene contains its whole phrase. 20 scenes run without a gap from 0.00 to 39.00 s; your voice ends at 38.03 s.'),
 ('Head count', 'Fixed in the prompts: 3 Americans, 4 Germans, 8 people at dinner, 9 people at dawn.'),
 ('Continuity', 'Americans stay on the left and Germans on the right. The wounded man never stands. The compass passes from scene 16 to 19 and 20.'),
 ('Lip sync', 'Nobody speaks on screen. Spoken lines play on listeners, gestures and closed-mouth close-ups, so a male narrator never fights a female mouth.'),
 ('Flashes', 'Every white flash is gone. Dissolves are used only for time jumps and the entry to dinner.'),
 ('Improved during review', 'Scene 2 first showed all four soldiers and spoiled the reveal, so it is now one boot. Scene 11 first had her push a rifle down, which no account describes, so she lowers her palm. Prompts no longer describe anyone who is out of frame, and headgear is set per scene: worn outdoors, off indoors. The medical line became two scenes, because one shot could not show both the choice and the care.'),
 ('Hardest shots', 'Scenes 13 and 17 have the most people. Plan several attempts. If counting fails in 13, generate the table with the two sides separately and combine them in the image editor.'),
]

# ---- pictures from the old film and the voice waveform
def still(t):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(t), '-i', VID, '-frames:v', '1', '-vf', 'scale=200:-1', '-q:v', '5', '-f', 'mjpeg', '-'], capture_output=True, check=True).stdout
    return 'data:image/jpeg;base64,' + base64.b64encode(b).decode()


x = np.abs(np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', AUD, '-f', 's16le', '-ac', '1', '-ar', '8000', '-'], capture_output=True, check=True).stdout, '<i2').astype(float))
n = 260; x = np.pad(x, (0, max(0, 39 * 8000 - len(x))))[:39 * 8000]
wave = [round(float(v), 2) for v in (lambda q: q / q.max())(np.array([np.sqrt((c ** 2).mean()) for c in np.array_split(x, n)]))]

e = html.escape
box = lambda label, t, i: f'<div class=p><div class=ph><h4>{label}</h4><button data-c="{i}">Copy</button></div><pre id="{i}">{e(t)}</pre></div>'
aud = ''.join(f'<li><img src="{still(t)}" alt="Old film at {t} seconds" width=100 height=178><div><b>{e(h)}</b><small>{a}</small><p>{e(d)}</p></div></li>' for a, t, h, d in AUDIT)
cast = ''.join(f'<details class=c><summary><span class=sw>{"".join(f"<i style=background:{x}></i>" for x in v[4])}</span><b>{k} {e(v[0])}</b><span class=n>{e(v[3])}</span></summary><p>{e(v[2][0].upper() + v[2][1:])}.</p>{box("Reference sheet prompt", sheet(k), "s" + k)}</details>' for k, v in CH.items())
grp = ''.join(f'<details class=c><summary><b>{g[0]} {g[1]}</b><span class=n>Made from {", ".join(g[2])}. Lets one attachment carry several people.</span></summary>{box("Group sheet prompt", gsheet(g), "s" + g[0])}</details>' for g in GROUPS)
env = ''.join(f'<details class=c><summary><b>{k} {e(v[0])}</b></summary>{box("Location prompt", envp(k), "s" + k)}</details>' for k, v in ENV.items()) + f'<details class=c><summary><b>P1 The compass</b><span class=n>The object that links 1944 to 1996.</span></summary>{box("Prop prompt", PROP[2] + " " + STYLE.split("Vertical")[0].replace("realistic adult proportions about seven heads tall, natural hands with five fingers, small expressive eyes with visible irises, restrained believable emotion, ", ""), "sP1")}</details>'
rows = lambda s: ''.join(f'<div><dt>{a}</dt><dd>{e(b)}</dd></div>' for a, b in (('Purpose', s['purpose']), ('Replaces', s['fix']), ('Character movement', s['act']), ('Facial expression', s['face']), ('Body movement', s['body']), ('Camera', s['cam']), ('Environment', s['envm']), ('Light and mood', s['light']), ('Sound', s['sfx']), ('Transition out', s['trans'])))
scn = ''.join(f'''<article id="scene-{s['n']}"><header><span class=no>{s['n']}</span><div><h3>{e(s['title'])}</h3><p class=vo>{e(s['vo'])}</p></div>
<p class=t><b>{s['len'] / FPS:.2f} s</b><span>{s['len']} frames</span><span>{tc(s['a'])} to {tc(s['b'])}</span><span>Generate {s['gen']} s</span></p></header>
<p class=at><b>Attach</b> {e(s['att'])}{'. For the end frame, also attach the finished start frame.' if s['endp'] else ''}</p>
{box("Image prompt" + (" (start frame)" if s['endp'] else ""), s['image'], f"i{s['n']}")}{box("End frame image prompt", s['endp'], f"e{s['n']}") if s['endp'] else ""}{box("Frame-to-Video prompt", s['video'], f"v{s['n']}")}
<details class=d><summary>Direction notes and sound</summary><dl>{rows(s)}</dl></details></article>''' for s in S)
tl = json.dumps([dict(n=s['n'], a=s['a'], b=s['b'], t=s['title'], v=s['vo']) for s in S])
page = (P / 'template.html').read_text()
for k, v in dict(AUDIT=aud, CAST=cast + grp, ENV=env, SCENES=scn, TL=tl, WAVE=json.dumps(wave),
                 FACTS=''.join(f'<div><h3>{e(a)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in b)}</ul></div>' for a, b in FACTS),
                 SRC=', '.join(f'<a href="{u}">{a}</a>' for a, u in SRC),
                 STEPS=''.join(f'<li><b>{e(a)}</b><p>{e(b)}</p></li>' for a, b in STEPS), QC=''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in QC)).items():
    page = page.replace(f'%%{k}%%', v)
assert '%%' not in page
(P / 'index.html').write_text(page)

md = ['# Christmas Eve 1944: Google Flow production package\n\nVOXNIX Clips | 9:16 | 1080 x 1920 | 30 fps | 39.00 s | 20 scenes\n\n## Reference sheets\n']
for k in CH: md.append(f'### {k} {CH[k][0]}\n\n```\n{sheet(k)}\n```\n')
for g in GROUPS: md.append(f'### {g[0]} {g[1]}\n\n```\n{gsheet(g)}\n```\n')
for k in ENV: md.append(f'### {k} {ENV[k][0]}\n\n```\n{envp(k)}\n```\n')
md.append(f'### P1 The compass\n\n```\n{PROP[2]}\n```\n\n## Scenes\n')
for s in S:
    md.append(f"### Scene {s['n']}: {s['title']}\n\n- Time: {tc(s['a'])} to {tc(s['b'])} s ({s['len']} frames), generate {s['gen']} s\n- Voiceover: {s['vo']}\n- Attach: {s['att']}\n\n**Image prompt**\n\n```\n{s['image']}\n```\n" + (f"\n**End frame image prompt**\n\n```\n{s['endp']}\n```\n" if s['endp'] else '') + f"\n**Frame-to-Video prompt**\n\n```\n{s['video']}\n```\n\n- Character movement: {s['act']}\n- Facial expression: {s['face']}\n- Body movement: {s['body']}\n- Camera: {s['cam']}\n- Environment: {s['envm']}\n- Light: {s['light']}\n- Sound: {s['sfx']}\n- Transition: {s['trans']}\n")
md.append('## Assembly\n\n' + '\n'.join(f'{i}. **{a}.** {b}' for i, (a, b) in enumerate(STEPS, 1)) + '\n')
(P / 'flow-prompts.md').write_text('\n'.join(md))
