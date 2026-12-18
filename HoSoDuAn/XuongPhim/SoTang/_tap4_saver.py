# -*- coding: utf-8 -*-
"""May chu nho: GET /p/<K> tra ve lenh anh, POST / nhan anh base64. Chi nghe 127.0.0.1."""
import base64, io, os
from http.server import BaseHTTPRequestHandler, HTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
DEST = os.path.join(HERE, 'anh', 'tap4', '_raw')
PROMPT = os.path.join(HERE, 'prompt', 'tap4')
os.makedirs(DEST, exist_ok=True)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Max-Age', '86400')

    def do_OPTIONS(self):
        self.send_response(204); self._cors(); self.end_headers()

    def do_GET(self):
        k = ''.join(c for c in self.path.rsplit('/', 1)[-1] if c.isalnum())
        p = os.path.join(PROMPT, k + '.txt')
        if not os.path.isfile(p):
            self.send_response(404); self._cors(); self.end_headers(); return
        body = io.open(p, encoding='utf-8').read().encode('utf-8')
        self.send_response(200); self._cors()
        self.send_header('Content-Type', 'text/plain; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers(); self.wfile.write(body)

    def do_POST(self):
        n = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(n).decode('ascii', 'ignore')
        name, _, b64 = body.partition('|')
        name = ''.join(c for c in name if c.isalnum() or c in '._-')
        if ',' in b64[:64]:
            b64 = b64.split(',', 1)[1]
        data = base64.b64decode(b64)
        with open(os.path.join(DEST, name), 'wb') as f:
            f.write(data)
        self.send_response(200); self._cors()
        self.send_header('Content-Type', 'text/plain'); self.end_headers()
        self.wfile.write(('%d' % len(data)).encode())

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    print('san sang 7911')
    HTTPServer(('127.0.0.1', 7911), H).serve_forever()
