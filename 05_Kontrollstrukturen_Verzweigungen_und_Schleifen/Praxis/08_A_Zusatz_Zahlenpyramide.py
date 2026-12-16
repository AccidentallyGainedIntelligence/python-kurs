"""Kapitel 05 – Vertiefung 8: Zahlenpyramide mit variabler Zeilenanzahl."""

# Höhe der Pyramide einlesen
zeilen = int(input("Anzahl der Zeilen: "))

# Jede Zeilennummer in Text umwandeln und entsprechend oft wiederholen
for i in range(1, zeilen + 1):
    print(str(i) * i)
