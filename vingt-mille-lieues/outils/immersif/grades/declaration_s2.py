"""Salle 2 « Versailles, la salle du Jeu de paume » : grades mousse, lieutenant, second (fiche : les Lumières et les États généraux)."""
from aide import *
from declaration_commun import herite
from fiches import *

FICHE = "« Les Lumières et les États généraux »"


def donnees(svg, bloc):
    d = {}
    d["e2-1"] = {
        "mousse": assoc(
            "Étienne te montre deux livres de son député. Relie chaque philosophe à son idée.",
            [("Montesquieu", "séparer les pouvoirs"), ("Rousseau", "la loi doit dire la volonté du peuple")],
            ["Ouvre la fiche " + FICHE + ".", "Montesquieu ne veut pas qu'une seule personne ait tous les pouvoirs.", "Rousseau parle du peuple."]),
        "lieutenant": herite(bloc("e2-1", "timonier"), "association",
            "Relie chaque auteur à son livre et à son idée, puis choisis la phrase de la fiche qui parle de Montesquieu.",
            ["Montesquieu : De l'esprit des lois.", "Voltaire combat le fanatisme.", "Pour la justification : cherche « séparer les pouvoirs »."],
            J("Quelle phrase de la fiche parle de Montesquieu ?", B_MONTESQUIEU, [B_ROUSSEAU, B_LUMIERES, B_VOLTAIRE], pos=1)),
        "second": assoc(
            "Le député d'Étienne a souligné des phrases dans ses livres. Relie chaque idée au mot des Lumières qui la résume, puis choisis la phrase de la fiche qui dit ce que veulent les philosophes des Lumières.",
            [("« Que personne n'ait à la fois le pouvoir de faire les lois, de les exécuter et de juger. »", "la séparation des pouvoirs"),
             ("« La loi doit exprimer ce que veut tout le peuple. »", "la volonté générale"),
             ("« Chacun doit pouvoir croire ce qu'il veut sans être persécuté. »", "la tolérance"),
             ("« Il faut rassembler et partager toutes les connaissances. »", "l'Encyclopédie"),
             ("« Il faut juger par soi-même, avec sa raison. »", "les Lumières")],
            ["Montesquieu sépare les pouvoirs ; Rousseau parle de volonté générale.", "Voltaire défend la tolérance.", "Pour la justification : cherche « éclairer les esprits »."],
            J("Quelle phrase de la fiche dit ce que veulent les philosophes des Lumières ?", B_LUMIERES, [B_ENCYCLO, B_MONTESQUIEU, B_5MAI], pos=0)),
    }
    d["e2-2"] = {
        "mousse": ordre(
            "Les pages du journal d'Étienne sont mélangées. Remets-les dans l'ordre.",
            [("le roi réunit les États généraux à Versailles", "mai"), ("les députés du tiers état se disent Assemblée nationale", "juin"),
             ("les députés jurent au Jeu de paume", "juste après")],
            ["Ouvre la fiche " + FICHE + ".", "Mai vient avant juin.", "Le serment vient en dernier."]),
        "lieutenant": herite(bloc("e2-2", "timonier"), "ordre",
            "Remets les événements dans l'ordre chronologique, puis choisis la phrase de la fiche qui raconte le serment du Jeu de paume.",
            ["Les cahiers sont écrits avant la réunion.", "Le 17 juin précède le 20 juin.", "Pour la justification : cherche « salle du Jeu de paume »."],
            J("Quelle phrase de la fiche raconte le serment du Jeu de paume ?", B_20JUIN, [B_17JUIN, B_9JUILLET, B_5MAI], pos=2)),
        "second": ordre(
            "Étienne prépare une frise qui va des livres des Lumières à l'Assemblée constituante. Remets les six événements dans l'ordre chronologique, puis choisis la phrase de la fiche qui date l'ouverture des États généraux.",
            ["Montesquieu publie De l'esprit des lois", "le premier volume de l'Encyclopédie paraît", "Rousseau publie Du contrat social",
             "Louis XVI ouvre les États généraux à Versailles", "les députés prêtent le serment du Jeu de paume",
             "l'Assemblée se proclame Assemblée nationale constituante"],
            ["1748, puis 1751, puis 1762.", "Le 5 mai, puis le 20 juin, puis le 9 juillet 1789.", "Pour la justification : cherche « 1614 »."],
            J("Quelle phrase de la fiche date l'ouverture des États généraux ?", B_5MAI, [B_17JUIN, B_20JUIN, B_VOTE], pos=3)),
    }
    d["e2-3"] = {
        "mousse": vf(
            "On entend des rumeurs à Versailles. Vrai ou faux ?",
            [("Les États généraux se réunissent à Versailles.", True, "Ils s'ouvrent le 5 mai 1789."),
             ("Aux États généraux, il n'y a que des nobles.", False, "Il y a des députés des trois ordres."),
             ("Au Jeu de paume, les députés font une promesse.", True, "C'est un serment.")],
            ["Ouvre la fiche " + FICHE + ".", "Les trois ordres envoient des députés.", "Un serment est une promesse solennelle."]),
        "lieutenant": herite(bloc("e2-3", "timonier"), "vraifaux",
            "Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui explique le problème du vote par ordre.",
            ["Voter par ordre : une voix par ordre.", "Le Jeu de paume est à Versailles.", "Pour la justification : cherche « deux voix contre une »."],
            J("Quelle phrase de la fiche explique le problème du vote par ordre ?", B_VOTE, [B_17JUIN, B_5MAI, B_LUMIERES], pos=0)),
        "second": vf(
            "Un journaliste pressé a écrit un article sur les États généraux. Étienne le corrige : pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui dit ce que font les députés le 17 juin.",
            [("Le tiers état a autant de députés que le clergé et la noblesse réunis.", True, "C'est le doublement du tiers."),
             ("Avec le vote par ordre, le nombre de députés du tiers état ne change rien au résultat.", True, "Chaque ordre n'a qu'une voix."),
             ("Le 17 juin 1789, ce sont les députés de la noblesse qui se proclament Assemblée nationale.", False, "Ce sont les députés du tiers état, rejoints par une partie du clergé."),
             ("En se disant Assemblée nationale, les députés affirment représenter toute la nation.", True, "Et plus seulement un ordre."),
             ("Le serment du Jeu de paume a lieu avant l'ouverture des États généraux.", False, "Il a lieu le 20 juin, après l'ouverture du 5 mai.")],
            ["Pense au vote par ordre : une voix par ordre.", "Le tiers état est rejoint par une partie du clergé.", "Pour la justification : cherche « représenter la nation »."],
            J("Quelle phrase de la fiche dit ce que font les députés le 17 juin ?", B_17JUIN, [B_20JUIN, B_VOTE, B_9JUILLET], pos=1)),
    }
    d["e2-4"] = {
        "lieutenant": herite(bloc("e2-4", "timonier"), "code",
            "Trouve les deux codes du cadenas de la malle, puis choisis la phrase de la fiche qui donne la date de la dernière réunion.",
            ["Cherche la date dans la fiche des États généraux.", "Calcule 1789 − 1614.", "Pour la justification : cherche « depuis 1614 »."],
            J("Quelle phrase de la fiche donne la date de la dernière réunion des États généraux ?", B_5MAI, [B_9JUILLET, B_VOTE, B_ENCYCLO], pos=2)),
        "second": code(
            "La malle a un second cadenas. Étienne a noté : « Premier code : le nombre d'années entre De l'esprit des lois de Montesquieu et l'ouverture des États généraux. Second code : le nombre d'années entre Du contrat social de Rousseau et cette même ouverture. » Trouve les deux codes, puis choisis la phrase de la fiche qui date le livre de Rousseau.",
            [("Années entre De l'esprit des lois et 1789", "41", 2, True), ("Années entre Du contrat social et 1789", "27", 2, True)],
            ["De l'esprit des lois : 1748 ; Du contrat social : 1762.", "Calcule 1789 − 1748, puis 1789 − 1762.", "Pour la justification : cherche « volonté générale »."],
            J("Quelle phrase de la fiche date le livre de Rousseau ?", B_ROUSSEAU, [B_MONTESQUIEU, B_VOLTAIRE, B_ENCYCLO], pos=0)),
    }
    return d
