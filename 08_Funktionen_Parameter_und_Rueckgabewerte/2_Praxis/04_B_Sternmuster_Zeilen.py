"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 4 (VARIANTE)
  Sternmuster nach Zeilenanzahl zeilenweise aufbauen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit einer einfachen `for`-Schleife zeilenweise ein Balken- oder
     Dreiecksmuster aus Sternen ausgeben.
  2. Den Unterschied zwischen `anzahl_zeilen` (Übergabeparameter) und dem
     konkreten Startwert `3` (Argument) verinnerlichen.

Aufgabenstellung:
Implementiere eine Funktion mit dem Parameter `anzahl_zeilen`, die zeilenweise
eine wachsende Anzahl von Sternen (`*`) auf der Konsole ausgibt – von einem
Stern in Zeile 1 bis zu `anzahl_zeilen` Sternen in der untersten Zeile.

Genau wie bei einfachen Konsolen-Balkendiagrammen hängt jede Zeilenlänge direkt
von der laufenden Zeilenzahl ab:

  ┌─────────┬──────────────┬─────────┐
  │ zeile   │ Ausdruck     │ Ausgabe │
  ├─────────┼──────────────┼─────────┤
  │    1    │ "*" * 1      │ *       │
  │    2    │ "*" * 2      │ **      │
  │    3    │ "*" * 3      │ ***     │
  └─────────┴──────────────┴─────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  for-       │ Zählschleife, die einen Block automatisch für jeden Wert aus
  Schleife   │ einem Bereich (`range`) einmal durchläuft.

  range()    │ Liefert ganze Zahlen von `1` bis `anzahl_zeilen` (weil der
             │ Endwert `anzahl_zeilen + 1` exklusiv ist).

  -> None    │ Kennzeichnet, dass diese Funktion ausschließlich Text ausgibt
             │ und kein Berechnungsergebnis per `return` liefert.

Automatische Beispieltests (Doctests):
>>> sternmuster(3)
*
**
***
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · STERNMUSTER PER SCHLEIFE UND STRING-WIEDERHOLUNG
# ──────────────────────────────────────────────────────────────────────────────
#  In jedem Schleifendurchlauf wächst `zeile` um 1, und `"*" * zeile` erzeugt
#  genau die passende Anzahl an Sternen für diese Zeile.

def sternmuster(anzahl_zeilen: int) -> None:
    """Gibt `anzahl_zeilen` Zeilen mit jeweils 1 bis `anzahl_zeilen` Sternen aus."""
    for zeile in range(1, anzahl_zeilen + 1):
        print("*" * zeile)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    sternmuster(3)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Parametrisierte Ausgabe:
#     Durch den Parameter `anzahl_zeilen` lässt sich die Höhe des Musters bei
#     jedem Aufruf flexibel steuern, ohne den Funktionscode anzupassen.
#
#  2. Grenzen von `range(1, anzahl_zeilen + 1)`:
#     Der Startwert `1` ist enthalten, der Stopp-Wert `anzahl_zeilen + 1` ist
#     ausgeschlossen – dadurch entstehen exakt `anzahl_zeilen` Durchläufe.
#
# ══════════════════════════════════════════════════════════════════════════════
