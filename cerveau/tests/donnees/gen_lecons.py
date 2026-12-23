# -*- coding: utf-8 -*-
"""Génère cerveau/assets/data/lecons.json (5 leçons). Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
from schemas import tete, chaine, muller, projecteur, memoire
import fiches as F

BO = "Programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2), « Le cerveau : introduction à quelques grandes fonctions » ; progression de l'enseignant : année B, périodes 4 et 5"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, schema_titre, svg, sources):
    return {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
            "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
            "schema": {"titre": schema_titre, "svg": svg}, "sources": sources}


LECONS = [
    L("organe", 1, "Le cerveau, un organe",
      ["Localiser le cerveau dans la tête", "Savoir comment il est protégé", "Identifier le cerveau comme un organe impliqué dans de nombreuses fonctions",
       "CM2 : connaître les neurones, la moelle épinière, le cervelet ; savoir que l'on utilise tout son cerveau"],
      "<h4>Où se trouve le cerveau ?</h4><p>Le <b>cerveau</b> est un <b>organe</b> situé dans la <b>tête</b>. Il est protégé par les os du <b>crâne</b>. Il est relié au reste du corps par la <b>moelle épinière</b> et les <b>nerfs</b>.</p>"
      "<h4>À quoi sert-il ?</h4><p>Le cerveau sert à <b>percevoir</b> (voir, entendre, sentir), à <b>bouger</b>, à <b>parler</b>, à <b>apprendre</b>, à <b>se souvenir</b>, à ressentir des <b>émotions</b> et à <b>rêver</b>.</p>"
      "<h4>Le protéger</h4><p>On utilise <b>tout</b> son cerveau. Pour le protéger, on porte un <b>casque</b> à vélo, en trottinette ou en roller.</p>",
      F.html(F.LECON_ORGANE),
      [("organe", "partie du corps qui a un rôle précis"), ("crâne", "boîte en os qui entoure et protège le cerveau"),
       ("neurone", "cellule nerveuse, qui transmet des messages"), ("moelle épinière", "cordon nerveux qui descend dans le dos et relie le cerveau au corps"),
       ("cervelet", "partie sous l'arrière du cerveau, qui aide à garder l'équilibre"), ("fonction", "rôle, ce que fait un organe")],
      "La tête vue de profil", tete(5, avec_noms=True), BO + " ; Institut du Cerveau, « À la découverte du cerveau »."),
    L("sens", 2, "Percevoir : les sens et le cerveau",
      ["Connaître les cinq sens et leurs organes", "Comprendre que les organes des sens captent des informations",
       "Savoir que les messages vont au cerveau par les nerfs et que c'est le cerveau qui perçoit", "CM2 : décrire le chemin stimulus, récepteurs, nerf, cerveau, réponse"],
      "<h4>Cinq sens, cinq organes</h4><p>Nous avons <b>cinq sens</b> : la <b>vue</b> (l'œil), l'<b>ouïe</b> (l'oreille), le <b>toucher</b> (la peau), le <b>goût</b> (la langue) et l'<b>odorat</b> (le nez).</p>"
      "<h4>Le message va au cerveau</h4><p>Les organes des sens <b>captent</b> la lumière, les sons, le contact, les saveurs et les odeurs. Un <b>message</b> part le long d'un <b>nerf</b> jusqu'au <b>cerveau</b>. C'est le cerveau qui <b>perçoit</b>, puis il peut commander un <b>mouvement</b>.</p>"
      "<h4>Protéger ses sens</h4><p>On ne regarde jamais le Soleil en face ; on n'écoute pas de musique trop fort.</p>",
      F.html(F.LECON_SENS),
      [("sens", "capacité de percevoir le monde : vue, ouïe, toucher, goût, odorat"), ("récepteur", "partie d'un organe des sens qui capte une information"),
       ("nerf", "cordon qui transporte les messages nerveux"), ("message nerveux", "signal qui voyage dans les nerfs"),
       ("percevoir", "prendre conscience de ce que captent les sens"), ("stimulus", "ce qui déclenche un message : une lumière, un son, un contact")],
      "Du stimulus à la réponse", chaine(), BO + " ; Institut du Cerveau, « À la découverte du cerveau »."),
    L("illusions", 3, "Illusions : le cerveau interprète",
      ["Comprendre que le cerveau interprète les messages des sens", "Savoir ce qu'est une illusion et la vérifier par une mesure",
       "Connaître quelques illusions (traits, cinéma, eau tiède)", "CM2 : connaître la tache aveugle et les figures ambiguës"],
      "<h4>Le cerveau interprète</h4><p>Le cerveau ne fait pas que recevoir : il <b>interprète</b>. Parfois, il se trompe : c'est une <b>illusion</b>. Deux traits de même longueur peuvent paraître différents.</p>"
      "<h4>Vérifier par la mesure</h4><p>Pour savoir ce qui est vrai, on <b>mesure</b> avec une règle, un thermomètre ou une balance. Les illusions trompent <b>tout le monde</b>.</p>"
      "<h4>D'autres illusions</h4><p>Au <b>cinéma</b>, des images fixes qui défilent vite semblent bouger. La même eau <b>tiède</b> peut paraître chaude à une main et froide à l'autre.</p>",
      F.html(F.LECON_ILLUSIONS),
      [("illusion", "perception différente de la réalité mesurée"), ("interpréter", "donner un sens à ce que l'on perçoit"),
       ("tache aveugle", "endroit de l'œil sans récepteurs, où part le nerf optique"), ("nerf optique", "nerf qui relie l'œil au cerveau"),
       ("figure ambiguë", "image que l'on peut voir de deux façons"), ("mesurer", "trouver une valeur avec un instrument")],
      "Deux traits de même longueur", muller(6, 6, "Les deux traits mesurent 6 cm"), BO + " ; Fondation La main à la pâte, « Les écrans, le cerveau… et l'enfant »."),
    L("attention", 4, "L'attention et ses stratégies",
      ["Comprendre que l'attention choisit une information", "Savoir que l'attention a des limites",
       "Repérer ce qui distrait", "Déterminer des stratégies pour focaliser son attention sur une tâche"],
      "<h4>Choisir une information</h4><p>L'<b>attention</b> est comme un <b>projecteur</b> : elle éclaire une information et laisse les autres dans l'ombre. On ne peut pas bien faire <b>deux tâches difficiles</b> en même temps.</p>"
      "<h4>Ce qui distrait</h4><p>Les <b>bruits</b>, les <b>écrans</b> et les <b>notifications</b> attirent l'attention.</p>"
      "<h4>Bien se concentrer</h4><p>Je sais <b>ce que je dois faire</b>. Je <b>range</b> mon bureau et j'éteins l'écran. Je fais <b>une seule tâche</b> à la fois. Si je suis distrait, je <b>reviens</b> à ma tâche.</p>",
      F.html(F.LECON_ATTENTION),
      [("attention", "capacité du cerveau à choisir une information"), ("se concentrer", "garder son attention sur une tâche"),
       ("distraction", "ce qui détourne l'attention"), ("automatique", "qui se fait tout seul, sans y penser"),
       ("stratégie", "manière de s'organiser pour réussir"), ("notification", "message qui s'affiche sur un écran")],
      "L'attention, comme un projecteur", projecteur(), BO + " ; Fondation La main à la pâte, « L'attention et ses limites » ; S. Dehaene, Collège de France."),
    L("memoire", 5, "Mémoriser : des stratégies pour retenir",
      ["Distinguer mémoire à court terme et mémoire à long terme", "Savoir que l'attention est nécessaire pour mémoriser",
       "Connaître des stratégies : regrouper, associer, se tester, espacer, dormir", "CM2 : expliquer le rôle du sommeil et de la répétition espacée"],
      "<h4>Deux mémoires</h4><p>La <b>mémoire à court terme</b> garde une information quelques instants. La <b>mémoire à long terme</b> garde des souvenirs pendant des années. Pour retenir, il faut d'abord <b>faire attention</b>.</p>"
      "<h4>Des astuces</h4><p>Je <b>regroupe</b> (06 12 34). J'<b>associe</b> à une image ou à une histoire. Je me <b>teste</b> sans regarder. Je <b>révise</b> plusieurs jours différents.</p>"
      "<h4>Dormir</h4><p>Pendant le <b>sommeil</b>, le cerveau range ce que j'ai appris. Oublier est <b>normal</b> : je reviens sur la leçon pour la garder.</p>",
      F.html(F.LECON_MEMOIRE),
      [("mémoire", "capacité à garder et retrouver des informations"), ("court terme", "pour quelques instants"), ("long terme", "pour longtemps, des années"),
       ("consolider", "rendre un souvenir plus solide"), ("réviser", "revenir sur ce que l'on a appris"), ("associer", "relier une information à une autre")],
      "Le chemin d'une information dans la mémoire", memoire(), BO + " ; S. Dehaene, Collège de France (les quatre piliers de l'apprentissage) ; Fondation La main à la pâte."),
]


def main(dest):
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
