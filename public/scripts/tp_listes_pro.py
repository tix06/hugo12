"""
TP NSI Terminale - Les listes chaînées en action
Version approfondissement

NOM : ..............................   PRÉNOM : ..............................

Consignes
---------
- Compléter UNIQUEMENT les zones délimitées par
      # >>>>>>>>>> RÉPONSE ... >>>>>>>>>>
      # <<<<<<<<<< FIN RÉPONSE <<<<<<<<<<
- Ne pas modifier les noms ni les paramètres des fonctions.
- Ne pas modifier le code marqué « FOURNI ».
- Les réponses marquées (cahier) dans l'énoncé sont rédigées sur le cahier.
- Exécuter ce fichier régulièrement : les tests en bas du fichier
  indiquent, exercice par exercice, ce qui fonctionne.
"""

import time


# =====================================================================
# EXERCICE 1 - La mémoire vue de l'intérieur
# =====================================================================

# FOURNI - la mémoire simulée : {adresse: (valeur, adresse du suivant)}
TETE = 108
MEMOIRE = {
    108: ("navigateur", 230),
    57: ("antivirus", None),
    230: ("tableur", 57),
}


# >>>>>>>>>> RÉPONSE EXERCICE 1 >>>>>>>>>>

def valeurs(memoire, tete):
    """Renvoie la liste des valeurs de la liste chaînée qui commence
    à l'adresse tete."""
    res = []
    adr = tete
    # à compléter
    return res


def longueur(memoire, tete):
    """Renvoie le nombre de maillons de la liste chaînée qui commence
    à l'adresse tete."""
    pass


def inserer_apres(memoire, adr, valeur, adr_libre):
    """Insère un nouveau maillon de valeur valeur, rangé à l'adresse
    adr_libre, juste après le maillon d'adresse adr."""
    pass


def supprimer_apres(memoire, adr):
    """Retire le maillon situé juste après le maillon d'adresse adr
    et libère sa case."""
    pass

# <<<<<<<<<< FIN RÉPONSE EXERCICE 1 <<<<<<<<<<


# FOURNI - question 1.5 : à exécuter avec mesure_insert()
def mesure_insert():
    for n in (1_000, 10_000, 100_000):
        L = list(range(n))
        debut = time.perf_counter()
        for _ in range(1000):
            L.insert(1, "x")
            L.pop(1)
        print(n, "éléments :", round(time.perf_counter() - debut, 4), "s")


# =====================================================================
# EXERCICE 2 - Une file d'impression vraiment efficace
# =====================================================================

# FOURNI
class Maillon:
    def __init__(self, val, suiv=None):
        self.val = val
        self.suiv = suiv


# >>>>>>>>>> RÉPONSE EXERCICE 2 >>>>>>>>>>

class File:
    def __init__(self):
        self.tete = None
        self.queue = None
        self.taille = 0

    def est_vide(self):
        """Renvoie True si la file est vide."""
        pass

    def enfiler(self, x):
        """Ajoute x en queue de file."""
        pass

    def defiler(self):
        """Retire et renvoie l'élément de tête (file non vide)."""
        pass

# <<<<<<<<<< FIN RÉPONSE EXERCICE 2 <<<<<<<<<<


# FOURNI - question 2.5 : à exécuter avec mesure_files()
def chrono_liste(n):
    f = []
    debut = time.perf_counter()
    for i in range(n):
        f.append(i)
    while f:
        f.pop(0)
    return time.perf_counter() - debut


def chrono_chainee(n):
    f = File()
    debut = time.perf_counter()
    for i in range(n):
        f.enfiler(i)
    while not f.est_vide():
        f.defiler()
    return time.perf_counter() - debut


def mesure_files():
    for n in (25_000, 50_000, 100_000, 200_000):
        print(n, round(chrono_liste(n), 3), round(chrono_chainee(n), 3))


# =====================================================================
# EXERCICE 3 - Le robot jardinier
# =====================================================================

# FOURNI
class Plante:
    def __init__(self, nom, besoin):
        self.nom = nom
        self.besoin = besoin       # litres d'eau encore nécessaires
        self.suiv = None           # la plante suivante dans le circuit


# Données de la serre, dans l'ordre du circuit
SERRE = [
    {"nom": "tomate", "besoin": 3},
    {"nom": "basilic", "besoin": 5},
    {"nom": "menthe", "besoin": 1},
    {"nom": "salade", "besoin": 4},
]


# >>>>>>>>>> RÉPONSE EXERCICE 3 >>>>>>>>>>

def creer_circuit(plantes):
    """plantes : liste (non vide) de dictionnaires {"nom": ..., "besoin": ...}.
    Construit le circuit circulaire dans l'ordre de la liste et renvoie
    la DERNIÈRE plante (sa suivante est la première)."""
    pass


def noms_circuit(prec):
    """Renvoie la liste des noms du circuit, en commençant par prec.suiv,
    en faisant exactement un tour."""
    pass


def arroser(prec, dose):
    """Simule l'arrosage du circuit dont la dernière plante est prec.
    Renvoie le journal du robot :
    liste de tuples (nom de la plante, minute de début, minute de fin)."""
    pass


def ajouter_apres(prec, nom, besoin):
    """Ajoute une nouvelle plante dans le circuit, juste après prec."""
    pass


def test_eleve_exercice_3():
    # au moins deux assertions de votre choix sur arroser
    pass

# <<<<<<<<<< FIN RÉPONSE EXERCICE 3 <<<<<<<<<<


# =====================================================================
# TESTS - NE PAS MODIFIER
# =====================================================================

def test_exercice_1():
    m = {108: ("navigateur", 230), 57: ("antivirus", None), 230: ("tableur", 57)}
    assert valeurs(m, 108) == ["navigateur", "tableur", "antivirus"], "valeurs : ordre incorrect"
    assert longueur(m, 108) == 3, "longueur incorrecte"
    inserer_apres(m, 108, "lecteur_audio", 412)
    assert valeurs(m, 108) == ["navigateur", "lecteur_audio", "tableur", "antivirus"], \
        "inserer_apres : la liste obtenue est incorrecte"
    assert m[230] == ("tableur", 57), "inserer_apres ne doit modifier que la case 108"
    supprimer_apres(m, 230)
    assert valeurs(m, 108) == ["navigateur", "lecteur_audio", "tableur"], \
        "supprimer_apres : la liste obtenue est incorrecte"
    assert 57 not in m, "supprimer_apres doit libérer la case (del)"


def test_exercice_2():
    f = File()
    assert f.est_vide() and f.taille == 0, "une file neuve doit être vide"
    for doc in ["rapport.pdf", "photo.jpg", "cours.odt"]:
        f.enfiler(doc)
    assert f.taille == 3, "enfiler doit mettre à jour taille"
    assert f.tete.val == "rapport.pdf" and f.queue.val == "cours.odt", \
        "enfiler : tete ou queue incorrecte"
    assert f.defiler() == "rapport.pdf", "defiler doit renvoyer la tête"
    f.enfiler("plan.png")
    assert [f.defiler() for _ in range(3)] == ["photo.jpg", "cours.odt", "plan.png"], \
        "ordre de sortie incorrect"
    assert f.est_vide() and f.queue is None, "file vidée : queue doit redevenir None"


def test_exercice_3():
    prec = creer_circuit(SERRE)
    assert prec.nom == "salade" and prec.suiv.nom == "tomate", \
        "creer_circuit doit renvoyer la dernière plante, dont la suivante est la première"
    assert noms_circuit(prec) == ["tomate", "basilic", "menthe", "salade"], \
        "noms_circuit : liste incorrecte"
    assert noms_circuit(prec.suiv) == ["basilic", "menthe", "salade", "tomate"], \
        "noms_circuit doit commencer à prec.suiv"
    assert arroser(creer_circuit(SERRE), 2) == [
        ("tomate", 0, 2), ("basilic", 2, 4), ("menthe", 4, 5), ("salade", 5, 7),
        ("tomate", 7, 8), ("basilic", 8, 10), ("salade", 10, 12), ("basilic", 12, 13)], \
        "arroser : journal incorrect avec une dose de 2"
    assert arroser(creer_circuit([{"nom": "cactus", "besoin": 3}]), 2) == \
        [("cactus", 0, 2), ("cactus", 2, 3)], "arroser : cas d'une seule plante"
    prec = creer_circuit(SERRE)
    ajouter_apres(prec, "persil", 2)
    assert noms_circuit(prec) == ["persil", "tomate", "basilic", "menthe", "salade"], \
        "ajouter_apres : le persil doit être juste après prec"
    import inspect
    code = inspect.getsource(test_eleve_exercice_3)
    assert code.count("assert") >= 2, \
        "écrire au moins deux assertions dans test_eleve_exercice_3"
    test_eleve_exercice_3()


def lancer_tests():
    for numero, test in enumerate([test_exercice_1, test_exercice_2, test_exercice_3], start=1):
        try:
            test()
            print(f"Exercice {numero} : OK")
        except AssertionError as e:
            print(f"Exercice {numero} : ÉCHEC -> {e}")
        except Exception as e:
            print(f"Exercice {numero} : ERREUR -> {type(e).__name__} : {e}")


if __name__ == "__main__":
    lancer_tests()
    # Questions 1.5 et 2.5 : retirer le # devant la ligne voulue
    # mesure_insert()
    # mesure_files()
