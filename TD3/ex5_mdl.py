#!/usr/bin/env python3
"""Exercice 5 : principe MDL (Minimum Description Length) sur les deux arbres de la Fig. 2.

Encodage d'un arbre : une feuille est le nom de sa classe ("C1"), un noeud interne
est la liste de ses fils. L'arbre de gauche de l'enonce est ["C1", ["C2", "C3"]].
"""
from math import ceil, log

M = 16  # nombre d'attributs binaires du jeu de donnees
K = 3   # nombre de classes (C1, C2, C3)

# Fig. 2 : arbre de gauche (7 erreurs) et arbre de droite (4 erreurs)
ARBRE_GAUCHE = ["C1", ["C2", "C3"]]
ARBRE_DROITE = [["C1", ["C1", "C2"]], ["C2", "C3"]]
ERREURS_GAUCHE = 7
ERREURS_DROITE = 4


def bits(x):
    """Nombre de bits pour encoder un identifiant parmi x : ceil(log2(x)).
    (log(x, 2) est exact pour les valeurs utilisees ici, x < 2^29.)"""
    return ceil(log(x, 2))


def cost_tree(tree, m, k):
    """Cost(tree) : ceil(log2 m) bits par noeud interne, ceil(log2 k) bits par feuille."""
    if isinstance(tree, str):  # feuille
        return bits(k)
    return bits(m) + sum(cost_tree(fils, m, k) for fils in tree)


def cost_data(erreurs, n):
    """Cost(data|tree) : ceil(log2 n) bits par erreur de classification."""
    return erreurs * bits(n)


def compter(tree):
    """(nombre de noeuds internes, nombre de feuilles), pour verifier l'encodage."""
    if isinstance(tree, str):
        return 0, 1
    internes, feuilles = 1, 0
    for fils in tree:
        i, f = compter(fils)
        internes, feuilles = internes + i, feuilles + f
    return internes, feuilles


if __name__ == "__main__":
    print(f"### 5a : Cost(tree), avec m = {M} attributs et k = {K} classes")
    print(f"  noeud interne : ceil(log2 {M}) = {bits(M)} bits, "
          f"feuille : ceil(log2 {K}) = {bits(K)} bits")
    for nom, arbre in (("gauche", ARBRE_GAUCHE), ("droite", ARBRE_DROITE)):
        internes, feuilles = compter(arbre)
        print(f"  arbre de {nom} : {arbre}")
        print(f"      {internes} noeuds internes, {feuilles} feuilles "
              f"-> Cost(tree) = {cost_tree(arbre, M, K)} bits")

    print("\n### 5b : Cost(tree) + Cost(data|tree) selon n "
          "(n >= 7 car l'arbre de gauche fait 7 erreurs)")
    print(f"  {'n':>11} {'ceil(log2 n)':>12} {'gauche':>7} {'droite':>7}  meilleur")
    for c in range(3, 11):
        # tous les n de ]2^(c-1), 2^c] ont le meme ceil(log2 n) = c
        n_min, n_max = max(2 ** (c - 1) + 1, ERREURS_GAUCHE), 2 ** c
        total_g = cost_tree(ARBRE_GAUCHE, M, K) + cost_data(ERREURS_GAUCHE, n_max)
        total_d = cost_tree(ARBRE_DROITE, M, K) + cost_data(ERREURS_DROITE, n_max)
        meilleur = "gauche" if total_g < total_d else "droite" if total_d < total_g else "egalite"
        print(f"  {f'{n_min}..{n_max}':>11} {c:>12} {total_g:>7} {total_d:>7}  {meilleur}")
