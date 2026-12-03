// Photos produit haut de gamme pour les concepts (03/12) : Kie, modèle le plus fin disponible, à partir des VRAIES photos produit.
// Clé lue dans ~/heyfuture-website/.env.local (accord permanent de Damien, 30/11), jamais affichée. Aucun texte dessiné par le modèle.
// Usage : node pubs/kie-premium.mjs <nom> [<nom>...]   (noms : nordique, cabinet ; formats 4:5 et 9:16)
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { homedir } from 'node:os';
const KEY = readFileSync(homedir() + '/heyfuture-website/.env.local', 'utf8').match(/^KIE_API_KEY=["']?([^"'\n]+)/m)?.[1]?.trim();
if (!KEY) throw new Error('KIE_API_KEY introuvable');
const ICI = new URL('.', import.meta.url).pathname, OUT = ICI + 'premium/';
mkdirSync(OUT, { recursive: true });
const H = { Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json' };
const credits = async () => (await (await fetch('https://api.kie.ai/api/v1/chat/credit', { headers: H })).json()).data;
const envoie = async (png, nom) => {
  const up = await (await fetch('https://kieai.redpandaai.co/api/file-base64-upload', { method: 'POST', headers: H,
    body: JSON.stringify({ base64Data: 'data:image/png;base64,' + readFileSync(png).toString('base64'), uploadPath: 'images/eqology', fileName: nom }) })).json();
  if (!up.success) throw new Error('upload ' + JSON.stringify(up)); return up.data.downloadUrl;
};
const PRODUITS = 'The two reference images are the exact products and must be reproduced faithfully, same shape, proportions, colors, cap, logo position and label layout: '
  + 'the Eqology "Pure Arctic Oil" amber glass bottle with white cap and white label, and the blue and white "Omega-3 Test Kit" pouch. No other products, no extra labels, no text, no letters, no watermark, no people.';
const SCENES = {
  nordique: 'High-end editorial still life product photograph, the quality of a luxury skincare campaign (Aesop, Le Labo). The bottle stands upright on a slab of dark wet Norwegian slate, the test kit pouch leans against a smaller stone behind it. '
    + 'Cold soft Nordic daylight from the side, a faint mist, a few water droplets on the stone, deep blue-grey and charcoal palette with the amber glass glowing. Shot on medium format, 100mm macro, shallow depth of field, rich tonal range, crisp product, generous negative space above the products for a headline. ' + PRODUITS,
  cabinet: 'High-end editorial interior still life, the quality of a premium wellness brand campaign. The bottle and the test kit pouch sit on a dark walnut desk in a calm naturopath practice, beside a folded natural linen cloth, a ceramic cup and a sprig of rosemary; '
    + 'a brass desk lamp out of focus, warm low afternoon sun raking across the wood, soft long shadows, warm honey and deep green palette. Shot on medium format, 80mm, shallow depth of field, crisp products, generous calm wall space above the products for a headline. ' + PRODUITS,
};
// Planche des huit idées (03/12) : une image par idée, format 4:5 seulement
const STUDIO = 'High-end editorial product photograph, medium format, soft natural light, rich tonal range, crisp products, calm premium palette, generous empty space in the upper third for a headline. ';
SCENES.suivi = STUDIO + 'On a dark walnut desk in a calm naturopath practice: two identical Omega-3 Test Kit pouches lying side by side with a small gap between them, the Pure Arctic Oil bottle standing behind them, an open paper appointment diary with blank pages and a fountain pen. Warm afternoon light. ' + PRODUITS;
SCENES.preuve = STUDIO + 'Clean clinical still life on a matte white surface: the Omega-3 Test Kit pouch, and in front of it its contents laid out neatly: a sealed single-use finger lancet, a small unused white blood-spot collection card and a return envelope, all plain with no printing. Cool soft daylight, laboratory precision, a glass petri dish blurred in the background. ' + PRODUITS;
SCENES.hasard = STUDIO + 'A shelf in soft focus behind, crowded with many plain unlabeled generic supplement bottles and boxes in random colors and sizes, like a supermarket aisle, deliberately anonymous with no brand and no text. In sharp focus in the foreground on a clean stone ledge: the Eqology Pure Arctic Oil bottle and the Omega-3 Test Kit pouch, lit like a hero. ' + PRODUITS;
SCENES.osteo = STUDIO + 'A bright, minimal osteopathy and physiotherapy practice: a padded treatment table with a folded white towel, light wood floor, a large window with sheer curtains. On a small side cabinet in the foreground: the Pure Arctic Oil bottle and the Omega-3 Test Kit pouch. No people. ' + PRODUITS;
SCENES.visio = STUDIO + 'A tidy practitioner desk at golden hour: an open laptop facing the camera at a slight angle with its screen showing a soft blurred abstract light-blue gradient (no interface, no text, no faces), a ceramic cup of tea, a notebook, and beside the laptop the Pure Arctic Oil bottle and the Omega-3 Test Kit pouch. ' + PRODUITS;
// Univers Eqology (03/12, relevé sur eqology.com/fr/businessopportunity) : clair, nordique, roche claire, eau glacée, beaucoup de blanc
const EQ = 'Bright, airy Scandinavian product photograph in the visual world of the Norwegian brand Eqology: lots of white and pale ice-blue, crisp cool daylight, clean and fresh, never dark or moody. Medium format, high detail, generous bright empty space in the upper part. ';
SCENES.roche = EQ + 'The Pure Arctic Oil bottle and the Omega-3 Test Kit pouch stand on pale natural granite rock beside a small clear glacial stream with icy turquoise water and white foam, soft focus Norwegian fjord and snowy peaks far behind under a pale sky. ' + PRODUITS;
SCENES.scandi = EQ + 'A bright minimal Scandinavian practitioner consulting room: white walls, pale oak floor and desk, two light linen armchairs, a large window onto a misty fjord. On the desk: the Pure Arctic Oil bottle and the Omega-3 Test Kit pouch, a white notebook. No people. ' + PRODUITS;
SCENES.suiviclair = EQ + 'On a pale oak desk by a bright window: two identical Omega-3 Test Kit pouches lying side by side with a small gap between them, the Pure Arctic Oil bottle standing behind them, an open white appointment diary with blank pages and a pen. ' + PRODUITS;
const FORMATS = process.env.FORMATS === '4x5' ? { '4x5': '4:5' } : { '4x5': '4:5', '9x16': '9:16' };
const voulues = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(SCENES);
const avant = await credits(); console.log('crédits avant :', avant);
const refs = [await envoie(ICI + '../assets/images/eqology-real/arctic-natural.png', 'pao.png'), await envoie(ICI + '../assets/images/eqology-real/testkit.png', 'testkit.png')];
const job = async (model, input) => { const j = await (await fetch('https://api.kie.ai/api/v1/jobs/createTask', { method: 'POST', headers: H, body: JSON.stringify({ model, input }) })).json(); return j; };
const attend = async (taskId, sortie) => {
  for (let i = 0; i < 100; i++) {
    await new Promise(r => setTimeout(r, 6000));
    const d = (await (await fetch('https://api.kie.ai/api/v1/jobs/recordInfo?taskId=' + taskId, { headers: H })).json()).data;
    if (d.state === 'success') { writeFileSync(sortie, Buffer.from(await (await fetch(JSON.parse(d.resultJson).resultUrls[0])).arrayBuffer())); return true; }
    if (d.state === 'fail') throw new Error('échec ' + d.failMsg);
  }
  throw new Error('délai dépassé');
};
await Promise.all(voulues.flatMap(nom => Object.entries(FORMATS).map(async ([f, ratio]) => {
  // le modèle le plus fin d'abord (nano-banana-pro, 2K) ; repli sur nano-banana-edit s'il n'est pas disponible
  let j = await job('nano-banana-pro', { prompt: SCENES[nom], image_input: refs, aspect_ratio: ratio, resolution: '2K', output_format: 'png' });
  let modele = 'nano-banana-pro';
  if (j.code !== 200) { console.log(nom, f, 'repli :', j.msg); j = await job('google/nano-banana-edit', { prompt: SCENES[nom], image_urls: refs, output_format: 'png', image_size: ratio }); modele = 'nano-banana-edit'; }
  if (j.code !== 200) throw new Error(nom + ' ' + JSON.stringify(j));
  await attend(j.data.taskId, OUT + `${nom}-${f}.png`); console.log(nom, f, 'OK', modele);
})));
const apres = await credits(); console.log('crédits après :', apres, '· dépensés :', Math.round((avant - apres) * 100) / 100);
