"""Kapitel 09 – Theorie 4: Rekursive Funktionen (Basisfall und rekursiver Fall).

>>> summe_rekursiv(5)
15
>>> fakultaet_rekursiv(5)
120
>>> fakultaet_iterativ(5)
120
"""


# 1. Rekursive Summe 1 + 2 + ... + n mit Basisfall n == 0
def summe_rekursiv(n: int) -> int:
    """Berechnet die Summe 1 + 2 + ... + n rekursiv."""
    if n < 0:
        raise ValueError("n muss größer oder gleich 0 sein.")
    if n == 0:
        return 0
    return n + summe_rekursiv(n - 1)


# 2. Rekursive Fakultät n! mit Basisfall n <= 1
def fakultaet_rekursiv(n: int) -> int:
    """Berechnet n! = 1 * 2 * ... * n rekursiv."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    if n <= 1:
        return 1
    return n * fakultaet_rekursiv(n - 1)


# 3. Iterativer Vergleich per for-Schleife
def fakultaet_iterativ(n: int) -> int:
    """Berechnet n! zum Vergleich iterativ mit einer for-Schleife."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    ergebnis = 1
    for zahl in range(2, n + 1):
        ergebnis *= zahl
    return ergebnis


# 4. Demo-Ausgabe und Doctests
if __name__ == "__main__":
    import doctest

    print("=== Theorie 4: Rekursive Funktionen ===")
    print("summe_rekursiv(5) =", summe_rekursiv(5))
    print("fakultaet_rekursiv(5) =", fakultaet_rekursiv(5))
    print("fakultaet_iterativ(5) =", fakultaet_iterativ(5))
    doctest.testmod(verbose=False)
