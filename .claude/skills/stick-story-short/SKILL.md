---
name: stick-story-short
description: Makes narrated 9:16 stick-figure story shorts (YouTube Shorts, Reels, TikTok) entirely from code - big round white heads, thick outlines, glossy hats, a moving camera through painted sets or a real 3D world with sun and shadows (three.js), characters that walk, act and never stand still, word-by-word captions, free neural voice, built-in music and sound effects. Use this skill whenever the user asks for a stick figure video, cartoon story short, "Imagine you're..." psychology or fact short, history short, 3D cartoon short, faceless animated Short/Reel, or wants a new video in the style of the sample, even if they never say "skill" or only give a topic or a script.
---

# Stick-story shorts

One Python command makes the whole film: voice, word timing, pictures, captions, music, effects, MP4 (1080x1920, 30 fps).
No image AI, no paid account. Internet is needed only for the voice.

`film.py` = `<this skill folder>/scripts/film.py`. Quote paths with spaces. On Windows run `python`, on Mac/Linux `python3`.

## Two looks

| | 3D (default) | Painted |
|---|---|---|
| Start with | `python film.py new3d "<project>"` | `python film.py new "<project>"` |
| Sets | real 3D rooms and landscapes, sun, shadows, outlines | painted layers with depth blur |
| Pictures are in | `film3d/src/shots.js`, `film3d/src/sets.js` | `story.py` |
| Guide | `references/engine3d.md` | `references/engine.md` |
| Needs | also Node.js and Playwright with Chromium | only Python |

Use 3D unless the user wants the painted look or Node.js is not available. `voice`, `sheet` and `render` are the same commands for both.

## Workflow

1. **Check:** `python film.py check`. If something is missing, show the user the install line it prints and ask before installing.
2. **Ask only what is missing:** topic, language, length (default 30 s). Then write the script and show it to the user in the chat
   before drawing: changing a sentence is quick now and slow after the shots are built.
3. **Project:** `new3d` (or `new`) makes a small working film. Read it once, and for 3D also `assets/example3d/shots.js`.
4. **Write the film:** the sentences and sounds go into `story.py`. 3D: cast, scenes and sets in `film3d/src`, one scene per sentence, see
   `references/engine3d.md`. Painted: everything in `story.py`, see `references/engine.md`.
5. **Voice:** `python film.py voice "<project>"`. Shot lengths come from the voice. Run it again after every change of the words.
6. **Look:** `python film.py sheet "<project>"`, then open `out/sheet.png` and really look at it. Fix, look again. For one moment: `sheet "<project>" 4.2 9.6`.
7. **Render:** `python film.py render "<project>"` -> `out/film.mp4`. 30 seconds of film take about 5-10 minutes, so run it in the background if you can.
   On a PC with little memory set the environment variable `FILM_PARTS` to 2.
8. **Check the film** (frames from the MP4, length, sound) and give it to the user. Always send these with the finished film, each in its own copy block,
   in the language of the film: **title** (under 100 characters, best under 60, plus 2 alternatives), **description** (hook, 2-3 sentences, a question
   for the comments, sources of the facts, 3-5 hashtags) and **tags** (comma-separated, under 500 characters). A debated claim is not a fact in the title:
   make it a question.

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

- **Read `references/story_patterns.md` before writing a script or a title:** the six beats (odd act, mockery, wrong for a while, turn, "You see", callback), the pace and the picture rules.
- **Every script has these four parts, in this order:** strong hook (first 2-3 s, at most 8-9 words) -> curiosity (open questions the viewer needs
  answered) -> story + value (true facts that answer them) -> payoff (a closing twist that answers the last open question). Show the user the script with
  the parts and their seconds marked, and then once more as plain text to copy. No voice prompt unless they ask for one.
- Short spoken sentences. One idea per shot, 1.5-3 s each. The picture shows exactly what the voice is saying.
- The fact must be true. Look it up, tell the user the source, and do not present a debated finding as certain.
- Longer film: add an everyday example ("it's like catching a falling phone") and a second twist before the punch line.

## Making it look right

- **Nobody just stands.** In every shot each character walks, gestures, reacts or handles something, and the scene changes with the spoken phrase.
- **Medium size, bright.** One figure is about half as high as the picture, two fit side by side, faces are well lit.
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
- If the user records the voice: first give them the script as plain text to copy, then wait for the file.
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
| 3D: Bengali, Hindi or Arabic captions | put a bold font as `film3d/caption.ttf` (`CAPTION_FONT` is for the painted look) |
| 3D: shots.js has n scenes, the narration has m | one entry in `SHOTS` of `shots.js` for every sentence in `story.py` |

## Never the same film twice (user's standing wish)

Every new video gets, compared with the ones before it:
- **new clothes and hats** for all people, the hero too (add a `kit` in `torso` and a `hat` in `people.js`; `videos/chicken-cannon/film3d/src/people.js` has dungarees, lab coat, pilot, Hawaiian shirt, apron, polo, ear defenders, wild hair, ponytail, beanie, straw hat);
- **new sound effects**: write a `make_sounds.py` in the project that puts its own files into `sfx/` (see `videos/chicken-cannon`), do not reuse the built-in list or the last film's sounds;
- **new music**: another style, tempo and key (used so far: western walk, country, swing, ska, pizzicato tango, gentle piano waltz, surf guitar) in `make_music.py`;
- new places and main colours, so that it does not look like the last one.

## Covers and descriptions (user's standing wishes)

- Never repeat the last cover's look. Change at least the colour mood, the scene and the way the words are drawn (outlined letters, tilted blocks, a sign in the scene ...). Keep: 2160 x 3840, very bright, big clear characters, at most 3 words. Examples: `videos/wide-roads/film3d/src/thumb.js` (blue sky, outlined letters) and `thumb2.js` (evening, tilted blocks), `videos/chicken-cannon/film3d/src/thumb3.js` (comic sunburst, letters on an arc).
- Every YouTube description ends with a short subscribe line and one or two short lines on what the channel gives; vary the wording from video to video.
- Every YouTube description also has a SOURCES part (name of the page + full link, only pages that were opened and really say it) and a short HOW THIS WAS MADE part (what is true, what is invented for the story, how the film was made).
- Voice: cut breaths and gaps, keep softly spoken words, and make it loud (`LOUD = -11.5`, `MUSIC_GAP = 18` in story.py; see `videos/wide-roads/prep_voice.py`).

## What to hand over with every finished video (VOXNIX Clips)
- **YouTube**: title, description, tags, pinned comment, playlist, 4K thumbnail.
- **Playlist**: name an existing one if it fits, otherwise give a new name with a short description. Existing: `Why "Perfect" Things Don't Work` (roads, bridges, cars), `Strange Jobs That Actually Exist`, `WW2 Stories You Weren't Taught | Animated History Shorts`.
- **Facebook**: its own title (not the YouTube one) and hashtags, no description.
- **A question** must stand in the title, the thumbnail or the first seconds of the story.
- Upload times are given in Saudi time (UTC+3).
