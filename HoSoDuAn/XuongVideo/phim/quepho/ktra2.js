const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:540,height:960}});
await p.goto('file:///'+path.resolve(__dirname,'phim.html').replace(/\\/g,'/'));
await p.waitForTimeout(1000); await p.evaluate(()=>window.seek(60)); await p.waitForTimeout(400);
const r=await p.evaluate(()=>{
 const out={};
 const nv=document.getElementById('nv_17')||document.querySelector('[id^=nv_]');
 out.ids=[...document.querySelectorAll('[id^=nv_]')].filter(e=>e.style.display!=='none').map(e=>e.id);
 const cl=[...document.querySelectorAll('g[clip-path]')].filter(e=>e.getBoundingClientRect().height>1);
 out.clip=cl.map(e=>({cp:e.getAttribute('clip-path'),r:e.getBoundingClientRect().toJSON()}));
 out.ng=[...document.querySelectorAll('.ng')].filter(e=>e.getBoundingClientRect().height>1)
   .map(e=>({x:e.dataset.x,y:e.dataset.y,r:e.getBoundingClientRect().toJSON()}));
 return out;});
console.log(JSON.stringify(r).slice(0,1400)); await b.close();})();
