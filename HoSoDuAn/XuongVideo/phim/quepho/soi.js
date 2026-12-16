const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const moc = process.argv.slice(2).map(Number);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await p.goto('file:///' + path.resolve('phim.html').replace(/\\/g, '/'));
  await p.waitForFunction('typeof window.seek === "function"');
  await p.waitForTimeout(900);
  for (const t of moc) {
    await p.evaluate(t => window.seek(t), t);
    await p.waitForTimeout(140);
    await p.screenshot({ path: `soi_${String(t).padStart(5,'0')}.png` });
    console.log('chup', t, 'giay');
  }
  await b.close();
})();
