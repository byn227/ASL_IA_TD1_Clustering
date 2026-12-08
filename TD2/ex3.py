#!/usr/bin/env python3
"""Exercice 3 : entropie et gain d'information, attribut continu a3."""
from datasets import EX3
from impurity import classificationError, entropy, gini
from splits import (attribute_impurity, class_counts, continuous_splits,
                    dataset_impurity, gain, split_counts)


def comparer(attributs, mesure, nom):
    """Impurete ponderee de chaque attribut ; le meilleur a la plus petite."""
    valeurs = {a: attribute_impurity(EX3, a, mesure) for a in attributs}
    for a in attributs:
        print(f"  {a} : {split_counts(EX3, a)} -> {nom} = {valeurs[a]:.4f}")
    meilleur = min(valeurs, key=valeurs.get)
    print(f"  -> meilleur : {meilleur}")
    return meilleur


if __name__ == "__main__":
    print("### 3a : entropie du jeu de donnees")
    print(f"  classes {class_counts(EX3)} -> entropie = {dataset_impurity(EX3, entropy):.4f}")

    print("\n### 3b : a1 et a2")
    gains = {}
    for a in ("a1", "a2"):
        gains[a] = gain(EX3, a, entropy)
        print(f"  {a} : {split_counts(EX3, a)}")
        print(f"       entropie des fils = {attribute_impurity(EX3, a, entropy):.4f}, "
              f"gain = {gains[a]:.4f}")

    print("\n### 3c : a3 (split binaire a3 <= seuil, seuils entre valeurs consecutives)")
    print(f"  {'seuil':>6} {'entropie':>9} {'gain':>7}")
    splits_a3 = continuous_splits(EX3, "a3", entropy)
    for seuil, entropie_fils, g in splits_a3:
        print(f"  {seuil:>6} {entropie_fils:>9.4f} {g:>7.4f}")
    seuil, _, g = max(splits_a3, key=lambda s: s[2])
    gains[f"a3 <= {seuil}"] = g
    print(f"  -> meilleur split de a3 : a3 <= {seuil}, gain = {g:.4f}")

    print("\n### 3d : meilleur split d'apres le gain d'information")
    for nom, g in sorted(gains.items(), key=lambda x: -x[1]):
        print(f"  {nom:<10} {g:.4f}")
    print(f"  -> meilleur : {max(gains, key=gains.get)}")

    print("\n### 3e : a1 ou a2, d'apres l'erreur de classification")
    comparer(["a1", "a2"], classificationError, "erreur")

    print("\n### 3f : a1 ou a2, d'apres l'indice de Gini")
    comparer(["a1", "a2"], gini, "Gini")
