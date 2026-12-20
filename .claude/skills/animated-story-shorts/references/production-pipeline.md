# Production Pipeline

## 0. Analyze a reference video (if given)
- ffprobe for duration/size/fps. Extract a contact sheet: ffmpeg -i ref.mp4 -vf "fps=1/2,scale=288:512,tile=5x4:padding=4:margin=4" sheet%01d.jpg
- Transcribe audio (Whisper or similar) with timestamps; note hook, beats, words/minute, sentence length.
- Note: characters, background style, camera moves, subtitle style, where curiosity opens/closes.
- Scripts/analyze_reference.py prints duration, visual-change rate, brightness/saturation.

## 1. Brief and facts
Topic/title, target length (default 55s), voiceover language (default English), central object, two opposing characters, payoff line. Verify facts; keep only supportable numbers.

## 2. Script and beat sheet
Write the script to the formula, then a beat sheet with a visual for every 1-2 seconds. Save both in the project folder. Show the user the script/hook before generating clips.

## 3. Character keyframe
Generate ONE keyframe with both characters and the world (prompts.md). Show the user; get approval. This image is the reference for every scene.

## 4. Scene keyframes and clips
One keyframe per clip (usually 6-8 clips of 5-8s). Animate each with image-to-video using the prompt template. Batch generation; respect the user's generation quota; fix single scenes, never restart everything.

## 5. Voiceover and music
TTS or recorded narration, energetic storyteller pace, minimal pauses. Light playful music under the voice, voice always on top. Get word timestamps (Whisper) for subtitles.

## 6. Assemble
Use scripts/make_subtitles.py to turn word timestamps into an ASS subtitle file, then scripts/assemble.py to concat clips, mix audio, burn subtitles, loudness-normalize, and export 720x1280 30fps.

## 7. QA
Extract a frame sheet every 2 seconds. Check: hook gag in first 4s, character consistency, bright diorama look, subtitle legibility and placement, payoff callback, no repeated composition, duration/fps correct. Report caveats honestly.

## 8. Deliver
Attach the playable video, state duration/specs, ask for verdict on hook, pacing, payoff. Offer a posting pack (cover, titles, caption, hashtags, pinned comment) after approval.

## Fallback if no video generator is available
Motion-comic version: generate scene keyframes as images, animate with ffmpeg zoompan/camera moves and parallax, add voiceover, music, word subtitles, and sound gags. Tell the user clearly that this is the fallback and how it differs.

## API keys
Read keys from environment variables only (for example VIDEO_API_KEY). Never hardcode keys in the skill, scripts, or project files.
