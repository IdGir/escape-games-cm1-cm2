# -*- coding: utf-8 -*-
"""Génère dialogues.json (Le Robot de l'atelier). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés. Boulon, le robot de l'atelier, a perdu son programme de sortie : les élèves programmeurs apprennent à lire,
exécuter, répéter, faire réagir et corriger un programme. Les cinq mots-clés sont les cinq actions du programmeur."""
import json, os, sys

MOTS = ["AVANCER", "TOURNER", "RÉPÉTER", "DÉTECTER", "CORRIGER"]
PHRASE = "Boulon sait AVANCER et TOURNER dans l'ordre de son programme ; une boucle lui fait RÉPÉTER des instructions ; ses capteurs lui permettent de DÉTECTER un obstacle ; et quand il se trompe, nous savons CORRIGER le programme."

DIALOGUES = {
    "metadata": {"jeu": "Le Robot de l'atelier",
                 "sujet": "Programmation d'objets techniques : lire et traduire un programme, l'exécuter, boucles, conditions et capteurs, débogage — sciences et technologie, cycle 3",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Suite de « La Panne de l'usine » (n°04, objets techniques) et du jeu sur l'électricité (n°14, circuits) : Boulon est un objet technique, avec une source d'énergie, des capteurs et un programme.",
                 "sources": "Programme de sciences et technologie du cycle 3 (2026), « Programmation d'objets techniques — Algorithmes et programmation » ; Fondation La main à la pâte (« 1, 2, 3… codez ! ») ; Eduscol ; Class'Code (Inria). Détail : README.md, section Sources.",
                 "vigilance": "Un seul petit langage, le même partout ; tout se fait dans le jeu, sans logiciel ni robot ; personnages inventés."},
    "personnages": {"maelle": {"nom": "Maëlle", "role": "Roboticienne, responsable de l'atelier"},
                    "karim": {"nom": "Karim", "role": "Technicien de maintenance de l'entrepôt"},
                    "lou": {"nom": "Lou", "role": "Élève de CM2 qui programme un jeu vidéo au club de code"},
                    "samuel": {"nom": "Samuel", "role": "Ingénieur en automatismes, spécialiste des capteurs"},
                    "boulon": {"nom": "Boulon", "role": "Le robot de l'atelier"}},
    "intro_accueil": "Bonjour, je suis Maëlle, roboticienne. Cette nuit, une coupure de courant a mélangé la mémoire de Boulon, notre robot d'atelier. Il ne sait plus sortir pour aller livrer ses pièces : la porte ne s'ouvre qu'avec son programme de sortie. J'ai besoin de jeunes programmeurs. Dans chaque salle, vous apprendrez une action du programmeur et vous gagnerez un mot. Avec les cinq mots, Boulon retrouvera son programme.",
    "salles": [
        {"num": 1, "titre": "Le tableau des consignes", "decor": "tableau", "motCle": MOTS[0], "lieu": "L'atelier de robotique, devant le grand tableau des consignes",
         "description": "Un atelier clair, un grand tableau blanc couvert d'étiquettes d'instructions, un établi avec des boîtes de vis, une clé posée sur un tabouret et Boulon immobile, sa lumière clignotante en attente.",
         "sens": ["À voir : les étiquettes d'instructions sur le tableau", "À entendre : le petit bip de Boulon qui attend un ordre", "À toucher : les aimants froids des étiquettes"],
         "dialogue_intro": {"perso": "maelle", "nom": "Maëlle", "texte": "Bienvenue dans l'atelier. Boulon n'invente rien : il exécute des instructions, une par une, dans l'ordre. Avant de le programmer, il faut savoir lire ses programmes et les traduire avec nos mots. Commençons par le tableau."},
         "dialogue_reussite": {"perso": "maelle", "nom": "Maëlle", "texte": "Bravo. Le premier mot est <b>AVANCER</b> : c'est la première instruction de Boulon. Karim vous attend dans l'entrepôt pour le faire rouler sur le quadrillage."}},
        {"num": 2, "titre": "L'entrepôt quadrillé", "decor": "entrepot", "motCle": MOTS[1], "lieu": "L'entrepôt de l'atelier, au sol peint en quadrillage",
         "description": "Un grand entrepôt au sol peint de cases numérotées, des caisses en bois empilées, un chariot fermé par un cadenas, une borne de recharge et une tablette de maintenance sur un pupitre.",
         "sens": ["À voir : les lettres et les nombres peints au sol", "À entendre : les roues de Boulon qui roulent sur le béton", "À toucher : le bois rugueux des caisses"],
         "dialogue_intro": {"perso": "karim", "nom": "Karim", "texte": "Salut, je suis Karim, technicien de maintenance. Ici, chaque case a un nom : une lettre et un nombre. Avant de lancer Boulon, je vérifie toujours à la main où il va arriver. Sinon, crac, il fonce dans une caisse !"},
         "dialogue_reussite": {"perso": "karim", "nom": "Karim", "texte": "Parfait. Le deuxième mot est <b>TOURNER</b> : avec avancer et tourner, Boulon peut aller partout. Mais ses programmes sont longs ! Lou va vous montrer une astuce."}},
        {"num": 3, "titre": "Le coin des jeux", "decor": "club", "motCle": MOTS[2], "lieu": "Le coin du club de code, au fond de l'atelier",
         "description": "Un coin chaleureux avec des ordinateurs, un écran où un lutin attend sur un quadrillage, des cartes-instructions en carton étalées sur la table et un tapis quadrillé au sol.",
         "sens": ["À voir : le lutin qui attend sur l'écran", "À entendre : la petite musique du jeu de Lou", "À toucher : les cartes-instructions en carton"],
         "dialogue_intro": {"perso": "lou", "nom": "Lou", "texte": "Coucou, moi c'est Lou ! Au club de code, je fabrique un jeu. Au début, j'écrivais « avancer, avancer, avancer… » : c'était interminable. Puis j'ai découvert la boucle. Je vous montre ?"},
         "dialogue_reussite": {"perso": "lou", "nom": "Lou", "texte": "Génial ! Le troisième mot est <b>RÉPÉTER</b>. Une boucle, et le programme devient tout court. Mais dehors, Boulon devra réagir tout seul aux obstacles : Samuel s'occupe de ses capteurs."}},
        {"num": 4, "titre": "Le hall des capteurs", "decor": "hall", "motCle": MOTS[3], "lieu": "Le hall d'entrée de l'atelier, plein d'objets automatiques",
         "description": "Un hall vitré avec une porte automatique, un aspirateur robot qui tourne au sol, une lampe qui s'allume dans un coin sombre, un établi d'électronique avec des capteurs alignés et un portail visible par la fenêtre.",
         "sens": ["À voir : la petite lumière rouge du capteur de la porte", "À entendre : le chuintement de la porte qui s'ouvre", "À toucher : le plastique lisse d'un capteur"],
         "dialogue_intro": {"perso": "samuel", "nom": "Samuel", "texte": "Bonjour, je suis Samuel, ingénieur en automatismes. Regardez cette porte : elle s'ouvre toute seule. Ce n'est pas magique : un capteur l'informe, et un programme décide. Si quelqu'un approche, alors elle s'ouvre. Apprenons à écrire ces conditions."},
         "dialogue_reussite": {"perso": "samuel", "nom": "Samuel", "texte": "Très bien. Le quatrième mot est <b>DÉTECTER</b>. Boulon sait maintenant réagir aux obstacles. Il ne reste qu'une chose : réparer son programme de sortie. Il vous attend devant la porte."}},
        {"num": 5, "titre": "La porte de l'atelier", "decor": "porte", "motCle": MOTS[4], "lieu": "Le labyrinthe de caisses devant la grande porte de l'atelier",
         "description": "Devant une grande porte métallique fermée, des caisses forment un petit labyrinthe sur le sol quadrillé ; un panneau de commande à clavier est fixé au mur et Boulon attend, ses yeux lumineux tournés vers la sortie.",
         "sens": ["À voir : la lumière verte au-dessus de la porte", "À entendre : le ronronnement du moteur de Boulon", "À toucher : les touches du clavier de la porte"],
         "dialogue_intro": {"perso": "boulon", "nom": "Boulon", "texte": "Bip. Bonjour. Je suis Boulon. J'ai essayé de sortir, mais mon programme contient des erreurs. Je ne peux pas les voir tout seul. Vous, vous pouvez : testez, observez, corrigez. Bip."},
         "dialogue_fin": {"perso": "boulon", "nom": "Boulon", "texte": "Bip bip ! Le dernier mot est <b>CORRIGER</b>. Mon programme de sortie est réparé : la porte s'ouvre. Merci, programmeurs. Je pars livrer mes pièces, et je n'oublierai pas mes cinq mots."}},
    ]}


def main(dest):
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
