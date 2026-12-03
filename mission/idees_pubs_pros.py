# -*- coding: utf-8 -*-
"""Idées de pubs Meta pour recruter des praticiens (03/12/2026), format EXPLICATION. Des idées, pas des visuels.
python3 -I mission/idees_pubs_pros.py

Damien, 03/12 : « tes ads n'ont pas de sens, un professionnel de santé ne cliquera jamais », « je veux plus de propositions »,
« on doit avoir les bonnes idées », « pas besoin de décliner en plusieurs formats ». Méthode : skill copywriting (malaise → vision →
chemin, test « désormais, vous pouvez »), parole réelle des praticiens (recherche du 03/12), pubs pour praticiens qui durent
(relevé scraper-pubs-meta du 03/12)."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/Documents/crm-heyfuture/docs/chantier-skills/formats'))
import explication as X

def idee(titre, court, accroche, texte, malaise, clique, attention=None, ton=None):
    pts = [dict(titre='Son malaise aujourd’hui', texte=malaise),
           dict(titre='Pourquoi il clique', texte=clique, ton='ok')]
    if attention:
        pts.append(dict(titre='À vérifier avant de produire', texte=attention))
    return dict(titre=titre, court=court,
                intro=[f'<b>Sur l’image</b> : « {accroche} »', f'<b>Première ligne du texte</b> : « {texte} »'],
                points=pts)

cfg = dict(
    onglet='Idées de pubs praticiens · Yves',
    oeil='Yves Coignard · idées de pubs Meta · 3 décembre 2026',
    titre='Huit idées de pubs qui parlent d’abord du métier du praticien, et du revenu ensuite',
    chapo='Les pubs précédentes partaient de nous : la marque, la commission, « qui encaisse ». Un naturopathe qui lit ça se sent pris pour un vendeur et passe. Ces huit idées partent de ce qui le travaille vraiment (des consultants qui ne reviennent pas, des conseils qu’il ne peut pas prouver, des compléments au hasard), et le revenu arrive comme une conséquence. Aucune n’est encore dessinée : on choisit les idées d’abord.',
    logo=os.path.join(ICI, '..', 'assets', 'images', 'eqology-eq.png'),
    polices=dict(titre='Space Grotesk', texte='DM Sans',
                 lien='https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,600;9..40,700&family=Space+Grotesk:wght@500;600;700&display=swap'),
    couleurs=dict(rouge='#335075', vert='#3d8691', jaune='#A88C5C'),
    variables={'fond': '#FAFAF8', 'trait': '#ECEAE4', 'vert-pale': '#EEF8F9'},
    css='.page>*{min-width:0}',
    parties=[
        dict(
            titre='Ce qu’un praticien a en tête quand il fait défiler son fil',
            court='Le praticien',
            schema=X.flux([('Son malaise', 'consultants qui ne\nreviennent pas', 'mal'), ('Ce qu’il veut', 'des suivis, des\nconseils prouvés', 'fort'),
                           ('Le chemin', 'le test, la cure,\nson lien', 'ok')],
                          legende='Le revenu est la conséquence du chemin, jamais l’accroche'),
            points=[
                dict(titre='Les produits font partie de son revenu',
                     texte='Selon L’Étudiant, le revenu d’un naturopathe dépend « du nombre de patients reçus et des ventes de produits naturels associés aux consultations ». Recommander des compléments est son quotidien ; ce qui le gêne, c’est de passer pour un vendeur.'),
                dict(titre='Son vrai souci : que ses consultants reviennent',
                     texte='Les consultations ne sont pas remboursées par la Sécurité sociale, et il doit « s’assurer une clientèle fidèle pour pouvoir vivre de son activité » (guide Legalstart). Un consultant qui ne revient pas, c’est un revenu perdu.'),
                dict(titre='Sources',
                     texte='<a href="https://www.letudiant.fr/metiers/secteur/paramedical/naturopathe.html">L’Étudiant, fiche métier naturopathe</a> · <a href="https://www.legalstart.fr/fiches-pratiques/professions-liberales/devenir-naturopathe/">Legalstart, devenir naturopathe</a> · pubs pour praticiens relevées le 03/12 dans la bibliothèque Meta (skill scraper-pubs-meta).'),
                dict(titre='Ses mots',
                     texte='Il se dit « éducateur de santé » et parle de ses « consultants » (un kiné ou un diététicien, de ses « patients »). Il « conseille », il ne « vend » pas.'),
            ],
            donc='chaque pub nomme son métier, part de son malaise, montre ce qui change pour ses consultants, et dit le revenu en dernier, sans mot de commerçant.',
        ),
        idee('Idée 1 · Le rendez-vous de suivi qu’on a envie d’honorer', 'Le suivi',
             'Vos consultants reviennent-ils après la première séance ?',
             'Naturopathes : un test oméga‑3 avant la cure, un second quelques mois après. Vos consultants reviennent comparer leurs résultats avec vous, et chaque commande de leur cure vous rapporte une commission.',
             'Beaucoup de consultants ne reviennent pas après une ou deux séances. Sans suivi, pas de fidélité, et pas de revenu régulier.',
             'C’est son problème n° 1, et l’idée lui donne une raison concrète de revoir chaque consultant. Le revenu arrive deux fois : la consultation de suivi, puis la commission.',
             ton='ok'),
        idee('Idée 2 · Le conseil qui se prouve', 'La preuve',
             'Et si vos conseils en oméga‑3 se lisaient sur une prise de sang ?',
             'Le test Eqology se fait à domicile, au bout du doigt, et un laboratoire indépendant l’analyse. Votre consultant voit son équilibre oméga‑6 / oméga‑3 avant la cure, puis après.',
             'Il conseille des oméga‑3 sans pouvoir montrer l’effet ; certains consultants doutent, d’autres arrêtent la cure.',
             'Un outil qui rend son conseil objectif et le crédibilise. Il comprend l’intérêt pour sa pratique avant même de penser au revenu.'),
        idee('Idée 3 · Les oméga‑3 au hasard', 'Le hasard',
             'Vos consultants achètent leurs oméga‑3 au hasard ?',
             'Supermarché, pharmacie, internet : vous ne savez pas ce qu’ils prennent. Avec votre lien, ils commandent une huile de Norvège, pêche certifiée MSC, et vous touchez une commission sur chaque commande.',
             'Il conseille, puis le consultant achète n’importe quoi ailleurs. Il perd la main sur la qualité, et la vente part chez un autre.',
             'Il reprend la main sur ce que prend son consultant. La commission arrive comme une conséquence logique : c’est son conseil qui a créé l’achat.'),
        idee('Idée 4 · Sans stock au cabinet', 'Sans stock',
             'Vous vendez des compléments au cabinet ? Arrêtez de stocker.',
             'Vos consultants commandent en ligne avec votre lien ; Eqology encaisse, livre et gère le service client. Vous gardez votre commission, sans stock, sans caisse, sans colis.',
             'Ceux qui vendent déjà au cabinet avancent le stock, encaissent, gèrent les ruptures.',
             'Pour cette partie des praticiens, le bénéfice est immédiat et concret : la même marge, sans les contraintes.'),
        idee('Idée 5 · Le kiné ou l’ostéo qui n’est pas nutritionniste', 'Sans être nutritionniste',
             'Kiné, ostéo : vos patients vous demandent quoi prendre ?',
             'Vous n’êtes pas nutritionniste, et vos patients vous posent la question quand même. Un test oméga‑3 à domicile leur répond avec un chiffre, et vous recommandez la cure sans vous improviser expert.',
             'Ses patients lui demandent des conseils de nutrition qui sortent de son métier ; il n’ose pas répondre.',
             'Le test répond à sa place, avec un résultat de laboratoire. Il ajoute un service sans sortir de son rôle.'),
        idee('Idée 6 · L’essai sur soi', 'L’essai',
             'Testez-le sur vous avant d’en parler à vos consultants.',
             'Praticiens : faites le test oméga‑3, suivez la cure, refaites le test. Le kit de bienvenue de 99 € vous est remboursé. Vous en parlerez ensuite en connaissance de cause.',
             'Il ne recommande jamais un produit qu’il n’a pas essayé, et il se méfie des marques qu’il ne connaît pas.',
             'La porte d’entrée la plus douce : on lui propose d’essayer, pas de vendre. C’est le format de Lang gesund, distributeur Eqology en Allemagne (« participants recherchés »).',
             attention='Le coût se dit toujours « un abonnement et un kit de 99 € remboursé » dans le texte de la pub (règle d’Yves).'),
        idee('Idée 7 · La visio entre praticiens', 'La visio',
             '30 minutes pour intégrer le test oméga‑3 à vos consultations',
             'Une visio réservée aux praticiens : comment proposer le test, lire les résultats avec un consultant, et ce que le partenariat vous rapporte. Gratuite, sans engagement.',
             'Il n’a pas le temps d’un appel commercial, et il veut comprendre avant d’être rappelé.',
             'S’inscrire à une visio engage moins que laisser son numéro : plus de demandes. C’était la campagne C du plan du 25/11.',
             attention='Yves doit pouvoir animer cette visio à une date fixe.'),
        idee('Idée 8 · Vos conseils, une source de revenu', 'Le revenu',
             'Vos conseils en oméga‑3 peuvent devenir un revenu régulier.',
             'Naturopathes, diététiciens, kinés, ostéopathes : quand vos consultants commandent leur cure avec votre lien, vous touchez une commission, renouvellements compris. Sans stock, sans rien vendre au cabinet.',
             'Ses revenus sont variables et souvent modestes au démarrage.',
             'L’angle revenu, dit sans mot de commerçant. C’est celui de la pub la plus durable du relevé (PureBulk, 437 jours : « vous recommandez déjà des compléments ? »). À garder pour ceux que le revenu fait cliquer.',
             attention='Mention obligatoire dans le texte : « Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti. »'),
        dict(
            titre='Ce que je testerais en premier',
            court='À tester',
            deux=[
                dict(titre='Les trois idées de départ',
                     texte='<b>Idée 1 « Le suivi »</b> : elle touche son problème n° 1.<br><b>Idée 3 « Le hasard »</b> : elle rend la commission légitime.<br><b>Idée 8 « Le revenu »</b> : l’angle direct, en témoin.'),
                dict(titre='Comment on les juge',
                     texte='Trois pubs, 10 € chacune, sept jours. On garde celle qui amène le plus de praticiens rappelés par Yves, pas celle qui fait le plus de clics.'),
            ],
            donc='on choisit d’abord les idées. Le visuel vient ensuite, une seule version par idée retenue.',
        ),
    ],
    decision='On teste en premier les idées 1 « Le suivi », 3 « Le hasard » et 8 « Le revenu » : oui ou non ?',
)

sortie = os.path.join(ICI, 'idees-pubs-pros.html')
open(sortie, 'w').write(X.document(cfg))
print(sortie)
