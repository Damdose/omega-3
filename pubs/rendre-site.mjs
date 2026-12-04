// Rend les 8 pubs à l'habillage du site (pubs/eq-site.html) en 4:5 et 9:16 : images fixes, contrôles, planche, et vidéos à la demande.
// node pubs/rendre-site.mjs [--video] [--seul 1,3] [capture-planche.png]   · serveur local 8140 (celui qui tourne déjà).
// Contrôles : aucun produit coupé (window.COUPES), en 9:16 textes et bouton entre 270 et 1240 px, rien ne sort du cadre.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { execFileSync } from 'node:child_process';
const { chromium } = createRequire(process.env.HOME + '/Documents/crm-heyfuture/')('playwright');
const ICI = path.dirname(new URL(import.meta.url).pathname), OUT = path.join(ICI, 'site');
const args = process.argv.slice(2), VIDEO = args.includes('--video');
const seul = args.includes('--seul') ? args[args.indexOf('--seul') + 1].split(',').map(Number) : [1, 2, 3, 4, 5, 6, 7, 8];
const capture = args.find(a => a.endsWith('.png'));
const T = ['', 'Le bandeau de la page partenaire', 'Le formulaire « Vous êtes… »', 'La tuile produit', 'Aujourd’hui / Business Partner', 'Les trois étapes', 'La photo plein cadre', 'Le titre seul', 'La tuile du test'];
const FORMATS = { '4x5': 1350, '9x16': 1920 }, FPS = 30, DUREE = 7;
fs.mkdirSync(OUT, { recursive: true });
const b = await chromium.launch(); let erreurs = 0;
for (const [f, h] of Object.entries(FORMATS)) {
  const pg = await b.newPage({ viewport: { width: 1080, height: h } });
  for (const i of seul) {
    await pg.goto(`http://localhost:8140/pubs/eq-site.html?i=${i}&f=${f}`, { waitUntil: 'networkidle' });
    await pg.evaluate(() => window.PRET);
    const pb = await pg.evaluate(([f9]) => {
      const out = [...window.COUPES];
      document.getAnimations().forEach(a => a.finish());
      document.querySelectorAll('.e, .btn, h1, .sous, .oeil, .mono').forEach(el => {
        const r = el.getBoundingClientRect(); if (!r.width) return;
        if (r.right > 1081 || r.left < -1) out.push('déborde en largeur : ' + el.textContent.trim().slice(0, 30));
        if (f9 && (el.matches('.btn, h1, .sous, .oeil, .mono')) && (r.top < 268 || r.bottom > 1242)) out.push('hors zone sûre (' + Math.round(r.top) + '-' + Math.round(r.bottom) + ') : ' + el.textContent.trim().slice(0, 30));
      });
      return out;
    }, [f === '9x16']);
    if (pb.length) { erreurs++; console.log(`✗ ${i} ${f}`, pb.join(' | ')); }
    await pg.screenshot({ path: path.join(OUT, `eq-${i}-${f}.png`) });
    if (VIDEO) {
      const dos = path.join(OUT, `.images-${i}-${f}`); fs.rmSync(dos, { recursive: true, force: true }); fs.mkdirSync(dos);
      await pg.reload({ waitUntil: 'networkidle' }); await pg.evaluate(() => window.PRET);
      await pg.evaluate(() => document.getAnimations().forEach(a => a.pause()));
      for (let k = 0; k < FPS * DUREE; k++) {
        await pg.evaluate(t => document.getAnimations().forEach(a => { a.currentTime = t; }), (k * 1000) / FPS);
        await pg.screenshot({ path: path.join(dos, String(k).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 92 });
      }
      execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dos, '%04d.jpg'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-movflags', '+faststart', path.join(OUT, `eq-${i}-${f}.mp4`)]);
      fs.rmSync(dos, { recursive: true, force: true });
      console.log('vidéo', i, f);
    }
  }
  await pg.close();
}
const vid = (i, f) => fs.existsSync(path.join(OUT, `eq-${i}-${f}.mp4`)) ? `<video src="eq-${i}-${f}.mp4" muted loop autoplay playsinline poster="eq-${i}-${f}.png"></video>` : `<img src="eq-${i}-${f}.png" alt="">`;
fs.writeFileSync(path.join(OUT, 'index.html'), `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Créas praticiens · habillage du site</title>
<style>body{margin:0;background:#F5F4F0;font-family:system-ui,sans-serif;color:#0B1D2E}h1{font-weight:400;padding:32px 32px 0;margin:0;font-size:26px}p{padding:0 32px;color:#55606b}
.l{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(560px,100%),1fr));gap:36px 28px;padding:24px 32px 48px}.c{display:grid;grid-template-columns:1.12fr 1fr;gap:14px;align-items:end}
img,video{width:100%;display:block;border-radius:6px;box-shadow:0 20px 40px -28px rgba(11,29,46,.5)}h2{font-size:17px;margin:0 0 10px}small{display:block;color:#8a94a0;margin-top:6px;font-size:12px}</style></head><body>
<h1>Huit pubs praticiens à l'habillage du site d'Yves</h1><p>Chaque pub en 4:5 (fil d'actu) et 9:16 (stories, reels). ${VIDEO || fs.existsSync(path.join(OUT, 'eq-1-4x5.mp4')) ? 'Versions animées de 7 secondes.' : ''}</p>
<div class="l">${[1,2,3,4,5,6,7,8].map(i => `<section><h2>${i} · ${T[i]}</h2><div class="c"><div>${vid(i, '4x5')}<small>4:5 · 1080 × 1350</small></div><div>${vid(i, '9x16')}<small>9:16 · 1080 × 1920</small></div></div></section>`).join('')}</div></body></html>`);
if (capture) { const pg = await b.newPage({ viewport: { width: 1800, height: 900 } }); await pg.goto('http://localhost:8140/pubs/site/', { waitUntil: 'networkidle' }); await pg.evaluate(() => document.querySelectorAll('video').forEach(v => { v.pause(); v.currentTime = 6.9; })); await pg.waitForTimeout(800); await pg.screenshot({ path: capture, fullPage: true }); }
await b.close(); console.log(erreurs ? `${erreurs} pub(s) à reprendre` : 'aucune coupe, zones sûres respectées');
