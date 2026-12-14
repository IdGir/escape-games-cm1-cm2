# Le Robot de l'atelier — escape game de sciences (cycle 3, jeu n°18)

Sciences et technologie, programme 2026 du cycle 3, domaine « Les objets techniques au cœur de la société », « Programmation d'objets techniques — Algorithmes et programmation » ; progression de l'enseignant : année B, période 4 :
*Les objets techniques. Traduire un langage simple en langage naturel. Utiliser un programme pour agir sur le comportement d'un objet technique.*
Dans le programme 2026, ces deux compétences sont au CM1 ; le CM2 ajoute : comprendre un algorithme, repérer les boucles et les conditions, modifier, tester et valider un programme par essai-erreur. Le jeu fait suite à « La Panne de l'usine » (n°04) et au jeu sur l'électricité (n°14).

**Jouer** : version immersive `../immersifs/programmation-robot/` (5 grades : Apprenti de l'atelier ≈ CE2, Opérateur ≈ CM1, Programmeur ≈ CM2, Ingénieur ≈ 6ᵉ, Expert en robotique ≈ 5ᵉ).
Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.

## Points de vigilance

**Un seul petit langage, le même partout** : « avancer » (une case tout droit), « tourner à droite », « tourner à gauche » (un quart de tour sur place), « ramasser », « déposer », « répéter N fois [ … ] », « si … alors … sinon … ». « Avancer de 3 cases » est une écriture courte de « avancer, avancer, avancer ». Quadrillage : colonnes A, B, C… de gauche à droite, lignes 1, 2, 3… de haut en bas. Toutes les arrivées du robot sont calculées par un simulateur (`tests/donnees/robot.py`, vérifications dans `scenes.py`).

Tout se fait dans le jeu, sans logiciel externe ni robot physique. Le guide pédagogique propose une version débranchée et une passerelle vers Scratch ou un robot de classe.

## Fil narratif

Une coupure de courant a mélangé la mémoire de Boulon, le robot de l'atelier : il ne sait plus sortir. Les élèves programmeurs apprennent, salle après salle, à lire un programme, à l'exécuter, à le raccourcir, à le faire réagir à un capteur et à le corriger. Les cinq mots-clés sont les cinq actions du programmeur :

> Boulon sait AVANCER et TOURNER dans l'ordre de son programme ; une boucle lui fait RÉPÉTER des instructions ; ses capteurs lui permettent de DÉTECTER un obstacle ; et quand il se trompe, nous savons CORRIGER le programme.

| Salle | Lieu | Personnage (inventé) | Mot |
|---|---|---|---|
| 1 | L'atelier de robotique, devant le grand tableau des consignes | Maëlle, roboticienne, responsable de l'atelier | AVANCER |
| 2 | L'entrepôt de l'atelier, au sol peint en quadrillage | Karim, technicien de maintenance de l'entrepôt | TOURNER |
| 3 | Le coin du club de code, au fond de l'atelier | Lou, élève de CM2 qui programme un jeu vidéo au club de code | RÉPÉTER |
| 4 | Le hall d'entrée de l'atelier, plein d'objets automatiques | Samuel, ingénieur en automatismes, spécialiste des capteurs | DÉTECTER |
| 5 | Le labyrinthe de caisses devant la grande porte de l'atelier | Boulon, le robot de l'atelier | CORRIGER |

## 🎯 Compétences du programme (vue d'ensemble)

| Salle | Compétence du programme |
|---|---|
| 1 | Traduire un programme simple en langage naturel ; associer chaque bloc ou instruction à son effet observable sur le comportement d'un objet technique ; utiliser un programme pour agir sur le comportement d'un objet technique |
| 2 | Utiliser un programme pour agir sur le comportement d'un objet technique : programmes permettant à un robot de parcourir un trajet comportant des obstacles (exécution d'une séquence sur un quadrillage) |
| 3 | Comprendre un algorithme agissant sur le comportement d'un objet technique ; repérer les boucles (CM2) — premières boucles « répéter » en CM1 |
| 4 | Repérer les conditions (CM2) ; objets techniques qui réagissent à une information donnée par un capteur (lien avec la météorologie et l'électricité) |
| 5 | Modifier, tester et valider un programme au regard du comportement de l'objet programmé ; tester et améliorer un programme par essai-erreur (CM2) |

CM1 : 3 énigmes par salle (15) : lire, traduire, exécuter, premières boucles et conditions simples. CM2 : 4 énigmes par salle (20) : programmes plus longs, boucles et conditions repérées, débogage par essai et erreur.

## Solutions (générées depuis `assets/data/enigmes.json`)

### Salle n°1 — Le tableau des consignes : lire un programme (mot : **AVANCER**)

<details><summary><b>1-1 Les étiquettes du tableau</b> (association)</summary>

« Avancer » fait passer le robot sur la case devant lui ; « tourner à droite » le fait pivoter d'un quart de tour sur place, sans changer de case ; « ramasser » lui fait prendre l'objet de sa case ; « déposer » lui fait poser l'objet qu'il porte. En CM2 : trois « avancer » font trois pas tout droit ; deux quarts de tour à droite font un demi-tour ; trois quarts de tour à droite reviennent à un quart de tour à gauche ; « tourner à gauche, avancer » mène sur la case de gauche ; « avancer, ramasser » prend l'objet posé devant.

</details>

<details><summary><b>1-2 Le message à traduire</b> (ordre)</summary>

On suit le message dans l'ordre où le robot doit agir : d'abord aller jusqu'à l'objet, puis le prendre. En CM1 : avancer de 2 cases, tourner à gauche, avancer d'une case, ramasser la boîte de vis. En CM2 : avancer de 3 cases vers la clé, ramasser la clé, faire demi-tour (deux quarts de tour), avancer de 3 cases vers le départ, déposer la clé. « Avancer de 2 cases » est une façon courte d'écrire « avancer, avancer ».

</details>

<details><summary><b>1-3 Ce que croit l'apprenti</b> (vraifaux)</summary>

Un programme est une suite d'instructions exécutées une par une, dans l'ordre. Le robot ne devine rien : « va par là » est trop vague. Quand il tourne, le robot pivote sur place : il ne change pas de case. En CM2 : traduire un programme en langage naturel, c'est l'expliquer avec des phrases de tous les jours ; trois quarts de tour à droite ont le même effet qu'un quart de tour à gauche ; dans Scratch, les instructions sont des blocs emboîtés ; l'ordre des instructions change le résultat.

</details>

<details><summary><b>1-4 Le quiz de la roboticienne</b> (qcm, CM2)</summary>

« Avancer, tourner à gauche, avancer, avancer » se traduit par « fais un pas, tourne vers ta gauche, puis fais deux pas ». Deux quarts de tour à droite font un demi-tour sur place. « Prends la pièce posée devant toi » se traduit par « avancer, ramasser ». Un algorithme est la suite des étapes pour résoudre un problème ; le programme l'écrit dans un langage que la machine comprend.

</details>


### Salle n°2 — L'entrepôt quadrillé : exécuter une séquence (mot : **TOURNER**)

<details><summary><b>2-1 Les arrivées des programmes</b> (plan)</summary>

On suit les instructions une par une avec le doigt, en partant de A5, regard vers le haut. programme A : arrivée en A3 ; programme B : arrivée en D4 ; programme C : arrivée en E3 ; programme D : arrivée en C1 ; programme E : arrivée en B3 (les programmes D et E sont seulement en CM2). Après « tourner à droite », le robot regarde vers la droite ; après « tourner à gauche », il regarde de nouveau vers le haut s'il regardait vers la droite.

</details>

<details><summary><b>2-2 L'étoile entre les caisses</b> (qcm)</summary>

Le seul programme qui mène sur l'étoile en D2 sans toucher de caisse est « avancer, tourner à droite, avancer, tourner à gauche, avancer ×2, tourner à droite, avancer ». Les autres heurtent une caisse (en B3 ou en D4). Un robot qui regarde vers le haut et tourne à droite regarde ensuite vers la droite. En CM2 : trois quarts de tour à droite le font regarder vers la gauche ; le programme « avancer ×3, … » est bloqué par la caisse de B3.

</details>

<details><summary><b>2-3 Le programme à compléter</b> (trous)</summary>

En CM1 : de A1, regard vers la droite, Boulon avance de 3 cases (jusqu'en D1), tourne à droite pour regarder vers le bas, puis avance de 2 cases jusqu'à l'étoile en D3. En CM2 : de A5, il avance de 3 cases (A2), tourne à droite, avance de 4 cases (E2), tourne à gauche et avance d'une case jusqu'à l'étoile en E1, sans toucher les caisses de B4 et de D3.

</details>

<details><summary><b>2-4 Le cadenas du chariot</b> (code, CM2)</summary>

De C5 : avancer (C4), avancer (C3), tourner à gauche (Boulon regarde vers la gauche), avancer (B3), avancer (A3), tourner à droite (il regarde vers le haut), avancer (A2). Le code est la colonne A et la ligne 2.

</details>


### Salle n°3 — Le coin des jeux : les boucles (mot : **RÉPÉTER**)

<details><summary><b>3-1 Le programme trop long</b> (trous)</summary>

Quand la même instruction revient plusieurs fois de suite, on utilise une boucle. En CM1 : « avancer » revient 4 fois, donc « répéter 4 fois [avancer] ». En CM2 : le motif « avancer, tourner à droite » revient 3 fois, donc « répéter 3 fois [avancer, tourner à droite] » ; avec une boucle, le programme est plus court.

</details>

<details><summary><b>3-2 La méthode de Lou</b> (ordre)</summary>

On repère d'abord le motif qui se répète, on compte combien de fois il revient, on écrit « répéter … fois », on place le motif à l'intérieur de la boucle, puis (en CM2) on teste le nouveau programme pour vérifier que le lutin fait toujours la même chose.

</details>

<details><summary><b>3-3 Les paires de programmes</b> (association)</summary>

On compte combien de fois le motif revient. En CM1 : « avancer, avancer, avancer » = « répéter 3 fois [avancer] » ; « tourner à droite, tourner à droite » = « répéter 2 fois [tourner à droite] » ; « avancer, ramasser, avancer, ramasser, avancer, ramasser » = « répéter 3 fois [avancer, ramasser] ». En CM2 : « avancer, avancer, avancer, avancer » = « répéter 4 fois [avancer] » ; « avancer, avancer, tourner à droite, avancer, avancer, tourner à droite » = « répéter 2 fois [avancer, avancer, tourner à droite] » ; « tourner à droite, tourner à droite, tourner à droite » = « répéter 3 fois [tourner à droite] » ; « avancer, ramasser, avancer, déposer, avancer, ramasser, avancer, déposer » = « répéter 2 fois [avancer, ramasser, avancer, déposer] » ; « avancer, tourner à gauche, avancer, tourner à gauche, avancer, tourner à gauche, avancer, tourner à gauche » = « répéter 4 fois [avancer, tourner à gauche] ».

</details>

<details><summary><b>3-4 Le carré raté</b> (intrus, CM2)</summary>

Un carré a 4 côtés et 4 coins : le motif doit être répété 4 fois. « Répéter 4 fois [avancer, tourner à droite] », « répéter 4 fois [avancer, avancer, tourner à gauche] » (un carré plus grand, dans l'autre sens) et « répéter 4 fois [tourner à droite, avancer] » ramènent le lutin à son départ. « Répéter 3 fois [avancer, tourner à droite] » ne fait que trois côtés : c'est l'intrus.

</details>


### Salle n°4 — Le hall des capteurs : les conditions (mot : **DÉTECTER**)

<details><summary><b>4-1 Les objets qui réagissent</b> (association)</summary>

Un capteur donne une information ; le programme décide de l'action. En CM1 : l'éclairage de rue s'allume s'il fait sombre ; la porte automatique s'ouvre si quelqu'un approche ; l'aspirateur robot change de direction s'il rencontre un obstacle. En CM2 : un capteur de lumière indique s'il fait clair ou sombre ; un capteur de distance, si un obstacle est proche ou loin ; un capteur de contact, si l'objet touche quelque chose ; un capteur de température, s'il fait chaud ou froid ; un détecteur de mouvement, si quelque chose bouge devant lui.

</details>

<details><summary><b>4-2 La règle de Boulon</b> (tri)</summary>

On vérifie la condition pour chaque situation : si elle est vraie, Boulon tourne ; si elle est fausse, il avance. En CM1 : une caisse juste devant ou le mur juste devant font tourner Boulon ; une case libre devant lui ou un chariot à trois cases de lui le font avancer. En CM2 : 10 cm, 5 cm et 15 cm sont plus petits que 20 cm (il tourne) ; 2 m, 50 cm et 30 cm ne le sont pas (il avance).

</details>

<details><summary><b>4-3 L'intrus du hall</b> (intrus)</summary>

En CM1 : l'aspirateur robot, la porte automatique et l'éclairage de rue qui s'allume la nuit réagissent grâce à un capteur ; le marteau n'a ni capteur ni programme : c'est l'intrus. En CM2 : une condition commence par « si » et teste une information ; « avancer de 3 cases, puis tourner à droite » est une séquence, sans condition.

</details>

<details><summary><b>4-4 Les affirmations de Samuel</b> (vraifaux, CM2)</summary>

Le capteur donne une information, mais c'est le programme qui décide de l'action. Avec « si … alors … sinon … », l'objet choisit entre deux actions. Une condition est soit vraie, soit fausse. Un portail automatique a souvent une cellule : si quelque chose coupe son faisceau pendant la fermeture, il s'arrête. Une suite d'instructions sans « si » n'a pas de condition.

</details>


### Salle n°5 — La porte de l'atelier : déboguer (mot : **CORRIGER**)

<details><summary><b>5-1 Le trajet raté</b> (qcm)</summary>

On exécute le programme instruction par instruction et on repère la première qui ne donne pas le bon résultat. En CM1 : après deux pas, Boulon est en A3 ; « tourner à gauche » le fait regarder vers le mur : il fallait « tourner à droite » (instruction 3). En CM2 : la première boucle ne fait monter Boulon que jusqu'en A2, puis il arrive en D2 ; il faut « répéter 4 fois » dans la première boucle pour monter jusqu'en A1 et arriver en D1. Corriger ainsi un programme, c'est déboguer.

</details>

<details><summary><b>5-2 Le carnet de débogage</b> (ordre)</summary>

On teste le programme, on observe où le robot s'écarte du trajet prévu, on trouve l'instruction fausse, puis on corrige et on teste à nouveau. En CM2 : écrire le programme, le tester sur le robot, observer et noter où il s'écarte du trajet prévu, repérer la première instruction fausse, corriger puis tester à nouveau jusqu'à la réussite. C'est la démarche par essai et erreur.

</details>

<details><summary><b>5-3 Les programmes de sortie</b> (tri)</summary>

On exécute chaque programme à la main. En CM1 : « avancer ×2, tourner à droite, avancer ×5, tourner à gauche, avancer ×2 » et « tourner à droite, avancer ×5, tourner à gauche, avancer ×4 » mènent à la sortie ; « avancer ×3 » cogne la caisse de A2 ; « avancer ×2, tourner à droite, avancer ×5, tourner à droite, avancer ×2 » finit en F5, loin de la sortie. En CM2 : trois programmes sortent (dont un écrit avec des boucles) ; « tourner à droite, répéter 5 fois [avancer], tourner à droite, répéter 4 fois [avancer] » cogne le mur du bas, « répéter 2 fois [avancer], tourner à droite, répéter 4 fois [avancer], tourner à gauche, répéter 2 fois [avancer] » cogne la caisse de E2 et « avancer ×2, tourner à droite, avancer ×5, tourner à droite, avancer ×2 » ne va pas jusqu'à la sortie. Plusieurs programmes justes peuvent exister.

</details>

<details><summary><b>5-4 Le code de la porte</b> (code, CM2)</summary>

De A5, Boulon tourne à droite et avance de 5 cases jusqu'en F5 (répéter 5 fois), tourne à gauche et monte de 4 cases jusqu'en F1 (répéter 4 fois). Il parcourt 5 + 4 = 9 cases. Le code est 5, 4, 9.

</details>


## Sources

- Programme de sciences et technologie du cycle 3 (2026), « Les objets techniques au cœur de la société », « Programmation d'objets techniques — Algorithmes et programmation »
- progression de l'enseignant : année B, période 4
- Fondation La main à la pâte, projet « 1, 2, 3… codez ! » (séquences « Jouons au robot » et « Programmer avec Scratch », cycle 3)
- Eduscol, ressources d'accompagnement du programme de sciences et technologie au cycle 3 (algorithmique et programmation)
- Programme de mathématiques du cycle 3 : se repérer et se déplacer sur un quadrillage (à confirmer, cf. A-VERIFIER.md)
- Class'Code (Inria et partenaires), ressources d'initiation à la pensée informatique. Détail : README.md, section Sources.

## Fichiers

- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; quadrillages et schémas : `robot.py` ; scènes vérifiées : `scenes.py` (`python scenes.py`).
- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py programmation-robot --theme programmation-robot/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py programmation-robot` et `finir-jeu.py programmation-robot`.
- Prompts des médias : `python programmation-robot/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py programmation-robot`.
- Grades : `vingt-mille-lieues/outils/immersif/grades/programmation_robot_s1..s5.py` et `programmation_robot_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/programmation-robot.json`.
