const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1100,height:1340},deviceScaleFactor:1});
await p.goto('file:///'+path.resolve(__dirname,'xem_canh.html').replace(/\\/g,'/'));
await p.waitForTimeout(900);
await p.screenshot({path:path.join(__dirname,'xem_canh.png')});
await b.close(); console.log('ok');})();
