# TD3 - Classification (arbres de décision)

NGUYEN Dinh Huy, NGUYEN Vinh Tri

Énoncé : [`td-classification.pdf`](td-classification.pdf). Consignes de rendu identiques aux TD précédents :
archive `NGUYEN-Dinh-Huy_NGUYEN-Vinh-Tri.zip`, code qui fonctionne sous Unix, compte rendu PDF en LaTeX (Word interdit).

**Python standard uniquement**, sauf `matplotlib` (exercice 1c) et `scikit-learn` (exercice 6), autorisés par l'énoncé.

## Vue d'ensemble du sujet

| Ex. | Contenu | Dépend de | Responsable |
|---|---|---|---|
| 1 | `entropy`, `gini`, `classificationError` ; tests p159 ; reproduire Fig. 4.13 | — | A |
| 2 | `impurity_split(cnt, impurity_function)` ; fonctions sur un jeu de données ; Gini de chaque attribut (multiway et binary splits) | 1 | A |
| 3 | Entropie, gain d'information, attribut continu `a3` (tous les splits), comparaison erreur / Gini | 1, 2 | A |
| 4 | Entropie et gain, Gini et gain de Gini sur A et B ; les deux critères peuvent-ils choisir des attributs différents ? | 1, 2 | B |
| 5 | MDL : fonction `Cost(tree)`, encodage des deux arbres de la Fig. 2, discussion selon `n` | — | B |
| 6 | Jeu de données parité (16 tuples), `DecisionTreeClassifier`, limites sur le type de données, variations entre générations | — | B |

Ordre conseillé : A livre d'abord `impurity.py` et `splits.py` (même incomplets, avec les signatures ci-dessous),
B commence par les exercices 5 et 6, qui ne dépendent de rien, puis fait l'exercice 4 avec les fonctions de A.

## Interface commune

À fixer **avant** de coder, pour que B puisse travailler en parallèle.

```python
# impurity.py (A) - exercice 1
def entropy(probs) -> float              # log en base 2 ; 0 * log(0) = 0
def gini(probs) -> float
def classificationError(probs) -> float
#   probs : liste de probabilites (pas forcement binaire) de somme 1

def impurity_split(cnt, impurity_function) -> float   # exercice 2a
#   cnt = {"N1": {"C0": 4, "C1": 3}, "N2": {"C0": 2, "C1": 3}}
#   moyenne des impuretes des noeuds fils, ponderee par leur nombre de tuples

# splits.py (A) - exercices 2 a 4
# Un jeu de donnees est un tuple (noms_attributs, tuples) ; la classe est la DERNIERE colonne.
def class_counts(dataset) -> dict                     # {"C0": 10, "C1": 10}
def dataset_impurity(dataset, impurity_function) -> float
def split_counts(dataset, attribute, groups=None) -> dict
#   renvoie un cnt au format de impurity_split
#   groups=None : multiway split (une branche par valeur)
#   groups=[["Family"], ["Sports", "Luxury"]] : binary split (une branche par groupe de valeurs)
def attribute_impurity(dataset, attribute, impurity_function, groups=None) -> float
def gain(dataset, attribute, impurity_function, groups=None) -> float
#   impurete du parent - impurete ponderee des fils (gain d'information si entropy)
def attribute_values(dataset, attribute) -> list      # valeurs distinctes, triees
def binary_groupings(values) -> list                  # toutes les partitions en 2 groupes non vides
def continuous_splits(dataset, attribute, impurity_function) -> list
#   pour un attribut numerique : [(seuil, impurete, gain), ...] pour chaque split "<= seuil" possible

# datasets.py (A) - les jeux de donnees de l'enonce, recopies tels quels
CUSTOMERS   # exercice 2
EX3         # exercice 3 (a3 est un float)
EX4         # exercice 4

# affichage.py (A) - affichage commun aux scripts ex*.py
def titre(texte)                                      # "### 4a : ..."
def statut(valeur, attendu, decimales=3) -> str       # "ok" ou "ERREUR"
def afficher_split(dataset, attribut, mesure, groups=None) -> float
#   classes de chaque fils puis impurete ponderee (renvoyee)
def afficher_classement(scores, plus_grand=False) -> str
#   tableau trie + "-> meilleur" ; plus_grand=True pour un gain
def comparer_attributs(dataset, attributs, mesure) -> str
#   afficher_split pour chaque attribut, puis le meilleur (plus petite impurete)
```

## Installation

Le même venv qu'au TD2, à côté du dossier `TD3/` :

```
python3 -m venv ../venv-bigdata
source ../venv-bigdata/bin/activate
pip3 install -r requirements.txt
```

`requirements.txt` : `matplotlib==3.11.2`, `scikit-learn==1.9.1` (testé avec Python 3.14).

## Exécution

Depuis le dossier `TD3/`, venv activé (chaque script tourne en quelques secondes) :

| Commande | Contenu | Responsable |
|---|---|---|
| `python3 ex1.py` | 1b : comparaison avec les valeurs p159 ; 1c : `figures/ex1_impurete.png` | A |
| `python3 ex2.py` | 2a à 2h | A |
| `python3 ex3.py` | 3a à 3f | A |
| `python3 ex4.py` | 4a à 4c | B |
| `python3 ex5_mdl.py` | 5a et 5b | B |
| `python3 ex6_sklearn.py` | 6a à 6c, figures `figures/ex6_*.png` | B |

## Répartition du travail

### Personne A — NGUYEN Vinh Tri : fonctions d'impureté et de split (ex. 1 à 3)

- [x] `impurity.py` : `entropy`, `gini`, `classificationError`, `impurity_split`
- [x] `ex1.py` : tests p159 (`[0.0, 1.0]`, `[0.1667, 0.8333]`, `[0.5, 0.5]`) et Fig. 4.13 → `figures/ex1_impurete.png`
  → **les 9 valeurs sont identiques au livre**
- [x] `datasets.py` : les jeux de données des exercices 2, 3 et 4
- [x] `splits.py` : fonctions de l'interface ci-dessus (multiway, binary, attribut continu)
- [x] `ex2.py` : 2a (0.486 ok ; 2e dictionnaire 0.371) puis 2b à 2g → meilleur attribut `Car Type` (0.1625)
- [x] `ex3.py` : 3a à 3f → meilleur split `a1` pour les trois mesures ; meilleur split de `a3` : `a3 <= 2.0` (gain 0.1427)
- [x] Compte rendu : `rapport/section1.tex`, `section2.tex`, `section3.tex` (compilation testée avec le préambule du TD2)

Pour l'exercice 4 (B) : les fonctions marchent déjà sur `EX4`, par exemple
`gain(EX4, "A", entropy)` = 0.2813 et `gain(EX4, "A", gini)` = 0.1371.

### Personne B — NGUYEN Dinh Huy : exercices 4 à 6 et rendu

- [x] `ex4.py` : 4a à 4c avec les fonctions de A → gain d'information : **A** (0.2813 contre 0.2564) ;
  gain de Gini : **B** (0.1633 contre 0.1371) → les deux critères choisissent des attributs différents
- [x] `ex5_mdl.py` : `cost_tree(tree, m, k)`, `cost_data(erreurs, n)` ; arbre de droite encodé
  `[["C1", ["C1", "C2"]], ["C2", "C3"]]` → Cost(tree) = 14 (gauche) et 26 (droite) ; gauche meilleur si n ≤ 8,
  égalité pour 9 ≤ n ≤ 16, droite meilleur si n ≥ 17
- [x] `ex6_sklearn.py` : parité de 4 booléens (Class = 1 si le nombre de T est pair, **même convention que la Fig. 3**),
  `fit` refuse T/F (`ValueError`) → encodage 1/0 ; arbres gini avec `random_state` 0, 1, 2 (racine B, D, A) et entropy
  → toujours profondeur 4 et 16 feuilles ; figures `figures/ex6_*.png` (200 dpi)
- [x] Compte rendu : `rapport/section4.tex`, `section5.tex`, `section6.tex`, et `rapport/rapport.tex` (modèle du TD2)
- [x] `requirements.txt` (`matplotlib`, `scikit-learn`, testé dans un venv neuf)
- [x] Archive `NGUYEN-Dinh-Huy_NGUYEN-Vinh-Tri.zip` (sans `__pycache__/` ni l'énoncé, fins de ligne LF comme au TD2)

`figures/ex1_impurete.png` a été régénérée avec l'environnement de `requirements.txt` (matplotlib 3.11.2 au lieu de
3.9.2) : même courbes, mais la figure est maintenant identique à celle que produit `python3 ex1.py`.

### Ensemble, à la fin

- [ ] Relire tout le compte rendu et vérifier que chaque chiffre cité est celui qu'affichent les scripts
- [ ] Relancer tous les scripts depuis l'archive décompressée, sous Linux

## Remarques techniques

- **Entropie** : `from math import log`, base 2 avec `log(p, 2)`. Les probabilités nulles doivent être ignorées
  (0 · log 0 = 0), sinon `log(0)` lève une erreur. Mêmes valeurs attendues que p159 du livre : entropie 0, 0.650, 1 ;
  Gini 0, 0.278, 0.5 ; erreur 0, 0.167, 0.5.
- **`impurity_split`** : chaque fils a un poids `n_fils / n_total` ; vérifier 0.486 sur l'exemple de l'énoncé.
- **Binary splits de `Car Type`** (2e) : 3 valeurs → 3 regroupements en 2 groupes. Générer les regroupements par
  programme (`binary_groupings`) plutôt qu'à la main, pour les réutiliser ailleurs.
- **Attribut continu `a3`** (3c) : trier les valeurs distinctes et tester chaque seuil `a3 <= v` (ou le milieu entre
  deux valeurs consécutives) ; afficher un tableau seuil / entropie / gain.
- **Gain** : même formule pour les trois mesures, `impureté(parent) - impurité_pondérée(fils)`. Le gain
  d'information est le cas `entropy` ; le « gain de l'indice de Gini » (4b) est le cas `gini`.
- **Customer ID** (2h) : un tuple par valeur → Gini nul, mais aucune capacité de généralisation (chaque nouvel
  identifiant est inconnu) ; c'est le problème des attributs à très nombreuses valeurs (cf. gain ratio).
- **MDL** (5) : m = 16 attributs → ⌈log2 16⌉ bits par nœud interne ; k = 3 classes → ⌈log2 3⌉ bits par feuille ;
  `from math import log, ceil`. Encodage suggéré pour l'arbre de droite : `[["C1", ["C1", "C2"]], ["C2", "C3"]]`.
- **scikit-learn** (6) : `fit` n'accepte que des nombres (encoder T/F en 1/0). Sur la parité, tous les attributs ont
  un gain nul à la racine : à égalité, sklearn choisit l'attribut au hasard, d'où des arbres différents d'une
  exécution à l'autre si `random_state` n'est pas fixé.
- Mêmes conventions qu'au TD2 : un script par exercice qui affiche les résultats, figures dans `figures/`,
  compte rendu dans `rapport/`, chaque chiffre du compte rendu doit être produit par un script.

## Arborescence

```
TD3/
├── impurity.py         # A
├── splits.py           # A
├── datasets.py         # A
├── affichage.py        # A : affichage commun aux ex*.py
├── ex1.py, ex2.py, ex3.py           # A
├── ex4.py, ex5_mdl.py, ex6_sklearn.py   # B
├── figures/            # ex1_*.png (A), ex6_*.png (B)
├── rapport/            # section1-3.tex (A), rapport.tex + section4-6.tex (B)
└── requirements.txt    # B
```
