#!/usr/bin/env python3
"""Exercices 1a et 2a : mesures d'impurete (formules p158 du livre).

Chaque mesure prend une liste de probabilites (pas forcement binaire) dont la
somme vaut 1.
"""
from math import log


def entropy(probs):
    """Entropie en bits : - somme p log2 p, avec la convention 0 log 0 = 0."""
    s = sum(p * log(p, 2) for p in probs if p > 0)
    return -s if s else 0.0  # evite d'afficher -0.0 pour un noeud pur


def gini(probs):
    """Indice de Gini : 1 - somme p^2."""
    return 1 - sum(p * p for p in probs)


def classificationError(probs):
    """Erreur de classification : 1 - max p."""
    return 1 - max(probs)


def probabilities(counts):
    """{"C0": 4, "C1": 3} -> [4/7, 3/7]."""
    total = sum(counts.values())
    return [c / total for c in counts.values()]


def impurity_split(cnt, impurity_function):
    """Impurete d'un split : moyenne des impuretes des noeuds fils,
    ponderee par leur nombre de tuples.

    cnt = {"N1": {"C0": 4, "C1": 3}, "N2": {"C0": 2, "C1": 3}}
    """
    n = sum(sum(fils.values()) for fils in cnt.values())
    return sum(sum(fils.values()) / n * impurity_function(probabilities(fils))
               for fils in cnt.values())
