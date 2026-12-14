// Chia tai: mot nua lenh chay bang TOKEN goi thang (gia goi Max), mot nua chay bang API ($100 tin dung).
// Anh Truong yeu cau 09/12/2026.
//
// Cach dung trong chat.js:
//   const nguon = require('C:/Users/Admin/Pictures/XuongVideo/nguon_token.js');
//   const { env, ten } = nguon.chon();
//   const p = spawn(CLAUDE, args, { cwd: GOC, windowsHide: true, env });
//
// nguon.chon() tu luan phien: lan 1 token, lan 2 api, lan 3 token...
// Dem luu o XuongVideo\_dem_nguon.json de hai phong agent chia chung, khong bi lech.

const fs = require('fs');
const path = require('path');

const FILE_DEM = 'C:\\Users\\Admin\\Pictures\\XuongVideo\\_dem_nguon.json';
const FILE_CHE_DO = 'C:/Users/Admin/Pictures/XuongVideo/_che_do_nguon.json';
const FILE_KHOA = 'C:\\Users\\Admin\\Pictures\\XuongVideo\\api_key_claude.txt';

function docKhoa() {
  try {
    const t = fs.readFileSync(FILE_KHOA, 'utf8');
    const m = t.match(/sk-ant-[A-Za-z0-9_\-]+/);
    return m ? m[0] : null;
  } catch (e) { return null; }
}

function docDem() {
  try { return JSON.parse(fs.readFileSync(FILE_DEM, 'utf8')); }
  catch (e) { return { lan: 0, token: 0, api: 0 }; }
}

function ghiDem(d) {
  try { fs.writeFileSync(FILE_DEM, JSON.stringify(d, null, 2)); } catch (e) {}
}

// Chon nguon cho lenh tiep theo. Tra ve { env, ten }.
function chon() {
  const d = docDem();
  const khoa = docKhoa();
  const env = Object.assign({}, process.env);

  // Khong co khoa API thi luon dung token, khong de hong viec.
  if (!khoa) {
    d.lan++; d.token++; ghiDem(d);
    return { env, ten: 'token', ghiChu: 'khong tim thay khoa API, dung token' };
  }

  // Che do 100% API trong MOT NGAY (anh Truong yeu cau 10/12/2026): file _che_do_nguon.json
  // {"api100_ngay":"2026-12-10"} -> ngay do moi lenh deu dung API; sang ngay sau tu ve 50/50.
  let api100 = false;
  try {
    const cd = JSON.parse(fs.readFileSync(FILE_CHE_DO, 'utf8'));
    const hom = new Date(Date.now() + 7 * 3600 * 1000).toISOString().slice(0, 10); // gio VN
    api100 = (cd.api100_ngay === hom);
  } catch (e) {}
  const dungApi = api100 || (d.lan % 2 === 1); // lan 0 -> token, lan 1 -> api, lan 2 -> token...
  if (dungApi) {
    env.ANTHROPIC_API_KEY = khoa;
    d.lan++; d.api++; ghiDem(d);
    return { env, ten: 'api' };
  } else {
    delete env.ANTHROPIC_API_KEY;
    d.lan++; d.token++; ghiDem(d);
    return { env, ten: 'token' };
  }
}

function thongKe() { return docDem(); }

module.exports = { chon, thongKe };
