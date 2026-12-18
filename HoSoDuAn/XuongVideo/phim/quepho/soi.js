const { chromium } = require('playwright'); const path=require('path');
(async()=>{const giay=process.argv.slice(2).map(Number);
const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:0.4});
await p.goto('file:///'+path.resolve(__dirname,'phim.html').replace(/\\/g,'/'));
await p.waitForTimeout(1200);
const el=await p.$('#khung');
for(const g of giay){ await p.evaluate(t=>window.seek(t), g);
  await p.waitForTimeout(450);
  await el.screenshot({path:path.join(__dirname,'soi_'+String(g).replace('.','_')+'.png')}); }
await b.close(); console.log('ok');})();
