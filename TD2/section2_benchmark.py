#!/usr/bin/env python3
"""Section 2, question 2 : benchmark des 3 methodes de generation de candidats.

Figures produites dans figures/ :
  s2_methodes_equivalentes.png : peu d'items, tous frequents : le choix de la methode ne compte pas
  s2_bruteforce_lent.png       : beaucoup d'items, peu de frequents : Brute-force bien plus lent
"""
import math
import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from apriori import METHODES, frequent_itemsets
from generator import generate_transactions

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
RUNS = 30  # moyenne sur RUNS jeux de donnees differents (graines 0..RUNS-1)
LIMITE_BRUTEFORCE = 2_000_000  # nombre max de combinaisons C(n, k) a enumerer

STYLE = {
    "bruteforce": dict(label="Brute-Force", color="blue", marker="s"),
    "fk1_f1": dict(label=r"$F_{k-1} \times F_1$", color="orange", marker="v"),
    "fk1_fk1": dict(label=r"$F_{k-1} \times F_{k-1}$", color="green", marker="o"),
}

# Chaque scenario fixe tout sauf un parametre (cle "varie")
SCENARIOS = [
    dict(fichier="s2_methodes_equivalentes.png", varie="n_transactions",
         valeurs=[1000, 1500, 2000, 2500, 3000],
         n_items=20, width=(5, 12), minsup=0.25),
    dict(fichier="s2_bruteforce_lent.png", varie="n_transactions",
         valeurs=[1000, 1500, 2000, 2500, 3000],
         n_items=1000, width=(5, 15), minsup=0.015),
]
XLABEL = {"n_transactions": "Nombre de transactions", "n_items": "Nombre d'items"}


def combinaisons_bruteforce(transactions, n_items, minsup):
    """Nombre de combinaisons que Brute-force enumerera (garde-fou memoire/temps)."""
    freq = frequent_itemsets(transactions, minsup, "fk1_fk1")
    kmax = max((len(c) for c in freq), default=0)
    return sum(math.comb(n_items, k) for k in range(2, kmax + 2))


def mesurer(scenario):
    temps = {m: [] for m in METHODES}
    for v in scenario["valeurs"]:
        params = {k: scenario[k] for k in ("n_transactions", "n_items", "width")
                  if k in scenario}
        params[scenario["varie"]] = v
        cumul = {m: 0.0 for m in METHODES}
        for run in range(RUNS):
            T = generate_transactions(params["n_transactions"], params["n_items"],
                                      params["width"], seed=run)
            cout = combinaisons_bruteforce(T, params["n_items"], scenario["minsup"])
            if cout > LIMITE_BRUTEFORCE:
                raise RuntimeError(f"{scenario['fichier']} : Brute-force enumererait "
                                   f"{cout} combinaisons, choisir d'autres parametres")
            for m in METHODES:
                debut = time.time()
                frequent_itemsets(T, scenario["minsup"], m)
                cumul[m] += time.time() - debut
        for m in METHODES:
            temps[m].append(cumul[m] / RUNS)
        stats = {}
        frequent_itemsets(T, scenario["minsup"], "fk1_fk1", stats=stats)
        niveaux = " ".join(f"k={k}:{s['comptes']}" for k, s in stats.items())
        print(f"  {scenario['varie']}={v:<5} " +
              "  ".join(f"{m}={temps[m][-1]:.4f}s" for m in METHODES) +
              f"   [candidats comptes {niveaux}]", flush=True)
    return temps


def tracer(scenario, temps):
    plt.figure(figsize=(6, 4))
    for m in METHODES:
        plt.plot(scenario["valeurs"], temps[m], linewidth=1, markersize=4, **STYLE[m])
    plt.xlabel(XLABEL[scenario["varie"]])
    plt.ylabel("Temps (secondes)")
    plt.xticks(scenario["valeurs"])
    fixes = {k: scenario[k] for k in ("n_transactions", "n_items", "width", "minsup")
             if k in scenario}
    plt.title(", ".join(f"{k}={v}" for k, v in fixes.items()), fontsize=8)
    plt.legend()  # matplotlib choisit la place qui cache le moins les courbes
    plt.tight_layout()
    chemin = os.path.join(FIG_DIR, scenario["fichier"])
    plt.savefig(chemin, dpi=150)
    plt.close()
    print(f"  -> {chemin}")


if __name__ == "__main__":
    os.makedirs(FIG_DIR, exist_ok=True)
    for s in SCENARIOS:
        print(f"\n{s['fichier']} (moyenne sur {RUNS} runs)")
        tracer(s, mesurer(s))
