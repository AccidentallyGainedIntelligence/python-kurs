"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · PRAXIS 3
  Gesamtsumme einer 2D-Matrix (Liste von Listen) elegant berechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine 3x3-Tabelle als verschachtelte 2D-Liste in Python aufbauen.
  2. Mit verschachteltem sum() und einem Generatorausdruck die Gesamtsumme
     aller Zellen kompakt in einer Zeile berechnen.

Stell dir vor, wir haben eine kleine Umsatz-Tabelle mit 3 Filialen (Zeilen)
und 3 Monaten (Spalten). Erst summieren wir jede Zeile für sich, dann alle
Zeilensummen zusammen:

  Zeile 0: [  2,  4,  6 ]  ──►  sum(zeile) = 12  ┐
  Zeile 1: [  8, 10, 12 ]  ──►  sum(zeile) = 30  ├──►  äußeres sum() = 90
  Zeile 2: [ 14, 16, 18 ]  ──►  sum(zeile) = 48  ┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  2D-Liste   │ Eine Liste von Listen — jede innere Liste steht für eine Zeile
             │ einer Tabelle oder Matrix.

  Generator- │ Kompakte Schreibweise "(sum(zeile) for zeile in matrix)":
  ausdruck   │ Liefert die Zeilensummen nacheinander direkt an das äußere sum().
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE 3x3-MATRIX UND SUMMIEREN ALLE ELEMENTE
# ──────────────────────────────────────────────────────────────────────────────
#  Das innere sum(zeile) addiert jede Zeile einzeln (12, 30, 48). Das äußere
#  sum(...) zählt diese drei Teilsummen zur Gesamtsumme 90 zusammen.

matrix = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18],
]

summe = sum(sum(zeile) for zeile in matrix)

print("Matrix:", matrix)
print("Summe aller Zahlen in der Matrix:", summe)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zweidimensionale Datenstrukturen:
#     Eine 2D-Liste speichert Zeilen als innere Listen; ein direktes sum(matrix)
#     würde fehlschlagen, weil Zahlen nicht auf Listen addiert werden können.
#
#  2. Zweistufige Aggregation:
#     sum(sum(zeile) for zeile in matrix) berechnet zuerst pro Zeile die
#     Zeilensumme und summiert anschließend alle Zeilensummen zur Gesamtsumme.
#
# ══════════════════════════════════════════════════════════════════════════════
