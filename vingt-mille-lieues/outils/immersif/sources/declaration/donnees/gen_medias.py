# -*- coding: utf-8 -*-
"""Complète les prompts de immersifs/declaration/medias.csv (5 décors, 5 vidéos, 6 portraits) après la migration.
Lancé par construire.py (ou depuis la racine : python vingt-mille-lieues/outils/immersif/sources/declaration/donnees/gen_medias.py).
N'ÉCRIT QUE DES PROMPTS : aucune image, vidéo ni voix n'est générée.
Aucune personne réelle (jamais Louis XVI, Marie-Antoinette, Mirabeau, Robespierre, Olympe de Gouges), aucune violence montrée ;
personnages inventés. Lieux réels (salle du Jeu de paume à Versailles, Bastille) : une photo ou une gravure du domaine public
(Wikimedia Commons, Gallica) peut remplacer un décor reconstitué, avec crédit."""
import csv, io, json, os

ICI = os.path.dirname(os.path.abspath(__file__))
RACINE = os.path.abspath(os.path.join(ICI, "..", "..", "..", "..", "..", ".."))
P = os.path.join(RACINE, "immersifs", "declaration", "medias.csv")
NAR = os.path.join(RACINE, "vingt-mille-lieues", "outils", "immersif", "narration", "declaration.json")
DIA = os.path.join(ICI, "..", "assets", "data", "dialogues.json")          # données sources (salles, lieux, personnages)

STYLE = ("Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de "
         "bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.")
NEG = ("texte lisible, écriture lisible, chiffres lisibles, logo, marque, filigrane, mains déformées, visage déformé, personne réelle, "
       "portrait de Louis XVI, portrait de Marie-Antoinette, portrait de Robespierre, portrait de Mirabeau, portrait d'Olympe de Gouges, "
       "sang, violence, arme pointée, tête coupée, pique, guillotine, foule menaçante, caricature, style dessin animé, anachronisme, "
       "vêtements modernes, ampoule électrique")
DESC = {1: "Une salle commune de village aux poutres basses et aux murs de pierre chaulés, une longue table de bois où un cahier relié est ouvert près d'un encrier et de plumes, un grand registre, un sac de toile de blé presque vide, une feuille épinglée au mur montrant une pyramide colorée sans texte, un petit pupitre de bois près de la porte ; par la fenêtre, des champs de blé sous un ciel de printemps.",
        2: "Une grande salle de jeu de paume du XVIIIe siècle, haute et nue, aux murs sombres et aux hautes fenêtres d'où tombe la lumière, une table de bois, une malle de voyage en cuir ouverte remplie de livres anciens reliés, des feuilles imprimées éparpillées sur le sol, un cadenas de laiton sur un compartiment de la malle.",
        3: "Un atelier de menuisier parisien de 1789 plein de copeaux, un établi en bois, une boîte à souvenirs sur une étagère, une grande affiche blanche sur un chevalet ; par la porte grande ouverte, au loin, les tours massives d'une forteresse de pierre en cours de démolition, échafaudages et poussière, sans personne au premier plan.",
        4: "Une immense salle d'assemblée du XVIIIe siècle à colonnes, des gradins de bois en arc de cercle, le bureau du président avec une clochette, des chandeliers éteints aux bougies consumées, des piles de procès-verbaux, le pupitre d'un huissier ; lumière grise de petit matin par de hautes fenêtres.",
        5: "Une imprimerie parisienne de 1789 : une presse à bras en bois, des casses pleines de petites lettres de plomb, une table de pierre (le marbre) où des lignes de caractères sont serrées dans un cadre, des feuilles blanches qui sèchent sur des fils, une longue bande de papier vide tendue au mur et un coffre de bois cerclé de fer à cinq serrures."}
VID = {1: "Lent travelling avant vers la longue table ; le vent fait onduler les blés derrière la fenêtre, une page du cahier se soulève, la flamme d'une chandelle vacille.",
       2: "Lent travelling avant sous les hautes fenêtres ; un rayon de lumière glisse sur la malle de livres, une feuille imprimée glisse doucement sur le sol, la poussière danse.",
       3: "Lent travelling avant vers la porte ouverte ; des copeaux tombent de l'établi, au loin la poussière s'élève doucement des tours en démolition, sans personne visible.",
       4: "Lente montée de la caméra le long des gradins vides ; la lumière du petit matin entre par les fenêtres, un filet de fumée monte d'une chandelle éteinte.",
       5: "Lent travelling avant vers la presse ; les feuilles blanches oscillent sur leurs fils, la lumière de la fenêtre fait briller les lettres de plomb, puis s'arrête sur le coffre."}
PORT = {"colette": "fille de douze ans, cheveux châtains noués sous un bonnet de lin, tablier taché d'encre sur une robe brune simple, des doigts marqués d'encre, expression vive et fière, regard vers l'objectif",
        "margot": "fille d'une douzaine d'années, cheveux blonds tressés, robe de toile vert olive et fichu clair, mains de travailleuse des champs, expression franche et sérieuse, regard vers l'objectif",
        "etienne": "jeune homme d'une vingtaine d'années, cheveux bruns attachés en catogan, habit bleu sombre simple de secrétaire et cravate blanche, un carnet et une plume à la main, expression enthousiaste, regard vers l'objectif",
        "rose": "adolescente d'environ quatorze ans, cheveux bruns foncés sous un bonnet, robe rouge sombre de travail et tablier couvert de copeaux, expression émue et courageuse, regard vers l'objectif",
        "basile": "homme d'environ soixante-dix ans, cheveux blancs courts, lunettes rondes, habit noir d'huissier avec une chaîne de fonction simple, une clochette à la main, expression posée et malicieuse, regard vers l'objectif",
        "jeanne": "femme d'une quarantaine d'années, cheveux châtains relevés, robe gris ardoise et tablier d'imprimeur taché d'encre, une feuille fraîchement imprimée à la main, expression déterminée et chaleureuse, regard vers l'objectif"}


def main():
    rows = list(csv.reader(open(P, encoding="utf-8"), delimiter=";"))
    I = {k: i for i, k in enumerate(rows[0])}
    nar = json.load(open(NAR, encoding="utf-8"))["enigmes"]
    dia = json.load(open(DIA, encoding="utf-8"))
    salles = {s["num"]: s for s in dia["salles"]}
    for r in rows[1:]:
        rid = r[I["id"]]
        if rid.startswith("decor-"):
            n = int(r[I["escale"]])
            objs = "; ".join(f"{nar[f'e{n}-{k}']['objet']} ({nar[f'e{n}-{k}']['description'].rstrip('.')})" for k in range(1, 5))
            r[I["prompt_fr"]] = (f"Décor en plan large, 16:9 : {salles[n]['lieu']}. {DESC[n]} Composition lisible avec 4 objets distincts bien séparés : {objs}. "
                                 f"Espace sombre et dégagé en bas de l'image pour la plaque de dialogue. {STYLE} Aucun texte lisible, aucun personnage au premier plan, aucune personne réelle.")
        elif rid.startswith("video-transition-e"):
            n = int(rid.rsplit("e", 1)[1])
            r[I["prompt_fr"]] = f"Image de départ : le décor de la salle {n}. {VID[n]} Caméra stable, aucun personnage qui parle, aucun texte lisible. 8 secondes."
        elif rid.startswith("portrait-"):
            k = rid.split("-", 1)[1]
            if k not in PORT:
                continue
            pe = dia["personnages"][k]
            r[I["prompt_fr"]] = f"Portrait de référence, plan taille, cadrage vertical, fond flou d'atelier ou de salle de 1789. {pe['nom']} : {pe['role']}. {PORT[k]}. Personnage inventé, visage non réel. {STYLE}"
        r[I["negatif"]] = NEG
    buf = io.StringIO()
    csv.writer(buf, delimiter=";", lineterminator="\n").writerows(rows)
    open(P, "w", encoding="utf-8", newline="").write(buf.getvalue())
    print("medias.csv : prompts complétés (5 décors, 5 vidéos, 6 portraits) ; aucune génération lancée")


if __name__ == "__main__":
    main()
