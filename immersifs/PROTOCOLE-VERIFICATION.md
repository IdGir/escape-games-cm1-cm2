# Protocole de vérification multi-strates des Escape Games (EG)

Ce protocole s'insère dans le pipeline de production **avant toute intégration sur l'accueil (`index.html`), publication GitHub Pages ou usage en classe**, et **après chaque lot de médias** (génération interne ou fabrique de nuit).

Objectif : éliminer les erreurs factuelles, les formulations ambiguës ou anxiogènes pour des CM1/CM2, les incohérences visuelles et les anachronismes historiques ou scientifiques dans les images et vidéos.

---

## Vue d'ensemble des 4 strates

| Strate | Périmètre | Bloquante ? | Outil / trace |
|---|---|---|---|
| **Strate 1 — Authenticité des sources et des faits** | Dates, chiffres, noms, notions du programme BO 2026, crédits médias | **Oui** | `A-VERIFIER.md`, `outils-docs/gen-a-relire.py`, `outils-docs/audit-licences.py` |
| **Strate 2 — Formulations, pédagogie et cohérence narrative** | Clarté CM1/CM2, différenciation réelle, ton adapté (sujets sensibles), pas d'ambiguïté | **Oui** | `enigmes.json`, `lecons.json`, `GUIDE-PEDAGOGIQUE.md`, `tests/test-immersif.js` |
| **Strate 3 — Contrôle visuel des images (décors, portraits, documents)** | Cohérence charte, **zéro anachronisme**, exactitude scientifique, lisibilité, proportions | **Oui** | `medias.csv`, planches de contrôle (`_a-supprimer/controle-<date>/`), `verifier.html` |
| **Strate 4 — Contrôle des vidéos (transitions & bandes-annonces)** | Continuité avec le décor de départ, physique/mouvement réaliste, **zéro artefact/anachronisme**, durée/poids/sous-titres | **Oui** | Extraction d'images clés `ffmpeg` (t = 0.5 s, milieu, fin), `sous-titres.py --verifier` |

---

## Strate 1 — Authenticité des sources et des faits

Pour chaque jeu (`<slug>/` et `immersifs/<slug>/`) :

1. **Conformité programme officiel** :
   - Histoire-Géographie : BO n° 22 du 28 mai 2026 ; Sciences et technologie : BO n° 24 du 11 juin 2026.
   - Vérifier que chaque compétence annoncée dans `commun/donnees/catalogue.js` est réellement travaillée dans au moins une énigme et une leçon.
2. **Double vérification factuelle** :
   - Tout chiffre, date, citation, mesure scientifique ou fait juridique doit s'appuyer sur une source primaire ou institutionnelle (BnF/Gallica, Éduscol, Légifrance, vie-publique.fr, Chemins de mémoire, Météo-France, IPGP, ANSES, MNHN, etc.).
   - **Jamais de chiffre inventé ni de citation apocryphe présentée comme authentique.** En cas de divergence entre sources, employer une formulation prudente (« environ », « près de ») et documenter le point dans `<slug>/A-VERIFIER.md`.
3. **Traçabilité et licences des médias** :
   - Exécuter `python outils-docs/audit-licences.py` et `python outils-docs/gen-a-relire.py`.
   - Zéro média « sans crédit » pour les jeux prêts à publier ; les photos de lieux réels doivent être de vraies photos libres (Wikimedia Commons / Gallica / Openverse) sourcées.
4. **Clôture automatique de `A-VERIFIER.md`** :
   - À chaque création ou modification d'un jeu, vérifier immédiatement chaque point de `<slug>/A-VERIFIER.md` sur source officielle et le marquer `✅` avec sa référence datée.
   - Exécuter `node outils-tests/verifier-a-verifier.js` (`0 point ouvert` attendu, également contrôlé automatiquement par `outils-tests/hooks/pre-push`) puis `python outils-docs/etat-production.py`.

---

## Strate 2 — Formulations, pédagogie et cohérence narrative

1. **Niveau de langue CM1 / CM2** :
   - Phrases courtes, vocabulaire disciplinaire exact et défini dans la leçon/lexique.
   - Différenciation réelle entre CM1 (repères, guidage) et CM2 (dates exactes, raisonnement autonome, énigme 4 dédiée) — pas de simple copier-coller.
2. **Unicité et rigueur des réponses** :
   - Aucune question piège ni formulation où deux réponses pourraient être défendables.
   - Vérifier que le texte de `correction` ne recopie pas mot pour mot l'énoncé et qu'il justifie clairement la bonne réponse (pour les corrigés imprimés et le guide).
3. **Sujets sensibles** (`traite-colonies`, `grande-guerre`, `seconde-guerre`, etc.) :
   - Relecture humaine obligatoire avant mise en classe (marqueur `sensible` dans `production.js`).
   - Pas de violence gratuite, pas de mise en scène ludique déplacée d'atrocités, personnages de fiction (les personnes historiques réelles ne parlent jamais), pas de morale plaquée.
4. **Tests techniques obligatoires** :
   - `node outils-tests/tous.js <slug>`
   - `python outils-moteur/tester_parties.py` (mode normal + `--toutes-fausses`)
   - `bash outils-tests/verifier-isolation.sh` → `OK`.

---

## Strate 3 — Contrôle visuel des images (cohérence & anti-anachronismes)

**Avant d'importer ou de conserver une image** (générée en interne ou via API) :

1. **Grille anti-anachronismes (Histoire)** :
   - **Architecture & mobilier** : pas d'éclairage électrique/ampoules/prises avant la fin du XIXe siècle, pas de béton moderne, pas de fenêtres PVC, pas de routes asphaltées ou panneaux modernes.
   - **Vêtements & accessoires** : coiffures, lunettes, chaussures, boutons/fermetures éclair cohérents avec l'époque exacte (ex. pas de baskets, pas de montre-bracelet moderne au Moyen Âge ou sous Louis XIV, pas de casque Adrian en 1914).
   - **Objets & écrits** : pas de texte illisible/charabia IA sur les pancartes, livres, cartes ou bannières ; pas de drapeau tricolore avant 1789/1794 ; pas d'imprimerie avant Gutenberg.
2. **Grille exactitude scientifique (Sciences & Géo)** :
   - **Instruments & schémas** : thermomètre, circuit électrique, balance, boussole, organes/plantes/animaux cohérents (ex. nombre de pattes, anatomy de base, sens des ombres par rapport à la source lumineuse).
   - **Lieux réels** : ne pas substituer une image IA fantaisiste à un monument ou paysage réel identifiable quand une vraie photo libre existe.
3. **Cohérence de la collection (`CHARTE-GRAPHIQUE.md`)** :
   - Style homogène entre les 5 décors d'un même jeu et entre ses portraits.
   - **Continuité personnage** : même visage, âge, vêtements et palette pour un personnage d'une scène à l'autre.
   - **Défauts IA éliminatoires** : mains/doigts déformés, yeux asymétriques, objets flottants, texte garbled, cadrage coupé en haut de la tête.
4. **Décision** :
   - **Validée** → import via `importer-image.py` + `embarquer-donnees.py`.
   - **Rejetée** → déplacement dans `_a-supprimer/` (jamais de suppression silencieuse sans trace), correction du prompt dans `medias.csv` (en précisant explicitement les exclusions : *« sans texte, sans électricité, sans vêtement moderne »*), puis régénération.

---

## Strate 4 — Contrôle des vidéos (continuité, physique & anti-anachronismes)

**Chaque vidéo produite (transition ou bande-annonce) doit être inspectée par extraction d'images clés avant validation** :

1. **Extraction systématique de 3 à 4 photogrammes** (avec `ffmpeg` dans `_a-supprimer/controle-<date>/`) :
   - Début (`t = 0.5 s`), milieu (`t = durée / 2`), fin (`t = durée - 0.5 s`).
2. **Grille de contrôle vidéo** :
   - **Continuité avec `medias-depart/`** : le premier plan correspond exactement au décor de la salle (pas de saut de couleur, de recadrage brutal ou de changement de lieu).
   - **Stabilité temporelle** : pas de morphing absurde d'objets ou de visages, pas de personnages qui apparaissent/disparaissent, pas d'apparition soudaine d'objets anachroniques en milieu de plan (voiture, lampe moderne, texte IA déformé).
   - **Mouvement adapté à la classe** : mouvement lent et lisible (pas de tremblement violent ni de flash).
   - **Conformité technique** : MP4 H.264, 16:9, muet ou piste audio propre, poids raisonnable (< 20 Mo), sous-titres `.vtt` présents (`python outils-medias/sous-titres.py --verifier`).
3. **Décision** :
   - En cas de défaut ou d'anachronisme : rejet de la vidéo, ajustement du prompt (ou bascule vers une transition `ffmpeg` animée depuis le décor validé si la vidéo générative IA introduit trop d'hallucinations historiques).

---

## Intégration dans le rythme du pipeline

1. **Production** : création du jeu / génération d'images (interne prioritaire) / génération de vidéos (`ffmpeg` local ou API).
2. **Passe de vérification (Strates 1 → 4)** :
   - Exécution des scripts de contrôle (`audit-licences.py`, `gen-a-relire.py`, `sous-titres.py --verifier`, `tous.js`, `tester_parties.py`).
   - Inspection visuelle réelle des images et des photogrammes vidéo extraits.
   - Journalisation des rejets et corrections dans `medias.csv` / `A-VERIFIER.md`.
3. **Validation & publication** :
   - Régénération de `commun/donnees/production.js` (`python outils-docs/etat-production.py`) et `sw-fichiers.js` (`python outils-pwa/maj-hors-ligne.py`).
   - Commit propre (publication `git push` uniquement sur demande ou validation explicite de l'enseignant).
