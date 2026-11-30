#!/usr/bin/env python3
"""Section 1, questions 2 et 3.

Q2 : compare l'affichage verbose sur Bread/Milk avec celui de l'enonce
     (ligne par ligne, espaces ignores).
Q3 : resultats sur les jeux de donnees (a) et (b), avec le nombre de candidats
     generes / elagues / comptes par methode.
"""
import io
from contextlib import redirect_stdout

from apriori import METHODES, NOMS, frequent_itemsets, formater

BREAD_MILK = [["Bread", "Milk"], ["Bread", "Diapers", "Beer", "Eggs"],
              ["Milk", "Diapers", "Beer", "Coke"], ["Bread", "Milk", "Diapers", "Beer"],
              ["Bread", "Milk", "Diapers", "Coke"]]

DATASET_A = [["a", "b", "d", "e"], ["b", "c", "d"], ["a", "b", "d", "e"], ["a", "c", "d", "e"],
             ["b", "c", "d", "e"], ["b", "d", "e"], ["c", "d"], ["a", "b", "c"],
             ["a", "d", "e"], ["b", "d"]]

DATASET_B = [["b", "c", "d"], ["a", "b", "c", "d", "e"], ["a", "b", "c", "e"],
             ["a", "b", "d", "e"], ["b", "c", "e"], ["a", "b", "d", "e"]]

NIVEAU_1 = """1-itemsets
Beer 3 F
Bread 4 F
Coke 2 I
Diapers 4 F
Eggs 1 I
Milk 4 F
========================="""

NIVEAU_2 = """2-itemsets
Beer,Bread 2 I
Beer,Diapers 3 F
Beer,Milk 2 I
Bread,Diapers 3 F
Bread,Milk 3 F
Diapers,Milk 3 F
========================="""

ATTENDU = {
    "bruteforce": "Methode Brute-force\n" + NIVEAU_1 + """
2-itemsets
Beer,Coke N
Beer,Eggs N
Bread,Coke N
Bread,Eggs N
Coke,Diapers N
Coke,Eggs N
Coke,Milk N
Diapers,Eggs N
Eggs,Milk N
Beer,Bread 2 I
Beer,Diapers 3 F
Beer,Milk 2 I
Bread,Diapers 3 F
Bread,Milk 3 F
Diapers,Milk 3 F
=========================
3-itemsets
Beer,Bread,Coke N
Beer,Bread,Diapers N
Beer,Bread,Eggs N
Beer,Bread,Milk N
Beer,Coke,Diapers N
Beer,Coke,Eggs N
Beer,Coke,Milk N
Beer,Diapers,Eggs N
Beer,Diapers,Milk N
Beer,Eggs,Milk N
Bread,Coke,Diapers N
Bread,Coke,Eggs N
Bread,Coke,Milk N
Bread,Diapers,Eggs N
Bread,Eggs,Milk N
Coke,Diapers,Eggs N
Coke,Diapers,Milk N
Coke,Eggs,Milk N
Diapers,Eggs,Milk N
Bread,Diapers,Milk 2 I""",
    "fk1_f1": "Methode Fk-1 x F1\n" + NIVEAU_1 + "\n" + NIVEAU_2 + """
3-itemsets
Beer,Bread,Diapers N
Beer,Bread,Milk N
Beer,Diapers,Milk N
Bread,Diapers,Milk 2 I""",
    "fk1_fk1": "Methode Fk-1 x Fk-1\n" + NIVEAU_1 + "\n" + NIVEAU_2 + """
3-itemsets
Bread,Diapers,Milk 2 I""",
}


def normaliser(texte):
    return [" ".join(ligne.split()) for ligne in texte.strip().splitlines()]


def verifier_enonce():
    print("### Q2 : jeu Bread/Milk, minsup = 0.6\n")
    tout_ok = True
    for m in METHODES:
        tampon = io.StringIO()
        with redirect_stdout(tampon):
            frequent_itemsets(BREAD_MILK, 0.6, m, verbose=True)
        sortie = tampon.getvalue()
        print(sortie)
        obtenu, attendu = normaliser(sortie), normaliser(ATTENDU[m])
        if obtenu == attendu:
            print(f"--> {NOMS[m]} : identique a l'enonce ({len(attendu)} lignes)\n")
        else:
            tout_ok = False
            print(f"--> {NOMS[m]} : DIFFERENT de l'enonce")
            for i in range(max(len(obtenu), len(attendu))):
                o = obtenu[i] if i < len(obtenu) else "<absent>"
                a = attendu[i] if i < len(attendu) else "<absent>"
                if o != a:
                    print(f"    ligne {i + 1} : obtenu '{o}', attendu '{a}'")
            print()
    return tout_ok


def tester_jeu(nom, transactions, minsup):
    print(f"\n### Q3 : jeu ({nom}), minsup = {minsup}\n")
    resultats, toutes_stats = {}, {}
    for m in METHODES:
        stats = {}
        resultats[m] = frequent_itemsets(transactions, minsup, m, verbose=True, stats=stats)
        toutes_stats[m] = stats
        print()
    # Les trois methodes doivent trouver exactement les memes itemsets frequents
    assert resultats["bruteforce"] == resultats["fk1_f1"] == resultats["fk1_fk1"]

    print(f"Itemsets frequents ({len(resultats['fk1_fk1'])}) :")
    for c, s in sorted(resultats["fk1_fk1"].items(), key=lambda x: (len(x[0]), sorted(x[0]))):
        print(f"  {{{formater(c)}}}  support = {s}/{len(transactions)}")

    print("\nCandidats par niveau : generes / elagues (N) / comptes")
    niveaux = sorted(set().union(*(s.keys() for s in toutes_stats.values())))
    print(f"{'k':>3}  " + "  ".join(f"{NOMS[m]:>14}" for m in METHODES))
    for k in niveaux:
        cases = []
        for m in METHODES:
            s = toutes_stats[m].get(k)
            cases.append(f"{s['generes']}/{s['elagues']}/{s['comptes']}" if s else "-")
        print(f"{k:>3}  " + "  ".join(f"{c:>14}" for c in cases))
    totaux = [sum(s["generes"] for s in toutes_stats[m].values()) for m in METHODES]
    print("tot  " + "  ".join(f"{t:>14}" for t in totaux) + "  (candidats generes)")


if __name__ == "__main__":
    ok = verifier_enonce()
    tester_jeu("a", DATASET_A, 0.3)
    tester_jeu("b", DATASET_B, 0.5)
    print("\nQ2 :", "les 3 methodes reproduisent l'enonce" if ok else "ECHEC, voir ci-dessus")
