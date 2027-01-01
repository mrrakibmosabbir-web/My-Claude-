// 3D pictures of a film, drawn by three.js in a headless Chromium (no graphics card needed). film.py calls this file.
//   node film3d.js sheet OUT.png CELLWIDTH t1 t2 ...      node film3d.js render OUT.mp4 AUDIO [workers]
const fs = require('fs'), path = require('path'), { spawn, execFileSync } = require('child_process');
let chromium; try { ({ chromium } = require('playwright')); } catch { console.error('Playwright is missing. In this folder run:  npm install playwright  and  npx playwright install chromium'); process.exit(1); }
const D = __dirname, FPS = 30, O = path.join(D, 'out'); fs.mkdirSync(O, { recursive: true });
require('esbuild').buildSync({ entryPoints: [path.join(D, 'src/main.js')], bundle: true, outfile: path.join(O, 'film.js'), logLevel: 'error', format: 'iife' });
// own caption font (needed for Bengali, Hindi, Arabic ...): put caption.ttf, .otf or .woff2 next to this file
const own = ['ttf', 'otf', 'woff2'].map(e => path.join(D, 'caption.' + e)).find(f => fs.existsSync(f));
const font = fs.readFileSync(own || path.join(D, 'node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2')).toString('base64');
let failed = false;
async function open() {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.setDefaultTimeout(0);
  p.on('pageerror', e => { failed = true; console.error('ERROR', e.stack.slice(0, 600)); });
  p.on('console', m => /error|warn/i.test(m.type()) && !/GPU stall|swiftshader|GL Driver/i.test(m.text()) && console.error(m.text().slice(0, 500)));
  await p.setContent(`<style>@font-face{font-family:"Archivo Black";src:url(data:font/${own ? path.extname(own).slice(1) : 'woff2'};base64,${font})}</style><body>`);
  await p.evaluate(() => document.fonts.load('40px "Archivo Black"')); await p.addScriptTag({ path: path.join(O, 'film.js') }); if (failed) throw Error('the scenes did not load'); await p.evaluate(() => film.init()); return [b, p];
}
const jpg = async (p, t) => Buffer.from(await p.evaluate(t => film.jpg(t), t), 'base64');
const ff = a => spawn('ffmpeg', ['-v', 'error', '-y', ...a], { stdio: ['pipe', 'inherit', 'inherit'] }), end = c => new Promise((r, j) => c.on('close', k => k ? j(Error('ffmpeg ' + k)) : r()));
const share = (n, N, f) => Promise.all([...Array(N)].map((_, k) => f(k, Math.floor(n * k / N), Math.floor(n * (k + 1) / N))));
(async () => {
  const [mode, out, ...a] = process.argv.slice(2), t0 = Date.now();
  if (mode === 'sheet') {
    const W = +a.shift(), n = a.length, c = Math.min(8, n), pics = [];
    await share(n, Math.min(3, n), async (k, from, to) => { const [b, p] = await open(); for (let i = from; i < to; i++) pics[i] = await jpg(p, +a[i]); await b.close(); });
    const f = ff(['-f', 'image2pipe', '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=${W}:-1:flags=lanczos,tile=${c}x${Math.ceil(n / c)}`, '-frames:v', '1', out]); const e = end(f); pics.forEach(x => f.stdin.write(x)); f.stdin.end(); await e;
  } else if (mode === 'render') {
    const N = +(a[1] || 3), [b0, p0] = await open(), F = Math.round((+process.env.UNTIL || await p0.evaluate(() => film.length)) * FPS); await b0.close();
    const parts = [], P = path.join(O, 'parts'); let done = 0; fs.mkdirSync(P, { recursive: true });
    await share(F, N, async (k, from, to) => {
      const [b, p] = await open(), f = ff(['-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
        '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', parts[k] = path.join(P, k + '.mp4')]), e = end(f);
      for (let i = from; i < to; i++) { if (!f.stdin.write(await jpg(p, i / FPS))) await new Promise(r => f.stdin.once('drain', r)); if (++done % 150 === 0) console.log(done, '/', F, ((Date.now() - t0) / 1000 | 0) + ' s'); }
      f.stdin.end(); await e; await b.close(); });
    const list = path.join(P, 'list.txt'); fs.writeFileSync(list, parts.map(p => `file '${p.replace(/\\/g, '/').replace(/'/g, "'\\''")}'`).join('\n'));
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', list, '-i', a[0], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', ...(/\.wav$/i.test(a[0]) ? ['-c:a', 'aac', '-b:a', '192k'] : ['-c:a', 'copy']), '-t', String(F / FPS), '-movflags', '+faststart', out]);
    console.log('Wrote', out, ((Date.now() - t0) / 1000 | 0) + ' s');
  } else throw Error('sheet or render?');
  if (failed) process.exit(1);
})().catch(e => { console.error(e.message || e); process.exit(1); });
