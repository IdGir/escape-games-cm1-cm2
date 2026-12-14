"""Salle 2 « L'entrepôt quadrillé » : grades mousse, lieutenant, second (fiche : Exécuter une séquence sur un quadrillage).
Toutes les arrivées sont calculées par le simulateur (programmation-robot/tests/donnees/robot.py)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "programmation-robot", "tests", "donnees"))
from fiches import *
from robot import executer, grille, carte_prog, compact, texte_prog
from scenes import A, D, G, R, av, E22_SVG, E22_OPTS, E22_BONNE, E22_CIBLE, E22_OBS, E24_SVG, E24_PROG, E24_ARR

FICHE = "« Exécuter une séquence sur un quadrillage »"
NOTE = "<p class='question-doc'>Boulon est le carré bleu ; sa flèche montre la direction dans laquelle il regarde.</p>"


def _plan(titre, depart, direction, progs, ordre_reperes, trop, cols=2, obstacles=()):
    arr = {k: executer(p, depart, direction, obstacles=obstacles) for k, p in progs.items()}
    assert all(a[3] is None for a in arr.values()), arr
    assert len({a[0] for a in arr.values()}) == len(arr)
    cartes = "<div style='text-align:center'>" + "".join(carte_prog(f"Programme {k}", progs[k]) for k in sorted(progs)) + "</div>"
    svg = grille(titre, depart, direction, obstacles=obstacles, reperes=[arr[k][0] for k in ordre_reperes])
    return {"type": "plan", "titre": titre, "colonnes": cols,
            "cases": [{"libelle": f"Repère {i + 1}", "reponse": f"arrivée du programme {k}"} for i, k in enumerate(ordre_reperes)],
            "etiquettes": [f"arrivée du programme {k}" for k in sorted(progs)] + trop}, cartes + svg


def donnees(svg, bloc=None):
    d = {}
    pm, sm = _plan("L'entrepôt de Karim", "A5", "N", {"A": av(2), "B": [D] + av(2), "C": [A, D, A]}, ["B", "C", "A"], [], cols=3)
    pm.update(consigne="Boulon part de A5 et regarde vers le haut. Suis chaque programme avec ton doigt, puis place chaque étiquette sur le repère où il arrive." + NOTE + sm,
              indices=["Ouvre la fiche " + FICHE + ".", "Pose ton doigt sur A5.", "Après « tourner à droite », Boulon regarde vers la droite."])
    pl, sl = _plan("L'entrepôt de Karim", "A5", "N",
                   {"A": av(2), "B": [A, D] + av(3), "C": [D] + av(4) + [G] + av(2), "D": av(4) + [D] + av(2), "E": av(3) + [D, A, D, A]},
                   ["E", "C", "A", "D", "B"], ["la case de départ", "la borne de recharge"])
    pl.update(consigne="Boulon part de A5 et regarde vers le haut. Exécute chaque programme à la main et place chaque étiquette sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui explique ce qu'il faut connaître avant de commencer." + NOTE + sl,
              indices=["Note la case après chaque instruction.", "Le programme E fait deux quarts de tour à droite.", "Pour la justification : cherche « case de départ »."],
              justification=J("Quelle phrase de la fiche dit ce qu'il faut connaître avant d'exécuter un programme ?", Q_DEPART, [Q_GRILLE, Q_MAIN, Q_SEQUENCE], pos=2))
    ps, ss = _plan("L'entrepôt de Karim", "C3", "E",
                   {"A": [A, G, A], "B": [G, G] + av(2), "C": [D, A, D, A], "D": [G, A, A, G, A], "E": [D] + av(2) + [G] + av(2)},
                   ["C", "E", "B", "D", "A"], ["la case de départ", "la borne de recharge", "la caisse rouge"])
    ps.update(consigne="Cette fois, Boulon part du centre, en C3, et regarde vers la droite. Exécute chaque programme et place chaque étiquette (trois sont en trop), puis choisis la phrase de la fiche sur l'ordre des instructions." + NOTE + ss,
              indices=["Attention : au départ, Boulon regarde vers la droite.", "Deux quarts de tour à gauche = demi-tour.", "Pour la justification : cherche « l'ordre des instructions compte »."],
              justification=J("Quelle phrase de la fiche dit que l'ordre des instructions compte ?", Q_ORDRE, [Q_SEQUENCE, Q_DIRECTION, Q_MAIN], pos=1))
    d["e2-1"] = {"mousse": pm, "lieutenant": pl, "second": ps}

    opts = [compact(p) for p in E22_OPTS]
    d["e2-2"] = {
        "mousse": qcm(
            "Boulon part de B5 et regarde vers le haut. Il doit aller sur l'étoile sans toucher les caisses." + NOTE + E22_SVG,
            [("Quel programme amène Boulon sur l'étoile ?", opts, E22_BONNE, "Il contourne les caisses."),
             ("Boulon regarde vers le haut. Il tourne à droite. Vers où regarde-t-il ?", ["vers le haut", "vers la droite", "vers le bas"], 1, "Un quart de tour vers la droite.")],
            ["Ouvre la fiche " + FICHE + ".", "Teste chaque programme avec ton doigt.", "Un programme qui touche une caisse est faux."]),
        "lieutenant": qcm(
            "Boulon part de B5 et regarde vers le haut. Réponds aux questions de Karim, puis choisis la phrase de la fiche sur les obstacles." + NOTE + E22_SVG,
            [("Quel programme amène Boulon sur l'étoile sans toucher de caisse ?", opts, E22_BONNE, "Il contourne les caisses."),
             ("Où est bloqué le programme « avancer ×3, tourner à droite, avancer ×2 » ?", ["devant la caisse de B3", "devant la caisse de D4", "contre le mur du haut", "il n'est pas bloqué"], 0, "Au deuxième pas."),
             ("Après « tourner à droite, tourner à droite, tourner à droite », Boulon qui regardait vers le haut regarde :", ["vers le haut", "vers la droite", "vers le bas", "vers la gauche"], 3, "Trois quarts de tour.")],
            ["Note la case et la direction après chaque instruction.", "Les caisses sont en B3 et D4.", "Pour la justification : cherche « bloqué »."],
            J("Quelle phrase de la fiche parle des obstacles ?", Q_OBSTACLE, [Q_PLUSIEURS, Q_ORDRE, Q_DEPART], pos=0)),
        "second": qcm(
            "Boulon part de B5 et regarde vers le haut. Karim te pose des questions plus difficiles. Réponds, puis choisis la phrase de la fiche qui parle du programme le plus court." + NOTE + E22_SVG,
            [("Quel programme amène Boulon sur l'étoile sans toucher de caisse ?", opts, E22_BONNE, "Il contourne les caisses."),
             ("Où arrive Boulon avec « tourner à droite, avancer ×2, tourner à gauche, avancer ×3 » ?", ["il est bloqué devant la caisse de D4", "en D2", "en D3", "en C2"], 0, "Après D5, il monte et bute sur D4."),
             ("Le programme juste a 8 instructions. Lequel va aussi sur l'étoile ?", ["avancer, tourner à droite, avancer ×2, tourner à gauche, avancer ×2", "avancer ×3, tourner à droite, avancer ×2", "avancer, tourner à droite, avancer, tourner à gauche, avancer ×2, tourner à droite, avancer", "tourner à droite, avancer ×2"], 2, "C'est le même programme écrit autrement.")],
            ["Dessine le trajet de chaque programme.", "« avancer ×2 » = « avancer, avancer ».", "Pour la justification : cherche « le plus court »."],
            J("Quelle phrase de la fiche parle du programme le plus court ?", Q_PLUSIEURS, [Q_OBSTACLE, Q_SEQUENCE, Q_ORDRE], pos=3)),
    }
    assert executer([D, A, A, G, A, A, A], "B5", "N", obstacles=E22_OBS)[3] == "obstacle"
    assert executer([A, D, A, G, A, A, D, A], "B5", "N", obstacles=E22_OBS)[0] == E22_CIBLE

    sv_m = grille("Le chemin vers l'étoile", "A1", "E", cible="C1")
    assert executer(av(2), "A1", "E")[0] == "C1"
    sv_l = grille("Le chemin vers l'étoile", "A5", "N", obstacles=["B4", "D3"], cible="E1")
    assert executer(av(3) + [D] + av(4) + [G] + av(1), "A5", "N", obstacles=["B4", "D3"])[0] == "E1"
    obs_s = ["B4", "D2", "E4"]
    sv_s = grille("Le chemin vers l'étoile", "A5", "E", obstacles=obs_s, cible="F1")
    assert executer(av(2) + [G] + av(4) + [D] + av(3), "A5", "E", obstacles=obs_s)[0:4:3] == ("F1", None)
    d["e2-3"] = {
        "mousse": trous(
            "Boulon part de A1 et regarde vers la droite. Complète le programme pour aller sur l'étoile." + sv_m,
            "Avancer de [[2]] cases.", ["2", "4"],
            ["Ouvre la fiche " + FICHE + ".", "Compte les cases de A1 à l'étoile.", "Ne compte pas la case de départ."]),
        "lieutenant": trous(
            "Boulon part de A5 et regarde vers le haut. Complète le programme, puis choisis la phrase de la fiche qui décrit une séquence." + sv_l,
            "Avancer de [[3]] cases, tourner à [[droite]], avancer de [[4]] cases, tourner à [[gauche]], puis avancer de [[1]] case.",
            ["3", "droite", "4", "gauche", "1", "2", "5"],
            ["Monte d'abord jusqu'à la ligne 2.", "Va vers la droite jusqu'à la colonne E.", "Pour la justification : cherche « l'une après l'autre »."],
            J("Quelle phrase de la fiche décrit une séquence ?", Q_SEQUENCE, [Q_MAIN, Q_ORDRE, Q_PLUSIEURS], pos=1)),
        "second": trous(
            "Boulon part de A5 et regarde vers la droite. Complète le programme qui contourne les caisses, puis choisis la phrase de la fiche sur l'exécution à la main." + sv_s,
            "Avancer de [[2]] cases, tourner à [[gauche]], avancer de [[4]] cases, tourner à [[droite]], puis avancer de [[3]] cases jusqu'à F1.",
            ["2", "gauche", "4", "droite", "3", "1", "5"],
            ["Au départ, Boulon regarde vers la droite.", "Pour monter, choisis une colonne sans caisse : la colonne C.", "Pour la justification : cherche « avec le doigt »."],
            J("Quelle phrase de la fiche explique comment exécuter un programme à la main ?", Q_MAIN, [Q_DEPART, Q_GRILLE, Q_DIRECTION], pos=2)),
    }
    pl24 = [A, A, D, A, A, A, G, A]
    a_l = executer(pl24, "A5", "N")[0]
    ps24 = [G, A, A, D, A, A, A, D, A, A]
    a_s = executer(ps24, "E5", "N")[0]
    d["e2-4"] = {
        "lieutenant": code(
            "Le cadenas du chariot s'ouvre avec la case d'arrivée de ce programme. Boulon part de A5 en regardant vers le haut. Trouve la case, puis choisis la phrase de la fiche qui explique comment on nomme une case." + carte_prog("Programme", pl24) + grille("Le chariot de Karim", "A5", "N"),
            [("Colonne (lettre)", a_l[0], 1), ("Ligne (nombre)", a_l[1:], 1, True)],
            ["Note la case après chaque « avancer ».", "Après « tourner à gauche », Boulon regarde de nouveau vers le haut.", "Pour la justification : cherche « une lettre »."],
            J("Quelle phrase de la fiche explique comment on nomme une case ?", Q_GRILLE, [Q_DEPART, Q_DIRECTION, Q_MAIN], pos=0)),
        "second": code(
            "Le cadenas s'ouvre avec la case d'arrivée de ce programme. Boulon part de E5 en regardant vers le haut. Trouve la case, puis choisis la phrase de la fiche sur le quart de tour à droite." + carte_prog("Programme", ps24) + grille("Le chariot de Karim", "E5", "N"),
            [("Colonne (lettre)", a_s[0], 1), ("Ligne (nombre)", a_s[1:], 1, True)],
            ["Après « tourner à gauche », Boulon regarde vers la gauche.", "Deux quarts de tour à droite le font finalement regarder vers la droite.", "Pour la justification : cherche « regardait vers le haut »."],
            J("Quelle phrase de la fiche décrit l'effet d'un quart de tour à droite ?", Q_DIRECTION, [Q_ORDRE, Q_GRILLE, Q_OBSTACLE], pos=3)),
    }
    return d
