# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) du jeu « Le Traité perdu de Rome » (la construction européenne).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades (europe_s*.py).
Ne modifier une phrase qu'ici.
Sources : Conseil de l'UE / Consilium (déclaration Schuman), France Diplomatie (CECA, traité de Paris), Commission européenne
(élargissements, Brexit), BCE et Banque de France (euro, zone euro), Parlement européen (institutions), Europa.eu (symboles).
Points à relire : A-VERIFIER.md. Personnages inventés ; les personnes réelles (Schuman, Monnet) ne parlent jamais."""

# ---------------------------------------------------------------- Leçon 1 : 1945, la paix et la reconstruction
R_GUERRE = "En 1945, à la fin de la Seconde Guerre mondiale, l'Europe est en ruines : des villes détruites, des millions de morts et de réfugiés."
R_RECONCILIER = "Après la guerre, il faut reconstruire les maisons, les usines et les ponts, mais surtout réconcilier les pays, en particulier la France et l'Allemagne."
R_MARSHALL = "Les États-Unis aident l'Europe à se reconstruire avec le plan Marshall, à partir de 1948."
R_SCHUMAN = "Le 9 mai 1950, le Français Robert Schuman, ministre des Affaires étrangères, propose de mettre en commun le charbon et l'acier pour rendre la guerre entre la France et l'Allemagne impossible."
R_MONNET = "Ce projet a été préparé en secret par Jean Monnet."
R_9MAI = "Le 9 mai est devenu la Journée de l'Europe."
R_PAIX = "En travaillant ensemble, les pays européens veulent que la paix dure : c'est le début de la construction européenne."
LECON_RECONSTRUCTION = [("Une Europe en ruines", [R_GUERRE]),
                        ("Réconcilier et reconstruire", [R_RECONCILIER, R_MARSHALL]),
                        ("La déclaration Schuman", [R_SCHUMAN, R_MONNET, R_9MAI, R_PAIX])]

# ---------------------------------------------------------------- Leçon 2 : la CECA
C_CECA = "La Communauté européenne du charbon et de l'acier (CECA) est créée par le traité de Paris, signé le 18 avril 1951."
C_SIX = "Six pays la fondent : la France, l'Allemagne de l'Ouest, l'Italie, la Belgique, les Pays-Bas et le Luxembourg."
C_CHARBON = "Le charbon et l'acier sont les deux matériaux qui servaient à fabriquer les armes et les machines de guerre."
C_COMMUN = "En mettant en commun le charbon et l'acier, les six pays ne peuvent plus préparer la guerre en secret."
C_VIGUEUR = "La CECA entre en vigueur le 23 juillet 1952."
C_SUPRA = "C'est la première organisation européenne supranationale : ses décisions s'imposent aux pays membres."
C_HAUTE = "Elle est dirigée par une Haute Autorité, dont le premier président est le Français Jean Monnet."
C_FIN = "La CECA disparaît en 2002, car le traité était prévu pour cinquante ans."
LECON_CECA = [("Le charbon et l'acier", [C_CECA, C_SIX, C_CHARBON]),
              ("Mettre en commun", [C_COMMUN, C_VIGUEUR, C_SUPRA]),
              ("La première communauté", [C_HAUTE, C_FIN])]

# ---------------------------------------------------------------- Leçon 3 : la CEE, le marché commun, les élargissements
E_ROME = "Le 25 mars 1957, les six mêmes pays signent les traités de Rome, qui créent la Communauté économique européenne (CEE)."
E_MARCHE = "La CEE installe un marché commun : les marchandises, les services, les personnes et les capitaux circulent librement entre les pays membres."
E_1958 = "Les traités de Rome entrent en vigueur le 1er janvier 1958."
E_ELARGISSEMENT = "Au fil des années, de nouveaux pays rejoignent la CEE puis l'Union : c'est l'élargissement."
E_1973 = "En 1973, le Danemark, l'Irlande et le Royaume-Uni rejoignent la CEE, qui passe de six à neuf membres."
E_1981 = "En 1981, la Grèce entre à son tour."
E_1986 = "En 1986, l'Espagne et le Portugal rejoignent la Communauté."
E_MASTRICHT = "En 1993, le traité de Maastricht transforme la CEE en Union européenne."
E_1995 = "En 1995, l'Autriche, la Finlande et la Suède entrent dans l'Union."
E_2004 = "En 2004, dix nouveaux pays rejoignent l'Union : c'est le plus grand élargissement de son histoire."
E_2007 = "En 2007, la Bulgarie et la Roumanie entrent dans l'Union."
E_2013 = "En 2013, la Croatie devient le vingt-huitième pays membre."
E_BREXIT = "Le 31 janvier 2020, le Royaume-Uni quitte l'Union européenne : c'est le Brexit."
E_27 = "Depuis 2020, l'Union européenne compte vingt-sept États membres."
LECON_CEE = [("Le marché commun", [E_ROME, E_MARCHE, E_1958]),
             ("Les élargissements", [E_ELARGISSEMENT, E_1973, E_1981, E_1986, E_MASTRICHT, E_1995, E_2004, E_2007, E_2013]),
             ("Le Brexit", [E_BREXIT, E_27])]

# ---------------------------------------------------------------- Leçon 4 : l'euro et les institutions
I_EURO = "L'euro est la monnaie unique de l'Union européenne."
I_1999 = "Le 1er janvier 1999, l'euro devient la monnaie des banques et des marchés financiers."
I_2002 = "Le 1er janvier 2002, les pièces et les billets en euros sont mis en circulation."
I_ZONE = "Tous les pays de l'Union n'utilisent pas l'euro : ceux qui l'utilisent forment la zone euro."
I_21 = "Depuis l'adhésion de la Bulgarie le 1er janvier 2026, la zone euro compte vingt et un pays."
I_PARLEMENT = "Le Parlement européen est élu au suffrage universel direct depuis 1979 : les citoyens européens élisent leurs députés."
I_COMMISSION = "La Commission européenne propose les lois et veille au respect des traités."
I_CONSEIL = "Le Conseil de l'Union européenne réunit les ministres des États membres pour voter les lois avec le Parlement."
I_COUR = "La Cour de justice de l'Union européenne veille au respect du droit européen."
LECON_INSTITUTIONS = [("La monnaie unique", [I_EURO, I_1999, I_2002, I_ZONE, I_21]),
                      ("Les institutions", [I_PARLEMENT, I_COMMISSION, I_CONSEIL, I_COUR])]

# ---------------------------------------------------------------- Leçon 5 : vivre en Europe
V_SYMBOLES = "L'Union européenne a des symboles : un drapeau, un hymne, une journée et une devise."
V_DRAPEAU = "Le drapeau européen montre douze étoiles d'or disposées en cercle sur un fond bleu."
V_HYMNE = "L'hymne européen est l'« Ode à la joie », tirée de la Neuvième Symphonie de Beethoven."
V_JOURNEE = "La Journée de l'Europe est célébrée le 9 mai, jour de la déclaration Schuman."
V_DEVISE = "La devise de l'Union européenne est « Unie dans la diversité »."
V_CIRCULER = "Dans l'espace Schengen, les personnes peuvent circuler librement, sans contrôle aux frontières."
V_ERASMUS = "Le programme Erasmus+ permet aux étudiants et aux jeunes de partir étudier ou se former dans un autre pays européen."
V_ETWINNING = "eTwinning relie les classes des différents pays européens pour travailler ensemble par internet."
V_ENFANTS = "Pour les enfants, l'Union européenne protège l'environnement, la sécurité des jouets et des aliments, et favorise les voyages et les échanges."
V_27 = "L'Union européenne compte vingt-sept pays, unis dans leur diversité."
LECON_CITOYEN = [("Les symboles", [V_SYMBOLES, V_DRAPEAU, V_HYMNE, V_JOURNEE, V_DEVISE]),
                 ("Circuler et échanger", [V_CIRCULER, V_ERASMUS, V_ETWINNING]),
                 ("L'Europe des enfants", [V_ENFANTS, V_27])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
