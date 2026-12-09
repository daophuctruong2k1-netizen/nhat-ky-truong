#!/usr/bin/env node
/*
 chamclip.js — Chấm ảnh/video bằng API Claude (WF7)
 Dùng: node chamclip.js <MaPhim> <MaClip>
 Ví dụ: node chamclip.js TiemVangCoBay T1-C19

 Việc nó làm:
  1. Đọc bible.json của phim + dòng kịch bản của clip
  2. Trích 6 khung hình đều nhau từ video (ffmpeg)
  3. Gửi 6 khung + luật phim lên API Claude, bắt chấm ĐẠT / CHƯA ĐẠT theo từng mục
  4. In kết quả + chi phí thật của lượt gọi

 Chi phí: ~0,02-0,04 US$ mỗi clip (Sonnet 5.5). Trừ vào $100 tín dụng gói Max.
*/

const fs = require('fs');
const path = require('path');
const os = require('os');
const { execFileSync } = require('child_process');

const GOC = 'C:\\Users\\Admin\\Pictures';
const FILE_KHOA = path.join(GOC, 'XuongVideo', 'api_key_claude.txt');
const MODEL = 'claude-sonnet-5-5';
// Giá Sonnet 5.5 (US$ / 1 triệu token) — chỉ để ước tính chi phí in ra màn hình
const GIA_VAO = 3.0, GIA_RA = 15.0;

function layKhoa() {
  if (!fs.existsSync(FILE_KHOA)) {
    throw new Error('Khong thay file khoa API: ' + FILE_KHOA);
  }
  const m = fs.readFileSync(FILE_KHOA, 'utf8').match(/sk-ant-[A-Za-z0-9_\-]+/);
  if (!m) throw new Error('File khoa API chua co khoa (can chuoi bat dau sk-ant-)');
  return m[0];
}

function ffmpeg(args) {
  return execFileSync('ffmpeg', args, { stdio: ['ignore', 'pipe', 'pipe'] });
}

function thoiLuong(video) {
  const out = execFileSync('ffprobe', [
    '-v', 'error', '-show_entries', 'format=duration',
    '-of', 'default=noprint_wrappers=1:nokey=1', video
  ]).toString().trim();
  return parseFloat(out);
}

function trichKhung(video, thuMuc, soKhung) {
  fs.mkdirSync(thuMuc, { recursive: true });
  const dai = thoiLuong(video);
  const anh = [];
  for (let i = 0; i < soKhung; i++) {
    const t = (dai * (i + 0.5)) / soKhung;
    const ra = path.join(thuMuc, `k${i}.jpg`);
    ffmpeg(['-y', '-ss', t.toFixed(2), '-i', video, '-frames:v', '1',
            '-vf', 'scale=512:-1', '-q:v', '4', ra]);
    anh.push({ giay: t.toFixed(1), file: ra });
  }
  return anh;
}

async function goiAPI(khoa, noiDung) {
  const res = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: {
      'x-api-key': khoa,
      'anthropic-version': '2023-06-01',
      'content-type': 'application/json'
    },
    body: JSON.stringify({
      model: MODEL,
      max_tokens: 2000,
      messages: [{ role: 'user', content: noiDung }]
    })
  });
  const data = await res.json();
  if (data.type === 'error') throw new Error(data.error.message);
  return data;
}

async function main() {
  const [maPhim, maClip] = process.argv.slice(2);
  if (!maPhim || !maClip) {
    console.log('Dung: node chamclip.js <MaPhim> <MaClip>');
    console.log('Vi du: node chamclip.js TiemVangCoBay T1-C19');
    process.exit(1);
  }

  const thuMucPhim = path.join(GOC, 'XuongPhim', maPhim);
  const video = path.join(thuMucPhim, 'video', maClip + '.mp4');
  if (!fs.existsSync(video)) throw new Error('Khong thay video: ' + video);

  const bible = fs.readFileSync(path.join(thuMucPhim, 'bible.json'), 'utf8');

  // Prompt video đã dùng (nếu có) để biết kịch bản định làm gì
  const filePrompt = path.join(thuMucPhim, 'prompt', maClip + '_video.txt');
  const promptDaDung = fs.existsSync(filePrompt)
    ? fs.readFileSync(filePrompt, 'utf8').slice(0, 3000)
    : '(khong co file prompt)';

  console.log('Dang trich khung hinh...');
  const tam = fs.mkdtempSync(path.join(os.tmpdir(), 'cham-'));
  const anh = trichKhung(video, tam, 6);

  const noiDung = [];
  noiDung.push({
    type: 'text',
    text:
`Ban la nguoi kiem duyet phim hoat hinh 3D cua xuong phim. Soi 6 khung hinh trich deu nhau tu mot clip 10 giay va cham DAT / CHUA DAT.

=== LUAT PHIM (bible.json) ===
${bible}

=== PROMPT DA DUNG DE DUNG CLIP NAY ===
${promptDaDung}

=== VIEC CUA BAN ===
Soi 6 khung hinh duoi day (theo thu tu thoi gian) va cham tung muc:
1. SO NGUOI: dung so nguoi theo kich ban? Co nguoi la, nguoi bi nhan ban (clone), nguoi bi cat doi khong?
2. NHAN VAT: mat, toc, trang phuc co giu nguyen giua cac khung khong? Co ai bi doi do cho nhau khong?
3. BOI CANH: dia diem, do vat, bien hieu co giu nguyen khong? Co do vat bi lo lung, sai ti le khong?
4. MAY QUAY: khung dau va khung cuoi co trung khit khong (may phai dung yen hoan toan)?
5. CHU CHAY LEN HINH: co phu de, chu, watermark nao bi chay len hinh khong? (TUYET DOI khong duoc co)
6. HOP LY: bong do, anh sang, ti le nguoi va do vat co that khong?

=== CACH TRA LOI ===
Tra loi bang TIENG VIET, ngan gon, dung dang:
KET LUAN: DAT  (hoac: CHUA DAT)
Roi liet ke 6 muc tren, moi muc mot dong: "1. SO NGUOI: dat" hoac "1. SO NGUOI: chua dat - <loi gi, o khung giay nao>".
Cuoi cung, neu CHUA DAT thi them dong "CACH SUA: <viet lai cau nao trong prompt>".
Khong viet gi them.`
  });

  for (const a of anh) {
    noiDung.push({ type: 'text', text: `Khung o giay ${a.giay}:` });
    noiDung.push({
      type: 'image',
      source: {
        type: 'base64',
        media_type: 'image/jpeg',
        data: fs.readFileSync(a.file).toString('base64')
      }
    });
  }

  console.log('Dang goi API Claude (' + MODEL + ')...\n');
  const kq = await goiAPI(layKhoa(), noiDung);

  const chu = kq.content.filter(c => c.type === 'text').map(c => c.text).join('\n');
  console.log(chu);

  const u = kq.usage;
  const tien = (u.input_tokens / 1e6) * GIA_VAO + (u.output_tokens / 1e6) * GIA_RA;
  console.log('\n--- Chi phi luot nay ---');
  console.log(`Token vao: ${u.input_tokens}, token ra: ${u.output_tokens}`);
  console.log(`Uoc tinh: ${tien.toFixed(4)} US$`);

  fs.rmSync(tam, { recursive: true, force: true });
}

main().catch(e => { console.error('LOI: ' + e.message); process.exit(1); });
