#!/usr/bin/env python3
"""Section 2, question 1 : generateur synthetique de transactions."""
import random


def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None, skew=0.0):
    """Collection de n_transactions transactions sur les items p0 ... p{n_items-1}.

    Chaque transaction contient un nombre d'items distincts tire uniformement
    dans [width[0], width[1]] (borne superieure ramenee a n_items si besoin).

    skew (optionnel) regle la popularite des items : l'item p_i a un poids
    1 / (i+1)^skew (loi de type Zipf). skew = 0 (defaut) : tirage uniforme ;
    skew > 0 : quelques items tres frequents et beaucoup d'items rares, comme
    dans un vrai panier de supermarche.
    """
    w_min, w_max = width
    if not 1 <= w_min <= w_max:
        raise ValueError("Il faut 1 <= width[0] <= width[1]")
    w_max = min(w_max, n_items)
    w_min = min(w_min, w_max)
    rng = random.Random(seed)
    items = [f"p{i}" for i in range(n_items)]
    if skew == 0:
        return [rng.sample(items, rng.randint(w_min, w_max)) for _ in range(n_transactions)]
    # Tirage pondere sans remise (Efraimidis-Spirakis) : on garde les w items
    # de plus grande cle u^(1/poids)
    poids = [1 / (i + 1) ** skew for i in range(n_items)]
    transactions = []
    for _ in range(n_transactions):
        w = rng.randint(w_min, w_max)
        cles = sorted(range(n_items), key=lambda i: rng.random() ** (1 / poids[i]), reverse=True)
        transactions.append([items[i] for i in cles[:w]])
    return transactions


if __name__ == "__main__":
    for t in generate_transactions(5, 10, (2, 6), seed=0):
        print(t)
