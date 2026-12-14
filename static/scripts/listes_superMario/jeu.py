"""
Projet NSI - Les mondes de Pixel
Interface minimaliste : elle présente le PREMIER univers et interroge le joueur.

Il n'y a pas encore de moteur de jeu : le programme s'arrête après le premier
univers. C'est à vous de programmer la suite (voir le guide de séance).
"""

from univers import UNIVERS


def presenter(u):
    """Affiche le paragraphe de présentation de l'univers u (un dictionnaire)."""
    print()
    print("=" * 60)
    print(f"Bienvenue dans l'univers : {u['nom'].upper()}")
    print("=" * 60)
    print(f"Attention, des {u['ennemis']} rôdent dans les parages !")
    print("Pour quitter cet univers, tu devras relever un défi,")
    print("puis trouver la sortie. On murmure aussi qu'un passage secret existe...")
    print()


def jouer_univers(u):
    """Interroge le joueur sur l'univers u et met à jour ses informations."""
    # le défi
    print("DÉFI :", u["defi"])
    reponse = input("Ta réponse : ")
    if reponse.strip().lower() == u["reponse"].lower():
        u["resolu"] = True
        print("Bravo, défi résolu !")
    else:
        print("Raté...")

    # le passage secret
    r = input("As-tu trouvé le passage secret ? (o/n) ")
    if r.strip().lower() == "o":
        u["passage secret decouvert"] = True
        print(f"Il était bien {u['passage secret']} !")

    # la sortie
    r = input("As-tu trouvé la sortie ? (o/n) ")
    if r.strip().lower() == "o":
        u["sortie decouverte"] = True
        print(f"La sortie se trouvait {u['sortie']}.")


# ------------------------------------------------------------------
# Programme principal : uniquement le premier univers, pour l'instant
# ------------------------------------------------------------------
univers_courant = UNIVERS[1]
presenter(univers_courant)
jouer_univers(univers_courant)

print()
print("État de l'univers à la fin :")
print("  défi résolu :", univers_courant["resolu"])
print("  passage secret découvert :", univers_courant["passage secret decouvert"])
print("  sortie découverte :", univers_courant["sortie decouverte"])
print()
print("Fin de la démo. À vous de programmer le moteur du jeu !")
