# Mission Climat — escape game de sciences (cycle 3, jeu n°26)

Sciences et technologie, programme 2026 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2), CM2, « La Terre, une planète active » : « Le climat local » ; progression de l'enseignant : année B, période 5 :
*La Terre, une planète active. Définir le climat local. Décrire quelques conséquences du changement climatique et citer des stratégies d'atténuation ou d'adaptation.*

**Jouer** : version immersive `../immersifs/climat/` (5 grades : Apprenti observateur ≈ CE2, Jeune climatologue ≈ CM1, Climatologue de terrain ≈ CM2, Chercheur du climat ≈ 6ᵉ, Responsable du rapport ≈ 5ᵉ).
Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; comme pour les jeux n°22 à n°25, la version classique (pages `index.html`, `prof.html`) n'est pas écrite : le tableau de bord enseignant est `../immersifs/climat/prof.html`.

## Points de vigilance

**Ton constructif, sans catastrophisme ni culpabilisation.** Des faits mesurés, datés et sourcés (Météo-France, GIEC, SDES, ministère de la Transition écologique, ADEME), les marges d'incertitude dites simplement, et des pistes d'action à la portée de la classe. **Météo, climat et changement climatique** sont toujours distingués. Les gestes individuels sont présentés avec les ordres de grandeur de l'ADEME, à côté des choix collectifs (école, commune, pays). Neutralité sur les débats politiques. Personnages inventés.

## Fil narratif

Le Centre Climat, un centre de recherche imaginaire près de Dijon, doit remettre ce soir aux élèves de l'école un rapport : comment est le climat chez nous, comment il change, et comment y répondre. Amina, climatologue et directrice du centre, nomme les élèves jeunes climatologues. Dans chaque salle, un membre de l'équipe leur confie une page du rapport et un mot-clé ; les cinq mots sont les cinq engagements du plan d'action de la classe :
> Notre plan d'action pour le climat : OBSERVER le temps qu'il fait, MESURER pour connaître le climat de chez nous, ÉCONOMISER l'énergie pour rejeter moins de gaz à effet de serre, PROTÉGER l'eau et le vivant, PLANTER des arbres pour l'ombre et la fraîcheur.

| Salle | Lieu | Personnage (inventé) | Mot |
|---|---|---|---|
| 1 | La station météo du Centre Climat, dans un pré au bord du bâtiment | Lucas, technicien de la station météo du Centre Climat | OBSERVER |
| 2 | La ferme de Margot, près de Dijon | Margot, agricultrice près de Dijon, partenaire du Centre Climat | MESURER |
| 3 | Le laboratoire de l'atmosphère du Centre Climat | Samir, physicien de l'atmosphère au Centre Climat | ÉCONOMISER |
| 4 | La salle des observations, où arrivent les relevés de terrain | Chloé, écologue du Centre Climat, spécialiste de l'eau et du vivant | PROTÉGER |
| 5 | La salle du plan d'action, où le rapport est assemblé | Léna, élève de CM2 de l'école, qui a mené un projet sur le climat | PLANTER |

## 🎯 Compétences du programme (vue d'ensemble)

| Salle | Compétence du programme |
|---|---|
| 1 | Définir le climat local comme l'ensemble des conditions météorologiques pendant plusieurs années dans une région (distinguer climat et météorologie) |
| 2 | Définir le climat local : exploiter des données moyennes de pluviométrie et de température sur plusieurs décennies (climatogramme, comparaison avec un autre lieu) |
| 3 | Relier, par des arguments scientifiques accessibles, météorologie et climat aux enjeux du changement climatique (effet de serre en première approche ; mécanismes expliqués au cycle 4) |
| 4 | Décrire quelques conséquences du changement climatique récent sur son environnement proche (fonte et recul des glaciers, décalage du cycle de vie de certaines espèces) |
| 5 | Citer des stratégies d'atténuation ou d'adaptation au changement climatique, en privilégiant les exemples locaux |

CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères en CM1 (mois le plus chaud et le plus froid, deux lieux comparés, gestes du quotidien) ; valeurs et dates exactes en CM2 (normales 1991-2020, trois lieux, gaz à effet de serre nommés, 1901-2018, 1988-2018, postes de l'empreinte carbone, trajectoire de référence TRACC). Code final (salle 5) : OMEPP (premières lettres des mots-clés), et 40 lettres au total en CM2.

## Salles et solutions (générées depuis `assets/data/enigmes.json`)

### Salle n°1, la station météo — Météo ou climat ? (mot : **OBSERVER**)

<details><summary><b>1-1 Le tableau des messages</b> (tri)</summary>

La météo décrit le temps qu'il fait à un moment donné (demain, ce matin, cet après-midi, l'hiver dernier). Le climat décrit des moyennes calculées sur au moins trente ans : juillet est en moyenne le mois le plus chaud à Dijon, il y pleut en moyenne tous les mois, et la température moyenne de l'année y est de 11,4 °C (normales 1991-2020). Un seul hiver doux ne dit rien du climat.

</details>

<details><summary><b>1-2 Les instruments de la station</b> (association)</summary>

Le thermomètre mesure la température (en degrés Celsius), le pluviomètre la quantité de pluie tombée (en millimètres) et l'anémomètre la vitesse du vent. En CM2 : la girouette indique la direction du vent et le baromètre mesure la pression de l'air. Ces mesures, faites chaque jour pendant des dizaines d'années, permettent de calculer le climat.

</details>

<details><summary><b>1-3 Le registre des normales</b> (code)</summary>

De 1991 à 2020, il y a 30 années (2020 − 1991 + 1 = 30, car on compte la première et la dernière année). En CM2 : les normales sont recalculées tous les dix ans, la prochaine période ira donc de 2001 à 2030. Trente ans, c'est la durée retenue pour décrire un climat.

</details>

<details><summary><b>1-4 Le badge de la station</b> (qcm, CM2)</summary>

Le climat local est l'ensemble des conditions météorologiques d'une région pendant de nombreuses années. Météo-France calcule les normales sur trente ans. Une semaine très froide ne prouve rien sur le climat : il faut comparer des moyennes sur plusieurs décennies. Les précipitations se mesurent avec un pluviomètre.

</details>


### Salle n°2, la ferme de Margot — Le climat de chez nous (mot : **MESURER**)

<details><summary><b>2-1 Le climatogramme de la ferme</b> (qcm)</summary>

À Dijon (normales 1991-2020), le mois le plus chaud est juillet (20,8 °C) et le plus froid janvier (2,7 °C) ; il pleut tous les mois. En CM2 : le mois le plus pluvieux est novembre (77,6 mm), le plus sec février (42,9 mm) ; l'écart entre juillet et janvier est de 20,8 − 2,7 = 18,1 °C ; il tombe 743,4 mm de précipitations par an.

</details>

<details><summary><b>2-2 Les cartes postales des cousines</b> (tri)</summary>

Dijon a l'hiver le plus froid (2,7 °C en janvier) et plus de pluie que Marignane (743 mm contre 532 mm) ; Marignane a l'été le plus chaud (25,2 °C en juillet) et un mois de juillet presque sec (10,8 mm). En CM2 : Brest reçoit le plus de pluie (1 230 mm), surtout en décembre (154,6 mm) ; Marignane le moins (532 mm) ; Dijon a le plus grand écart entre janvier et juillet (18,1 °C, contre 17,5 °C à Marignane et 9,9 °C à Brest).

</details>

<details><summary><b>2-3 Le pluviomètre de Margot</b> (code)</summary>

Il tombe en moyenne 743 − 532 = 211 mm de pluie de plus par an à Dijon qu'à Marignane. En CM2 : il en tombe 1 230 − 743 = 487 mm de plus à Brest qu'à Dijon. On compare des valeurs calculées sur la même période (1991-2020), sinon la comparaison n'aurait pas de sens.

</details>

<details><summary><b>2-4 Le carnet des comparaisons</b> (vraifaux, CM2)</summary>

À Brest, il pleut plus en hiver qu'en été (154,6 mm en décembre, 70,7 mm en juillet). À Marignane, l'été est la saison la plus sèche (10,8 mm en juillet). Les trois climats sont calculés sur la même période, 1991-2020. On ne compare pas deux climats avec une seule journée de météo. À Dijon, il pleut aussi en été (64,9 mm en juillet).

</details>


### Salle n°3, le laboratoire de l'atmosphère — L'effet de serre (mot : **ÉCONOMISER**)

<details><summary><b>3-1 Le schéma de l'effet de serre</b> (plan)</summary>

Repère 1 : le Soleil. Repère 2 : les gaz à effet de serre de l'atmosphère. Repère 3 : le sol et les océans, qui chauffent. Repère 4 : la chaleur renvoyée vers le sol par ces gaz. En CM2, repère 5 : la chaleur qui s'échappe vers l'espace. La Lune et le trou de la couche d'ozone ne jouent aucun rôle dans l'effet de serre.

</details>

<details><summary><b>3-2 Les affirmations du tableau</b> (vraifaux)</summary>

L'effet de serre est naturel et utile : sans lui, la Terre serait beaucoup plus froide (environ −18 °C en moyenne au lieu d'environ 14 °C). Brûler du pétrole rejette du dioxyde de carbone. En CM2 : le dioxyde de carbone, le méthane et la vapeur d'eau sont des gaz à effet de serre ; le trou de la couche d'ozone est un autre problème, qui ne cause pas l'effet de serre ; le GIEC conclut que les activités humaines ont réchauffé le climat.

</details>

<details><summary><b>3-3 La note de Samir</b> (trous)</summary>

Le Soleil chauffe la Terre ; des gaz de l'atmosphère retiennent une partie de la chaleur : c'est l'effet de serre ; en brûlant du pétrole, les humains rejettent du dioxyde de carbone. En CM2 : le dioxyde de carbone et le méthane retiennent une partie de la chaleur renvoyée par la Terre ; les activités humaines renforcent cet effet (combustion du charbon, du pétrole et du gaz, déforestation, élevage).

</details>

<details><summary><b>3-4 D'où viennent les gaz ?</b> (association, CM2)</summary>

Rouler en voiture à essence rejette du dioxyde de carbone (combustion du pétrole). L'élevage des vaches produit du méthane. Les engrais azotés produisent du protoxyde d'azote. L'eau des océans qui s'évapore donne de la vapeur d'eau, un gaz à effet de serre naturel.

</details>


### Salle n°4, la salle des observations — Quelques conséquences (mot : **PROTÉGER**)

<details><summary><b>4-1 La fiche qui se trompe</b> (intrus)</summary>

Il fait plus chaud en France qu'au début du XXe siècle, les glaciers fondent et le niveau de la mer monte. L'intrus dit que les glaciers des Alpes grossissent : c'est faux, ils perdent de la glace. En CM2 : le record de Dijon (39,5 °C) date du 24 juillet 2019, les vendanges de Beaune ont lieu plus tôt, la mer a monté d'environ 20 cm entre 1901 et 2018 ; l'intrus confond météo et climat : un hiver avec de la neige ne prouve pas que le climat ne se réchauffe pas.

</details>

<details><summary><b>4-2 La chaîne des conséquences</b> (ordre)</summary>

Il fait plus chaud, la glace des glaciers fond, l'eau de fonte rejoint les rivières puis la mer, le niveau de la mer monte. En CM2 : on brûle du charbon, du pétrole et du gaz ; il y a plus de dioxyde de carbone dans l'air ; l'effet de serre est renforcé et la Terre se réchauffe ; la glace fond et l'eau de mer se dilate en se réchauffant ; le niveau moyen des mers monte (environ 20 cm entre 1901 et 2018).

</details>

<details><summary><b>4-3 Le registre des vendanges</b> (code)</summary>

Depuis 1988, les vendanges de Beaune commencent en moyenne vers le 28 − 13 = 15 septembre. En CM2 : la période de réchauffement rapide va de 1988 à 2018, soit 2018 − 1988 + 1 = 31 années de vendanges. Le raisin mûrit plus tôt quand il fait plus chaud : c'est une conséquence du changement climatique sur le vivant, tout près de chez nous.

</details>

<details><summary><b>4-4 L'eau ou le vivant ?</b> (tri, CM2)</summary>

Sur l'eau et la glace : les glaciers fondent et reculent, le niveau des mers monte, les sécheresses deviennent plus sévères. Sur le vivant : les vendanges ont lieu plus tôt, certaines plantes fleurissent plus tôt, certains oiseaux migrent à d'autres dates.

</details>


### Salle n°5, la salle du plan d'action — Atténuer ou s'adapter (mot : **PLANTER**)

<details><summary><b>5-1 Atténuer ou s'adapter ?</b> (tri)</summary>

Venir à pied ou à vélo et éteindre la lumière réduisent les émissions : c'est atténuer. Planter des arbres pour faire de l'ombre et récupérer l'eau de pluie aident à vivre avec la chaleur et les sécheresses : c'est s'adapter. En CM2 : manger de saison et réparer un objet, c'est atténuer ; choisir des cultures plus résistantes à la sécheresse, c'est s'adapter. Un arbre peut faire les deux : il fait de l'ombre et il absorbe du dioxyde de carbone en grandissant.

</details>

<details><summary><b>5-2 Les gestes de la classe</b> (association)</summary>

Transports : venir à l'école à pied ou à vélo. Alimentation : ne pas gaspiller, finir son assiette. Logement : baisser un peu le chauffage. En CM2 : objets et équipements : réparer au lieu de racheter. Selon l'ADEME, les transports, l'alimentation et le logement pèsent le plus dans l'empreinte carbone d'un Français (environ 8,2 tonnes de CO2e par an en moyenne).

</details>

<details><summary><b>5-3 Le code du plan d'action</b> (code)</summary>

Les cinq mots-clés sont OBSERVER, MESURER, ÉCONOMISER, PROTÉGER et PLANTER. Premières lettres : OMEPP. En CM2 : 8 + 7 + 10 + 8 + 7 = 40 lettres. Ce sont les cinq engagements du plan d'action de la classe.

</details>

<details><summary><b>5-4 Le dernier contrôle du rapport</b> (qcm, CM2)</summary>

Atténuer, c'est réduire les émissions de gaz à effet de serre. Selon l'ADEME, les transports, l'alimentation et le logement pèsent le plus dans l'empreinte carbone. La France prépare son adaptation à un réchauffement de référence de 4 °C en 2100 en métropole (TRACC). Végétaliser une cour d'école fait de l'ombre et la rafraîchit pendant les fortes chaleurs.

</details>


## Sources

Chaque valeur est vérifiée en ligne, avec la date de vérification et le lien, dans `A-VERIFIER.md`.

- Programme de sciences et technologie du cycle 3 (arrêté du 5 juin 2026, BO n° 24 du 11 juin 2026, annexe 2), CM2, « La Terre, une planète active » : « Le climat local »
- progression de l'enseignant : année B, période 5
- Météo-France, fiches climatologiques « Statistiques 1991-2020 » de Dijon-Longvic, Marignane et Brest-Guipavas (éditées le 06/06/2025)
- Météo-France, « De nouvelles normales pour qualifier le climat en France »
- GIEC, sixième rapport d'évaluation (AR6), groupe de travail I, Résumé à l'intention des décideurs et Résumé pour tous (2021)
- Ministère de la Transition écologique, « Changement climatique : causes, effets et enjeux » (mise à jour du 31/10/2025) et « Impacts du changement climatique : montagne et glaciers » (mise à jour du 08/07/2026)
- SDES, « Chiffres clés du climat : France, Europe et Monde », édition 2026, chapitre « Observations du changement climatique »
- T. Labbé et al., « The longest homogeneous series of grape harvest dates, Beaune 1354–2018 », Climate of the Past, 2019 (résultats repris par l'AFP, août 2019)
- ADEME, « Calculer son empreinte carbone » (agirpourlatransition.ademe.fr) : empreinte moyenne d'environ 8,2 t CO2e par Français et par an
- transports, alimentation et logement en tête
- Ministère de la Transition écologique, trajectoire de réchauffement de référence pour l'adaptation au changement climatique (TRACC, décret n° 2026-23 du 23 janvier 2026, JO du 25 janvier 2026) et PNACC-3. Détail et dates de vérification : README.md et A-VERIFIER.md.

## Fichiers

- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` (lancer `python <script> ../../assets/data` depuis `tests/donnees/`) ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; climatogrammes (données Météo-France), schéma de l'effet de serre, échelle de temps, chaîne des conséquences et schéma « atténuer / s'adapter » en SVG dans `tests/donnees/schemas.py`.
- `assets/data/lecons-a4.json` : leçons imprimables, générées par `python outils-lecons/construire.py climat` depuis `outils-lecons/jeux/climat.py` ; page `lecons-imprimables.html`.
- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py climat --theme climat/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py climat` et `finir-jeu.py climat`.
- Prompts des médias : `python climat/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py climat`. Aucun média n'est produit sans l'accord de l'enseignant.
- Grades : `vingt-mille-lieues/outils/immersif/grades/climat_s1..s5.py` et `climat_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/climat.json`.
- Documents : ce README et `GUIDE-PEDAGOGIQUE.md` sont générés par `python tests/donnees/gen_docs.py` (depuis `climat/`).
