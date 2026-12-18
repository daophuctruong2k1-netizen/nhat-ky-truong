// Quay theo LO roi xoa ngay — tranh day o C (bai hoc 36.750 khung = 12,8 GB)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const { execFileSync } = require('child_process');
(async () => {
  const FPS = 25, LO = 1000;                 // 1000 khung = 40 giay moi lo
  const kh = path.join(__dirname, 'khung');
  const doan = path.join(__dirname, 'doan');
  fs.mkdirSync(kh, { recursive: true }); fs.mkdirSync(doan, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file:///' + path.resolve(__dirname, 'phim.html').replace(/\\/g, '/'));
  await p.waitForFunction('typeof window.seek === "function"');
  await p.waitForTimeout(1500);
  const tong = await p.evaluate(() => window.TONG);
  const n = Math.ceil(tong * FPS), so_lo = Math.ceil(n / LO);
  console.log(`${n} khung (${tong.toFixed(1)}s @ ${FPS}fps) = ${so_lo} lo`);
  for (let L = 0; L < so_lo; L++) {
    const ra = path.join(doan, `d${String(L).padStart(3,'0')}.mp4`);
    // chi dung lai lo cu khi no MOI HON phim.html — neu khong se ghep nham ban cu
    if (fs.existsSync(ra)) {
      const t_lo = fs.statSync(ra).mtimeMs;
      const t_phim = fs.statSync(path.join(__dirname, 'phim.html')).mtimeMs;
      if (t_lo > t_phim) { console.log(`lo ${L} da co (moi hon phim), bo qua`); continue; }
      console.log(`lo ${L} cu hon phim.html -> quay lai`);
      fs.unlinkSync(ra);
    }
    for (const f of fs.readdirSync(kh)) fs.unlinkSync(path.join(kh, f));
    const d0 = L * LO, d1 = Math.min(n, d0 + LO);
    for (let i = d0; i < d1; i++) {
      await p.evaluate(t => window.seek(t), i / FPS);
      await p.screenshot({ path: path.join(kh, String(i - d0).padStart(6,'0') + '.png') });
    }
    execFileSync('ffmpeg', ['-y','-framerate',String(FPS),'-i',path.join(kh,'%06d.png'),
      '-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p', ra],
      { stdio: 'ignore' });
    for (const f of fs.readdirSync(kh)) fs.unlinkSync(path.join(kh, f));
    console.log(`lo ${L+1}/${so_lo} xong -> ${path.basename(ra)}`);
  }
  await b.close();
  fs.rmSync(kh, { recursive: true, force: true });
  console.log('QUAY XONG, da xoa het khung hinh');
})();
