#!/usr/bin/env python3
# Exercice 1 : tests p159 du livre et Fig. 4.13
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from affichage import statut, titre
from impurity import NOMS, classificationError, entropy, gini

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")

MESURES = [entropy, gini, classificationError]

# valeurs du livre p159 (noeuds N1, N2, N3) : entropie, gini, erreur
ATTENDU = {
    (0.0, 1.0): (0.0, 0.0, 0.0),
    (0.1667, 0.8333): (0.650, 0.278, 0.167),
    (0.5, 0.5): (1.0, 0.5, 0.5),
}


def question_b():
    titre("1b : exemples p159 (valeurs du livre arrondies a 3 decimales)")
    entete = f"{'probabilites':<18}"
    for f in MESURES:
        entete += f"{NOMS[f].capitalize():>16}"
    print(entete)

    tout_ok = True
    for probs, attendus in ATTENDU.items():
        ligne = f"{str(list(probs)):<18}"
        for f, attendu in zip(MESURES, attendus):
            v = f(list(probs))
            s = statut(v, attendu)
            if s != "ok":
                tout_ok = False
            ligne += f"{v:.4f} {s}".rjust(16)
        print(ligne)

    if tout_ok:
        print("\n--> identique au livre")
    else:
        print("\n--> DIFFERENT du livre")


def question_c():
    ps = [i / 1000 for i in range(1001)]
    plt.figure(figsize=(6, 4.5))
    plt.plot(ps, [entropy([p, 1 - p]) for p in ps], "-", label="Entropy")
    plt.plot(ps, [gini([p, 1 - p]) for p in ps], "--", label="Gini")
    plt.plot(ps, [classificationError([p, 1 - p]) for p in ps], "-.",
             label="Misclassification error")
    plt.xlabel("p")
    plt.ylabel("Impurity")
    plt.legend(loc="upper left")
    plt.tight_layout()
    os.makedirs(FIG_DIR, exist_ok=True)
    chemin = os.path.join(FIG_DIR, "ex1_impurete.png")
    plt.savefig(chemin, dpi=150)
    plt.close()
    titre("1c : figure -> " + chemin)


if __name__ == "__main__":
    question_b()
    question_c()
