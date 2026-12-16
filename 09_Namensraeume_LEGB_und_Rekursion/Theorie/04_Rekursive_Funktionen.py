"""Kapitel 09 – Theorie 4: Rekursive Funktionen (Basisfall und rekursiver Fall).

Kurz erklärt (für Laien):
Eine rekursive Funktion ruft sich selbst wieder auf, um ein großes Problem in
kleinere, gleichartige Teilprobleme zu zerlegen.

Jede rekursive Funktion braucht zwingend zwei Bausteine:
1. Basisfall (Abbruchbedingung): Wann ist das Problem so klein, dass man
   sofort ein Ergebnis zurückgeben kann? Ohne Basisfall entsteht eine
   Endlos-Rekursion (`RecursionError`).
2. Rekursiver Fall: Die Funktion ruft sich selbst mit einem verkleinerten Wert
   auf und bewegt sich so Schritt für Schritt auf den Basisfall zu.

Praxis-Hinweis:
Schleifen (iterativ) sind in Python meist schneller und speichersparender.
Rekursion nutzt man vor allem dann, wenn das Problem von Natur aus verschachtelt
ist (z. B. Fakultät, Fibonacci, Ordnerbäume oder Permutationen).

Beispiele (automatisch prüfbar per Doctest):
>>> summe_rekursiv(5)
15
>>> fakultaet_rekursiv(5)
120
>>> fakultaet_iterativ(5)
120
"""


def summe_rekursiv(n: int) -> int:
    """Berechnet die Summe 1 + 2 + ... + n rekursiv."""
    if n < 0:
        raise ValueError("n muss größer oder gleich 0 sein.")
    # 1. Basisfall: bei 0 ist die Summe fertig
    if n == 0:
        return 0
    # 2. Rekursiver Fall: ein Schritt Richtung 0
    return n + summe_rekursiv(n - 1)


def fakultaet_rekursiv(n: int) -> int:
    """Berechnet n! = 1 * 2 * ... * n rekursiv."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    # Basisfall: 0! = 1 und 1! = 1
    if n <= 1:
        return 1
    return n * fakultaet_rekursiv(n - 1)


def fakultaet_iterativ(n: int) -> int:
    """Berechnet n! zum Vergleich iterativ mit einer for-Schleife."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    ergebnis = 1
    for zahl in range(2, n + 1):
        ergebnis *= zahl
    return ergebnis


if __name__ == "__main__":
    import doctest

    print("=== Theorie 4: Rekursive Funktionen ===")
    print("summe_rekursiv(5) =", summe_rekursiv(5))
    print("fakultaet_rekursiv(5) =", fakultaet_rekursiv(5))
    print("fakultaet_iterativ(5) =", fakultaet_iterativ(5))
    doctest.testmod(verbose=False)
