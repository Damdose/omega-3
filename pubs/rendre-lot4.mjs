// Rend le lot 4 (visuels épurés : visage, produit) en 4:5 et 9:16, avec le contrôle des zones sûres. Usage : node pubs/rendre-lot4.mjs
// Usage : node pubs/rendre-lot1.mjs   (le serveur local du site doit tourner sur le port 8140)
import { createRequire } from 'module';
const require = createRequire('/Users/damientamazout/Documents/crm-heyfuture/package.json');
const { chromium } = require('playwright');
const ICI = new URL('.', import.meta.url).pathname;
const BASE = process.env.BASE || 'http://localhost:8140/pubs/epure.html';
const b = await chromium.launch();
for (const v of ['epure']) for (const c of ['visage', 'produit']) for (const f of ['carre', 'story']) {
  if (v === 'photo' && c === 'cabinet') continue;
  const LOT = 'lot4';
  const h = f === 'story' ? 1920 : 1350;
  const p = await b.newPage({ viewport: { width: 1080, height: h } });
  await p.goto(`${BASE}?c=${c}&f=${f}&v=${v}`, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const nom = `${c}-${v}-${f === 'story' ? '9x16' : '4x5'}`;
  await p.screenshot({ path: `${ICI}${LOT}/${nom}.png` });
  if (f === 'story') {
    // texte qui déborde dans les zones couvertes par l'interface (haut 270 px, bas 680 px)
    const hors = await p.evaluate(() => [...document.querySelectorAll('h1, p, span')].filter(e => {
      const r = e.getBoundingClientRect(); return r.height && e.innerText?.trim() && (r.top < 270 || r.bottom > 1240);
    }).map(e => e.innerText.trim().slice(0, 40)));
    console.log(nom, hors.length ? 'HORS ZONE SÛRE : ' + JSON.stringify(hors) : 'zones sûres ok');
    await p.addStyleTag({ content: 'body::after{content:"";position:fixed;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(220,30,30,.35) 0 270px,transparent 270px 1240px,rgba(220,30,30,.35) 1240px)}' });
    await p.screenshot({ path: `${ICI}${LOT}/controle-${nom}.png` });
  } else console.log(nom, 'ok');
  await p.close();
}
await b.close();
