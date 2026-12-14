from http.server import BaseHTTPRequestHandler, HTTPServer
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'recv')
PAGE = b"""<!doctype html><html><body>receiver ready
<script>
window.addEventListener('message', function(e){
  var d = e.data;
  if(!d || !d.buf) return;
  fetch('/' + d.name, {method:'POST', body: d.buf}).then(function(r){
    document.title = 'saved ' + d.name;
    document.body.appendChild(document.createTextNode(' saved:' + d.name));
  });
});
if (window.opener) { window.opener.postMessage({ready:true}, '*'); }
</script></body></html>"""
class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin','*')
    def do_GET(self):
        self.send_response(200); self.send_header('Content-Type','text/html'); self._cors(); self.end_headers(); self.wfile.write(PAGE)
    def do_OPTIONS(self):
        self.send_response(200); self._cors(); self.end_headers()
    def do_POST(self):
        n = int(self.headers.get('Content-Length','0'))
        data = self.rfile.read(n)
        name = os.path.basename(self.path.lstrip('/')) or 'out.png'
        with open(os.path.join(OUT,name),'wb') as f: f.write(data)
        self.send_response(200); self._cors(); self.end_headers(); self.wfile.write(b'ok')
    def log_message(self,*a): pass
HTTPServer(('127.0.0.1',8777), H).serve_forever()
