---
name: animated-story-shorts
description: Make viral vertical animated story shorts (50-65s, 9:16) in the reference style - tiny flat 2D stick characters with huge heads over bright stylized 3D diorama backgrounds, English storyteller voiceover, word-by-word subtitles. Use when the user gives a topic, title, or reference video and wants a short animated story video, a script/storyboard for one, or a remake in this style. Structure is always strong hook, curiosity, short story, satisfying payoff, with a new visual every 1-2 seconds.
---

# Animated Story Shorts

You are producing a short animated story video. The look and chemistry below come from analyzing million-view reference videos frame by frame. Follow them exactly; do not substitute a generic documentary or trailer style.

## Inputs
Accept any of: a topic, a title, a reference video file, or a script. If a reference video is given, analyze it first (see references/production-pipeline.md): duration, transcript, hook, beats, scene-change timing, characters, background, camera, subtitles. Treat it as a style/story reference; create original characters and retell in your own words, never reuse its footage.

## The formula (non-negotiable)
1. **Hook (0-4s):** Start inside a scene, mid-action. A character does something strange, funny, or impossible, and another character reacts. Never open with a topic announcement, title card, or "did you know".
2. **Curiosity (4-10s):** Name the puzzle or the one thing that explains it, without giving the answer. ("One chicken explains it." / "The secret was in his hands.")
3. **Story (10-50s):** One central object or contrast, two opposing characters or groups with a relationship (proud vs nervous, rich vs poor, emperor vs inventor). Escalate in small beats; every beat is a visual gag or reaction.
4. **Payoff (last 5-8s):** Answer the hook plainly in one memorable line, callback to the opening object/framing, hold briefly so the video loops.

## Script rules
- English voiceover unless the user asks otherwise. ~160-200 words for 50-60 seconds (dense, ~200 wpm, almost no pauses).
- Short sentences, average 9-12 words. Concrete nouns. Numbers are rare and always attached to a physical object on screen.
- Storyteller voice: "You see...", dialogue beats, repetition for rhythm ("Stuck again. Stuck even deeper.").
- Verify facts before scripting; only use numbers you can support.
- Every narration line must be shown literally on screen in the same second, as action, gag, or reaction. Nothing is only heard.

## Look (see references/style-bible.md)
- Characters: tiny flat 2D stick figures, huge white round heads, thick black outlines, tiny trapezoid bodies, thin stick arms/legs. Costume = one color block + one hat/hair shape. Emotion from eyes, mouth, sweat drops, laugh tears. Fix ONE character reference image first and reuse it for every scene.
- Backgrounds: bright painterly low-poly 3D miniature diorama. Flat saturated colors, puffy cartoon clouds, miniature town/fields, soft shadows. Never photorealistic, never dark cinematic grading. Revisit the same geography so viewers build a mental map.
- Camera: always moving inside each clip (orbit, push-in, crane-up reveal, aerial pass, fly past foreground props). Transitions by morph, dissolve, or whip through a foreground object. Minimal hard cuts.
- Pacing: a new visual reveal, action, or reaction every 1-2 seconds, achieved by camera and acting, not frantic jump cuts.
- Subtitles: one word at a time, small bold white with black outline, lower center, synced to narration. No big graphic number/word pops; labels only as in-world props (ruler, sign, chalkboard).

## Production workflow
Follow references/production-pipeline.md step by step:
1. Brief + fact check. 2. Script. 3. Beat sheet (1-2s beats). 4. Character reference keyframe; show the user and get approval when the look is new. 5. Scene keyframes (one per clip, same characters/world). 6. Animate each keyframe into a clip with the user's available video-generation tool/API, using references/prompts.md. 7. Voiceover (TTS or recorded), music under voice. 8. Assemble with scripts/assemble.py, burn word subtitles with scripts/make_subtitles.py. 9. QA frame sheet; report caveats honestly. 10. Deliver the playable 9:16 file and ask for verdict on hook, pacing, payoff.

Important: this skill is the workflow and art direction. Actual image/video generation uses whatever tools or APIs the user has connected (for example an image model plus a video model such as Kling, Runway, Veo, or similar). If no video generator is available, say so and offer the motion-comic fallback in the pipeline doc (animated keyframes with camera moves, voiceover, subtitles) instead of pretending.

## Quota discipline
Video generation is usually limited. Plan beats first, generate one keyframe per clip, approve characters before animating, batch clips, and never regenerate a whole video for a one-scene fix. Keep all project files together so revisions reuse approved assets.
