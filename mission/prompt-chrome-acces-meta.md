Tu travailles dans le Meta Business Suite de Damien (Heyfuture). Objectif : donner au cockpit Heyfuture d'Eqology un accès Meta qui lui est propre, limité au seul compte publicitaire d'Yves Coignard, pour qu'il lise les chiffres et puisse monter des campagnes.

CONTEXTE
- Portefeuille business : « YAC » (ID 1681834246946337). Il porte :
  - le compte publicitaire « YAC – Eqology Yves » (1115842077938719) ;
  - le pixel (1114935464677335) ;
  - la Page « Yves Coignard · Distributeur indépendant Eqology » (1562178356968644).
- Aujourd'hui, ce portefeuille n'a ni application ni utilisateur système. N'utilise aucune application d'un autre portefeuille, par exemple « agent-heyfuture-detective » ou « Bootcamp IA Marjolaine ».

ÉTAPES
1. Ouvre https://business.facebook.com/latest/settings/system_users?business_id=1681834246946337. Vérifie que Damien est administrateur du portefeuille YAC. Sinon, arrête-toi et dis-le.
2. Crée l'application sur https://developers.facebook.com/apps :
   - « Créer une app », nom « Cockpit Eqology », type « Entreprise » (Business) ;
   - rattache-la au portefeuille YAC ;
   - ajoute le produit « API Marketing » (Marketing API) ;
   - laisse-la en mode développement.
3. Retourne dans les paramètres du portefeuille YAC, « Utilisateur(ice)s système » → « Ajouter » :
   - nom « cockpit-eqology », rôle « Employé » (pas administrateur).
4. Sur cet utilisateur système, « Attribuer des éléments » :
   - compte publicitaire 1115842077938719 : contrôle total (gérer les campagnes) ;
   - pixel / jeu de données 1114935464677335 : contrôle total ;
   - Page 1562178356968644 : seulement la permission de créer des publicités (pas la gestion de la Page) ;
   - application « Cockpit Eqology » : contrôle total.
5. Prépare le jeton : sur l'utilisateur système, « Générer un jeton » :
   - application « Cockpit Eqology », expiration « Jamais » ;
   - permissions : ads_management, ads_read, business_management, pages_show_list, pages_read_engagement.
   ARRÊTE-TOI AVANT de cliquer sur le bouton final « Générer ». Dis à Damien : « Clique sur Générer, copie le jeton, puis lance dans le Terminal : zsh ~/cockpits/chantiers/eqology/poser-jeton.sh ».
6. Facultatif, si l'écran le permet : dans les paramètres du compte publicitaire 1115842077938719, la déclaration européenne « bénéficiaire et payeur ». Passe les deux de « ZENCO SAS » à « YAC SAS ». Note l'état avant et après ; si Meta bloque, ne force pas.

RÈGLES
- Ne tape jamais de mot de passe ni de code. Si Meta en demande un, arrête-toi et laisse Damien le saisir.
- Ne lis pas, ne recopie pas et n'affiche pas le jeton : c'est Damien qui le copie.
- Ne publie aucune campagne, ne touche pas aux moyens de paiement, ne modifie rien dans les autres portefeuilles.
- Un écran différent de ce qui est décrit : décris ce que tu vois et demande avant de continuer.

À LA FIN, rends un tableau « Élément · état », avec ces lignes :
- l'application (son ID) ;
- l'utilisateur système (son ID) ;
- chaque élément attribué, avec son niveau d'accès ;
- les permissions préparées pour le jeton ;
- le bénéficiaire et le payeur (avant / après).
