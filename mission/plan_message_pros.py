# -*- coding: utf-8 -*-
"""Plan du message des pubs Meta praticiens (03/12/2026), format EXPLICATION.
python3 -I mission/plan_message_pros.py

Damien, 03/12 : « la pub doit être sur devenir business partner », « gain de revenu », « réfléchis bien, faut que ce soit explicite
pour quelqu'un qui est sur une pub, un professionnel de santé », « qui ne connaît pas Eqology », « utilise les bons mots »,
« on doit comprendre facilement la proposition ». Ce plan fixe la phrase, les mots et l'ordre de lecture ; le lot 3 des créas en sort."""
import os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.expanduser('~/Documents/crm-heyfuture/docs/chantier-skills/formats'))
import explication as X

cfg = dict(
    onglet='Le message des pubs praticiens · Yves',
    oeil='Yves Coignard · plan du message Meta · 3 décembre 2026',
    titre='Un praticien qui ne connaît pas Eqology doit comprendre l’offre en deux secondes : à qui on parle, ce qu’il y gagne, comment ça marche',
    chapo='Les lots 1 et 2 parlaient de nous : la marque, le test, « business partner ». Un naturopathe qui fait défiler son fil ne connaît ni Eqology ni ce mot. Il s’arrête s’il se reconnaît et s’il comprend tout de suite ce qu’on lui propose. Ce plan fixe la phrase, les mots et l’ordre de lecture ; le lot 3 en sort directement.',
    logo=os.path.join(ICI, '..', 'assets', 'images', 'eqology-eq.png'),
    polices=dict(titre='Space Grotesk', texte='DM Sans',
                 lien='https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,600;9..40,700&family=Space+Grotesk:wght@500;600;700&display=swap'),
    couleurs=dict(rouge='#335075', vert='#3d8691', jaune='#A88C5C'),
    variables={'fond': '#FAFAF8', 'trait': '#ECEAE4', 'vert-pale': '#EEF8F9'},
    css='.page>*{min-width:0}',
    parties=[
        dict(
            titre='Celui qui voit la pub ne connaît pas Eqology : il s’arrête seulement s’il se reconnaît',
            court='Le lecteur',
            schema=X.flux([('Il fait défiler', 'une seconde par pub'), ('Il se reconnaît', 'son métier est écrit', 'fort'),
                           ('Il comprend', 'ce qu’il y gagne'), ('Il demande', 'un rappel sous 48 h', 'ok')],
                          legende='Si la première ligne ne nomme pas son métier, il ne lit pas la deuxième'),
            points=[
                dict(titre='Ce qu’il sait déjà',
                     texte='Il conseille des compléments à ses patients, souvent des oméga‑3. Il ne connaît pas Eqology, ni le test, ni le mot « business partner ».'),
                dict(titre='Ce qu’il doit comprendre',
                     texte='Qu’on s’adresse à lui, qu’il peut toucher une commission sur ce qu’il recommande déjà, et qu’il n’a rien à vendre ni à stocker.'),
                dict(titre='Ses mots à lui',
                     texte='Un naturopathe parle de ses « consultants », un kiné ou un diététicien de ses « patients ». On écrit « vos patients » dans le titre et « patients ou consultants » dans le texte.'),
            ],
            donc='le métier vient en premier, en gros. La marque vient après, et toujours avec ce qu’elle est : des oméga‑3 de Norvège et un test sanguin à domicile.',
        ),
        dict(
            titre='La proposition tient en une phrase, et chaque pub la dit en entier',
            court='La phrase',
            intro=['« Vous recommandez déjà des oméga‑3 à vos patients ? Avec Eqology, ils les commandent en ligne avec votre lien, et vous touchez une commission sur chaque commande, sans stock ni vente au cabinet. »'],
            deux=[
                dict(titre='Lots 1 et 2 : ce que le praticien lisait', ton='mal',
                     texte='« Ajoutez le test oméga‑3 à vos cures. » « Devenez business partner Eqology. » Il fallait déjà connaître Eqology pour comprendre l’offre.'),
                dict(titre='Lot 3 : ce qu’il lit',
                     texte='« Naturopathes, diététiciens, kinés, ostéopathes. Vous recommandez des oméga‑3 ? Touchez une commission à chaque commande. » Son métier, son geste, son gain.'),
            ],
            donc='le titre dit le gain en clair. Le mécanisme et la marque viennent juste dessous, en une ligne.',
        ),
        dict(
            titre='Les bons mots : ceux du praticien, jamais le jargon de la marque',
            court='Les mots',
            comparatif=dict(colonnes=['On écrit', 'On n’écrit pas'], lignes=[
                ('Le public', ('Naturopathes, diététiciens, kinés, ostéopathes', 'ok'), ('Un public vague (« vous »)', 'mal')),
                ('Le gain', ('Une commission à chaque commande, un complément de revenu', 'ok'), ('Un montant, « revenu rapide », « opportunité »', 'mal')),
                ('La marque', ('Eqology, marque norvégienne d’oméga‑3 et de test à domicile', 'ok'), ('« Eqology » seul, sans dire ce que c’est', 'mal')),
                ('Le rôle', ('Vous recommandez, vos patients commandent avec votre lien', 'ok'), ('« Vendre », « distribuer », « réseau »', 'mal')),
                ('Le statut', ('« Business partner » à la fin, une fois l’offre comprise', 'ok'), ('« Business partner » en titre', 'mal')),
                ('Le coût', ('Un abonnement et un kit de 99 € remboursé', 'ok'), ('« Gratuit », « sans aucun frais »', 'mal')),
            ]),
            points=[
                dict(titre='La règle de Meta sur les offres de revenu', ton='ok',
                     texte='Pas de montant, le fonctionnement décrit en entier, et la mention « Ce que vous gagnez dépend de votre activité. Aucun revenu n’est garanti. » sur le visuel comme dans le texte.'),
                dict(titre='Ce qui ne bouge pas',
                     texte='Ni « rétribution de suivi » ni « parrain » sur les pubs (règle du 02/12). « Distributeur indépendant Eqology » partout.'),
            ],
        ),
        dict(
            titre='Une pub se lit dans cet ordre, du plus gros au plus petit',
            court='L’ordre',
            schema=X.etapes_num([('Qui', 'les métiers\nnommés'), ('Ce qu’il gagne', 'une commission\nà chaque commande'),
                                 ('Comment', 'son lien, Eqology\nencaisse et livre'), ('Et ensuite', 'rappel sous 48 h,\nkit remboursé')],
                                resultat='La mention sur le revenu ferme la marche, lisible'),
            points=[
                dict(titre='Sur le visuel',
                     texte='Quatre étages, pas plus : les métiers, le titre, une ligne sur le fonctionnement, puis le pied (kit, rappel, mention, logo). La photo montre le cabinet et les produits, jamais un client présenté comme tel.'),
                dict(titre='Dans la vidéo',
                     texte='La première seconde affiche les métiers et le titre, puis les trois temps (vous recommandez, ils commandent, Eqology livre), et enfin la carte « Devenez business partner Eqology ».'),
            ],
        ),
        dict(
            titre='Deux pubs, deux façons d’entrer, la même proposition',
            court='Les pubs',
            deux=[
                dict(titre='Pub 1 · « Vous recommandez déjà »',
                     texte='<b>Visuel</b> : « Naturopathes, diététiciens, kinés, ostéopathes » puis « Vous recommandez des oméga‑3 ? Touchez une commission à chaque commande. »<br><b>Titre Meta</b> : Une commission sur vos recommandations.<br>Elle part de ce qu’il fait déjà : c’est l’entrée la plus naturelle.'),
                dict(titre='Pub 2 · « Le complément de revenu »',
                     texte='<b>Visuel</b> : « Praticiens de santé : un complément de revenu, sans rien vendre au cabinet. »<br><b>Titre Meta</b> : Praticiens : un complément de revenu.<br>Elle répond d’avance à son objection : « je ne veux pas devenir vendeur ».'),
            ],
            donc='on lance les deux à 15 € chacune. À J7, on garde celle qui coûte le moins par praticien rappelé.',
        ),
        dict(
            titre='Ce que je fais maintenant',
            court='La suite',
            points=[
                dict(titre='Le lot 3, lancé', ton='ok',
                     texte='Les deux pubs en variantes Charte et Photo, en fil et en story, plus une vidéo chacune. Les textes Meta exacts vont dans annonces.md.'),
                dict(titre='La page d’arrivée, à ton feu vert',
                     texte='Elle titre « Proposez Eqology à vos patients ». Pour que le praticien retrouve la promesse de la pub, elle devrait reprendre « Touchez une commission à chaque commande ». Je ne la change pas sans ton oui.'),
            ],
        ),
    ],
    decision='Le lot 3 est lancé sur ce plan. J’aligne aussi le titre de la page d’arrivée sur « Touchez une commission à chaque commande » : oui ou non ?',
)

sortie = os.path.join(ICI, 'plan-message-pros.html')
open(sortie, 'w').write(X.document(cfg))
print(sortie)
