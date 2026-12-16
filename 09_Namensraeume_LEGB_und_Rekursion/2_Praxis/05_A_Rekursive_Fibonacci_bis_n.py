"""Kapitel 09 – Praxisaufgabe 5: Rekursive Fibonacci-Folge bis zur Obergrenze `n`.

>>> fibonacci_bis_n(-1)
[]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(1)
[0, 1, 1]
>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
"""


# 1. Rekursive Fibonacci-Liste mit Default-Parametern a=0, b=1 als Zustand
def fibonacci_bis_n(n: int, a: int = 0, b: int = 1) -> list[int]:
    """Liefert rekursiv alle Fibonacci-Zahlen, die kleiner oder gleich `n` sind."""
    if a > n:
        return []
    return [a] + fibonacci_bis_n(n, b, a + b)


# 2. Doctest und Demo-Ausgabe für verschiedene Grenzen
if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 5: Rekursive Fibonacci-Sequenz bis n ===")
    for grenze in (0, 15, 60):
        print(f"Bis {grenze:2d}: {fibonacci_bis_n(grenze)}")
