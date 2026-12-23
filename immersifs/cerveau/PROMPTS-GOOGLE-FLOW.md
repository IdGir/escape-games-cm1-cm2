# Prompts Google Flow — Le Labo des illusions

Ces prompts produisent les images du jeu `immersifs/cerveau/`. Les décors servent aussi de **premières images des vidéos** (Agnes).

## Mode d'emploi

1. Dans Google Flow, choisir **Images** (Imagen), format **16:9** pour les décors et **3:4** (ou 9:16 recadré) pour les portraits ; 4 variantes par prompt, choisir la meilleure.
2. Commencer par la **charte** ci-dessous : l'ajouter à la fin de chaque prompt (ou la coller dans les ingrédients de style).
3. Les prompts sont en français. Si le rendu est faible, les traduire en anglais en gardant la structure.
4. Vérifier chaque image : **les quatre objets numérotés sont bien visibles et séparés**, le **bas de l'image est calme** (la plaque de dialogue le recouvre), **aucun texte** dans l'image, **aucune personne réelle**.
5. Déposer les fichiers : `python outils/medias/importer-image.py <fichier> --decor <id>` (ou `--portrait <id>`) ; ajouter `--depart <vidéo>` pour qu'un décor serve aussi de départ de vidéo.
6. Renseigner la source (« Google Flow, Imagen ») et la licence dans les crédits : `--source "Google Flow" --licence "…"`.

## Charte (à ajouter à chaque prompt)

> Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. De nos jours, un laboratoire de sciences du cerveau ouvert au public, le Labo des illusions : salle d'anatomie avec un modèle en plastique, labo des sens, galerie d'illusions, salle sombre du projecteur, salle des souvenirs. Aucun hôpital, aucune chirurgie, aucun vrai cerveau, aucune personne réelle, aucun enfant en danger. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
>
> Éviter : texte, lettres, chiffres, logo, filigrane, signature, interface, cadre, mains déformées, doigts en trop, visage déformé, flou, personne réelle ou célébrité, peinture, illustration, dessin, rendu 3D, aspect plastique, style dessin animé, violence, sang.

Règles de composition communes aux décors : plan large 16:9 ; **aucun personnage au premier plan** ; les quatre objets d'énigme sont éclairés et bien lisibles, placés aux endroits indiqués (zones du moteur : repères en pourcentage de l'image) ; le **quart inférieur** reste sombre ou dégagé pour la plaque de dialogue ; pas de texte lisible (les livres, cartes et écrans montrent des motifs, pas de mots).

## Décors (16:9, 1920 × 1080)

### 1. La salle d'anatomie — `anatomie`

**Lieu** : La salle d'anatomie du Labo des illusions. Un grand modèle de tête en plastique ouvert sur le cerveau, un schéma de profil sans étiquettes, un tableau des fonctions, une boîte à idées et des casques de vélo alignés sur une étagère.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le schéma de la tête** — Un grand schéma de la tête vue de profil, accroché au mur, avec des étiquettes tombées au sol. (énigme e1-1)
- en haut au centre : **Le tableau des fonctions** — Un tableau blanc avec deux colonnes de cartes aimantées mélangées. (énigme e1-2)
- en haut à droite : **La boîte à idées** — Une boîte en carton remplie de petits papiers laissés par les visiteurs du labo. (énigme e1-3)
- au centre : **L'étagère des casques** — Une étagère de casques de vélo et de roller, avec une fiche d'examen posée dessus. (énigme e1-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle d'anatomie du Labo des illusions. Un grand modèle de tête en plastique ouvert sur le cerveau, un schéma de profil sans étiquettes, un tableau des fonctions, une boîte à idées et des casques de vélo alignés sur une étagère. Quatre objets bien éclairés, nettement séparés et lisibles : Le schéma de la tête (en haut à gauche); Le tableau des fonctions (en haut au centre); La boîte à idées (en haut à droite); L'étagère des casques (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
```

### 2. Le labo des sens — `sens`

**Lieu** : Le labo des sens, avec ses stations d'expériences. Cinq stations d'expériences : une boîte noire avec une lampe, une cloche, des tissus à toucher, des petits pots à sentir et des gobelets à goûter ; au mur, un grand schéma du chemin d'un message.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Les boîtes d'expériences** — Cinq boîtes ouvertes sur une table : une lampe, une cloche, un tissu, un pot à sentir, un gobelet à goûter. (énigme e2-1)
- en haut au centre : **Le schéma du message** — Un grand panneau mural montrant le chemin d'un message, avec des cases vides. (énigme e2-2)
- en haut à droite : **Le carnet d'expérience** — Un carnet ouvert sur un pupitre, avec une tache d'encre au milieu de la page. (énigme e2-3)
- au centre : **Le sas du labo des sens** — Une porte vitrée avec un petit écran de questions. (énigme e2-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le labo des sens, avec ses stations d'expériences. Cinq stations d'expériences : une boîte noire avec une lampe, une cloche, des tissus à toucher, des petits pots à sentir et des gobelets à goûter ; au mur, un grand schéma du chemin d'un message. Quatre objets bien éclairés, nettement séparés et lisibles : Les boîtes d'expériences (en haut à gauche); Le schéma du message (en haut au centre); Le carnet d'expérience (en haut à droite); Le sas du labo des sens (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
```

### 3. La galerie des illusions — `illusions`

**Lieu** : La galerie des illusions du labo. Une longue galerie aux murs couverts de figures étranges, deux traits à mesurer sur un tableau, une règle géante, trois bassines d'eau, un vieux projecteur de cinéma et un rideau noir.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le tableau des deux traits** — Un tableau avec deux traits terminés par des flèches et une règle accrochée dessous. (énigme e3-1)
- en haut au centre : **Les panneaux de la galerie** — Deux grands panneaux vides et une pile de cartes posées au pied. (énigme e3-2)
- en haut à droite : **Les cartes de Malik** — Une rangée de cartes posées sur un pupitre, sous une loupe. (énigme e3-3)
- au centre : **Le rideau noir** — Un rideau noir au bout de la galerie, devant lequel attend un pupitre de questions. (énigme e3-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La galerie des illusions du labo. Une longue galerie aux murs couverts de figures étranges, deux traits à mesurer sur un tableau, une règle géante, trois bassines d'eau, un vieux projecteur de cinéma et un rideau noir. Quatre objets bien éclairés, nettement séparés et lisibles : Le tableau des deux traits (en haut à gauche); Les panneaux de la galerie (en haut au centre); Les cartes de Malik (en haut à droite); Le rideau noir (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
```

### 4. La salle du projecteur — `attention`

**Lieu** : La salle du projecteur, consacrée à l'attention. Une salle sombre traversée par le faisceau d'un projecteur, un bureau bien rangé d'un côté et un bureau encombré de l'autre, un écran éteint, un cadenas à chiffres et des cartes à ranger.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le panneau des expériences** — Un panneau illustré racontant des expériences célèbres sur l'attention. (énigme e4-1)
- en haut au centre : **Les deux bureaux** — Un bureau rangé et un bureau encombré, face à face, avec des cartes entre les deux. (énigme e4-2)
- en haut à droite : **Le cadenas à chiffres** — Un cadenas à molettes posé sur une feuille couverte de mots. (énigme e4-3)
- au centre : **Le tiroir des conseils** — Un tiroir ouvert rempli de fiches de conseils. (énigme e4-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle du projecteur, consacrée à l'attention. Une salle sombre traversée par le faisceau d'un projecteur, un bureau bien rangé d'un côté et un bureau encombré de l'autre, un écran éteint, un cadenas à chiffres et des cartes à ranger. Quatre objets bien éclairés, nettement séparés et lisibles : Le panneau des expériences (en haut à gauche); Les deux bureaux (en haut au centre); Le cadenas à chiffres (en haut à droite); Le tiroir des conseils (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
```

### 5. La salle des souvenirs — `memoire`

**Lieu** : La salle des souvenirs, où se trouve le coffre du labo. Une salle chaleureuse avec des étagères de boîtes étiquetées, un tableau de cartes à retourner, un calendrier de révisions, un coin repos avec un coussin et, au fond, le grand coffre du labo à cinq symboles.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le calendrier de révisions** — Un grand calendrier avec des cartes d'étapes à épingler. (énigme e5-1)
- en haut au centre : **Le jeu de cartes** — Un tableau de cartes à retourner, deux par deux. (énigme e5-2)
- en haut à droite : **Le coffre du labo** — Un grand coffre à cinq symboles, au fond de la salle. (énigme e5-3)
- au centre : **Le coin repos** — Un coin repos avec un coussin et une lampe douce. (énigme e5-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle des souvenirs, où se trouve le coffre du labo. Une salle chaleureuse avec des étagères de boîtes étiquetées, un tableau de cartes à retourner, un calendrier de révisions, un coin repos avec un coussin et, au fond, le grand coffre du labo à cinq symboles. Quatre objets bien éclairés, nettement séparés et lisibles : Le calendrier de révisions (en haut à gauche); Le jeu de cartes (en haut au centre); Le coffre du labo (en haut à droite); Le coin repos (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #231838 et #4b3478, lumières et accents #d9a441, #f6ecda, touches #e4dcf0.
```

## Portraits (3:4, 1200 × 1600)

Un portrait par personnage, **personnage inventé, jamais une personne réelle**. Buste, regard vers le spectateur, fond sobre dans les couleurs du jeu, éclairage doux. Une fois le portrait choisi, le **réutiliser comme image de départ** de la vidéo du personnage (« au repos » puis « parle »).

### Inès — `ines`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Chercheuse en neurosciences, directrice du Labo des illusions, genre : femme, cheveux longs, porte des lunettes, expression : chercheuse passionnée et rassurante, qui accueille les apprentis avec humour et donne envie d'expérimenter. Tenue en rapport avec son rôle (Chercheuse en neurosciences, directrice du Labo des illusions). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

### Hugo — `hugo`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Professeur du labo, spécialiste d'anatomie, genre : homme, cheveux courts, porte des lunettes, expression : professeur calme et précis, qui aime les schémas bien légendés et chasse les idées fausses avec bienveillance. Tenue en rapport avec son rôle (Professeur du labo, spécialiste d'anatomie). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

### Nora — `nora`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Ingénieure du labo des sens, genre : femme, cheveux courts, expression : ingénieure vive et pratique, fière de ses stations d'expériences, qui explique en montrant. Tenue en rapport avec son rôle (Ingénieure du labo des sens). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

### Malik — `malik`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Médiateur scientifique de la galerie des illusions, genre : homme, cheveux courts, expression : médiateur scientifique joueur et malicieux, qui adore se faire piéger par ses propres illusions et invite à vérifier. Tenue en rapport avec son rôle (Médiateur scientifique de la galerie des illusions). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

### Jade — `jade`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Psychologue scolaire, conseillère du labo, genre : femme, cheveux longs, expression : psychologue scolaire douce et posée, qui donne des conseils concrets sans jamais juger personne. Tenue en rapport avec son rôle (Psychologue scolaire, conseillère du labo). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

### Tom — `tom`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Élève volontaire du labo, en CM2, genre : homme, cheveux courts, expression : élève de cm2 enthousiaste et complice, qui partage ses astuces de mémoire comme des secrets de champion. Tenue en rapport avec son rôle (Élève volontaire du labo, en CM2). Photographie photoréaliste de cinéma, objectif 35 mm, laboratoire de sciences moderne et chaleureux consacré au cerveau et aux illusions, tons violet, rose poudré et bois clair, lumière douce et mystérieuse, aucune inscription lisible, grain fin.
```

## Vidéos (Agnes, à partir des images)

Image de départ = le décor correspondant (importé avec `--depart`). Ordre : lancer `produire.py --types video --id <vidéo> --max-videos 1 --depart-decor <décor>`. Prompt de mouvement (court, calme, sans texte) :

- `transition-e1` (départ : `anatomie`) : « Lent travelling avant dans La salle d'anatomie du Labo des illusions. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e2` (départ : `sens`) : « Lent travelling avant dans Le labo des sens, avec ses stations d'expériences. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e3` (départ : `illusions`) : « Lent travelling avant dans La galerie des illusions du labo. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e4` (départ : `attention`) : « Lent travelling avant dans La salle du projecteur, consacrée à l'attention. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e5` (départ : `memoire`) : « Lent travelling avant dans La salle des souvenirs, où se trouve le coffre du labo. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `fin-e<N>` : même départ que `transition-e<N>`, mouvement plus lumineux (« la lumière s'intensifie, tout s'apaise »).
- `intro` et `fin` : plan d'ensemble du lieu principal ; « lent mouvement de caméra vers le lieu clé, lumière du début de l'histoire » ; pour `fin`, la lumière revient.
- Portraits « parle » : départ = première image de la vidéo au repos ; « le personnage parle calmement, léger mouvement de tête, clignement des yeux ». Durée 5 s, 24 images/s.

## Ambiances et musiques (fichiers libres de droits)

Le moteur joue des fichiers mp3 s'ils existent, sinon l'ambiance synthétisée. Sources libres conseillées : Pixabay (sons et musiques), Freesound (CC0 ou CC BY), Free Music Archive, Incompetech (CC BY), YouTube Audio Library. Vérifier la licence, noter auteur + licence + URL dans `assets/audio/CREDITS-audio.md`. Boucles d'ambiance : 30 à 90 s, sans début ni fin marqués. Musiques : instrumentales, sans voix, 20 à 60 s (elles se coupent en fondu à la fin de la cinématique).

| Fichier à déposer | Rôle | Mots-clés de recherche |
|---|---|---|
| `assets/audio/ambiances/anatomie.mp3` | Ambiance de la salle 1 (boucle, discrète) | ambiance sonore « La salle d'anatomie du Labo des illusions », sans voix ni musique |
| `assets/audio/ambiances/sens.mp3` | Ambiance de la salle 2 (boucle, discrète) | ambiance sonore « Le labo des sens, avec ses stations d'expériences », sans voix ni musique |
| `assets/audio/ambiances/illusions.mp3` | Ambiance de la salle 3 (boucle, discrète) | ambiance sonore « La galerie des illusions du labo », sans voix ni musique |
| `assets/audio/ambiances/attention.mp3` | Ambiance de la salle 4 (boucle, discrète) | ambiance sonore « La salle du projecteur, consacrée à l'attention », sans voix ni musique |
| `assets/audio/ambiances/memoire.mp3` | Ambiance de la salle 5 (boucle, discrète) | ambiance sonore « La salle des souvenirs, où se trouve le coffre du labo », sans voix ni musique |
| `assets/audio/musiques/intro.mp3` | Cinématique d'ouverture | musique instrumentale de cinéma, mystérieuse, qui s'installe |
| `assets/audio/musiques/transition.mp3` | Toutes les transitions entre salles (ou un fichier `transition-e<N>.mp3` par salle) | musique instrumentale douce, en avancée, curieuse |
| `assets/audio/musiques/fin-salle.mp3` | Fins de salle (ou `fin-e<N>.mp3`) | courte musique de réussite, lumineuse et apaisée |
| `assets/audio/musiques/fin.mp3` | Cinématique finale | musique instrumentale de conclusion, triomphante puis calme |

Réglages des élèves : « Sons et ambiances » (déjà présent) ; volumes par défaut 0,35 (ambiance) et 0,5 (musique), modifiables avec `VML.reglage("volumeAmbiance")` et `VML.reglage("volumeMusique")`.
