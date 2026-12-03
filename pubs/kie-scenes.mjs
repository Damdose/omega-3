// Scènes photo des pubs praticiens (variante « Photo »), générées avec Kie (nano-banana-edit) à partir des VRAIES photos produit.
// Clé lue dans ~/heyfuture-website/.env.local (accord permanent de Damien, 30/11), jamais affichée.
// Le texte des pubs ne se dessine pas ici : il se pose en HTML dans pros.html.
// Usage : node pubs/kie-scenes.mjs [cures|test ...]
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { homedir } from 'node:os';
import { execFileSync } from 'node:child_process';

const KEY = readFileSync(homedir() + '/heyfuture-website/.env.local', 'utf8').match(/^KIE_API_KEY=["']?([^"'\n]+)/m)?.[1]?.trim();
if (!KEY) throw new Error('KIE_API_KEY introuvable');
const ICI = new URL('.', import.meta.url).pathname;
const SORTIE = ICI + 'scenes/';
mkdirSync(SORTIE, { recursive: true });
const H = { Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json' };

const credits = async () => (await (await fetch('https://api.kie.ai/api/v1/chat/credit', { headers: H })).json()).data;

const enPng = (webp) => { const out = SORTIE + 'ref-' + webp.split('/').pop().replace('.webp', '.png'); execFileSync('sips', ['-s', 'format', 'png', ICI + '../assets/v2/' + webp, '--out', out], { stdio: 'ignore' }); return out; };
const envoie = async (png, nom) => {
  const up = await (await fetch('https://kieai.redpandaai.co/api/file-base64-upload', { method: 'POST', headers: H,
    body: JSON.stringify({ base64Data: 'data:image/png;base64,' + readFileSync(png).toString('base64'), uploadPath: 'images/eqology', fileName: nom }) })).json();
  if (!up.success) throw new Error('upload ' + JSON.stringify(up));
  return up.data.downloadUrl;
};

const PRODUITS = 'Use the two reference images as the exact products: the Eqology "Pure Arctic Oil" amber glass bottle with white cap and white label, and the blue and white "Omega-3 Test Kit" pouch. '
  + 'Reproduce both products faithfully: same shape, proportions, colors, logo placement and label layout. Do not invent other branded products. ';
const STYLE = 'Editorial photograph for a health professional audience, shot on a full-frame camera with a 50mm lens, natural window light from the left, soft shadows, realistic textures, '
  + 'calm Nordic palette of warm sand, light oak, off-white linen and deep navy accents. No people\'s faces. No text, no letters, no handwriting, no watermark, no added logo.';

const SCENES = {
  // A1 · Les cures : le bureau du praticien qui prépare une cure
  cures: PRODUITS + 'Scene: the consultation desk of a naturopath. On a light oak desk: the Pure Arctic Oil bottle standing upright and the Omega-3 Test Kit pouch lying slightly angled next to it, '
    + 'a closed linen-bound notebook, a fountain pen, a glass of water and a small ceramic bowl of dried herbs. Slightly high three-quarter angle. '
    + 'The products sit in the lower middle of the frame; the upper part of the frame is a calm, bright, uncluttered off-white wall, leaving generous empty space for a headline. ' + STYLE,
  // A2 · Mesurez avant de conseiller : le praticien présente le test à son patient
  test: PRODUITS + 'Scene: across a light oak consultation desk, a practitioner\'s hands (wearing a navy knit sweater sleeve) hold the Omega-3 Test Kit pouch toward the patient, whose hands rest on the desk in the foreground, slightly out of focus. '
    + 'The Pure Arctic Oil bottle stands on the desk beside a closed notebook. Only hands and forearms are visible, no faces. Eye-level close shot. '
    + 'The upper part of the frame is a soft, bright, out-of-focus room background, leaving generous empty space for a headline. ' + STYLE,
};
// P2 · Complément de revenu, sans rien vendre au cabinet : le cabinet lui-même, rien à vendre en vue
SCENES.revenu = PRODUITS + 'Scene: a calm, well-kept naturopath consultation room seen from the doorway. Two comfortable armchairs face a light oak desk; on the desk only the Pure Arctic Oil bottle and the Omega-3 Test Kit pouch, a closed notebook and a small plant. '
  + 'No shelves of products, no cash register, no boxes: nothing that looks like a shop. A large window with sheer linen curtains on the left. '
  + 'The upper part of the frame is a bright, plain off-white wall, leaving generous empty space for a headline. ' + STYLE;
const FORMATS = { '4x5': '4:5', '9x16': '9:16' };

const voulues = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(SCENES);
const avant = await credits();
console.log('crédits avant :', avant);
const refs = [await envoie(enPng('produits/pure-arctic-oil.webp'), 'pure-arctic-oil.png'), await envoie(enPng('produits/omega-3-test-kit.webp'), 'omega-3-test-kit.png')];

const jobs = async (path, init) => { const j = await (await fetch('https://api.kie.ai/api/v1/jobs/' + path, { ...init, headers: H })).json(); if (j.code !== 200) throw new Error(path + ' ' + JSON.stringify(j)); return j.data; };
await Promise.all(voulues.flatMap(nom => Object.entries(FORMATS).map(async ([f, ratio]) => {
  const { taskId } = await jobs('createTask', { method: 'POST', body: JSON.stringify({ model: 'google/nano-banana-edit', input: { prompt: SCENES[nom], image_urls: refs, output_format: 'png', image_size: ratio } }) });
  for (let i = 0; i < 80; i++) {
    await new Promise(r => setTimeout(r, 6000));
    const d = await jobs('recordInfo?taskId=' + taskId);
    if (d.state === 'success') { const url = JSON.parse(d.resultJson).resultUrls[0]; writeFileSync(SORTIE + `${nom}-${f}.png`, Buffer.from(await (await fetch(url)).arrayBuffer())); console.log(nom, f, 'OK'); return; }
    if (d.state === 'fail') throw new Error(`${nom} ${f} échec ${d.failMsg}`);
  }
  throw new Error(`${nom} ${f} délai dépassé`);
})));
const apres = await credits();
console.log('crédits après :', apres, '· dépensés :', Math.round((avant - apres) * 100) / 100);
