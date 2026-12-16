"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 5
  Rekursive Fibonacci-Folge bis zur Obergrenze `n`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Fibonacci-Folge rekursiv erzeugen, indem wir die beiden aktuellen
     Werte `a` und `b` als Default-Parameter weiterreichen.
  2. Basisfall (`a > n`) und rekursiven Aufbau (`[a] + fibonacci_bis_n(...)`)
     klar voneinander abgrenzen.

Aufgabenstellung:
Entwickle eine rekursive Funktion mit dem Übergabeparameter `n`, die alle
Werte der Fibonacci-Folge liefert, die kleiner oder gleich `n` sind. Ausgehend
von 0 und 1 ergibt sich jedes weitere Glied als Summe seiner beiden Vorgänger.

So schrumpft der Abstand zu `n` mit jedem rekursiven Schritt (Beispiel `n = 2`):

  fibonacci_bis_n(2, 0, 1)  ──▶  [0] + fibonacci_bis_n(2, 1, 1)
                                         └─ [1] + fibonacci_bis_n(2, 1, 2)
                                                    └─ [1] + fibonacci_bis_n(2, 2, 3)
                                                               └─ [2] + [] (weil 3 > 2)
  Ergebnis: [0, 1, 1, 2]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Basisfall  │ `if a > n: return []` – beendet die Rekursion sofort, sobald
             │ die nächste Zahl die Obergrenze `n` überschreitet.

  Default-   │ `a: int = 0, b: int = 1` halten den Zustand der Folge zwischen
  Parameter  │ den rekursiven Aufrufen, während außen nur `fibonacci_bis_n(34)`
             │ übergeben werden muss.

Automatische Beispieltests (Doctests):
>>> fibonacci_bis_n(-1)
[]
>>> fibonacci_bis_n(0)
[0]
>>> fibonacci_bis_n(1)
[0, 1, 1]
>>> fibonacci_bis_n(34)
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · REKURSIVE BERECHNUNG MIT MITGEFÜHRTEM PAAR `(a, b)`
# ──────────────────────────────────────────────────────────────────────────────
#  Durch das Weiterreichen von `(b, a + b)` berechnen wir jede Fibonacci-Zahl
#  genau einmal – ohne die exponentielle Doppelarbeit der naiven `fib(n-1)+fib(n-2)`-Form!

def fibonacci_bis_n(n: int, a: int = 0, b: int = 1) -> list[int]:
    """Liefert rekursiv alle Fibonacci-Zahlen, die kleiner oder gleich `n` sind."""
    # Basisfall: aktuelle Fibonacci-Zahl überschreitet das Maximum `n`
    if a > n:
        return []
    # Rekursiver Fall: aktuelles `a` übernehmen und mit (b, a + b) weiterrechnen
    return [a] + fibonacci_bis_n(n, b, a + b)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 5: Rekursive Fibonacci-Sequenz bis n ===")
    for grenze in (0, 15, 60):
        print(f"Bis {grenze:2d}: {fibonacci_bis_n(grenze)}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zustandsübergabe über Default-Parameter:
#     Mit `a=0, b=1` bleibt der Aufruf von außen schlicht (`fibonacci_bis_n(34)`),
#     während die Rekursion intern den jeweils nächsten Zustand weitergibt.
#
#  2. Linear statt exponentiell:
#     Weil jeder rekursive Schritt direkt `(b, a + b)` übergibt, wächst die
#     Anzahl der Aufrufe nur linear mit der Länge der Folge.
#
# ══════════════════════════════════════════════════════════════════════════════
