// Rend les créas « repartir de zéro » (pubs/zero.html) en 4:5 et 9:16, avec le contrôle des zones sûres. Usage : node pubs/rendre-zero.mjs
import { createRequire } from 'module';
const require = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json');
const { chromium } = require('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const VUES = [['metier', 'naturo'], ['metier', 'diet'], ['metier', 'kine'], ['metier', 'osteo'], ['conv', '']];
const b = await chromium.launch();
for (const [c, m] of VUES) for (const f of ['carre', 'story']) {
  const h = f === 'story' ? 1920 : 1350;
  const p = await b.newPage({ viewport: { width: 1080, height: h } });
  await p.goto(`http://localhost:8140/pubs/zero.html?c=${c}&m=${m}&f=${f}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const nom = `${c}${m ? '-' + m : ''}-${f === 'story' ? '9x16' : '4x5'}`;
  const hors = await p.evaluate((h) => [...document.querySelectorAll('h1, p')].filter(e => { const r = e.getBoundingClientRect(); return r.right > 1080 || r.bottom > h || (h === 1920 && (r.top < 270 || r.bottom > 1240)); }).map(e => e.innerText.slice(0, 30)), h);
  console.log(nom, hors.length ? 'HORS ZONE : ' + JSON.stringify(hors) : 'ok');
  await p.screenshot({ path: `${ICI}zero/${nom}.png` });
  await p.close();
}
await b.close();
