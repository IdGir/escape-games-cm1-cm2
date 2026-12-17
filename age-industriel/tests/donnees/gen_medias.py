# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/age-industriel/medias.csv (5 décors, 5 vidéos, 5 portraits) après une migration.
Lancer depuis la racine du dépôt : python age-industriel/tests/donnees/gen_medias.py   (puis prompts-flow.py age-industriel)
Aucune personne réelle (jamais Schneider, Eiffel ni Boucicaut), aucun accident, aucun enfant en danger ; personnages inventés.
Lieux réels : le marteau-pilon du Creusot, un chevalement de Saône-et-Loire, la tour Eiffel ; une photo Wikimedia Commons peut
remplacer un décor reconstitué."""
import csv, io, json

P = "immersifs/age-industriel/medias.csv"
STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1900, "
         "tons de fer, de suie et de laiton, lumière naturelle et lueurs chaudes, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, enseigne lisible, filigrane, mains déformées, visage déformé, "
       "personne réelle, portrait de Gustave Eiffel, enfant en danger, blessure, sang, accident, explosion, incendie, caricature, style dessin animé")
DESC = {1: "La grande halle des forges du Creusot vers 1900, charpente métallique et verrières noircies de suie, lueur orange d'un four ouvert au fond, un gigantesque marteau-pilon à vapeur au centre, des rails empilés, une locomotive à vapeur neuve sur une voie, un pupitre d'ingénieur couvert de dessins roulés et une petite machine à vapeur de démonstration en laiton sur une table.",
        2: "Le carreau d'une mine de charbon en Saône-et-Loire vers 1900, un haut chevalement de fer riveté se détachant sur un ciel gris, la lampisterie ouverte avec des rangées de lampes de mineurs suspendues, des berlines de bois chargées de charbon sur des rails, la porte d'une écurie, un tableau noir des équipes sans écriture lisible, sol couvert de poussière noire.",
        3: "La salle d'une filature de laine vers 1900, longue nef éclairée par de grandes verrières, rangées de machines à filer reliées au plafond par des courroies de cuir, bobines de fil blanc dans des paniers, une grande horloge murale, un règlement affiché sans texte lisible près de la porte et un bureau vitré de contremaître ; aucun enfant au travail.",
        4: "Le grand hall d'un grand magasin parisien vers 1900, immense verrière colorée, balcons de fer forgé doré sur plusieurs étages, comptoirs chargés de rouleaux de tissus, de gants et de rubans, petites étiquettes de prix vierges, une pile de catalogues, un plan de Paris encadré au mur et un grand escalier d'honneur ; aucune enseigne ni marque lisible.",
        5: "L'intérieur d'un pavillon de fer et de verre de l'Exposition universelle de Paris en 1900, cinq vitrines vides éclairées, une longue frise vierge posée sur des tréteaux, deux grands panneaux vides, un coffret de fer à trois molettes sur une table, et par les grandes fenêtres la tour Eiffel et des palais illuminés au crépuscule."}
VID = {1: "Lent travelling avant vers le marteau-pilon ; la lueur du four palpite, un peu de vapeur s'échappe doucement, des étincelles lointaines et inoffensives volent au fond.",
       2: "Lent travelling avant vers le chevalement ; les grandes roues des câbles tournent lentement, les flammes des lampes vacillent, une fine poussière flotte dans la lumière.",
       3: "Lent travelling avant le long des machines ; les courroies tournent au plafond, les bobines vibrent, la lumière des verrières glisse sur le sol.",
       4: "Lente montée de la caméra vers la verrière ; les rubans ondulent sur les comptoirs, la lumière colorée se déplace doucement sur les balcons dorés.",
       5: "Lent travelling avant vers les fenêtres ; la tour Eiffel s'illumine au crépuscule, les lumières de l'Exposition s'allument une à une, le coffret brille sur la table."}
PORT = {"emile": "homme d'une quarantaine d'années, moustache brune soignée, gilet et chemise blanche aux manches retroussées, tablier de cuir d'ingénieur, rouleau de plans à la main, expression passionnée et prudente, regard vers l'objectif, costume de 1900",
        "joseph": "homme d'une quarantaine d'années, visage marqué légèrement noirci de poussière de charbon, casquette de cuir de mineur, veste de toile bleue usée, lampe de mineur à la main, expression digne et grave, regard vers l'objectif, vers 1900",
        "marie": "jeune femme d'une vingtaine d'années, cheveux châtains relevés en chignon sous un fichu, blouse grise et tablier de filature, quelques brins de laine sur les manches, expression déterminée et franche, regard vers l'objectif, vers 1900",
        "celeste": "jeune femme d'environ vingt-cinq ans, cheveux noirs en chignon, robe noire stricte de vendeuse à col blanc, mètre ruban autour du cou, expression souriante et vive, regard vers l'objectif, vers 1900",
        "augustin": "homme d'une cinquantaine d'années, barbe grise courte, lunettes rondes, redingote sombre et chapeau melon à la main, carnet de notes, expression bienveillante et sérieuse d'inspecteur, regard vers l'objectif, vers 1900"}

rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
I = {k: i for i, k in enumerate(rows[0])}
nar = json.load(open("vingt-mille-lieues/outils/immersif/narration/age-industriel.json", encoding="utf-8"))["enigmes"]
dia = json.load(open("age-industriel/assets/data/dialogues.json", encoding="utf-8"))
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
print("medias.csv : prompts complétés (5 décors, 5 vidéos, 5 portraits)")
