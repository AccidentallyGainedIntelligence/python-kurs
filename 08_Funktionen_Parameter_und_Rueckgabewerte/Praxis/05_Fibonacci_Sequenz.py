"""
Kapitel 08 – Praxisaufgabe 5: Fibonacci-Folge bis zur Obergrenze `n`.

Aufgabenstellung:
Implementiere eine Funktion, die eine ganze Zahl `n` entgegennimmt und alle
Werte der Fibonacci-Folge ermittelt, die nicht größer als `n` sind. Die Folge
startet mit 0 und 1; jeder weitere Wert ergibt sich als Summe der beiden
unmittelbar vorhergehenden Zahlen. Das Ergebnis wird ausgegeben und als Liste
zurückgeliefert.

# Praxisbeispiel:
# Schätzskalen in agilen Softwareprojekten (Planning Poker: 1, 2, 3, 5, 8, 13, 21) oder
# schrittweise Wartezeiten (Backoff) bei wiederholten Netzwerkanfragen.
"""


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
        # Gleichzeitige Zuweisung: neues `a` ist altes `b`, neues `b` ist `a + b`.
        a, b = b, a + b
    print(folge)
    return folge


if __name__ == "__main__":
    fibonacci_bis(60)
