# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) du jeu « L'Exposition universelle » (l'âge industriel en France).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades Grand reporter et
Rédacteur en chef (vingt-mille-lieues/outils/immersif/grades/age_industriel_s*.py). Ne modifier une phrase qu'ici.
Bilan nuancé : progrès technique et enrichissement, mais travail épuisant, travail des enfants, dangers, pauvreté et pollution.
Sources : lois du 22 mars 1841, du 19 mai 1874 et du 2 novembre 1892 (textes publiés par le ministère du Travail) ; Écomusée
Creusot-Montceau, ville du Creusot ; Musée de la mine de Blanzy ; RATP ; Ville de Paris ; Fondation Napoléon (grands magasins
sous le Second Empire) ; Société d'exploitation de la tour Eiffel ; Maison Nicéphore Niépce. Points à relire : A-VERIFIER.md."""

# ---------------------------------------------------------------- Leçon 1 : énergies et machines
E_AVANT = "Avant le XIXe siècle, on utilise surtout la force des bras, des animaux, de l'eau et du vent."
E_VAPEUR = "La machine à vapeur brûle du charbon pour chauffer de l'eau : la vapeur pousse un piston qui fait tourner une roue."
E_WATT = "En 1769, l'Écossais James Watt fait breveter une machine à vapeur améliorée, beaucoup plus efficace."
E_USAGES = "La machine à vapeur fait tourner les machines des usines, pompe l'eau des mines et fait avancer les locomotives et les bateaux."
E_CHARBON = "Le charbon devient la principale source d'énergie du XIXe siècle : c'est l'âge du charbon et de la vapeur."
E_REVOL = "Ce grand changement dans la manière de produire s'appelle la révolution industrielle : il commence au Royaume-Uni au XVIIIe siècle, puis gagne la France au XIXe siècle."
E_CREUSOT = "En 1836, les frères Adolphe et Eugène Schneider rachètent les forges du Creusot, en Saône-et-Loire ; l'usine fabrique bientôt des locomotives, des rails et des machines."
E_PILON = "En 1840, l'ingénieur François Bourdon y met au point le marteau-pilon à vapeur, qui forge d'énormes pièces de métal."
E_ELEC = "À la fin du XIXe siècle apparaît une nouvelle énergie, l'électricité, produite par des machines appelées dynamos."
E_LAMPE = "En 1879, l'Américain Thomas Edison met au point une lampe électrique à incandescence qui dure longtemps."
E_PETROLE = "Le pétrole sert d'abord à l'éclairage ; à la fin du siècle, il fait aussi rouler les premières automobiles."
LECON_ENERGIES = [("Les énergies d'autrefois", [E_AVANT]),
                  ("Le charbon et la vapeur", [E_VAPEUR, E_WATT, E_USAGES, E_CHARBON, E_REVOL]),
                  ("Le Creusot", [E_CREUSOT, E_PILON]),
                  ("De nouvelles énergies", [E_ELEC, E_LAMPE, E_PETROLE])]

# ---------------------------------------------------------------- Leçon 2 : le travail à la mine
M_HOUILLE = "Le charbon, appelé aussi houille, se trouve sous la terre : on l'atteint par des puits et des galeries creusés dans la mine."
M_BASSINS = "Les grands bassins houillers de France sont le Nord et le Pas-de-Calais, la Loire et, en Saône-et-Loire, le bassin de Blanzy et de Montceau-les-Mines."
M_CHEVALEMENT = "Au-dessus du puits, le chevalement porte les grandes roues des câbles qui font monter et descendre la cage."
M_TAILLE = "Au fond, dans la taille, le mineur abat le charbon avec un pic ; d'autres ouvriers chargent et poussent les wagonnets, appelés berlines."
M_CHEVAUX = "Des chevaux vivent au fond de la mine, dans des écuries, et tirent les berlines dans les galeries."
M_GALIBOT = "Des enfants travaillent aussi à la mine : les plus jeunes sont appelés les galibots."
M_LOI = "La loi du 19 mai 1874 interdit le travail au fond de la mine aux filles et aux femmes, et aux garçons de moins de 12 ans."
M_GRISOU = "Le grisou est un gaz invisible qui peut exploser au contact d'une flamme : c'est le coup de grisou."
M_LAMPE = "Pour limiter ce danger, les mineurs s'éclairent avec des lampes de sûreté, dont la flamme est entourée d'une toile métallique."
M_DANGERS = "Les éboulements, les inondations et les poussières qui abîment les poumons sont d'autres dangers du métier."
M_CITE = "Les familles de mineurs vivent souvent dans des cités ouvrières construites par la compagnie près des puits ; dans le Nord, on les appelle des corons."
M_COMPAGNIE = "La compagnie construit aussi des écoles, des églises et des magasins : elle contrôle ainsi une grande partie de la vie des mineurs."
M_GREVE = "Pour obtenir de meilleurs salaires et de meilleures conditions de travail, les mineurs font parfois grève."
LECON_MINE = [("Le charbon sous la terre", [M_HOUILLE, M_BASSINS, M_CHEVALEMENT]),
              ("Le travail au fond", [M_TAILLE, M_CHEVAUX, M_GALIBOT, M_LOI]),
              ("Un métier dangereux", [M_GRISOU, M_LAMPE, M_DANGERS]),
              ("La vie des mineurs", [M_CITE, M_COMPAGNIE, M_GREVE])]

# ---------------------------------------------------------------- Leçon 3 : l'usine et l'atelier
U_USINE = "Dans l'usine, des centaines d'ouvriers travaillent ensemble autour de machines actionnées par la vapeur."
U_FILATURE = "Dans une filature, les machines transforment le coton ou la laine en fil ; dans un tissage, d'autres machines fabriquent le tissu."
U_DIVISION = "Le travail est divisé : chaque ouvrier répète toujours le même geste, ce qui permet de produire plus vite et en grande quantité."
U_ATELIER = "Dans l'atelier, plus petit, quelques artisans et ouvriers fabriquent des objets à la main ou avec de petites machines."
U_HORAIRES = "Au milieu du XIXe siècle, une journée de travail à l'usine dure souvent plus de douze heures, six jours sur sept."
U_SALAIRE = "Les ouvriers sont payés à la journée ou à la pièce ; les femmes et les enfants reçoivent un salaire plus faible que les hommes."
U_REGLEMENT = "Une cloche ou une sirène annonce l'heure de l'embauche, et un règlement affiché fixe les horaires et les amendes."
U_VILLERME = "En 1840, le médecin Louis-René Villermé décrit la misère des ouvriers du textile et le travail épuisant des enfants."
U_LOI1841 = "La loi du 22 mars 1841 interdit d'employer les enfants de moins de 8 ans dans les grandes usines ; de 8 à 12 ans, ils ne doivent pas travailler plus de 8 heures par jour."
U_LOI1874 = "La loi du 19 mai 1874 porte l'âge minimum à 12 ans et crée quinze inspecteurs chargés de vérifier que la loi est appliquée."
U_ECOLE = "Depuis la loi du 28 mars 1882, l'école est obligatoire de 6 à 13 ans."
U_LOI1892 = "La loi du 2 novembre 1892 interdit en général le travail des enfants de moins de 13 ans et limite la journée à 10 heures avant 16 ans ; elle organise l'inspection du travail."
LECON_USINE = [("L'usine et l'atelier", [U_USINE, U_FILATURE, U_DIVISION, U_ATELIER]),
               ("La vie des ouvriers", [U_HORAIRES, U_SALAIRE, U_REGLEMENT]),
               ("Protéger les enfants", [U_VILLERME, U_LOI1841, U_LOI1874, U_ECOLE, U_LOI1892])]

# ---------------------------------------------------------------- Leçon 4 : les grands magasins et la ville industrielle
V_EXODE = "Avec l'industrie, les villes grandissent : beaucoup de paysans quittent les campagnes pour travailler en ville ; c'est l'exode rural."
V_QUARTIERS = "Dans la ville industrielle, les quartiers ouvriers, aux logements petits et serrés près des usines, s'opposent aux beaux quartiers de la bourgeoisie."
V_HAUSSMANN = "Entre 1853 et 1870, le préfet Haussmann transforme Paris : il fait percer de larges avenues bordées d'immeubles de pierre."
V_IMMEUBLE = "Dans un immeuble haussmannien, il y a souvent des boutiques au rez-de-chaussée ; les familles riches habitent les premiers étages, avec un balcon, et les domestiques logent sous les toits, dans les chambres de bonne."
V_GARES = "De grandes gares de fer et de verre accueillent les trains qui relient la ville au reste du pays."
V_TRANSPORTS = "Pour se déplacer en ville, on prend l'omnibus tiré par des chevaux, puis le tramway, et, à Paris, le métro à partir de 1900."
V_BONMARCHE = "En 1852, Aristide Boucicaut s'associe au magasin Au Bon Marché, à Paris, et en fait le premier grand magasin."
V_PRINTEMPS = "En 1865, Jules Jaluzot ouvre à son tour les grands magasins du Printemps."
V_NOUVEAU = "Dans un grand magasin, les prix sont fixes et écrits sur une étiquette, on entre librement, on touche les objets et on peut même rendre un article."
V_SERIE = "Les grands magasins vendent en grande quantité des produits fabriqués en série dans les usines : vêtements, tissus, objets pour la maison."
V_PUB = "Ils attirent les clients avec des vitrines, des catalogues envoyés par la poste et des soldes."
V_EMPLOYES = "Des centaines d'employés et de vendeuses y travaillent de longues journées, en obéissant à un règlement strict."
LECON_VILLE = [("La ville grandit", [V_EXODE, V_QUARTIERS, V_GARES, V_TRANSPORTS]),
               ("Paris transformé", [V_HAUSSMANN, V_IMMEUBLE]),
               ("Les grands magasins", [V_BONMARCHE, V_PRINTEMPS, V_NOUVEAU, V_SERIE, V_PUB, V_EMPLOYES])]

# ---------------------------------------------------------------- Leçon 5 : le progrès technique et l'Exposition universelle
P_TRAIN1 = "En 1827, la première ligne de chemin de fer française relie Saint-Étienne à Andrézieux pour transporter du charbon."
P_TRAIN2 = "En 1837, la ligne de Paris à Saint-Germain-en-Laye est la première ligne française construite pour les voyageurs."
P_TRAIN3 = "Grâce au train, les marchandises et les voyageurs circulent beaucoup plus vite et moins cher."
P_TELEGRAPHE = "Le télégraphe électrique transmet des messages par des fils, en quelques minutes, d'une ville à l'autre."
P_NIEPCE = "Vers 1827, Nicéphore Niépce réalise à Saint-Loup-de-Varennes, près de Chalon-sur-Saône, la plus ancienne photographie conservée."
P_DAGUERRE = "En 1839, le procédé de Louis Daguerre, le daguerréotype, fait connaître la photographie dans le monde entier."
P_ECLAIRAGE = "À la fin du siècle, l'électricité commence à éclairer les rues et les maisons et à faire rouler les tramways."
P_EXPOS = "Les Expositions universelles présentent au monde les dernières inventions : Paris en organise plusieurs, notamment en 1889 et en 1900."
P_EIFFEL = "Pour l'Exposition de 1889, qui célèbre le centenaire de la Révolution, l'ingénieur Gustave Eiffel construit une tour de fer de 300 mètres, achevée le 31 mars 1889."
P_GALERIE = "La même année, la Galerie des machines, un immense hall de fer et de verre, présente les machines les plus modernes."
P_METRO = "Le 19 juillet 1900, pendant l'Exposition universelle, la première ligne du métro de Paris est ouverte entre la porte Maillot et la porte de Vincennes."
P_OMBRE = "Le progrès technique ne profite pas à tous de la même façon : beaucoup d'ouvriers restent pauvres, et la fumée des usines salit l'air des villes."
LECON_PROGRES = [("Des transports plus rapides", [P_TRAIN1, P_TRAIN2, P_TRAIN3]),
                 ("Communiquer, voir, éclairer", [P_TELEGRAPHE, P_NIEPCE, P_DAGUERRE, P_ECLAIRAGE]),
                 ("Les Expositions universelles", [P_EXPOS, P_EIFFEL, P_GALERIE, P_METRO]),
                 ("Un progrès pour tous ?", [P_OMBRE])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
