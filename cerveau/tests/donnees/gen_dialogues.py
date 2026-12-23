# -*- coding: utf-8 -*-
"""Génère dialogues.json (Le Labo des illusions). Lancer : python gen_dialogues.py <dossier data>
Personnages inventés. Le Labo des illusions, laboratoire de sciences du cerveau, ferme ses portes ce soir : pour en sortir,
les élèves, apprentis neuroscientifiques, mènent cinq expériences sur leur propre cerveau. Chaque salle donne un mot-clé ;
les cinq mots ouvrent le coffre du labo."""
import json, os, sys

MOTS = ["ORGANE", "SENS", "ILLUSION", "ATTENTION", "MÉMOIRE"]
PHRASE = ("Le cerveau est un ORGANE bien protégé ; il reçoit les messages des SENS et les interprète, parfois jusqu'à l'ILLUSION ; "
          "l'ATTENTION choisit ce qui compte, et la MÉMOIRE le garde, surtout si l'on se teste, que l'on révise plusieurs fois et que l'on dort bien.")

DIALOGUES = {
    "metadata": {"jeu": "Le Labo des illusions",
                 "sujet": "Le cerveau : localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions ; comprendre quelques mécanismes perceptifs ; déterminer des stratégies pour focaliser son attention et mémoriser — sciences, cycle 3",
                 "niveaux": ["CM1", "CM2"],
                 "phrase_bilan": PHRASE,
                 "lien_autres_jeux": "Prolonge les jeux n°08 (le corps humain : digestion, circulation), n°09 (la lumière et l'œil) et n°15 (les fonctions du vivant) ; donne aux élèves des stratégies d'attention et de mémorisation réutilisables dans tous les jeux de la collection.",
                 "sources": "Programme de sciences et technologie du cycle 3 (BO n° 24 du 11 juin 2026, annexe 2) ; Institut du Cerveau ; Fondation La main à la pâte ; S. Dehaene, Collège de France. Détail : README.md, section Sources.",
                 "vigilance": "Aucun contenu sur les troubles ou les diagnostics ; on ne « teste » pas les élèves, on fait des expériences sans comparer ni classer. Neuromythes présentés comme faux. Personnages inventés."},
    "personnages": {"ines": {"nom": "Inès", "role": "Chercheuse en neurosciences, directrice du Labo des illusions"},
                    "hugo": {"nom": "Hugo", "role": "Professeur du labo, spécialiste d'anatomie"},
                    "nora": {"nom": "Nora", "role": "Ingénieure du labo des sens"},
                    "malik": {"nom": "Malik", "role": "Médiateur scientifique de la galerie des illusions"},
                    "jade": {"nom": "Jade", "role": "Psychologue scolaire, conseillère du labo"},
                    "tom": {"nom": "Tom", "role": "Élève volontaire du labo, en CM2"}},
    "intro_accueil": "Bonjour, je suis Inès, chercheuse en neurosciences et directrice du Labo des illusions. Ici, on étudie l'organe le plus étonnant du corps : le cerveau. Ce soir, le labo ferme ses portes, et la seule façon d'en sortir est de réussir nos cinq expériences, une par salle. Bonne nouvelle : vous avez tout le matériel sur vous, puisque chacun de vous a un cerveau ! Dans chaque salle, un membre de l'équipe vous confiera un mot-clé. Avec les cinq mots, vous ouvrirez le coffre du labo. Prêts, apprentis neuroscientifiques ?",
    "salles": [
        {"num": 1, "titre": "La salle d'anatomie", "decor": "anatomie", "motCle": MOTS[0], "lieu": "La salle d'anatomie du Labo des illusions",
         "description": "Un grand modèle de tête en plastique ouvert sur le cerveau, un schéma de profil sans étiquettes, un tableau des fonctions, une boîte à idées et des casques de vélo alignés sur une étagère.",
         "sens": ["À voir : le modèle de cerveau aux plis roses", "À entendre : le ronronnement d'un ordinateur", "À toucher : la coque lisse d'un casque de vélo"],
         "dialogue_intro": {"perso": "hugo", "nom": "Hugo", "texte": "Bienvenue dans ma salle d'anatomie, je suis le professeur Hugo. Regardez ce modèle : voici le cerveau, bien à l'abri dans le crâne. Il pèse à peu près le poids d'une grosse bouteille d'eau, et pourtant il fait presque tout : voir, bouger, parler, se souvenir. Commençons par savoir où il se trouve."},
         "dialogue_reussite": {"perso": "hugo", "nom": "Hugo", "texte": "Bravo ! Votre premier mot est <b>ORGANE</b>. Le cerveau est un organe, protégé et relié à tout le corps. Mais comment sait-il ce qui se passe dehors ? Nora vous attend au labo des sens."}},
        {"num": 2, "titre": "Le labo des sens", "decor": "sens", "motCle": MOTS[1], "lieu": "Le labo des sens, avec ses stations d'expériences",
         "description": "Cinq stations d'expériences : une boîte noire avec une lampe, une cloche, des tissus à toucher, des petits pots à sentir et des gobelets à goûter ; au mur, un grand schéma du chemin d'un message.",
         "sens": ["À voir : la petite lampe qui s'allume dans la boîte noire", "À entendre : le tintement d'une cloche", "À toucher : un tissu tout doux"],
         "dialogue_intro": {"perso": "nora", "nom": "Nora", "texte": "Salut, je suis Nora, l'ingénieure du labo des sens. Vos yeux, vos oreilles, votre peau, votre langue et votre nez sont de vrais capteurs. Mais ce ne sont pas eux qui voient ou qui entendent : ils envoient des messages au cerveau. Suivons le chemin d'un message."},
         "dialogue_reussite": {"perso": "nora", "nom": "Nora", "texte": "Excellent ! Votre deuxième mot est <b>SENS</b>. Les sens captent, le cerveau perçoit. Mais le cerveau ne se contente pas de recevoir : il interprète, et parfois il se trompe. Malik va vous le prouver dans la galerie des illusions."}},
        {"num": 3, "titre": "La galerie des illusions", "decor": "illusions", "motCle": MOTS[2], "lieu": "La galerie des illusions du labo",
         "description": "Une longue galerie aux murs couverts de figures étranges, deux traits à mesurer sur un tableau, une règle géante, trois bassines d'eau, un vieux projecteur de cinéma et un rideau noir.",
         "sens": ["À voir : des figures qui semblent bouger", "À entendre : le cliquetis du vieux projecteur", "À toucher : l'eau tiède d'une bassine"],
         "dialogue_intro": {"perso": "malik", "nom": "Malik", "texte": "Bienvenue dans ma galerie, je suis Malik. Ici, vos yeux vont vous jouer des tours… ou plutôt votre cerveau ! Tout le monde se fait avoir, moi le premier. Le secret pour ne pas se laisser tromper ? Vérifier, mesurer, expérimenter."},
         "dialogue_reussite": {"perso": "malik", "nom": "Malik", "texte": "Bien joué ! Votre troisième mot est <b>ILLUSION</b>. Le cerveau interprète, et une mesure permet de vérifier. Maintenant, voyons comment il choisit ce qu'il regarde : Jade vous attend dans la salle du projecteur."}},
        {"num": 4, "titre": "La salle du projecteur", "decor": "attention", "motCle": MOTS[3], "lieu": "La salle du projecteur, consacrée à l'attention",
         "description": "Une salle sombre traversée par le faisceau d'un projecteur, un bureau bien rangé d'un côté et un bureau encombré de l'autre, un écran éteint, un cadenas à chiffres et des cartes à ranger.",
         "sens": ["À voir : le faisceau du projecteur dans la pénombre", "À entendre : un téléphone qui vibre au loin", "À toucher : les molettes du cadenas"],
         "dialogue_intro": {"perso": "jade", "nom": "Jade", "texte": "Bonjour, je suis Jade, psychologue scolaire. J'aide le labo à comprendre comment les élèves apprennent. Votre attention, c'est comme ce projecteur : elle éclaire une chose et laisse le reste dans l'ombre. Personne ne peut tout regarder à la fois. Je vais vous donner des astuces pour bien diriger votre projecteur."},
         "dialogue_reussite": {"perso": "jade", "nom": "Jade", "texte": "Parfait ! Votre quatrième mot est <b>ATTENTION</b>. Sans elle, rien ne rentre dans la mémoire. Justement, Tom vous attend dans la salle des souvenirs pour la dernière expérience."}},
        {"num": 5, "titre": "La salle des souvenirs", "decor": "memoire", "motCle": MOTS[4], "lieu": "La salle des souvenirs, où se trouve le coffre du labo",
         "description": "Une salle chaleureuse avec des étagères de boîtes étiquetées, un tableau de cartes à retourner, un calendrier de révisions, un coin repos avec un coussin et, au fond, le grand coffre du labo à cinq symboles.",
         "sens": ["À voir : les boîtes rangées par couleur et par numéro", "À entendre : le tic-tac d'une horloge", "À toucher : les cartes du jeu de mémoire"],
         "dialogue_intro": {"perso": "tom", "nom": "Tom", "texte": "Salut, moi c'est Tom, je suis en CM2 et je participe aux expériences du labo, avec l'accord de mes parents. Avant, je relisais ma leçon dix fois et j'oubliais tout. Inès m'a montré de vraies astuces pour retenir. Je vous les partage, et ensuite on ouvre le coffre ensemble !"},
         "dialogue_fin": {"perso": "tom", "nom": "Tom", "texte": "Le dernier mot est <b>MÉMOIRE</b>. Organe, sens, illusion, attention, mémoire : vous avez fait le tour du cerveau ! Le coffre s'ouvre, et le labo vous remet votre diplôme d'apprenti neuroscientifique. Ce soir, dormez bien : votre cerveau va ranger tout ce que vous avez appris aujourd'hui."}},
    ]}


def main(dest):
    json.dump(DIALOGUES, open(os.path.join(dest, "dialogues.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
