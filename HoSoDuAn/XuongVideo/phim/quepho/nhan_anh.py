# Cau noi nho: nhan anh tu trinh duyet gui sang, ghi vao anh_nen/.
# Chay hoan toan tren may, khong gui gi ra ngoai.
import http.server, os, urllib.parse

THU_MUC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh_nen')
os.makedirs(THU_MUC, exist_ok=True)


class Nhan(http.server.BaseHTTPRequestHandler):
    def _cho_phep(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')

    def do_OPTIONS(self):
        self.send_response(200); self._cho_phep(); self.end_headers()

    def do_POST(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        ten = (q.get('ten', ['anh'])[0] or 'anh')
        ten = ''.join(c for c in ten if c.isalnum() or c in '_-')[:40] + '.png'
        n = int(self.headers.get('Content-Length', 0))
        d = self.rfile.read(n)
        # Trang web chan fetch thang, nen anh toi duoi dang form text/plain
        # chua chuoi base64. Nhan dang va giai ma lai thanh anh.
        if d[:5] in (b'anh=d', b'anh=i') or d[:4] == b'anh=':
            import base64 as _b
            t = d.decode('utf-8', 'replace')
            t = t.split('base64,', 1)[-1].strip().rstrip('=\r\n ')
            t += '=' * (-len(t) % 4)
            d = _b.b64decode(t)
        open(os.path.join(THU_MUC, ten), 'wb').write(d)
        print(f'nhan {ten} {len(d)//1024} KB', flush=True)
        self.send_response(200); self._cho_phep()
        self.send_header('Content-Type', 'text/plain'); self.end_headers()
        self.wfile.write(f'ok {ten} {len(d)}'.encode())

    def log_message(self, *a):
        pass


http.server.HTTPServer(('127.0.0.1', 8777), Nhan).serve_forever()
