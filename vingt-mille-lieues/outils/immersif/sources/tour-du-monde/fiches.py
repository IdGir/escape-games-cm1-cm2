# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) de la version immersive du « Tour du monde en 80 jours » (géographie).
Utilisées mot pour mot : (1) dans lecons.json (gen_donnees.py), (2) dans les justifications des grades lieutenant et second
(grades/tour_du_monde_s*.py). Ne modifier une phrase qu'ici.
Sources (vérifiées le 24/12/2026, détail dans immersifs/tour-du-monde/A-VERIFIER.md) : programme d'histoire-géographie du cycle 3
(arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026) ; J. Verne, « Le Tour du monde en quatre-vingts jours » (1872-1873, Wikisource,
chapitres III et XXXVII) ; NOAA (océans) ; Météo-France (température et altitude) ; Royal Museums Greenwich (méridien, 1884) ;
fuseaux horaires d'hiver (timeanddate.com)."""

# ---------------------------------------------------------------- Leçon 1 : le planisphère (escale 1)
PL_DEF = "Un planisphère est une carte qui représente toute la surface de la Terre à plat."
PL_DEFORME = "Comme on aplatit une sphère, les formes des continents sont un peu déformées, surtout près des pôles."
PL_EAU = "Les océans couvrent plus de 70 % de la surface de la Terre : il y a beaucoup plus d'eau que de terres."
PL_CONT = "Les continents sont de très grandes étendues de terre : l'Afrique, l'Amérique du Nord, l'Amérique du Sud, l'Antarctique, l'Asie, l'Europe et l'Océanie."
PL_ASIE = "L'Asie est le plus vaste et le plus peuplé des continents."
PL_ANTARCTIQUE = "L'Antarctique, autour du pôle Sud, est couvert de glace et n'a pas d'habitants permanents."
PL_OCEANS = "On compte cinq océans : le Pacifique, l'Atlantique, l'Indien, l'Austral et l'Arctique."
PL_PACIFIQUE = "Le Pacifique est le plus grand océan ; l'Arctique, autour du pôle Nord, est le plus petit."
PL_RANG = "Du plus grand au plus petit, on trouve le Pacifique, l'Atlantique, l'Indien, l'Austral et l'Arctique."
PL_ATLANTIQUE = "L'océan Atlantique sépare l'Europe et l'Afrique de l'Amérique."
PL_EQUATEUR = "L'équateur est une ligne imaginaire qui partage la Terre en deux moitiés : l'hémisphère nord et l'hémisphère sud."
PL_HEMIS = "L'équateur traverse l'Afrique et l'Amérique du Sud ; l'Europe et l'Amérique du Nord sont entièrement dans l'hémisphère nord, l'Australie et l'Antarctique entièrement dans l'hémisphère sud."
LECON_PLANISPHERE = [("Une carte de toute la Terre", [PL_DEF, PL_DEFORME, PL_EAU]),
                     ("Les continents", [PL_CONT, PL_ASIE, PL_ANTARCTIQUE]),
                     ("Les océans et l'équateur", [PL_OCEANS, PL_PACIFIQUE, PL_RANG, PL_ATLANTIQUE, PL_EQUATEUR, PL_HEMIS])]

# ---------------------------------------------------------------- Leçon 2 : se déplacer (escale 2)
D_ITIN = "Un itinéraire est la liste, dans l'ordre, des lieux par lesquels on passe pour aller d'un point à un autre."
D_CARDINAUX = "Les quatre points cardinaux sont le nord, l'est, le sud et l'ouest ; sur la plupart des cartes, le nord est en haut."
D_EST = "Phileas Fogg voyage toujours vers l'est : Londres, Suez, Bombay, Calcutta, Hong Kong, Yokohama, San Francisco, New York, puis de nouveau Londres."
D_CANAL = "Un canal maritime est un passage creusé par les hommes pour relier deux mers."
D_DETROIT = "Un détroit est un passage naturel, entre deux terres, qui relie deux mers ou deux océans."
D_SUEZ = "Le canal de Suez, en Égypte, est inauguré le 17 novembre 1869 : il relie la mer Méditerranée à la mer Rouge."
D_AFRIQUE = "Avant lui, les navires qui allaient d'Europe en Inde devaient contourner toute l'Afrique par le cap de Bonne-Espérance."
D_PANAMA = "Le canal de Panama, ouvert en 1914, relie l'océan Atlantique à l'océan Pacifique."
D_GIBRALTAR = "Le détroit de Gibraltar relie l'océan Atlantique à la mer Méditerranée."
D_MALACCA = "Le détroit de Malacca relie l'océan Indien à la mer de Chine méridionale."
D_SINGAPOUR = "Entre Calcutta et Hong Kong, le paquebot de Fogg franchit le détroit de Malacca et fait escale à Singapour pour son charbon."
LECON_DEPLACER = [("Un itinéraire", [D_ITIN, D_CARDINAUX, D_EST]),
                  ("Canaux et détroits", [D_CANAL, D_DETROIT]),
                  ("Les grands passages du monde", [D_SUEZ, D_AFRIQUE, D_PANAMA, D_GIBRALTAR, D_MALACCA, D_SINGAPOUR])]

# ---------------------------------------------------------------- Leçon 3 : climats et paysages (escale 3)
C_DEF = "Le climat d'un lieu, c'est le temps qu'il y fait en moyenne, année après année : les températures et les pluies."
C_ZONES = "On distingue trois grandes zones : la zone chaude autour de l'équateur, deux zones tempérées et deux zones froides autour des pôles."
C_FRANCE = "La France se trouve dans la zone tempérée de l'hémisphère nord : on y vit quatre saisons."
C_LATITUDE = "Plus on s'éloigne de l'équateur vers un pôle, plus il fait froid en moyenne."
C_ALTITUDE = "En montagne, la température baisse quand on monte : environ 6,5 °C de moins tous les 1 000 mètres."
C_HIMALAYA = "C'est pourquoi les sommets de l'Himalaya restent enneigés, même dans un pays chaud comme l'Inde."
C_EQUATORIAL = "Le climat équatorial est chaud et humide toute l'année : il donne la forêt dense."
C_TROPICAL = "Le climat tropical alterne une saison sèche et une saison des pluies : il donne la savane."
C_ARIDE = "Le climat aride, celui des déserts chauds comme le Sahara, est très sec : il ne pleut presque jamais."
C_OCEANIQUE = "Le climat océanique, en Angleterre ou en Bretagne, est doux et pluvieux."
C_MONTAGNARD = "Le climat montagnard est plus froid à cause de l'altitude."
C_POLAIRE = "Le climat polaire est glacé presque toute l'année : c'est le domaine de la banquise et des glaciers."
LECON_CLIMATS = [("Qu'est-ce que le climat ?", [C_DEF, C_ZONES, C_FRANCE]),
                 ("Latitude et altitude", [C_LATITUDE, C_ALTITUDE, C_HIMALAYA]),
                 ("Des climats et des paysages", [C_EQUATORIAL, C_TROPICAL, C_ARIDE, C_OCEANIQUE, C_MONTAGNARD, C_POLAIRE])]

# ---------------------------------------------------------------- Leçon 4 : lire une carte, l'échelle, les transports (escale 4)
T_ELEMENTS = "Une carte comporte un titre, une légende, une orientation (la flèche du nord) et une échelle."
T_LEGENDE = "La légende explique ce que veulent dire les couleurs et les symboles de la carte."
T_ECHELLE = "L'échelle indique combien de kilomètres réels représente un centimètre sur la carte."
T_CALCUL = "Pour trouver une distance réelle, on multiplie la mesure sur la carte par la valeur d'un centimètre : avec 1 cm pour 500 km, 8 cm représentent 8 × 500 = 4 000 km."
T_INVERSE = "Pour trouver la mesure sur la carte, on divise la distance réelle par la valeur d'un centimètre."
T_VOL = "Sur une carte, on mesure souvent la distance à vol d'oiseau, en ligne droite ; la route ou la voie ferrée est en général plus longue."
T_VAPEUR = "En 1872, deux inventions raccourcissent les voyages : le train à vapeur sur terre et le paquebot à vapeur sur mer."
T_TRANSCONT = "Depuis 1869, une voie ferrée relie la côte du Pacifique aux lignes de l'est des États-Unis : on peut traverser le pays en train."
T_FOGG = "Pour son tour du monde, Phileas Fogg emprunte des paquebots, des trains, des voitures, des yachts, des navires de commerce, des traîneaux et même un éléphant."
T_AVION = "L'automobile à essence (1886) et l'avion (premier vol d'un avion à moteur en 1903) n'existent pas encore."
T_AMERIQUE = "Aux États-Unis, Fogg manque son train à Fort Kearney ; un traîneau à voile le conduit sur la neige jusqu'à Omaha, où il reprend le train pour Chicago puis New York."
LECON_CARTE = [("Les éléments d'une carte", [T_ELEMENTS, T_LEGENDE, T_ECHELLE]),
               ("Calculer avec l'échelle", [T_CALCUL, T_INVERSE, T_VOL]),
               ("Voyager en 1872", [T_VAPEUR, T_TRANSCONT, T_FOGG, T_AMERIQUE, T_AVION])]

# ---------------------------------------------------------------- Leçon 5 : méridiens et fuseaux horaires (escale 5)
F_PARALLELES = "Les parallèles sont des cercles imaginaires parallèles à l'équateur ; ils servent à mesurer la latitude, de 0° à 90° nord ou sud."
F_MERIDIENS = "Les méridiens sont des demi-cercles imaginaires qui vont du pôle Nord au pôle Sud ; ils servent à mesurer la longitude, de 0° à 180° est ou ouest."
F_GREENWICH = "Le méridien de Greenwich, qui passe par l'observatoire royal près de Londres, est le méridien d'origine : sa longitude est 0°."
F_1884 = "Il a été choisi comme méridien de référence pour le monde entier en 1884."
F_TOUR = "La Terre fait un tour complet sur elle-même, soit 360°, en 24 heures : elle tourne donc de 15° en une heure."
F_FUSEAUX = "La surface de la Terre est découpée en 24 fuseaux horaires."
F_EST = "Quand on passe d'un fuseau à son voisin vers l'est, on ajoute une heure ; vers l'ouest, on retire une heure."
F_HEURES = "Ainsi, quand il est midi à Londres en hiver, il est 13 h à Paris, 20 h à Hong Kong et 7 h à New York."
F_JOUR = "En allant toujours vers l'est, au-devant du Soleil, Phileas Fogg voit chaque jour durer un peu moins de 24 heures : sur le tour complet, il gagne 24 heures, soit un jour entier."
F_ERREUR = "Il croit être revenu à Londres le samedi 21 décembre 1872, avec cinq minutes de retard ; en réalité, on est le vendredi 20 décembre : il n'a mis que 79 jours."
F_GAGNE = "Le lendemain, samedi 21 décembre, il entre au Reform Club à 20 h 45, juste à temps : le pari est gagné."
LECON_FUSEAUX = [("Méridiens et parallèles", [F_PARALLELES, F_MERIDIENS, F_GREENWICH, F_1884]),
                 ("Les fuseaux horaires", [F_TOUR, F_FUSEAUX, F_EST, F_HEURES]),
                 ("Le jour gagné de Phileas Fogg", [F_JOUR, F_ERREUR, F_GAGNE])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
