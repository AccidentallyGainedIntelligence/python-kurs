"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · ZUSATZAUFGABE 1
  Durchschnitt beliebig vieler Zahlen mit `*zahlen` berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `*zahlen` (variable Argumentliste) beliebig viele Zahlen annehmen.
  2. Den Randfall "keine Zahlen übergeben" sauber abfangen, um eine
     `ZeroDivisionError`-Ausnahme zu verhindern.
  3. Summe und Anzahl mit den eingebauten Funktionen `sum()` und `len()`
     kombinieren.

Aufgabenstellung:
Implementiere eine Funktion mit variabler Parameteranzahl, die beliebig viele
Zahlen entgegennimmt und deren arithmetischen Mittelwert berechnet.

Stell dir vor, wir berechnen die mittlere Antwortzeit (Latenz) eines Servers
oder eine Durchschnittsnote – egal ob 2, 4 oder 50 Werte vorliegen:

  durchschnitt(12, 18, 30)  ──▶  zahlen = (12, 18, 30)
                                 sum = 60, len = 3  ──▶  60 / 3 = 20.0
  durchschnitt()            ──▶  zahlen = ()        ──▶  Schutz: return 0.0

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  *zahlen    │ Sammelt beliebig viele positionelle Argumente in einem Tuple
             │ namens `zahlen` (funktioniert genauso wie `*args`).

  sum / len  │ `sum(zahlen)` addiert alle Elemente; `len(zahlen)` zählt, wie
             │ viele Elemente im Tuple liegen.

  ZeroDiv.   │ `ZeroDivisionError` entsteht bei Division durch 0 – deshalb
  Error      │ prüfen wir vorher immer `if not zahlen:`.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · MITTELWERT MIT SCHUTZ VOR DIVISION DURCH NULL
# ──────────────────────────────────────────────────────────────────────────────
#  Ohne Argumente ist `zahlen` das leere Tuple `()`, also falsch (`not zahlen`).
#  Wir geben dann sofort `0.0` zurück statt durch `0` zu teilen.

def durchschnitt(*zahlen: float) -> float:
    """Berechnet den arithmetischen Mittelwert beliebig vieler Zahlen (0.0 ohne Eingabe).

    >>> durchschnitt(12, 18, 30)
    20.0
    >>> durchschnitt(4.5, 5.5)
    5.0
    >>> durchschnitt()
    0.0
    """
    if not zahlen:
        return 0.0
    return sum(zahlen) / len(zahlen)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Durchschnitt (12, 18, 30, 40):", durchschnitt(12, 18, 30, 40))
    print("Durchschnitt ohne Werte:", durchschnitt())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Sprechender Name statt nur `*args`:
#     `*zahlen` macht sofort klar, welche Art von Werten erwartet wird – der
#     Stern `*` sorgt für das Einsammeln als Tuple.
#
#  2. Absicherung gegen `ZeroDivisionError`:
#     Vor jeder Division durch `len(...)` prüfen wir, ob die Sammlung leer ist.
#
# ══════════════════════════════════════════════════════════════════════════════
