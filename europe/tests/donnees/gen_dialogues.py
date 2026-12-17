# -*- coding: utf-8 -*-
"""Génère dialogues.json (Le Traité perdu de Rome). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés (aucune personne réelle ne parle). À Bruxelles, le Traité de Rome de 1957 a disparu des archives.
Les élèves, jeunes stagiaires de l'Union européenne, reconstituent l'histoire de l'Europe depuis 1945 pour retrouver le texte.
Chaque salle donne un mot-clé (un principe) ; les cinq mots ouvrent le coffre, et le sixième nom est la devise « Unie dans la diversité »."""
import json, os, sys

MOTS = ["PAIX", "SOLIDARITÉ", "LIBERTÉ", "DÉMOCRATIE", "UNITÉ"]
PHRASE = ("La PAIX naît quand on se réconcilie ; la SOLIDARITÉ, quand on met le charbon et l'acier en commun ; la LIBERTÉ, quand les "
          "frontières s'ouvrent ; la DÉMOCRATIE, quand les citoyens élisent leurs députés ; l'UNITÉ, enfin, quand des peuples différents "
          "avancent ensemble : « Unie dans la diversité », telle est la devise de l'Europe.")

DIALOGUES = {
    "metadata": {"jeu": "Le Traité perdu de Rome",
                 "sujet": "La construction européenne : la CECA après la guerre et pour la reconstruction, la CEE, l'UE (monnaie unique, institutions) — histoire, cycle 3",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Prolonge la géographie « l'Union européenne » (Année A, période 5) et fait suite aux jeux n°20 (Seconde Guerre mondiale) et n°21 (charbon et acier de la CECA) ; exploite les programmes Erasmus+ et eTwinning.",
                 "sources": "Programme d'histoire du cycle 3 (BO n° 22 du 28 mai 2026) ; Conseil de l'UE (déclaration Schuman) ; France Diplomatie (CECA) ; Commission européenne (élargissements, Brexit) ; BCE et Banque de France (euro) ; Parlement européen (institutions) ; Europa.eu (symboles). Détail : README.md, section Sources.",
                 "vigilance": "Faits à jour au 17/12/2026 : 27 États membres, zone euro à 21 pays (Bulgarie depuis le 1er janvier 2026), Royaume-Uni sorti le 31 janvier 2020. Différencier Europe (continent) et Union européenne (organisation) ; rester factuel et pluraliste sur le Brexit ; personnages inventés ; les personnes réelles ne parlent jamais."},
    "personnages": {"lena": {"nom": "Léna", "role": "Traductrice au Parlement européen"},
                    "paul": {"nom": "Paul", "role": "Grand-père de Léna, témoin de 1945"},
                    "theo": {"nom": "Théo", "role": "Ancien mineur du Nord"},
                    "camille": {"nom": "Camille", "role": "Archiviste de Bruxelles"},
                    "marc": {"nom": "Marc", "role": "Guide au Parlement européen"},
                    "sofia": {"nom": "Sofia", "role": "Étudiante Erasmus"}},
    "intro_accueil": "Bonjour, je suis Léna, traductrice au Parlement européen, à Bruxelles. Une nouvelle incroyable : le Traité de Rome, signé en 1957, a disparu des archives ! Pour le retrouver, il faut refaire tout le chemin de l'Europe, depuis 1945 jusqu'à aujourd'hui. Vous êtes nos jeunes stagiaires. Cinq témoins vont vous guider, chacun dans une salle des archives. Chacun vous confiera un mot, un grand principe de l'Europe. Avec les cinq mots, vous rouvrirez le coffre, et vous signerez le traité retrouvé.",
    "salles": [
        {"num": 1, "titre": "1945, l'Europe en ruines", "decor": "reconstruction", "motCle": MOTS[0], "lieu": "Une salle des archives consacrée à l'Europe de 1945, à Bruxelles",
         "description": "Des murs couverts de photographies en noir et blanc de villes détruites, une grande frise à remettre en ordre, une lettre tachée, des affiches d'époque et un vieux poste de radio.",
         "sens": ["À voir : les photos des villes en ruines", "À entendre : le tic-tac d'une vieille horloge", "À toucher : le papier jauni d'une lettre"],
         "dialogue_intro": {"perso": "paul", "nom": "Paul", "texte": "Bonjour, je suis Paul, le grand-père de Léna. J'avais dix ans en 1945, quand la guerre s'est terminée. Je me souviens des maisons détruites et de la joie de la paix. Pour comprendre l'Europe, il faut commencer par là : la réconciliation. Suivez-moi."},
         "dialogue_reussite": {"perso": "paul", "nom": "Paul", "texte": "Bravo ! Votre premier mot est <b>PAIX</b>. C'est le premier principe de l'Europe. Mais la paix ne suffit pas : il faut aussi partager. Allez voir Théo, un ancien mineur, il vous parlera du charbon et de l'acier."}},
        {"num": 2, "titre": "La CECA", "decor": "ceca", "motCle": MOTS[1], "lieu": "Une salle des archives consacrée à la CECA, avec une carte de l'Europe de l'Ouest",
         "description": "Une grande carte des six pays fondateurs, des morceaux de charbon et des barres d'acier sous vitrine, un casque de mineur, des documents signés et un panneau à compléter.",
         "sens": ["À voir : les morceaux de charbon sous la vitre", "À entendre : le bruit lointain d'un wagonnet", "À toucher : le fer froid d'une barre d'acier"],
         "dialogue_intro": {"perso": "theo", "nom": "Théo", "texte": "Bonjour, je suis Théo. J'ai travaillé toute ma vie dans une mine de charbon, dans le Nord. Le charbon et l'acier servaient à faire la guerre. En 1951, six pays ont décidé de les mettre en commun : c'est la CECA. Ainsi, plus de guerre possible entre eux."},
         "dialogue_reussite": {"perso": "theo", "nom": "Théo", "texte": "Merci. Votre deuxième mot est <b>SOLIDARITÉ</b>. Mettre en commun, c'est être solidaires. Maintenant, allez voir Camille, l'archiviste : elle vous racontera comment l'Europe a grandi."}},
        {"num": 3, "titre": "La CEE et les élargissements", "decor": "cee", "motCle": MOTS[2], "lieu": "La grande salle des traités, aux archives de Bruxelles",
         "description": "Une longue frise des élargissements à installer, des parapheurs ouverts sur le traité de Rome, des drapeaux de pays, des cartes d'adhésion et un grand tableau du Brexit.",
         "sens": ["À voir : la longue frise des élargissements", "À entendre : le froissement du papier", "À toucher : la reliure d'un traité"],
         "dialogue_intro": {"perso": "camille", "nom": "Camille", "texte": "Bonjour, je suis Camille, archiviste. En 1957, les traités de Rome créent la CEE et un marché commun : les marchandises et les personnes circulent librement. Puis l'Europe s'élargit, pays après pays, jusqu'à vingt-huit. Un jour, pourtant, l'un d'eux décide de partir : le Royaume-Uni, en 2020."},
         "dialogue_reussite": {"perso": "camille", "nom": "Camille", "texte": "Parfait ! Votre troisième mot est <b>LIBERTÉ</b>. Libre circulation, libre échange : l'Europe, c'est aussi la liberté. Rendez-vous maintenant au Parlement : Marc vous expliquera les institutions."}},
        {"num": 4, "titre": "L'euro et les institutions", "decor": "institutions", "motCle": MOTS[3], "lieu": "L'hémicycle du Parlement européen, à Bruxelles",
         "description": "Un grand hémicycle avec ses sièges, un tiroir d'archives à code, des panneaux sur l'euro et les institutions, des billets en euros sous vitrine et un tableau des élections.",
         "sens": ["À voir : les sièges de l'hémicycle", "À entendre : le brouhaha d'une séance lointaine", "À toucher : le métal froid du tiroir à code"],
         "dialogue_intro": {"perso": "marc", "nom": "Marc", "texte": "Bienvenue au Parlement européen, je suis Marc. Ici, les députés élus par les citoyens votent les lois. L'Union a une monnaie, l'euro, et des institutions : le Parlement, la Commission, le Conseil et la Cour de justice. À vous de jouer, mais attention au tiroir à code !"},
         "dialogue_reussite": {"perso": "marc", "nom": "Marc", "texte": "Excellent ! Votre quatrième mot est <b>DÉMOCRATIE</b>. En Europe, les citoyens choisissent leurs représentants. Pour finir, Sofia, une étudiante Erasmus, vous parlera de la vie en Europe."}},
        {"num": 5, "titre": "Vivre en Europe", "decor": "citoyen", "motCle": MOTS[4], "lieu": "La salle des symboles de l'Union européenne, à Bruxelles",
         "description": "Un grand drapeau bleu à douze étoiles d'or, des affiches sur l'hymne et la devise, des cartes postales d'étudiants en voyage, des photos de classes jumelées et une table où poser le traité retrouvé.",
         "sens": ["À voir : le drapeau bleu et ses étoiles", "À entendre : un air d'« Ode à la joie »", "À toucher : une carte postale venue de loin"],
         "dialogue_intro": {"perso": "sofia", "nom": "Sofia", "texte": "Bonjour, je suis Sofia, étudiante Erasmus. Grâce à l'Europe, j'étudie dans un autre pays, je voyage sans frontière, et ma classe travaille avec une classe d'ailleurs grâce à eTwinning. L'Europe, c'est aussi des symboles : un drapeau, un hymne, une journée et une devise. Il ne reste plus qu'à retrouver le traité."},
         "dialogue_fin": {"perso": "sofia", "nom": "Sofia", "texte": "Le dernier mot est <b>UNITÉ</b>. Cinq principes : la paix, la solidarité, la liberté, la démocratie, l'unité. Et le sixième nom, celui que l'on écrit au bas du traité, est la devise : <b>Unie dans la diversité</b>. Le traité est retrouvé, signé par les peuples d'Europe. Merci, jeunes stagiaires !"}},
    ]}


def main(dest):
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
