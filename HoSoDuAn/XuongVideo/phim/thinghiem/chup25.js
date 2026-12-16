const { chromium } = require('../muoi/node_modules/playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1600,height:900}});
  await p.goto('file:///' + process.cwd().replace(/\\/g,'/') + '/demo25.html');
  await p.waitForTimeout(900);
  await p.locator('#san').screenshot({ path: 'demo25.png' });
  await b.close(); console.log('chup xong');
})();
