#!/usr/bin/env python3
"""Turn word timestamps into one-word-at-a-time ASS subtitles.
Input JSON: [{"word": "Japan", "start": 0.0, "end": 0.3}, ...]
Usage: make_subtitles.py words.json subtitles.ass
"""
import json, sys

def ts(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def main():
    words = json.load(open(sys.argv[1], encoding="utf-8"))
    out = ["""[Script Info]
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Outline, Shadow, Alignment, MarginL, MarginR, MarginV
Style: Word, Arial, 44, &H00FFFFFF, &H00000000, &H64000000, -1, 3, 1, 2, 40, 40, 150

[Events]
Format: Layer, Start, End, Style, Text"""]
    for w in words:
        text = str(w["word"]).strip()
        if text:
            out.append(f"Dialogue: 0,{ts(w['start'])},{ts(w['end'])},Word,{text}")
    open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"Wrote {len(words)} words to {sys.argv[2]}")

if __name__ == "__main__":
    main()
