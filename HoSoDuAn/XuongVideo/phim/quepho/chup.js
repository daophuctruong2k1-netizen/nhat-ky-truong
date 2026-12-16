const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const f = process.argv[2] || 'thu';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 }, deviceScaleFactor: 1 });
  await p.goto('file:///' + path.join(__dirname, f + '.html').replace(/\\/g, '/'));
  await p.waitForTimeout(350);
  await (await p.$('#san')).screenshot({ path: path.join(__dirname, f + '.png') });
  console.log('chup xong ' + f + '.png');
  await b.close();
})();
