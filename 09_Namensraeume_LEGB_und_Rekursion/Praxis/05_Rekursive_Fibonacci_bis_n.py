"""Kapitel 09 – Praxisaufgabe 5: Rekursive Fibonacci-Folge bis zur Obergrenze `n`.

Aufgabenstellung:
Entwickle eine rekursive Funktion mit dem Übergabeparameter `n`, die alle
Werte der Fibonacci-Folge liefert, die kleiner oder gleich `n` sind. Ausgehend
von 0 und 1 ergibt sich jedes weitere Glied als Summe seiner beiden Vorgänger.

Erklärung (für Laien):
- Wir merken uns die aktuelle Zahl `a` (startet bei 0) und die nächste Zahl `b`
  (startet bei 1).
- Basisfall: Sobald `a > n` ist, hören wir auf und geben eine leere Liste zurück.
- Rekursiver Fall: Wir hängen `a` vorn an und rufen dieselbe Funktion mit
  `(b, a + b)` wieder auf.

Beispiele (automatisch prüfbar per Doctest):
>>> fibonacci_bis_n(-1)
[]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(1)
[0, 1, 1]
>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
"""


def fibonacci_bis_n(n: int, a: int = 0, b: int = 1) -> list[int]:
    """Liefert rekursiv alle Fibonacci-Zahlen, die kleiner oder gleich `n` sind."""
    # Basisfall: aktuelle Fibonacci-Zahl überschreitet das Maximum `n`
    if a > n:
        return []
    # Rekursiver Fall: aktuelles `a` übernehmen und mit (b, a + b) weiterrechnen
    return [a] + fibonacci_bis_n(n, b, a + b)


if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 5: Rekursive Fibonacci-Sequenz bis n ===")
    for grenze in (0, 15, 60):
        print(f"Bis {grenze:2d}: {fibonacci_bis_n(grenze)}")
