#!/usr/bin/env python3
# Exercice 4 : gain d'information et gain de Gini sur les attributs A et B
from affichage import afficher_classement, afficher_split, titre
from datasets import EX4
from impurity import NOMS, entropy, gini, node_impurity
from splits import class_counts, dataset_impurity, gain, split_counts


def comparer_gains(mesure):
    # impurete du parent, de chaque fils et gain de A et B ; le meilleur a le plus grand gain
    classes = class_counts(EX4)
    print(f"  classes {classes} -> {NOMS[mesure]} = {dataset_impurity(EX4, mesure):.4f}")
    gains = {}
    for a in ["A", "B"]:
        print(f"  {a} :")
        afficher_split(EX4, a, mesure)
        cnt = split_counts(EX4, a)
        detail = ", ".join(f"{a}={v} : {node_impurity(cnt[v], mesure):.4f}" for v in sorted(cnt))
        print(f"    -> {NOMS[mesure]} de chaque fils : {detail}")
        # 4c : valeur divisee par le maximum de la mesure (noeud a 50/50), pour
        # comparer entropie (max 1) et Gini (max 0.5) sur la meme echelle
        maxi = mesure([1 / len(classes)] * len(classes))
        detail = ", ".join(f"{a}={v} : {100 * node_impurity(cnt[v], mesure) / maxi:.1f} %"
                           for v in sorted(cnt))
        print(f"    -> en % du maximum ({maxi:g}) : {detail}")
        gains[a] = gain(EX4, a, mesure)
        print(f"    -> gain = {gains[a]:.4f}")
    print("  gains :")
    return afficher_classement(gains, plus_grand=True)


if __name__ == "__main__":
    titre("4a : entropie et gain d'information")
    meilleur_entropie = comparer_gains(entropy)

    titre("4b : indice de Gini et gain de Gini")
    meilleur_gini = comparer_gains(gini)

    titre("4c : les deux criteres choisissent-ils le meme attribut ?")
    print(f"  gain d'information -> {meilleur_entropie}, gain de Gini -> {meilleur_gini}")
    if meilleur_entropie == meilleur_gini:
        print("  -> oui, le meme")
    else:
        print("  -> non, ils favorisent des attributs differents")
