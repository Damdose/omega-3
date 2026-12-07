# -*- coding: utf-8 -*-
"""Eqology · Yves Coignard : la page qui lui explique la mise en route LinkedIn (07/12/2026).
Damien, 07/12 : « tu prépares un doc pour Yves, pour lui expliquer : qu'il doit me passer les accès de son compte et changer son mot de
passe provisoirement ; que je vais update tout son profil en lui montrant la page profil, pour montrer à quoi ça doit ressembler in fine ;
que je vais également faire les bannières et retravailler sur tout le truc ; que je vais lui prendre directement un compte Waalaxy et
faire tourner directement l'acquisition sur mon ordinateur ».
Écrite au tutoiement, de Damien à Yves (règle 56f94176). Reprend la charte, l'aperçu du profil et les bannières de linkedin_strategie.py.
Rebâtir : python3 mission/linkedin_lancement.py <dossier>   Publier : publier_page.py <dossier> --projet omega-3 --page linkedin-lancement
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import linkedin_strategie as L  # noqa: E402

DOC = 'https://pages.heyfuture.fr/omega-3/linkedin/'

# L'aperçu du profil vient du doc au vouvoiement : sa légende passe au tutoiement ici.
_i = L.maquette.index('<ol class="legende">')
MAQUETTE = L.maquette[:_i].replace(', votre rôle', ', ton rôle') + (L.maquette[_i:]
    .replace('à droite de votre photo', 'à droite de ta photo').replace('ce que vous faites', 'ce que tu fais').replace('ce que vous proposez', 'ce que tu proposes')
    .replace('pourquoi vous croire', 'pourquoi te croire').replace('votre parcours explique votre exigence', 'ton parcours explique ton exigence')
    .replace('sur votre rôle', 'sur ton rôle').replace('qui parlent de vous', 'qui parlent de toi')
    .replace('ce que vous seul pouvez compléter', 'ce que toi seul peux compléter').replace('Votre CV suffit', 'Ton CV suffit'))

besoins = L.table(['Ce qu’il me faut', 'Comment'], [
    ['<b>1 · Tes accès LinkedIn</b>', 'Ton adresse de connexion et un mot de passe provisoire. Change-le dans LinkedIn (Vous › Préférences › Connexion et sécurité › Changer de mot de passe), envoie-le-moi par SMS, et tu remettras le tien quand j’aurai fini.'],
    ['<b>2 · Dix minutes de dispo</b>', 'Au moment où je me connecte, LinkedIn t’envoie un code par SMS ou par mail : il faudra me le transmettre.'],
    ['<b>3 · Ton CV</b>', 'Tes postes et leurs dates, pour remplir tes expériences. Et ton rôle exact dans le livre : ton nom n’est pas sur la couverture.'],
    ['<b>4 · Deux liens et un chiffre</b>', 'Le lien Amazon du livre, ton lien de prise de rendez-vous, et le nombre de praticiens avec qui tu travailles déjà.'],
], lire='quand tu remettras ton mot de passe, LinkedIn te proposera de déconnecter tous les appareils : laisse la case décochée, sinon la prospection s’arrête.')

etapes = L.table(['Ce que je fais', 'Ce que ça change pour toi'], [
    ['<b>Je refais tout ton profil</b> : titre, infos, expériences, le livre, les recommandations à demander', 'Chaque praticien contacté va regarder ton profil. Aujourd’hui il ne dit presque rien de ton parcours ; demain il inspire confiance. L’aperçu est juste en dessous.'],
    ['<b>Je fais tes bannières</b> aux couleurs de ton site', 'Le haut de ton profil montre tout de suite ton sujet et ton livre.'],
    ['<b>Je prends un compte Waalaxy</b> et je fais tourner la prospection depuis mon ordinateur', 'Deux campagnes : tes relations des derniers mois, et de nouveaux professionnels de santé (jusqu’à 800 invitations par mois). Les messages partent seuls, les relances aussi.'],
    ['<b>Je te passe la main</b> dès que quelqu’un répond', 'Ton seul travail : répondre aux praticiens intéressés, 10 à 15 minutes par jour, et faire les rendez-vous de 20 minutes.'],
])

chapeau = f'''<header class="chapeau">
<img class="logo-haut" src="data:image/png;base64,{L.LOGO}" alt="Eqology" width="140" height="41">
<span class="oeil">LinkedIn · Yves Coignard, distributeur indépendant Eqology · décembre 2026</span>
<h1>Ton LinkedIn, je m’en occupe : ton profil refait, tes bannières, et la prospection qui tourne seule.</h1>
<p class="sous">Il me faut juste tes accès pour quelques jours. Voici ce que je fais, ce dont j’ai besoin, et à quoi ressemblera ton profil.</p>
</header>'''

corps = (chapeau
         + L.sec('01', 'Ce dont j’ai besoin', besoins)
         + L.sec('02', 'Ce que je fais', etapes)
         + L.sec('03', 'Ton profil, une fois refait', '<p class="chapo">Les cases surlignées en jaune se remplissent avec ton CV.</p>' + MAQUETTE)
         + L.sec('04', 'Tes bannières : A ou B ?', '<p class="chapo">Dis-moi laquelle tu préfères. La partie gauche reste vide : ta photo vient s’y poser.</p>' + L._ban('a', 'A · nuit') + L._ban('b', 'B · sable'))
         + f'<p class="aide" style="margin-top:28px">Les messages envoyés aux praticiens, un par un : <a href="{DOC}#c1">le détail des deux campagnes</a>.</p>')

CSS_PAGE = '.seule{max-width:1040px;margin:0 auto;padding:32px 40px 96px}.logo-haut{display:block;margin-bottom:22px}@media(max-width:640px){.seule{padding:20px 16px 72px}}'
head = ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex,nofollow"><title>Ton LinkedIn : ce que je fais, ce dont j’ai besoin · Yves Coignard</title>' + L.FONTS + '</head><body>')
for a, b in ((' ;', ' ;'), (' :', ' :'), (' ?', ' ?'), ('« ', '« '), (' »', ' »')):
    corps = corps.replace(a, b)
footer = '<footer><span class="oeil">Eqology · Yves Coignard</span> · préparé avec Heyfuture · YAC, distributeur indépendant Eqology · contact : coignard.eqology@gmail.com</footer>'
page = head + '<style>' + L.CSS + '</style><style>' + L.THEME + CSS_PAGE + '</style><main class="seule">' + corps + footer + '</main></body></html>\n'

if __name__ == '__main__':
    sortie = Path(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'linkedin-lancement'))
    sortie.mkdir(parents=True, exist_ok=True)
    (sortie / 'index.html').write_text(page, encoding='utf-8')
    print(sortie / 'index.html', f'{len(page) / 1e3:.0f} Ko')
