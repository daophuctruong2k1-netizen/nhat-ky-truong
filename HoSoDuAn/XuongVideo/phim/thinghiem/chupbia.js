const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [f, w, h] of [['bia_doc', 1080, 1920], ['bia_ngang', 1600, 900]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file:///' + path.join(__dirname, f + '.html').replace(/\\/g, '/'));
    await p.evaluate(() => document.fonts.ready);
    await p.evaluate(() => document.fonts.load('900 96px BVP'));
    await p.waitForTimeout(400);
    await (await p.$('#san')).screenshot({ path: path.join(__dirname, f + '.png') });
    await p.close();
  }
  console.log('chup xong');
  await b.close();
})();
