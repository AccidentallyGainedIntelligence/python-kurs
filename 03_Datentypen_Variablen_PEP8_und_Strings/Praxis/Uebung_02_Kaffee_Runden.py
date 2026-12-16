"""
Kapitel 03 – Übung: Kaffee-Gesamtpreis berechnen und auf zwei Stellen runden.

Aufgabe:
Den Gesamtpreis für 4 Tassen Kaffee zu je 3.85 Euro berechnen und das
Ergebnis mit round(..., 2) auf zwei Nachkommastellen runden.
"""

# Preis pro Kaffee als Kommazahl (float) speichern.
# Praxisbeispiel: Stückpreis mal Menge mit round(..., 2) ist die Standardberechnung an jeder
# Bäckerei- und Supermarktkasse sowie im Warenkorb jedes Online-Shops.
# Wichtig: In Python wird bei Kommazahlen immer ein Punkt (3.85) statt eines deutschen Kommas geschrieben.
kaffee_preis = 3.85

# Anzahl der gekauften Kaffees als Ganzzahl (int) speichern.
anzahl = 4

# kaffee_preis * anzahl multipliziert beide Werte (3.85 * 4 = 15.4).
# round(wert, 2) rundet das Ergebnis auf genau 2 Nachkommastellen, damit keine binären Rundungsreste entstehen.
gesamtpreis = round(kaffee_preis * anzahl, 2)

# print(...) gibt alle drei durch Komma getrennten Bestandteile hintereinander mit Leerzeichen dazwischen aus.
print("Gesamtpreis:", gesamtpreis, "Euro")
