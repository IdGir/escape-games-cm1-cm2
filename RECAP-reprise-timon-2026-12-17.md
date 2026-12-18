# Récapitulatif de reprise — Projet Escape Games CM1/CM2 (Timon + DeepSeek)

Date : 2026-12-17

## 1. Contexte et profil utilisateur
- **Utilisateur :** `kou657`, professeur des écoles hors classe (CM1/CM2, académie de Dijon), non développeur, communique en français.
- **Style attendu :** réponses courtes, claires et directes ; pas à pas exact pour toute procédure (outil, lancement, commandes) ; sources vérifiables ; applications clé en main ; automatisation maximale.
- **Vigilance RGPD stricte :** aucune donnée personnelle d'élève ne doit jamais être lue ni transmise à une API externe (ne jamais lire `resultats-classe.csv`, `resultats-classe.jsonl` ni `sauvegardes-resultats/`). La production de code, scénarios, énigmes, leçons et tests (sans données d'élèves) est autorisée avec DeepSeek.

## 2. Configuration Timon prête à l'emploi
- **Projet Timon :** `escape-games` (« Escape Games CM1/CM2 », espace `Applications`)
- **Dossier local :** `E:\IDRISS\PROJET ESCAPE GAMES`
- **Branche Git active :** `escape-games` (`origin/escape-games`) — **ne jamais pousser (`git push`) sans demande explicite**.
- **Fournisseur ajouté dans Timon :** `deepseek` (protocole Anthropic, `https://api.deepseek.com/anthropic`, solde constaté le 17/12 : `11,99 $ USD`).
  - Modèles disponibles : `deepseek-v4-pro` (par défaut, recommandé pour le code long) et `deepseek-flash` (vision + texte).
  - Heures creuses DeepSeek (tarif réduit de moitié) : hors lun–ven 02h–05h et 07h–11h (heure de Paris).
- **Agents créés et rattachés au projet :**
  - `escape-games.coder` (backend `deepseek`, modèle `deepseek-v4-pro`, `permission_mode: auto`) → rôles `code`, `merge`, `doc`
  - `escape-games.auditeur` (backend `deepseek`, modèle `deepseek-v4-pro`, `permission_mode: auto`) → rôles `review`, `research`
  - Orchestrateur : `Oslo`

## 3. État exact du dépôt au 17/12/2026
Référence principale : `CLAUDE.md` et `prompts-opus/00-ORDRE-DE-PRODUCTION.md`.

### Modifications locales non commitées (branche `escape-games`)
- **Jeu n°21 `age-industriel` (*L'Exposition universelle*)** — déjà présent dans le dossier de travail (`age-industriel/`, `immersifs/age-industriel/`, `vingt-mille-lieues/outils/immersif/grades/age_industriel_*.py`, `narration/age-industriel.json`), avec fichiers partagés modifiés (`index.html`, `demo.html`, `enseignant.html`, `serveur.py`, `README.md`, `commun/donnees/catalogue.js`, `commun/tests/test-immersif-greffons.js`, `outils-moteur/ajouter_greffon.py`, `outils-tests/verifier-responsive.js`, `outils-medias/nuit/nuit-medias.py`).
- **Médias de nuit non commités :** `immersifs/chateau-fort/assets/videos/`, `immersifs/melanges/assets/videos/transition-e4.mp4`, `immersifs/programmation-robot/assets/audio/`, `_controle-eg2/*`, `CREDITS-medias.md` et `medias.csv`.
- **Points restant dans `age-industriel/A-VERIFIER.md` :**
  - Niveau exact CM1/CM2 (BO n°22 du 28 mai 2026)
  - Confirmation en ligne : loi des 8 h (23 avril 1919), Watt (1769), Edison/Swan (1879), Haussmann (1853-1870), loi Ferry (28 mars 1882), Villermé (1840)
  - Arbitrage enseignant : garder ou remplacer « galibot » / « coron » (Nord) vs « cités minières » (Montceau-les-Mines).
- **Brouillon immersif `immersifs/age-industriel/MIGRATION-RAPPORT.md` :** zones des 5 décors, champs narratifs (`enjeu`, `reaction_du_decor`, `probleme_narratif`), dialogues énigmes 2–4, médias.

### Jeux restants dans `prompts-opus/00-ORDRE-DE-PRODUCTION.md`
- **En cours (non commité) :** `21-age-industriel.md` (*L'Exposition universelle*)
- **Restants en P5 :**
  - `22-europe.md` — *Le Traité perdu de Rome* (Histoire, Année B, P5)
  - `25-cerveau.md` — *Le Labo des illusions* (Sciences, Année B, P5)
  - `26-climat.md` — *Mission Climat* (Sciences, Année B, P5)
- **Autres jeux P1 (`[ ]` dans la table, dossiers déjà existants à vérifier/harmoniser) :** `01-moyen-age-abbaye`, `02-chateau-fort`, `03-station-meteo`, `04-objets-techniques`, `05-melanges`.

## 4. Règles du projet à toujours respecter (`CLAUDE.md` & `00-ORDRE-DE-PRODUCTION.md`)
- **Une tâche / un jeu à la fois** (fichiers partagés `index.html`, `serveur.py`, `catalogue.js`, `README.md`).
- **Moteur d'énigmes v2 :** barème 10 pts / 3 pts, aucun texte après réussite, mots-clés notés manuellement sur fiche, lettres mélangées + ≥ 2 leurres.
- **Contrôle Strate 1 automatique avant clôture :**
  1. Vérifier chaque point de `<slug>/A-VERIFIER.md` avec sources officielles datées → `node outils-tests/verifier-a-verifier.js` (`0 point ouvert`).
  2. Régénérer `commun/donnees/production.js` (`python outils-docs/etat-production.py`).
  3. Tests : `node commun/tests/test-coherence.js`, `node commun/tests/test-pages.js`, `node immersifs/<slug>/tests/test-immersif.js`, `python outils-moteur/tester_parties.py` (normal + `--toutes-fausses`).
- **Publication GitHub (sur demande explicite uniquement) :**
  `git -c http.sslbackend=openssl -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push origin escape-games`
- **Ne pas commiter ce fichier `RECAP-reprise-timon-2026-12-17.md`.**

## 5. Prochaine étape recommandée dans la nouvelle conversation
1. **Option A (recommandée) :** finaliser le contrôle Strate 1, les tests et le commit local du **jeu n°21 (`age-industriel`)** et des médias du 15/12 afin d'avoir une branche `escape-games` propre avant tout worktree.
2. Enchaîner ensuite un jeu à la fois via Timon Kanban (`escape-games.coder` + `escape-games.auditeur` sur `deepseek-v4-pro`) : **n°22 `europe` → n°25 `cerveau` → n°26 `climat`**.
