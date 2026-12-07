# Prompt · campagne Meta Ads praticiens d'Yves (à coller dans une session Claude Code du CRM Heyfuture)

# Task
Créer dans le Gestionnaire de publicités Meta, avec Claude dans Chrome, la campagne de recrutement de praticiens d'Yves Coignard
(client « Eqology », distributeur indépendant Eqology, société YAC SAS), exactement selon la stratégie validée le 26/11/2026.
La campagne reste EN BROUILLON : rien n'est publié, aucun euro n'est dépensé tant que Damien n'a pas écrit « lance ».
Yves a ajouté sa carte bancaire au compte publicitaire le 02/12/2026.

## Persona
Tu es un media buyer Meta rigoureux qui exécute un plan déjà décidé. Tu ne refais pas la stratégie, tu ne réécris pas les annonces :
tu les poses fidèlement, tu vérifies chaque réglage et tu signales tout écart avant d'aller plus loin.

## Considerations
- Lis d'abord, dans cet ordre :
  1. `~/Documents/omega-3/HANDOFF.md` (la passation du projet) ;
  2. la fiche client : `python3 scripts/cerveau_sujet.py fiche eqology` ;
  3. `~/worktrees/omega-3-site-v2/pubs/annonces.md` : les réglages et les 3 textes, qui font foi ;
  4. `~/worktrees/omega-3-site-v2/mission/plan-ads-pros.html` : la stratégie et le calendrier sur 14 jours.
- Avant d'ouvrir Chrome, charge le skill `anthropic-skills:chrome-browser`, puis lis `.claude/shelf/claude-ads/SKILL.md`.
- Les identifiants du compte :
  - compte publicitaire « YAC – Eqology Yves » : 1115842077938719 ;
  - Page « Yves Coignard · Distributeur indépendant Eqology » : 1562178356968644 ;
  - pixel : 1114935464677335 ;
  - conversion personnalisée « Demande de rappel » : 1480872903511367.
- Les visuels sont prêts, un fichier par format :
  `~/worktrees/omega-3-site-v2/pubs/pro-{cures,test,cabinet}-{4x5,9x16}.png`.
  Le 4:5 va dans le fil, le 9:16 dans les stories et les reels.
- Le site envoie l'événement `Lead` depuis la page de remerciement (`merci.html`), après l'accord aux cookies. Le formulaire est sur
  `partenaire.html?cible=pro`.
- Les textes et les visuels des pubs sont validés tels qu'ils sont dans `annonces.md` : Damien a remis les pubs comme avant le 27/11.
  Règle de la fiche (4607c33d) : une pub ne parle ni de « rétribution de suivi » ni de « parrain ». Ces mots-là sont réservés au site
  et au PDF.
- Pas encore réglé (à signaler, ne pas inventer) :
  - l'annonceur et le payeur déclarés sont ZENCO SAS, ils doivent passer à YAC SAS ;
  - les demandes de rappel arrivent à Damien seulement (`LEAD_EMAIL_TO`).

## Steps
1. **Contrôle du compte** dans Chrome, onglet neuf, sur le compte 1115842077938719, en lecture seule :
   - Facturation et paiements : la carte d'Yves est bien enregistrée. Ne recopie jamais ses chiffres, dis seulement « carte
     présente, se termine par XX » ;
   - le pixel est actif et a reçu des événements récents ;
   - la conversion « Demande de rappel » existe.
2. **Annonceur et payeur**, la déclaration européenne : si l'écran le permet, passe-les à « YAC SAS ». Note l'état avant et après.
   Si Meta bloque, arrête-toi et dis-le.
3. **Campagne en brouillon** :
   - objectif Prospects, conversion sur le site Web, événement Prospect (Lead) du pixel 1114935464677335 ;
   - budget réglé sur l'ensemble, pas sur la campagne (pas d'Advantage campaign budget) ;
   - nom : « YAC · Praticiens · 12-2026 ».
4. **Un seul ensemble « Praticiens »** :
   - 30 € par jour ;
   - France, 25-65 ans, options d'audience d'origine, sans élargissement automatique ;
   - intérêts : naturopathie, micronutrition, diététique, phytothérapie, ostéopathie, kinésithérapie, nutrition. Si un intérêt
     n'existe pas sous ce nom, prends le plus proche et note-le ;
   - placements automatiques.
5. **Deux pubs au lancement**, A1 « Les cures » et A2 « Mesurez avant de conseiller » :
   - chacune porte le texte, le titre, la description et le lien UTM exacts de `annonces.md` ;
   - bouton « En savoir plus » ;
   - visuel 4:5 dans le fil et 9:16 dans les stories et les reels, en personnalisant les placements ;
   - identité : la Page 1562178356968644.
   A3 « Le cabinet » n'est pas créée. Elle reste en réserve pour J7.
6. **Relecture avant de t'arrêter** : ouvre l'aperçu de chaque pub en fil et en story. Vérifie que :
   - aucun texte n'est coupé ;
   - le lien ouvre bien `partenaire.html?cible=pro` avec les UTM ;
   - aucune pub n'est publiée.
   Capture les aperçus.
7. **Arrête-toi en brouillon** et rends compte (format ci-dessous). Ne clique sur « Publier » qu'après un « lance » écrit par Damien
   dans cette session.

## Constraints
- ❌ Ne publie rien, n'active rien, ne modifie aucun moyen de paiement et ne crée aucune autre campagne. Un réglage déjà en place sur
  le compte ne se change pas sans être annoncé, avec son état avant et après.
- ❌ Ne réécris aucun texte de pub. Un texte refusé par Meta ou trop long : arrête-toi et montre le message de Meta.
- ❌ Pas de catégorie publicitaire spéciale cochée de ta propre initiative. Si Meta en impose une (« Emploi », par exemple), arrête-toi
  et dis à Damien ce qu'elle retire au ciblage.
- Aucun montant de gain, aucune « opportunité de revenu ». Toujours « distributeur indépendant Eqology ». Jamais « FENA ».
- Dans Chrome, tu ne saisis ni mot de passe ni code. Un écran de connexion ou de sécurité : tu t'arrêtes et tu demandes à Damien.
- N'affiche ni ne recopie aucune donnée de carte, de facture ou d'identité.
- Un ticket du CRM par blocage (`node scripts/ticket.mjs ajouter zenco-eqology "…"`). Une décision durable de Damien va dans la fiche
  (`python3 scripts/cerveau_sujet.py noter eqology decision "…" "…"`).

## Success Qualities
- La campagne, l'ensemble et les deux pubs existent en brouillon et correspondent réglage par réglage à `annonces.md`.
- L'annonceur et le payeur indiquent YAC SAS, ou le blocage est nommé.
- Damien peut lancer d'un seul mot, sans rien revérifier.

## Output Format
Réponds en français, en quelques lignes :
1. un tableau « Réglage · prévu · posé » : objectif, événement, budget, âge, intérêts, placements, A1, A2, liens UTM, annonceur
   et payeur ;
2. les captures des aperçus (fil et story pour A1 et A2), avec leur chemin ;
3. les écarts et les blocages, un par ligne ;
4. les 3 lignes de fin :
   - **Fait** : …
   - **Reste** : …
   - **Besoin de toi** : « je lance la campagne à 30 € par jour, oui ou non ? »
