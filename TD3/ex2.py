#!/usr/bin/env python3
"""Exercice 2 : impurete d'un split et indice de Gini des attributs du jeu CUSTOMERS."""
from datasets import CUSTOMERS
from impurity import gini, impurity_split
from splits import (attribute_impurity, attribute_values, binary_groupings,
                    class_counts, dataset_impurity, split_counts)


def afficher_split(attribut, groups=None):
    """Repartition des classes dans chaque fils, puis Gini du split."""
    cnt = split_counts(CUSTOMERS, attribut, groups)
    for fils, classes in sorted(cnt.items()):
        print(f"    {fils:<22} {classes}")
    valeur = attribute_impurity(CUSTOMERS, attribut, gini, groups)
    print(f"    -> Gini = {valeur:.4f}")
    return valeur


def question_a():
    print("### 2a : impurity_split")
    exemples = [
        ({"N1": {"C0": 4, "C1": 3}, "N2": {"C0": 2, "C1": 3}}, 0.486),
        ({"N1": {"C0": 1, "C1": 4}, "N2": {"C0": 5, "C1": 2}}, None),
    ]
    for cnt, attendu in exemples:
        valeur = impurity_split(cnt, gini)
        texte = f" (attendu {attendu} : {'ok' if round(valeur, 3) == attendu else 'ERREUR'})" \
            if attendu is not None else ""
        print(f"  {cnt} -> {valeur:.4f}{texte}")


def question_b_a_f():
    print("\n### 2b : Gini du jeu de donnees")
    print(f"  classes {class_counts(CUSTOMERS)} -> Gini = {dataset_impurity(CUSTOMERS, gini):.4f}")

    print("\n### 2c : Customer ID (un fils par client)")
    print(f"  -> Gini = {attribute_impurity(CUSTOMERS, 'Customer ID', gini):.4f}")

    print("\n### 2d : Gender")
    afficher_split("Gender")

    print("\n### 2e : Car Type")
    print("  multiway split :")
    afficher_split("Car Type")
    for groups in binary_groupings(attribute_values(CUSTOMERS, "Car Type")):
        print(f"  binary split {groups[0]} / {groups[1]} :")
        afficher_split("Car Type", groups)

    print("\n### 2f : Shirt Size, multiway split")
    afficher_split("Shirt Size")


def question_g():
    print("\n### 2g : meilleur attribut (Gini le plus petit, multiway split)")
    valeurs = {a: attribute_impurity(CUSTOMERS, a, gini)
               for a in ("Gender", "Car Type", "Shirt Size")}
    for a, v in sorted(valeurs.items(), key=lambda x: x[1]):
        print(f"  {a:<12} {v:.4f}")
    print(f"  -> meilleur : {min(valeurs, key=valeurs.get)}")


if __name__ == "__main__":
    question_a()
    question_b_a_f()
    question_g()
