# -*- coding: utf-8 -*-
"""Génère age-industriel/assets/data/lecons.json (5 leçons). Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
from schemas import vapeur, mine, ville, FRISE_LOIS, FRISE_PROGRES
import fiches as F

BO = "Programme d'histoire du cycle 3 (BO n° 22 du 28 mai 2026), l'âge industriel en France ; progression de l'enseignant : thème 5, année B, période 5"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, schema_titre, svg, sources, document=None):
    l = {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
         "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
         "schema": {"titre": schema_titre, "svg": svg}}
    if document:
        l["document"] = document
    l["sources"] = sources
    return l


LECONS = [
    L("energies", 1, "Énergies et machines",
      ["Savoir qu'avant l'industrie on utilise la force des bras, des animaux, de l'eau et du vent",
       "Expliquer simplement comment marche une machine à vapeur", "Savoir que le charbon est l'énergie principale du XIXe siècle",
       "CM2 : dater Watt (1769), les Schneider au Creusot (1836), le marteau-pilon (1840), la lampe d'Edison (1879)"],
      "<h4>Les énergies d'autrefois</h4><p>Pendant des siècles, on utilise la force des <b>bras</b>, des <b>animaux</b>, de l'<b>eau</b> et du <b>vent</b> (les moulins).</p>"
      "<h4>Le charbon et la vapeur</h4><p>La <b>machine à vapeur</b> brûle du <b>charbon</b> pour chauffer de l'eau. La vapeur pousse un piston qui fait tourner une roue. Elle fait marcher les machines des usines, les <b>locomotives</b> et les bateaux. Ce grand changement s'appelle la <b>révolution industrielle</b>.</p>"
      "<h4>Le Creusot</h4><p>Au <b>Creusot</b>, en Saône-et-Loire, une grande usine fabrique des locomotives, des rails et des machines. Son énorme <b>marteau-pilon</b> forge le métal.</p>"
      "<h4>De nouvelles énergies</h4><p>À la fin du siècle arrivent l'<b>électricité</b> et le <b>pétrole</b>. La lampe électrique éclaire les maisons.</p>",
      F.html(F.LECON_ENERGIES),
      [("énergie", "ce qui permet de faire marcher une machine, de chauffer ou d'éclairer"), ("machine à vapeur", "machine où la vapeur d'eau, chauffée par le charbon, fait bouger un piston"),
       ("charbon (houille)", "roche noire qui brûle et que l'on extrait des mines"), ("révolution industrielle", "grand changement dans la manière de produire, avec des machines et des usines"),
       ("marteau-pilon", "énorme marteau actionné par la vapeur pour forger le métal"), ("dynamo", "machine qui produit de l'électricité")],
      "Comment marche une machine à vapeur", vapeur(), BO + " ; Écomusée Creusot-Montceau ; Ville du Creusot ; Musée des Arts et Métiers."),
    L("mine", 2, "Le travail à la mine",
      ["Décrire une mine : puits, chevalement, galeries, taille", "Raconter le travail des mineurs, des enfants et des chevaux",
       "Connaître les dangers de la mine (grisou, éboulements, poussières)", "CM2 : connaître la loi du 19 mai 1874 et la vie dans les cités minières"],
      "<h4>Le charbon sous la terre</h4><p>Le <b>charbon</b> est sous la terre. Pour l'atteindre, on creuse un <b>puits</b> et des <b>galeries</b>. En Saône-et-Loire, on l'extrait à <b>Montceau-les-Mines</b> et à Blanzy.</p>"
      "<h4>Le travail au fond</h4><p>Au fond, le <b>mineur</b> abat le charbon avec un <b>pic</b>. On le charge dans des wagonnets, les <b>berlines</b>, tirés par des <b>chevaux</b>. Des <b>enfants</b> travaillent aussi à la mine : on les appelle les <b>galibots</b>.</p>"
      "<h4>Un métier dangereux</h4><p>Le <b>grisou</b>, un gaz invisible, peut exploser. Les galeries peuvent s'effondrer. Les poussières abîment les poumons.</p>"
      "<h4>La vie des mineurs</h4><p>Les familles vivent dans des <b>cités</b> construites par la compagnie près des puits.</p>",
      F.html(F.LECON_MINE),
      [("puits", "trou vertical qui descend jusqu'au charbon"), ("chevalement", "tour au-dessus du puits qui porte les roues des câbles"),
       ("galerie", "couloir creusé sous la terre"), ("taille", "endroit où le mineur abat le charbon"),
       ("galibot", "jeune garçon qui travaille à la mine"), ("grisou", "gaz de la mine qui peut exploser"), ("coron", "rangée de maisons de mineurs, dans le Nord")],
      "Coupe d'une mine de charbon", mine(5, avec_noms=True), BO + " ; Écomusée Creusot-Montceau ; Musée de la mine de Blanzy ; loi du 19 mai 1874."),
    L("usine", 3, "L'usine et l'atelier",
      ["Distinguer l'usine et l'atelier", "Décrire la vie des ouvriers : horaires, salaires, règlement, travail divisé",
       "Savoir que des lois protègent peu à peu les enfants", "CM2 : connaître les lois de 1841, 1874 et 1892 et l'école obligatoire (1882)"],
      "<h4>L'usine et l'atelier</h4><p>Dans l'<b>usine</b>, des centaines d'<b>ouvriers</b> travaillent autour de grandes machines. Chacun répète toujours le même geste. Dans l'<b>atelier</b>, plus petit, quelques artisans fabriquent des objets à la main.</p>"
      "<h4>La vie des ouvriers</h4><p>Les journées sont très longues : souvent plus de <b>douze heures</b>. Les femmes et les enfants sont moins payés que les hommes. Une <b>sirène</b> annonce l'embauche.</p>"
      "<h4>Protéger les enfants</h4><p>Des enfants travaillent dans les usines. Des <b>lois</b> le limitent peu à peu : en <b>1841</b>, pas avant 8 ans ; en <b>1874</b>, pas avant 12 ans ; en <b>1892</b>, en général pas avant 13 ans. Des <b>inspecteurs</b> contrôlent les usines. Depuis <b>1882</b>, l'école est obligatoire.</p>",
      F.html(F.LECON_USINE),
      [("usine", "grand bâtiment où des ouvriers produisent en grande quantité avec des machines"), ("atelier", "petit lieu de travail d'artisans"),
       ("ouvrier", "personne qui travaille de ses mains contre un salaire"), ("filature", "usine qui fabrique du fil"),
       ("salaire", "argent reçu en échange d'un travail"), ("inspecteur du travail", "fonctionnaire qui vérifie que les lois sur le travail sont respectées")],
      "Les lois sur le travail des enfants", FRISE_LOIS(), BO + " ; lois du 22 mars 1841, du 19 mai 1874 et du 2 novembre 1892 ; loi du 28 mars 1882.",
      document={"type": "texte", "titre": "Ce que disent les lois (extraits simplifiés)",
                "contenu": "Loi du 22 mars 1841 : pas d'enfant de moins de 8 ans dans les grandes usines ; 8 heures par jour au plus de 8 à 12 ans. Loi du 19 mai 1874 : âge minimum de 12 ans ; pas de fond de la mine pour les filles et les femmes ; quinze inspecteurs. Loi du 2 novembre 1892 : en général pas de travail avant 13 ans ; 10 heures par jour au plus avant 16 ans ; pas de travail de nuit avant 18 ans.",
                "source": "Textes des lois publiés par le ministère du Travail."}),
    L("ville", 4, "Les grands magasins et la ville industrielle",
      ["Savoir que les villes grandissent avec l'industrie (exode rural)", "Distinguer quartiers ouvriers et beaux quartiers",
       "Décrire un grand magasin et ses nouveautés", "CM2 : dater le Bon Marché (1852), le Printemps (1865), les travaux d'Haussmann (1853-1870)"],
      "<h4>La ville grandit</h4><p>Beaucoup de paysans quittent les campagnes pour travailler en ville : c'est l'<b>exode rural</b>. Les ouvriers vivent dans des <b>quartiers ouvriers</b>, près des usines, dans des logements petits et serrés. Les bourgeois habitent les <b>beaux quartiers</b>.</p>"
      "<h4>Paris transformé</h4><p>À Paris, le préfet <b>Haussmann</b> fait percer de larges avenues bordées d'immeubles de pierre. De grandes <b>gares</b> accueillent les trains. On se déplace en omnibus, en tramway, puis en <b>métro</b>.</p>"
      "<h4>Les grands magasins</h4><p>Le <b>Bon Marché</b> et le <b>Printemps</b> sont de grands magasins. Les <b>prix sont fixes</b>, on entre librement et on peut rendre un article. On y vend des produits fabriqués en série dans les usines.</p>",
      F.html(F.LECON_VILLE),
      [("exode rural", "départ des habitants des campagnes vers les villes"), ("quartier ouvrier", "quartier où vivent les ouvriers, près des usines"),
       ("bourgeoisie", "groupe des familles riches : patrons, banquiers, commerçants"), ("grand magasin", "très grand magasin où l'on vend de tout, à prix fixes"),
       ("en série", "fabriqué en grand nombre, tous pareils"), ("omnibus", "voiture publique tirée par des chevaux")],
      "Plan d'une ville industrielle", ville(5, avec_noms=True), BO + " ; Ville de Paris ; Fondation Napoléon ; RATP."),
    L("progres", 5, "Le progrès technique et l'Exposition universelle",
      ["Connaître des inventions de l'âge industriel : train, télégraphe, photographie, électricité, métro",
       "Savoir ce qu'est une Exposition universelle ; connaître la tour Eiffel (1889)", "Comprendre que le progrès ne profite pas à tous de la même façon",
       "CM2 : dater 1827, 1837, 1839, 1879, 31 mars 1889, 19 juillet 1900"],
      "<h4>Des transports plus rapides</h4><p>Le <b>train</b> se développe : en <b>1837</b>, une première ligne transporte des voyageurs de Paris à Saint-Germain-en-Laye. On voyage plus vite et moins cher.</p>"
      "<h4>Communiquer, voir, éclairer</h4><p>Le <b>télégraphe</b> envoie des messages par des fils. Vers 1827, <b>Nicéphore Niépce</b>, en Saône-et-Loire, réalise la plus ancienne photographie conservée. L'<b>électricité</b> éclaire les rues.</p>"
      "<h4>Les Expositions universelles</h4><p>Paris organise des <b>Expositions universelles</b> pour montrer les inventions. Pour celle de <b>1889</b>, Gustave Eiffel construit une tour de fer de 300 mètres. En <b>1900</b>, la première ligne du <b>métro</b> ouvre.</p>"
      "<h4>Un progrès pour tous ?</h4><p>Beaucoup d'ouvriers restent pauvres, et la fumée des usines salit l'air.</p>",
      F.html(F.LECON_PROGRES),
      [("progrès technique", "amélioration des machines et des techniques"), ("Exposition universelle", "grande exposition où les pays montrent leurs inventions"),
       ("télégraphe", "appareil qui envoie des messages à distance par des fils"), ("photographie", "image fixée grâce à la lumière"),
       ("métro", "chemin de fer métropolitain, souvent sous la terre, dans une grande ville"), ("centenaire", "anniversaire des cent ans")],
      "Le progrès technique (1827-1900)", FRISE_PROGRES(), BO + " ; Société d'exploitation de la tour Eiffel ; RATP ; Maison Nicéphore Niépce ; Musée d'Orsay."),
]


def main(dest):
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
