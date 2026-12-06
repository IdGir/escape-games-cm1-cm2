# Récapitulatif de session — Projet Escape Games (06/12/2026)

Fichier de reprise de contexte pour démarrer une nouvelle conversation (Antigravity ou autre IA) avec tout l'historique utile.

---

## 1. État global du dépôt (`escape-games`)

- **Branche active** : `escape-games` (publiée sur `https://github.com/IdGir/escape-games-cm1-cm2`, site `https://idgir.github.io/escape-games-cm1-cm2/`).
- **Dernier commit publié** : `dc72d41` (*Automatisation niveau 1 : contrôle A-VERIFIER.md dans pre-push et règles projet*).
- **Chiffres `commun/donnees/production.js`** :
  - **25 jeux** au catalogue : **8 finis**, **17 en cours**, **4 sensibles** (`traite-colonies`, `grande-guerre`, `seconde-guerre`, `etats-matiere`).
  - **Points `A-VERIFIER.md` ouverts** : **0 / 211** (les 22 fichiers ont tous été vérifiés sur sources officielles et clos avec `✅`).
  - **Médias restants** : **50 images** et **66 vidéos** (`sans_voix = 0`).
- **Tests communs** : `test-coherence.js` (596/596), `test-pages.js` (360/360), `verifier-a-verifier.js` (`0 point ouvert sur 22 fichiers`), `pre-push` (3 166 liens internes + 222 écrans responsive, 0 erreur).
- **Point d'attention local** : dans la nuit du 05 au 06/12/2026, des fichiers audio (`immersifs/mission-geo/assets/audio/voix/`) et cartes (`immersifs/mission-geo/assets/images/cartes/`) ont été régénérés localement par un autre script/session ; ils n'ont pas été commités ni poussés — à inspecter avant tout `git add -A`.

---

## 2. Mission géographique (immersif clôturé et publié)

- Intégré par défaut (`commun/donnees/catalogue.js`, `index.html`, `README.md`, `commun/donnees/production.js`, `sw-fichiers.js`).
- **Contenu** : 16 séances complètes (P1 à P5), 64 énigmes, 5 grades, 16 leçons, piste finale (Mexique, case 2-2 Corse, code 35) et coffre aux 16 mots.
- **Voix Edge** : 181/181 répliques (16 personnages, `claire` → `fr-CA-SylvieNeural`, `samira` → `fr-FR-EloiseNeural`).
- **Médias vérifiés (Strates 3 & 4)** : 16/16 décors crédités (13 Wikimedia Commons + 3 internes), 16/16 portraits internes, 16/16 vidéos 720p H.264 générées localement par `ffmpeg`.
- **Tests** : `immersifs/mission-geo/tests/test-immersif.js` (808/808 données, 1 784/1 784 parcours), `test-reprise.js` (19/19), version classique intacte (`985/985`).
- Suivi : `RECAP-mission-geo.md`, `mission-geo/REFONTE-IMMERSIVE.md`, `mission-geo/A-VERIFIER.md` (31/31 points clos).

---

## 3. Autres médias validés et publiés

- `immersifs/vivant-ecosystemes/` : 3 derniers portraits générés et importés (`lina`, `hugo`, `rose`) → **10/10 images complètes**.
- 7 vidéos Agnes AI contrôlées par planches `ffmpeg` (Strate 4) et validées : `traite-colonies/transition-e4.mp4`, `etats-matiere/transition-e2.mp4`, `electricite/transition-e1..e5.mp4`.
- `immersifs/mouvement/assets/images/personnages/salome.webp` : vérifiée Strate 3 (maillot uni sans faux texte).

---

## 4. Automatisation n8n sur TrueNAS (HP Z400)

- **URL** : `http://192.168.1.55:30109` (MCP `n8n-skills_n8n-mcp`).
- **Veille automatique HP Z400** : extinction après 45 min d'inactivité. En cas de timeout MCP, réveiller avec :
  ```powershell
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:\Users\MAISON G\.gemini\antigravity\scratch\truenas-z400-power\wake-z400.ps1"
  ```
- **Organisation** : projet personnel `EnSvNY8jmh6ShONA` (`kou657@gmail.com`), dossier **Escape Games** (`uoOQviDQxXoZnOAN`), tag `escape-games`.
- **Identifiants actifs (2)** :
  - `SMTP account` (`jq6S5vxWKHyHwN82`, type `smtp`, Gmail `kou657@gmail.com` avec mot de passe d'application, port `465` SSL/TLS).
  - `Agnes AI` (`Jyrn8cmkBgSl3JC0`, type `httpBearerAuth`, clé issue de `outils-medias/cle-agnes.txt`).
- **Workflows actifs (3)** (tous en `Europe/Paris`, accès aux données via GitHub raw URLs) :
  1. `fE5jp0wlz17EwG2a` — **Alerter en cas d'erreur Escape Games** (`errorWorkflow` partagé).
  2. `mrt7RlYRGWLQW8w1` — **Envoyer le bilan matinal Escape Games (7 h 30)** : lit `production.js` + `derniere-nuit.json` (tolère 404 si absent) et envoie le bilan à `kou657@gmail.com`. Test réel Gmail validé (`250 2.0.0 OK`).
  3. `r7vwEiTlUNmQMncb` — **Produire les vidéos de nuit Agnes (23 h)** : choisit le jeu prioritaire (ordre `FILE`), lance jusqu'à 5 vidéos 720p gratuites (`agnes-video-2.5-flash`), attend 90 s, récupère les URL MP4 et envoie le récapitulatif par e-mail (4 groupes de nœuds).
- Copies JSON de référence locales dans `immersifs/n8n/`.

---

## 5. Qualité, règles permanentes et astuces techniques

- **Protocole QA 4 strates** : `immersifs/PROTOCOLE-VERIFICATION.md` (sources/faits, pédagogie, anti-anachronisme images, photogrammes `ffmpeg` vidéos).
- **Automatisation Niveau 1 (`A-VERIFIER.md`)** :
  - Règle permanente ajoutée dans `CLAUDE.md` et `immersifs/PROTOCOLE-VERIFICATION.md`.
  - Script `outils-tests/verifier-a-verifier.js` branché dans `outils-tests/hooks/pre-push` (`0 point ouvert` sur 22 fichiers).
- **Publication GitHub sous Windows** : utiliser OpenSSL pour éviter le blocage `schannel` sur les gros packs médias (débit montant ~118–145 Ko/s) :
  ```powershell
  git -c http.sslbackend=openssl -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push origin escape-games
  ```
- **Préférences utilisateur persistées (`C:\Users\MAISON G\.gemini\config\GEMINI.md`)** : réponses courtes, claires et directes d'abord ; détails techniques à la demande ; pas à pas précis pour les lignes de commande ; 0 € / gratuit uniquement ; vigilance RGPD ; `git push` uniquement sur demande explicite.

---

## 6. Prochaines pistes pour la nouvelle session

1. Vérifier et décider quoi faire des fichiers locaux régénérés cette nuit dans `immersifs/mission-geo/` (`assets/audio/voix/` et `assets/images/cartes/`).
2. Importer et contrôler (Strate 4) les vidéos produites par la fabrique de nuit n8n (23 h).
3. Poursuivre la production des médias manquants (50 images, 66 vidéos) sur les 17 jeux en cours.
