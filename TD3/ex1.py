#!/usr/bin/env python3
"""
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from impurity import classificationError, entropy, gini

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")

MESURES = [("Entropie", entropy), ("Gini", gini), ("Erreur", classificationError)]

# p159 du livre : noeuds N1 (0, 6), N2 (1, 5), N3 (3, 3)
ATTENDU = {
    (0.0, 1.0): (0.0, 0.0, 0.0),
    (0.1667, 0.8333): (0.650, 0.278, 0.167),
    (0.5, 0.5): (1.0, 0.5, 0.5),
}


def question_b():
    print("### 1b : exemples p159 (valeurs du livre arrondies a 3 decimales)\n")
    print(f"{'probabilites':<18}" + "".join(f"{nom:>16}" for nom, _ in MESURES))
    tout_ok = True
    for probs, attendus in ATTENDU.items():
        cases = []
        for (_, f), attendu in zip(MESURES, attendus):
            valeur = f(list(probs))
            ok = round(valeur, 3) == attendu
            tout_ok &= ok
            cases.append(f"{valeur:.4f} {'ok' if ok else 'ERREUR'}")
        print(f"{str(list(probs)):<18}" + "".join(f"{c:>16}" for c in cases))
    print("\n-->", "identique au livre" if tout_ok else "DIFFERENT du livre")
    return tout_ok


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
    print(f"\n### 1c : figure -> {chemin}")


if __name__ == "__main__":
    question_b()
    question_c()
