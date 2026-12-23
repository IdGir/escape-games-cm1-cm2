"""Salle 2 « Le labo des sens » : grades mousse, lieutenant, second (fiche : Percevoir : les sens et le cerveau)."""
import os, sys
from aide import *
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "cerveau", "tests", "donnees"))
from fiches import *
from schemas import chaine

FICHE = "« Percevoir : les sens et le cerveau »"


def donnees(svg, bloc=None):
    d = {}
    d["e2-1"] = {
        "mousse": assoc("Relie chaque sens à son organe.",
                        [("voir", "les yeux"), ("entendre", "les oreilles"), ("sentir une odeur", "le nez")],
                        ["Ouvre la fiche " + FICHE + ".", "On voit avec les yeux.", "On sent les odeurs avec le nez."]),
        "lieutenant": assoc("Relie chaque organe des sens à ce que ses récepteurs captent, puis choisis la phrase de la fiche sur les récepteurs.",
                            [("l'œil", "la lumière"), ("l'oreille", "les sons"), ("la peau", "le contact, le chaud, le froid"), ("la langue", "les saveurs"), ("le nez", "les odeurs")],
                            ["La langue capte les saveurs.", "La peau capte le contact.", "Pour la justification : cherche « récepteurs qui captent »."],
                            J("Quelle phrase de la fiche parle des récepteurs ?", P_RECEPTEURS, [P_CINQ, P_ORGANES, P_NERFS], pos=2)),
        "second": assoc("Relie chaque situation au sens qui la perçoit d'abord, puis choisis la phrase de la fiche qui explique pourquoi un aliment a moins de goût quand on a le nez bouché.",
                        [("reconnaître l'odeur du pain grillé", "l'odorat"), ("sentir qu'un radiateur est chaud", "le toucher"), ("savoir qu'un citron est acide", "le goût"),
                         ("reconnaître la voix d'un ami", "l'ouïe"), ("voir un éclair", "la vue")],
                        ["Le chaud se sent avec la peau.", "L'acide se goûte avec la langue.", "Pour la justification : cherche « se mêlent »."],
                        J("Quelle phrase de la fiche explique qu'un aliment a moins de goût quand on a le nez bouché ?", P_ENSEMBLE, [P_ORGANES, P_RECEPTEURS, P_CERVEAU], pos=0)),
    }
    d["e2-2"] = {
        "mousse": ordre("Nora fait sonner une cloche et tu lèves la main. Remets les étapes dans l'ordre.",
                        [("j'entends la cloche avec mes oreilles", "1"), ("mon cerveau comprend que c'est la cloche", "2"), ("je lève la main", "3")],
                        ["Ouvre la fiche " + FICHE + ".", "Tout commence par le son.", "Le geste vient en dernier."]),
        "lieutenant": ordre("Remets dans l'ordre le chemin du message, puis choisis la phrase de la fiche qui résume ce chemin." + chaine(),
                            [("la lumière de la lampe", "stimulus"), ("les récepteurs de l'œil captent la lumière", "organe des sens"), ("un message nerveux voyage dans le nerf optique", "nerf"),
                             ("le cerveau perçoit la lumière", "cerveau"), ("les muscles du cou tournent la tête", "réponse")],
                            ["Le stimulus vient d'abord.", "Le nerf transporte le message.", "Pour la justification : cherche « toujours le même »."],
                            J("Quelle phrase de la fiche résume le chemin d'un message ?", P_CHAINE, [P_NERFS, P_REPONSE, P_CERVEAU], pos=1)),
        "second": ordre("Tu touches par erreur une casserole chaude et tu retires vite la main. Remets les étapes dans l'ordre, puis choisis la phrase de la fiche qui dit que le cerveau commande une réponse." + chaine(),
                        [("la chaleur de la casserole", "stimulus"), ("les récepteurs de la peau captent le chaud", "organe des sens"), ("un message nerveux voyage dans un nerf", "nerf"),
                         ("le cerveau et la moelle épinière traitent le message", "système nerveux"), ("les muscles du bras retirent la main", "réponse")],
                        ["La peau capte le chaud.", "La réponse est un mouvement.", "Pour la justification : cherche « commander une réponse »."],
                        J("Quelle phrase de la fiche dit que le cerveau peut commander une réponse ?", P_REPONSE, [P_CHAINE, P_NERFS, P_RECEPTEURS], pos=3)),
    }
    d["e2-3"] = {
        "mousse": trous("Complète le carnet de Nora.", "Nous avons [[cinq]] sens. Les messages vont jusqu'au [[cerveau]].",
                        ["cinq", "cerveau", "trois", "cœur"],
                        ["Ouvre la fiche " + FICHE + ".", "Vue, ouïe, toucher, goût, odorat.", "Le cerveau reçoit les messages."]),
        "lieutenant": trous("Complète la conclusion de Nora, puis choisis la phrase de la fiche qui dit qui transforme les messages en perceptions.",
                            "Les [[récepteurs]] transforment ce qu'ils captent en messages [[nerveux]]. Ces messages voyagent le long des [[nerfs]] jusqu'au [[cerveau]], qui les transforme en [[perceptions]].",
                            ["récepteurs", "nerveux", "nerfs", "cerveau", "perceptions", "muscles", "os", "sang"],
                            ["Les récepteurs sont dans les organes des sens.", "Le message voyage dans les nerfs.", "Pour la justification : cherche « transforme en perceptions »."],
                            J("Quelle phrase de la fiche dit qui transforme les messages en perceptions ?", P_CERVEAU, [P_NERFS, P_RECEPTEURS, P_CINQ], pos=2)),
        "second": trous("Complète le compte rendu, puis choisis la phrase de la fiche qui donne des conseils pour protéger ses sens.",
                        "Quand on mange, le goût et l'[[odorat]] se mêlent pour reconnaître un aliment. Il faut protéger ses sens : ne jamais regarder le [[Soleil]] en face et ne pas écouter de musique trop [[fort]]. Sinon, les [[récepteurs]] peuvent être abîmés.",
                        ["odorat", "Soleil", "fort", "récepteurs", "ouïe", "doucement", "neurones"],
                        ["Le goût travaille avec l'odorat.", "Le Soleil peut abîmer les yeux.", "Pour la justification : cherche « protéger ses sens »."],
                        J("Quelle phrase de la fiche donne des conseils pour protéger ses sens ?", P_PROTEGER, [P_ENSEMBLE, P_ORGANES, P_CINQ], pos=0)),
    }
    d["e2-4"] = {
        "lieutenant": qcm("Réponds aux questions du sas, puis choisis la phrase de la fiche qui décrit le message nerveux.",
                          [("Que font les récepteurs de l'œil ?", ["ils captent la lumière", "ils fabriquent des larmes", "ils commandent les muscles", "ils captent les sons"], 0, "Puis ils envoient un message."),
                           ("Par où le message va-t-il de l'oreille au cerveau ?", ["par le sang", "par un nerf", "par la bouche", "par l'air"], 1, "Un message nerveux."),
                           ("Qui transforme les messages en perceptions ?", ["l'œil", "la peau", "le cœur", "le cerveau"], 3, "C'est le cerveau qui perçoit."),
                           ("Comment protéger ses yeux ?", ["regarder le Soleil", "ne jamais regarder le Soleil en face", "se frotter les yeux", "lire dans le noir complet"], 1, "Le Soleil abîme les récepteurs.")],
                          ["Récepteurs : ils captent.", "Le nerf transporte.", "Pour la justification : cherche « messages nerveux »."],
                          J("Quelle phrase de la fiche décrit le message nerveux ?", P_NERFS, [P_RECEPTEURS, P_CHAINE, P_ORGANES], pos=1)),
        "second": qcm("Nora pose des questions de réflexion. Réponds, puis choisis la phrase de la fiche qui associe chaque sens à son organe.",
                      [("Les yeux ouverts dans le noir complet, on ne voit rien. Pourquoi ?", ["il n'y a pas de lumière à capter", "le cerveau dort", "les nerfs sont coupés", "les yeux sont fermés"], 0, "Pas de stimulus, pas de message."),
                       ("Un sportif part au coup de sifflet. Quel est le stimulus ?", ["le son du sifflet", "ses jambes", "son cerveau", "la piste"], 0, "Le stimulus déclenche le message."),
                       ("Pourquoi dit-on « on voit avec son cerveau » ?", ["parce que c'est le cerveau qui perçoit", "parce que le cerveau a des yeux", "parce que les yeux ne servent à rien", "parce que c'est une blague"], 0, "L'œil capte, le cerveau perçoit."),
                       ("Quel organe des sens est le plus grand ?", ["l'œil", "la peau", "le nez", "la langue"], 1, "Elle couvre tout le corps.")],
                      ["Pas de lumière, pas de message.", "La peau couvre tout le corps.", "Pour la justification : cherche « chaque sens a son organe »."],
                      J("Quelle phrase de la fiche associe chaque sens à son organe ?", P_ORGANES, [P_CINQ, P_RECEPTEURS, P_ENSEMBLE], pos=2)),
    }
    return d
