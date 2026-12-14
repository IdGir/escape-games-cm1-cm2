# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) du jeu « Le Robot de l'atelier » (programmation d'objets techniques).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades Ingénieur et Expert
(vingt-mille-lieues/outils/immersif/grades/programmation_robot_s*.py). Ne modifier une phrase qu'ici.
Programme de sciences et technologie du cycle 3 (2026), « Les objets techniques au cœur de la société », « Programmation d'objets
techniques — Algorithmes et programmation » ; Fondation La main à la pâte (« 1, 2, 3… codez ! ») ; Eduscol. Points à relire : A-VERIFIER.md."""

# ---------------------------------------------------------------- Leçon 1 : lire et écrire un programme
P_PROG = "Un programme est une suite d'instructions que l'objet technique exécute une par une, dans l'ordre."
P_INSTR = "Chaque instruction commande une action précise : avancer d'une case, tourner d'un quart de tour à droite ou à gauche, ramasser ou déposer un objet."
P_EFFET = "Chaque instruction a un effet que l'on peut observer sur le comportement de l'objet."
P_TOURNER = "Tourner à droite ou à gauche fait pivoter le robot sur place : il change de direction, mais il ne change pas de case."
P_NATUREL = "Traduire un programme en langage naturel, c'est l'expliquer avec des phrases de tous les jours."
P_CODER = "À l'inverse, pour programmer, on traduit une demande en instructions que l'objet sait exécuter."
P_PRECIS = "Le robot ne devine rien : une phrase vague comme « va par là » ne peut pas être exécutée, il faut des instructions précises."
P_BLOCS = "Dans un logiciel comme Scratch, les instructions sont des blocs que l'on emboîte les uns sous les autres."
P_ALGO = "Un algorithme est la suite des étapes pour résoudre un problème ; le programme l'écrit dans un langage que la machine comprend."
LECON_LIRE = [("Des instructions dans l'ordre", [P_PROG, P_INSTR, P_EFFET, P_TOURNER]),
              ("Traduire", [P_NATUREL, P_CODER, P_PRECIS]),
              ("Algorithme et programme", [P_BLOCS, P_ALGO])]

# ---------------------------------------------------------------- Leçon 2 : exécuter une séquence sur un quadrillage
Q_GRILLE = "Sur un quadrillage, on repère une case par une lettre, celle de la colonne, et un nombre, celui de la ligne, par exemple C4."
Q_DEPART = "Pour prévoir le trajet, il faut connaître la case de départ du robot et la direction dans laquelle il regarde."
Q_MAIN = "On exécute le programme à la main : on suit les instructions une par une, avec le doigt ou un pion, en notant chaque case."
Q_SEQUENCE = "Une séquence est une suite d'instructions exécutées l'une après l'autre, sans répétition ni condition."
Q_ORDRE = "L'ordre des instructions compte : « avancer puis tourner » ne mène pas au même endroit que « tourner puis avancer »."
Q_DIRECTION = "Après un quart de tour à droite, un robot qui regardait vers le haut regarde vers la droite."
Q_OBSTACLE = "Si le programme fait avancer le robot contre un obstacle ou un mur, le robot est bloqué : le programme doit l'éviter."
Q_PLUSIEURS = "Plusieurs programmes différents peuvent mener à la même case ; le plus court utilise le moins d'instructions."
LECON_SEQUENCES = [("Se repérer", [Q_GRILLE, Q_DEPART]),
                   ("Exécuter à la main", [Q_MAIN, Q_SEQUENCE, Q_ORDRE, Q_DIRECTION]),
                   ("Choisir un trajet", [Q_OBSTACLE, Q_PLUSIEURS])]

# ---------------------------------------------------------------- Leçon 3 : les boucles
B_REPET = "Quand une même instruction, ou un même groupe d'instructions, revient plusieurs fois de suite, on peut utiliser une boucle."
B_BOUCLE = "La boucle « répéter 4 fois » fait exécuter 4 fois de suite les instructions placées à l'intérieur."
B_COURT = "Avec une boucle, le programme est plus court, plus facile à lire et à corriger."
B_COMPTER = "Pour trouver le nombre de répétitions, on compte combien de fois le même motif revient."
B_INTERIEUR = "Seules les instructions placées à l'intérieur de la boucle sont répétées ; celles qui sont après la boucle sont exécutées une seule fois."
B_CARRE = "Pour faire le tour d'un carré, le robot répète 4 fois : avancer, puis tourner à droite."
B_TOUJOURS = "Certains objets répètent le même cycle sans s'arrêter, comme un feu tricolore qui passe toujours du vert à l'orange puis au rouge."
LECON_BOUCLES = [("Repérer ce qui se répète", [B_REPET, B_COMPTER]),
                 ("La boucle « répéter »", [B_BOUCLE, B_INTERIEUR, B_COURT]),
                 ("Des boucles partout", [B_CARRE, B_TOUJOURS])]

# ---------------------------------------------------------------- Leçon 4 : conditions et capteurs
C_CAPTEUR = "Un capteur permet à un objet technique de recevoir une information sur ce qui l'entoure : lumière, distance, contact, température ou mouvement."
C_SI = "Une condition s'écrit « si … alors … » : l'action n'est faite que si la condition est vraie."
C_SINON = "Avec « si … alors … sinon … », l'objet choisit entre deux actions selon l'information donnée par le capteur."
C_PROG = "Le capteur donne l'information, mais c'est le programme qui décide de l'action."
C_ASPI = "Un aspirateur robot détecte les obstacles grâce à ses capteurs : s'il rencontre un mur, il change de direction."
C_LAMPE = "Un éclairage de rue peut avoir un capteur de lumière : s'il fait sombre, alors la lampe s'allume."
C_PORTE = "Une porte automatique a un détecteur de présence : si quelqu'un approche, alors elle s'ouvre."
C_PORTAIL = "Un portail automatique a souvent une cellule : si quelque chose coupe son faisceau pendant la fermeture, alors le portail s'arrête."
LECON_CONDITIONS = [("Des capteurs pour s'informer", [C_CAPTEUR]),
                    ("La condition", [C_SI, C_SINON, C_PROG]),
                    ("Dans la vie de tous les jours", [C_ASPI, C_LAMPE, C_PORTE, C_PORTAIL])]

# ---------------------------------------------------------------- Leçon 5 : tester et déboguer
D_BUG = "Un bug est une erreur dans un programme : l'objet ne fait pas ce que l'on voulait."
D_TESTER = "Pour vérifier un programme, on le teste et on observe le comportement de l'objet."
D_LIGNE = "Pour trouver l'erreur, on exécute le programme instruction par instruction et on repère la première qui ne donne pas le bon résultat."
D_ERREURS = "Les erreurs les plus fréquentes sont une instruction oubliée, une instruction en trop, une mauvaise direction ou un mauvais nombre de répétitions."
D_DEBOGUER = "Corriger les erreurs d'un programme s'appelle déboguer."
D_ESSAI = "On améliore un programme par essai et erreur : tester, observer, trouver l'erreur, corriger, puis tester à nouveau."
D_VALIDER = "Un programme est validé quand l'objet fait exactement ce que l'on attendait, à chaque essai."
D_PLUSIEURS = "Il peut exister plusieurs programmes justes ; on peut choisir le plus court."
LECON_DEBOGUER = [("Le bug", [D_BUG, D_TESTER]),
                  ("Trouver et corriger", [D_LIGNE, D_ERREURS, D_DEBOGUER]),
                  ("Essai et erreur", [D_ESSAI, D_VALIDER, D_PLUSIEURS])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
