# -*- coding: utf-8 -*-
"""Génère dialogues.json (L'Exposition universelle). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés (aucune personne réelle ne parle). 1900 : l'inspecteur du travail Augustin Delorme prépare le
pavillon du Travail de l'Exposition universelle ; il envoie des apprentis reporters recueillir cinq témoignages de l'âge industriel."""
import json, os, sys

MOTS = ["VAPEUR", "CHARBON", "USINE", "MAGASIN", "PROGRÈS"]
PHRASE = "La VAPEUR et le CHARBON font tourner les machines ; l'USINE produit en grand et le grand MAGASIN vend à tous ; le PROGRÈS change la ville et la vie, mais pas de la même façon pour tout le monde."

DIALOGUES = {
    "metadata": {"jeu": "L'Exposition universelle",
                 "sujet": "L'âge industriel en France : énergies et machines, travail à la mine, à l'usine et à l'atelier, grands magasins, ville industrielle, progrès technique — histoire, cycle 3",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Prolonge « L'Atelier de l'inventeur » (n°04, objets techniques) et « La Centrale en panne » (n°14, électricité) ; prépare « Le Traité perdu de Rome » (n°22 : le charbon et l'acier de la CECA).",
                 "sources": "Programme d'histoire du cycle 3 (BO n° 22 du 28 mai 2026) ; lois de 1841, 1874 et 1892 ; Écomusée Creusot-Montceau ; Musée de la mine de Blanzy ; Ville de Paris ; RATP ; tour Eiffel ; Maison Nicéphore Niépce. Détail : README.md, section Sources.",
                 "vigilance": "Ni tout progrès ni toute misère : le jeu montre les deux faces de l'âge industriel ; le travail des enfants est un fait historique traité sans complaisance ni scène dramatique ; personnages inventés ; les personnes réelles ne parlent jamais."},
    "personnages": {"emile": {"nom": "Émile", "role": "Ingénieur aux forges du Creusot"},
                    "joseph": {"nom": "Joseph", "role": "Mineur à Montceau-les-Mines, père de Louis, un galibot de 13 ans"},
                    "marie": {"nom": "Marie", "role": "Ouvrière dans une filature de laine"},
                    "celeste": {"nom": "Céleste", "role": "Vendeuse dans un grand magasin de Paris"},
                    "augustin": {"nom": "Augustin", "role": "Inspecteur du travail, organisateur du pavillon du Travail"}},
    "intro_accueil": "Bonjour, je suis Augustin Delorme, inspecteur du travail. Nous sommes à Paris, en 1900, pendant l'Exposition universelle. On m'a confié le pavillon du Travail, mais il est encore vide : je n'ai que cinq vitrines et un coffret fermé. J'ai besoin d'apprentis reporters. Allez recueillir cinq témoignages : à la forge, à la mine, à l'usine, au grand magasin et ici, à l'Exposition. Chaque témoin vous donnera un mot. Avec les cinq mots, nous ouvrirons le coffret, et nous montrerons aux visiteurs le vrai visage de l'industrie : ses réussites et ses peines.",
    "salles": [
        {"num": 1, "titre": "Les forges du Creusot", "decor": "forge", "motCle": MOTS[0], "lieu": "La grande halle des forges du Creusot, en Saône-et-Loire, en 1900",
         "description": "Une halle immense et sombre, éclairée par la lueur orange d'un four ; au centre, un gigantesque marteau-pilon à vapeur ; des rails empilés, une locomotive neuve sur une voie, des cartons de dessins sur un pupitre et une petite machine à vapeur de démonstration.",
         "sens": ["À voir : la lueur orange du métal chauffé", "À entendre : le choc sourd du marteau-pilon", "À toucher : la chaleur qui sort du four"],
         "dialogue_intro": {"perso": "emile", "nom": "Émile", "texte": "Bienvenue au Creusot, reporters ! Je suis Émile, ingénieur. Ici, tout marche à la vapeur, et la vapeur marche au charbon. Pour comprendre l'industrie, il faut d'abord comprendre ses machines et ses énergies. Suivez-moi, mais restez loin du marteau-pilon !"},
         "dialogue_reussite": {"perso": "emile", "nom": "Émile", "texte": "Bravo ! Votre premier mot est <b>VAPEUR</b>. Mais sans charbon, pas de vapeur. Prenez le train pour Montceau-les-Mines, tout près d'ici : Joseph vous montrera d'où vient le charbon."}},
        {"num": 2, "titre": "La mine de Montceau", "decor": "mine", "motCle": MOTS[1], "lieu": "Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900",
         "description": "Au pied d'un haut chevalement de fer, la lampisterie où brillent des rangées de lampes de mineurs, des berlines chargées de charbon sur des rails, une entrée d'écurie, un tableau des équipes et l'ouverture du puits protégée par une barrière.",
         "sens": ["À voir : les rangées de lampes de mineurs", "À entendre : le grincement des câbles du chevalement", "À toucher : la poussière noire qui colle aux doigts"],
         "dialogue_intro": {"perso": "joseph", "nom": "Joseph", "texte": "Bonjour, je suis Joseph, mineur, et voici mon fils Louis. Chaque matin, nous descendons très profond sous la terre. Le charbon fait tourner toute la France, mais notre métier est dur et dangereux. Je veux que vos lecteurs le sachent."},
         "dialogue_reussite": {"perso": "joseph", "nom": "Joseph", "texte": "Merci, reporters. Votre deuxième mot est <b>CHARBON</b>. Notre charbon part en train vers les usines. Allez voir Marie, à la filature : elle vous dira ce que l'on vit derrière les murs d'une usine."}},
        {"num": 3, "titre": "La filature", "decor": "filature", "motCle": MOTS[2], "lieu": "La salle des machines d'une filature de laine, en 1900",
         "description": "Une longue salle éclairée par de grandes verrières, des rangées de machines à filer reliées par des courroies, des bobines de fil blanc, une horloge au mur, un règlement affiché près de la porte et un bureau vitré de contremaître.",
         "sens": ["À voir : les courroies qui tournent au plafond", "À entendre : le vacarme des machines", "À toucher : la laine douce des bobines"],
         "dialogue_intro": {"perso": "marie", "nom": "Marie", "texte": "Bonjour, je m'appelle Marie. Je travaille ici depuis l'âge de treize ans. Avant, ma mère y travaillait déjà, et elle avait commencé bien plus jeune. Les machines vont vite, il faut suivre. Regardez bien, et notez tout : les lois ont changé, mais la journée reste longue."},
         "dialogue_reussite": {"perso": "marie", "nom": "Marie", "texte": "C'est bien noté. Votre troisième mot est <b>USINE</b>. Le fil que nous faisons devient du tissu, puis des robes vendues à Paris. Céleste, une amie vendeuse, vous attend dans un grand magasin."}},
        {"num": 4, "titre": "Le grand magasin", "decor": "magasin", "motCle": MOTS[3], "lieu": "Le grand hall d'un grand magasin parisien, en 1900",
         "description": "Un hall immense sous une verrière, des balcons de fer forgé sur plusieurs étages, des comptoirs couverts de tissus et de gants, des étiquettes de prix, une pile de catalogues, un plan de Paris encadré au mur et un grand escalier.",
         "sens": ["À voir : la lumière qui tombe de la verrière", "À entendre : le brouhaha des clients", "À toucher : la soie fraîche des rubans"],
         "dialogue_intro": {"perso": "celeste", "nom": "Céleste", "texte": "Bonjour et bienvenue ! Je suis Céleste, vendeuse au rayon des tissus. Ici, tout le monde peut entrer, regarder, toucher. C'est nouveau, vous savez ! Mais derrière les vitrines, il y a toute une ville qui change. Je vous la montre."},
         "dialogue_reussite": {"perso": "celeste", "nom": "Céleste", "texte": "Parfait ! Votre quatrième mot est <b>MAGASIN</b>. Vite, prenez le métro tout neuf jusqu'à l'Exposition : l'inspecteur Augustin vous attend au pied de la tour Eiffel."}},
        {"num": 5, "titre": "L'Exposition universelle", "decor": "exposition", "motCle": MOTS[4], "lieu": "Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900",
         "description": "Un pavillon de fer et de verre presque vide, cinq vitrines à remplir, une grande frise à installer, des panneaux à remplir, un coffret de fer fermé par trois molettes, et, par les fenêtres, la tour Eiffel et les palais illuminés de l'Exposition.",
         "sens": ["À voir : la tour Eiffel derrière les vitres", "À entendre : la foule des visiteurs de l'Exposition", "À toucher : le métal froid du coffret"],
         "dialogue_intro": {"perso": "augustin", "nom": "Augustin", "texte": "Vous voilà, reporters ! Vos carnets sont pleins. Il reste à tout mettre en ordre : la frise des inventions, les panneaux, et le coffret. Les visiteurs vont admirer la tour et le métro. Nous allons aussi leur montrer ceux qui ont fait ce progrès."},
         "dialogue_fin": {"perso": "augustin", "nom": "Augustin", "texte": "Le dernier mot est <b>PROGRÈS</b>. Le coffret s'ouvre : vos cinq témoignages rempliront les vitrines. Grâce à vous, les visiteurs verront les machines, mais aussi les mineurs, les ouvrières et les vendeuses. Merci, reporters !"}},
    ]}


def main(dest):
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
