#!/usr/bin/env python3
"""Section 3, questions 1 et 2 : apriori de MLxtend et FPGrowth de Spark MLlib
sur le jeu Bread, Milk...

A lancer dans le venv de l'enonce : source ../venv-bigdata/bin/activate
"""
import pandas as pd
import pyspark
from pyspark.sql.session import SparkSession
from pyspark.ml.fpm import FPGrowth
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori

from apriori import frequent_itemsets
from section1_tests import BREAD_MILK

MINSUP = 0.6

# Resultat attendu dans l'enonce (support relatif)
ATTENDU = {
    frozenset(["Beer"]): 0.6,
    frozenset(["Bread"]): 0.8,
    frozenset(["Diapers"]): 0.8,
    frozenset(["Milk"]): 0.8,
    frozenset(["Beer", "Diapers"]): 0.6,
    frozenset(["Bread", "Diapers"]): 0.6,
    frozenset(["Bread", "Milk"]): 0.6,
    frozenset(["Diapers", "Milk"]): 0.6,
}


def avec_mlxtend(transactions, minsup):
    # MLxtend veut un DataFrame one-hot : une ligne par transaction, une colonne par item
    te = TransactionEncoder()
    df = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)
    return apriori(df, min_support=minsup, use_colnames=True)


def avec_spark(spark, transactions, minsup):
    # Spark veut un DataFrame avec une ligne par transaction : (id, liste d'items)
    df = spark.createDataFrame(list(enumerate(transactions)), ["id", "items"])
    model = FPGrowth(itemsCol="items", minSupport=minsup).fit(df)
    return model.freqItemsets


if __name__ == "__main__":
    # Notre implementation renvoie des nombres de transactions : on divise par N
    n = len(BREAD_MILK)
    notre = {c: s / n for c, s in frequent_itemsets(BREAD_MILK, MINSUP, "fk1_fk1").items()}

    print("### Q1 : MLxtend (apriori), minsup =", MINSUP)
    resultat = avec_mlxtend(BREAD_MILK, MINSUP)
    print(resultat)
    obtenu = dict(zip(resultat["itemsets"], resultat["support"]))
    print("identique a l'enonce :", obtenu == ATTENDU)
    print("identique a notre implementation :", obtenu == notre)

    print("\n### Q2 : Spark MLlib (FPGrowth), minsup =", MINSUP)
    sc = pyspark.SparkContext()
    sc.setLogLevel("ERROR")
    spark = SparkSession(sc)
    freq_itemsets = avec_spark(spark, BREAD_MILK, MINSUP)
    freq_itemsets.show()
    # items est une liste (Spark n'a pas de type ensemble), freq un nombre de transactions
    obtenu_spark = {frozenset(r["items"]): r["freq"] / n for r in freq_itemsets.collect()}
    print("identique a l'enonce :", obtenu_spark == ATTENDU)
    print("identique a notre implementation :", obtenu_spark == notre)
    print("identique a MLxtend :", obtenu_spark == obtenu)
    spark.stop()
