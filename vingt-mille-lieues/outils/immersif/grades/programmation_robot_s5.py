"""Salle 5 « La porte de l'atelier » : grades mousse, lieutenant, second (fiche : Tester et déboguer un programme)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "programmation-robot", "tests", "donnees"))
from fiches import *
from robot import executer, grille, carte_prog, compact, texte_prog, demarche
from scenes import A, D, G, R, av, E53_SVG, E53_OBS, E53_SORTIE, E51_SVG, E51_BUG, E51_SVG_CM2, E51_BUG_CM2

FICHE = "« Tester et déboguer un programme »"


def sort(p):
    r = executer(p, "A5", "N", obstacles=E53_OBS)
    return r[0] == E53_SORTIE and r[3] is None


def donnees(svg, bloc=None):
    d = {}
    # lieutenant : instruction oubliée
    bug_l = [A, A, D] + av(4) + [G] + av(2)
    assert not sort(bug_l) and sort([A, A, D] + av(5) + [G] + av(2))
    # second : deux programmes à comparer
    bug_s = [D, R(4, [A]), G, R(4, [A])]
    assert not sort(bug_s) and sort([D, R(5, [A]), G, R(4, [A])])
    d["e5-1"] = {
        "mousse": qcm(
            "Boulon devait aller sur l'étoile, mais il s'est cogné au mur. Il part de A5 en regardant vers le haut." + carte_prog("Programme de Boulon", E51_BUG) + E51_SVG,
            [("Quelle instruction est fausse ?", ["l'instruction 1 (avancer)", "l'instruction 3 (tourner à gauche)", "l'instruction 5 (avancer)"], 1, "Il fallait tourner à droite."),
             ("Comment appelle-t-on une erreur dans un programme ?", ["un bug", "une boucle", "un capteur"], 0, "Corriger un bug, c'est déboguer.")],
            ["Ouvre la fiche " + FICHE + ".", "Suis le programme avec ton doigt.", "L'étoile est à droite de Boulon."]),
        "lieutenant": qcm(
            "Boulon devait sortir par la case SORTIE, mais il s'est cogné à une caisse. Il part de A5 en regardant vers le haut. Trouve l'erreur, puis choisis la phrase de la fiche sur la méthode pour trouver une erreur." + carte_prog("Programme de Boulon", bug_l) + E53_SVG,
            [("Où Boulon s'arrête-t-il ?", ["en E3, bloqué par la caisse de E2", "en F1", "en E1", "en A3"], 0, "Il tourne une colonne trop tôt et bute sur la caisse."),
             ("Quelle est l'erreur ?", ["une instruction « avancer » oubliée avant « tourner à gauche »", "une instruction « avancer » en trop au début", "il faut tourner à droite à la fin", "il manque « ramasser »"], 0, "Il faut 5 pas vers la droite."),
             ("Quel type d'erreur est-ce ?", ["une instruction oubliée", "une mauvaise direction", "une boucle en trop", "une condition fausse"], 0, "Un pas manque.")],
            ["Exécute le programme pas à pas.", "De A à F, il y a 5 pas.", "Pour la justification : cherche « instruction par instruction »."],
            J("Quelle phrase de la fiche explique comment trouver l'erreur ?", D_LIGNE, [D_TESTER, D_ESSAI, D_ERREURS], pos=2)),
        "second": qcm(
            "Boulon part de A5 en regardant vers le haut. Ce programme devait le faire sortir. Trouve l'erreur, puis choisis la phrase de la fiche qui liste les erreurs fréquentes." + carte_prog("Programme de Boulon", bug_s) + E53_SVG,
            [("Où Boulon s'arrête-t-il ?", ["en E3, bloqué par la caisse de E2", "en F1", "en E5", "en E1"], 0, "La première boucle le mène en E5 ; en montant, il bute sur la caisse de E2."),
             ("Quelle correction le fait sortir ?", ["répéter 5 fois dans la première boucle", "répéter 5 fois dans la deuxième boucle", "tourner à droite au lieu de tourner à gauche", "ajouter « avancer » au tout début"], 0, "5 pas de A à F."),
             ("Avec « ajouter « avancer » au tout début », que se passerait-il ?", ["Boulon sortirait", "Boulon heurterait la caisse de B4", "Boulon arriverait en F2", "rien ne changerait"], 1, "Il serait en A4, puis irait vers la droite en B4.")],
            ["Déplie chaque boucle.", "La deuxième boucle est juste : de la ligne 5 à la ligne 1, 4 pas.", "Pour la justification : cherche « les plus fréquentes »."],
            J("Quelle phrase de la fiche liste les erreurs les plus fréquentes ?", D_ERREURS, [D_LIGNE, D_BUG, D_DEBOGUER], pos=1)),
    }
    assert executer([A, D, R(4, [A]), G, R(4, [A])], "A5", "N", obstacles=E53_OBS)[3] == "obstacle"
    assert executer(bug_l, "A5", "N", obstacles=E53_OBS)[0] == "E3" and executer(bug_s, "A5", "N", obstacles=E53_OBS)[0] == "E3"
    d["e5-2"] = {
        "mousse": ordre(
            "Remets dans l'ordre ce que l'on fait quand un programme ne marche pas.",
            ["tester", "trouver l'erreur", "corriger"],
            ["Ouvre la fiche " + FICHE + ".", "On ne trouve pas d'erreur sans tester.", "On corrige en dernier."]),
        "lieutenant": ordre(
            "Remets la démarche par essai et erreur dans l'ordre, puis choisis la phrase de la fiche qui la décrit." + demarche(),
            ["écrire le programme", "le tester sur le robot", "observer et noter où il s'écarte du trajet prévu", "repérer la première instruction fausse", "corriger, puis tester à nouveau jusqu'à la réussite"],
            ["Tout commence par un programme écrit.", "Observer vient juste après tester.", "Pour la justification : cherche « essai et erreur »."],
            J("Quelle phrase de la fiche décrit la démarche par essai et erreur ?", D_ESSAI, [D_LIGNE, D_VALIDER, D_TESTER], pos=0)),
        "second": ordre(
            "Le programme de sortie a déjà été corrigé une fois. Remets dans l'ordre ce que fait l'équipe jusqu'à le déclarer valide, puis choisis la phrase de la fiche qui dit quand un programme est validé.",
            ["tester le programme corrigé", "observer que Boulon sort bien", "refaire l'essai depuis la case de départ", "constater que Boulon sort à chaque essai", "déclarer le programme validé"],
            ["Un seul essai réussi ne suffit pas.", "On recommence depuis le départ.", "Pour la justification : cherche « à chaque essai »."],
            J("Quelle phrase de la fiche dit quand un programme est validé ?", D_VALIDER, [D_ESSAI, D_TESTER, D_PLUSIEURS], pos=3)),
    }
    p1, p2, b1, p3 = av(2) + [D] + av(5) + [G] + av(2), [D] + av(5) + [G] + av(4), av(3), [R(2, [A]), D, R(5, [A]), G, R(2, [A])]
    q1, q2 = [D, R(5, [A]), D, R(4, [A])], [R(2, [A]), D, R(4, [A]), G, R(2, [A])]
    q3 = [D, R(3, [A]), G, R(4, [A])]
    assert sort(p1) and sort(p2) and sort(p3) and not sort(b1) and not sort(q1) and not sort(q2) and not sort(q3)
    d["e5-3"] = {
        "mousse": tri(
            "Boulon part de A5 en regardant vers le haut. Ces programmes le font-ils sortir par la case SORTIE ?" + E53_SVG,
            [("sort", "Boulon sort"), ("non", "Boulon ne sort pas")],
            [(compact(p2), "sort"), (compact(b1), "non"), (compact(p1), "sort")],
            ["Ouvre la fiche " + FICHE + ".", "La caisse de A2 bloque le chemin tout droit.", "À la fin, Boulon doit être sur F1."]),
        "lieutenant": tri(
            "Trie ces programmes de sortie (départ A5, regard vers le haut), puis choisis la phrase de la fiche qui dit qu'il peut y avoir plusieurs programmes justes." + E53_SVG,
            [("sort", "Boulon sort"), ("non", "Boulon ne sort pas")],
            [(texte_prog(p3), "sort"), (texte_prog(q1), "non"), (compact(p2), "sort"), (texte_prog(q2), "non"), (compact(p1), "sort")],
            ["Déplie les boucles.", "Vérifie la direction après chaque quart de tour.", "Pour la justification : cherche « plusieurs programmes justes »."],
            J("Quelle phrase de la fiche dit qu'il peut exister plusieurs programmes justes ?", D_PLUSIEURS, [D_VALIDER, D_ESSAI, D_BUG], pos=1)),
        "second": tri(
            "Trie ces programmes de sortie (départ A5, regard vers le haut), puis choisis la phrase de la fiche qui définit un bug." + E53_SVG,
            [("sort", "Boulon sort"), ("non", "Boulon ne sort pas")],
            [(texte_prog(p3), "sort"), (texte_prog(q1), "non"), (texte_prog(q3), "non"), (compact(p2), "sort"), (texte_prog(q2), "non"), (compact(p1), "sort")],
            ["Déplie chaque boucle et suis le trajet.", "Un programme qui s'arrête trop tôt ne sort pas.", "Pour la justification : cherche « une erreur dans un programme »."],
            J("Quelle phrase de la fiche définit un bug ?", D_BUG, [D_DEBOGUER, D_ERREURS, D_LIGNE], pos=2)),
    }
    d["e5-4"] = {
        "lieutenant": code(
            "La porte s'ouvre avec le programme de sortie le plus court : « tourner à droite, répéter … fois [avancer], tourner à gauche, répéter … fois [avancer] ». Trouve les deux nombres, puis choisis la phrase de la fiche qui nomme le fait de corriger." + E53_SVG,
            [("Première boucle", "5", 1, True), ("Deuxième boucle", "4", 1, True)],
            ["De la colonne A à la colonne F : combien de pas ?", "De la ligne 5 à la ligne 1 : combien de pas ?", "Pour la justification : cherche « s'appelle »."],
            J("Quelle phrase de la fiche nomme le fait de corriger un programme ?", D_DEBOGUER, [D_BUG, D_ESSAI, D_VALIDER], pos=1)),
        "second": code(
            "La porte demande trois nombres : les répétitions des deux boucles du programme le plus court (« tourner à droite, répéter … fois [avancer], tourner à gauche, répéter … fois [avancer] ») et le nombre d'instructions qu'il faudrait écrire SANS boucle. Puis choisis la phrase de la fiche sur le test." + E53_SVG,
            [("Première boucle", "5", 1, True), ("Deuxième boucle", "4", 1, True), ("Instructions sans boucle", "11", 2, True)],
            ["5 pas, puis 4 pas.", "Sans boucle : 5 + 4 « avancer » et 2 quarts de tour.", "Pour la justification : cherche « on le teste »."],
            J("Quelle phrase de la fiche explique comment vérifier un programme ?", D_TESTER, [D_VALIDER, D_LIGNE, D_PLUSIEURS], pos=0)),
    }
    return d
