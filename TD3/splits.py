"""Exercices 2 a 4 : impurete et gain d'un jeu de donnees et de ses splits.

Un jeu de donnees est un tuple (noms des attributs, tuples) ; la classe est la
derniere colonne. Toutes les fonctions prennent la mesure d'impurete en
parametre (entropy, gini ou classificationError de impurity.py).
"""
from itertools import combinations

from impurity import impurity_split, probabilities


def class_counts(dataset):
    """Nombre de tuples par classe : {"C0": 10, "C1": 10}."""
    _, tuples = dataset
    counts = {}
    for t in tuples:
        counts[t[-1]] = counts.get(t[-1], 0) + 1
    return counts


def dataset_impurity(dataset, impurity_function):
    """Impurete du jeu de donnees entier (noeud racine)."""
    return impurity_function(probabilities(class_counts(dataset)))


def split_counts(dataset, attribute, groups=None):
    """Repartition des classes dans les fils d'un split, au format de impurity_split.

    groups=None : multiway split, un fils par valeur de l'attribut.
    groups=[["Family"], ["Sports", "Luxury"]] : un fils par groupe de valeurs.
    """
    noms, tuples = dataset
    i = noms.index(attribute)
    cnt = {}
    for t in tuples:
        if groups is None:
            fils = t[i]
        else:
            fils = next(",".join(g) for g in groups if t[i] in g)
        cnt.setdefault(fils, {})
        cnt[fils][t[-1]] = cnt[fils].get(t[-1], 0) + 1
    return cnt


def attribute_impurity(dataset, attribute, impurity_function, groups=None):
    """Impurete ponderee des fils quand on coupe sur attribute."""
    return impurity_split(split_counts(dataset, attribute, groups), impurity_function)


def gain(dataset, attribute, impurity_function, groups=None):
    """Impurete du parent moins impurete ponderee des fils.

    Avec entropy, c'est le gain d'information ; avec gini, le gain de Gini.
    """
    return (dataset_impurity(dataset, impurity_function)
            - attribute_impurity(dataset, attribute, impurity_function, groups))


def attribute_values(dataset, attribute):
    """Valeurs distinctes d'un attribut, triees."""
    noms, tuples = dataset
    i = noms.index(attribute)
    return sorted({t[i] for t in tuples})


def binary_groupings(values):
    """Toutes les facons de repartir values en 2 groupes non vides.

    Le premier groupe contient toujours values[0] : chaque partition n'apparait
    qu'une fois. Il y en a 2^(n-1) - 1 pour n valeurs.
    """
    premier, reste = values[0], values[1:]
    groupings = []
    for taille in range(len(reste)):  # le groupe 2 ne doit pas etre vide
        for avec in combinations(reste, taille):
            g1 = [premier, *avec]
            g2 = [v for v in values if v not in g1]
            groupings.append([g1, g2])
    return groupings


def continuous_splits(dataset, attribute, impurity_function):
    """Tous les splits binaires "attribut <= seuil" d'un attribut numerique.

    Les seuils sont les milieux entre deux valeurs distinctes consecutives.
    Renvoie [(seuil, impurete ponderee des fils, gain), ...].
    """
    noms, tuples = dataset
    i = noms.index(attribute)
    valeurs = attribute_values(dataset, attribute)
    parent = dataset_impurity(dataset, impurity_function)
    resultats = []
    for a, b in zip(valeurs, valeurs[1:]):
        seuil = (a + b) / 2
        cnt = {"<=": {}, ">": {}}
        for t in tuples:
            fils = "<=" if t[i] <= seuil else ">"
            cnt[fils][t[-1]] = cnt[fils].get(t[-1], 0) + 1
        impurete = impurity_split(cnt, impurity_function)
        resultats.append((seuil, impurete, parent - impurete))
    return resultats
