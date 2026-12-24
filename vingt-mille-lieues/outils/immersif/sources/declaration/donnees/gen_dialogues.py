# -*- coding: utf-8 -*-
"""Génère dialogues.json (Le Secret de la Déclaration, variante immersive). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés (aucune personne réelle ne parle). Paris, 7 octobre 1789 : Jeanne, maîtresse imprimeuse, garde dans un coffre la
forme d'imprimerie de la Déclaration des droits de l'homme et du citoyen. Les cinq mots des témoins de 1789 ouvrent le coffre."""
import json, os, sys

MOTS = ["PEUPLE", "NATION", "LIBERTÉ", "ÉGALITÉ", "DROITS"]
PHRASE = ("Le PEUPLE dit ses plaintes dans les cahiers ; la NATION se proclame souveraine au Jeu de paume ; la LIBERTÉ se conquiert "
          "à la Bastille ; l'ÉGALITÉ naît dans la nuit du 4 août ; et les DROITS de l'homme et du citoyen sont proclamés le 26 août 1789.")

DIALOGUES = {
    "metadata": {"jeu": "Le Secret de la Déclaration",
                 "sujet": "1789, une année révolutionnaire en France : société d'ordres, cahiers de doléances, Lumières, États généraux, prise de la Bastille, nuit du 4 août, Déclaration des droits de l'homme et du citoyen, marche des femmes (histoire, CM1, thème 4)",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Suite directe : « Le Sceau de la République » (constitution), puis « Le Testament de l'Empereur » (napoleon-republique) au CM2.",
                 "sources": "Programme d'histoire-géographie du cycle 3 (BO n° 22 du 28 mai 2026, annexe 4) ; Conseil constitutionnel ; Assemblée nationale ; BnF ; vie-publique.fr. Détail : immersifs/declaration/A-VERIFIER.md.",
                 "vigilance": "Personnages inventés ; les personnes réelles ne parlent jamais ; la violence de 1789 est évoquée sans détail ; le coffre et la forme d'imprimerie sont une invention du jeu."},
    "personnages": {"colette": {"nom": "Colette", "role": "Apprentie imprimeuse, douze ans, fille de Jeanne"},
                    "margot": {"nom": "Margot", "role": "Fille de paysans d'un village d'Île-de-France"},
                    "etienne": {"nom": "Étienne", "role": "Jeune secrétaire d'un député du tiers état"},
                    "rose": {"nom": "Rose", "role": "Fille d'un menuisier du faubourg Saint-Antoine"},
                    "basile": {"nom": "Basile", "role": "Vieil huissier de la salle de l'Assemblée"},
                    "jeanne": {"nom": "Jeanne", "role": "Maîtresse imprimeuse à Paris"}},
    "intro_accueil": ("Bonjour, je m'appelle Colette, je suis apprentie dans l'imprimerie de ma mère, Jeanne, à Paris. Nous sommes le 7 octobre 1789. "
                      "Dans notre coffre, il y a la forme d'imprimerie de la Déclaration des droits de l'homme et du citoyen, prête à être imprimée "
                      "en affiches pour tout Paris. Mais ma mère ne l'ouvrira que pour des apprentis qui comprennent d'où vient ce texte. "
                      "Cinq témoins de cette année incroyable vous attendent. Chacun vous confiera un mot. Avec les cinq mots, le coffre s'ouvrira."),
    "salles": [
        {"num": 1, "titre": "Le village et son cahier de doléances", "decor": "village", "motCle": MOTS[0],
         "lieu": "La salle commune d'un village d'Île-de-France, où l'on a rédigé le cahier de doléances au printemps 1789",
         "description": "Une grande salle aux poutres basses, une longue table où le cahier de doléances est resté ouvert, une encre et des plumes, un sac de blé presque vide, un dessin de la société en forme de pyramide et, par la fenêtre, les champs.",
         "sens": ["À voir : le cahier ouvert sur la table", "À entendre : le vent dans les blés", "À toucher : la toile rugueuse du sac de blé"],
         "dialogue_intro": {"perso": "margot", "nom": "Margot",
                            "texte": "Bonjour, je suis Margot. Ce printemps, dans cette salle, tout le village a écrit son cahier de doléances. Mon père y a dit ce qu'il pense : le pain est trop cher, et ce sont toujours les mêmes qui paient la taille. Venez, je vais vous montrer comment est faite notre société."},
         "dialogue_reussite": {"perso": "margot", "nom": "Margot",
                               "texte": "Vous avez compris ! Votre premier mot est <b>PEUPLE</b>. C'est le peuple qui a pris la plume pour dire ses plaintes au roi. Maintenant, partez pour Versailles : Étienne, le secrétaire d'un député, vous racontera ce que les députés ont fait de nos cahiers."}},
        {"num": 2, "titre": "Versailles, la salle du Jeu de paume", "decor": "jeu-de-paume", "motCle": MOTS[1],
         "lieu": "La salle du Jeu de paume, à Versailles, où les députés ont prêté serment le 20 juin 1789",
         "description": "Une grande salle haute et nue, aux murs sombres et aux fenêtres hautes, une table de bois, la malle de voyage d'un député remplie de livres des Lumières, des feuilles de journal éparpillées et un cadenas à chiffres.",
         "sens": ["À voir : la lumière qui tombe des hautes fenêtres", "À entendre : l'écho de vos pas", "À toucher : le cuir usé de la malle"],
         "dialogue_intro": {"perso": "etienne", "nom": "Étienne",
                            "texte": "Bienvenue à Versailles, je suis Étienne, secrétaire d'un député du tiers état. Ici, le 20 juin, trouvant leur salle fermée, les députés ont juré de ne pas se séparer avant d'avoir donné une constitution au royaume. Mon député emporte partout les livres des philosophes des Lumières. Aidez-moi à remettre de l'ordre."},
         "dialogue_reussite": {"perso": "etienne", "nom": "Étienne",
                               "texte": "Bravo ! Votre deuxième mot est <b>NATION</b>. Les députés ont dit qu'ils représentaient la nation, et non plus seulement trois ordres. Mais à Paris, on avait peur des soldats du roi. Allez voir Rose, au faubourg Saint-Antoine : elle était là le 14 juillet."}},
        {"num": 3, "titre": "Le faubourg Saint-Antoine et la Bastille", "decor": "faubourg", "motCle": MOTS[2],
         "lieu": "L'atelier d'un menuisier du faubourg Saint-Antoine, à Paris, face aux murs de la Bastille en démolition",
         "description": "Un atelier de menuisier plein de copeaux, un établi, une boîte à souvenirs posée sur une étagère, une affiche à préparer et, par la porte ouverte, les tours de la Bastille à moitié démolies.",
         "sens": ["À voir : la Bastille à moitié démolie", "À entendre : les coups des démolisseurs au loin", "À sentir : l'odeur du bois fraîchement raboté"],
         "dialogue_intro": {"perso": "rose", "nom": "Rose",
                            "texte": "Bonjour, je suis Rose, fille de menuisier. Le 14 juillet, tout le faubourg est sorti dans la rue. Le matin, on a pris des fusils aux Invalides, puis on est allé chercher de la poudre à la Bastille. Regardez par la porte : la forteresse est en train de disparaître, pierre après pierre."},
         "dialogue_reussite": {"perso": "rose", "nom": "Rose",
                               "texte": "Vous avez tout remis en place ! Votre troisième mot est <b>LIBERTÉ</b>. La Bastille, où l'on enfermait sans jugement, est tombée. Mais il faut encore changer les lois. Allez à la salle de l'Assemblée : Basile, le vieil huissier, a vu la nuit du 4 août."}},
        {"num": 4, "titre": "La salle de l'Assemblée et la nuit du 4 août", "decor": "assemblee", "motCle": MOTS[3],
         "lieu": "La salle des Menus-Plaisirs, à Versailles, où siège l'Assemblée nationale",
         "description": "Une immense salle à colonnes, des gradins de bois, le bureau du président, des chandeliers éteints depuis la longue nuit du 4 août, des procès-verbaux empilés et le pupitre de l'huissier.",
         "sens": ["À voir : les gradins où siègent les députés", "À entendre : la clochette du président", "À sentir : la cire des chandelles éteintes"],
         "dialogue_intro": {"perso": "basile", "nom": "Basile",
                            "texte": "Entrez, entrez. Je suis Basile, huissier de cette salle depuis bien des années. Dans la nuit du 4 août, j'ai vu des députés, et même des nobles, renoncer à leurs privilèges les uns après les autres. Jusqu'au matin ! Depuis, le roi ne gouverne plus seul. Mes notes sont en désordre : aidez-moi."},
         "dialogue_reussite": {"perso": "basile", "nom": "Basile",
                               "texte": "Excellent ! Votre quatrième mot est <b>ÉGALITÉ</b>. Plus de privilèges, plus d'ordres : tous les Français paient l'impôt et peuvent obtenir tous les emplois. Il ne vous reste qu'un témoin : retournez à l'imprimerie, Jeanne vous attend avec la Déclaration."}},
        {"num": 5, "titre": "L'imprimerie de Jeanne", "decor": "imprimerie", "motCle": MOTS[4],
         "lieu": "L'imprimerie de Jeanne, rue Saint-Jacques, à Paris",
         "description": "Une presse à bras en bois, des casses pleines de lettres de plomb, le marbre où sont composés les articles, des feuilles qui sèchent sur des fils, une frise de l'année 1789 à compléter et le coffre fermé par cinq serrures.",
         "sens": ["À voir : les feuilles qui sèchent sur les fils", "À entendre : le grincement de la presse", "À sentir : l'odeur de l'encre grasse"],
         "dialogue_intro": {"perso": "jeanne", "nom": "Jeanne",
                            "texte": "Vous voilà. Je suis Jeanne, la mère de Colette. Avant-hier, j'ai marché jusqu'à Versailles avec les femmes de Paris pour réclamer du pain, et hier, le roi est revenu à Paris. Sur mon marbre, les articles de la Déclaration du 26 août attendent d'être imprimés. Montrez-moi que vous savez ce qu'ils disent."},
         "dialogue_fin": {"perso": "jeanne", "nom": "Jeanne",
                          "texte": "Votre dernier mot est <b>DROITS</b>. Peuple, nation, liberté, égalité, droits : vous avez rassemblé l'année 1789. Le coffre peut s'ouvrir, et la presse peut imprimer la Déclaration pour tout Paris. Mais n'oubliez pas : nous, les femmes, n'avons pas encore les mêmes droits que les hommes. Ce combat-là continue."}},
    ]}


def main(dest):
    os.makedirs(dest, exist_ok=True)
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
