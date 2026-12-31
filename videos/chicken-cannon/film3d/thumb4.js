// node thumb4.js speed|bill|shop OUT.png   -> 2160 x 3840 cover picture
const fs = require('fs'), path = require('path'), { chromium } = require('playwright'), D = __dirname, J = path.join(D, 'out/thumb4.js');
require('esbuild').buildSync({ entryPoints: [path.join(D, 'src/thumb4.js')], bundle: true, outfile: J, logLevel: 'error', format: 'iife' });
(async () => {
  const f = fs.readFileSync(path.join(D, 'node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2')).toString('base64');
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', e => console.error(e.stack));
  await p.setContent(`<style>@font-face{font-family:"Archivo Black";src:url(data:font/woff2;base64,${f})}</style>`); await p.evaluate(() => document.fonts.load('40px "Archivo Black"')); await p.addScriptTag({ path: J });
  fs.writeFileSync(process.argv[3], Buffer.from(await p.evaluate(k => thumb(k), process.argv[2]), 'base64')); await b.close();
})();
