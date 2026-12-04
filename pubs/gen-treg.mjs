// Créas Meta praticiens d'Yves générées d'un bloc par GPT Image 2.5 (treg, replicate.image-gen.gpt-image-2-5-flare).
// node pubs/gen-treg.mjs [n…]   · jeton TREG_TOKEN lu dans ~/Documents/crm-heyfuture/.env.local, jamais recopié.
// Sortie : pubs/treg/eq-<n>.png (3:4 brut) puis eq-<n>-4x5.png (recadré 1080×1350 par sips).
// Règles (fiche Eqology) : Business Partner en titre, métiers nommés, complément de revenu, ≤ 12 mots, pas d'Yves,
// ni rétribution ni parrain ni montant, univers Eqology (bleu roi #283996, glacier, photos nordiques claires).
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const ICI = path.dirname(new URL(import.meta.url).pathname), OUT = path.join(ICI, 'treg'); fs.mkdirSync(OUT, { recursive: true });
const env = fs.readFileSync(path.join(process.env.HOME, 'Documents/crm-heyfuture/.env.local'), 'utf8');
const TOKEN = (env.match(/^TREG_TOKEN=["']?([^"'\n]+)/m) || [])[1]; if (!TOKEN) throw new Error('TREG_TOKEN absent');
const SITE = 'https://eqology-france.vercel.app/assets/images/';
const REF = { duo: SITE + 'eqology-real/duo-oil-testkit.png', logo: SITE + 'eqology-logo.png', roche: SITE + 'eqology-real/lifestyle-bottle-rock.png', kit: SITE + 'eqology-real/testkit.png' };

const STYLE = `Premium Meta feed ad, photographed like a high-end Scandinavian wellness campaign: bright natural Nordic daylight, airy, clean, expensive, editorial, true-to-life photography (not 3D, not illustration, not stock-looking).
Brand universe of Eqology: royal blue #283996 for headline type, ice-glacier pale blue #F4FCFF panels, white, soft greys. Typography: a clean geometric humanist sans serif like Nunito Sans (regular weight for the headline, bold uppercase small tracking for the profession line) plus one short line in an elegant italic serif like EB Garamond.
The product in the image must look exactly like the reference photos: amber bottle with white cap and white label "EQOLOGY PURE ARCTIC OIL", and the blue-and-white "EQOLOGY Omega-3 Test Kit" pouch. Use the exact Eqology logo from the reference (red "EQ" then black "OLOGY").
No people's faces, no hands holding phones, no money, no coins, no charts. All text in French, spelled exactly as given, with correct accents, nothing else written anywhere. Keep every text and the logo inside the central safe area, with at least 7% empty margin at the top and the bottom of the image.`;

const C = {
  1: { refs: ['duo', 'logo'], p: `Scene: a calm, bright naturopath practice room in Norway, light wood desk by a big window over a fjord, the Eqology Pure Arctic Oil bottle and the Omega-3 Test Kit pouch standing on the desk, a linen notebook beside them. Upper third: a pale ice-blue panel with, top to bottom: the Eqology logo; small bold uppercase royal blue "NATUROPATHES · DIÉTÉTICIENS"; big headline "Devenez Business Partner Eqology"; italic serif line "Un complément de revenu pour votre cabinet." ; a square outlined royal blue button "Être rappelé sous 48 h".` },
  2: { refs: ['duo', 'logo'], p: `Scene: a serene physiotherapy and osteopathy treatment room, white treatment table with folded linen, Nordic birch wood, soft window light, on a small shelf the Eqology Pure Arctic Oil bottle and the Test Kit pouch. Large clean white space at the top with the text: the Eqology logo; small bold uppercase royal blue "KINÉS · OSTÉOPATHES"; big headline "Un complément de revenu, sans quitter votre métier"; italic serif "Devenez Business Partner Eqology." ; square outlined button "Être rappelé sous 48 h".` },
  3: { refs: ['roche', 'duo', 'logo'], p: `Scene: the iconic Eqology image: the exact Pure Arctic Oil 300 ml bottle and the exact blue-and-white Omega-3 Test Kit pouch from the reference photo (copy their labels faithfully, do not redesign them) standing on a smooth grey rock at the edge of icy, crystal-clear Arctic water, snowy mountains far behind, pale winter sun. A floating ice-blue rectangular panel in the lower part with: the Eqology logo; small bold uppercase royal blue "PROFESSIONNELS DE SANTÉ"; big headline "Recommandez l'oméga-3 de Norvège. Devenez Business Partner."; square outlined button "Être rappelé sous 48 h".` },
  4: { refs: ['duo', 'logo'], p: `Layout: split vertically in two halves with a thin white line. Left half photo: a practitioner's desk with an anonymous handwritten advice sheet "oméga-3" and a pen, slightly muted. Right half photo: the same desk, brighter, with the Eqology Pure Arctic Oil bottle and the Test Kit pouch. Over the top, an ice-blue band with: small bold uppercase royal blue "NATUROPATHES · DIÉTÉTICIENS · KINÉS"; big headline "Vos conseils en oméga-3 deviennent un complément de revenu" (the word "complément" is spelled c-o-m-p-l-é-m-e-n-t with one single acute accent on the first e only); at the bottom a white band with the Eqology logo and a square outlined button "Devenir Business Partner".` },
  5: { refs: ['duo', 'kit', 'logo'], p: `Scene: macro still life, the exact Eqology Pure Arctic Oil 300 ml bottle (amber, white cap, white label exactly as in the reference, no mountain artwork) and the exact Eqology Omega-3 Test Kit pouch and its small finger-prick blood sample card on a pale ice-blue linen surface, morning Nordic light, very premium, lots of negative space at the top. Text at the top: the Eqology logo; small bold uppercase royal blue "PRATICIENS DE SANTÉ"; big headline "Proposez le test oméga-3 à vos patients"; italic serif "et devenez Business Partner Eqology : un complément de revenu." ; square outlined button "Être rappelé sous 48 h".` },
  6: { refs: ['duo', 'logo'], p: `Scene: flat lay seen from above on a light oak desk: an open paper appointment diary with blank lines, a cup of herbal tea, a eucalyptus sprig, the Eqology Pure Arctic Oil bottle lying beside it and the Test Kit pouch. A large ice-blue square card placed on the desk carries the text: small bold uppercase royal blue "NATUROPATHES · DIÉTÉTICIENS"; big headline "À temps partiel, à côté de vos consultations"; italic serif "Devenez Business Partner Eqology." ; the Eqology logo at the bottom of the card ; and under the card a square outlined button "Être rappelé sous 48 h".` },
  7: { refs: ['duo', 'logo'], p: `Scene: a neat parcel being opened on a bright Scandinavian kitchen table, white tissue paper, inside the Eqology Pure Arctic Oil bottle and the Test Kit pouch, delivered to a patient's home. Text in the clean upper area: the Eqology logo; small bold uppercase royal blue "PROFESSIONNELS DE SANTÉ"; big headline "Vos patients commandent en ligne. Rien à stocker."; italic serif "Devenez Business Partner : un complément de revenu." ; square outlined button "Être rappelé sous 48 h".` },
  8: { refs: ['logo', 'duo'], p: `Mostly typographic premium poster: a large pale ice-blue #F4FCFF background with a subtle photograph of a Norwegian fjord at dawn fading in at the very bottom, the Eqology Pure Arctic Oil bottle small and elegant at the bottom right. Text left-aligned, generous spacing: the Eqology logo; small bold uppercase royal blue "NATUROPATHES · DIÉTÉTICIENS · KINÉS · OSTÉOPATHES"; very big royal blue headline "Devenez Business Partner Eqology"; italic serif "Un complément de revenu, à votre rythme." ; square outlined royal blue button "Être rappelé sous 48 h".` },
};

async function appel(n) {
  const c = C[n];
  const body = { input: { prompt: c.p + '\n\n' + STYLE, quality: 'high', aspect_ratio: '3:4', number_of_images: 1, output_format: 'png', input_images: c.refs.map(r => REF[r]) } };
  let r = await fetch('https://treg.to/call/replicate.image-gen.gpt-image-2-5-flare', { method: 'POST', headers: { 'X-Treg-Token': TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  let txt = await r.text(), j; try { j = JSON.parse(txt); } catch { j = {}; }
  const cout = r.headers.get('x-treg-cost-micro');
  // asynchrone : treg sonde 60 s puis rend 202 ; on sonde la prédiction nous-mêmes
  for (let k = 0; (r.status === 202 || ['starting', 'processing'].includes(j.status)) && k < 90; k++) {
    await new Promise(s => setTimeout(s, 4000));
    const id = j.id || (j.result && j.result.id);
    r = await fetch('https://treg.to/call/replicate.predictions.get?id=' + id, { headers: { 'X-Treg-Token': TOKEN } });
    txt = await r.text(); try { j = JSON.parse(txt); } catch { j = {}; }
    if (j.result) j = j.result;
  }
  const out = j.output || (j.result && j.result.output);
  const url = Array.isArray(out) ? out[0] : out;
  if (!url) { console.log(n, 'ÉCHEC', r.status, txt.slice(0, 400)); return; }
  const brut = path.join(OUT, `eq-${n}.png`), fin = path.join(OUT, `eq-${n}-4x5.png`);
  fs.writeFileSync(brut, Buffer.from(await (await fetch(url)).arrayBuffer()));
  const w = +execFileSync('sips', ['-g', 'pixelWidth', brut]).toString().match(/(\d+)\s*$/)[1];
  execFileSync('sips', ['-c', String(Math.round(w * 1.25)), String(w), brut, '--out', fin]);
  execFileSync('sips', ['-z', '1350', '1080', fin]);
  console.log(n, 'ok', fin, 'coût micro-$', cout);
}
const liste = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(C);
await Promise.all(liste.map(n => appel(n).catch(e => console.log(n, 'ERREUR', e.message))));
