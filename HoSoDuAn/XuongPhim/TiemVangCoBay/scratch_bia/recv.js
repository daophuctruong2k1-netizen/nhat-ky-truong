const http=require('http'),fs=require('fs'),path=require('path');
const DIR='C:/Users/Admin/Pictures/XuongPhim/TiemVangCoBay/scratch_bia';
const PAGE=`<!doctype html><html><body>receiver ready
<script>
window.addEventListener('message', function(e){
  var d = e.data; if(!d || !d.buf) return;
  fetch('/' + d.name, {method:'POST', body: d.buf}).then(function(r){
    document.title = 'saved ' + d.name;
  });
});
if (window.opener) { window.opener.postMessage({ready:true}, '*'); }
</script></body></html>`;
http.createServer((req,res)=>{
  if(req.method==='POST'){
    const name=path.basename(req.url);
    const c=[];req.on('data',d=>c.push(d));
    req.on('end',()=>{const b=Buffer.concat(c);fs.writeFileSync(path.join(DIR,name),b);console.log('saved',name,b.length);res.end('ok');});
    return;
  }
  res.setHeader('Content-Type','text/html');res.end(PAGE);
}).listen(8778,'127.0.0.1',()=>console.log('listening 8778'));
