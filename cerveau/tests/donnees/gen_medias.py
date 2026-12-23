# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/cerveau/medias.csv (5 décors, 5 vidéos, 6 portraits) après une migration.
Lancer depuis la racine du dépôt : python cerveau/tests/donnees/gen_medias.py   (puis prompts-flow.py cerveau)
Aucune personne réelle, aucun vrai cerveau, aucun sang, aucune chirurgie, aucun hôpital ; personnages inventés.
Le schéma de la tête et les illusions du jeu sont dessinés en SVG : jamais d'image IA à leur place."""
import csv, io, json

P = "immersifs/cerveau/medias.csv"
STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau "
         "et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, filigrane, mains déformées, visage déformé, personne réelle, "
       "vrai cerveau, sang, chirurgie, hôpital, malade, image effrayante, enfant en danger, caricature, style dessin animé")
DESC = {1: "Une salle d'anatomie lumineuse : un grand modèle de tête en plastique ouvert sur un cerveau rose stylisé, un schéma de profil sans étiquettes au mur, un tableau blanc avec des cartes aimantées, une boîte à idées en carton et une étagère de casques de vélo colorés.",
        2: "Un labo des sens avec cinq stations d'expériences sur un long plan de travail en bois clair : une boîte noire avec une petite lampe, une cloche en laiton, des carrés de tissu, des petits pots en verre et des gobelets ; au mur, un grand panneau de flèches sans texte.",
        3: "Une galerie d'illusions : murs couverts de grandes figures géométriques en noir et blanc, un tableau avec deux traits terminés par des flèches et une règle géante en bois, trois bassines d'eau sur une table, un vieux projecteur de cinéma et un rideau noir au fond.",
        4: "Une salle sombre traversée par le faisceau doré d'un projecteur : d'un côté un bureau parfaitement rangé, de l'autre un bureau encombré, un écran éteint, un cadenas à molettes posé sur une feuille, des cartes au sol.",
        5: "Une salle des souvenirs chaleureuse : des étagères de boîtes rangées par couleur, un tableau de cartes à retourner, un grand calendrier mural, un coin repos avec un coussin et une lampe douce, et au fond un grand coffre ancien à cinq symboles."}
VID = {1: "Lent travelling avant vers le modèle de cerveau ; une douce lumière violette parcourt ses plis, la poussière flotte dans le rayon, les cartes du tableau frémissent à peine.",
       2: "Lent travelling latéral le long des stations ; la petite lampe s'allume dans la boîte noire, la cloche oscille légèrement, la lumière glisse sur les pots en verre.",
       3: "Lent travelling avant dans la galerie ; les figures géométriques semblent onduler doucement, le vieux projecteur s'allume et projette un cercle de lumière, le rideau noir frémit.",
       4: "Lent mouvement de caméra qui suit le faisceau du projecteur ; la poussière danse dans la lumière dorée, le cadenas brille, le bureau encombré reste dans l'ombre.",
       5: "Lent travelling avant vers le coffre ; les cinq symboles s'illuminent un à un d'une lueur douce, la lampe du coin repos s'adoucit, les boîtes colorées scintillent."}
PORT = {"ines": "femme d'une quarantaine d'années, cheveux bruns longs attachés, blouse blanche de laboratoire sur un pull violet, lunettes fines, un carnet à la main, expression rassurante et malicieuse, regard vers l'objectif",
        "hugo": "homme d'une soixantaine d'années, cheveux gris, barbe courte, lunettes, veste en velours bleu nuit, un petit modèle de cerveau en plastique à la main, expression calme et bienveillante, regard vers l'objectif",
        "nora": "femme d'une trentaine d'années, cheveux roux courts, combinaison de travail violette, un petit casque audio autour du cou, expression vive et enjouée, regard vers l'objectif",
        "malik": "homme d'une trentaine d'années, cheveux noirs courts, gilet moutarde sur une chemise blanche, une grande règle en bois à la main, sourire malicieux, regard vers l'objectif",
        "jade": "femme d'une quarantaine d'années, cheveux châtains longs, gilet vert sauge, un carnet de fiches sous le bras, expression douce et posée, regard vers l'objectif",
        "tom": "garçon d'environ dix ans, cheveux blonds courts, sweat bleu, un jeu de cartes de mémoire à la main, sourire enthousiaste, regard vers l'objectif, cadre scolaire rassurant"}

rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
I = {k: i for i, k in enumerate(rows[0])}
nar = json.load(open("vingt-mille-lieues/outils/immersif/narration/cerveau.json", encoding="utf-8"))["enigmes"]
dia = json.load(open("cerveau/assets/data/dialogues.json", encoding="utf-8"))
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
