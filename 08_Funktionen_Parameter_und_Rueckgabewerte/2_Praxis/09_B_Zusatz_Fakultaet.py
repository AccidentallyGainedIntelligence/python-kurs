"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · ZUSATZAUFGABE 2
  Fakultät (`n!`) iterativ berechnen und ungültige Eingaben sauber melden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die Fakultät `n! = 1 * 2 * ... * n` (mit `0! = 1`) mit einer `for`-Schleife
     und einem Akkumulator (`ergebnis = 1`) berechnen.
  2. Ungültige negative Eingaben gezielt mit `raise ValueError(...)` abweisen.

Aufgabenstellung:
Entwickle eine Funktion, die für eine nicht-negative ganze Zahl `n` deren
Fakultät (`n! = 1 * 2 * ... * n`, mit `0! = 1`) bestimmt und bei negativen
Werten einen `ValueError` auslöst.

In der Kombinatorik zählt `n!`, wie viele Reihenfolgen es für `n` Aufgaben gibt:

  4! = 1 * 2 * 3 * 4 = 24
  0! = 1                  (Schleife `range(2, 1)` ist leer ──▶ bleibt bei 1)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Fakultät   │ Produkt aller ganzen Zahlen von `1` bis `n` (geschrieben `n!`);
             │ per mathematischer Definition gilt `0! = 1`.

  ValueError │ Standard-Ausnahme in Python, wenn ein Wert zwar den richtigen
             │ Datentyp (`int`) hat, aber inhaltlich ungültig ist (hier `n < 0`).

  raise      │ Schlüsselwort, mit dem wir eine Ausnahme bewusst auslösen, um
             │ fehlerhafte Eingaben sofort klar zu stoppen.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · FAKULTÄT ITERATIV BERECHNEN UND NEGATIVE WERTE ABFANGEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit `ergebnis = 1` (dem neutralen Element der Multiplikation).
#  Für `n = 0` und `n = 1` läuft `range(2, n + 1)` nullmal durch – und liefert
#  damit automatisch das exakte Ergebnis `1`.

def fakultaet(n: int) -> int:
    """Berechnet n! iterativ per Schleife und meldet negative Eingaben per ValueError.

    >>> fakultaet(0)
    1
    >>> fakultaet(4)
    24
    >>> fakultaet(6)
    720
    """
    if n < 0:
        raise ValueError("Fakultät ist für negative Zahlen nicht definiert.")

    ergebnis = 1
    for faktor in range(2, n + 1):
        ergebnis *= faktor
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for wert in (0, 1, 4, 6):
        print(f"{wert}! = {fakultaet(wert)}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Eingabevalidierung mit `ValueError`:
#     Statt bei `n < 0` ein falsches Ergebnis zu liefern, melden wir den Fehler
#     frühzeitig und explizit mit `raise ValueError(...)`.
#
#  2. Akkumulator für Produkte:
#     Bei Summen starten wir bei `0`, bei Produkten (wie der Fakultät) immer
#     bei `1`, da jede Multiplikation mit `0` das Ergebnis auf `0` setzt.
#
# ══════════════════════════════════════════════════════════════════════════════
