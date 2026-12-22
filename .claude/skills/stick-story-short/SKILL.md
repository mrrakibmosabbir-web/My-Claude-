---
name: stick-story-short
description: Makes narrated 9:16 stick-figure story shorts (YouTube Shorts, Reels, TikTok) entirely from code - big round white heads, thick outlines, glossy hats, a moving 3D camera through painted sets (western street, saloon, inside an eye), depth blur, speed lines and golden aura, word-by-word captions, free neural voice, built-in music and sound effects. Use this skill whenever the user asks for a stick figure video, cartoon story short, "Imagine you're..." psychology or fact short, wild west cartoon, faceless animated Short/Reel, or wants a new video in the style of the sample, even if they never say "skill" or only give a topic or a script.
---

# Stick-story shorts

One Python command makes the whole film: voice, word timing, pictures, captions, music, effects, MP4 (1080x1920, 30 fps).
No image AI, no paid account. Internet is needed only for the voice.

`film.py` = `<this skill folder>/scripts/film.py`. Quote paths with spaces. On Windows run `python`, on Mac/Linux `python3`.

## Workflow

1. **Check:** `python film.py check`. If something is missing, show the user the install line it prints and ask before installing.
2. **Ask only what is missing:** topic, language, length (default 30 s). Then write the script and show it to the user in the chat
   before drawing: changing a sentence is quick now and slow after the shots are built.
3. **Project:** `python film.py new "<project folder>"` makes `story.py`, a complete working film. Read it once: it is the best
   example of every drawing function.
4. **Write `story.py`:** new sentences, new cast, new shots. Read `references/engine.md` for the functions.
5. **Voice:** `python film.py voice "<project>"`. Shot lengths come from the voice. Run it again after every change of the words.
6. **Look:** `python film.py sheet "<project>"`, then open `out/sheet.png` and really look at it. Fix, look again. For one moment: `sheet "<project>" 4.2 9.6`.
7. **Render:** `python film.py render "<project>"` -> `out/film.mp4`. 30 seconds of film take about 5-10 minutes, so run it in the background if you can.
   On a PC with little memory set the environment variable `FILM_PARTS` to 2.
8. **Check the film** (frames from the MP4, length, sound) and give it to the user with a title and a short description.

## The story formula (30 s is about 85-95 words, 10-13 shots)

| Part | Time | What it does | In the sample |
|---|---|---|---|
| Hook | 0-4 s | the best/strangest person + "had one rule" | "The richest gambler in the West had one rule. Never watch the cards." |
| You | 4-8 s | "Imagine you're..." puts the viewer in the scene | the saloon at midnight |
| Mystery person | | a calm rival with a nickname | Quiet Mabel |
| Clash | 8-16 s | you do everything right and still lose | four aces, "I fold" |
| Question | 1 s | one word, biggest camera move | "How?" |
| Reason | 16-25 s | the true fact, shown as a picture | pupils open wide when you want something |
| Punch line | last 3 s | the rule comes back with a new meaning | "lets your eyes read them to her" |

- Short spoken sentences. One idea per shot, 1.5-3 s each. The picture shows exactly what the voice is saying.
- The fact must be true. Look it up, tell the user the source, and do not present a debated finding as certain.
- Longer film: add an everyday example ("it's like catching a falling phone") and a second twist before the punch line.

## Making it look right

- **The camera never rests.** Every shot has a `path()` with a push, pull, swoop or turn. End one shot where the next begins
  (`rich` -> `never`, `night` -> `quiet` in the sample) and they read as a single move; use `cut='whip'` or `cut='flash'` for a jump.
- **Mix the sizes:** wide, face, extreme close-up of one object, macro. Two shots of the same size in a row look flat.
- **Faces tell the story.** Calm rival: `sly` eyes and a flat mouth. You: `wide` eyes, `sweat`, `grit`, `open`, hat flying up (`hatup`).
- **Three layers in depth:** something near the lens, the actor, the set. The blur separates them (`focus` = distance of the actor in metres).
- **Hit the word.** Every reveal starts at `w('word')`, and its sound effect is placed on the same word.
- Keep faces, hands and important objects above the captions (they sit at 71% of the height).
- Change the place, colours, hats and cast for every new story. Design new props with `form()` rather than reusing the sample's.

## Rules

- Make an original story, characters and shot order. A reference video is for rhythm and look only; do not copy its script, characters or
  shots, and never use its audio.
- No real, recognisable people and no company logos without permission.
- Keep violence cartoonish and harmless.
- Voice: neural voices from Microsoft Edge's online read-aloud service. It is an unofficial free route, so for a paid or commercial
  project tell the user to check the terms or to record their own voice.

## Voice and language

- `VOICE` and `RATE` are at the top of `story.py`; the list is `edge-tts --list-voices`. Any language works; for scripts such as
  Bengali, Hindi or Arabic set `CAPTION_FONT = ('<full path of a bold font file>',)` because the default font has no such letters.
- Own recording: save it as `own_voice.wav` (or .mp3 / .m4a) in the project and run `voice`. Read exactly the words in `story.py`.
  With the package `faster-whisper` the word times are exact, without it they are estimated.

## When something goes wrong

| Message or problem | Fix |
|---|---|
| The voice service did not answer | wait a minute, try again, or choose another voice |
| The narration in story.py changed | run `voice` again |
| Word "x" is not in ... | `w('x')` must be a word of that shot's own sentence |
| Captions show empty boxes | set `CAPTION_FONT` to a font file for that language |
| Actor is missing | it is behind the camera (its z must be larger than the camera's z) or outside the picture |
| Render stops, memory error | `FILM_PARTS=2` |
