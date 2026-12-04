Tu travailles dans le Meta Business Suite de Damien (Heyfuture), portefeuille « YAC » (ID 1681834246946337). Objectif : lever les deux verrous qui bloquent la campagne Meta d'Yves Coignard (distributeur indépendant Eqology), pour qu'elle parte à 20 € par jour.

VERROU 1 · LE PAIEMENT DU COMPTE PUBLICITAIRE (1115842077938719, « YAC – Eqology Yves »)
1. Ouvre https://business.facebook.com/billing_hub/accounts/details?asset_id=1115842077938719&business_id=1681834246946337 (sinon : Gestionnaire de publicités > Facturation et paiements).
2. Relève et dis à Damien : le statut du compte, le solde dû (montant), le motif de l'échec indiqué par Meta, et le moyen de paiement enregistré, en ne donnant QUE son type et ses 4 derniers chiffres.
3. S'il y a un bouton « Payer maintenant » / « Régler le solde » avec la carte déjà enregistrée : annonce le montant exact et ARRÊTE-TOI. Clique seulement si Damien répond « paie » dans cette conversation.
4. Si la carte est refusée, expirée ou s'il faut en ajouter une : ne saisis rien. Dis à Damien qu'Yves doit le faire lui-même depuis son compte, et passe au verrou 2.

VERROU 2 · L'APPLICATION « COCKPIT EQOLOGY » (ID 1440959067760334)
5. Ouvre https://developers.facebook.com/apps/1440959067760334/settings/basic/
   - URL de la politique de confidentialité : https://eqology-france.vercel.app/confidentialite.html
   - Catégorie : « Entreprise et pages ». Enregistre.
6. Passe l'app du mode « Développement » au mode « Public » (interrupteur « Mode de l'app » / « Publier »). Aucun examen d'app n'est nécessaire : seul l'utilisateur système « cockpit-eqology » s'en sert.
7. Dans le portefeuille YAC > Utilisateurs système : supprime « Cockpit » (ID 61597433750804, Admin, sans élément). Garde « cockpit-eqology ».

FIN
8. Rends un tableau « Élément · avant · après » : statut du compte pub, solde dû, paiement, URL de confidentialité, mode de l'app, utilisateur système « Cockpit ».
9. Si le compte pub est « Actif » ET l'app « Public », dis à Damien : « C'est débloqué. Lance dans le Terminal : node ~/Documents/omega-3/mission/lancer-campagne-meta.mjs --lancer ». Sinon, dis précisément ce qui bloque encore.

RÈGLES
- Ne tape jamais de mot de passe, de code, ni de donnée de carte. Un écran de sécurité : arrête-toi et laisse Damien faire.
- N'affiche aucun numéro de carte complet, aucune facture détaillée, aucune donnée d'identité.
- Aucun paiement sans un « paie » écrit de Damien. Ne crée, ne modifie et ne publie aucune campagne : le lancement se fait par le script.
- Ne touche à aucun autre portefeuille ni à aucune autre application.
- Un écran différent de ce qui est décrit : décris ce que tu vois et demande avant de continuer.
