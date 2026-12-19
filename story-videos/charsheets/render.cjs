const { chromium } = require('playwright');
const path = require('path');
const dir = path.resolve(process.argv[2] || '.'), list = (process.argv[3] || '1,2,3,4,5,6,7').split(',');
(async () => {
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
pg.on('pageerror', e => console.log('ERR', e.message));
for (const n of list) {
  await pg.goto('file://' + dir + '/sheet.html?style=' + n); await pg.evaluate(() => window.ready);
  await (await pg.$('#cv')).screenshot({ path: `${dir}/sheet_${n}.png` }); console.log('sheet', n);
}
await b.close();
})();
