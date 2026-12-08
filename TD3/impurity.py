from math import log


def entropy(probs):
    s = 0
    for p in probs:
        if p > 0:  # 0 log 0 = 0
            s -= p * log(p, 2)
    return s + 0.0  # pour ne pas afficher -0.0


def gini(probs):
    return 1 - sum(p ** 2 for p in probs)


def classificationError(probs):
    return 1 - max(probs)


NOMS = {entropy: "entropie", gini: "Gini", classificationError: "erreur"}


def probabilities(counts):
    # {"C0": 4, "C1": 3} -> [4/7, 3/7]
    total = sum(counts.values())
    return [c / total for c in counts.values()]


def node_impurity(counts, impurity_function):
    return impurity_function(probabilities(counts))


def impurity_split(cnt, impurity_function):
    # moyenne des impuretes des fils, ponderee par le nb de tuples
    # cnt = {"N1": {"C0": 4, "C1": 3}, "N2": {"C0": 2, "C1": 3}}
    n = sum(sum(fils.values()) for fils in cnt.values())
    res = 0
    for fils in cnt.values():
        res += sum(fils.values()) / n * node_impurity(fils, impurity_function)
    return res
