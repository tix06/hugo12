"""
TP NSI Terminale - Les listes chaînées en action
Version standard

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


# >>>>>>>>>> RÉPONSE EXERCICE 3 - questions 3.1 et 3.3 >>>>>>>>>>

def construire_serre():
    """Construit le circuit tomate -> basilic -> menthe -> salade -> tomate
    et renvoie la dernière plante (salade)."""
    tomate = Plante("tomate", 3)
    basilic = Plante("basilic", 5)
    tomate.suiv = basilic
    # à compléter

    return salade


def noms_circuit(prec):
    """Renvoie la liste des noms du circuit, en commençant par prec.suiv,
    en faisant exactement un tour."""
    depart = prec.suiv
    noms = [depart.nom]
    m = depart.suiv
    while m is not depart:      # on s'arrête quand on revient au départ
        noms.append(...)
        m = ...
    return noms

# <<<<<<<<<< FIN RÉPONSE EXERCICE 3 - questions 3.1 et 3.3 <<<<<<<<<<


# FOURNI - le programme du robot (questions 3.4 à 3.6)
def arroser(prec, dose):
    """Simule l'arrosage du circuit dont la dernière plante est prec.
    Renvoie le journal du robot :
    liste de tuples (nom de la plante, minute de début, minute de fin)."""
    journal = []
    t = 0
    while True:
        courante = prec.suiv                      # la plante devant le robot
        q = min(dose, courante.besoin)            # litres versés
        journal.append((courante.nom, t, t + q))
        t = t + q
        courante.besoin = courante.besoin - q
        if courante.besoin == 0:
            if courante is prec:                  # c'était la dernière plante
                return journal
            prec.suiv = courante.suiv             # (1)
        else:
            prec = courante                       # (2)


# >>>>>>>>>> RÉPONSE EXERCICE 3 - question 3.6 >>>>>>>>>>
# Écrire au moins deux assertions qui vérifient la fonction arroser.
# Attention : reconstruire le circuit (construire_serre()) pour chaque essai.

def test_eleve_exercice_3():
    pass

# <<<<<<<<<< FIN RÉPONSE EXERCICE 3 - question 3.6 <<<<<<<<<<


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
    prec = construire_serre()
    assert prec.nom == "salade", "construire_serre doit renvoyer la salade"
    assert prec.suiv.nom == "tomate", "le cercle n'est pas fermé : salade.suiv doit être tomate"
    assert noms_circuit(prec) == ["tomate", "basilic", "menthe", "salade"], \
        "noms_circuit : liste incorrecte"
    assert noms_circuit(prec.suiv) == ["basilic", "menthe", "salade", "tomate"], \
        "noms_circuit doit commencer à prec.suiv"
    import inspect
    code = inspect.getsource(test_eleve_exercice_3)
    assert code.count("assert") >= 2, \
        "3.6 : écrire au moins deux assertions dans test_eleve_exercice_3"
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
