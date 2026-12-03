// Rend les concepts 1 et 2 sur les photos haut de gamme (pubs/premium.html), 4:5 et 9:16, avec le contrôle des zones sûres.
import { createRequire } from 'module';
const { chromium } = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json')('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const b = await chromium.launch();
for (const k of ['qui', 'deja']) for (const d of ['nordique', 'cabinet']) for (const f of ['carre', 'story']) {
  const h = f === 'story' ? 1920 : 1350;
  const p = await b.newPage({ viewport: { width: 1080, height: h } });
  await p.goto(`http://localhost:8140/pubs/premium.html?k=${k}&d=${d}&f=${f}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const nom = `${k}-${d}-${f === 'story' ? '9x16' : '4x5'}`;
  const hors = await p.evaluate((h) => [...document.querySelectorAll('h1, span')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > 1080 || r.bottom > h || (h === 1920 && (r.top < 270 || r.bottom > 1240))); }).map(e => e.innerText.slice(0, 30)), h);
  console.log(nom, hors.length ? 'HORS ZONE : ' + JSON.stringify(hors) : 'ok');
  await p.screenshot({ path: `${ICI}premium/rendu-${nom}.png` }); await p.close();
}
await b.close();
