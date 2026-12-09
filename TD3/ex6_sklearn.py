#!/usr/bin/env python3
"""Exercice 6 : fonction parite de 4 booleens et DecisionTreeClassifier de scikit-learn.

Figures produites dans figures/ : ex6_gini_rs0.png, ex6_gini_rs1.png, ex6_gini_rs2.png
et ex6_entropy_rs0.png.
"""
import os
from itertools import product

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn import tree
from sklearn.tree import DecisionTreeClassifier

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
ATTRIBUTS = ["A", "B", "C", "D"]


def parite():
    """Jeu de donnees au format de l'enonce : les 2^4 = 16 combinaisons de T/F,
    Class = 1 si le nombre de T est pair, 0 sinon (meme convention que la Fig. 3)."""
    tuples = []
    for valeurs in product(["F", "T"], repeat=4):
        tuples.append([*valeurs, (valeurs.count("T") + 1) % 2])
    return ATTRIBUTS + ["Class"], tuples


def encoder(dataset):
    """Format accepte par fit : X ne contient que des nombres (T -> 1, F -> 0)."""
    _, tuples = dataset
    X = [[1 if v == "T" else 0 for v in t[:-1]] for t in tuples]
    y = [t[-1] for t in tuples]
    return X, y


def decrire(clf, X, y):
    """Attribut de la racine, profondeur, nombre de feuilles et precision sur les 16 tuples."""
    racine = ATTRIBUTS[clf.tree_.feature[0]]
    return (f"racine {racine}, profondeur {clf.get_depth()}, "
            f"{clf.get_n_leaves()} feuilles, precision {clf.score(X, y):.2f}")


def niveaux(clf):
    """Attributs testes a chaque niveau de l'arbre, de gauche a droite (parcours en largeur)."""
    t = clf.tree_
    res = []
    noeuds = [0]
    while noeuds:
        niveau, suivants = [], []
        for n in noeuds:
            if t.feature[n] >= 0:  # -2 pour une feuille
                niveau.append(ATTRIBUTS[t.feature[n]])
                suivants += [t.children_left[n], t.children_right[n]]
        if niveau:
            res.append(niveau)
        noeuds = suivants
    return res


def sauver(clf, fichier):
    plt.figure(figsize=(24, 8))
    tree.plot_tree(clf, feature_names=ATTRIBUTS, class_names=["0", "1"], fontsize=7)
    chemin = os.path.join(FIG_DIR, fichier)
    plt.savefig(chemin, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"      -> {chemin}")


if __name__ == "__main__":
    os.makedirs(FIG_DIR, exist_ok=True)
    data = parite()

    print("### 6a : fonction parite de 4 attributs booleens")
    print(f"  {data[0]}")
    for t in data[1]:
        print(f"  {t}")

    print("\n### 6b : format accepte par fit")
    _, tuples = data
    try:
        DecisionTreeClassifier().fit([t[:-1] for t in tuples], [t[-1] for t in tuples])
    except ValueError as e:
        print(f"  fit sur les valeurs T/F -> ValueError : {e}")
    X, y = encoder(data)
    print(f"  apres encodage T -> 1, F -> 0 : premiere ligne X = {X[0]}, y = {y[0]}")

    print("\n### 6c : generations successives")
    print("  sans changer de parametre (gini, random_state fixe pour pouvoir sauver les figures) :")
    arbres_gini = {}
    for rs in (0, 1, 2):
        clf = DecisionTreeClassifier(criterion="gini", random_state=rs).fit(X, y)
        arbres_gini[rs] = clf
        print(f"    random_state={rs} : {decrire(clf, X, y)}")
        sauver(clf, f"ex6_gini_rs{rs}.png")

    print("  attributs testes a chaque niveau (de gauche a droite) :")
    for rs, clf in arbres_gini.items():
        print(f"    random_state={rs} : " + " | ".join(" ".join(n) for n in niveaux(clf)))
    # les 16 tuples sont toutes les entrees possibles : memes predictions = meme fonction
    predictions = [list(clf.predict(X)) for clf in arbres_gini.values()]
    meme_fonction = all(p == predictions[0] for p in predictions)
    print(f"  memes predictions des 3 arbres sur les 16 entrees possibles : {meme_fonction}")

    print("  en changeant la mesure d'impurete (entropy, random_state=0) :")
    clf = DecisionTreeClassifier(criterion="entropy", random_state=0).fit(X, y)
    print(f"    {decrire(clf, X, y)}")
    # tree_.feature donne l'attribut teste a chaque noeud (-2 pour une feuille)
    meme = list(clf.tree_.feature) == list(arbres_gini[0].tree_.feature)
    print(f"    memes attributs a chaque noeud que gini avec random_state=0 : {meme}")
    print(f"    impurete de la racine : gini {arbres_gini[0].tree_.impurity[0]}, "
          f"entropy {clf.tree_.impurity[0]}")
    sauver(clf, "ex6_entropy_rs0.png")

    print("  en limitant la profondeur (max_depth, gini, random_state=0) :")
    for d in (1, 2, 3, 4):
        clf = DecisionTreeClassifier(max_depth=d, random_state=0).fit(X, y)
        print(f"    max_depth={d} : {decrire(clf, X, y)}")

    print("  10 generations sans random_state (rien n'est fixe) -> attribut de la racine :")
    racines = [ATTRIBUTS[DecisionTreeClassifier().fit(X, y).tree_.feature[0]] for _ in range(10)]
    print(f"    {racines}")
