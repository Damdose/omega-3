# HANDOFF · sites Eqology d'Yves Coignard (12/11 → 02/12/2026)

Ce fichier est la passation complète du projet. À lire en entier avant de reprendre le travail.
Il complète le `CLAUDE.md` (règles courtes) et la fiche client du CRM (`cerveau_sujet.py fiche eqology`).

## Le client

- **Yves Coignard**, 75 ans, retraité, distributeur indépendant Eqology (oméga-3 de Norvège). Il ne veut rien de technique :
  on lui envoie des guides pas à pas, des PDF et des messages WhatsApp courts, au vouvoiement.
- **Sa société : YAC SAS**, SIREN 840 255 889, TVA FR64840255889, 25 rue Cino del Duca, 75017 Paris, président Yves Coignard.
  Avant le 27/11, c'était ZENCO SAS (SIREN 504 495 946). Partout sur le site et dans les documents : YAC.
- Fiche client dans le CRM : sujet `eqology` (renommé le 02/12 : le client s'appelle « Eqology », plus de FENA) ; tickets du CRM sous le projet
  `zenco-eqology`.
- Il envoie ses retours sur WhatsApp et par mail. Chaque retour devient un ticket T-n (skill `retours-client`).

## Où vit quoi

| Quoi | Où |
|---|---|
| Site V2 (le site actuel) | worktree `~/worktrees/omega-3-site-v2`, branche `site-v2`, projet Vercel `eqology-france` |
| Adresse en ligne | https://eqology-france.vercel.app (pages clés : `/`, `/boutique.html`, `/partenaire.html`, `/le-test.html`) |
| Ancien site | ce dossier, branche `feat/admin-leads`, projet Vercel `omega-3` (eqology-omega3.vercel.app) |
| Ancien QR code imprimé | `fena-eqology.vercel.app` : `/` et `/webinaire` redirigent (307) vers la page partenaire, via `vercel.json` de ce dossier |
| Prix et produits | `catalogue.js` du site V2 (seule source ; `abo: true` = prix en abonnement) |
| PDF LinkedIn (« le livre ») | `mission/linkedin-livre/` du site V2 : `flyer.html` + `build.mjs` → `~/Downloads/Réseau Linkedin 6 - YAC.pdf` (7 pages) |
| Bannière et photo LinkedIn | `mission/linkedin-profil/` du site V2 (`banniere.html`, `photo-kie.mjs`, photos Kie) |
| Pubs Meta | `pubs/` du site V2 : `pros.html?c=cures|test|cabinet&f=carre|story`, PNG `pro-*-4x5.png` et `pro-*-9x16.png`, textes `annonces.md` |
| Plan des pubs | `mission/plan_ads_pros.py` → `mission/plan-ads-pros.html` (format EXPLICATION) |
| Factures et devis | `mission/documents.py` du site V2 (Tam Labs, selon `REGLES-FACTURATION.md`) |
| Guides pour Yves | `mission/tuto_meta.py` (compte Meta), `mission/guide_carte.py` (carte bancaire) → PDF dans `~/Downloads` |
| Veille concurrents | `veille/yves-2026-11/` de ce dossier |
| Carnet des changements | `carnet/` de ce dossier, publié à https://pages.heyfuture.fr/omega-3/carnet/ (`carnet_outil.py publier .`) |

## Mettre en ligne le site V2

1. Commiter par nom de fichier dans `~/worktrees/omega-3-site-v2`, puis `git push origin site-v2`.
2. Ne jamais déployer depuis le worktree lui-même : `git archive HEAD | tar -x -C <dossier temporaire>`, copier `.vercel/project.json`,
   puis `npx -y vercel@latest deploy --prod --yes --scope damiens-projects-61810d26` depuis ce dossier temporaire.
3. Vérifier ce que la prod sert (curl sur la page ou sur `catalogue.js`), puis captures 390 et 1440 px.
4. Après une modif de CSS ou de JS : recompiler Tailwind
   (`npx -y tailwindcss@3.4.17 -c tailwind.config.cjs -i tw-entree.css -o assets/v2/site-tw.css --minify`)
   et relever le `?v=` dans toutes les pages (dernier : `202612021200`).
5. Aperçu local : serveur statique sur le port 8140 (`lsof -i :8140` d'abord, jamais un deuxième serveur).
6. Mise en ligne d'un site client : au feu vert de Damien (« déploie », « règle ça », « push et déploie »).

## Les règles de contenu (toutes encore en vigueur)

- **Aucune mention de la FENA**, sur aucun support (12/11).
- **« Rétribution de suivi »**, jamais « commission » ni « rémunération » (Yves, 30/11), sur le site, le PDF LinkedIn et la page du QR.
- **La phrase exacte « un parrain qui vous accompagne tout au long de votre parcours »**, avec tutoriels et supports (Yves, 01/12).
- **Le coût se dit « un abonnement et un kit de 99 € remboursé »** (Yves, 01/12). Le remboursement du kit est acquis : ne plus le faire confirmer.
- **Les pubs Meta ne parlent ni de rétribution de suivi ni de parrain** (Damien : « sur les pubs faut pas parler de ça »).
  Les visuels `pubs/pro-*` et `annonces.md` parlent encore de « commission » : c'est voulu côté Meta, mais à relire avant le lancement.
- **Coordonnées (Yves, 03/12)** : l'adresse affichée est coignard.eqology@gmail.com ; plus aucun numéro de portable, sur aucun support
  (site, ancien site, PDF LinkedIn). Les messages d'erreur des formulaires renvoient vers l'adresse.
- Toujours « distributeur indépendant Eqology ». Aucune promesse de revenu, aucun montant de gain, aucun témoignage inventé.
  Mention : « Aucun revenu n'est garanti. Le plan officiel d'Eqology est présenté avant tout engagement. »
- Pas d'IFOS ; avis Trustpilot d'Eqology (Excellent, 1 886 avis), sans afficher la note de 4,1.
- Dans les documents Heyfuture : « développement de l'agent Ads », jamais media buying ni pilotage des publicités.
- **Prix (02/12)** : les prix en abonnement envoyés par Yves font foi, marqués « en abonnement » sur le site.
  Pure Arctic Oil 41 €, Natural 43 €, Gold 65 €, Heart & Energy 65 €, Vegan 66 €, test oméga-3 45 €, K2 + D3 28 €,
  gouttes 32 €, K2 + D3 Gold 36 €, test K2 + D3 115 €, Nordic Energy Booster 38 €, Shake 35 €,
  Marine Collagen Premium+ 55 €, Collagen Booster 51 €, Anti Age Collagen Premium 40 €.
  Les produits absents de sa liste (Kids 40 €, Ocean Miracle, coffrets de Noël, programmes) gardent le prix relevé sur eqology.com.

## Ce qui s'est passé, semaine par semaine

**12 au 18/11**
- Retours #1 à #4 : FENA retirée partout, nouveau domaine eqology-omega3, ancien QR redirigé.
- 16/11, pivot : Yves veut d'abord **recruter des business partners**, la boutique passe par ses liens codés Eqology, avec des pubs Meta.
- Veille : 22 distributeurs Eqology en Europe, 9 références (dont Boost Your Health), pubs Meta oméga-3 relevées.
- Devis V2 et facture d'acompte 1004 (Tam Labs), guide visuel pour créer son compte Meta Business.

**23 au 26/11 : le site V2**
- Site boutique : catalogue d'environ 25 produits, rayons filtrables, fiches produit, vrai panier, page du test.
- Design repris du système de patch.io (UX, pas le visuel) : Albert Sans, IBM Plex Mono, fond nuit #0B1D2E, glacier, en-tête en verre.
- Page partenaire pensée comme page d'atterrissage des pubs : carte de rappel en 4 étapes (vous êtes…, deux questions, coordonnées),
  version praticiens avec `?cible=pro`, preuve Trustpilot, pixel Meta.
- Responsive téléphone revu (zones tactiles de 44 px, CLS 0).

**26 et 27/11 : Meta Ads**
- Stratégie recentrée sur les **praticiens de santé au naturel** (ils mettent les produits dans leurs cures) :
  **30 € par jour**, un seul ensemble « Praticiens », pubs A1 « cures » et A2 « test », A3 « cabinet » en réserve à J7.
- Compte Meta créé et réglé avec Claude dans Chrome : Page 1562178356968644, compte publicitaire « YAC – Eqology Yves »
  1115842077938719, pixel 1114935464677335, conversion personnalisée « Demande de rappel » 1480872903511367.
  Annonceur et payeur déclarés : ZENCO SAS (à passer à YAC).
- Facture 1004 refaite en **facture globale au nom de YAC** : agent Ads 1 500 €, site 3 000 €, remise −1 500 €,
  soit 3 000 € HT / 3 600 € TTC (Damien a choisi de modifier la 1004 plutôt que d'émettre un avoir).
- Guide « ajouter votre carte bancaire » pour Yves (`~/Downloads/Guide carte bancaire Meta - Yves.pdf`).

**29/11 au 01/12 : le vocabulaire d'Yves**
- Rétribution de suivi, parrain, YAC : appliqués sur la page partenaire, le pied de page, les mentions, le PDF LinkedIn
  (nouvelle page « Devenir partenaire » avec QR vers la page partenaire) et la page ouverte par l'ancien QR.
- Prix alignés sur eqology.com (30/11), puis remplacés par sa liste en abonnement (02/12).
- LinkedIn : bannière 1584 × 396 et photo de profil régénérée avec Kie (fond gris conseillé, à faire valider par Yves).
- Page partenaire : haut de page allégé (version A choisie par Damien), même menu et même pied que le reste du site.

**02/12**
- Prix en abonnement d'Yves partout, mention « en abonnement », 3 produits de collagène ajoutés au rayon Beauté.
- T-186 : la carte « Un parrain disponible » et l'étape 4 de la page partenaire disaient encore « les premières semaines » ; corrigé, en ligne (ef2021f).
- T-187 : PDF LinkedIn, « ne cite aucun produit » sans gras (Yves dit « page d'accueil » pour la page 1 du PDF).

**03/12**
- T-200 / T-201 : nouvelle adresse et portable retiré, sur le site V2 (2d520cb), l'ancien site (63b7290) et le PDF LinkedIn
  (`~/Downloads/Yves - Présentation LinkedIn 03-12.pdf`). En ligne sur les deux sites.
- Les notes internes (`HANDOFF.md`, `CLAUDE.md`, `RETOURS.md`, `carnet/`) étaient servies en ligne : `*.md` et `carnet/` ajoutés aux deux `.vercelignore`.
- La page Facebook d'Yves n'a pas été vérifiée (pas d'accès à Chrome) : regarder si elle affiche encore le portable ou l'ancienne adresse.

## Ce qui reste

- [x] T-141 / T-188 · carte bancaire : ajoutée par Yves au compte 1115842077938719 (02/12).
- [x] T-180 / T-181 · bannière LinkedIn : « Les oméga-3, mesurés et accompagnés par un conseiller. » (02/12)
- [x] T-182 · PDF LinkedIn et bannière : « un parrain disponible tout au long de votre parcours, qui vous accompagne dans votre réussite » (02/12). Le site garde la phrase du 01/12.
- [ ] **T-183 · prix sur Instagram** : sans doute la boutique vue depuis Instagram, corrigée par T-179 ; à confirmer avec Yves.
- [ ] PDF LinkedIn : la pastille « Sans engagement » voisine « un abonnement » ; la retirer ? (question posée à Damien le 01/12).
- [ ] Meta : passer l'annonceur et le payeur de ZENCO SAS à YAC.
- [ ] Meta : créer la campagne en brouillon depuis une session du CRM, avec le prompt `mission/prompt-campagne-meta.md`
      (objectif Prospects, événement Lead, 30 € par jour, A1 et A2), relire les textes
      `annonces.md` (« commission » côté pub), puis lancer au feu vert.
- [ ] Les demandes de rappel arrivent à Damien : décider si elles vont aussi à Yves (variable `LEAD_EMAIL_TO`, non changée).
- [ ] Retours #5 et #7 (13 et 14/11) : un calendrier de prise de rendez-vous, comme « le hollandais » et « Join the team ».
- [ ] Yves valide sa photo de profil Kie.

## Pièges déjà payés

- Une demande d'Yves sur le « PDF » vise aussi la page ouverte par son QR code, mais jamais les visuels des pubs Meta.
- `git add -A`, `git commit -a` et un `rm -f` dans la même commande qu'un push sont refusés par un hook : commandes séparées, fichiers nommés.
- Après un déploiement, la première requête peut encore servir l'ancienne page : recharger avant de conclure.
- Tout fichier commité hors des dossiers exclus part en ligne : une note interne se range dans un dossier exclu ou en `.md`.
- Les grandes images d'eqology.com hors cache renvoient leur logo par défaut : prendre les images du cache `568x578`.
- Un fichier d'identité d'Yves traîne dans `~/Downloads` : ne jamais l'utiliser ni le citer.
- La clé Kie est lue dans `~/heyfuture-website/.env.local` (`KIE_API_KEY`), jamais recopiée.
