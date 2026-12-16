"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS AUFGABE 2
  Ein NumPy-Array blitzschnell mit Slicing ([::-1]) umkehren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit np.arange(10, 34) sauber den Zahlenbereich von 10 bis 33 erzeugen.
  2. Die Reihenfolge eines 1D-Arrays mit der Slicing-Syntax [::-1] umdrehen.
  3. Verstehen, warum ein Slice in NumPy eine schnelle Ansicht (View) statt
     einer teuren Vollkopie liefert.

Stell dir vor, wir haben chronologische Kontobewegungen oder Messwerte vom
ältesten zum neuesten Eintrag gespeichert, möchten im Bericht aber den neuesten
Wert ganz vorne sehen:

  Vorher:   ┌────┬────┬─────┬────┐
            │ 10 │ 11 │ ... │ 33 │
            └────┴────┴─────┴────┘
                       │  arr[::-1]
                       v
  Nachher:  ┌────┬────┬─────┬────┐
            │ 33 │ 32 │ ... │ 10 │
            └────┴────┴─────┴────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  np.arange()  │ Erzeugt eine Zahlenreihe im halboffenen Intervall [Start,
               │ Stopp) – bei (10, 34) ist 10 enthalten, 34 ausgeschlossen.

  Slicing      │ Ausschneiden per [Start:Stopp:Schritt]; eine Schrittweite
               │ von -1 läuft automatisch vom letzten Element bis Index 0.

  View         │ Eine speicherschonende Ansicht auf dieselben Daten im
               │ Arbeitsspeicher, ohne das gesamte Array neu zu kopieren.

  Konstante    │ Eine fest vereinbarte Variable in GROSSBUCHSTABEN wie
               │ STANDARD_ARRAY, die als unveränderter Ausgangswert dient.

Automatische Beispieltests (Doctests):
>>> umgekehrt = kehre_array_um(STANDARD_ARRAY)
>>> (int(umgekehrt[0]), int(umgekehrt[-1]), len(umgekehrt))
(33, 10, 24)
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN NUMPY UND LEGEN UNSER AUSGANGS-ARRAY AN
# ──────────────────────────────────────────────────────────────────────────────
#  Mit np.arange(10, 34) bauen wir die 24 Ganzzahlen von 10 bis 33.

import numpy as np

STANDARD_ARRAY = np.arange(10, 34)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR KEHREN DIE REIHENFOLGE MIT [::-1] UM
# ──────────────────────────────────────────────────────────────────────────────
#  Lassen wir Start und Stopp leer und setzen die Schrittweite auf -1, liest
#  NumPy das Array einfach rückwärts als direkte Ansicht (View) aus.

def kehre_array_um(arr: np.ndarray) -> np.ndarray:
    """Gibt das übergebene Array in umgekehrter Reihenfolge zurück (``[::-1]``)."""
    return arr[::-1]


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-VERGLEICH IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Original:  ", STANDARD_ARRAY)
    print("Umgekehrt: ", kehre_array_um(STANDARD_ARRAY))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Halboffenes Intervall bei np.arange(start, stop):
#     Der Startwert ist inklusive, der Stoppwert exklusiv – für den Bereich
#     10 bis einschließlich 33 muss daher np.arange(10, 34) aufgerufen werden.
#
#  2. Umkehrung mit Slicing arr[::-1]:
#     Die negative Schrittweite -1 kehrt die Elementreihenfolge ohne eigene
#     Schleife um und erzeugt in NumPy eine speicherschonende View.
#
# ══════════════════════════════════════════════════════════════════════════════
