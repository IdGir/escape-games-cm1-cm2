# R&D médias et technologies : priorité au gratuit (24/12/2026)

Note de veille pour la chaîne médias des escape games CM1/CM2. Les sources ont été consultées le **24/12/2026**. Quand un chiffre n'a pas été mesuré mais déduit, il est marqué **(estim.)**.
Cadre respecté : aucune dépense, aucun compte créé, aucune génération, aucun appel Colab. Aucune donnée d'élève n'entre dans aucune des pistes ci-dessous : on n'envoie que des décors et des textes de jeu.

## 0. Chaîne actuelle (point de départ)

| Maillon | Outil | Coût | Limite observée |
|---|---|---|---|
| Voix | Edge TTS (`outils-voix/generer_voix.py`, voix Denise, Eloise, Henri, Remy, Vivienne Neural) | 0 € | Utilise un service Microsoft sans API officielle publique : rien ne garantit qu'il reste disponible |
| Images | Agnes (clé `outils-medias/cle-agnes.txt`) | 0 € avec quota | Quota limité, 10 images par nuit |
| Vidéos | Agnes | 0 € | Délais souvent dépassés (bilan du 23/12 : `video-transition-e5`, `-e3`) |
| Vidéos (relais) | Colab Pro L4 + Wan 2.2 TI2V-5B, 30 étapes, 1280×704, 121 images (`colab-videos.py`) | ≈ 0,8 unité, soit ≈ 0,08 $ par vidéo de 5 s | ≈ 17 min par vidéo, `enable_model_cpu_offload()` |
| Repli | Zoom ffmpeg, Commons, Pexels, Pixabay, Google Flow et Vids à la main | 0 € | Ne s'automatise pas |
| Sous-titres | `outils-medias/sous-titres.py` (descriptions, .vtt) et `commun/js/media.js` (`<track>`) | 0 € | Déjà en place |
| Outil commun | `E:\IDRISS\media-hub` (NIM, Kaggle T4×2, Edge TTS, verrou anti-dépense) | 0 € | Existe, peu branché sur la fabrique de nuit |

---

## (a) Vidéo image→vidéo open source sur Colab

| Piste | Licence | Qualité | Coût sur Colab | Automatisable | Risque |
|---|---|---|---|---|---|
| **Wan 2.2 TI2V-5B**, réglage actuel (30 étapes avec CFG) | Apache 2.0 | Correcte à 720p | ≈ 0,8 unité par vidéo, sur L4 à 1,71 unité/h [S3] | Oui, déjà en place | Faible |
| **Wan 2.2 I2V-A14B + LoRA LightX2V 4 étapes** | Apache 2.0, modèle et LoRA [S1][S2] | Meilleure que le 5B. Lightning se dit « au niveau du modèle de base, parfois meilleur » [S2]. Limites connues : gros mouvements, sens des véhicules parfois inversé | A100 à 5,40 unités/h [S3]. Avec 4 étapes sans CFG, il y a environ 20 fois moins de passes [S2]. Environ 2 à 4 min par clip 480p, soit **0,2 à 0,4 unité** (estim.), plus environ 1 unité de chargement par lot (estim.) | Oui, même pipeline diffusers (`WanImageToVideoPipeline`) | Faible. Le modèle 14B pèse environ 2×28 Go en bf16. Une A100 n'est pas garantie sur Colab Pro |
| Wan 2.2 TI2V-5B distillé « Turbo », 4 étapes | **CC BY-NC-SA 4.0** [S4] | Rapide | Environ 0,1 unité (estim.) | Oui | **À éviter** : la clause SA (partage dans les mêmes conditions) toucherait la licence du dépôt public |
| FastWan 2.2 TI2V-5B, 3 étapes | Apache 2.0 [S5] | Fiche « texte→vidéo » seulement, sans exemple I2V [S5] | Très faible | Oui | Mode I2V non documenté : à tester avant de s'y fier |
| **LTX-2.x** (2.3 et 2.5) | LTX-2 Community License : gratuite sous 10 M$ de chiffre d'affaires [S6][S7] | I2V, produit aussi l'audio ; version distillée en 8 étapes [S6] | Faible (estim.) | Oui (diffusers) | Licence maison et non OSI ; clause « produit concurrent » [S7]. Acceptable pour une école, mais moins simple que l'Apache 2.0 |
| HunyuanVideo 1.5 (I2V) | Tencent Hunyuan Community License, **qui exclut l'UE, le Royaume-Uni et la Corée du Sud** [S8] | Bonne | — | — | **Interdit en France** : la licence exclut l'usage des sorties dans l'UE |
| FramePack | Code Apache 2.0, mais il s'appuie sur les poids HunyuanVideo [S9] | Bonne, tient sur 6 Go de VRAM | — | Oui | **Écarté** : il hérite de l'exclusion UE de HunyuanVideo |

**A100 ou L4 ?** Le L4 (24 Go) suffit pour le 5B. Il ne fait tourner le 14B qu'en fp8 ou GGUF, avec déchargement CPU, donc lentement. L'A100 coûte 3,2 fois plus par heure (5,40 contre 1,71 unité/h [S3]). Avec 4 étapes au lieu de 30 et sans CFG, le coût par vidéo devient pourtant **plus bas** que le réglage actuel (estim.). Cela reste à mesurer : c'est l'objet du script d'essai `outils-medias/nuit/essai-wan14b-rapide.py`.

**Accélération qui ne coûte rien sur le 5B actuel** : abaisser `steps` de 30 à 20 et la résolution à 960×544 réduit le temps de calcul de façon à peu près proportionnelle (estim.). Le gain en qualité ou en temps doit se juger à l'œil sur 2 ou 3 décors.

## (b) Images

| Modèle | Licence | Points forts | Matériel | Risque |
|---|---|---|---|---|
| **Z-Image-Turbo** (6B, Alibaba Tongyi-MAI) | **Apache 2.0** [S10] | 8 passes ; photoréaliste | Environ 16 Go, donc L4 ou Kaggle T4 avec déchargement | Faible. Ne rend du texte qu'en anglais et en chinois, ce qui est sans importance puisque les prompts excluent le texte |
| FLUX.1 [schnell] (12B) | Apache 2.0 [S11] | 4 étapes, bonne qualité | L4 en fp8 | Faible |
| FLUX.1 [dev] et FLUX.2 [klein] 9B | FLUX Non-Commercial License [S11][S12] | Très bonne qualité | — | Statut des sorties discuté : **à éviter** |
| FLUX.2 [klein] 4B | Apache 2.0 [S12] | Compact et rapide | Moins de 16 Go | Faible. Licence à revérifier sur la fiche HF avant usage [S12] |
| Qwen-Image (20B) | Apache 2.0 [S13] | Rendu du texte, retouche d'image | A100 conseillée | Faible |
| SDXL | CreativeML OpenRAIL++-M (restrictions d'usage) | Écosystème très large | T4 | Faible. C'est déjà la piste Kaggle de media-hub |

Recommandation : **Z-Image-Turbo** dans la même session Colab que les vidéos. Une fois le modèle chargé, une image coûte quelques secondes, soit moins de 0,01 unité (estim.). Cela supprime la dépendance au quota Agnes, et les images de départ des vidéos sortent du même lot.

## (c) Voix françaises de qualité

| Moteur | Licence des poids | Qualité FR | Automatisable hors ligne | Risque |
|---|---|---|---|---|
| Edge TTS (actuel) | Service Microsoft, pas une API publique documentée | Très bonne (voix neuronales Azure) | Oui, mais en ligne | Service non officiel : il peut tomber du jour au lendemain. Garder un repli local |
| **Piper** (`fr_FR` : gilles, mls, siwis, tom, upmc) [S14] | Variable selon la voix : siwis est entraînée sur un corpus CC BY [S15] | Correcte mais robotique ; tourne en temps réel sur le CPU | **Oui, 100 % local** | Faible. Bon **repli** si Edge TTS tombe |
| **Kokoro-82M** (`ff_siwis`) | Apache 2.0 ; corpus SIWIS CC BY [S16] | Une seule voix FR, notée B- par l'auteur [S16] | Oui, sur le CPU | Faible, mais une voix ne suffit pas pour des personnages |
| **Chatterbox Multilingual** (Resemble AI) | **MIT** ; français pris en charge [S17] | Très bonne, expressive, clonage à partir de quelques secondes | Oui (GPU conseillé, donc Colab) | Tatouage PerTh dans chaque sortie [S17]. Ne cloner que des voix de synthèse ou une voix adulte consentante, **jamais une voix d'élève** |
| XTTS-v2 (Coqui) | Coqui Public Model License : **non commerciale**, et Coqui a fermé en 2024 [S18] | Très bonne | Oui | Aucune licence commerciale ne peut plus être achetée : à éviter |
| F5-TTS | Code MIT, poids CC BY-NC 4.0 [S18] (source secondaire) | Très bonne | Oui | Non commercial : à éviter |
| Gemini Flash TTS | Gratuit en niveau gratuit [S19] | Très bonne | Oui (API) | Les données du niveau gratuit peuvent servir à améliorer les produits Google [S19]. N'y envoyer que les textes du jeu, aucune donnée personnelle |

Recommandation : garder Edge TTS, ajouter **Piper** en repli automatique dans `generer_voix.py`, et tester **Chatterbox** sur Colab pour 2 ou 3 personnages phares (intro et final).

## (d) Musique et bruitages libres

| Source | Licence | Automatisable | Risque pour un dépôt GitHub public |
|---|---|---|---|
| **ACE-Step 1.5** (génération de musique) | MIT d'après les fiches [S20] (pas de fichier LICENSE dans le dépôt des poids) | Oui (Colab) | Faible |
| Stable Audio Open 1.0 et Stable Audio 3 | Stability AI Community License, gratuite sous 1 M$ de chiffre d'affaires [S21] | Oui | Faible. Bon outil pour les **bruitages courts** générés |
| Sonniss GDC Bundle (licence v2.0 du 27/08/2026) | Libre de droits, sans attribution, mais **redistribution des sons isolés interdite** et entraînement d'IA interdit [S22] | Téléchargement manuel | **Moyen** : le dépôt public expose les `.mp3` en clair. À n'utiliser que mixé dans une piste d'ambiance |
| Pixabay (musique et effets) | Pixabay Content License, sans attribution ; vente « standalone » interdite [S23] | Non (pas d'API audio officielle) | Faible à moyen, même remarque |
| Freesound avec le filtre CC0, Kenney Audio (CC0) | CC0 | Oui (API Freesound avec clé) | Le plus sûr. Licence Kenney non revérifiée ce jour (page en 403) |
| Google Flow Music (media-hub, semi-manuel) | Selon les CGU Google | Non | Faible |

## (e) Sous-titres et accessibilité

- **Point fort déjà acquis** : `sous-titres.py` et `media.js` chargent un `.vtt` à côté de chaque vidéo (piste `<track>` en `fr`).
- **Gain gratuit le plus direct** : les voix étant **synthétisées à partir d'un texte connu**, aucune reconnaissance vocale n'est nécessaire. `edge_tts.Communicate` émet des événements `WordBoundary`, et sa classe `SubMaker` en tire des sous-titres horodatés au mot près. On peut écrire `<voix>.vtt` au moment même de la synthèse, sans modèle supplémentaire ni coût. Fonction de la bibliothèque `edge-tts` [S24].
- Contrôle a posteriori ou vidéo avec paroles réelles : **Whisper large-v3-turbo**, ou un affinage français de large-v3 au format CTranslate2, utilisable sur CPU avec faster-whisper [S25]. Le décodeur passe de 32 à 4 couches [S25]. Tout reste en local : **jamais d'enregistrement d'élève**.
- Audiodescription : les `.vtt` descriptifs actuels couvrent déjà les décors. On pourrait ajouter une piste `kind="descriptions"` lue par la synthèse vocale du navigateur.

## (f) Moteur web pour l'immersion

| Technique | Coût, licence | Gain | Risque sur Chromebook ou TNI |
|---|---|---|---|
| **Parallaxe CSS** (2 ou 3 calques `transform: translate3d` liés à la souris ou à l'inclinaison) | 0 €, sans dépendance | Fort pour un coût faible : donne de la profondeur aux décors fixes | Très faible : la carte graphique s'en charge, et le repli se fait via `prefers-reduced-motion` |
| Effet Ken Burns en CSS (`@keyframes` scale et translate) au lieu du zoom ffmpeg | 0 € | Supprime des Mo de vidéo : une image avec un mouvement CSS remplace un MP4 | Très faible |
| Carte de profondeur + shader WebGL (pseudo-3D à partir d'une seule image) | Three.js : licence MIT | Effet « 2,5D » saisissant | Moyen. Prévoir de tester la performance sur Chromebook et de détecter WebGL avec repli sur l'image fixe |
| Particules légères (poussière, bulles, neige) sur un `<canvas>` 2D | 0 € | Ambiance | Faible si les particules sont plafonnées (moins de 150) |
| Scène Three.js complète | MIT | Très fort | **Élevé** : poids, maintenance, accessibilité. Ce serait contraire à la simplicité d'usage recherchée |

Les cartes de profondeur se calculeraient **hors ligne** (sur Colab, avec un modèle d'estimation de profondeur sous licence Apache ou MIT, licence à vérifier au moment du choix), puis seraient livrées en `.webp` à côté du décor.

## (g) Quotas gratuits officiels

| Service | Gratuit | Limite | Données |
|---|---|---|---|
| Gemini API, niveau gratuit | Textes Flash et Flash-Lite, **TTS Flash** [S19] | Les modèles **d'image et de vidéo n'ont pas de niveau gratuit** dans l'API [S19]. Les limites sont fixées par projet et visibles dans AI Studio [S26] | Niveau gratuit « utilisé pour améliorer nos produits : oui » [S19]. Jamais de donnée d'élève |
| Hugging Face ZeroGPU | Compte gratuit 5 min/jour, PRO 40 min/jour [S27] | Trop peu pour de la vidéo | — |
| Colab Pro (déjà payé) | 100 unités par mois [S3] | L4 à 1,71 et A100 à 5,40 unités/h [S3] | Aucune donnée d'élève envoyée |
| Kaggle T4×2 (media-hub) | Environ 30 h/semaine d'après le README de media-hub (non revérifié ce jour) | T4 de 16 Go | Notebooks privés |
| NVIDIA NIM (media-hub) | Crédits d'essai | Variable | — |

## (h) Dépenses ponctuelles qui feraient un bond (pour décision, aucune n'est engagée)

| Dépense | Montant | Gain attendu |
|---|---|---|
| **Unités Colab en paiement à l'usage** | ≈ 10 $ les 100 unités [S28] | Environ 125 vidéos 5B au réglage actuel, ou **250 à 500 vidéos A14B rapides** (estim.). C'est le meilleur rapport qualité/prix |
| Colab Pro+ pendant un mois | ≈ 50 $ par mois [S29] | Plus d'unités et un accès prioritaire à l'A100. Utile seulement pour rattraper d'un coup le retard de tous les jeux |
| Veo 3.1 Fast (Gemini API) | 0,10 $/s en 720p, soit **0,50 $ par vidéo de 5 s** [S30] | Qualité haut de gamme et son inclus. 100 vidéos ≈ 50 $, soit **6 à 12 fois plus cher que Colab** pour un gain modeste sur des décors sans personnage |
| HF PRO | 9 $ par mois + 1 $ les 10 min de ZeroGPU [S27] | Faible pour ce projet |

Conclusion de la section : la seule dépense qui ferait un vrai bond serait **10 $ d'unités Colab**, et seulement après l'essai A14B. Tout le reste est soit inutile, soit nettement moins rentable.

---

## Actions recommandées (classées)

| # | Action | Gain | Mise en œuvre |
|---|---|---|---|
| 1 | **Essai A/B : Wan 2.2 I2V-A14B + LightX2V 4 étapes** contre le TI2V-5B actuel, sur 3 décors, via `outils-medias/nuit/essai-wan14b-rapide.py` (A100 si elle est disponible, sinon L4 en 480p). Si l'essai est concluant, remplacer `generer_script_une_video()` dans `colab-videos.py` | Qualité supérieure et coût par vidéo divisé par 2 à 4 (estim.) ; fin des délais Agnes | **½ journée** (essai) + **½ journée** (intégration et tests) ; environ 3 unités Colab, déjà payées |
| 2 | **Sous-titres de voix au mot près** : écrire `<voix>.vtt` avec `edge_tts.SubMaker` dans `outils-voix/generer_voix.py` | Accessibilité complète des voix, 0 € | **2 à 3 h** |
| 3 | **Images Z-Image-Turbo (Apache 2.0) dans la session Colab de nuit**, en relais d'Agnes | Plus de plafond de 10 images par nuit ; images de départ des vidéos produites dans le même lot | **1 journée** |
| 4 | **Parallaxe et Ken Burns en CSS** dans le moteur immersif (`commun/css/animations.css`), avec `prefers-reduced-motion` | Immersion visible sans aucun nouveau média ; vidéos de zoom ffmpeg plus légères | **1 journée** (moteur, tests `test-pages.js`, 1 jeu pilote) |
| 5 | **Piper en repli de voix local** si Edge TTS échoue, et une banque de bruitages **CC0 uniquement** (Freesound CC0, Kenney) | Résilience ; aucun risque de licence sur le dépôt public | **½ journée** |

À ne pas faire : HunyuanVideo et FramePack (licence exclut l'UE), les poids non commerciaux ou NC-SA (XTTS-v2, F5-TTS, TI2V-5B Turbo, FLUX dev), Veo en volume.

---

## Sources (consultées le 24/12/2026)

- [S1] LightX2V, Wan2.2-Distill-Loras (fichiers `…lightx2v_4step_1022`, Apache 2.0) : https://huggingface.co/lightx2v/Wan2.2-Distill-Loras et https://huggingface.co/lightx2v/Wan2.2-Distill-Loras/tree/main
- [S2] ModelTC, Wan2.2-Lightning (4 étapes sans CFG, ×20, Apache 2.0, TI2V-5B « à faire ») : https://github.com/ModelTC/Wan2.2-Lightning
- [S3] C. McCormick, « Colab GPUs Features & Pricing » (table du 10/03/2026 : T4 1,19, L4 1,71, A100 5,40 unités/h) : https://mccormickml.com/2024/04/23/colab-gpus-features-and-pricing/
- [S4] Wan2.2-TI2V-5B-Turbo (CC BY-NC-SA 4.0), conversion GGUF citant la source : https://huggingface.co/hum-ma/Wan2.2-TI2V-5B-Turbo-GGUF
- [S5] FastVideo, FastWan2.2-TI2V-5B-FullAttn-Diffusers (3 étapes, Apache 2.0) : https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers
- [S6] Lightricks, LTX-2.3 (I2V, audio, distillé en 8 étapes) : https://huggingface.co/Lightricks/LTX-2.3
- [S7] Lightricks, licence LTX-2 et FAQ (seuil de 10 M$, clause concurrence) : https://ltx.io/model/license et https://huggingface.co/Lightricks/LTX-2.3/blob/main/LICENSE
- [S8] Tencent, HunyuanVideo-1.5 (`extra_gated_eu_disallowed`, territoire hors UE, Royaume-Uni et Corée du Sud) : https://huggingface.co/tencent/HunyuanVideo-1.5 et https://huggingface.co/tencent/HunyuanImage-2.1/blob/main/NOTICE
- [S9] lllyasviel, FramePack : https://github.com/lllyasviel/framepack et https://stable-diffusion-art.com/framepack/
- [S10] Tongyi-MAI, Z-Image-Turbo (Apache 2.0, 8 passes, 16 Go) : https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- [S11] Black Forest Labs, licence FLUX.1 [dev] : https://huggingface.co/black-forest-labs/FLUX.1-dev/blob/main/LICENSE.md ; schnell en Apache 2.0 : https://magichour.ai/blog/flux-pro-vs-dev-vs-schnell-which-image-model-is-right-for-you
- [S12] BFL, FLUX.2 [klein] (4B Apache 2.0, 9B non commercial) : https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- [S13] Qwen, Qwen-Image (Apache 2.0, 20B, 04/08/2025) : https://huggingface.co/Qwen/Qwen-Image
- [S14] rhasspy, piper-voices `fr/fr_FR` : https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR
- [S15] Piper fr_FR-siwis-medium (CC BY 4.0, corpus SIWIS) : https://huggingface.co/Trelis/piper-fr-fr-siwis-medium
- [S16] hexgrad, Kokoro-82M VOICES.md (`ff_siwis`, note B-) : https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md
- [S17] Resemble AI, Chatterbox Multilingual (MIT, FR, tatouage PerTh) : https://huggingface.co/ResembleAI/chatterbox/blob/main/README.md et https://www.resemble.ai/learn/models/chatterbox-multilingual
- [S18] Coqui XTTS-v2, licence CPML : https://huggingface.co/coqui/XTTS-v2/commits/v2.0.3/LICENSE.txt ; synthèse XTTS et F5-TTS : https://localaimaster.com/blog/xtts-coqui-commercial-license
- [S19] Google AI Studio, tarifs de l'API Gemini (niveau gratuit, image et vidéo « Not available », TTS gratuit, ligne « Used to improve our products ») : https://aistudio.google.com/docs/pricing
- [S20] ACE-Step 1.5 : https://github.com/ACE-Step/ACE-Step-1.5 et https://arxiv.org/abs/2602.00744
- [S21] Stability AI, Stable Audio Open 1.0 : https://huggingface.co/stabilityai/stable-audio-open-1.0 ; Stable Audio 3 : https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models
- [S22] Sonniss, GDC Bundle License v2.0 (27/08/2026) : https://sonniss.com/gdc-bundle-license/
- [S23] Pixabay, résumé de la Content License : https://pixabay.com/service/license-summary/
- [S24] edge-tts (`SubMaker`, `WordBoundary`) : https://github.com/rany2/edge-tts
- [S25] OpenAI, whisper-large-v3-turbo : https://huggingface.co/openai/whisper-large-v3-turbo ; affinage FR : https://huggingface.co/bofenghuang/whisper-large-v3-french
- [S26] Google, limites de débit de l'API Gemini : https://ai.google.dev/gemini-api/docs/rate-limits
- [S27] Hugging Face, ZeroGPU (2, 5 et 40 min/jour ; 1 $ les 10 min au-delà) : https://huggingface.co/docs/hub/spaces-zerogpu
- [S28] TechCrunch, unités Colab en paiement à l'usage (9,99 $ les 100) : https://techcrunch.com/?p=2413575
- [S29] Article de 09/2026 sur les forfaits Colab (Pro 9,99 $, Pro+ 49,99 $) : https://pasqualepillitteri.it/fr/news/17595/colab-forfaits-google-ai
- [S30] Prix de Veo 3.1 Fast (0,10 $/s en 720p, relevé sur la page Google le 11/09/2026) : https://benchlm.ai/media-pricing/veo et https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/

Limites de cette note : les temps A14B, A100 et Z-Image sur Colab sont des **estimations** à confirmer par l'action 1. Les prix Colab en euros n'ont pas été trouvés sur une page officielle française. Les licences de Kenney et de Kaggle n'ont pas été revérifiées ce jour.
