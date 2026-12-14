# -*- coding: utf-8 -*-
"""Scènes (quadrillages, programmes) du « Robot de l'atelier ». Toutes les réponses sont calculées par robot.executer()
et vérifiées ici par des assertions : lancer « python scenes.py » après toute modification."""
from robot import executer, grille, carte_prog, texte_prog, compact, deplier, case, nom

A, D, G = "avancer", "tourner à droite", "tourner à gauche"


def av(n):
    return [A] * n


def R(n, sous):
    return ("répéter", n, sous)


# ---------------------------------------------------------------- Salle 2 : l'entrepôt (énigme 2-1, plan)
E21_DEPART, E21_DIR = "A5", "N"
E21_PROGS = {"A": av(2),
             "B": [A, D] + av(3),
             "C": [D] + av(4) + [G] + av(2),
             "D": av(4) + [D] + av(2),
             "E": av(3) + [D, A, D, A]}
E21_ARR = {k: executer(p, E21_DEPART, E21_DIR)[0] for k, p in E21_PROGS.items()}
assert all(executer(p, E21_DEPART, E21_DIR)[3] is None for p in E21_PROGS.values())
assert len(set(E21_ARR.values())) == 5
E21_ORDRE_CM1 = ["C", "A", "B"]                # repère 1 = arrivée de C, etc.
E21_ORDRE_CM2 = ["D", "B", "E", "A", "C"]


def e21_svg(lettres, avec_noms=False):
    return grille("L'entrepôt de Karim : où arrive Boulon ?", E21_DEPART, E21_DIR, reperes=[E21_ARR[k] for k in lettres],
                  noms=[f"arrivée {k}" for k in lettres] if avec_noms else None)


def e21_progs(lettres):
    return "<div style='text-align:center'>" + "".join(carte_prog(f"Programme {k}", E21_PROGS[k]) for k in sorted(lettres)) + "</div>"


# ---------------------------------------------------------------- Salle 2 : l'étoile entre les caisses (énigme 2-2, qcm)
E22_DEPART, E22_DIR, E22_OBS, E22_CIBLE = "B5", "N", ["B3", "D4"], "D2"
E22_OPTS = [av(3) + [D] + av(2),
            [A, D, A, G, A, A, D, A],
            [D] + av(2) + [G] + av(3),
            [A, D] + av(2) + [G] + av(2)]
E22_BONNE = 1
_r = [executer(p, E22_DEPART, E22_DIR, obstacles=E22_OBS) for p in E22_OPTS]
assert [i for i, x in enumerate(_r) if x[0] == E22_CIBLE and x[3] is None] == [E22_BONNE], _r
E22_SVG = grille("Les caisses de l'entrepôt", E22_DEPART, E22_DIR, obstacles=E22_OBS, cible=E22_CIBLE)

# ---------------------------------------------------------------- Salle 2 : compléter un trajet (énigme 2-3, trous)
assert executer(av(3) + [D] + av(2), "A1", "E")[0] == "D3"
E23_SVG_CM1 = grille("Le chemin vers l'étoile", "A1", "E", cible="D3")
E23_OBS_CM2 = ["B4", "D3"]
assert executer(av(3) + [D] + av(4) + [G] + av(1), "A5", "N", obstacles=E23_OBS_CM2)[0:4:3] == ("E1", None)
E23_SVG_CM2 = grille("Le chemin vers l'étoile", "A5", "N", obstacles=E23_OBS_CM2, cible="E1")

# ---------------------------------------------------------------- Salle 2 : le chariot (énigme 2-4, code)
E24_PROG = [A, A, G, A, A, D, A]
E24_ARR = executer(E24_PROG, "C5", "N")[0]
assert E24_ARR == "A2"
E24_SVG = grille("Le chariot de Karim", "C5", "N")

# ---------------------------------------------------------------- Salle 3 : boucles (énigmes 3-1, 3-3, 3-4)
E33_CM1 = [R(3, [A]), R(2, [D]), R(3, [A, "ramasser"])]
E33_CM2 = [R(4, [A]), R(2, [A, A, D]), R(3, [D]), R(2, [A, "ramasser", A, "déposer"]), R(4, [A, G])]
E33_PAIRES_CM1 = [(texte_prog(deplier([b])), texte_prog([b])) for b in E33_CM1]
E33_PAIRES_CM2 = [(texte_prog(deplier([b])), texte_prog([b])) for b in E33_CM2]
E34_DEPART = "C3"
E34_PROGS = [R(4, [A, D]), R(4, [A, A, G]), R(4, [D, A]), R(3, [A, D])]
_r = [executer([p], E34_DEPART, "N")[0] for p in E34_PROGS]
assert _r[:3] == [E34_DEPART] * 3 and _r[3] != E34_DEPART, _r
E34_CARTES = [(texte_prog([p]), i == 3) for i, p in enumerate(E34_PROGS)]

# ---------------------------------------------------------------- Salle 5 : le bug (énigme 5-1, qcm)
E51_CIBLE = "C3"
E51_JUSTE = av(2) + [D] + av(2)
E51_BUG = av(2) + [G] + av(2)
assert executer(E51_JUSTE, "A5", "N")[0] == E51_CIBLE
assert executer(E51_BUG, "A5", "N")[3] == "mur"
E51_SVG = grille("Le trajet raté de Boulon", "A5", "N", cible=E51_CIBLE)
E51_CIBLE_CM2 = "D1"
E51_BUG_CM2 = [R(3, [A]), D, R(3, [A])]
E51_JUSTE_CM2 = [R(4, [A]), D, R(3, [A])]
assert executer(E51_JUSTE_CM2, "A5", "N")[0] == "D1"
assert executer(E51_BUG_CM2, "A5", "N")[0] == "D2"
assert executer([R(3, [A]), D, R(4, [A])], "A5", "N")[0] != "D1"
E51_SVG_CM2 = grille("Le trajet raté de Boulon", "A5", "N", cible=E51_CIBLE_CM2)

# ---------------------------------------------------------------- Salle 5 : la porte de sortie (énigmes 5-3, 5-4)
E53_OBS, E53_SORTIE = ["A2", "B4", "C2", "D4", "E2"], "F1"
E53_SVG = grille("Le labyrinthe de l'atelier", "A5", "N", obstacles=E53_OBS, sortie=E53_SORTIE)
P_SORT1 = av(2) + [D] + av(5) + [G] + av(2)
P_SORT2 = [D] + av(5) + [G] + av(4)
P_BLOQ1 = av(3)
P_PERDU = av(2) + [D] + av(5) + [D] + av(2)
P_SORT3 = [R(2, [A]), D, R(5, [A]), G, R(2, [A])]
P_BLOQ2 = [D, R(5, [A]), D, R(4, [A])]
P_PERDU2 = [R(2, [A]), D, R(4, [A]), G, R(2, [A])]


def sort(p):
    r = executer(p, "A5", "N", obstacles=E53_OBS)
    return r[0] == E53_SORTIE and r[3] is None


assert sort(P_SORT1) and sort(P_SORT2) and sort(P_SORT3)
assert not sort(P_BLOQ1) and not sort(P_PERDU) and not sort(P_BLOQ2) and not sort(P_PERDU2)
assert executer(P_BLOQ1, "A5", "N", obstacles=E53_OBS)[3] == "obstacle"
assert executer(P_BLOQ2, "A5", "N", obstacles=E53_OBS)[3] == "mur"
E53_CM1 = [(compact(P_SORT1), "sort"), (compact(P_BLOQ1), "non"), (compact(P_SORT2), "sort"), (compact(P_PERDU), "non")]
E53_CM2 = [(texte_prog(P_SORT3), "sort"), (texte_prog(P_BLOQ2), "non"), (compact(P_SORT2), "sort"), (compact(P_PERDU), "non"),
           (compact(P_SORT1), "sort"), (texte_prog(P_PERDU2), "non")]
E54_PROG = [D, R(5, [A]), G, R(4, [A])]
assert sort(E54_PROG)
E54_CASES = len(executer(E54_PROG, "A5", "N", obstacles=E53_OBS)[2]) - 1
assert E54_CASES == 9

if __name__ == "__main__":
    print("arrivées 2-1 :", E21_ARR, "; 2-4 :", E24_ARR, "; 5-4 cases :", E54_CASES)
    print("toutes les scènes sont vérifiées")
