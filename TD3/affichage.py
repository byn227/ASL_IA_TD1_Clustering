# Fonctions d'affichage utilisees par les scripts ex*.py
from impurity import NOMS, impurity_split
from splits import split_counts


def titre(texte):
    print("\n### " + texte)


def statut(valeur, attendu, decimales=3):
    if round(valeur, decimales) == attendu:
        return "ok"
    return "ERREUR"


def afficher_split(dataset, attribut, mesure, groups=None):
    # affiche les classes de chaque fils et renvoie l'impurete du split
    cnt = split_counts(dataset, attribut, groups)
    for fils in sorted(cnt):
        print(f"    {fils:<22} {cnt[fils]}")
    v = impurity_split(cnt, mesure)  # on reutilise cnt au lieu de recompter
    print(f"    -> {NOMS[mesure]} = {v:.4f}")
    return v


def afficher_classement(scores, plus_grand=False):
    # plus_grand=True pour un gain (le meilleur est le plus grand)
    ordre = sorted(scores, key=scores.get, reverse=plus_grand)
    w = max(len(k) for k in scores)
    for k in ordre:
        print(f"  {k:<{w}}  {scores[k]:.4f}")
    print("  -> meilleur :", ordre[0])
    return ordre[0]


def comparer_attributs(dataset, attributs, mesure):
    scores = {}
    for a in attributs:
        print(f"  {a} :")
        scores[a] = afficher_split(dataset, a, mesure)
    best = min(scores, key=scores.get)
    print("  -> meilleur :", best)
    return best
