---
title: graphes
description: graphes, morphologie, implementation
weight: 40
---

Ce cours comporte plusieurs pages:


* [cours sur les graphes. Term NSI](../page5/)
* [algorithmes de parcours des graphes](../page65/)
* [TP 1 sur l'implementation en python des graphes](../page6/)
* [TP 2 sur la coloration d'un graphe](../page63/)
* [TP sur les algorithmes de parcours des graphes (app en ligne)](../page61/)
* [algorithme de Dijkstra](../page64/)
* [Protocoles de routage](../../architecture/page3/)



# Graphes
Les graphes et les arbres permettent de construire des schémas qui mettent en évidence une structure sur des données.

{{< img src="../images/graphe_intro.png" width="400" alt="modelisation reseau social" caption="graphe modélisant un réseau social" >}}

> **Au programme de Terminale NSI** : graphes, structures relationnelles. Sommets, arcs, arêtes, graphes orientés ou non orientés. Modéliser des situations sous forme de graphes. Écrire les implémentations correspondantes d'un graphe : matrice d'adjacence, liste de successeurs / de prédécesseurs. Passer d'une représentation à une autre.
>
> Les parcours (en largeur, en profondeur) sont traités dans la page [algorithmes de parcours des graphes](../page65/).

## 1. Définitions

### 1.1 Graphe
On appelle **graphe** la donnée d'un ensemble fini V de points (les **sommets** du graphe, *vertices* en anglais) et d'un ensemble E de liens entre ces points (*edges*).

$$G = (V,E)$$

L'ensemble E de liens peut être vu comme une relation **R** sur V &#xD7; V.

Un graphe peut servir à modéliser un réseau d'ordinateurs, un réseau social, les distances entre villes par la route, les états successifs d'un jeu...

### 1.2 Graphe orienté, non orienté

* Lorsque la relation est **symétrique** (l'existence d'un lien entre un sommet s<sub>1</sub> et un sommet s<sub>2</sub> est réciproque), le graphe est dit **non orienté**. Un lien est appelé une **arête**, et se dessine par un segment. *Exemple : la relation « être ami avec » sur Facebook.*

* Lorsque la relation n'est **pas symétrique**, le graphe est dit **orienté**. Un lien est appelé un **arc**, et se dessine par une flèche. *Exemple : la relation « suivre » sur Twitter/X.*

{{< img src="../images/fig54.png" width="400" alt="graphe orienté/non orienté" caption="graphe orienté/non orienté" >}}

### 1.3 Graphe pondéré
Des **poids** peuvent être associés aux liens d'un graphe, par exemple pour représenter une distance, une durée ou un coût. Il s'agit alors d'un **graphe pondéré**.

{{< img src="../images/fig1.png" width="400" alt="exemple de graphe pondéré" caption="exemple de graphe pondéré" >}}

### Application : choisir le graphe adapté

> *Question:* Pour chacun des exemples suivants, choisir le type de graphe adapté parmi: graphe orienté/non orienté, pondéré, non connexe, sans cycle. Préciser également ce que représentera un *sommet*, et ce qui sera une *arête* (ou un *arc*).

* un réseau de villes reliées par des routes, comportant l'information de leur longueur (en km). Toutes les villes sont supposées être reliées par au moins une route. Ces routes sont toutes en double sens.
* un réseau social de type Facebook, où les participants ont des liens d'*amitié* entre eux. Ce lien est réciproque (si Marcel est ami avec Justine, alors Justine est aussi amie avec Marcel). Les sous-réseaux ne sont pas tous reliés entre eux. (Il existe au moins deux groupes A et B complètement indépendants: aucune des personnes de A n'est amie avec celles de B).
* un réseau social de type Twitter/X: les participants ont des *followers*. Cette relation n'est pas réciproque. Les followers suivent les participants qui partagent les mêmes centres d'intérêt.
* une partie de jeu de morpion (tic-tac-toe), où les états de la partie sont liés aux états suivants possibles.

## 2. Vocabulaire

### 2.1 Voisins, successeurs, degré

* Deux sommets reliés par une arête sont **adjacents** : on dit aussi qu'ils sont **voisins**.
* Dans un graphe orienté, s'il existe un arc de u vers v, on dit que v est un **successeur** de u, et que u est un **prédécesseur** de v.
* Le **degré** d'un sommet s est le nombre d'arêtes qui relient ce sommet à d'autres sommets (une boucle, arête d'un sommet vers lui-même, compte double).
* Pour un *graphe orienté*, on distingue :
    * le **degré sortant** : nombre d'arcs qui **partent** du sommet (nombre de successeurs) ;
    * le **degré entrant** : nombre d'arcs **dirigés vers** le sommet (nombre de prédécesseurs).

*Exemple : sur Twitter/X, le degré entrant d'un utilisateur est son nombre de followers, son degré sortant est le nombre de comptes qu'il suit.*

### 2.2 Chemins et cycles

* Un **chemin** est une suite d'arêtes consécutives : s<sub>0</sub>s<sub>1</sub>, s<sub>1</sub>s<sub>2</sub>, ..., s<sub>k-1</sub>s<sub>k</sub>, où chaque s<sub>i</sub>s<sub>i+1</sub> appartient à E. On le note plus simplement s<sub>0</sub> – s<sub>1</sub> – ... – s<sub>k</sub>. Dans un graphe orienté, les arcs doivent être parcourus dans le sens des flèches. *(En mathématiques, on réserve souvent le mot **chaîne** aux graphes non orientés et le mot **chemin** aux graphes orientés.)*
* La **longueur** d'un chemin est son nombre d'arêtes.
* Un chemin est **fermé** si son sommet de départ et son sommet d'arrivée sont identiques.
* Un **cycle** est un chemin fermé dont **toutes les arêtes sont distinctes**.

{{< img src="../images/fig7.png" width="400" alt="cycle dans un graphe" caption="cycle dans un graphe" >}}

*Exemple, sur le graphe ci-dessous (fig51) :*

* 0 – 1 – 3 est un chemin de longueur 2 ;
* 0 – 1 – 2 – 0 est un cycle de longueur 3 ;
* 0 – 1 – 0 est un chemin fermé, mais **pas un cycle** : l'arête 0–1 est utilisée deux fois.

{{< img src="../images/fig51.png" width="300" alt="graphe exemple" caption="graphe exemple, utilisé dans toute la suite" >}}

### 2.3 Connexité, graphe complet

* Lorsqu'un graphe non orienté est en *un seul morceau*, c'est-à-dire lorsqu'il existe, **pour tout couple** de sommets s<sub>1</sub> et s<sub>2</sub>, un chemin les reliant, le graphe est dit **connexe**.

{{< img src="../images/connexe.png" width="400" alt="graphes connexe/non connexe" caption="graphes connexe/non connexe" >}}

* Un graphe orienté est **fortement connexe** si, pour tout couple de sommets (u, v), il existe un chemin de u vers v **et** un chemin de v vers u.
* Un graphe est **complet** si tous ses sommets sont adjacents deux à deux.

> Un **arbre** est un cas particulier de graphe : un graphe non orienté, **connexe** et **sans cycle**, dans lequel on a choisi un sommet appelé **racine**. Voir la page [arbres](/docs/NSI/structure/page4/).

## 3. Mesures sur un graphe
On note **N** le nombre de sommets et **A** le nombre d'arêtes du graphe.

* **Ordre** : le nombre de ses sommets, N.
* **Taille** : le nombre de ses arêtes (ou de ses arcs), A.
* **Degré** d'un sommet : voir 2.1.
* **Distance** entre deux sommets : longueur du **plus court** chemin qui les relie.
* **Diamètre** : la **plus grande distance** entre deux sommets du graphe.

### 3.1 Somme des degrés
**Propriété** (lemme des poignées de main) : dans un graphe non orienté, la somme des degrés de tous les sommets est égale à **deux fois** le nombre d'arêtes.

En effet, chaque arête a deux extrémités : elle est comptée une fois dans le degré de chacune d'elles.

*Conséquence* : la somme des degrés est toujours paire. Par exemple, dans un groupe de 5 personnes, il est impossible que chacune ait exactement 3 amis, car 5 × 3 = 15 est impair.

### 3.2 Graphe complet et densité
Dans un graphe **complet non orienté** à N sommets, chaque sommet est relié aux N − 1 autres et chaque arête est comptée deux fois. Le nombre d'arêtes est donc :

$$\tfrac{N \times (N-1)}{2}$$

Pour un graphe **orienté complet** (un arc dans chaque sens, sans boucle), il y a N × (N − 1) arcs.

La **densité** D d'un graphe est une indication générale de sa connectivité : elle indique s'il y a beaucoup ou peu d'arêtes. C'est le rapport entre le nombre d'arêtes existantes et leur nombre maximal possible. Pour un graphe non orienté :

$$D = \tfrac{2 \times A}{N \times (N-1)}$$

Pour un graphe orienté, D = A / (N × (N − 1)).

La densité est comprise entre 0 et 1. Le graphe est *creux* si sa densité est proche de zéro, et *dense* si elle se rapproche de 1. Un graphe complet a une densité égale à 1.

### 3.3 Exemple
Sur le graphe exemple (fig51), dont les arêtes sont 0–1, 0–2, 1–2, 1–3 et 2–3 :

| Mesure | Valeur |
| --- | --- |
| Ordre | N = 4 |
| Taille | A = 5 |
| Degrés | deg(0) = 2, deg(1) = 3, deg(2) = 3, deg(3) = 2. Somme : 10 = 2 × 5 |
| Densité | 2 × 5 / (4 × 3) = 10/12 ≈ 0,83 : graphe plutôt dense |
| Distances | 1 pour tous les couples de sommets adjacents ; d(0, 3) = 2 (chemin 0 – 1 – 3) |
| Diamètre | 2 |
| Morphologie | non orienté, connexe, non complet (0 et 3 ne sont pas voisins), avec cycles |

### 3.4 Matrice des distances et diamètre
Pour un graphe plus grand, on peut ranger toutes les distances dans un tableau : la **matrice des distances**. À la ligne i et à la colonne j, on écrit la distance entre les sommets i et j. *Attention : ce n'est pas une matrice d'adjacence (voir 4.2), qui n'indique que les liens directs.*

Soit le réseau social ci-dessous:

{{< img src="../images/reseau1.png" width="400" caption="un réseau social" >}}

Exemple issu de la page [PythonLycee - auteur Franck CHEVRIER](https://notebook.basthon.fr/?from=https://raw.githubusercontent.com/PythonLycee/PyLyc/master/SNT_Graphes_Reseaux_Sociaux_vd.ipynb)

Simplifions la représentation de ce réseau social en un *graphe*:

{{< img src="../images/reseau2.png" width="400" caption="avec étiquettes aux sommets" >}}

Et construisons la matrice des distances, qui indique la longueur du plus court chemin d'un sommet à l'autre :

{{< img src="../images/reseau3.png" width="400" caption="matrice des distances entre sommets" >}}

Une fois la matrice établie, on lit le **diamètre** du graphe : c'est la plus grande valeur du tableau. Ici, il vaut 3.

Les cases qui contiennent 1 correspondent aux sommets directement liés : on retrouve ainsi la matrice d'adjacence.

*Dans un graphe plus grand, la détermination du plus court chemin entre 2 sommets nécessite un algorithme. Par exemple, l'algorithme [BFS](/docs/SNT_2nde/pages/pages_algo/graphes/page2/) ou bien l'algorithme de [Dijkstra](/docs/SNT_2nde/pages/pages_algo/graphes/page4/)*.

### 3.5 Les sept ponts de Königsberg : graphes eulériens
**Théorème d'Euler** (pour un graphe connexe) :

* il existe un **cycle** qui passe une et une seule fois par chaque arête si et seulement si **tous les sommets sont de degré pair** ;
* il existe un **chemin** qui passe une et une seule fois par chaque arête si et seulement si **0 ou 2 sommets** sont de degré impair. S'il y en a deux, le chemin commence par l'un et se termine par l'autre.

Le graphe des ponts de Königsberg a 4 sommets de degré impair (3, 3, 3 et 5) : la promenade est impossible, avec ou sans retour au point de départ.

## 4. Implémentations
Plusieurs représentations sont possibles pour stocker un graphe en mémoire. On les classe en 2 catégories:

* les représentations **matricielles** : la matrice d'adjacence ;
* les représentations par **listes d'adjacence** : listes des voisins, des successeurs ou des prédécesseurs, sous forme de liste de listes ou de dictionnaire.

### 4.1 L'interface
Quelle que soit l'implémentation choisie, on souhaite disposer des opérations suivantes :

| Opération | Rôle |
| --- | --- |
| `ajouter_sommet(G, s)` | ajoute le sommet s au graphe |
| `ajouter_arete(G, s, t)` | ajoute l'arête s–t (ou l'arc s → t pour un graphe orienté) |
| `sont_voisins(G, s, t)` | renvoie `True` si s et t sont directement liés |
| `voisins(G, s)` | renvoie la liste des voisins (ou des successeurs) de s |

Toutes les représentations ci-dessous concernent le graphe exemple (fig51).

### 4.2 Matrice d'adjacence
Les sommets sont numérotés de 0 à N − 1. On construit un tableau à N lignes et N colonnes : la case de la ligne i et de la colonne j vaut 1 si les sommets i et j sont liés, 0 sinon.

$$\begin{pmatrix} 0 & 1 & 1 & 0 \\\ 1 & 0 & 1 & 1 \\\ 1 & 1 & 0 & 1 \\\ 0 & 1 & 1 & 0 \end{pmatrix}$$

En Python, on utilise une liste de listes, en présentant les sous-listes l'une sous l'autre :

```python
M = [[0, 1, 1, 0],
     [1, 0, 1, 1],
     [1, 1, 0, 1],
     [0, 1, 1, 0]]
```

Avec la première sous-liste `[0, 1, 1, 0]`, le sommet 0 est lié aux sommets 1 et 2, ce qui est signifié par le *1* aux index 1 et 2. La case ligne i, colonne j s'obtient avec `M[i][j]`.

```python
def sont_voisins(M, i, j):
    return M[i][j] == 1

def ajouter_arete(M, i, j):
    M[i][j] = 1
    M[j][i] = 1    # graphe non orienté : on remplit les deux cases
```

* **Graphe non orienté** : la matrice est **symétrique** par rapport à sa diagonale (`M[i][j] == M[j][i]`). Le degré du sommet i est la somme de la ligne i.
* **Graphe orienté** : la matrice n'est en général pas symétrique. Convention : `M[i][j] = 1` signifie qu'il y a un arc **de i vers j**. La **ligne** i donne alors les successeurs de i, et la **colonne** j les prédécesseurs de j.
* **Graphe pondéré** : cette représentation est particulièrement adaptée aux graphes pondérés. On remplace le *1* par le poids de l'arête. La valeur 0 signifie alors « pas d'arête » (si un poids peut valoir 0, on utilise plutôt `None` ou `float('inf')`).

> *Question:* représenter le graphe pondéré dont la matrice d'adjacence est donnée ci-dessous:

$$\begin{pmatrix} 0 & 10 & 10 & 9 \\\ 10 & 0 & 5 & 10 \\\ 10 & 5 & 0 & 10 \\\ 9 & 10 & 10 & 0 \end{pmatrix}$$

> *Question:* représenter le graphe orienté pondéré dont la matrice d'adjacence est donnée ci-dessous (`M[i][j]` est le poids de l'arc i → j):

$$\begin{pmatrix} 0 & 10 & 0 & 9 \\\ 0 & 0 & 5 & 0 \\\ 0 & 0 & 0 & 10 \\\ 0 & 10 & 0 & 0 \end{pmatrix}$$

### 4.3 Liste d'adjacence (liste de voisins)
On range, à l'index i d'une liste, la liste des voisins du sommet i :

```python
L = [[1, 2],       # voisins du sommet 0
     [0, 2, 3],    # voisins du sommet 1
     [0, 1, 3],    # voisins du sommet 2
     [1, 2]]       # voisins du sommet 3
```

La première sous-liste correspond aux liens que forme le sommet 0 : ici, avec les sommets 1 et 2.

```python
def sont_voisins(L, i, j):
    return j in L[i]

def ajouter_arete(L, i, j):
    L[i].append(j)
    L[j].append(i)    # graphe non orienté
```

Le degré du sommet i est `len(L[i])`.

### 4.4 Graphe avec étiquettes : dictionnaire d'adjacence
Lorsque les sommets portent des noms, on utilise un *dictionnaire*. Les clés sont les étiquettes des sommets, et les valeurs la liste des sommets adjacents:

```python
D = {'a': ['b', 'c'], 'b': ['a', 'c', 'd'], 'c': ['a', 'b', 'd'], 'd': ['b', 'c']}
```

{{< img src="../images/fig52.png" width="400" alt="graphe correspondant au dictionnaire D" caption="graphe correspondant au dictionnaire D" >}}

C'est le même graphe que le graphe exemple, avec a = 0, b = 1, c = 2 et d = 3.

> *Question:* Représenter la matrice d'adjacence équivalente.

Pour un **graphe pondéré**, la valeur associée à chaque sommet peut être un dictionnaire `{voisin: poids}` :

```python
routes = {'Toulon': {'Marseille': 64, 'Nice': 150},
          'Marseille': {'Toulon': 64, 'Aix': 30},
          # ... une entrée par ville
         }
```

### 4.5 Graphe orienté : listes de successeurs et de prédécesseurs
Cette représentation est particulièrement adaptée aux *graphes orientés*.

{{< img src="../images/fig55.png" width="400" alt="graphe orienté" caption="graphe orienté" >}}

On associe à chaque sommet la liste de ses successeurs:

*sommet => liste des sommets suivants*

```
0 => 1, 2
1 => ...
2 => ...
3 => ...
```

Le sommet 0 a 2 successeurs, les sommets 1 et 2.

> *Question:* Compléter la liste de successeurs.

Il peut être nécessaire d'établir aussi, pour chaque sommet, la liste de ses prédécesseurs (par exemple pour connaître rapidement le degré entrant d'un sommet):

*sommet => liste des sommets précédents*

```
0 => (aucun)
1 => 0
2 => ...
3 => ...
```

> *Question:* Compléter la liste de prédécesseurs.

En Python, on utilise un dictionnaire dont les valeurs sont les listes de successeurs. Un sommet sans successeur figure quand même dans le dictionnaire, avec une liste vide :

```python
graphe1 = {'A': ['B', 'C'],
           'B': ['D'],
           'C': ['D'],
           'D': []}
```

* degré sortant de s : `len(graphe1[s])` ;
* degré entrant de s : il faut compter les sommets dont la liste contient s (ou utiliser le dictionnaire des prédécesseurs).

**Variante en programmation objet.** On peut reprendre le principe de la [liste chaînée](/docs/NSI/structure/page21/), dans laquelle chaque maillon connaît son suivant. Ici, un sommet peut avoir plusieurs successeurs : l'attribut `suiv` est donc une liste, qui contient les **objets** successeurs.

```python
class Sommet:
    def __init__(self, val):
        self.val = val     # étiquette du sommet
        self.suiv = []     # liste des sommets successeurs

S0 = Sommet(0)
S1 = Sommet(1)
S2 = Sommet(2)
S0.suiv.append(S1)
S0.suiv.append(S2)
```

### 4.6 Comparer les représentations

| | Matrice d'adjacence | Liste / dictionnaire d'adjacence |
| --- | --- | --- |
| Mémoire occupée | N × N cases, même si le graphe a peu d'arêtes | proportionnelle à N + A |
| Tester si i et j sont voisins | immédiat : `M[i][j]` | il faut parcourir la liste des voisins de i |
| Obtenir les voisins de i | parcourir toute la ligne i (N cases) | immédiat : `L[i]` |
| Adaptée pour... | les graphes **denses**, les graphes pondérés | les graphes **creux** (la plupart des réseaux réels), les parcours |

*Exemple : un réseau social d'un million de membres, ayant chacun 200 amis en moyenne, a une densité d'environ 0,0002. Sa matrice d'adjacence compterait 10<sup>12</sup> cases, presque toutes nulles : la liste d'adjacence s'impose.*

### Passer d'une représentation à une autre
De la matrice à la liste d'adjacence : pour chaque ligne i, on relève les numéros de colonnes j pour lesquels `M[i][j]` est non nul.

```python
def matrice_vers_liste(M):
    n = len(M)
    L = []
    for i in range(n):
        voisins_i = []
        for j in range(n):
            if M[i][j] != 0:
                voisins_i.append(j)
        L.append(voisins_i)
    return L
```

De la liste à la matrice : on part d'une matrice remplie de 0, puis on place un 1 pour chaque voisin.

```python
def liste_vers_matrice(L):
    n = len(L)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in L[i]:
            M[i][j] = 1
    return M
```

*Attention : `[[0] * n] * n` ne convient pas. Cette expression crée n références vers la* même *liste : modifier une ligne les modifie toutes.*

### 4.7 Une classe `Graphe`
On peut encapsuler l'une de ces représentations dans une classe qui fournit l'interface du 4.1. Voici un graphe non orienté stocké dans un dictionnaire d'adjacence :

```python
class Graphe:
    def __init__(self):
        self.adj = {}                    # dictionnaire d'adjacence

    def ajouter_sommet(self, s):
        if s not in self.adj:
            self.adj[s] = []

    def ajouter_arete(self, s, t):
        self.ajouter_sommet(s)
        self.ajouter_sommet(t)
        if t not in self.adj[s]:         # évite les doublons
            self.adj[s].append(t)
            self.adj[t].append(s)

    def sont_voisins(self, s, t):
        return s in self.adj and t in self.adj[s]

    def voisins(self, s):
        return self.adj[s]
```

Exemple d'utilisation :

```python
>>> g = Graphe()
>>> for s, t in [('a', 'b'), ('a', 'c'), ('b', 'c'), ('b', 'd'), ('c', 'd')]:
...     g.ajouter_arete(s, t)
>>> g.voisins('b')
['a', 'c', 'd']
>>> g.sont_voisins('a', 'd')
False
```

Le code qui utilise la classe ne dépend pas de la façon dont le graphe est stocké : on pourrait remplacer le dictionnaire par une matrice sans le modifier.

## À retenir
* Un graphe G = (V, E) est un ensemble de **sommets** reliés par des **arêtes** (graphe non orienté) ou des **arcs** (graphe orienté). Il peut être **pondéré**.
* **Degré** d'un sommet : nombre d'arêtes qui y aboutissent ; dans un graphe orienté, degré **entrant** et degré **sortant**. **Somme des degrés = 2 × nombre d'arêtes.**
* **Chemin** : suite d'arêtes consécutives ; **cycle** : chemin fermé sans arête répétée.
* **Connexe** : d'un seul morceau. **Complet** : tous les sommets sont voisins deux à deux, soit N(N − 1)/2 arêtes.
* **Ordre** N, **taille** A, **densité** 2A / (N(N − 1)), **diamètre** : plus grande distance entre deux sommets.
* Implémentations : **matrice d'adjacence** (graphes denses, test d'arête immédiat), **liste** ou **dictionnaire d'adjacence** (graphes creux, accès immédiat aux voisins), listes de **successeurs** et de **prédécesseurs** pour les graphes orientés.

## Suite
* **Modéliser le réseau internet**

[Lien vers la page: réseau internet](/docs/NSI/architecture/page3/)

* **Cas particulier d'un arbre: un graphe hiérarchique**

[Lien vers la page *arbres*](/docs/NSI/structure/page4/)

# Liens
## adaptés à la term NSI
* Exercices simples sur la morphologie des graphes avec corrections: [hmalherbe.fr](http://hmalherbe.fr/thalesm/gestclasse/documents/Terminale_NSI/2020-2021/Exercices/Exercices_Graphes.html)
* Algorithmes et structures de données utilisant la programmation orientée objet : [https://notebooks.lecluse.fr/python/nsi/terminale/graphes/algorithmique/poo/tp/2020/08/17/nsi_t_algo_graphes.html#Exemples-de-graphes](https://notebooks.lecluse.fr/python/nsi/terminale/graphes/algorithmique/poo/tp/2020/08/17/nsi_t_algo_graphes.html#Exemples-de-graphes)
* Notebook: [PythonLycee - auteur Franck CHEVRIER](https://notebook.basthon.fr/?from=https://raw.githubusercontent.com/PythonLycee/PyLyc/master/SNT_Graphes_Reseaux_Sociaux_vd.ipynb)
* Cours [G. Lassus - ac-Bordeaux](https://glassus.github.io/terminale_nsi/T1_Structures_de_donnees/1.4_Graphes/cours/)
## plus loin, pour approfondir
* Cours et algorithmes sur les graphes : [DUT Paris Orsay](https://efreidoc.fr/L3/Th%C3%A9orie%20des%20graphes/Cours/2006-07.cours.tdg.pdf) (format vignettes)
* Cours détaillé: [Christine Solnon, CNRS](https://perso.liris.cnrs.fr/christine.solnon/polyGraphes.pdf) (pdf)
