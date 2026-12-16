"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · ZUSATZAUFGABE 4
  Gültige Sudoku-Zeile elegant mit `set()` und Längenprüfung verifizieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie ein `set` (Menge) Duplikate automatisch entfernt und
     Reihenfolgen ignoriert.
  2. Erkennen, warum `set(zeile) == set(range(1, 10))` allein nicht reicht –
     erst zusammen mit `len(zeile) == 9` sind auch Überlängen ausgeschlossen.

Aufgabenstellung:
Implementiere eine Funktion, die überprüft, ob eine Liste genau neun Zahlen
umfasst und jede Ziffer von 1 bis 9 exakt einmal enthält.

Warum brauchen wir beide Prüfungen gemeinsam? Schauen wir auf den Vergleich:

  [8, 2, 7, 1, 5, 4, 3, 9, 6]  ──▶  len == 9  UND  set == {1..9}  ──▶  True
  [8, 2, 7, 1, 5, 4, 3, 9, 9]  ──▶  len == 9, aber 6 fehlt        ──▶  False
  [1..9, 9] (10 Zahlen!)       ──▶  set == {1..9}, aber len != 9  ──▶  False

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  set()      │ Eine ungeordnete Menge ohne Duplikate – wandelt eine Liste in
             │ ihre eindeutigen Werte um (`set([1, 1, 2]) == {1, 2}`).

  range(1,10)│ Erzeugt genau die Ziffern `1` bis `9` (die `10` ist exklusiv).

  and        │ Logisches UND: Der Gesamtausdruck ist nur dann `True`, wenn
             │ sowohl die Länge als auch der Mengenvergleich stimmen.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · VOLLSTÄNDIGKEIT UND EINDEUTIGKEIT IN EINER ZEILE PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────
#  Der kombinierte Rückgabeausdruck prüft in einem Schritt alle Sudoku-Regeln
#  für eine Zeile: exakt 9 Einträge, keine 0, keine Zahl > 9 und kein Duplikat.

def ist_gueltige_sudoku_zeile(zeile: list[int]) -> bool:
    """Prüft, ob `zeile` genau 9 Zahlen enthält und exakt die Ziffern 1 bis 9 abdeckt.

    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 6])
    True
    >>> ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 9])
    False
    >>> ist_gueltige_sudoku_zeile([1, 2, 3, 4, 5, 6, 7, 8, 0])
    False
    """
    # Länge == 9 UND Set-Vergleich mit {1..9} garantieren Vollständigkeit ohne Duplikate.
    return len(zeile) == 9 and set(zeile) == set(range(1, 10))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    gueltig = [8, 2, 7, 1, 5, 4, 3, 9, 6]
    duplikat = [8, 2, 7, 1, 5, 4, 3, 9, 9]
    print("Gültige Zeile:", ist_gueltige_sudoku_zeile(gueltig))
    print("Zeile mit doppelter 9:", ist_gueltige_sudoku_zeile(duplikat))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Mengenvergleich statt umständlicher Schleifen:
#     `set(zeile) == set(range(1, 10))` prüft unabhängig von der Reihenfolge,
#     ob alle neun Ziffern von 1 bis 9 vorkommen.
#
#  2. Längenprüfung gegen versteckte Duplikate:
#     Da ein `set` doppelte Elemente zusammenfasst, schützt `len(zeile) == 9`
#     zuverlässig vor Listen mit mehr als neun Einträgen.
#
# ══════════════════════════════════════════════════════════════════════════════
