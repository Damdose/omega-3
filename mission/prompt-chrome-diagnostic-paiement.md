Tu travailles dans le Meta Business Suite de Damien (Heyfuture), portefeuille « YAC » (ID 1681834246946337), compte publicitaire « YAC – Eqology Yves » (1115842077938719). Objectif : comprendre pourquoi le compte est bloqué en « Paiement requis » et le débloquer si c'est possible sans saisir aucune donnée de carte.

CE QU'ON SAIT DÉJÀ (par l'API, 04/12)
- Le 02/12 à 15 h 11 (heure de Paris), le jour où Yves a ajouté sa carte, Meta a passé le compte de « Activé » à « Paiement requis ». C'est le seul événement de son journal.
- Dépensé : 0 €. Solde dû : 0 €. Carte par défaut : Visa ••1050, expire 04/28. Portefeuille non vérifié.
- Hypothèse principale : la vérification de la carte (autorisation temporaire ou 3D Secure) a échoué à l'ajout.

DIAGNOSTIC, en lecture seule, dans cet ordre
1. Qualité du compte : https://business.facebook.com/accountquality/?business_id=1681834246946337
   Relève toute restriction ou alerte sur le portefeuille YAC, le compte pub 1115842077938719 ou la Page 1562178356968644 (motif exact, date, bouton proposé).
2. Facturation : https://business.facebook.com/billing_hub/payment_settings/?asset_id=1115842077938719&business_id=1681834246946337
   - la bannière en haut (texte exact) ;
   - l'état de la Visa ••1050 : « vérifiée », « action requise », « échec », « en attente » ? Son type (crédit, débit, prépayée) si Meta l'affiche ;
   - y a-t-il d'autres moyens de paiement, un seuil de facturation, un plafond de dépenses du compte ?
   - l'onglet « Activité de paiement » / « Transactions » : y a-t-il une tentative échouée le 02/12, avec son motif ?
3. Boîte de réception du Business Suite (https://business.facebook.com/latest/inbox/ puis notifications) : un message de Meta sur le paiement ou la vérification depuis le 02/12 ? Recopie son texte, sans aucun numéro.
4. Centre d'aide du compte : s'il y a un lien « Résoudre », « Vérifier le moyen de paiement », « Réessayer » ou « Réactiver le compte », note-le sans cliquer.

DÉBLOCAGE, seulement après avoir rendu le diagnostic à Damien
5. Si un bouton « Réessayer » / « Vérifier la carte » / « Réactiver » existe : dis à Damien que cliquer peut envoyer une demande de validation 3D Secure sur le téléphone d'Yves, qui devra l'accepter dans les minutes qui suivent. Clique seulement après un « vas-y » écrit de Damien.
6. Si une restriction de qualité du compte apparaît avec « Demander un examen » : montre le motif et attends l'accord de Damien.
7. Si le seul remède est une autre carte ou un appel à la banque : dis-le clairement. C'est à Yves de le faire.

RÈGLES
- Ne tape jamais de mot de passe, de code, ni de donnée de carte. N'ajoute ni ne supprime aucun moyen de paiement. Aucun paiement.
- N'affiche aucun numéro complet, aucune facture détaillée, aucune donnée d'identité : type et 4 derniers chiffres au plus.
- Ne crée, ne modifie et ne publie aucune campagne. Ne touche à aucun autre portefeuille.
- Un écran différent de ce qui est décrit : décris ce que tu vois et demande avant de continuer.

À LA FIN, un tableau « Point vérifié · ce que Meta affiche · ce qu'on peut faire », puis une phrase : « Bloqué parce que … » et « Pour débloquer : … (qui le fait) ».
Si le compte repasse « Actif », dis à Damien : « C'est débloqué. Lance dans le Terminal : node ~/Documents/omega-3/mission/lancer-campagne-meta.mjs --lancer ».
