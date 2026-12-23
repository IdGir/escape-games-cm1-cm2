# Escape games histoire et sciences : ordre de production et prompts Opus 5

Généré le 20/09/2026 à partir de `programmation histoire-géo sciences 2026.pdf` et des jeux présents dans le dépôt.

## Déjà fait (à ne pas refaire)

| Jeu existant | Ce qu'il couvre dans la progression |
|---|---|
| `declaration/` Le Secret de la Déclaration | Histoire, Année A, P4 : contexte de 1789, fin de la monarchie absolue, nouveaux principes |
| `constitution/` Le Sceau de la République | EMC, Constitution de 1958 ; couvre en grande partie « lois protectrices des droits et des libertés » (Année B, P4) |
| `mission-geo/` et `tour-du-monde/` | Géographie (hors périmètre de cette liste) |

Le jeu `mission-geo/` couvre en réalité les thèmes de la ligne « Année B » de la progression (organisation du territoire, inégalités, se nourrir, eau douce). La géographie Année A (se déplacer, Internet, Union européenne), l'EMC (programme du BO n° 24 du 13 juin 2024) et deux thèmes d'histoire du CM2 nouveaux au BO 2026 (1848-1914 ; la France depuis 1945) n'étaient pas couverts : jeux n°27 à 35, ajoutés le 24/12/2026 d'après `claude/couverture-programme-2026.md` (tableau notion par notion, sources officielles datées).

## Ordre de production (26 jeux, puis 9 jeux ajoutés le 24/12/2026)

Les n°01 à 26 sont classés dans l'ordre du calendrier scolaire : la période 1 est en cours, on commence donc par elle. Les n°27 à 35 sont classés par priorité (géographie, puis EMC, puis histoire et sciences), la période indiquée étant celle où les jouer. Dans une même période, les jeux Année A et Année B alternent : si votre classe suit l'Année A cette année, faites d'abord les jeux marqués A (et inversement).

| N° | Jeu | Matière | Année | Période | Compétence(s) du programme | Fichier prompt | Fait |
|---|---|---|---|---|---|---|---|
| 01 | Le Manuscrit de l'abbaye | Histoire | A | P1 | Décrire le rôle social de l'Église (pauvres et malades, enseignement) ; différencier art roman et art gothique. | `01-moyen-age-abbaye.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 02 | Le Secret du donjon | Histoire | B | P1 | Décrire les fonctions d'un château fort ; raconter la vie quotidienne des paysannes et des paysans. | `02-chateau-fort.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 03 | La Station météo disparue | Sciences | A | P1 | Réaliser et exploiter des mesures météorologiques avec des capteurs (thermomètre, anémomètre, pluviomètre). | `03-station-meteo.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 04 | L'Atelier de l'inventeur | Sciences | A | P1 | Décrire le fonctionnement et la constitution d'objets techniques. | `04-objets-techniques.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 05 | Le Laboratoire de Madame Mélange | Sciences | B | P1 | Comparer/mesurer des masses ; distinguer mélanges homogènes/hétérogènes ; séparer leurs constituants. | `05-melanges.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 06 | De l'édit de Nantes à Versailles | Histoire | A | P2 | La naissance du protestantisme (édit de Nantes) ; la monarchie absolue à Versailles. | `06-versailles.md` | [x] |
| 07 | L'Atelier de Léonard à Amboise | Histoire | B | P2 | François Ier, protecteur des arts et des lettres à la Renaissance (Léonard de Vinci). | `07-renaissance.md` | [x] |
| 08 | Le Grand Repas du chef | Sciences | A | P2 | Besoins alimentaires et nutrition humaine (programme 2026 : besoin de matière pour grandir, variation des besoins, mastication et digestion, circulation sanguine et effort ; « production et conservation des aliments » ne figure plus au programme). | `08-alimentation.md` | [x] (commit 3f8fe6e, 03/10/2026, à pousser) |
| 09 | Le Phare de l'île Lumière | Sciences | A | P2 | La lumière (matière, mouvement, énergie et information). | `09-lumiere.md` | [x] (commit 09603ba, 03/10/2026, à pousser) |
| 10 | La Fabrique des états | Sciences | B | P2 | États et constitution de la matière à l'échelle macroscopique ; propriétés de la matière. | `10-etats-matiere.md` | [x] (immersif 5 grades le 07/11/2026, commit b74eade) |
| 11 | Le Grand Prix de l'observatoire | Sciences | B | P2 | Mesurer une distance et une durée lors d'un déplacement ; différents types de mouvement. | `11-mouvement.md` | [x] (commit 1b41786, 08/11/2026 ; pas encore sur l'accueil : voir RECAP-integration-mouvement.md) |
| 12 | Les Archives du port | Histoire | A | P3 | La traite des esclaves Afrique-Amérique ; les échanges commerciaux avec les colonies. | `12-traite-colonies.md` | [x] (commit 5e81663, 11/11/2026, à pousser ; pas encore sur l'accueil) |
| 13 | La Caravelle du capitaine | Histoire | B | P3 | Les progrès techniques des explorations ; la constitution des premiers empires coloniaux. | `13-grandes-explorations.md` | [x] (commit 96cd320, 12/11/2026, à pousser ; immersif 5 grades seulement, pas de version classique ni d'accueil) |
| 14 | La Centrale en panne | Sciences | A | P3 | L'électricité. | `14-electricite.md` | [x] (commit 51c5d34, 13/11/2026, à pousser ; immersif 5 grades seulement, pas de version classique ni d'accueil) |
| 15 | La Nurserie du zoo | Sciences | B | P3 | Étapes du développement des animaux (fécondation à la naissance) ; reproduction ovipare/vivipare. | `15-naissances-animaux.md` | [x] (commit bbd807c, 14/11/2026, à pousser ; immersif 5 grades seulement, pas de version classique ni d'accueil) |
| 16 | Le Testament de l'Empereur | Histoire | B | P4 | Napoléon, du général à l'empereur ; lieux, symboles et rites de la République ; lois protectrices des libertés. | `16-napoleon-republique.md` | [x] (commits 293c617 et 4454f35, 28/11/2026, à pousser ; immersif 5 grades seulement, médias en attente) |
| 17 | L'Expédition biodiversité | Sciences | A | P4 | Panorama du vivant, biodiversité ; structure et dynamique d'un écosystème. | `17-vivant-ecosystemes.md` | [x] (commits 076946e et e66c306, 18/11/2026, à pousser ; immersif 5 grades seulement, médias en attente) |
| 18 | Le Robot de l'atelier | Sciences | B | P4 | Traduire un langage simple en langage naturel ; utiliser un programme pour agir sur un objet technique. | `18-programmation-robot.md` | [x] (commits 0ba010b et 07e6e00, 14/12/2026, à pousser ; immersif 5 grades seulement, médias en attente) |
| 19 | Les Lettres du poilu | Histoire | A | P5 | Première Guerre mondiale : causes, déroulement, conséquences. | `19-grande-guerre.md` | [x] (commits c81c9b5 et 2dd2f86, 19/11/2026, à pousser ; immersif 5 grades seulement, médias en attente, RELECTURE OBLIGATOIRE) |
| 20 | Radio Londres | Histoire | A | P5 | Seconde Guerre mondiale : montée des extrêmes, collaboration et résistance, victoire des alliés. | `20-seconde-guerre.md` | [x] (commits 69e2fde et 534a971, 21/11/2026, à pousser ; immersif 5 grades seulement, médias en attente, RELECTURE OBLIGATOIRE) |
| 21 | L'Exposition universelle | Histoire | B | P5 | Énergies et machines ; la ville industrielle, révolution industrielle et progrès technique. | `21-age-industriel.md` | [x] (commit 869d8b4, 17/12/2026 ; immersif 5 grades, images et vidéos en attente) |
| 22 | Le Traité perdu de Rome | Histoire | B | P5 | La construction européenne : CECA, CEE, UE (monnaie unique, institutions). | `22-europe.md` | [x] (dossier et immersif 5 grades présents, vérifié le 23/12/2026) |
| 23 | L'Observatoire des volcans | Sciences | A | P5 | La Terre, une planète active (activité interne). | `23-terre-active.md` | [x] (commits 240abdd et 8f8948b, 24/11/2026, à pousser ; immersif 5 grades seulement, médias en attente) |
| 24 | Le Jardin de la vie | Sciences | A | P5 | La reproduction sexuelle chez le vivant. | `24-reproduction.md` | [x] (jeu dans 685e411 et a3c4dee, sw-fichiers 8b26bc1, 26/11/2026 ; immersif 5 grades seulement, médias en attente) |
| 25 | Le Labo des illusions | Sciences | B | P5 | Le cerveau ; mécanismes perceptifs ; stratégies d'attention et de mémorisation. | `25-cerveau.md` | [x] (commit 4d484eb, 23/12/2026 ; immersif 5 grades, A-VERIFIER clos le 23/12/2026) |
| 26 | Mission Climat | Sciences | B | P5 | Définir le climat local ; conséquences du changement climatique, atténuation/adaptation. | `26-climat.md` | [ ] |
| 27 | Le Grand Rallye des transports | Géographie | A | P1-P2 | Se déplacer : déplacements quotidiens, distance en km et en temps, modes de transport et infrastructures ; agglomérations et grands axes ; les migrations. | `27-se-deplacer.md` | [ ] |
| 28 | Le Câble perdu | Géographie | A | P3-P4 | Communiquer avec Internet : usages, câbles sous-marins et satellites, inégalités d'accès (monde, 5G en France) ; bien s'informer. | `28-internet.md` | [ ] |
| 29 | Le Passeport européen | Géographie | A | P5 | L'Union européenne : Europe et UE, dix pays membres dont les six fondateurs, un aménagement soutenu par l'UE dans la région. | `29-union-europeenne.md` | [ ] |
| 30 | Le Conseil des enfants | EMC | A | P1 | CM1 « Faire société » : civisme (aussi en ligne), incivilités, démocratie et suffrage direct, égalité dans la dignité, fraternité et empathie. | `30-faire-societe.md` | [ ] |
| 31 | La Mairie des jeunes citoyens | EMC | B | P4 | CM2 : citoyenneté et nationalité, droits civils et politiques, devoirs, conseil municipal ; libertés et droits fondamentaux, information fiable. | `31-citoyennete.md` | [ ] |
| 32 | L'École de tous | EMC | B | P2 | CM2 : préjugés, stéréotypes, discriminations, harcèlement et rôle du témoin ; l'école laïque et la Charte de la laïcité (RELECTURE OBLIGATOIRE). | `32-droits-laicite.md` | [ ] |
| 33 | Le Registre de la République | Histoire | B | P4 | CM2 : naissance de la République (1792), 1848, lois fondatrices de la IIIe République, symboles, école et laïcité, empire colonial (RELECTURE OBLIGATOIRE). | `33-france-republicaine.md` | [ ] |
| 34 | La Capsule temporelle | Histoire | A | P5 | CM2 : la France depuis 1945, République démocratique et sociale, droits des femmes, Ve République, société transformée, construction européenne. | `34-depuis-1945.md` | [ ] |
| 35 | Le Bureau d'études | Sciences | B | P4 | Évolution des objets ; démarche de conception : croquis, contraintes et matériaux, maquette, analyse critique. | `35-conception-objet.md` | [ ] |

Regroupements possibles si vous voulez moins de jeux : 19 + 20 (les deux guerres mondiales), 15 + 24 (reproduction), 10 + 11 (matière et mouvement).

## Une conversation par jeu, l'une après l'autre

Oui : ouvrir une nouvelle conversation pour chaque jeu, et les enchaîner (pas en parallèle).

- Un jeu complet (15 à 20 énigmes, décors SVG, leçons, guides, tests jsdom) remplit un contexte : au-delà, la qualité baisse.
- Chaque jeu retouche les mêmes fichiers partagés (`index.html`, `verifier.html`, `serveur.py`, `README.md`) : deux conversations en même temps se marcheraient dessus.
- Chaque prompt est autonome : la nouvelle conversation n'a besoin d'aucun historique.
- Faire le n°01 en pilote. Si le résultat vous convient, enchaîner ; sinon dites-le-moi et j'ajuste le socle commun avant de lancer les 25 suivants.

## Lancer un jeu, pas à pas

Outil : l'application Claude sur votre ordinateur, avec accès au dossier du dépôt.

1. Nouvelle conversation ; choisir le modèle Opus 5 et le dossier de travail `E:\IDRISS\PROJET ESCAPE GAMES`.
2. Ouvrir le fichier prompt du jeu (colonne « Fichier prompt ») avec le Bloc-notes. Ctrl + A, Ctrl + C.
3. Coller dans la conversation (Ctrl + V) et envoyer.
4. À la fin, Opus 5 vous donne les commandes de publication ; vérifier qu'il indique `escape-games` comme branche.
5. Publier : touches Windows + R, taper `cmd`, Entrée, puis `E:`, `cd "\IDRISS\PROJET ESCAPE GAMES"`, `git status`, `git push origin escape-games`.
6. Cocher la case « Fait », passer au jeu suivant dans une nouvelle conversation.

Si une conversation approche de 80 % de contexte, elle écrit `RECAP-<jeu>.md` à la racine du dépôt (à ne pas commiter) : coller ce fichier dans une nouvelle conversation, avec le prompt du jeu, pour reprendre.

## Notes

- Les scénarios, titres et découpages en salles sont des propositions : Opus 5 peut les améliorer, mais le contenu de la colonne « programme » doit être couvert.
- Cinq jeux touchent des sujets sensibles (n°12 traite et plantations, n°19 et n°20 guerres mondiales, n°32 discriminations et laïcité, n°33 empire colonial) : relire attentivement avant de les proposer aux élèves.
- Volontairement sans escape game : la puberté et la reproduction humaine (sciences CM1 et CM2), qui relèvent d'une séquence d'éducation à la vie affective et relationnelle menée par l'enseignant.
- Les faits (dates, chiffres) sont à vérifier par Opus 5 sur des sources officielles ; les points non vérifiés sont listés dans `A-VERIFIER.md` de chaque jeu.

## Règles du moteur v2 (octobre 2026) — obligatoires

Le jeu utilise le moteur d'énigmes v2 (fichiers maîtres dans `outils-moteur/`, voir `outils-moteur/README.md` ; s'installe avec `python outils-moteur/installer.py`, en ajoutant le slug du jeu à la liste `JEUX`) :
- Barème : énigme juste **du premier coup = 10 points**, après une erreur = **3 points** ; coffre final 10 / 3 ; bonus de rapidité 3 points par salle ; indice = moins 2 points. Score maximal 185 (CM1) / 235 (CM2). Le barème est rappelé en tête de chaque énigme : les élèves doivent être poussés à relire la leçon avant de valider.
- Chaque énigme se valide par un bouton. En cas d'erreur, n'afficher que **le nombre** de réponses justes (« 2 associations justes sur 4 »), jamais lesquelles ; une réponse incomplète n'est pas une erreur.
- **Aucun texte après la réussite** : ni correction, ni explication, ni dialogue de réussite (`dialogue_reussite` n'est pas joué). Le champ `correction` reste dans `enigmes.json` pour le README, les guides et les corrigés imprimés. Le bouton suivant apparaît tout de suite ; un personnage qui parle ne bloque jamais le jeu ni le chrono.
- **Mots à noter** : le mot-clé de fin de salle s'affiche une seule fois (« Notez ce mot ») ; les élèves le recopient sur la **fiche de mission** imprimable (⚙️ Réglages › Impression) et le retapent dans le **coffre final**. Ne jamais rassembler les mots automatiquement.
- **Énigmes « lettres »** : les lettres marquées sont **dans le désordre** dans le texte et accompagnées d'**au moins deux leurres** ; les élèves les rangent dans les cases.
- Tests : en plus des tests jsdom, faire passer `outils-moteur/tester_parties.py` (normal et `--toutes-fausses`) après avoir ajouté le jeu à sa liste.
