"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · ÜBUNG 2
  Stückpreis mal Menge berechnen und sauber auf zwei Stellen runden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen Stückpreis als float (mit Dezimalpunkt) und eine Stückzahl als int
     speichern.
  2. Den Gesamtpreis berechnen und mit round(..., 2) auf zwei Nachkommastellen
     runden.

Stell dir vor, wir bestellen im Café vier Tassen Kaffee zu je 3,85 Euro.
Genau diese Formel (Stückpreis * Menge) steckt in jedem Kassen- und
Warenkorbsystem:

  kaffee_preis (3.85)  *  anzahl (4)  ──►  round(..., 2)  ──►  15.4 Euro

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  float      │ Gleitkommazahl — in Python immer mit Punkt geschrieben (3.85),
             │ da ein Komma als Trennzeichen für mehrere Werte gilt.

  round()    │ Eingebaute Funktion round(wert, 2), die Rundungsreste aus der
             │ binären float-Rechnung sauber auf zwei Stellen begrenzt.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BERECHNEN UND RUNDEN DEN GESAMTPREIS
# ──────────────────────────────────────────────────────────────────────────────
#  Wir multiplizieren kaffee_preis (float) mit anzahl (int), runden das
#  Ergebnis direkt mit round(..., 2) und geben alles übersichtlich aus.

kaffee_preis = 3.85
anzahl = 4

gesamtpreis = round(kaffee_preis * anzahl, 2)
print("Gesamtpreis:", gesamtpreis, "Euro")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Dezimalpunkt in Python:
#     Gleitkommazahlen verwenden immer den Punkt (3.85); ein Komma (3,85)
#     würde statt einer Zahl ein Tupel aus zwei Ganzzahlen erzeugen.
#
#  2. Produkt aus float und int:
#     Multipliziert man einen float mit einem int, ist das Ergebnis stets vom
#     Datentyp float und sollte bei Geldbeträgen gezielt gerundet werden.
#
# ══════════════════════════════════════════════════════════════════════════════
