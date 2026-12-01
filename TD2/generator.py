#!/usr/bin/env python3
"""Section 2, question 1 : generateur synthetique de transactions."""
import math
import random


def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None):
    """Collection de n_transactions transactions sur les items p0 ... p{n_items-1}.

    Chaque transaction contient un nombre d'items distincts tire uniformement
    dans [width[0], width[1]] (borne superieure ramenee a n_items si besoin).
    Comme dans un vrai panier, les items n'ont pas tous la meme popularite :
    l'item p_i est tire avec un poids 1 / sqrt(i + 1), donc p0 est le plus
    frequent et p99 est 10 fois moins probable que p0. seed rend le jeu
    reproductible.
    """
    w_min, w_max = width
    if not 1 <= w_min <= w_max:
        raise ValueError("Il faut 1 <= width[0] <= width[1]")
    w_max = min(w_max, n_items)
    w_min = min(w_min, w_max)
    rng = random.Random(seed)
    items = [f"p{i}" for i in range(n_items)]
    poids_cumules = []
    total = 0.0
    for i in range(n_items):
        total += 1 / math.sqrt(i + 1)
        poids_cumules.append(total)
    transactions = []
    for _ in range(n_transactions):
        w = rng.randint(w_min, w_max)
        transaction = []
        while len(transaction) < w:  # on tire jusqu'a avoir w items distincts
            item = rng.choices(items, cum_weights=poids_cumules)[0]
            if item not in transaction:
                transaction.append(item)
        transactions.append(transaction)
    return transactions


if __name__ == "__main__":
    for t in generate_transactions(5, 10, (2, 6), seed=0):
        print(t)
