"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · VERTIEFUNG 8
  Zahlenpyramide bauen mit range() und String-Wiederholung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Schleife exakt von 1 bis einschließlich einer Benutzereingabe laufen
     lassen.
  2. Den Unterschied zwischen Zahlen-Multiplikation (3 * 3 = 9) und
     String-Wiederholung ("3" * 3 = "333") sicher nutzen.

Stell dir vor, wir erzeugen im Terminal einen Fortschrittsbalken ("#" * 10)
oder eine einfache Muster-Ausgabe. In Python lässt sich Text direkt mit einer
ganzen Zahl multiplizieren, um ihn genau so oft hintereinanderzusetzen.

So sieht das Ergebnis für zeilen = 4 aus:

  i = 1  ──▶  "1" * 1  ──▶  1
  i = 2  ──▶  "2" * 2  ──▶  22
  i = 3  ──▶  "3" * 3  ──▶  333
  i = 4  ──▶  "4" * 4  ──▶  4444

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  range(1,n+1) │ Erzeugt die Zahlen von 1 bis einschließlich n. Das "+ 1" ist
               │ nötig, weil der Endwert von range() sonst nicht mitzählt.

  str(i)       │ Typumwandlung (Type Casting): Macht aus der Zahl 3 den Text
               │ "3", damit der *-Operator wiederholt statt zu rechnen.

  "3" * 3      │ String-Wiederholung (Repetition): Hängt eine Zeichenkette
               │ n-mal ohne Trennzeichen hintereinander ("333").
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LESEN DIE GEWÜNSCHTE HÖHE DER PYRAMIDE EIN
# ──────────────────────────────────────────────────────────────────────────────

zeilen = int(input("Anzahl der Zeilen: "))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR GEBEN ZEILE FÜR ZEILE DIE WIEDERHOLTE ZIFFER AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten bei 1 (nicht bei 0) und laufen bis zeilen + 1, damit die letzte
#  Zeile wirklich enthalten ist. In jeder Runde wandeln wir i mit str(i) in
#  Text um und wiederholen ihn genau i-mal.

for i in range(1, zeilen + 1):
    print(str(i) * i)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Datentyp bestimmt das Verhalten des Operators (*):
#     Bei Zahlen (int/float) multipliziert * mathematisch; bei einem String
#     und einer Ganzzahl wiederholt * die Zeichenkette entsprechend oft.
#
#  2. Inklusive Obergrenze bei range():
#     Soll eine Schleife von 1 bis einschließlich n laufen, lautet der Aufruf
#     immer range(1, n + 1).
#
# ══════════════════════════════════════════════════════════════════════════════
