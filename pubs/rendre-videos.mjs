// Rend les vidéos 9:16 des pubs praticiens : chaque image est figée à l'instant t (animations CSS avancées à la main), puis ffmpeg assemble en MP4 H.264.
// Usage : node pubs/rendre-videos.mjs [cures|test ...]   (serveur local du site sur le port 8140)
import { createRequire } from 'module';
import { mkdirSync, rmSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
const require = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json');
const { chromium } = require('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const FPS = 30, DUREE = 9;
const voulues = process.argv.slice(2).length ? process.argv.slice(2) : ['cures', 'test'];
const b = await chromium.launch();
for (const c of voulues) {
  const dossier = `${ICI}${process.env.LOT || 'lot1'}/.images-${c}/`;
  rmSync(dossier, { recursive: true, force: true }); mkdirSync(dossier, { recursive: true });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(`http://localhost:8140/pubs/video.html?c=${c}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => document.getAnimations().forEach(a => a.pause()));
  for (let i = 0; i < FPS * DUREE; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), (i * 1000) / FPS);
    await p.screenshot({ path: `${dossier}${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 92 });
  }
  await p.close();
  const sortie = `${ICI}${process.env.LOT || 'lot1'}/${c}-video-9x16.mp4`;
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', `${dossier}%04d.jpg`, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-movflags', '+faststart', sortie]);
  rmSync(dossier, { recursive: true, force: true });
  console.log(c, '→', sortie.replace(ICI, 'pubs/'));
}
await b.close();
