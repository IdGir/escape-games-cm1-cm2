# -*- coding: utf-8 -*-
"""Génère dialogues.json (Mission Climat). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés. Le Centre Climat, centre de recherche imaginaire près de Dijon, doit remettre ce soir aux élèves de l'école
un rapport sur le climat de chez nous. Les élèves, jeunes climatologues, rassemblent les pages dans cinq salles ; chaque salle
donne un mot-clé, qui est aussi un engagement du plan d'action de la classe."""
import json, os, sys

MOTS = ["OBSERVER", "MESURER", "ÉCONOMISER", "PROTÉGER", "PLANTER"]
PHRASE = ("Notre plan d'action pour le climat : OBSERVER le temps qu'il fait, MESURER pour connaître le climat de chez nous, "
          "ÉCONOMISER l'énergie pour rejeter moins de gaz à effet de serre, PROTÉGER l'eau et le vivant, PLANTER des arbres pour l'ombre et la fraîcheur.")

DIALOGUES = {
    "metadata": {"jeu": "Mission Climat",
                 "sujet": "Le climat local : définir le climat local ; décrire quelques conséquences du changement climatique récent sur son environnement proche ; citer des stratégies d'atténuation ou d'adaptation — sciences, cycle 3 (CM2)",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Synthèse des jeux n°03 (la station météo et ses mesures), n°10 (les états de l'eau, la fonte de la glace), n°14 (l'énergie et l'électricité) et n°17 (le vivant et les écosystèmes) ; cohérent avec la Mission géographique, séances 14 à 16 (l'eau).",
                 "sources": "Programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2) ; Météo-France ; GIEC ; SDES ; ministère de la Transition écologique ; ADEME. Détail : README.md, section Sources.",
                 "vigilance": "Ton constructif, sans catastrophisme ni culpabilisation : faits sourcés et datés, marges d'incertitude, pistes d'action à la portée de la classe. Neutralité politique. Personnages inventés."},
    "personnages": {"amina": {"nom": "Amina", "role": "Climatologue, directrice du Centre Climat"},
                    "lucas": {"nom": "Lucas", "role": "Technicien de la station météo du Centre Climat"},
                    "margot": {"nom": "Margot", "role": "Agricultrice près de Dijon, partenaire du Centre Climat"},
                    "samir": {"nom": "Samir", "role": "Physicien de l'atmosphère au Centre Climat"},
                    "chloe": {"nom": "Chloé", "role": "Écologue du Centre Climat, spécialiste de l'eau et du vivant"},
                    "lena": {"nom": "Léna", "role": "Élève de CM2 de l'école, qui a mené un projet sur le climat"}},
    "intro_accueil": "Bonjour, je suis Amina, climatologue et directrice du Centre Climat. Votre école nous a posé trois questions : comment est le climat chez nous, comment il change, et que pouvons-nous faire ? Nous avons écrit le rapport… mais ses pages sont restées dans nos cinq salles, et il doit être remis ce soir. Je vous nomme jeunes climatologues ! Dans chaque salle, un membre de l'équipe vous confiera une page et un mot-clé. Les cinq mots formeront le plan d'action de votre classe. On y va ?",
    "salles": [
        {"num": 1, "titre": "La station météo", "decor": "station", "motCle": MOTS[0], "lieu": "La station météo du Centre Climat, dans un pré au bord du bâtiment",
         "description": "Un enclos herbeux avec un abri blanc à persiennes, un pluviomètre, un mât avec une girouette et un anémomètre, un tableau de messages et une armoire de registres.",
         "sens": ["À voir : les coupelles de l'anémomètre qui tournent", "À entendre : le cliquetis de la girouette dans le vent", "À toucher : le bois peint de l'abri météo"],
         "dialogue_intro": {"perso": "lucas", "nom": "Lucas", "texte": "Salut, je suis Lucas, technicien de la station. Ici, on mesure le temps qu'il fait, tous les jours, depuis des dizaines d'années. Première page du rapport : ne pas confondre la météo, le temps d'aujourd'hui, et le climat, des moyennes sur de longues années."},
         "dialogue_reussite": {"perso": "lucas", "nom": "Lucas", "texte": "Bravo ! Votre premier mot est <b>OBSERVER</b> : observer le ciel chaque jour et noter ses mesures, c'est le début de toute science du climat. Margot vous attend à la ferme pour la suite."}},
        {"num": 2, "titre": "La ferme de Margot", "decor": "ferme", "motCle": MOTS[1], "lieu": "La ferme de Margot, près de Dijon",
         "description": "Une grange ouverte sur les champs, un grand climatogramme épinglé au mur, un pluviomètre sur un piquet, des cartes postales sur une poutre et un coffre à semences en bois.",
         "sens": ["À voir : les champs qui s'étendent jusqu'aux collines", "À entendre : le vent dans les épis", "À toucher : les graines sèches du coffre à semences"],
         "dialogue_intro": {"perso": "margot", "nom": "Margot", "texte": "Bonjour, moi c'est Margot, agricultrice. Pour savoir quand semer, j'ai besoin de connaître le climat de chez nous : le froid de l'hiver, la chaleur de l'été, la pluie de chaque mois. Météo-France a mesuré tout cela pendant trente ans. Vous savez lire un climatogramme ?"},
         "dialogue_reussite": {"perso": "margot", "nom": "Margot", "texte": "Parfait ! Votre deuxième mot est <b>MESURER</b> : sans mesures, pas de climat. Mais pourquoi le climat change-t-il ? Samir vous l'explique dans le laboratoire de l'atmosphère."}},
        {"num": 3, "titre": "Le laboratoire de l'atmosphère", "decor": "atmosphere", "motCle": MOTS[2], "lieu": "Le laboratoire de l'atmosphère du Centre Climat",
         "description": "Un laboratoire clair avec une maquette de la Terre sous une cloche de verre, une lampe qui joue le Soleil, un tableau couvert de flèches, des flacons étiquetés et un écran de mesures.",
         "sens": ["À voir : la lampe qui chauffe la maquette sous la cloche", "À entendre : le léger bourdonnement d'un ventilateur", "À toucher : la paroi tiède de la cloche de verre"],
         "dialogue_intro": {"perso": "samir", "nom": "Samir", "texte": "Bienvenue, je suis Samir, physicien de l'atmosphère. Sous cette cloche, ma maquette se réchauffe comme une serre. Sur la vraie Terre, des gaz font le même travail : c'est l'effet de serre. Il est naturel et utile. Mais que se passe-t-il quand on en rajoute ?"},
         "dialogue_reussite": {"perso": "samir", "nom": "Samir", "texte": "Excellent ! Votre troisième mot est <b>ÉCONOMISER</b> : économiser l'énergie, c'est brûler moins de pétrole, de gaz et de charbon. Chloé va maintenant vous montrer ce que le réchauffement change autour de nous."}},
        {"num": 4, "titre": "La salle des observations", "decor": "observations", "motCle": MOTS[3], "lieu": "La salle des observations, où arrivent les relevés de terrain",
         "description": "Une grande salle avec des photos de glaciers, une maquette de rivage, des registres anciens de vendanges, des herbiers et un tableau de fiches d'observation.",
         "sens": ["À voir : les photos d'un glacier prises à des années d'écart", "À entendre : le froissement des pages d'un vieux registre", "À toucher : une feuille de vigne séchée dans l'herbier"],
         "dialogue_intro": {"perso": "chloe", "nom": "Chloé", "texte": "Bonjour, je suis Chloé, écologue. Je suis les effets du réchauffement sur l'eau et sur le vivant, avec des mesures précises et leurs marges d'incertitude. Pas de panique : on observe, on comprend, puis on agit. Commençons par trier le vrai du faux."},
         "dialogue_reussite": {"perso": "chloe", "nom": "Chloé", "texte": "Bien joué ! Votre quatrième mot est <b>PROTÉGER</b> : protéger l'eau, les sols et le vivant. Pour la dernière page, une élève de votre école vous attend : Léna a préparé un plan d'action."}},
        {"num": 5, "titre": "La salle du plan d'action", "decor": "action", "motCle": MOTS[4], "lieu": "La salle du plan d'action, où le rapport est assemblé",
         "description": "Une salle lumineuse avec une maquette de cour d'école plantée d'arbres, un récupérateur d'eau de pluie, des affiches de projets d'élèves, un vélo réparé et la boîte à code qui contient le rapport.",
         "sens": ["À voir : la petite cour d'école verte de la maquette", "À entendre : l'eau qui goutte dans le récupérateur", "À toucher : la poignée du vélo réparé"],
         "dialogue_intro": {"perso": "lena", "nom": "Léna", "texte": "Salut, je suis Léna, en CM2 dans votre école. Avec ma classe, on a fait un projet : planter des arbres dans la cour et venir plus souvent à vélo. Il y a deux façons d'agir face au changement climatique : atténuer et s'adapter. On les trie ensemble ?"},
         "dialogue_fin": {"perso": "lena", "nom": "Léna", "texte": "Le dernier mot est <b>PLANTER</b>. Observer, mesurer, économiser, protéger, planter : voilà le plan d'action de votre classe ! La boîte s'ouvre, Amina signe le rapport et vous le remet. Il ne reste plus qu'à choisir ensemble par quel engagement commencer."}},
    ]}


def main(dest):
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
