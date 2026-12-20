#!/usr/bin/env python3
"""Quick reference-video analysis: duration, visual-change rate, color.
Usage: analyze_reference.py reference.mp4
Requires ffmpeg and numpy.
"""
import subprocess, sys
import numpy as np

path = sys.argv[1]
W, H, FPS = 72, 128, 5
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={FPS},scale={W}:{H}",
                      "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
data = p.stdout.read(); p.wait()
frames = np.frombuffer(data, dtype=np.uint8)
n = len(frames) // (W * H)
frames = frames[:n * W * H].reshape(n, W * H).astype(np.float32)
diffs = np.abs(np.diff(frames, axis=0)).mean(axis=1)
big = [t / FPS for t in np.where(diffs > 18)[0]]
merged = []
for t in big:
    if not merged or t - merged[-1] > 0.6:
        merged.append(round(float(t), 1))
print(f"Duration: {n/FPS:.1f}s")
print(f"Big visual changes: {len(merged)} (every ~{n/FPS/max(len(merged),1):.1f}s)")
print("Change times:", merged)
