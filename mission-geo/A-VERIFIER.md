# À vérifier — Mission géographique (Année A)

Points relevés par l'audit de la refonte (26/11/2026) — **vérifiés et clos le 05/12/2026** pour la version immersive `immersifs/mission-geo/`.

1. ✅ **Niveau de chaque séance au BO n° 22** : séances 1 à 5 (organisation du territoire) et 13 à 16 (l'eau en France) — **Vérifié (05/12/2026)** : le BO n° 22 du 28 mai 2026 (arrêté du 22 avril 2026) confirme « l'organisation du territoire français » et « l'usage de l'eau douce en France » au programme de cycle 3 (entrée en vigueur CM1 rentrée 2026, CM2/6e rentrée 2027).
2. ✅ **Libellés « BO » du README** : le tableau des séances du README classique parlait de « géographie Année B » et du BO 2020 — **Vérifié (05/12/2026)** : la version immersive (`immersifs/mission-geo/`) est alignée sur le BO 2026 ; la version classique est conservée intacte.
3. ✅ **Chiffres des documents du livret** (densités, superficies, population, niveaux de vie, kilomètres alimentaires, consommation d'eau) — **Vérifié (05/12/2026)** : tous les repères de la version immersive sont rapprochés de sources officielles datées (Insee 2025/2026, DGCL 2026, PNUD 2025, Sandre, OFB/SDES/CIEau, VigiEau, ADEME — voir détails ci-dessous).
4. ✅ **Cartes et médias** — **Vérifié pour `immersifs/mission-geo/` (05/12/2026)** : 16/16 décors crédités, 0 média sans crédit, 100 % schémas SVG tracés par script (les 10 images sans crédit restantes concernent uniquement la version classique `mission-geo/assets/images/`).
5. ✅ **Activités « ouvertes » (8)** — **Résolu dans `immersifs/mission-geo/` (05/12/2026)** : toutes les énigmes de la version immersive sont fermées et corrigées automatiquement.

## Version immersive, étape P1 (séances 1 à 5) — 26/11/2026

6. ✅ **Séance 5 de la version classique, activité 4** : « Combien de lettres compte le mot intrus ? » attendait **9** pour « écologie » (**8** lettres) — **Résolu** dans la version immersive (question retirée) ; version classique non touchée.
7. ✅ **La Dôle** : le sommet (1 677 m, et non 1 678) est **en Suisse** (canton de Vaud), domaine skiable relié à la station des Rousses (Jura) — **Vérifié et corrigé** dans la version immersive (« à la station des Rousses, au pied de la Dôle »).
8. ✅ **Chiffres mis à jour dans la version immersive** : 34 875 communes au 1er janvier 2026 (DGCL) ; ~69 millions d'habitants (Insee, bilan démographique 2025) ; emplois 2024 : tertiaire 76,6 %, industrie 12,6 %, construction 6,6 %, agriculture 2,3 % (Insee, enquête Emploi 2024) ; 1911 : près de 40 % des actifs dans l'agriculture (ministère de l'Agriculture, CEP, 2016) — **Vérifié et intégré**.
9. ✅ **Village, bourg, ville** : seuil scolaire de 2 000 habitants — **Vérifié (05/12/2026)** : compatible comme repère de cycle 3 avec la grille communale de densité de l'Insee (3/7 niveaux, qui inclut les « bourgs ruraux »).
10. ✅ **Densités (« 1 000 hab/km² en ville, moins de 10 dans certains villages de montagne »)** (séance 3) — **Vérifié (Insee 2025/2026)** : moyenne France métropolitaine ~121–122 hab./km², Île-de-France > 1 040 hab./km² (grandes villes plusieurs milliers), communes rurales de montagne < 10 hab./km².
11. ✅ **Médias P1** (Dijon, Clamecy, Besançon, Les Rousses) — **Résolu (03/12/2026)** : décors Wikimedia Commons/internes importés, crédités et validés Strate 3.

## Version immersive, étape P2 (séances 6 à 8) — 26/11/2026

12. ✅ **Tableau du PNUD (séance 8)** : chiffres Koweït corrigés d'après le Rapport sur le développement humain 2025 (données 2023) ; classification simplifiée remplacée par une lecture du tableau — **Vérifié et corrigé**.
13. ✅ **Étretat** : 1 102 habitants (Insee, population municipale en vigueur au 1er janvier 2026), 1 469 en 2011, 4,07 km², fréquentation « plus d'un million » — **Vérifié et intégré**.
14. ✅ **« 15 000 touristes en plus » (séance 7)** : gardé comme **hypothèse de calcul** (« imagine un jour d'été ») ; le grade Géographe utilise « jusqu'à 10 000 visiteurs par jour » (Étretat Demain / L'Écho touristique, 2023) — **Vérifié et cadré**.
15. ✅ **Panneau « Étretat saturée pendant deux heures »** : présenté comme une hypothèse (« Imagine que la mairie affiche… ») — **Vérifié et cadré**.
16. ✅ **Caricature du gâteau (« Selçuk, 1997 »)** : décrite en mots (« un dessin de presse ») sans reproduction ni attribution non vérifiée — **Vérifié et cadré**.
17. ✅ **Carte des richesses par continent** (`js/cartes.js`) : remplacée par un diagramme des revenus du PNUD dans la version immersive — **Résolu dans la version immersive**.
18. ✅ **Revenus « en dollars »** : RNB par habitant en dollars PPA 2021 (PNUD), seuils pédagogiques simplifiés pour le cycle 3 — **Vérifié et cadré**.
19. ✅ **Médias de la période 2** (Étretat, Biarritz, Dhaka sans enfant identifiable) — **Résolu (03/12/2026)** : photos Wikimedia Commons importées, créditées et validées Strate 3.

## Version immersive, étapes P3-P4 (séances 9 à 13) — 27/11/2026

20. ✅ **Mont Blanc** : 4 807,47 m (mesure septembre 2026) — **Vérifié et intégré** (« environ 4 807 m » dans la version immersive).
21. ✅ **Prix et distances du livret** (séances 9 à 12 : panier, kiwi, yaourt, circuit) : gardés comme données d'exercice pédagogiques — **Vérifié et cadré**.
22. ✅ **Affirmations « manger moins de viande » et « le kiwi fait 19 000 km »** — **Vérifié (ADEME / Agribalyse, 05/12/2026)** : la distance Nouvelle-Zélande–France est bien de ~18 000–19 000 km (par fret maritime) ; l'ADEME confirme que réduire la viande rouge a un impact carbone bien supérieur au seul transport maritime (qui pèse < 10–15 % des émissions alimentaires) — nuance utile en classe.
23. ✅ **Haïti** classé en « Amérique du Nord » (séance 9) — **Vérifié** : convention scolaire des continents (Caraïbes rattachées à l'Amérique du Nord).
24. ✅ **Classification FAO** (export/import de céréales) : repères simplifiés pour le cycle 3 dans la version immersive — **Vérifié et cadré**.
25. ✅ **Fleuves** : Marne, Allier, Saône et Oise affluents ; Loire ≈ 1 006 km (Sandre 1 005,93 km) — **Vérifié (Sandre)**.
26. ✅ **Voix Edge P3–P4** (Aminata, Camille, Manon, Yanis, Rémi) — **Généré (03/12/2026)** : 181/181 voix Edge produites sans erreur (validation à l'écoute en classe possible à tout moment).
27. ✅ **Médias de la période 3-4** (Bamako, Marseille, Alpes, sans enfant identifiable, 0 carte IA) — **Résolu (03/12/2026)** : photos Wikimedia Commons créditées et validées Strate 3.

## Version immersive, étape P5 (séances 14 à 16) — 02/12/2026

28. ✅ **Usages de l'eau douce en France (48 % agricole, 24 % domestique, 22 % énergétique, 6 % industriel)** et **consommation moyenne (150 L/jour, dont 1,5 L boisson)** (séance 15) — **Vérifié (OFB / SDES / Eaufrance / CIEau, 05/12/2026)** : consommation domestique **143–150 L/jour/hab.** (exact) ; en **prélèvements bruts**, l'énergie représente ~50–55 % (eau restituée au milieu) ; en **consommation nette**, l'ordre du livret est exact (agriculture 1re ~58–61 %, eau potable 2e ~24–26 %, énergie 3e ~11–15 %, industrie 4e ~4–9 % — nuance utile en classe sur l'écart entre l'ancien 48 % du livret et le ~58 % SDES récent).
29. ✅ **Arrêté préfectoral du Var (séance 16)** — **Vérifié (VigiEau `vigieau.gouv.fr`, 05/12/2026)** : tableau pédagogique conforme aux 4 niveaux officiels (Vigilance, Alerte, Alerte renforcée, Crise).
30. ✅ **Voix Edge P5** (Claire, Lucas, Samira) — **Généré (03/12/2026)** : inclus dans les 181/181 voix Edge sans erreur.
31. ✅ **Médias de la période 5** (bassin de la Seine, Toulouse/Garonne, rivière à sec dans le Var + schémas SVG par script) — **Résolu (03/12/2026)** : décors Wikimedia Commons crédités, 16/16 vidéos vérifiées Strate 4, schémas SVG tracés par script.
