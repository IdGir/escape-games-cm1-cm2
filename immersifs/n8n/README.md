# Workflows n8n sur TrueNAS — Escape Games CM1/CM2

Trois workflows prêts à importer dans votre instance n8n (`http://192.168.1.55:30109`), fonctionnant **100 % via GitHub + e-mail** (rien à configurer sur les volumes TrueNAS, aucune clé d'API en dur dans les fichiers).

| Fichier | Rôle | Horaire (Europe/Paris) |
|---|---|---|
| `00-alerte-erreur-eg.json` | Workflow global d'alerte en cas d'erreur d'un workflow planifié | Sur erreur |
| `01-bilan-matinal-eg.json` | Lit `production.js` et `derniere-nuit.json` sur GitHub, envoie le bilan qualité + top 5 prioritaire par e-mail | Tous les jours à **7 h 30** |
| `02-fabrique-nuit-video-agnes.json` | Repère le jeu prioritaire sans vidéos, lance jusqu'à 5 vidéos gratuites `agnes-video-2.5-flash` (720P) depuis les `medias-depart/` publiés sur GitHub, puis envoie les URLs par e-mail pour import + contrôle Strate 4 | Tous les soirs à **23 h 00** |

## Mise en service (4 minutes dans l'interface n8n)

1. **Créer les 2 identifiants dans n8n** (*Credentials → Add credential*) :
   - **SMTP** (`SMTP Escape Games`) : serveur SMTP de votre messagerie (pour Gmail : `smtp.gmail.com`, port `465` SSL, avec un *mot de passe d'application* Google).
   - **HTTP Bearer Auth** (`Agnes AI Bearer`) : coller la clé contenue dans `outils-medias/cle-agnes.txt` (jamais dans les fichiers JSON).
2. **Importer les 3 fichiers JSON** (*Workflows → Add workflow → menu `⋯` → Import from File*).
3. **Vérifier les 2 réglages dans chaque workflow** :
   - Remplacer `fromEmail` et `toEmail` (`votre.email@exemple.fr`) par votre adresse e-mail, et sélectionner votre credential **SMTP** dans les nœuds e-mail.
   - Dans `02-fabrique-nuit-video-agnes.json`, sélectionner votre credential **Agnes AI Bearer** dans les deux nœuds Agnes.
   - Dans *Settings* des workflows `01` et `02`, choisir `Alerter en cas d'erreur Escape Games` comme **Error Workflow** (après l'avoir publié).
4. **Tester puis activer** : cliquer sur **Test workflow** sur `01-bilan-matinal-eg.json`, vérifier la réception de l'e-mail, puis passer les interrupteurs sur **Active**.

> **Note** : si vous désactivez la tâche Windows (`outils-medias\nuit\desinstaller-nuit.bat`), pensez à pousser sur GitHub (`git push origin escape-games`) les `medias-depart/` des nouveaux jeux afin que n8n puisse les lire sur GitHub. Dès que votre connexion MCP n8n (`192.168.1.55:30109`) sera de nouveau joignable, je pourrai aussi les déployer, les valider et les faire évoluer directement via MCP.
