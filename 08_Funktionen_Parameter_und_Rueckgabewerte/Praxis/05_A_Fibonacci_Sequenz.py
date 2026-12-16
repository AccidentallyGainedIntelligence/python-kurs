"""Kapitel 08 – Praxisaufgabe 5: Fibonacci-Folge bis zur Obergrenze `n`."""


# 1. Alle Fibonacci-Zahlen <= n iterativ bestimmen, ausgeben und zurückgeben
def fibonacci_bis(n: int) -> list[int]:
    """Berechnet alle Fibonacci-Zahlen <= n, gibt sie aus und liefert sie als Liste zurück.

    >>> fibonacci_bis(34)
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    >>> fibonacci_bis(0)
    [0]
    [0]
    >>> fibonacci_bis(-3)
    []
    []
    """
    if n < 0:
        print([])
        return []

    folge: list[int] = []
    a, b = 0, 1
    while a <= n:
        folge.append(a)
        # Gleichzeitige Zuweisung ohne Hilfsvariable
        a, b = b, a + b
    print(folge)
    return folge


# 2. Demo-Aufruf bis 60
if __name__ == "__main__":
    fibonacci_bis(60)
