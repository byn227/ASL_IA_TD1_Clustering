# Exercices 2 a 4 : impurete et gain d'un jeu de donnees
# dataset = (noms des attributs, tuples), la classe est la derniere colonne
from itertools import combinations

from impurity import entropy, impurity_split, node_impurity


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
    # valeur -> nom de son groupe, pour trouver le fils de chaque tuple en O(1)
    groupe = {}
    for g in groups:
        for v in g:
            groupe[v] = ",".join(g)
    return compter(dataset, lambda t: groupe[t[i]])


def attribute_impurity(dataset, attribute, impurity_function, groups=None):
    return impurity_split(split_counts(dataset, attribute, groups), impurity_function)


def gain(dataset, attribute, impurity_function, groups=None):
    # avec entropy = gain d'information, avec gini = gain de Gini
    return (dataset_impurity(dataset, impurity_function)
            - attribute_impurity(dataset, attribute, impurity_function, groups))


def split_info(dataset, attribute, groups=None):
    # SplitInfo du livre (gain ratio) : entropie de la repartition des tuples dans les fils,
    # grande quand le split cree beaucoup de petits fils
    cnt = split_counts(dataset, attribute, groups)
    tailles = {fils: sum(classes.values()) for fils, classes in cnt.items()}
    return node_impurity(tailles, entropy)


def gain_ratio(dataset, attribute, groups=None):
    # gain d'information divise par SplitInfo (penalise les attributs a beaucoup de valeurs)
    return gain(dataset, attribute, entropy, groups) / split_info(dataset, attribute, groups)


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


def continuous_splits(dataset, attribute, impurity_function):
    # splits "attribut <= seuil", seuil = milieu de 2 valeurs consecutives
    # renvoie [(seuil, impurete des fils, gain), ...]
    #
    # On trie les tuples une seule fois (n log n), puis on les fait passer un
    # par un du fils droit au fils gauche en mettant a jour les effectifs :
    # chaque seuil coute O(nb de classes) au lieu de recompter les n tuples.
    i = dataset[0].index(attribute)
    tuples = sorted(dataset[1], key=lambda t: t[i])
    gauche = {}
    droite = class_counts(dataset)
    parent = node_impurity(droite, impurity_function)
    res = []
    for k in range(len(tuples) - 1):
        c = tuples[k][-1]
        gauche[c] = gauche.get(c, 0) + 1
        droite[c] -= 1
        a, b = tuples[k][i], tuples[k + 1][i]
        if a == b:  # meme valeur : pas de seuil entre les deux
            continue
        imp = impurity_split({"<=": gauche, ">": droite}, impurity_function)
        res.append(((a + b) / 2, imp, parent - imp))
    return res
