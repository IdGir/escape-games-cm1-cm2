# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/europe/medias.csv (5 décors, 5 vidéos, 6 portraits) après une migration.
Lancer depuis la racine du dépôt : python europe/tests/donnees/gen_medias.py   (puis prompts-flow.py europe)
Aucune personne réelle (jamais Schuman ni Monnet), aucun enfant en danger ; personnages inventés.
Lieux réels : le Parlement européen de Bruxelles (hémicycle) ; une photo Wikimedia Commons peut remplacer un décor reconstitué."""
import csv, io, json

P = "immersifs/europe/medias.csv"
STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution soignée d'une salle d'archives et du Parlement "
         "européen à Bruxelles, tons de bleu, d'or et de bois, lumière douce et solennelle, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, enseigne lisible, filigrane, mains déformées, visage déformé, "
       "personne réelle, portrait de Robert Schuman, portrait de Jean Monnet, enfant en danger, caricature, style dessin animé, "
       "drapeau avec un nombre d'étoiles erroné")
DESC = {1: "Une salle d'archives consacrée à l'Europe de 1945, murs couverts de photographies en noir et blanc de villes en ruines, une grande frise vierge posée sur une table, une lettre jaunie, des affiches d'époque, un vieux poste de radio en bois et une horloge murale ; lumière douce et mélancolique.",
        2: "Une salle d'archives consacrée à la CECA, avec une grande carte de l'Europe de l'Ouest au mur, des morceaux de charbon et des barres d'acier sous vitrine, un casque de mineur, des documents signés sur un bureau de bois et un panneau à compléter.",
        3: "La grande salle des traités aux archives de Bruxelles, une longue frise des élargissements à installer, des parapheurs ouverts sur le traité de Rome, des drapeaux de pays sans inscription, des cartes d'adhésion et un grand tableau neutre sur le Brexit.",
        4: "L'hémicycle du Parlement européen à Bruxelles, avec ses rangées de sièges bleus, un tiroir d'archives à code sur un pupitre, des panneaux sur l'euro et les institutions, des billets en euros sous vitrine et un tableau des élections sans texte lisible.",
        5: "La salle des symboles de l'Union européenne, un grand drapeau bleu à douze étoiles d'or, des affiches sur l'hymne et la devise sans texte lisible, des cartes postales d'étudiants en voyage, des photos de classes jumelées et une table où poser un traité retrouvé."}
VID = {1: "Lent travelling avant vers la frise ; la poussière danse dans la lumière, les photos en noir et blanc s'éclairent doucement, une page de la lettre se soulève légèrement.",
       2: "Lent travelling avant vers la carte ; la lumière glisse sur les morceaux de charbon sous vitrine, le casque de mineur brille doucement, la poussière flotte dans le rayon.",
       3: "Lent travelling avant le long de la frise ; les drapeaux ondulent à peine, les pages des traités se tournent doucement, la lumière dorée glisse sur le bois.",
       4: "Lente montée de la caméra vers l'hémicycle ; les sièges bleus s'alignent, la lumière traverse de grandes fenêtres, le tiroir à code brille sur son pupitre.",
       5: "Lent travelling avant vers le drapeau ; les douze étoiles scintillent doucement, les cartes postales se soulèvent un peu, la lumière dorée enveloppe la table du traité."}
PORT = {"lena": "jeune femme d'une trentaine d'années, cheveux châtains attachés, tailleur bleu marine et écharpe légère, un casque de traduction autour du cou, expression chaleureuse et posée, regard vers l'objectif",
        "paul": "homme d'environ quatre-vingts ans, cheveux blancs, visage doux et ridé, gilet de laine gris, une vieille photo en noir et blanc à la main, expression bienveillante et émue, regard vers l'objectif",
        "theo": "homme d'une soixantaine d'années, visage marqué, casquette de mineur et veste de toile bleue, un morceau de charbon à la main, expression digne et fière, regard vers l'objectif",
        "camille": "femme d'une quarantaine d'années, cheveux noirs relevés, chemisier blanc et gilet sobre d'archiviste, des lunettes fines, un dossier sous le bras, expression précise et accueillante, regard vers l'objectif",
        "marc": "homme d'une cinquantaine d'années, cheveux grisonnants, costume gris et badge de guide, un écouteur et un carnet, expression enthousiaste et pédagogue, regard vers l'objectif",
        "sofia": "jeune femme d'une vingtaine d'années, cheveux bouclés, sac en bandoulière et carnet de voyage, un petit drapeau européen sur le sac, expression joyeuse et curieuse, regard vers l'objectif"}

rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
I = {k: i for i, k in enumerate(rows[0])}
nar = json.load(open("vingt-mille-lieues/outils/immersif/narration/europe.json", encoding="utf-8"))["enigmes"]
dia = json.load(open("europe/assets/data/dialogues.json", encoding="utf-8"))
for r in rows[1:]:
    rid = r[I["id"]]
    if rid.startswith("decor-"):
        n = int(r[I["escale"]])
        objs = "; ".join(f"{nar[f'e{n}-{k}']['objet']} ({nar[f'e{n}-{k}']['description'].rstrip('.')})" for k in range(1, 5))
        r[I["prompt_fr"]] = (f"Décor en plan large, 16:9 : {dia['salles'][n - 1]['lieu']}. {DESC[n]} Composition lisible avec 4 objets distincts bien séparés : {objs}. "
                             f"Espace sombre et dégagé en bas de l'image pour la plaque de dialogue. {STYLE} Aucun texte lisible, aucun personnage au premier plan, aucune personne réelle.")
    elif rid.startswith("video-transition-e"):
        n = int(rid[-1])
        r[I["prompt_fr"]] = f"Image de départ : le décor de la salle {n}. {VID[n]} Caméra stable, aucun personnage qui parle, aucun texte lisible. 8 secondes."
    elif rid.startswith("portrait-"):
        k = rid.split("-", 1)[1]
        if k not in PORT:
            continue
        pe = dia["personnages"][k]
        r[I["prompt_fr"]] = f"Portrait de référence, plan taille, cadrage vertical, fond flou. {pe['nom']} : {pe['role']}. {PORT[k]}. Personnage inventé, visage non réel. {STYLE}"
    r[I["negatif"]] = NEG
buf = io.StringIO()
csv.writer(buf, delimiter=";", lineterminator="\n").writerows(rows)
open(P, "w", encoding="utf-8").write(buf.getvalue())
print("medias.csv : prompts complétés (5 décors, 5 vidéos, 6 portraits)")
