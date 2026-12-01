#!/usr/bin/env python3
"""Section 2, question 1 : generateur synthetique de transactions."""
import random


def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None):
    """Collection de n_transactions transactions sur les items p0 ... p{n_items-1}.

    Chaque transaction contient un nombre d'items distincts tire uniformement
    dans [width[0], width[1]] (borne superieure ramenee a n_items si besoin),
    puis autant d'items tires uniformement. seed rend le jeu reproductible.
    """
    w_min, w_max = width
    if not 1 <= w_min <= w_max:
        raise ValueError("Il faut 1 <= width[0] <= width[1]")
    w_max = min(w_max, n_items)
    w_min = min(w_min, w_max)
    rng = random.Random(seed)
    items = [f"p{i}" for i in range(n_items)]
    return [rng.sample(items, rng.randint(w_min, w_max)) for _ in range(n_transactions)]


if __name__ == "__main__":
    for t in generate_transactions(5, 10, (2, 6), seed=0):
        print(t)
