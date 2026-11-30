#!/usr/bin/env python3
"""Frequent Itemset Generation d'Apriori (sections 6.2.2 et 6.2.3 du livre).

Trois methodes de generation des candidats a l'iteration k :
  "bruteforce" : toutes les combinaisons de k items parmi tous les items
  "fk1_f1"     : F(k-1) x F1, chaque itemset frequent de taille k-1 etendu par
                 un item frequent qu'il ne contient pas
  "fk1_fk1"    : F(k-1) x F(k-1), fusion de deux itemsets frequents de taille
                 k-1 qui ont les memes k-2 premiers items
"""
import math
from itertools import combinations

METHODES = ("bruteforce", "fk1_f1", "fk1_fk1")
NOMS = {
    "bruteforce": "Brute-force",
    "fk1_f1": "Fk-1 x F1",
    "fk1_fk1": "Fk-1 x Fk-1",
}
SEPARATEUR = "=" * 25
LARGEUR = 22  # largeur de la colonne itemset dans l'affichage verbose


def candidats_bruteforce(items, frequents_prec, k):
    """Toutes les combinaisons de k items, generees a la volee.

    C(n, k) explose vite (C(100, 5) = 75 millions) : on ne les stocke pas,
    la boucle principale ne garde que celles qui survivent a l'elagage.
    """
    return map(frozenset, combinations(items, k))


def candidats_fk1_f1(f1, frequents_prec, k):
    """Chaque itemset de F(k-1) etendu par chaque item de F1 qu'il ne contient pas.

    On n'impose pas que l'item ajoute soit plus grand que le dernier item :
    c'est ce qui donne les candidats de l'enonce (ex. Beer,Bread,Diapers N),
    les doublons sont elimines par l'ensemble.
    """
    return {f | {i} for f in frequents_prec for i in f1 if i not in f}


def candidats_fk1_fk1(items, frequents_prec, k):
    """Fusion des paires de F(k-1) dont les k-2 premiers items sont egaux."""
    groupes = {}
    for f in frequents_prec:
        t = tuple(sorted(f))
        groupes.setdefault(t[:-1], []).append(t[-1])
    candidats = set()
    for prefixe, derniers in groupes.items():
        derniers.sort()
        for a, b in combinations(derniers, 2):
            candidats.add(frozenset(prefixe + (a, b)))
    return candidats


def a_un_sous_ensemble_infrequent(candidat, frequents_prec):
    """Principe Apriori : un sous-ensemble de taille k-1 absent de F(k-1)."""
    return any(candidat - {i} not in frequents_prec for i in candidat)


def compter_support(candidats, transactions):
    """Comptage naif : on teste chaque candidat contre chaque transaction."""
    return {c: sum(1 for t in transactions if c <= t) for c in candidats}


def formater(itemset):
    return ",".join(sorted(itemset))


def afficher_niveau(k, elagues, comptes, min_count):
    print(f"{k}-itemsets")
    for c in sorted(elagues, key=lambda s: sorted(s)):
        print(f"{formater(c):<{LARGEUR}}N")
    for c in sorted(comptes, key=lambda s: sorted(s)):
        statut = "F" if comptes[c] >= min_count else "I"
        print(f"{formater(c):<{LARGEUR}}{comptes[c]} {statut}")


def frequent_itemsets(transactions, minsup, method, verbose=False, stats=None):
    """Retourne {itemset frequent (frozenset): support (nombre de transactions)}.

    minsup est une fraction (ex. 0.6) ; un itemset est frequent si
    support / nombre de transactions >= minsup.
    Si stats est un dict, il est rempli avec, pour chaque k, le nombre de
    candidats generes, elagues (N) et comptes.
    """
    if method not in METHODES:
        raise ValueError(f"Methode inconnue : {method} (attendu : {METHODES})")
    transactions = [frozenset(t) for t in transactions]
    # Seuil entier ; le -1e-9 evite que 0.6 * 5 = 3.0000000000000004 exclue 3
    min_count = math.ceil(minsup * len(transactions) - 1e-9)
    items = sorted(set().union(*transactions))
    if verbose:
        print(f"Methode {NOMS[method]}")

    # k = 1 : tous les items sont candidats, aucun elagage possible
    comptes = compter_support({frozenset([i]) for i in items}, transactions)
    frequents = {c: s for c, s in comptes.items() if s >= min_count}
    resultat = dict(frequents)
    f1 = sorted(i for c in frequents for i in c)
    if verbose:
        afficher_niveau(1, [], comptes, min_count)
    if stats is not None:
        stats[1] = {"generes": len(items), "elagues": 0, "comptes": len(items)}

    k = 2
    while frequents:
        if method == "bruteforce":
            candidats = candidats_bruteforce(items, frequents, k)
        elif method == "fk1_f1":
            candidats = candidats_fk1_f1(f1, frequents, k)
        else:
            candidats = candidats_fk1_fk1(items, frequents, k)
        # Les candidats elagues (N) ne sont gardes en memoire que pour l'affichage
        n_generes, n_elagues, elagues, a_compter = 0, 0, [], []
        for c in candidats:
            n_generes += 1
            if a_un_sous_ensemble_infrequent(c, frequents):
                n_elagues += 1
                if verbose:
                    elagues.append(c)
            else:
                a_compter.append(c)
        if n_generes == 0:
            break
        comptes = compter_support(a_compter, transactions)
        frequents = {c: s for c, s in comptes.items() if s >= min_count}
        resultat.update(frequents)
        if verbose:
            print(SEPARATEUR)
            afficher_niveau(k, elagues, comptes, min_count)
        if stats is not None:
            stats[k] = {"generes": n_generes, "elagues": n_elagues,
                        "comptes": len(a_compter)}
        k += 1
    return resultat
