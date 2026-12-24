# Prompts Google Flow — Mission Climat

Ces prompts produisent les images du jeu `immersifs/climat/`. Les décors servent aussi de **premières images des vidéos** (Agnes).

## Mode d'emploi

1. Dans Google Flow, choisir **Images** (Imagen), format **16:9** pour les décors et **3:4** (ou 9:16 recadré) pour les portraits ; 4 variantes par prompt, choisir la meilleure.
2. Commencer par la **charte** ci-dessous : l'ajouter à la fin de chaque prompt (ou la coller dans les ingrédients de style).
3. Les prompts sont en français. Si le rendu est faible, les traduire en anglais en gardant la structure.
4. Vérifier chaque image : **les quatre objets numérotés sont bien visibles et séparés**, le **bas de l'image est calme** (la plaque de dialogue le recouvre), **aucun texte** dans l'image, **aucune personne réelle**.
5. Déposer les fichiers : `python outils/medias/importer-image.py <fichier> --decor <id>` (ou `--portrait <id>`) ; ajouter `--depart <vidéo>` pour qu'un décor serve aussi de départ de vidéo.
6. Renseigner la source (« Google Flow, Imagen ») et la licence dans les crédits : `--source "Google Flow" --licence "…"`.

## Charte (à ajouter à chaque prompt)

> Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. De nos jours, le Centre Climat, centre de recherche imaginaire près de Dijon : station météo dans un pré, ferme et grange, laboratoire de l'atmosphère, salle des observations, salle du plan d'action. Aucune catastrophe, aucun incendie, aucune inondation dramatique, aucune personne réelle, aucun enfant en danger. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
>
> Éviter : texte, lettres, chiffres, logo, filigrane, signature, interface, cadre, mains déformées, doigts en trop, visage déformé, flou, personne réelle ou célébrité, peinture, illustration, dessin, rendu 3D, aspect plastique, style dessin animé, violence, sang.

Règles de composition communes aux décors : plan large 16:9 ; **aucun personnage au premier plan** ; les quatre objets d'énigme sont éclairés et bien lisibles, placés aux endroits indiqués (zones du moteur : repères en pourcentage de l'image) ; le **quart inférieur** reste sombre ou dégagé pour la plaque de dialogue ; pas de texte lisible (les livres, cartes et écrans montrent des motifs, pas de mots).

## Décors (16:9, 1920 × 1080)

### 1. La station météo — `station`

**Lieu** : La station météo du Centre Climat, dans un pré au bord du bâtiment. Un enclos herbeux avec un abri blanc à persiennes, un pluviomètre, un mât avec une girouette et un anémomètre, un tableau de messages et une armoire de registres.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le tableau des messages** — Un tableau en liège couvert de messages épinglés, arrivés à la station dans la journée. (énigme e1-1)
- en haut au centre : **Le mât des instruments** — Un mât métallique avec une girouette, un anémomètre à coupelles, et au pied un pluviomètre et l'abri blanc du thermomètre. (énigme e1-2)
- en haut à droite : **L'armoire des registres** — Une armoire en bois remplie de registres de mesures, fermée par un cadenas à molettes. (énigme e1-3)
- au centre : **Le badge de la station** — Une petite borne avec un écran et une pile de badges de jeune climatologue. (énigme e1-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La station météo du Centre Climat, dans un pré au bord du bâtiment. Un enclos herbeux avec un abri blanc à persiennes, un pluviomètre, un mât avec une girouette et un anémomètre, un tableau de messages et une armoire de registres. Quatre objets bien éclairés, nettement séparés et lisibles : Le tableau des messages (en haut à gauche); Le mât des instruments (en haut au centre); L'armoire des registres (en haut à droite); Le badge de la station (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
```

### 2. La ferme de Margot — `ferme`

**Lieu** : La ferme de Margot, près de Dijon. Une grange ouverte sur les champs, un grand climatogramme épinglé au mur, un pluviomètre sur un piquet, des cartes postales sur une poutre et un coffre à semences en bois.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le climatogramme de la grange** — Un grand graphique punaisé sur le mur de la grange, avec des barres et une courbe. (énigme e2-1)
- en haut au centre : **Les cartes postales** — Des cartes postales de Marseille et de Brest coincées sur une poutre de la grange. (énigme e2-2)
- en haut à droite : **Le coffre à semences** — Un coffre en bois rempli de sachets de graines, fermé par un cadenas à molettes. (énigme e2-3)
- au centre : **Le carnet de Margot** — Un carnet à spirale posé sur une botte de paille, couvert de notes au crayon. (énigme e2-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La ferme de Margot, près de Dijon. Une grange ouverte sur les champs, un grand climatogramme épinglé au mur, un pluviomètre sur un piquet, des cartes postales sur une poutre et un coffre à semences en bois. Quatre objets bien éclairés, nettement séparés et lisibles : Le climatogramme de la grange (en haut à gauche); Les cartes postales (en haut au centre); Le coffre à semences (en haut à droite); Le carnet de Margot (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
```

### 3. Le laboratoire de l'atmosphère — `atmosphere`

**Lieu** : Le laboratoire de l'atmosphère du Centre Climat. Un laboratoire clair avec une maquette de la Terre sous une cloche de verre, une lampe qui joue le Soleil, un tableau couvert de flèches, des flacons étiquetés et un écran de mesures.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le tableau de l'effet de serre** — Un grand tableau blanc avec un schéma de flèches et des étiquettes tombées au pied. (énigme e3-1)
- en haut au centre : **La cloche de verre** — Une maquette de la Terre sous une cloche de verre, éclairée par une lampe, avec des phrases écrites sur des fiches. (énigme e3-2)
- en haut à droite : **La note de Samir** — Une feuille posée sur la paillasse, tachée par l'eau d'un flacon renversé. (énigme e3-3)
- au centre : **Les flacons étiquetés** — Une étagère de flacons transparents, chacun portant le nom d'un gaz. (énigme e3-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : Le laboratoire de l'atmosphère du Centre Climat. Un laboratoire clair avec une maquette de la Terre sous une cloche de verre, une lampe qui joue le Soleil, un tableau couvert de flèches, des flacons étiquetés et un écran de mesures. Quatre objets bien éclairés, nettement séparés et lisibles : Le tableau de l'effet de serre (en haut à gauche); La cloche de verre (en haut au centre); La note de Samir (en haut à droite); Les flacons étiquetés (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
```

### 4. La salle des observations — `observations`

**Lieu** : La salle des observations, où arrivent les relevés de terrain. Une grande salle avec des photos de glaciers, une maquette de rivage, des registres anciens de vendanges, des herbiers et un tableau de fiches d'observation.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le tableau des fiches d'observation** — Un grand panneau couvert de fiches d'observation, avec des photos et des courbes. (énigme e4-1)
- en haut au centre : **La maquette du rivage** — Une maquette de montagne et de rivage, avec un glacier en plastique et une mer en résine. (énigme e4-2)
- en haut à droite : **Le registre des vendanges** — Un très vieux registre relié de cuir, ouvert sur des colonnes de dates. (énigme e4-3)
- au centre : **Les herbiers et photos** — Une table couverte d'herbiers, de photos de glaciers et de cartes d'observations. (énigme e4-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle des observations, où arrivent les relevés de terrain. Une grande salle avec des photos de glaciers, une maquette de rivage, des registres anciens de vendanges, des herbiers et un tableau de fiches d'observation. Quatre objets bien éclairés, nettement séparés et lisibles : Le tableau des fiches d'observation (en haut à gauche); La maquette du rivage (en haut au centre); Le registre des vendanges (en haut à droite); Les herbiers et photos (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
```

### 5. La salle du plan d'action — `action`

**Lieu** : La salle du plan d'action, où le rapport est assemblé. Une salle lumineuse avec une maquette de cour d'école plantée d'arbres, un récupérateur d'eau de pluie, des affiches de projets d'élèves, un vélo réparé et la boîte à code qui contient le rapport.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **La maquette de la cour** — Une maquette de cour d'école avec des arbres miniatures, un récupérateur d'eau et des vélos. (énigme e5-1)
- en haut au centre : **Les affiches du projet** — Des affiches dessinées par la classe de Léna, avec des flèches et des gestes du quotidien. (énigme e5-2)
- en haut à droite : **La boîte du rapport** — Une boîte en bois clair fermée par une serrure à lettres, qui contient le rapport du Centre Climat. (énigme e5-3)
- au centre : **Le comité de lecture** — Une table ronde avec une pile de questions et le stylo qui servira à signer le rapport. (énigme e5-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle du plan d'action, où le rapport est assemblé. Une salle lumineuse avec une maquette de cour d'école plantée d'arbres, un récupérateur d'eau de pluie, des affiches de projets d'élèves, un vélo réparé et la boîte à code qui contient le rapport. Quatre objets bien éclairés, nettement séparés et lisibles : La maquette de la cour (en haut à gauche); Les affiches du projet (en haut au centre); La boîte du rapport (en haut à droite); Le comité de lecture (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #16332c et #2f6b5a, lumières et accents #e0a43a, #f3eedc, touches #dcefe9.
```

## Portraits (3:4, 1200 × 1600)

Un portrait par personnage, **personnage inventé, jamais une personne réelle**. Buste, regard vers le spectateur, fond sobre dans les couleurs du jeu, éclairage doux. Une fois le portrait choisi, le **réutiliser comme image de départ** de la vidéo du personnage (« au repos » puis « parle »).

### Amina — `amina`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Climatologue, directrice du Centre Climat, genre : femme, cheveux longs, porte des lunettes, expression : climatologue chaleureuse et rigoureuse, qui accueille les jeunes climatologues avec confiance et parle toujours de faits mesurés. Tenue en rapport avec son rôle (Climatologue, directrice du Centre Climat). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

### Lucas — `lucas`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Technicien de la station météo du Centre Climat, genre : homme, cheveux courts, expression : technicien concret et bricoleur, fier de ses instruments, qui aime les chiffres bien relevés. Tenue en rapport avec son rôle (Technicien de la station météo du Centre Climat). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

### Margot — `margot`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Agricultrice près de Dijon, partenaire du Centre Climat, genre : femme, cheveux longs, expression : agricultrice posée et observatrice, qui connaît son ciel et ses saisons et compare volontiers avec ses cousines. Tenue en rapport avec son rôle (Agricultrice près de Dijon, partenaire du Centre Climat). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

### Samir — `samir`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Physicien de l'atmosphère au Centre Climat, genre : homme, cheveux courts, porte des lunettes, expression : physicien pédagogue et patient, qui explique avec des maquettes et chasse les confusions sans moquerie. Tenue en rapport avec son rôle (Physicien de l'atmosphère au Centre Climat). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

### Chloé — `chloe`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Écologue du Centre Climat, spécialiste de l'eau et du vivant, genre : femme, cheveux courts, expression : écologue calme et précise, qui présente les faits avec leurs marges d'incertitude et refuse la panique. Tenue en rapport avec son rôle (Écologue du Centre Climat, spécialiste de l'eau et du vivant). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

### Léna — `lena`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Élève de CM2 de l'école, qui a mené un projet sur le climat, genre : femme, cheveux longs, expression : élève de cm2 enthousiaste et fière de son projet, qui donne envie d'agir ensemble. Tenue en rapport avec son rôle (Élève de CM2 de l'école, qui a mené un projet sur le climat). Photographie photoréaliste de cinéma, objectif 35 mm, centre de recherche sur le climat moderne et lumineux en Bourgogne, tons vert sauge, bleu ciel et ocre des champs, lumière naturelle douce, aucune inscription lisible, grain fin.
```

## Vidéos (Agnes, à partir des images)

Image de départ = le décor correspondant (importé avec `--depart`). Ordre : lancer `produire.py --types video --id <vidéo> --max-videos 1 --depart-decor <décor>`. Prompt de mouvement (court, calme, sans texte) :

- `transition-e1` (départ : `station`) : « Lent travelling avant dans La station météo du Centre Climat, dans un pré au bord du bâtiment. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e2` (départ : `ferme`) : « Lent travelling avant dans La ferme de Margot, près de Dijon. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e3` (départ : `atmosphere`) : « Lent travelling avant dans Le laboratoire de l'atmosphère du Centre Climat. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e4` (départ : `observations`) : « Lent travelling avant dans La salle des observations, où arrivent les relevés de terrain. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e5` (départ : `action`) : « Lent travelling avant dans La salle du plan d'action, où le rapport est assemblé. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `fin-e<N>` : même départ que `transition-e<N>`, mouvement plus lumineux (« la lumière s'intensifie, tout s'apaise »).
- `intro` et `fin` : plan d'ensemble du lieu principal ; « lent mouvement de caméra vers le lieu clé, lumière du début de l'histoire » ; pour `fin`, la lumière revient.
- Portraits « parle » : départ = première image de la vidéo au repos ; « le personnage parle calmement, léger mouvement de tête, clignement des yeux ». Durée 5 s, 24 images/s.

## Ambiances et musiques (fichiers libres de droits)

Le moteur joue des fichiers mp3 s'ils existent, sinon l'ambiance synthétisée. Sources libres conseillées : Pixabay (sons et musiques), Freesound (CC0 ou CC BY), Free Music Archive, Incompetech (CC BY), YouTube Audio Library. Vérifier la licence, noter auteur + licence + URL dans `assets/audio/CREDITS-audio.md`. Boucles d'ambiance : 30 à 90 s, sans début ni fin marqués. Musiques : instrumentales, sans voix, 20 à 60 s (elles se coupent en fondu à la fin de la cinématique).

| Fichier à déposer | Rôle | Mots-clés de recherche |
|---|---|---|
| `assets/audio/ambiances/station.mp3` | Ambiance de la salle 1 (boucle, discrète) | ambiance sonore « La station météo du Centre Climat, dans un pré au bord du bâtiment », sans voix ni musique |
| `assets/audio/ambiances/ferme.mp3` | Ambiance de la salle 2 (boucle, discrète) | ambiance sonore « La ferme de Margot, près de Dijon », sans voix ni musique |
| `assets/audio/ambiances/atmosphere.mp3` | Ambiance de la salle 3 (boucle, discrète) | ambiance sonore « Le laboratoire de l'atmosphère du Centre Climat », sans voix ni musique |
| `assets/audio/ambiances/observations.mp3` | Ambiance de la salle 4 (boucle, discrète) | ambiance sonore « La salle des observations, où arrivent les relevés de terrain », sans voix ni musique |
| `assets/audio/ambiances/action.mp3` | Ambiance de la salle 5 (boucle, discrète) | ambiance sonore « La salle du plan d'action, où le rapport est assemblé », sans voix ni musique |
| `assets/audio/musiques/intro.mp3` | Cinématique d'ouverture | musique instrumentale de cinéma, mystérieuse, qui s'installe |
| `assets/audio/musiques/transition.mp3` | Toutes les transitions entre salles (ou un fichier `transition-e<N>.mp3` par salle) | musique instrumentale douce, en avancée, curieuse |
| `assets/audio/musiques/fin-salle.mp3` | Fins de salle (ou `fin-e<N>.mp3`) | courte musique de réussite, lumineuse et apaisée |
| `assets/audio/musiques/fin.mp3` | Cinématique finale | musique instrumentale de conclusion, triomphante puis calme |

Réglages des élèves : « Sons et ambiances » (déjà présent) ; volumes par défaut 0,35 (ambiance) et 0,5 (musique), modifiables avec `VML.reglage("volumeAmbiance")` et `VML.reglage("volumeMusique")`.
