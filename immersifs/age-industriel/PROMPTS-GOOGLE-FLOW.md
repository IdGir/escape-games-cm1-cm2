# Prompts Google Flow — L'Exposition universelle

Ces prompts produisent les images du jeu `immersifs/age-industriel/`. Les décors servent aussi de **premières images des vidéos** (Agnes).

## Mode d'emploi

1. Dans Google Flow, choisir **Images** (Imagen), format **16:9** pour les décors et **3:4** (ou 9:16 recadré) pour les portraits ; 4 variantes par prompt, choisir la meilleure.
2. Commencer par la **charte** ci-dessous : l'ajouter à la fin de chaque prompt (ou la coller dans les ingrédients de style).
3. Les prompts sont en français. Si le rendu est faible, les traduire en anglais en gardant la structure.
4. Vérifier chaque image : **les quatre objets numérotés sont bien visibles et séparés**, le **bas de l'image est calme** (la plaque de dialogue le recouvre), **aucun texte** dans l'image, **aucune personne réelle**.
5. Déposer les fichiers : `python outils/medias/importer-image.py <fichier> --decor <id>` (ou `--portrait <id>`) ; ajouter `--depart <vidéo>` pour qu'un décor serve aussi de départ de vidéo.
6. Renseigner la source (« Google Flow, Imagen ») et la licence dans les crédits : `--source "Google Flow" --licence "…"`.

## Charte (à ajouter à chaque prompt)

> Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. France de 1900 : la halle des forges du Creusot, le carreau d'une mine de Montceau-les-Mines, la salle d'une filature de laine, le hall d'un grand magasin parisien, un pavillon de l'Exposition universelle au pied de la tour Eiffel. Aucune personne réelle (jamais Gustave Eiffel ni les Schneider en personne), aucun accident, aucun enfant en danger. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
>
> Éviter : texte, lettres, chiffres, logo, filigrane, signature, interface, cadre, mains déformées, doigts en trop, visage déformé, flou, personne réelle ou célébrité, peinture, illustration, dessin, rendu 3D, aspect plastique, style dessin animé, violence, sang.

Règles de composition communes aux décors : plan large 16:9 ; **aucun personnage au premier plan** ; les quatre objets d'énigme sont éclairés et bien lisibles, placés aux endroits indiqués (zones du moteur : repères en pourcentage de l'image) ; le **quart inférieur** reste sombre ou dégagé pour la plaque de dialogue ; pas de texte lisible (les livres, cartes et écrans montrent des motifs, pas de mots).

## Décors (16:9, 1920 × 1080)

### 1. Les forges du Creusot — `forge`

**Lieu** : La grande halle des forges du Creusot, en Saône-et-Loire, en 1900. Une halle immense et sombre, éclairée par la lueur orange d'un four ; au centre, un gigantesque marteau-pilon à vapeur ; des rails empilés, une locomotive neuve sur une voie, des cartons de dessins sur un pupitre et une petite machine à vapeur de démonstration.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Les cartons de dessins** — Des cartons de dessins de machines posés en désordre sur le pupitre d'Émile. (énigme e1-1)
- en haut au centre : **Les plaques des machines** — Des plaques de laiton détachées, posées au pied des machines exposées. (énigme e1-2)
- en haut à droite : **La petite machine à vapeur** — Une petite machine à vapeur de démonstration en laiton, sur une table, avec sa notice tachée d'huile. (énigme e1-3)
- au centre : **Le grand marteau-pilon** — L'énorme marteau-pilon à vapeur, au centre de la halle. (énigme e1-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La grande halle des forges du Creusot, en Saône-et-Loire, en 1900. Une halle immense et sombre, éclairée par la lueur orange d'un four ; au centre, un gigantesque marteau-pilon à vapeur ; des rails empilés, une locomotive neuve sur une voie, des cartons de dessins sur un pupitre et une petite machine à vapeur de démonstration. Quatre objets bien éclairés, nettement séparés et lisibles : Les cartons de dessins (en haut à gauche); Les plaques des machines (en haut au centre); La petite machine à vapeur (en haut à droite); Le grand marteau-pilon (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
```

### 2. La mine de Montceau — `mine`

**Lieu** : Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900. Au pied d'un haut chevalement de fer, la lampisterie où brillent des rangées de lampes de mineurs, des berlines chargées de charbon sur des rails, une entrée d'écurie, un tableau des équipes et l'ouverture du puits protégée par une barrière.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le chevalement** — Le haut chevalement de fer, avec ses grandes roues, au-dessus du puits. (énigme e2-1)
- en haut au centre : **La lampisterie** — Les rangées de lampes de mineurs suspendues dans la lampisterie. (énigme e2-2)
- en haut à droite : **Les berlines de charbon** — Des berlines de bois chargées de charbon, alignées sur les rails. (énigme e2-3)
- au centre : **Le tableau des équipes** — Un grand tableau noir près de l'entrée de l'écurie, où l'on affiche les équipes et les consignes. (énigme e2-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900. Au pied d'un haut chevalement de fer, la lampisterie où brillent des rangées de lampes de mineurs, des berlines chargées de charbon sur des rails, une entrée d'écurie, un tableau des équipes et l'ouverture du puits protégée par une barrière. Quatre objets bien éclairés, nettement séparés et lisibles : Le chevalement (en haut à gauche); La lampisterie (en haut au centre); Les berlines de charbon (en haut à droite); Le tableau des équipes (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
```

### 3. La filature — `filature`

**Lieu** : La salle des machines d'une filature de laine, en 1900. Une longue salle éclairée par de grandes verrières, des rangées de machines à filer reliées par des courroies, des bobines de fil blanc, une horloge au mur, un règlement affiché près de la porte et un bureau vitré de contremaître.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Les machines à filer** — Les longues rangées de machines à filer reliées par des courroies. (énigme e3-1)
- en haut au centre : **Les affiches des lois** — Des affiches de lois punaisées près de la porte de la filature. (énigme e3-2)
- en haut à droite : **L'horloge et le règlement** — La grande horloge murale et le règlement affiché à côté. (énigme e3-3)
- au centre : **Le bureau du contremaître** — Le bureau vitré du contremaître, où l'inspecteur a laissé une affiche. (énigme e3-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle des machines d'une filature de laine, en 1900. Une longue salle éclairée par de grandes verrières, des rangées de machines à filer reliées par des courroies, des bobines de fil blanc, une horloge au mur, un règlement affiché près de la porte et un bureau vitré de contremaître. Quatre objets bien éclairés, nettement séparés et lisibles : Les machines à filer (en haut à gauche); Les affiches des lois (en haut au centre); L'horloge et le règlement (en haut à droite); Le bureau du contremaître (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
```

### 4. Le grand magasin — `magasin`

**Lieu** : Le grand hall d'un grand magasin parisien, en 1900. Un hall immense sous une verrière, des balcons de fer forgé sur plusieurs étages, des comptoirs couverts de tissus et de gants, des étiquettes de prix, une pile de catalogues, un plan de Paris encadré au mur et un grand escalier.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le comptoir des tissus** — Un comptoir couvert de rouleaux de tissus et de petites étiquettes de prix. (énigme e4-1)
- en haut au centre : **Le plan encadré** — Un plan de ville encadré au mur, près du grand escalier. (énigme e4-2)
- en haut à droite : **La pile de catalogues** — Une pile de catalogues prêts à partir par la poste. (énigme e4-3)
- au centre : **Le grand escalier** — Le grand escalier d'honneur qui monte vers les balcons dorés. (énigme e4-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le grand hall d'un grand magasin parisien, en 1900. Un hall immense sous une verrière, des balcons de fer forgé sur plusieurs étages, des comptoirs couverts de tissus et de gants, des étiquettes de prix, une pile de catalogues, un plan de Paris encadré au mur et un grand escalier. Quatre objets bien éclairés, nettement séparés et lisibles : Le comptoir des tissus (en haut à gauche); Le plan encadré (en haut au centre); La pile de catalogues (en haut à droite); Le grand escalier (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
```

### 5. L'Exposition universelle — `exposition`

**Lieu** : Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900. Un pavillon de fer et de verre presque vide, cinq vitrines à remplir, une grande frise à installer, des panneaux à remplir, un coffret de fer fermé par trois molettes, et, par les fenêtres, la tour Eiffel et les palais illuminés de l'Exposition.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **La grande frise** — Une longue frise vierge posée sur des tréteaux. (énigme e5-1)
- en haut au centre : **Les panneaux de l'Exposition** — Des panneaux imprimés posés contre une vitrine. (énigme e5-2)
- en haut à droite : **Les deux grands panneaux** — Deux grands panneaux vides de chaque côté des vitrines. (énigme e5-3)
- au centre : **Le coffret du pavillon** — Un coffret de fer à trois molettes, posé sur la table. (énigme e5-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900. Un pavillon de fer et de verre presque vide, cinq vitrines à remplir, une grande frise à installer, des panneaux à remplir, un coffret de fer fermé par trois molettes, et, par les fenêtres, la tour Eiffel et les palais illuminés de l'Exposition. Quatre objets bien éclairés, nettement séparés et lisibles : La grande frise (en haut à gauche); Les panneaux de l'Exposition (en haut au centre); Les deux grands panneaux (en haut à droite); Le coffret du pavillon (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #1b232c et #2f4a6e, lumières et accents #c08a3e, #f2e1c0, touches #d8e0e8.
```

## Portraits (3:4, 1200 × 1600)

Un portrait par personnage, **personnage inventé, jamais une personne réelle**. Buste, regard vers le spectateur, fond sobre dans les couleurs du jeu, éclairage doux. Une fois le portrait choisi, le **réutiliser comme image de départ** de la vidéo du personnage (« au repos » puis « parle »).

### Émile — `emile`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Ingénieur aux forges du Creusot, genre : homme, cheveux courts, expression : ingénieur passionné par ses machines, enthousiaste mais prudent, qui parle avec respect des ouvriers de la forge. Tenue en rapport avec son rôle (Ingénieur aux forges du Creusot). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.
```

### Joseph — `joseph`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Mineur à Montceau-les-Mines, père de Louis, un galibot de 13 ans, genre : homme, cheveux courts, expression : mineur digne et grave, fier de son métier mais lucide sur ses dangers, protecteur envers son fils louis. Tenue en rapport avec son rôle (Mineur à Montceau-les-Mines, père de Louis, un galibot de 13 ans). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.
```

### Marie — `marie`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Ouvrière dans une filature de laine, genre : femme, cheveux longs, expression : ouvrière franche et déterminée, qui raconte sans se plaindre mais sans rien cacher. Tenue en rapport avec son rôle (Ouvrière dans une filature de laine). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.
```

### Céleste — `celeste`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Vendeuse dans un grand magasin de Paris, genre : femme, cheveux longs, expression : vendeuse vive et souriante, émerveillée par le grand magasin mais consciente des longues journées. Tenue en rapport avec son rôle (Vendeuse dans un grand magasin de Paris). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.
```

### Augustin — `augustin`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Inspecteur du travail, organisateur du pavillon du Travail, genre : homme, cheveux courts, porte des lunettes, expression : inspecteur du travail posé et honnête, qui veut montrer aux visiteurs les réussites et les peines de l'industrie. Tenue en rapport avec son rôle (Inspecteur du travail, organisateur du pavillon du Travail). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France industrielle de 1900, tons de fer, de suie et de laiton, lumière naturelle et lueurs de four, atmosphère de musée vivant, aucune inscription lisible, grain fin.
```

## Vidéos (Agnes, à partir des images)

Image de départ = le décor correspondant (importé avec `--depart`). Ordre : lancer `produire.py --types video --id <vidéo> --max-videos 1 --depart-decor <décor>`. Prompt de mouvement (court, calme, sans texte) :

- `transition-e1` (départ : `forge`) : « Lent travelling avant dans La grande halle des forges du Creusot, en Saône-et-Loire, en 1900. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e2` (départ : `mine`) : « Lent travelling avant dans Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e3` (départ : `filature`) : « Lent travelling avant dans La salle des machines d'une filature de laine, en 1900. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e4` (départ : `magasin`) : « Lent travelling avant dans Le grand hall d'un grand magasin parisien, en 1900. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e5` (départ : `exposition`) : « Lent travelling avant dans Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `fin-e<N>` : même départ que `transition-e<N>`, mouvement plus lumineux (« la lumière s'intensifie, tout s'apaise »).
- `intro` et `fin` : plan d'ensemble du lieu principal ; « lent mouvement de caméra vers le lieu clé, lumière du début de l'histoire » ; pour `fin`, la lumière revient.
- Portraits « parle » : départ = première image de la vidéo au repos ; « le personnage parle calmement, léger mouvement de tête, clignement des yeux ». Durée 5 s, 24 images/s.

## Ambiances et musiques (fichiers libres de droits)

Le moteur joue des fichiers mp3 s'ils existent, sinon l'ambiance synthétisée. Sources libres conseillées : Pixabay (sons et musiques), Freesound (CC0 ou CC BY), Free Music Archive, Incompetech (CC BY), YouTube Audio Library. Vérifier la licence, noter auteur + licence + URL dans `assets/audio/CREDITS-audio.md`. Boucles d'ambiance : 30 à 90 s, sans début ni fin marqués. Musiques : instrumentales, sans voix, 20 à 60 s (elles se coupent en fondu à la fin de la cinématique).

| Fichier à déposer | Rôle | Mots-clés de recherche |
|---|---|---|
| `assets/audio/ambiances/forge.mp3` | Ambiance de la salle 1 (boucle, discrète) | ambiance sonore « La grande halle des forges du Creusot, en Saône-et-Loire, en 1900 », sans voix ni musique |
| `assets/audio/ambiances/mine.mp3` | Ambiance de la salle 2 (boucle, discrète) | ambiance sonore « Le carreau d'une mine de charbon à Montceau-les-Mines, en Saône-et-Loire, en 1900 », sans voix ni musique |
| `assets/audio/ambiances/filature.mp3` | Ambiance de la salle 3 (boucle, discrète) | ambiance sonore « La salle des machines d'une filature de laine, en 1900 », sans voix ni musique |
| `assets/audio/ambiances/magasin.mp3` | Ambiance de la salle 4 (boucle, discrète) | ambiance sonore « Le grand hall d'un grand magasin parisien, en 1900 », sans voix ni musique |
| `assets/audio/ambiances/exposition.mp3` | Ambiance de la salle 5 (boucle, discrète) | ambiance sonore « Le pavillon du Travail de l'Exposition universelle, au pied de la tour Eiffel, en 1900 », sans voix ni musique |
| `assets/audio/musiques/intro.mp3` | Cinématique d'ouverture | musique instrumentale de cinéma, mystérieuse, qui s'installe |
| `assets/audio/musiques/transition.mp3` | Toutes les transitions entre salles (ou un fichier `transition-e<N>.mp3` par salle) | musique instrumentale douce, en avancée, curieuse |
| `assets/audio/musiques/fin-salle.mp3` | Fins de salle (ou `fin-e<N>.mp3`) | courte musique de réussite, lumineuse et apaisée |
| `assets/audio/musiques/fin.mp3` | Cinématique finale | musique instrumentale de conclusion, triomphante puis calme |

Réglages des élèves : « Sons et ambiances » (déjà présent) ; volumes par défaut 0,35 (ambiance) et 0,5 (musique), modifiables avec `VML.reglage("volumeAmbiance")` et `VML.reglage("volumeMusique")`.
