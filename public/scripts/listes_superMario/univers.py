"""
Projet NSI - Les mondes de Pixel
Données du jeu : les univers (tableaux), à importer dans le programme.

Chaque univers est repéré par un numéro. Ses informations :
  - "nom"                      : nom de l'univers
  - "defi"                     : énigme à résoudre pour terminer l'univers
  - "reponse"                  : réponse attendue au défi
  - "resolu"                   : True si le défi a été résolu
  - "ennemis"                  : ennemis rencontrés
  - "passage secret"           : où se cache le passage secret
  - "passage secret decouvert" : True si le joueur l'a trouvé
  - "sortie"                   : où se trouve la sortie
  - "sortie decouverte"        : True si le joueur l'a trouvée
  - "univers suivant"          : numéro de l'univers suivant (None s'il n'y en a pas)

Vous pouvez modifier ces univers et en ajouter d'autres.
"""

UNIVERS = {
    1: {"nom": "souterrains",
        "defi": "Je suis un nombre pair compris entre 10 et 20, et je suis divisible par 7. Qui suis-je ?",
        "reponse": "14",
        "resolu": False,
        "ennemis": "rats",
        "passage secret": "sous la trappe, au milieu du tunnel",
        "passage secret decouvert": False,
        "sortie": "au pied de la cascade",
        "sortie decouverte": False,
        "univers suivant": 2},

    2: {"nom": "désert de dunes",
        "defi": "Combien vaut 1011 écrit en binaire, converti en décimal ?",
        "reponse": "11",
        "resolu": False,
        "ennemis": "scorpions",
        "passage secret": "derrière le cactus le plus haut",
        "passage secret decouvert": False,
        "sortie": "dans l'ombre de la pyramide",
        "sortie decouverte": False,
        "univers suivant": 3},

    3: {"nom": "forêt suspendue",
        "defi": "Quelle structure de données suit le principe « premier arrivé, premier servi » ?",
        "reponse": "file",
        "resolu": False,
        "ennemis": "chouettes",
        "passage secret": "dans le tronc creux du vieux chêne",
        "passage secret decouvert": False,
        "sortie": "au bout du pont de lianes",
        "sortie decouverte": False,
        "univers suivant": None},
}
