# TD2 - Règles d'association (Apriori)

NGUYEN Dinh Huy, NGUYEN Vinh Tri

Énoncé : [`td-assocrules.pdf`](td-assocrules.pdf)

## Vue d'ensemble du sujet

| Partie | Contenu | Dépend de |
|---|---|---|
| S1 | Fonction *Frequent Itemset Generation* avec 3 méthodes de génération des candidats (Brute-force, F(k-1)×F1, F(k-1)×F(k-1)), `verbose` avec les statuts F/I/N ; tests sur Bread/Milk et sur les jeux (a), (b) | — |
| S2.1 | Générateur synthétique de transactions | — |
| S2.2 | Benchmark des 3 méthodes, au moins 2 figures | S1, S2.1 |
| S3.1–3.2 | MLxtend `apriori` et Spark MLlib `FPGrowth` sur Bread/Milk | — |
| S3.3 | Benchmark F(k-1)×F(k-1) vs MLxtend vs Spark | S1, S2.1, S3.1–3.2 |

## Interface commune

```python
# apriori.py
def frequent_itemsets(transactions, minsup, method, verbose=False, stats=None) -> dict[frozenset, int]
#   method ∈ {"bruteforce", "fk1_f1", "fk1_fk1"}
#   retourne {itemset (frozenset): support (nombre de transactions)}
#   stats (optionnel, dict) : rempli avec le nombre de candidats generes / elagues / comptes par niveau

# generator.py
def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None, skew=0.0) -> list[list[str]]
#   items "p0", "p1", ... ; chaque transaction contient entre width[0] et width[1] items distincts
#   skew = 0 : tirage uniforme ; skew > 0 : popularite des items de type Zipf
```

## Exécution

Depuis le dossier `TD2/` :

| Commande | Contenu |
|---|---|
| `python3 section1_tests.py` | Section 1 : comparaison avec l'affichage de l'énoncé (Bread/Milk), jeux (a) et (b) |
| `python3 section2_benchmark.py` | Section 2 : benchmark des 3 méthodes (figures `figures/s2_*.png`, ~1 min) |

## Répartition du travail

### Personne A — NGUYEN Vinh Tri : algorithmes (S1 + S2.2)

- [x] `apriori.py` : 3 méthodes de génération, élagage selon le principe Apriori, comptage du support, affichage verbose
- [x] `section1_tests.py` : comparaison avec l'énoncé (Bread/Milk) → **les 3 méthodes reproduisent exactement l'énoncé** ; jeux (a) et (b)
- [x] `section2_benchmark.py` : 3 figures `figures/s2_*.png`
- [x] Parties S1 et S2 du compte rendu (`rapport/section1.tex`, `rapport/section2.tex`, compilation testée avec le préambule du TD1)

### Personne B — NGUYEN Dinh Huy : outils et bibliothèques (S2.1 + S3)

- [ ] `generator.py` (S2.1) — **écrit provisoirement par A pour lancer S2.2 ; B le relit et rédige le paragraphe S2.1 dans `section2.tex` (TODO)**.
  Paramètre optionnel `skew` en plus (popularité de type Zipf, 0 par défaut = uniforme) : avec des données
  uniformes, Brute-force n'est jamais nettement plus lent, donc impossible d'obtenir la figure « Brute-force lent ».
- [ ] Environnement : venv, `mlxtend`, `pyspark`, **Java** (pas de Java sur la machine Windows actuelle → utiliser WSL/Linux)
- [ ] `section3_verif.py` : MLxtend et Spark sur Bread/Milk, comparaison avec le résultat attendu de l'énoncé
- [ ] `section3_benchmark.py` : figures `figures/s3_*.png`, trouver un scénario où notre implémentation bat Spark et un où c'est l'inverse
- [ ] Partie S3 du compte rendu, squelette `rapport/rapport.tex` (reprendre le modèle du TD1, `\input{section1}`…)
- [ ] `requirements.txt`, compléter le README (installation, Section 3), archive `NGUYEN-Dinh-Huy_NGUYEN-Vinh-Tri.zip`

## Remarques techniques

- **F(k-1)×F1** : pour obtenir l'affichage de l'énoncé, chaque itemset de F(k-1) est étendu par **tout**
  item fréquent qu'il ne contient pas (puis suppression des doublons), pas seulement par les items plus
  grands que son dernier item.
- **Ordre de l'affichage verbose** : à chaque niveau, les lignes N d'abord, puis les candidats comptés ;
  chaque groupe est trié par ordre lexicographique.
- **Brute-force et mémoire** : C(n, k) croît très vite (C(100,5) ≈ 75 millions). `apriori.py` génère les
  combinaisons à la volée, la mémoire n'explose donc plus, mais le **temps** si → éviter Brute-force avec
  beaucoup d'items et un minsup bas / skew élevé. `section2_benchmark.py` s'arrête au-delà de 2 millions de combinaisons.
- **S3.3** : utiliser `frequent_itemsets(T, minsup, "fk1_fk1")`. La configuration `n_items=100, width=(5,15),
  skew=0.5, minsup=0.1` tourne en ~0,03–0,1 s pour 1000–3000 transactions → probablement plus rapide que Spark ;
  pour que Spark gagne, augmenter le nombre de candidats (minsup plus bas, transactions plus longues).
- **Spark** met ~1 s à démarrer la JVM → plus rapide que notre code seulement quand il y a beaucoup de
  candidats (minsup bas, beaucoup d'items par transaction).
- Le code doit fonctionner sous Unix ; le compte rendu PDF est produit avec LaTeX ou Markdown (Word interdit).

## Arborescence

```
TD2/
├── apriori.py              # A
├── section1_tests.py       # A
├── generator.py            # B (version provisoire de A)
├── section2_benchmark.py   # A
├── section3_verif.py       # B
├── section3_benchmark.py   # B
├── figures/                # s2_*.png (A), s3_*.png (B)
├── rapport/                # section1.tex, section2.tex (A), rapport.tex + section3.tex (B)
└── requirements.txt
```
