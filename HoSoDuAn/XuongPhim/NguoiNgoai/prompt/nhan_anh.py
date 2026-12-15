# May chu nhan anh - CHI nghe o 127.0.0.1, chi ghi vao thu muc _tai_ve.
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

DICH = r"C:\Users\Admin\Pictures\XuongPhim\NguoiNgoai\_tai_ve"
os.makedirs(DICH, exist_ok=True)


class H(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Private-Network', 'true')
        self.send_header('Access-Control-Max-Age', '86400')

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_POST(self):
        name = os.path.basename(self.path.lstrip('/')) or 'anh'
        if not name.endswith('.png'):
            name += '.png'
        n = int(self.headers.get('Content-Length', 0))
        data = self.rfile.read(n)
        with open(os.path.join(DICH, name), 'wb') as f:
            f.write(data)
        self.send_response(200)
        self._cors()
        self.send_header('Content-Type', 'text/plain')
        self.end_headers()
        self.wfile.write(f'ok {name} {len(data)}'.encode())

    def log_message(self, *a):
        pass


ThreadingHTTPServer(('127.0.0.1', 7812), H).serve_forever()
