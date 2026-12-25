// thumbs.cjs - 4K YouTube thumbnails (3840x2160) in the channel's style:
// a big still of the story, brightened; big yellow title with a black edge on top; 1-2 white lines on the right; a red "পুরা গল্প" badge.
// node thumbs.cjs jobs.json        jobs.json: [{ "image": "still.jpg", "crop": [x, y, w], "title": "...", "lines": ["...", "..."], "out": "thumb_1.jpg",
//                                              "badge": "পুরা গল্প", "side": "right" | "left", "mood": "dark" (warm dark room, light on the person) }]
// Make the still with: node render.mjs <project> still --shape wide --scale 3 --row N   (5760x3240, so a crop stays sharp at 4K)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const jobsFile = path.resolve(process.argv[2]), jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8')), base = path.dirname(jobsFile);
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
(async () => {
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  for (const j of jobs) {
    const img = path.resolve(base, j.image), data = 'data:image/jpeg;base64,' + fs.readFileSync(img).toString('base64');
    const [iw, ih] = j.size || [5760, 3240], [x0, y0, w] = j.crop || [0, 0, iw], f = 1920 / w, right = (j.side || 'right') === 'right';
    const html = `<!doctype html><meta charset="utf-8"><style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+Da+2:wght@700;800&display=block');
*{margin:0;padding:0;box-sizing:border-box} body{width:1920px;height:1080px;overflow:hidden;font-family:'Baloo Da 2',sans-serif;background:#2a1a0e}
#bg{position:absolute;left:${-x0 * f}px;top:${-y0 * f}px;width:${iw * f}px;height:${ih * f}px;filter:brightness(${j.bright || 1.1}) saturate(1.28) contrast(1.07)${j.mood === 'dark' ? ' sepia(.3)' : ''}}
#warm{position:absolute;inset:0;background:radial-gradient(ellipse at ${right ? '32%' : '68%'} 55%,rgba(255,210,140,.10) 0%,rgba(255,210,140,0) 45%,rgba(40,20,6,.42) 100%),linear-gradient(${right ? '90deg' : '270deg'},rgba(0,0,0,0) 48%,rgba(35,18,6,.5) 100%)}
#dark{position:absolute;inset:0;background:radial-gradient(ellipse 60% 75% at ${right ? '30%' : '70%'} 52%,rgba(255,170,80,.18) 0%,rgba(120,60,20,.25) 45%,rgba(25,12,4,.78) 100%);mix-blend-mode:multiply}
.t{position:absolute;font-weight:800;line-height:1.12;paint-order:stroke fill;-webkit-text-stroke-color:#000;text-shadow:0 8px 18px rgba(0,0,0,.45)}
#title{left:0;right:0;top:${j.titleTop ?? 22}px;text-align:center;font-size:${j.titleSize || 132}px;color:#ffe31a;-webkit-text-stroke-width:20px}
#lines{${right ? 'right' : 'left'}:64px;top:${j.linesTop ?? 360}px;text-align:${right ? 'right' : 'left'};font-size:${j.linesSize || 96}px;color:#fff;-webkit-text-stroke-width:16px}
#badge{position:absolute;${right ? 'right' : 'left'}:64px;top:${j.badgeTop ?? 700}px;background:#e3141c;color:#fff;font-weight:800;font-size:58px;padding:4px 26px 0;border-radius:12px;box-shadow:0 6px 16px rgba(0,0,0,.4)}
</style><img id="bg" src="${data}"><div id="warm"></div>${j.mood === 'dark' ? '<div id="dark"></div>' : ''}<div class="t" id="title">${esc(j.title)}</div>
<div class="t" id="lines">${(j.lines || []).map(esc).join('<br>')}</div>${j.badge === '' ? '' : `<div id="badge">${esc(j.badge || 'পুরা গল্প')}</div>`}`;
    await pg.setContent(html, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready);
    const out = path.resolve(base, j.out); await pg.screenshot({ path: out, type: 'jpeg', quality: 92 }); console.log(out);
  }
  await b.close();
})();
