#!/usr/bin/env python3
# Exercice 2 : impurity_split et Gini des attributs de CUSTOMERS
from affichage import afficher_classement, afficher_split, statut, titre
from datasets import CUSTOMERS
from impurity import entropy, gini, impurity_split
from splits import (attribute_impurity, attribute_values, binary_groupings,
                    class_counts, dataset_impurity, gain, gain_ratio, split_info)


def question_a():
    titre("2a : impurity_split")
    cnt = {"N1": {"C0": 4, "C1": 3}, "N2": {"C0": 2, "C1": 3}}
    v = impurity_split(cnt, gini)
    print(f"  {cnt} -> {v:.4f} (attendu 0.486 : {statut(v, 0.486)})")
    cnt = {"N1": {"C0": 1, "C1": 4}, "N2": {"C0": 5, "C1": 2}}
    print(f"  {cnt} -> {impurity_split(cnt, gini):.4f}")


def question_b():
    titre("2b : Gini du jeu de donnees")
    print(f"  classes {class_counts(CUSTOMERS)} -> Gini = {dataset_impurity(CUSTOMERS, gini):.4f}")


def question_c():
    titre("2c : Customer ID (un fils par client)")
    print(f"  -> Gini = {attribute_impurity(CUSTOMERS, 'Customer ID', gini):.4f}")


def question_d():
    titre("2d : Gender")
    afficher_split(CUSTOMERS, "Gender", gini)


def question_e():
    titre("2e : Car Type")
    print("  multiway split :")
    afficher_split(CUSTOMERS, "Car Type", gini)
    for g1, g2 in binary_groupings(attribute_values(CUSTOMERS, "Car Type")):
        print(f"  binary split {g1} / {g2} :")
        afficher_split(CUSTOMERS, "Car Type", gini, [g1, g2])


def question_f():
    titre("2f : Shirt Size, multiway split")
    afficher_split(CUSTOMERS, "Shirt Size", gini)


def question_g():
    titre("2g : meilleur attribut (Gini le plus petit, multiway split)")
    scores = {}
    for a in ["Gender", "Car Type", "Shirt Size"]:
        scores[a] = attribute_impurity(CUSTOMERS, a, gini)
    afficher_classement(scores)


def question_h():
    titre("2h : Customer ID, gain d'information et gain ratio (gain / SplitInfo)")
    attributs = ["Customer ID", "Gender", "Car Type", "Shirt Size"]
    print(f"  {'attribut':<12} {'gain':>7} {'SplitInfo':>10} {'gain ratio':>11}")
    gains, ratios = {}, {}
    for a in attributs:
        gains[a] = gain(CUSTOMERS, a, entropy)
        ratios[a] = gain_ratio(CUSTOMERS, a)
        print(f"  {a:<12} {gains[a]:>7.4f} {split_info(CUSTOMERS, a):>10.4f} {ratios[a]:>11.4f}")
    print(f"  -> meilleur d'apres le gain : {max(gains, key=gains.get)}")
    print(f"  -> meilleur d'apres le gain ratio : {max(ratios, key=ratios.get)}")


if __name__ == "__main__":
    question_a()
    question_b()
    question_c()
    question_d()
    question_e()
    question_f()
    question_g()
    question_h()
