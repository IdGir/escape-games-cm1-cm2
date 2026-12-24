"""Salle 5 « La salle du plan d'action » : grades mousse, lieutenant, second (fiche : Atténuer ou s'adapter).
Neutralité politique : on décrit des actions possibles à chaque échelle, sans prendre parti."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "climat", "tests", "donnees"))
from fiches import *

FICHE = "« Atténuer ou s'adapter »"


def donnees(svg, bloc=None):
    d = {}
    d["e5-1"] = {
        "mousse": tri("Range chaque carte : atténuer (moins de gaz rejetés) ou s'adapter (vivre avec la chaleur) ?",
                      [("attenuer", "Atténuer"), ("adapter", "S'adapter")],
                      [("venir à l'école à vélo", "attenuer"), ("éteindre la lumière", "attenuer"), ("planter un arbre pour avoir de l'ombre", "adapter")],
                      ["Ouvre la fiche " + FICHE + ".", "Le vélo ne rejette pas de gaz.", "L'ombre protège de la chaleur."]),
        "lieutenant": tri("Range chaque action, puis choisis la phrase de la fiche qui définit atténuer.",
                          [("attenuer", "Atténuer : agir sur la cause"), ("adapter", "S'adapter : agir sur les conséquences")],
                          [("aller au sport en covoiturage", "attenuer"), ("acheter des fruits de saison", "attenuer"), ("éteindre les écrans au lieu de les laisser en veille", "attenuer"),
                           ("fermer les volets le jour pour garder la fraîcheur", "adapter"), ("créer un coin d'ombre dans la cour", "adapter"), ("arroser le potager avec l'eau de pluie récupérée", "adapter")],
                          ["Moins d'énergie, moins de gaz : atténuer.", "Se protéger de la chaleur ou du manque d'eau : s'adapter.", "Pour la justification : cherche « agir sur la cause »."],
                          J("Quelle phrase de la fiche définit atténuer ?", A_ATTENUER, [A_ADAPTER, A_ENSEMBLE, A_POSTES], pos=1)),
        "second": tri("Range chaque action dans l'une des trois colonnes, puis choisis la phrase de la fiche qui définit s'adapter.",
                      [("attenuer", "Atténuer"), ("adapter", "S'adapter"), ("deux", "Les deux à la fois")],
                      [("prendre le bus plutôt que la voiture", "attenuer"), ("réparer un objet au lieu de le racheter", "attenuer"),
                       ("choisir des cultures plus résistantes à la sécheresse", "adapter"), ("récupérer l'eau de pluie", "adapter"),
                       ("planter des arbres dans la cour : ombre en été, dioxyde de carbone absorbé en grandissant", "deux"),
                       ("isoler les murs de l'école : moins de chauffage en hiver, plus de fraîcheur en été", "deux")],
                      ["Une action peut réduire les gaz ET protéger de la chaleur.", "Lis bien les deux effets écrits sur les cartes longues.", "Pour la justification : cherche « agir sur les conséquences »."],
                      J("Quelle phrase de la fiche définit s'adapter ?", A_ADAPTER, [A_ATTENUER, A_ARBRES, A_CULTURES], pos=0)),
    }
    d["e5-2"] = {
        "mousse": assoc("Relie chaque moment de la journée à un geste pour le climat.",
                        [("se déplacer", "marcher ou pédaler"), ("manger", "finir son assiette"), ("se chauffer", "mettre un pull et baisser un peu le chauffage")],
                        ["Ouvre la fiche " + FICHE + ".", "Pédaler : se déplacer.", "Finir son assiette : ne pas gaspiller."]),
        "lieutenant": assoc("Relie chaque action d'adaptation au problème qu'elle aide à affronter, puis choisis la phrase de la fiche qui donne des exemples d'adaptation.",
                            [("planter des arbres dans la cour", "la chaleur en été"), ("récupérer l'eau de pluie", "le manque d'eau pendant les sécheresses"),
                             ("choisir des cultures résistantes", "les récoltes menacées par la sécheresse"), ("fermer les volets le jour", "les logements trop chauds pendant les canicules")],
                            ["L'ombre rafraîchit.", "L'eau de pluie gardée sert quand il ne pleut plus.", "Pour la justification : cherche « cours d'école »."],
                            J("Quelle phrase de la fiche donne des exemples d'adaptation pour la ville et l'école ?", A_ARBRES, [A_GESTES, A_CULTURES, A_TRACC], pos=2)),
        "second": assoc("Chacun peut agir à son échelle. Relie chaque acteur à une action possible, puis choisis la phrase de la fiche qui dit à quelles échelles on agit.",
                        [("l'élève", "venir à pied et ne pas gaspiller"), ("l'école", "végétaliser la cour"), ("la commune", "aménager des pistes cyclables"),
                         ("l'agricultrice", "choisir des variétés qui supportent la sécheresse"), ("le pays", "fixer un réchauffement de référence pour préparer l'adaptation")],
                        ["Le pays : la trajectoire de référence.", "La cour appartient à l'école.", "Pour la justification : cherche « de la commune et du pays »."],
                        J("Quelle phrase de la fiche dit à quelles échelles on agit ?", A_ENSEMBLE, [A_TRACC, A_POSTES, A_ADAPTER], pos=3)),
    }
    d["e5-3"] = {
        "mousse": code("Écris la première lettre de chacun des cinq mots-clés, dans l'ordre des salles. Ta fiche de mission peut t'aider.",
                       [("Premières lettres", "OMEPP", 5, False)],
                       ["Ouvre ta fiche de mission.", "Salle 1 : O comme OBSERVER.", "Salle 5 : P comme PLANTER."]),
        "lieutenant": code("Écris la première lettre, puis la deuxième lettre, de chacun des cinq mots-clés, dans l'ordre des salles. Choisis ensuite la phrase de la fiche qui donne des gestes pour atténuer.",
                           [("Premières lettres", "OMEPP", 5, False), ("Deuxièmes lettres", "BECRL", 5, False)],
                           ["OBSERVER, MESURER, ÉCONOMISER, PROTÉGER, PLANTER.", "Écris sans accent.", "Pour la justification : cherche « pédaler »."],
                           J("Quelle phrase de la fiche donne des gestes pour atténuer ?", A_GESTES, [A_ARBRES, A_POSTES, A_ATTENUER], pos=1)),
        "second": code("Écris les premières lettres des cinq mots-clés, le nombre total de leurs lettres, puis leurs dernières lettres. Que remarques-tu ? Choisis enfin la phrase de la fiche qui cite les grands postes de l'empreinte carbone.",
                       [("Premières lettres", "OMEPP", 5, False), ("Nombre total de lettres", "40", 2), ("Dernières lettres", "RRRRR", 5, False)],
                       ["8 + 7 + 10 + 8 + 7.", "Ce sont cinq verbes à l'infinitif.", "Pour la justification : cherche « ADEME »."],
                       J("Quelle phrase de la fiche cite les grands postes de l'empreinte carbone ?", A_POSTES, [A_GESTES, A_TRACC, A_ENSEMBLE], pos=2)),
    }
    d["e5-4"] = {
        "lieutenant": qcm("Réponds aux questions de Léna, puis choisis la phrase de la fiche qui donne le réchauffement auquel la France se prépare.",
                          [("Que veut dire « s'adapter » au changement climatique ?", ["rejeter plus de gaz", "se préparer à vivre avec un climat plus chaud", "arrêter les mesures", "ne rien changer"], 1, "Agir sur les conséquences."),
                           ("Selon l'ADEME, l'empreinte carbone moyenne d'un Français est d'environ…", ["0,8 tonne de CO2e par an", "8,2 tonnes de CO2e par an", "82 tonnes de CO2e par an", "820 tonnes de CO2e par an"], 1, "ADEME et SDES."),
                           ("Quel geste réduit les émissions des transports ?", ["prendre la voiture pour 300 mètres", "marcher ou pédaler", "laisser le moteur tourner", "acheter plus d'objets"], 1, "Les transports sont un grand poste."),
                           ("Quelle action est une adaptation ?", ["baisser le chauffage", "planter des arbres pour l'ombre", "manger de saison", "covoiturer"], 1, "Elle protège de la chaleur.")],
                          ["S'adapter : les conséquences.", "Environ 8 tonnes.", "Pour la justification : cherche « 4 °C »."],
                          J("Quelle phrase de la fiche donne le réchauffement auquel la France se prépare ?", A_TRACC, [A_ENSEMBLE, A_CULTURES, A_ADAPTER], pos=0)),
        "second": qcm("Léna pose les questions du comité de lecture. Réponds, puis choisis la phrase de la fiche qui définit atténuer.",
                      [("Pourquoi faut-il à la fois atténuer et s'adapter ?", ["parce que le climat a déjà changé et qu'il faut limiter la suite", "parce que c'est la même chose", "parce que s'adapter suffit", "parce qu'atténuer est impossible"], 0, "Les deux sont nécessaires."),
                       ("Selon la trajectoire de référence (TRACC), la France métropolitaine se prépare pour 2050 à environ…", ["+0,5 °C", "+2,7 °C", "+10 °C", "−2 °C"], 1, "Puis +4 °C en 2100."),
                       ("Selon l'étude de l'ADEME (2023), quel poste pèse le plus dans l'empreinte carbone moyenne ?", ["les transports", "les fournitures scolaires", "l'eau du robinet", "les livres"], 0, "Devant l'alimentation et le logement."),
                       ("Tu lis sur internet une phrase sur le climat, sans source. Que fais-tu ?", ["je la partage tout de suite", "je vérifie la source (Météo-France, GIEC, ministère…)", "je la crois si elle fait peur", "je la recopie dans mon cahier"], 1, "Vérifier les sources.")],
                      ["Le climat a déjà changé.", "2050 : 2,7 °C ; 2100 : 4 °C.", "Pour la justification : cherche « réduire les émissions »."],
                      J("Quelle phrase de la fiche définit atténuer ?", A_ATTENUER, [A_ADAPTER, A_ENSEMBLE, A_ARBRES], pos=3)),
    }
    return d
