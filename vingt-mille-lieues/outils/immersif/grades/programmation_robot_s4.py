"""Salle 4 « Le hall des capteurs » : grades mousse, lieutenant, second (fiche : Conditions et capteurs)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "programmation-robot", "tests", "donnees"))
from fiches import *
from robot import capteurs

FICHE = "« Conditions et capteurs »"


def donnees(svg, bloc=None):
    d = {}
    d["e4-1"] = {
        "mousse": assoc(
            "Relie chaque objet à ce qui le fait réagir." + capteurs(3),
            [("l'aspirateur robot", "il touche un mur"), ("le portail automatique", "quelque chose coupe son faisceau"), ("l'éclairage de rue", "il fait sombre")],
            ["Ouvre la fiche " + FICHE + ".", "Une lampe s'allume quand il fait nuit.", "Un aspirateur réagit aux murs."]),
        "lieutenant": assoc(
            "Relie chaque capteur à l'information qu'il donne, puis choisis la phrase de la fiche qui définit un capteur." + capteurs(4),
            [("un capteur de lumière", "il fait clair ou il fait sombre"), ("un capteur de distance", "un obstacle est proche ou loin"),
             ("un capteur de contact", "l'objet touche quelque chose ou non"), ("un détecteur de présence", "quelqu'un est là ou non")],
            ["Le nom du capteur dit ce qu'il mesure.", "Contact : toucher.", "Pour la justification : cherche « recevoir une information »."],
            J("Quelle phrase de la fiche définit un capteur ?", C_CAPTEUR, [C_PROG, C_SI, C_ASPI], pos=0)),
        "second": assoc(
            "Relie chaque objet à sa règle complète « si … alors … sinon … », puis choisis la phrase de la fiche qui décrit la porte automatique." + capteurs(5),
            [("l'éclairage de rue", "s'il fait sombre, alors allumer la lampe, sinon l'éteindre"),
             ("la porte automatique", "si quelqu'un approche, alors ouvrir, sinon rester fermée"),
             ("l'aspirateur robot", "s'il touche un obstacle, alors changer de direction, sinon avancer"),
             ("le portail automatique", "si le faisceau est coupé pendant la fermeture, alors s'arrêter, sinon continuer de fermer")],
            ["Chaque règle a une action « alors » et une action « sinon ».", "Le portail réagit pendant la fermeture.", "Pour la justification : cherche « détecteur de présence »."],
            J("Quelle phrase de la fiche décrit la porte automatique ?", C_PORTE, [C_LAMPE, C_PORTAIL, C_ASPI], pos=2)),
    }
    d["e4-2"] = {
        "mousse": tri(
            "Règle de Boulon : « si un obstacle est juste devant moi, alors je tourne, sinon j'avance ». Que fait-il ?",
            [("tourne", "Boulon tourne"), ("avance", "Boulon avance")],
            [("une caisse juste devant lui", "tourne"), ("la case devant lui est libre", "avance"), ("le mur juste devant lui", "tourne")],
            ["Ouvre la fiche " + FICHE + ".", "Un mur est un obstacle.", "Case libre : il avance."]),
        "lieutenant": tri(
            "Règle : « si la distance mesurée est plus petite que 20 cm, alors tourner à droite, sinon avancer ». Trie les situations, puis choisis la phrase de la fiche sur « sinon ».",
            [("tourne", "Boulon tourne à droite"), ("avance", "Boulon avance")],
            [("un carton à 10 cm", "tourne"), ("le mur à 5 cm", "tourne"), ("une chaise à 15 cm", "tourne"),
             ("la porte à 2 m", "avance"), ("un ballon à 30 cm", "avance")],
            ["Compare chaque distance à 20 cm.", "2 m = 200 cm.", "Pour la justification : cherche « choisit entre deux actions »."],
            J("Quelle phrase de la fiche explique le rôle de « sinon » ?", C_SINON, [C_SI, C_PROG, C_CAPTEUR], pos=1)),
        "second": tri(
            "Nouvelle règle de l'éclairage du hall : « si quelqu'un bouge ET s'il fait sombre, alors allumer la lampe, sinon la laisser éteinte ». Trie les situations, puis choisis la phrase de la fiche sur la condition.",
            [("allume", "la lampe s'allume"), ("eteinte", "la lampe reste éteinte")],
            [("le soir, Samuel traverse le hall", "allume"), ("la nuit, Boulon passe devant le détecteur", "allume"),
             ("à midi, au soleil, Lou traverse le hall", "eteinte"), ("la nuit, personne ne bouge", "eteinte"),
             ("le matin, en plein jour, Karim entre", "eteinte"), ("le soir, une porte s'ouvre et quelqu'un entre", "allume")],
            ["Les deux conditions doivent être vraies en même temps.", "En plein jour, il ne fait pas sombre.", "Pour la justification : cherche « n'est faite que si »."],
            J("Quelle phrase de la fiche explique quand l'action d'une condition est faite ?", C_SI, [C_SINON, C_CAPTEUR, C_LAMPE], pos=3)),
    }
    d["e4-3"] = {
        "mousse": intrus(
            "Trois objets réagissent tout seuls grâce à un capteur. Lequel n'en a pas ?",
            [("une porte automatique", False), ("un aspirateur robot", False), ("une cuillère", True)],
            ["Ouvre la fiche " + FICHE + ".", "Quel objet ne réagit jamais tout seul ?", "La cuillère a besoin d'une main."]),
        "lieutenant": intrus(
            "Trois lignes contiennent une condition. Trouve celle qui n'en contient pas, puis choisis la phrase de la fiche qui dit qui décide de l'action.",
            [("si une caisse est devant, alors tourner à droite", False), ("si la pièce est sombre, alors allumer la lampe", False),
             ("si la température dépasse 25 °C, alors ouvrir la fenêtre", False), ("répéter 4 fois [avancer, tourner à droite]", True)],
            ["Une condition commence par « si ».", "Une boucle n'est pas une condition.", "Pour la justification : cherche « c'est le programme qui décide »."],
            J("Quelle phrase de la fiche dit qui décide de l'action ?", C_PROG, [C_CAPTEUR, C_SINON, C_SI], pos=2)),
        "second": intrus(
            "Trois de ces règles sont bien écrites : la condition teste une information qu'un capteur peut donner. Trouve l'intrus, puis choisis la phrase de la fiche sur l'aspirateur robot.",
            [("si le capteur de contact est enfoncé, alors reculer", False), ("si la lumière est faible, alors allumer les phares", False),
             ("si la distance est plus petite que 10 cm, alors s'arrêter", False), ("si le robot est content, alors avancer", True)],
            ["Un capteur mesure quelque chose : lumière, distance, contact…", "Un capteur peut-il mesurer si un robot est content ?", "Pour la justification : cherche « aspirateur »."],
            J("Quelle phrase de la fiche décrit l'aspirateur robot ?", C_ASPI, [C_PORTE, C_LAMPE, C_PORTAIL], pos=0)),
    }
    d["e4-4"] = {
        "lieutenant": vf(
            "Samuel teste tes connaissances. Choisis vrai ou faux, puis choisis la phrase de la fiche sur le portail.",
            [("Le capteur décide tout seul de l'action.", False, "C'est le programme qui décide."),
             ("Une condition est soit vraie, soit fausse.", True, "Le programme la vérifie."),
             ("Un portail automatique peut s'arrêter si quelque chose coupe le faisceau de sa cellule.", True, "C'est une sécurité."),
             ("Une boucle et une condition, c'est la même chose.", False, "La boucle répète ; la condition choisit.")],
            ["Qui décide : le capteur ou le programme ?", "La boucle répète, la condition choisit.", "Pour la justification : cherche « faisceau »."],
            J("Quelle phrase de la fiche parle du portail automatique ?", C_PORTAIL, [C_PORTE, C_ASPI, C_LAMPE], pos=1)),
        "second": vf(
            "Vérifie ces affirmations d'expert, puis choisis la phrase de la fiche sur l'éclairage de rue.",
            [("Sans programme, un capteur ne fait agir l'objet d'aucune façon.", True, "Le capteur informe, le programme décide."),
             ("Avec « si … alors » sans « sinon », il ne se passe rien quand la condition est fausse.", True, "Seule l'action « alors » existe."),
             ("Un éclairage de rue a besoin d'un capteur de température pour s'allumer la nuit.", False, "Il utilise un capteur de lumière."),
             ("Une même information peut servir à plusieurs conditions dans un programme.", True, "Par exemple, la distance pour ralentir puis s'arrêter.")],
            ["Le capteur informe, le programme décide.", "Sans « sinon », pas d'autre action.", "Pour la justification : cherche « capteur de lumière »."],
            J("Quelle phrase de la fiche parle de l'éclairage de rue ?", C_LAMPE, [C_CAPTEUR, C_SINON, C_PORTE], pos=2)),
    }
    return d
