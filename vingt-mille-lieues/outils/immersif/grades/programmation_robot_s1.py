"""Salle 1 « Le tableau des consignes » : grades mousse, lieutenant, second (fiche : Lire et écrire un programme)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "programmation-robot", "tests", "donnees"))
from fiches import *

FICHE = "« Lire et écrire un programme »"


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": assoc(
            "Relie chaque instruction à ce que fait Boulon.",
            [("avancer", "il va sur la case devant lui"), ("tourner à droite", "il pivote vers sa droite, sur place"), ("ramasser", "il prend l'objet de sa case")],
            ["Ouvre la fiche " + FICHE + ".", "Tourner, c'est pivoter sur place.", "Ramasser, c'est prendre."]),
        "lieutenant": assoc(
            "Relie chaque morceau de programme à sa traduction en langage naturel, puis choisis la phrase de la fiche qui explique ce que fait un quart de tour.",
            [("avancer, avancer, avancer", "fais trois pas tout droit"), ("tourner à droite, tourner à droite", "fais demi-tour sur place"),
             ("tourner à gauche, avancer", "va sur la case qui est à ta gauche"), ("avancer, déposer", "va poser l'objet sur la case devant toi")],
            ["Deux quarts de tour = un demi-tour.", "« Déposer », c'est poser.", "Pour la justification : cherche « pivoter »."],
            J("Quelle phrase de la fiche explique ce que fait un quart de tour ?", P_TOURNER, [P_INSTR, P_EFFET, P_PROG], pos=1)),
        "second": assoc(
            "Relie chaque programme à sa traduction, puis choisis la phrase de la fiche qui dit qu'on peut observer l'effet d'une instruction.",
            [("tourner à droite, tourner à droite, tourner à droite", "tourne d'un quart de tour vers ta gauche"),
             ("tourner à gauche, tourner à gauche, avancer", "fais demi-tour et fais un pas"),
             ("avancer, ramasser, tourner à droite, tourner à droite, avancer", "prends l'objet devant toi et rapporte-le sur ta case de départ"),
             ("tourner à gauche, avancer, tourner à droite", "décale-toi d'une case vers ta gauche et regarde de nouveau devant toi")],
            ["Compte les quarts de tour.", "Trois quarts de tour à droite = un quart de tour à gauche.", "Pour la justification : cherche « observer »."],
            J("Quelle phrase de la fiche dit que l'on peut observer l'effet d'une instruction ?", P_EFFET, [P_TOURNER, P_NATUREL, P_INSTR], pos=2)),
    }
    d["e1-2"] = {
        "mousse": ordre(
            "Message pour Boulon : « Avance de 2 cases, puis ramasse la boîte de vis. » Remets les instructions dans l'ordre.",
            ["avancer de 2 cases", "ramasser la boîte de vis", "faire un bip de fin"],
            ["Ouvre la fiche " + FICHE + ".", "Il faut d'abord aller jusqu'à la boîte.", "Le bip de fin vient à la fin."]),
        "lieutenant": ordre(
            "Message : « La clé est trois cases devant toi. Rapporte-la à ton point de départ et pose-la. » Remets le programme dans l'ordre, puis choisis la phrase de la fiche qui décrit ce travail de traduction.",
            ["avancer de 3 cases vers la clé", "ramasser la clé", "faire demi-tour (tourner deux fois à droite)", "avancer de 3 cases vers le départ", "déposer la clé"],
            ["On ramasse seulement sur la case de la clé.", "Le demi-tour vient juste après.", "Pour la justification : cherche « traduit une demande »."],
            J("Quelle phrase de la fiche décrit le travail de traduction d'une demande en programme ?", P_CODER, [P_NATUREL, P_PROG, P_ALGO], pos=0)),
        "second": ordre(
            "Message : « Va chercher la boîte de vis deux cases devant toi, puis va la poser dans le bac, une case à ta droite à partir de la boîte. » Remets le programme dans l'ordre, puis choisis la phrase de la fiche qui définit un algorithme.",
            ["avancer de 2 cases", "ramasser la boîte de vis", "tourner à droite", "avancer d'une case", "déposer la boîte dans le bac"],
            ["D'abord la boîte, ensuite le bac.", "Pour aller à droite, on tourne avant d'avancer.", "Pour la justification : cherche « étapes »."],
            J("Quelle phrase de la fiche définit un algorithme ?", P_ALGO, [P_PROG, P_BLOCS, P_CODER], pos=3)),
    }
    d["e1-3"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("Boulon fait les instructions dans l'ordre.", True, "Une par une."), ("Boulon comprend « va par là ».", False, "Il faut être précis."),
             ("Quand il tourne, Boulon change de case.", False, "Il pivote sur place.")],
            ["Ouvre la fiche " + FICHE + ".", "Un robot ne devine rien.", "Tourner, c'est pivoter."]),
        "lieutenant": vf(
            "Vérifie les idées de l'apprenti, puis choisis la phrase de la fiche qui explique pourquoi « va par là » ne marche pas.",
            [("Traduire un programme en langage naturel, c'est l'expliquer avec des phrases de tous les jours.", True, "Avec nos mots."),
             ("Le robot peut deviner ce que l'on veut dire.", False, "Il exécute seulement des instructions précises."),
             ("Dans Scratch, les instructions sont des blocs que l'on emboîte.", True, "Les uns sous les autres."),
             ("L'ordre des instructions ne change rien.", False, "Il change le trajet.")],
            ["Langage naturel = langue de tous les jours.", "Pense à une recette : l'ordre compte.", "Pour la justification : cherche « ne devine rien »."],
            J("Quelle phrase de la fiche explique pourquoi « va par là » ne marche pas ?", P_PRECIS, [P_NATUREL, P_INSTR, P_CODER], pos=1)),
        "second": vf(
            "Vérifie ces affirmations, puis choisis la phrase de la fiche qui distingue algorithme et programme.",
            [("Un algorithme et un programme, c'est exactement la même chose.", False, "Le programme écrit l'algorithme pour la machine."),
             ("Trois quarts de tour à droite ont le même effet qu'un quart de tour à gauche.", True, "Le robot regarde du même côté."),
             ("Une instruction peut commander plusieurs actions à la fois.", False, "Une instruction, une action précise."),
             ("Le robot exécute les instructions une par une.", True, "Dans l'ordre.")],
            ["L'algorithme, ce sont les étapes ; le programme, leur écriture pour la machine.", "Dessine les quarts de tour.", "Pour la justification : cherche « langage que la machine comprend »."],
            J("Quelle phrase de la fiche distingue algorithme et programme ?", P_ALGO, [P_BLOCS, P_PROG, P_PRECIS], pos=2)),
    }
    d["e1-4"] = {
        "lieutenant": qcm(
            "Réponds au quiz de Maëlle, puis choisis la phrase de la fiche qui définit un programme.",
            [("Quelle phrase traduit « avancer, tourner à gauche, avancer, avancer » ?", ["fais deux pas, puis tourne vers ta gauche", "fais un pas, tourne vers ta gauche, puis fais deux pas", "tourne vers ta gauche et fais trois pas", "fais trois pas tout droit"], 1, "Dans l'ordre."),
             ("Que fait « tourner à droite, tourner à droite » ?", ["avancer de deux cases", "un demi-tour sur place", "rien", "aller sur la case de droite"], 1, "Deux quarts de tour."),
             ("Comment traduire « prends la pièce juste devant toi » ?", ["ramasser, avancer", "avancer, ramasser", "tourner à droite, ramasser", "avancer, déposer"], 1, "D'abord aller sur la case.")],
            ["Lis les instructions dans l'ordre.", "Deux quarts de tour = un demi-tour.", "Pour la justification : cherche « suite d'instructions »."],
            J("Quelle phrase de la fiche définit un programme ?", P_PROG, [P_ALGO, P_INSTR, P_BLOCS], pos=0)),
        "second": qcm(
            "Maëlle pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui parle des blocs de Scratch.",
            [("Pourquoi faut-il traduire un message avant de le donner à Boulon ?", ["parce que Boulon ne comprend que des instructions précises", "parce qu'il parle anglais", "pour aller plus vite", "parce que le message est trop court"], 0, "Il ne devine rien."),
             ("Quel programme fait revenir Boulon sur sa case, en regardant dans l'autre sens ?", ["avancer, tourner à droite, avancer", "avancer, tourner à droite, tourner à droite, avancer", "tourner à droite, avancer, avancer", "avancer, avancer"], 1, "Un pas, demi-tour, un pas."),
             ("Qu'est-ce qu'un algorithme ?", ["un robot", "la suite des étapes pour résoudre un problème", "un capteur", "une panne"], 1, "Le programme l'écrit pour la machine.")],
            ["Le robot exécute, il ne devine pas.", "Un demi-tour = deux quarts de tour.", "Pour la justification : cherche « emboîte »."],
            J("Quelle phrase de la fiche parle des blocs de Scratch ?", P_BLOCS, [P_ALGO, P_PROG, P_CODER], pos=3)),
    }
    return d
