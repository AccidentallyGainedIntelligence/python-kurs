"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 5
  Fibonacci-Folge bis zur Obergrenze `n` iterativ berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Bildungsregel der Fibonacci-Folge mit einer `while`-Schleife bis zur
     Obergrenze `n` umsetzen.
  2. Die gleichzeitige Mehrfachzuweisung (`a, b = b, a + b`) verstehen, mit der
     wir ganz ohne Hilfsvariable weiterrücken.
  3. Randfälle wie `n = 0` und negative Grenzen (`n < 0`) sauber behandeln.

Aufgabenstellung:
Implementiere eine Funktion, die eine ganze Zahl `n` entgegennimmt und alle
Werte der Fibonacci-Folge ermittelt, die nicht größer als `n` sind. Die Folge
startet mit 0 und 1; jeder weitere Wert ergibt sich als Summe der beiden
unmittelbar vorhergehenden Zahlen. Das Ergebnis wird ausgegeben und als Liste
zurückgeliefert.

Jeder Schritt verschiebt unser Zweierfenster `(a, b)` um genau eine Position:

  Start:    a = 0, b = 1   ──▶ anhängen: 0
  Schritt:  a = 1, b = 1   ──▶ anhängen: 1
  Schritt:  a = 1, b = 2   ──▶ anhängen: 1
  Schritt:  a = 2, b = 3   ──▶ anhängen: 2   (usw., solange a <= n)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Fibonacci  │ Zahlenfolge `0, 1, 1, 2, 3, 5, 8, ...`, bei der jede neue Zahl
             │ die Summe ihrer beiden direkten Vorgänger ist.

  while      │ Kopfgesteuerte Schleife, die läuft, solange ihre Bedingung
             │ (`a <= n`) wahr bleibt – ideal bei unbekannter Schrittzahl.

  a, b = ... │ Parallele Zuweisung (Tuple-Unpacking): Python berechnet erst die
             │ komplette rechte Seite (`b, a + b`) und weist dann gleichzeitig zu.

  .append()  │ Listenmethode, die genau einen neuen Wert hinten an die Liste
             │ `folge` anhängt.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · FIBONACCI-WERTE BIS `n` SAMMELN, AUSGEBEN UND ZURÜCKGEBEN
# ──────────────────────────────────────────────────────────────────────────────
#  Für negative Obergrenzen gibt es keine Fibonacci-Zahl – diesen Randfall
#  fangen wir sofort mit einer leeren Liste `[]` ab. Danach rückt `a, b` so
#  lange weiter, bis `a` die Obergrenze `n` überschreitet.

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


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    fibonacci_bis(60)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Parallele Zuweisung ohne Hilfsvariable:
#     `a, b = b, a + b` wertet erst beide Ausdrücke rechts aus und weist sie
#     danach atomar zu – so geht der alte Wert von `a` nicht verloren.
#
#  2. Abbruchbedingung `while a <= n`:
#     Prüfen wir `a` (den nächsten anzuhängenden Wert), deckt dieselbe Schleife
#     sofort auch `n = 0` (`[0]`) exakt ab.
#
# ══════════════════════════════════════════════════════════════════════════════
