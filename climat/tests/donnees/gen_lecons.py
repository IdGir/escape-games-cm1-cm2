# -*- coding: utf-8 -*-
"""Génère climat/assets/data/lecons.json (5 leçons). Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
from schemas import echelle, climatogramme, DIJON, serre, chaine, agir
import fiches as F

BO = "Programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2), CM2, « La Terre, une planète active » : « Le climat local » ; progression de l'enseignant : année B, période 5"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, schema_titre, svg, sources):
    return {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
            "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
            "schema": {"titre": schema_titre, "svg": svg}, "sources": sources}


LECONS = [
    L("meteo", 1, "Météo ou climat ?",
      ["Distinguer la météo (le temps qu'il fait) et le climat (des moyennes sur de longues années)", "Connaître les instruments de mesure de la météo",
       "Définir le climat local", "CM2 : savoir que les normales sont calculées sur trente ans (1991-2020)"],
      "<h4>La météo</h4><p>La <b>météo</b>, c'est le <b>temps qu'il fait</b> aujourd'hui ou demain : la température, la pluie, le vent. On la mesure avec un <b>thermomètre</b>, un <b>pluviomètre</b> et un <b>anémomètre</b>.</p>"
      "<h4>Le climat</h4><p>Le <b>climat</b>, c'est le temps qu'il fait <b>en moyenne</b> dans une région pendant de <b>nombreuses années</b>. Météo-France calcule ces moyennes sur <b>trente ans</b>.</p>"
      "<h4>Ne pas confondre</h4><p>Une journée froide ou un été pluvieux, c'est la météo. Pour parler du climat, il faut des <b>moyennes</b> sur de longues années.</p>",
      F.html(F.LECON_METEO),
      [("météo", "le temps qu'il fait à un endroit pendant quelques heures ou quelques jours"), ("climat", "les conditions météorologiques moyennes d'une région sur de nombreuses années"),
       ("précipitations", "l'eau qui tombe du ciel : pluie, neige, grêle"), ("pluviomètre", "instrument qui mesure la quantité de pluie, en millimètres"),
       ("moyenne", "valeur obtenue en partageant le total en parts égales"), ("normale climatique", "moyenne calculée sur trente ans")],
      "Une question de durée", echelle(), BO + " ; Météo-France, « De nouvelles normales pour qualifier le climat en France »."),
    L("cheznous", 2, "Le climat de chez nous",
      ["Lire un climatogramme : températures et précipitations moyennes de chaque mois", "Décrire le climat local de Dijon",
       "Comparer le climat de Dijon avec celui d'un autre lieu", "CM2 : comparer trois lieux et calculer des écarts"],
      "<h4>Le climatogramme</h4><p>Un <b>climatogramme</b> montre la <b>température moyenne</b> de chaque mois (une courbe) et les <b>précipitations moyennes</b> (des barres).</p>"
      "<h4>À Dijon</h4><p>L'<b>hiver</b> est frais (janvier est le mois le plus froid) et l'<b>été</b> est chaud (juillet est le mois le plus chaud). Il <b>pleut tous les mois</b>.</p>"
      "<h4>Ailleurs en France</h4><p>Près de <b>Marseille</b>, il fait plus chaud et l'été est très sec. À <b>Brest</b>, au bord de l'océan, il pleut beaucoup plus et l'hiver est doux.</p>",
      F.html(F.LECON_CHEZNOUS),
      [("climatogramme", "graphique des températures et des précipitations moyennes de chaque mois"), ("climat local", "le climat d'une ville ou d'une petite région"),
       ("millimètre de pluie", "hauteur d'eau tombée : 1 mm, c'est 1 litre d'eau sur 1 mètre carré"), ("saison sèche", "période de l'année où il pleut très peu"),
       ("écart", "différence entre deux valeurs"), ("océanique", "influencé par la proximité de l'océan")],
      "Le climatogramme de Dijon", climatogramme(DIJON), BO + " ; Météo-France, fiches climatologiques 1991-2020 (Dijon-Longvic, Marignane, Brest-Guipavas)."),
    L("serre", 3, "L'effet de serre et le changement climatique",
      ["Savoir que l'effet de serre est un phénomène naturel et utile", "Citer des gaz à effet de serre",
       "Comprendre que les activités humaines renforcent l'effet de serre", "CM2 : nommer les sources des gaz (combustion, déforestation, élevage, engrais)"],
      "<h4>Un effet naturel</h4><p>Le <b>Soleil</b> chauffe la Terre. Des <b>gaz</b> de l'air retiennent une partie de la chaleur, comme la vitre d'une <b>serre</b>. Sans eux, la Terre serait <b>glacée</b>.</p>"
      "<h4>Ce que font les humains</h4><p>En brûlant du <b>pétrole</b>, du <b>gaz</b> et du <b>charbon</b>, les humains rejettent du <b>dioxyde de carbone</b>. L'effet de serre devient plus fort : la Terre se <b>réchauffe</b>.</p>"
      "<h4>Les scientifiques</h4><p>Les scientifiques du <b>GIEC</b> l'ont montré : ce sont les activités humaines qui réchauffent le climat.</p>",
      F.html(F.LECON_SERRE),
      [("atmosphère", "couche d'air qui entoure la Terre"), ("effet de serre", "réchauffement de la Terre par des gaz qui retiennent une partie de sa chaleur"),
       ("dioxyde de carbone", "gaz rejeté quand on brûle du pétrole, du gaz, du charbon ou du bois (CO2)"), ("méthane", "gaz à effet de serre produit notamment par l'élevage"),
       ("combustible fossile", "charbon, pétrole ou gaz, formés dans le sol pendant des millions d'années"), ("GIEC", "groupe de scientifiques du monde entier qui fait le point sur le climat")],
      "L'effet de serre", serre(5, avec_noms=True), BO + " ; GIEC, AR6, groupe I (2021) ; ministère de la Transition écologique, « Changement climatique : causes, effets et enjeux »."),
    L("consequences", 4, "Quelques conséquences du changement climatique",
      ["Décrire quelques conséquences du changement climatique récent", "Citer des exemples proches : chaleur, vendanges, glaciers",
       "Distinguer conséquences sur l'eau et sur le vivant", "CM2 : utiliser des valeurs datées et sourcées"],
      "<h4>Plus chaud</h4><p>En <b>France</b>, il fait plus chaud qu'au début du XXe siècle. Les <b>vagues de chaleur</b> sont plus fréquentes.</p>"
      "<h4>La glace et l'eau</h4><p>Les <b>glaciers</b> des montagnes fondent. Le <b>niveau de la mer</b> monte. Les <b>sécheresses</b> peuvent être plus fortes.</p>"
      "<h4>Le vivant</h4><p>En Bourgogne, on fait les <b>vendanges</b> plus tôt qu'autrefois. Des plantes <b>fleurissent</b> plus tôt, des oiseaux <b>migrent</b> à d'autres dates.</p>",
      F.html(F.LECON_CONSEQUENCES),
      [("canicule", "période de très fortes chaleurs, de jour comme de nuit"), ("sécheresse", "longue période avec trop peu d'eau"),
       ("glacier", "grande masse de glace qui se forme en montagne"), ("se dilater", "prendre plus de place en se réchauffant"),
       ("vendanges", "récolte du raisin"), ("incertitude", "marge d'erreur possible autour d'une mesure")],
      "Du réchauffement à la hausse du niveau de la mer", chaine(), BO + " ; SDES, Chiffres clés du climat, édition 2026 ; GIEC, AR6 (2021) ; ministère de la Transition écologique ; série des vendanges de Beaune (Labbé et al., 2019) ; Météo-France, fiche Dijon-Longvic."),
    L("agir", 5, "Atténuer ou s'adapter",
      ["Distinguer atténuer (agir sur la cause) et s'adapter (agir sur les conséquences)", "Citer des actions d'atténuation à la portée de la classe",
       "Citer des actions d'adaptation, en privilégiant les exemples locaux", "CM2 : connaître les grands postes de l'empreinte carbone (ADEME)"],
      "<h4>Deux façons d'agir</h4><p><b>Atténuer</b>, c'est rejeter <b>moins de gaz</b> à effet de serre. <b>S'adapter</b>, c'est se préparer à vivre avec un climat <b>plus chaud</b>.</p>"
      "<h4>Atténuer</h4><p>Je viens à l'école <b>à pied</b> ou <b>à vélo</b>. Je ne <b>gaspille</b> pas la nourriture. J'éteins la lumière. Je <b>répare</b> mes objets.</p>"
      "<h4>S'adapter</h4><p>On <b>plante des arbres</b> pour l'ombre, on <b>économise l'eau</b>, les agriculteurs choisissent des <b>cultures</b> qui supportent mieux la chaleur.</p>",
      F.html(F.LECON_AGIR),
      [("atténuer", "rendre moins fort ; ici, réduire les émissions de gaz à effet de serre"), ("s'adapter", "changer sa façon de faire pour vivre avec de nouvelles conditions"),
       ("émissions", "gaz rejetés dans l'air"), ("empreinte carbone", "quantité de gaz à effet de serre liée à notre façon de vivre"),
       ("végétaliser", "planter des arbres et des plantes"), ("ADEME", "Agence de la transition écologique, qui conseille l'État et les citoyens")],
      "Deux façons d'agir", agir(), BO + " ; ADEME, « Calculer son empreinte carbone » ; ministère de la Transition écologique, TRACC et PNACC-3."),
]


def main(dest):
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
