// Sinh file JSON cho 2 workflow de nhap vao n8n. Khong dong vao credential da luu.
// Dung: node tao_workflow.js <thu muc goc> <thu muc ra>
const fs = require('fs');
const path = require('path');

const GOC = (process.argv[2] || 'C:/Users/Admin/Pictures').replace(/\\/g, '/');
const RA = process.argv[3] || path.join(__dirname, 'nhap_n8n');

const CRED = { id: process.env.XV_CRED_ID || 'XuongVideoTele01', name: process.env.XV_CRED_NAME || 'Telegram Xuong Video' };
const WF_BOT = 'XuongVideoBot001';
const WF_GHEP = 'XuongVideoGhep01';
const telegramCred = { telegramApi: CRED };
const ENGINE = `${GOC}/XuongVideo/xuong.js`;
const KQ = `=${GOC}/XuongVideo/_kq/{{ $execution.id }}.json`;
const TAM = `${GOC}/XuongVideo/_tam/{{ $execution.id }}.bin`;

const node = (name, type, typeVersion, position, parameters, extra = {}) => ({
	id: Buffer.from(name).toString('hex').padEnd(32, '0').slice(0, 32),
	name, type, typeVersion, position, parameters, ...extra,
});
const tg = (name, position, parameters) =>
	node(name, 'n8n-nodes-base.telegram', 1.2, position, parameters, { credentials: telegramCred });
const noi = (...dich) => dich.map((d) => ({ node: d, type: 'main', index: 0 }));
const PL = (f) => `$('Phân loại').first().json.${f}`;
const TT = (f) => `$('Tách tin').item.json.${f}`;
// n8n mac dinh gui Markdown, gap dau _ hay * trong prompt la Telegram tu choi. Dung HTML va thoat ky tu.
const khongKy = { appendAttribution: false, parse_mode: 'HTML' };
const thoat = (f) => `={{ String(${f}).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;') }}`;

const phanLoai = String.raw`
const u = $input.first().json;
const s = $getWorkflowStaticData('global');
const ra = (route, chatId, extra) => [{ json: { route, chatId, ...extra } }];
const MA = /^[A-Za-z0-9_]{1,30}$/;
const SO = /^\d{1,4}$/;
const HD = 'Lệnh dùng được:\n/phimmoi Tap2 - tạo phim mới\n/dsphim - danh sách phim\n/phim Tap2 - chọn phim đang làm\n/prompt 27 - prompt ảnh, prompt video, ảnh tham chiếu\n/clip 27 - ảnh K và prompt video\n/tiendo - bảng tiến độ\n/ghep 5 - ghép Phần 5\n\nGửi ảnh với chú thích K27, gửi video với chú thích clip27. Bot kiểm tra rồi hiện nút Duyệt / Làm lại.';

if (u.callback_query) {
  const q = u.callback_query;
  if (!s.chuBot || !q.from || q.from.id !== s.chuBot || !q.message) return [];
  const m = String(q.data || '').match(/^([dl])\|([A-Za-z0-9_]{1,30})\|(anh|video)\|(\d{1,4})$/);
  if (!m) return [];
  return ra(4, q.message.chat.id, { queryId: q.id, lenh: 'duyet ' + m[1] + ' ' + m[2] + ' ' + m[3] + ' ' + m[4] });
}

const msg = u.message;
if (!msg || !msg.chat || msg.chat.type !== 'private') return [];
const chatId = msg.chat.id;
if (!s.chuBot) {
  s.chuBot = chatId;
  return ra(0, chatId, { reply: 'Đã khoá bot cho riêng anh. Người khác nhắn sẽ không được trả lời.\n\n' + HD });
}
if (s.chuBot !== chatId) return [];

const doc = msg.document;
const video = msg.video || (doc && /^video\//.test(doc.mime_type || '') ? doc : null);
const anh = msg.photo ? msg.photo[msg.photo.length - 1] : (doc && /^image\//.test(doc.mime_type || '') ? doc : null);
const tep = video || anh;
if (tep) {
  if ((tep.file_size || 0) > 20 * 1048576) return ra(0, chatId, { reply: 'File quá 20 MB, bot không tải về được. Anh chép thẳng vào thư mục của phim nhé.' });
  const cap = (msg.caption || '').trim().split(/\s+/).filter(Boolean);
  const cuoi = cap.join(' ').match(/(\d{1,4})\s*$/);
  const dau = cap.length > 1 && !/^(k|clip)\d*$/i.test(cap[0]) && MA.test(cap[0]) ? cap[0] : '-';
  return ra(2, chatId, { fileId: tep.file_id, lenh: 'nhan ' + dau + ' ' + (video ? 'video' : 'anh') + ' ' + (cuoi ? cuoi[1] : '-') });
}

const t = (msg.text || '').trim().split(/\s+/);
const lenh = t[0].toLowerCase().replace(/@\w+$/, '');
const a = t.slice(1);
const haiThamSo = (ten) => {
  if (a.length === 1 && SO.test(a[0])) return ten + ' - ' + a[0];
  if (a.length === 2 && MA.test(a[0]) && SO.test(a[1])) return ten + ' ' + a[0] + ' ' + a[1];
  return null;
};

if (lenh === '/phimmoi' && a.length === 1 && MA.test(a[0])) return ra(1, chatId, { lenh: 'phimmoi ' + a[0] });
if (lenh === '/phim' && a.length === 1 && MA.test(a[0])) return ra(1, chatId, { lenh: 'phim ' + a[0] });
if (lenh === '/dsphim') return ra(1, chatId, { lenh: 'dsphim' });
if (lenh === '/tiendo' && a.length <= 1 && (!a[0] || MA.test(a[0]))) return ra(1, chatId, { lenh: 'tiendo ' + (a[0] || '-') });
if (lenh === '/prompt' || lenh === '/clip') {
  const l = haiThamSo(lenh.slice(1));
  if (l) return ra(1, chatId, { lenh: l });
}
if (lenh === '/ghep') {
  const l = haiThamSo('ghep');
  if (l) return ra(3, chatId, { lenh: l, reply: 'Đang ghép, anh chờ khoảng 1-2 phút.' });
}
return ra(0, chatId, { reply: HD });
`.trim();

const tachTin = `
const kq = $input.first().json.data;
const chatId = ${PL('chatId')};
const R = { tep: 0, anh: 1, chu: 2, nut: 3 };
return (kq.tin || []).map((t) => ({ json: { ...t, chatId, route: R[t.loai] } }));
`.trim();

const bot = {
	id: WF_BOT,
	name: 'Xưởng Video - 1. Bot Telegram',
	active: false,
	settings: { executionOrder: 'v1' },
	nodes: [
		node('Telegram Long Poll', 'CUSTOM.telegramLongPoll', 1, [0, 300], {}, { credentials: telegramCred }),
		node('Phân loại', 'n8n-nodes-base.code', 2, [220, 300], { jsCode: phanLoai }),
		node('Rẽ nhánh', 'n8n-nodes-base.switch', 3.2, [440, 300], { mode: 'expression', numberOutputs: 5, output: '={{ $json.route }}' }),
		tg('Trả lời', [680, 0], { resource: 'message', operation: 'sendMessage', chatId: '={{ $json.chatId }}', text: thoat('$json.reply'), additionalFields: khongKy }),
		tg('Đóng nút', [680, 720], { resource: 'callback', operation: 'answerQuery', queryId: `={{ ${PL('queryId')} }}`, additionalFields: {} }),
		node('Chạy lệnh', 'n8n-nodes-base.executeCommand', 1, [900, 180], { command: `=node "${ENGINE}" {{ $execution.id }} {{ ${PL('lenh')} }}` }),
		tg('Tải file', [680, 360], { resource: 'file', operation: 'get', fileId: `={{ ${PL('fileId')} }}`, download: true, additionalFields: {} }),
		node('Lưu tạm', 'n8n-nodes-base.readWriteFile', 1.1, [900, 360], { operation: 'write', fileName: `=${TAM}`, dataPropertyName: 'data', options: {} }),
		node('Xử lý file', 'n8n-nodes-base.executeCommand', 1, [1120, 360], { command: `=node "${ENGINE}" {{ $execution.id }} {{ ${PL('lenh')} }} "${TAM}"` }),
		node('Mở kết quả', 'n8n-nodes-base.readWriteFile', 1.1, [1340, 260], { operation: 'read', fileSelector: KQ, options: {} }),
		node('Giải mã', 'n8n-nodes-base.extractFromFile', 1.1, [1560, 260], { operation: 'fromJson', binaryPropertyName: 'data', options: {} }),
		node('Tách tin', 'n8n-nodes-base.code', 2, [1780, 260], { jsCode: tachTin }),
		node('Loại tin', 'n8n-nodes-base.switch', 3.2, [2000, 260], { mode: 'expression', numberOutputs: 4, output: '={{ $json.route }}' }),
		node('Đọc tệp', 'n8n-nodes-base.readWriteFile', 1.1, [2240, 40], { operation: 'read', fileSelector: '={{ $json.duongDan }}', options: {} }),
		tg('Gửi tệp', [2460, 40], { resource: 'message', operation: 'sendDocument', chatId: `={{ ${TT('chatId')} }}`, binaryData: true, binaryPropertyName: 'data', additionalFields: { caption: `={{ ${TT('caption')} }}` } }),
		node('Đọc ảnh xem', 'n8n-nodes-base.readWriteFile', 1.1, [2240, 200], { operation: 'read', fileSelector: '={{ $json.duongDan }}', options: {} }),
		tg('Gửi ảnh xem', [2460, 200], { resource: 'message', operation: 'sendPhoto', chatId: `={{ ${TT('chatId')} }}`, binaryData: true, binaryPropertyName: 'data', additionalFields: { caption: `={{ ${TT('caption')} }}` } }),
		tg('Gửi chữ', [2240, 360], { resource: 'message', operation: 'sendMessage', chatId: '={{ $json.chatId }}', text: thoat('$json.text'), additionalFields: khongKy }),
		tg('Gửi nút duyệt', [2240, 520], {
			resource: 'message', operation: 'sendMessage', chatId: '={{ $json.chatId }}', text: thoat('$json.text'),
			replyMarkup: 'inlineKeyboard',
			inlineKeyboard: { rows: [{ row: { buttons: [
				{ text: 'Duyệt', additionalFields: { callback_data: '={{ $json.duyet }}' } },
				{ text: 'Làm lại', additionalFields: { callback_data: '={{ $json.lamLai }}' } },
			] } }] },
			additionalFields: khongKy,
		}),
		tg('Báo đang ghép', [680, 540], { resource: 'message', operation: 'sendMessage', chatId: '={{ $json.chatId }}', text: thoat('$json.reply'), additionalFields: khongKy }),
		node('Chạy workflow ghép', 'n8n-nodes-base.executeWorkflow', 1.2, [900, 620], {
			source: 'database',
			workflowId: { __rl: true, value: WF_GHEP, mode: 'id' },
			workflowInputs: { mappingMode: 'defineBelow', value: {}, matchingColumns: [], schema: [], attemptToConvertTypes: false, convertFieldsToString: true },
			mode: 'once',
			options: { waitForSubWorkflow: false },
		}),
	],
	connections: {
		'Telegram Long Poll': { main: [noi('Phân loại')] },
		'Phân loại': { main: [noi('Rẽ nhánh')] },
		'Rẽ nhánh': { main: [noi('Trả lời'), noi('Chạy lệnh'), noi('Tải file'), noi('Báo đang ghép', 'Chạy workflow ghép'), noi('Đóng nút')] },
		'Đóng nút': { main: [noi('Chạy lệnh')] },
		'Tải file': { main: [noi('Lưu tạm')] },
		'Lưu tạm': { main: [noi('Xử lý file')] },
		'Chạy lệnh': { main: [noi('Mở kết quả')] },
		'Xử lý file': { main: [noi('Mở kết quả')] },
		'Mở kết quả': { main: [noi('Giải mã')] },
		'Giải mã': { main: [noi('Tách tin')] },
		'Tách tin': { main: [noi('Loại tin')] },
		'Loại tin': { main: [noi('Đọc tệp'), noi('Đọc ảnh xem'), noi('Gửi chữ'), noi('Gửi nút duyệt')] },
		'Đọc tệp': { main: [noi('Gửi tệp')] },
		'Đọc ảnh xem': { main: [noi('Gửi ảnh xem')] },
	},
};

const VAO = `$('Nhận lệnh ghép').first().json`;
const KQG = `$('Đọc kết quả').first().json`;
const ghep = {
	id: WF_GHEP,
	name: 'Xưởng Video - 2. Ghép phần',
	active: false,
	settings: { executionOrder: 'v1' },
	nodes: [
		node('Nhận lệnh ghép', 'n8n-nodes-base.executeWorkflowTrigger', 1.1, [0, 300], { inputSource: 'passthrough' }),
		node('Chạy ffmpeg', 'n8n-nodes-base.executeCommand', 1, [220, 300], { command: `=node "${ENGINE}" {{ $execution.id }} {{ $json.lenh }}` }),
		node('Mở file kết quả', 'n8n-nodes-base.readWriteFile', 1.1, [330, 300], { operation: 'read', fileSelector: KQ, options: {} }),
		node('Giải mã kết quả', 'n8n-nodes-base.extractFromFile', 1.1, [400, 300], { operation: 'fromJson', binaryPropertyName: 'data', options: {} }),
		node('Đọc kết quả', 'n8n-nodes-base.code', 2, [440, 300], { jsCode: 'const kq = $input.first().json.data;\nreturn [{ json: { ...kq, route: kq.ok ? 0 : 1 } }];' }),
		node('Thành công?', 'n8n-nodes-base.switch', 3.2, [660, 300], { mode: 'expression', numberOutputs: 2, output: '={{ $json.route }}' }),
		node('Đọc video đã ghép', 'n8n-nodes-base.readWriteFile', 1.1, [900, 200], { operation: 'read', fileSelector: '={{ $json.file }}', options: {} }),
		tg('Gửi video duyệt', [1120, 200], { resource: 'message', operation: 'sendVideo', chatId: `={{ ${VAO}.chatId }}`, binaryData: true, binaryPropertyName: 'data', additionalFields: { caption: `={{ ${KQG}.tenFile + ' - ' + ${KQG}.sizeMB + ' MB, ' + ${KQG}.thoiLuong + ' giây' + (${KQG}.chuaDuyet.length ? '. Chưa duyệt clip: ' + ${KQG}.chuaDuyet.join(', ') : '') }}` } }),
		tg('Báo lỗi', [900, 400], { resource: 'message', operation: 'sendMessage', chatId: `={{ ${VAO}.chatId }}`, text: thoat('$json.message'), additionalFields: khongKy }),
	],
	connections: {
		'Nhận lệnh ghép': { main: [noi('Chạy ffmpeg')] },
		'Chạy ffmpeg': { main: [noi('Mở file kết quả')] },
		'Mở file kết quả': { main: [noi('Giải mã kết quả')] },
		'Giải mã kết quả': { main: [noi('Đọc kết quả')] },
		'Đọc kết quả': { main: [noi('Thành công?')] },
		'Thành công?': { main: [noi('Đọc video đã ghép'), noi('Báo lỗi')] },
		'Đọc video đã ghép': { main: [noi('Gửi video duyệt')] },
	},
};

fs.mkdirSync(RA, { recursive: true });
fs.mkdirSync(path.join(GOC, 'XuongVideo', '_tam'), { recursive: true });
fs.writeFileSync(path.join(RA, 'wf_bot.json'), JSON.stringify(bot, null, 1));
fs.writeFileSync(path.join(RA, 'wf_ghep.json'), JSON.stringify(ghep, null, 1));
console.log('Da tao file trong', RA);
