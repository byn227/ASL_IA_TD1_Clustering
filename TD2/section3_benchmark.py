#!/usr/bin/env python3
"""Section 3, question 3 : benchmark de notre meilleure implementation (Fk-1 x Fk-1)
contre MLxtend et Spark MLlib.

Figures produites dans figures/ :
  s3_mon_implem_plus_rapide.png : peu de candidats, notre implementation bat Spark
  s3_spark_plus_rapide.png      : beaucoup de candidats, Spark bat notre implementation

A lancer dans le venv de l'enonce : source ../venv-bigdata/bin/activate
"""
import os
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pyspark
from pyspark.sql.session import SparkSession

from apriori import frequent_itemsets
from generator import generate_transactions
from section3_verif import avec_mlxtend, avec_spark

FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
RUNS = 10          # moyenne sur RUNS jeux de donnees differents (graines 0..RUNS-1)
ECHAUFFEMENT = 5   # executions de Spark non mesurees avant chaque scenario
VALEURS_N = [1000, 1500, 2000, 2500, 3000]

IMPLEMS = ["mon_implem", "mlxtend", "spark"]
STYLE = {
    "mon_implem": dict(label="Mon implem", color="green", marker="o"),
    "mlxtend": dict(label="MLxtend", color="darkred", marker="^"),
    "spark": dict(label="Spark", color="red", marker="o"),
}

# Seul le nombre de transactions varie, le reste est fixe
SCENARIOS = [
    dict(fichier="s3_mon_implem_plus_rapide.png",
         n_items=100, width=(5, 15), skew=0.5, minsup=0.1),
    dict(fichier="s3_spark_plus_rapide.png",
         n_items=30, width=(10, 20), skew=0.0, minsup=0.1),
]


def lancer(implem, spark, transactions, minsup):
    """Du jeu de transactions jusqu'au resultat, conversions comprises."""
    if implem == "mon_implem":
        return frequent_itemsets(transactions, minsup, "fk1_fk1")
    if implem == "mlxtend":
        return avec_mlxtend(transactions, minsup)
    # Spark est paresseux : sans collect(), une partie du calcul n'est pas faite
    return avec_spark(spark, transactions, minsup).collect()


def mesurer(spark, scenario):
    # Les premieres executions de Spark sont plus lentes (demarrage de la JVM)
    T = generate_transactions(VALEURS_N[0], scenario["n_items"], scenario["width"],
                              seed=0, skew=scenario["skew"])
    for _ in range(ECHAUFFEMENT):
        lancer("spark", spark, T, scenario["minsup"])

    temps = {i: [] for i in IMPLEMS}
    for n in VALEURS_N:
        cumul = {i: 0.0 for i in IMPLEMS}
        for run in range(RUNS):
            T = generate_transactions(n, scenario["n_items"], scenario["width"],
                                      seed=run, skew=scenario["skew"])
            for i in IMPLEMS:
                debut = time.time()
                resultat = lancer(i, spark, T, scenario["minsup"])
                cumul[i] += time.time() - debut
                if i == "mon_implem":
                    nb_frequents = len(resultat)
        for i in IMPLEMS:
            temps[i].append(cumul[i] / RUNS)
        print(f"  N={n:<5} " + "  ".join(f"{i}={temps[i][-1]:.4f}s" for i in IMPLEMS) +
              f"   [{nb_frequents} itemsets frequents, graine {RUNS - 1}]", flush=True)
    return temps


def tracer(scenario, temps):
    plt.figure(figsize=(6, 4))
    for i in IMPLEMS:
        plt.plot(VALEURS_N, temps[i], linewidth=1, markersize=4, **STYLE[i])
    plt.xlabel("Nombre de transactions")
    plt.ylabel("Temps (secondes)")
    plt.xticks(VALEURS_N)
    fixes = {k: scenario[k] for k in ("n_items", "width", "skew", "minsup")}
    plt.title(", ".join(f"{k}={v}" for k, v in fixes.items()), fontsize=8)
    plt.legend()  # matplotlib choisit la place qui cache le moins les courbes
    plt.tight_layout()
    chemin = os.path.join(FIG_DIR, scenario["fichier"])
    plt.savefig(chemin, dpi=150)
    plt.close()
    print(f"  -> {chemin}")


if __name__ == "__main__":
    os.makedirs(FIG_DIR, exist_ok=True)
    sc = pyspark.SparkContext()
    sc.setLogLevel("ERROR")
    spark = SparkSession(sc)
    print("Spark en local sur", sc.defaultParallelism, "coeurs")
    for s in SCENARIOS:
        print(f"\n{s['fichier']} (moyenne sur {RUNS} runs)")
        tracer(s, mesurer(spark, s))
    spark.stop()
