# Le Labo des illusions — escape game de sciences (cycle 3, jeu n°25)

Sciences et technologie, programme 2026 (BO n° 24 du 11 juin 2026, annexe 2, « Le cerveau : introduction à quelques grandes fonctions ») ; progression de l'enseignant : année B, périodes 4 et 5 :
*Le cerveau : localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions. Comprendre quelques mécanismes perceptifs. Déterminer des stratégies pour focaliser son attention sur une tâche identifiée et mémoriser une information.*

**Jouer** : version immersive `../immersifs/cerveau/` (5 grades : Curieux du labo ≈ CE2, Apprenti neuroscientifique ≈ CM1, Assistant de recherche ≈ CM2, Chercheur ≈ 6ᵉ, Directeur de recherche ≈ 5ᵉ).
Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.

## Points de vigilance

**Aucun contenu sur les troubles, les maladies ou les diagnostics.** On ne « teste » pas les élèves : chacun fait des expériences sur sa propre perception, son attention et sa mémoire, sans comparer ni classer. Les **neuromythes** sont présentés comme faux (« on n'utilise que 10 % de son cerveau ») ou écartés (cerveau « gauche » ou « droit », « styles d'apprentissage », « intelligences multiples »). Les stratégies d'attention et de mémorisation s'appuient sur des sources sérieuses (La main à la pâte, Institut du Cerveau, S. Dehaene au Collège de France). Personnages inventés.

## Fil narratif

Le Labo des illusions, un laboratoire de sciences du cerveau ouvert au public, ferme ses portes ce soir. Inès, chercheuse en neurosciences, confie aux élèves, apprentis neuroscientifiques, cinq expériences à mener sur leur propre cerveau. Dans chaque salle, un membre de l'équipe leur confie un mot-clé :
> Le cerveau est un ORGANE bien protégé ; il reçoit les messages des SENS et les interprète, parfois jusqu'à l'ILLUSION ; l'ATTENTION choisit ce qui compte, et la MÉMOIRE le garde, surtout si l'on se teste, que l'on révise plusieurs fois et que l'on dort bien.

| Salle | Lieu | Personnage (inventé) | Mot |
|---|---|---|---|
| 1 | La salle d'anatomie du Labo des illusions | Hugo, professeur du labo, spécialiste d'anatomie | ORGANE |
| 2 | Le labo des sens, avec ses stations d'expériences | Nora, ingénieure du labo des sens | SENS |
| 3 | La galerie des illusions du labo | Malik, médiateur scientifique de la galerie des illusions | ILLUSION |
| 4 | La salle du projecteur, consacrée à l'attention | Jade, psychologue scolaire, conseillère du labo | ATTENTION |
| 5 | La salle des souvenirs, où se trouve le coffre du labo | Tom, élève volontaire du labo, en CM2 | MÉMOIRE |

## 🎯 Compétences du programme (vue d'ensemble)

| Salle | Compétence du programme |
|---|---|
| 1 | Localiser le cerveau et l'identifier comme un organe impliqué dans différentes fonctions (perception sensorielle, commande motrice, langage, apprentissage et mémorisation, émotions, rêves) |
| 2 | Comprendre quelques mécanismes perceptifs : les organes des sens captent, le message nerveux va au cerveau, le cerveau perçoit et commande une réponse |
| 3 | Comprendre quelques mécanismes perceptifs : la perception peut différer de la réalité physique (illusions sensorielles, comparer ses perceptions, vérifier par la mesure) |
| 4 | Déterminer des stratégies pour focaliser son attention sur une tâche identifiée |
| 5 | Déterminer des stratégies pour mémoriser une information (mémoire à court terme et à long terme ; tester les conditions qui facilitent la restitution) |

CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères simples en CM1 ; vocabulaire précis en CM2 (récepteurs, message nerveux, nerf optique, tache aveugle, mémoire à court et à long terme, consolidation). Code final (salle 5) : OSIAM (premières lettres des mots-clés), et ESNNE en CM2 (dernières lettres).

## Solutions (générées depuis `assets/data/enigmes.json`)

### Salle n°1, la salle d'anatomie — Le cerveau, un organe (mot : **ORGANE**)

<details><summary><b>1-1 Le schéma de la tête</b> (plan)</summary>

Repère 1 : le crâne, l'os qui entoure et protège le cerveau. Repère 2 : le cerveau. Repère 3 : la moelle épinière, qui descend dans le dos et relie le cerveau au corps. Repère 4 : l'œil. En CM2, repère 5 : le cervelet, sous l'arrière du cerveau ; le cœur et l'estomac ne sont pas dans la tête.

</details>

<details><summary><b>1-2 Les fonctions du cerveau</b> (association)</summary>

Le cerveau perçoit (je vois un arc-en-ciel), commande les mouvements (je lance un ballon) et garde des souvenirs (je me rappelle mon anniversaire). En CM2 : il permet aussi de parler (je raconte une histoire), de ressentir des émotions (j'ai peur devant un film) et de rêver (pendant le sommeil).

</details>

<details><summary><b>1-3 Les idées reçues du labo</b> (vraifaux)</summary>

Le cerveau est dans la tête, protégé par le crâne ; il est formé de milliards de neurones. On utilise tout son cerveau : l'idée qu'on n'en utiliserait que 10 % est fausse. En CM2 : le cerveau pèse environ 1,3 kg chez l'adulte ; le cervelet aide à garder l'équilibre ; le casque protège la tête.

</details>

<details><summary><b>1-4 L'examen de l'apprenti</b> (qcm, CM2)</summary>

Les neurones sont les cellules nerveuses du cerveau. La moelle épinière relie le cerveau au reste du corps. Le cerveau pèse environ 1,3 kg chez l'adulte. Le cervelet aide à garder l'équilibre.

</details>


### Salle n°2, le labo des sens — Percevoir le monde (mot : **SENS**)

<details><summary><b>2-1 Chaque sens son organe</b> (association)</summary>

La vue correspond à l'œil, l'ouïe à l'oreille, le toucher à la peau. En CM2 : les récepteurs de l'œil captent la lumière, ceux de l'oreille les sons, ceux de la peau le contact, ceux de la langue les saveurs et ceux du nez les odeurs.

</details>

<details><summary><b>2-2 Le chemin du message</b> (ordre)</summary>

Le son arrive à l'oreille ; le message nerveux part par un nerf ; le cerveau perçoit le son et commande le geste ; la main se lève. En CM2 : stimulus (la lumière), organe des sens (l'œil et ses récepteurs), message nerveux dans le nerf optique, cerveau, puis réponse (les muscles du cou tournent la tête).

</details>

<details><summary><b>2-3 Le carnet de Nora</b> (trous)</summary>

Nous avons cinq sens. L'œil, l'oreille, la peau, la langue et le nez captent des informations ; les messages vont au cerveau par les nerfs ; c'est le cerveau qui perçoit. En CM2 : les récepteurs transforment ce qu'ils captent en messages nerveux ; le goût et l'odorat se mêlent pour reconnaître un aliment.

</details>

<details><summary><b>2-4 Le quiz des sens</b> (qcm, CM2)</summary>

Les récepteurs captent la lumière, les sons, le contact, les saveurs ou les odeurs. Les messages nerveux voyagent dans les nerfs. C'est le cerveau qui perçoit. On protège ses sens : jamais le Soleil en face, pas de musique trop forte.

</details>


### Salle n°3, la galerie des illusions — Le cerveau interprète (mot : **ILLUSION**)

<details><summary><b>3-1 Les deux traits</b> (code)</summary>

Les deux traits mesurent la même longueur (6 cm en CM1, 5 cm en CM2), la différence est de 0 cm. Les petites flèches tournées vers l'extérieur ou vers l'intérieur trompent le cerveau : c'est une illusion d'optique. Seule la mesure dit la réalité.

</details>

<details><summary><b>3-2 Illusion ou réalité ?</b> (tri)</summary>

Deux traits égaux qui paraissent inégaux, des images fixes qui semblent bouger au cinéma et l'eau tiède qui paraît chaude à une main et froide à l'autre sont des illusions. La règle, le thermomètre et la balance donnent des mesures. En CM2 : une figure ambiguë vue de deux façons est aussi une perception construite par le cerveau.

</details>

<details><summary><b>3-3 La carte qui se trompe</b> (intrus)</summary>

Les illusions trompent tout le monde : ce n'est pas un défaut des yeux, c'est la façon dont le cerveau interprète. L'intrus est la carte qui dit que seules les personnes qui voient mal sont trompées. En CM2 : chaque œil a une tache aveugle, là où le nerf optique quitte l'œil, et le cerveau complète l'image ; l'intrus dit que le cerveau laisse un trou noir dans l'image.

</details>

<details><summary><b>3-4 Le grand jeu de la galerie</b> (qcm, CM2)</summary>

Une illusion, c'est une perception différente de la réalité que l'on mesure. Le cerveau interprète les messages des sens. La tache aveugle n'a pas de récepteurs, mais le cerveau complète l'image. L'eau tiède paraît chaude ou froide selon la main.

</details>


### Salle n°4, la salle du projecteur — Faire attention (mot : **ATTENTION**)

<details><summary><b>4-1 Les expériences de l'attention</b> (vraifaux)</summary>

L'attention choisit une information et laisse les autres de côté. On ne peut pas bien faire deux tâches difficiles en même temps. Quand on compte très fort les passes d'un ballon dans une vidéo, on peut ne pas voir un personnage déguisé en gorille qui traverse l'image. En CM2 : la lecture est automatique, elle gêne quand on doit compter des mots qui sont des noms de nombres ; les écrans et les notifications attirent l'attention.

</details>

<details><summary><b>4-2 Le bureau de la concentration</b> (tri)</summary>

Savoir ce que l'on doit faire, ranger son bureau et éteindre l'écran aident à se concentrer ; un téléphone qui sonne et la télévision allumée distraient. En CM2 : faire une seule tâche à la fois et revenir à sa tâche quand on remarque qu'on est distrait sont des stratégies ; passer d'une tâche à l'autre sans arrêt et garder les notifications distraient.

</details>

<details><summary><b>4-3 Le cadenas des mots qui comptent</b> (code)</summary>

En CM1, il faut compter les mots : 3, 1 et 2. En CM2 : 2, 4, 1, 3 et 5. Le cerveau lit automatiquement les mots et veut répondre « deux » ou « quatre » : il faut garder son attention sur la tâche demandée, compter, et ne pas se laisser entraîner par la lecture. C'est une version de l'effet Stroop.

</details>

<details><summary><b>4-4 Les conseils de Jade</b> (qcm, CM2)</summary>

L'attention choisit une information. Pour se concentrer, on se fixe un objectif précis, on éloigne ce qui distrait et on fait une seule tâche à la fois. Quand on remarque qu'on est distrait, on revient à sa tâche.

</details>


### Salle n°5, la salle des souvenirs — Mémoriser (mot : **MÉMOIRE**)

<details><summary><b>5-1 Comment apprendre une leçon</b> (ordre)</summary>

Pour apprendre une leçon, on fait d'abord attention, on comprend, puis on se teste sans regarder et on révise un autre jour. En CM2 : on regroupe et on associe pour comprendre, on se teste le soir, le sommeil consolide pendant la nuit, et on révise quelques jours plus tard.

</details>

<details><summary><b>5-2 Les astuces de mémoire</b> (association)</summary>

Regrouper : 06 12 34 au lieu de 0 6 1 2 3 4. Associer : relier un mot à une image. Se tester : réciter sans regarder. En CM2 : espacer les révisions (lundi, mercredi, la semaine suivante) et dormir pour consolider.

</details>

<details><summary><b>5-3 Le code des souvenirs</b> (code)</summary>

Les cinq mots-clés sont ORGANE, SENS, ILLUSION, ATTENTION et MÉMOIRE. Premières lettres : OSIAM. En CM2, dernières lettres : ESNNE. Essayer de retrouver les mots sans regarder, c'est se tester : la meilleure façon de mémoriser.

</details>

<details><summary><b>5-4 Le dernier souvenir</b> (qcm, CM2)</summary>

La mémoire à court terme garde une information quelques instants ; la mémoire à long terme la garde des années. Se tester est plus efficace que relire. Pendant le sommeil, le cerveau consolide ce que l'on a appris. Oublier est normal : on garde une information en y revenant.

</details>


## Sources

- Programme de sciences et technologie du cycle 3 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2), « Le cerveau : introduction à quelques grandes fonctions »
- progression de l'enseignant : année B, périodes 4 et 5
- Institut du Cerveau, livrets « À la découverte du cerveau » (institutducerveau.org)
- Fondation La main à la pâte, « Les écrans, le cerveau… et l'enfant » (séquences « Une illusion de mouvement » et « Grand ou petit ? Une illusion de taille »)
- Fondation La main à la pâte, « Mon cerveau à l'écran, mon cerveau qui apprend » (« L'attention et ses limites ») et séquence « Attention, concentration et distraction »
- S. Dehaene, Collège de France, « Fondements cognitifs des apprentissages scolaires » (les quatre piliers de l'apprentissage : attention, engagement actif, retour d'information, consolidation)
- D. Simons et C. Chabris, « Gorillas in our midst » (1999), expérience du gorille invisible
- J. R. Stroop (1935), effet Stroop. Détail : README.md, section Sources.

## Fichiers

- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; schéma de la tête, chaîne de la perception, traits à mesurer, projecteur de l'attention et chemin de la mémoire en SVG dans `tests/donnees/schemas.py`.
- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py cerveau --theme cerveau/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py cerveau` et `finir-jeu.py cerveau`.
- Prompts des médias : `python cerveau/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py cerveau`.
- Grades : `vingt-mille-lieues/outils/immersif/grades/cerveau_s1..s5.py` et `cerveau_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/cerveau.json`.
