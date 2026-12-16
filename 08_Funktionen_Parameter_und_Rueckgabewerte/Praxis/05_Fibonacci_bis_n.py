"""
Kapitel 08 – Praxisaufgabe 5 (Variante): Fibonacci-Folge bis zur Obergrenze `n`.

Aufgabenstellung:
Erstelle eine Funktion mit dem Parameter `n`, die alle Glieder der
Fibonacci-Folge bis einschließlich `n` als Liste zurückgibt. Ausgehend von
0 und 1 bildet jede weitere Zahl die Summe ihrer beiden Vorgänger.

>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(-3)
[]
"""


# Praxisbeispiel: Wachstumsreihen, Story-Point-Skalen im agilen Projektmanagement
# (1, 2, 3, 5, 8, 13, 21) oder schrittweise Wartezeiten beim Wiederverbinden (Backoff).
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


if __name__ == "__main__":
    werte = fibonacci_bis_n(60)
    print("Fibonacci-Zahlen bis 60:", werte)
