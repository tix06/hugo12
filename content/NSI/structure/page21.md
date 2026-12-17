---
Title : Files et Listes
description: autres structures lineaires, File, listes chainees
weight: 36
---

*Ce cours comporte 2 chapitres prérequis:*

* Cours sur les{{< a link="/docs/NSI/structure/page1/" caption="types abstraits" >}} et les tableaux statiques.
* {{< a link="/docs/NSI/structure/page3/" caption="Programmation orientée objets" >}}

*Et plusieurs parties:*

* les types abstraits: [Lien](../page1)
* les Piles: une structure linéaire: [Lien](../page2)
* TP sur les Piles: [Lien](../page22)
* autres structures linéaires: [Lien](../page21)
* TP Files [pdf](/pdf/NSI/files_enonce_tp.pdf)
* TP Listes chainées [pdf](/pdf/NSI/listes_chainees_enonce_tp.pdf)
* TP Jeu de dominos: en console: [Lien](../page33), version [pdf](/pdf/NSI/POO_exercices_2024.pdf), avec interface [graphique](/nsi/tp/page4/)
* mini projet sur les listes chainées: [pdf](/scripts/listes_superMario/guide_projet_mondes_de_pixel.pdf)

*Et plusieurs notebooks:*

* Piles, Files, exercices issus de la banque de sujets d'EP: [Lien capytale.fr](https://capytale2.ac-paris.fr/web/c/2e71-13355513/atr)
* Listes chainées sur [capytale2.ac-paris.fr](https://capytale2.ac-paris.fr/web/c/e3b8-4712390)

# Structures de données: rappels
Les piles, files et listes sont des structures de données **linéaires**. Ce sont des types **abstraits**.

Structure de données **linéaire** : les données sont rangées sur un ligne ou une colonne.

Un **type abstrait** décrit essentiellement une interface, indépendamment du  langage de programmation.


# Files
## Definition et interface
Une file (queue ou FIFO pour first in, first out) est une collection d’objets munie  des opérations suivantes:  
 
* savoir si la file est vide (is_empty);  
* ajouter un élément dans la file (enfiler ou enqueue) en temps constant;  
* retirer et renvoyer l’élément le plus ancien de la file (defiler ou dequeue). 

C'est une structure de données utilisée en informatique pour par exemple gérer la file d'attente lors de la gestion des impressions.

{{< img src="../images/file_ex.png" caption="exemple de gestion d'une file d'attente" >}}

## Implémentations en python natif
L'implementation d'une File est imparfaite avec une liste en python pour l'opération de *defiler*. On peut utiliser l'instruction `file.pop(0)`:

```python
> F = []
> F.append(1)
> F.append(2)
> F.append(3)
> print(F)
[1,2,3]
> F.pop(0)
> print(F)
[2,3]
```

Le problème est que celle-ci ne s'effectue pas en temps constant.

## Implémentation avec l'extension `deque`
La *bibliothèque standard* possède toutefois un module nommé `collections`  qui contient quelques structures de données supplémentaires, dont le type `deque`, qui est une implémentation de file:

```python
from collections import deque
f = deque()
f.append("Premier")
f.append("Deuxieme")
print(f.popleft())
f.append("Troisieme")
while f:
  print(f.popleft())
```

affiche:

```
Premier
Deuxieme
Troisieme
```


## Application : ordonnancement des processus et chronogramme
### Le problème
Un processeur n'exécute qu'**un seul processus à la fois**. Les processus prêts à s'exécuter attendent dans une **file**, appelée *file des processus prêts*. L'*ordonnanceur* du système d'exploitation choisit à chaque fois le processus en tête de cette file.

Avec la politique du **tourniquet** (*round-robin*), chaque processus s'exécute pendant au plus une durée fixée, le **quantum**. S'il n'a pas terminé, il est interrompu et **remis en queue de file**.

Un **chronogramme** représente, au cours du temps, quel processus occupe le processeur.

### Les données
On prend 4 processus, et un quantum de **2** unités de temps :

| processus | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| date d'arrivée | 0 | 1 | 2 | 10 |
| durée | 3 | 4 | 2 | 1 |

> **Notation :** `P2(4)` désigne le processus P2 auquel il reste 4 unités de temps de calcul. La file est écrite avec sa **tête à gauche**.

### Méthode : un cycle de l'ordonnanceur
À chaque cycle, on applique toujours les mêmes étapes :

1. **Défiler** le processus en tête de la file des prêts : c'est le processus *élu*.
2. Il s'exécute pendant `d = min(quantum, durée restante)`. On reporte la tranche `debut → fin` sur le chronogramme.
3. **Enfiler** les processus arrivés pendant cette tranche (date d'arrivée inférieure ou égale à la date de fin de la tranche).
4. S'il reste du travail au processus élu, l'**enfiler** à nouveau, avec sa durée restante. Il passe donc **après** les nouveaux arrivés.

Si la file des prêts est vide alors que des processus doivent encore arriver, le processeur est **inactif** jusqu'à la prochaine arrivée.

### Construction pas à pas
**Date 0 :** seul P1 est arrivé.

File des prêts : `P1(3)`

**Cycle 1 :** P1 est élu et s'exécute de **0 à 2**. Il lui reste 1.
Pendant ce temps, P2 (arrivé à 1) et P3 (arrivé à 2) entrent dans la file, **puis** P1 est remis en queue.

File des prêts : `P2(4) P3(2) P1(1)`

| temps | 0 | 1 |
|---|---|---|
| processeur | P1 | P1 |

**Cycle 2 :** P2 est élu et s'exécute de **2 à 4**. Il lui reste 2, il est remis en queue.

File des prêts : `P3(2) P1(1) P2(2)`

| temps | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| processeur | P1 | P1 | P2 | P2 |

**Cycle 3 :** P3 est élu et s'exécute de **4 à 6**. Il a terminé : il quitte le système.

File des prêts : `P1(1) P2(2)`

**Cycle 4 :** P1 est élu. Il ne lui reste que 1 : il s'exécute de **6 à 7** et termine.

File des prêts : `P2(2)`

**Cycle 5 :** P2 est élu, s'exécute de **7 à 9** et termine.

File des prêts : vide

| temps | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| processeur | P1 | P1 | P2 | P2 | P3 | P3 | P1 | P2 | P2 |

**Date 9 :** la file des prêts est vide, mais P4 n'arrive qu'à 10. Le processeur est **inactif** de 9 à 10.

**Date 10 :** P4 arrive. File des prêts : `P4(1)`

**Cycle 6 :** P4 est élu, s'exécute de **10 à 11** et termine. Plus aucun processus : la simulation est finie.

### Récapitulatif : évolution de la file des prêts

| cycle | élu | tranche | reste | file des prêts après le cycle |
|---|---|---|---|---|
| (départ) | | | | `P1(3)` |
| 1 | P1 | 0 → 2 | 1 | `P2(4) P3(2) P1(1)` |
| 2 | P2 | 2 → 4 | 2 | `P3(2) P1(1) P2(2)` |
| 3 | P3 | 4 → 6 | 0 | `P1(1) P2(2)` |
| 4 | P1 | 6 → 7 | 0 | `P2(2)` |
| 5 | P2 | 7 → 9 | 0 | vide |
| (inactif) | | 9 → 10 | | `P4(1)` |
| 6 | P4 | 10 → 11 | 0 | vide |

### Le chronogramme complet
Chaque colonne représente une unité de temps, de `t` à `t+1`.

* ■ : le processus s'exécute
* · : le processus est arrivé et attend dans la file
* case vide : le processus n'est pas encore arrivé, ou il a terminé

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **P1** | ■ | ■ | · | · | · | · | ■ | | | | |
| **P2** | | · | ■ | ■ | · | · | · | ■ | ■ | | |
| **P3** | | | · | · | ■ | ■ | | | | | |
| **P4** | | | | | | | | | | | ■ |

Sur une seule ligne, l'occupation du processeur est :

```
temps       0    1    2    3    4    5    6    7    8    9   10   11
            |----|----|----|----|----|----|----|----|----|----|----|
processeur  | P1      | P2      | P3      | P1 | P2      | -- | P4 |
```

En Python, ce chronogramme peut se représenter par la liste des tranches `(nom, debut, fin)` :

```python
[("P1", 0, 2), ("P2", 2, 4), ("P3", 4, 6), ("P1", 6, 7), ("P2", 7, 9), ("P4", 10, 11)]
```

### Lire un chronogramme
Pour chaque processus, on définit :

* son **temps de séjour** = date de fin − date d'arrivée (le temps total passé dans le système) ;
* son **temps de réponse** = date du premier passage sur le processeur − date d'arrivée (le temps avant que le programme « réagisse »).

| processus | arrivée | 1er passage | fin | séjour | réponse |
|---|---|---|---|---|---|
| P1 | 0 | 0 | 7 | 7 | 0 |
| P2 | 1 | 2 | 9 | 8 | 1 |
| P3 | 2 | 4 | 6 | 4 | 2 |
| P4 | 10 | 10 | 11 | 1 | 0 |

Temps de séjour moyen : (7 + 8 + 4 + 1) / 4 = **5**. Temps de réponse moyen : (0 + 1 + 2 + 0) / 4 = **0,75**.

> **À retenir :** plus le quantum est petit, plus les processus obtiennent vite le processeur (bon temps de réponse), mais plus ils sont souvent interrompus. Avec un quantum supérieur ou égal à la plus grande durée, chaque processus s'exécute d'un seul bloc : on retrouve l'ordonnancement *premier arrivé, premier servi* (FIFO).


# Listes
## Principe
Le types abstrait *Liste* ne concerne pas le type *list* en python. C'est une liste *chaînée* (ou liste *liée*): une structure de données composées d’une séquence d’*éléments* de liste.

Ces éléments sont aussi appelés *noeuds* ou *maillons*.

La **tête** d’une liste est son premier *maillon*. La **queue** d’une liste, son dernier.

Chaque maillon **M** contient:

* une valeur, de n'importe quel type.
* un lien (ou pointeur) vers le maillon suivant de la séquence.

Il s'agit d'une structure *linéaire*, mais dans laquelle les éléments n'occupent pas *à priori*, des positions contigües dans la mémoire:

*illustration:*

{{< img src="../images/listeElem.png" alt="elements d" caption="elements dans une liste" >}}

Pour relier ces éléments ensembles, dans une même structure de données, il faut alors utiliser des *pointeurs*.

{{< img src="../images/listeElemPoint.png" alt="liste chainée grâce aux pointeurs" caption="liste chainée grâce aux pointeurs" >}}
L'élément **A** pointe sur **B**, qui pointe sur **C**, qui pointe sur **D**. **D**, lui, ne pointe sur ... **rien**!

La plupart du temps, le lien du dernier maillon a pour valeur *None* en python, signifiant un pointeur sur *rien*.




## Interface
On trouve en général les opérations suivantes pour l'interface d'une *Liste*:

* `est_vide` : renvoie `True` si Liste vide
* `taille` : renvoie le nombre de *maillons* de la séquence
* `get_dernier_maillon`  
* `get_maillon_indice`  
* `ajouter_debut`  
* `inserer_apres` 
* `ajouter_fin`  
* `supprimer_apres`  
* ...

## Implémentation en POO
L'implémentation est plus naturelle en *programmation orientée objet* {{< a link="/docs/NSI/structure/page3/" caption="voir le chapitre POO" >}}
> Un maillon est une instance de la classe `Maillon`

```python
class Maillon:
  def __init__(self):
    self.val = None
    self.suiv = None
```

> Une *Liste* est une instance de la classe `Liste`

```python
class Liste:
  def __init__(self):
    self.tete = None
```

Son attribut `tete`  est de type `Maillon` , ou bien vaut `None` si la liste est vide.

Cette classe ne comporte pour l'instant que sa définition de la variable `tete`, mais elle est créée pour contenir, plus tard, l'implementation des différentes méthodes prévues par l'interface.

{{< img src="../images/listeC.png" alt="liste chainée" caption="illustration d'une liste chainée" >}}
On peut alors créer une liste ainsi :

```python
ma_liste = Liste()
M1, M2, M3 = Maillon(), Maillon(), Maillon()
M1.val = 'A'
M2.val = 'C'
M3.val = 'D'
M1.suiv = M2
M2.suiv = M3
M3.suiv = None
ma_liste.tete = M1
```

> **Questions:** à votre avis, que vaut `ma_liste.tete.val` ?

> et que vaut `ma_liste.tete.suiv.val`?


## Parcours d'une liste
### Itératif

```python
M = L.tete
def affiche(M):
    s = str(M.val)
    while not M.suiv is None:
        M = M.suiv
        s += "=>" + str(M.val)
    return s
affiche(M)
# 'A=>C=>D'
```

### Récursif

```python
def affiche2(M):
    if M.suiv is None:
        return M.val
    else:
        return str(M.val) + '=>' + affiche2(M.suiv)

affiche2(L.tete)   
# 'A=>B=>C=>D'
```

## Intérêt et inconvénient par rapport aux listes en python
L'interface d'une liste chainée fournit des méthodes plus efficaces que la *Pile*, la *File* ou le *tableau*, lorsque l'on veut par exemple: **insérer**, ou **supprimer** `n` éléments dans la séquence.

{{< img src="../images/listeC2.png" alt="insertion liste chainée" caption="insertion dans une liste" >}}
Cette opération est prévue par l'interface d'une liste chainée => O(n): `inserer_apres(i)`, où `i` est l'indice de l'élément après lequel on veut *insérer*.

Avec une liste python, lorsque l'on veut insérer `n` éléments, toujours au debut de la liste, cela nécessite de décaler toutes les valeurs, à chaque insertion. C'est une opération qui est évaluée en $O(n^2)$ pour sa complexité temporelle.

Il s'agit du même problème lorsque l'on veut *insérer ou supprimer n éléments après `i`*.

Un autre avantage est la possibilité de faire pointer le dernier élément sur le premier de la liste. On créé ainsi une liste *périodique*.

**Inconvénient:** Pour accéder à un *maillon* de rang `i` dans une liste chainée, il faut remonter la liste depuis le premier élément (celui de tête), jusqu'à celui de rang `i`. Et cela se fait avec une complexité asymptotique O(n).



# Exercices

Editeur sur [capytale2.ac-paris.fr](https://capytale2.ac-paris.fr/web/c/e3b8-4712390)

## Exercice 1: Créer une liste chainée
**1.** Completer le script ci-dessous pour créer une liste chainée appelée `ma_liste` qui contiendra la éléments suivants:

`'Premier', 'Troisieme'`, `'Quatrieme'`

Vous devrez créer les maillons `M1`, `M2`, `M3` et renseigner leur contenu `M.val`:

```python
class Maillon:
  def __init__(self):
    self.val = None
    self.suiv = None
    
class Liste:
  def __init__(self):
    self.tete = None

# a compléter
```

<!--
<iframe width='100%' height='500' allowfullscreen frameborder='0' style='border:1px #d6d6d6 solid;' src="https://fr.vittascience.com/python/?link=5faa722d44d4d&mode=code"></iframe>

{{< vitta 5faa722d44d4d >}}
-->

**2.** Tester dans la console les instructions suivantes:

```python
>>> ma_liste.tete.val
>>> ma_liste.tete.suiv.val
>>> ma_liste.tete.suiv.suiv.val
```

**3.** Rendez-vous sur {{< a link="http://pythontutor.com/visualize.html#mode=edit" caption="pythontutor.com" >}}
{{< img src="../images/pythontutor.png" width="400" link="http://pythontutor.com/visualize.html#mode=edit" alt="liste chainée et pythontutor" caption="liste chainée et pythontutor" >}}

Dans la fenêtre d'edition de *pythontutor*: Coller les lignes ci-dessous et executer le script *pas à pas*

```python
class Maillon:
  def __init__(self):
    self.val = None
    self.suiv = None
    
class Liste:
  def __init__(self):
    self.tete = None
    
L = Liste()
M1, M2, M3 = Maillon(), Maillon(), Maillon()
M1.suiv = M2
M2.suiv = M3
M1.val = 'A'
M2.val = 'C'
M3.val = 'D'
L.tete = M1
```

**4.** Ajouter les lignes suivantes et dérouler le programme ligne par ligne:

```python
s = L.tete
s.val = '1'
print(L.tete.val)
print(M1.val)
```

> Qu'affiche la console? Ce résultat était-il prévisible? Pourquoi? (la copie `s = L.tete` se fait-elle par valeur ou bien par référence)

## Exercice 2: afficher les éléments de liste
On cherche à parcourir les éléments d'une liste chainée `L`.

On propose un premier algorithme itératif. Celui-ci stocke l'élément de tête de `L` dans une variable `M`.

Puis une boucle non bornée parcourt les différents maillons de `L` jusqu'à ce que `M.suiv` soit `None`, marquant le maillon de *queue*.

On affiche alors les valeurs `M.val` de ces maillons avec `print`.

Et on passe au maillon suivant: `M = M.suiv`

**1.** Ecrire le script itératif.

**2.** Adapter ce script pour en faire une fonction **recursive** qui prend en paramètre un maillon M, et affiche toutes les valeurs jusqu'à la fin de la liste. La condition d'arrêt (Base) sera `M.suiv is None`. 

La fonction doit renvoyer une chaine de caractères fabriquée de la manière suivante : `A => ... => ... => D`

Compléter après le return: 

```python
class Maillon:
  def __init__(self):
    self.val = None
    self.suiv = None
    
class Liste:
  def __init__(self):
    self.tete = None
    
L = Liste()
M1, M2, M3 = Maillon(), Maillon(), Maillon()
M1.suiv = M2
M2.suiv = M3
M1.val = 'A'
M2.val = 'C'
M3.val = 'D'
L.tete = M1

def affiche(M):
    if M.suiv is None:
        return str(M.val)  # affiche la valeur de queue
    else:

    .....
```



<!--
<iframe width='100%' height='500' allowfullscreen frameborder='0' style='border:1px #d6d6d6 solid;' src="https://fr.vittascience.com/python/?link=5faa752e1c9a3&mode=code"></iframe>

{{< vitta 5faa752e1c9a3 >}}
-->

**3.** Comment appeler cette fonction afin qu'elle affiche TOUS les éléments de la liste L, du premier (*tête*) au dernier? Tester avec la liste **ACD** décrite dans le cours.

## Exercice 3: Insertion d'un élément

{{< img src="../images/listeC2.png" alt="insertion liste chainée" caption="insertion dans une liste" >}}

Soit la liste chainée `L`: 'A' => 'C' => 'D'

On souhaite maintenant modifier la séquence de `L` créée dans l'exercice 2. On va insérer un élément de valeur `B` à la $2^e$ position:

A => B => C => D


Ajouter dans votre programme les instructions qui permettront de:
 
**1.** Créer un nouveau maillon `M4`.

**2.** Affecter 'B' comme valeur à `M4`.

**3.** Modifier le lien `M4.suiv` pour que celui-ci pointe vers le maillon de valeur 'C' (`L.tete.suiv`), qui deviendra le 3<sup>e</sup> élément de `L`. 

**4.** Modifier le lien `L.tete.suiv` pour recréer la liste chainée. (ou bien celui de `M1`, ce qui revient à la même chose).

**5.** Utiliser la fonction `affiche` pour afficher les éléments de `L`.

**6.** Que se passerait-il avec cette fonction `affiche` si on mettait `M3.suiv = M1`? (liste chainée circulaire : le dernier maillon, 'D', pointe sur le premier).

# Correction des exercices
## Exercice 1

```python
# correction de l'exercice 1
class Maillon:
  def __init__(self):
    self.val = None
    self.suiv = None
    
class Liste:
  def __init__(self):
    self.tete = None
    
ma_liste = Liste()
M1, M2, M3 = Maillon(), Maillon(), Maillon()
M1.val = 'Premier'
M2.val = 'Troisieme'
M3.val = 'Quatrieme'
M1.suiv = M2
M2.suiv = M3
M3.suiv = None
ma_liste.tete = M1

print(ma_liste.tete.val)
print(ma_liste.tete.suiv.val)
print(ma_liste.tete.suiv.suiv.val)

s = ma_liste.tete
s.val = '1'
print(ma_liste.tete.val)
print(M1.val)
```


## Exercice 2

```python
# Correction de l'exercice 2 en ligne question 2.1
M = L.tete
while not M.suiv is None:
    print(M.val)
    M = M.suiv
print(M.val)
```

Pour le script recursif:

```python
# Correction de l'exercice 2.2 en ligne

def affiche(M):
    if M.suiv is None:
        return str(M.val)
    else:
        return str(M.val) + '=>' + affiche(M.suiv)


# Correction question 2.3 en ligne
>>> print(affiche(L.tete))
'A=>B=>C=>D'
```

## Exercice 3
(à venir)

# Liens
* Retour vers la page [introduction aux structures de données: les Piles](../page2/)


