# -*- coding: utf-8 -*-
"""Génère programmation-robot/assets/data/lecons.json (5 leçons). Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
import fiches as F
from robot import grille, executer, capteurs, demarche, carte_prog
from scenes import A, D, G, R, av

BO = "Programme de sciences et technologie du cycle 3 (2026), « Programmation d'objets techniques — Algorithmes et programmation » ; progression de l'enseignant : année B, période 4"
LAMAP = "Fondation La main à la pâte, « 1, 2, 3… codez ! »"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, schema_titre, svg, sources, document=None):
    l = {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
         "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
         "schema": {"titre": schema_titre, "svg": svg}}
    if document:
        l["document"] = document
    l["sources"] = sources
    return l


P1 = [A, A, D, A, "ramasser"]
CH1 = executer(P1, "B4", "N")[2]
P2 = av(2) + [D] + av(3)
CH2 = executer(P2, "A5", "N")[2]
P3 = [R(4, [A, A, D])]
CH3 = executer(P3, "B4", "N")[2]

LECONS = [
    L("lire", 1, "Lire et écrire un programme",
      ["Savoir qu'un programme est une suite d'instructions exécutées dans l'ordre", "Associer chaque instruction à son effet sur le robot",
       "Traduire un programme simple en langage naturel, et l'inverse", "CM2 : distinguer algorithme et programme"],
      "<h4>Des instructions dans l'ordre</h4><p>Un <b>programme</b> est une suite d'<b>instructions</b>. Le robot les exécute <b>une par une</b>, dans l'ordre. Chaque instruction commande une seule action : <b>avancer</b> d'une case, <b>tourner à droite</b> ou <b>tourner à gauche</b> (un quart de tour sur place), <b>ramasser</b> ou <b>déposer</b> un objet.</p>"
      "<h4>Traduire</h4><p>Lire un programme avec des phrases de tous les jours, c'est le traduire en <b>langage naturel</b>. Par exemple, « avancer, avancer, tourner à droite » se lit : « fais deux pas, puis tourne vers ta droite ».</p>"
      "<h4>Être précis</h4><p>Le robot ne devine rien : « va par là » ne veut rien dire pour lui. Il faut des instructions précises.</p>",
      F.html(F.LECON_LIRE),
      [("programme", "suite d'instructions qu'un objet technique exécute"), ("instruction", "ordre qui commande une seule action"),
       ("exécuter", "faire ce que dit une instruction"), ("langage naturel", "la langue que nous parlons tous les jours"),
       ("quart de tour", "rotation qui fait regarder le robot sur le côté"), ("algorithme", "suite des étapes pour résoudre un problème")],
      "Programme « avancer, avancer, tourner à droite, avancer, ramasser »",
      grille("Le trajet du programme", "B4", "N", chemin=CH1, cible="C2"),
      BO + " ; " + LAMAP + " ; Eduscol."),
    L("sequences", 2, "Exécuter une séquence sur un quadrillage",
      ["Repérer une case par une lettre et un nombre", "Connaître la case de départ et la direction du robot",
       "Exécuter un programme à la main et prévoir l'arrivée du robot", "CM2 : comparer plusieurs programmes qui mènent au même endroit"],
      "<h4>Se repérer</h4><p>Sur un quadrillage, une case se nomme avec une <b>lettre</b> (la colonne) et un <b>nombre</b> (la ligne) : par exemple <b>C4</b>.</p>"
      "<h4>Exécuter à la main</h4><p>Pour savoir où va le robot, il faut connaître sa <b>case de départ</b> et la <b>direction</b> dans laquelle il regarde. Puis on suit les instructions <b>une par une</b> avec le doigt. L'<b>ordre</b> des instructions compte : tourner puis avancer ne mène pas au même endroit qu'avancer puis tourner.</p>"
      "<h4>Attention aux obstacles</h4><p>Si le robot avance contre une caisse ou un mur, il est bloqué. Le programme doit les contourner.</p>",
      F.html(F.LECON_SEQUENCES),
      [("quadrillage", "réseau de lignes qui forme des cases"), ("case", "un carré du quadrillage, repéré par une lettre et un nombre"),
       ("séquence", "suite d'instructions exécutées l'une après l'autre"), ("direction", "côté vers lequel le robot regarde"),
       ("trajet", "chemin suivi par le robot"), ("obstacle", "ce qui empêche le robot d'avancer")],
      "Programme « avancer ×2, tourner à droite, avancer ×3 » au départ de A5",
      grille("Exécuter un programme à la main", "A5", "N", chemin=CH2, cible="D3"),
      BO + " ; " + LAMAP + " ; programme de mathématiques du cycle 3 (repérage sur quadrillage)."),
    L("boucles", 3, "Les boucles : répéter pour raccourcir",
      ["Repérer un motif qui se répète dans un programme", "Utiliser la boucle « répéter … fois »",
       "Savoir qu'une boucle rend un programme plus court", "CM2 : distinguer ce qui est dans la boucle et ce qui est après"],
      "<h4>Repérer ce qui se répète</h4><p>Dans « avancer, avancer, avancer, avancer », la même instruction revient <b>4 fois</b>.</p>"
      "<h4>La boucle</h4><p>On peut l'écrire plus court avec une <b>boucle</b> : « <b>répéter 4 fois</b> [avancer] ». Les instructions placées dans la boucle sont exécutées 4 fois. Le programme est plus <b>court</b> et plus facile à lire.</p>"
      "<h4>Le carré</h4><p>Pour faire le tour d'un carré, le robot répète 4 fois : avancer, puis tourner à droite.</p>",
      F.html(F.LECON_BOUCLES),
      [("boucle", "partie d'un programme qui est répétée"), ("répéter", "refaire plusieurs fois la même chose"),
       ("motif", "groupe d'instructions qui revient à l'identique"), ("répétition", "chaque fois que la boucle est exécutée"),
       ("cycle", "suite d'étapes qui recommence toujours dans le même ordre"), ("lutin", "personnage que l'on programme dans un logiciel comme Scratch")],
      "Programme « répéter 4 fois [avancer, avancer, tourner à droite] »",
      grille("Une boucle qui fait un carré", "B4", "N", chemin=CH3),
      BO + " ; " + LAMAP + " ; Class'Code (Inria)."),
    L("conditions", 4, "Conditions et capteurs",
      ["Savoir à quoi sert un capteur", "Lire et écrire une condition « si … alors … sinon … »",
       "Reconnaître des objets de la vie courante qui réagissent grâce à un capteur", "CM2 : savoir que c'est le programme qui décide de l'action"],
      "<h4>Les capteurs</h4><p>Un <b>capteur</b> donne une information à l'objet : il fait sombre, un obstacle est proche, quelqu'un approche…</p>"
      "<h4>La condition</h4><p>Une <b>condition</b> s'écrit « <b>si</b> … <b>alors</b> … ». Par exemple : « si un obstacle est devant moi, alors je tourne à droite, <b>sinon</b> j'avance ». L'action est faite seulement si la condition est vraie.</p>"
      "<h4>Autour de nous</h4><p>L'<b>aspirateur robot</b> change de direction quand il rencontre un mur ; l'<b>éclairage de rue</b> s'allume quand il fait sombre ; la <b>porte automatique</b> s'ouvre quand quelqu'un approche.</p>",
      F.html(F.LECON_CONDITIONS),
      [("capteur", "organe qui donne une information sur ce qui entoure l'objet"), ("condition", "test qui peut être vrai ou faux"),
       ("si … alors", "l'action n'est faite que si la condition est vraie"), ("sinon", "l'autre action, quand la condition est fausse"),
       ("automatique", "qui fonctionne tout seul, sans qu'on le commande à chaque fois"), ("détecter", "remarquer la présence de quelque chose")],
      "Des objets qui réagissent grâce à un capteur", capteurs(5, avec_noms=True),
      BO + " ; Eduscol ; " + LAMAP + "."),
    L("deboguer", 5, "Tester et déboguer un programme",
      ["Savoir ce qu'est un bug", "Tester un programme et observer le comportement de l'objet",
       "Trouver et corriger une erreur", "CM2 : améliorer un programme par essai et erreur et le valider"],
      "<h4>Le bug</h4><p>Un <b>bug</b> est une erreur dans un programme : le robot ne fait pas ce que l'on voulait.</p>"
      "<h4>Trouver l'erreur</h4><p>On <b>teste</b> le programme et on <b>observe</b> le robot. Puis on suit les instructions une par une pour trouver la première qui est fausse : une instruction oubliée, une en trop, une mauvaise direction ou un mauvais nombre de répétitions.</p>"
      "<h4>Corriger</h4><p>On <b>corrige</b>, puis on teste à nouveau. Corriger un programme, c'est le <b>déboguer</b>.</p>",
      F.html(F.LECON_DEBOGUER),
      [("bug", "erreur dans un programme"), ("tester", "essayer le programme pour voir ce qu'il fait"),
       ("observer", "regarder attentivement ce que fait l'objet"), ("déboguer", "trouver et corriger les erreurs d'un programme"),
       ("essai et erreur", "démarche où l'on essaie, observe et corrige plusieurs fois"), ("valider", "constater que le programme fait bien ce qui était prévu")],
      "La démarche par essai et erreur", demarche(),
      BO + " ; " + LAMAP + " ; Eduscol.",
      document={"type": "texte", "titre": "Les erreurs les plus fréquentes",
                "contenu": "Une instruction oubliée ; une instruction en trop ; une mauvaise direction (tourner à gauche au lieu de tourner à droite) ; un mauvais nombre de répétitions dans une boucle ; une condition mal écrite.",
                "source": "Fondation La main à la pâte, « 1, 2, 3… codez ! »."}),
]


def main(dest):
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
