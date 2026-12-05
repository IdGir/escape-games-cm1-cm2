"""Séance 16 « Au secours, il n'y a plus d'eau ! » : grades mousse, lieutenant, second (fiche : L'eau, une ressource convoitée : les conflits d'usage)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "mission-geo", "tests", "donnees"))
from fiches import *

FICHE = "« L'eau, une ressource convoitée : les conflits d'usage »"
CARNET = carnet("Les dix nombres du carnet de mission.",
                "Étoile = 5 · Cercle = 7 · Nuage = 7 · Pentagone = 4 · Trapèze = 15 · Goutte = 5 · Hexagone = 4 · Losange = 6 · Cœur = 10 · Carré = 24. "
                "Colonne = Nuage − Étoile ; Ligne = Carré − Trapèze − Cœur + Losange − Hexagone + Goutte − Pentagone ; Code du cadenas = Cercle × Étoile.")


def donnees(svg, bloc=None):
    d = {}
    d["e16-1"] = {
        "mousse": tri(
            "En période de sécheresse dans le Var, range chaque usage : autorisé ou interdit ?",
            [("ok", "Autorisé"), ("non", "Interdit")],
            [("Boire et cuisiner", "ok"), ("Lutter contre un incendie", "ok"), ("Remplir sa piscine privée", "non"), ("Laver sa voiture chez soi", "non")],
            ["Ouvre la fiche " + FICHE + ".", "Boire et éteindre un incendie sont essentiels.", "La piscine et la voiture sont interdites en sécheresse."]),
        "lieutenant": tri(
            "Classe ces neuf usages selon l'arrêté préfectoral du Var, puis choisis la phrase de la fiche qui explique le rôle du préfet.",
            [("ok", "Autorisé"), ("res", "Autorisé avec restrictions"), ("non", "Interdit")],
            [("Boire et cuisiner", "ok"), ("Abreuver les animaux d'élevage", "ok"), ("Lutter contre un incendie", "ok"),
             ("Arroser les cultures (la nuit)", "res"), ("Faire fonctionner une usine", "res"),
             ("Arroser son jardin", "non"), ("Remplir une piscine privée", "non"), ("Laver sa voiture chez soi", "non"), ("Pratiquer des loisirs nautiques", "non")],
            ["Trois usages restent autorisés sans restriction.", "Cultures et usines fonctionnent avec restrictions.", "Pour la justification : cherche « protège l'intérêt général »."],
            J("Quelle phrase de la fiche explique le rôle de l'arrêté préfectoral ?", S_PREFET, [S_CONFLIT, S_PRIO, S_CLIMAT], pos=2)),
        "second": tri(
            "Classe les dix usages selon l'arrêté préfectoral en alerte renforcée, puis choisis la phrase de la fiche qui explique la naissance des conflits d'usage.",
            [("ok", "Autorisé"), ("res", "Autorisé avec restrictions"), ("non", "Interdit")],
            [("Boire et cuisiner", "ok"), ("Abreuver les animaux d'élevage", "ok"), ("Lutter contre un incendie", "ok"),
             ("Arroser les cultures", "res"), ("Faire fonctionner une usine", "res"),
             ("Arroser sa pelouse", "non"), ("Remplir une piscine privée", "non"), ("Laver sa voiture hors station", "non"),
             ("Nettoyer sa terrasse au jet", "non"), ("Pratiquer des loisirs nautiques", "non")],
            ["L'eau potable, les animaux et la lutte contre les incendies sont autorisés.", "Les usages de confort sont interdits.", "Pour la justification : cherche « provoque des conflits d'usage »."],
            J("Quelle phrase de la fiche explique ce qu'est un conflit d'usage ?", S_CONFLIT, [S_PREFET, S_PRIO, S_CLIMAT], pos=0)),
    }
    d["e16-2"] = {
        "mousse": vf(
            "Samira te pose trois questions sur la sécheresse. Vrai ou faux ?",
            [("L'eau potable pour boire est toujours prioritaire.", True, "C'est la règle principale."),
             ("Le préfet décide pour aider tous les habitants.", True, "Il protège l'intérêt général."),
             ("En sécheresse, on peut remplir sa piscine sans limite.", False, "C'est interdit.")],
            ["Ouvre la fiche " + FICHE + ".", "Boire est indispensable.", "Remplir une piscine est un usage de confort."]),
        "lieutenant": qcm(
            "Réponds aux questions de Samira sur les conflits d'usage, puis choisis la phrase de la fiche qui les explique.",
            [("Qu'est-ce qu'un conflit d'usage autour de l'eau ?", ["plusieurs acteurs veulent utiliser la même ressource devenue rare", "une dispute entre deux rivières", "une panne de château d'eau", "un orage violent"], 0,
              "Agriculture, habitants, industrie et énergie ont tous besoin d'eau."),
             ("Dans quel intérêt le préfet prend-il un arrêté sécheresse ?", ["l'intérêt général, en appliquant la loi", "son intérêt personnel", "celui des propriétaires de piscines", "celui des seuls touristes"], 0,
              "Le préfet représente l'État dans le département."),
             ("Que deviennent les usines en alerte renforcée selon le tableau ?", ["elles fonctionnent avec des restrictions", "elles ferment toutes immédiatement", "elles n'ont aucune règle", "elles sont prioritaires sur l'eau potable"], 0,
              "Autorisé avec restrictions n'est pas interdit.")],
            ["Chacun a besoin d'eau quand la pluie manque.", "Le préfet représente l'État.", "Pour la justification : cherche « conflits d'usage »."],
            J("Quelle phrase de la fiche explique les conflits d'usage ?", S_CONFLIT, [S_PREFET, S_PRIO, S_CLIMAT], pos=1)),
        "second": vf(
            "Vérifie ces affirmations sur la gestion de la sécheresse, puis choisis la phrase de la fiche sur le rôle du préfet.",
            [("Le préfet peut limiter l'irrigation agricole à certains horaires, comme la nuit.", True, "C'est une autorisation avec restrictions."),
             ("En alerte renforcée, les animaux d'élevage ne peuvent plus être abreuvés.", False, "Abreuver les animaux reste autorisé."),
             ("La lutte contre les incendies reste autorisée même en sécheresse.", True, "C'est une question de sécurité."),
             ("L'eau potable destinée aux habitants passe après les loisirs nautiques.", False, "L'eau potable est toujours prioritaire."),
             ("Le changement climatique risque de rendre ces sécheresses plus fréquentes.", True, "Il faut donc mieux économiser et partager l'eau.")],
            ["Distingue sécurité/besoins vitaux et loisirs.", "Abreuver les animaux est autorisé.", "Pour la justification : cherche « protège l'intérêt général »."],
            J("Quelle phrase de la fiche résume les décisions du préfet ?", S_PREFET, [S_CONFLIT, S_PRIO, S_CLIMAT], pos=3)),
    }
    d["e16-3"] = {
        "mousse": qcm(
            "Dernière énigme avant le coffre ! Réponds aux questions de Samira.",
            [("Pourquoi les sécheresses risquent-elles d'être plus fréquentes ?", ["à cause du changement climatique", "parce que les rivières s'usent", "parce que la mer monte dans les montagnes"], 0,
              "Le climat se réchauffe."),
             ("Amérique latine, hémisphère nord, espagnol, drapeau vert-blanc-rouge, océan Pacifique : quel est le pays ?", ["le Mexique", "l'Espagne", "le Royaume-Uni"], 0,
              "Le Mexique réunit tous les indices.")],
            ["Ouvre la fiche " + FICHE + ".", "Pense au changement climatique.", "L'Espagne est en Europe ; le Mexique est en Amérique latine."]),
        "lieutenant": trous(
            "Complète la synthèse de Samira (un mot est en trop), puis choisis la phrase de la fiche sur le changement climatique.",
            "Quand la pluie manque, la [[sécheresse]] crée un [[conflit]] d'usage. Le [[préfet]] fixe les règles, mais l'eau [[potable]] reste prioritaire. Le changement [[climatique]] rend ces épisodes plus fréquents.",
            ["sécheresse", "conflit", "préfet", "potable", "climatique", "maritime"],
            ["Manque de pluie = sécheresse.", "Le représentant de l'État dans le département est le préfet.", "Pour la justification : cherche « plus fréquentes »."],
            J("Quelle phrase de la fiche relie sécheresse et changement climatique ?", S_CLIMAT, [S_CONFLIT, S_PREFET, S_PRIO], pos=0)),
        "second": qcm(
            "Samira récapitule la fin de l'enquête. Réponds, puis choisis la phrase de la fiche qui fixe la priorité absolue.",
            [("Quel pays réunit les six indices du carnet (Amérique latine, hémisphère nord, espagnol, drapeau vert-blanc-rouge, océan Pacifique) ?",
              ["le Mexique", "le Brésil", "l'Argentine", "l'Espagne"], 0, "Le Brésil parle portugais, l'Argentine est dans l'hémisphère sud, l'Espagne en Europe."),
             ("Pourquoi les sécheresses deviennent-elles plus fréquentes ?",
              ["à cause du changement climatique", "à cause des marées", "à cause des écluses", "à cause des châteaux d'eau"], 0, "Le réchauffement accentue évaporation et irrégularité des pluies."),
             ("Quelle est la ressource secrète que les malfaiteurs voulaient s'approprier ?",
              ["l'eau douce", "le pétrole", "l'or", "le charbon"], 0, "Toute la dernière partie de la mission porte sur l'eau douce.")],
            ["Élimine les pays qui ne remplissent pas les 6 critères.", "Pense au changement climatique.", "Pour la justification : cherche « reste toujours prioritaire »."],
            J("Quelle phrase de la fiche énonce la règle prioritaire en cas de sécheresse ?", S_PRIO, [S_CONFLIT, S_PREFET, S_CLIMAT], pos=2)),
    }
    d["e16-4"] = {
        "lieutenant": code(
            "Calcule la case de la carte (calanques de Piana, en Corse) et le code du cadenas grâce aux dix nombres de ton carnet, puis choisis la phrase de la fiche sur la priorité." + CARNET,
            [("Numéro de la colonne (Nuage − Étoile)", "2", 1),
             ("Numéro de la ligne", "2", 1),
             ("Code du cadenas (Cercle × Étoile)", "35", 2)],
            ["7 − 5 = 2.", "24 − 15 − 10 + 6 − 4 + 5 − 4 = 2.", "7 × 5 = 35. Pour la justification : cherche « reste toujours prioritaire »."],
            J("Quelle phrase de la fiche rappelle quelle eau est prioritaire ?", S_PRIO, [S_CONFLIT, S_PREFET, S_CLIMAT], pos=1)),
        "second": code(
            "Déchiffre la piste finale : calcule les coordonnées de la valise (colonne, ligne) et le code du cadenas à partir des dix nombres du carnet, puis choisis la phrase de la fiche sur l'avenir." + CARNET,
            [("Colonne sur la carte de Corse", "2", 1),
             ("Ligne sur la carte de Corse", "2", 1),
             ("Code du cadenas de la valise", "35", 2)],
            ["Colonne = 7 − 5 = 2.", "Ligne = 24 − 15 − 10 + 6 − 4 + 5 − 4 = 2.", "Cadenas = 7 × 5 = 35. Pour la justification : cherche « économiser et partager »."],
            J("Quelle phrase de la fiche explique l'enjeu de demain ?", S_CLIMAT, [S_CONFLIT, S_PREFET, S_PRIO], pos=2)),
    }
    return d
