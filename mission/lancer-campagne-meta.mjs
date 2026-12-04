// Lancement de la campagne Meta praticiens d'Yves (04/12/2026, Damien : « lance la campagne Meta Ads de ton côté, je te fais confiance »,
// « toucher des naturopathes via les créas », « uniquement Facebook et Instagram, format story/post »).
// node ~/Documents/omega-3/mission/lancer-campagne-meta.mjs            → règle l'ensemble, crée créas et pubs, tout reste en pause
// node ~/Documents/omega-3/mission/lancer-campagne-meta.mjs --lancer   → idem, puis active pubs, ensemble et campagne (20 €/jour)
// Préalables : compte 1115842077938719 sans impayé (statut 1) et app « Cockpit Eqology » en mode public (sinon erreur 1885183).
// Jeton : EQOLOGY_META_ACCESS_TOKEN de ~/cockpits/chantiers/eqology/.env.local (jamais affiché). IDs : campagne-meta-ids.json.
import fs from 'node:fs';
const H = process.env.HOME, ETAT = H + '/Documents/omega-3/mission/campagne-meta-ids.json';
const TOK = fs.readFileSync(H + '/cockpits/chantiers/eqology/.env.local', 'utf8').match(/^EQOLOGY_META_ACCESS_TOKEN=(.+)$/m)[1].trim();
const ACT = 'act_1115842077938719', V = 'https://graph.facebook.com/v21.0/', PAGE = '1562178356968644';
const enc = o => { const b = new URLSearchParams(); for (const [k, v] of Object.entries(o)) b.set(k, typeof v === 'string' ? v : JSON.stringify(v)); b.set('access_token', TOK); return b; };
const g = async (path, o = {}) => (await fetch(V + path + '?' + enc(o))).json();
const p = async (path, o = {}) => (await fetch(V + path, { method: 'POST', body: enc(o) })).json();
const S = JSON.parse(fs.readFileSync(ETAT, 'utf8')); S.pubs ||= {};
const save = () => fs.writeFileSync(ETAT, JSON.stringify(S, null, 2));
const stop = (quoi, r) => { console.log('✗', quoi, r.error?.error_user_msg || r.error?.message || JSON.stringify(r)); process.exit(1); };

// 0. Les deux verrous
const cpt = await g(ACT, { fields: 'account_status' });
if (cpt.account_status !== 1) stop('compte publicitaire', { error: { message: `statut ${cpt.account_status} (1 = actif, 3 = impayé) : régler le paiement dans Facturation et paiements` } });

// 1. L'ensemble : Facebook + Instagram, fil et story ; métiers et études de santé + bien-être + études de médecine
const W = ['965081180170426', '803397469754472', '136182813088443', '606595876048034', '908277102527302', '132016896841539']; // Naturopath, Osteopath, Diététicienne Nutritionniste, Dietitian/Nutritionist, Consultant Dietitian, Senior Physiotherapist
const M = ['125040667540528', '104072772962473', '103720862999408', '138316612848749', '183539921681520', '164921336893224', '186797354694372', '187360304631594']; // Kinésithérapie, Nutrition, Nutritionist, Nutrition and dietetics, Food Science & Nutrition, Physiotherapy (×3)
const I = ['6003244295567', '6003113030700']; // Bien-être (psychologie), Études de médecine
const targeting = {
  geo_locations: { countries: ['FR'] }, age_min: 25, age_max: 65, targeting_automation: { advantage_audience: 0 },
  flexible_spec: [{ work_positions: W.map(id => ({ id })), education_majors: M.map(id => ({ id })), interests: I.map(id => ({ id })) }],
  publisher_platforms: ['facebook', 'instagram'], facebook_positions: ['feed', 'story'], instagram_positions: ['stream', 'story'], device_platforms: ['mobile', 'desktop'],
};
let r = await p(S.ensemble, { targeting, daily_budget: '2000' }); if (!r.success) stop('ensemble', r);
const est = await g(S.ensemble + '/delivery_estimate', { optimization_goal: 'OFFSITE_CONVERSIONS' });
console.log('ensemble réglé · audience', est.data?.[0] ? `${est.data[0].estimate_mau_lower_bound}-${est.data[0].estimate_mau_upper_bound}` : '?');

// 2. Les trois pubs : vidéo 4:5 dans le fil, 9:16 en story
const TEXTE = `Kiné, ostéo, naturopathe ou diététicien ? Devenez Business Partner Eqology : un complément de revenu à côté de vos consultations.

Eqology est une marque norvégienne d'oméga‑3, avec un test sanguin à faire chez soi. Vous la recommandez à vos patients, ils commandent en ligne avec votre lien et vous touchez une commission sur chacune de leurs commandes. Eqology encaisse et livre : ni stock, ni vente au cabinet.

Pour démarrer, un abonnement et un kit de 99 € remboursé. Ce que vous gagnez dépend de votre activité ; aucun revenu n'est garanti.

Laissez votre numéro : Yves Coignard, distributeur indépendant Eqology, vous rappelle sous 48 h.`;
const PUBS = { 1: ['Le bandeau', 'Devenez Business Partner Eqology'], 2: ['Le formulaire', 'Praticiens : un complément de revenu'], 7: ['Le titre seul', 'Praticiens : une commission sur vos conseils'] };
for (const [i, [nom, titre]] of Object.entries(PUBS)) {
  const P = (S.pubs[i] ||= {}), a = S.medias[`${i}-4x5`], b = S.medias[`${i}-9x16`];
  const lien = `https://eqology-france.vercel.app/partenaire.html?cible=pro&utm_source=meta&utm_medium=paid&utm_campaign=praticiens&utm_content=site-${i}`;
  if (!P.creative) {
    r = await p(ACT + '/adcreatives', {
      name: `Praticiens ${i} · ${nom}`, object_story_spec: { page_id: PAGE },
      asset_feed_spec: {
        videos: [{ video_id: a.video, thumbnail_hash: a.image, adlabels: [{ name: 'f45' }] }, { video_id: b.video, thumbnail_hash: b.image, adlabels: [{ name: 'f916' }] }],
        bodies: [{ text: TEXTE }], titles: [{ text: titre }], descriptions: [{ text: 'Rappel sous 48 h' }],
        link_urls: [{ website_url: lien }], call_to_action_types: ['LEARN_MORE'], ad_formats: ['SINGLE_VIDEO'],
        asset_customization_rules: [
          { customization_spec: { publisher_platforms: ['facebook', 'instagram'], facebook_positions: ['story'], instagram_positions: ['story'] }, video_label: { name: 'f916' }, priority: 1 },
          { customization_spec: { publisher_platforms: ['facebook', 'instagram'], facebook_positions: ['feed'], instagram_positions: ['stream'] }, video_label: { name: 'f45' }, priority: 2 },
        ],
      },
    });
    if (!r.id) stop(`créa ${i}`, r); P.creative = r.id; save();
  }
  if (!P.pub) { r = await p(ACT + '/ads', { name: `Praticiens ${i} · ${nom}`, adset_id: S.ensemble, creative: { creative_id: P.creative }, status: 'PAUSED' }); if (!r.id) stop(`pub ${i}`, r); P.pub = r.id; save(); }
  console.log(`pub ${i} prête`, P.pub);
}

// 3. Activation
if (process.argv.includes('--lancer')) {
  for (const id of [...Object.values(S.pubs).map(x => x.pub), S.ensemble, S.campagne]) { r = await p(id, { status: 'ACTIVE' }); if (!r.success) stop('activation ' + id, r); }
  S.lancee = new Date().toISOString(); save();
  const etat = await g(S.ensemble + '/ads', { fields: 'name,effective_status' });
  console.log('LANCÉE · 20 €/jour ·', (etat.data || []).map(x => `${x.name}: ${x.effective_status}`).join(' · '));
} else console.log('Tout est prêt, en pause. Lancer : ajouter --lancer');
