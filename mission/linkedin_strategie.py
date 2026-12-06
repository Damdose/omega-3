# -*- coding: utf-8 -*-
"""Eqology · Yves Coignard : la prospection des naturopathes sur LinkedIn, quatre approches et leurs messages (04/12/2026).
Damien, 04/12 : « il voudrait lancer des campagnes LinkedIn. Il faudrait qu'on trouve une bonne stratégie pour contacter les
naturopathes, sachant qu'il a écrit aussi un livre sur les oméga-3. Sa stratégie : 1. leur envoyer un premier message en mode
transactionnel, en mode conversation. 2. Présenter ce qu'il a présenté. […] des modèles de campagnes LinkedIn selon les règles 2026
de prospection, et un doc que je pourrais lui envoyer », « avec différentes approches, bien sûr ».
Format : document client sur la coquille des audits (~/Documents/audits-heyfuture/coquille.py + coquille-audit.css), comme le rapport
Novadev du 04/12 ; charte du site d'Yves (sable, nuit, turquoise, Albert Sans, IBM Plex Mono), logo Eqology ; vouvoiement.
Rebâtir : python3 mission/linkedin_strategie.py <dossier>     Publier : python3 ~/Documents/crm-heyfuture/scripts/publier_page.py <dossier> --projet omega-3 --page linkedin
Règles du client appliquées (fiche eqology) : « distributeur indépendant Eqology », aucun montant ni promesse de revenu, la mention
« Ce que vous gagnez dépend de votre activité ; aucun revenu n'est garanti » dès qu'on parle de revenu, « un abonnement et un kit de
99 € remboursé », jamais la FENA, aucun numéro de portable (adresse coignard.eqology@gmail.com), aucune photo d'Yves, « rétribution de
suivi » dans les messages (son mot, comme dans son PDF LinkedIn), ni parrain ni rétribution dans une publicité (règle 4607c33d).
"""
import re
import base64
import html as H
import json
import os
import sys
from pathlib import Path

SK = Path('/Users/damientamazout/Documents/crm-heyfuture/.claude/skills/livrable-clair/scripts')
CSS = (SK / 'coquille-audit.css').read_text(encoding='utf-8')
SITE = Path('/Users/damientamazout/worktrees/omega-3-site-v2/assets')
esc = H.escape
b64 = lambda p: base64.b64encode(Path(p).read_bytes()).decode()


def tabpanel(oid, inner, hidden=True):
    return f'<div role="tabpanel" id="p-{oid}"{" hidden" if hidden else ""}>\n{inner}\n</div>\n'


def sec(num, titre, inner, chapo=None):
    c = f'<p class="chapo">{chapo}</p>' if chapo else ''
    return f'<section>\n<div class="titre-section"><span class="num">{num}</span><h2>{titre}</h2></div>\n{c}{inner}\n</section>\n'


def table(head, rows, lire=''):
    th = ''.join(f'<th>{h}</th>' for h in head)
    lab = [re.sub('<[^>]+>', '', h) for h in head]
    tr = ''.join('<tr>' + ''.join(f'<td data-l="{lab[k]}">{c}</td>' for k, c in enumerate(r)) + '</tr>' for r in rows)
    l = f'<p class="aide" style="margin:10px 4px 0"><b>Ce que ça veut dire :</b> {lire}</p>' if lire else ''
    return f'<div class="carte defile"><table><tr>{th}</tr>{tr}</table></div>{l}'


etq = lambda t, k='': f'<span class="etiq {k}">{t}</span>'


def tuile(oeil, val, lib, phare=False):
    return f'<div class="tuile{" phare" if phare else ""}"><span class="oeil">{oeil}</span><span class="val">{val}</span><span class="lib">{lib}</span></div>'


def msg(quand, texte, note=''):
    """Un message prêt à copier : le moment, le texte (paragraphes séparés par une ligne vide), une note."""
    corps = ''.join(f'<p>{esc(p)}</p>' for p in texte.strip().split('\n\n'))
    n = f'<p class="msg__note">{note}</p>' if note else ''
    return (f'<div class="msg"><div class="msg__tete"><span class="oeil">{quand}</span>'
            f'<button class="msg__copier" type="button">Copier</button></div><div class="msg__corps">{corps}</div>{n}</div>')


def fiche(pour, pourquoi, effort, cout, delai):
    return (f'<div class="grille g2" style="margin-top:14px"><div class="carte" style="padding:16px 18px"><span class="oeil">Pour qui</span><p style="margin:6px 0 0">{pour}</p></div>'
            f'<div class="carte" style="padding:16px 18px"><span class="oeil">Pourquoi ça marche</span><p style="margin:6px 0 0">{pourquoi}</p></div></div>'
            f'<div class="grille g3" style="margin-top:14px">{tuile("Votre temps", effort, "par jour ouvré")}{tuile("Coût", cout, "en plus de votre compte")}{tuile("Premiers échanges", delai, "à partir du lancement")}</div>')


def suivi(rows):
    return table(['Ce qu’on regarde chaque vendredi', 'Repère de départ', 'Si on est en dessous'], rows,
                 lire='les repères sont des hypothèses de départ, à remplacer par vos propres chiffres après deux semaines. On ne change qu’une chose à la fois.')


# ═════════════ 01 · VUE D'ENSEMBLE
LOGO = b64(SITE / 'images' / 'eqology-logo.png')
verdict = f'''
<header class="chapeau">
<img class="logo-print" src="data:image/png;base64,{LOGO}" alt="Eqology" width="140" height="41">
<span class="oeil">Prospection LinkedIn · Yves Coignard, distributeur indépendant Eqology · décembre 2026</span>
<h1>Reprendre contact avec les naturopathes de votre réseau, parler d’abord des oméga-3, présenter Eqology ensuite.</h1>
<p class="sous">Cette campagne s’adresse d’abord aux naturopathes déjà dans votre réseau LinkedIn. Votre méthode est la bonne : une vraie conversation, puis la présentation. Ce document la met en musique avec Waalaxy, qui envoie les premiers messages et les relances à votre place, quatre approches et leurs messages prêts à copier. Il reste à votre charge une dizaine de minutes par jour : répondre. Votre livre « Oméga-3 Le Verdict de la Science » vous donne un avantage que peu de distributeurs ont : vous arrivez avec quelque chose à offrir.</p>
<div class="meta"><span><b>Cible</b> les naturopathes de votre réseau actuel, puis de nouveaux contacts</span><span><b>Canal</b> votre profil LinkedIn, avec Waalaxy</span><span><b>Règles</b> celles de LinkedIn, relevées le 04/12/2026</span></div>
</header>
<div class="verdict">
<span class="sceau">NOTRE CONSEIL · DEUX CAMPAGNES WAALAXY EN PARALLÈLE</span>
<p>Commencez par les naturopathes <b>déjà en relation avec vous</b> : dans LinkedIn, cherchez « naturopathe », filtrez sur « Relations : 1er niveau », et <b>Waalaxy</b> importe la liste en un clic. Il leur envoie le premier message, quinze par jour, puis les relances, et s’arrête dès que quelqu’un répond : la suite, c’est vous, à la main. Pas d’invitation à envoyer : le premier message part de votre relation (« nous sommes en relation depuis un moment sans avoir jamais échangé ») et propose les <b>pages de synthèse de votre livre</b>, avec la demande de votre avis pour la prochaine édition. Le naturopathe reçoit quelque chose d’utile, il vous répond en praticien, et la conversation s’installe d’elle-même. La présentation d’Eqology vient <b>une semaine plus tard</b>, seulement avec ceux qui ont répondu.</p>
<p>Dès la semaine 2, une <b>deuxième campagne</b> invite de nouveaux professionnels de santé (naturopathes, diététiciens, kinés, ostéopathes) et reprend votre lettre aux praticiens en trois messages : le livre, la collaboration, le rendez-vous de 20 minutes. Au bout d’un mois, on compare les rendez-vous des deux campagnes.</p>
<p>En parallèle, un post par semaine (approche C) entretient votre profil, que chaque naturopathe contacté ira regarder. La publicité payante (approche D) attend le premier mois : LinkedIn encadre de près les offres de distribution, et il faut d’abord savoir quel message fonctionne.</p>
</div>
<section>
<div class="grille g4">
{tuile('Invitations à envoyer', '0', 'Vos naturopathes sont déjà en relation avec vous : on leur écrit directement.', True)}
{tuile('Messages par jour', '15', 'Envoyés par Waalaxy aux heures de bureau. Les nouveaux contacts viendront ensuite, à 50 ou 75 invitations par semaine au plus.')}
{tuile('Waalaxy Pro', '14 j offerts', 'Puis 19 à 39 € par mois selon la facturation, à confirmer à l’inscription.')}
{tuile('Votre temps', '10 min', 'Par jour ouvré : répondre à ceux qui ont répondu.')}
</div>
</section>
''' + sec('01', 'Les quatre approches, côte à côte', table(
    ['Approche', 'Le premier message', 'Effort', 'Coût', 'Quand l’utiliser'], [
        ['<b>A · La conversation d’abord</b><br>votre méthode', 'Une question sur leur pratique', '20 min / jour', '0 €', 'Avec votre réseau actuel (message A0)'],
        ['<b>B · Le livre en cadeau</b> ' + etq('conseillé', 'v'), 'Les pages de synthèse du livre, contre leur avis', '20 min / jour', '0 €', 'En premier, avec votre réseau actuel (message B0), puis les nouveaux contacts'],
        ['<b>C · Publier, puis écrire</b>', 'Un merci à ceux qui réagissent à vos posts', '1 h / semaine', '0 €', 'En fond, chaque semaine, à partir de la semaine 2'],
        ['<b>D · La publicité LinkedIn</b>', 'Une publicité « document » sur le livre', '30 min / jour', 'dès ≈ 300 € / mois', 'Après un mois, si B donne des rendez-vous'],
    ], lire='A et B se ressemblent : c’est l’ouverture qui change. B donne avant de demander, c’est ce qui la rend plus forte avec des praticiens qui reçoivent beaucoup de sollicitations.'))

# ═════════════ 02 · LES RÈGLES LINKEDIN
V, A = etq('vérifié', 'v'), etq('à vérifier', 'j')
regles = sec('03', 'Les règles de LinkedIn en 2026, et ce qu’elles changent pour vous', table(
    ['Règle', 'Ce que ça change pour vous', 'Statut'], [
        ['Compte gratuit : un mot personnalisé sur <b>5 invitations par mois</b> ; illimité avec Premium.', 'On envoie l’invitation sans mot, et le premier message part une fois l’invitation acceptée.', V],
        ['Nombre d’invitations par semaine : <b>plafond non publié</b>, estimé autour de 100 à 200. Une fois atteint, plus d’invitation possible pendant environ une semaine.', 'On s’en tient à 10 à 15 invitations par jour ouvré, soit 50 à 75 par semaine.', A],
        ['Les <b>logiciels et extensions qui automatisent</b> invitations ou messages sont interdits par les conditions d’utilisation.', 'Vous utilisez Waalaxy en connaissance de cause : quinze messages par jour, aux heures de bureau, et toutes les réponses à la main. Le risque reste une restriction temporaire du compte ; ces volumes bas le rendent faible.', V],
        ['Un mot d’invitation est limité en longueur : environ <b>200 caractères</b> en gratuit, 300 avec Premium.', 'Les modèles de ce document tiennent dans 200 caractères.', A],
        ['Sales Navigator Core : <b>50 messages InMail par mois</b> (à des personnes hors de votre réseau), cumulables jusqu’à 150 ; environ 120 $ par mois.', 'Utile seulement si le réseau s’épuise. On n’en a pas besoin pour démarrer.', V],
        ['Publicité par message privé (Conversation Ads, Message Ads) en Europe : diffusée <b>seulement aux membres qui l’ont acceptée</b>.', 'Portée faible en France : on lui préfère la publicité « document ».', V],
        ['Publicité « document » : un document en aperçu, la suite <b>derrière un formulaire</b> qui collecte nom, e-mail et métier.', 'C’est le bon format pour le livre (approche D).', V],
        ['Budget publicitaire minimum : <b>10 $ par jour</b> et par campagne.', 'Un test sérieux coûte environ 300 € par mois.', V],
        ['Les offres de type <b>vente en réseau</b> sont citées comme interdites ou restreintes en publicité par plusieurs sources.', 'Une publicité LinkedIn parle du livre et de la science, jamais de l’activité de distributeur. À confirmer sur la politique publicitaire de LinkedIn avant tout budget.', A],
    ], lire='ce qui garde votre compte en sécurité : des volumes bas et réguliers, et des réponses écrites par vous. Waalaxy envoie, vous conversez.'))

# ═════════════ 02 · LE PLAN WAALAXY (Damien, 06/12 : « ajuste la straté LinkedIn avec comme plan prendre Waalaxy »)
W1 = """Bonjour {Prénom},

Nous sommes en relation ici depuis un moment, sans avoir jamais échangé. Je viens de publier « Oméga-3 Le Verdict de la Science », un guide clinique fondé sur les preuves, écrit pour les professionnels de santé.

Ses dernières pages résument ce qui est établi, ce qui est prometteur et ce qui reste discuté. Voulez-vous que je vous les envoie ? Votre regard de naturopathe m’intéresse."""
W2 = """Je me permets de revenir vers vous, {Prénom} : souhaitez-vous recevoir les pages de synthèse du livre ? Un simple « oui » suffit."""
W3 = """Je ne vous relancerai plus, {Prénom}. Si le sujet vous intéresse un jour, le livre est disponible sur Amazon.fr : {lien Amazon}. Belle journée à vous."""
WP = """Je vous dis en deux mots ce que je fais à côté du livre, {Prénom}.

Je travaille avec Eqology, une marque norvégienne d’oméga-3. Son produit phare, le Pur Arctic Oil, associe une huile de poisson à une huile d’olive. Eqology ne le distribue que par des distributeurs indépendants, parce que les oméga-3 demandent à être expliqués.

Des praticiens comme vous le recommandent à leurs consultants : ils commandent en ligne avec votre lien, Eqology encaisse et livre, et vous recevez une rétribution de suivi. Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti.

Si la démarche vous intéresse, je vous la présente en 20 minutes, en visio ou par téléphone : {lien de rendez-vous}. Sans aucune obligation : le livre suffit pour vous faire votre opinion."""
# Damien, 06/12 : « à partir de ces messages, il faudrait créer une strat pour faire de la prospection, deux campagnes différentes »
N1 = """Bonjour {Prénom},

Merci d’avoir accepté. Je suis l’auteur de « Oméga-3 Le Verdict de la Science », un guide clinique fondé sur les preuves, écrit pour les professionnels de santé : EPA et DHA, formes, oxydation, oméga-3 index.

Vos patients vous interrogent souvent sur les oméga-3 ? Je vous envoie volontiers les pages de synthèse."""
N2 = """Un mot sur ce que je fais à côté du livre, {Prénom}.

Je travaille avec Eqology, une marque norvégienne d’oméga-3 que l’on ne trouve qu’auprès de distributeurs indépendants, parce que les oméga-3 demandent à être expliqués.

Si la démarche vous intéresse, je vous présente la gamme et la collaboration en 20 minutes, en visio ou par téléphone : {lien de rendez-vous}. Sans aucune obligation."""
N3 = """Je ne vous relancerai plus, {Prénom}. Le livre est disponible sur Amazon.fr si le sujet vous intéresse un jour : {lien Amazon}. Belle journée à vous."""
waalaxy = sec('02', 'Deux campagnes Waalaxy, deux publics, deux tons', table(
    ['', '<b>Campagne 1 · Mon réseau</b>', '<b>Campagne 2 · Nouveaux professionnels de santé</b>'], [
        ['Pour qui', 'Les naturopathes déjà en relation avec vous', 'De nouveaux professionnels de santé, hors de votre réseau : naturopathes, diététiciens-nutritionnistes, kinésithérapeutes, ostéopathes (2e niveau, France)'],
        ['L’idée', 'Le livre en cadeau, contre leur avis de praticien. Eqology vient seulement après un vrai échange', 'Votre lettre aux praticiens, en trois messages : le livre, puis la collaboration, puis le rendez-vous de 20 minutes'],
        ['Le ton', 'Une conversation entre gens qui se connaissent déjà', 'Celui d’un auteur qui présente son travail et propose une collaboration, en toute transparence'],
        ['Dans Waalaxy', 'Campagne « messages seuls » : pas d’invitation', 'Campagne « invitation puis messages » : invitation sans mot, messages à l’acceptation'],
        ['Séquence', 'Message 1 le jour J · relance à J+4 · dernier message à J+10', 'Message 1 à l’acceptation · Eqology à J+5 · dernier message à J+12'],
        ['Volume', '15 messages par jour ouvré', '15 invitations par jour ouvré, soit les 300 par mois de Waalaxy Pro'],
        ['Départ', 'Semaine 1', 'Semaine 2, une fois les premiers retours de la campagne 1 lus'],
        ['Ce qu’on attend', 'Beaucoup de réponses, des rendez-vous plus lents', 'Moins de réponses, mais des rendez-vous plus directs'],
    ], lire='les deux campagnes s’arrêtent dès que quelqu’un répond : vous prenez la main. Au bout d’un mois, on compare les rendez-vous obtenus et on met le budget de temps sur la meilleure.')
    + table(['Réglage commun', 'Ce qu’on fait'], [
        ['L’offre', 'Waalaxy <b>Pro</b> : 300 invitations par mois. 14 jours d’essai gratuit ; ensuite 19 € par mois en annuel, environ 39 € en mensuel (à confirmer à l’inscription)'],
        ['L’installation', 'Vous ajoutez l’extension Waalaxy à Chrome et la connectez à votre LinkedIn, vous-même : elle utilise votre session, nous ne voyons jamais votre mot de passe'],
        ['Les deux listes', 'Recherche « naturopathe » + « Relations : 1er niveau » → liste « Mon réseau ». Une recherche par métier (naturopathe, diététicien, kinésithérapeute, ostéopathe) + « 2e niveau » + France → liste « Nouveaux professionnels de santé »'],
        ['Les doublons', 'Waalaxy ne met pas deux fois la même personne en campagne : quelqu’un de votre réseau ne reçoit jamais les deux séquences'],
        ['À vérifier pendant l’essai', 'Que la campagne 1 saute bien l’invitation, et qu’un contact qui répond sort bien de sa séquence'],
    ])
    + '<h3 style="margin:22px 0 4px">Campagne 1 · Mon réseau</h3><div class="grille g2" style="margin-top:10px">'
    + msg('C1 · message 1 · jour J', W1, 'Dans Waalaxy, remplacez {Prénom} par la variable « Prénom ».')
    + msg('C1 · message 2 · J+4 sans réponse', W2)
    + msg('C1 · message 3 · J+10, le dernier', W3, 'Ajoutez le lien Amazon du livre.')
    + '</div><h3 style="margin:22px 0 4px">Campagne 2 · Nouveaux professionnels de santé</h3><div class="grille g2" style="margin-top:10px">'
    + msg('C2 · invitation', 'Sans mot : un compte LinkedIn gratuit n’en permet que cinq par mois.')
    + msg('C2 · message 1 · à l’acceptation', N1)
    + msg('C2 · message 2 · J+5 sans réponse', N2, 'Votre paragraphe Eqology de la lettre, raccourci. Ajoutez votre lien de rendez-vous.')
    + msg('C2 · message 3 · J+12, le dernier', N3)
    + '</div><h3 style="margin:22px 0 4px">Quand quelqu’un répond, dans les deux campagnes</h3><div class="grille g2" style="margin-top:10px">'
    + msg('À la main · la présentation, après deux ou trois échanges', WP, 'Reprise de votre lettre aux praticiens. Ajoutez votre lien de prise de rendez-vous.')
    + '</div>'
    + '<div class="carte" style="margin-top:14px;padding:14px 16px"><span class="oeil">Votre lettre aux praticiens</span><p style="margin:6px 0 0">Trop longue pour LinkedIn, elle sert de mail à ceux qui ont dit oui et vous ont donné leur adresse. Les deux campagnes en reprennent les idées : le livre d’abord, « sans surpromesse », puis Eqology « en toute transparence », puis l’échange de 20 minutes.</p></div>'
    + suivi([['Réponses, campagne 1', '3 sur 15 messages', 'Raccourcir le message 1 à deux phrases'],
             ['Invitations acceptées, campagne 2', '4 sur 15', 'Compléter le profil : titre d’auteur, bannière du livre'],
             ['Rendez-vous de 20 minutes', '2 par semaine au total', 'Mettre le temps sur la campagne qui en donne le plus']]))

# ═════════════ 03 · APPROCHE A
# Damien, 04/12 : « s'il va contacter des gens qu'il a déjà ajoutés, faut le mettre en accroche »
A0 = '''Bonjour {Prénom},

Nous sommes en relation ici depuis un moment sans avoir jamais vraiment échangé, et je voulais y remédier. Vous êtes naturopathe à {ville} : les oméga-3 reviennent souvent dans vos conseils ?'''
A1 = '''Bonjour {Prénom},

Merci d’avoir accepté ma demande. Je vois que vous êtes naturopathe à {ville} : les oméga-3 reviennent souvent dans vos conseils ?'''
A1b = '''Bonjour {Prénom},

Merci pour la mise en relation. Je cherche à échanger avec des naturopathes au sujet des oméga-3 : est-ce un sujet que vous abordez en consultation ?'''
A2 = '''Merci de votre réponse, {Prénom}.

Les oméga-3 me passionnent depuis des années : j’ai même écrit un livre sur le sujet, « Oméga-3 Le Verdict de la Science », un guide clinique fondé sur les preuves.

Comment choisissez-vous ceux que vous conseillez à vos patients ?'''
A3 = WP
AR1 = '''Je me permets de revenir vers vous, {Prénom}. C’était simplement par curiosité : comment les naturopathes abordent-ils les oméga-3 aujourd’hui ?'''
AR2 = '''Je ne vous relancerai plus, {Prénom}. Si un jour le sujet vous intéresse, je vous enverrai volontiers les pages de synthèse de mon livre sur les oméga-3. Belle journée à vous.'''
appA = sec('04', 'Approche A · La conversation d’abord', fiche(
    'Les naturopathes déjà dans votre réseau, et ceux qui acceptent votre invitation.',
    'Une question sur leur métier n’a rien d’une sollicitation : on y répond volontiers. La présentation arrive quand l’échange existe déjà.',
    '20 min', '0 €', 'Semaine 1') + table(['Jour', 'Ce que vous faites', 'Message'], [
        ['Déjà en relation', 'Pas d’invitation : premier message qui part de votre relation, puis une question sur leur pratique', 'A0'],
        ['J0', 'Invitation sans mot, depuis la recherche « naturopathe » + votre région', '—'],
        ['À l’acceptation', 'Premier message : une question sur leur pratique', 'A1 (ou A1 bis)'],
        ['S’il répond', 'Vous rebondissez sur sa réponse, puis vous parlez du livre', 'A2'],
        ['Après 2 ou 3 échanges', 'La présentation d’Eqology, avec votre PDF', 'A3'],
        ['Sans réponse à J+4', 'Une relance courte', 'Relance 1'],
        ['Sans réponse à J+10', 'Le dernier message, puis on s’arrête', 'Relance 2'],
    ], lire='on ne présente jamais Eqology dans le premier message. Et on s’arrête après deux relances : insister ferme la porte pour longtemps.')
    + '<div class="grille g2" style="margin-top:14px">' + msg('A0 · déjà en relation', A0, 'Pour vos contacts actuels : l’accroche part de votre relation. Remplacez {Prénom} et {ville}.') + msg('A1 · à l’acceptation', A1, '180 caractères. Remplacez {Prénom} et {ville}.') + msg('A1 bis · variante plus directe', A1b)
    + msg('A2 · s’il répond', A2) + msg('A3 · la présentation, après deux ou trois échanges', A3, 'La même que dans le plan Waalaxy. Joignez votre PDF « Réseau LinkedIn » ; le coût vient pendant l’appel.')
    + msg('Relance 1 · J+4 sans réponse', AR1) + msg('Relance 2 · J+10, la dernière', AR2) + '</div>'
    + suivi([['Invitations acceptées', '3 sur 10', 'Compléter le profil : titre, bannière, résumé'],
             ['Réponses au premier message', '2 sur 10', 'Essayer A1 bis, ou passer à l’approche B'],
             ['Échanges de 20 minutes obtenus', '1 par semaine', 'Présenter plus tôt, après un seul échange']]))

# ═════════════ 04 · APPROCHE B
B1 = '''Bonjour {Prénom},

Merci pour la mise en relation. Je viens de publier « Oméga-3 Le Verdict de la Science », un guide clinique fondé sur les preuves, écrit pour les professionnels de santé. Ses dernières pages résument ce qui est établi et ce qui reste discuté.

Voulez-vous que je vous les envoie ? Votre regard de naturopathe m’intéresse pour la prochaine édition.'''
B0 = W1
B2 = '''Les voici, {Prénom} : les pages de synthèse de « Oméga-3 Le Verdict de la Science ».

Si quelque chose vous semble à préciser ou à compléter, dites-le-moi : les contributions retenues figureront dans les remerciements de la prochaine édition.'''
B3 = '''Merci pour votre retour, {Prénom}, c’est précieux.

Une question pour finir : recommandez-vous des oméga-3 à vos patients, et lesquels ?'''
BR = '''Avez-vous eu le temps de parcourir les pages, {Prénom} ? Même un avis en une ligne m’aiderait beaucoup.'''
appB = sec('05', 'Approche B · Le livre en cadeau', fiche(
    'Tous les nouveaux contacts naturopathes, et les diététiciens ensuite.',
    'Vous donnez avant de demander, et vous demandez un avis d’expert : c’est flatteur et utile. Le livre ne cite aucun produit, il installe votre crédibilité sans rien vendre.',
    '20 min', '0 €', 'Semaine 1') + table(['Jour', 'Ce que vous faites', 'Message'], [
        ['Déjà en relation', 'Pas d’invitation : l’offre des pages, en partant de votre relation', 'B0'],
        ['J0', 'Invitation sans mot', '—'],
        ['À l’acceptation', 'L’offre des pages de synthèse', 'B1'],
        ['S’il dit oui', 'Les pages, en PDF, et la demande de son avis', 'B2'],
        ['À son retour', 'Un merci, puis une question sur sa pratique', 'B3'],
        ['Une semaine après', 'La présentation d’Eqology', 'A3 (approche A)'],
        ['Sans retour à J+5', 'Une seule relance sur les pages', 'Relance'],
    ], lire='la présentation d’Eqology n’arrive qu’avec ceux qui ont lu et répondu. Ceux qui ne répondent pas gardent un bon souvenir de vous, et c’est déjà beaucoup.')
    + '<div class="grille g2" style="margin-top:14px">' + msg('B0 · déjà en relation', B0, 'C’est le message 1 de Waalaxy : il part tout seul à vos contacts actuels.') + msg('B1 · à l’acceptation', B1) + msg('B2 · l’envoi des pages', B2, 'Joignez les pages 218 à 222 du livre, déjà mises en forme dans votre PDF LinkedIn.')
    + msg('B3 · après son avis', B3) + msg('Relance · J+5 sans retour', BR) + '</div>'
    + suivi([['« Oui » à l’offre des pages', '4 sur 10', 'Raccourcir B1 à deux phrases'],
             ['Avis reçus sur les pages', '1 sur 3 envois', 'Poser une question précise : « quel système manque ? »'],
             ['Présentations faites', '2 par semaine', 'Ne pas attendre une semaine : présenter dès le deuxième échange']]))

# ═════════════ 05 · APPROCHE C
P1 = '''Une étude par semaine · {titre court de l’étude}

{Revue, année} : {ce que l’étude a mesuré, en une phrase}.

Ce qu’elle montre : {le résultat, sans exagérer, avec le chiffre de l’étude}.

Ce qu’elle ne dit pas : {la limite, en une phrase}.

Retrouvez 300 études de ce type dans « Oméga-3 Le Verdict de la Science ».'''
P2 = '''Question aux naturopathes et diététiciens : quand vous conseillez des oméga-3, regardez-vous l’origine de l’huile, la dose d’EPA et de DHA, ou le prix ?

Je prépare la prochaine édition de mon livre, et vos réponses m’aident à savoir quoi approfondir.'''
C1 = '''Bonjour {Prénom}, merci pour votre réaction à mon post sur {sujet}. Vous en parlez à vos patients ?'''
appC = sec('06', 'Approche C · Publier, puis écrire', fiche(
    'Les naturopathes qui réagissent à vos posts : ils viennent à vous.',
    'Chaque personne contactée va regarder votre profil. Un post par semaine montre un auteur sérieux, et votre PDF promet déjà « chaque semaine, une étude décryptée ».',
    '1 h', '0 €', 'Semaine 3 ou 4') + table(['Quand', 'Ce que vous faites'], [
        ['Mardi', 'Un post : une étude décryptée, ou une question aux praticiens'],
        ['Mardi au jeudi', 'Trois commentaires utiles sous des posts de naturopathes'],
        ['Vendredi', 'Un message de remerciement à ceux qui ont aimé ou commenté, puis la suite de l’approche A'],
    ], lire='c’est l’approche la plus lente, et celle qui travaille pour toutes les autres. Nous pouvons préparer vos posts du mois.')
    + '<div class="grille g2" style="margin-top:14px">' + msg('Post · une étude par semaine', P1, 'Une vraie étude, citée. Aucune promesse de guérison : seulement ce que l’étude mesure.')
    + msg('Post · une question aux praticiens', P2) + msg('Message · à ceux qui ont réagi', C1) + '</div>'
    + suivi([['Réactions de praticiens par post', '5', 'Changer de format : question plutôt qu’étude'],
             ['Messages de remerciement envoyés', '5 par semaine', 'Commenter davantage chez les autres'],
             ['Conversations ouvertes', '2 par semaine', 'Garder C pour la crédibilité, compter sur B pour les rendez-vous']]))

# ═════════════ 06 · APPROCHE D
D1 = '''Deux ans de recherche, 95 000 études passées en revue, 300 retenues. Les pages de synthèse de « Oméga-3 Le Verdict de la Science » résument ce que la science dit des oméga-3, système par système.

Recevez-les gratuitement.'''
appD = sec('07', 'Approche D · La publicité LinkedIn', fiche(
    'Les naturopathes, diététiciens, kinés et ostéopathes de France qui ne sont pas encore dans votre réseau.',
    'Le livre attire des praticiens curieux de science. Le formulaire vous donne leur nom et leur métier ; vous leur écrivez ensuite comme dans l’approche B.',
    '30 min', '≈ 300 à 600 €', 'Semaine 1 de la pub') + table(['Réglage', 'Proposition'], [
        ['Format', 'Publicité « document » : deux pages en aperçu, la suite après le formulaire'],
        ['Formulaire', 'Prénom, nom, e-mail, métier ; une case de consentement'],
        ['Ciblage', 'France ; intitulés de poste : naturopathe, diététicien-nutritionniste, masseur-kinésithérapeute, ostéopathe'],
        ['Budget', '10 à 20 € par jour pendant quatre semaines, soit 300 à 600 €'],
        ['Publicité « Thought Leader »', 'Plus tard : diffuser votre meilleur post de l’approche C depuis votre profil'],
        ['Publicité par message privé', 'Non : en Europe, elle ne touche que les membres qui l’ont acceptée'],
        ['Ce que la publicité ne dit jamais', 'Ni Eqology, ni activité de distributeur, ni revenu : seulement le livre et la science'],
    ], lire='la publicité ne vend que le livre. La présentation d’Eqology se fait ensuite, par message, avec ceux qui ont téléchargé les pages. Avant de lancer : vérifier la politique publicitaire de LinkedIn sur les offres de distribution, et qu’une page LinkedIn de YAC existe.')
    + '<div class="grille g2" style="margin-top:14px">' + msg('Texte de la publicité', D1, 'Aucune promesse de santé dans la publicité : les pages du livre sont relues avant diffusion.') + '</div>'
    + suivi([['Coût d’un formulaire rempli', 'à mesurer la 1re semaine', 'Changer l’aperçu du document'],
             ['Part de naturopathes parmi les formulaires', '1 sur 2', 'Resserrer le ciblage sur les intitulés de poste'],
             ['Échanges obtenus après le formulaire', '1 sur 5', 'Écrire dans les 24 heures avec B2']]))

# ═════════════ 07 · CE QU'ON DIT, CE QU'ON NE DIT PAS
OBJ = [
    ('« Combien ça coûte ? »', 'Pour démarrer : un abonnement et un kit de 99 € remboursé. Je vous explique tout pendant notre échange.'),
    ('« Combien peut-on gagner ? »', 'Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti. Le plan officiel d’Eqology vous est présenté, ligne par ligne, avant tout engagement.'),
    ('« Je ne veux pas vendre au cabinet. »', 'Vous n’avez rien à vendre ni à stocker : vos patients commandent en ligne avec votre lien, Eqology encaisse et livre.'),
    ('« C’est de la vente en réseau ? »', 'Je suis distributeur indépendant Eqology. Vous recevez une rétribution de suivi sur les commandes passées avec votre lien, et un parrain disponible tout au long de votre parcours vous accompagne dans votre réussite. Je vous montre tout en 20 minutes.'),
]
regles_contenu = sec('08', 'Ce qu’on dit, ce qu’on ne dit pas', table(['Toujours', 'Jamais'], [
    ['« distributeur indépendant Eqology »', 'Un montant de gain, « revenu rapide », « liberté financière »'],
    ['« Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti », dès qu’on parle de revenu', 'Une promesse de santé : « guérit », « prévient », « réduit le risque de… »'],
    ['« un abonnement et un kit de 99 € remboursé »', 'Les chiffres choc du livre (mortalité, démence) dans un message ou une publicité'],
    ['« rétribution de suivi », comme dans votre PDF', '« commission », « rémunération », et, dans une publicité, « parrain » ou « rétribution »'],
    ['Votre adresse coignard.eqology@gmail.com', 'Un numéro de portable'],
    ['La science des oméga-3, avec ses sources', 'Le nom d’un concurrent ou une critique d’une autre marque'],
], lire='pour la santé, les seules phrases autorisées en Europe sont celles du registre officiel, par exemple : « l’EPA et le DHA contribuent à une fonction cardiaque normale (à partir de 250 mg par jour) ». Dans le doute, on parle de l’étude et pas du produit.')
    + '<div class="grille g2" style="margin-top:14px">' + ''.join(msg(f'Réponse · {q}', r) for q, r in OBJ) + '</div>',
    chapo='Ces règles valent pour chaque message, chaque post et chaque publicité. Elles protègent votre compte LinkedIn et votre statut de distributeur.')

# ═════════════ 08 · LE CALENDRIER
cal = sec('09', 'Le premier mois, semaine par semaine', table(['Semaine', 'Ce que vous faites', 'Combien', 'Ce qu’on regarde le vendredi'], [
    ['S1 · 7/12', 'Profil vérifié (titre, bannière, résumé) ; essai Waalaxy ouvert ; liste « Naturopathes · mon réseau » importée ; campagne lancée', '15 messages par jour ouvré, envoyés par Waalaxy', 'Les « oui » à l’offre des pages'],
    ['S2 · 14/12', 'Lancement de la campagne 2 (nouveaux professionnels de santé) ; envoi des pages (B2) à ceux qui ont dit oui ; premier post (approche C)', '15 invitations par jour, 1 post', 'Invitations acceptées, avis reçus sur les pages'],
    ['S3 · 21/12', 'Les premières présentations (A3) ; semaine de Noël, rythme réduit', 'Présentations, 1 post', 'Présentations faites, échanges obtenus'],
    ['S4 · 28/12', 'Bilan du mois avec nous ; Waalaxy gardé ou non (l’essai finit vers le 21/12) ; on compare les deux campagnes', 'Les deux campagnes, 1 post', 'Ce qui a donné des rendez-vous'],
], lire='le mois de décembre est court à cause des fêtes. Le vrai rythme de croisière commence le 4 janvier.'))

# ═════════════ 09 · CE DONT NOUS AVONS BESOIN
besoin = sec('10', 'Ce dont nous avons besoin de vous', table(['Quoi', 'Pourquoi'], [
    ['Votre type de compte LinkedIn (gratuit ou Premium)', 'Il décide si l’invitation peut porter un mot personnalisé'],
    ['Waalaxy installé sur votre Chrome et connecté à votre LinkedIn', 'Vous seul pouvez le faire : il utilise votre session. Cinq minutes, l’essai est gratuit 14 jours'],
    ['Le lien Amazon du livre et votre lien de prise de rendez-vous', 'Ils complètent le message 3 et la présentation, comme dans votre lettre'],
    ['Votre accord pour envoyer les pages 218 à 222', 'Ce sont elles qu’on offre dans l’approche B ; nous les relisons avant, pour qu’aucune ne promette un effet sur la santé'],
    ['Les naturopathes déjà dans votre réseau', 'On commence par eux : la conversation part plus facilement'],
    ['Dix minutes par jour ouvré pour répondre', 'Waalaxy envoie ; les réponses restent les vôtres'],
], lire='nous préparons le reste : les messages à copier, les posts du mois et un tableau de suivi simple.'))

ORDRE = ['verdict', 'waalaxy', 'regles', 'a', 'b', 'c', 'd', 'dire', 'cal', 'besoin']
LIB = {'verdict': 'Vue d’ensemble', 'waalaxy': 'Les deux campagnes', 'regles': 'Les règles de LinkedIn', 'a': 'A · La conversation', 'b': 'B · Le livre en cadeau',
       'c': 'C · Publier, puis écrire', 'd': 'D · La publicité', 'dire': 'Ce qu’on dit', 'cal': 'Le premier mois', 'besoin': 'Ce dont nous avons besoin'}
PANELS = {'verdict': verdict, 'waalaxy': waalaxy, 'regles': regles, 'a': appA, 'b': appB, 'c': appC, 'd': appD, 'dire': regles_contenu, 'cal': cal, 'besoin': besoin}
BREF = {
    'waalaxy': ['Campagne 1 : votre réseau, le livre en cadeau, quinze messages par jour.', 'Campagne 2 : de nouveaux professionnels de santé, votre lettre en trois messages, quinze invitations par jour.', 'Les deux s’arrêtent dès que quelqu’un répond : vous prenez la main.', 'Au bout d’un mois, on garde la meilleure.'],
    'regles': ['Waalaxy envoie, à petits volumes et aux heures de bureau.', 'Votre réseau actuel : aucune invitation, on écrit directement.', 'Nouveaux contacts : dix à quinze invitations par jour ouvré, sans mot.'],
    'a': ['Une question sur leur pratique, jamais une offre.', 'La présentation après deux ou trois échanges.', 'Deux relances au plus, puis on s’arrête.'],
    'b': ['Votre réseau actuel : le message B0, qui part de votre relation.', 'Vous offrez les pages de synthèse du livre.', 'Vous demandez leur avis pour la prochaine édition.', 'Eqology vient une semaine plus tard.'],
    'c': ['Un post par semaine, une étude ou une question.', 'Trois commentaires chez des naturopathes.', 'Un merci à ceux qui réagissent.'],
    'd': ['La publicité ne parle que du livre.', 'Un formulaire donne le nom et le métier.', 'Pas avant un mois de B.'],
    'dire': ['Toujours « distributeur indépendant Eqology ».', 'Aucun montant de gain, aucune promesse de santé.', 'La mention sur le revenu dès qu’on en parle.'],
}

# ───────────── charte du site d'Yves
fa, fm = b64(SITE / 'fonts' / 'albertsans.woff2'), b64(SITE / 'fonts' / 'ibmplexmono-400.woff2')
THEME = f'''@font-face{{font-family:"Albert Sans";font-weight:100 900;font-display:swap;src:url(data:font/woff2;base64,{fa}) format("woff2")}}
@font-face{{font-family:"IBM Plex Mono";font-weight:400;font-display:swap;src:url(data:font/woff2;base64,{fm}) format("woff2")}}
:root:root:root{{color-scheme:light;--plan:#F5F4F0;--carte:#fff;--relief:#ECEAE3;--encre:#0B1D2E;--encre-2:#3C4A58;--encre-3:#66727e;
--trait:rgba(11,29,46,.12);--trait-fort:#b9c3c9;--vert:#2F8C99;--vert-clair:#E3F1F3;--fluo:#5BBFCB;--fluo-fond:#E3F1F3;
--ombre:none;--bon:#2f7d57;--moyen:#b97a00;--dur:#b8432f;--police-titre:"Albert Sans",system-ui,sans-serif;--police-texte:"Albert Sans",system-ui,sans-serif}}
body{{font-family:"Albert Sans",system-ui,sans-serif;font-size:15px}}
h1,h2,h3,h4,.lat__client,.tuile .val{{font-family:"Albert Sans",system-ui,sans-serif}}
h1,h2,.tuile .val,.chapeau h1,.titre-section h2{{font-weight:300!important;letter-spacing:-.02em}}
.oeil,.num,.k,.etiq,th{{font-family:"IBM Plex Mono",monospace!important;letter-spacing:.06em}}
.carte,.tuile{{backdrop-filter:none}}
.lat__logo{{display:block;background:#fff;border:1px solid var(--trait);border-radius:14px;padding:14px 16px}}
.lat__logo img{{display:block;width:100%;height:auto;max-width:140px}}
.verdict{{border-left-color:#2F8C99}}.verdict .sceau{{background:#0B1D2E;color:#fff}}
.tuile.phare{{background:#0B1D2E;color:#fff}}.tuile.phare .oeil,.tuile.phare .lib{{color:#b9dfe4}}
.conseil{{margin:18px 0 0;padding:14px 16px;border-radius:14px;background:#0B1D2E;color:#fff}}.conseil .oeil{{color:#81CFD8}}.conseil b{{display:block;font-weight:400;font-size:17px;margin-top:4px}}
table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{text-align:left;vertical-align:top;padding:9px 12px;border-bottom:1px solid var(--trait)}}th{{font-size:11.5px;color:var(--encre-3);font-weight:400}}
.msg{{background:#fff;border:1px solid var(--trait);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column}}
.msg__tete{{display:flex;justify-content:space-between;align-items:center;gap:10px}}.msg__tete .oeil{{color:#2F8C99}}
.msg__copier{{font:inherit;font-size:13px;min-height:44px;padding:0 14px;border-radius:999px;border:1px solid #2F8C99;background:#fff;color:#0B1D2E;cursor:pointer;flex:none}}
.msg__copier:hover{{background:#E3F1F3}}.msg__copier.ok{{background:#2F8C99;color:#fff}}
.msg__corps{{margin-top:10px;padding:12px 14px;border-radius:12px 12px 12px 4px;background:#F5F4F0;font-size:14.5px;line-height:1.5}}.msg__corps p{{margin:0}}.msg__corps p+p{{margin-top:8px}}
.msg__note{{margin:8px 2px 0;font-size:12.5px;color:var(--encre-3)}}
p,li,td,button,.bouton,.verdict,.chapo,.aide,.sous{{font-family:"Albert Sans",system-ui,sans-serif}}
@media(max-width:900px){{.lat__logo img{{max-width:110px}}.conseil{{display:none}}}}
@media(max-width:640px){{.carte.defile table,.carte.defile tbody,.carte.defile tr,.carte.defile td{{display:block;width:auto}}.carte.defile tr:first-child{{display:none}}.carte.defile tr{{padding:10px 0;border-bottom:1px solid var(--trait)}}.carte.defile td{{border:0;padding:3px 4px}}.carte.defile td:first-child{{font-weight:500}}.carte.defile td:not(:first-child)[data-l]:not([data-l=""])::before{{content:attr(data-l);display:block;font:11px/1.4 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--encre-3);margin-top:4px}}}}
.logo-print{{display:none}}@media print{{.logo-print{{display:block;margin:0 0 18px}}aside.lat,.suivant,.msg__copier{{display:none!important}}.coq{{display:block}}[role=tabpanel]{{display:block!important;break-before:page}}[role=tabpanel]:first-of-type{{break-before:auto}}main.contenu .enveloppe{{max-width:none;padding:0 28px}}}}'''

nav = ''.join(f'<button class="onglet" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-o="{o}"><span class="k">{i + 1:02d}</span><span>{esc(LIB[o])}</span><span class="vu" data-vu="{o}"></span></button>' for i, o in enumerate(ORDRE))
aside = f'''<div class="coq"><aside class="lat"><div class="lat__tete"><span class="lat__logo"><img src="data:image/png;base64,{LOGO}" alt="Eqology" width="140" height="41"></span><div class="lat__client" style="margin-top:14px">Yves Coignard</div><div class="lat__sous">Prospection LinkedIn · décembre 2026</div></div>
<div class="conseil"><span class="oeil">Notre conseil</span><b>Deux campagnes Waalaxy : votre réseau avec le livre, de nouveaux professionnels de santé avec votre lettre</b></div>
<nav class="nav" role="tablist" aria-label="Sections du document">{nav}</nav>
<div class="lat__pied">Règles LinkedIn relevées le 04/12/2026<br>YAC · distributeur indépendant Eqology</div></aside>
<main class="contenu"><div class="enveloppe">
'''
panels = ''.join(tabpanel(o, PANELS[o], hidden=(o != 'verdict')) for o in ORDRE)
for a, b in ((' ;', ' ;'), (' :', ' :'), (' ?', ' ?'), (' %', ' %'), (' €', ' €'), ('« ', '« '), (' »', ' »')):
    panels = panels.replace(a, b)
SOURCES = [('Tarifs Waalaxy', 'https://www.waalaxy.com/fr/pricing'),
           ('Notes d’invitation (aide LinkedIn)', 'https://www.linkedin.com/help/billing/answer/a550555'),
           ('Logiciels interdits (aide LinkedIn)', 'https://www.linkedin.com/help/linkedin/answer/a1341387'),
           ('Crédits InMail Sales Navigator', 'https://www.linkedin.com/help/linkedin/answer/57013'),
           ('Publicité par message en Europe', 'https://www.linkedin.com/help/lms/answer/a427509'),
           ('Publicité « document »', 'https://business.linkedin.com/advertise/ads/sponsored-content/document-ads'),
           ('Budget minimum', 'https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget'),
           ('Politique publicitaire', 'https://www.linkedin.com/legal/ads-policy')]
footer = ('<footer><span class="oeil">Eqology · Yves Coignard</span> · prospection LinkedIn, décembre 2026 · YAC, distributeur indépendant Eqology · '
          'contact : coignard.eqology@gmail.com · aucun revenu n’est garanti · sources : '
          + ' · '.join(f'<a href="{u}" rel="noopener">{esc(t)}</a>' for t, u in SOURCES) + '</footer>')
JS = f'''
const onglets=[...document.querySelectorAll('.onglet')];
function ouvre(o,pousse){{onglets.forEach(b=>{{const a=b.dataset.o===o;b.setAttribute('aria-selected',a);const p=document.getElementById('p-'+b.dataset.o);if(p)p.hidden=!a}});if(pousse){{try{{history.replaceState(null,'','#'+o)}}catch(e){{}}scrollTo({{top:0}})}}}}
onglets.forEach(b=>b.addEventListener('click',()=>ouvre(b.dataset.o,true)));
const h0=location.hash.slice(1);if(onglets.some(b=>b.dataset.o===h0))ouvre(h0);
addEventListener('hashchange',()=>{{const h=location.hash.slice(1);if(onglets.some(b=>b.dataset.o===h))ouvre(h)}});
const BREF={json.dumps(BREF, ensure_ascii=False)}, ORDRE_C={json.dumps(ORDRE)}, LIBC={json.dumps(LIB, ensure_ascii=False)};
for(const [id,pts] of Object.entries(BREF)){{const p=document.getElementById('p-'+id);if(!p)continue;const b=document.createElement('div');b.className='bref';b.innerHTML='<span class="oeil">En bref</span><ul>'+pts.map(x=>'<li>'+x+'</li>').join('')+'</ul>';const s=p.querySelector('section');const ts=s&&s.querySelector('.titre-section');if(ts)ts.after(b);else p.prepend(b)}}
ORDRE_C.forEach((id,i)=>{{const p=document.getElementById("p-"+id);if(!p)return;const nx=ORDRE_C[i+1],pv=ORDRE_C[i-1];const d=document.createElement('div');d.className='suivant';d.innerHTML=(pv?`<button class="bouton" data-go="${{pv}}">← ${{LIBC[pv]}}</button>`:'<span></span>')+(nx?`<button class="bouton" data-go="${{nx}}">${{LIBC[nx]}} →</button>`:'');p.appendChild(d)}});
document.addEventListener('click',e=>{{const b=e.target.closest('[data-go]');if(b)ouvre(b.dataset.go,true);
const c=e.target.closest('.msg__copier');if(c){{const t=[...c.closest('.msg').querySelectorAll('.msg__corps p')].map(p=>p.textContent.replace(/\\u00a0/g,' ')).join('\\n\\n');
(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{{c.textContent='Copié';c.classList.add('ok');setTimeout(()=>{{c.textContent='Copier';c.classList.remove('ok')}},1600)}}).catch(()=>{{}})}}}});
let VU={{}};try{{VU=JSON.parse(localStorage.getItem('eqology-linkedin-vu')||'{{}}')}}catch(e){{}}
function marque(){{const o=document.querySelector('.onglet[aria-selected="true"]');if(o){{VU[o.dataset.o]=1;try{{localStorage.setItem('eqology-linkedin-vu',JSON.stringify(VU))}}catch(e){{}}}}document.querySelectorAll('[data-vu]').forEach(v=>v.classList.toggle('ok',!!VU[v.dataset.vu]))}}
document.querySelectorAll('.onglet').forEach(b=>b.addEventListener('click',()=>setTimeout(marque,0)));marque();
'''
head = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Prospection LinkedIn des naturopathes · Yves Coignard, distributeur indépendant Eqology</title></head><body>'
page = head + '<style>' + CSS + '</style>\n<style id="charte">' + THEME + '</style>\n' + aside + panels + footer + '\n</div></main></div>\n<script>' + JS + '</script></body></html>\n'

if __name__ == '__main__':
    sortie = Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'linkedin'))
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / 'index.html').write_text(page, encoding='utf-8')
    print(sortie / 'index.html', f'{len(page) / 1e3:.0f} Ko')
