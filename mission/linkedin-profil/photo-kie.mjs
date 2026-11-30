// Photo de profil LinkedIn d'Yves régénérée avec Kie (nano-banana-edit), clé lue dans ~/heyfuture-website/.env.local (jamais affichée).
import { readFileSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
const KEY = readFileSync(homedir() + '/heyfuture-website/.env.local', 'utf8').match(/^KIE_API_KEY=(.+)$/m)?.[1]?.trim();
if (!KEY) throw new Error('KIE_API_KEY introuvable');
const ICI = new URL('.', import.meta.url).pathname;
const H = { Authorization: `Bearer ${KEY}`, 'Content-Type': 'application/json' };
const up = await (await fetch('https://kieai.redpandaai.co/api/file-base64-upload', { method: 'POST', headers: H,
  body: JSON.stringify({ base64Data: 'data:image/jpeg;base64,' + readFileSync(ICI + 'photo-origine.jpeg').toString('base64'), uploadPath: 'images/yves', fileName: 'yves.jpg' }) })).json();
if (!up.success) throw new Error('upload ' + JSON.stringify(up));
const BASE = 'Professional LinkedIn headshot of the exact same man from the photo. Keep his face, identity, age, wrinkles, grey hair, tortoiseshell round glasses and warm smile strictly unchanged. '
  + 'Head and shoulders, centered, square format, eyes at upper third. Sharp high-resolution photo, natural skin texture (no plastic smoothing), soft diffused studio key light, gentle rim light. '
  + 'He wears a dark navy blazer over a light blue shirt, no tie. No text, no logo, no watermark, no circle frame.';
const VARIANTES = {
  gris: BASE + ' Plain light grey studio background with a subtle gradient.',
  nuit: BASE + ' Deep navy blue studio background (#0B1D2E) with a soft teal glow behind his shoulder.',
};
const jobs = async (path, init) => { const j = await (await fetch('https://api.kie.ai/api/v1/jobs/' + path, { ...init, headers: H })).json(); if (j.code !== 200) throw new Error(path + ' ' + JSON.stringify(j)); return j.data; };
await Promise.all(Object.entries(VARIANTES).map(async ([nom, prompt]) => {
  const { taskId } = await jobs('createTask', { method: 'POST', body: JSON.stringify({ model: 'google/nano-banana-edit', input: { prompt, image_urls: [up.data.downloadUrl], output_format: 'png', image_size: '1:1' } }) });
  for (let i = 0; i < 60; i++) {
    await new Promise(r => setTimeout(r, 6000));
    const d = await jobs('recordInfo?taskId=' + taskId);
    if (d.state === 'success') { const url = JSON.parse(d.resultJson).resultUrls[0]; writeFileSync(ICI + `photo-kie-${nom}.png`, Buffer.from(await (await fetch(url)).arrayBuffer())); console.log(nom, 'OK'); return; }
    if (d.state === 'fail') throw new Error(nom + ' échec ' + d.failMsg);
  }
  throw new Error(nom + ' délai dépassé');
}));
