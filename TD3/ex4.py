#!/usr/bin/env python3
"""Exercice 4 : gain d'information et gain de Gini sur les attributs A et B."""
from datasets import EX4
from impurity import entropy, gini, probabilities
from splits import attribute_impurity, class_counts, dataset_impurity, gain, split_counts


def comparer(mesure, nom):
    """Impurete du parent, des fils et gain pour A et B ; le meilleur a le plus grand gain."""
    print(f"  parent : {class_counts(EX4)} -> {nom} = {dataset_impurity(EX4, mesure):.4f}")
    gains = {}
    for a in ("A", "B"):
        gains[a] = gain(EX4, a, mesure)
        cnt = split_counts(EX4, a)
        print(f"  {a} : {cnt}")
        detail = ", ".join(f"{a}={v} : {mesure(probabilities(c)):.4f}" for v, c in cnt.items())
        print(f"      {nom} de chaque fils : {detail}")
        print(f"      {nom} des fils (moyenne ponderee) = "
              f"{attribute_impurity(EX4, a, mesure):.4f}, gain = {gains[a]:.4f}")
    meilleur = max(gains, key=gains.get)
    print(f"  -> meilleur : {meilleur}")
    return meilleur


if __name__ == "__main__":
    print("### 4a : entropie et gain d'information")
    meilleur_entropie = comparer(entropy, "entropie")

    print("\n### 4b : indice de Gini et gain de Gini")
    meilleur_gini = comparer(gini, "Gini")

    print("\n### 4c : les deux criteres choisissent-ils le meme attribut ?")
    print(f"  gain d'information -> {meilleur_entropie}, gain de Gini -> {meilleur_gini}")
    print("  -> " + ("oui, le meme" if meilleur_entropie == meilleur_gini
                     else "non, ils favorisent des attributs differents"))
