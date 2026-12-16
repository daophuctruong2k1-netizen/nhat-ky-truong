const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const thuMuc = path.join(__dirname, 'khung');
  fs.rmSync(thuMuc, { recursive: true, force: true });
  fs.mkdirSync(thuMuc);

  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  const loi = [];
  p.on('console', m => { if (m.type() === 'error') loi.push(m.text()); });
  p.on('pageerror', e => loi.push('PAGEERROR ' + e.message));

  await p.goto('file:///' + path.join(__dirname, 'phim.html').replace(/\\/g, '/') + '?render');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.fonts.load('900 96px BVP'));
  await p.waitForTimeout(350);

  const FPS = await p.evaluate(() => window.FPS);
  const DAI = await p.evaluate(() => window.DAI);
  const tong = Math.round(DAI * FPS);
  const k = await p.$('#san');

  for (let i = 0; i < tong; i++) {
    await p.evaluate(t => window.seek(t), i / FPS);
    await k.screenshot({ path: path.join(thuMuc, String(i).padStart(5, '0') + '.png') });
    if (i % 150 === 0) console.log(i + '/' + tong);
  }
  console.log('chup xong ' + tong + ' khung');
  console.log(loi.length ? 'LOI:\n' + loi.join('\n') : 'khong co loi console');
  await b.close();
})();
