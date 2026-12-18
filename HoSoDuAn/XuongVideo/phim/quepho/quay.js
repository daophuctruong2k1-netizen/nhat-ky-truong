const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const FPS = 25;
  const ra = path.join(__dirname, 'khung');
  fs.mkdirSync(ra, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file:///' + path.resolve(__dirname, 'phim.html').replace(/\\/g, '/'));
  await p.waitForFunction('typeof window.seek === "function"');
  await p.waitForTimeout(1200);
  const tong = await p.evaluate(() => window.TONG);
  const n = Math.ceil(tong * FPS);
  console.log(`quay ${n} khung (${tong.toFixed(1)}s @ ${FPS}fps)`);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => window.seek(t), i / FPS);
    await p.screenshot({ path: path.join(ra, String(i).padStart(6, '0') + '.png') });
    if (i % 250 === 0) console.log(`  ${i}/${n}  ${(i*100/n).toFixed(1)}%`);
  }
  await b.close();
  console.log('QUAY XONG', n, 'khung');
})();
