// Quay THU mot doan ngan de xem chuyen dong truoc khi quay ca phim
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const { execFileSync } = require('child_process');
(async () => {
  const BD = +(process.argv[2] || 0), KT = +(process.argv[3] || 40), FPS = 25;
  const kh = path.join(__dirname, 'thu'); fs.mkdirSync(kh, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file:///' + path.resolve(__dirname, 'phim.html').replace(/\\/g, '/'));
  await p.waitForFunction('typeof window.seek === "function"');
  await p.waitForTimeout(1200);
  const n = Math.round((KT - BD) * FPS);
  for (let i = 0; i < n; i++) {
    await p.evaluate(t => window.seek(t), BD + i / FPS);
    await p.screenshot({ path: path.join(kh, String(i).padStart(6,'0') + '.png') });
  }
  await b.close();
  execFileSync('ffmpeg', ['-y','-framerate',String(FPS),'-i',path.join(kh,'%06d.png'),
    '-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',
    path.join(__dirname,'THU.mp4')], { stdio:'ignore' });
  for (const f of fs.readdirSync(kh)) fs.unlinkSync(path.join(kh, f));
  fs.rmdirSync(kh);
  console.log('xong THU.mp4');
})();
