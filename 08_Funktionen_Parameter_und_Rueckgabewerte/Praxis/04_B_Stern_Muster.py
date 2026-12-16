"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 4
  Sternmuster mit Parameter `anzahl_zeilen` ausgeben
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `range(1, anzahl_zeilen + 1)` sauber von Zeile 1 bis einschließlich
     `anzahl_zeilen` zählen.
  2. String-Wiederholung (`"*" * zeile`) nutzen, statt eine zweite innere
     Schleife zu schreiben.
  3. Verstehen, warum eine reine Ausgabefunktion `-> None` zurückgibt.

Aufgabenstellung:
Definiere eine Funktion mit dem Übergabeparameter `anzahl_zeilen`, die eine
Stufenfigur aus Sternzeichen (`*`) auf der Konsole ausgibt: beginnend mit einem
Stern in der ersten Zeile bis hin zu `anzahl_zeilen` Sternen in der letzten Zeile.

So entsteht Zeile für Zeile unsere Stufenfigur (wie ein kleiner Fortschrittsbalken):

  zeile = 1  ──▶  "*" * 1  ──▶  *
  zeile = 2  ──▶  "*" * 2  ──▶  **
  zeile = 3  ──▶  "*" * 3  ──▶  ***

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  range()    │ Erzeugt eine Zahlenfolge – der Startwert ist inklusive, der
             │ Endwert exklusiv (`range(1, 6)` liefert 1, 2, 3, 4, 5).

  "*" * n    │ String-Multiplikation in Python: wiederholt den Text `"*"`
             │ genau `n`-mal hintereinander.

  -> None    │ Typ-Hinweis, dass die Funktion nur eine Aktion (Konsolenausgabe)
             │ ausführt und keinen Wert per `return` zurückliefert.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DAS STERNMUSTER ZEILE FÜR ZEILE AUSGEBEN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil `range()` vor dem Stopp-Wert endet, schreiben wir `anzahl_zeilen + 1`.
#  Dadurch erhalten wir exakt die Zeilennummern 1 bis `anzahl_zeilen`.

def stern_muster(anzahl_zeilen: int) -> None:
    """Gibt ein wachsendes Stern-Dreieck mit `anzahl_zeilen` Zeilen aus.

    >>> stern_muster(5)
    *
    **
    ***
    ****
    *****
    """
    for zeile in range(1, anzahl_zeilen + 1):
        print("*" * zeile)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    stern_muster(5)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Exklusiver Stopp-Wert bei `range(start, stop)`:
#     Um einschließlich `anzahl_zeilen` zu durchlaufen, muss als obere Grenze
#     `anzahl_zeilen + 1` angegeben werden.
#
#  2. Kompakte String-Multiplikation:
#     `"*" * zeile` ersetzt eine verschachtelte Schleife und macht den Code
#     kürzer und klarer lesbar.
#
# ══════════════════════════════════════════════════════════════════════════════
