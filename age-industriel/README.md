# L'Exposition universelle — escape game d'histoire (cycle 3, jeu n°21)

Histoire, programme 2026 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026 ; niveau exact à confirmer, cf. `A-VERIFIER.md`) ; progression de l'enseignant : thème 5, année B, période 5 :
*L'âge industriel en France. Énergies et machines, travail à la mine, à l'usine, à l'atelier, grands magasins. La ville industrielle : la révolution industrielle et le progrès technique.*
Ancrage local : Le Creusot et Montceau-les-Mines (Saône-et-Loire), Saint-Loup-de-Varennes (Nicéphore Niépce).

**Jouer** : version immersive `../immersifs/age-industriel/` (5 grades : Petit crieur de journaux ≈ CE2, Apprenti reporter ≈ CM1, Reporter ≈ CM2, Grand reporter ≈ 6ᵉ, Rédacteur en chef ≈ 5ᵉ).
Ce dossier contient les **données sources** (format des jeux classiques) d'où la variante immersive est générée ; la version classique (pages `index.html`, `prof.html`) n'est pas écrite.

## Points de vigilance

**Ni tout progrès, ni toute misère.** Le jeu montre les deux faces de l'âge industriel : machines, train, électricité, produits moins chers, mais aussi journées épuisantes, salaires faibles, travail des enfants, dangers de la mine, quartiers ouvriers serrés et fumée des usines (salle 5 : tri « ce que le progrès apporte / son revers »). Le travail des enfants est un fait historique, traité sans complaisance et sans scène dramatique. Personnages inventés ; les personnes réelles (Schneider, Bourdon, Boucicaut, Eiffel, Niépce) ne parlent jamais.

## Fil narratif

Paris, 1900, pendant l'Exposition universelle. Augustin Delorme, inspecteur du travail, doit remplir le pavillon du Travail, mais ses vitrines sont vides et son coffret est fermé. Il envoie les élèves, apprentis reporters, recueillir cinq témoignages de l'âge industriel ; chaque témoin leur donne un mot :
> La VAPEUR et le CHARBON font tourner les machines ; l'USINE produit en grand et le grand MAGASIN vend à tous ; le PROGRÈS change la ville et la vie, mais pas de la même façon pour tout le monde.

| Salle | Lieu | Personnage (inventé) | Mot |
|---|---|---|---|
| 1 | La grande halle des forges du Creusot, en Saône-et-Loire, en 1900 | Émile, ingénieur aux forges du Creusot | VAPEUR |
| 2 | Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900 | Joseph, mineur à Montceau-les-Mines, père de Louis, un galibot de 13 ans | CHARBON |
| 3 | La salle des machines d'une filature de laine, en 1900 | Marie, ouvrière dans une filature de laine | USINE |
| 4 | Le grand hall d'un grand magasin parisien, en 1900 | Céleste, vendeuse dans un grand magasin de Paris | MAGASIN |
| 5 | Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900 | Augustin, inspecteur du travail, organisateur du pavillon du Travail | PROGRÈS |

## 🎯 Compétences du programme (vue d'ensemble)

| Salle | Compétence du programme |
|---|---|
| 1 | L'âge industriel en France : énergies et machines (le charbon, la machine à vapeur, la locomotive, puis l'électricité) ; la révolution industrielle et le progrès technique (Le Creusot) |
| 2 | L'âge industriel en France : le travail à la mine (mineurs, enfants, dangers, cités minières ; bassin de Blanzy et Montceau-les-Mines) |
| 3 | L'âge industriel en France : le travail à l'usine et à l'atelier (ouvriers, machines, horaires, salaires, division du travail ; lois de 1841, 1874 et 1892 sur le travail des enfants) |
| 4 | L'âge industriel en France : les grands magasins ; la ville industrielle (exode rural, quartiers ouvriers et bourgeois, gares, transports, Paris d'Haussmann) |
| 5 | L'âge industriel en France : la révolution industrielle et le progrès technique (chemin de fer, télégraphe, photographie, électricité, Exposition universelle de 1889 et tour Eiffel, métro de 1900) ; un bilan nuancé |

CM1 : 3 énigmes par salle (15) ; CM2 : 4 énigmes par salle (20). Repères en CM1 (ordre des inventions, grandes lois, lieux) ; dates exactes en CM2 (1769, 1827, 1836, 1837, 1839, 1840, 1852, 1853-1870, 1865, 1879 ; lois du 22 mars 1841, du 19 mai 1874, du 28 mars 1882 et du 2 novembre 1892 ; 31 mars 1889 ; 19 juillet 1900). Code final CM2 : 1889, 300, 1900.

## Solutions (générées depuis `assets/data/enigmes.json`)

### Salle n°1, Le Creusot — Énergies et machines (mot : **VAPEUR**)

<details><summary><b>1-1 La frise de l'ingénieur</b> (ordre)</summary>

Avant l'industrie, on utilise les moulins à eau et à vent ; puis vient la machine à vapeur, qui fait rouler les locomotives ; l'électricité arrive à la fin du XIXe siècle. En CM2 : James Watt fait breveter sa machine à vapeur améliorée en 1769 ; la première ligne de chemin de fer française date de 1827 ; les frères Schneider rachètent les forges du Creusot en 1836 ; François Bourdon y met au point le marteau-pilon en 1840 ; Edison met au point sa lampe à incandescence en 1879.

</details>

<details><summary><b>1-2 Chaque machine son énergie</b> (association)</summary>

Le moulin à vent utilise la force du vent ; le moulin à eau celle d'une rivière ; la locomotive avance grâce à la vapeur produite en brûlant du charbon ; la lampe d'Edison éclaire grâce à l'électricité. En CM2 : la dynamo produit de l'électricité ; le marteau-pilon forge d'énormes pièces de métal grâce à la vapeur ; la machine à vapeur brûle du charbon pour chauffer de l'eau ; la première automobile roule grâce au pétrole.

</details>

<details><summary><b>1-3 La notice de la machine</b> (trous)</summary>

La machine à vapeur brûle du charbon pour chauffer de l'eau ; la vapeur pousse un piston qui fait tourner une roue. En CM2 : James Watt fait breveter une machine améliorée en 1769 ; la machine à vapeur fait tourner les machines des usines, pompe l'eau des mines et fait avancer les locomotives ; ce grand changement s'appelle la révolution industrielle et commence au Royaume-Uni.

</details>

<details><summary><b>1-4 L'examen de l'apprenti ingénieur</b> (qcm, CM2)</summary>

Le charbon est la principale source d'énergie du XIXe siècle. Les frères Schneider rachètent les forges du Creusot en 1836 ; l'usine fabrique des locomotives, des rails et des machines. François Bourdon y met au point le marteau-pilon en 1840. À la fin du siècle, l'électricité est produite par des dynamos.

</details>


### Salle n°2, Montceau-les-Mines — Le travail à la mine (mot : **CHARBON**)

<details><summary><b>2-1 La coupe de la mine</b> (plan)</summary>

Le repère 1 est le chevalement, au-dessus du puits : il porte les roues des câbles ; le repère 2 est le puits et sa cage, qui descend les mineurs ; le repère 3 est la galerie, où roulent les berlines. En CM2 : le repère 4 est la taille, où le mineur abat le charbon au pic ; le repère 5 est l'écurie des chevaux, au fond. Le haut fourneau et la filature ne sont pas dans une mine.

</details>

<details><summary><b>2-2 Les questions de Louis</b> (vraifaux)</summary>

Le charbon se trouve sous la terre : on l'atteint par un puits. Des chevaux tirent les berlines au fond. Le grisou est un gaz invisible qui peut exploser. En CM2 : les plus jeunes mineurs s'appellent les galibots ; la loi du 19 mai 1874 interdit le fond aux filles et aux femmes, et aux garçons de moins de 12 ans ; la lampe de sûreté protège la flamme par une toile métallique ; les poussières abîment les poumons.

</details>

<details><summary><b>2-3 Le voyage du charbon</b> (ordre)</summary>

Le mineur abat le charbon au pic dans la taille ; on le charge dans une berline ; la berline est remontée par le puits ; le charbon part en train vers les usines. En CM2 : le mineur descend d'abord dans la cage ; un cheval tire la berline dans la galerie jusqu'au puits ; au jour, le charbon est trié avant de partir en train.

</details>

<details><summary><b>2-4 Dangers et protections</b> (tri, CM2)</summary>

Le coup de grisou, les éboulements, les inondations et les poussières sont des dangers du métier. Les lampes de sûreté, les poutres de bois qui soutiennent les galeries, les pompes qui évacuent l'eau et la loi du 19 mai 1874, qui interdit le fond aux femmes et aux garçons de moins de 12 ans, protègent les mineurs.

</details>


### Salle n°3, la filature — L'usine et l'atelier (mot : **USINE**)

<details><summary><b>3-1 Usine ou atelier ?</b> (tri)</summary>

À l'usine, des centaines d'ouvriers travaillent autour de grandes machines actionnées par la vapeur, et chacun répète le même geste. À l'atelier, quelques artisans fabriquent des objets à la main ou avec de petites machines. En CM2 : à l'usine, la production est très grande et le travail divisé ; à l'atelier, un artisan peut fabriquer un objet du début à la fin.

</details>

<details><summary><b>3-2 Les lois de l'inspecteur</b> (association)</summary>

La loi de 1841 interdit d'employer les enfants de moins de 8 ans dans les grandes usines ; celle de 1874 porte l'âge minimum à 12 ans et crée des inspecteurs ; celle de 1892 interdit en général le travail avant 13 ans. En CM2 : en 1840, le médecin Villermé décrit la misère des ouvriers du textile ; depuis 1882, l'école est obligatoire de 6 à 13 ans ; la loi du 2 novembre 1892 limite aussi la journée à 10 heures avant 16 ans.

</details>

<details><summary><b>3-3 Le règlement de la filature</b> (vraifaux)</summary>

Une cloche ou une sirène annonce l'heure de l'embauche. Au milieu du XIXe siècle, une journée à l'usine dure souvent plus de douze heures. Les femmes sont moins payées que les hommes. En CM2 : les ouvriers sont payés à la journée ou à la pièce ; le règlement fixe des amendes ; chaque ouvrier répète le même geste, ce qui permet de produire plus vite ; une filature transforme le coton ou la laine en fil.

</details>

<details><summary><b>3-4 La loi de 1892</b> (intrus, CM2)</summary>

La loi du 2 novembre 1892 interdit en général le travail des enfants de moins de 13 ans, limite la journée à 10 heures avant 16 ans, interdit le travail de nuit aux moins de 18 ans et aux femmes, et organise l'inspection du travail. La journée de 8 heures pour tous n'arrive qu'en 1919, bien plus tard.

</details>


### Salle n°4, Paris — Les grands magasins et la ville industrielle (mot : **MAGASIN**)

<details><summary><b>4-1 Les nouveautés du grand magasin</b> (association)</summary>

Dans un grand magasin, les prix sont fixes et écrits sur une étiquette ; on entre librement sans être obligé d'acheter ; on peut rendre un article ; un catalogue est envoyé par la poste. En CM2 : Aristide Boucicaut fait du Bon Marché le premier grand magasin à partir de 1852 ; Jules Jaluzot ouvre le Printemps en 1865 ; les soldes et les vitrines attirent les clients ; les produits vendus sont fabriqués en série dans les usines.

</details>

<details><summary><b>4-2 Le plan de la ville</b> (plan)</summary>

Le repère 1 est l'usine, avec ses cheminées ; le repère 2 le quartier ouvrier, aux petites maisons serrées près de l'usine ; le repère 3 la gare, sur la voie ferrée. En CM2 : le repère 4 est le grand magasin, et le repère 5 le beau quartier, avec ses larges avenues bordées d'arbres et d'immeubles. Le château fort et l'abbaye sont des lieux du Moyen Âge.

</details>

<details><summary><b>4-3 Les questions des clients</b> (qcm)</summary>

Avec l'industrie, beaucoup de paysans quittent les campagnes pour travailler en ville : c'est l'exode rural. Les ouvriers vivent dans des quartiers aux logements petits et serrés. En ville, on se déplace en omnibus tiré par des chevaux, puis en tramway et, à Paris, en métro à partir de 1900. En CM2 : entre 1853 et 1870, le préfet Haussmann fait percer de larges avenues à Paris ; les grandes gares sont construites en fer et en verre.

</details>

<details><summary><b>4-4 Les étages de l'immeuble</b> (ordre, CM2)</summary>

Dans un immeuble haussmannien, il y a souvent des boutiques au rez-de-chaussée ; les familles riches habitent les premiers étages, avec un balcon ; des familles plus modestes vivent dans les étages supérieurs ; les domestiques et les employés logent sous les toits, dans les chambres de bonne, comme Céleste.

</details>


### Salle n°5, Paris 1900 — Le progrès technique et l'Exposition universelle (mot : **PROGRÈS**)

<details><summary><b>5-1 La frise du progrès</b> (ordre)</summary>

La plus ancienne photographie conservée est réalisée par Nicéphore Niépce vers 1827 ; Edison met au point sa lampe électrique en 1879 ; la tour Eiffel est achevée en 1889 ; le métro de Paris ouvre en 1900. En CM2 : la première ligne de chemin de fer française (Saint-Étienne–Andrézieux) date de 1827 ; la ligne de voyageurs Paris–Saint-Germain de 1837 ; le daguerréotype de 1839 ; la tour Eiffel est achevée le 31 mars 1889 et le métro ouvre le 19 juillet 1900.

</details>

<details><summary><b>5-2 Le guide de l'Exposition</b> (vraifaux)</summary>

La tour Eiffel est en fer et mesure 300 mètres ; elle a été construite pour l'Exposition de 1889. Le train permet de voyager plus vite. En CM2 : l'Exposition de 1889 célèbre le centenaire de la Révolution ; la Galerie des machines est un immense hall de fer et de verre ; la plus ancienne photographie conservée a été réalisée près de Chalon-sur-Saône, à Saint-Loup-de-Varennes ; le télégraphe électrique transmet les messages par des fils ; le métro est ouvert pendant l'Exposition de 1900.

</details>

<details><summary><b>5-3 Les deux faces du progrès</b> (tri)</summary>

Le train rapide, la lumière électrique, la photographie et les produits moins chers des grands magasins sont des progrès. Mais la fumée des usines salit l'air, beaucoup d'ouvriers restent pauvres, des enfants ont travaillé dans les usines et les mines, et le métier de mineur reste dangereux. Le progrès technique ne profite pas à tous de la même façon.

</details>

<details><summary><b>5-4 Le pass de l'Exposition</b> (code, CM2)</summary>

La tour Eiffel est achevée le 31 mars 1889 ; elle mesure 300 mètres. La première ligne du métro de Paris ouvre le 19 juillet 1900. Le code est donc 1889, 300, 1900.

</details>


## Sources

- Programme d'histoire du cycle 3 (arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026), l'âge industriel en France (niveau à confirmer, cf. A-VERIFIER.md)
- progression de l'enseignant : thème 5, année B, période 5
- Lois du 22 mars 1841, du 19 mai 1874 et du 2 novembre 1892 (textes publiés par le ministère du Travail, portail travail-emploi.gouv.fr)
- Archives départementales de Maine-et-Loire, « Le travail des enfants et des filles mineures en Anjou (1841-1892) »
- Écomusée Creusot-Montceau
- Ville du Creusot (patrimoine)
- Musée de la mine de Blanzy, dossier pédagogique
- Ville de Paris, « 5 anecdotes sur les 5 grands magasins parisiens »
- Fondation Napoléon, « Les grands magasins sous le Second Empire »
- Société d'exploitation de la tour Eiffel (toureiffel.paris)
- RATP, « La naissance et l'histoire du métro parisien »
- Musée d'Orsay et Histoire par l'image (Expositions universelles)
- Musée des Arts et Métiers
- Maison Nicéphore Niépce (Saint-Loup-de-Varennes)
- Gallica (BnF). Détail : README.md, section Sources.

## Fichiers

- `assets/data/` : `enigmes.json`, `lecons.json`, `dialogues.json`, générés par `tests/donnees/gen_enigmes.py`, `gen_lecons.py`, `gen_dialogues.py` ; phrases des fiches dans `tests/donnees/fiches.py` (reprises mot pour mot par les justifications des grades) ; machine à vapeur, coupe de la mine, plan de la ville et frises en SVG dans `tests/donnees/schemas.py`.
- Variante immersive : `python vingt-mille-lieues/outils/immersif/migrer-jeu.py age-industriel --theme age-industriel/tests/donnees/theme-immersif.json --force`, puis `appliquer-narration.py age-industriel` et `finir-jeu.py age-industriel`.
- Prompts des médias : `python age-industriel/tests/donnees/gen_medias.py` après chaque migration (le migrateur réécrit `medias.csv`), puis `prompts-flow.py age-industriel`.
- Grades : `vingt-mille-lieues/outils/immersif/grades/age_industriel_s1..s5.py` et `age_industriel_theme.py` ; narration : `vingt-mille-lieues/outils/immersif/narration/age-industriel.json`.
