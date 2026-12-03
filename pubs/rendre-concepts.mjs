// Rend les maquettes 4:5 des six concepts (pubs/concepts.html). Usage : node pubs/rendre-concepts.mjs
import { createRequire } from 'module';
const { chromium } = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json')('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const b = await chromium.launch();
for (const k of ['deja', 'pharmacie', 'heures', 'notif', 'retour', 'recherche']) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto(`http://localhost:8140/pubs/concepts.html?k=${k}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const hors = await p.evaluate(() => [...document.querySelectorAll('h1,p')].filter(e => { const r = e.getBoundingClientRect(); return r.right > 1080 || r.bottom > 1350; }).map(e => e.innerText.slice(0, 25)));
  console.log(k, hors.length ? 'DÉBORDE ' + JSON.stringify(hors) : 'ok');
  await p.screenshot({ path: `${ICI}concepts/${k}.png` }); await p.close();
}
await b.close();
