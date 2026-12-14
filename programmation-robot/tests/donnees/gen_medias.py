# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/programmation-robot/medias.csv (5 décors, 5 vidéos, 5 portraits) après une migration.
Lancer depuis la racine du dépôt : python programmation-robot/tests/donnees/gen_medias.py   (puis prompts-flow.py programmation-robot)
Personnages inventés ; Boulon est un petit robot d'atelier sur roues, amical ; aucune marque, aucun texte lisible.
Les quadrillages des énigmes sont dessinés en SVG par script : ils ne sont jamais générés par IA."""
import csv, io, json

P = "immersifs/programmation-robot/medias.csv"
STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), "
         "lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, filigrane, mains déformées, visage déformé, personne réelle, "
       "robot humanoïde effrayant, robot armé, yeux rouges menaçants, étincelles dangereuses, feu, câbles dénudés, caricature, style dessin animé")
BOULON = ("Boulon, un petit robot d'atelier sur quatre roues, de la taille d'un chien, carrosserie bleue arrondie, deux yeux ronds lumineux blancs, "
          "un bras articulé avec une pince orange, une petite lumière sur la tête, allure amicale")
DESC = {1: f"Un atelier de robotique clair, grand tableau blanc couvert d'étiquettes magnétiques colorées (sans texte lisible), établi en bois avec des boîtes de vis, une clé posée sur un tabouret, et au centre {BOULON}, immobile, sa lumière clignotante.",
        2: f"Un grand entrepôt au sol de béton peint en grand quadrillage blanc, piles de caisses en bois, un chariot de livraison fermé par un cadenas, une borne de recharge, une tablette sur un pupitre ; au loin, {BOULON}.",
        3: "Le coin chaleureux d'un club de code au fond de l'atelier : deux ordinateurs, un écran montrant un petit personnage coloré sur une grille (sans texte), des cartes en carton colorées étalées sur une table, un tapis quadrillé au sol, des coussins.",
        4: "Le hall d'entrée vitré de l'atelier : une porte automatique vitrée, un aspirateur robot rond sur le sol, une lampe qui s'allume dans un coin sombre, un établi d'électronique avec de petits capteurs alignés, un portail métallique visible par la fenêtre.",
        5: f"Devant une grande porte métallique d'atelier fermée, des caisses en bois forment un petit labyrinthe sur un sol quadrillé, un clavier fixé au mur près de la porte, une lumière au-dessus de la porte ; {BOULON}, tourné vers la sortie."}
VID = {1: "Lent travelling avant vers le tableau blanc ; la lumière de Boulon clignote doucement, une étiquette magnétique glisse un peu.",
       2: "Lent travelling avant au ras du sol quadrillé ; Boulon roule lentement d'une case à l'autre au loin, la poussière danse dans la lumière.",
       3: "Lent travelling avant vers l'écran ; le petit personnage avance d'une case sur sa grille, la lumière des écrans se reflète sur les cartes.",
       4: "Lent travelling avant vers la porte vitrée ; la porte automatique s'ouvre doucement, l'aspirateur robot change de direction devant un pied de table.",
       5: "Lent travelling avant vers la grande porte ; la lumière au-dessus passe du rouge au vert, la porte commence à s'ouvrir et la lumière du jour entre."}
PORT = {"maelle": "femme d'une trentaine d'années, longs cheveux châtains attachés, lunettes, blouse de travail bleue, tournevis dans la poche, expression enthousiaste, regard vers l'objectif",
        "karim": "homme d'une quarantaine d'années, cheveux noirs courts et barbe courte, combinaison de travail orange, tablette à la main, sourire blagueur, regard vers l'objectif",
        "lou": "enfant de dix ans, cheveux noirs courts et bouclés, sweat vert, casque audio autour du cou, cartes en carton à la main, air malicieux et fier, regard vers l'objectif",
        "samuel": "homme d'une cinquantaine d'années, cheveux blonds grisonnants, lunettes, chemise grise et gilet, petit capteur électronique à la main, expression calme, regard vers l'objectif",
        "boulon": BOULON + ", vu de face, légèrement penché comme pour saluer, sur fond d'atelier flou"}

rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
I = {k: i for i, k in enumerate(rows[0])}
nar = json.load(open("vingt-mille-lieues/outils/immersif/narration/programmation-robot.json", encoding="utf-8"))["enigmes"]
dia = json.load(open("programmation-robot/assets/data/dialogues.json", encoding="utf-8"))
for r in rows[1:]:
    rid = r[I["id"]]
    if rid.startswith("decor-"):
        n = int(r[I["escale"]])
        objs = "; ".join(f"{nar[f'e{n}-{k}']['objet']} ({nar[f'e{n}-{k}']['description'].rstrip('.')})" for k in range(1, 5))
        r[I["prompt_fr"]] = (f"Décor en plan large, 16:9 : {dia['salles'][n - 1]['lieu']}. {DESC[n]} Composition lisible avec 4 objets distincts bien séparés : {objs}. "
                             f"Espace sombre et dégagé en bas de l'image pour la plaque de dialogue. {STYLE} Aucun texte lisible, aucune personne au premier plan, aucune marque.")
    elif rid.startswith("video-transition-e"):
        n = int(rid[-1])
        r[I["prompt_fr"]] = f"Image de départ : le décor de la salle {n}. {VID[n]} Caméra stable, aucun personnage qui parle, aucun texte lisible. 8 secondes."
    elif rid.startswith("portrait-"):
        k = rid.split("-", 1)[1]
        pe = dia["personnages"][k]
        quoi = "Personnage inventé, visage non réel." if k != "boulon" else "Robot inventé, aucune marque."
        r[I["prompt_fr"]] = f"Portrait de référence, plan taille, cadrage vertical, fond flou. {pe['nom']} : {pe['role']}. {PORT[k]}. {quoi} {STYLE}"
    r[I["negatif"]] = NEG
buf = io.StringIO()
csv.writer(buf, delimiter=";", lineterminator="\n").writerows(rows)
open(P, "w", encoding="utf-8").write(buf.getvalue())
print("medias.csv : prompts complétés (5 décors, 5 vidéos, 5 portraits)")
