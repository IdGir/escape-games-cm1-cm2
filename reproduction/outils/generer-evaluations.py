#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Génère les évaluations imprimables du « Jardin de la vie » (jeu n°24, la reproduction des êtres vivants).

    python reproduction/outils/generer-evaluations.py

Écrit reproduction/assets/data/evaluations.json (format commun des jeux) et
reproduction/assets/data/evaluations-embarquees.js (copie lue en double-clic, file://).
Page d'impression : reproduction/evaluations-imprimables.html.
Tous les faits viennent des leçons du jeu (assets/data/lecons.json). Les documents marqués
« inventé pour le jeu » sont des carnets du jardin des Coteaux et de la ferme voisine, inventés.
Ni reproduction humaine, ni accouplement, ni mise bas décrits.
"""
import json, os
ICI = os.path.dirname(os.path.abspath(__file__))
JEU = os.path.dirname(ICI)

def q(texte, options, bonne): return {"q": texte, "options": options, "bonne": bonne, "pts": 1}
def vf(texte, rep): return {"q": texte, "type": "vf", "bonne": rep, "pts": 1}
def court(texte, rep): return {"q": texte, "type": "court", "rep": rep, "pts": 1}

EVAL = {
 "metadata": {
  "sujet": "La reproduction des êtres vivants : la fleur, la pollinisation, les graines et la germination, la fécondation chez les animaux, ovipares et vivipares",
  "niveaux": ["CM1", "CM2"],
  "programme": "Sciences et technologie, cycle 3 — « Les êtres vivants dans leur environnement » : CM1 « Reproduction, croissance et développement », « Unité et diversité du vivant » ; reproduction des plantes à fleurs en 6e (première approche) ; cycle de vie de la plante à fleurs (rappel du CE2) (programme 2026, BO n° 24 du 11 juin 2026). Progression de l'enseignant : année A, période 5. Repères en CM1, vocabulaire précis et durées en CM2.",
  "sources": "Leçons du jeu (assets/data/lecons.json) ; voir README.md et A-VERIFIER.md du jeu."
 },
 "quizz_final": {
  "CM1": [
   q("L'organe mâle de la fleur, qui fabrique le pollen, s'appelle...", ["le pistil", "l'étamine", "le pétale"], 1),
   q("Le transport du pollen d'une fleur à une autre s'appelle...", ["la pollinisation", "la germination", "l'éclosion"], 0),
   q("Pour germer, une graine a besoin...", ["de lumière et de sable", "de sel et de vent", "d'eau, d'air et de douceur"], 2),
   q("Chez la grenouille, la fécondation a lieu...", ["dans l'eau", "dans le corps de la femelle", "dans un nid"], 0),
   q("Un animal dont le petit grandit dans le ventre de sa mère est...", ["ovipare", "vivipare", "une larve"], 1)],
  "CM2": [
   q("La partie du pistil qui contient les ovules s'appelle...", ["le stigmate", "l'étamine", "l'ovaire"], 2),
   q("Après la fécondation, les ovules deviennent...", ["les graines", "les pétales", "le pollen"], 0),
   q("Les cellules reproductrices s'appellent...", ["les embryons", "les gamètes", "les larves"], 1),
   q("L'œuf de poule éclot après environ...", ["9 mois", "5 mois", "21 jours de couvaison"], 2),
   q("Une espèce est un ensemble d'êtres vivants...", ["qui peuvent se reproduire entre eux", "qui vivent au même endroit", "qui ont la même couleur"], 0)]
 },
 "fiches_preparatoires": [
  {"salle": 1, "titre": "La serre du botaniste — La fleur",
   "objectifs": ["Savoir que la fleur sert à la reproduction de la plante", "Nommer les pièces d'une fleur et distinguer organes mâles et femelles"],
   "vocabulaire": [{"mot": "étamine", "def": "organe mâle de la fleur, qui fabrique le pollen"}, {"mot": "pistil", "def": "organe femelle de la fleur, au centre"}, {"mot": "ovule", "def": "petite cellule cachée dans l'ovaire, qui deviendra une graine"}],
   "contexte": "Les sépales protègent le bouton, les pétales attirent les insectes. Les étamines fabriquent le pollen ; le pistil, au centre, contient les ovules."},
  {"salle": 2, "titre": "Le rucher — Pollinisation et fécondation",
   "objectifs": ["Définir la pollinisation", "Savoir que la fleur devient un fruit et les ovules des graines"],
   "vocabulaire": [{"mot": "pollinisation", "def": "transport du pollen des étamines au pistil"}, {"mot": "pollinisateur", "def": "animal qui transporte le pollen, comme l'abeille"}, {"mot": "fruit", "def": "ovaire transformé, qui contient les graines"}],
   "contexte": "Les abeilles viennent boire le nectar et transportent le pollen d'une fleur à l'autre. Le vent transporte le pollen du maïs. Après la fécondation, l'ovaire devient le fruit."},
  {"salle": 3, "titre": "Le potager de l'école — Graines et germination",
   "objectifs": ["Connaître des modes de dispersion des graines", "Connaître les besoins de la germination"],
   "vocabulaire": [{"mot": "dispersion", "def": "transport des graines loin de la plante mère"}, {"mot": "germination", "def": "moment où la graine se réveille et où la jeune plante sort"}, {"mot": "cycle de vie", "def": "suite des étapes de la vie d'un être vivant, qui recommence"}],
   "contexte": "Le vent emporte les graines du pissenlit, les animaux transportent les glands, l'eau emporte la noix de coco. Une graine germe avec de l'eau, de l'air et une température douce."},
  {"salle": 4, "titre": "La ferme des Coteaux — La fécondation chez les animaux",
   "objectifs": ["Définir la fécondation", "Distinguer fécondation interne et externe"],
   "vocabulaire": [{"mot": "fécondation", "def": "rencontre d'une cellule reproductrice mâle et d'une cellule reproductrice femelle"}, {"mot": "fécondation interne", "def": "fécondation dans le corps de la femelle"}, {"mot": "fécondation externe", "def": "fécondation hors du corps, dans l'eau"}],
   "contexte": "Il faut en général un mâle et une femelle de la même espèce. Chez la poule et la vache, la fécondation a lieu dans le corps de la femelle ; chez la grenouille et la truite, dans l'eau."},
  {"salle": 5, "titre": "La bergerie et la mare — Naître ou éclore",
   "objectifs": ["Distinguer ovipares et vivipares", "Savoir qu'un petit est de la même espèce que ses parents"],
   "vocabulaire": [{"mot": "ovipare", "def": "animal dont le petit se développe dans un œuf pondu"}, {"mot": "vivipare", "def": "animal dont le petit se développe dans le ventre de sa mère"}, {"mot": "espèce", "def": "ensemble d'êtres vivants qui peuvent se reproduire entre eux"}],
   "contexte": "Le poussin sort de l'œuf : c'est l'éclosion. L'agneau grandit dans le ventre de la brebis, puis il naît. Le têtard est une larve qui deviendra grenouille."}
 ],
 "qcm": {
  "CM1": [
   q("Les pièces vertes qui protègent le bouton de la fleur sont...", ["les sépales", "les pétales", "les étamines"], 0),
   q("Les pétales colorés servent à...", ["fabriquer le pollen", "attirer les insectes", "contenir les ovules"], 1),
   q("Le pistil contient...", ["le nectar", "le pollen", "les ovules"], 2),
   q("Les abeilles transportent le pollen quand elles viennent boire...", ["le nectar", "la rosée", "la sève"], 0),
   q("Après la fécondation, l'ovaire devient...", ["une feuille", "le fruit", "une racine"], 1),
   q("Les graines du pissenlit sont dispersées par...", ["l'eau", "les oiseaux", "le vent"], 2),
   q("Une graine placée dans le noir, avec de l'eau, de l'air et de la douceur...", ["germe quand même", "ne germe jamais", "pourrit toujours"], 0),
   q("Pour avoir des petits, il faut en général...", ["deux femelles", "un mâle et une femelle de la même espèce", "un mâle seul"], 1),
   q("Chez la vache, la fécondation a lieu...", ["dans l'eau", "dans un œuf", "dans le corps de la femelle"], 2),
   q("La sortie du petit hors de l'œuf s'appelle...", ["l'éclosion", "la pollinisation", "la germination"], 0)],
  "CM2": [
   q("Le haut du pistil, collant, où se dépose le pollen, s'appelle...", ["l'ovaire", "le stigmate", "le sépale"], 1),
   q("Le noisetier a...", ["des fleurs sans pollen", "des fleurs sans pistil ni étamines", "des fleurs mâles et des fleurs femelles séparées"], 2),
   q("Les fleurs pollinisées par le vent sont souvent...", ["discrètes, avec beaucoup de pollen", "très colorées et parfumées", "sans étamines"], 0),
   q("La pollinisation est une coopération parce que...", ["la plante mange l'insecte", "l'insecte se nourrit et la plante est fécondée", "le vent aide l'abeille"], 1),
   q("Beaucoup d'insecticides peuvent entraîner...", ["plus de fruits", "plus de fleurs", "moins de pollinisateurs et moins de fruits"], 2),
   q("Dans une graine, la future plante s'appelle...", ["l'embryon", "l'ovule", "le pollen"], 0),
   q("Le geai participe à la dispersion des...", ["noix de coco", "glands", "graines d'érable"], 1),
   q("Chez la grenouille, la femelle pond ses ovules et le mâle les féconde...", ["dans son corps", "dans un nid de terre", "dehors, dans l'eau"], 2),
   q("Les animaux à fécondation externe pondent souvent...", ["un très grand nombre d'œufs", "un seul œuf", "aucun œuf"], 0),
   q("Le veau naît après environ...", ["21 jours", "9 mois", "5 mois"], 1),
   q("La chenille est...", ["un adulte", "un œuf", "une larve qui deviendra papillon"], 2),
   q("Les petits d'une même portée sont...", ["tous un peu différents", "tous identiques", "identiques à leurs parents"], 0)]
 },
 "questions_fermees": {
  "CM1": [
   vf("La fleur sert à la reproduction de la plante.", "vrai"),
   vf("Le pistil est l'organe mâle de la fleur.", "faux"),
   vf("Le vent peut transporter le pollen de certaines plantes, comme le maïs.", "vrai"),
   vf("Une jeune plante n'a jamais besoin de lumière pour grandir.", "faux"),
   vf("La poule est un animal ovipare.", "vrai"),
   court("Cite les deux organes reproducteurs de la fleur et dis s'ils sont mâles ou femelles.", "les étamines (mâles) et le pistil (femelle)"),
   court("Cite deux façons dont les graines voyagent loin de la plante.", "par exemple : avec le vent, avec les animaux, avec l'eau"),
   court("Un petit appartient-il à la même espèce que ses parents ? Est-il identique à eux ?", "oui, il est de la même espèce ; non, il n'est pas identique : chaque individu est unique")],
  "CM2": [
   vf("Après la fécondation, les pétales et les étamines fanent et tombent.", "vrai"),
   vf("La plupart des graines ont besoin de lumière pour germer.", "faux"),
   vf("Une fécondation externe va toujours avec la ponte d'œufs.", "vrai"),
   vf("Une fécondation interne va toujours avec une naissance, jamais avec des œufs.", "faux"),
   court("Explique ce que deviennent l'ovaire et les ovules après la fécondation.", "l'ovaire grossit et devient le fruit ; les ovules deviennent les graines"),
   court("Pourquoi la fécondation externe se fait-elle dans l'eau ?", "parce que les cellules reproductrices ne survivraient pas à l'air libre"),
   court("Range dans l'ordre : fleur, germination, fruit, croissance de la plante.", "germination, croissance de la plante, fleur, fruit"),
   court("Quelle est la différence entre un ovipare et un vivipare ? Donne un exemple de chaque.", "le petit d'un ovipare se développe dans un œuf pondu (poule, tortue, grenouille) ; celui d'un vivipare dans le ventre de sa mère (vache, brebis, lapine)")]
 },
 "etudes_documents": {
  "CM1": [
   {"titre": "Le carnet de Capucine, l'apicultrice", "document": {"contenu": "Ce matin, au rucher, les abeilles butinent les fleurs du pommier. Elles boivent le nectar et repartent couvertes de pollen jaune. Elles vont d'une fleur de pommier à une autre. Cet été, les petites pommes vont grossir sur les branches.", "source": "Carnet inventé pour le jeu, d'après la leçon 2."},
    "questions": [court("Que boivent les abeilles dans les fleurs ?", "le nectar"),
                  court("Que transportent-elles d'une fleur à l'autre ?", "le pollen"),
                  court("Quelle partie de la fleur va devenir la pomme ?", "l'ovaire (le pistil)")]},
   {"titre": "Le cahier de Tom, au potager", "document": {"contenu": "Expérience. Pot A : graines de haricot, coton mouillé, dans la classe. Pot B : graines de haricot, coton sec, dans la classe. Pot C : graines de haricot, coton mouillé, dans un placard noir. Une semaine plus tard : les graines des pots A et C ont germé ; celles du pot B n'ont pas germé.", "source": "Cahier inventé pour le jeu, d'après la leçon 3 (La main à la pâte)."},
    "questions": [court("Dans quel pot les graines n'ont-elles pas germé ?", "dans le pot B"),
                  court("Qu'est-ce qui leur manquait ?", "l'eau"),
                  court("Le pot C montre-t-il que la lumière est nécessaire pour germer ? Explique.", "non : les graines du placard noir ont germé quand même")]}],
  "CM2": [
   {"titre": "Le développement de la grenouille", "document": {"contenu": "Dans la mare, la femelle pond un très grand nombre d'œufs que le mâle féconde dans l'eau. L'embryon se développe dans l'œuf. Le têtard éclot : il vit dans l'eau. Des pattes lui poussent et sa queue raccourcit. La jeune grenouille quitte l'eau.", "source": "Document de la leçon 5 du jeu."},
    "questions": [court("La fécondation de la grenouille est-elle interne ou externe ? Relève la phrase qui le montre.", "externe : « le mâle féconde [les œufs] dans l'eau »"),
                  court("La grenouille est-elle ovipare ou vivipare ? Justifie.", "ovipare : l'embryon se développe dans un œuf pondu"),
                  court("Pourquoi dit-on que le têtard est une larve ?", "parce qu'il est très différent de l'adulte (il vit dans l'eau, il n'a pas de pattes au début)")]},
   {"titre": "Le registre de Yasmine, à la ferme des Coteaux", "document": {"contenu": "1er mars : 12 œufs fécondés mis à couver. Éclosion prévue vers le 22 mars. 10 mars : naissance d'un agneau à la bergerie. Juin : la vache Pâquerette attend un veau ; il naîtra en mars de l'année prochaine.", "source": "Registre inventé pour le jeu, d'après la leçon 5 (durées approximatives)."},
    "questions": [court("Combien de jours de couvaison faut-il pour que les œufs éclosent ?", "environ 21 jours (du 1er au 22 mars)"),
                  court("Classe la poule, la brebis et la vache en ovipares ou vivipares.", "poule : ovipare ; brebis et vache : vivipares"),
                  court("Le veau naîtra en mars : environ combien de mois après juin ?", "environ 9 mois")]}]
 }
}

with open(os.path.join(JEU, "assets", "data", "evaluations.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(EVAL, f, ensure_ascii=False, indent=1); f.write("\n")
with open(os.path.join(JEU, "assets", "data", "evaluations-embarquees.js"), "w", encoding="utf-8", newline="\n") as f:
    f.write("/* FICHIER GÉNÉRÉ par reproduction/outils/generer-evaluations.py — ne pas modifier à la main. */\n")
    f.write("window.EVAL_EMBARQUEES = "); json.dump(EVAL, f, ensure_ascii=False, separators=(",", ":")); f.write(";\n")
n = {k: {niv: len(v[niv]) for niv in v} for k, v in EVAL.items() if k in ("qcm", "questions_fermees", "etudes_documents")}
from collections import Counter
print("évaluations écrites :", n, "positions bonnes réponses QCM :", Counter(x["bonne"] for niv in EVAL["qcm"].values() for x in niv))
