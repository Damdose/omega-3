# -*- coding: utf-8 -*-
"""Eqology · Yves Coignard : la prospection des naturopathes sur LinkedIn, deux campagnes Waalaxy et leurs messages (04/12/2026, simplifié le 06/12).
Damien, 04/12 : « il voudrait lancer des campagnes LinkedIn. Il faudrait qu'on trouve une bonne stratégie pour contacter les
naturopathes, sachant qu'il a écrit aussi un livre sur les oméga-3. Sa stratégie : 1. leur envoyer un premier message en mode
transactionnel, en mode conversation. 2. Présenter ce qu'il a présenté. […] des modèles de campagnes LinkedIn selon les règles 2026
de prospection, et un doc que je pourrais lui envoyer », « avec différentes approches, bien sûr ».
07/12 : « une campagne qui doit être destinée aux personnes qu'il a déjà ajoutées récemment sur les derniers mois […] une campagne
qui va tourner principalement sur les nouvelles personnes […] 800 personnes. […] faire un check sur son profil […] il ne faut pas
passer pour un scam » → onglet « Votre profil d'abord » (constat, textes prêts à coller, deux bannières), Waalaxy Advanced.
Format : document client sur la coquille des audits (~/Documents/audits-heyfuture/coquille.py + coquille-audit.css), comme le rapport
Novadev du 04/12 ; charte Heyfuture (Sora, Plus Jakarta Sans) aux couleurs d'Eqology (sable, nuit, turquoise), logo Eqology ; vouvoiement.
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


LOGO = b64(SITE / 'images' / 'eqology-logo.png')

# ═════════════ Damien, 06/12 : « simplifie tout ton doc, garde l'essentiel » → 5 onglets : la vue d'ensemble, une campagne par onglet,
# quand quelqu'un répond, pour démarrer. Les approches A à D (04/12) sont remplacées par les deux campagnes Waalaxy.
# Damien, 07/12 : « la stratégie message actuelle, je la trouve pas très bonne […] je sais pas trop si le livre, il faut l'invoquer
# directement. Positionne-toi sur une stratégie beaucoup plus rationnelle […] il est aussi business partenaire. Il propose à des
# professionnels de santé de distribuer ces oméga-3 de très bonne qualité via Eqology […] une référence sur les oméga-3 naturels ».
# → on mène par la proposition (qualité mesurable, sans stock, commission), le livre devient une preuve en fin de séquence.
# Damien, 07/12 (2) : « faut vraiment beaucoup plus intriguer avec un message court et une question, puis après interpeller, où on
# explique le truc et où on ajoute aussi le fait qu'il a écrit un livre […] qui serait prêt, du coup, à discuter si je vous présentais
# l'offre Eqology », « sachant que c'est des gens qui ne le connaissent pas vraiment, dans les deux campagnes ».
# → 1 : une question courte qui intrigue. 2 : qui il est, le livre, le problème, Eqology, et la question de l'offre. 3 : la porte ouverte.
# Damien, 07/12 (3) : « c'est peut-être une question assez normale […] ça ressemble pas à des discussions que je fais à un humain
# normal », « le message 2 est trop compact, on mélange trop de trucs, je parle de Carrefour […] on s'en bat » → une vraie question
# de conversation ; message 2 : il se présente (ses recherches, le livre), donc distributeur Eqology, puis la question de l'offre (« qui se présente […] qu'il a publié un livre, et puis du coup t'es aussi distributeur »).
# Damien, 07/12 (4), les deux messages dictés : « Bonjour Nanana, je me permets de vous contacter, car nous sommes en relation depuis
# quelque temps. Vous êtes naturopathe, de ce que je lis, et je voulais savoir si vous conseillez déjà une gamme d'oméga-3 à vos
# patients » ; puis « j'ai pas pris le temps de me présenter […] j'ai écrit un livre sur les oméga-3. Je suis aussi business partner
# pour Eqology […] je travaille déjà avec une cinquantaine de praticiens […] proposer des produits de qualité et apporter un revenu
# supplémentaire […] est-ce que ça pourrait vous intéresser que je vous présente l'offre ? ». Règles d'Yves ajoutées : « distributeur
# indépendant Eqology » et, dès qu'on parle de revenu, « Ce que vous gagnez dépend de votre activité ; aucun revenu n'est garanti ».
QUESTION = "Vous êtes {métier}, si je lis bien, et je voulais savoir si vous conseillez déjà une gamme d’oméga-3 à vos patients."
W1 = "Bonjour {Prénom},\n\nJe me permets de vous écrire, car nous sommes en relation depuis quelque temps. " + QUESTION
N1 = "Bonjour {Prénom},\n\nMerci d’avoir accepté mon invitation. " + QUESTION
Q_AUTRE = "Une liste par métier : remplacez {métier} par « naturopathe », « diététicienne », « ostéopathe »…"
SUITE = """J’ai coécrit un livre sur les oméga-3, « Oméga-3 : Le verdict de la science ». Je suis aussi business partner Eqology, c’est-à-dire distributeur indépendant de cette marque de référence pour les oméga-3 naturels, et je travaille déjà avec une cinquantaine de praticiens qui recommandent ses produits.

Le but : proposer des produits de qualité à leurs patients et leur apporter un revenu complémentaire. Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti.

Est-ce que ça vous intéresserait que je vous présente l’offre ?"""
W2 = "Je vois que vous n’avez pas eu le temps de me répondre, {Prénom}, et je ne me suis même pas présenté : je m’appelle Yves Coignard.\n\n" + SUITE
N2 = W2
# « et après, un troisième message de relance, si c'est pas bon » (Damien, 07/12)
W3 = """Je me permets une dernière relance, {Prénom}. Si le sujet vous parle, je vous présente l’offre en 20 minutes, en visio ou par téléphone, au moment qui vous arrange : {lien de rendez-vous}

Sinon, aucun souci, et belle continuation."""
N3 = W3
R1 = "Merci pour votre réponse, {Prénom}. Je ne me suis pas présenté : je m’appelle Yves Coignard.\n\n" + SUITE
R2 = """Avec plaisir, {Prénom}. Le plus simple, c’est 20 minutes en visio ou par téléphone : je vous montre la gamme, le test sanguin à domicile et le fonctionnement.

En deux mots : vos patients commandent en ligne avec votre lien, Eqology livre, et vous touchez une commission, sans stock. Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti.

Choisissez le créneau qui vous arrange : {lien de rendez-vous}"""
R3 = """Merci, {Prénom}, c’est une bonne marque à comparer.

Je vous propose de mettre les deux côte à côte : dose d’EPA et de DHA par gélule, forme (triglycérides ou esters éthyliques) et indice d’oxydation du lot. Vous jugerez sur pièces. Vingt minutes suffisent : {lien de rendez-vous}"""
R4 = """Je comprends, {Prénom}. Voici les pages de synthèse de « Oméga-3 : Le verdict de la science » : ce qui est établi, ce qui est prometteur, ce qui reste discuté.

Quand vous les aurez parcourues, je vous montre comment Eqology s’y situe."""
OBJ = [
    ('« Combien ça coûte ? »', 'Pour démarrer : un abonnement et un kit de 99 € remboursé. Je vous explique tout pendant notre échange.'),
    ('« Combien peut-on gagner ? »', 'Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti. Le plan officiel d’Eqology vous est présenté, ligne par ligne, avant tout engagement.'),
    ('« C’est de la vente en réseau ? »', 'Je suis distributeur indépendant Eqology. Vous n’avez rien à vendre ni à stocker : vos patients commandent en ligne avec votre lien, Eqology encaisse et livre. Je vous montre tout en 20 minutes.'),
]
NOTE_P = 'Dans Waalaxy, remplacez {Prénom} par la variable « Prénom ».'

verdict = f"""
<header class="chapeau">
<img class="logo-print" src="data:image/png;base64,{LOGO}" alt="Eqology" width="140" height="41">
<span class="oeil">Prospection LinkedIn · Yves Coignard, distributeur indépendant Eqology · décembre 2026</span>
<h1>Votre profil d’abord, puis deux campagnes en trois temps : une question simple, le livre et l’offre Eqology, puis la porte ouverte.</h1>
<p class="sous">Chaque personne contactée ira voir votre profil : il doit inspirer confiance avant le premier envoi. Waalaxy envoie ensuite les messages et les relances à votre place. Dès que quelqu’un répond, vous prenez la main. Au bout d’un mois, on garde la campagne qui donne le plus de rendez-vous.</p>
</header>
<section>
<div class="grille g4">
{tuile('Campagnes', '2', 'En parallèle, chacune avec son public et son ton.', True)}
{tuile('Invitations', '800 / mois', 'Campagne 2 : 20 par jour ouvré la première semaine, puis 40.')}
{tuile('Waalaxy Advanced', '14 j offerts', 'Puis 49 € par mois à l’année, autour de 99 € au mois.')}
{tuile('Votre temps', '15 min', 'Par jour ouvré : répondre à ceux qui ont répondu.')}
</div>
</section>
""" + sec('01', 'Les deux campagnes, côte à côte', table(
    ['', '<b>1 · Relations récentes</b>', '<b>2 · Nouveaux professionnels de santé</b>'], [
        ['Pour qui', 'Les personnes ajoutées ces six derniers mois, praticiens de santé d’abord', 'Naturopathes, diététiciens, kinésithérapeutes et ostéopathes hors de votre réseau, jusqu’à 800 par mois'],
        ['L’idée', 'Une question simple sur leur pratique, puis Yves se présente : le livre, Eqology, l’offre', 'La même logique, une fois l’invitation acceptée'],
        ['Séquence', 'J · J+3 · J+10', 'Invitation, puis J · J+3 · J+10'],
        ['Le livre', 'Au deuxième message, comme preuve', 'Au deuxième message, comme preuve'],
        ['Départ', 'Semaine 1, profil refait', 'Semaine 2, une fois le profil en ligne'],
    ], lire='les deux campagnes s’arrêtent dès que quelqu’un répond. Waalaxy ne contacte jamais deux fois la même personne.'))


# ───────────── Damien, 07/12 : « faire un check sur son profil pour voir s'il est au niveau […] il ne faut pas passer pour un scam ».
# Profil lu le 07/12 dans le Chrome de Damien (relation de 1er niveau). Aucune photo d'Yves dans le document.
BAN = Path(__file__).resolve().parent / 'linkedin-banniere'
TITRE = 'Distributeur indépendant Eqology · Des oméga-3 dosés et contrôlés pour les praticiens de santé · Ex Directeur des risques Carrefour, Risk Manager Bolloré · Livre « Oméga-3 : Le verdict de la science »'
INFOS = """J’ai passé ma carrière à évaluer des risques, comme Risk Manager chez Bolloré puis directeur des risques chez Carrefour, avant de diriger ZENCO et WAC-Partners en Afrique. J’en ai gardé une habitude : ne croire que ce qui est démontré.

C’est avec cette exigence que je me suis intéressé aux oméga-3, et que j’ai participé à « Oméga-3 : Le verdict de la science », un guide clinique qui commente plus de 300 études, écrit pour les professionnels de santé : EPA et DHA, formes, oxydation, oméga-3 index.

Aujourd’hui, je suis distributeur indépendant Eqology, une marque norvégienne d’oméga-3 testés par des laboratoires indépendants. J’accompagne des naturopathes, diététiciens et autres praticiens qui veulent recommander des oméga-3 à leurs patients en sachant ce qu’ils recommandent.

Vous êtes praticien de santé et cherchez des oméga-3 que vous pouvez recommander les yeux fermés ? Écrivez-moi ici ou à coignard.eqology@gmail.com."""
EXP = """Distributeur indépendant Eqology · YAC SAS · Paris

J’accompagne des praticiens de santé (naturopathes, diététiciens, kinésithérapeutes, ostéopathes) qui recommandent les oméga-3 Eqology à leurs patients : choix des produits, test sanguin à domicile qui mesure l’équilibre oméga-6 / oméga-3, suivi. Les patients commandent en ligne ; Eqology encaisse et livre."""
POST1 = """Pourquoi un livre de plus sur les oméga-3 ?

Parce qu’entre ce qu’on lit sur les étiquettes et ce que disent les études, l’écart est grand.

« Oméga-3 : Le verdict de la science » passe en revue plus de 300 études et les range sans détour : ce qui est établi, ce qui est prometteur, ce qui reste discuté. Il est écrit pour les professionnels de santé, avec les questions qu’ils se posent en consultation : quelle dose d’EPA et de DHA, quelle forme, comment savoir si une huile est oxydée.

Vous êtes praticien de santé ? Écrivez-moi « synthèse » en message, je vous envoie les pages de conclusion."""
POST2 = """Trois questions à poser avant de recommander un oméga-3.

1. Combien d’EPA et de DHA par dose ? L’étiquette annonce souvent « 1 000 mg d’huile de poisson », ce qui ne dit rien de la part utile.
2. Sous quelle forme : triglycérides ou esters éthyliques ?
3. L’indice d’oxydation (TOTOX) du lot est-il publié ?

Ces trois points occupent une bonne partie de « Oméga-3 : Le verdict de la science ». Quelle question vos patients vous posent-ils le plus souvent ?"""

def _ban(v, lib):
    d = b64(BAN / f'banniere-{v}.jpg')
    return (f'<figure class="ban"><img src="data:image/jpeg;base64,{d}" alt="Bannière {lib}" width="1584" height="396">'
            f'<figcaption><b>Bannière {lib}</b><a class="bouton" download="banniere-linkedin-{v}.jpg" href="data:image/jpeg;base64,{d}">Télécharger</a></figcaption></figure>')


# ───────────── Damien, 07/12 : « fais-lui une version de son profil en mieux, en lui montrant comment les expériences doivent être »,
# « j'ai l'impression qu'il ne sait pas utiliser LinkedIn pour améliorer son profil » → l'aperçu du profil refait (repères 1 à 6),
# puis le pas à pas dans LinkedIn. Initiales à la place de la photo (aucune photo d'Yves dans le document). Les [crochets] = à compléter.
def _mk(t):
    return re.sub(r'\[([^\]]+)\]', r'<mark>\1</mark>', esc(t)).replace('\n', '<br>')


EXPS = [
    ('Eq', '#0B1D2E', 'Distributeur indépendant Eqology', 'YAC · Indépendant', '[depuis 20..] – aujourd’hui · Paris',
     'J’accompagne des praticiens de santé qui recommandent les oméga-3 Eqology à leurs patients : choix des produits, test sanguin à domicile, suivi.\n• [Un chiffre : praticiens accompagnés, années]', 'Oméga-3 · Accompagnement des praticiens de santé'),
    ('Z', '#2F8C99', 'Directeur général', 'ZENCO', '[20..] – [20..] · Paris',
     'Direction générale de ZENCO : [son activité en une phrase].\n• [Une réussite chiffrée : clients, chiffre d’affaires, équipe]', 'Direction générale'),
    ('W', '#5BBFCB', 'Directeur général', 'WAC-Partners · Afrique', '[20..] – [20..] · [pays]',
     'Direction de WAC-Partners : [activité et pays].\n• [Une réussite chiffrée]', 'Direction générale · Afrique'),
    ('C', '#1d4f8f', 'Directeur des risques', 'Carrefour', '[20..] – [20..] · [ville]',
     'Responsable de la maîtrise des risques [périmètre : France, international, nombre de magasins].\n• Cartographie des risques et plans de prévention avec les directions opérationnelles\n• [Un résultat chiffré : sinistres, primes d’assurance, audits]', 'Gestion des risques · Assurances'),
    ('B', '#6b7a8a', 'Risk Manager', 'Groupe Bolloré', '[20..] – [20..] · [ville]',
     'Prévention et assurance des risques [activités concernées : logistique, transport…].\n• [Un résultat chiffré]', 'Gestion des risques'),
]
COUV = b64(BAN / 'couverture-petite.jpg')
BAN_A = b64(BAN / 'banniere-b.jpg')


def _pin(n):
    return f'<span class="pin">{n}</span>'


def _exp(e):
    ini, coul, poste, soc, dates, desc, comp = e
    return (f'<div class="li__exp"><span class="li__logo" style="background:{coul}">{ini}</span><div><b>{esc(poste)}</b>'
            f'<span>{esc(soc)}</span><span class="li__gris">{_mk(dates)}</span><p>{_mk(desc)}</p>'
            f'<span class="li__comp">Compétences : {esc(comp)}</span></div></div>')


maquette = (
    '<div class="maq"><div class="li">'
    f'<div class="li__ban">{_pin(1)}<img src="data:image/jpeg;base64,{BAN_A}" alt="Bannière" width="1584" height="396"></div>'
    '<div class="li__tete"><span class="li__photo">YC</span>'
    f'<h3>Yves Coignard</h3><p class="li__titre">{_pin(2)}{esc(TITRE)}</p>'
    '<p class="li__gris">Paris et périphérie · <span class="li__lien">Coordonnées</span></p><p class="li__lien">821 abonnés · plus de 500 relations</p>'
    '<div class="li__btns"><span class="li__b1">Message</span><span class="li__b2">Plus</span></div></div>'
    f'<div class="li__sec"><h4>{_pin(3)}Infos</h4><p class="li__coupe">{esc(INFOS.split(chr(10))[0])}</p><span class="li__gris">… voir plus</span></div>'
    f'<div class="li__sec"><h4>{_pin(4)}Sélection</h4><div class="li__sel">'
    f'<div class="li__carte"><img src="data:image/jpeg;base64,{COUV}" alt="Couverture du livre" width="60" height="85"><div><b>Oméga-3 : Le verdict de la science</b><span class="li__gris">Amazon.fr · le livre</span></div></div>'
    '<div class="li__carte"><span class="li__logo" style="background:#2F8C99">ω</span><div><b>Devenir partenaire Eqology</b><span class="li__gris">eqology-france.vercel.app</span></div></div></div></div>'
    f'<div class="li__sec"><h4>{_pin(5)}Expérience</h4>' + ''.join(_exp(e) for e in EXPS) + '</div>'
    f'<div class="li__sec"><h4>{_pin(6)}Publications</h4><div class="li__exp"><img class="li__couv" src="data:image/jpeg;base64,{COUV}" alt="" width="40" height="57"><div><b>Oméga-3 : Le verdict de la science</b>'
    + f'<span class="li__gris">{_mk("[Éditeur] · [année]")}</span><p>{_mk("Guide clinique pour les professionnels de santé : plus de 300 études commentées sur les oméga-3. Auteurs : Dr Élisabeth Coignard, Siegfried Coignard[, votre rôle].")}</p></div></div></div>'
    + f'<div class="li__sec"><h4>Recommandations</h4><p class="li__gris">{_mk("« [Deux ou trois mots d’anciens collègues de Bolloré ou de Carrefour] »")}</p></div>'
    '</div><ol class="legende">'
    '<li><b>La bannière</b> montre le sujet et le livre, à droite de votre photo.</li>'
    '<li><b>Le titre</b> dit ce que vous proposez, à qui, et pourquoi vous croire : Carrefour, Bolloré, le livre.</li>'
    '<li><b>Infos</b> : votre parcours explique votre exigence ; la fin dit quoi faire.</li>'
    '<li><b>Sélection</b> : le livre et le site, la première preuve qu’on voit.</li>'
    '<li><b>Expérience</b> : un poste = le titre, l’entreprise, les dates, une phrase sur votre rôle, un ou deux résultats chiffrés. Du plus récent au plus ancien, Carrefour et Bolloré compris.</li>'
    '<li><b>Publications et recommandations</b> : le livre, puis deux ou trois anciens collègues qui parlent de vous.</li>'
    '<li class="legende__note">Surligné en jaune : ce que vous seul pouvez compléter (dates, chiffres). Votre CV suffit.</li>'
    '</ol></div>')

PAS = [
    ['1 · Bannière', 'Sur votre profil, l’icône appareil photo en haut à droite de la bannière › importer la bannière A ou B (en bas de cet onglet)'],
    ['2 · Titre', 'Le crayon à droite, sous la bannière (« Modifier l’intro ») › champ « Titre » › coller le titre › Enregistrer'],
    ['3 · Infos', 'Descendre à « Infos » › crayon › tout effacer › coller le texte › Enregistrer'],
    ['4 · Sélection', '« Ajouter une section » sous votre nom › Recommandé › « Ajouter du contenu sélectionné » › Lien › coller le lien Amazon, puis celui du site'],
    ['5 · Expérience', 'Rubrique « Expérience » › « + » › Ajouter un poste. Un poste à la fois : intitulé, entreprise, dates, description, compétences. « Notifier le réseau » sur Non, pour ne pas envoyer cinq annonces'],
    ['6 · Publications', '« Ajouter une section » › Autres › Publications › titre, éditeur, date, lien Amazon, auteurs'],
    ['7 · Recommandations', '« Ajouter une section » › Recommandé › « Demander une recommandation » › choisir un ancien collègue › un mot personnel'],
]
comment = table(['Étape', 'Où cliquer dans LinkedIn, sur ordinateur'], PAS,
                lire='comptez une heure en tout. Si vous préférez, on le fait pour vous avec vos accès, pendant la configuration de Waalaxy.')

profil = sec('02', 'Votre profil d’abord', '<p class="chapo">Chaque personne contactée ouvre votre profil avant de répondre. Aujourd’hui, il raconte mal un beau parcours : voici le même profil, refait, puis où cliquer pour y arriver.</p>'
    + maquette
    + '<div class="titre-section" style="margin-top:28px"><h2>Comment le refaire, pas à pas</h2></div>' + comment
    + '<div class="titre-section" style="margin-top:28px"><h2>Ce qui ne va pas aujourd’hui</h2></div>'
    + table(['', 'Aujourd’hui', 'Ce qu’un praticien en pense'], [
        ['Photo', etq('à garder', 'v') + ' Nette et souriante', 'Rassurant : on voit à qui on parle'],
        ['Bannière', etq('à refaire', 'r') + ' Le fond gris par défaut', 'Un profil laissé de côté'],
        ['Titre', etq('à refaire', 'r') + ' Cinq fonctions à la suite, dont « Vice Président EQOLOGY France »', 'On ne sait pas ce que vous faites pour lui. « Vice Président » se lit comme un poste de dirigeant d’Eqology, introuvable s’il vérifie'],
        ['Infos', etq('à refaire', 'r') + ' Quatre lignes qui finissent par « Intéressés ? Contactez-moi. »', 'Le ton d’un vendeur, sans preuve'],
        ['Expérience', etq('à refaire', 'r') + ' Une seule ligne, « DG · Zenco sas », sans dates', 'Bolloré, Carrefour, WAC-Partners, YAC et Eqology n’apparaissent pas : votre parcours ne compte pas'],
        ['Livre', etq('à clarifier', 'j') + ' Annoncé « co-auteur » dans votre titre', 'La couverture cite le Dr Élisabeth Coignard et Siegfried Coignard. S’il ne voit pas votre nom, il doute de tout le reste'],
        ['Activité', etq('à nourrir', 'j') + ' Un seul post visible, « J’en ai commandé 10 ! »', 'Rien qui montre votre expertise'],
        ['Réseau', etq('à garder', 'v') + ' Plus de 500 relations, 821 abonnés', 'Une vraie base, de quoi lancer la campagne 1'],
    ], lire='les textes ci-dessous sont prêts à coller. « J’ai participé à » reste en place tant que votre rôle dans le livre n’est pas précisé ; s’il est confirmé, on écrit « co-auteur » partout.')
    + '<div class="grille g2" style="margin-top:16px">'
    + msg('Titre · 220 caractères au plus', TITRE, 'Remplace le titre actuel, sans « Vice Président ».')
    + msg('Rubrique Infos', INFOS)
    + msg('Expérience à ajouter en premier', EXP, 'Puis Bolloré, Carrefour, ZENCO et WAC-Partners, avec leurs dates (votre CV suffit).')
    + msg('Sélection', 'Le livre, avec son lien Amazon.\n\nVotre site, eqology-france.vercel.app, page « Devenir partenaire ».\n\nLe post 1, une fois publié.', 'La Sélection s’affiche juste sous Infos : c’est la preuve qu’on voit en premier.')
    + msg('Post 1 · semaine 1, avant la campagne 2', POST1)
    + msg('Post 2 · semaine 3', POST2)
    + '</div>'
    + '<div class="titre-section" style="margin-top:28px"><h2>La bannière : A ou B ?</h2></div>'
    + '<p class="chapo">Aux couleurs de votre site. La partie gauche reste vide : votre photo vient s’y poser.</p>'
    + _ban('a', 'A · nuit') + _ban('b', 'B · sable')
    + table(['Avant la campagne 2', 'Pourquoi'], [
        ['Deux ou trois recommandations d’anciens collègues (Bolloré, Carrefour)', 'Un avis signé par un tiers rassure plus que tout ce que vous écrivez vous-même'],
        ['Société affichée : YAC, plus Zenco', 'Le même nom sur le profil, le site et les mentions légales'],
        ['Coordonnées : coignard.eqology@gmail.com, sans numéro de portable', 'Comme sur le site'],
    ]))

c1 = sec('03', 'Campagne 1 · Vos relations récentes', '<p class="chapo">Liste : vos relations des six derniers mois. LinkedIn les donne avec leur date dans l’export de vos données (Préférences › Confidentialité des données › Obtenir une copie de vos données › Relations). On garde les six derniers mois et les métiers de santé, puis on importe le fichier dans Waalaxy. Campagne « messages seuls » : pas d’invitation.</p><div class="grille g2">'
    + msg('Message 1 · jour J, court', W1, NOTE_P + ' ' + Q_AUTRE) + msg('Message 2 · J+3 sans réponse', W2) + msg('Message 3 · J+10, le dernier', W3, 'Ajoutez votre lien de rendez-vous.') + '</div>')

c2 = sec('04', 'Campagne 2 · Nouveaux professionnels de santé', '<p class="chapo">Liste : une recherche par métier (naturopathe, diététicien, kinésithérapeute, ostéopathe), filtres « 2e niveau » et France. Campagne « invitation puis messages », invitation sans mot. Waalaxy Advanced : 20 invitations par jour ouvré la première semaine, puis 40, soit environ 800 par mois.</p><div class="grille g2">'
    + msg('Message 1 · à l’acceptation, court', N1, NOTE_P + ' ' + Q_AUTRE) + msg('Message 2 · J+3 sans réponse', N2) + msg('Message 3 · J+10, le dernier', N3, 'Ajoutez votre lien de rendez-vous.') + '</div>')

reponse = sec('05', 'Quand quelqu’un répond', '<p class="chapo">Waalaxy s’arrête : la suite s’écrit à la main. Quatre cas reviennent presque toujours.</p><div class="grille g2">'
    + msg('1 · Il répond à la première question', R1) + msg('2 · Il est prêt à en discuter', R2, 'Ajoutez votre lien de rendez-vous.')
    + msg('3 · Il conseille déjà une marque', R3, 'Ajoutez votre lien de rendez-vous.') + msg('4 · Il veut d’abord se faire un avis', R4, 'Joignez les pages de synthèse du livre.') + '</div>'
    + '<div class="grille g2" style="margin-top:14px">' + ''.join(msg(f'S’il demande · {q}', r) for q, r in OBJ) + '</div>')

demarrer = sec('06', 'Pour démarrer', table(['Quand', 'Quoi'], [
        ['Semaine 1', 'Profil refait (titre, infos, expérience, livre, bannière) ; essai Waalaxy Advanced configuré par Heyfuture ; campagne 1 lancée'],
        ['Semaine 2', 'Premier post ; campagne 2 lancée à 20 invitations par jour ouvré ; les pages envoyées à ceux qui ont dit oui'],
        ['Semaine 3', 'Campagne 2 à 40 invitations par jour ; second post ; les premières présentations ; fin de l’essai gratuit vers le 21/12'],
        ['Semaine 4', 'On compare les rendez-vous des deux campagnes et on garde la meilleure'],
    ])
    + table(['Toujours', 'Jamais'], [
        ['« distributeur indépendant Eqology »', 'Un montant de gain ou une promesse de revenu'],
        ['« Ce que vous gagnez dépend de votre activité ; aucun revenu n’est garanti », dès qu’on parle de revenu', 'Une promesse de santé : « guérit », « prévient », « réduit le risque de… »'],
        ['« un abonnement et un kit de 99 € remboursé »', 'Un numéro de portable : votre adresse coignard.eqology@gmail.com suffit'],
    ], lire='LinkedIn interdit les outils d’envoi automatique dans ses conditions. On monte par paliers (20, puis 40 invitations par jour) et vous écrivez vous-même les réponses : le risque de restriction reste limité, sans être nul.')
    + table(['Ce qu’il nous faut', 'Pourquoi'], [
        ['Votre accès LinkedIn, avec un mot de passe provisoire', 'Refaire le profil et configurer Waalaxy ; vous remettez votre mot de passe ensuite'],
        ['Votre parcours : postes et dates (un CV suffit)', 'L’expérience du profil : Bolloré, Carrefour, ZENCO, WAC-Partners'],
        ['Le nombre de praticiens avec qui vous travaillez', 'Le message 2 dit « une cinquantaine » : à confirmer avant le lancement'],
        ['Votre rôle exact dans le livre', 'La couverture cite le Dr Élisabeth Coignard et Siegfried Coignard : vos messages et votre profil doivent dire la même chose'],
        ['Le lien Amazon du livre', 'Le dernier message des deux campagnes et la rubrique Sélection du profil'],
        ['Votre lien de prise de rendez-vous', 'Le message Eqology de la campagne 2 et la présentation'],
        ['Les pages de synthèse du livre en PDF', 'Ce qu’on envoie à ceux qui disent oui ; relues pour qu’aucune ne promette un effet sur la santé'],
    ]))

ORDRE = ['verdict', 'profil', 'c1', 'c2', 'reponse', 'demarrer']
LIB = {'verdict': 'Vue d’ensemble', 'profil': 'Votre profil d’abord', 'c1': '1 · Relations récentes', 'c2': '2 · Nouveaux professionnels', 'reponse': 'Quand quelqu’un répond', 'demarrer': 'Pour démarrer'}
PANELS = {'verdict': verdict, 'profil': profil, 'c1': c1, 'c2': c2, 'reponse': reponse, 'demarrer': demarrer}
BREF = {}

# ───────────── charte du site d'Yves
# Damien, 06/12 : « brande-le à partir de la charte Heyfuture adaptée aux couleurs du client » : polices et pièces Heyfuture
# (Sora, Plus Jakarta Sans, mono, cartes à ombre douce), couleurs d'Eqology (nuit #0B1D2E, sable #F5F4F0, turquoise #2F8C99 / #5BBFCB).
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">'
THEME = '''
:root:root:root{color-scheme:light;--plan:#F5F4F0;--carte:#fff;--relief:#ECEAE3;--encre:#0B1D2E;--encre-2:rgba(11,29,46,.74);--encre-3:rgba(11,29,46,.56);
--trait:rgba(11,29,46,.11);--trait-fort:rgba(11,29,46,.22);--vert:#2F8C99;--vert-clair:#E3F1F3;--fluo:#5BBFCB;--fluo-fond:#E3F1F3;
--ombre:0 10px 34px -14px rgba(11,29,46,.18);--bon:#2f7d57;--moyen:#b97a00;--dur:#b8432f;--police-titre:Sora,system-ui,sans-serif;--police-texte:"Plus Jakarta Sans",system-ui,sans-serif}
body{font-family:"Plus Jakarta Sans",system-ui,sans-serif;font-size:15px}
h1,h2,h3,.tuile .val,.chapeau h1,.titre-section h2,.lat__client{font-family:Sora,system-ui,sans-serif;font-weight:600;letter-spacing:-.02em}
.chapeau h1{font-size:clamp(26px,3.4vw,40px);line-height:1.15}
.lat__logo{display:block;background:#fff;border:1px solid var(--trait);border-radius:14px;padding:14px 16px}
.lat__logo img{display:block;width:100%;height:auto;max-width:140px}
.verdict{border-left-color:#2F8C99}.verdict .sceau{background:#0B1D2E;color:#fff}
.tuile.phare{background:#0B1D2E;color:#fff}.tuile.phare .oeil,.tuile.phare .lib{color:#b9dfe4}.tuile.phare .val{color:#5BBFCB}
.onglet[aria-selected="true"]{border-left-color:#2F8C99}
.conseil{margin:18px 0 0;padding:14px 16px;border-radius:14px;background:#0B1D2E;color:#fff}.conseil .oeil{color:#81CFD8}.conseil b{display:block;font-family:Sora,system-ui,sans-serif;font-weight:600;font-size:16px;line-height:1.35;margin-top:6px}
table{border-collapse:collapse;width:100%;font-size:14px}td,th{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--trait)}th{font-size:11.5px;color:var(--encre-3);font-weight:500}
.chapo{max-width:70ch}
.carte.defile+.carte.defile,.aide+.carte.defile{margin-top:16px}
.msg{background:#fff;border:1px solid var(--trait);border-radius:16px;padding:14px 16px;display:flex;flex-direction:column;box-shadow:var(--ombre)}
.msg__tete{display:flex;justify-content:space-between;align-items:center;gap:10px}.msg__tete .oeil{color:#2F8C99}
.msg__copier{font:inherit;font-size:13px;font-weight:600;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:#0B1D2E;color:#fff;cursor:pointer;flex:none}
.msg__copier:hover{background:#2F8C99}.msg__copier.ok{background:#2F8C99}
.msg__corps{margin-top:10px;padding:12px 14px;border-radius:12px 12px 12px 4px;background:#F5F4F0;font-size:14.5px;line-height:1.55}.msg__corps p{margin:0}.msg__corps p+p{margin-top:8px}
.msg__note{margin:8px 2px 0;font-size:12.5px;color:var(--encre-3)}
.ban{margin:14px 0 0}.ban img{display:block;width:100%;height:auto;border-radius:12px;box-shadow:var(--ombre)}.ban figcaption{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:8px;font-size:14px}.ban .bouton{min-height:44px;display:inline-flex;align-items:center}
.ban+.carte.defile{margin-top:22px}
.msg__corps p{white-space:pre-line}
.maq{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:22px;align-items:start;margin-top:8px}
.li{background:#fff;border:1px solid #dcdcdc;border-radius:12px;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;color:#191919;box-shadow:var(--ombre)}
.li__ban{position:relative}.li__ban img{display:block;width:100%;height:auto}
.li__tete{position:relative;padding:0 20px 18px}.li__photo{display:flex;align-items:center;justify-content:center;width:108px;height:108px;margin-top:-56px;position:relative;border-radius:50%;border:4px solid #fff;background:#cfd8dc;color:#0B1D2E;font:600 32px Sora,system-ui,sans-serif}
.li h3{font:600 22px -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;margin:10px 0 2px;letter-spacing:0}.li__titre{margin:0;font-size:14.5px;line-height:1.4}
.li__gris{display:block;color:#666;font-size:13px;margin-top:4px}p.li__gris{margin:6px 0 0}.li__lien{color:#0a66c2;font-weight:600;font-size:13px;margin:4px 0 0}
.li__btns{display:flex;gap:8px;margin-top:12px}.li__btns span{padding:6px 16px;border-radius:999px;font-weight:600;font-size:14px}.li__b1{background:#0a66c2;color:#fff}.li__b2{border:1px solid #666;color:#666}
.li__sec{border-top:8px solid #f4f2ee;padding:16px 20px}.li h4{display:flex;align-items:center;gap:8px;margin:0 0 10px;font:600 18px -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.li__coupe{margin:0;font-size:14px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.li__sel{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:10px}.li__carte{display:flex;gap:10px;align-items:center;border:1px solid #e0e0e0;border-radius:8px;padding:10px}.li__carte b{display:block;font-size:13.5px}
.li__exp{display:flex;gap:12px;padding:12px 0;border-bottom:1px solid #eee}.li__exp:last-child{border-bottom:0}.li__exp b{display:block;font-size:14.5px}.li__exp>div>span{display:block;font-size:13.5px}.li__exp p{margin:8px 0 0;font-size:13.5px;line-height:1.5}
.li__logo{flex:none;display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:6px;color:#fff;font:700 15px Sora,system-ui,sans-serif}.li__couv{flex:none;border-radius:3px}
.li__comp{display:block;margin-top:6px;font-size:12.5px;color:#666}.li mark{background:#fff3b0;color:inherit;padding:0 3px;border-radius:3px}
.pin{display:inline-flex;align-items:center;justify-content:center;flex:none;width:24px;height:24px;border-radius:50%;background:#2F8C99;color:#fff;font:700 12px Sora,system-ui,sans-serif}
.li__ban .pin{position:absolute;left:10px;top:10px}.li__titre .pin{margin-right:6px;vertical-align:1px}
.legende{margin:0;padding:0;list-style:none;counter-reset:l;position:sticky;top:20px}.legende li{counter-increment:l;position:relative;padding:12px 14px 12px 48px;margin-bottom:10px;background:#fff;border:1px solid var(--trait);border-radius:14px;font-size:14px;line-height:1.5}
.legende li::before{content:counter(l);position:absolute;left:14px;top:12px;width:24px;height:24px;border-radius:50%;background:#2F8C99;color:#fff;font:700 12px/24px Sora,system-ui,sans-serif;text-align:center}
.legende li.legende__note{padding-left:14px;background:#fff8d6;border-color:transparent}.legende li.legende__note::before{display:none}
@media(max-width:900px){.maq{grid-template-columns:1fr}.legende{position:static}}
@media(max-width:640px){.li__photo{width:80px;height:80px;margin-top:-40px;font-size:24px}.li__tete,.li__sec{padding-left:14px;padding-right:14px}}

@media(max-width:900px){.lat__logo img{max-width:110px}.conseil{display:none}}
@media(max-width:640px){.carte.defile table,.carte.defile tbody,.carte.defile tr,.carte.defile td{display:block;width:auto}.carte.defile tr:first-child{display:none}.carte.defile tr{padding:10px 0;border-bottom:1px solid var(--trait)}.carte.defile td{border:0;padding:3px 4px}.carte.defile td:first-child{font-weight:600}.carte.defile td:not(:first-child)[data-l]:not([data-l=""])::before{content:attr(data-l);display:block;font:11px/1.4 ui-monospace,"SF Mono",Menlo,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--encre-3);margin-top:4px}}
.logo-print{display:none}@media print{.logo-print{display:block;margin:0 0 18px}aside.lat,.suivant,.msg__copier{display:none!important}.coq{display:block}[role=tabpanel]{display:block!important;break-before:page}[role=tabpanel]:first-of-type{break-before:auto}main.contenu .enveloppe{max-width:none;padding:0 28px}}'''

nav = ''.join(f'<button class="onglet" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-o="{o}"><span class="k">{i + 1:02d}</span><span>{esc(LIB[o])}</span><span class="vu" data-vu="{o}"></span></button>' for i, o in enumerate(ORDRE))
aside = f'''<div class="coq"><aside class="lat"><div class="lat__tete"><span class="lat__logo"><img src="data:image/png;base64,{LOGO}" alt="Eqology" width="140" height="41"></span><div class="lat__client" style="margin-top:14px">Yves Coignard</div><div class="lat__sous">Prospection LinkedIn · décembre 2026</div></div>
<div class="conseil"><span class="oeil">Notre conseil</span><b>Un profil qui inspire confiance, puis une proposition claire : vos relations récentes et 800 nouveaux professionnels par mois</b></div>
<nav class="nav" role="tablist" aria-label="Sections du document">{nav}</nav>
<div class="lat__pied">Deux campagnes Waalaxy · décembre 2026<br>YAC · distributeur indépendant Eqology</div></aside>
<main class="contenu"><div class="enveloppe">
'''
panels = ''.join(tabpanel(o, PANELS[o], hidden=(o != 'verdict')) for o in ORDRE)
for a, b in ((' ;', ' ;'), (' :', ' :'), (' ?', ' ?'), (' %', ' %'), (' €', ' €'), ('« ', '« '), (' »', ' »')):
    panels = panels.replace(a, b)
SOURCES = [('Tarifs Waalaxy', 'https://www.waalaxy.com/fr/pricing'), ('Logiciels interdits (aide LinkedIn)', 'https://www.linkedin.com/help/linkedin/answer/a1341387')]
footer = ('<footer><span class="oeil">Eqology · Yves Coignard</span> · prospection LinkedIn, décembre 2026 · préparé avec Heyfuture · YAC, distributeur indépendant Eqology · '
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
head = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Prospection LinkedIn · Yves Coignard, distributeur indépendant Eqology</title>' + FONTS + '</head><body>'
page = head + '<style>' + CSS + '</style>\n<style id="charte">' + THEME + '</style>\n' + aside + panels + footer + '\n</div></main></div>\n<script>' + JS + '</script></body></html>\n'

if __name__ == '__main__':
    sortie = Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'linkedin'))
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / 'index.html').write_text(page, encoding='utf-8')
    print(sortie / 'index.html', f'{len(page) / 1e3:.0f} Ko')
