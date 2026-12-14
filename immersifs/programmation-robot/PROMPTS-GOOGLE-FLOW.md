# Prompts Google Flow — Le Robot de l'atelier

Ces prompts produisent les images du jeu `immersifs/programmation-robot/`. Les décors servent aussi de **premières images des vidéos** (Agnes).

## Mode d'emploi

1. Dans Google Flow, choisir **Images** (Imagen), format **16:9** pour les décors et **3:4** (ou 9:16 recadré) pour les portraits ; 4 variantes par prompt, choisir la meilleure.
2. Commencer par la **charte** ci-dessous : l'ajouter à la fin de chaque prompt (ou la coller dans les ingrédients de style).
3. Les prompts sont en français. Si le rendu est faible, les traduire en anglais en gardant la structure.
4. Vérifier chaque image : **les quatre objets numérotés sont bien visibles et séparés**, le **bas de l'image est calme** (la plaque de dialogue le recouvre), **aucun texte** dans l'image, **aucune personne réelle**.
5. Déposer les fichiers : `python outils/medias/importer-image.py <fichier> --decor <id>` (ou `--portrait <id>`) ; ajouter `--depart <vidéo>` pour qu'un décor serve aussi de départ de vidéo.
6. Renseigner la source (« Google Flow, Imagen ») et la licence dans les crédits : `--source "Google Flow" --licence "…"`.

## Charte (à ajouter à chaque prompt)

> Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Aujourd'hui, dans un atelier de robotique : le tableau des consignes, l'entrepôt au sol quadrillé, le coin du club de code, le hall des capteurs et la porte de sortie. Boulon est un petit robot d'atelier sur roues, amical, jamais menaçant. Aucune personne réelle, aucune marque. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
>
> Éviter : texte, lettres, chiffres, logo, filigrane, signature, interface, cadre, mains déformées, doigts en trop, visage déformé, flou, personne réelle ou célébrité, peinture, illustration, dessin, rendu 3D, aspect plastique, style dessin animé, violence, sang.

Règles de composition communes aux décors : plan large 16:9 ; **aucun personnage au premier plan** ; les quatre objets d'énigme sont éclairés et bien lisibles, placés aux endroits indiqués (zones du moteur : repères en pourcentage de l'image) ; le **quart inférieur** reste sombre ou dégagé pour la plaque de dialogue ; pas de texte lisible (les livres, cartes et écrans montrent des motifs, pas de mots).

## Décors (16:9, 1920 × 1080)

### 1. Le tableau des consignes — `tableau`

**Lieu** : L'atelier de robotique, devant le grand tableau des consignes. Un atelier clair, un grand tableau blanc couvert d'étiquettes d'instructions, un établi avec des boîtes de vis, une clé posée sur un tabouret et Boulon immobile, sa lumière clignotante en attente.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le tableau des consignes** — Un grand tableau blanc où les étiquettes d'instructions ont glissé. (énigme e1-1)
- en haut au centre : **Le message du jour** — Une feuille punaisée près du tableau, avec une demande écrite à la main. (énigme e1-2)
- en haut à droite : **Le cahier de l'apprenti** — Un cahier ouvert sur l'établi, couvert d'idées sur les robots. (énigme e1-3)
- au centre : **La boîte à quiz** — Une petite boîte de cartes-questions posée sur le bureau de Maëlle. (énigme e1-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : L'atelier de robotique, devant le grand tableau des consignes. Un atelier clair, un grand tableau blanc couvert d'étiquettes d'instructions, un établi avec des boîtes de vis, une clé posée sur un tabouret et Boulon immobile, sa lumière clignotante en attente. Quatre objets bien éclairés, nettement séparés et lisibles : Le tableau des consignes (en haut à gauche); Le message du jour (en haut au centre); Le cahier de l'apprenti (en haut à droite); La boîte à quiz (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
```

### 2. L'entrepôt quadrillé — `entrepot`

**Lieu** : L'entrepôt de l'atelier, au sol peint en quadrillage. Un grand entrepôt au sol peint de cases numérotées, des caisses en bois empilées, un chariot fermé par un cadenas, une borne de recharge et une tablette de maintenance sur un pupitre.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **La tablette de maintenance** — Une tablette sur un pupitre, qui affiche les programmes testés par Karim. (énigme e2-1)
- en haut au centre : **La pièce de rechange** — Une pièce brillante coincée entre deux piles de caisses. (énigme e2-2)
- en haut à droite : **Le programme effacé** — Une fiche de programme dont plusieurs mots ont été effacés par l'eau. (énigme e2-3)
- au centre : **Le chariot cadenassé** — Un chariot de livraison fermé par un cadenas à lettres et à chiffres. (énigme e2-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : L'entrepôt de l'atelier, au sol peint en quadrillage. Un grand entrepôt au sol peint de cases numérotées, des caisses en bois empilées, un chariot fermé par un cadenas, une borne de recharge et une tablette de maintenance sur un pupitre. Quatre objets bien éclairés, nettement séparés et lisibles : La tablette de maintenance (en haut à gauche); La pièce de rechange (en haut au centre); Le programme effacé (en haut à droite); Le chariot cadenassé (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
```

### 3. Le coin des jeux — `club`

**Lieu** : Le coin du club de code, au fond de l'atelier. Un coin chaleureux avec des ordinateurs, un écran où un lutin attend sur un quadrillage, des cartes-instructions en carton étalées sur la table et un tapis quadrillé au sol.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **L'écran du jeu** — Un écran où le lutin du jeu de Lou attend sur un quadrillage. (énigme e3-1)
- en haut au centre : **Le carnet de Lou** — Un carnet à spirale où Lou note ses astuces de programmeuse. (énigme e3-2)
- en haut à droite : **Les cartes-instructions** — Des cartes en carton étalées sur la table, en paires à reconstituer. (énigme e3-3)
- au centre : **Le tapis quadrillé** — Un tapis au sol où le lutin du jeu doit faire le tour d'un carré. (énigme e3-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le coin du club de code, au fond de l'atelier. Un coin chaleureux avec des ordinateurs, un écran où un lutin attend sur un quadrillage, des cartes-instructions en carton étalées sur la table et un tapis quadrillé au sol. Quatre objets bien éclairés, nettement séparés et lisibles : L'écran du jeu (en haut à gauche); Le carnet de Lou (en haut au centre); Les cartes-instructions (en haut à droite); Le tapis quadrillé (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
```

### 4. Le hall des capteurs — `hall`

**Lieu** : Le hall d'entrée de l'atelier, plein d'objets automatiques. Un hall vitré avec une porte automatique, un aspirateur robot qui tourne au sol, une lampe qui s'allume dans un coin sombre, un établi d'électronique avec des capteurs alignés et un portail visible par la fenêtre.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **L'établi des capteurs** — Un établi d'électronique où des capteurs sont alignés à côté d'objets automatiques. (énigme e4-1)
- en haut au centre : **Le capteur de Boulon** — Le petit capteur de distance fixé à l'avant de Boulon. (énigme e4-2)
- en haut à droite : **La vitrine du hall** — Une vitrine où Samuel expose des objets de tous les jours. (énigme e4-3)
- au centre : **Le portail automatique** — Le portail de l'atelier, avec sa cellule et son petit faisceau invisible. (énigme e4-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le hall d'entrée de l'atelier, plein d'objets automatiques. Un hall vitré avec une porte automatique, un aspirateur robot qui tourne au sol, une lampe qui s'allume dans un coin sombre, un établi d'électronique avec des capteurs alignés et un portail visible par la fenêtre. Quatre objets bien éclairés, nettement séparés et lisibles : L'établi des capteurs (en haut à gauche); Le capteur de Boulon (en haut au centre); La vitrine du hall (en haut à droite); Le portail automatique (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
```

### 5. La porte de l'atelier — `porte`

**Lieu** : Le labyrinthe de caisses devant la grande porte de l'atelier. Devant une grande porte métallique fermée, des caisses forment un petit labyrinthe sur le sol quadrillé ; un panneau de commande à clavier est fixé au mur et Boulon attend, ses yeux lumineux tournés vers la sortie.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le journal de bord de Boulon** — L'écran du dos de Boulon, qui affiche son dernier programme. (énigme e5-1)
- en haut au centre : **Le carnet de débogage** — Un petit carnet aimanté sur le flanc de Boulon. (énigme e5-2)
- en haut à droite : **Le labyrinthe de caisses** — Des caisses qui forment un petit labyrinthe devant la grande porte. (énigme e5-3)
- au centre : **Le clavier de la porte** — Un clavier fixé au mur, à côté de la grande porte métallique. (énigme e5-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le labyrinthe de caisses devant la grande porte de l'atelier. Devant une grande porte métallique fermée, des caisses forment un petit labyrinthe sur le sol quadrillé ; un panneau de commande à clavier est fixé au mur et Boulon attend, ses yeux lumineux tournés vers la sortie. Quatre objets bien éclairés, nettement séparés et lisibles : Le journal de bord de Boulon (en haut à gauche); Le carnet de débogage (en haut au centre); Le labyrinthe de caisses (en haut à droite); Le clavier de la porte (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16303f et #2b6c8f, lumières et accents #e07a2e, #f7e7d4, touches #d6ecf5.
```

## Portraits (3:4, 1200 × 1600)

Un portrait par personnage, **personnage inventé, jamais une personne réelle**. Buste, regard vers le spectateur, fond sobre dans les couleurs du jeu, éclairage doux. Une fois le portrait choisi, le **réutiliser comme image de départ** de la vidéo du personnage (« au repos » puis « parle »).

### Maëlle — `maelle`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Roboticienne, responsable de l'atelier, genre : femme, cheveux longs, porte des lunettes, expression : roboticienne enthousiaste et précise, qui aime expliquer avec des exemples concrets. Tenue en rapport avec son rôle (Roboticienne, responsable de l'atelier). Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.
```

### Karim — `karim`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Technicien de maintenance de l'entrepôt, genre : homme, cheveux courts, expression : technicien de maintenance pratique et blagueur, qui vérifie toujours tout à la main. Tenue en rapport avec son rôle (Technicien de maintenance de l'entrepôt). Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.
```

### Lou — `lou`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Élève de CM2 qui programme un jeu vidéo au club de code, genre : femme, cheveux courts, expression : élève de cm2 passionnée de jeux vidéo, spontanée et fière de ses astuces. Tenue en rapport avec son rôle (Élève de CM2 qui programme un jeu vidéo au club de code). Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.
```

### Samuel — `samuel`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Ingénieur en automatismes, spécialiste des capteurs, genre : homme, cheveux courts, porte des lunettes, expression : ingénieur calme et méthodique, qui aime démonter les objets pour comprendre. Tenue en rapport avec son rôle (Ingénieur en automatismes, spécialiste des capteurs). Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.
```

### Boulon — `boulon`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Le robot de l'atelier, genre : homme, cheveux courts, expression : robot poli et un peu maladroit, qui parle par phrases courtes et ponctue de « bip ». Tenue en rapport avec son rôle (Le robot de l'atelier). Photographie photoréaliste de cinéma, objectif 35 mm, atelier de robotique moderne et lumineux, couleurs vives (bleu, orange, gris clair), lumière naturelle douce et néons discrets, ambiance accueillante et ludique, aucune inscription lisible, grain fin.
```

## Vidéos (Agnes, à partir des images)

Image de départ = le décor correspondant (importé avec `--depart`). Ordre : lancer `produire.py --types video --id <vidéo> --max-videos 1 --depart-decor <décor>`. Prompt de mouvement (court, calme, sans texte) :

- `transition-e1` (départ : `tableau`) : « Lent travelling avant dans L'atelier de robotique, devant le grand tableau des consignes. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e2` (départ : `entrepot`) : « Lent travelling avant dans L'entrepôt de l'atelier, au sol peint en quadrillage. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e3` (départ : `club`) : « Lent travelling avant dans Le coin du club de code, au fond de l'atelier. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e4` (départ : `hall`) : « Lent travelling avant dans Le hall d'entrée de l'atelier, plein d'objets automatiques. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e5` (départ : `porte`) : « Lent travelling avant dans Le labyrinthe de caisses devant la grande porte de l'atelier. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `fin-e<N>` : même départ que `transition-e<N>`, mouvement plus lumineux (« la lumière s'intensifie, tout s'apaise »).
- `intro` et `fin` : plan d'ensemble du lieu principal ; « lent mouvement de caméra vers le lieu clé, lumière du début de l'histoire » ; pour `fin`, la lumière revient.
- Portraits « parle » : départ = première image de la vidéo au repos ; « le personnage parle calmement, léger mouvement de tête, clignement des yeux ». Durée 5 s, 24 images/s.

## Ambiances et musiques (fichiers libres de droits)

Le moteur joue des fichiers mp3 s'ils existent, sinon l'ambiance synthétisée. Sources libres conseillées : Pixabay (sons et musiques), Freesound (CC0 ou CC BY), Free Music Archive, Incompetech (CC BY), YouTube Audio Library. Vérifier la licence, noter auteur + licence + URL dans `assets/audio/CREDITS-audio.md`. Boucles d'ambiance : 30 à 90 s, sans début ni fin marqués. Musiques : instrumentales, sans voix, 20 à 60 s (elles se coupent en fondu à la fin de la cinématique).

| Fichier à déposer | Rôle | Mots-clés de recherche |
|---|---|---|
| `assets/audio/ambiances/tableau.mp3` | Ambiance de la salle 1 (boucle, discrète) | ambiance sonore « L'atelier de robotique, devant le grand tableau des consignes », sans voix ni musique |
| `assets/audio/ambiances/entrepot.mp3` | Ambiance de la salle 2 (boucle, discrète) | ambiance sonore « L'entrepôt de l'atelier, au sol peint en quadrillage », sans voix ni musique |
| `assets/audio/ambiances/club.mp3` | Ambiance de la salle 3 (boucle, discrète) | ambiance sonore « Le coin du club de code, au fond de l'atelier », sans voix ni musique |
| `assets/audio/ambiances/hall.mp3` | Ambiance de la salle 4 (boucle, discrète) | ambiance sonore « Le hall d'entrée de l'atelier, plein d'objets automatiques », sans voix ni musique |
| `assets/audio/ambiances/porte.mp3` | Ambiance de la salle 5 (boucle, discrète) | ambiance sonore « Le labyrinthe de caisses devant la grande porte de l'atelier », sans voix ni musique |
| `assets/audio/musiques/intro.mp3` | Cinématique d'ouverture | musique instrumentale de cinéma, mystérieuse, qui s'installe |
| `assets/audio/musiques/transition.mp3` | Toutes les transitions entre salles (ou un fichier `transition-e<N>.mp3` par salle) | musique instrumentale douce, en avancée, curieuse |
| `assets/audio/musiques/fin-salle.mp3` | Fins de salle (ou `fin-e<N>.mp3`) | courte musique de réussite, lumineuse et apaisée |
| `assets/audio/musiques/fin.mp3` | Cinématique finale | musique instrumentale de conclusion, triomphante puis calme |

Réglages des élèves : « Sons et ambiances » (déjà présent) ; volumes par défaut 0,35 (ambiance) et 0,5 (musique), modifiables avec `VML.reglage("volumeAmbiance")` et `VML.reglage("volumeMusique")`.
