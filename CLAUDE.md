## Images libres de droits

Pour trouver ou télécharger une image libre, utiliser le script `scripts/images.py` (Python, sans dépendance) :

- `python scripts/images.py commons "mot-clé" -n 5` : Wikimedia Commons
- `python scripts/images.py gallica "mot-clé" -n 5` : Gallica (BnF)
- `python scripts/images.py openverse "mot-clé" -n 5` : Openverse
- Ajouter `--download` pour enregistrer dans `images/` (crédits dans `images/credits.json`).

Règles : toujours afficher d'abord les résultats, vérifier la licence avant de télécharger, et citer auteur + licence + URL source à côté de chaque image utilisée (fiche, diaporama, jeu). Pour Gallica, vérifier les conditions de réutilisation du document.

## Vérification automatique des A-VERIFIER.md et publication

À chaque création ou modification d'un jeu, l'agent IA applique automatiquement le contrôle Strate 1 sans attendre de demande supplémentaire :

1. Vérifier chaque point de `<slug>/A-VERIFIER.md` avec des sources officielles en ligne (BO 2026, Insee, Légifrance, vie-publique.fr, BnF, Chemins de mémoire, MNHN, IPGP, ANSES, INRS, etc.).
2. Clore chaque point vérifié avec `✅` et la source datée, puis contrôler `node outils-tests/verifier-a-verifier.js` (objectif : `0 point ouvert`).
3. Régénérer `commun/donnees/production.js` (`python outils-docs/etat-production.py`) et exécuter les tests (`node commun/tests/test-coherence.js`, `node commun/tests/test-pages.js`).
4. Pour la publication sur GitHub (`escape-games`, sur demande de l'utilisateur), utiliser OpenSSL sous Windows afin d'éviter le blocage `schannel` sur les gros packs médias :
   `git -c http.sslbackend=openssl -c http.postBuffer=524288000 -c http.version=HTTP/1.1 push origin escape-games`
