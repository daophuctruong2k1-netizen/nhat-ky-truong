const { chromium } = require('playwright');
const path = require('path');
const MOC = process.argv.slice(2).map(Number);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const loi = [];
  p.on('console', m => { if (m.type() === 'error') loi.push(m.text()); });
  p.on('pageerror', e => loi.push('PAGEERROR ' + e.message));
  await p.goto('file:///' + path.join(__dirname, 'phim.html').replace(/\\/g, '/') + '?render');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.fonts.load('900 96px BVP'));
  const k = await p.$('#san');
  for (const t of MOC) {
    await p.evaluate(x => window.seek(x), t);
    await p.waitForTimeout(90);
    await k.screenshot({ path: path.join(__dirname, 'soi_' + String(t).replace('.', 'p') + '.png') });
  }
  console.log(loi.length ? 'LOI:\n' + loi.join('\n') : 'khong co loi console');
  await b.close();
})();
