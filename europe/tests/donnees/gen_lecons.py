# -*- coding: utf-8 -*-
"""Génère europe/assets/data/lecons.json (5 leçons). Lancer : python gen_lecons.py <dossier data>
Le texte CM2 est fait des phrases de fiches.py (reprises mot pour mot par les justifications des grades)."""
import json, os, sys
from schemas import carte_six, FRISE_CONSTRUCTION, FRISE_ELARGISSEMENTS, institutions, symboles
import fiches as F

BO = "Programme d'histoire du cycle 3 (BO n° 22 du 28 mai 2026), la construction européenne ; progression de l'enseignant : thème 7, année B, période 5"


def L(id, salle, titre, objectifs, cm1, cm2, lexique, schema_titre, svg, sources, document=None):
    l = {"id": id, "salle": salle, "icone": str(salle), "titre": titre, "duree": "4 min", "niveau": "CM1-CM2", "objectifs": objectifs,
         "contenu": {"cm1": cm1, "cm2": cm2}, "lexique": [{"mot": m, "def": d} for m, d in lexique],
         "schema": {"titre": schema_titre, "svg": svg}}
    if document:
        l["document"] = document
    l["sources"] = sources
    return l


LECONS = [
    L("reconstruction", 1, "1945, la paix et la réconciliation",
      ["Savoir qu'en 1945 l'Europe sort en ruines de la guerre", "Comprendre pourquoi la France et l'Allemagne se réconcilient",
       "Connaître la déclaration de Robert Schuman (9 mai 1950)", "CM2 : dater 1945, 1948 (plan Marshall), 9 mai 1950, 18 avril 1951"],
      "<h4>Une Europe en ruines</h4><p>En <b>1945</b>, la Seconde Guerre mondiale se termine. Beaucoup de villes sont <b>détruites</b>, des ponts et des usines sont à terre, et des millions de personnes sont mortes ou sans maison.</p>"
      "<h4>Réconcilier et reconstruire</h4><p>Il faut <b>reconstruire</b> et surtout <b>réconcilier</b> les pays, en particulier la <b>France</b> et l'<b>Allemagne</b>. Les États-Unis aident l'Europe avec le <b>plan Marshall</b>.</p>"
      "<h4>La déclaration Schuman</h4><p>Le <b>9 mai 1950</b>, le Français <b>Robert Schuman</b> propose de mettre en commun le charbon et l'acier. Le but : rendre la guerre entre la France et l'Allemagne <b>impossible</b>.</p>",
      F.html(F.LECON_RECONSTRUCTION),
      [("guerre mondiale", "guerre qui touche un très grand nombre de pays"), ("ruines", "ce qui reste d'un bâtiment détruit"),
       ("réconciliation", "fait de redevenir amis après un conflit"), ("déclaration", "discours officiel qui annonce une décision importante"),
       ("reconstruire", "rebâtir ce qui a été détruit")],
      "La construction européenne (1945-1957)", FRISE_CONSTRUCTION(), BO + " ; Conseil de l'UE (déclaration Schuman) ; Commission européenne."),
    L("ceca", 2, "La CECA : mettre en commun le charbon et l'acier",
      ["Savoir ce qu'est la CECA et quand elle est créée", "Connaître les six pays fondateurs",
       "Comprendre pourquoi on met en commun le charbon et l'acier", "CM2 : dater le traité de Paris (18 avril 1951), l'entrée en vigueur (23 juillet 1952), la fin (2002)"],
      "<h4>Le charbon et l'acier</h4><p>Le <b>charbon</b> et l'<b>acier</b> sont les deux matériaux qui servaient à fabriquer les <b>armes</b>. Les mettre en commun empêche de préparer la guerre en secret.</p>"
      "<h4>Les six pays fondateurs</h4><p>Six pays créent la <b>CECA</b> : la <b>France</b>, l'<b>Allemagne de l'Ouest</b>, l'<b>Italie</b>, la <b>Belgique</b>, les <b>Pays-Bas</b> et le <b>Luxembourg</b>.</p>"
      "<h4>La première communauté</h4><p>La CECA est la première organisation <b>supranationale</b> : ses décisions s'imposent aux pays membres. Elle est créée par le <b>traité de Paris</b>, signé le <b>18 avril 1951</b>.</p>",
      F.html(F.LECON_CECA),
      [("charbon", "roche noire qui brûle et donne de l'énergie"), ("acier", "métal très résistant, obtenu à partir du fer"),
       ("CECA", "Communauté européenne du charbon et de l'acier"), ("supranational", "qui dépasse les pays et décide pour eux"),
       ("traité", "accord signé entre plusieurs pays"), ("fonder", "créer, mettre en place")],
      "Les six pays fondateurs de la CECA", carte_six(6, avec_noms=True), BO + " ; France Diplomatie (CECA) ; BnF, « Passerelles »."),
    L("cee", 3, "La CEE, le marché commun et les élargissements",
      ["Savoir que les traités de Rome (1957) créent la CEE", "Comprendre ce qu'est un marché commun",
       "Connaître les grandes étapes des élargissements", "CM2 : dater 25 mars 1957, 1973, 1981, 1986, 1993, 1995, 2004, 2007, 2013 et le Brexit (31 janvier 2020)"],
      "<h4>Le marché commun</h4><p>Le <b>25 mars 1957</b>, les traités de <b>Rome</b> créent la <b>CEE</b>. Elle installe un <b>marché commun</b> : les marchandises et les personnes circulent librement.</p>"
      "<h4>Les élargissements</h4><p>Peu à peu, de nouveaux pays entrent dans l'Europe : la <b>Grèce</b> en 1981, l'<b>Espagne</b> et le <b>Portugal</b> en 1986, puis <b>dix pays</b> en 2004. C'est l'<b>élargissement</b>.</p>"
      "<h4>Le Brexit</h4><p>En <b>2020</b>, le <b>Royaume-Uni</b> décide de quitter l'Union : c'est le <b>Brexit</b>. Depuis, l'Union compte <b>27 pays</b>.</p>",
      F.html(F.LECON_CEE),
      [("CEE", "Communauté économique européenne, créée par les traités de Rome"), ("marché commun", "espace où les marchandises et les personnes circulent librement"),
       ("élargissement", "entrée de nouveaux pays dans l'Union"), ("traité de Maastricht", "traité de 1993 qui crée l'Union européenne"),
       ("Brexit", "sortie du Royaume-Uni de l'Union européenne, en 2020"), ("État membre", "pays qui fait partie de l'Union européenne")],
      "Les élargissements de l'Europe (1957-2020)", FRISE_ELARGISSEMENTS(), BO + " ; Commission européenne, « Ensemble dans l'Union » ; Eurostat ; Commission européenne (Brexit)."),
    L("institutions", 4, "L'euro et les institutions européennes",
      ["Savoir ce qu'est l'euro et quand il apparaît", "Connaître les grandes institutions de l'Union européenne",
       "Comprendre que les citoyens élisent leurs députés", "CM2 : dater 1er janvier 1999, 1er janvier 2002, 1979 (élection du Parlement), et connaître la zone euro à 21 pays"],
      "<h4>La monnaie unique</h4><p>L'<b>euro</b> est la monnaie de plusieurs pays d'Europe. Il devient la monnaie des banques en <b>1999</b>, puis les pièces et les billets arrivent en <b>2002</b>. Tous les pays de l'Union ne l'utilisent pas.</p>"
      "<h4>Les institutions</h4><p>Le <b>Parlement européen</b> réunit les députés élus par les citoyens. La <b>Commission européenne</b> propose les lois. Le <b>Conseil de l'Union</b> réunit les ministres. La <b>Cour de justice</b> veille au respect du droit.</p>"
      "<h4>Élire ses députés</h4><p>Depuis <b>1979</b>, les citoyens européens <b>élisent</b> directement leurs députés européens.</p>",
      F.html(F.LECON_INSTITUTIONS),
      [("euro", "monnaie unique de la zone euro"), ("zone euro", "ensemble des pays de l'Union qui utilisent l'euro"),
       ("institution", "organisation qui fait fonctionner un ensemble de pays"), ("Parlement européen", "assemblée des députés élus par les citoyens européens"),
       ("Commission européenne", "institution qui propose les lois de l'Union"), ("député européen", "représentant élu par les citoyens au Parlement européen")],
      "Les institutions de l'Union européenne", institutions(), BO + " ; Parlement européen ; BCE ; Banque de France."),
    L("citoyen", 5, "Vivre en Europe : les symboles et la devise",
      ["Connaître les symboles de l'Europe (drapeau, hymne, 9 mai, devise)", "Savoir ce que permettent la libre circulation, Erasmus+ et eTwinning",
       "Comprendre ce que l'Europe change pour les enfants", "CM2 : connaître la devise « Unie dans la diversité » et le nombre d'États membres (27)"],
      "<h4>Les symboles</h4><p>L'Europe a des <b>symboles</b> : un <b>drapeau</b> bleu à douze étoiles d'or, un <b>hymne</b> (l'« Ode à la joie »), une journée (le <b>9 mai</b>) et une <b>devise</b> : « <b>Unie dans la diversité</b> ».</p>"
      "<h4>Circuler et échanger</h4><p>Dans l'espace <b>Schengen</b>, on circule sans contrôle aux frontières. Le programme <b>Erasmus+</b> permet d'étudier dans un autre pays, et <b>eTwinning</b> relie les classes d'Europe.</p>"
      "<h4>L'Europe des enfants</h4><p>Pour les enfants, l'Union protège l'environnement et la sécurité des jouets et des aliments, et favorise les voyages et les échanges.</p>",
      F.html(F.LECON_CITOYEN),
      [("drapeau", "symbole d'un pays ou d'un groupe de pays"), ("hymne", "chant officiel d'un pays ou d'un groupe de pays"),
       ("devise", "phrase courte qui exprime une valeur"), ("libre circulation", "possibilité de se déplacer librement entre les pays"),
       ("Erasmus+", "programme qui permet d'étudier dans un autre pays européen"), ("eTwinning", "jumelage de classes par internet entre pays européens")],
      "Vivre en Europe (les symboles)", symboles(), BO + " ; Europa.eu, « L'UE pour les enfants » ; Union européenne (symboles)."),
]


def main(dest):
    json.dump({"lecons": LECONS}, open(os.path.join(dest, "lecons.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
