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
def generate_transactions(n_transactions, n_items, width=(5, 20), seed=None) -> list[list[str]]
#   items "p0", "p1", ... ; chaque transaction contient entre width[0] et width[1] items distincts,
#   tires avec une popularite fixe (poids 1/sqrt(i+1) pour p_i) ; seed rend le jeu reproductible
```

## Installation

Comme dans l'énoncé, les bibliothèques sont installées dans un venv à côté du dossier `TD2/` :

```
python3 -m venv ../venv-bigdata
source ../venv-bigdata/bin/activate
pip3 install -r requirements.txt
```

Spark a aussi besoin de Java (`java -version` doit fonctionner ; sous Ubuntu : `sudo apt install openjdk-25-jre-headless`). Testé avec Python 3.14 et OpenJDK 25.

## Exécution

Depuis le dossier `TD2/`, venv activé :

| Commande | Contenu |
|---|---|
| `python3 section1_tests.py` | Section 1 : comparaison avec l'affichage de l'énoncé (Bread/Milk), jeux (a) et (b) |
| `python3 generator.py` | Section 2.1 : exemple de 5 transactions |
| `python3 section2_benchmark.py` | Section 2 : benchmark des 3 méthodes (figures `figures/s2_*.png`, ~1 min) |
| `python3 section3_verif.py` | Section 3.1–3.2 : MLxtend et Spark sur Bread/Milk, comparaison avec l'énoncé et notre implémentation |
| `python3 section3_benchmark.py` | Section 3.3 : benchmark vs MLxtend et Spark (figures `figures/s3_*.png`, ~3 min 30) |

Compte rendu : `cd rapport && latexmk -pdf rapport.tex`

## Répartition du travail

### Personne A — NGUYEN Vinh Tri : algorithmes (S1 + S2.2)

- [x] `apriori.py` : 3 méthodes de génération, élagage selon le principe Apriori, comptage du support, affichage verbose
- [x] `section1_tests.py` : comparaison avec l'énoncé (Bread/Milk) → **les 3 méthodes reproduisent exactement l'énoncé** ; jeux (a) et (b)
- [x] `section2_benchmark.py` : 2 figures `figures/s2_*.png` (générateur à 3 paramètres, popularité fixe des items)
- [x] Parties S1 et S2 du compte rendu (`rapport/section1.tex`, `rapport/section2.tex`, compilation testée avec le préambule du TD1)

### Personne B — NGUYEN Dinh Huy : outils et bibliothèques (S2.1 + S3)

- [x] `generator.py` (S2.1) — écrit provisoirement par A pour lancer S2.2 ; relu par B (pas de modification), paragraphe S2.1 rédigé dans `section2.tex`.
  Seulement les 3 paramètres de l'énoncé (+ `seed`). Popularité fixe des items (poids 1/√(i+1)) : avec un tirage
  uniforme, les items sont tous fréquents ou tous infréquents, et la figure « Brute-force lent » n'est pas linéaire.
  Figures : `n_items=10, width=(4,8), minsup=0.2` (méthodes équivalentes) et `n_items=100, width=(5,15), minsup=0.1` (Brute-force lent).
- [x] Environnement : venv `../venv-bigdata`, `mlxtend` 0.25.0, `pyspark` 4.3.0, **Java** (OpenJDK 25, sous Linux)
- [x] `section3_verif.py` : MLxtend et Spark sur Bread/Milk → **mêmes 8 itemsets et mêmes supports que l'énoncé et que notre implémentation**
- [x] `section3_benchmark.py` : figures `figures/s3_*.png` → notre implémentation bat Spark avec `n_items=10, width=(4,8), minsup=0.2` ; Spark bat notre implémentation avec `n_items=30, width=(10,20), minsup=0.1` (**à relancer sous Linux** après le changement de générateur)
- [x] Partie S3 du compte rendu (`rapport/section3.tex`), `rapport/rapport.tex` (modèle du TD1, `\input{section1}`…)
- [x] `requirements.txt`, compléter le README (installation, Section 3)
- [x] Archive `NGUYEN-Dinh-Huy_NGUYEN-Vinh-Tri.zip`

## Remarques techniques

- **F(k-1)×F1** : pour obtenir l'affichage de l'énoncé, chaque itemset de F(k-1) est étendu par **tout**
  item fréquent qu'il ne contient pas (puis suppression des doublons), pas seulement par les items plus
  grands que son dernier item.
- **Ordre de l'affichage verbose** : à chaque niveau, les lignes N d'abord, puis les candidats comptés ;
  chaque groupe est trié par ordre lexicographique.
- **Brute-force et mémoire** : C(n, k) croît très vite (C(100,5) ≈ 75 millions). `apriori.py` génère les
  combinaisons à la volée, la mémoire n'explose donc plus, mais le **temps** si → éviter Brute-force avec
  beaucoup d'items et des itemsets fréquents longs. `section2_benchmark.py` s'arrête au-delà de 2 millions de combinaisons.
- **S3.3** : utiliser `frequent_itemsets(T, minsup, "fk1_fk1")`. La configuration `n_items=10, width=(4,8),
  minsup=0.2` tourne en ~0,01–0,04 s pour 1000–3000 transactions → plus rapide que Spark (~0,4 s) ;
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
