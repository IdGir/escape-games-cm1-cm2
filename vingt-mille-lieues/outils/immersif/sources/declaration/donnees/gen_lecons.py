# -*- coding: utf-8 -*-
"""Génère lecons.json (5 leçons) de la variante immersive « Le Secret de la Déclaration ». Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
import fiches as F

BO = "Programme d'histoire-géographie du cycle 3 (BO n° 22 du 28 mai 2026, annexe 4), CM1, thème 4 « 1789, une année révolutionnaire en France »"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, frise, sources, document=None):
    l = {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
         "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
         "frise_titre": "Repères", "frise": [{"date": d, "evt": e} for d, e in frise]}
    if document:
        l["document"] = document
    l["sources"] = sources
    return l


LECONS = [
    L("societe", 1, "La France en 1789 : trois ordres et une crise",
      ["Décrire la société d'ordres (clergé, noblesse, tiers état)", "Comprendre ce qu'est un privilège",
       "Expliquer la crise de 1789", "Savoir ce qu'est un cahier de doléances (printemps 1789)"],
      "<h4>Trois ordres</h4><p>En 1789, la société est divisée en <b>trois ordres</b> : le <b>clergé</b> (les gens d'Église), la <b>noblesse</b> (les nobles) et le <b>tiers état</b> (tous les autres : paysans, artisans, marchands). Le tiers état est de loin le plus nombreux.</p>"
      "<h4>Des privilèges</h4><p>Le clergé et la noblesse ont des <b>privilèges</b> : ils ne paient pas certains impôts. Le roi <b>Louis XVI</b> décide de tout : c'est la <b>monarchie absolue</b>.</p>"
      "<h4>La crise</h4><p>Le roi n'a plus d'argent et le <b>pain</b> coûte très cher. Au <b>printemps 1789</b>, les habitants écrivent des <b>cahiers de doléances</b> pour dire leurs plaintes.</p>",
      F.html(F.LECON_SOCIETE),
      [("ordre", "chacun des trois groupes de la société d'avant 1789"), ("clergé", "les hommes et les femmes d'Église"),
       ("noblesse", "les nobles, qui ont des titres et des privilèges"), ("tiers état", "tous ceux qui ne sont ni du clergé ni de la noblesse"),
       ("privilège", "avantage réservé à certains"), ("doléance", "plainte, réclamation"), ("taille", "impôt payé par le tiers état")],
      [("1774", "Louis XVI devient roi"), ("1788-1789", "mauvaises récoltes, pain très cher"), ("printemps 1789", "cahiers de doléances")],
      BO + " ; World History Encyclopedia (trois ordres) ; Archives des Côtes-d'Armor (cahiers de doléances)."),
    L("etats-generaux", 2, "Les Lumières et les États généraux",
      ["Citer des idées des Lumières et un ou une philosophe", "Savoir que les États généraux s'ouvrent le 5 mai 1789 à Versailles",
       "Comprendre le problème du vote par ordre", "CM2 : dater le 17 juin, le 20 juin (serment du Jeu de paume) et le 9 juillet 1789"],
      "<h4>Les Lumières</h4><p>Au XVIIIe siècle, des <b>philosophes des Lumières</b> utilisent la <b>raison</b> pour critiquer l'injustice. <b>Montesquieu</b> veut séparer les pouvoirs, <b>Rousseau</b> veut que la loi exprime la volonté du peuple, <b>Diderot</b> rassemble les connaissances dans l'<b>Encyclopédie</b>.</p>"
      "<h4>Les États généraux</h4><p>Le <b>5 mai 1789</b>, à <b>Versailles</b>, le roi réunit les députés des trois ordres : ce sont les <b>États généraux</b>.</p>"
      "<h4>Le serment du Jeu de paume</h4><p>En <b>juin 1789</b>, les députés du tiers état se disent <b>Assemblée nationale</b>. Dans la salle du <b>Jeu de paume</b>, ils jurent de donner une <b>constitution</b> à la France.</p>",
      F.html(F.LECON_ETATS),
      [("les Lumières", "mouvement d'idées du XVIIIe siècle fondé sur la raison"), ("philosophe", "personne qui réfléchit sur le monde et la société"),
       ("Encyclopédie", "grand ouvrage qui rassemble les connaissances, dirigé par Diderot et d'Alembert"), ("États généraux", "assemblée de députés des trois ordres"),
       ("député", "personne choisie pour représenter les autres"), ("serment", "promesse solennelle"), ("constitution", "texte qui fixe les règles du pouvoir")],
      [("1748", "De l'esprit des lois (Montesquieu)"), ("1751", "premier volume de l'Encyclopédie"), ("1762", "Du contrat social (Rousseau)"),
       ("5 mai 1789", "ouverture des États généraux"), ("17 juin 1789", "Assemblée nationale"), ("20 juin 1789", "serment du Jeu de paume")],
      BO + " ; BnF, « Les Lumières » ; Assemblée nationale (« Le serment du Jeu de paume ») ; Hérodote (« 5 mai 1789 »)."),
    L("bastille", 3, "Le 14 juillet 1789 : la prise de la Bastille",
      ["Raconter la journée du 14 juillet 1789", "Comprendre pourquoi la Bastille est un symbole",
       "Savoir pourquoi le 14 juillet est la fête nationale", "CM2 : la fête de la Fédération (14 juillet 1790), la loi du 6 juillet 1880"],
      "<h4>Paris a peur</h4><p>En <b>juillet 1789</b>, des soldats du roi entourent Paris. Les Parisiens ont peur pour l'Assemblée.</p>"
      "<h4>La journée du 14 juillet</h4><p>Le <b>14 juillet 1789</b>, ils prennent des <b>fusils</b> aux Invalides, puis vont chercher de la <b>poudre</b> à la <b>Bastille</b>, une forteresse-prison. La Bastille est <b>prise</b>.</p>"
      "<h4>Un symbole</h4><p>Le roi pouvait y faire enfermer quelqu'un <b>sans jugement</b>. Sa chute est le symbole de la <b>liberté</b>. Aujourd'hui, le 14 juillet est la <b>fête nationale</b>.</p>",
      F.html(F.LECON_BASTILLE),
      [("forteresse", "bâtiment fortifié, aux murs épais"), ("poudre", "mélange qui explose, utilisé pour les armes à feu"),
       ("symbole", "chose qui représente une idée"), ("faubourg", "quartier aux portes de la ville"), ("fête nationale", "jour où tout le pays célèbre son histoire")],
      [("14 juillet 1789", "prise de la Bastille"), ("14 juillet 1790", "fête de la Fédération"), ("6 juillet 1880", "le 14 juillet devient fête nationale")],
      BO + " ; Hérodote et Universalis (14 juillet 1789) ; vie-publique.fr (fête nationale) ; musée Carnavalet (démolition)."),
    L("quatre-aout", 4, "La nuit du 4 août et la fin de la monarchie absolue",
      ["Savoir que les privilèges sont abolis dans la nuit du 4 août 1789", "Comprendre la fin de la société d'ordres et de l'Ancien Régime",
       "Comprendre ce qu'est la souveraineté nationale", "CM2 : la Grande Peur, l'égalité devant l'impôt et les emplois, la constitution de 1791"],
      "<h4>La nuit du 4 août</h4><p>Dans la <b>nuit du 4 août 1789</b>, les députés votent l'<b>abolition des privilèges</b>. Désormais, <b>tous</b> les Français paient l'impôt.</p>"
      "<h4>La fin de l'Ancien Régime</h4><p>La société d'ordres disparaît : c'est la fin de l'<b>Ancien Régime</b>.</p>"
      "<h4>Le roi ne gouverne plus seul</h4><p>Le pouvoir appartient désormais à la <b>nation</b>, représentée par ses <b>députés</b> : c'est la fin de la <b>monarchie absolue</b>.</p>",
      F.html(F.LECON_AOUT),
      [("abolition", "suppression"), ("Ancien Régime", "la France d'avant 1789 et sa société d'ordres"), ("monarchie absolue", "régime où le roi gouverne seul"),
       ("souveraineté nationale", "le pouvoir appartient à la nation"), ("Grande Peur", "révolte inquiète des paysans à l'été 1789")],
      [("été 1789", "la Grande Peur dans les campagnes"), ("nuit du 4 août 1789", "abolition des privilèges"), ("1791", "première constitution")],
      BO + " ; décrets des 4 au 11 août 1789 ; Hérodote (4 août 1789)."),
    L("droits", 5, "La Déclaration des droits de l'homme et du citoyen et les femmes de 1789",
      ["Citer les principaux droits de la Déclaration (26 août 1789)", "Raconter l'action des femmes en 1789 (marche des 5 et 6 octobre)",
       "Compléter une frise de l'année 1789", "CM2 : les articles 1, 2, 4, 6, 11 et 13 ; Olympe de Gouges (1791) ; le vote des femmes (1944)"],
      "<h4>Une déclaration</h4><p>Le <b>26 août 1789</b>, l'Assemblée adopte la <b>Déclaration des droits de l'homme et du citoyen</b>. Article 1 : « Les hommes naissent et demeurent <b>libres</b> et <b>égaux</b> en droits. »</p>"
      "<h4>Les principaux droits</h4><p>La <b>loi</b> est la même pour tous. Chacun peut avoir ses <b>opinions</b>. On peut parler, écrire et <b>imprimer</b> librement.</p>"
      "<h4>Les femmes de 1789</h4><p>Les <b>5 et 6 octobre 1789</b>, des milliers de Parisiennes marchent jusqu'à <b>Versailles</b> pour réclamer du pain, et le roi est ramené à Paris. Pourtant, les femmes n'ont pas le droit de vote.</p>",
      F.html(F.LECON_DROITS),
      [("déclaration", "texte qui annonce solennellement des principes"), ("droit", "ce que la loi permet ou protège pour chacun"),
       ("citoyen, citoyenne", "membre d'un pays qui a des droits et des devoirs"), ("article", "partie numérotée d'un texte de loi"),
       ("sûreté", "protection contre les arrestations injustes"), ("oppression", "fait d'écraser les gens par la force")],
      [("26 août 1789", "Déclaration des droits de l'homme et du citoyen"), ("5-6 octobre 1789", "marche des femmes à Versailles"),
       ("1791", "Déclaration des droits de la femme et de la citoyenne"), ("1944", "droit de vote des femmes")],
      BO + " ; Conseil constitutionnel (texte de la Déclaration) ; BnF et Universalis (journées d'octobre) ; Olympe de Gouges (1791).",
      {"titre": "Article 1 de la Déclaration", "contenu": "« Les hommes naissent et demeurent libres et égaux en droits. Les distinctions sociales ne peuvent être fondées que sur l'utilité commune. »", "source": "Déclaration des droits de l'homme et du citoyen, 26 août 1789 (Conseil constitutionnel)."}),
]


def main(dest):
    os.makedirs(dest, exist_ok=True)
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
