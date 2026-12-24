# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/climat/medias.csv (5 décors, 5 vidéos, 6 portraits) après une migration.
Lancer depuis la racine du dépôt : python climat/tests/donnees/gen_medias.py   (puis prompts-flow.py climat)
Ce script n'écrit QUE des prompts : aucune image ni vidéo n'est produite ici (fabrique de nuit ou voie manuelle, sur accord).
Aucune personne réelle, aucune catastrophe spectaculaire (incendie, inondation, ville détruite), aucun animal en détresse ;
ton constructif. Climatogrammes, schéma de l'effet de serre et frises : dessinés en SVG, jamais d'image IA à leur place."""
import csv, io, json

P = "immersifs/climat/medias.csv"
STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, "
         "tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, filigrane, mains déformées, visage déformé, personne réelle, "
       "catastrophe, incendie, inondation dramatique, ville détruite, animal en détresse, image effrayante, caricature, style dessin animé")
DESC = {1: "Un enclos herbeux au bord d'un bâtiment moderne en bois : un abri météo blanc à persiennes, un mât avec une girouette et un anémomètre à coupelles, un pluviomètre sur un piquet, un tableau de liège couvert de messages et une armoire de registres sous un auvent.",
        2: "Une grange ouverte sur des champs de blé et des collines bourguignonnes : un grand graphique punaisé au mur, des cartes postales sur une poutre, un coffre à semences en bois, un carnet posé sur une botte de paille.",
        3: "Un laboratoire clair aux grandes baies vitrées : une maquette de la Terre sous une cloche de verre éclairée par une lampe, un tableau blanc couvert de flèches, une étagère de flacons transparents, une paillasse avec une feuille de notes.",
        4: "Une salle d'observation lumineuse : un grand panneau couvert de fiches, de photos de montagnes et de courbes, une maquette de montagne avec un glacier et un rivage, un très vieux registre relié de cuir ouvert sur un pupitre, une table d'herbiers.",
        5: "Une salle de réunion chaleureuse ouverte sur une cour d'école plantée d'arbres : une maquette de cour avec des arbres miniatures, des affiches dessinées par des enfants, une boîte en bois clair à serrure à lettres, une table ronde avec un stylo."}
VID = {1: "Lent travelling avant vers le mât des instruments ; les coupelles de l'anémomètre tournent doucement, la girouette pivote, les nuages glissent dans le ciel.",
       2: "Lent travelling latéral le long de la grange ; le vent fait onduler les épis dans les champs, la lumière dorée glisse sur le coffre à semences.",
       3: "Lent travelling avant vers la cloche de verre ; la lampe s'allume et éclaire la maquette de la Terre, une légère buée apparaît sur la paroi.",
       4: "Lent mouvement de caméra le long du panneau d'observations ; la lumière se pose sur le vieux registre, les pages frémissent à peine.",
       5: "Lent travelling avant vers la boîte du rapport ; par la fenêtre, les feuilles des arbres de la cour bougent dans le vent, la serrure à lettres brille doucement."}
PORT = {"amina": "femme d'une cinquantaine d'années, cheveux noirs bouclés grisonnants, veste en lin vert sauge, badge du centre sans texte lisible, une tablette à la main, expression chaleureuse et confiante, regard vers l'objectif",
        "lucas": "homme d'une trentaine d'années, cheveux châtains courts, barbe de quelques jours, gilet sans manches bleu marine sur un tee-shirt gris, un carnet de relevés à la main, expression concrète et souriante, regard vers l'objectif",
        "margot": "femme d'une quarantaine d'années, cheveux blonds attachés en tresse, chemise à carreaux et salopette de travail, une poignée d'épis de blé à la main, expression posée et bienveillante, regard vers l'objectif",
        "samir": "homme d'une quarantaine d'années, cheveux noirs courts, lunettes rondes, blouse blanche ouverte sur un pull bleu ciel, un flacon transparent à la main, expression curieuse et calme, regard vers l'objectif",
        "chloe": "femme d'une trentaine d'années, cheveux roux mi-longs, veste imperméable ocre, un herbier sous le bras, expression enjouée et attentive, regard vers l'objectif",
        "lena": "fille d'environ dix ans, cheveux bruns en queue de cheval, sweat vert, une affiche roulée à la main, sourire fier et enthousiaste, regard vers l'objectif, cadre scolaire rassurant"}

rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
I = {k: i for i, k in enumerate(rows[0])}
nar = json.load(open("vingt-mille-lieues/outils/immersif/narration/climat.json", encoding="utf-8"))["enigmes"]
dia = json.load(open("climat/assets/data/dialogues.json", encoding="utf-8"))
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
