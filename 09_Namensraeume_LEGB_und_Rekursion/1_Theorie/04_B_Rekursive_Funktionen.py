"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · THEORIE 4
  Rekursive Funktionen: Basisfall, rekursiver Schritt und iterativer Vergleich
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie eine rekursive Funktion ein Problem in kleinere,
     gleichartige Teilprobleme zerlegt.
  2. Die zwei Pflicht-Bausteine jeder Rekursion kennen: Basisfall (Abbruch)
     und rekursiver Fall (Schritt Richtung Basisfall).
  3. Rekursion und Iteration (Schleife) am Beispiel der Fakultät direkt
     vergleichen.

So baut sich der Aufrufstapel (Call Stack) bei `fakultaet_rekursiv(4)` auf und
klappt ab dem Basisfall Schritt für Schritt wieder zusammen:

  fakultaet(4) = 4 * fakultaet(3)               ──▶  4 * 6 = 24
                      └─ 3 * fakultaet(2)       ──▶  3 * 2 = 6
                              └─ 2 * fakultaet(1)──▶ 2 * 1 = 2
                                      └─ Basisfall: return 1

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Rekursion  │ Eine Funktion ruft sich selbst mit einer vereinfachten Eingabe
             │ erneut auf, bis ein direkter Basisfall erreicht ist.

  Basisfall  │ Die Abbruchbedingung (`if n == 0:` oder `if n <= 1:`), ohne die
             │ eine Endlos-Rekursion mit `RecursionError` entsteht.

  Iteration  │ Wiederholung mit einer klassischen Schleife (`for`/`while`) –
             │ in Python meist schneller und speichersparender als Rekursion.

Automatische Beispieltests (Doctests):
>>> summe_rekursiv(5)
15
>>> fakultaet_rekursiv(5)
120
>>> fakultaet_iterativ(5)
120
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · REKURSIVE SUMME: 1 + 2 + ... + n
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst sichern wir negative Zahlen per `ValueError` ab. Danach kommen die
#  beiden Pflicht-Bausteine: Basisfall (`n == 0 -> 0`) und rekursiver Schritt
#  (`n + summe_rekursiv(n - 1)`).

def summe_rekursiv(n: int) -> int:
    """Berechnet die Summe 1 + 2 + ... + n rekursiv."""
    if n < 0:
        raise ValueError("n muss größer oder gleich 0 sein.")
    # 1. Basisfall: bei 0 ist die Summe fertig
    if n == 0:
        return 0
    # 2. Rekursiver Fall: ein Schritt Richtung 0
    return n + summe_rekursiv(n - 1)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · REKURSIVE FAKULTÄT (`n!`)
# ──────────────────────────────────────────────────────────────────────────────
#  Dasselbe Muster bei der Multiplikation: Für `0!` und `1!` gilt sofort `1`,
#  alle größeren Werte führen wir auf `n * fakultaet_rekursiv(n - 1)` zurück.

def fakultaet_rekursiv(n: int) -> int:
    """Berechnet n! = 1 * 2 * ... * n rekursiv."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    # Basisfall: 0! = 1 und 1! = 1
    if n <= 1:
        return 1
    return n * fakultaet_rekursiv(n - 1)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ITERATIVER VERGLEICH MIT `for`-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Zum direkten Vergleich lösen wir `n!` auch mit einer Schleife. Sie braucht
#  keinen wachsenden Aufrufstapel und stößt bei großen Zahlen nicht an Pythons
#  Rekursionslimit (~1000 Ebenen).

def fakultaet_iterativ(n: int) -> int:
    """Berechnet n! zum Vergleich iterativ mit einer for-Schleife."""
    if n < 0:
        raise ValueError("Fakultät ist nur für n >= 0 definiert.")
    ergebnis = 1
    for zahl in range(2, n + 1):
        ergebnis *= zahl
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  4 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    print("=== Theorie 4: Rekursive Funktionen ===")
    print("summe_rekursiv(5) =", summe_rekursiv(5))
    print("fakultaet_rekursiv(5) =", fakultaet_rekursiv(5))
    print("fakultaet_iterativ(5) =", fakultaet_iterativ(5))
    doctest.testmod(verbose=False)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zwei Pflicht-Bausteine der Rekursion:
#     Jede rekursive Funktion benötigt einen erreichbaren Basisfall (Abbruch)
#     und einen rekursiven Fall, der die Eingabe gezielt verkleinert.
#
#  2. Rekursion vs. Iteration:
#     Für lineare Berechnungen sind Schleifen in Python schneller und
#     speicherschonender. Rekursion glänzt bei natürlich verschachtelten
#     Strukturen wie Ordnerbäumen oder Permutationen.
#
# ══════════════════════════════════════════════════════════════════════════════
