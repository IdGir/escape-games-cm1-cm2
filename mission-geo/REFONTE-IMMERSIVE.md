# Mission géographique — refonte immersive (session 4, audit du 26/11/2026)

Décision de l'enseignante (26/11/2026) : **nouvelle version immersive** `immersifs/mission-geo/`, même moteur
que les autres jeux (5 grades, décors, personnages, voix, coffre, suivi en direct, tableau de bord), avec
**16 escales = les 16 séances** de l'année. L'application actuelle `mission-geo/` reste jouable (« version
classique ») tant que la nouvelle n'est pas finie ; les parties commencées passent de l'une à l'autre sans perte.

## 1. Garantie « rien n'est perdu » (fait dans cette session)

| Étape | Outil |
|---|---|
| Les Chromebooks qui jouent depuis le PC de la classe copient leur mission sur ce PC, à l'ouverture et 3 s après chaque enregistrement | `mission-geo/js/sauvegarde.js` → `POST /api/parties` |
| Chromebook avec l'ancienne version, ou partie jouée sur le site en ligne | `mission-geo/secours-export.html` (même adresse que celle où l'équipe a joué) ou ⚙️ → Progression → Exporter : fichier `.json` |
| Rassembler, vérifier, importer (fusion sans perte, historique gardé) | tableau de bord → **Importer des parties** (`importer-parties.html`) |
| Reprendre sur un autre Chromebook | ⚙️ → Progression → « Reprendre depuis le PC de la classe » |
| Format commun, conversion, fusion | `commun/js/mission-geo-import.js` (format `mission-geo-partie` v2) |
| Rangement | `<dossier des résultats>/parties/mission-geo/<équipe>.json` (+ `_historique/`), jamais publié ni servi en fichier |

### Correspondance pour la future version immersive (à respecter)
- Séance `s01`…`s16` ↔ escale **1…16** (`partie.seances["N"]`, `numero` = N). Une séance réussie = escale réussie :
  toutes ses énigmes marquées résolues, points repris tels quels (pas de bonus), indices du carnet repris.
- Indices (`partie.indices`) : nombre + symbole ou fait sur le pays → mots/objets du journal immersif ; la piste
  finale (`partie.final` : pays, colonne, ligne, code, résolu) → coffre final.
- Niveau → grade : Découverte → `mousse`, CM1 → `matelot`, CM2 → `timonier` (l'enseignante peut imposer un grade à l'import).
- À l'ouverture de la variante immersive : si aucune partie locale, proposer « Reprendre la mission de mon équipe »
  (liste `GET /api/parties?jeu=mission-geo`), puis convertir avec `MISSION_GEO_IMPORT` ; si une partie locale de
  l'application classique existe (`localStorage.mission_geo_annee_a_v1`), la reprendre d'office.

## 2. Audit de l'existant

- 16 séances (5 en P1, 3 en P2, 2 en P3, 3 en P4, 3 en P5), environ 95 activités, une activité « Pour aller plus loin »
  CM2 par séance, palier Découverte (A2), 16 leçons, carnet d'indices, piste finale (pays, case, cadenas), récompense.
- Types d'activités de l'application et équivalent du moteur immersif :

| Application | Nombre | Moteur immersif |
|---|---|---|
| saisie, nombre | 22 | `code` (réponse courte, nombre) ou `trous` |
| qcm | 12 | `qcm` |
| ouverte | 8 | **à transformer** (non corrigeable) : `trous` ou `qcm` à justification, ou trace écrite hors jeu (fiche) |
| etiquettes, tableau | 15 | `plan` (carte SVG à repères numérotés) ou `association` |
| tri, repartition | 8 | `tri` |
| relier | 7 | `association` |
| fait | 6 | indice du carnet (pas une énigme) |
| ordre | 4 | `ordre` |
| vraifaux | 3 | `vraifaux` |
| trous | 3 | `trous` |
| motsmeles, motscroises, anagramme | 5 | `lettres` |
| diagramme | 1 | `instrument` ou `plan` (diagramme SVG) |

- Écarts au modèle (§ 1 du skill) : pas 3 énigmes CM1 / 4 CM2 par salle (de 3 à 7 activités par séance), pas 3 indices
  par niveau (un « coup de pouce »), pas de champ `source` ni `correction` distincte, pas de mot-clé par salle.
- Cartes : `js/cartes.js` dessine déjà en SVG (conforme : jamais d'IA). Les cartes IGN / SANDRE / SHOM demandées
  restent à intégrer comme photos de documents officiels créditées, ou redessinées en SVG avec la source en légende.
- Médias : 93 noms attendus (`assets/README.md`) ; 10 médias sans crédit (AUDIT-MEDIAS).
- Tests : `mission-geo/tests/test-jeu.js` (985 vérifications) à garder verts tant que la version classique existe.

## 3. Étape P1 faite (26/11/2026) : séances 1 à 5

**Construire ou reconstruire** (tout est régénéré, les médias déposés sont gardés) :
`python mission-geo/tests/donnees/construire-immersif.py` (Python 3 + Node ; `NODE_PATH` vers jsdom pour les tests).

| Fichier | Rôle |
|---|---|
| `mission-geo/tests/donnees/gen_escales.py` | énigmes CM1 / CM2, dialogues, leçons, au format des salles → `vingt-mille-lieues/outils/immersif/sources/mission-geo/assets/data/` (la version classique n'est pas touchée) |
| `mission-geo/tests/donnees/fiches.py` | phrases des fiches (leçons CM2), reprises mot pour mot par les justifications |
| `mission-geo/tests/donnees/schemas.py` | cartes à repères numérotés : fonds de `js/cartes.js` (mêmes dessins que la version classique) |
| `mission-geo/tests/donnees/theme-immersif.json` | thème : « Le bureau du Professeur Atlas », mot « séance » |
| `vingt-mille-lieues/outils/immersif/grades/mission_geo_theme.py`, `mission_geo_s1.py` … `_s5.py` | grades Découverte, Géographe, Chef de mission ; palette, voix, portraits, guides |
| `vingt-mille-lieues/outils/immersif/narration/mission-geo.json` | objets, enjeux, réactions du décor, phrases des personnages |
| `mission-geo/tests/donnees/reprise-immersif.js` | reprise des parties (§ 1), ajoutée à `immersifs/mission-geo/js/jeu-config.js` |
| `mission-geo/tests/donnees/construire-immersif.py`, `test-reprise.js` | chaîne complète et test de la reprise |

- Personnages inventés : Professeur Atlas (séance 1), Léna (Dijon), Malik (Clamecy), Zoé (Besançon), Hugo (Les Rousses).
- Mots du coffre : COMMUNE, EMBOÎTÉS, DENSITÉ, TERTIAIRE, TOURISME ; l'indice du carnet de la version classique est redonné à la fin de chaque séance.
- Activités transformées : fiche d'agent « ta commune » et « village ou ville ? » (réponses propres à chaque école) → trace écrite sur la fiche de mission ;
  questions ouvertes des séances 4 et 5 → QCM et vrai/faux de déduction ; mots mêlés et mots croisés → `lettres`, `association`, `tri`.
- Tests : `test-immersif.js` 565 vérifications ; `test-reprise.js` 18 ; version classique `tests/test-jeu.js` 985 (inchangée).
- Non fait : voix mp3 (Edge, à générer sur le PC : `python immersifs/mission-geo/outils/voix/generer-voix.py`), médias, intégration au catalogue
  (le champ `immersif` du catalogue n'est pas posé : l'accueil et le tableau de bord proposent toujours la version classique).

## 3 bis. Étape P2 faite (26/11/2026) : séances 6 à 8

Même chaîne qu'en P1 : `python mission-geo/tests/donnees/construire-immersif.py` reconstruit les 8 séances.

| Ajout | Fichier |
|---|---|
| Escales 6 à 8 (énigmes CM1 / CM2, dialogues, leçons l06 à l08) | `gen_escales.py` (E6, E7, E8, `doc()`, `ordre()`) |
| Phrases des fiches « station balnéaire », « mers et océan », « inégalités » | `fiches.py` (`LECON_BALNEAIRE`, `LECON_LITTORAL`, `LECON_INEGALITES`) |
| Carte des mers (repères), planisphère des pays, diagramme et tableau du PNUD (tracés par script) | `schemas.py` (`mers`, `pays`, `revenus`, `tableau_pnud`, `PNUD`) |
| Grades Découverte, Géographe, Chef de mission | `grades/mission_geo_s6.py` … `_s8.py` ; voix, portraits, guides dans `mission_geo_theme.py` |
| Narration (objets, enjeux, réactions, phrases) | `narration/mission-geo.json` (e6-1 … e8-4) |
| Indices du carnet 6 à 8, période 2, texte du coffre et de la fin | `construire-immersif.py` |

- Personnages inventés : Inès (Étretat, couverture de guide), Théo (sauveteur à Biarritz), Nour (agente à Dhaka). Voix Edge : Charline (fr-BE), Gérard (fr-BE), Ariane (fr-CH).
- Mots du coffre : COMMUNE, EMBOÎTÉS, DENSITÉ, TERTIAIRE, TOURISME, **BALNÉAIRE, LITTORAL, INÉGALITÉS** ; le coffre s'ouvre désormais après la séance 8.
- Fil narratif : la valise a quitté l'Europe, mais le voleur est passé par Étretat (la source le dit parti vers l'Atlantique), a laissé un message
  à Biarritz (escale à Dhaka) ; à Dhaka, la photo d'un drapeau vert et blanc (ce n'est pas celui du Bangladesh) relance la piste.
- Activités transformées : question ouverte « Étretat saturée » → QCM (panneau présenté comme une hypothèse) ; question ouverte sur le travail des enfants → QCM ;
  « carte des richesses » par continent (trop simplifiée) → diagramme des revenus du PNUD 2025 ; appariement « niveau de développement » → vrai/faux de lecture du tableau.
- Chiffres mis à jour : voir `A-VERIFIER.md`, points 12 à 18.
- Tests : `test-immersif.js` (8 séances, 5 grades) ; `test-reprise.js` 19 vérifications (reprise à la séance 7, fin de la séance 8) ; version classique 985 (inchangée).
- Non fait (comme en P1) : voix mp3, médias, intégration au catalogue.

## 3 ter. Étapes P3-P4 faites (27/11/2026) : séances 9 à 13

Même chaîne : `python mission-geo/tests/donnees/construire-immersif.py` reconstruit les 13 séances (52 énigmes, 5 grades).

| Ajout | Fichier |
|---|---|
| Escales 9 à 13 (pratiques agricoles, produits, yaourt, kilomètres, fleuves et massifs) | `gen_escales.py` (E9 à E13), `fiches.py` (phrases des fiches et leçons) |
| Cartes par script (fleuves, massifs, pays) | `schemas.py` (`fleuves`, `pays9`) |
| Grades Découverte, Géographe, Chef de mission | `grades/mission_geo_s9.py` … `_s13.py` ; voix, portraits, guides dans `mission_geo_theme.py` |
| Narration, indices 9 à 13, coffre de 13 mots | `narration/mission-geo.json`, `construire-immersif.py` |

- Mots du coffre : COMMUNE … INÉGALITÉS, **PRATIQUES, TRANSFORMÉS, CHAÎNE, KILOMÈTRES, MASSIFS** ; le coffre s'ouvre après la séance 13.
- Tests : `test-immersif.js` 1 462 vérifications ; `test-reprise.js` 19 (fin de la séance 13) ; version classique 985.
- Points à relire : `A-VERIFIER.md`, points 20 à 27.
- Non fait : voix mp3, médias, intégration au catalogue ; P5 (séances 14 à 16, piste finale et coffre).

## 3 quater. Étape P5 faite (02/12/2026) : séances 14 à 16, piste finale et coffre

Même chaîne : `python mission-geo/tests/donnees/construire-immersif.py` reconstruit désormais les **16 séances complètes** (64 énigmes, 5 grades, 16 leçons).

| Ajout | Fichier |
|---|---|
| Escales 14 à 16 (trajet de l'eau, usages de l'eau douce, conflits d'usage et piste finale) | `gen_escales.py` (E14 à E16), `fiches.py` (`LECON_TRAJET`, `LECON_USAGES`, `LECON_SECHERESSE`) |
| Schémas SVG par script (cours d'eau, paysage des usages, graphique des parts %) | `schemas.py` (`cours_eau`, `paysage_eau`, `usages_eau`) |
| Grades Découverte, Géographe, Chef de mission | `grades/mission_geo_s14.py` … `_s16.py` ; voix, portraits, guides (`claire`, `lucas`, `samira`) dans `mission_geo_theme.py` |
| Narration, indices 14 à 16, coffre définitif (16 mots) et dénouement complet | `narration/mission-geo.json`, `construire-immersif.py` |

- Personnages inventés : Claire (hydrologue sur le bassin de la Seine), Lucas (agent à l'agence de l'eau de Toulouse), Samira (agente dans le Var).
- Mots du coffre (16) : COMMUNE … MASSIFS, **DÉBIT, USAGES, PRIORITÉ**.
- Piste finale : les 6 faits désignent le **Mexique**, les 10 nombres donnent la case **(colonne 2, ligne 2)** aux calanques de Piana (Corse) et le code du cadenas **35** (ressource secrète : l'eau douce).
- Tests : `test-immersif.js` **1 784 vérifications réussies (0 échec)** ; `test-reprise.js` **19 vérifications réussies** ; version classique `test-jeu.js` **985 vérifications réussies (0 échec)**.
- Points à relire : `A-VERIFIER.md`, points 28 à 31.
- **Clôture et intégration (03/12/2026)** :
  - Voix Edge : 181/181 répliques générées (16 personnages, `claire` → `fr-CA-SylvieNeural`, `samira` → `fr-FR-EloiseNeural`).
  - Médias : 16/16 décors validés Strate 3 (13 Wikimedia Commons dont 5 remplacements + 3 internes), 16/16 vidéos de transition locales `ffmpeg` (720p H.264, 0 anachronisme, crédits hérités), 9/16 portraits internes (`atlas` à `aminata` ; les 7 derniers restent sur leur portrait dessiné de secours jusqu'au reset du quota interne).
  - Intégration : `immersifs/mission-geo` activé par défaut dans `commun/donnees/catalogue.js`, `index.html`, `README.md`, `commun/donnees/production.js` et `sw-fichiers.js` (la version classique `mission-geo/` reste accessible et intacte).

## 4. Plan des prochaines conversations (une période à la fois)

1. ~~**P1 (séances 1 à 5)**~~ (fait, voir § 3) : script `mission-geo/tests/donnees/gen_escales.py` (lit `js/donnees/*.js` par Node, écrit
   `assets/data/enigmes.json` au format des salles, escales 1-5), thème `theme-immersif.json` (Bureau du Professeur
   Atlas, mot « séance »), grades `vingt-mille-lieues/outils/immersif/grades/mission_geo_s1..s5.py`, narration,
   `migrer-jeu.py mission-geo --theme …`, `appliquer-grades.py`, `appliquer-narration.py`, `finir-jeu.py`,
   lecture d'une partie importée (§ 1), tests `test-immersif.js`.
2. ~~**P2 (6 à 8)**~~ (fait, voir § 3 bis), 3. ~~**P3-P4 (9 à 13)**~~ (fait, voir § 3 ter), 4. ~~**P5 (14 à 16) + piste finale et coffre**~~ (fait, voir § 3 quater). Pour chaque période : ajouter les salles à `gen_escales.py`
   (E6…), les leçons et phrases à `fiches.py`, `mission_geo_s6.py`…, la narration, `GUIDES` et `PERIODES`, `INDICES` dans `construire-immersif.py`,
   puis relancer `construire-immersif.py`. Le coffre s'ouvre provisoirement après la dernière séance construite (aujourd'hui la 8 ; phrase-bilan dans `construire-immersif.py`).
5. Leçons A4 (les 16 leçons existent : textes courts dans `outils-lecons/textes/mission-geo.json`), évaluations
   imprimables, LSU (`commun/donnees/lsu.js`), familles, fiche de mission, `medias.csv` (16 décors, 5 portraits —
   Professeur Atlas et 4 agents inventés —, 16 vidéos ; prompts complets, aucune image générée ici), affiche et
   bande-annonce (fabrique de nuit), intégration (catalogue `immersif`, accueil, tableau de bord, `demo.html`).

Grades proposés : Découverte (≈ CE2) · Agent CM1 · Agent CM2 · Géographe (6ᵉ) · Chef de mission (5ᵉ) ; 15 à 20 énigmes
par séance seraient trop : viser **3 énigmes par escale (Découverte, CM1), 4 (CM2 et plus)**, la séance restant de 45 min.
