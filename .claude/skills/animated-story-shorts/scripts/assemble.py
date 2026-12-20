#!/usr/bin/env python3
"""Assemble scene clips + voiceover + music + subtitles into a 9:16 short.
Usage:
  assemble.py --clips scene1.mp4 scene2.mp4 ... --voice voice.mp3 \
      --music music.mp3 --subs subtitles.ass --out final.mp4
Music and subs are optional. Requires ffmpeg on PATH.
"""
import argparse, subprocess, sys, tempfile, os

def run(cmd):
    print("+", " ".join(cmd)); subprocess.run(cmd, check=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--clips", nargs="+", required=True)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--music")
    ap.add_argument("--subs")
    ap.add_argument("--out", default="final.mp4")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as td:
        lst = os.path.join(td, "list.txt")
        with open(lst, "w") as f:
            for c in a.clips:
                f.write(f"file '{os.path.abspath(c)}'\n")
        joined = os.path.join(td, "joined.mp4")
        # Normalize every clip to 720x1280/30fps and concat
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
             "-vf", "scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30",
             "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", joined])
        inputs = ["-i", joined, "-i", a.voice]
        if a.music:
            inputs += ["-i", a.music]
            audio = "[1:a]volume=1.0[v];[2:a]volume=0.18,aloop=loop=-1:size=2e9[m];[v][m]amix=inputs=2:duration=first[a]"
        else:
            audio = "[1:a]anull[a]"
        vf = f"ass={a.subs}" if a.subs else "null"
        run(["ffmpeg", "-y", *inputs, "-filter_complex", f"[0:v]{vf}[vout];{audio}",
             "-map", "[vout]", "-map", "[a]", "-c:v", "libx264", "-c:a", "aac",
             "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", a.out])
    print("Done:", a.out)

if __name__ == "__main__":
    main()
