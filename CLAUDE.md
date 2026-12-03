# Omega-3 — sites Eqology d'Yves Coignard (fiche client « Eqology »)

## Ce que c'est
Sites statiques (HTML + fonctions `api/` sur Vercel) pour Yves Coignard, distributeur Eqology
(sociétés ZENCO puis YAC). Deux versions vivent dans ce dépôt :
- `main` / `feat/admin-leads` (ce dossier) : le premier site « Les vertus des oméga-3 », page webinaire,
  prise de rendez-vous, admin des leads. Projet Vercel `omega-3` (adresse citée dans `RETOURS.md` : eqology-omega3.vercel.app).
- `site-v2` (worktree `~/worktrees/omega-3-site-v2`) : la mission V2, boutique, page partenaire,
  PDF LinkedIn. Projet Vercel `eqology-france` (eqology-france.vercel.app). C'est là que se fait le travail actuel.
L'ancien domaine `fena-eqology.vercel.app` ne sert plus qu'à rediriger (QR code imprimé), via `vercel.json`.

## Sources de vérité
- **`HANDOFF.md` : la passation complète (client, où vit quoi, mise en ligne, historique, ce qui reste). À lire d'abord.**
- Retours d'Yves : tickets T-n du CRM (les commits citent `T-n`) ; ancien suivi dans `RETOURS.md`.
- Mission, devis, factures, stratégie : `mission/` (générés par les scripts `*.py`, jamais publiés).
- Veille concurrents : `veille/yves-2026-11/`. Webinaire (deck, bannières) : `webinaire/`.
- `.vercelignore` exclut `mission/`, `veille/`, `webinaire/`, `.claude/`, `carnet/` et les `*.md` : rien de privé ne part en ligne.

## Faits métier à ne jamais redemander
- Plus aucune mention de FENA, sur aucun support (Damien, 12/11) : uniquement ce que propose Eqology.
- Dire « rétribution de suivi », jamais « commission » ni « rémunération » (30/11).
- Phrase exacte partout (page partenaire, PDF LinkedIn) : « un parrain qui vous accompagne tout au
  long de votre parcours » (01/12).
- Société affichée sur le site et les mentions : YAC (plus ZENCO).
- Coordonnées affichées (Yves, 03/12) : l'adresse coignard.eqology@gmail.com, et plus aucun numéro de portable, sur aucun support.
- Le remboursement du kit de bienvenue à 99 € est acquis : ne plus le faire confirmer.
- Prix : la liste en abonnement d'Yves (02/12) fait foi (`catalogue.js`, `abo: true`, « en abonnement ») ; les autres produits
  gardent le prix eqology.com. Le coût du partenariat se dit « un abonnement et un kit de 99 € remboursé ».
- Pubs Meta : jamais « rétribution de suivi » ni parrain (Damien) ; cible praticiens, 30 € par jour.
- Facturation : Tam Labs, selon `REGLES-FACTURATION.md` (voir le CLAUDE.md du CRM). L'acompte
  ZENCO garde le n° 1004, corrigé avec le SIREN (choix de Damien).
- Le mémo local `.claude/projects/…/project_partnership.md` (cible naturopathes FENA, Typeform) est périmé.

## Design
- Polices du site : Satoshi, Albert Sans, IBM Plex Mono (`assets/fonts/`). Visuels V2 dans `assets/v2/`.
- Une référence donnée = reprendre son UX (parcours, mécanismes), garder la DA du projet ;
  jamais refaire le même visuel sans demande.

## Commandes
- Pas de build : pages HTML servies telles quelles. Aperçu = serveur statique local.
- Déploiement : push GitHub `Damdose/omega-3` (chaque branche a son projet Vercel).

## Secrets
Vercel et `.env` local : `RESEND_API_KEY`, `LEAD_EMAIL_FROM`, `LEAD_EMAIL_TO`, `ADMIN_PASSWORD`,
`BLOB_READ_WRITE_TOKEN` (leads stockés dans Vercel Blob, lus par `api/leads.js`).

## Pièges déjà payés
- 12/11 : le QR code imprimé pointe encore vers fena-eqology.vercel.app. On garde ce QR et on
  redirige ; l'aperçu de l'appareil photo affiche toujours « fena-eqology ». Ne jamais casser ces redirections.
- 29/11 : la demande « rétribution de suivi / YAC » a été annulée puis réappliquée sur `site-v2` :
  vérifier qu'elle est bien présente avant de toucher ces pages.

## Skills
`retours-client` pour chaque message d'Yves ; `design-taste-frontend` + `impeccable` pour le visuel.

## À confirmer par Damien
- `site-v2` (eqology-france) remplace-t-il définitivement le premier site, et `main` est-il à archiver ?
- La branche `feat/admin-leads` doit-elle être fusionnée dans `main` ?
- Un push sur `site-v2` met-il le site d'Yves en ligne sans ton feu vert, ou faut-il attendre ton accord ?
