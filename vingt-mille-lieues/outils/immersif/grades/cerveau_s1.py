"""Salle 1 « La salle d'anatomie » : grades mousse, lieutenant, second (fiche : Le cerveau, un organe)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cerveau", "tests", "donnees"))
from fiches import *
from schemas import tete, PARTIES

FICHE = "« Le cerveau, un organe »"


def _cases(n):
    return [{"libelle": f"Repère {i + 1}", "reponse": r} for i, r in enumerate(PARTIES[:n])]


def donnees(svg, bloc=None):
    d = {}
    d["e1-1"] = {
        "mousse": {"type": "plan", "titre": "La tête vue de profil", "colonnes": 2, "cases": _cases(3), "etiquettes": PARTIES[:3],
                   "consigne": "Place chaque nom sur son repère : le crâne, le cerveau, la moelle épinière." + tete(3),
                   "indices": ["Ouvre la fiche " + FICHE + ".", "Le crâne est l'os tout autour.", "La moelle épinière descend dans le cou."]},
        "lieutenant": {"type": "plan", "titre": "La tête vue de profil", "colonnes": 2, "cases": _cases(5), "etiquettes": PARTIES + ["le cœur", "les poumons"],
                       "consigne": "Place chaque nom sur son repère (deux sont en trop), puis choisis la phrase de la fiche qui dit ce que fait le cervelet." + tete(5),
                       "indices": ["Le cervelet est sous l'arrière du cerveau.", "Le cœur et les poumons ne sont pas dans la tête.", "Pour la justification : cherche « équilibre »."],
                       "justification": J("Quelle phrase de la fiche dit ce que fait le cervelet ?", O_CERVELET, [O_TETE, O_MOELLE, O_NEURONES], pos=1)},
        "second": {"type": "plan", "titre": "La tête vue de profil", "colonnes": 2, "cases": _cases(5), "etiquettes": PARTIES + ["le cœur", "les poumons", "l'estomac"],
                   "consigne": "Place chaque nom sur son repère (trois sont en trop), puis choisis la phrase de la fiche qui explique comment le cerveau est protégé." + tete(5),
                   "indices": ["Seules les parties de la tête sont numérotées.", "La moelle épinière part vers le dos.", "Pour la justification : cherche « amortit »."],
                   "justification": J("Quelle phrase de la fiche explique comment le cerveau est protégé ?", O_CRANE, [O_TETE, O_POIDS, O_CASQUE], pos=2)},
    }
    d["e1-2"] = {
        "mousse": assoc("Relie chaque fonction à son exemple.",
                        [("voir", "je regarde un arc-en-ciel"), ("bouger", "je saute à la corde"), ("se souvenir", "je pense à mon anniversaire")],
                        ["Ouvre la fiche " + FICHE + ".", "Voir : avec les yeux.", "Se souvenir : la mémoire."]),
        "lieutenant": assoc("Relie chaque fonction à son exemple, puis choisis la phrase de la fiche qui donne les fonctions du cerveau.",
                            [("percevoir", "j'entends la sonnerie de l'école"), ("commander un mouvement", "je lance un ballon"), ("parler", "je raconte une histoire"),
                             ("ressentir une émotion", "j'ai peur devant un film"), ("rêver", "je vois des images en dormant")],
                            ["Rêver se passe la nuit.", "Une émotion : la peur, la joie.", "Pour la justification : cherche « nombreuses fonctions »."],
                            J("Quelle phrase de la fiche donne les fonctions du cerveau ?", O_FONCTIONS, [O_ZONES, O_NEURONES, O_TETE], pos=0)),
        "second": assoc("Relie chaque activité à ce que fait surtout le cerveau, puis choisis la phrase de la fiche qui explique que des zones travaillent davantage selon l'activité.",
                        [("regarder un tableau", "percevoir des images"), ("garder l'équilibre sur un vélo", "coordonner des mouvements avec le cervelet"),
                         ("réciter une poésie", "se souvenir et parler"), ("se réveiller d'un cauchemar", "rêver et ressentir une émotion")],
                        ["Le cervelet aide à l'équilibre.", "Réciter mobilise la mémoire et la parole.", "Pour la justification : cherche « certaines zones »."],
                        J("Quelle phrase de la fiche dit que certaines zones travaillent davantage selon l'activité ?", O_ZONES, [O_FONCTIONS, O_ENSEMBLE, O_CERVELET], pos=1)),
    }
    d["e1-3"] = {
        "mousse": vf("Pour chaque phrase, choisis vrai ou faux.",
                     [("Le cerveau est dans la tête.", True, "Dans le crâne."), ("Le cerveau est protégé par les os du crâne.", True, "Comme une boîte."),
                      ("On n'utilise que 10 % de son cerveau.", False, "C'est faux : tout le cerveau sert.")],
                     ["Ouvre la fiche " + FICHE + ".", "Le crâne est une boîte en os.", "Tout le cerveau sert."]),
        "lieutenant": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui corrige l'idée des 10 %.",
                         [("Chez l'adulte, le cerveau pèse environ 1,3 kilogramme.", True, "Institut du Cerveau."), ("On n'utilise que 10 % de son cerveau.", False, "Neuromythe."),
                          ("Le cerveau est relié au corps par la moelle épinière et les nerfs.", True, "Les messages circulent."),
                          ("Le casque ne protège pas la tête.", False, "Il amortit les chocs en cas de chute.")],
                         ["1,3 kg : à peu près une grosse bouteille d'eau.", "La moelle épinière descend dans le dos.", "Pour la justification : cherche « tout son cerveau »."],
                         J("Quelle phrase de la fiche corrige l'idée qu'on n'utilise que 10 % de son cerveau ?", O_ENSEMBLE, [O_ZONES, O_FONCTIONS, O_POIDS], pos=2)),
        "second": vf("Pour chaque phrase, choisis vrai ou faux, puis choisis la phrase de la fiche qui décrit les neurones.",
                     [("Les neurones sont des cellules nerveuses qui communiquent entre elles.", True, "Il y en a des milliards."),
                      ("Le cerveau est un muscle.", False, "C'est un organe formé de neurones."),
                      ("Le cervelet aide à coordonner les mouvements.", True, "Et à garder l'équilibre."),
                      ("Pour presque chaque activité, une seule petite zone du cerveau travaille.", False, "Plusieurs zones travaillent ensemble."),
                      ("Le cerveau baigne dans un liquide qui amortit les chocs.", True, "En plus des os du crâne.")],
                     ["Un muscle se contracte, un neurone transmet.", "Plusieurs zones travaillent ensemble.", "Pour la justification : cherche « cellules nerveuses »."],
                     J("Quelle phrase de la fiche décrit les neurones ?", O_NEURONES, [O_MOELLE, O_TETE, O_CERVELET], pos=3)),
    }
    d["e1-4"] = {
        "lieutenant": qcm("Réponds aux questions de l'examen, puis choisis la phrase de la fiche qui dit où se trouve le cerveau.",
                          [("Comment s'appellent les cellules nerveuses ?", ["les globules", "les neurones", "les muscles", "les os"], 1, "Ils communiquent entre eux."),
                           ("Qu'est-ce qui relie le cerveau au corps ?", ["l'estomac", "le cœur", "la moelle épinière et les nerfs", "les poumons"], 2, "Les messages y circulent."),
                           ("Combien pèse environ le cerveau d'un adulte ?", ["13 g", "130 g", "1,3 kg", "13 kg"], 2, "Institut du Cerveau."),
                           ("À quoi sert surtout le cervelet ?", ["à garder l'équilibre", "à digérer", "à respirer", "à voir"], 0, "Il coordonne les mouvements.")],
                          ["Neurone : cellule nerveuse.", "1,3 kg chez l'adulte.", "Pour la justification : cherche « à l'intérieur du crâne »."],
                          J("Quelle phrase de la fiche dit où se trouve le cerveau ?", O_TETE, [O_CRANE, O_MOELLE, O_POIDS], pos=0)),
        "second": qcm("Hugo pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui donne un conseil pour protéger son cerveau.",
                      [("Pourquoi une chute à vélo sans casque est-elle dangereuse ?", ["parce que le cerveau est un organe fragile", "parce que le vélo casse", "parce que les jambes fatiguent", "parce que le crâne est mou"], 0, "Le casque protège la tête."),
                       ("Lancer un ballon et le rattraper fait travailler…", ["une seule petite zone du cerveau", "plusieurs zones du cerveau ensemble", "seulement les yeux", "seulement les bras"], 1, "Voir, prévoir, bouger."),
                       ("Par où un message va-t-il du cerveau aux muscles de la jambe ?", ["par le sang", "par la moelle épinière et les nerfs", "par l'estomac", "par les os"], 1, "Le cerveau est relié au corps."),
                       ("Quelle phrase est une idée fausse ?", ["le cerveau est dans le crâne", "on n'utilise que 10 % de son cerveau", "le cerveau a des neurones", "le cervelet aide à l'équilibre"], 1, "Neuromythe.")],
                      ["Le cerveau est fragile.", "Plusieurs zones travaillent ensemble.", "Pour la justification : cherche « casque »."],
                      J("Quelle phrase de la fiche donne un conseil pour protéger son cerveau ?", O_CASQUE, [O_CRANE, O_ENSEMBLE, O_POIDS], pos=3)),
    }
    return d
