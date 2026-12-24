# -*- coding: utf-8 -*-
"""Phrases des fiches (leçons) de la variante immersive « Le Secret de la Déclaration » (1789, une année révolutionnaire).
Utilisées mot pour mot : (1) dans lecons.json (gen_lecons.py), (2) dans les justifications des grades (declaration_s*.py).
Ne modifier une phrase qu'ici.
Sources (vérifiées le 24/12/2026, détail dans immersifs/declaration/A-VERIFIER.md) : programme d'histoire-géographie du cycle 3
(arrêté du 22 avril 2026, BO n° 22 du 28 mai 2026, annexe 4, CM1 thème 4) ; Conseil constitutionnel (texte de la Déclaration de 1789) ;
Assemblée nationale (« Le serment du Jeu de paume ») ; Hérodote (5 mai 1789) ; BnF, dossier pédagogique « Les Lumières » ;
vie-publique.fr (fête nationale) ; musée Carnavalet (démolition de la Bastille) ; BnF et Universalis (journées des 5 et 6 octobre 1789).
Personnages du jeu inventés ; les personnes réelles (Louis XVI, Montesquieu, Rousseau, Voltaire, Olympe de Gouges…) ne parlent jamais."""

# ---------------------------------------------------------------- Leçon 1 : la France en 1789, trois ordres et une crise
A_ORDRES = "En 1789, la société française est divisée en trois ordres : le clergé, la noblesse et le tiers état."
A_CLERGE = "Le clergé rassemble les hommes et les femmes d'Église : il prie, enseigne, soigne les malades et perçoit la dîme."
A_NOBLESSE = "La noblesse possède de nombreuses terres, sert le roi à l'armée ou à la cour, et perçoit des droits seigneuriaux sur les paysans."
A_TIERS = "Le tiers état rassemble tous les autres : paysans, artisans, marchands et bourgeois ; c'est l'immense majorité de la population."
A_PRIVILEGES = "Le clergé et la noblesse ont des privilèges : ils échappent à certains impôts, comme la taille, que paie le tiers état."
A_ROI = "Le roi Louis XVI est un monarque absolu : il fait les lois, rend la justice et décide des impôts."
A_CRISE = "En 1789, le royaume est en crise : les caisses du roi sont vides et, après de mauvaises récoltes, le pain devient très cher."
A_CONVOQUE = "Pour trouver de l'argent, Louis XVI convoque les États généraux, une assemblée de députés des trois ordres."
A_CAHIERS = "Au printemps 1789, les habitants de chaque paroisse écrivent des cahiers de doléances pour dire au roi leurs plaintes et leurs souhaits."
LECON_SOCIETE = [("Trois ordres", [A_ORDRES, A_CLERGE, A_NOBLESSE, A_TIERS]),
                 ("Des privilèges et un roi absolu", [A_PRIVILEGES, A_ROI]),
                 ("La crise de 1789", [A_CRISE, A_CONVOQUE, A_CAHIERS])]

# ---------------------------------------------------------------- Leçon 2 : les Lumières et les États généraux
B_LUMIERES = "Au XVIIIe siècle, les philosophes des Lumières veulent éclairer les esprits par la raison ; ils critiquent l'injustice et le pouvoir absolu."
B_MONTESQUIEU = "Montesquieu, dans De l'esprit des lois (1748), propose de séparer les pouvoirs pour que personne ne les ait tous."
B_ROUSSEAU = "Rousseau, dans Du contrat social (1762), explique que la loi doit exprimer la volonté générale du peuple."
B_VOLTAIRE = "Voltaire combat l'intolérance et le fanatisme, par exemple dans son Traité sur la tolérance (1763)."
B_ENCYCLO = "Diderot et d'Alembert dirigent l'Encyclopédie, dont le premier volume paraît en 1751, pour rassembler les connaissances de leur temps."
B_5MAI = "Le 5 mai 1789, Louis XVI ouvre les États généraux à Versailles ; ils ne s'étaient pas réunis depuis 1614."
B_VOTE = "Le tiers état a autant de députés que le clergé et la noblesse réunis, mais si l'on vote par ordre, chaque ordre n'a qu'une voix et le tiers état peut perdre deux voix contre une."
B_17JUIN = "Le 17 juin 1789, les députés du tiers état, rejoints par une partie du clergé, se proclament Assemblée nationale : ils disent représenter la nation."
B_20JUIN = "Le 20 juin 1789, trouvant leur salle fermée, ils se réunissent dans la salle du Jeu de paume et jurent de ne pas se séparer avant d'avoir donné une constitution au royaume."
B_9JUILLET = "Le 9 juillet 1789, l'Assemblée se proclame Assemblée nationale constituante."
LECON_ETATS = [("Les idées des Lumières", [B_LUMIERES, B_MONTESQUIEU, B_ROUSSEAU, B_VOLTAIRE, B_ENCYCLO]),
               ("Les États généraux", [B_5MAI, B_VOTE]),
               ("Naissance de l'Assemblée nationale", [B_17JUIN, B_20JUIN, B_9JUILLET])]

# ---------------------------------------------------------------- Leçon 3 : le 14 juillet 1789
C_PEUR = "En juillet 1789, des soldats du roi sont rassemblés autour de Paris, et les Parisiens craignent que l'Assemblée soit dispersée par la force."
C_INVALIDES = "Le matin du 14 juillet 1789, les Parisiens prennent des fusils à l'hôtel des Invalides."
C_POUDRE = "Ils se rendent ensuite à la Bastille, une forteresse-prison, pour y trouver de la poudre."
C_PRISE = "Après un combat, la Bastille est prise dans l'après-midi ; on n'y trouve que sept prisonniers."
C_SYMBOLE = "La Bastille était le symbole du pouvoir absolu du roi, qui pouvait y faire enfermer quelqu'un sans jugement."
C_DEMOLIE = "Dès le 15 juillet 1789, la forteresse commence à être démolie, pierre après pierre."
C_FEDERATION = "Le 14 juillet 1790, la fête de la Fédération célèbre l'unité de la nation, un an après la prise de la Bastille."
C_1880 = "Depuis une loi du 6 juillet 1880, le 14 juillet est la fête nationale de la France."
LECON_BASTILLE = [("Paris inquiet", [C_PEUR]),
                  ("La journée du 14 juillet", [C_INVALIDES, C_POUDRE, C_PRISE, C_SYMBOLE]),
                  ("Un symbole devenu fête", [C_DEMOLIE, C_FEDERATION, C_1880])]

# ---------------------------------------------------------------- Leçon 4 : la nuit du 4 août et la fin de la monarchie absolue
D_GRANDEPEUR = "Pendant l'été 1789, dans les campagnes, des paysans inquiets et en colère s'en prennent aux châteaux et aux papiers des seigneurs : c'est la Grande Peur."
D_NUIT = "Dans la nuit du 4 août 1789, l'Assemblée nationale vote l'abolition des privilèges."
D_NOBLES = "Ce sont des députés de la noblesse qui proposent les premiers de renoncer aux privilèges."
D_IMPOT = "Les privilèges du clergé, de la noblesse, des provinces et des villes disparaissent : tous les Français doivent payer l'impôt."
D_EMPLOIS = "Tous les citoyens peuvent désormais obtenir tous les emplois, quelle que soit leur naissance."
D_ANCIEN = "La société d'ordres disparaît : c'est la fin de l'Ancien Régime."
D_NATION = "Le roi ne gouverne plus seul : la souveraineté appartient désormais à la nation, représentée par ses députés."
D_CONSTITUTION = "L'Assemblée prépare une constitution, un texte qui fixe les règles du pouvoir ; elle sera achevée en 1791."
LECON_AOUT = [("Les campagnes en colère", [D_GRANDEPEUR]),
              ("La nuit du 4 août", [D_NUIT, D_NOBLES, D_IMPOT, D_EMPLOIS, D_ANCIEN]),
              ("La fin de la monarchie absolue", [D_NATION, D_CONSTITUTION])]

# ---------------------------------------------------------------- Leçon 5 : la Déclaration et les femmes de 1789
E_26AOUT = "Le 26 août 1789, l'Assemblée nationale adopte la Déclaration des droits de l'homme et du citoyen, un texte de dix-sept articles."
E_ART1 = "Son article 1 proclame : « Les hommes naissent et demeurent libres et égaux en droits. »"
E_ART2 = "L'article 2 cite quatre droits naturels : la liberté, la propriété, la sûreté et la résistance à l'oppression."
E_ART4 = "La liberté consiste à pouvoir faire tout ce qui ne nuit pas à autrui (article 4)."
E_ART6 = "La loi est l'expression de la volonté générale et doit être la même pour tous (article 6)."
E_ART11 = "Chacun peut avoir ses opinions, même religieuses, et tout citoyen peut parler, écrire et imprimer librement (articles 10 et 11)."
E_ART13 = "L'impôt doit être réparti entre tous les citoyens selon leurs moyens (article 13)."
E_5OCT = "Le 5 octobre 1789, des milliers de Parisiennes marchent jusqu'à Versailles pour réclamer du pain."
E_6OCT = "Le 6 octobre, le roi et sa famille sont ramenés à Paris, au palais des Tuileries, escortés par la foule."
E_EXCLUES = "Pourtant, les femmes n'ont pas les mêmes droits politiques que les hommes : elles ne votent pas."
E_GOUGES = "En 1791, Olympe de Gouges écrit la Déclaration des droits de la femme et de la citoyenne pour réclamer l'égalité."
E_1944 = "Les Françaises n'obtiennent le droit de vote qu'en 1944."
E_AUJ = "Aujourd'hui, la Déclaration de 1789 fait toujours partie des textes de la Constitution française."
LECON_DROITS = [("Une déclaration pour tous", [E_26AOUT, E_ART1, E_ART2]),
                ("Les principaux droits", [E_ART4, E_ART6, E_ART11, E_ART13]),
                ("Les femmes en 1789", [E_5OCT, E_6OCT, E_EXCLUES, E_GOUGES, E_1944]),
                ("Un texte toujours vivant", [E_AUJ])]


def html(sections):
    return "".join(f"<h4>{h}</h4><p>{' '.join(ps)}</p>" for h, ps in sections)
