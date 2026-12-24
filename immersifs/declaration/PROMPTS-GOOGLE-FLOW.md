# Prompts Google Flow — Le Secret de la Déclaration

Ces prompts produisent les images du jeu `immersifs/declaration/`. Les décors servent aussi de **premières images des vidéos** (Agnes).

## Mode d'emploi

1. Dans Google Flow, choisir **Images** (Imagen), format **16:9** pour les décors et **3:4** (ou 9:16 recadré) pour les portraits ; 4 variantes par prompt, choisir la meilleure.
2. Commencer par la **charte** ci-dessous : l'ajouter à la fin de chaque prompt (ou la coller dans les ingrédients de style).
3. Les prompts sont en français. Si le rendu est faible, les traduire en anglais en gardant la structure.
4. Vérifier chaque image : **les quatre objets numérotés sont bien visibles et séparés**, le **bas de l'image est calme** (la plaque de dialogue le recouvre), **aucun texte** dans l'image, **aucune personne réelle**.
5. Déposer les fichiers : `python outils/medias/importer-image.py <fichier> --decor <id>` (ou `--portrait <id>`) ; ajouter `--depart <vidéo>` pour qu'un décor serve aussi de départ de vidéo.
6. Renseigner la source (« Google Flow, Imagen ») et la licence dans les crédits : `--source "Google Flow" --licence "…"`.

## Charte (à ajouter à chaque prompt)

> Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. France, de mars à octobre 1789 : un village d'Île-de-France, Versailles (salle du Jeu de paume, salle des Menus-Plaisirs), le faubourg Saint-Antoine à Paris, une imprimerie de la rue Saint-Jacques. Aucune personne réelle (jamais Louis XVI, Marie-Antoinette, Mirabeau ni Robespierre en personne), aucune violence montrée. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
>
> Éviter : texte, lettres, chiffres, logo, filigrane, signature, interface, cadre, mains déformées, doigts en trop, visage déformé, flou, personne réelle ou célébrité, peinture, illustration, dessin, rendu 3D, aspect plastique, style dessin animé, violence, sang.

Règles de composition communes aux décors : plan large 16:9 ; **aucun personnage au premier plan** ; les quatre objets d'énigme sont éclairés et bien lisibles, placés aux endroits indiqués (zones du moteur : repères en pourcentage de l'image) ; le **quart inférieur** reste sombre ou dégagé pour la plaque de dialogue ; pas de texte lisible (les livres, cartes et écrans montrent des motifs, pas de mots).

## Décors (16:9, 1920 × 1080)

### 1. Le village et son cahier de doléances — `village`

**Lieu** : La salle commune d'un village d'Île-de-France, où l'on a rédigé le cahier de doléances au printemps 1789. Une grande salle aux poutres basses, une longue table où le cahier de doléances est resté ouvert, une encre et des plumes, un sac de blé presque vide, un dessin de la société en forme de pyramide et, par la fenêtre, les champs.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le registre de l'assemblée du village** — Un grand registre ouvert au bout de la table, où sont inscrits les noms des personnes présentes au printemps. (énigme e1-1)
- en haut au centre : **Le cahier de doléances mouillé** — Le cahier de doléances resté ouvert sur la table, dont la pluie a effacé plusieurs mots. (énigme e1-2)
- en haut à droite : **Le dessin de la pyramide** — Une grande feuille épinglée au mur : la société dessinée en pyramide, dont les noms se sont effacés. (énigme e1-3)
- au centre : **Le pupitre du curé** — Un petit pupitre de bois près de la porte, où le curé du village vérifie le cahier avant de le signer. (énigme e1-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle commune d'un village d'Île-de-France, où l'on a rédigé le cahier de doléances au printemps 1789. Une grande salle aux poutres basses, une longue table où le cahier de doléances est resté ouvert, une encre et des plumes, un sac de blé presque vide, un dessin de la société en forme de pyramide et, par la fenêtre, les champs. Quatre objets bien éclairés, nettement séparés et lisibles : Le registre de l'assemblée du village (en haut à gauche); Le cahier de doléances mouillé (en haut au centre); Le dessin de la pyramide (en haut à droite); Le pupitre du curé (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
```

### 2. Versailles, la salle du Jeu de paume — `jeu-de-paume`

**Lieu** : La salle du Jeu de paume, à Versailles, où les députés ont prêté serment le 20 juin 1789. Une grande salle haute et nue, aux murs sombres et aux fenêtres hautes, une table de bois, la malle de voyage d'un député remplie de livres des Lumières, des feuilles de journal éparpillées et un cadenas à chiffres.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **La malle de livres du député** — Une malle de voyage en cuir, ouverte, pleine de livres des philosophes des Lumières. (énigme e2-1)
- en haut au centre : **Le journal d'Étienne** — Un carnet relié posé sur la table de bois, dont les pages volantes se sont dispersées. (énigme e2-2)
- en haut à droite : **Les feuilles de journal éparpillées** — Des feuilles imprimées éparpillées sur le sol de la salle, couvertes de nouvelles vraies et fausses. (énigme e2-3)
- au centre : **Le cadenas de la malle** — Un cadenas à chiffres en laiton qui ferme le second compartiment de la malle. (énigme e2-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle du Jeu de paume, à Versailles, où les députés ont prêté serment le 20 juin 1789. Une grande salle haute et nue, aux murs sombres et aux fenêtres hautes, une table de bois, la malle de voyage d'un député remplie de livres des Lumières, des feuilles de journal éparpillées et un cadenas à chiffres. Quatre objets bien éclairés, nettement séparés et lisibles : La malle de livres du député (en haut à gauche); Le journal d'Étienne (en haut au centre); Les feuilles de journal éparpillées (en haut à droite); Le cadenas de la malle (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
```

### 3. Le faubourg Saint-Antoine et la Bastille — `faubourg`

**Lieu** : L'atelier d'un menuisier du faubourg Saint-Antoine, à Paris, face aux murs de la Bastille en démolition. Un atelier de menuisier plein de copeaux, un établi, une boîte à souvenirs posée sur une étagère, une affiche à préparer et, par la porte ouverte, les tours de la Bastille à moitié démolies.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Les copeaux de l'établi** — Des copeaux de bois sur l'établi, sur lesquels Rose a noté au crayon les moments de la journée. (énigme e3-1)
- en haut au centre : **La porte ouverte sur la Bastille** — La porte de l'atelier, grande ouverte sur les tours de la Bastille à moitié démolies. (énigme e3-2)
- en haut à droite : **La boîte à souvenirs** — Une boîte en bois posée sur une étagère, remplie de petits souvenirs étiquetés. (énigme e3-3)
- au centre : **L'affiche de la fête** — Une grande affiche à moitié écrite, posée sur un chevalet près de la porte. (énigme e3-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : L'atelier d'un menuisier du faubourg Saint-Antoine, à Paris, face aux murs de la Bastille en démolition. Un atelier de menuisier plein de copeaux, un établi, une boîte à souvenirs posée sur une étagère, une affiche à préparer et, par la porte ouverte, les tours de la Bastille à moitié démolies. Quatre objets bien éclairés, nettement séparés et lisibles : Les copeaux de l'établi (en haut à gauche); La porte ouverte sur la Bastille (en haut au centre); La boîte à souvenirs (en haut à droite); L'affiche de la fête (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
```

### 4. La salle de l'Assemblée et la nuit du 4 août — `assemblee`

**Lieu** : La salle des Menus-Plaisirs, à Versailles, où siège l'Assemblée nationale. Une immense salle à colonnes, des gradins de bois, le bureau du président, des chandeliers éteints depuis la longue nuit du 4 août, des procès-verbaux empilés et le pupitre de l'huissier.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Les notes de l'huissier** — Une pile de notes posée sur le pupitre de l'huissier, à côté de la clochette. (énigme e4-1)
- en haut au centre : **Le procès-verbal de la séance** — Un épais procès-verbal posé sur le bureau du président, sous les chandeliers éteints. (énigme e4-2)
- en haut à droite : **Le petit dictionnaire de Basile** — Un petit carnet de mots posé sur les gradins, avec des définitions détachées. (énigme e4-3)
- au centre : **L'examen de l'huissier** — Une feuille d'examen posée sous la clochette du président. (énigme e4-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : La salle des Menus-Plaisirs, à Versailles, où siège l'Assemblée nationale. Une immense salle à colonnes, des gradins de bois, le bureau du président, des chandeliers éteints depuis la longue nuit du 4 août, des procès-verbaux empilés et le pupitre de l'huissier. Quatre objets bien éclairés, nettement séparés et lisibles : Les notes de l'huissier (en haut à gauche); Le procès-verbal de la séance (en haut au centre); Le petit dictionnaire de Basile (en haut à droite); L'examen de l'huissier (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
```

### 5. L'imprimerie de Jeanne — `imprimerie`

**Lieu** : L'imprimerie de Jeanne, rue Saint-Jacques, à Paris. Une presse à bras en bois, des casses pleines de lettres de plomb, le marbre où sont composés les articles, des feuilles qui sèchent sur des fils, une frise de l'année 1789 à compléter et le coffre fermé par cinq serrures.

**Les objets des énigmes** (un par énigme, bien séparés) :

- en haut à gauche : **Le marbre de l'imprimerie** — La grande table de pierre où les articles de la Déclaration sont composés en lettres de plomb. (énigme e5-1)
- en haut au centre : **Les épreuves du journaliste** — Des feuilles d'épreuves qui sèchent sur les fils, couvertes de phrases sur la Déclaration. (énigme e5-2)
- en haut à droite : **La frise de l'almanach** — Une longue bande de papier tendue au mur, avec des cases vides pour les événements de 1789. (énigme e5-3)
- au centre : **Le coffre aux cinq serrures** — Le coffre de bois cerclé de fer, fermé par cinq serrures, où attend la forme de la Déclaration. (énigme e5-4)

**Prompt**

```
Décor d'escape game pour enfants, plan large 16:9 : L'imprimerie de Jeanne, rue Saint-Jacques, à Paris. Une presse à bras en bois, des casses pleines de lettres de plomb, le marbre où sont composés les articles, des feuilles qui sèchent sur des fils, une frise de l'année 1789 à compléter et le coffre fermé par cinq serrures. Quatre objets bien éclairés, nettement séparés et lisibles : Le marbre de l'imprimerie (en haut à gauche); Les épreuves du journaliste (en haut au centre); La frise de l'almanach (en haut à droite); Le coffre aux cinq serrures (au centre). Aucun personnage au premier plan. Le tiers inférieur de l'image est sombre et dégagé. Aucun texte lisible. Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin. Dominantes de couleur du jeu (à respecter pour que les images aillent avec l'interface) : fond #0f1d45 et #1d3a8a, lumières et accents #c9a227, #f4ead0, touches #dfe4ef.
```

## Portraits (3:4, 1200 × 1600)

Un portrait par personnage, **personnage inventé, jamais une personne réelle**. Buste, regard vers le spectateur, fond sobre dans les couleurs du jeu, éclairage doux. Une fois le portrait choisi, le **réutiliser comme image de départ** de la vidéo du personnage (« au repos » puis « parle »).

### Colette — `colette`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Apprentie imprimeuse, douze ans, fille de Jeanne, genre : femme, cheveux longs, expression : apprentie imprimeuse de douze ans, vive et fière du métier de sa mère, qui accueille les élèves comme de futurs collègues. Tenue en rapport avec son rôle (Apprentie imprimeuse, douze ans, fille de Jeanne). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

### Margot — `margot`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Fille de paysans d'un village d'Île-de-France, genre : femme, cheveux longs, expression : fille de paysans franche et directe, qui parle du prix du pain et de la taille avec ses mots à elle, sans colère gratuite. Tenue en rapport avec son rôle (Fille de paysans d'un village d'Île-de-France). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

### Étienne — `etienne`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Jeune secrétaire d'un député du tiers état, genre : homme, cheveux courts, expression : jeune secrétaire enthousiaste, un peu pressé, émerveillé d'assister à la naissance de l'assemblée nationale. Tenue en rapport avec son rôle (Jeune secrétaire d'un député du tiers état). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

### Rose — `rose`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Fille d'un menuisier du faubourg Saint-Antoine, genre : femme, cheveux longs, expression : fille de menuisier émue et courageuse, qui raconte le 14 juillet sans détail violent et regarde la bastille disparaître. Tenue en rapport avec son rôle (Fille d'un menuisier du faubourg Saint-Antoine). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

### Basile — `basile`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Vieil huissier de la salle de l'Assemblée, genre : homme, cheveux courts, porte des lunettes, expression : vieil huissier posé et malicieux, qui a vu passer beaucoup de séances et savoure le changement de la nuit du 4 août. Tenue en rapport avec son rôle (Vieil huissier de la salle de l'Assemblée). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

### Jeanne — `jeanne`

```
Portrait en buste d'un personnage de fiction, format 3:4, fond sobre légèrement flou, éclairage doux et chaleureux, regard vers l'objectif, expression bienveillante : Maîtresse imprimeuse à Paris, genre : femme, cheveux longs, expression : maîtresse imprimeuse déterminée et chaleureuse, fière de la déclaration mais lucide sur les droits qui manquent encore aux femmes. Tenue en rapport avec son rôle (Maîtresse imprimeuse à Paris). Photographie photoréaliste de cinéma, objectif 35 mm, reconstitution historique soignée de la France de 1789, lumière de bougie et de fenêtre, tons de bois, de pierre, de papier ancien, bleu et rouge discrets, aucune inscription lisible, grain fin.
```

## Vidéos (Agnes, à partir des images)

Image de départ = le décor correspondant (importé avec `--depart`). Ordre : lancer `produire.py --types video --id <vidéo> --max-videos 1 --depart-decor <décor>`. Prompt de mouvement (court, calme, sans texte) :

- `transition-e1` (départ : `village`) : « Lent travelling avant dans La salle commune d'un village d'Île-de-France, où l'on a rédigé le cahier de doléances au printemps 1789. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e2` (départ : `jeu-de-paume`) : « Lent travelling avant dans La salle du Jeu de paume, à Versailles, où les députés ont prêté serment le 20 juin 1789. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e3` (départ : `faubourg`) : « Lent travelling avant dans L'atelier d'un menuisier du faubourg Saint-Antoine, à Paris, face aux murs de la Bastille en démolition. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e4` (départ : `assemblee`) : « Lent travelling avant dans La salle des Menus-Plaisirs, à Versailles, où siège l'Assemblée nationale. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `transition-e5` (départ : `imprimerie`) : « Lent travelling avant dans L'imprimerie de Jeanne, rue Saint-Jacques, à Paris. L'ambiance vit : lumière qui vacille, poussière en suspension, objets qui bougent à peine. Pas de texte, pas de personnage. »
- `fin-e<N>` : même départ que `transition-e<N>`, mouvement plus lumineux (« la lumière s'intensifie, tout s'apaise »).
- `intro` et `fin` : plan d'ensemble du lieu principal ; « lent mouvement de caméra vers le lieu clé, lumière du début de l'histoire » ; pour `fin`, la lumière revient.
- Portraits « parle » : départ = première image de la vidéo au repos ; « le personnage parle calmement, léger mouvement de tête, clignement des yeux ». Durée 5 s, 24 images/s.

## Ambiances et musiques (fichiers libres de droits)

Le moteur joue des fichiers mp3 s'ils existent, sinon l'ambiance synthétisée. Sources libres conseillées : Pixabay (sons et musiques), Freesound (CC0 ou CC BY), Free Music Archive, Incompetech (CC BY), YouTube Audio Library. Vérifier la licence, noter auteur + licence + URL dans `assets/audio/CREDITS-audio.md`. Boucles d'ambiance : 30 à 90 s, sans début ni fin marqués. Musiques : instrumentales, sans voix, 20 à 60 s (elles se coupent en fondu à la fin de la cinématique).

| Fichier à déposer | Rôle | Mots-clés de recherche |
|---|---|---|
| `assets/audio/ambiances/village.mp3` | Ambiance de la salle 1 (boucle, discrète) | ambiance sonore « La salle commune d'un village d'Île-de-France, où l'on a rédigé le cahier de doléances au printemps 1789 », sans voix ni musique |
| `assets/audio/ambiances/jeu-de-paume.mp3` | Ambiance de la salle 2 (boucle, discrète) | ambiance sonore « La salle du Jeu de paume, à Versailles, où les députés ont prêté serment le 20 juin 1789 », sans voix ni musique |
| `assets/audio/ambiances/faubourg.mp3` | Ambiance de la salle 3 (boucle, discrète) | ambiance sonore « L'atelier d'un menuisier du faubourg Saint-Antoine, à Paris, face aux murs de la Bastille en démolition », sans voix ni musique |
| `assets/audio/ambiances/assemblee.mp3` | Ambiance de la salle 4 (boucle, discrète) | ambiance sonore « La salle des Menus-Plaisirs, à Versailles, où siège l'Assemblée nationale », sans voix ni musique |
| `assets/audio/ambiances/imprimerie.mp3` | Ambiance de la salle 5 (boucle, discrète) | ambiance sonore « L'imprimerie de Jeanne, rue Saint-Jacques, à Paris », sans voix ni musique |
| `assets/audio/musiques/intro.mp3` | Cinématique d'ouverture | musique instrumentale de cinéma, mystérieuse, qui s'installe |
| `assets/audio/musiques/transition.mp3` | Toutes les transitions entre salles (ou un fichier `transition-e<N>.mp3` par salle) | musique instrumentale douce, en avancée, curieuse |
| `assets/audio/musiques/fin-salle.mp3` | Fins de salle (ou `fin-e<N>.mp3`) | courte musique de réussite, lumineuse et apaisée |
| `assets/audio/musiques/fin.mp3` | Cinématique finale | musique instrumentale de conclusion, triomphante puis calme |

Réglages des élèves : « Sons et ambiances » (déjà présent) ; volumes par défaut 0,35 (ambiance) et 0,5 (musique), modifiables avec `VML.reglage("volumeAmbiance")` et `VML.reglage("volumeMusique")`.
