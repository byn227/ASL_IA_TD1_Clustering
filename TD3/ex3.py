# Exercice 3 : entropie, gain d'information, attribut continu a3
from affichage import afficher_classement, afficher_split, comparer_attributs, titre
from datasets import EX3
from impurity import classificationError, entropy, gini, impurity_split
from splits import (attribute_values, class_counts, compter, continuous_splits,
                    dataset_impurity, gain)


def continuous_splits_naif(dataset, attribute, impurity_function):
    # version naive, pour verifier continuous_splits : on recompte les n tuples
    # pour chacun des k-1 seuils -> O(n k), soit O(n^2) si les valeurs sont distinctes
    i = dataset[0].index(attribute)
    vals = attribute_values(dataset, attribute)
    parent = dataset_impurity(dataset, impurity_function)
    res = []
    for k in range(len(vals) - 1):
        seuil = (vals[k] + vals[k + 1]) / 2
        cnt = compter(dataset, lambda t: "<=" if t[i] <= seuil else ">")
        imp = impurity_split(cnt, impurity_function)
        res.append((seuil, imp, parent - imp))
    return res


if __name__ == "__main__":
    titre("3a : entropie du jeu de donnees")
    print(f"  classes {class_counts(EX3)} -> entropie = {dataset_impurity(EX3, entropy):.4f}")

    titre("3b : a1 et a2")
    gains = {}
    for a in ["a1", "a2"]:
        print(f"  {a} :")
        afficher_split(EX3, a, entropy)
        gains[a] = gain(EX3, a, entropy)
        print(f"    -> gain = {gains[a]:.4f}")

    titre("3c : a3 (split binaire a3 <= seuil, seuils entre valeurs consecutives)")
    print(f"  {'seuil':>6} {'entropie':>9} {'gain':>7}")
    splits_a3 = continuous_splits(EX3, "a3", entropy)
    for seuil, ent, g in splits_a3:
        print(f"  {seuil:>6} {ent:>9.4f} {g:>7.4f}")
    seuil, _, g = max(splits_a3, key=lambda s: s[2])
    print(f"  -> meilleur split de a3 : a3 <= {seuil}, gain = {g:.4f}")
    naif = continuous_splits_naif(EX3, "a3", entropy)
    identiques = len(naif) == len(splits_a3) and all(
        s1 == s2 and abs(i1 - i2) < 1e-12 for (s1, i1, _), (s2, i2, _) in zip(naif, splits_a3))
    print(f"  memes splits que la version naive O(n k) : {identiques}")
    gains[f"a3 <= {seuil}"] = g

    titre("3d : meilleur split d'apres le gain d'information")
    afficher_classement(gains, plus_grand=True)

    titre("3e : a1 ou a2, d'apres l'erreur de classification")
    comparer_attributs(EX3, ["a1", "a2"], classificationError)

    titre("3f : a1 ou a2, d'apres l'indice de Gini")
    comparer_attributs(EX3, ["a1", "a2"], gini)
