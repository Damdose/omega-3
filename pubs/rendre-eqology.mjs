// Rend les huit créas dans l univers Eqology (pubs/eqology.html), 4:5. Usage : node pubs/rendre-eqology.mjs
import { createRequire } from 'module';
const { chromium } = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json')('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const b = await chromium.launch();
for (let i = 1; i <= 8; i++) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto(`http://localhost:8140/pubs/eqology.html?i=${i}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const hors = await p.evaluate(() => [...document.querySelectorAll('h1,p,span')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > 1080 || r.bottom > 1350); }).map(e => e.innerText.slice(0, 25)));
  console.log(i, hors.length ? 'DÉBORDE ' + JSON.stringify(hors) : 'ok');
  await p.screenshot({ path: `${ICI}eqology/eq-${i}.png` }); await p.close();
}
await b.close();
