// Grava um painel HTML animado quadro a quadro e monta GIF + MP4.
// Uso: node render_gif.js <pasta-com-index.html> [quadros=120] [fps=10]
// A página precisa expor window.render(quadro).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const { execSync } = require('child_process');
(async () => {
  const dir = path.resolve(process.argv[2]);
  const N = +(process.argv[3] || 120), FPS = +(process.argv[4] || 10);
  const out = path.join(dir, 'frames'); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 800, height: 1000 }, deviceScaleFactor: 1.35 });
  await p.goto('file://' + path.join(dir, 'index.html'));
  await p.evaluate(() => document.fonts.ready);
  for (let i = 0; i < N; i++) {
    await p.evaluate(f => window.render(f), i);
    await p.screenshot({ path: path.join(out, String(i).padStart(3, '0') + '.png') });
  }
  await b.close();
  const f = `-framerate ${FPS} -i ${out}/%03d.png`;
  execSync(`ffmpeg -y -loglevel error ${f} -vf "scale=800:1000:flags=lanczos,split[a][b];[a]palettegen=max_colors=128:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle" -loop 0 ${dir}/painel.gif`);
  execSync(`ffmpeg -y -loglevel error ${f} -vf "scale=1080:1350:flags=lanczos,fps=30" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart ${dir}/painel.mp4`);
  console.log('ok', N, 'quadros');
})();
