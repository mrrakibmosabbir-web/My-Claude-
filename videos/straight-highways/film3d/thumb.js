// node thumb.js OUT.png   -> 2160 x 3840 cover picture
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), D = __dirname, J = path.join(D, 'out/thumb.js');
require('esbuild').buildSync({ entryPoints: [path.join(D, 'src/thumb.js')], bundle: true, outfile: J, logLevel: 'error', format: 'iife' });
(async () => {
  const f = fs.readFileSync(path.join(D, 'node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2')).toString('base64');
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => console.error(e.stack));
  await p.setContent(`<style>@font-face{font-family:"Archivo Black";src:url(data:font/woff2;base64,${f})}</style>`); await p.evaluate(() => document.fonts.load('40px "Archivo Black"')); await p.addScriptTag({ path: J });
  fs.writeFileSync(process.argv[2], Buffer.from(await p.evaluate(() => thumb([['TOO', -300, 1250, ['#ffffff', '#ffffff']], ['STRAIGHT!', 200, 1900, ['#fff04a', '#ffc400']]])), 'base64')); await b.close();
})();
