# Couverture du programme 2026 par les escape games (CM1/CM2)

Rédigé le 24/12/2026. Ce document compare les programmes officiels du cycle 3 (partie CM1/CM2) et la progression de l'enseignant aux 26 jeux de `prompts-opus/00-ORDRE-DE-PRODUCTION.md` et aux 4 jeux hors liste (`declaration/`, `constitution/`, `mission-geo/`, `tour-du-monde/`).

## Sources (lues en ligne le 24/12/2026)

| Programme | Texte officiel | Lien |
|---|---|---|
| Histoire-géographie, cycle 3 | Arrêté du 22 avril 2026, JO du 8 mai 2026, BO n° 22 du 28 mai 2026 (NOR MENE2608631A). En CM1 à la rentrée 2026, en CM2 à la rentrée 2027 (article 3). | Page du BO : https://www.education.gouv.fr/bo/2026/Hebdo22/MENE2608631A — Annexe 4 (PDF) : https://www.education.gouv.fr/sites/default/files/document/annexe-4-programme-d-histoire-geographie-cycle-3-524652.pdf |
| Sciences et technologie, cycle 3 | Arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026 (NOR MENE2611650A). | Page du BO : https://www.education.gouv.fr/bo/2026/Hebdo24/MENE2611650A (protégée contre les robots le 24/12/2026) — Annexe 2 (PDF, lue intégralement) : https://www.education.gouv.fr/sites/default/files/document/annexe-2-programme-de-sciences-et-technologie-du-cycle-3-519023.pdf |
| Enseignement moral et civique (EMC) | Arrêté du 29 mai 2024, JO du 12 juin 2024, BO n° 24 du 13 juin 2024 (NOR MENE2413934A). En vigueur au CM1 depuis 2024-2025, au CM2 depuis 2025-2026 : c'est le programme applicable en 2026-2027. | Page du BO : https://www.education.gouv.fr/bo/2024/Hebdo24/MENE2413934A — Livret d'accompagnement EMC CM2 (Eduscol, 2026) : https://eduscol.education.gouv.fr/sites/default/files/document/2026livretaccompagnementemccm2-127538.pdf |
| Progression de l'enseignant | `programmation histoire-géo sciences 2026.pdf` (racine du dépôt) : histoire, géographie, sciences, Années A et B, périodes 1 à 5. Pas de ligne EMC. | Fichier local |

Méthode : pour chaque notion des programmes (colonne « Attendus » du BO pour l'histoire-géographie, « Objectifs d'apprentissage » pour les sciences, « Contenus d'enseignement » pour l'EMC), recherche dans les prompts (`prompts-opus/01` à `26`) puis dans les données des jeux (`immersifs/<jeu>/`, `<jeu>/assets/data/`) par mots-clés.

Légende : **Couvert** = une salle au moins est consacrée à la notion ; **Partiel** = la notion est effleurée (une énigme, un mot) ; **Non couvert** = rien dans les jeux. La colonne « Proposition » renvoie aux prompts créés le 24/12/2026 (n°27 à 35).

## Bilan en une phrase par matière

- **Géographie** : la ligne « Année B » de la progression est couverte par `mission-geo/` ; la ligne « Année A » ne l'est presque pas (se déplacer, Internet, l'Union européenne en géographie). Priorité 1 : jeux n°27, 28, 29.
- **EMC** : seul `constitution/` relève de l'EMC (institutions, principes de la République). Les programmes CM1 « Faire société » et CM2 « Vivre en République » sont presque entièrement non couverts. Priorité 2 : jeux n°30, 31, 32.
- **Histoire** : bien couverte, sauf deux thèmes du CM2 nouveaux en 2026 : « vers une France républicaine (1848-1914) » et « la France depuis 1945 ». Jeux n°33 et 34.
- **Sciences** : bien couvertes, sauf la démarche de conception d'un objet technique (CM2). Jeu n°35. La puberté (CM1, CM2) reste volontairement hors escape game.

## 1. Géographie (BO n° 22 du 28 mai 2026)

| Niveau BO | Thème du BO | Notion (attendu) | Progression de l'enseignant | Jeu existant | Statut | Proposition |
|---|---|---|---|---|---|---|
| CM1 | 1. Se nourrir | Pratiques alimentaires : pays riche / pays en développement ; 2 + 2 pays repères | B, P3 | `mission-geo` séance 9 | Couvert | — |
| CM1 | 1. Se nourrir | Produits agricoles / produits transformés ; chaîne de production d'un aliment | B, P3-P4 | `mission-geo` séances 10, 11, 12 | Couvert | — |
| CM1 | 2. Inégalités dans le monde | Manifestations des inégalités de niveau de vie (accès à l'eau, à la santé ou à l'éducation) ; aires régionales sur un planisphère | B, P2 | `mission-geo` séance 8 | Couvert | — |
| CM1 | 3. Se déplacer | Modalités de déplacement des élèves (dont la marche) à différentes échelles de temps ; distance en km et distance en temps | A, P1 | — | **Non couvert** | n°27 `se-deplacer` |
| CM1 | 3. Se déplacer | Principaux modes de transport et infrastructures (avion/aéroport, bateau/port, train/gare, voiture/route, métro/station, vélo/voie cyclable) | A, P1-P2 | `tour-du-monde` escale 4 (transports du XIXe s.) | Partiel | n°27 |
| — | (progression seulement) | Les migrations : pourquoi ? comment ? | A, P2 | — | **Non couvert** (hors BO 2026, retenu car présent dans la progression) | n°27, salle 5 |
| CM1 | 4. Communiquer avec Internet | Usages d'Internet ; fonctionnement (câbles continentaux et sous-marins, satellites) | A, P3 | — (`vingt-mille-lieues` cite un câble sous-marin, sans notion) | **Non couvert** | n°28 `internet` |
| CM1 | 4. Communiquer avec Internet | Inégal accès à Internet : monde (taux d'accès par pays), France (déploiement de la 5G) | A, P4 | — | **Non couvert** | n°28 |
| — | (progression) | Comment bien s'informer sur Internet | A, P3 | — | **Non couvert** (relève aussi de l'EMC/EMI) | n°28, salle 5 ; n°31 |
| CM2 | 1. Organisation du territoire | Découpage administratif (commune, département, région) ; 18 Régions et leur capitale ; département de l'élève | B, P1 | `mission-geo` séances 1-2 | Couvert | — |
| CM2 | 1. Organisation du territoire | Caractéristiques d'au moins deux Régions dont celle de l'école | B, P1 | `mission-geo` séances 2 à 7 | Couvert | — |
| CM2 | 1. Organisation du territoire | Cinq principales agglomérations ; principaux axes autoroutiers et ferroviaires (TGV) | A, P2 (« localisation des centres urbains et des axes de transports ») | `mission-geo` (mentions de gares TGV et d'autoroutes) | Partiel | n°27, salle 4 |
| CM2 | 2. Usages de l'eau douce | Eau ressource limitée ; usages ; conflits d'usages ; nappe phréatique | B, P5 | `mission-geo` séances 14-16 ; `climat` (prévu) | Couvert | — |
| CM2 | 2. Usages de l'eau douce | Repères : grands fleuves (dont Maroni), massifs, deux grands lacs | B, P4 | `mission-geo` séance 13 | Couvert (vérifier Maroni et lacs) | — |
| CM2 | 3. L'Union européenne | Différence entre Europe (continent) et Union européenne (construction politique) | A, P5 | `europe` (histoire de la construction) | Partiel | n°29 `union-europeenne` |
| CM2 | 3. L'Union européenne | Localiser et nommer dix pays membres dont les six fondateurs | A, P5 | `europe` salle 2 (six fondateurs) | Partiel | n°29 |
| CM2 | 3. L'Union européenne | Un aménagement réalisé avec le soutien de l'UE dans la région de l'école | — | — | **Non couvert** | n°29 |
| Cycle 3 | Transversal | Repères sur le planisphère, échelle, fuseaux | — | `tour-du-monde` | Couvert | — |

## 2. Enseignement moral et civique (BO n° 24 du 13 juin 2024)

| Niveau | Rubrique du BO | Notion (contenus d'enseignement) | Jeu existant | Statut | Proposition |
|---|---|---|---|---|---|
| CM1 | Civisme et citoyenneté | Civisme : agir pour le bien public, dans la classe, l'école, en ligne, pour l'environnement | — | **Non couvert** | n°30 `faire-societe` |
| CM1 | Civisme et citoyenneté | Sobriété numérique, civisme numérique, droit à la déconnexion | — | **Non couvert** | n°30 ; n°28 (salle 5) |
| CM1 | Civisme et citoyenneté | Incivilités, règles de civilité | — | **Non couvert** | n°30 |
| CM1 | Civisme et citoyenneté | Démocratie, suffrage direct ; DDHC art. 3, 6 et 16 ; conseils d'élèves | `constitution` (institutions, séparation des pouvoirs) ; `declaration` (DDHC) | Partiel | n°30 |
| CM1 | L'égalité dans la dignité | Égalité en droit, dignité, discriminations, tolérance ; cyberviolences | — | **Non couvert** | n°30 |
| CM1 | Comment faire société | Fraternité (valeur et principe de la République), empathie, débat réglé | `constitution` (devise) | Partiel | n°30 |
| CM2 | Citoyenneté et nationalité | Acquisition de la nationalité ; droits civils et politiques ; CIDE art. 7 ; conseil municipal (des jeunes) | — | **Non couvert** | n°31 `citoyennete` |
| CM2 | Citoyenneté et nationalité | Devoirs du citoyen : respecter les lois, payer l'impôt (DDHC art. 13), voter ; éco-citoyenneté | — | **Non couvert** | n°31 |
| CM2 | Citoyenneté et nationalité | Symboles (drapeau, hymne, devise, Marianne, 14 juillet, Fête de la Fédération) ; drapeau et hymne européens ; la France membre de l'UE | `napoleon-republique` salle 5 ; `constitution` ; `europe` salle 5 | Couvert | — |
| CM2 | Libertés et droits fondamentaux | DDHC (1789), DUDH (1948), Charte des droits fondamentaux de l'UE (2000) ; libertés d'expression, d'opinion, d'association et leurs limites (art. 4) ; loi du 29 juillet 1881 | `declaration` (DDHC) ; `constitution` (partiel) | Partiel | n°31 |
| CM2 | Libertés et droits fondamentaux | Droits « de troisième génération », Charte de l'environnement | `constitution` (mention) | Partiel | n°31 |
| CM2 | Libertés et droits fondamentaux | [EMI] Liberté de la presse, information fiable, désinformation, réseaux sociaux | — | **Non couvert** | n°31 ; n°28 |
| CM2 | Respecter les droits de tous | Préjugés, stéréotypes ; racisme, antisémitisme, sexisme, xénophobie, homophobie, harcèlement ; rôle du témoin ; sanction par la loi | — | **Non couvert** | n°32 `droits-laicite` |
| CM2 | À l'école laïque | Laïcité : Charte de la laïcité, loi de 1905, lois scolaires 1881-1882, loi du 15 mars 2004, 9 décembre | `constitution` (laïcité, principe) | Partiel | n°32 |

## 3. Histoire (BO n° 22 du 28 mai 2026)

| Niveau BO | Thème | Notion (attendu / repère) | Progression | Jeu existant | Statut | Proposition |
|---|---|---|---|---|---|---|
| CM1 | 1. Vie quotidienne au Moyen Âge | Fonctions du château fort ; seigneurie ; vie des paysans | B, P1 | `chateau-fort` | Couvert | — |
| CM1 | 1. Vie quotidienne au Moyen Âge | (ou) Activités des villes : marché, foire, artisanat | — | — | Non couvert (attendu alternatif « ou » : non obligatoire) | — |
| CM1 | 1. Vie quotidienne au Moyen Âge | Rôle social de l'Église ; roman / gothique ; abbaye de Cluny, cathédrale | A, P1 | `moyen-age-abbaye` | Couvert (Clovis et Charlemagne ne figurent plus au BO 2026) | — |
| CM1 | 2. La monarchie | François Ier et Léonard de Vinci (1516-1519) | B, P2 | `renaissance` | Couvert | — |
| CM1 | 2. La monarchie | Henri IV, guerres de religion, édit de Nantes (1598) ; Versailles et pouvoir absolu | A, P2 | `versailles` | Couvert | — |
| CM1 | 2. La monarchie | Rôle des femmes à la Cour ; société d'ordres (trois ordres) | — | `versailles` (peu) | Partiel | (enrichir `versailles`) |
| CM1 | 3. Explorations et conquêtes | Inventions de navigation, empires coloniaux, Colomb 1492, Magellan | B, P3 | `grandes-explorations` | Couvert | — |
| CM1 | 3. Explorations et conquêtes | Traite, plantations, Code noir 1685, denrées coloniales | A, P3 | `traite-colonies` | Couvert | — |
| CM1 | 4. 1789 | Contexte, Lumières, États généraux, Bastille, 4 août, DDHC, marche des femmes | A, P4 | `declaration` | Couvert | — |
| CM2 | 1. De la République à l'Empire | Napoléon, sacre 1804, réformes (Code civil, lycées, préfets) | B, P4 | `napoleon-republique` | Couvert | — |
| CM2 | 1. De la République à l'Empire | Chute du roi et naissance de la République (septembre 1792) ; La Marseillaise (avril 1792) ; pétition de Pauline Léon (mars 1792) ; abolition 1794, rétablissement 1802 | — | `napoleon-republique` (commence en 1793) ; `traite-colonies` salle 5 (1794, 1802) | Partiel | n°33, salle 1 |
| CM2 | 2. Vers une France républicaine | 1848 : suffrage universel masculin et abolition définitive de l'esclavage | — (progression : « lois protectrices des droits et des libertés », B, P4) | `traite-colonies` (1848, Schœlcher) | Partiel | n°33 `france-republicaine` |
| CM2 | 2. Vers une France républicaine | Lois Ferry 1881-1882 ; liberté de la presse ; laïcité, 9 décembre 1905 | B, P4 | `napoleon-republique` et `europe` (mentions) | Partiel | n°33 |
| CM2 | 2. Vers une France républicaine | Symboles de la République | B, P4 | `napoleon-republique` salle 5 | Couvert | — |
| CM2 | 2. Vers une France républicaine | Empire colonial français au début du XXe siècle sur un planisphère | — | `grande-guerre` (soldats des colonies, mention) | **Non couvert** | n°33, salle 5 |
| CM2 | 3. L'âge industriel | Énergies, mine, usine, ville industrielle, Stephenson, Pasteur, droit de grève et syndicats | B, P5 | `age-industriel` | Couvert (vérifier Pasteur et syndicats) | — |
| CM2 | 4. Première Guerre mondiale | Front, poilus, mobilisation, bilan, 11 novembre 1918 | A, P5 | `grande-guerre` | Couvert | — |
| CM2 | 5. Seconde Guerre mondiale | Défaite, Occupation, Vichy, Résistance, Justes, Libération | A, P5 | `seconde-guerre` | Couvert | — |
| CM2 | 6. La France depuis 1945 | République démocratique et sociale (1944 vote des femmes, Sécurité sociale, 1965 droits des femmes) | — | `constitution` (1958) | **Non couvert** (hors 1958) | n°34 `depuis-1945` |
| CM2 | 6. La France depuis 1945 | Société transformée (transports, modes de vie, consommation, loisirs) | — | — | **Non couvert** | n°34 |
| CM2 | 6. La France depuis 1945 | Fondation de la Ve République (1958) | — | `constitution` | Couvert | — |
| CM2 | 6. La France depuis 1945 | La France actrice de la construction européenne (1957, euro) | A, P5 | `europe` | Couvert | — |

## 4. Sciences et technologie (BO n° 24 du 11 juin 2026)

| Niveau BO | Partie | Notion (objectif d'apprentissage) | Progression | Jeu existant | Statut | Proposition |
|---|---|---|---|---|---|---|
| CM1 | Matière | Comparer, mesurer des masses ; mélanges homogènes / hétérogènes ; tamisage, décantation, filtration ; dissolution, saturation | B, P1 | `melanges` | Couvert (vérifier la saturation) | — |
| CM1 | Mouvements | Mesurer une distance et une durée | B, P2 | `mouvement` | Couvert | — |
| CM1 | Signaux | Lumière : transparent / translucide / opaque ; ombres ; phases de la Lune | A, P2 | `lumiere` | Couvert | — |
| CM2 | Matière | Conversions de masses ; volume d'un liquide, d'un solide par déplacement ; conservation de la masse, volume non additif à la dissolution ; évaporation | B, P1-P2 | `melanges`, `etats-matiere` | Partiel (volume par déplacement, non-additivité) | (enrichir `etats-matiere`) |
| CM2 | Matière | États physiques, changements d'état, l'eau dans la nature | B, P2 | `etats-matiere` | Couvert | — |
| CM2 | Mouvements | Rectiligne / circulaire selon l'observateur ; Terre autour du Soleil, système solaire ; conversions | B, P2 | `mouvement` | Couvert | — |
| CM2 | Signaux | Circuit électrique, sécurité, conducteurs / isolants | A, P3 | `electricite` | Couvert | — |
| CM1 | Vivant | Espèce (interfécondité) ; classification en groupes emboîtés ; clé de détermination | A, P4 | `vivant-ecosystemes` salle 2 | Couvert | — |
| CM1 | Vivant | Développement des animaux ; fécondation interne / externe ; ovipare / vivipare | B, P3 | `naissances-animaux` | Couvert | — |
| CM1 | Écosystèmes | Écosystème, réseaux alimentaires, besoins des végétaux, action humaine | A, P4 | `vivant-ecosystemes` | Couvert | — |
| CM1 | Terre active | Mesures météorologiques avec capteurs ; variations de son espace de vie | A, P1 | `station-meteo` | Couvert | — |
| CM2 | Vivant | Temps géologiques / temps humain ; biodiversité passée par les fossiles | A, P4 | `vivant-ecosystemes` salle 3 | Partiel | (enrichir ou futur jeu) |
| CM2 | Écosystèmes | Projet EDD : agir individuellement et collectivement | A, P5 | `climat` (prévu n°26), `vivant-ecosystemes` | Partiel (en attente du n°26) | — |
| CM2 | Terre active | Manifestations de l'activité interne ou externe ; risque naturel, prévention et protection | A, P5 | `terre-active` | Couvert | — |
| CM2 | Terre active | Climat local ; conséquences du changement climatique ; atténuation / adaptation | B, P5 | `climat` (prompt n°26, non produit) | Non couvert tant que le n°26 n'est pas fait | n°26 |
| CM1 | Corps humain | Le cerveau : fonctions, perception, attention, mémoire | B, P5 | `cerveau` | Couvert | — |
| CM1, CM2 | Corps humain | Puberté et reproduction humaine (organes, menstruations) | — | `reproduction` l'exclut volontairement | **Non couvert, volontairement** : relève de l'EVAR, séquence menée par l'enseignant, pas un escape game | — |
| CM2 | Corps humain | Alimentation : besoins, digestion, circulation, effort | A, P2 | `alimentation` | Couvert | — |
| CM1 | Objets techniques | Évolution d'un objet selon les contextes ; comparer des réponses à un besoin | A, P1 | `objets-techniques` salles 1 et 5 | Partiel | n°35, salle 1 |
| CM1 | Objets techniques | Fonctions, constituants, matériaux, croquis, sous-ensembles | A, P1 | `objets-techniques` | Couvert | — |
| CM1, CM2 | Objets techniques | Programmation : traduire, utiliser, comprendre, modifier, tester un programme | B, P4 | `programmation-robot` | Couvert | — |
| CM2 | Objets techniques | Démarche de conception : croquis de solutions, contrainte / choix de matériau, organiser et fabriquer une maquette, analyse critique (développement durable) | — | — | **Non couvert** | n°35 `conception-objet` |

## 5. Jeux à créer (prompts écrits le 24/12/2026)

| N° | Jeu proposé | Matière | Année / période (progression) | Notions non couvertes traitées | Prompt |
|---|---|---|---|---|---|
| 27 | Le Grand Rallye des transports | Géographie | A, P1-P2 | Se déplacer (CM1), agglomérations et axes (CM2), migrations | `prompts-opus/27-se-deplacer.md` |
| 28 | Le Câble perdu | Géographie (+ EMI) | A, P3-P4 | Communiquer avec Internet (CM1), bien s'informer | `prompts-opus/28-internet.md` |
| 29 | Le Passeport européen | Géographie | A, P5 | L'Union européenne (CM2) | `prompts-opus/29-union-europeenne.md` |
| 30 | Le Conseil des enfants | EMC (CM1) | A, P1 | Faire société | `prompts-opus/30-faire-societe.md` |
| 31 | La Mairie des jeunes citoyens | EMC (CM2) | B, P4 | Citoyenneté et nationalité ; libertés et droits fondamentaux ; information | `prompts-opus/31-citoyennete.md` |
| 32 | L'École de tous | EMC (CM2) | B, P2 | Respecter les droits de tous ; à l'école laïque | `prompts-opus/32-droits-laicite.md` |
| 33 | Le Registre de la République | Histoire (CM2) | B, P4 | Vers une France républicaine (1792, 1848-1914), empire colonial | `prompts-opus/33-france-republicaine.md` |
| 34 | La Capsule temporelle | Histoire (CM2) | A, P5 | La France depuis 1945 | `prompts-opus/34-depuis-1945.md` |
| 35 | Le Bureau d'études | Sciences (CM2) | B, P4 | Démarche de conception et de réalisation d'un objet technique | `prompts-opus/35-conception-objet.md` |

Points restés partiels sans nouveau jeu (à traiter en enrichissant un jeu existant) : femmes à la Cour et société d'ordres (`versailles`), volume par déplacement et non-additivité (`etats-matiere`), temps géologiques et fossiles (`vivant-ecosystemes`), villes du Moyen Âge (attendu facultatif).

## Points à vérifier avant production

- Le BO d'histoire indique « 2000 : l'euro remplace le franc ». L'euro est la monnaie officielle depuis le 1er janvier 1999 et les pièces et billets circulent depuis le 1er janvier 2002 (Banque de France, BCE). Signaler l'écart dans le n°34 sans contredire le programme devant les élèves : écrire « 1999-2002 ».
- Les données chiffrées (câbles sous-marins, taux d'accès à Internet, couverture 5G, agglomérations, nombre de membres de l'UE) changent : les dater et les sourcer au moment de la production (TeleGeography, UIT, ARCEP, Insee, europa.eu).
- La page du BO n° 24 du 11 juin 2026 était derrière une vérification anti-robot le 24/12/2026 : l'annexe PDF a été lue directement ; le numéro NOR et la date sont ceux déjà vérifiés dans les A-VERIFIER des jeux (`commun`, octobre 2026).
