"""Kapitel 08 – Praxisaufgabe 5 (Variante): Fibonacci-Folge bis zur Obergrenze `n`.

>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(-3)
[]
"""


# 1. Reine Funktion: berechnet alle Fibonacci-Zahlen <= n ohne eigenes print()
def fibonacci_bis_n(n: int) -> list[int]:
    """Berechnet alle Fibonacci-Zahlen <= n und gibt sie als Liste zurueck."""
    if n < 0:
        return []

    folge: list[int] = []
    a, b = 0, 1
    while a <= n:
        folge.append(a)
        a, b = b, a + b
    return folge


# 2. Demo-Aufruf mit Ausgabe im Hauptprogramm
if __name__ == "__main__":
    werte = fibonacci_bis_n(60)
    print("Fibonacci-Zahlen bis 60:", werte)
