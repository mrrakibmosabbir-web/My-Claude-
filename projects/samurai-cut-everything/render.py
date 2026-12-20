#!/usr/bin/env python3
"""Motion-comic render: scene keyframes + camera moves + crossfades + voice + word subtitles.
Run from the project folder: python3 render.py
"""
import json, os, subprocess

TEMPO = 1.25          # voiceover speed-up
XF = 0.35             # crossfade seconds
FPS = 30
HOLD = 1.2            # loop hold after last word
SKILL = os.path.expanduser("~/.claude/skills/animated-story-shorts/scripts")
if not os.path.isdir(SKILL):
    SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.claude/skills/animated-story-shorts/scripts")

# (image, cut time in raw voice seconds, camera move)
SHOTS = [
    ("keyframes/scene1.png",        0.00,  "push"),    # leaf falls, samurai draws
    ("keyframes/character-ref.png", 5.12,  "pull"),    # leaf in two halves, jaw drops
    ("keyframes/scene2.png",        9.92,  "craneup"), # sword worshipped, bamboo waits
    ("keyframes/scene3.png",        16.40, "push"),    # borrow, swing, stuck
    ("keyframes/scene4.png",        24.16, "panright"),# stuck again, smug bamboo
    ("keyframes/scene5.png",        33.28, "push"),    # rusty blade, clean cut
    ("keyframes/scene6.png",        43.68, "pandown"), # edge alignment explainer
    ("keyframes/scene7.png",        55.20, "craneup"), # years of practice
    ("keyframes/scene8.png",        65.20, "pull"),    # payoff, loop
]
VOICE_END = 73.52

MOVES = {
    "push":     ("1+0.18*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    "pull":     ("1.18-0.18*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
    "craneup":  ("1.15", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*(1-on/{n})"),
    "pandown":  ("1.15", "iw/2-(iw/zoom/2)", "(ih-ih/zoom)*on/{n}"),
    "panright": ("1.12+0.06*on/{n}", "(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"),
}

def run(cmd):
    print("+", " ".join(cmd)[:200]); subprocess.run(cmd, check=True)

def main():
    os.makedirs("build", exist_ok=True)
    cuts = [s[1] / TEMPO for s in SHOTS] + [VOICE_END / TEMPO + HOLD]
    durs = [cuts[i + 1] - cuts[i] for i in range(len(SHOTS))]
    clips = []
    for i, ((img, _, mv), d) in enumerate(zip(SHOTS, durs)):
        length = d + (XF if i < len(SHOTS) - 1 else 0)
        n = int(round(length * FPS))
        z, x, y = (e.format(n=n) for e in MOVES[mv])
        out = f"build/shot{i+1}.mp4"
        vf = (f"scale=1440:2560:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=720x1280:fps={FPS},"
              f"format=yuv420p")
        run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img, "-vf", vf, "-frames:v", str(n),
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", out])
        clips.append(out)

    # crossfade chain
    inputs, chain, last, off = [], [], "[0:v]", 0.0
    for c in clips:
        inputs += ["-i", c]
    for i in range(1, len(clips)):
        off += durs[i - 1]
        tag = f"[v{i}]"
        chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{tag}")
        last = tag
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(chain), "-map", last,
         "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "build/video.mp4"])

    # voice speed-up and subtitles
    run(["ffmpeg", "-v", "error", "-y", "-i", "audio/voice-raw.mp3", "-af", f"atempo={TEMPO}", "build/voice.wav"])
    run(["python3", "-I", os.path.join(SKILL, "make_subtitles.py"), "audio/words.json", "build/subtitles.ass"])

    total = sum(durs)
    run(["ffmpeg", "-v", "error", "-y", "-i", "build/video.mp4", "-i", "build/voice.wav",
         "-filter_complex", "[0:v]ass=build/subtitles.ass[v];[1:a]apad,loudnorm=I=-16:TP=-1.5,aresample=44100[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
         "samurai-who-can-cut-everything.mp4"])
    print(f"Done: samurai-who-can-cut-everything.mp4 ({total:.1f}s)")

if __name__ == "__main__":
    main()
