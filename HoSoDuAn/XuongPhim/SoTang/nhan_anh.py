# -*- coding: utf-8 -*-
"""May chu nho nhan anh tu trinh duyet, luu vao anh/tap3/_raw/<ten>_raw.png.
Chay: python nhan_anh.py   (nghe 127.0.0.1:8765)"""
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh', 'tap3', '_raw')
os.makedirs(BASE, exist_ok=True)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Max-Age', '86400')

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_POST(self):
        name = os.path.basename(self.path.lstrip('/')) or 'anh'
        name = ''.join(c for c in name if c.isalnum() or c in '_-')
        n = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(n)
        path = os.path.join(BASE, name + '_raw.png')
        with open(path, 'wb') as f:
            f.write(data)
        self.send_response(200)
        self._cors()
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(('OK %d %s' % (len(data), path)).encode())
        print('LUU', path, len(data))

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    HTTPServer(('127.0.0.1', 8765), H).serve_forever()
