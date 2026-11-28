'use strict';
// Loi xu ly cua Xuong Phim. Dung chung cho moi phim.
// Dung: node xuong.js <ma_ket_qua> <lenh> [tham so...]
// Ket qua ghi ra _kq/<ma_ket_qua>.json vi n8n tren Windows lam mat stdout.
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const { createRequire } = require('module');

const GOC = path.resolve(__dirname, '..');
const KHO = path.join(GOC, 'XuongPhim');
const TEP_CHON = path.join(KHO, '_dangchon.json');
const THU_MUC_KQ = path.join(__dirname, '_kq');
const MA_PHIM = /^[A-Za-z0-9_]{1,30}$/;
const GIOI_HAN_TELEGRAM_MB = 50;
const COT = ['ma_clip', 'phan', 'dia_diem', 'nhan_vat', 'mo_ta_canh', 'hanh_dong', 'thoai', 'anh_tham_chieu', 'trang_thai', 'prompt_video_san'];

const CAMERA = 'STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic).';
// Thieu dong nay thi mat nhan vat troi sang nguoi that (rut ra tu Tap 1).
const STYLE_LOCK = 'STYLE LOCK: keep the exact Pixar-style 3D cartoon look of the first frame in every frame: big expressive eyes, thick eyebrows, rounded soft faces, smooth stylized skin. The characters must never turn realistic, live-action or photographic.';
// Bat buoc khi co tu 2 giong tro len, ke ca giong qua dien thoai.
const MOT_NGUOI_NOI = 'Only the character who is speaking moves their lips; everyone else keeps their mouth closed while listening.';
const TU_CAM = /push[\s-]?in|zoom in|dolly|pan left|pan right|tracking shot/i;

const CHECKLIST_ANH = [
	'1. Bối cảnh giống hệt khung chuẩn, không thêm bớt đồ vật?',
	'2. So với MỌI khung cũ cùng địa điểm, nhất là khung gần nhất?',
	'3. Góc rộng, thấy nhân vật từ đầu đến chân (trừ cảnh cận có chủ đích)?',
	'4. Hợp lý: tỉ lệ thật, không vật lơ lửng, bóng đổ nhất quán, đồ vật theo diễn biến?',
	'5. Mặt và trang phục đúng hồ sơ nhân vật?',
];

let MA_KQ = 'tam';
const xong = (kq) => {
	fs.mkdirSync(THU_MUC_KQ, { recursive: true });
	fs.writeFileSync(path.join(THU_MUC_KQ, `${MA_KQ}.json`), JSON.stringify(kq));
	process.exit(0);
};
const chu = (text) => ({ loai: 'chu', text: String(text).slice(0, 4000) });
const tep = (duongDan, caption) => ({ loai: 'tep', duongDan: duongDan.replace(/\\/g, '/'), caption: caption || '' });
const anhXem = (duongDan, caption) => ({ loai: 'anh', duongDan: duongDan.replace(/\\/g, '/'), caption: caption || '' });
const nut = (text, phim, loai, so) => ({ loai: 'nut', text, duyet: `d|${phim}|${loai}|${so}`, lamLai: `l|${phim}|${loai}|${so}` });
const tin = (...ds) => xong({ ok: true, tin: ds });
const loi = (text) => xong({ ok: false, message: text, tin: [chu(text)] });

const docJson = (tep_, macDinh) => {
	try { return JSON.parse(fs.readFileSync(tep_, 'utf8').replace(/^\uFEFF/, '')); } catch { return macDinh; }
};
const ghiJson = (tep_, v) => fs.writeFileSync(tep_, JSON.stringify(v, null, 2));
const pad = (so) => String(parseInt(so, 10)).padStart(2, '0');
const boDau = (s) => String(s).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D').toLowerCase().trim();
const tachDs = (s) => String(s || '').split(/[,;\n]/).map((x) => x.trim()).filter(Boolean);

function layXlsx() {
	const goc = path.join(process.env.LOCALAPPDATA || '', 'n8n_npm/node_modules/n8n/package.json');
	return createRequire(goc)('@e965/xlsx');
}

function chon() { return docJson(TEP_CHON, {}); }
function datChon(thayDoi) {
	fs.mkdirSync(KHO, { recursive: true });
	ghiJson(TEP_CHON, { ...chon(), ...thayDoi });
}

function moPhim(maVao) {
	const ma = maVao && maVao !== '-' ? maVao : chon().phim;
	if (!ma) loi('Chưa chọn phim. Gõ /dsphim để xem, rồi /phim <MaPhim>.');
	if (!MA_PHIM.test(ma)) loi('Mã phim chỉ gồm chữ không dấu, số, dấu gạch dưới. Ví dụ: Tap2');
	const thuMuc = path.join(KHO, ma);
	if (!fs.existsSync(path.join(thuMuc, 'bible.json'))) loi(`Không có phim "${ma}". Gõ /dsphim để xem danh sách.`);
	const bible = docJson(path.join(thuMuc, 'bible.json'), null);
	if (!bible) loi(`File bible.json của phim ${ma} bị sai định dạng, em không đọc được.`);
	const hang = docKichBan(thuMuc, ma);
	const tepTT = path.join(thuMuc, 'trangthai.json');
	const tt = docJson(tepTT, {});
	tt.anh = tt.anh || {};
	tt.video = tt.video || {};
	return { ma, thuMuc, bible, hang, tt, luuTT: () => ghiJson(tepTT, tt) };
}

function docKichBan(thuMuc, ma) {
	const XLSX = layXlsx();
	let wb;
	try {
		wb = XLSX.read(fs.readFileSync(path.join(thuMuc, 'kichban.xlsx')));
	} catch (e) {
		if (e.code === 'EBUSY' || e.code === 'EPERM') loi('File kichban.xlsx đang mở trong Excel. Anh lưu, đóng Excel rồi thử lại.');
		loi(`Không đọc được kichban.xlsx của phim ${ma}.`);
	}
	const ws = wb.Sheets.KichBan || wb.Sheets[wb.SheetNames[0]];
	return XLSX.utils.sheet_to_json(ws, { defval: '' })
		.filter((d) => /^\d+$/.test(String(d.ma_clip).trim()))
		.map((d) => ({ ...d, ma_clip: pad(d.ma_clip), phan: parseInt(d.phan, 10) || 0 }))
		.sort((a, b) => Number(a.ma_clip) - Number(b.ma_clip));
}

function timTrong(bang, ten) {
	const k = Object.keys(bang || {}).find((x) => boDau(x) === boDau(ten));
	return k ? bang[k] : null;
}
function dongClip(p, so) {
	const d = p.hang.find((x) => x.ma_clip === pad(so));
	if (!d) loi(`Phim ${p.ma} không có clip ${so} trong kichban.xlsx.`);
	return d;
}
const tepAnh = (p, so) => path.join(p.thuMuc, 'anh', `K${pad(so)}.png`);
const tepVideo = (p, so) => path.join(p.thuMuc, 'video', `clip${pad(so)}.mp4`);

// Ghep du lieu cua mot clip; thieu thong tin thi bao, khong doan.
function duLieuClip(p, d) {
	const thieu = [];
	const dd = d.dia_diem ? timTrong(p.bible.diaDiem, d.dia_diem) : null;
	if (d.dia_diem && !dd) thieu.push(`địa điểm "${d.dia_diem}"`);
	const nv = tachDs(d.nhan_vat).map((ten) => {
		const x = timTrong(p.bible.nhanVat, ten);
		if (!x) thieu.push(`nhân vật "${ten}"`);
		return x ? { ten, ...x } : null;
	}).filter(Boolean);
	if (thieu.length) loi(`Clip ${d.ma_clip}: bible.json chưa có ${thieu.join(', ')}. Anh bổ sung rồi gõ lại, em không tự đoán.`);
	const noiDung = `${d.mo_ta_canh} ${d.hanh_dong}`;
	const vat = Object.entries(p.bible.vatDung || {}).filter(([k]) => boDau(noiDung).includes(boDau(k))).map(([, v]) => v);
	return { dd, nv, vat };
}

function promptAnh(p, d, x) {
	const pc = p.bible.phongCach || {};
	const dong = [
		`Create ONE keyframe image. ${pc.chung || 'Stylized 3D animation'}, ${pc.khungHinh || 'vertical 9:16'} (not photorealistic).`,
		x.dd ? `SETTING (must stay exactly as described): ${x.dd.moTa}` : '',
		x.dd && x.dd.anhSang ? `LIGHT: ${x.dd.anhSang}` : '',
		x.nv.length ? `CHARACTERS (exact faces and fixed outfits, no changes):\n${x.nv.map((n) => `- ${n.tenPrompt || n.ten}: ${[n.ngoaiHinh, n.trangPhuc].filter(Boolean).join('; ')}`).join('\n')}` : '',
		x.vat.length ? `PROPS:\n${x.vat.map((v) => `- ${v}`).join('\n')}` : '',
		`SCENE: ${d.mo_ta_canh}`,
		'FRAMING: wide shot by default, characters visible from head to toe, about 50-60% of the frame height. A close-up only if the scene explicitly asks for it.',
		'LOGIC: realistic proportions, no floating objects, consistent shadows, props follow the story. Do not add people or objects that are not listed. No text, no subtitles, no watermark.',
	];
	return dong.filter(Boolean).join('\n\n');
}

function dongThoai(p, d) {
	return String(d.thoai || '').split('\n').map((s) => s.trim()).filter(Boolean).map((s) => {
		const m = s.match(/^([^:]{1,30}):\s*(.+)$/);
		if (!m) return s;
		const n = timTrong(p.bible.nhanVat, m[1]);
		return `${(n && n.tenPrompt) || m[1]} says: "${m[2].replace(/^["“]|["”]$/g, '')}"`;
	});
}

// Prompt viet san (vd Tap 1) duoc bo sung 2 dong bat buoc neu con thieu.
function boSungPromptSan(s) {
	let kq = /STYLE LOCK/i.test(s) ? s : `${STYLE_LOCK}\n${s}`;
	const soCau = (kq.match(/["“][^"”]+["”]/g) || []).length;
	if (soCau >= 2 && !/Only the character who is speaking/i.test(kq)) {
		kq = /Natural lip-sync/i.test(kq) ? kq.replace(/Natural lip-sync/i, `${MOT_NGUOI_NOI}\nNatural lip-sync`) : `${kq}\n${MOT_NGUOI_NOI}`;
	}
	return kq;
}

function promptVideo(p, d, x) {
	if (String(d.prompt_video_san || '').trim()) return boSungPromptSan(String(d.prompt_video_san).trim());
	const pc = p.bible.phongCach || {};
	const ten = x.nv.map((n) => n.tenPrompt || n.ten);
	const ao = x.nv.filter((n) => n.trangPhuc).map((n) => `${n.tenPrompt || n.ten}: ${n.trangPhuc}`).join('; ');
	const dau = [
		'Use the uploaded image as the FIRST FRAME.',
		ten.length ? `Keep ${ten.join(', ')} exactly as in this frame for the whole video: same faces, hair and clothing${ao ? ` (${ao})` : ''}. No outfit changes, no other people.` : 'Keep everything exactly as in this frame.',
		x.dd ? 'The background and every object in it never change.' : '',
		`${pc.chung || 'Stylized 3D animation'}, ${pc.khungHinh || 'vertical 9:16'}${x.dd && x.dd.anhSang ? `, ${x.dd.anhSang}` : ''}.`,
		CAMERA,
	].filter(Boolean).join(' ');
	const thoai = dongThoai(p, d);
	const nguoiNoi = new Set(String(d.thoai || '').split('\n').map((s) => (s.match(/^([^:]{1,30}):/) || [])[1]).filter(Boolean).map(boDau));
	const giong = x.nv.filter((n) => n.giong).map((n) => `${n.tenPrompt || n.ten}: ${n.giong}`).join('. ');
	const cuoi = [
		thoai.length ? `Natural lip-sync in ${pc.ngonNgu || 'Vietnamese, northern accent'}.${giong ? ` ${giong}.` : ''}` : '',
		x.dd && x.dd.amThanh ? `Ambient: ${x.dd.amThanh}.` : '',
		'No music, no subtitles, no text.',
	].filter(Boolean).join(' ');
	return [STYLE_LOCK, dau, d.hanh_dong, nguoiNoi.size >= 2 ? MOT_NGUOI_NOI : '', ...thoai, cuoi].filter(Boolean).join('\n');
}

function canhBao(d) {
	const chuoi = `${d.mo_ta_canh} ${d.hanh_dong}`;
	return TU_CAM.test(chuoi) ? '\n\nLưu ý: mô tả có từ gợi chuyển động máy (push in, zoom...). Nên bỏ, vì phim dùng máy đứng yên.' : '';
}

function anhThamChieu(p, d, x) {
	const ten = [
		...((x.dd && x.dd.anhThamChieu) || []),
		...x.nv.flatMap((n) => n.anhHoSo || []),
		...tachDs(d.anh_tham_chieu),
	];
	const ds = [...new Set(ten)];
	const co = ds.filter((t) => fs.existsSync(path.join(p.thuMuc, 'anh', t)));
	return { co, thieu: ds.filter((t) => !co.includes(t)) };
}

// ---- Cac lenh ----

function phimMoi(ma) {
	if (!MA_PHIM.test(ma || '')) loi('Mã phim chỉ gồm chữ không dấu, số, dấu gạch dưới. Ví dụ: /phimmoi Tap2');
	const thuMuc = path.join(KHO, ma);
	if (fs.existsSync(thuMuc)) loi(`Phim ${ma} đã có rồi, em không ghi đè. Gõ /phim ${ma} để làm tiếp.`);
	for (const d of ['anh', 'video', 'ghep', 'prompt']) fs.mkdirSync(path.join(thuMuc, d), { recursive: true });
	const bible = docJson(path.join(__dirname, 'mau', 'bible_mau.json'), null);
	if (!bible) loi('Thiếu file mẫu mau/bible_mau.json.');
	bible.ma = ma;
	ghiJson(path.join(thuMuc, 'bible.json'), bible);
	const XLSX = layXlsx();
	const wb = XLSX.utils.book_new();
	const vd = { ma_clip: 1, phan: 1, dia_diem: 'Sân nhà', nhan_vat: 'Nhân vật A', mo_ta_canh: '(VÍ DỤ, xoá dòng này) Nhân vật A đứng giữa sân, tay cầm giỏ hoa.', hanh_dong: 'A walks slowly to the gate and waves.', thoai: 'Nhân vật A: Chào cả nhà!', anh_tham_chieu: '', trang_thai: '', prompt_video_san: '' };
	const ws = XLSX.utils.json_to_sheet([vd], { header: COT });
	ws['!cols'] = COT.map((c) => ({ wch: ['mo_ta_canh', 'hanh_dong', 'thoai'].includes(c) ? 50 : 14 }));
	XLSX.utils.book_append_sheet(wb, ws, 'KichBan');
	XLSX.utils.book_append_sheet(wb, XLSX.utils.aoa_to_sheet([
		['Cột', 'Cách điền'],
		['ma_clip', 'Số clip: 1, 2, 3...'], ['phan', 'Số phần. Clip cùng phần được ghép chung'],
		['dia_diem', 'Đúng tên địa điểm trong bible.json'], ['nhan_vat', 'Tên trong bible.json, cách nhau bằng dấu phẩy'],
		['mo_ta_canh', 'Khung hình đầu tiên trông như thế nào'], ['hanh_dong', 'Điều xảy ra trong clip, nên viết tiếng Anh'],
		['thoai', 'Mỗi người một dòng. Ví dụ: Bà Tư: Ngủ đi cháu'], ['anh_tham_chieu', 'Tên ảnh thêm trong thư mục anh, nếu cần'],
		['trang_thai', 'Ghi chú riêng của anh. Bot theo dõi tiến độ ở file khác'], ['prompt_video_san', 'Để trống. Chỉ điền khi muốn dùng đúng prompt viết sẵn'],
	]), 'HuongDan');
	fs.writeFileSync(path.join(thuMuc, 'kichban.xlsx'), XLSX.write(wb, { type: 'buffer', bookType: 'xlsx' }));
	datChon({ phim: ma, clip: null });
	tin(chu(`Đã tạo phim ${ma} tại:\nXuongPhim\\${ma}\n\nAnh làm 3 việc:\n1. Sửa bible.json (nhân vật, địa điểm)\n2. Điền kichban.xlsx\n3. Chép ảnh hồ sơ, ảnh bối cảnh vào thư mục anh\n\nXong gõ /prompt 1 để lấy prompt clip đầu.`));
}

function dsPhim() {
	const ds = fs.existsSync(KHO) ? fs.readdirSync(KHO).filter((t) => fs.existsSync(path.join(KHO, t, 'bible.json'))) : [];
	const dang = chon().phim;
	if (!ds.length) tin(chu('Chưa có phim nào. Gõ /phimmoi Tap2 để tạo.'));
	tin(chu(`Danh sách phim:\n${ds.map((t) => `${t === dang ? '> ' : '- '}${t}`).join('\n')}\n\nĐổi phim: /phim <MaPhim>`));
}

function chonPhim(ma) {
	const p = moPhim(ma);
	datChon({ phim: p.ma, clip: null });
	tin(chu(`Đang làm phim ${p.ma}${p.bible.ten ? ` - ${p.bible.ten}` : ''}, ${p.hang.length} clip.`));
}

function lenhPrompt(ma, so) {
	const p = moPhim(ma);
	const d = dongClip(p, so);
	const x = duLieuClip(p, d);
	const video = promptVideo(p, d, x);
	const coMoTa = String(d.mo_ta_canh || '').trim();
	const anh = coMoTa ? promptAnh(p, d, x) : '';
	if (anh) fs.writeFileSync(path.join(p.thuMuc, 'prompt', `clip${d.ma_clip}_anh.txt`), anh);
	fs.writeFileSync(path.join(p.thuMuc, 'prompt', `clip${d.ma_clip}_video.txt`), video);
	datChon({ phim: p.ma, clip: d.ma_clip });
	const tc = anhThamChieu(p, d, x);
	const ds = tc.co.map((t) => tep(path.join(p.thuMuc, 'anh', t), `Tham chiếu: ${t}`));
	const dau = [`Clip ${d.ma_clip}, phim ${p.ma}.`, tc.co.length ? `Đính kèm ${tc.co.length} ảnh ở trên khi tạo ảnh.` : 'Clip này chưa có ảnh tham chiếu.'];
	if (tc.thieu.length) dau.push(`Thiếu trong thư mục anh: ${tc.thieu.join(', ')}.`);
	const nd = [...ds, chu(dau.join('\n') + canhBao(d))];
	if (anh) nd.push(chu(`PROMPT ẢNH (ChatGPT) ↓`), chu(anh));
	else nd.push(chu('Clip này không có mô tả cảnh nên không soạn prompt ảnh.'));
	nd.push(chu('PROMPT VIDEO (Gemini) ↓'), chu(video));
	tin(...nd);
}

function lenhClip(ma, so) {
	const p = moPhim(ma);
	const d = dongClip(p, so);
	const x = duLieuClip(p, d);
	if (!fs.existsSync(tepAnh(p, so))) loi(`Clip ${d.ma_clip} chưa có ảnh K${d.ma_clip}. Gõ /prompt ${Number(so)} để tạo ảnh trước.`);
	datChon({ phim: p.ma, clip: d.ma_clip });
	tin(tep(tepAnh(p, so), `K${d.ma_clip}.png, phim ${p.ma}. Prompt ở tin kế tiếp. Có video thì gửi lại vào đây.`), chu(promptVideo(p, d, x)));
}

function chay(lenh, args) { return spawnSync(lenh, args, { encoding: 'utf8', maxBuffer: 1 << 25 }); }

function kiemTraVideo(tep_, thuMucRa, ten) {
	const r = chay('ffprobe', ['-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height', '-of', 'json', tep_]);
	const info = docChuoi(r.stdout);
	if (r.error || !info || !info.format) return null;
	const v = (info.streams || []).find((s) => s.codec_type === 'video') || {};
	const coTieng = (info.streams || []).some((s) => s.codec_type === 'audio');
	const dai = parseFloat(info.format.duration);
	fs.mkdirSync(thuMucRa, { recursive: true });
	const anhTQ = path.join(thuMucRa, `${ten}.jpg`);
	const tq = chay('ffmpeg', ['-y', '-v', 'error', '-i', tep_, '-vf', 'fps=2,scale=160:-1,tile=10x2', '-frames:v', '1', anhTQ]);
	const canh = chay('ffmpeg', ['-v', 'info', '-i', tep_, '-vf', "select='gt(scene,0.2)',showinfo", '-f', 'null', '-']);
	const moc = [...String(canh.stderr).matchAll(/pts_time:([\d.]+)/g)].map((m) => +m[1]);
	// So dai tren cung cua khung dau va cuoi: nen thuong dung yen nen gia tri thap goi y may troi.
	const ss = chay('ffmpeg', ['-v', 'info', '-i', tep_, '-ss', String(Math.max(dai - 0.2, 0)), '-i', tep_, '-filter_complex', '[0:v]trim=end_frame=1,crop=iw:ih*0.15:0:0,setpts=PTS-STARTPTS[a];[1:v]trim=end_frame=1,crop=iw:ih*0.15:0:0,setpts=PTS-STARTPTS[b];[a][b]ssim', '-f', 'null', '-']);
	const m = String(ss.stderr).match(/All:([\d.]+)/);
	return { w: v.width, h: v.height, coTieng, dai, moc, ssim: m ? +m[1] : null, anhTQ: tq.status === 0 ? anhTQ : null };
}
function docChuoi(s) { try { return JSON.parse(s); } catch { return null; } }

function cat(tepCu, loai, ten) {
	if (!fs.existsSync(tepCu)) return;
	const cu = path.join(path.dirname(tepCu), '_cu');
	fs.mkdirSync(cu, { recursive: true });
	const moc = new Date().toISOString().replace(/[-:.TZ]/g, '').slice(0, 14);
	fs.renameSync(tepCu, path.join(cu, `${ten}_${moc}${path.extname(tepCu)}`));
}

function khungChuan(p, d) {
	const truoc = p.hang.filter((x) => x.dia_diem && boDau(x.dia_diem) === boDau(d.dia_diem) && x.ma_clip !== d.ma_clip && p.tt.anh[x.ma_clip] === 'dat' && fs.existsSync(tepAnh(p, x.ma_clip)));
	if (!truoc.length) return null;
	const so = Number(d.ma_clip);
	return truoc.sort((a, b) => Math.abs(Number(a.ma_clip) - so) - Math.abs(Number(b.ma_clip) - so))[0];
}

function nhan(ma, loai, soVao, tepTam) {
	const ch = chon();
	const so = soVao && soVao !== '-' ? soVao : ch.clip;
	const xoaTam = () => { try { fs.unlinkSync(tepTam); } catch {} };
	if (!so) { xoaTam(); loi(`Chưa biết ${loai === 'anh' ? 'ảnh' : 'video'} này của clip nào. Anh ghi chú thích, ví dụ ${loai === 'anh' ? 'K27' : 'clip27'}.`); }
	const p = moPhim(ma);
	const d = p.hang.find((x) => x.ma_clip === pad(so));
	if (!d) { xoaTam(); loi(`Phim ${p.ma} không có clip ${so}.`); }
	if (loai === 'anh') nhanAnh(p, d, tepTam, xoaTam);
	else nhanVideo(p, d, tepTam, xoaTam);
}

function nhanAnh(p, d, tepTam, xoaTam) {
	const dich = tepAnh(p, d.ma_clip);
	const moi = `${dich}.moi.png`;
	const r = chay('ffmpeg', ['-y', '-v', 'error', '-i', tepTam, '-frames:v', '1', '-update', '1', moi]);
	xoaTam();
	if (r.status !== 0) { try { fs.unlinkSync(moi); } catch {} loi('File gửi lên không phải ảnh đọc được. Anh gửi lại nhé.'); }
	cat(dich, 'anh', `K${d.ma_clip}`);
	fs.renameSync(moi, dich);
	p.tt.anh[d.ma_clip] = 'cho';
	p.luuTT();
	datChon({ phim: p.ma, clip: d.ma_clip });
	const ds = [];
	const k = khungChuan(p, d);
	if (k) ds.push(tep(tepAnh(p, k.ma_clip), `Khung chuẩn để so: K${k.ma_clip} (gần nhất, cùng địa điểm)`));
	else {
		const x = timTrong(p.bible.diaDiem, d.dia_diem);
		for (const t of (x && x.anhThamChieu) || []) if (fs.existsSync(path.join(p.thuMuc, 'anh', t))) ds.push(tep(path.join(p.thuMuc, 'anh', t), `Ảnh chuẩn bối cảnh: ${t}`));
	}
	tin(...ds, nut(`Đã nhận K${d.ma_clip}, phim ${p.ma}.\n${ds.length ? 'So với ảnh chuẩn ở trên:' : 'Chưa có khung chuẩn cùng địa điểm để so.'}\n\n${CHECKLIST_ANH.join('\n')}`, p.ma, 'anh', Number(d.ma_clip)));
}

function nhanVideo(p, d, tepTam, xoaTam) {
	const dich = tepVideo(p, d.ma_clip);
	const kt = kiemTraVideo(tepTam, path.join(p.thuMuc, 'video', '_kiemtra'), `clip${d.ma_clip}`);
	if (!kt) { xoaTam(); loi('File gửi lên không phải video đọc được. Anh gửi lại nhé.'); }
	cat(dich, 'video', `clip${d.ma_clip}`);
	fs.renameSync(tepTam, dich);
	p.tt.video[d.ma_clip] = 'cho';
	p.luuTT();
	datChon({ phim: p.ma, clip: null });
	const ghi = [`Đã nhận clip ${d.ma_clip}, phim ${p.ma}: ${kt.dai.toFixed(1)} giây, ${kt.w}x${kt.h}.`];
	const canh = [];
	if (kt.moc.length) canh.push(`Có ${kt.moc.length} điểm nghi cắt cảnh: ${kt.moc.map((t) => `${t.toFixed(1)}s`).join(', ')}.`);
	if (!kt.coTieng) canh.push('Video KHÔNG có tiếng, ghép sẽ lỗi.');
	if (kt.w !== 720 || kt.h !== 1280) canh.push('Kích thước khác 720x1280, phần cắt logo có thể lệch.');
	if (kt.ssim !== null && kt.ssim < 0.5) canh.push('Nền đầu và cuối clip khác nhiều, có thể máy bị trôi. Anh xem lại.');
	ghi.push(canh.length ? `Cần xem:\n- ${canh.join('\n- ')}` : 'Kỹ thuật ổn: không thấy cắt cảnh.');
	ghi.push('Mặt, trang phục, lời thoại vẫn cần mắt anh duyệt.');
	const ds = kt.anhTQ ? [anhXem(kt.anhTQ, `Clip ${d.ma_clip}: ảnh tổng quan`)] : [];
	tin(...ds, nut(ghi.join('\n\n'), p.ma, 'video', Number(d.ma_clip)));
}

function duyet(hanhDong, ma, loai, so) {
	const p = moPhim(ma);
	const d = dongClip(p, so);
	const dat = hanhDong === 'd';
	p.tt[loai][d.ma_clip] = dat ? 'dat' : 'lam_lai';
	p.luuTT();
	const ten = loai === 'anh' ? `Ảnh K${d.ma_clip}` : `Video clip ${d.ma_clip}`;
	if (!dat) {
		datChon({ phim: p.ma, clip: d.ma_clip });
		tin(chu(loai === 'anh'
			? `${ten}: làm lại. Khi sửa: "Giữ nguyên 100%… CHỈ thay…", 1-2 thay đổi mỗi lần, không đính kèm ảnh có bố cục khác. Sửa 2 lần chưa được thì mở chat mới.`
			: `${ten}: làm lại. Gõ /clip ${Number(so)} để lấy lại ảnh và prompt.`));
	}
	const cungPhan = p.hang.filter((x) => x.phan === d.phan);
	const conThieu = cungPhan.filter((x) => p.tt.video[x.ma_clip] !== 'dat');
	const them = loai === 'video' && !conThieu.length ? `\nPhần ${d.phan} đã đủ video đạt. Gõ /ghep ${d.phan} để ghép.` : '';
	tin(chu(`${ten}: đã duyệt.${them}`));
}

function tienDo(ma) {
	const p = moPhim(ma);
	if (!p.hang.length) tin(chu(`Phim ${p.ma} chưa có clip nào trong kichban.xlsx.`));
	const nhan_ = { dat: 'đạt', cho: 'chờ duyệt', lam_lai: 'làm lại' };
	const nhom = (loai, d, co) => (co ? nhan_[p.tt[loai][d.ma_clip]] || 'chờ duyệt' : (p.tt[loai][d.ma_clip] === 'lam_lai' ? 'làm lại' : 'chưa làm'));
	const dong = [];
	let phanTruoc = null;
	let datAnh = 0;
	let datVid = 0;
	for (const d of p.hang) {
		if (d.phan !== phanTruoc) { dong.push(`\nPhần ${d.phan}`); phanTruoc = d.phan; }
		const a = nhom('anh', d, fs.existsSync(tepAnh(p, d.ma_clip)));
		const v = nhom('video', d, fs.existsSync(tepVideo(p, d.ma_clip)));
		if (a === 'đạt') datAnh++;
		if (v === 'đạt') datVid++;
		dong.push(`${d.ma_clip}: ảnh ${a} | video ${v}`);
	}
	tin(chu(`Tiến độ phim ${p.ma}: ảnh đạt ${datAnh}/${p.hang.length}, video đạt ${datVid}/${p.hang.length}\n${dong.join('\n')}`));
}

function ghep(ma, phanVao) {
	const p = moPhim(ma);
	const phan = parseInt(phanVao, 10);
	const hang = p.hang.filter((d) => d.phan === phan);
	if (!hang.length) xong({ ok: false, message: `Phim ${p.ma} không có Phần ${phanVao}.` });
	const dsTep = hang.map((d) => tepVideo(p, d.ma_clip));
	const thieu = hang.filter((d, i) => !fs.existsSync(dsTep[i])).map((d) => Number(d.ma_clip));
	if (thieu.length) xong({ ok: false, message: `Phần ${phan} còn thiếu clip: ${thieu.join(', ')}. Chưa ghép.` });
	const g = p.bible.ghep || {};
	const XFADE = g.xfade ?? 0.4;
	const FADE = g.fade ?? 0.6;
	const CAT = g.catLogo || 'scale=822:1460,crop=720:1280:51:0';
	const dai = dsTep.map((t) => {
		const r = chay('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', t]);
		const v = parseFloat(r.stdout);
		if (r.error || !isFinite(v)) xong({ ok: false, message: `Không đọc được ${path.basename(t)}.` });
		return v;
	});
	const n = dsTep.length;
	const loc = [];
	for (let i = 0; i < n; i++) {
		loc.push(`[${i}:v]${CAT},fps=24,format=yuv420p,setsar=1,settb=AVTB[v${i}]`);
		loc.push(`[${i}:a]aresample=48000,asetpts=PTS-STARTPTS[a${i}]`);
	}
	let v = 'v0';
	let a = 'a0';
	let moc = 0;
	for (let i = 1; i < n; i++) {
		moc += dai[i - 1] - XFADE;
		loc.push(`[${v}][v${i}]xfade=transition=fade:duration=${XFADE}:offset=${moc.toFixed(6)}[x${i}]`);
		loc.push(`[${a}][a${i}]acrossfade=d=${XFADE}[y${i}]`);
		v = `x${i}`;
		a = `y${i}`;
	}
	const tong = moc + dai[n - 1];
	const tat = (tong - 0.66).toFixed(3);
	// Ban dang TikTok 1080x1920 crf 17 + chuan am luong; ban xem thu 720x1280 crf 20 (theo skill lam-phim-hoat-hinh-ai)
	loc.push(`[${v}]fade=t=in:st=0:d=${FADE},fade=t=out:st=${tat}:d=${FADE},split=2[vd0][vx0]`);
	loc.push('[vd0]scale=1080:1920:flags=lanczos,setsar=1[vd]');
	loc.push('[vx0]scale=720:1280,setsar=1[vx]');
	loc.push(`[${a}]afade=t=in:st=0:d=${FADE},afade=t=out:st=${tat}:d=${FADE},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,asplit=2[ad][ax]`);
	fs.mkdirSync(path.join(p.thuMuc, 'ghep'), { recursive: true });
	let ver = 1;
	const ten = (x, duoi = '') => path.join(p.thuMuc, 'ghep', `Phan${phan}_v${x}${duoi}.mp4`);
	while (fs.existsSync(ten(ver))) ver++;
	const ra = ten(ver);
	const raXem = ten(ver, '_xemthu');
	const args = ['-y', '-v', 'error'];
	for (const t of dsTep) args.push('-i', t);
	const am = ['-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart'];
	args.push('-filter_complex', loc.join(';'),
		'-map', '[vd]', '-map', '[ad]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', ...am, ra,
		'-map', '[vx]', '-map', '[ax]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', ...am, raXem);
	const r = chay('ffmpeg', args);
	if (r.error || r.status !== 0) {
		for (const f of [ra, raXem]) try { fs.unlinkSync(f); } catch {}
		xong({ ok: false, message: `Ghép Phần ${phan} bị lỗi: ${r.error ? r.error.message : String(r.stderr).slice(-300)}` });
	}
	const mb = (f) => +(fs.statSync(f).size / 1048576).toFixed(1);
	const mbDang = mb(ra);
	const chuaDuyet = hang.filter((d) => p.tt.video[d.ma_clip] !== 'dat').map((d) => Number(d.ma_clip));
	const kq = { ok: true, thoiLuong: +tong.toFixed(1), chuaDuyet };
	if (mbDang <= GIOI_HAN_TELEGRAM_MB) {
		// Gui thang ban dang: anh tai tu Telegram ve dien thoai la dang duoc
		xong({ ...kq, file: ra.replace(/\\/g, '/'), tenFile: `${path.basename(ra)} (bản đăng 1080×1920)`, sizeMB: mbDang });
	}
	const mbXem = mb(raXem);
	if (mbXem > GIOI_HAN_TELEGRAM_MB) xong({ ok: false, message: `Đã ghép xong ${path.basename(ra)} (${mbDang} MB) nhưng quá giới hạn 50 MB của Telegram. File nằm trong XuongPhim\\${p.ma}\\ghep.` });
	xong({ ...kq, file: raXem.replace(/\\/g, '/'), tenFile: `${path.basename(raXem)} (bản xem thử; bản đăng ${mbDang} MB > 50 MB nằm trong XuongPhim\\${p.ma}\\ghep)`, sizeMB: mbXem });
}

// Du lieu cho trang web tren may (web.js). Chi doc, khong doi gi.
function duLieuWeb(maVao) {
	const ds = fs.existsSync(KHO) ? fs.readdirSync(KHO).filter((t) => fs.existsSync(path.join(KHO, t, 'bible.json'))) : [];
	const ma = maVao && maVao !== '-' ? maVao : chon().phim;
	if (!ds.length || !ma || !ds.includes(ma)) xong({ ok: true, dsPhim: ds, phim: null });
	const p = moPhim(ma);
	const clips = p.hang.map((d) => ({
		ma_clip: d.ma_clip, phan: d.phan, dia_diem: d.dia_diem || '', nhan_vat: d.nhan_vat || '',
		mo_ta_canh: d.mo_ta_canh || '', thoai: d.thoai || '',
		coAnh: fs.existsSync(tepAnh(p, d.ma_clip)), coVideo: fs.existsSync(tepVideo(p, d.ma_clip)),
		ttAnh: p.tt.anh[d.ma_clip] || '', ttVideo: p.tt.video[d.ma_clip] || '',
	}));
	const thuGhep = path.join(p.thuMuc, 'ghep');
	const ghepCo = fs.existsSync(thuGhep) ? fs.readdirSync(thuGhep).filter((f) => f.toLowerCase().endsWith('.mp4')).sort() : [];
	xong({ ok: true, dsPhim: ds, phim: {
		ma: p.ma, ten: p.bible.ten || '', clips, ghep: ghepCo,
		phan: [...new Set(clips.map((c) => c.phan))].sort((a, b) => a - b),
	} });
}

// ---- Vao chuong trinh ----
function main() {
	const [ma, lenh, a, b, c, e] = process.argv.slice(2);
	MA_KQ = String(ma || 'tam').replace(/\W/g, '') || 'tam';
	fs.mkdirSync(THU_MUC_KQ, { recursive: true });
	const cu = Date.now() - 86400000;
	for (const f of fs.readdirSync(THU_MUC_KQ)) {
		const t = path.join(THU_MUC_KQ, f);
		try { if (fs.statSync(t).mtimeMs < cu) fs.unlinkSync(t); } catch {}
	}
	if (lenh === 'phimmoi') return phimMoi(a);
	if (lenh === 'dsphim') return dsPhim();
	if (lenh === 'phim') return chonPhim(a);
	if (lenh === 'prompt') return lenhPrompt(a, b);
	if (lenh === 'clip') return lenhClip(a, b);
	if (lenh === 'tiendo') return tienDo(a);
	if (lenh === 'nhan') return nhan(a, b, c, e);
	if (lenh === 'duyet') return duyet(a, b, c, e);
	if (lenh === 'ghep') return ghep(a, b);
	if (lenh === 'dulieu') return duLieuWeb(a);
	loi('Lệnh không hợp lệ.');
}

// Con lenh chay trong n8n phai luon de lai ket qua, ke ca khi loi bat ngo.
try { main(); } catch (err) { loi(`Có lỗi khi xử lý: ${err.message}`); }
