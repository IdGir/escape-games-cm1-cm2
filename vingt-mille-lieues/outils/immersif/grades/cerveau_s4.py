"""Salle 4 « La salle du projecteur » : grades mousse, lieutenant, second (fiche : L'attention et ses stratégies)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cerveau", "tests", "donnees"))
from fiches import *
from schemas import stroop

FICHE = "« L'attention et ses stratégies »"


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": vf("Pour chaque phrase, choisis vrai ou faux.",
                     [("L'attention, c'est comme un projecteur : elle éclaire une chose à la fois.", True, "Le reste est dans l'ombre."),
                      ("Un écran allumé peut nous distraire.", True, "Il attire le regard."),
                      ("On peut faire deux choses difficiles en même temps sans se tromper.", False, "L'attention a des limites.")],
                     ["Ouvre la fiche " + FICHE + ".", "Un projecteur éclaire un seul endroit.", "Deux choses difficiles à la fois : c'est dur."]),
        "lieutenant": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui explique l'expérience du gorille invisible.",
                         [("Quand on compte des passes de ballon, on peut ne pas voir un gorille qui traverse l'image.", True, "Expérience de 1999."),
                          ("L'attention permet de choisir une information.", True, "Et de laisser les autres de côté."),
                          ("Les notifications aident à se concentrer.", False, "Elles distraient."),
                          ("On peut apprendre à remarquer qu'on est distrait.", True, "Faire attention à son attention.")],
                         ["Le gorille passe inaperçu quand on compte.", "Les notifications attirent l'attention.", "Pour la justification : cherche « inattendu »."],
                         J("Quelle phrase de la fiche explique l'expérience du gorille invisible ?", A_GORILLE, [A_CHOISIR, A_LIMITE, A_AUTO], pos=1)),
        "second": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui parle des limites de l'attention.",
                     [("Faire ses devoirs en regardant une série, c'est aussi efficace que sans écran.", False, "Deux tâches se gênent."),
                      ("Lire est automatique, au point de gêner quand on doit compter des mots.", True, "Effet de type Stroop."),
                      ("Ne pas voir le gorille prouve qu'on a de mauvais yeux.", False, "C'est l'attention, pas les yeux."),
                      ("Savoir précisément ce que l'on doit faire aide à se concentrer.", True, "Un objectif clair."),
                      ("Revenir à sa tâche après une distraction est une stratégie.", True, "Faire attention à son attention.")],
                     ["Deux tâches difficiles se gênent.", "Le gorille : une question d'attention.", "Pour la justification : cherche « deux tâches difficiles »."],
                     J("Quelle phrase de la fiche parle des limites de l'attention ?", A_LIMITE, [A_CHOISIR, A_DISTRACTION, A_UNE], pos=3)),
    }
    d["e4-2"] = {
        "mousse": tri("Range chaque carte : est-ce que cela aide à se concentrer, ou est-ce que cela distrait ?",
                      [("aide", "Cela m'aide"), ("distrait", "Cela me distrait")],
                      [("un bureau rangé", "aide"), ("la télévision allumée", "distrait"), ("un endroit calme", "aide")],
                      ["Ouvre la fiche " + FICHE + ".", "La télévision attire le regard.", "Le calme aide."]),
        "lieutenant": tri("Range chaque carte, puis choisis la phrase de la fiche qui dit comment éloigner ce qui distrait.",
                          [("aide", "Stratégie pour se concentrer"), ("distrait", "Source de distraction")],
                          [("se fixer un objectif précis", "aide"), ("éteindre l'écran", "aide"), ("faire une seule tâche à la fois", "aide"),
                           ("les notifications du téléphone", "distrait"), ("un bruit de chantier", "distrait")],
                          ["Un objectif précis aide.", "Un bruit distrait.", "Pour la justification : cherche « bureau rangé »."],
                          J("Quelle phrase de la fiche dit comment éloigner ce qui distrait ?", A_RANGER, [A_OBJECTIF, A_UNE, A_DISTRACTION], pos=2)),
        "second": tri("Range chaque situation dans l'étape de la méthode qui lui correspond, puis choisis la phrase de la fiche sur la façon de faire ses tâches.",
                      [("avant", "Avant de commencer"), ("pendant", "Pendant le travail")],
                      [("je lis la consigne pour savoir ce que je dois faire", "avant"), ("j'éteins l'écran et je range mon bureau", "avant"),
                       ("je fais une seule tâche à la fois", "pendant"), ("je remarque que je rêvasse et je reviens à ma tâche", "pendant"), ("je termine un exercice avant de passer au suivant", "pendant")],
                      ["Avant : préparer son espace et son objectif.", "Pendant : rester sur sa tâche.", "Pour la justification : cherche « une seule tâche »."],
                      J("Quelle phrase de la fiche dit comment enchaîner ses tâches ?", A_UNE, [A_OBJECTIF, A_RANGER, A_ENTRAINER], pos=0)),
    }
    d["e4-3"] = {
        "mousse": code("Compte combien de mots sont écrits sur chaque ligne (attention, les mots essaient de te tromper)." + stroop([("deux", 3), ("un", 2)]),
                       [("Ligne 1", "3", 1), ("Ligne 2", "2", 1)],
                       ["Ouvre la fiche " + FICHE + ".", "Ne lis pas : compte.", "Pose ton doigt sur chaque mot."]),
        "lieutenant": code("Compte les mots de chaque ligne, puis choisis la phrase de la fiche qui explique pourquoi c'est difficile." + stroop([("quatre", 2), ("un", 4), ("trois", 1), ("deux", 3)]),
                           [("Ligne 1", "2", 1), ("Ligne 2", "4", 1), ("Ligne 3", "1", 1), ("Ligne 4", "3", 1)],
                           ["Compte avec ton doigt.", "Le mot écrit ne dit pas la réponse.", "Pour la justification : cherche « automatique »."],
                           J("Quelle phrase de la fiche explique pourquoi il est difficile de compter ces mots ?", A_AUTO, [A_LIMITE, A_GORILLE, A_CHOISIR], pos=2)),
        "second": code("Compte les mots de chaque ligne, puis additionne les cinq nombres. Choisis enfin la phrase de la fiche qui dit à quoi sert l'attention." + stroop([("cinq", 3), ("deux", 4), ("quatre", 2), ("trois", 5), ("un", 1)]),
                       [("Ligne 1", "3", 1), ("Ligne 2", "4", 1), ("Ligne 3", "2", 1), ("Ligne 4", "5", 1), ("Ligne 5", "1", 1), ("Total", "15", 2)],
                       ["Compte, ne lis pas.", "3 + 4 + 2 + 5 + 1.", "Pour la justification : cherche « choisir une information »."],
                       J("Quelle phrase de la fiche dit à quoi sert l'attention ?", A_CHOISIR, [A_AUTO, A_LIMITE, A_ENTRAINER], pos=1)),
    }
    d["e4-4"] = {
        "lieutenant": qcm("Réponds aux questions de Jade, puis choisis la phrase de la fiche qui dit par quoi commencer pour se concentrer.",
                          [("À quoi sert l'attention ?", ["à choisir une information", "à dormir", "à digérer", "à voir dans le noir"], 0, "Comme un projecteur."),
                           ("Que faire avant de commencer un exercice ?", ["allumer la télévision", "savoir précisément ce que l'on doit faire", "regarder son téléphone", "bavarder"], 1, "Un objectif clair."),
                           ("Que faire quand on remarque qu'on est distrait ?", ["abandonner", "changer d'exercice", "revenir à sa tâche", "partir"], 2, "Faire attention à son attention."),
                           ("Qu'est-ce qui attire le plus l'attention ?", ["un mur blanc", "un écran avec des notifications", "un crayon", "une gomme"], 1, "Les écrans captent l'attention.")],
                          ["Choisir une information.", "Revenir à sa tâche.", "Pour la justification : cherche « précisément »."],
                          J("Quelle phrase de la fiche dit par quoi commencer pour se concentrer ?", A_OBJECTIF, [A_RANGER, A_UNE, A_CHOISIR], pos=0)),
        "second": qcm("Jade pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui parle des distractions.",
                      [("Léa apprend sa leçon en répondant à des messages. Pourquoi retient-elle mal ?", ["deux tâches se gênent", "la leçon est trop courte", "elle a de mauvais yeux", "il fait trop chaud"], 0, "L'attention a des limites."),
                       ("Pourquoi beaucoup de spectateurs ne voient-ils pas le gorille ?", ["ils sont concentrés sur les passes", "le gorille est invisible", "ils ferment les yeux", "l'écran est trop petit"], 0, "L'attention choisit."),
                       ("Quel plan est le meilleur pour faire ses devoirs ?", ["téléphone à côté, télé allumée", "un objectif, un bureau rangé, une tâche à la fois", "tout en même temps, très vite", "en marchant dans la rue"], 1, "Les trois stratégies de la fiche."),
                       ("Peut-on entraîner son attention ?", ["non, jamais", "oui, en remarquant quand on est distrait et en revenant à sa tâche", "seulement les adultes", "seulement la nuit"], 1, "Faire attention à son attention.")],
                      ["Deux tâches se gênent.", "Le gorille : attention sélective.", "Pour la justification : cherche « notifications »."],
                      J("Quelle phrase de la fiche parle de ce qui nous distrait ?", A_DISTRACTION, [A_LIMITE, A_RANGER, A_GORILLE], pos=3)),
    }
    return d
