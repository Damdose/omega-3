// Rend les 8 créas à l'habillage du site (pubs/eq-site.html) : pubs/site/eq-<n>.png + planche pubs/site/index.html.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire(process.env.HOME + '/Documents/crm-heyfuture/')('playwright');
const ICI = path.dirname(new URL(import.meta.url).pathname), OUT = path.join(ICI, 'site');
const T = ['', 'Le bandeau de la page partenaire', 'Le formulaire « Vous êtes… »', 'La tuile produit', 'Aujourd’hui / Business Partner', 'Les trois étapes', 'La photo plein cadre', 'Le titre seul', 'La tuile du test'];
const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
for (let i = 1; i <= 8; i++) { await pg.goto(`http://localhost:8140/pubs/eq-site.html?i=${i}`, { waitUntil: 'networkidle' }); await pg.evaluate(() => document.fonts.ready); await pg.screenshot({ path: path.join(OUT, `eq-${i}.png`) }); }
fs.writeFileSync(path.join(OUT, 'index.html'), `<!DOCTYPE html><html lang="fr"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Créas praticiens · habillage du site</title>
<style>body{margin:0;background:#F5F4F0;font-family:system-ui,sans-serif;color:#0B1D2E}h1{font-weight:400;padding:32px 32px 0;margin:0;font-size:26px}p{padding:0 32px;color:#55606b}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:24px;padding:24px 32px 48px}figure{margin:0}img{width:100%;display:block;border-radius:6px;box-shadow:0 20px 40px -28px rgba(11,29,46,.5)}figcaption{font-weight:600;margin-top:8px}</style></head><body>
<h1>Huit pubs praticiens à l'habillage du site d'Yves</h1><p>Albert Sans, IBM Plex Mono, nuit et turquoise du site. Huit compositions différentes ; chacune nomme les pros de santé et dit Business Partner + complément de revenu.</p>
<div class="g">${[1,2,3,4,5,6,7,8].map(i => `<figure><img src="eq-${i}.png" alt=""><figcaption>${i} · ${T[i]}</figcaption></figure>`).join('')}</div></body></html>`);
await pg.setViewportSize({ width: 1800, height: 900 }); await pg.goto('http://localhost:8140/pubs/site/', { waitUntil: 'networkidle' });
await pg.addStyleTag({ content: '.g{grid-template-columns:repeat(4,1fr)!important}' }); await pg.screenshot({ path: process.argv[2] || '/tmp/planche-site.png', fullPage: true });
await b.close(); console.log('ok');
