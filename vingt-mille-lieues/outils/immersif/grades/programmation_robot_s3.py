"""Salle 3 « Le coin des jeux » : grades mousse, lieutenant, second (fiche : Les boucles : répéter pour raccourcir)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "programmation-robot", "tests", "donnees"))
from fiches import *
from robot import executer, texte_prog, deplier
from scenes import A, D, G, R, av

FICHE = "« Les boucles : répéter pour raccourcir »"


def paire(b):
    return (texte_prog(deplier([b])), texte_prog([b]))


def donnees(svg, bloc=None):
    d = {}
    d["e3-1"] = {
        "mousse": trous(
            "Lou trouve ce programme trop long : « avancer, avancer, avancer ». Complète la boucle.",
            "répéter [[3]] fois [ avancer ]", ["3", "4"],
            ["Ouvre la fiche " + FICHE + ".", "Compte les « avancer ».", "Il y en a trois."]),
        "lieutenant": trous(
            "Lou veut raccourcir « avancer, ramasser, avancer, ramasser, avancer, ramasser, avancer, ramasser ». Complète la boucle, puis choisis la phrase de la fiche qui dit quand utiliser une boucle.",
            "répéter [[4]] fois [ [[avancer]], [[ramasser]] ]", ["4", "avancer", "ramasser", "8", "déposer", "2"],
            ["Le motif a deux instructions.", "Compte combien de fois il revient.", "Pour la justification : cherche « revient plusieurs fois »."],
            J("Quelle phrase de la fiche dit quand on peut utiliser une boucle ?", B_REPET, [B_COURT, B_BOUCLE, B_CARRE], pos=0)),
        "second": trous(
            "Lou veut raccourcir « avancer, avancer, tourner à gauche, avancer, avancer, tourner à gauche, avancer, avancer, tourner à gauche, avancer, avancer, tourner à gauche, sauter ». Complète, puis choisis la phrase de la fiche sur ce qui est après la boucle.",
            "répéter [[4]] fois [ avancer, avancer, [[tourner à gauche]] ], puis [[sauter]] une seule fois.",
            ["4", "tourner à gauche", "sauter", "3", "tourner à droite", "12"],
            ["Le motif a trois instructions.", "« sauter » n'est pas dans le motif.", "Pour la justification : cherche « une seule fois »."],
            J("Quelle phrase de la fiche explique ce qui se passe après la boucle ?", B_INTERIEUR, [B_BOUCLE, B_COMPTER, B_REPET], pos=2)),
    }
    d["e3-2"] = {
        "mousse": ordre(
            "Remets dans l'ordre la méthode de Lou pour écrire une boucle.",
            ["repérer ce qui se répète", "compter combien de fois", "écrire la boucle"],
            ["Ouvre la fiche " + FICHE + ".", "D'abord, on regarde.", "On écrit à la fin."]),
        "lieutenant": ordre(
            "Remets la méthode de Lou dans l'ordre, puis choisis la phrase de la fiche qui explique comment trouver le nombre de répétitions.",
            ["repérer le motif qui se répète", "compter combien de fois il revient", "écrire « répéter … fois » avec ce nombre", "placer le motif à l'intérieur de la boucle", "tester le nouveau programme"],
            ["Repérer, compter, écrire, placer…", "On teste toujours à la fin.", "Pour la justification : cherche « on compte »."],
            J("Quelle phrase de la fiche explique comment trouver le nombre de répétitions ?", B_COMPTER, [B_REPET, B_INTERIEUR, B_BOUCLE], pos=1)),
        "second": ordre(
            "Lou exécute « avancer, répéter 3 fois [tourner à droite, ramasser], déposer ». Remets les actions de Boulon dans l'ordre où il les fait, puis choisis la phrase de la fiche sur la boucle.",
            [("avancer", "1 fois"), ("tourner à droite puis ramasser", "1re répétition"), ("tourner à droite puis ramasser, encore", "2e répétition"),
             ("tourner à droite puis ramasser, une dernière fois", "3e répétition"), ("déposer", "après la boucle")],
            ["Ce qui est avant la boucle passe en premier.", "La boucle se répète 3 fois.", "Pour la justification : cherche « 4 fois de suite »."],
            J("Quelle phrase de la fiche explique ce que fait une boucle ?", B_BOUCLE, [B_COURT, B_REPET, B_TOUJOURS], pos=3)),
    }
    d["e3-3"] = {
        "mousse": assoc(
            "Relie chaque programme long au programme court qui fait la même chose.",
            [paire(R(2, [A])), paire(R(3, [A])), paire(R(2, [D]))],
            ["Ouvre la fiche " + FICHE + ".", "Compte les instructions.", "Regarde aussi le nom de l'instruction."]),
        "lieutenant": assoc(
            "Relie chaque programme long au programme court, puis choisis la phrase de la fiche qui dit pourquoi une boucle est utile.",
            [paire(R(4, [A])), paire(R(2, [A, A, D])), paire(R(3, [D])), paire(R(2, [A, "ramasser", A, "déposer"]))],
            ["Découpe chaque programme long en morceaux identiques.", "Compte les morceaux.", "Pour la justification : cherche « plus court »."],
            J("Quelle phrase de la fiche dit pourquoi une boucle est utile ?", B_COURT, [B_BOUCLE, B_REPET, B_COMPTER], pos=2)),
        "second": assoc(
            "Relie chaque programme long au programme court qui fait exactement la même chose, puis choisis la phrase de la fiche sur les objets qui répètent sans fin.",
            [paire(R(3, [A, A, G])), paire(R(2, [A, D, A, G])), paire(R(4, [G, A])), paire(R(2, [A, A, A, D])), paire(R(3, [A, "ramasser"]))],
            ["Les motifs se ressemblent : lis-les jusqu'au bout.", "Compte les répétitions de chaque motif.", "Pour la justification : cherche « feu tricolore »."],
            J("Quelle phrase de la fiche parle d'un objet qui répète le même cycle sans s'arrêter ?", B_TOUJOURS, [B_CARRE, B_COURT, B_BOUCLE], pos=0)),
    }
    progs_l = [R(4, [A, D]), R(4, [D, A]), R(4, [A, A, G]), R(2, [A, D])]
    progs_s = [R(4, [A, A, D]), R(2, [A, D, A, D]), R(4, [G, A, A]), R(3, [A, A, D])]
    rl = [executer([p], "C3", "N")[0] for p in progs_l]
    rs = [executer([p], "C3", "N")[0] for p in progs_s]
    assert rl[:3] == ["C3"] * 3 and rl[3] != "C3" and rs[:3] == ["C3"] * 3 and rs[3] != "C3", (rl, rs)
    d["e3-4"] = {
        "lieutenant": intrus(
            "Le lutin part de C3 en regardant vers le haut. Trois programmes le ramènent à son départ en faisant le tour d'un carré. Trouve l'intrus, puis choisis la phrase de la fiche sur le carré.",
            [(texte_prog([p]), i == 3) for i, p in enumerate(progs_l)],
            ["Un carré a 4 côtés.", "Tourner à gauche fait aussi un carré, dans l'autre sens.", "Pour la justification : cherche « tour d'un carré »."],
            J("Quelle phrase de la fiche explique comment faire le tour d'un carré ?", B_CARRE, [B_BOUCLE, B_INTERIEUR, B_TOUJOURS], pos=1)),
        "second": intrus(
            "Le lutin part de C3 en regardant vers le haut. Trois programmes le ramènent à son départ. Trouve celui qui ne l'y ramène pas, puis choisis la phrase de la fiche qui explique comment trouver le nombre de répétitions.",
            [(texte_prog([p]), i == 3) for i, p in enumerate(progs_s)],
            ["Exécute chaque programme sur un quadrillage.", "« répéter 2 fois [avancer, tourner à droite, avancer, tourner à droite] » contient 4 côtés.", "Pour la justification : cherche « on compte »."],
            J("Quelle phrase de la fiche explique comment trouver le nombre de répétitions ?", B_COMPTER, [B_COURT, B_REPET, B_INTERIEUR], pos=3)),
    }
    return d
