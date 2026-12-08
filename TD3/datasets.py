"""Jeux de donnees de l'enonce, recopies tels quels.

Un jeu de donnees est un tuple (noms des attributs, tuples d'entrainement) ;
la classe est la derniere colonne.
"""

# Exercice 2
CUSTOMERS = (["Customer ID", "Gender", "Car Type", "Shirt Size", "Class"],
             [["1", "M", "Family", "Small", "C0"],
              ["2", "M", "Sports", "Medium", "C0"],
              ["3", "M", "Sports", "Medium", "C0"],
              ["4", "M", "Sports", "Large", "C0"],
              ["5", "M", "Sports", "Extra Large", "C0"],
              ["6", "M", "Sports", "Extra Large", "C0"],
              ["7", "F", "Sports", "Small", "C0"],
              ["8", "F", "Sports", "Small", "C0"],
              ["9", "F", "Sports", "Medium", "C0"],
              ["10", "F", "Luxury", "Large", "C0"],
              ["11", "M", "Family", "Large", "C1"],
              ["12", "M", "Family", "Extra Large", "C1"],
              ["13", "M", "Family", "Medium", "C1"],
              ["14", "M", "Luxury", "Extra Large", "C1"],
              ["15", "F", "Luxury", "Small", "C1"],
              ["16", "F", "Luxury", "Small", "C1"],
              ["17", "F", "Luxury", "Medium", "C1"],
              ["18", "F", "Luxury", "Medium", "C1"],
              ["19", "F", "Luxury", "Medium", "C1"],
              ["20", "F", "Luxury", "Large", "C1"]])

# Exercice 3
EX3 = (["Instance", "a1", "a2", "a3", "Target Class"],
       [["1", "T", "T", 1.0, "+"],
        ["2", "T", "T", 6.0, "+"],
        ["3", "T", "F", 5.0, "-"],
        ["4", "F", "F", 4.0, "+"],
        ["5", "F", "T", 7.0, "-"],
        ["6", "F", "T", 3.0, "-"],
        ["7", "F", "F", 8.0, "-"],
        ["8", "T", "F", 7.0, "+"],
        ["9", "F", "T", 5.0, "-"]])

# Exercice 4
EX4 = (["A", "B", "Class Label"],
       [["T", "F", "+"],
        ["T", "T", "+"],
        ["T", "T", "+"],
        ["T", "F", "-"],
        ["T", "T", "+"],
        ["F", "F", "-"],
        ["F", "F", "-"],
        ["F", "F", "-"],
        ["T", "T", "-"],
        ["T", "F", "-"]])
