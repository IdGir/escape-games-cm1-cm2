/* ============================================================
   CATALOGUE DES JEUX — données publiques communes
   ------------------------------------------------------------
   Les 26 jeux de la progression (calendrier de production :
   prompts-opus/00-ORDRE-DE-PRODUCTION.md) et les jeux hors liste
   (Déclaration, Constitution, Mission géographique, Tour du monde) :
   matière, année A/B, période, points du programme, dossier s'il est
   déjà publié. Utilisé par l'accueil (frise, vue de l'année, FAQ,
   démonstration), les liens « jeu suivant » en fin de partie, le
   passeport de compétences et les fiches de période.
   Un nouveau jeu publié : renseigner son « dossier » (et ses couleurs).
   « classique »: false : jeu sans version classique (le dossier racine ne garde que les données sources et les guides).
   « medias_en_attente » : images, affiche ou bande-annonce encore à produire (retiré par la finition du jeu).
   « immersif » : adresse de la variante immersive, JOUÉE PAR DÉFAUT (la version classique, « dossier », reste
   accessible : lien « version classique »). Utiliser CATALOGUE_JEU.adresse(j) pour construire un lien de jeu.
   Fichier .js (et non .json) pour fonctionner aussi en double-clic.
   ============================================================ */
var CATALOGUE = {
 "genere": "2026-10-01",
 "source": "prompts-opus/00-ORDRE-DE-PRODUCTION.md (calendrier de production) et README des jeux",
 "periodes": {
  "P1": "septembre-octobre",
  "P2": "novembre-décembre",
  "P3": "janvier-février",
  "P4": "mars-avril",
  "P5": "mai-juin"
 },
 "jeux": [
  {
   "num": "01",
   "id": "moyen-age-abbaye",
   "titre": "Le Manuscrit de l'abbaye",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P1"
   ],
   "competences": "Décrire le rôle social de l'Église (pauvres et malades, enseignement) ; différencier art roman et art gothique.",
   "dossier": "moyen-age-abbaye",
   "immersif": "immersifs/moyen-age-abbaye",
   "icone": "📜",
   "couleurs": [
    "#7a3b1d",
    "#c9a227"
   ],
   "resume": "La veille de la visite de l'évêque, cinq pages d'un manuscrit enluminé ont disparu. De Clovis aux cathédrales gothiques, les apprentis copistes les refont une à une.",
   "prompt": "01-moyen-age-abbaye.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "02",
   "id": "chateau-fort",
   "titre": "Le Secret du donjon",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P1"
   ],
   "competences": "Décrire les fonctions d'un château fort ; raconter la vie quotidienne des paysannes et des paysans.",
   "dossier": "chateau-fort",
   "immersif": "immersifs/chateau-fort",
   "icone": "🏰",
   "couleurs": [
    "#3d5266",
    "#c9a227"
   ],
   "resume": "Le seigneur est parti rejoindre le roi. Pages et jeunes paysans parcourent le château et le village pour retrouver les cinq clés de la seigneurie et relever la herse.",
   "prompt": "02-chateau-fort.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "03",
   "id": "station-meteo",
   "titre": "La Station météo disparue",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P1"
   ],
   "competences": "Réaliser et exploiter des mesures météorologiques avec des capteurs (thermomètre, anémomètre, pluviomètre).",
   "dossier": "station-meteo",
   "immersif": "immersifs/station-meteo",
   "icone": "🌦️",
   "couleurs": [
    "#1d5c8f",
    "#f2c14e"
   ],
   "resume": "Un orage a déréglé la station météo de l'école : cinq modules à remettre en service pour lancer le bulletin avant la sortie.",
   "prompt": "03-station-meteo.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "04",
   "id": "objets-techniques",
   "titre": "L'Atelier de l'inventeur",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P1"
   ],
   "competences": "Décrire le fonctionnement et la constitution d'objets techniques.",
   "dossier": "objets-techniques",
   "immersif": "immersifs/objets-techniques",
   "icone": "⚙️",
   "couleurs": [
    "#1e5a6e",
    "#a8461b"
   ],
   "resume": "L'inventrice est partie en voyage en laissant cinq machines démontées. Besoin, fonction, matériau, énergie, notice : cinq mots pour ouvrir son coffre-fort.",
   "prompt": "04-objets-techniques.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "05",
   "id": "melanges",
   "titre": "Le Laboratoire de Madame Mélange",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P1"
   ],
   "competences": "Comparer/mesurer des masses ; distinguer mélanges homogènes/hétérogènes ; séparer leurs constituants.",
   "dossier": "melanges",
   "immersif": "immersifs/melanges",
   "icone": "⚗️",
   "couleurs": [
    "#1f5f6b",
    "#8e3b62"
   ],
   "resume": "L'apprentie de Madame Mélange a renversé toutes les fioles. Peser, observer, trier, filtrer, évaporer : cinq opérations à retrouver.",
   "prompt": "05-melanges.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "06",
   "id": "versailles",
   "titre": "De l'édit de Nantes à Versailles",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P2"
   ],
   "competences": "La naissance du protestantisme (édit de Nantes) ; la monarchie absolue à Versailles.",
   "dossier": "versailles",
   "immersif": "immersifs/versailles",
   "icone": "👑",
   "couleurs": [
    "#2a3f6b",
    "#c9a227"
   ],
   "resume": "Un pli scellé de 1598 traverse un siècle de monarchie : de l'imprimerie d'une huguenote aux jardins de Versailles, les secrétaires du roi lèvent ses cinq sceaux.",
   "prompt": "06-versailles.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "07",
   "id": "renaissance",
   "titre": "L'Atelier de Léonard à Amboise",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P2"
   ],
   "competences": "François Ier, protecteur des arts et des lettres à la Renaissance (Léonard de Vinci).",
   "dossier": "renaissance",
   "immersif": "immersifs/renaissance",
   "icone": "🎨",
   "couleurs": [
    "#8a4b1e",
    "#c9a227"
   ],
   "resume": "À Amboise, en 1518, un coup de vent disperse cinq pages du carnet de Léonard de Vinci : les élèves les retrouvent avant la grande fête de François Ier.",
   "prompt": "07-renaissance.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "08",
   "id": "alimentation",
   "titre": "Le Grand Repas du chef",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P2"
   ],
   "competences": "Besoins alimentaires et nutrition humaine : grandir, des besoins qui varient, mâcher, digérer ; le sang livre les nutriments.",
   "dossier": "alimentation",
   "immersif": "immersifs/alimentation",
   "icone": "🍲",
   "couleurs": [
    "#2b5d6b",
    "#7fb3c8"
   ],
   "resume": "Au restaurant Le Grand Couvert, la cheffe Rosalie prépare le repas d'un coureur cycliste : les élèves, ses commis, retrouvent les cinq mots du coffre, de la croissance au sang qui livre les nutriments.",
   "prompt": "08-alimentation.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "09",
   "id": "lumiere",
   "titre": "Le Phare de l'île Lumière",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P2"
   ],
   "competences": "La lumière : sources, matériaux, ombres, ombre d'un bâton, phases de la Lune.",
   "dossier": "lumiere",
   "immersif": "immersifs/lumiere",
   "icone": "💡",
   "couleurs": [
    "#1d3557",
    "#f2c230"
   ],
   "resume": "Sur l'île Lumière, le phare ne s'allume plus et un voilier approche des rochers : les apprentis gardiens retrouvent les cinq mots du code, de la source de lumière aux phases de la Lune.",
   "prompt": "09-lumiere.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "10",
   "id": "etats-matiere",
   "titre": "La Fabrique des états",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P2"
   ],
   "competences": "États et constitution de la matière à l'échelle macroscopique ; propriétés de la matière.",
   "dossier": "etats-matiere",
   "immersif": "immersifs/etats-matiere",
   "icone": "🧊",
   "couleurs": [
    "#1f4e5f",
    "#7fb8e6"
   ],
   "resume": "Au lendemain d'un orage, la Fabrique des états est à l'arrêt : les ingénieurs stagiaires d'Inès retrouvent les cinq mots du pupitre, du solide au nuage, en passant par l'air, la vapeur et la masse.",
   "prompt": "10-etats-matiere.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "11",
   "id": "mouvement",
   "titre": "Le Grand Prix de l'observatoire",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P2"
   ],
   "competences": "Mesurer une distance et une durée lors d'un déplacement ; différents types de mouvement.",
   "dossier": "mouvement",
   "immersif": "immersifs/mouvement",
   "icone": "⏱️",
   "couleurs": [
    "#1d2f52",
    "#d9a23a"
   ],
   "resume": "Le matin du Grand Prix des véhicules de l'école, le vent a dispersé les feuilles de mesure de Margaux : les commissaires retrouvent les cinq mots du coffre, de la distance à l'observateur, en passant par la durée, la vitesse et la trajectoire.",
   "prompt": "11-mouvement.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "12",
   "id": "traite-colonies",
   "titre": "Les Archives du port",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P3"
   ],
   "competences": "La traite des esclaves Afrique-Amérique ; les échanges commerciaux avec les colonies.",
   "dossier": "traite-colonies",
   "immersif": "immersifs/traite-colonies",
   "icone": "⚓",
   "couleurs": [
    "#6b4a2b",
    "#c9a227"
   ],
   "resume": "Dans les archives d'un port de l'Atlantique, les pages d'un registre de navire se sont mélangées : les enquêteurs reconstituent l'histoire de la traite, des plantations, des résistances et des abolitions.",
   "prompt": "12-traite-colonies.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "13",
   "id": "grandes-explorations",
   "titre": "La Caravelle du capitaine",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P3"
   ],
   "competences": "Les progrès techniques des explorations ; la constitution des premiers empires coloniaux.",
   "dossier": "grandes-explorations",
   "immersif": "immersifs/grandes-explorations",
   "classique": false,
   "icone": "⛵",
   "couleurs": [
    "#6b4a2b",
    "#c9a227"
   ],
   "resume": "Au festival de la mer de Saint-Malo, une tempête a dispersé le journal de bord de la Rose des vents : les mousses retrouvent les cinq mots du coffre, des épices aux premiers empires.",
   "prompt": "13-grandes-explorations.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "14",
   "id": "electricite",
   "titre": "La Centrale en panne",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P3"
   ],
   "competences": "L'électricité.",
   "dossier": "electricite",
   "immersif": "immersifs/electricite",
   "classique": false,
   "icone": "🔌",
   "couleurs": [
    "#2b5d6b",
    "#7fb3c8"
   ],
   "resume": "Un orage a plongé la petite ville de Clairval dans le noir : les apprentis électriciens de la centrale réparent salle après salle et ferment le dernier circuit.",
   "prompt": "14-electricite.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "15",
   "id": "naissances-animaux",
   "titre": "La Nurserie du zoo",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P3"
   ],
   "competences": "Étapes du développement des animaux (fécondation à la naissance) ; reproduction ovipare/vivipare.",
   "dossier": "naissances-animaux",
   "immersif": "immersifs/naissances-animaux",
   "classique": false,
   "icone": "🐣",
   "couleurs": [
    "#2b5d6b",
    "#7fb3c8"
   ],
   "resume": "Une tempête a mélangé les fiches de la nurserie du zoo des Trois-Sources : les apprentis soigneurs retrouvent comment naît chaque animal, de la cellule à la naissance.",
   "prompt": "15-naissances-animaux.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "16",
   "id": "napoleon-republique",
   "titre": "Le Testament de l'Empereur",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P4"
   ],
   "competences": "Napoléon, du général à l'empereur ; lieux, symboles et rites de la République ; lois protectrices des libertés.",
   "dossier": "napoleon-republique",
   "immersif": "immersifs/napoleon-republique",
   "classique": false,
   "icone": "🦅",
   "couleurs": [
    "#2f4a7a",
    "#c9a24a"
   ],
   "resume": "Aux Invalides, un coffre de voyage cache le testament de l'Empereur : cinq salles, du jeune général Bonaparte à la République d'aujourd'hui, pour retrouver cinq mots et briser le sceau.",
   "medias_en_attente": true,
   "prompt": "16-napoleon-republique.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "17",
   "id": "vivant-ecosystemes",
   "titre": "L'Expédition biodiversité",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P4"
   ],
   "competences": "Panorama du vivant, biodiversité ; structure et dynamique d'un écosystème.",
   "dossier": "vivant-ecosystemes",
   "immersif": "immersifs/vivant-ecosystemes",
   "classique": false,
   "icone": "🦋",
   "couleurs": [
    "#2f5f3a",
    "#e3b23c"
   ],
   "resume": "Le ruisseau a inondé le campement de l'expédition : les jeunes naturalistes de la réserve du Val-des-Saules reconstituent la carte du vivant, de l'espèce au réseau alimentaire.",
   "prompt": "17-vivant-ecosystemes.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "18",
   "id": "programmation-robot",
   "titre": "Le Robot de l'atelier",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P4"
   ],
   "competences": "Traduire un langage simple en langage naturel ; utiliser un programme pour agir sur un objet technique.",
   "dossier": "programmation-robot",
   "immersif": "immersifs/programmation-robot",
   "classique": false,
   "icone": "🤖",
   "couleurs": [
    "#2b6c8f",
    "#e07a2e"
   ],
   "resume": "Une coupure de courant a mélangé la mémoire de Boulon, le robot de l'atelier : les jeunes programmeurs apprennent à lire, exécuter, répéter, faire réagir et corriger un programme pour lui rendre son programme de sortie.",
   "medias_en_attente": true,
   "prompt": "18-programmation-robot.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "19",
   "id": "grande-guerre",
   "titre": "Les Lettres du poilu",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P5"
   ],
   "competences": "Première Guerre mondiale : causes, déroulement, conséquences.",
   "dossier": "grande-guerre",
   "immersif": "immersifs/grande-guerre",
   "classique": false,
   "icone": "✉️",
   "couleurs": [
    "#3d4f6b",
    "#9e3a32"
   ],
   "resume": "Dans le grenier de l'école, une boîte de cinq lettres de 1914 à 1922 : les élèves historiens les datent, les situent et les font parler, du départ de Louis au monument aux morts du village.",
   "medias_en_attente": true,
   "prompt": "19-grande-guerre.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "20",
   "id": "seconde-guerre",
   "titre": "Radio Londres",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P5"
   ],
   "competences": "Seconde Guerre mondiale : montée des extrêmes, collaboration et résistance, victoire des alliés.",
   "dossier": "seconde-guerre",
   "immersif": "immersifs/seconde-guerre",
   "classique": false,
   "icone": "📻",
   "couleurs": [
    "#3b4a5a",
    "#8a2f2a"
   ],
   "resume": "Dans la cave de l'école, un vieux poste de radio clandestin : cinq fréquences ramènent les jeunes messagers de 1938 à 1945, de la montée des dictatures à la Libération.",
   "medias_en_attente": true,
   "prompt": "20-seconde-guerre.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "21",
   "id": "age-industriel",
   "titre": "L'Exposition universelle",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P5"
   ],
   "competences": "Énergies et machines ; la ville industrielle, révolution industrielle et progrès technique.",
   "dossier": "age-industriel",
   "immersif": "immersifs/age-industriel",
   "classique": false,
   "icone": "🏭",
   "couleurs": [
    "#7a3a2a",
    "#c08a3e"
   ],
   "resume": "Paris, 1900 : pour remplir le pavillon du Travail de l'Exposition universelle, les apprentis reporters recueillent cinq témoignages de l'âge industriel, de la forge du Creusot à la mine de Montceau, de la filature au grand magasin, jusqu'à la tour Eiffel.",
   "medias_en_attente": true,
   "prompt": "21-age-industriel.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "22",
   "id": "europe",
   "titre": "Le Traité perdu de Rome",
   "matiere": "Histoire",
   "annee": "B",
   "periodes": [
    "P5"
   ],
   "competences": "La construction européenne : CECA, CEE, UE (monnaie unique, institutions).",
   "dossier": "europe",
   "immersif": "immersifs/europe",
   "classique": false,
   "icone": "🇪🇺",
   "couleurs": [
    "#1f4e79",
    "#c9a227"
   ],
   "resume": "Bruxelles, de nos jours : le Traité de Rome de 1957 a disparu des archives. Jeunes stagiaires de l'Union européenne, les élèves reconstituent l'histoire de l'Europe depuis 1945 — paix, CECA, marché commun, euro, institutions — pour retrouver le texte et le signer avec la devise « Unie dans la diversité ».",
   "medias_en_attente": true,
   "prompt": "22-europe.md",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "23",
   "id": "terre-active",
   "titre": "L'Observatoire des volcans",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P5"
   ],
   "competences": "La Terre, une planète active (activité interne).",
   "dossier": "terre-active",
   "immersif": "immersifs/terre-active",
   "classique": false,
   "icone": "🌋",
   "couleurs": [
    "#1f4e79",
    "#e8873a"
   ],
   "resume": "Une secousse a tout renversé dans la station d'observation des Hauts, au pied du volcan de La Réunion : les jeunes volcanologues et sismologues préparent le message d'information des habitants de Bois-Clair.",
   "medias_en_attente": true,
   "prompt": "23-terre-active.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "24",
   "id": "reproduction",
   "titre": "Le Jardin de la vie",
   "matiere": "Sciences",
   "annee": "A",
   "periodes": [
    "P5"
   ],
   "competences": "La reproduction sexuelle chez le vivant.",
   "dossier": "reproduction",
   "immersif": "immersifs/reproduction",
   "classique": false,
   "icone": "🌸",
   "couleurs": [
    "#2f5d2a",
    "#e0a526"
   ],
   "resume": "Un orage a tout mélangé au jardin des Coteaux et à la ferme voisine : fleurs, pollen, graines, œufs et petits. Les apprentis naturalistes retrouvent comment naissent les plantes et les animaux pour rouvrir le portail du jardin.",
   "medias_en_attente": true,
   "prompt": "24-reproduction.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "25",
   "id": "cerveau",
   "titre": "Le Labo des illusions",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P5"
   ],
   "competences": "Le cerveau ; mécanismes perceptifs ; stratégies d'attention et de mémorisation.",
   "dossier": "cerveau",
   "immersif": "immersifs/cerveau",
   "classique": false,
   "icone": "🧠",
   "couleurs": [
    "#4b3478",
    "#d9a441"
   ],
   "resume": "Le Labo des illusions ferme ses portes ce soir : pour en sortir, les élèves, apprentis neuroscientifiques, mènent cinq expériences sur leur propre cerveau — l'organe, les sens, les illusions, l'attention et la mémoire — et repartent avec des stratégies pour se concentrer et retenir.",
   "medias_en_attente": true,
   "prompt": "25-cerveau.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "26",
   "id": "climat",
   "titre": "Mission Climat",
   "matiere": "Sciences",
   "annee": "B",
   "periodes": [
    "P5"
   ],
   "competences": "Définir le climat local ; conséquences du changement climatique, atténuation/adaptation.",
   "dossier": "climat",
   "immersif": "immersifs/climat",
   "classique": false,
   "icone": "🌍",
   "couleurs": [
    "#2f6b5a",
    "#2f6f9f"
   ],
   "resume": "Le Centre Climat doit remettre ce soir un rapport à l'école : jeunes climatologues, les élèves distinguent météo et climat, lisent le climatogramme de chez eux, comprennent l'effet de serre, relient des faits mesurés à leurs conséquences et bâtissent le plan d'action de la classe pour atténuer et s'adapter.",
   "medias_en_attente": true,
   "prompt": "26-climat.md",
   "programme": [
    "st2026"
   ]
  },
  {
   "num": "D",
   "id": "declaration",
   "titre": "Le Secret de la Déclaration",
   "matiere": "Histoire",
   "annee": "A",
   "periodes": [
    "P4"
   ],
   "competences": "Le temps de la Révolution et l'Empire : le contexte de 1789, la fin de la monarchie absolue, les nouveaux principes (Déclaration des droits de l'homme et du citoyen).",
   "dossier": "declaration",
   "immersif": "immersifs/declaration",
   "icone": "🏛️",
   "suite": "constitution",
   "couleurs": [
    "#1d3a8a",
    "#b22222"
   ],
   "resume": "Paris, 7 octobre 1789 : dans l'imprimerie de Jeanne, un coffre à cinq serrures garde la Déclaration des droits de l'homme. Cinq témoins de 1789, cinq mots à retrouver.",
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "C",
   "id": "constitution",
   "titre": "Le Sceau de la République",
   "matiere": "EMC",
   "annee": "B",
   "periodes": [
    "P4"
   ],
   "competences": "La Constitution du 4 octobre 1958 ; lois protectrices des droits et des libertés (EMC et histoire).",
   "dossier": "constitution",
   "immersif": "immersifs/constitution",
   "icone": "⚖️",
   "precedent": "declaration",
   "couleurs": [
    "#5b2b6b",
    "#c9a227"
   ],
   "resume": "Au Palais-Royal, un coffre scellé le 4 octobre 1958 porte cinq serrures. Cinq mots à trouver, de la cour du Conseil constitutionnel à l'hémicycle.",
   "programme": [
    "emc2024",
    "hg2026"
   ]
  },
  {
   "num": "G",
   "id": "mission-geo",
   "titre": "Mission géographique",
   "matiere": "Géographie",
   "annee": "B",
   "periodes": [
    "P1",
    "P2",
    "P3",
    "P4",
    "P5"
   ],
   "competences": "L'organisation du territoire français (P1) ; les inégalités dans le monde (P2) ; se nourrir (P3-P4) ; les usages de l'eau douce (P4-P5). 16 séances sur l'année.",
   "dossier": "mission-geo",
   "immersif": "immersifs/mission-geo",
   "icone": "🗺️",
   "toutelannee": true,
   "couleurs": [
    "#2f6b3a",
    "#d9a21b"
   ],
   "resume": "Une valise volée, seize séances pour réunir les indices, une piste finale en Corse et une récompense mystère.",
   "seancesParPeriode": {
    "P1": [
     1,
     2,
     3,
     4,
     5
    ],
    "P2": [
     6,
     7,
     8
    ],
    "P3": [
     9,
     10
    ],
    "P4": [
     11,
     12,
     13
    ],
    "P5": [
     14,
     15,
     16
    ]
   },
   "programme": [
    "hg2026"
   ]
  },
  {
   "num": "T",
   "id": "tour-du-monde",
   "titre": "Le Tour du Monde en 80 minutes",
   "matiere": "Géographie",
   "annee": "AB",
   "periodes": [],
   "competences": "Repères et méthodes : planisphère (continents, océans), itinéraire et canaux, climats et paysages, échelle et transports, méridiens et fuseaux horaires. Jeu de révision, à placer librement.",
   "dossier": "tour-du-monde",
   "immersif": "immersifs/tour-du-monde",
   "icone": "🧭",
   "libre": true,
   "couleurs": [
    "#0f4c5c",
    "#c08a3e"
   ],
   "resume": "Le carnet de route de Phileas Fogg a disparu. Cinq escales autour du monde, des énigmes de géographie pour cinq grades, et le mystère du 80ᵉ jour.",
   "programme": [
    "hg2026"
   ]
  }
 ],
 "programmes": {
  "hg2026": {
   "discipline": "Histoire-géographie, cycle 3",
   "texte": "Arrêté du 22 avril 2026 — BO n° 22 du 28 mai 2026",
   "nor": "MENE2608631A",
   "lien": "https://www.education.gouv.fr/bo/2026/Hebdo22/MENE2608631A",
   "vigueur": "en CM1 à la rentrée 2026, en CM2 à la rentrée 2027"
  },
  "st2026": {
   "discipline": "Sciences et technologie, cycles 2 et 3",
   "texte": "Arrêté du 5 juin 2026 — BO n° 24 du 11 juin 2026",
   "nor": "MENE2611650A",
   "lien": "https://www.education.gouv.fr/bo/2026/Hebdo24/MENE2611650A",
   "vigueur": "en CM1 à la rentrée 2026, en CM2 à la rentrée 2027"
  },
  "emc2024": {
   "discipline": "Enseignement moral et civique, cycles 2 et 3",
   "texte": "Programme d'EMC — BO n° 24 du 13 juin 2024",
   "nor": "",
   "lien": "https://pia.ac-paris.fr/portail/jcms/p1_3697458/bo-n-24-du-13-juin-2024-programme-d-emc",
   "vigueur": "en vigueur depuis la rentrée 2024"
  }
 },
 "programmesVerifies": "2026-10-01"
};

/* Adresses d'un jeu : la variante immersive par défaut, la version classique en option */
var CATALOGUE_JEU = {
  adresse: function(j){ return j && (j.immersif || j.dossier) || ""; },
  classique: function(j){ return j && j.dossier || ""; },
  aImmersif: function(j){ return !!(j && j.immersif); }
};
