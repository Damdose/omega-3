// Rend les créas « polices du site » par IA : pubs/ia/<ia>/eq-<n>.png + planche index.html + pubs/ia/index.html.
// node pubs/rendre-ia.mjs [gpt nbp seedream] · serveur local 8140 (celui qui tourne déjà).
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.HOME + '/Documents/crm-heyfuture/')('playwright');
const ICI = path.dirname(new URL(import.meta.url).pathname);
const NOMS = { gpt: 'GPT Image 2.5 (OpenAI)', nbp: 'Nano Banana Pro (Google)', seedream: 'Seedream 4 (ByteDance)' };
const IAS = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(NOMS);
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (const ia of IAS) {
  for (let i = 1; i <= 8; i++) {
    await pg.goto(`http://localhost:8140/pubs/eq-polices.html?ia=${ia}&i=${i}`, { waitUntil: 'networkidle' });
    await pg.evaluate(() => document.fonts.ready);
    await pg.screenshot({ path: path.join(ICI, 'ia', ia, `eq-${i}.png`) });
  }
  const autres = Object.keys(NOMS).map(k => k === ia ? `<b>${NOMS[k]}</b>` : `<a href="../${k}/">${NOMS[k]}</a>`).join(' · ');
  fs.writeFileSync(path.join(ICI, 'ia', ia, 'index.html'), `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${NOMS[ia]} · créas praticiens</title>
<style>body{margin:0;background:#F4FCFF;font-family:system-ui,sans-serif;color:#00132F}h1{font-weight:500;color:#283996;padding:32px 32px 0;margin:0;font-size:26px}p{padding:0 32px;color:#4a5568}a{color:#283996}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:24px;padding:24px 32px 48px}img{width:100%;display:block;box-shadow:0 20px 40px -28px rgba(0,19,47,.5)}figure{margin:0}figcaption{font-weight:600;margin-top:8px;color:#283996}</style></head><body>
<h1>Planche ${NOMS[ia]}</h1><p>Mêmes huit idées, mêmes textes, polices du site (Albert Sans, IBM Plex Mono). Seule l'IA qui fait l'image change.</p><p>${autres}</p>
<div class="g">${[1,2,3,4,5,6,7,8].map(i => `<figure><img src="eq-${i}.png" alt=""><figcaption>${i}</figcaption></figure>`).join('')}</div></body></html>`);
  console.log(ia, 'ok');
}
fs.writeFileSync(path.join(ICI, 'ia', 'index.html'), `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Créas praticiens · trois IA</title>
<style>body{margin:0;background:#F4FCFF;font-family:system-ui,sans-serif;color:#00132F;padding:32px}h1{font-weight:500;color:#283996;font-size:26px}h2{font-size:19px;margin:34px 0 12px}h2 a{color:#283996}.r{display:grid;grid-template-columns:repeat(8,1fr);gap:10px}img{width:100%;display:block}@media(max-width:900px){.r{grid-template-columns:repeat(2,1fr)}}</style></head><body>
<h1>Les mêmes huit créas, trois IA d'image</h1>${Object.keys(NOMS).map(k => `<h2><a href="${k}/">${NOMS[k]}</a></h2><div class="r">${[1,2,3,4,5,6,7,8].map(i => `<a href="${k}/"><img src="${k}/eq-${i}.png" alt=""></a>`).join('')}</div>`).join('')}</body></html>`);
await b.close();
