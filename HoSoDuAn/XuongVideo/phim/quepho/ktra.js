const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
await p.goto('file:///'+path.resolve(__dirname,'phim.html').replace(/\\/g,'/'));
await p.waitForTimeout(1000); await p.evaluate(()=>window.seek(60)); await p.waitForTimeout(500);
await p.screenshot({path:path.join(__dirname,'ktra60.png')});
await b.close(); console.log('ok');})();
