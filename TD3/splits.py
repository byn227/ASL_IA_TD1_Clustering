# Exercices 2 a 4 : impurete et gain d'un jeu de donnees
# dataset = (noms des attributs, tuples), la classe est la derniere colonne
from itertools import combinations

from impurity import impurity_split, node_impurity


def compter(dataset, cle):
    # range chaque tuple dans le fils cle(t) et compte les classes
    # -> {fils: {classe: nb}}
    cnt = {}
    for t in dataset[1]:
        fils = cle(t)
        if fils not in cnt:
            cnt[fils] = {}
        cnt[fils][t[-1]] = cnt[fils].get(t[-1], 0) + 1
    return cnt


def class_counts(dataset):
    return compter(dataset, lambda t: "tout")["tout"]


def dataset_impurity(dataset, impurity_function):
    return node_impurity(class_counts(dataset), impurity_function)


def attribute_values(dataset, attribute):
    i = dataset[0].index(attribute)
    return sorted(set(t[i] for t in dataset[1]))


def split_counts(dataset, attribute, groups=None):
    # groups = None : un fils par valeur (multiway)
    # groups = [["Family"], ["Sports", "Luxury"]] : un fils par groupe
    i = dataset[0].index(attribute)
    if groups is None:
        return compter(dataset, lambda t: t[i])

    def groupe(t):
        for g in groups:
            if t[i] in g:
                return ",".join(g)
    return compter(dataset, groupe)


def attribute_impurity(dataset, attribute, impurity_function, groups=None):
    return impurity_split(split_counts(dataset, attribute, groups), impurity_function)


def gain(dataset, attribute, impurity_function, groups=None):
    # avec entropy = gain d'information, avec gini = gain de Gini
    return (dataset_impurity(dataset, impurity_function)
            - attribute_impurity(dataset, attribute, impurity_function, groups))


def binary_groupings(values):
    # toutes les partitions de values en 2 groupes non vides (2^(n-1) - 1)
    # values[0] est toujours dans le 1er groupe pour ne pas avoir de doublons
    res = []
    for k in range(len(values) - 1):
        for autres in combinations(values[1:], k):
            g1 = [values[0]] + list(autres)
            g2 = [v for v in values if v not in g1]
            res.append([g1, g2])
    return res


def threshold_counts(dataset, attribute, seuil):
    i = dataset[0].index(attribute)
    return compter(dataset, lambda t: "<=" if t[i] <= seuil else ">")


def continuous_splits(dataset, attribute, impurity_function):
    # splits "attribut <= seuil", seuil = milieu de 2 valeurs consecutives
    # renvoie [(seuil, impurete des fils, gain), ...]
    vals = attribute_values(dataset, attribute)
    parent = dataset_impurity(dataset, impurity_function)
    res = []
    for k in range(len(vals) - 1):
        seuil = (vals[k] + vals[k + 1]) / 2
        imp = impurity_split(threshold_counts(dataset, attribute, seuil), impurity_function)
        res.append((seuil, imp, parent - imp))
    return res
