"""Salle 5 « Vivre en Europe » : grades mousse, lieutenant, second (fiche : Vivre en Europe : les symboles et la devise)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "europe", "tests", "donnees"))
from fiches import *

FICHE = "« Vivre en Europe : les symboles et la devise »"


def donnees(svg, bloc=None):
    d = {}
    d["e5-1"] = {
        "mousse": assoc(
            "Relie chaque symbole à ce qu'il est.",
            [("le drapeau", "douze étoiles d'or sur fond bleu"), ("l'hymne", "l'« Ode à la joie » de Beethoven"), ("le 9 mai", "la Journée de l'Europe")],
            ["Ouvre la fiche " + FICHE + ".", "Le drapeau a douze étoiles.", "L'hymne est une musique."]),
        "lieutenant": assoc(
            "Relie chaque symbole à sa signification, puis choisis la phrase de la fiche sur la devise.",
            [("le drapeau", "douze étoiles d'or sur fond bleu"), ("l'hymne", "l'« Ode à la joie » de Beethoven"),
             ("le 9 mai", "la Journée de l'Europe, en souvenir de Schuman"), ("la devise", "« Unie dans la diversité »")],
            ["Le drapeau a douze étoiles.", "Le 9 mai rappelle Schuman.", "Pour la justification : cherche « Unie dans la diversité »."],
            J("Quelle phrase de la fiche donne la devise de l'Union européenne ?", V_DEVISE, [V_DRAPEAU, V_HYMNE, V_JOURNEE], pos=0)),
        "second": assoc(
            "Relie chaque symbole à son sens, puis choisis la phrase de la fiche qui décrit le drapeau.",
            [("le drapeau", "douze étoiles d'or sur fond bleu"), ("l'hymne", "l'« Ode à la joie », de Beethoven"),
             ("le 9 mai", "la Journée de l'Europe, en souvenir de Schuman"), ("la devise", "« Unie dans la diversité »")],
            ["Le drapeau : douze étoiles.", "Le 9 mai : la Journée de l'Europe.", "Pour la justification : cherche « douze étoiles »."],
            J("Quelle phrase de la fiche décrit le drapeau européen ?", V_DRAPEAU, [V_SYMBOLES, V_HYMNE, V_DEVISE], pos=1)),
    }
    d["e5-2"] = {
        "mousse": tri(
            "Range chaque carte : « Ce que l'Europe permet » ou « Ce qui dépend de chaque pays » ?",
            [("ue", "Ce que l'Europe permet"), ("pays", "Ce qui dépend de chaque pays")],
            [("voyager librement entre les pays", "ue"), ("partir étudier avec Erasmus+", "ue"), ("le menu de la cantine", "pays")],
            ["Ouvre la fiche " + FICHE + ".", "Voyager sans frontière : c'est l'Europe.", "La cantine : chaque pays."]),
        "lieutenant": tri(
            "Range chaque carte, puis choisis la phrase de la fiche sur Erasmus+.",
            [("ue", "Ce que l'Europe permet"), ("pays", "Ce qui dépend de chaque pays")],
            [("circuler sans contrôle dans l'espace Schengen", "ue"), ("étudier dans un autre pays avec Erasmus+", "ue"),
             ("travailler avec une classe européenne sur eTwinning", "ue"), ("le menu de la cantine", "pays"), ("les horaires de la classe", "pays")],
            ["L'espace Schengen est européen.", "eTwinning relie les classes.", "Pour la justification : cherche « Erasmus+ »."],
            J("Quelle phrase de la fiche présente Erasmus+ ?", V_ERASMUS, [V_CIRCULER, V_ETWINNING, V_ENFANTS], pos=1)),
        "second": tri(
            "Classe chaque carte, puis choisis la phrase de la fiche sur eTwinning.",
            [("ue", "Ce que l'Europe permet"), ("pays", "Ce qui dépend de chaque pays")],
            [("circuler sans contrôle dans l'espace Schengen", "ue"), ("étudier dans un autre pays avec Erasmus+", "ue"),
             ("travailler avec une classe européenne sur eTwinning", "ue"), ("le menu de la cantine", "pays"), ("les horaires de la classe", "pays"), ("le choix des manuels scolaires", "pays")],
            ["eTwinning relie les classes.", "Les manuels scolaires restent nationaux.", "Pour la justification : cherche « eTwinning »."],
            J("Quelle phrase de la fiche présente eTwinning ?", V_ETWINNING, [V_ERASMUS, V_CIRCULER, V_ENFANTS], pos=2)),
    }
    d["e5-3"] = {
        "mousse": vf(
            "Pour chaque phrase, choisis vrai ou faux.",
            [("Dans l'espace Schengen, on circule sans contrôle aux frontières.", True, "Entre les pays membres."),
             ("Erasmus+ permet d'étudier dans un autre pays.", True, "Pour les étudiants et les jeunes."),
             ("eTwinning relie les classes des différents pays.", True, "Pour travailler ensemble.")],
            ["Ouvre la fiche " + FICHE + ".", "Schengen : sans frontière.", "eTwinning relie les classes."]),
        "lieutenant": vf(
            "Relis les phrases de Sofia, puis choisis la phrase de la fiche qui donne le nombre d'États membres.",
            [("L'Union européenne compte vingt-sept pays.", True, "Depuis le Brexit, en 2020."),
             ("La devise de l'Union est « Unie dans la diversité ».", True, "Unis malgré nos différences."),
             ("eTwinning permet de voyager sans passeport.", False, "Il relie les classes par internet."),
             ("Erasmus+ s'adresse seulement aux adultes.", False, "Aux étudiants et aux jeunes.")],
            ["Vingt-sept pays depuis 2020.", "eTwinning se fait par internet.", "Pour la justification : cherche « vingt-sept »."],
            J("Quelle phrase de la fiche donne le nombre d'États membres ?", V_27, [V_DEVISE, V_ERASMUS, V_CIRCULER], pos=0)),
        "second": vf(
            "Un journaliste mélange tout. Vérifie, puis choisis la phrase de la fiche sur la libre circulation.",
            [("L'Union européenne compte vingt-sept pays, unis dans leur diversité.", True, "Depuis le Brexit."),
             ("L'hymne européen est l'« Ode à la joie » de Beethoven.", True, "Sans paroles officielles."),
             ("eTwinning permet de voyager sans passeport.", False, "Il relie les classes par internet."),
             ("Dans l'espace Schengen, on contrôle les frontières intérieures.", False, "Elles sont supprimées.")],
            ["Relis la fiche : Schengen supprime les contrôles.", "L'« Ode à la joie » est de Beethoven.", "Pour la justification : cherche « circuler librement »."],
            J("Quelle phrase de la fiche décrit la libre circulation ?", V_CIRCULER, [V_ERASMUS, V_ETWINNING, V_ENFANTS], pos=3)),
    }
    d["e5-4"] = {
        "lieutenant": qcm(
            "Réponds aux dernières questions, puis choisis la phrase de la fiche qui donne la devise.",
            [("Quelle est la devise de l'Union européenne ?", ["« Unie dans la diversité »", "« Liberté, égalité, fraternité »", "« Plus vite, plus haut, plus fort »", "« L'Europe d'abord »"], 0, "L'unité malgré les différences."),
             ("Combien d'étoiles porte le drapeau européen ?", ["six", "dix", "douze", "vingt-sept"], 2, "Un nombre symbolique, pas le nombre de pays."),
             ("Quel est l'hymne de l'Europe ?", ["la Marseillaise", "l'« Ode à la joie » de Beethoven", "un chant de Noël", "une chanson moderne"], 1, "Tirée de la Neuvième Symphonie."),
             ("Combien d'États l'Union compte-t-elle aujourd'hui ?", ["vingt", "vingt-sept", "vingt-huit", "trente"], 1, "Depuis le départ du Royaume-Uni.")],
            ["Douze étoiles sur le drapeau.", "Vingt-sept États membres.", "Pour la justification : cherche « Unie dans la diversité »."],
            J("Quelle phrase de la fiche donne la devise de l'Union européenne ?", V_DEVISE, [V_DRAPEAU, V_HYMNE, V_JOURNEE], pos=0)),
        "second": qcm(
            "Sofia pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche sur l'hymne européen.",
            [("Que veut dire « Unie dans la diversité » ?", ["des peuples différents qui avancent ensemble", "tout le monde est pareil", "chacun reste seul", "il faut se taire"], 0, "L'unité sans effacer les différences."),
             ("Pourquoi le drapeau a-t-il douze étoiles et non vingt-sept ?", ["le douze symbolise la perfection et l'unité", "parce qu'il n'y a que douze pays", "par erreur", "parce qu'il manque des étoiles"], 0, "Un symbole, pas un comptage."),
             ("Quel programme permet d'étudier dans un autre pays européen ?", ["Erasmus+", "eTwinning", "Schengen", "la Cour de justice"], 0, "Pour les étudiants et les jeunes."),
             ("Quel programme relie les classes d'Europe par internet ?", ["eTwinning", "Erasmus+", "Schengen", "le Conseil"], 0, "Pour travailler ensemble à distance.")],
            ["Douze étoiles : un symbole.", "Erasmus+ : étudier ailleurs.", "Pour la justification : cherche « Ode à la joie »."],
            J("Quelle phrase de la fiche décrit l'hymne européen ?", V_HYMNE, [V_DRAPEAU, V_JOURNEE, V_DEVISE], pos=1)),
    }
    return d
