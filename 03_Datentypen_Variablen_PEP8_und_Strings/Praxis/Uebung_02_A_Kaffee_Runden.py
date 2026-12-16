"""Kapitel 03 · Übung 2: Kaffee-Gesamtpreis berechnen und auf zwei Stellen runden."""

# Stückpreis (float) und Menge (int) festlegen
kaffee_preis = 3.85
anzahl = 4

# Gesamtpreis berechnen und mit round() auf 2 Nachkommastellen runden
gesamtpreis = round(kaffee_preis * anzahl, 2)
print("Gesamtpreis:", gesamtpreis, "Euro")
