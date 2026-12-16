"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 5
  Eine Zeichenkette mit dem Operator * mehrfach wiederholen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Zeichenkette mit einem Startwert initialisieren.
  2. Den Multiplikationsoperator (*) nutzen, um einen Text mehrfach direkt
     hintereinander zu wiederholen.

Stell dir vor, wir wollen im Terminal eine Trennlinie aus 30 Gleichheitszeichen
("=" * 30) oder ein kurzes Echo ausgeben. Statt das Wort von Hand abzutippen,
lassen wir Python die Wiederholung erledigen:

  "ping" * 4   ──►   "pingpingpingping"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Initiali-  │ Einer neuen Variable direkt beim Anlegen ihren ersten Startwert
  sieren     │ zuweisen (hier wort = "ping").

  str * int  │ Wiederholungsoperator für Zeichenketten: Vervielfacht den Text
             │ genau so oft wie die angegebene Ganzzahl (nur int, kein float).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR WIEDERHOLEN "ping" VIERMAL IN EINER ZEILE
# ──────────────────────────────────────────────────────────────────────────────
#  wort * 4 erzeugt die neue Zeichenkette "pingpingpingping", die print()
#  sofort im Terminal anzeigt. (Tipp: Mit Leerzeichen zwischen den Wörtern
#  schreiben wir einfach (wort + " ") * 4.)

wort = "ping"
print(wort * 4)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zeichenketten-Wiederholung:
#     Der Ausdruck str * n (mit n vom Typ int) wiederholt die Zeichenkette
#     n-mal ohne Trennzeichen; für n <= 0 entsteht die leere Zeichenkette "".
#
# ══════════════════════════════════════════════════════════════════════════════
