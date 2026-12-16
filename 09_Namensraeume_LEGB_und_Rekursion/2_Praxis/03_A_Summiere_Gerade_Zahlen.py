"""Kapitel 09 – Praxisaufgabe 3: Alle geraden Zahlen einer Liste summieren.

>>> summiere_gerade_zahlen([3, 4, 7, 8, 9, 10])
22
>>> summiere_gerade_zahlen(mehr_zahlen)
404
"""

mehr_zahlen = [11, 84, 42, 37, 65, 28, 91, 54, 120, 19, 76, 63]


# 1. Alle geraden Einträge (Rest bei Division durch 2 == 0) aufsummieren
def summiere_gerade_zahlen(liste: list[int]) -> int:
    """Durchläuft `liste` und addiert ausschließlich alle geraden Zahlen."""
    gesamtsumme = 0
    for zahl in liste:
        if zahl % 2 == 0:
            gesamtsumme += zahl
    return gesamtsumme


# 2. Doctest und Demo-Ausgabe
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 3: summiere_gerade_zahlen ===")
    print("Summe der geraden Zahlen in mehr_zahlen:", summiere_gerade_zahlen(mehr_zahlen))
