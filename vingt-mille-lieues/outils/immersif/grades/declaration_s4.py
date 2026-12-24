"""Salle 4 « La salle de l'Assemblée et la nuit du 4 août » : grades mousse, lieutenant, second (fiche : la nuit du 4 août)."""
from aide import *
from declaration_commun import herite
from fiches import *

FICHE = "« La nuit du 4 août et la fin de la monarchie absolue »"
AVANT_APRES = [("avant", "avant le 4 août"), ("apres", "après le 4 août")]


def donnees(svg, bloc):
    d = {}
    d["e4-1"] = {
        "mousse": tri(
            "Basile a mélangé ses notes. Range chaque phrase : avant ou après la nuit du 4 août ?", AVANT_APRES,
            [("Les nobles ont des privilèges.", "avant"), ("Les privilèges sont supprimés.", "apres"), ("Tout le monde paie l'impôt.", "apres")],
            ["Ouvre la fiche " + FICHE + ".", "Supprimer les privilèges, c'est le 4 août.", "Avant, les nobles avaient des avantages."]),
        "lieutenant": herite(bloc("e4-1", "timonier"), "tri",
            "Range chaque phrase avant ou après la nuit du 4 août, puis choisis la phrase de la fiche qui parle des emplois.",
            ["Les villes et les provinces avaient aussi des privilèges.", "Après, la naissance ne compte plus pour les emplois.", "Pour la justification : cherche « quelle que soit leur naissance »."],
            J("Quelle phrase de la fiche parle des emplois ?", D_EMPLOIS, [D_IMPOT, D_ANCIEN, D_NUIT], pos=3)),
        "second": tri(
            "Basile prépare un tableau en trois colonnes pour les nouveaux députés. Range chaque phrase, puis choisis la phrase de la fiche qui dit que tous doivent payer l'impôt.",
            [("avant", "avant l'été 1789"), ("ete", "pendant l'été 1789"), ("apres", "après le 4 août 1789")],
            [("Le roi gouverne seul, en monarque absolu.", "avant"), ("Le clergé et la noblesse échappent à la taille.", "avant"),
             ("Des paysans inquiets s'en prennent aux papiers des seigneurs.", "ete"), ("La Grande Peur agite les campagnes.", "ete"),
             ("Tous les Français doivent payer l'impôt.", "apres"), ("La souveraineté appartient à la nation.", "apres"),
             ("Tous les citoyens peuvent obtenir tous les emplois.", "apres")],
            ["Monarchie absolue et privilèges : avant.", "La Grande Peur, c'est l'été 1789.", "Pour la justification : cherche « tous les Français doivent payer »."],
            J("Quelle phrase de la fiche dit que tous les Français doivent payer l'impôt ?", D_IMPOT, [D_EMPLOIS, D_NOBLES, D_NATION], pos=0)),
    }
    d["e4-2"] = {
        "mousse": vf(
            "Basile raconte la nuit du 4 août. Vrai ou faux ?",
            [("Les députés votent la fin des privilèges.", True, "C'est l'abolition des privilèges."),
             ("Cela se passe en plein jour, au marché.", False, "Cela se passe la nuit, dans la salle de l'Assemblée."),
             ("Après, tout le monde paie l'impôt.", True, "Il n'y a plus de privilèges.")],
            ["Ouvre la fiche " + FICHE + ".", "On parle de la « nuit » du 4 août.", "Abolir, c'est supprimer."]),
        "lieutenant": herite(bloc("e4-2", "timonier"), "vraifaux",
            "Pour chaque phrase du compte rendu, choisis vrai ou faux, puis choisis la phrase de la fiche qui dit qui propose les premiers d'abandonner les privilèges.",
            ["Les premiers à proposer sont des nobles.", "La Grande Peur : l'été 1789.", "Pour la justification : cherche « députés de la noblesse »."],
            J("Quelle phrase de la fiche dit qui propose les premiers de renoncer aux privilèges ?", D_NOBLES, [D_NUIT, D_GRANDEPEUR, D_ANCIEN], pos=0)),
        "second": vf(
            "Basile a trouvé un pamphlet plein d'erreurs sur la nuit du 4 août. Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui décrit la Grande Peur.",
            [("La Grande Peur pousse les députés à agir vite pour calmer les campagnes.", True, "Les paysans s'en prennent aux châteaux et aux papiers des seigneurs."),
             ("Seuls les privilèges de la noblesse sont abolis ; ceux du clergé restent.", False, "Les privilèges du clergé, de la noblesse, des provinces et des villes disparaissent."),
             ("Après le 4 août, la naissance ne décide plus de l'emploi que l'on peut obtenir.", True, "Tous les citoyens peuvent obtenir tous les emplois."),
             ("Après le 4 août, le roi décide toujours seul des lois.", False, "La souveraineté appartient désormais à la nation."),
             ("La première constitution est achevée en 1791.", True, "Deux ans après 1789.")],
            ["Les provinces et les villes perdent aussi leurs privilèges.", "Souveraineté nationale : le pouvoir à la nation.", "Pour la justification : cherche « châteaux »."],
            J("Quelle phrase de la fiche décrit la Grande Peur ?", D_GRANDEPEUR, [D_NUIT, D_IMPOT, D_CONSTITUTION], pos=2)),
    }
    d["e4-3"] = {
        "mousse": assoc(
            "Basile t'apprend deux mots difficiles. Relie chaque mot à son sens.",
            [("un privilège", "un avantage réservé à certains"), ("abolir", "supprimer")],
            ["Ouvre la fiche " + FICHE + ".", "Un privilège est un avantage.", "Abolir, c'est faire disparaître."]),
        "lieutenant": herite(bloc("e4-3", "timonier"), "association",
            "Relie chaque expression à sa définition, puis choisis la phrase de la fiche qui parle de la souveraineté.",
            ["Absolu : le roi décide seul.", "Souveraineté : qui détient le pouvoir.", "Pour la justification : cherche « souveraineté »."],
            J("Quelle phrase de la fiche parle de la souveraineté ?", D_NATION, [D_ANCIEN, D_CONSTITUTION, D_NUIT], pos=0)),
        "second": assoc(
            "Basile relie chaque changement de 1789 à ce qui existait avant. Associe chaque « avant » à son « après », puis choisis la phrase de la fiche qui dit que la société d'ordres disparaît.",
            [("le roi gouverne seul", "la souveraineté appartient à la nation"), ("le clergé et la noblesse échappent à la taille", "tous les Français paient l'impôt"),
             ("certains emplois sont réservés aux nobles", "tous les citoyens peuvent obtenir tous les emplois"),
             ("la société est divisée en trois ordres", "la société d'ordres disparaît"), ("pas de texte qui fixe les règles du pouvoir", "l'Assemblée prépare une constitution")],
            ["Un « avant » et un « après » parlent de la même chose.", "La constitution fixe les règles du pouvoir.", "Pour la justification : cherche « Ancien Régime »."],
            J("Quelle phrase de la fiche dit que la société d'ordres disparaît ?", D_ANCIEN, [D_NATION, D_EMPLOIS, D_IMPOT], pos=3)),
    }
    d["e4-4"] = {
        "lieutenant": herite(bloc("e4-4", "timonier"), "qcm",
            "Réponds aux questions de l'examen, puis choisis la phrase de la fiche qui parle de la constitution.",
            ["Monarchie absolue : le roi décide seul.", "La constitution est achevée deux ans après 1789.", "Pour la justification : cherche « 1791 »."],
            J("Quelle phrase de la fiche parle de la constitution ?", D_CONSTITUTION, [D_NATION, D_NUIT, D_ANCIEN], pos=1)),
        "second": qcm(
            "Basile pose les questions les plus difficiles de l'examen. Réponds, puis choisis la phrase de la fiche qui date l'abolition des privilèges.",
            [("Pourquoi dit-on que le 4 août 1789 met fin à l'Ancien Régime ?", ["parce que la société d'ordres et les privilèges disparaissent", "parce que le roi s'enfuit", "parce que Paris devient la capitale", "parce que la Bastille est prise"], 0, "L'Ancien Régime reposait sur les ordres et les privilèges."),
             ("Un fils de paysan peut-il devenir officier après le 4 août ?", ["oui, tous les emplois sont ouverts à tous les citoyens", "non, c'est réservé aux nobles", "seulement s'il est riche", "seulement s'il est curé"], 0, "La naissance ne compte plus."),
             ("Qui représente la nation ?", ["les députés", "le roi seul", "les seigneurs", "les évêques"], 0, "La nation est représentée par ses députés."),
             ("Qu'est-ce qui reste à faire après le 4 août ?", ["écrire une constitution", "rétablir les privilèges", "reconstruire la Bastille", "convoquer les États généraux"], 0, "Elle sera achevée en 1791.")],
            ["Ancien Régime : ordres et privilèges.", "Les emplois sont ouverts à tous.", "Pour la justification : cherche « nuit du 4 août 1789 »."],
            J("Quelle phrase de la fiche date l'abolition des privilèges ?", D_NUIT, [D_NOBLES, D_IMPOT, D_GRANDEPEUR], pos=2)),
    }
    return d
