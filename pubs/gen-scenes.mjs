// Planches par IA (04/12, Damien : « fais plusieurs planches avec des IA différentes », « avec les polices du site »).
// Chaque IA génère les 8 SCÈNES sans aucun texte, à partir des vraies photos Eqology ; les textes sont posés ensuite
// avec les polices du site (Albert Sans, IBM Plex Mono) par pubs/eq-polices.html + rendre-ia.mjs.
// node pubs/gen-scenes.mjs <gpt|nbp|seedream> [n…]
//   gpt      : GPT Image 2.5 high via treg (0,128 $)     · nbp : Nano Banana Pro 2K via treg (0,15 $)
//   seedream : Seedream 4 edit via Kie (crédits Kie, clé ~/heyfuture-website/.env.local, accord permanent)
// Sortie : pubs/ia/<ia>/scene-<n>.png en 1080×1350.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const ICI = path.dirname(new URL(import.meta.url).pathname);
const lit = (f, k) => (fs.readFileSync(path.join(process.env.HOME, f), 'utf8').match(new RegExp('^' + k + '=["\']?([^"\'\\n]+)', 'm')) || [])[1];
const TREG = lit('Documents/crm-heyfuture/.env.local', 'TREG_TOKEN'), KIE = lit('heyfuture-website/.env.local', 'KIE_API_KEY');
const SITE = 'https://eqology-france.vercel.app/assets/images/';
const REFS = [SITE + 'eqology-real/duo-oil-testkit.png', SITE + 'eqology-real/lifestyle-bottle-rock.png'];

const PROD = `The products must be reproduced exactly as in the reference photos (same shape, proportions, colours, white cap, label layout): the Eqology "Pure Arctic Oil" 300 ml amber glass bottle with a white label, and the blue-and-white Eqology "Omega-3 Test Kit" pouch. Do not invent other products.`;
const STYLE = `True-to-life premium photography for a Scandinavian wellness brand campaign: bright natural Nordic daylight, airy, clean, soft shadows, editorial, expensive, sharp products, realistic materials. Absolutely no text, no letters, no words, no logo, no button, no watermark added anywhere in the image (only the product labels themselves). No people, no hands.`;
const HAUT = `Composition: the upper 45% of the frame is calm, soft, empty background (pale sky or pale wall, very light ice-blue tones), with nothing in it, reserved for a headline added later. Products in the lower half.`;
const S = {
  1: `A calm bright naturopath practice in Norway: light oak desk in front of a large window over a fjord with snowy mountains, the bottle and the test kit pouch standing on the desk, a linen notebook and a small plant. ${HAUT}`,
  2: `A serene physiotherapy and osteopathy treatment room: white treatment table with folded towels on the right, Nordic birch wood, big window with a soft view of a fjord, the bottle and the test kit pouch on a small wooden bench in the foreground left. ${HAUT}`,
  3: `The bottle and the test kit pouch standing on a smooth grey rock at the edge of icy, crystal-clear Arctic water with floating ice, snowy mountains behind, pale winter sun. Products in the upper-middle part of the frame; the lower 42% of the frame is only calm water and rock, with nothing else.`,
  4: `Split vertically into two halves separated by a thin white gap. Left half: a practitioner's light oak desk with a sheet of paper on which "oméga-3" is handwritten in blue ink, a pen, slightly muted light. Right half: the same desk, brighter, with the bottle and the test kit pouch. The top 26% and the bottom 14% of the whole frame are plain empty white-blue areas.`,
  5: `Still life on a pale ice-blue linen tablecloth: the bottle, the test kit pouch and a small blood-spot sample card, morning Nordic light, an olive branch on the left, soft sea and sky far behind. ${HAUT}`,
  6: `Flat lay seen from directly above on a light oak desk: an open paper diary with blank lines on the left, a cup of herbal tea and a eucalyptus sprig at the top, the bottle lying and the test kit pouch at the top right. The whole lower-middle half of the desk is empty wood, nothing on it.`,
  7: `A white parcel box opened on a bright Scandinavian kitchen table, white tissue paper, inside it the bottle and the test kit pouch, delivered to a home; a soft sea view through the window. ${HAUT}`,
  8: `A Norwegian fjord at dawn seen from a rocky shore, snowy mountains, soft golden sun on the left; the bottle and the test kit pouch standing on a rock in the lower right. The upper 55% of the frame is a very pale, almost white ice-blue sky, empty.`,
};
const prompt = n => S[n] + '\n' + PROD + '\n' + STYLE;
const pause = ms => new Promise(r => setTimeout(r, ms));

async function treg(id, input) {
  let r = await fetch('https://treg.to/call/' + id, { method: 'POST', headers: { 'X-Treg-Token': TREG, 'Content-Type': 'application/json' }, body: JSON.stringify({ input }) });
  let j = await r.json().catch(() => ({}));
  for (let k = 0; (r.status === 202 || ['starting', 'processing'].includes(j.status)) && k < 90; k++) {
    await pause(4000);
    r = await fetch('https://treg.to/call/replicate.predictions.get?id=' + (j.id || j.result?.id), { headers: { 'X-Treg-Token': TREG } });
    j = await r.json().catch(() => ({})); if (j.result) j = j.result;
  }
  if (r.status === 429) { await pause(8000); return treg(id, input); }
  const o = j.output; const u = Array.isArray(o) ? o[0] : o; if (!u) throw new Error(r.status + ' ' + JSON.stringify(j).slice(0, 300)); return u;
}
async function kie(model, input) {
  const H = { Authorization: 'Bearer ' + KIE, 'Content-Type': 'application/json' };
  const j = await (await fetch('https://api.kie.ai/api/v1/jobs/createTask', { method: 'POST', headers: H, body: JSON.stringify({ model, input }) })).json();
  if (j.code !== 200) throw new Error('kie ' + j.msg);
  for (let k = 0; k < 120; k++) {
    await pause(4000);
    const d = (await (await fetch('https://api.kie.ai/api/v1/jobs/recordInfo?taskId=' + j.data.taskId, { headers: H })).json()).data;
    if (d.state === 'success') return JSON.parse(d.resultJson).resultUrls[0];
    if (d.state === 'fail') throw new Error('kie ' + d.failMsg);
  }
  throw new Error('kie délai');
}
const IA = {
  gpt: n => treg('replicate.image-gen.gpt-image-2-5-flare', { prompt: prompt(n), quality: 'high', aspect_ratio: '3:4', number_of_images: 1, output_format: 'png', input_images: REFS }),
  nbp: n => treg('replicate.image-gen.nano-banana-pro', { prompt: prompt(n), resolution: '2K', aspect_ratio: '4:5', output_format: 'png', image_input: REFS }),
  seedream: n => kie('bytedance/seedream-v4-edit', { prompt: prompt(n), image_urls: REFS, image_size: 'portrait_4_3', image_resolution: '2K', max_images: 1 }),
};
const [ia, ...ns] = process.argv.slice(2); if (!IA[ia]) throw new Error('IA : gpt | nbp | seedream');
const OUT = path.join(ICI, 'ia', ia); fs.mkdirSync(OUT, { recursive: true });
const liste = ns.length ? ns : Object.keys(S);
async function une(n) {
  const url = await IA[ia](n), f = path.join(OUT, `scene-${n}.png`);
  fs.writeFileSync(f, Buffer.from(await (await fetch(url)).arrayBuffer()));
  execFileSync('sips', ['-s', 'format', 'png', f, '--out', f], { stdio: 'ignore' });
  const w = +execFileSync('sips', ['-g', 'pixelWidth', f]).toString().match(/(\d+)\s*$/)[1];
  const h = +execFileSync('sips', ['-g', 'pixelHeight', f]).toString().match(/(\d+)\s*$/)[1];
  if (Math.abs(h / w - 1.25) > 0.01) execFileSync('sips', ['-c', String(Math.min(h, Math.round(w * 1.25))), String(Math.min(w, Math.round(h / 1.25))), f], { stdio: 'ignore' });
  execFileSync('sips', ['-z', '1350', '1080', f], { stdio: 'ignore' });
  console.log(ia, n, 'ok');
}
for (let i = 0; i < liste.length; i += 4) await Promise.all(liste.slice(i, i + 4).map(n => une(n).catch(e => console.log(ia, n, 'ERREUR', e.message))));
