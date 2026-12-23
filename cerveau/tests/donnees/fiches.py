# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons CM2) du jeu « Le Labo des illusions » (le cerveau).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades (cerveau_s*.py).
Ne modifier une phrase qu'ici.
Sources : programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2, « Le cerveau : introduction à
quelques grandes fonctions ») ; Institut du Cerveau (livrets « À la découverte du cerveau ») ; Fondation La main à la pâte
(« Les écrans, le cerveau… et l'enfant », « Mon cerveau à l'écran, mon cerveau qui apprend ») ; S. Dehaene, Collège de France
(les quatre piliers de l'apprentissage). Aucun contenu sur les troubles ou les diagnostics ; neuromythes signalés comme faux."""

# ---------------------------------------------------------------- Leçon 1 : le cerveau, un organe
O_TETE = "Le cerveau est un organe situé dans la tête, à l'intérieur du crâne."
O_CRANE = "Il est protégé par les os du crâne et baigne dans un liquide qui amortit les chocs."
O_POIDS = "Chez l'adulte, le cerveau pèse environ 1,3 kilogramme."
O_NEURONES = "Il est formé de milliards de cellules nerveuses, les neurones, qui communiquent entre elles."
O_MOELLE = "Le cerveau est relié au reste du corps par la moelle épinière et par les nerfs."
O_CERVELET = "Sous l'arrière du cerveau, le cervelet aide à garder l'équilibre et à coordonner les mouvements."
O_FONCTIONS = "Le cerveau intervient dans de nombreuses fonctions : percevoir, bouger, parler, apprendre, se souvenir, ressentir des émotions et rêver."
O_ZONES = "Selon ce que l'on fait, voir, entendre, bouger ou parler, certaines zones du cerveau travaillent davantage."
O_ENSEMBLE = "Pour presque chaque activité, plusieurs zones travaillent ensemble : on utilise tout son cerveau, et pas seulement une petite partie."
O_CASQUE = "Pour le protéger, on porte un casque à vélo, en trottinette, en roller ou au ski."
LECON_ORGANE = [("Où se trouve le cerveau ?", [O_TETE, O_CRANE, O_POIDS]),
                ("De quoi est-il fait ?", [O_NEURONES, O_MOELLE, O_CERVELET]),
                ("À quoi sert-il ?", [O_FONCTIONS, O_ZONES, O_ENSEMBLE, O_CASQUE])]

# ---------------------------------------------------------------- Leçon 2 : percevoir
P_CINQ = "Nous avons cinq sens : la vue, l'ouïe, le toucher, le goût et l'odorat."
P_ORGANES = "Chaque sens a son organe : l'œil pour la vue, l'oreille pour l'ouïe, la peau pour le toucher, la langue pour le goût et le nez pour l'odorat."
P_RECEPTEURS = "Ces organes contiennent des récepteurs qui captent la lumière, les sons, le contact, les saveurs ou les odeurs."
P_NERFS = "Les récepteurs transforment ce qu'ils captent en messages nerveux, qui voyagent le long des nerfs jusqu'au cerveau."
P_CERVEAU = "C'est le cerveau qui reçoit ces messages et les transforme en perceptions : on voit, on entend, on sent."
P_REPONSE = "Le cerveau peut ensuite commander une réponse, par exemple un mouvement des muscles."
P_CHAINE = "Le chemin est toujours le même : un stimulus, un organe des sens, un nerf, le cerveau, puis une réponse."
P_ENSEMBLE = "Les sens travaillent souvent ensemble : quand on mange, le goût et l'odorat se mêlent pour reconnaître un aliment."
P_PROTEGER = "Il faut protéger ses sens : ne jamais regarder le Soleil en face et ne pas écouter de musique trop fort."
LECON_SENS = [("Cinq sens, cinq organes", [P_CINQ, P_ORGANES, P_RECEPTEURS]),
              ("Le message nerveux", [P_NERFS, P_CERVEAU, P_REPONSE, P_CHAINE]),
              ("Des sens qui coopèrent", [P_ENSEMBLE, P_PROTEGER])]

# ---------------------------------------------------------------- Leçon 3 : illusions et perception
I_INTERPRETE = "Le cerveau ne se contente pas d'enregistrer : il interprète les messages des sens."
I_ILLUSION = "Une illusion, c'est quand notre perception est différente de la réalité que l'on peut mesurer."
I_MESURE = "Pour vérifier, on mesure : avec une règle, on constate que deux traits qui semblent différents ont la même longueur."
I_TOUS = "Les illusions trompent tout le monde : ce n'est pas un défaut des yeux, c'est la façon dont le cerveau travaille."
I_AMBIGUE = "Une figure ambiguë peut être vue de deux façons, mais le cerveau n'en voit qu'une à la fois."
I_TACHE = "Chaque œil a une tache aveugle, un endroit sans récepteurs, là où le nerf optique quitte l'œil."
I_COMPLETE = "On ne remarque pas la tache aveugle, car le cerveau complète l'image avec ce qui l'entoure."
I_CINEMA = "Au cinéma, des images fixes qui défilent vite donnent l'illusion du mouvement."
I_TIEDE = "Si l'on plonge une main dans l'eau froide et l'autre dans l'eau chaude, puis les deux dans l'eau tiède, la même eau paraît chaude à une main et froide à l'autre."
LECON_ILLUSIONS = [("Le cerveau interprète", [I_INTERPRETE, I_ILLUSION, I_MESURE, I_TOUS]),
                   ("Des images qui trompent", [I_AMBIGUE, I_TACHE, I_COMPLETE, I_CINEMA]),
                   ("Les autres sens aussi", [I_TIEDE])]

# ---------------------------------------------------------------- Leçon 4 : l'attention
A_CHOISIR = "L'attention permet au cerveau de choisir une information et de laisser les autres de côté."
A_LIMITE = "L'attention a des limites : on ne peut pas bien faire deux tâches difficiles en même temps."
A_GORILLE = "Quand on se concentre très fort sur une tâche, on peut ne pas voir quelque chose d'inattendu, même s'il passe sous nos yeux."
A_AUTO = "Lire est devenu automatique : quand on doit compter des mots qui sont des noms de nombres, la lecture nous gêne et nous ralentit."
A_DISTRACTION = "Les bruits, les écrans et les notifications attirent l'attention et nous distraient."
A_OBJECTIF = "Pour se concentrer, on commence par savoir précisément ce que l'on doit faire."
A_RANGER = "On éloigne ce qui distrait : un bureau rangé, un écran éteint, un endroit calme."
A_UNE = "On fait une seule tâche à la fois, puis on passe à la suivante."
A_ENTRAINER = "On peut apprendre à faire attention à son attention : remarquer quand on est distrait, puis revenir à sa tâche."
LECON_ATTENTION = [("Choisir une information", [A_CHOISIR, A_LIMITE, A_GORILLE, A_AUTO]),
                   ("Ce qui nous distrait", [A_DISTRACTION]),
                   ("Des stratégies pour se concentrer", [A_OBJECTIF, A_RANGER, A_UNE, A_ENTRAINER])]

# ---------------------------------------------------------------- Leçon 5 : mémoriser
M_COURT = "La mémoire à court terme garde une information quelques instants, le temps de s'en servir."
M_LONG = "La mémoire à long terme garde des souvenirs et des connaissances pendant des années."
M_ATTENTION = "Pour mémoriser, il faut d'abord faire attention à l'information."
M_REGROUPER = "Regrouper les informations aide à les retenir : six chiffres se retiennent mieux en trois paquets de deux."
M_ASSOCIER = "Associer une information à une image, à une histoire ou à ce que l'on connaît déjà aide à la retenir."
M_TESTER = "Se tester, en essayant de retrouver l'information sans regarder, est plus efficace que relire."
M_ESPACER = "Il vaut mieux répéter plusieurs fois, en espaçant les révisions dans le temps, que tout répéter d'un coup."
M_SOMMEIL = "Pendant le sommeil, le cerveau consolide ce que l'on a appris dans la journée."
M_OUBLI = "Oublier est normal : c'est en revenant sur une information qu'on la garde plus longtemps."
LECON_MEMOIRE = [("Deux mémoires", [M_COURT, M_LONG, M_ATTENTION]),
                 ("Des stratégies pour retenir", [M_REGROUPER, M_ASSOCIER, M_TESTER, M_ESPACER]),
                 ("Dormir et revenir", [M_SOMMEIL, M_OUBLI])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
