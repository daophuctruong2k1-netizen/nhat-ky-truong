'use strict';
// Trang web Xuong Video, chay tren may anh Truong. Khong can mang, khong ton phi.
// Chay: node web.js  ->  mo http://127.0.0.1:7788
// Lop vo moi: moi viec that van do xuong.js lam, de bot Telegram va web giong nhau.
const http = require('http');
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { execFile, spawnSync } = require('child_process');

const GOC = path.resolve(__dirname, '..');
const KHO = path.join(GOC, 'XuongPhim');
const XUONG = path.join(__dirname, 'xuong.js');
const KQ = path.join(__dirname, '_kq');
const TAM = path.join(__dirname, '_tam');
const WEB = path.join(__dirname, 'web');
const CONG = Number(process.env.XUONG_WEB_PORT) || 7788;
const TOI_DA = 300 * 1024 * 1024;
const KIEU = { '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
	'.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.mp4': 'video/mp4' };

function goiLenh(args) {
	return new Promise((xong) => {
		const id = 'web' + crypto.randomBytes(6).toString('hex');
		execFile(process.execPath, [XUONG, id, ...args.map(String)], { maxBuffer: 1 << 26 }, (err) => {
			const t = path.join(KQ, id + '.json');
			let kq = null;
			try { kq = JSON.parse(fs.readFileSync(t, 'utf8')); } catch {}
			try { fs.unlinkSync(t); } catch {}
			xong(kq || { ok: false, message: 'Không chạy được lệnh' + (err ? ': ' + err.message : '.') });
		});
	});
}

const json = (res, v, ma = 200) => { res.writeHead(ma, { 'Content-Type': 'application/json; charset=utf-8' }); res.end(JSON.stringify(v)); };

// Chi cho doc file trong XuongPhim, chan duong dan di ra ngoai.
function guiTep(req, res, tuongDoi) {
	const that = path.resolve(KHO, tuongDoi.split(String.fromCharCode(92)).join('/'));
	if (that !== KHO && !that.startsWith(KHO + path.sep)) return json(res, { ok: false, message: 'Không cho đọc file ngoài XuongPhim.' }, 403);
	let st;
	try { st = fs.statSync(that); } catch { return json(res, { ok: false, message: 'Không có file.' }, 404); }
	if (!st.isFile()) return json(res, { ok: false, message: 'Không phải file.' }, 404);
	const kieu = KIEU[path.extname(that).toLowerCase()] || 'application/octet-stream';
	const dai = st.size;
	const r = req.headers.range && /^bytes=(\d*)-(\d*)$/.exec(req.headers.range);
	if (r) {
		const dau = r[1] ? parseInt(r[1], 10) : 0;
		const cuoi = r[2] ? Math.min(parseInt(r[2], 10), dai - 1) : dai - 1;
		res.writeHead(206, { 'Content-Type': kieu, 'Content-Range': `bytes ${dau}-${cuoi}/${dai}`, 'Accept-Ranges': 'bytes', 'Content-Length': cuoi - dau + 1 });
		return fs.createReadStream(that, { start: dau, end: cuoi }).pipe(res);
	}
	res.writeHead(200, { 'Content-Type': kieu, 'Content-Length': dai, 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-store' });
	fs.createReadStream(that).pipe(res);
}

// Anh thu nho cho trang luoi, de phim nhieu clip khong tai hang tram MB.
// Tao bang ffmpeg, cat trong anh/_nho. Loi thi tra lai anh goc.
function anhNho(tuongDoi) {
	const sach = tuongDoi.split(String.fromCharCode(92)).join('/');
	const goc = path.resolve(KHO, sach);
	if (goc !== KHO && !goc.startsWith(KHO + path.sep)) return sach;
	let st;
	try { st = fs.statSync(goc); } catch { return sach; }
	const thuMucNho = path.join(path.dirname(goc), '_nho');
	const nho = path.join(thuMucNho, path.basename(goc, path.extname(goc)) + '.jpg');
	let cu = true;
	try { cu = fs.statSync(nho).mtimeMs < st.mtimeMs; } catch {}
	if (cu) {
		fs.mkdirSync(thuMucNho, { recursive: true });
		const r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', goc, '-vf', 'scale=360:-1', '-q:v', '5', nho], { encoding: 'utf8' });
		if (r.error || r.status !== 0 || !fs.existsSync(nho)) return sach;
	}
	return path.relative(KHO, nho).split(path.sep).join('/');
}

function nhanThan(req, gioiHan) {
	return new Promise((xong, hong) => {
		const manh = [];
		let n = 0;
		req.on('data', (c) => { n += c.length; if (n > gioiHan) { hong(new Error('File quá lớn.')); req.destroy(); } else manh.push(c); });
		req.on('end', () => xong(Buffer.concat(manh)));
		req.on('error', hong);
	});
}

const mayChu = http.createServer(async (req, res) => {
	const u = new URL(req.url, 'http://127.0.0.1');
	const q = u.searchParams;
	try {
		if (u.pathname === '/tep') return guiTep(req, res, q.get('d') || '');
		if (u.pathname === '/nho') return guiTep(req, res, anhNho(q.get('d') || ''));

		if (u.pathname === '/api/dulieu') return json(res, await goiLenh(['dulieu', q.get('ma') || '-']));
		if (u.pathname === '/api/prompt') return json(res, await goiLenh(['prompt', q.get('ma') || '-', q.get('so')]));

		if (req.method === 'POST' && u.pathname === '/api/phim') return json(res, await goiLenh(['phim', q.get('ma')]));
		if (req.method === 'POST' && u.pathname === '/api/phimmoi') return json(res, await goiLenh(['phimmoi', q.get('ma')]));
		if (req.method === 'POST' && u.pathname === '/api/duyet') return json(res, await goiLenh(['duyet', q.get('viec'), q.get('ma'), q.get('loai'), q.get('so')]));
		if (req.method === 'POST' && u.pathname === '/api/ghep') return json(res, await goiLenh(['ghep', q.get('ma'), q.get('phan')]));
		if (req.method === 'POST' && u.pathname === '/api/nhan') {
			const than = await nhanThan(req, TOI_DA);
			if (!than.length) return json(res, { ok: false, message: 'Không nhận được file.' }, 400);
			fs.mkdirSync(TAM, { recursive: true });
			const tepTam = path.join(TAM, crypto.randomBytes(8).toString('hex') + '.bin');
			fs.writeFileSync(tepTam, than);
			const kq = await goiLenh(['nhan', q.get('ma') || '-', q.get('loai'), q.get('so'), tepTam]);
			try { fs.unlinkSync(tepTam); } catch {}
			return json(res, kq);
		}

		const ten = u.pathname === '/' ? 'index.html' : u.pathname.slice(1);
		const that = path.resolve(WEB, ten);
		if (!that.startsWith(WEB + path.sep)) return json(res, { ok: false, message: 'Không có trang.' }, 404);
		if (!fs.existsSync(that)) return json(res, { ok: false, message: 'Không có trang.' }, 404);
		res.writeHead(200, { 'Content-Type': KIEU[path.extname(that).toLowerCase()] || 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
		fs.createReadStream(that).pipe(res);
	} catch (e) {
		json(res, { ok: false, message: e.message }, 500);
	}
});

// Chi nghe tren may nay, khong ai ngoai mang vao duoc.
mayChu.listen(CONG, '127.0.0.1', () => {
	console.log('Xuong Video dang chay. Mo trinh duyet: http://127.0.0.1:' + CONG);
	console.log('Dong cua so nay la tat web.');
});
