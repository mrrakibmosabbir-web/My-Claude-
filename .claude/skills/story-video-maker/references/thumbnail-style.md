# Thumbnails, titles and descriptions (the channel's own style)

After every video, make **3 YouTube thumbnails** for the user to choose from, plus titles, a description and tags.

## Thumbnail look
- 4K: 3840x2160, bright and colourful (the still is brightened and made more saturated), warm dark edges.
- One strong moment of the story fills the frame: the main person large, on the left or centre, crying, shocked or holding the key thing.
- Top: a short **yellow title with a thick black edge** (2-5 words, the hook: "মা আর নাই!", "রাত ৩টায় চুলায়!").
- Right side: **2 short white lines with a black edge** (the story in a few words: "ঈদের শাড়ি হাতে / ফিরল ছেলে").
- Under them: a red badge **পুরা গল্প**.
- No speech bubbles in the still. Heads must stay clear of the title.

## How
1. Pick 3 rows (the hook, the saddest moment, the turning point). Copy the project to a scratch folder and at the end of its story.js
   remove `bubble` and `fx` of those rows and set `cam: { on: '<who>', z: 1 }` (and `camWide`).
2. `node tools/render.mjs <copy> still --shape wide --scale 3 --row a,b,c` gives 5760x3240 stills.
3. Write a jobs.json (see the top of `tools/thumbs.cjs`): `crop: [x, y, w]` in still pixels puts the person on the left
   ~third with the head at 30-45 % of the height. Then `node tools/thumbs.cjs jobs.json` (needs playwright).
4. Look at all 3 and fix crops that cut a head or put the title on a face.

## Title format
Like the channel's competitors: a spoken line or saying in the story's dialect, then ` / `, then the emotional hook.
Example: `মা মরলে বাপ হয় তালই / যেই আব্বা আমারে কাঁধে নিয়া ঘুরত` . Give 3 options.

## Also give
- A description (story summary in 3-5 lines, a line asking to like, comment and subscribe, the channel name, 3 hashtags).
- Tags (comma separated, Bangla and English) and a Facebook caption with hashtags.
